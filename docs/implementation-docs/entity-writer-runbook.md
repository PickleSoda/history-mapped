# Entity writer pipeline — runbook

How the reader-facing texts of atlas entities get written, checked and loaded: summaries,
significance lines, long descriptions, dated profiles and relationship texts. It also covers the
data corrections and duplicates the writers turn up. The plan and its status are in
[`2026-11-29-entity-enrichment-pass-2`](../superpowers/plans/2026-11-29-entity-enrichment-pass-2.md);
the design is in [`2026-11-28-entity-phases-and-enrichment-design`](../superpowers/specs/2026-11-28-entity-phases-and-enrichment-design.md).

```mermaid
flowchart TB
  T["pipeline.triage run<br/>bands 1-4"] --> B["brief builders<br/>atlas facts + Wikipedia"]
  B --> W["writer agents"]
  W --> C["checker agents or<br/>leads-check"]
  C --> S["pipeline.writer stage"]
  S --> L["artisan *:load / sync"]
  W --> N["writers' notes"]
  N --> P["proposals TSV<br/>user review"]
  P --> A["corrections-plan<br/>apply-edits, apply-rels"]
  L --> X["content load to prod"]
  A --> X
```

## What each band got (2026-12-02)

| Band | Entities | Texts | Engine | Independent audit, per entity |
|---|---:|---|---|---|
| 1 | 5,810 | summary, significance, description | Sonnet writer + Sonnet checker, re-checked once | 0.04 wrong, 0.07 unsupported |
| 2, ranks 1–600 | ≈ 10k | summary, significance, description | Sonnet writer; checker on the pilot and wave 1 only | 0.09 (chunk 1) and 0.16–0.22 (chunk 2) wrong |
| 2, ranks 601+ | 28,758 | summary only (`l2`) | Haiku + `leads-check`, no LLM checker | 0.06 wrong, 1 worse per 120 |
| 2, no Wikipedia intro | 5,313 | none (`l2-nointro.batches`) | — | — |
| 3 | 52,196 poor summaries | summary only (`l3`) | Haiku + `leads-check` | 0.04 wrong |
| 4 | ≈ 409k | cleaned Wikipedia leads only | none | — |
| Profiles | 1,128 of 2,550 queued | dated phases, summary, link texts | profile author + reviewer | reviewers fixed ≈ 8 points each |
| Relationship texts | ≈ 47k campaign rows | 1–3 sentences | Haiku writer + Sonnet checker | — |

All of the above is on prod since the 2026-12-02 content load.

## Commands

| Step | Command |
|---|---|
| Triage and bands | `python -m pipeline.triage run`; date undated relationships with `pipeline.triage date-rels [--apply]` |
| Full texts | `python -m pipeline.writer batch --band N` or `--ids-file`, then agents `entity-writer` and `entity-text-checker`, `pipeline.writer check <batch>` |
| Summaries only | `pipeline.writer leads-plan --prefix l2 [--from-batches FILE]`, `leads-fetch`, `leads-brief`, agent `entity-summary-writer`, `leads-check` |
| Relationship texts | `pipeline.writer rels-plan|rels-brief|rels-check`, agents `relationship-writer` and `relationship-checker` |
| Profiles | queue in `output/profiles/`, agents `entity-profile-author` and `entity-profile-reviewer`, `pipeline.profiles check` |
| Stage | `pipeline.writer stage <prefix> [--unchecked]` copies checked batches to `api/storage/app/entity-texts/` |
| Load (local DB) | `php artisan entity-texts:load`, `relationship-texts:load`, `entity-profiles:sync <slugs>`, `entities:sync-descriptions` |
| Waves | workflow script `entity-text-waves` with `{kind, write, nocheck, writer_model, workers, extra, expect_sig}` |

A writer skips a batch whose `texts.jsonl` already passes the check, so move texts aside to rerun
it. Loads keep the first saved original in `_summary_before` and mark writer descriptions with
`attributes._description_by`; a later batch replaces only its own untouched text.

## Cost and quality, measured

| Work | Cost | Note |
|---|---:|---|
| Full text, Sonnet writer + checker | ≈ $0.043 an entity | $0.42 writer + $0.27 checker per 16-entity batch; about 21k tokens of fixed agent setup per batch |
| Full text, writer only | ≈ $0.024 an entity | The checker removed ≈ 1 wrong and 4 unsupported per 90 entities, about the size of auditor noise |
| Summary only, Haiku | ≈ $0.0007 an entity | `l2`: $20 for 28,758 |
| Relationship text | ≈ $0.005 a row | $0.20 per 40-row batch (Haiku 2¢, Sonnet checker 18¢); reading the brief dominates |
| Profile | $0.59–0.85 each | Top 300: $188. Ranks fall in cost as entities get smaller |

Lowering effort or model saved almost nothing: the fixed setup and the brief read dominate.
Quote per-item costs from these rows before a large run, and pace it: on 2026-11-30 parallel
workflows burned a week's allowance in about 5.5 hours.

## What is left (on hold since 2026-12-02)

