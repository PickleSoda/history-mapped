/**
 * Story pins: every map story as a badge on the plain atlas at its home point,
 * shown while the timeline's year is inside the story's years ("now") or close
 * to them ("near"). What counts as close widens with distance from the present
 * (ten years in the modern age, a century around 3000 BCE, a millennium in the
 * Ice Age), the way the timeline itself compresses the deep past.
 */
import type { Feature, FeatureCollection, Point } from 'geojson';
import type { Map as MapLibreMap } from 'maplibre-gl';
import { z } from 'zod';
import { formatYear } from '@/lib/format';

export const StoryPinSchema = z.object({
  slug: z.string(),
  kind: z.string(),
  title: z.string(),
  year: z.number().nullable(),
  period: z.object({ start: z.number(), end: z.number() }).nullable(),
  point: z.tuple([z.number(), z.number()]),
  step_count: z.number(),
  entity: z.string().nullable(),
});
export const StoryPinsSchema = z.object({ data: z.array(StoryPinSchema) });
export type StoryPin = z.infer<typeof StoryPinSchema>;

export type PinState = 'now' | 'near';

/** How many years either side of a story still counts as near it at `year`. */
export function pinPad(year: number): number {
  return Math.max(10, Math.round((2030 - year) * 0.02));
}

/** Whether `year` is inside the story's years, close to them, or neither. */
export function pinState(pin: StoryPin, year: number): PinState | null {
  if (!pin.period) return null;
  const { start, end } = pin.period;
  if (year >= start && year <= end) return 'now';
  const pad = pinPad(year);
  return year >= start - pad && year <= end + pad ? 'near' : null;
}

/** Years between `year` and the story (0 inside it); Infinity when it has none. */
export function yearsAway(pin: StoryPin, year: number): number {
  if (!pin.period) return Infinity;
  const { start, end } = pin.period;
  return year < start ? start - year : year > end ? year - end : 0;
}

/** The stories to pin at `year`, each with its state. */
export function pinsAt(pins: StoryPin[], year: number): Array<{ pin: StoryPin; state: PinState }> {
  const out: Array<{ pin: StoryPin; state: PinState }> = [];
  for (const pin of pins) {
    const state = pinState(pin, year);
    if (state) out.push({ pin, state });
  }
  return out;
}

/**
 * The `limit` stories closest in time to `year` (those it falls inside first,
 * then the nearest), longest first among equals: the side panel's list, which
 * is never empty while any story exists.
 */
export function storiesAround(pins: StoryPin[], year: number, limit: number): StoryPin[] {
  return pins
    .filter((p) => p.period)
    .map((p) => ({ p, d: yearsAway(p, year) }))
    .sort((a, b) => a.d - b.d || b.p.step_count - a.p.step_count || a.p.title.localeCompare(b.p.title))
    .slice(0, limit)
    .map(({ p }) => p);
}

/** "1716–1718", "336–323 BCE", "130 BCE – 1453 CE", "46,000 BCE". */
export function yearsLabel(period: { start: number; end: number } | null): string {
  if (!period) return '';
  const { start, end } = period;
  if (start === end) return formatYear(start);
  if (start >= 0) return `${start}–${end}`;
  if (end < 0 && start > -10_000) return `${-start}–${-end} BCE`;
  return `${formatYear(start)} – ${formatYear(end)}`;
}

// ── map layers ─────────────────────────────────────────────────────────────

export const STORY_PIN_SOURCE = 'story-pins';
export const STORY_PIN_LAYER = 'story-pins';
/** The layers whose clicks are the pins' own (MapCanvas leaves them alone). */
export const STORY_PIN_INTERACTIVE_LAYERS = [STORY_PIN_LAYER];

const PIN_COLOR = '#b45309';
const FONT = ['OpenHistorical Bold'];

