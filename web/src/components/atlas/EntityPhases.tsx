import { ChevronLeft, ChevronRight } from 'lucide-react';
import { spanText } from '@/lib/entity-phases';
import type { SidebarFrame } from '@/lib/entity-phases';
import { formatYear } from '@/lib/format';
import type { EntityPhase } from '@/lib/schemas/entity';
import { cn } from '@/lib/utils';

const STEP =
  'grid size-6 place-items-center rounded-md text-muted-foreground hover:bg-muted disabled:opacity-30 disabled:hover:bg-transparent';

/** The sidebar's summary: what the entity is, then what it was at the
 *  timeline year (the covering phase, stepped with ‹ ›), or, before or after
 *  its life, the list of its phases to jump to. */
export function SummaryAtThisTime({
  summary,
  phases,
  frame,
  onJump,
}: {
  summary: string | null;
  phases: EntityPhase[];
  frame: SidebarFrame;
  /** Move the timeline to a year (a phase's start). */
  onJump: (year: number) => void;
}) {
  if (!summary && phases.length === 0) return null;
  return (
    <div className="px-4 py-4">
      <h4 className="mb-2 text-xs font-semibold font-heading text-muted-foreground">Summary</h4>
      {summary && <p className="text-[13px] leading-relaxed text-foreground/90">{summary}</p>}

      {frame.kind === 'phase' && (
        <div className="mt-3 rounded-lg border bg-muted/30 px-3 py-2.5">
          <div className="flex items-center gap-2">
            <span className="text-[11px] font-medium text-muted-foreground">
              In {formatYear(frame.year)}
            </span>
            <span className="ml-auto flex items-center">
              <button
                type="button"
                className={STEP}
                disabled={frame.index === 0}
                onClick={() => onJump(phases[frame.index - 1].start_year)}
                aria-label="Earlier phase"
                title="Earlier phase"
              >
                <ChevronLeft size={14} />
              </button>
              <span className="font-mono text-[10px] text-muted-foreground">
                {frame.index + 1}/{phases.length}
              </span>
              <button
                type="button"
                className={STEP}
                disabled={frame.index === phases.length - 1}
                onClick={() => onJump(phases[frame.index + 1].start_year)}
                aria-label="Later phase"
                title="Later phase"
              >
                <ChevronRight size={14} />
              </button>
            </span>
          </div>
          <p className="mt-0.5 font-heading text-[14px] font-semibold leading-snug">
            {frame.phase.title}
          </p>
          <p className="font-mono text-[10px] text-muted-foreground">
            {spanText(frame.phase.start_year, frame.phase.end_year)}
          </p>
          <p className="mt-1.5 text-[13px] leading-relaxed text-foreground/90">
            {frame.phase.summary}
          </p>
        </div>
      )}

      {frame.kind !== 'phase' && phases.length > 0 && (
        <PhaseIndex phases={phases} onJump={onJump} className="mt-3" />
      )}
    </div>
  );
}

/** Compact list of phase titles; each moves the timeline to the phase. */
function PhaseIndex({
  phases,
  onJump,
  className,
}: {
  phases: EntityPhase[];
  onJump: (year: number) => void;
  className?: string;
}) {
  return (
    <div className={className}>
      <p className="mb-1 text-[11px] font-medium text-muted-foreground">Through time</p>
      <ul className="space-y-0.5">
        {phases.map((p) => (
          <li key={p.start_year}>
            <button
              type="button"
              onClick={() => onJump(p.start_year)}
              className="flex w-full items-baseline gap-2 rounded-md px-1.5 py-1 text-left hover:bg-muted/60"
              title="Move the timeline to this phase"
            >
              <span className="w-[112px] flex-none whitespace-nowrap font-mono text-[10px] text-muted-foreground">
                {spanText(p.start_year, p.end_year)}
              </span>
              <span className="min-w-0 flex-1 text-[12px] leading-snug">{p.title}</span>
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}

/** Every phase in full, as a vertical timeline (the entity page). */
export function PhaseTimeline({ phases }: { phases: EntityPhase[] }) {
  return (
    <ol className="relative max-w-[72ch] space-y-6 pl-6">
      <span aria-hidden className="absolute bottom-2 left-[7px] top-2 w-px bg-border" />
      {phases.map((p) => (
        <li key={p.start_year} className="relative">
          <span
            aria-hidden
            className={cn('absolute -left-[22px] top-[7px] size-2.5 rounded-full border-2 border-card bg-primary')}
          />
          <p className="font-mono text-[11px] text-muted-foreground">
            {spanText(p.start_year, p.end_year)}
          </p>
          <h3 className="font-heading text-[16px] font-semibold leading-snug">{p.title}</h3>
          <p className="mt-1 text-[15px] leading-[1.7] text-foreground/90">{p.summary}</p>
        </li>
      ))}
    </ol>
  );
}
