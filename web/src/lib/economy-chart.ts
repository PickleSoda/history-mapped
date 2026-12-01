/** Scales, ticks and number formats for the entity page's economy charts. */

export type Point = readonly [year: number, value: number];

/** Round axis ticks from 0 to at least `max` (1, 2, 2.5 or 5 × 10^n steps). */
export function niceTicks(max: number, count = 4): number[] {
  if (!(max > 0)) return [0];
  const raw = max / count;
  const mag = 10 ** Math.floor(Math.log10(raw));
  const step = [1, 2, 2.5, 5, 10].map((m) => m * mag).find((s) => s >= raw) ?? 10 * mag;
  const ticks: number[] = [];
  for (let v = 0; v < max + step * 0.999; v += step) ticks.push(Math.round(v * 1e6) / 1e6);
  return ticks;
}

/** About `count` round years between `min` and `max` (inclusive of neither end). */
export function yearTicks(min: number, max: number, count = 5): number[] {
  const span = max - min;
  if (span <= 0) return [min];
  const raw = span / count;
  const mag = 10 ** Math.floor(Math.log10(raw));
  const step = [1, 2, 2.5, 5, 10].map((m) => m * mag).find((s) => s >= raw) ?? 10 * mag;
  const out: number[] = [];
  for (let y = Math.ceil(min / step) * step; y <= max; y += step) out.push(y);
  return out;
}

/** 950 · 1,200 · 12K · 3.4M · 1.2B (axis ticks: one style per axis). */
export function formatCompact(v: number): string {
  const a = Math.abs(v);
  if (a >= 1e9) return `${+(v / 1e9).toFixed(1)}B`;
  if (a >= 1e6) return `${+(v / 1e6).toFixed(1)}M`;
  if (a >= 1e4) return `${+(v / 1e3).toFixed(0)}K`;
  return Math.round(v).toLocaleString('en-US');
}

/** $1,366 (GDP per person, 2011 dollars). */
export function formatDollars(v: number): string {
  return `$${Math.round(v).toLocaleString('en-US')}`;
}

/** 850,000 people · 31.3 million · 1.41 billion. */
export function formatPeople(v: number): string {
  if (v >= 1e9) return `${+(v / 1e9).toFixed(2)} billion`;
  if (v >= 1e6) return `${+(v / 1e6).toFixed(1)} million`;
  return Math.round(v).toLocaleString('en-US');
}

/** The latest point at or before `year`; null before the first one. */
export function latestAtOrBefore(points: readonly Point[], year: number): Point | null {
  let found: Point | null = null;
  for (const p of points) {
    if (p[0] > year) break;
    found = p;
  }
  return found;
}

/** Index of the point whose year is nearest `year` (points sorted by year). */
export function nearestIndex(points: readonly Point[], year: number): number {
  let best = 0;
  for (let i = 1; i < points.length; i++) {
    if (Math.abs(points[i]![0] - year) < Math.abs(points[best]![0] - year)) best = i;
  }
  return best;
}