/** lucide glyph bodies (24×24, stroke-drawn) per story kind, as StoryKindIcon picks them. */
const KIND_GLYPHS: Record<string, string> = {
  swords:
    '<polyline points="14.5 17.5 3 6 3 3 6 3 17.5 14.5"/><line x1="13" x2="19" y1="19" y2="13"/><line x1="16" x2="20" y1="16" y2="20"/><line x1="19" x2="21" y1="21" y2="19"/><polyline points="14.5 6.5 18 3 21 3 21 6 17.5 9.5"/><line x1="5" x2="9" y1="14" y2="18"/><line x1="7" x2="4" y1="17" y2="20"/><line x1="3" x2="5" y1="19" y2="21"/>',
  compass:
    '<path d="m16.24 7.76-1.804 5.411a2 2 0 0 1-1.265 1.265L7.76 16.24l1.804-5.411a2 2 0 0 1 1.265-1.265z"/><circle cx="12" cy="12" r="10"/>',
  ship: '<path d="M12 10.189V14"/><path d="M12 2v3"/><path d="M19 13V7a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v6"/><path d="M19.38 20A11.6 11.6 0 0 0 21 14l-8.188-3.639a2 2 0 0 0-1.624 0L3 14a11.6 11.6 0 0 0 2.81 7.76"/><path d="M2 21c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1s1.2 1 2.5 1c2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/>',
  footprints:
    '<path d="M4 16v-2.38C4 11.5 2.97 10.5 3 8c.03-2.72 1.49-6 4.5-6C9.37 2 10 3.8 10 5.5c0 3.11-2 5.66-2 8.68V16a2 2 0 1 1-4 0Z"/><path d="M20 20v-2.38c0-2.12 1.03-3.12 1-5.62-.03-2.72-1.49-6-4.5-6C14.63 6 14 7.8 14 9.5c0 3.11 2 5.66 2 8.68V20a2 2 0 1 0 4 0Z"/><path d="M16 17h4"/><path d="M4 13h4"/>',
  biohazard:
    '<circle cx="12" cy="11.9" r="2"/><path d="M6.7 3.4c-.9 2.5 0 5.2 2.2 6.7C6.5 9 3.7 9.6 2 11.6"/><path d="m8.9 10.1 1.4.8"/><path d="M17.3 3.4c.9 2.5 0 5.2-2.2 6.7 2.4-1.2 5.2-.6 6.9 1.5"/><path d="m15.1 10.1-1.4.8"/><path d="M16.7 20.8c-2.6-.4-4.6-2.6-4.7-5.3-.2 2.6-2.1 4.8-4.7 5.2"/><path d="M12 13.9v1.6"/><path d="M13.5 5.4c-1-.2-2-.2-3 0"/><path d="M17 16.4c.7-.7 1.2-1.6 1.5-2.5"/><path d="M5.5 13.9c.3.9.8 1.8 1.5 2.5"/>',
  flag: '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" x2="4" y1="22" y2="15"/>',
  sprout:
    '<path d="M7 20h10"/><path d="M10 20c5.5-2.5.8-6.4 3-10"/><path d="M9.5 9.4c1.1.8 1.8 2.2 2.3 3.7-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2 2.8-.5 4.4 0 5.5.8z"/><path d="M14.1 6a7 7 0 0 0-1.1 4c1.9-.1 3.3-.6 4.3-1.4 1-1 1.6-2.3 1.7-4.6-2.7.1-4 1-4.9 2z"/>',
  map: '<path d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"/><path d="M15 5.764v15"/><path d="M9 3.236v15"/>',
};

/** The glyph a story kind shows (mirrors StoryKindIcon). */
export function kindGlyph(kind: string): keyof typeof KIND_GLYPHS {
  switch (kind) {
    case 'epidemic':
      return 'biohazard';
    case 'trade_route':
      return 'ship';
    case 'migration':
      return 'footprints';
    case 'exploration':
      return 'compass';
    case 'expansion':
      return 'flag';
    case 'diffusion':
      return 'sprout';
    case 'event':
      return 'map';
    default:
      return 'swords';
  }
}

function pinSvg(glyph: string): string {
  return [
    '<svg xmlns="http://www.w3.org/2000/svg" width="56" height="56" viewBox="0 0 56 56">',
    `<rect x="4" y="4" width="48" height="48" rx="14" fill="${PIN_COLOR}" stroke="#ffffff" stroke-width="3.5"/>`,
    '<g transform="translate(16 16)" fill="none" stroke="#ffffff"',
    ' stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">',
    glyph,
    '</g></svg>',
  ].join('');
}

