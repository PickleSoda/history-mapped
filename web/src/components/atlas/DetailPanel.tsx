import { Clock, FileText, MapPin, ScrollText, Sparkles, X } from 'lucide-react';
import type { LucideIcon } from 'lucide-react';
import { useEffect, useMemo, useRef } from 'react';
import type { ReactNode } from 'react';
import { SaveControls } from '@/components/account/SaveControls';
import { EntityImage } from '@/components/atlas/EntityImage';
import { SummaryAtThisTime } from '@/components/atlas/EntityPhases';
import { ExpandButton } from '@/components/atlas/ExpandButton';
import { preloadEntityPage } from '@/components/atlas/FullPage';
import { TypeBadge } from '@/components/atlas/GroupBadge';
import {
  chronicleByRelationship,
  RelationshipTimeline,
} from '@/components/atlas/RelationshipTimeline';
import { StoryButtons } from '@/components/atlas/StoryCard';
import { TalkButton } from '@/components/talk/TalkButton';
import {
  useChronicleNav,
  useEntity,
  useEntityChronicles,
  useFullPage,
  useMapFocus,
  useRankedConnections,
  useSelection,
  useTimeState,
} from '@/hooks';
import { isEmblem, numericYear, primaryImage, temporalText } from '@/lib/entity-format';
import { chronicleInFrame, rankForYear, sidebarFrame } from '@/lib/entity-phases';
import { formatYear } from '@/lib/format';
import { cn } from '@/lib/utils';

/** Relationships the panel lists; the rest are on the full page. */
const PANEL_RELATIONSHIPS = 8;
/** Candidates fetched per window, re-ranked by the timeline year in the
 *  browser so scrubbing inside a phase needs no request. */
const PANEL_CANDIDATES = 24;
/** Chronicle pills the panel shows (the most prominent that fit the time). */
const PANEL_CHRONICLES = 4;

/** A compact icon pill; a button when `onClick` is given, else static text. */
function Pill({
  icon: Icon,
  className,
  onClick,
  title,
  children,
}: {
  icon: LucideIcon;
  className: string;
  onClick?: () => void;
  title?: string;
  children: ReactNode;
}) {
  const cls = cn(
    'inline-flex items-center gap-1 rounded-md px-2 py-1 text-[11px]',
    onClick && 'transition-opacity hover:opacity-80',
    className,
  );
  if (onClick) {
    return (
      <button type="button" onClick={onClick} title={title} className={cls}>
        <Icon size={13} /> {children}
      </button>
    );
  }
  return (
    <span className={cls} title={title}>
      <Icon size={13} /> {children}
    </span>
  );
}

/** Chrome-less detail body — shared by the desktop aside and the mobile sheet.
 *  Reads the selection itself; renders nothing when nothing is selected. */
