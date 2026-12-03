import type { Map as MapLibreMap } from 'maplibre-gl';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { ENTITY_GROUPS } from '@/types/atlas';
import type { EntityGroup } from '@/types/atlas';
import {
  applyEntityLayerFilters,
  entityLayerFilter,
  entityTileSource,
  entityTileUrl,
  isFilteredView,
  isMapTilesEnabled,
  isLine,
  isPoint,
  isPolygon,
  NOTHING,
  SOURCE_ID,
  syncEntityTileSource,
} from './map-tiles';

afterEach(() => {
  vi.unstubAllEnvs();
});

/** The date window `entityLayerFilter` builds for [startDec, endDec]. */
const dateWindow = (startDec: number, endDec: number) => [
  'all',
  ['<=', ['to-number', ['get', 'start_decdate']], endDec],
  [
    'any',
    ['!', ['has', 'end_decdate']],
    ['>=', ['to-number', ['get', 'end_decdate']], startDec],
  ],
];

/** Swap the (float) decimal bounds for rounded ones so toEqual can compare. */
function rounded(filter: unknown): unknown {
  if (Array.isArray(filter)) return filter.map(rounded);
  if (typeof filter === 'number') return Math.round(filter * 1e5) / 1e5;
  return filter;
}

describe('isMapTilesEnabled', () => {
  it('is false when VITE_MAP_TILES_URL is unset or empty', () => {
    vi.stubEnv('VITE_MAP_TILES_URL', undefined);
    expect(isMapTilesEnabled()).toBe(false);
    vi.stubEnv('VITE_MAP_TILES_URL', '');
    expect(isMapTilesEnabled()).toBe(false);
  });

  it('is true when VITE_MAP_TILES_URL is set', () => {
    vi.stubEnv('VITE_MAP_TILES_URL', 'http://t/tiles');
    expect(isMapTilesEnabled()).toBe(true);
  });
});

describe('entityTileSource', () => {
  it('points the vector source at the atlas_entities function', () => {
    vi.stubEnv('VITE_MAP_TILES_URL', 'http://t/tiles');
    expect(entityTileSource()).toEqual({
      type: 'vector',
      tiles: ['http://t/tiles/atlas_entities/{z}/{x}/{y}'],
      minzoom: 0,
      maxzoom: 14,
    });
  });

  it('strips a trailing slash from the env value', () => {
    vi.stubEnv('VITE_MAP_TILES_URL', 'http://t/tiles/');
    expect(entityTileSource().tiles).toEqual([
      'http://t/tiles/atlas_entities/{z}/{x}/{y}',
    ]);
  });

  it('cuts the tiles for a group subset', () => {
    vi.stubEnv('VITE_MAP_TILES_URL', 'http://t/tiles');
    expect(entityTileSource(['economy']).tiles).toEqual([
      'http://t/tiles/atlas_entities/{z}/{x}/{y}?groups=ECONOMY',
    ]);
  });
});

describe('entityTileUrl', () => {
  const base = 'http://t/tiles/atlas_entities/{z}/{x}/{y}';

  it('adds no groups for no filter or for all groups', () => {
    vi.stubEnv('VITE_MAP_TILES_URL', 'http://t/tiles');
    expect(entityTileUrl()).toBe(base);
    expect(entityTileUrl([])).toBe(base);
    expect(entityTileUrl([...ENTITY_GROUPS].reverse())).toBe(base);
  });

  it('adds sorted themes, alone or after the groups', () => {
    vi.stubEnv('VITE_MAP_TILES_URL', 'http://t/tiles');
    expect(entityTileUrl([], ['war', 'trade'])).toBe(`${base}?themes=trade,war`);
    expect(entityTileUrl(['place'], ['trade'])).toBe(`${base}?groups=PLACE&themes=trade`);
  });

  it('lists a subset in canonical order, upper case', () => {
    vi.stubEnv('VITE_MAP_TILES_URL', 'http://t/tiles');
    expect(entityTileUrl(['culture', 'polity', 'economy'])).toBe(
      `${base}?groups=POLITY,ECONOMY,CULTURE`,
    );
  });
});

