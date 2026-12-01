import { Clock, ExternalLink, ImageIcon, MapPin, Play, ScrollText } from 'lucide-react';
import { useMemo, useState } from 'react';
import type { ReactNode } from 'react';
import { SaveControls } from '@/components/account/SaveControls';
import { SuggestEditButton } from '@/components/account/SuggestEdit';
import { AttributeValue } from '@/components/atlas/AttributeValue';
import type { AttributeEntities } from '@/components/atlas/AttributeValue';
import { EconomySection } from '@/components/atlas/EconomySection';
import { EntityImage, MediaCreditLine } from '@/components/atlas/EntityImage';
import { PhaseTimeline } from '@/components/atlas/EntityPhases';
import { TypeBadge } from '@/components/atlas/GroupBadge';
import { PageLink, usePageNav } from '@/components/atlas/link-mode';
import {
  ImpactMeter,
  PageFrame,
  PageSkeleton,
  PageTitle,
  Section,
  Stat,
  StatGrid,
  usePageVariant,
} from '@/components/atlas/page-kit';
import type { PageVariant } from '@/components/atlas/page-kit';
import {
  chronicleByRelationship,
  RelationshipTimeline,
} from '@/components/atlas/RelationshipTimeline';
import { paragraphs, storyKindLabel } from '@/components/atlas/StoryCard';
import { PageTagPills } from '@/components/atlas/TagPills';
import { RelationGraph } from '@/components/graph';
import { TalkButton } from '@/components/talk/TalkButton';
import {
  useEntity,
  useEntityChronicles,
  useEntityConnections,
  useEntityGraph,
  useEntityTimeline,
  useMapStory,
} from '@/hooks';
import {
  attributeRows,
  citationRows,
  dateText,
  humanise,
  isEmblem,
  mediaItems,
  mediaKindLabel,
  primaryImage,
  numericYear,
  spanText,
} from '@/lib/entity-format';
import { formatYear } from '@/lib/format';
import { GROUPS } from '@/lib/groups';
import { globeHref } from '@/lib/page-nav';
import { VERIFICATION_STATUSES } from '@/lib/schemas/entity';
import type {
  ConfidenceLevel,
  EntityDetail,
  EntityTimelineEntry,
  VerificationStatus,
} from '@/lib/schemas/entity';
import { listText } from '@/lib/text-diff';
import { cn } from '@/lib/utils';

export type { PageVariant } from '@/components/atlas/page-kit';

// ── Small building blocks ──────────────────────────────────────────────────

const CONFIDENCE_BARS: Record<ConfidenceLevel, number> = { high: 3, medium: 2, low: 1, unresolved: 0 };

/** Confidence as a three-bar signal, explained by its label. */
function ConfidenceSignal({ level, notes }: { level: ConfidenceLevel | null; notes: string | null }) {
  const bars = level ? CONFIDENCE_BARS[level] : 0;
  return (
    <span className="flex items-center gap-2" title={notes ?? undefined}>
      <span aria-hidden className="flex items-end gap-0.5">
        {[1, 2, 3].map((b) => (
          <span
            key={b}
            className={cn('w-1 rounded-sm', b <= bars ? 'bg-foreground/80' : 'bg-border')}
            style={{ height: 4 + b * 3 }}
          />
        ))}
      </span>
      <span className="capitalize">{level ?? 'Not rated'}</span>
    </span>
  );
}

/** Verification as a four-rung ladder, draft → expert. */
function VerificationLadder({ status }: { status: VerificationStatus | null }) {
  const rung = status ? VERIFICATION_STATUSES.indexOf(status) : -1;
  return (
    <span className="flex items-center gap-2">
      <span aria-hidden className="flex gap-0.5">
        {VERIFICATION_STATUSES.map((s, i) => (
          <span key={s} className={cn('size-1.5 rounded-full', i <= rung ? 'bg-foreground/80' : 'bg-border')} />
        ))}
      </span>
      <span>{status ? humanise(status) : 'Unknown'}</span>
    </span>
  );
}

