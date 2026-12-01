import { useQuery } from '@tanstack/react-query';
import { entityEconomy } from '@/lib/api';

/** A country's GDP per person and population series (GET /entities/{id}/economy). */
export function useEntityEconomy(id: string | null) {
  return useQuery({
    queryKey: ['entity', id ?? '∅', 'economy'] as const,
    queryFn: ({ signal }) => entityEconomy(id as string, signal),
    enabled: id !== null,
    staleTime: Infinity,
  });
}