describe('syncEntityTileSource', () => {
  function fakeMap(source: { type: string; tiles?: string[] } | undefined) {
    const setTiles = vi.fn((tiles: string[]) => {
      if (source) source.tiles = tiles;
    });
    const map = {
      getSource: vi.fn((id: string) =>
        id === SOURCE_ID && source ? { ...source, setTiles } : undefined,
      ),
    } as unknown as Pick<MapLibreMap, 'getSource'>;
    return { map, setTiles };
  }

  it('swaps the tile URL when the group filter changes', () => {
    vi.stubEnv('VITE_MAP_TILES_URL', 'http://t/tiles');
    const { map, setTiles } = fakeMap({ type: 'vector', tiles: [entityTileUrl()] });
    syncEntityTileSource(map, ['economy']);
    expect(setTiles).toHaveBeenCalledWith([
      'http://t/tiles/atlas_entities/{z}/{x}/{y}?groups=ECONOMY',
    ]);
  });

  it('swaps the tile URL when the theme filter changes', () => {
    vi.stubEnv('VITE_MAP_TILES_URL', 'http://t/tiles');
    const { map, setTiles } = fakeMap({ type: 'vector', tiles: [entityTileUrl()] });
    syncEntityTileSource(map, [], ['trade']);
    expect(setTiles).toHaveBeenCalledWith([
      'http://t/tiles/atlas_entities/{z}/{x}/{y}?themes=trade',
    ]);
  });

  it('leaves the source alone when the URL is already right', () => {
    vi.stubEnv('VITE_MAP_TILES_URL', 'http://t/tiles');
    const { map, setTiles } = fakeMap({ type: 'vector', tiles: [entityTileUrl(['place'])] });
    syncEntityTileSource(map, ['place']);
    expect(setTiles).not.toHaveBeenCalled();
  });

  it('ignores a missing or GeoJSON source', () => {
    vi.stubEnv('VITE_MAP_TILES_URL', 'http://t/tiles');
    const missing = fakeMap(undefined);
    syncEntityTileSource(missing.map, ['economy']);
    expect(missing.setTiles).not.toHaveBeenCalled();
    const geojson = fakeMap({ type: 'geojson' });
    syncEntityTileSource(geojson.map, ['economy']);
    expect(geojson.setTiles).not.toHaveBeenCalled();
  });
});

describe('entityLayerFilter', () => {
  const instant = { kind: 'instant', year: 1066 } as const;

  it('combines the geometry filter with the year window', () => {
    const filter = entityLayerFilter({ geometry: 'point', time: instant, groups: [] });
    expect(rounded(filter)).toEqual(['all', isPoint, dateWindow(1066, 1067)]);
  });

  it('uses the polygon filter for fill and line layers', () => {
    const filter = entityLayerFilter({ geometry: 'polygon', time: instant, groups: [] });
    expect(rounded(filter)).toEqual(['all', isPolygon, dateWindow(1066, 1067)]);
  });

  it('uses the line filter for the trade-route layers', () => {
    const filter = entityLayerFilter({ geometry: 'line', time: instant, groups: [] });
    expect(rounded(filter)).toEqual(['all', isLine, dateWindow(1066, 1067)]);
  });

  it('adds an UPPERCASE group filter for a strict subset of groups', () => {
    const filter = entityLayerFilter({
      geometry: 'point',
      time: instant,
      groups: ['polity'],
    });
    expect(rounded(filter)).toEqual([
      'all',
      isPoint,
      dateWindow(1066, 1067),
      ['in', ['get', 'entity_group'], ['literal', ['POLITY']]],
    ]);
  });

  it('matches whole theme slugs in the comma-joined themes property', () => {
    const filter = entityLayerFilter({
      geometry: 'point',
      time: instant,
      groups: [],
      themes: ['trade', 'war'],
    });
    const padded = ['concat', ',', ['coalesce', ['get', 'themes'], ''], ','];
    expect(rounded(filter)).toEqual([
      'all',
      isPoint,
      dateWindow(1066, 1067),
      ['any', ['in', ',trade,', padded], ['in', ',war,', padded]],
    ]);
  });

  it('adds no group filter when every group is selected', () => {
    const filter = entityLayerFilter({
      geometry: 'point',
      time: instant,
      groups: [...ENTITY_GROUPS],
    });
    expect(rounded(filter)).toEqual(['all', isPoint, dateWindow(1066, 1067)]);
  });

  it('spans the whole range for a range time', () => {
    const filter = entityLayerFilter({
      geometry: 'point',
      time: { kind: 'range', start: 1000, end: 1100 },
      groups: [],
    });
    expect(rounded(filter)).toEqual(['all', isPoint, dateWindow(1000, 1101)]);
  });
});

