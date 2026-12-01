/** Typed economy endpoint. */
import { EntityEconomyResponseSchema } from '@/lib/schemas/economy';
import type { EntityEconomy } from '@/lib/schemas/economy';
import { api } from './client';

/** GET /entities/{id}/economy — GDP per person and population by year, or null. */
export async function entityEconomy(id: string, signal?: AbortSignal): Promise<EntityEconomy | null> {
  const { data } = await api.get(`/api/v1/entities/${encodeURIComponent(id)}/economy`, { signal });
  return EntityEconomyResponseSchema.parse(data).data;
}
