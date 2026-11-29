# Entity phases and content enrichment — design

**Date:** 2026-11-28 · **Status:** pilot

## Problem

An entity's sidebar should tell you what it was **at the year you are looking at**. Today it
cannot. The text it has was written from the angle of whichever event first created the row:

| What we found (local DB, 2026-11-28) | Number |
|---|---|
| Entities | 641,473 |
| Created by a campaign run (they include 9,820 of the high-impact entities) | 34,838 |
| Campaign summaries average | 112 chars, one sentence, often one moment ("Sold Alaska to the United States in 1867…" for the Russian Empire) |
| Bulk summaries (Wikipedia lead sentence) average | 230 chars |
| Entities with a long description | 100 |
| Relationships | 644,584 |
| …with a description | 75,000 (avg 67 chars) |
| …from the bulk import (all undated, none described; 377k are `born_in`/`died_in`) | 569,585 |
| Long-lived (≥100 years) entities with ≥40 relationships | 999 (749 cities, 221 states) |
| Relationships the sidebar loads for World War I / London | 16,944 / 15,284 |

The Russian Empire was touched by 33 campaign runs, and each run wrote its own dated one-line
note on it (the 1721 proclamation, Catherine's wars, the 1861 emancipation, the
Trans-Siberian Railway, 1914…). Those 49 notes are good raw material for dated summaries.
Today only the first one survives, as the general summary.

## Content model

```mermaid
flowchart TB
  S["summary<br/>timeless: what it is"] --> SB["Sidebar"]
  P["entity_phases<br/>dated chapters"] -->|"phase covering the timeline year"| SB
  R["relationships<br/>2-3 sentence text"] -->|"in the phase / year window, top 8"| SB
  C["chronicles"] -->|"overlapping the window"| SB
  D["description<br/>long form"] --> EP["Expanded page"]
  P -->|"all phases"| EP
  R -->|"all"| EP
  C -->|"all"| EP
```

| Layer | Holds | Length | Shown |
|---|---|---|---|
| `entities.summary` | What the entity is, for its whole life | 1–2 sentences | Sidebar, cards, search |
| `entities.significance` | Why it matters, for its whole life | 1–2 sentences | Entity page |
| `entity_phases` (new) | One chapter of its life: `start_year`, `end_year`, `title`, `summary` | 2–4 sentences each; 3–10 phases per entity | Sidebar shows the phase covering the timeline year; the page lists them all |
| `entities.description` | The full story | 3–6 paragraphs | Expanded page only |
| `relationships.description` | What happened between the two, and why it mattered | 1–3 sentences | Both |

Phases do not overlap and are in order. A gap is allowed (no phase, so the general summary is shown).
The superseded campaign summary and significance are kept in `attributes._summary_before` /
`_significance_before`, so nothing is lost.

## Sidebar rules

| Timeline | Summary block | Relationships | Chronicles |
|---|---|---|---|
| Year inside a phase | General summary, then "In *year* · *phase title* (*span*)" and the phase text, with ‹ › to step phases (moves the timeline) | Dated ones overlapping the phase span, ranked, top 8 | Up to 4 with a step involving the entity inside the phase |
| Year in the entity's life, no phase | General summary | Dated ones within ±25 years of the decade | Up to 4 with a step involving the entity in that window |
| Year outside its life, or no year | General summary + the list of phase titles (click → jump to it) | Top 8 overall | All |

