import { keepPreviousData, useQuery } from '@tanstack/react-query';
import { chronicleList, mapStoryList } from '@/lib/api';

/** The shortest word searched for: one letter matches most titles. */
export const STORY_SEARCH_MIN = 2;

interface StorySearchLimits {
  /** Map stories to fetch (at most 100). */
  stories?: number;
  /** Chronicles to fetch (at most 100). */
  chronicles?: number;
}

/**
 * Map stories and chronicles matching a search word, best first: title (or
 * subject) matches, then the ones whose steps tell most of it. A chronicle
 * row carries `search_match` (how many steps match, and the first) so a
 * result can open at the step that names the word. For the command palette
 * and the site's search page; idle under STORY_SEARCH_MIN characters.
 */
export function useStorySearch(q: string, { stories = 4, chronicles = 4 }: StorySearchLimits = {}) {
  const term = q.trim();
  const enabled = term.length >= STORY_SEARCH_MIN;

  const storyQuery = useQuery({
    queryKey: ['story-search', 'stories', term, stories] as const,
    queryFn: ({ signal }) =>
      mapStoryList({ search: term, sort: 'relevance', perPage: stories }, signal),
    enabled,
    placeholderData: keepPreviousData,
    staleTime: 5 * 60_000,
  });
  const chronicleQuery = useQuery({
    queryKey: ['story-search', 'chronicles', term, chronicles] as const,
    queryFn: ({ signal }) =>
      chronicleList({ search: term, sort: 'relevance', perPage: chronicles }, signal),
    enabled,
    placeholderData: keepPreviousData,
    staleTime: 5 * 60_000,
  });

  return {
    stories: enabled ? (storyQuery.data?.data ?? []) : [],
    storyTotal: enabled ? (storyQuery.data?.meta.total ?? 0) : 0,
    chronicles: enabled ? (chronicleQuery.data?.data ?? []) : [],
    chronicleTotal: enabled ? (chronicleQuery.data?.meta.total ?? 0) : 0,
    isFetching: storyQuery.isFetching || chronicleQuery.isFetching,
    isError: storyQuery.isError || chronicleQuery.isError,
  };
}
