import { Clock, Filter, MapPin, Search, Sparkles, Tags, X } from 'lucide-react';
import { useEffect, useState } from 'react';
import { GroupDot, TypeBadge } from '@/components/atlas/GroupBadge';
import {
  useEntityList,
  useFilters,
  usePrefetchEntity,
  useSearchFilter,
  useSelection,
  useTags,
  useTimeState,
} from '@/hooks';
import { formatTime, formatYear } from '@/lib/format';
import { GROUPS, GROUP_ORDER } from '@/lib/groups';
import type { EntitySummary } from '@/lib/schemas/entity';
import { cn } from '@/lib/utils';
import { useEphemeralStore } from '@/stores/ephemeral';

/** Group filter chips — wired to the URL `g` param via useFilters. */
function FilterChips() {
  const { isActive, toggle } = useFilters();
  return (
    <div className="flex flex-wrap gap-1.5">
      {GROUP_ORDER.map((g) => {
        const on = isActive(g);
        const m = GROUPS[g];
        return (
          <button
            key={g}
            type="button"
            onClick={() => toggle(g)}
            className="inline-flex items-center gap-1.5 rounded-full border px-2.5 py-1 text-xs font-medium transition-colors"
            style={
              on
                ? { background: m.soft, color: m.color, borderColor: 'transparent' }
                : { color: 'var(--muted-foreground)' }
            }
          >
            <span className="size-[7px] rounded-full" style={{ background: m.color }} />
            {m.label}
          </button>
        );
      })}
    </div>
  );
}

/**
 * Theme filter — wired to the URL `th` param via useFilters. Themes are tags
 * that cut across groups (Trade & Economy holds mines, companies and crashes),
 * so this narrows the map and the list on top of the group chips.
 */
function ThemeSelect() {
  const { themes, setTheme } = useFilters();
  const { tags } = useTags();
  const options = tags.filter((t) => t.facet === 'theme' && (t.entity_count > 0 || themes.includes(t.slug)));
  if (options.length === 0) return null;
  const value = themes[0] ?? '';
  return (
    <label className="flex items-center gap-2 text-xs text-muted-foreground">
      <Tags size={12} className="flex-none" />
      <span className="flex-none">Theme</span>
      <select
        value={value}
        onChange={(e) => setTheme(e.target.value || null)}
        className={cn(
          'h-7 min-w-0 flex-1 rounded-full border bg-card px-2.5 text-xs outline-none focus:ring-2 focus:ring-ring/40',
          value ? 'font-medium text-foreground' : 'text-muted-foreground',
        )}
      >
        <option value="">Every theme</option>
        {options.map((t) => (
          <option key={t.slug} value={t.slug}>
            {t.name}
          </option>
        ))}
      </select>
    </label>
  );
}

/** Three-bar prominence indicator from an impact score (0–100). */
function Prominence({ score }: { score: number | null }) {
  const tier = score == null ? 0 : score < 34 ? 1 : score < 67 ? 2 : 3;
  return (
    <span className="flex items-end gap-0.5" title="Prominence in this period & scope">
      {[0, 1, 2].map((i) => (
        <i
          key={i}
          className="w-[3px] rounded-sm"
          style={{
            height: 4 + i * 3,
            background: i < tier ? 'var(--foreground)' : 'var(--border)',
          }}
        />
      ))}
    </span>
  );
}

/** Number → "490 BCE"; date string → returned as-is; null → null. */
function yearText(v: number | string | null): string | null {
  if (v == null) return null;
  return typeof v === 'number' ? formatYear(v) : v;
}

function spanLabel(e: EntitySummary): string {
  if (e.temporal_display_range) return e.temporal_display_range;
  if (e.era_label) return e.era_label;
  const s = yearText(e.temporal_start);
  const end = yearText(e.temporal_end);
  if (s && end) return `${s} – ${end}`;
  return s ?? end ?? '—';
}

