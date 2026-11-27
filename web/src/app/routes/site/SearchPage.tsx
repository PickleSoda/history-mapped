import { ScrollText, Search } from 'lucide-react';
import { useState } from 'react';
import type { FormEvent } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { STORY_SEARCH_MIN, useEntitySearch, useStorySearch } from '@/hooks';
import { useDocumentMeta } from '@/lib/document-meta';
import type { ChronicleSummary } from '@/lib/schemas/chronicle';
import { chronicleAtlasHref, chroniclePagePath, searchAtlasHref } from '@/lib/site-links';
import { BrowseSection, BrowseShell, CardSkeletons, GlobeLink, Notice } from '../browse/browse-kit';
import { plainText, yearRangeLabel } from '../browse/browse-model';
import { EntityCard, StoryMapCard } from '../browse/cards';

/** How many of each kind the page lists. */
const STORIES = 9;
const CHRONICLES = 12;
const ENTITIES = 12;

/** The search box: a GET form, so it works before the app's script runs. */
export function SiteSearchForm({
  initial = '',
  onSearch,
  autoFocus = false,
  className,
}: {
  initial?: string;
  onSearch: (word: string) => void;
  autoFocus?: boolean;
  className?: string;
}) {
  const [word, setWord] = useState(initial);
  // A new word in the URL (back, forward, a link) retypes the box.
  const [seen, setSeen] = useState(initial);
  if (seen !== initial) {
    setSeen(initial);
    setWord(initial);
  }
  const submit = (e: FormEvent) => {
    e.preventDefault();
    onSearch(word);
  };
  return (
    <form role="search" action="/search" method="get" onSubmit={submit} className={className}>
      <label className="flex h-11 items-center gap-2.5 rounded-xl border bg-card px-3.5 shadow-xs focus-within:ring-2 focus-within:ring-ring/40">
        <Search size={17} className="flex-none text-muted-foreground" aria-hidden />
        <span className="sr-only">Search the atlas</span>
        <input
          name="q"
          type="search"
          value={word}
          onChange={(e) => setWord(e.target.value)}
          placeholder="A battle, a war, a person, a place…"
          autoFocus={autoFocus}
          enterKeyHint="search"
          className="h-full min-w-0 flex-1 bg-transparent text-base outline-none placeholder:text-muted-foreground"
        />
        <button
          type="submit"
          className="flex-none rounded-lg bg-primary px-3 py-1.5 text-[13px] font-medium text-primary-foreground hover:bg-primary/85"
        >
          Search
        </button>
      </label>
    </form>
  );
}

/** One chronicle found by a search: where the word comes up, and a link to that step. */
function ChronicleResult({ chronicle: c, word }: { chronicle: ChronicleSummary; word: string }) {
  const range = yearRangeLabel(c.start_year, c.end_year);
  const steps = c.search_match?.steps ?? 0;
  const first = c.search_match?.first_step ?? null;
  const blurb = plainText(c.description, 200);
  return (
    <li className="py-4 first:pt-0">
      <div className="flex flex-wrap items-center gap-x-2 gap-y-1 text-[11px] text-muted-foreground">
        <ScrollText size={13} aria-hidden />
        <span className="font-semibold tracking-wider uppercase">Chronicle</span>
        {range && <span className="font-mono">{range}</span>}
        {c.entry_count != null && c.entry_count > 0 && <span>{c.entry_count} steps</span>}
      </div>
      <Link
        to={chroniclePagePath(c.slug)}
        className="mt-1 block font-heading text-lg leading-snug font-semibold tracking-tight hover:underline"
      >
        {c.title}
      </Link>
      {blurb && <p className="mt-1 line-clamp-2 text-sm text-muted-foreground">{blurb}</p>}
      <div className="mt-2 flex flex-wrap items-center gap-x-4 gap-y-1 text-[13px]">
        {steps > 0 && first != null && (
          <Link to={chroniclePagePath(c.slug, first)} className="font-medium text-primary hover:underline">
            {steps === 1 ? 'One step mentions' : `${steps} steps mention`} “{word}”. Read the first
          </Link>
        )}
        <GlobeLink to={chronicleAtlasHref(c.slug)} label="Play on the globe" className="text-[13px]" />
      </div>
    </li>
  );
}

