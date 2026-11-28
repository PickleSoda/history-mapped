import { describe, expect, it } from 'vitest';
import { MapStoryDocumentSchema } from '@/lib/schemas/map-story';
import type { MapStoryDocument } from '@/lib/schemas/map-story';
import { cutMeridian, nearestCopy, unwrapGeometry, unwrapLine, unwrapStory } from './antimeridian';

const MANILA: [number, number] = [120.98, 14.6];
const GUAM: [number, number] = [144.79, 13.44];
const ACAPULCO: [number, number] = [-99.89, 16.85];

/** The Manila galleon's round trip: west to east over the date line and back. */
function galleon(): MapStoryDocument {
  return MapStoryDocumentSchema.parse({
    schema: 3,
    slug: 'manila-galleon',
    kind: 'trade_route',
    title: 'The Manila galleon',
    year: 1565,
    camera: { center: [-170, 20], zoom: 2 },
    units: [{ id: 'galleon', side: 'spain', kind: 'ship', label: 'Galleon' }],
    sides: [{ id: 'spain', name: 'Spain', color: '#c00' }],
    features: [{ id: 'route', kind: 'route', line: [MANILA, GUAM, ACAPULCO] }],
    steps: [
      { id: 'manila', title: 'Manila', positions: { galleon: { at: MANILA } } },
      {
        id: 'crossing',
        title: 'Crossing',
        camera: { center: [175, 30], zoom: 3 },
        positions: { galleon: { at: ACAPULCO } },
        moves: [{ unit: 'galleon', type: 'sail', path: [MANILA, [170, 35], [-150, 35], ACAPULCO] }],
        notes: [{ at: [-160, 34], text: 'Kuroshio current' }],
      },
    ],
  });
}

describe('cutMeridian', () => {
  it('cuts the widest empty band of longitude', () => {
    // Everything west of 121° (Acapulco) moves east by 360°.
    expect(cutMeridian([121, 145, -100])).toBe(121);
  });
  it('leaves a story that never nears the date line alone', () => {
    expect(cutMeridian([-10, 5, 30, 60])).toBeNull();
    expect(cutMeridian([12])).toBeNull();
  });
});

describe('lines', () => {
  it('takes the nearest copy of the world', () => {
    expect(nearestCopy([-170, 0], 175)).toEqual([190, 0]);
    expect(nearestCopy([170, 0], -175)).toEqual([-190, 0]);
    expect(nearestCopy([10, 0], 20)).toEqual([10, 0]);
  });
  it('unwraps a GeoJSON route and leaves a local one alone', () => {
    const route = { type: 'LineString' as const, coordinates: [[121, 14], [145, 13], [-100, 17]] };
    expect(unwrapGeometry(route)).toEqual({ type: 'LineString', coordinates: [[121, 14], [145, 13], [260, 17]] });
    const local = { type: 'LineString' as const, coordinates: [[1, 1], [2, 2]] };
    expect(unwrapGeometry(local).type === 'LineString' && unwrapGeometry(local)).toEqual(local);
  });
  it('makes a line continuous point to point', () => {
    expect(unwrapLine([[170, 0], [-170, 1], [-150, 2]])).toEqual([[170, 0], [190, 1], [210, 2]]);
  });
});

describe('unwrapStory', () => {
  it('keeps a story away from the date line as it is', () => {
    const doc = MapStoryDocumentSchema.parse({
      schema: 3, slug: 'x', kind: 'campaign', title: 'X', year: 1700,
      features: [{ id: 'r', kind: 'route', line: [[-10, 40], [20, 45]] }],
      steps: [{ id: 'a', title: 'A' }],
    });
    expect(unwrapStory(doc)).toBe(doc);
  });

  it('carries a Pacific crossing over the date line', () => {
    const out = unwrapStory(galleon());
    expect(out.features[0].line).toEqual([MANILA, GUAM, [ACAPULCO[0] + 360, ACAPULCO[1]]]);
    const [manila, crossing] = out.steps;
    expect(manila.positions.galleon.at).toEqual(MANILA);
    // The galleon sails east to Acapulco, not 220° west round the world.
    expect(crossing.positions.galleon.at?.[0]).toBeCloseTo(260.11);
    expect(crossing.moves[0].path.map((p) => p[0])).toEqual([120.98, 170, 210, 260.11]);
    expect(crossing.notes[0].at[0]).toBe(200);
    expect(crossing.camera?.center[0]).toBe(175);
    expect(out.camera?.center[0]).toBe(190);
  });

  it('keeps every jump under 180°, so tweens take the short way', () => {
    const out = unwrapStory(galleon());
    const path = out.steps[1].moves[0].path;
    for (let i = 1; i < path.length; i++) expect(Math.abs(path[i][0] - path[i - 1][0])).toBeLessThan(180);
  });
});
