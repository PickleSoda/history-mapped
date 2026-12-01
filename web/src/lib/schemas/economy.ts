/** Zod schema for GET /entities/{id}/economy (GetEntityEconomyAction). */
import { z } from 'zod';

const PointSchema = z.tuple([z.number(), z.number()]);

const SeriesSchema = z.object({
  unit: z.string(),
  points: z.array(PointSchema),
});

export const EconomyCitationSchema = z.object({
  /** mpd: the MPD's own sources; maddison: Maddison's original ones; general: every country. */
  kind: z.string(),
  period: z.string(),
  text: z.string(),
});
export type EconomyCitation = z.infer<typeof EconomyCitationSchema>;

export const EntityEconomySchema = z.object({
  source: z.object({
    key: z.string(),
    name: z.string(),
    licence: z.string().optional(),
    licence_url: z.string().optional(),
    citation: z.string().optional(),
    url: z.string().optional(),
  }),
  country_code: z.string(),
  country_name: z.string(),
  region: z.string().nullable(),
  /** The territory the figures describe ("present-day borders"). */
  territory: z.string(),
  series: z.object({
    gdp_per_capita: SeriesSchema,
    population: SeriesSchema,
  }),
  citations: z.array(EconomyCitationSchema),
});
export type EntityEconomy = z.infer<typeof EntityEconomySchema>;

export const EntityEconomyResponseSchema = z.object({ data: EntityEconomySchema.nullable() });