// ── Content sections ───────────────────────────────────────────────────────

function DatesLine({ entity }: { entity: EntityDetail }) {
  const start = dateText(entity.temporal_start);
  const end = dateText(entity.temporal_end);
  const text =
    entity.temporal_display_range ??
    (start && end ? `${start} – ${end}` : (start ?? end ?? entity.era_label));
  if (!text) return null;
  const raw = [entity.date_raw && `Source: “${entity.date_raw}”`, entity.date_confidence && `Date confidence: ${entity.date_confidence}`]
    .filter(Boolean)
    .join(' · ');
  return (
    <span className="inline-flex items-center gap-1.5">
      <Clock size={14} className="flex-none" />
      <span
        title={raw || undefined}
        className={cn('font-mono text-[12.5px]', raw && 'cursor-help underline decoration-dotted underline-offset-4')}
      >
        {text}
      </span>
      {raw && <span className="sr-only">({raw})</span>}
    </span>
  );
}

function Hero({ entity }: { entity: EntityDetail }) {
  const g = GROUPS[entity.entity_group];
  const { showOnMap } = usePageNav();
  const alt = entity.alternative_names.filter((n) => n !== entity.name);
  // The suggestion edits the raw alias rows (which may include the name itself).
  const aliasTarget = {
    targetType: 'entity',
    targetId: entity.id,
    field: 'aliases',
    fieldLabel: 'Other names',
    targetLabel: entity.name,
    currentText: listText(entity.alternative_names),
  } as const;
  const startYear = numericYear(entity.temporal_start) ?? numericYear(entity.temporal_end);
  const span = spanText(entity.temporal_start, entity.temporal_end);
  const image = primaryImage(entity.media_refs);

  return (
    <header className="pt-8">
      <TypeBadge group={entity.entity_group} type={entity.entity_type} />
      <div className="flex items-start gap-2">
        <PageTitle className="min-w-0 flex-1">{entity.name}</PageTitle>
        <SuggestEditButton
          compact
          className="mt-6 md:mt-8"
          targetType="entity"
          targetId={entity.id}
          field="name"
          fieldLabel="Name"
          targetLabel={entity.name}
          currentText={entity.name}
        />
      </div>
      {alt.length > 0 ? (
        <p className="mt-2.5 font-heading text-[15px] italic text-muted-foreground">
          <span className="not-italic text-[11px] font-sans font-semibold uppercase tracking-wider">
            Also known as
          </span>{' '}
          {alt.slice(0, 8).join(' · ')}
          {alt.length > 8 && ` · +${alt.length - 8}`}
          <SuggestEditButton compact className="ml-1 align-middle not-italic" {...aliasTarget} />
        </p>
      ) : (
        <SuggestEditButton className="mt-2 -ml-1.5" label="Add other names" {...aliasTarget} />
      )}

      {entity.can_talk && <TalkButton entityId={entity.id} name={entity.name} className="mt-4" />}

      <div className="mt-5 flex flex-wrap items-center gap-x-5 gap-y-2 text-[13px] text-foreground/80">
        <DatesLine entity={entity} />
        {startYear != null && (
          <PageLink
            intent={{ kind: 'map', entityId: entity.id, year: startYear }}
            onOpen={() => showOnMap(entity.id, { year: startYear })}
            className="text-[12px] text-muted-foreground underline-offset-4 hover:text-foreground hover:underline"
          >
            View the map in {formatYear(startYear)}
          </PageLink>
        )}
        {entity.geom != null ? (
          <PageLink
            intent={{ kind: 'map', entityId: entity.id, year: startYear }}
            onOpen={() => showOnMap(entity.id, { geom: entity.geom, yearHint: startYear })}
            className="inline-flex items-center gap-1.5 underline-offset-4 hover:underline"
            title="Show on the map"
          >
            <MapPin size={14} style={{ color: g.color }} />
            {entity.location_name ?? 'Show on map'}
          </PageLink>
        ) : (
          entity.location_name && (
            <span className="inline-flex items-center gap-1.5">
              <MapPin size={14} className="text-muted-foreground" />
              {entity.location_name}
              <span className="text-[11px] text-muted-foreground">(not placed on the map)</span>
            </span>
          )
        )}
        {entity.wikidata_id && (
          <a
            href={`https://www.wikidata.org/wiki/${entity.wikidata_id}`}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-1 font-mono text-[12px] text-muted-foreground underline-offset-4 hover:text-foreground hover:underline"
          >
            Wikidata {entity.wikidata_id} <ExternalLink size={12} />
          </a>
        )}
      </div>

      {image && (
        <EntityImage
          key={image.url}
          item={image}
          className="mt-6"
          imgClassName={isEmblem(image.kind) ? 'max-h-44' : 'max-h-[420px]'}
        />
      )}

      {/* Stats block — the Civilopedia ledger. */}
      <StatGrid>
        <Stat label="Began">{dateText(entity.temporal_start) ?? '—'}</Stat>
        <Stat label="Ended">{dateText(entity.temporal_end) ?? '—'}</Stat>
        <Stat label="Span">{span ?? '—'}</Stat>
        <Stat label="Impact">
          {entity.impact_score != null ? <ImpactMeter value={entity.impact_score} color={g.color} /> : '—'}
        </Stat>
        <Stat label="Confidence">
          <ConfidenceSignal level={entity.confidence} notes={entity.confidence_notes} />
        </Stat>
        <Stat label="Verification">
          <VerificationLadder status={entity.verification_status} />
        </Stat>
      </StatGrid>
    </header>
  );
}

