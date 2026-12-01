# Country economy series (Maddison Project) — design

**Date:** 2026-12-01 · **Status:** implemented locally, not deployed

The atlas says what a state was, not how rich or how populous it was. The
Maddison Project Database (MPD) 2023 gives, for 169 countries, real GDP per
person (2011 dollars) and mid-year population, from year 1 for a few and from
1820 or 1950 for most, to 2022. This adds those two series to the country
entities they describe and shows them on the entity page.

```mermaid
flowchart TB
  X["mpd2023_web.xlsx<br/>(dataverse.nl, CC BY 4.0)"] --> P["python -m pipeline.maddison build"]
  W["Wikidata P298 / P773<br/>(ISO code → QID)"] --> P
  P --> J["api/database/data/economy/maddison-2023.json<br/>(by ISO code: QID, series, sources)"]
  J --> S["php artisan economy:sync"]
  S --> T[("economic_series<br/>economic_series_sources")]
  T --> A["GET /api/v1/entities/{id}/economy"]
  A --> UI["Entity page: Economy section<br/>(two small charts + sources)"]
```

## Decisions

| Question | Decision |
|---|---|
| Which entities | The row whose QID Wikidata gives the Maddison ISO code (P298 alpha-3, or P773 ISO 3166-3 for former states such as the USSR). One row per code; codes with no row in the atlas are skipped and listed. |
| Territory | MPD figures are for **today's borders** (former states: their own). The section says so. The series is never copied to predecessor states (the Roman Empire does not get Italy's year-1 figure). |
| Storage | Own tables, not `attributes`: `economic_series` (entity, source, indicator, year, value) and `economic_series_sources` (entity, source, country code and name, region, the per-country citations). |
| Path to prod | The data file is in the repo; `php artisan economy:sync` is idempotent and keyed by QID, like `tags:sync`. Run it after the content load. |
| Licence | CC BY 4.0 (Bolt and van Zanden 2024). The MPD citation policy asks that a chart cite the original papers for that country: the section lists the country's sources from the workbook's *Sources* and *Maddison original sources* sheets under the charts. |
| Display | An "Economy" section on the entity page: GDP per person and population as two small line charts over the series' years, the value at the timeline year if covered, the territory note and the sources. Nothing shows for entities with no series. |
| Not in v1 | A map layer (choropleth by year), regional aggregates, other indicators. |

## API

`GET /api/v1/entities/{id}/economy` → `{ "data": null }` or

```json
{ "data": {
  "source": {"key": "maddison-2023", "name": "Maddison Project Database 2023", "licence": "CC BY 4.0",
             "citation": "Bolt, J. and J. L. van Zanden (2024) ...", "url": "https://doi.org/10.34894/INZBF2"},
  "country_code": "FRA", "country_name": "France", "region": "Western Europe",
  "territory": "present-day borders",
  "series": {"gdp_per_capita": {"unit": "2011 international dollars", "points": [[1, 1050], ...]},
             "population": {"unit": "people", "points": [[1, 5000000], ...]}},
  "citations": [{"period": "1280 - 1850", "text": "..."}]
} }
```

Population is stored in people (the workbook's thousands × 1,000).
