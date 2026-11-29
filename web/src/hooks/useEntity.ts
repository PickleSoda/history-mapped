import { useQuery } from '@tanstack/react-query';
import { entity, entityConnections, entityRelationshipsRanked } from '@/lib/api';
import type { YearWindow } from '@/lib/api';
import { qk } from '@/lib/query/queryKeys';

/** Detail-panel payload for the selected entity. `staleTime: Infinity` — an
 *  entity's history does not change once loaded. */
export function useEntity(id: string | null) {
  return useQuery({
    queryKey: qk.entity(id ?? '∅'),
    queryFn: ({ signal }) => entity(id as string, signal),
    enabled: id !== null,
    staleTime: Infinity,
  });
}

/** Related-entities list. Lazy: only enabled when the panel section needs it. */
export function useEntityConnections(id: string | null, enabled = true) {
  return useQuery({
    queryKey: qk.connections(id ?? '∅'),
    queryFn: ({ signal }) => entityConnections(id as string, signal),
    enabled: id !== null && enabled,
    staleTime: Infinity,
  });
}

/** The best `limit` relationships in a year window (the sidebar's "at this
 *  time" list). The window is part of the key, so scrubbing the timeline into
 *  another phase fetches that phase's slice; the previous slice stays on screen
 *  meanwhile. */
export function useRankedConnections(
  id: string | null,
  window: YearWindow,
  limit = 8,
  enabled = true,
) {
  return useQuery({
    queryKey: qk.connectionsRanked(id ?? '∅', window?.start ?? null, window?.end ?? null, limit),
    queryFn: ({ signal }) => entityRelationshipsRanked(id as string, window, limit, signal),
    enabled: id !== null && enabled,
    staleTime: Infinity,
    // Keep the previous window's slice while the next loads, but only for the
    // same entity: another entity's rows must never show under this title.
    placeholderData: (previous, previousQuery) =>
      previousQuery?.queryKey[1] === id ? previous : undefined,
  });
}
