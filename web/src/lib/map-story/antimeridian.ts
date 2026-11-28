/**
 * Map stories across the 180° meridian. Stored coordinates stay in
 * [-180, 180]; before a story plays, its longitudes are unwrapped so a
 * Pacific crossing draws (and animates) the short way, over the date line,
 * not the long way round the world. MapLibre draws longitudes past ±180 in the
 * neighbouring world copy, so an unwrapped line renders continuous.
 *
 * Three passes, each a no-op for a story that never comes near the date line:
 * 1. the whole story moves its cut to the widest empty band of longitude
 *    (Manila 121°, Guam 145°, Acapulco −100° → 121, 145, 260);
 * 2. every line, path and ring is made continuous point to point;
 * 3. each unit's position is kept continuous from step to step (and each
 *    move's path starts on the copy of the world its unit stands in).
 */
import type { Geometry, Position } from 'geojson';
import type { LngLat, MapStoryDocument, Placement, StoryMove } from '@/lib/schemas/map-story';

type Pt = LngLat;

/**
 * The meridian to cut the story at: longitudes west of it move east by 360°.
 * `null` when the widest empty band already spans ±180 (nothing to do).
 */
export function cutMeridian(lons: number[]): number | null {
  if (lons.length < 2) return null;
  const wrap = (l: number) => (l >= -180 && l <= 180 ? l : ((((l + 180) % 360) + 360) % 360) - 180);
  const sorted = [...new Set(lons.map(wrap))].sort((a, b) => a - b);
  if (sorted.length < 2) return null;
  // The band from the easternmost point round the date line to the westernmost.
  let bestGap = sorted[0] + 360 - sorted[sorted.length - 1];
  let cut: number | null = null;
  for (let i = 1; i < sorted.length; i++) {
    const gap = sorted[i] - sorted[i - 1];
    if (gap > bestGap) {
      bestGap = gap;
      cut = sorted[i];
    }
  }
  return cut;
}

/** `p` moved by ±360° to the copy of the world nearest `ref`'s longitude. */
export function nearestCopy(p: Pt, ref: number): Pt {
  let lon = p[0];
  while (lon - ref > 180) lon -= 360;
  while (ref - lon > 180) lon += 360;
  return lon === p[0] ? p : [lon, p[1]];
}

/** A line continuous point to point, starting from `anchor`'s copy (else its own first point's). */
export function unwrapLine(line: Pt[], anchor?: number): Pt[] {
  if (line.length === 0) return line;
  const out: Pt[] = [anchor === undefined ? line[0] : nearestCopy(line[0], anchor)];
  for (let i = 1; i < line.length; i++) out.push(nearestCopy(line[i], out[i - 1][0]));
  return out;
}

/**
 * A GeoJSON geometry with each line and ring continuous point to point (for
 * the ambient layer, whose features come straight from the stored story).
 * Points, and geometries that never jump 180°, come back as they are.
 */
export function unwrapGeometry(g: Geometry): Geometry {
  const line = (l: Position[]) => {
    const jumps = l.some((p, i) => i > 0 && Math.abs(p[0] - l[i - 1][0]) > 180);
    return jumps ? (unwrapLine(l.map((p) => [p[0], p[1]] as Pt)) as Position[]) : l;
  };
  switch (g.type) {
    case 'LineString':
      return { ...g, coordinates: line(g.coordinates) };
    case 'MultiLineString':
      return { ...g, coordinates: g.coordinates.map(line) };
    case 'Polygon':
      return { ...g, coordinates: g.coordinates.map(line) };
    case 'MultiPolygon':
      return { ...g, coordinates: g.coordinates.map((poly) => poly.map(line)) };
    default:
      return g;
  }
}

function collectLons(doc: MapStoryDocument): number[] {
  const lons: number[] = [];
  const pt = (p: Pt | null | undefined) => {
    if (p) lons.push(p[0]);
  };
  const line = (l: Pt[] | null | undefined) => l?.forEach(pt);
  const area = (a: Pt[][] | null | undefined) => a?.forEach(line);
  const moves = (ms: StoryMove[]) => ms.forEach((m) => line(m.path));
  for (const f of doc.features) {
    pt(f.at);
    line(f.line);
    area(f.area);
  }
  for (const s of doc.steps) {
    for (const p of Object.values(s.positions)) pt(p.at);
    moves(s.moves);
    s.notes.forEach((n) => pt(n.at));
    for (const b of s.beats) {
      for (const p of Object.values(b.positions)) pt(p.at);
      moves(b.moves);
      b.notes.forEach((n) => pt(n.at));
    }
    for (const st of Object.values(s.features)) {
      pt(st?.at);
      line(st?.line);
      area(st?.area);
    }
  }
  return lons;
}