function ListRow({ e }: { e: EntitySummary }) {
  const { sel, select } = useSelection();
  const prefetch = usePrefetchEntity();
  // List <-> map hover (D5). A per-row selector, so a hover change re-renders
  // only the rows it enters and leaves, not the whole list.
  const setHover = useEphemeralStore((s) => s.setHover);
  const hovered = useEphemeralStore((s) => s.hoverId === e.id);
  // A row that unmounts under the pointer (list refetch, tab switch) gets no
  // mouseleave; drop its hover so the map highlight does not stick.
  useEffect(
    () => () => {
      if (useEphemeralStore.getState().hoverId === e.id) setHover(null);
    },
    [e.id, setHover],
  );
  return (
    <button
      type="button"
      onClick={() => select(e.id)}
      onMouseEnter={() => {
        prefetch(e.id);
        setHover(e.id);
      }}
      onMouseLeave={() => setHover(null)}
      className={`flex w-full items-center gap-2.5 rounded-md px-2 py-2 text-left transition-colors ${
        sel === e.id ? 'bg-muted' : hovered ? 'bg-muted/60' : 'hover:bg-muted/60'
      }`}
    >
      <GroupDot group={e.entity_group} />
      <span className="min-w-0 flex-1">
        <span className="block truncate text-sm font-medium">{e.name}</span>
        <span className="mt-1 flex items-center gap-2">
          <TypeBadge group={e.entity_group} type={e.entity_type} />
          <span className="truncate font-mono text-[11px] text-muted-foreground">
            {spanLabel(e)}
          </span>
        </span>
      </span>
      <Prominence score={e.impact_score} />
    </button>
  );
}

/**
 * "Notable here" entities tab — ranked list with filter chips and scope note.
 * With a search word kept as a filter, the list is its matches instead:
 * anywhere and at any time, most prominent first.
 */
export function BrowseTab() {
  const { q, clear } = useSearchFilter();
  const { data, isLoading, isError } = useEntityList({ sort: 'impact', search: q ?? undefined });
  const { time } = useTimeState();
  const [filter, setFilter] = useState('');

  const items = (data?.data ?? []).filter((e) =>
    e.name.toLowerCase().includes(filter.toLowerCase()),
  );

  return (
    <div className="flex flex-col">
      <div className="space-y-3 p-4">
        <div className="relative">
          <Search
            size={14}
            className="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground"
          />
          <input
            value={filter}
            onChange={(e) => setFilter(e.target.value)}
            placeholder={q ? 'Filter these matches…' : 'Filter within view…'}
            className="h-9 w-full rounded-lg border bg-card pl-8 pr-3 text-[13px] outline-none placeholder:text-muted-foreground focus:ring-2 focus:ring-ring/40"
          />
        </div>
        <FilterChips />
        <ThemeSelect />
        {q ? (
          <div className="flex items-center gap-1.5 text-[11px] text-muted-foreground">
            <span className="inline-flex min-w-0 items-center gap-1 rounded-full bg-primary/10 py-0.5 pl-2 pr-1 text-foreground">
              <Filter size={11} className="flex-none" />
              <span className="truncate">“{q}”</span>
              <button
                type="button"
                onClick={() => void clear()}
                aria-label="Clear the search filter"
                className="grid size-4 flex-none place-items-center rounded-full hover:bg-muted"
              >
                <X size={11} />
              </button>
            </span>
            <span className="flex-none">any time · anywhere</span>
          </div>
        ) : (
          <div className="flex items-center gap-1.5 text-[11px] text-muted-foreground">
            <Clock size={12} /> {formatTime(time)}
            <span className="opacity-50">·</span>
            <MapPin size={12} /> current view
          </div>
        )}
      </div>

      <div className="h-px bg-border" />

      <div className="flex items-center justify-between px-4 py-2.5">
        <span className="flex items-center gap-1.5 text-xs font-medium text-muted-foreground">
          <Sparkles size={13} /> {q ? 'Matches' : 'Notable here'}
        </span>
        {data && (
          <span className="font-mono text-[11px] text-muted-foreground">
            {q
              ? `${data.meta.total.toLocaleString()}${data.meta.total_capped ? '+' : ''}`
              : `top ${Math.min(items.length, data.meta.per_page)}`}
          </span>
        )}
      </div>

      {isLoading && <p className="px-4 py-2 text-sm text-muted-foreground">Loading…</p>}
      {isError && (
        <p className="px-4 py-2 text-sm text-destructive">Could not load entities.</p>
      )}

      {q && data && items.length === 0 && (
        <p className="px-4 py-2 text-sm text-muted-foreground">Nothing matches “{q}”.</p>
      )}

      <div className="space-y-0.5 px-2 pb-3">
        {items.map((e) => (
          <ListRow key={e.id} e={e} />
        ))}
      </div>
    </div>
  );
}