/** Suggest-edit trigger for one of the entity's prose fields. */
function ProseEdit({
  entity,
  field,
  fieldLabel,
  label,
}: {
  entity: EntityDetail;
  field: 'summary' | 'significance' | 'description';
  fieldLabel: string;
  label?: string;
}) {
  return (
    <SuggestEditButton
      targetType="entity"
      targetId={entity.id}
      field={field}
      fieldLabel={fieldLabel}
      targetLabel={entity.name}
      currentText={entity[field] ?? ''}
      label={label}
    />
  );
}

function Prose({ entity }: { entity: EntityDetail }) {
  const g = GROUPS[entity.entity_group];
  const site = usePageVariant() === 'site';

  // Neither written yet: one quiet row instead of two empty sections.
  if (!entity.summary && !entity.significance) {
    return (
      <div className="mt-10 flex flex-wrap items-center gap-x-3 gap-y-1.5 rounded-xl border border-dashed px-4 py-3 text-[13px] text-muted-foreground">
        <span className="mr-auto">No summary or significance written yet.</span>
        <ProseEdit entity={entity} field="summary" fieldLabel="Summary" label="Suggest a summary" />
        <ProseEdit entity={entity} field="significance" fieldLabel="Significance" label="Suggest the significance" />
      </div>
    );
  }

  return (
    <div className={cn('mt-10 grid gap-8', !site && 'lg:grid-cols-[minmax(0,3fr)_minmax(0,2fr)]')}>
      <Section
        title="Summary"
        className="mt-0"
        aside={
          <ProseEdit
            entity={entity}
            field="summary"
            fieldLabel="Summary"
            label={entity.summary ? undefined : 'Suggest a summary'}
          />
        }
      >
        {entity.summary ? (
          <p className="font-heading text-[19px] leading-[1.6] text-foreground/90 [font-variation-settings:'SOFT'_50]">
            {entity.summary}
          </p>
        ) : (
          <p className="text-[13px] text-muted-foreground">No summary yet.</p>
        )}
      </Section>
      <Section
        title="Significance"
        className="mt-0"
        aside={
          <ProseEdit
            entity={entity}
            field="significance"
            fieldLabel="Significance"
            label={entity.significance ? undefined : 'Suggest the significance'}
          />
        }
      >
        {entity.significance ? (
          <blockquote
            className="border-l-[3px] pl-4 text-[15px] leading-relaxed text-foreground/85"
            style={{ borderColor: g.color }}
          >
            {entity.significance}
          </blockquote>
        ) : (
          <p className="text-[13px] text-muted-foreground">No significance noted yet.</p>
        )}
      </Section>
    </div>
  );
}

