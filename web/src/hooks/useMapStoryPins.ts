import { useQuery } from '@tanstack/react-query';
import { mapStoryPins } from '@/lib/api/map-stories';

/**
 * Every map story as a pin (GET /map-stories/pins): one small request that the
 * atlas's story pins and the "story maps around this year" list share. Stories
 * change only on a sync, so it stays fresh for a long while.
 */
export function useMapStoryPins(enabled = true) {
  return useQuery({
    // Not in `qk`, which this part doesn't own: the one key for this endpoint.
    queryKey: ['map-stories', 'pins'],
    queryFn: ({ signal }) => mapStoryPins(signal),
    enabled,
    staleTime: 10 * 60_000,
    gcTime: 60 * 60_000,
  });
}
