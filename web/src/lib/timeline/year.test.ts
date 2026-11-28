import { describe, it, expect } from 'vitest';
import { formatYear } from '@/lib/format';
import {
  AXIS_MAX,
  AXIS_MIN,
  axisLabel,
  DECADE_AXIS,
  DEEP_PIVOT,
  YEAR_MAX,
  YEAR_MIN,
  axisToYear,
  clampYear,
  snapYear,
  toYear,
  yearToAxis,
} from './year';

describe('toYear', () => {
  it('passes through an integer year', () => expect(toYear(753)).toBe(753));
  it('passes through a negative (BCE) year', () => expect(toYear(-753)).toBe(-753));
  it('rounds a fractional value', () => expect(toYear(-489.6)).toBe(-490));
  it('returns null for null', () => expect(toYear(null)).toBeNull());
  it('unwraps a Decimal-like via .number()', () =>
    expect(toYear({ number: () => -321.4 })).toBe(-321));
  it('reads an axis position before 10,000 BCE as a log year', () => {
    expect(toYear(DEEP_PIVOT - DECADE_AXIS)).toBe(-100_000);
    expect(toYear(DEEP_PIVOT - 2 * DECADE_AXIS)).toBe(-1_000_000);
  });
});

describe('the axis warp', () => {
  it('is the identity from 10,000 BCE to the present', () => {
    for (const y of [DEEP_PIVOT, -3000, 0, 1066, YEAR_MAX]) expect(yearToAxis(y)).toBe(y);
  });

  it('gives each tenfold step back the same width', () => {
    expect(yearToAxis(-100_000)).toBeCloseTo(DEEP_PIVOT - DECADE_AXIS);
    expect(yearToAxis(-1_000_000)).toBeCloseTo(DEEP_PIVOT - 2 * DECADE_AXIS);
  });

  it('round-trips and keeps the order of years', () => {
    for (const y of [-2_600_000, -70_000, -12_500, -10_001]) expect(axisToYear(yearToAxis(y))).toBeCloseTo(y, 3);
    expect(yearToAxis(-70_000)).toBeLessThan(yearToAxis(-12_000));
  });

  it('spans the first stone tools to the present', () => {
    expect(AXIS_MIN).toBeCloseTo(yearToAxis(YEAR_MIN));
    expect(AXIS_MAX).toBe(YEAR_MAX);
    expect(axisToYear(AXIS_MIN)).toBeCloseTo(YEAR_MIN, 0);
  });
});

describe('snapYear', () => {
  it('keeps every year from 10,000 BCE on', () => {
    expect(snapYear(-9999)).toBe(-9999);
    expect(snapYear(-10_000)).toBe(-10_000);
    expect(snapYear(1492.4)).toBe(1492);
  });

  it('rounds the deep past to two significant figures', () => {
    expect(snapYear(-46_416)).toBe(-46_000);
    expect(snapYear(-215_443)).toBe(-220_000);
    expect(snapYear(-2_612_000)).toBe(-2_600_000);
    expect(snapYear(-10_400)).toBe(-10_000);
  });
});

describe('clampYear', () => {
  it('clamps below the floor', () => expect(clampYear(-9_999_999)).toBe(YEAR_MIN));
  it('clamps above the ceiling', () => expect(clampYear(99999)).toBe(YEAR_MAX));
  it('passes a year inside the window', () => expect(clampYear(476)).toBe(476));
  it('passes a deep-past year', () => expect(clampYear(-70_000)).toBe(-70_000));
});

describe('formatYear in the deep past', () => {
  it('groups digits and names millions', () => {
    expect(formatYear(-753)).toBe('753 BCE');
    expect(formatYear(-46_000)).toBe('46,000 BCE');
    expect(formatYear(-2_600_000)).toBe('2.6 million BCE');
    expect(formatYear(-3_000_000)).toBe('3 million BCE');
  });
});

describe('axisLabel', () => {
  it('writes the deep past compact and leaves later years to the formatter', () => {
    expect(axisLabel(-250_000, formatYear)).toBe('250k BCE');
    expect(axisLabel(-46_000, formatYear)).toBe('46k BCE');
    expect(axisLabel(-12_500, formatYear)).toBe('12.5k BCE');
    expect(axisLabel(-10_000, formatYear)).toBe('10k BCE');
    expect(axisLabel(-2_600_000, formatYear)).toBe('2.6M BCE');
    expect(axisLabel(-9_960, formatYear)).toBe('9960 BCE');
    expect(axisLabel(1066, formatYear)).toBe('1066 CE');
  });
});
