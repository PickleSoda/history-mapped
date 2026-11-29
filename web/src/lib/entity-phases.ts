/**
 * Which slice of an entity's life the atlas sidebar shows for the timeline:
 * the phase covering the year, else a window around it inside the entity's
 * life, else nothing time-bound (the year is outside its life).
 */
import { numericYear } from '@/lib/entity-format';
import { formatYear } from '@/lib/format';
import type { EntityPhase } from '@/lib/schemas/entity';
import type { TimeState } from '@/types/atlas';

/** Half-width of the window around the year when no phase covers it. */
export const NEAR_YEARS = 25;

/** "Today" for open-ended lives and phases. */
const NOW = new Date().getFullYear();

export type SidebarFrame =
  /** A phase covers the year: show it; relationships and chronicles are
   *  the ones overlapping the phase. */
  | { kind: 'phase'; year: number; phase: EntityPhase; index: number; start: number; end: number }
  /** In the entity's life (or its life is unknown) but in no phase. */
  | { kind: 'near'; year: number; start: number; end: number }
  /** Before or after its life: nothing is time-bound. */
  | { kind: 'outside'; year: number };

/** The year the timeline points at: the instant, or a range's middle. */
export function focusYear(time: TimeState): number {
  return time.kind === 'instant' ? time.year : Math.trunc((time.start + time.end) / 2);
}

/** The phase covering `year`; on a shared boundary year, the one starting then. */
export function phaseAt(phases: EntityPhase[], year: number): number {
  let found = -1;
  phases.forEach((p, i) => {
    if (p.start_year <= year && (p.end_year ?? NOW) >= year) found = i;
  });
  return found;
}

export function sidebarFrame(
  phases: EntityPhase[],
  life: { start: number | null; end: number | null },
  time: TimeState,
): SidebarFrame {
  const year = focusYear(time);
  const index = phaseAt(phases, year);
  if (index >= 0) {
    const phase = phases[index];
    return { kind: 'phase', year, phase, index, start: phase.start_year, end: phase.end_year ?? NOW };
  }

  const lifeStart = life.start ?? phases[0]?.start_year ?? null;
  const lifeEnd = life.end ?? (life.start != null ? NOW : null);
  if (lifeStart != null && (year < lifeStart || (lifeEnd != null && year > lifeEnd))) {
    return { kind: 'outside', year };
  }

  // Around an instant, the window snaps to decades so scrubbing the timeline
  // refetches the list every ten years, not every year.
  const centre = Math.round(year / 10) * 10;
  const [lo, hi] =
    time.kind === 'range' ? [time.start, time.end] : [centre - NEAR_YEARS, centre + NEAR_YEARS];
  return {
    kind: 'near',
    year,
    start: lifeStart != null ? Math.max(lo, lifeStart) : lo,
    end: lifeEnd != null ? Math.min(hi, lifeEnd) : hi,
  };
}

/** Does a [start, end] span (nulls: unknown) overlap the frame's window? Unknown
 *  spans count as overlapping: nothing says they are elsewhere in time. */
export function overlapsFrame(
  frame: SidebarFrame,
  start: number | null,
  end: number | null,
): boolean {
  if (frame.kind === 'outside') return true;
  if (start == null && end == null) return true;
  const s = start ?? end!;
  const e = end ?? start!;
  return s <= frame.end && e >= frame.start;
}

/** Does a chronicle touch the entity inside the frame's window? By the years
 *  of its steps that involve the entity when known (a survey chronicle's own
 *  span, "c. 1750–2000", overlaps nearly everything), else by its span. */
export function chronicleInFrame(
  frame: SidebarFrame,
  c: { start_year: number | null; end_year: number | null; entity_years: number[] },
): boolean {
  if (frame.kind === 'outside') return true;
  if (c.entity_years.length > 0) {
    return c.entity_years.some((y) => y >= frame.start && y <= frame.end);
  }
  return overlapsFrame(frame, c.start_year, c.end_year);
}

/**
 * The `limit` rows to show for the timeline year, from a window's candidates
 * (best first by the server: has a text, ruler/capital, the other end's
 * impact). Rows going on at the year come first, then the nearest by decade;
 * the server's order breaks ties. Undated rows keep their place at the end.
 */
export function rankForYear<
  T extends { temporal_start: number | string | null; temporal_end: number | string | null },
>(rows: T[], year: number, limit: number): T[] {
  const keyed = rows.map((row, index) => {
    const start = numericYear(row.temporal_start);
    const end = numericYear(row.temporal_end) ?? start;
    if (start == null || end == null) return { row, index, active: false, bucket: Infinity };
    const active = start <= year && year <= end;
    const distance = active ? 0 : Math.min(Math.abs(start - year), Math.abs(end - year));
    return { row, index, active, bucket: Math.floor(distance / 10) };
  });
  keyed.sort(
    (a, b) =>
      Number(b.active) - Number(a.active) || a.bucket - b.bucket || a.index - b.index,
  );
  return keyed.slice(0, limit).map((k) => k.row);
}

/** "1762 – 1796", "1991 – today", "330". */
export function spanText(start: number, end: number | null): string {
  if (end === start) return formatYear(start);
  return `${formatYear(start)} – ${end == null ? 'today' : formatYear(end)}`;
}