export function DetailPanelContent() {
  const { sel } = useSelection();
  const { enter } = useChronicleNav();
  const { data: entity, isLoading, isError } = useEntity(sel);
  const { data: chronicles } = useEntityChronicles(sel);
  const { focusGeometries } = useMapFocus();
  const { time, setInstant } = useTimeState();
  const { expand } = useFullPage();

  // What the entity was at the timeline year: the covering phase, a window
  // around the year, or (outside its life) nothing time-bound.
  const frame = useMemo(
    () =>
      sidebarFrame(
        entity?.phases ?? [],
        {
          start: numericYear(entity?.temporal_start ?? null),
          end: numericYear(entity?.temporal_end ?? null),
        },
        time,
      ),
    [entity?.phases, entity?.temporal_start, entity?.temporal_end, time],
  );
  const yearWindow = frame.kind === 'outside' ? null : { start: frame.start, end: frame.end };
  const { data: ranked } = useRankedConnections(entity ? sel : null, yearWindow, PANEL_CANDIDATES);
  // Nothing dated in the window (most bulk rows are undated): the most notable overall.
  const emptyWindow = yearWindow !== null && ranked?.meta.in_window === 0 && ranked.meta.total > 0;
  const { data: overall } = useRankedConnections(
    entity ? sel : null,
    null,
    PANEL_RELATIONSHIPS,
    emptyWindow,
  );
  const shown = emptyWindow ? overall : ranked;
  const shownRows = useMemo(
    () =>
      !shown
        ? []
        : emptyWindow || frame.kind === 'outside'
          ? shown.data.slice(0, PANEL_RELATIONSHIPS)
          : rankForYear(shown.data, frame.year, PANEL_RELATIONSHIPS),
    [shown, emptyWindow, frame],
  );
  const relsLabel =
    frame.kind === 'outside' || emptyWindow
      ? 'Relationships'
      : frame.kind === 'phase'
        ? 'In this period'
        : `Around ${formatYear(frame.year)}`;

  // Chronicles come most prominent first; keep the few touching this time.
  const nearChronicles = useMemo(
    () =>
      (chronicles?.data ?? [])
        .filter((c) => chronicleInFrame(frame, c))
        .slice(0, PANEL_CHRONICLES),
    [chronicles, frame],
  );
  const otherChronicles = (chronicles?.data.length ?? 0) - nearChronicles.length;

  // Frame the entity on the map the first time its detail opens (once per
  // selection — re-renders or a re-fetch must not yank the camera back).
  const focusedRef = useRef<string | null>(null);
  useEffect(() => {
    if (entity?.id && entity.geom != null && focusedRef.current !== entity.id) {
      focusedRef.current = entity.id;
      focusGeometries([entity.geom]);
    }
  }, [entity?.id, entity?.geom, focusGeometries]);

  // relationship id → chronicle (first match wins).
  const relChronicle = useMemo(() => chronicleByRelationship(chronicles?.data), [chronicles]);

  if (!sel) return null;

  const image = entity ? primaryImage(entity.media_refs) : null;

  // The year the date pill jumps the timeline to (entity's start, else end).
  const startYear = entity
    ? (numericYear(entity.temporal_start) ?? numericYear(entity.temporal_end))
    : null;

  return (
    <>
      {isLoading && <p className="px-4 py-3 text-sm text-muted-foreground">Loading…</p>}
      {isError && (
        <p className="px-4 py-3 text-sm text-destructive">Could not load entity.</p>
      )}

      {entity && (
        <>
          {/* Title block */}
          <div className="px-4 pb-4">
            <div className="flex items-center justify-between gap-2">
              <TypeBadge group={entity.entity_group} type={entity.entity_type} />
              <SaveControls type="entity" id={entity.id} compact />
            </div>
            {image && (
              <EntityImage
                key={image.url}
                item={image}
                showCaption={false}
                className="mt-3 rounded-lg"
                imgClassName={isEmblem(image.kind) ? 'max-h-28' : 'max-h-48'}
              />
            )}
            <h2 className="mt-3 font-heading text-xl font-semibold leading-tight">
              {entity.name}
            </h2>
            {entity.can_talk && <TalkButton entityId={entity.id} name={entity.name} className="mt-2.5" />}
            <div className="mt-2.5 flex flex-wrap gap-1.5">
              {temporalText(entity) && (
                <Pill
                  icon={Clock}
                  className="bg-sky-100 text-sky-700 dark:bg-sky-950 dark:text-sky-300"
                  onClick={startYear != null ? () => setInstant(startYear) : undefined}
                  title={startYear != null ? 'Jump the timeline to this date' : undefined}
                >
                  <span className="font-mono">{temporalText(entity)}</span>
                </Pill>
              )}
              {entity.geom != null ? (
                <Pill
                  icon={MapPin}
                  className="bg-emerald-100 text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300"
                  onClick={() => focusGeometries([entity.geom])}
                  title="Focus on map"
                >
                  {entity.location_name ?? 'Show on map'}
                </Pill>
              ) : (
                <Pill
                  icon={MapPin}
                  className="bg-amber-100 text-amber-800 dark:bg-amber-950 dark:text-amber-200"
                >
                  Not placed on map
                </Pill>
              )}
              {entity.impact_score != null && (
                <Pill
                  icon={Sparkles}
                  className="bg-violet-100 text-violet-700 dark:bg-violet-950 dark:text-violet-300"
                  title="Impact score"
                >
                  Impact {entity.impact_score}
                </Pill>
              )}
            </div>

            <StoryButtons stories={entity.map_stories} />

            {/* Chronicles covering this time (the rest are on the full page) */}
            {(nearChronicles.length > 0 || otherChronicles > 0) && (
              <div className="mt-2 flex flex-wrap gap-1.5">
                {nearChronicles.map((c) => (
                  <button
                    key={c.chronicle_id}
                    type="button"
                    onClick={() => enter(c.slug)}
                    className="inline-flex items-center gap-1 rounded-full bg-muted px-2 py-1 text-[11px] hover:bg-muted/70"
                    title="Open this chronicle"
                  >
                    <ScrollText size={12} /> {c.title}
                  </button>
                ))}
                {otherChronicles > 0 && (
                  <button
                    type="button"
                    onClick={expand}
                    onPointerEnter={preloadEntityPage}
                    className="inline-flex items-center rounded-full px-2 py-1 text-[11px] text-muted-foreground hover:bg-muted"
                    title="All its chronicles, on the full page"
                  >
                    +{otherChronicles} more
                  </button>
                )}
              </div>
            )}
          </div>

          {/* Summary: what it is, then what it was at the timeline year */}
          {(entity.summary || entity.significance || entity.phases.length > 0) && (
            <>
              <div className="h-px bg-border" />
              <SummaryAtThisTime
                summary={entity.summary ?? entity.significance}
                phases={entity.phases}
                frame={frame}
                onJump={setInstant}
              />
              {entity.description && (
                <button
                  type="button"
                  onClick={expand}
                  onPointerEnter={preloadEntityPage}
                  className="-mt-2 mb-3 px-4 text-left text-[12px] font-medium text-primary hover:underline"
                >
                  Read the full story
                </button>
              )}
            </>
          )}

          {/* Relationships at this time: the ranked few; all on the full page */}
          {shown && shownRows.length > 0 && (
            <>
              <div className="h-px bg-border" />
              <div className="px-4 py-4">
                <h4 className="mb-3 flex items-center gap-1.5 text-xs font-semibold font-heading text-muted-foreground">
                  {relsLabel}
                  <span className="rounded-full bg-muted px-1.5 py-0.5 font-mono text-[10px]">
                    {emptyWindow || shown.meta.in_window == null
                      ? shown.meta.total
                      : shown.meta.in_window}
                  </span>
                </h4>
                <RelationshipTimeline
                  rels={shownRows}
                  selfId={entity.id}
                  relChronicle={relChronicle}
                />
                {shown.meta.total > shownRows.length && (
                  <button
                    type="button"
                    onClick={expand}
                    onPointerEnter={preloadEntityPage}
                    className="mt-3 text-[12px] font-medium text-primary hover:underline"
                  >
                    See all {shown.meta.total.toLocaleString()} relationships
                  </button>
                )}
              </div>
            </>
          )}

          <div className="mt-auto flex items-center gap-1.5 border-t px-4 py-3 text-[11px] text-muted-foreground">
            <FileText size={13} /> sources
          </div>
        </>
      )}
    </>
  );
}

/** Desktop right aside: chrome + the shared content. */
export function DetailPanel() {
  const { sel, clear } = useSelection();
  const { expand } = useFullPage();
  if (!sel) return null;
  return (
    <aside className="era-surface flex h-full w-[380px] max-w-[90vw] flex-none flex-col overflow-y-auto border-l bg-card">
      <div className="flex items-center justify-between px-3 py-2.5">
        <span className="px-1.5 text-xs font-medium text-muted-foreground">Detail</span>
        <div className="flex items-center gap-1">
          <ExpandButton
            onClick={expand}
            onPointerEnter={preloadEntityPage}
            onFocus={preloadEntityPage}
            title="Open the full page"
          />
          <button
            type="button"
            onClick={clear}
            className="grid size-7 place-items-center rounded-md text-muted-foreground hover:bg-muted"
            aria-label="Close detail"
          >
            <X size={16} />
          </button>
        </div>
      </div>
      <DetailPanelContent />
    </aside>
  );
}