/** The long description, in full. */
function About({ entity }: { entity: EntityDetail }) {
  const paras = paragraphs(entity.description);
  if (paras.length === 0) return null;
  return (
    <Section
      title="About"
      aside={<ProseEdit entity={entity} field="description" fieldLabel="Description" />}
    >
      <div className="max-w-[72ch] space-y-4 text-[15px] leading-[1.7] text-foreground/90">
        {paras.map((para, i) => (
          <p key={i}>{para}</p>
        ))}
      </div>
    </Section>
  );
}

/** A battle map's steps as the battle's detailed timeline; each opens the player there. */
function StorySteps({ slug }: { slug: string }) {
  const { data } = useMapStory(slug);
  const { openStory } = usePageNav();
  const doc = data?.document;
  if (!doc) return <p className="text-[13px] text-muted-foreground">Loading…</p>;
  return (
    <ol className="relative space-y-1 border-l pl-5">
      {doc.steps.map((step, i) => (
        <li key={step.id}>
          <PageLink
            intent={{ kind: 'story', slug, step: i }}
            onOpen={() => openStory(slug, i)}
            className="group -ml-1 w-full rounded-lg px-2 py-2 text-left hover:bg-muted/60"
          >
            <span className="absolute -left-[5px] mt-1.5 size-2.5 rounded-full border-2 border-background bg-amber-700" />
            <span className="flex items-baseline gap-2">
              <span className="font-mono text-[11px] text-muted-foreground">{step.time ?? `Step ${i + 1}`}</span>
              <span className="text-[14px] font-semibold group-hover:underline">{step.title}</span>
            </span>
            <span className="mt-0.5 line-clamp-3 block text-[13px] leading-relaxed text-foreground/75">
              {step.narrative}
            </span>
          </PageLink>
        </li>
      ))}
    </ol>
  );
}

function BattleMaps({ entity }: { entity: EntityDetail }) {
  const { openStory } = usePageNav();
  if (entity.map_stories.length === 0) return null;
  return (
    <>
      {entity.map_stories.map((s) => (
        <Section
          key={s.id}
          title={s.kind === 'campaign' ? 'How the campaign unfolded' : 'How the battle unfolded'}
          count={s.step_count ?? undefined}
          aside={
            <PageLink
              intent={{ kind: 'story', slug: s.slug }}
              onOpen={() => openStory(s.slug)}
              className="inline-flex items-center gap-1.5 rounded-lg bg-amber-700 px-3 py-1.5 text-[12px] font-semibold text-white shadow-sm hover:bg-amber-800"
            >
              <Play size={13} /> Play the {storyKindLabel(s.kind).toLowerCase()}
            </PageLink>
          }
        >
          <StorySteps slug={s.slug} />
        </Section>
      ))}
    </>
  );
}

