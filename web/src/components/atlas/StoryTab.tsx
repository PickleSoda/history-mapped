import { ArrowRight, Play } from 'lucide-react';
import { Link } from 'react-router-dom';
import { StoryKindIcon, storyKindLabel } from '@/components/atlas/StoryCard';
import { useLiveScrub, useStoryNav, useTimeState } from '@/hooks';
import { useMapStoryPins } from '@/hooks/useMapStoryPins';
import { formatYear, instantYear } from '@/lib/format';
import { storiesAround, yearsAway, yearsLabel } from '@/lib/map-story/pins';
import type { StoryPin } from '@/lib/map-story/pins';
import { storiesPath } from '@/lib/site-links';

/** How many stories the list shows around the year. */
const AROUND = 14;

function StoryRow({ story, onPlay }: { story: StoryPin; onPlay: () => void }) {
  return (
    <li>
      <button
        type="button"
        onClick={onPlay}
        className="group flex w-full items-center gap-3 rounded-xl px-2.5 py-2 text-left transition-colors hover:bg-amber-50 dark:hover:bg-amber-950/40"
      >
        <span className="grid size-9 flex-none place-items-center rounded-lg bg-amber-700 text-white shadow-sm">
          <StoryKindIcon kind={story.kind} size={17} />
        </span>
        <span className="min-w-0 flex-1">
          <span className="block truncate text-[13px] font-semibold leading-tight">{story.title}</span>
          <span className="block truncate text-[11px] text-muted-foreground">
            {storyKindLabel(story.kind)} · {yearsLabel(story.period)} · {story.step_count} steps
          </span>
        </span>
        <Play
          size={15}
          aria-hidden
          className="flex-none text-amber-800 opacity-60 transition group-hover:translate-x-0.5 group-hover:opacity-100 dark:text-amber-300"
        />
      </button>
    </li>
  );
}

/**
 * The sidebar's (and the sheet's) Stories tab: the story maps closest to the
 * timeline's year, those it falls inside first. A row plays its story; the
 * same stories stand as pins on the map (StoryPinLayer).
 */
export function StoryTab() {
  const { time } = useTimeState();
  const { liveScrub } = useLiveScrub();
  const { enter } = useStoryNav();
  const { data, isLoading, isError } = useMapStoryPins();
  const year = liveScrub ?? instantYear(time);
  const rows = storiesAround(data ?? [], year, AROUND);
  const now = rows.filter((s) => yearsAway(s, year) === 0);
  const near = rows.filter((s) => yearsAway(s, year) > 0);

  return (
    <div className="px-2 py-3">
      <div className="px-2.5 pb-2">
        <h2 className="text-[15px] font-semibold leading-tight">Story maps around {formatYear(year)}</h2>
        <p className="mt-0.5 text-[12px] text-muted-foreground">
          Voyages, raids, migrations, epidemics and battles, played step by step on the map. Move the timeline to
          find others; the badges on the map are the same stories.
        </p>
      </div>
      {isLoading && <p className="px-2.5 py-4 text-[13px] text-muted-foreground">Loading story maps…</p>}
      {isError && <p className="px-2.5 py-4 text-[13px] text-muted-foreground">The story maps could not be loaded.</p>}
      {now.length > 0 && (
        <section aria-label={`Playing in ${formatYear(year)}`}>
          <p className="px-2.5 pt-1 text-[10px] font-semibold uppercase tracking-wider text-amber-800 dark:text-amber-300">
            Unfolding in {formatYear(year)}
          </p>
          <ul className="mt-1 space-y-0.5">
            {now.map((s) => (
              <StoryRow key={s.slug} story={s} onPlay={() => enter(s.slug)} />
            ))}
          </ul>
        </section>
      )}
      {near.length > 0 && (
        <section aria-label="Closest in time" className="mt-3">
          <p className="px-2.5 pt-1 text-[10px] font-semibold uppercase tracking-wider text-muted-foreground">
            Closest in time
          </p>
          <ul className="mt-1 space-y-0.5">
            {near.map((s) => (
              <StoryRow key={s.slug} story={s} onPlay={() => enter(s.slug)} />
            ))}
          </ul>
        </section>
      )}
      {data && (
        <Link
          to={storiesPath()}
          className="mt-3 flex items-center gap-1.5 px-2.5 text-[13px] font-medium text-amber-800 underline-offset-4 hover:underline dark:text-amber-300"
        >
          All {data.length} story maps <ArrowRight size={14} aria-hidden />
        </Link>
      )}
    </div>
  );
}
