/** Typed chronicle endpoints. */
import {
  ChronicleListSchema,
  ChroniclePlacesSchema,
  ChronicleSchema,
  EntityChroniclesSchema,
} from '@/lib/schemas/chronicle';
import type {
  Chronicle,
  ChronicleList,
  ChroniclePlace,
  EntityChronicles,
} from '@/lib/schemas/chronicle';
import { api } from './client';

export interface ChronicleListParams {
  /** Matches titles, descriptions, tag names and the text of the steps. */
  search?: string;
  /** Tag slugs: AND across facets, OR within a facet. */
  tags?: string[];
  /** Years (BCE negative): only chronicles whose span overlaps the window. */
  from?: number;
  to?: number;
  /** `relevance` needs a search: title matches, then the most matching steps. */
  sort?: 'chronological' | 'recent' | 'title' | 'impact' | 'relevance';
  /** At most 100 (the API's cap); 50 by default. */
  perPage?: number;
  page?: number;
}

/** GET /chronicles — paginated, filterable listing for the Chronicles tab. */
export async function chronicleList(
  { search, tags = [], from, to, sort = 'chronological', perPage = 50, page = 1 }: ChronicleListParams = {},
  signal?: AbortSignal,
): Promise<ChronicleList> {
  const { data } = await api.get('/api/v1/chronicles', {
    signal,
    params: {
      per_page: Math.min(perPage, 100),
      page,
      sort,
      ...(search ? { search } : {}),
      ...(tags.length > 0 ? { tags: tags.join(',') } : {}),
      ...(from != null ? { from } : {}),
      ...(to != null ? { to } : {}),
    },
  });
  return ChronicleListSchema.parse(data);
}

/** GET /entities/{id}/chronicles — chronicles the entity appears in. */
export async function entityChronicles(
  id: string,
  signal?: AbortSignal,
): Promise<EntityChronicles> {
  const { data } = await api.get(
    `/api/v1/entities/${encodeURIComponent(id)}/chronicles`,
    { signal },
  );
  return EntityChroniclesSchema.parse(data);
}

/** GET /chronicles/{slug} — the whole tour. Laravel wraps the single resource
 *  in a `data` envelope, so unwrap before parsing. */
export async function chronicle(
  slug: string,
  signal?: AbortSignal,
): Promise<Chronicle> {
  const { data } = await api.get(
    `/api/v1/chronicles/${encodeURIComponent(slug)}`,
    { signal },
  );
  const payload = (data as { data?: unknown }).data ?? data;
  return ChronicleSchema.parse(payload);
}

/** GET /chronicles/{slug}/places — each chronicle entity's map point and OHM link. */
export async function chroniclePlaces(
  slug: string,
  signal?: AbortSignal,
): Promise<ChroniclePlace[]> {
  const { data } = await api.get(
    `/api/v1/chronicles/${encodeURIComponent(slug)}/places`,
    { signal },
  );
  return ChroniclePlacesSchema.parse(data).data;
}
