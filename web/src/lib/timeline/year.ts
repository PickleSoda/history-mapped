/**
 * timescope-specific year conversion. timescope callbacks hand back
 * `@kikuchan/decimal` values whose `.number()` is a position on the axis,
 * not a year: the axis is linear from DEEP_PIVOT (10,000 BCE) to the present
 * and logarithmic before it, so the deep past is an overview rather than a
 * year-by-year scroll. Convert with `yearToAxis` / `axisToYear`. BCE/CE
 * *formatting* is NOT here — use `formatYear` from `@/lib/format`.
 */

/** Minimal shape of the decimal value timescope passes to time callbacks. */
export type DecimalLike = { number(): number };

/** The earliest year the timeline reaches: the first stone tools, about 3 million years ago. */
export const YEAR_MIN = -3_000_000;
/** The latest year the timeline reaches. */
export const YEAR_MAX = 2050;

/** Where the axis turns from linear (later) to logarithmic (earlier). */
export const DEEP_PIVOT = -10_000;
/** Axis units for each tenfold step back before DEEP_PIVOT (10,000 → 100,000 → 1,000,000 years BCE). */
export const DECADE_AXIS = 1000;

/** A year as a position on the axis: itself from DEEP_PIVOT on, log-compressed before it. */
export function yearToAxis(year: number): number {
  if (year >= DEEP_PIVOT) return year;
  return DEEP_PIVOT - DECADE_AXIS * Math.log10(year / DEEP_PIVOT);
}

/** The inverse of `yearToAxis` (not rounded). */
export function axisToYear(axis: number): number {
  if (axis >= DEEP_PIVOT) return axis;
  return DEEP_PIVOT * 10 ** ((DEEP_PIVOT - axis) / DECADE_AXIS);
}

/**
 * Hard limits for how far the timeline can pan/scrub, as axis positions:
 * passed to timescope as `timeRange`.
 */
export const AXIS_MIN = yearToAxis(YEAR_MIN);
export const AXIS_MAX = yearToAxis(YEAR_MAX);

/**
 * A year rounded to what the deep past can say: before DEEP_PIVOT, two
 * significant figures (46,416 BCE → 46,000 BCE; 2,612,000 BCE → 2,600,000 BCE);
 * from DEEP_PIVOT on, the whole year.
 */
export function snapYear(year: number): number {
  const y = Math.round(year);
  if (y >= DEEP_PIVOT) return y;
  const step = 10 ** (Math.floor(Math.log10(-y)) - 1);
  return Math.round(y / step) * step;
}

/**
 * A timescope time value (Decimal | number | null), read as an axis position,
 * → the snapped year there, or null for null/NaN/Infinity inputs.
 */
export function toYear(v: DecimalLike | number | null): number | null {
  if (v == null) return null;
  const n = typeof v === 'number' ? v : v.number();
  return Number.isFinite(n) ? snapYear(axisToYear(n)) : null;
}

/**
 * A tick label on the axis: the deep past compact (250k BCE, 2.6M BCE) so the
 * log-spaced ticks don't run together; other years as `formatYear` writes them.
 */
export function axisLabel(year: number, format: (y: number) => string): string {
  if (year > DEEP_PIVOT) return format(year);
  const a = -year;
  return a >= 1_000_000 ? `${+(a / 1_000_000).toFixed(1)}M BCE` : `${+(a / 1000).toFixed(a < 100_000 ? 1 : 0)}k BCE`;
}

/** Clamp a year into the supported window. */
export function clampYear(year: number, min = YEAR_MIN, max = YEAR_MAX): number {
  return Math.max(min, Math.min(max, year));
}
