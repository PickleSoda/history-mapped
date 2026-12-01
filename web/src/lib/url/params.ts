/**
 * nuqs parsers — the typed URL schema (spec §2): bbox, t, g, q, sel, chron,
 * step, story, sstep, full, view, base, ct, tab.
 *
 * Each search param has a parser here. Hooks in `@/hooks` consume these so that
 * a component subscribing to `sel` is not woken when `bbox` changes. History
 * mode (push vs replace) is set per-hook at the call site, not here.
 */
import {
  createParser,
  parseAsArrayOf,
  parseAsInteger,
  parseAsString,
  parseAsStringEnum,
  parseAsStringLiteral,
} from 'nuqs';
import { ENTITY_GROUPS } from '@/types/atlas';
import type { Bbox, TimeState } from '@/types/atlas';
import { parseBbox, parseTime, serializeBbox, serializeTime } from './serialize';

/** bbox = "w,s,e,n" */
export const parseAsBbox = createParser<Bbox>({
  parse: parseBbox,
  serialize: serializeBbox,
});

/** t = "-490" (instant) or "-490..-480" (range) */
export const parseAsTime = createParser<TimeState>({
  parse: parseTime,
  serialize: serializeTime,
});

/** g = "polity,event" — empty/absent means "all groups". */
export const parseAsGroups = parseAsArrayOf(
  parseAsStringEnum([...ENTITY_GROUPS]),
  ',',
);

/** th = "trade" — theme tag slugs; the map and the list show only entities
 *  tagged with one of them. Empty/absent means every theme. */
export const parseAsThemes = parseAsArrayOf(parseAsString, ',');

/** sel, chron — type-prefixed id / chronicle id. */
export const parseAsSelection = parseAsString;
export const parseAsChronicle = parseAsString;

/** q = the search word kept as a filter on the map and the list. */
export const parseAsSearchFilter = parseAsString;

/** step = chronicle step index. */
export const parseAsStep = parseAsInteger;

/** story = map-story slug; sstep = its step index. */
export const parseAsStory = parseAsString;
export const parseAsStoryStep = parseAsInteger;

/**
 * full = "1" — the selected entity (or active chronicle) is expanded into its
 * full page. Absent = collapsed; with `withDefault(false)` + nuqs' default
 * clear-on-default, setting false removes the key.
 */
export const parseAsFull = createParser<boolean>({
  parse: (v) => (v === '1' || v === 'true' ? true : v === '0' || v === 'false' ? false : null),
  serialize: (v) => (v ? '1' : '0'),
}).withDefault(false);

/** ct = "medieval,china" — Chronicles-tab tag filter (tag slugs). */
export const parseAsChronicleTags = parseAsArrayOf(parseAsString, ',');

/** The tabs of the atlas sidebar / sheet list. */
export const BROWSE_TABS = ['stories', 'entities', 'chronicles', 'today'] as const;
export type BrowseTab = (typeof BROWSE_TABS)[number];

/** tab = "chronicles" | "today" — the sidebar / sheet list tab (absent: entities). */
export const parseAsBrowseTab = parseAsStringLiteral(BROWSE_TABS);

/** view = "map" | "globe" */
export const parseAsView = parseAsStringLiteral(['map', 'globe'] as const);

/** base = "woodblock" | "historical" | "railway" — the OHM basemap style. */
export const parseAsBasemap = parseAsStringLiteral(['woodblock', 'historical', 'railway'] as const);