function loadImage(svg: string): Promise<HTMLImageElement> {
  return new Promise((resolve, reject) => {
    const img = new Image(56, 56);
    img.onload = () => resolve(img);
    img.onerror = reject;
    img.src = `data:image/svg+xml;charset=utf-8,${encodeURIComponent(svg)}`;
  });
}

/** One badge image per glyph (`story-pin-<glyph>`); skips those already there. */
export async function registerStoryPinImages(map: MapLibreMap): Promise<void> {
  await Promise.all(
    Object.entries(KIND_GLYPHS).map(async ([name, glyph]) => {
      const id = `story-pin-${name}`;
      if (map.hasImage(id)) return;
      const img = await loadImage(pinSvg(glyph));
      if (!map.hasImage(id)) map.addImage(id, img, { pixelRatio: 2 });
    }),
  );
}

/** At most this many characters of a title on the map; the card has the rest. */
const LABEL_CHARS = 34;

/** A title without its trailing dates ("Blackbeard, 1716–1718" → "Blackbeard"), cut to fit. */
export function shortTitle(title: string): string {
  const plain = title.replace(/,[^,]*\d[^,]*$/u, '').trim() || title;
  return plain.length > LABEL_CHARS ? `${plain.slice(0, LABEL_CHARS - 1).trimEnd()}…` : plain;
}

/** The pins as point features: a story playing at the year sorts (and wins collisions) first. */
export function pinCollection(rows: Array<{ pin: StoryPin; state: PinState }>): FeatureCollection<Point> {
  const features: Feature<Point>[] = rows.map(({ pin, state }) => ({
    type: 'Feature',
    geometry: { type: 'Point', coordinates: pin.point },
    properties: {
      slug: pin.slug,
      kind: pin.kind,
      title: pin.title,
      label: shortTitle(pin.title),
      years: yearsLabel(pin.period),
      steps: pin.step_count,
      icon: `story-pin-${kindGlyph(pin.kind)}`,
      state,
      rank: (state === 'now' ? 0 : 1000) - Math.min(pin.step_count, 999),
    },
  }));
  return { type: 'FeatureCollection', features };
}

/** Add the source and the badge layer on top of the map (idempotent). */
export function addStoryPinLayers(map: MapLibreMap): void {
  if (!map.getSource(STORY_PIN_SOURCE)) {
    map.addSource(STORY_PIN_SOURCE, { type: 'geojson', data: { type: 'FeatureCollection', features: [] } });
  }
  if (map.getLayer(STORY_PIN_LAYER)) return;
  map.addLayer({
    id: STORY_PIN_LAYER,
    type: 'symbol',
    source: STORY_PIN_SOURCE,
    layout: {
      'symbol-sort-key': ['get', 'rank'],
      'icon-image': ['get', 'icon'],
      'icon-size': ['interpolate', ['linear'], ['zoom'], 1, 0.85, 5, 1],
      'icon-allow-overlap': false,
      'icon-padding': 1,
      // A story playing at the year is named at every zoom; a nearby one once zoomed in.
      'text-field': ['step', ['zoom'], ['case', ['==', ['get', 'state'], 'now'], ['get', 'label'], ''], 3, ['get', 'label']],
      'text-font': FONT,
      'text-size': 12,
      'text-anchor': 'left',
      'text-offset': [1.35, 0],
      'text-max-width': 12,
      'text-optional': true,
    },
    paint: {
      'icon-opacity': ['case', ['==', ['get', 'state'], 'now'], 1, 0.6],
      'text-color': '#7c2d12',
      'text-halo-color': 'rgba(255,255,255,0.92)',
      'text-halo-width': 1.6,
      'text-opacity': ['case', ['==', ['get', 'state'], 'now'], 1, 0.75],
    },
  });
}

export function removeStoryPinLayers(map: MapLibreMap): void {
  if (map.getLayer(STORY_PIN_LAYER)) map.removeLayer(STORY_PIN_LAYER);
  if (map.getSource(STORY_PIN_SOURCE)) map.removeSource(STORY_PIN_SOURCE);
}

export function setStoryPinsVisible(map: MapLibreMap, visible: boolean): void {
  if (map.getLayer(STORY_PIN_LAYER)) map.setLayoutProperty(STORY_PIN_LAYER, 'visibility', visible ? 'visible' : 'none');
}
