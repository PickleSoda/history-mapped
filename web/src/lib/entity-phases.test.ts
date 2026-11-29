import { describe, expect, it } from 'vitest';
import {
  chronicleInFrame,
  rankForYear,
  focusYear,
  overlapsFrame,
  phaseAt,
  sidebarFrame,
  spanText,
} from './entity-phases';

const phases = [
  { start_year: 1721, end_year: 1762, title: 'Peter’s heirs', summary: 'a' },
  { start_year: 1762, end_year: 1796, title: 'Catherine', summary: 'b' },
  { start_year: 1801, end_year: 1855, title: 'Alexander and Nicholas', summary: 'c' },
];
const life = { start: 1721, end: 1917 };

describe('phaseAt', () => {
  it('finds the phase covering a year, preferring the one that starts on a shared boundary', () => {
    expect(phaseAt(phases, 1750)).toBe(0);
    expect(phaseAt(phases, 1762)).toBe(1);
    expect(phaseAt(phases, 1798)).toBe(-1);
  });
  it('treats an open end as running to today', () => {
    expect(phaseAt([{ start_year: 1991, end_year: null, title: 't', summary: 's' }], 2020)).toBe(0);
  });
});

describe('sidebarFrame', () => {
  it('uses the covering phase as the window', () => {
    const f = sidebarFrame(phases, life, { kind: 'instant', year: 1770 });
    expect(f).toMatchObject({ kind: 'phase', index: 1, start: 1762, end: 1796 });
  });
  it('falls back to a window around the year, clipped to the life, in a gap', () => {
    const f = sidebarFrame(phases, life, { kind: 'instant', year: 1798 });
    expect(f).toEqual({ kind: 'near', year: 1798, start: 1775, end: 1825 });
    expect(sidebarFrame([], life, { kind: 'instant', year: 1730 })).toMatchObject({ start: 1721, end: 1755 });
    // Snapped to decades: 1733 and 1737 share a window.
    expect(sidebarFrame([], life, { kind: 'instant', year: 1733 })).toEqual({ ...sidebarFrame([], life, { kind: 'instant', year: 1727 }), year: 1733 });
  });
  it('is outside before or after the life', () => {
    expect(sidebarFrame(phases, life, { kind: 'instant', year: 1121 }).kind).toBe('outside');
    expect(sidebarFrame(phases, life, { kind: 'instant', year: 1950 }).kind).toBe('outside');
  });
  it('keeps a window when the life is unknown', () => {
    expect(sidebarFrame([], { start: null, end: null }, { kind: 'instant', year: 1121 })).toMatchObject({
      kind: 'near',
      start: 1095,
      end: 1145,
    });
  });
  it('reads a range by its middle and windows it to the range', () => {
    expect(focusYear({ kind: 'range', start: 1790, end: 1810 })).toBe(1800);
    expect(sidebarFrame([], life, { kind: 'range', start: 1700, end: 1800 })).toMatchObject({
      kind: 'near',
      start: 1721,
      end: 1800,
    });
  });
});

describe('overlapsFrame', () => {
  const f = sidebarFrame(phases, life, { kind: 'instant', year: 1770 });
  it('keeps overlapping and unknown spans', () => {
    expect(overlapsFrame(f, 1768, 1774)).toBe(true);
    expect(overlapsFrame(f, 1700, null)).toBe(false);
    expect(overlapsFrame(f, null, null)).toBe(true);
    expect(overlapsFrame(f, 1850, 1900)).toBe(false);
  });
});

describe('spanText', () => {
  it('formats spans', () => {
    expect(spanText(1991, null)).toMatch(/today/);
    expect(spanText(330, 330)).not.toMatch(/–/);
  });
});

describe('chronicleInFrame', () => {
  const f = sidebarFrame(phases, life, { kind: 'instant', year: 1770 });
  it('goes by the years of the steps involving the entity, not the survey span', () => {
    expect(chronicleInFrame(f, { start_year: 1750, end_year: 2000, entity_years: [1867] })).toBe(false);
    expect(chronicleInFrame(f, { start_year: 1750, end_year: 2000, entity_years: [1771, 1867] })).toBe(true);
  });
  it('falls back to the span when no step year is known', () => {
    expect(chronicleInFrame(f, { start_year: 1760, end_year: 1780, entity_years: [] })).toBe(true);
  });
});

describe('rankForYear', () => {
  const row = (name: string, start: number | null, end: number | null = start) => ({
    name,
    temporal_start: start,
    temporal_end: end,
  });
  // Server order: best first by text, ruler and impact.
  const rows = [
    row('Alexander II rules', 1855, 1881),
    row('Crimean War ends', 1856),
    row('Emancipation', 1861),
    row('Alaska Purchase', 1867),
    row('Turkestan', 1868),
    row('Undated', null),
  ];
  it('puts what is going on at the year first, then the nearest decades', () => {
    expect(rankForYear(rows, 1867, 3).map((r) => r.name)).toEqual([
      'Alexander II rules',
      'Alaska Purchase',
      'Emancipation',
    ]);
  });
  it('keeps the server order among rows equally near', () => {
    expect(rankForYear(rows, 1858, 3).map((r) => r.name)).toEqual([
      'Alexander II rules',
      'Crimean War ends',
      'Emancipation',
    ]);
  });
});