function GraphSection({ entity, variant }: { entity: EntityDetail; variant: PageVariant }) {
  const [hops, setHops] = useState<1 | 2>(1);
  const { data, isLoading, isError, isFetching } = useEntityGraph(entity.id, { depth: hops });
  const { openEntity } = usePageNav();
  const label = `Relation graph of ${entity.name}`;
  return (
    <Section
      title="Connections"
      count={data ? data.edges.length : undefined}
      aside={
        <div className="flex items-center gap-0.5 rounded-lg bg-muted p-0.5" role="group" aria-label="Graph depth">
          {([1, 2] as const).map((h) => (
            <button
              key={h}
              type="button"
              aria-pressed={hops === h}
              onClick={() => setHops(h)}
              className={cn(
                'h-6 rounded-md px-2 text-[11px] font-medium transition-colors',
                hops === h ? 'bg-card text-foreground shadow-sm' : 'text-muted-foreground hover:text-foreground',
              )}
            >
              {h} hop{h === 2 ? 's' : ''}
            </button>
          ))}
        </div>
      }
    >
      <p className="-mt-2 mb-3 text-[12px] text-muted-foreground">
        Click an entity to see how it relates to {entity.name}; expand it to follow its own relations.
        {isFetching && !isLoading && ' Loading…'}
      </p>
      {isError && <p className="text-[13px] text-destructive">Could not load the relation graph.</p>}
      {isLoading && (
        <div
          className="grid animate-pulse place-items-center rounded-xl border bg-muted/40 text-[12px] text-muted-foreground motion-reduce:animate-none"
          style={{ height: variant === 'sheet' ? '52dvh' : 'min(64vh, 560px)' }}
        >
          Gathering relations…
        </div>
      )}
      {data && data.nodes.length <= 1 && (
        <p className="text-[13px] text-muted-foreground">No relations recorded yet.</p>
      )}
      {data && data.nodes.length > 1 && (
        <RelationGraph
          nodes={data.nodes}
          edges={data.edges}
          rootId={data.root}
          truncated={data.truncated}
          height={variant === 'sheet' ? '52dvh' : undefined}
          label={label}
          onOpen={openEntity}
        />
      )}
    </Section>
  );
}

const NO_ATTRIBUTE_ENTITIES: AttributeEntities = {};

function AttributesAndTags({ entity }: { entity: EntityDetail }) {
  const rows = useMemo(() => attributeRows(entity.attributes), [entity.attributes]);
  const { openEntity } = usePageNav();
  if (rows.length === 0 && entity.tags.length === 0) return null;
  return (
    <Section title={rows.length > 0 ? 'Attributes' : 'Tags'} count={rows.length || undefined}>
      {rows.length > 0 && (
        <dl className="grid gap-x-8 sm:grid-cols-2">
          {rows.map((r) => (
            <div key={r.key} className="flex gap-4 border-b border-dashed py-2 text-[13px]">
              <dt className="w-2/5 flex-none text-muted-foreground">{r.label}</dt>
              <dd className="min-w-0 flex-1 break-words">
                <AttributeValue
                  row={r}
                  entities={entity.attribute_entities ?? NO_ATTRIBUTE_ENTITIES}
                  openEntity={openEntity}
                />
              </dd>
            </div>
          ))}
        </dl>
      )}
      <PageTagPills slugs={entity.tags} className={cn(rows.length > 0 && 'mt-4')} />
    </Section>
  );
}

function Chronicles({ id }: { id: string }) {
  const { data } = useEntityChronicles(id);
  const { openChronicle } = usePageNav();
  if (!data || data.data.length === 0) return null;
  return (
    <Section title="In chronicles" count={data.data.length}>
      <div className="flex flex-wrap gap-2">
        {data.data.map((c) => (
          <PageLink
            key={c.chronicle_id}
            intent={{ kind: 'chronicle', slug: c.slug }}
            onOpen={() => openChronicle(c.slug)}
            className="inline-flex items-center gap-1.5 rounded-full border bg-card px-3 py-1.5 text-[12px] shadow-xs transition-colors hover:bg-muted"
            title="Open this chronicle"
          >
            <ScrollText size={13} className="text-muted-foreground" />
            <span className="font-heading">{c.title}</span>
          </PageLink>
        ))}
      </div>
    </Section>
  );
}

function entryYears(e: EntityTimelineEntry): string | null {
  if (e.start_year == null && e.end_year == null) return null;
  if (e.start_year != null && e.end_year != null && e.end_year !== e.start_year) {
    return `${formatYear(e.start_year)} – ${formatYear(e.end_year)}`;
  }
  return formatYear((e.start_year ?? e.end_year) as number);
}

const TIMELINE_PAGE = 40;

