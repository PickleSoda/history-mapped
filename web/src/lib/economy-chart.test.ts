import { describe, expect, it } from 'vitest';
import {
  formatCompact,
  formatDollars,
  formatPeople,
  latestAtOrBefore,
  nearestIndex,
  niceTicks,
  yearTicks,
} from './economy-chart';

describe('niceTicks', () => {
  it('steps from zero past the maximum in round steps', () => {
    expect(niceTicks(38_000)).toEqual([0, 10_000, 20_000, 30_000, 40_000]);
    expect(niceTicks(1_366)).toEqual([0, 500, 1_000, 1_500]);
  });
  it('gives a lone zero for an empty or zero series', () => {
    expect(niceTicks(0)).toEqual([0]);
  });
});

describe('yearTicks', () => {
  it('picks round years inside the span, BCE included', () => {
    expect(yearTicks(1, 2022)).toEqual([500, 1000, 1500, 2000]);
    expect(yearTicks(1820, 2022)).toEqual([1850, 1900, 1950, 2000]);
    expect(yearTicks(-500, 500)).toEqual([-400, -200, 0, 200, 400]);
  });
});

describe('formats', () => {
  it('compacts axis numbers', () => {
    expect(formatCompact(950)).toBe('950');
    expect(formatCompact(1_500)).toBe('1,500');
    expect(formatCompact(20_000)).toBe('20K');
    expect(formatCompact(3_400_000)).toBe('3.4M');
    expect(formatCompact(1_200_000_000)).toBe('1.2B');
  });
  it('writes dollars and people in words a reader expects', () => {
    expect(formatDollars(1366.4)).toBe('$1,366');
    expect(formatPeople(850_000)).toBe('850,000');
    expect(formatPeople(31_250_000)).toBe('31.3 million');
    expect(formatPeople(1_412_000_000)).toBe('1.41 billion');
  });
});

describe('latestAtOrBefore and nearestIndex', () => {
  const points = [
    [1, 956],
    [1280, 1366],
    [1820, 1809],
  ] as const;

  it('finds the latest estimate at or before a year, none before the first', () => {
    expect(latestAtOrBefore(points, 1300)).toEqual([1280, 1366]);
    expect(latestAtOrBefore(points, 1820)).toEqual([1820, 1809]);
    expect(latestAtOrBefore(points, 2026)).toEqual([1820, 1809]);
    expect(latestAtOrBefore(points, -50)).toBeNull();
  });

  it('snaps a year to the nearest point', () => {
    expect(nearestIndex(points, 1500)).toBe(1);
    expect(nearestIndex(points, 1600)).toBe(2);
    expect(nearestIndex(points, -100)).toBe(0);
  });
});