describe('applyEntityLayerFilters', () => {
  it('sets a filter on each entity layer that exists', () => {
    type LayerMap = Pick<MapLibreMap, 'getLayer' | 'setFilter'>;
    const setFilter = vi.fn();
    const map: LayerMap = {
      // Only the layer's presence matters here, not the StyleLayer itself.
      getLayer: (id) =>
        id === 'line' ? undefined : ({ id } as ReturnType<LayerMap['getLayer']>),
      setFilter,
    };

    applyEntityLayerFilters(map, {
      layers: { fill: 'fill', line: 'line', symbol: 'symbol' },
      time: { kind: 'instant', year: 1066 },
      groups: [],
    });

    expect(setFilter.mock.calls.map(([id]) => id)).toEqual(['fill', 'symbol']);
    expect(rounded(setFilter.mock.calls[0]![1])).toEqual([
      'all',
      isPolygon,
      dateWindow(1066, 1067),
    ]);
    expect(rounded(setFilter.mock.calls[1]![1])).toEqual([
      'all',
      isPoint,
      dateWindow(1066, 1067),
    ]);
  });

  const routeFilters = (groups: EntityGroup[], themes: string[] = []) => {
    const setFilter = vi.fn();
    const map = {
      getLayer: (id: string) => ({ id }),
      setFilter,
    } as unknown as Pick<MapLibreMap, 'getLayer' | 'setFilter'>;
    applyEntityLayerFilters(map, {
      layers: { fill: 'fill', line: 'line', symbol: 'symbol', routes: ['route', 'route-label'] },
      time: { kind: 'instant', year: 1066 },
      groups,
      themes,
    });
    return setFilter.mock.calls;
  };

  it('keeps the route layers empty on the plain map', () => {
    const calls = routeFilters([]);
    expect(calls.map(([id]) => id)).toEqual(['fill', 'line', 'symbol', 'route', 'route-label']);
    expect(calls[3]![1]).toEqual(NOTHING);
    expect(calls[4]![1]).toEqual(NOTHING);
    // All five groups is no filter either.
    expect(routeFilters([...ENTITY_GROUPS])[3]![1]).toEqual(NOTHING);
  });

  it('shows the route lines once a group or theme is picked', () => {
    expect(rounded(routeFilters(['economy'])[3]![1])).toEqual([
      'all',
      isLine,
      dateWindow(1066, 1067),
      ['in', ['get', 'entity_group'], ['literal', ['ECONOMY']]],
    ]);
    expect(routeFilters([], ['trade'])[3]![1]).not.toEqual(NOTHING);
  });

  it('isFilteredView: a group subset or a theme', () => {
    expect(isFilteredView([])).toBe(false);
    expect(isFilteredView([...ENTITY_GROUPS])).toBe(false);
    expect(isFilteredView(['economy'])).toBe(true);
    expect(isFilteredView([], ['trade'])).toBe(true);
  });
});
