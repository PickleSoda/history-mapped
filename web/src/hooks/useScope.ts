import { useMemo } from 'react';
import { snapScope } from '@/lib/scope/snap';
import { useEphemeralStore } from '@/stores/ephemeral';
import type { Scope } from '@/types/atlas';
import { useFilters } from './useFilters';
import { useTimeState } from './useTimeState';
import { useViewport } from './useViewport';

/**
 * The query input (spec §3). Reads viewport + time + filters, plus how much of
 * the map the panels / sheet cover, and returns the snapped scope. Memoized on
 * a serialized key so the object is referentially stable — query keys don't
 * thrash when React re-renders for an unrelated reason.
 */
export function useScope(): Scope {
  const { bbox } = useViewport();
  const { time } = useTimeState();
  const { groups, themes } = useFilters();
  const insets = useEphemeralStore((s) => s.mapInsets);

  const key = JSON.stringify({ bbox, time, groups, themes, insets });

  // eslint-disable-next-line react-hooks/exhaustive-deps
  return useMemo(() => snapScope({ bbox, time, groups, themes, insets: insets ?? undefined }), [key]);
}