Relationships: the sidebar fetches the 24 best rows for the window (has a text, ruler/capital, the
other end's impact), then shows 8 re-ranked by the timeline year in the browser: rows going on at
the year first, then the nearest by decade. Scrubbing inside a phase needs no request.
There is always a "See all *N* relationships" link to the expanded page. A chronicle's own span
is not used when its step years are known: the campaign survey chronicles span "c. 1750–2000" and
would match nearly any year, so `GET /entities/{id}/chronicles` also returns `entity_years`, the
years of the steps that involve the entity. When a window has no dated relationship (common for
bulk rows until Tier C dates them), the sidebar falls back to the top 8 overall. The long description
moves off the sidebar (a "Read the full story" link remains). Ranking: has a description, then
the other end's impact score, then closeness to the year.

API: `GET /entities/{id}/relationships?start=&end=&limit=` returns the ranked slice plus
`meta.total` and `meta.in_window`. With no parameters it is unchanged (the expanded page). The
entity payload gains `phases`.

## Where the content lives

`api/resources/entity-profiles/<slug>.json` (git-reviewable, like `entity-descriptions/`),
loaded by `php artisan entity-profiles:sync`:

```json
{
  "wikidata": "Q34266",
  "name": "Russian Empire",
  "summary": "…",
  "significance": "…",
  "phases": [{ "start": 1721, "end": 1762, "title": "…", "summary": "…" }],
  "relationships": [
    { "other": "Q…", "other_name": "Battle of Chesma", "type": "victorious_at", "year": 1770, "description": "…" }
  ],
  "sources": ["wiki:Russian Empire#History", "campaign:e10__europe__russian-empire-to-1917"]
}
```

The long description stays in `entity-descriptions/<slug>.md`. The sync uses the same hash guard
as descriptions: a summary, significance or relationship text edited in the admin since the last
sync is left alone unless `--force`. Relationship rows are matched among the entity's own rows by
the other end (Q-id or exact name), the type and the start year; an unmatched row is reported, never
guessed.

A relationship joins two entities, and both may get a profile (the Ottoman Empire and
Constantinople share their `capital_of` row). **The first profile that writes a row owns it**
(its id is in that entity's `_profile_sync.relationships`). Another profile naming the same row is
reported as `owned` and skipped; `check` warns about it before sync. A profile that drops a row
releases it. The sync also refreshes the timeline's copies of the texts
(`entity_timeline_entries.description`), which the entity page's Timeline section shows. Phases are replaced as a set. `entity_phases` cascades from `entities`, so
the full-replace content load carries it.

## Enrichment tiers

> **Superseded by the triage queues below** (`profile` / `write` / `clean` / `later`, from
> "Whole-atlas triage"). The tiers were sized before the whole atlas was measured; Tier C's
> relationship dating is still open and is not covered by any queue.

| Tier | Who | Size | Work | Engine |
|---|---|---|---|---|
| A | Long-lived, busy entities (states, cities, dynasties, faiths) | pilot 5 → 221 → ~1,000 | Summary rewrite, phases, description, relationship text for the ranked rows | `entity-profile-author` agent (Sonnet) reads the cached Wikipedia history, the DB's dated relationships and the campaign notes; `entity-profile-reviewer` fact-checks |
| B | Other campaign entities | ~33,800 | Rewrite one-moment summaries into identity summaries; expand relationship text from its own transcript fact | Scripted batch LLM pass (engine and budget: the user's call after the pilot) |
| C | Bulk long tail, plus undated rows anywhere | ~605,000 entities; 374,262 `born_in`/`died_in` rows; 652 undated campaign rows that link a dated event | No LLM. Clean the Wikipedia leads (IPA, pronunciation brackets). Date `born_in`/`died_in` from the person's dates and rows to an event from the event's dates, so the year window finds them (the Russian Empire's "Alaska Purchase" row is undated today, so 1867 cannot show it) | Deterministic SQL/Python |

Rule carried over from the campaigns: **never shift dates**. A phase or a relationship text states
what the sources say for that span. Facts from outside it belong to another phase.

## Tooling

| Step | Command / agent |
|---|---|
| What the atlas holds now | `python -m pipeline.profiles brief <slug> --qid Q…` → `output/profiles/<slug>/brief.md`: current text, each campaign run's dated note on the entity, its dated relationships with the transcript fact (`▸`) behind each |
| Write | `entity-profile-author` (Sonnet): brief + cached Wikipedia → profile JSON + description |
| Validate | `python -m pipeline.profiles check <slug>` (limits, phase order, every relationship row matches one DB row); `show <slug> --year Y` previews the sidebar |
| Review | `entity-profile-reviewer` (Sonnet): fact-checks summary, phases and ≥ 20 relationship texts; PASS / FIXED / REDO |
| Load | `php artisan entity-profiles:sync [slug…]` and `php artisan entities:sync-descriptions` |

## Pilot (2026-11-28)

Five Tier A entities: Russian Empire, Ottoman Empire, Constantinople, the Ming dynasty and the Mali Empire.

| Entity | Phases | Relationship texts | Review |
|---|---|---|---|
| Mali Empire | 8 (1235–1610) | 22 of 23 dated | FIXED, 1 claim |
| Ming dynasty | 7 (1368–1644) | 97 | FIXED, 2 claims |
| Russian Empire | 7 (1721–1917) | 123 | FIXED, 2 claims |
| Constantinople | 10 (330–1922) | 113 | FIXED, 4 claims |
| Ottoman Empire | 9 (1299–1922) | 119 | FIXED, 4 claims |

A second pass read the five long descriptions and the significance lines line by line. It fixed 23
claims, all in the descriptions (unsourced figures such as "2.3 million km²", wrong dates, one
partition misattributed), plus one phase sentence the phase review had passed. The descriptions are the
weakest part, so the reviewer now reads them sentence by sentence (`output/profiles/description-review-20261128.md`).

Cost per entity: author 76–130k tokens and 1.5–3 minutes; reviewer 40–65k tokens. That is about
170k Sonnet tokens per Tier A entity, so roughly 38M for the 221 states and 170M for the ~1,000.

The 1867 check showed the limits of the data rather than of the UI: the Alaska sale is in the
phase text, but its relationship rows are undated, Alexander II has no `rules` row, and Alexander
III's is dated 1891.

Data problems the authors found and recorded in `output/profiles/<slug>/notes.md` (not fixed:
they are DB corrections for a separate pass): the Russian Empire's atlas life ends 1922, not 1917;
open-ended "– today" `rules` rows for long-dead rulers; duplicate relationship rows (two "Second
Partition of Poland" rows); a duplicate "Ming China" entity; Catherine the Great's `rules` row
dated 1774.

## Whole-atlas triage (2026-11-28)

`python -m pipeline.triage run` reads every entity (read-only) and writes one line per entity to
`output/triage/<date>/entities.tsv.gz`; `report` writes `report.md`. One minute for 641k rows.

```mermaid
flowchart TB
  DB["641,473 entities"] --> B{"Importance band<br/>sitelinks, chronicles,<br/>map stories, sets"}
  B -->|"band 1-2, long dated history"| P["profile<br/>1,178"]
  B -->|"band 1-2"| W["write<br/>63,179"]
  B -->|"band 3-4, lead clutter"| C["clean<br/>83,886"]
  B -->|"band 3-4"| L["later<br/>493,225"]
```

| Finding | Number |
|---|---|
| Entities with no long description | 641,368 (all but 105) |
| …with no significance line | 605,457 (94%) |
| Relationship ends with a text / dated | 12% / 11% |
| Campaign summaries about one moment of a longer life (blind sample, reweighted) | ≈ 24% |
| Bulk summaries that are a cluttered Wikipedia lead / thin | ≈ 50% / ≈ 24% |

The bands use Wikipedia sitelinks (band 1: ≥ 80 editions, or ≥ 3 chronicles, a map story or a
curated set; band 2: ≥ 25 or a chronicle; band 3: ≥ 8), because `impact_score` is not comparable
across sources (≥ 80 covers 9,820 campaign rows but 279 bulk rows).

A blind sample of 260 summaries, labelled by two Sonnet readers who saw only the text, showed that
cheap text flags cannot find one-moment summaries (a mid-life year or a bare past-tense opening:
precision 0.2). They do find lead clutter (IPA, pronunciation, native names: precision and recall
0.73). So the queues come from importance and structure, and in the `write` queue the writer
judges each summary itself (keep it or rewrite it).

## Batch writer (Tier B)

| Step | Command / agent |
|---|---|
| Brief | `python -m pipeline.writer batch --size 11 [--band 1] [--ids-file f]` → `output/writer/<batch>/brief.md`: atlas facts, current text, top 12 relationships, and the English Wikipedia article found by Q-id (lead + story sections, about 6,500 chars) |
| Write | `entity-writer` agent: summary (kept when already good), significance, 2–5 paragraph description |
| Validate | `python -m pipeline.writer check <batch> --file texts.jsonl` (lengths, paragraphs, no IPA or lists, never a description over an existing one) |
| Load | `php artisan entity-texts:load output/writer/<batch>/texts.jsonl`: same hash guard as profiles; sets a description only where there is none |

### Pilot: Sonnet vs Haiku

22 entities drawn across band × source × group, seeded with blind-sample rows labelled one-moment,
thin, raw-lead and good. Each batch was written by both engines. A blind Sonnet fact-checker read
every sentence against the brief.

| Engine | Tokens per entity | Unsupported claims | Wrong | Informs (1–3) | Style (1–3) |
|---|---:|---:|---:|---:|---:|
| Sonnet | ≈ 6.4k | 27 (1.2 per entity) | 0 | 2.68 | 2.41 |
| Haiku | ≈ 8.5k | 5 | 1 | 2.55 | 2.09 |

| Sonnet, final spec (33 entities: pilot-a, pilot-b, and pilot-c, an unseeded band-1 batch) | 3.7k–4.7k | 10 (0.30 per entity) | 5 (0.15) | 2.67 | 2.06 |

Most of Sonnet's first-run unsupported claims were true details from memory (a person's
occupation, a war's year, "across the bay"). Haiku kept closer to the brief but read flatter and
misread one source. The final spec forbids true-but-unsourced details and upgraded wording, which
cut them by three quarters. Style scored lower in the later reviews (2.41 → 2.06), but those were
single-file reviews by other reviewer instances, so the two are not strictly comparable.

What the writer does not do: it leaves relationship texts alone (only `profile` rewrites those, for
1,178 entities), and it dates nothing. Band 3–4 (577k entities) gets no LLM text in this plan; the
`clean` cleaner (strip IPA and native-name brackets) is not built yet, and the blind readers judged
about half of bulk summaries cluttered, more than the `f_artifacts` flag catches (long birth/death
parentheses). Token figures are harness agent totals at 11 entities per batch, with a large fixed
share per agent, so treat them as ranges. The fact-check figure comes from report-only runs; the
fix-in-place checker is not built.

Faults the pilot found and the spec or `check` now catches:

| Fault | Fix |
|---|---|
| True details from memory, upgraded wording | Rule 1 sub-bullets with examples |
| Names folded to ASCII ("Valasske Klobouky", "Hernan Cortes") | Rule 3; `check` fails any word the brief spells with accents that the text writes folded |
| Reader text about the sources ("which the atlas dates to 1838", "Wikipedia gives 1378") | Rule 2; `check` fails "Wikipedia", "the atlas", "the brief" |
| Q-id article about a related thing (Khobar Towers → the 1996 bombing; Aikshvaka → Solar dynasty) | The brief marks a differing title with ⚠; the writer uses only what applies |
| A writer text replacing a reviewed description file | The loader sets a description only where there is none |

The realistic band-1 batch still had 3 wrong claims in 11 entities (Kelantan's summary credits Siam
with ruling it, which its brief does not say). So the scale-out needs a fact-check on every batch,
which fixes texts in place before loading. Nothing from the pilot is loaded yet.

| Scale-out (Sonnet) | Entities | Writer (≈ 4–5k/entity) | Fact-check (≈ 7–8k/entity) | Total |
|---|---:|---:|---:|---:|
| `write`, band 1 | 5,795 | ≈ 27M tokens | ≈ 46M | ≈ 75M |
| `write`, band 2 | 57,384 | ≈ 230M | ≈ 400M | ≈ 630M |
| `profile` (profile author + reviewer, ≈ 170k/entity) | 1,178 | | | ≈ 200M |
| `clean` (deterministic, no LLM) | 83,886 | | | 0 |
| `later` (band 3–4, not planned) | 493,225 | | | — |

5,381 `write` entities have no Q-id, so no article: under the thin-sources rule they get a
summary only. That is a floor: 6 of the 33 pilot entities had no article, one of them with a Q-id.

## Lead cleanup (`clean`, applied locally 2026-11-28)

`python -m pipeline.triage clean [--bucket clean|later] [--apply]` (`pipeline/triage/clean.py`) strips
the brackets Wikipedia puts after a name in the first sentence (native scripts, pronunciation,
language labels, full birth and death dates) and keeps the life span as years:
"Qian Zhuangfei (Chinese: 钱壮飞; September 25, 1895 – April 1935) was…" →
"Qian Zhuangfei (1895 – 1935) was…". It only touches a summary that opens with the entity's name,
skips entities a profile or writer batch has set, and keeps the old text in
`attributes._summary_before` (`_summary_cleaned` holds the date).

| Queue | Entities | Changed |
|---|---:|---:|
| `clean` | 83,886 | 55,764 |
| `later` | 493,225 | 253,237 |

Guard: across both previews no cleaned summary contains a number that is not in the original. About 8%
of changed summaries lose their life-span years (an unusual date form), which the entity's own dates
still show. Previews: `output/triage/20261128/clean-applied-{clean,later}.tsv`.

## Band-1 run (2026-11-28)

`pipeline.writer plan --band 1 --size 14 --prefix b1` → 413 batches; `pipeline.writer brief` builds
them (titles from the Wikidata API, cached in `output/writer/titles.json`, because the query service
returns 429 on bulk lookups). Workflow: `entity-writer` (Sonnet) then `entity-text-checker` (Sonnet,
fixes in place, writes `review.jsonl`), one rewrite on REDO. A test of the checker on a copy of
b1-0001 fixed 3 unsupported and 3 wrong claims in 14 entities (≈ 7.8k tokens per entity).

Result (loaded into the local DB 2026-11-28, `php artisan entity-texts:load storage/app/entity-texts/*/texts.jsonl`):

| | Number |
|---|---:|
| Batches written and checked | 416 (413 band 1 + 3 pilot) |
| Entities | 5,810 (5,790 changed, 20 unchanged) |
| Checker verdicts | 408 FIXED, 8 PASS, 0 REDO |
| Unsupported details removed / wrong facts corrected / summaries rewritten | 2,060 / 427 / 116 |
| Entities with a long description | 105 → 5,749 |
| Tokens | writers ≈ 25.6M, checkers ≈ 39.6M |

The first workflow's checks all failed: a workflow keeps the agent list from its start, and
`entity-text-checker` was registered after. The check-only rerun used general-purpose agents told
to follow `.claude/agents/entity-text-checker.md`. One batch (b1-0311) had `"description": false`;
`check` now rejects non-string fields.