| Work | Size | Estimate | Value |
|---|---:|---:|---|
| Profiles | 1,416 | ≈ $800; the next 300 ≈ $170 | Highest: major states and cities |
| Band-2 descriptions, ranks 601+ | ≈ 34,000 | ≈ $820 writer only, $1,470 with checker | Moderate; ≈ 0.2 wrong per entity without the checker |
| Summaries for bands 3–4 | ≈ 545,000 | ≈ $325, plus ≈ 10 h of Wikipedia fetches | Low: cleaned leads exist |
| Summaries without a Wikipedia intro | 5,313 | ≈ $4 | Very low |
| Texts for Wikidata-imported links | ≈ 559,000 | ≈ $280 Haiku, $2,800 checked | Low: a template sentence costs nothing |

## Corrections from the writers' notes

Writers note where the atlas disagrees with the article. Those notes become proposals, the user
reviews them, and a guarded applier writes them.

1. **Proposals.** The notes are sorted into `output/writer/corrections/proposals-*.tsv`
   (`entity_id name category field current proposed evidence confidence note`). The `name`
   column is sometimes the type, so join names from the DB.
2. **Review.** The user approves them, item by item or in bulk.
3. **Plan.** `python -m pipeline.writer corrections-plan` writes no data. Every proposal becomes
   one operation, or it is parked with a reason:
   - A change is planned only while the live value equals what the writer saw (`current`).
     A live value that already equals `proposed` counts as "already"; anything else is "stale".
   - An approval never supplies a value the proposal leaves open ("1955 or 1956", "review or
     delete", "Q-id to be found"), so those are parked.
   - Link deletions of kinship and succession types seen from the target's side are parked.
     Briefs before 2026-12-02 hid direction, so "Titian child_of Orazio" read wrong when the
     stored row was "Orazio Vecellio child_of Titian".
   - A Q-id change is refused if another row holds the new Q-id (that is a merge), or if a map
     story, profile or collection names the old one.
4. **Apply entity edits.** Copy `entity-edits.jsonl` under `api/storage/app/`, run
   `php artisan entities:apply-edits <file> --dry-run --report=<out>`, then run it again without
   `--dry-run`. Each edit goes through `ApplyEntityEditsAction` and `BackfillEntityAction` (the
   admin form's path), so map periods and the timeline follow.
5. **Apply links.** `python -m pipeline.writer corrections-apply-rels <plan> [--apply]` backs the
   rows up to `rels-backup.json` first. It deletes, swaps and re-dates links; a swap whose correct
   twin exists deletes the wrong row instead.
6. **Rebuild.** `timeline:rebuild <id>` for each id in `timeline-ids.txt`, then `tags:sync` and
   `tiles:refresh --force`. The changes reach prod with the next content load.

Results of the 2026-12-02 run (`output/writer/corrections/outcomes-20261202.tsv`):

| | Dates | Identity | Links | Q-ids | All |
|---|---:|---:|---:|---:|---:|
| Applied | 244 | 63 | 53 | 0 | 360 |
| Already right / changed since | 1 | 1 | 16 | 0 | 18 |
| Parked | 41 | 45 | 178 | 38 | 302 |

What the run taught:

| Finding | Consequence |
|---|---|
| The briefs printed links as "type, other" with no direction | Briefs now print each link as a full statement read left to right (`pipeline/writer/__main__.py`, `leads.py`) |
| The edit path cannot clear an entity's only year | 18 such proposals are parked; clearing it would also drop the entity off the dated map |
| 696 places had location method `geometry_period`, unknown to the app, so the admin edit form failed on them | Enum value and migration `2026_12_02_000001` |
| Language "place" labels were wrong, but their map points were right | Label-only fixes are safe |
| Most link proposals are prose ("Kelantan fell to Malacca 1506…") | Parked for a lookup pass |

## Duplicates the writers find

Six pairs on 2026-12-01 showed what to check before merging:

- **Confirm the identity by Q-id and article, not by name.** The queue paired "Roman Republic"
  with the wrong row. Rome (Q17167) *is* the Roman Republic, and the other "Roman Republic" was
  the 1798 one.
- **`pipeline/merge_entities.py`** re-points relationships, chronicle links and timeline refs,
  then deletes the loser. It does not carry tags, aliases or date ranges. Union the tags, move the
  primary range if the loser's is right, and add the loser's name as an alias.
- **Chronicle JSON names entities by id first.** Grep `api/resources/chronicles` for the loser's
  uuid and repoint it. Map stories name entities by Q-id.
- Back up every touched row first, then rebuild the timelines of both ends.
- Aliases help chronicle imports resolve names. Site search reads only each entity's own name
  (`entity_names`), so an alias does not make an entity findable (see [TODO](../TODO.md)).

## Gotchas

- **Scratch Python.** Run scratch scripts with `python -I`, and never name a scratch file after a
  standard module. A scratch `ast.py` that built the Atlantic slave trade profile ran on every
  later script that imported `ast`, and silently rewrote the profile each time.
- **Workflow batch lists.** Never hand-type a batch list. Print it from the `.batches` file and
  pass `expect_sig`; the script refuses a list whose signature differs.
- **Shared helper files.** Writers working in parallel must use `w-<batch>.py`, not a shared
  `w.py`.
- **Audits.** Skip descriptions that came from map-story files (`_description_by` absent). They
  were researched from fuller sources and score as "unsupported" against a writer's brief.
- **`check` and numbers.** `check` rejects numbers that are not in the brief, so batches whose
  briefs were rebuilt shorter fail it later. Don't re-stage loaded batches.