/**
 * `/search?q=`: the map stories, chronicles and entities that match a word,
 * best first. Stories and chronicles match what they tell as well as their
 * titles ("stalingrad" finds the chronicles of the Second World War), so a
 * reader can find the narrative for an event, not only its entity page.
 */
export function SearchPage() {
  const [params, setParams] = useSearchParams();
  const word = (params.get('q') ?? '').trim();
  const searching = word.length >= STORY_SEARCH_MIN;
  useDocumentMeta({
    title: word ? `Search: ${word}` : 'Search',
    description: 'Search History Mapped for map stories, chronicles, people, places and events.',
  });

  const found = useStorySearch(searching ? word : '', { stories: STORIES, chronicles: CHRONICLES });
  const entities = useEntitySearch(searching ? word : '', []);
  const entityRows = (searching ? (entities.data?.data ?? []) : []).slice(0, ENTITIES);
  const entityTotal = searching ? (entities.data?.meta.total ?? 0) : 0;
  const loading = searching && (found.isFetching || entities.isFetching);
  const nothing =
    searching &&
    !loading &&
    !found.isError &&
    found.stories.length === 0 &&
    found.chronicles.length === 0 &&
    entityRows.length === 0;

  const onSearch = (next: string) => {
    const q = next.trim();
    setParams(q ? { q } : {});
  };

  return (
    <BrowseShell>
      <header className="max-w-3xl">
        <h1 className="font-heading text-4xl font-semibold tracking-tight sm:text-5xl">Search</h1>
        <p className="mt-3 text-lg text-muted-foreground">
          Find the map stories and chronicles that tell of an event, and the people, places and events of the
          atlas.
        </p>
        <SiteSearchForm initial={word} onSearch={onSearch} autoFocus={!word} className="mt-6" />
      </header>

      {word && !searching && (
        <div className="mt-8">
          <Notice title="Type at least two letters." />
        </div>
      )}
      {nothing && (
        <div className="mt-8">
          <Notice title={`Nothing matches “${word}”.`}>
            Try another spelling, a shorter word, or the name of a place or a person.
          </Notice>
        </div>
      )}
      {found.isError && (
        <div className="mt-8">
          <Notice title="Could not search the stories and chronicles.">Try again in a moment.</Notice>
        </div>
      )}

      {searching && (
        <div className="mt-6">
          {loading && found.stories.length === 0 && found.chronicles.length === 0 && entityRows.length === 0 && (
            <CardSkeletons count={6} />
          )}

          {found.stories.length > 0 && (
            <BrowseSection
              id="search-stories"
              title="Map stories"
              count={found.storyTotal}
              lede="Step-by-step maps that play on the globe."
            >
              <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                {found.stories.map((s) => (
                  <StoryMapCard key={s.id} story={s} />
                ))}
              </div>
            </BrowseSection>
          )}

          {found.chronicles.length > 0 && (
            <BrowseSection
              id="search-chronicles"
              title="Chronicles"
              count={found.chronicleTotal}
              lede="Narratives told step by step. The ones that mention it most come first."
            >
              <ul className="divide-y">
                {found.chronicles.map((c) => (
                  <ChronicleResult key={c.chronicle_id} chronicle={c} word={word} />
                ))}
              </ul>
            </BrowseSection>
          )}

          {entityRows.length > 0 && (
            <BrowseSection
              id="search-entities"
              title="People, places and events"
              count={entityTotal}
              action={<GlobeLink to={searchAtlasHref(word)} label={`Show every match on the globe`} />}
            >
              <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                {entityRows.map((e) => (
                  <EntityCard key={e.id} entity={e} />
                ))}
              </div>
            </BrowseSection>
          )}
        </div>
      )}
    </BrowseShell>
  );
}