function TimelineEntries({ id }: { id: string }) {
  const { data, isLoading } = useEntityTimeline(id);
  const { openEntity } = usePageNav();
  const [all, setAll] = useState(false);
  const entries = data?.data ?? [];
  const shown = all ? entries : entries.slice(0, TIMELINE_PAGE);
  return (
    <Section title="Timeline" count={data ? entries.length : undefined}>
      {isLoading && <p className="text-[13px] text-muted-foreground">Loading…</p>}
      {data && entries.length === 0 && (
        <p className="text-[13px] text-muted-foreground">No timeline entries.</p>
      )}
      {shown.length > 0 && (
        <ol className="relative space-y-4 pl-5">
          <span aria-hidden className="absolute bottom-2 left-2 top-2 w-px bg-border" />
          {shown.map((e) => (
            <li key={e.id} className="relative">
              <span
                aria-hidden
                className="absolute -left-[15px] top-1.5 size-2.5 rounded-full border-2 border-background bg-muted-foreground/60"
              />
              <div className="flex flex-wrap items-center gap-2">
                {entryYears(e) && (
                  <span className="font-mono text-[10px] text-muted-foreground">{entryYears(e)}</span>
                )}
                {e.relationship_type && (
                  <span className="font-mono text-[10px] uppercase tracking-wide text-muted-foreground">
                    {e.relationship_type.replace(/_/g, ' ')}
                  </span>
                )}
                {e.entry_kind && e.entry_kind !== 'relationship' && (
                  <span className="rounded-full bg-muted px-1.5 py-px text-[10px] capitalize text-muted-foreground">
                    {humanise(e.entry_kind)}
                  </span>
                )}
              </div>
              {e.related_entity_id ? (
                <PageLink
                  intent={{ kind: 'entity', id: e.related_entity_id }}
                  onOpen={() => openEntity(e.related_entity_id as string)}
                  className="mt-0.5 text-left text-[13px] font-medium underline-offset-4 hover:underline"
                >
                  {e.title ?? e.related_entity_name}
                </PageLink>
              ) : (
                e.title && <p className="mt-0.5 text-[13px] font-medium">{e.title}</p>
              )}
              {e.description && (
                <p className="mt-0.5 text-[12px] leading-snug text-foreground/70">{e.description}</p>
              )}
            </li>
          ))}
        </ol>
      )}
      {entries.length > TIMELINE_PAGE && (
        <button
          type="button"
          onClick={() => setAll((v) => !v)}
          className="mt-4 text-[12px] text-muted-foreground underline-offset-4 hover:text-foreground hover:underline"
        >
          {all ? 'Show fewer' : `Show all ${entries.length}`}
        </button>
      )}
    </Section>
  );
}

function SourcesAndMedia({ entity }: { entity: EntityDetail }) {
  const rows = citationRows(entity.source_citations);
  // The lead image is already in the hero, with its credit.
  const lead = primaryImage(entity.media_refs)?.url;
  const media = mediaItems(entity.media_refs).filter((m) => m.url !== lead);
  return (
    <Section title="Sources & media" count={rows.length + media.length || undefined}>
      {rows.length === 0 && media.length === 0 && (
        <p className="text-[13px] text-muted-foreground">No sources recorded.</p>
      )}
      {rows.length > 0 && (
        <dl className="divide-y divide-dashed rounded-xl border bg-card px-4 text-[13px]">
          {rows.map((r, i) => (
            <div key={`${r.label}-${i}`} className="flex flex-col gap-0.5 py-2.5 sm:flex-row sm:gap-4">
              <dt className="flex-none text-muted-foreground sm:w-44">{r.label}</dt>
              <dd className="min-w-0 flex-1 break-words font-mono text-[12px]">
                {r.href ? (
                  <a
                    href={r.href}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-1 underline decoration-border underline-offset-4 hover:decoration-foreground"
                  >
                    {r.value} <ExternalLink size={11} className="flex-none" />
                  </a>
                ) : (
                  r.value
                )}
              </dd>
            </div>
          ))}
        </dl>
      )}
      {media.length > 0 && (
        <ul className="mt-4 grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-4">
          {media.map((m) => (
            <li key={m.url} className="overflow-hidden rounded-lg border bg-card">
              <a
                href={m.credit?.pageUrl ?? m.url}
                target="_blank"
                rel="noopener noreferrer"
                className="group block"
              >
                {m.isImage ? (
                  <img
                    src={m.url}
                    alt={m.caption ?? mediaKindLabel(m.kind) ?? ''}
                    loading="lazy"
                    className={cn(
                      'aspect-[4/3] w-full transition-opacity group-hover:opacity-90',
                      isEmblem(m.kind) || m.kind === 'map' || m.kind === 'plan'
                        ? 'bg-muted/30 object-contain p-2'
                        : 'object-cover',
                    )}
                  />
                ) : (
                  <span className="grid aspect-[4/3] place-items-center text-muted-foreground">
                    <ImageIcon size={22} />
                  </span>
                )}
              </a>
              <div className="space-y-0.5 px-2 py-1.5">
                <p className="truncate text-[11px] text-foreground/80">
                  {mediaKindLabel(m.kind) ?? m.caption ?? new URL(m.url).hostname}
                </p>
                {m.credit && <MediaCreditLine item={m} className="line-clamp-2 block text-[10px]" />}
              </div>
            </li>
          ))}
        </ul>
      )}
    </Section>
  );
}