/** Whether any line or ring of the story jumps more than 180° between two points. */
function hasJump(doc: MapStoryDocument): boolean {
  const jumps = (l: Pt[] | null | undefined) => !!l && l.some((p, i) => i > 0 && Math.abs(p[0] - l[i - 1][0]) > 180);
  if (doc.features.some((f) => jumps(f.line) || f.area?.some(jumps))) return true;
  return doc.steps.some(
    (s) =>
      s.moves.some((m) => jumps(m.path)) ||
      s.beats.some((b) => b.moves.some((m) => jumps(m.path))) ||
      Object.values(s.features).some((st) => jumps(st?.line) || st?.area?.some(jumps)),
  );
}

/**
 * The story with its longitudes unwrapped across the date line (see the
 * module note); the same object when nothing needs it.
 */
export function unwrapStory(doc: MapStoryDocument): MapStoryDocument {
  const lons = collectLons(doc);
  if (lons.length === 0) return doc;
  const cut = cutMeridian(lons);
  if (cut === null && !hasJump(doc)) return doc;

  const shift = (p: Pt): Pt => (cut !== null && p[0] < cut - 1e-9 ? [p[0] + 360, p[1]] : p);
  // Optional fields keep their own null/undefined (the schema tells them apart).
  const shiftOpt = <T extends Pt | null | undefined>(p: T): T => (p ? (shift(p) as T) : p);
  const line = (l: Pt[]) => unwrapLine(l.map(shift));
  const lineOpt = <T extends Pt[] | null | undefined>(l: T): T => (l ? (line(l) as T) : l);
  const areaOpt = <T extends Pt[][] | null | undefined>(a: T): T => (a ? (a.map(line) as T) : a);

  // Each unit's last known longitude, carried through the steps in order.
  const last = new Map<string, number>();
  const placements = (ps: Record<string, Placement>): Record<string, Placement> =>
    Object.fromEntries(
      Object.entries(ps).map(([id, p]) => {
        if (!p.at) return [id, p];
        let at = shift(p.at);
        const prev = last.get(id);
        if (prev !== undefined) at = nearestCopy(at, prev);
        last.set(id, at[0]);
        return [id, { ...p, at }];
      }),
    );
  const moves = (ms: StoryMove[]): StoryMove[] =>
    ms.map((m) => {
      const anchor = m.unit ? last.get(m.unit) : undefined;
      const path = m.path.map(shift);
      return {
        ...m,
        path: unwrapLine(path, anchor),
        continues: m.continues ? { ...m.continues, toward: shift(m.continues.toward) } : m.continues,
      };
    });

  const features = doc.features.map((f) => ({ ...f, at: shiftOpt(f.at), line: lineOpt(f.line), area: areaOpt(f.area) }));
  const steps = doc.steps.map((s) => {
    // Moves start where their units stood before the step's own positions.
    const stepMoves = moves(s.moves);
    const positions = placements(s.positions);
    const beats = s.beats.map((b) => {
      const beatMoves = moves(b.moves);
      return { ...b, moves: beatMoves, positions: placements(b.positions), notes: b.notes.map((n) => ({ ...n, at: shift(n.at) })) };
    });
    return {
      ...s,
      camera: s.camera ? { ...s.camera, center: shift(s.camera.center) } : s.camera,
      positions,
      moves: stepMoves,
      notes: s.notes.map((n) => ({ ...n, at: shift(n.at) })),
      beats,
      features: Object.fromEntries(
        Object.entries(s.features).map(([id, st]) => [
          id,
          st ? { ...st, at: shiftOpt(st.at), line: lineOpt(st.line), area: areaOpt(st.area) } : st,
        ]),
      ),
    };
  });

  return {
    ...doc,
    camera: doc.camera ? { ...doc.camera, center: shift(doc.camera.center) } : doc.camera,
    alt_sites: doc.alt_sites.map((a) => ({ ...a, at: shift(a.at) })),
    features,
    steps,
  };
}