// ── The page ───────────────────────────────────────────────────────────────

/**
 * The full entity page: everything the API knows about one entity, as a
 * scrollable document with a sticky header. Rendered by the desktop page host
 * (slides up over the map), by the mobile sheet at its full snap and by the
 * standalone site route (`variant="site"`, under a site-mode
 * `LinkModeProvider`, which turns its links into site navigation). Takes the
 * id as a prop (not from the URL) so the host can keep it on screen while the
 * page slides away after Close.
 */
export function EntityPage({
  id,
  variant = 'page',
  lead,
}: {
  id: string;
  variant?: PageVariant;
  /** Site only: the breadcrumb shown in the sticky header. */
  lead?: ReactNode;
}) {
  const { data: entity, isLoading, isError } = useEntity(id);
  const { data: connections } = useEntityConnections(id);
  const { data: chronicles } = useEntityChronicles(id);
  const nav = usePageNav();
  const relChronicle = useMemo(() => chronicleByRelationship(chronicles?.data), [chronicles]);
  const g = entity ? GROUPS[entity.entity_group] : null;

  return (
    <PageFrame
      variant={variant}
      name={entity?.name ?? null}
      accent={g?.color}
      wash={g?.soft}
      resetKey={id}
      onCollapse={() => nav.collapse()}
      onClose={() => nav.close('entity')}
      globeHref={globeHref({ kind: 'entity', id })}
      lead={lead}
      actions={entity && <SaveControls type="entity" id={entity.id} compact={variant !== 'page'} />}
    >
      {isLoading && <PageSkeleton />}
      {isError && <p className="pt-8 text-sm text-destructive">Could not load this entity.</p>}

      {entity && (
        <>
          <Hero entity={entity} />
          <Prose entity={entity} />
          {entity.phases.length > 0 && (
            <Section title="Through time" count={entity.phases.length}>
              <PhaseTimeline phases={entity.phases} />
            </Section>
          )}
          <About entity={entity} />
          {/* Country series hang on states (and a few island states typed as cities). */}
          {(entity.entity_type === 'political_entity' || entity.entity_type === 'city') && (
            <EconomySection id={entity.id} />
          )}
          <BattleMaps entity={entity} />
          <GraphSection entity={entity} variant={variant} />
          <AttributesAndTags entity={entity} />
          <Chronicles id={entity.id} />
          <div className={cn('grid gap-x-12', variant !== 'site' && 'xl:grid-cols-2')}>
            <Section title="Relationships" count={connections?.data.length}>
              {connections && connections.data.length > 0 ? (
                <RelationshipTimeline
                  rels={connections.data}
                  selfId={entity.id}
                  relChronicle={relChronicle}
                />
              ) : (
                <p className="text-[13px] text-muted-foreground">
                  {connections ? 'No relationships recorded.' : 'Loading…'}
                </p>
              )}
            </Section>
            <TimelineEntries id={entity.id} />
          </div>
          <SourcesAndMedia entity={entity} />
        </>
      )}
    </PageFrame>
  );
}
