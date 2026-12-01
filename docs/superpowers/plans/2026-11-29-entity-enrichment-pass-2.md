# Entity enrichment, pass 2 — plan

**Date:** 2026-11-29 · **Status:** mostly done; the rest on hold (2026-12-02) · **Spec:** [`2026-11-28-entity-phases-and-enrichment-design.md`](../specs/2026-11-28-entity-phases-and-enrichment-design.md) · **Runbook:** [`entity-writer-runbook`](../../implementation-docs/entity-writer-runbook.md)

## Status, 2026-12-02

| Workstream | Result | On prod |
|---|---|---|
| A. Audit and ship pass 1 | Re-checked once. Audit 0.04 wrong and 0.07 unsupported per entity, under the gate | 2026-12-01 |
| W1. Date relationships | 449,867 rows dated; undated 576k → 126k | 2026-12-01 |
| W2. Corrections | 680 proposals; 360 applied locally 2026-12-02, 302 parked with reasons (`output/writer/corrections/outcomes-20261202.tsv`) | next load |
| B0, B. Band 2 | The pilot chose a Sonnet writer. Ranks 1–600 got full texts, ≈ 10k entities (chunk 2 writer-only, 0.16–0.22 wrong per entity). Ranks 601+ got Haiku summaries only (28,758 entities, 0.06 wrong) | 2026-12-02 |
| C1, C3. Profiles | 1,128 written and reviewed; 1,416 left | 2026-12-02 |
| C2. Relationship texts | Every campaign relationship has a text (≈ 47k rows) | 2026-12-02 |
| D. Band 3 | 52,196 poor summaries rewritten by Haiku (0.04 wrong); band 4 left as cleaned leads | 2026-12-01 |

**On hold, by the user's choice (2026-12-02):** the rest of the profiles (≈ $800; the next 300
≈ $170), band-2 descriptions past rank 600 (≈ $820 writer only, $1,470 checked), summaries for
bands 3–4 (≈ $325), 5,313 entities without a Wikipedia intro (≈ $4), and texts for 559k
Wikidata-imported links (≈ $280). Costs and quality per item are in the runbook.

Pass 1 (2026-11-28) triaged all 641k entities, wrote and fact-checked texts for the 5,810 most
important ones, and cleaned 309k Wikipedia leads. Pass 2 takes the same machinery to the next
57k entities, fixes the relationships the user called dry, gives the long-lived states and cities
their dated phases, and ships it all.

```mermaid
flowchart TB
  A["A. Gate<br/>audit pass 1, ship it"] --> B["B. Band 2 texts<br/>57k entities"]
  D["W1. Date relationships<br/>no LLM, 450k rows"] --> P["C. Profiles<br/>states and cities"]
  A --> D
  A --> N["W2. Corrections<br/>from writer notes"]
  B --> R["C. Relationship texts<br/>67k campaign rows"]
  P --> R
  R --> E["D. Band 3-4<br/>decide after pass 2"]
```

## Where pass 1 left things

| | Before | After pass 1 |
|---|---:|---:|
| Entities with a long description | 105 | 5,749 |
| Band-1 texts written and fact-checked | 0 | 5,810 (408 batches FIXED, 8 PASS) |
| Checker fixes | | 2,060 unsupported details, 427 wrong facts, 116 one-moment summaries |
| Checker rating (1–3), informs / style | | 2.90 / 2.10 |
| Wikipedia leads cleaned (bands 3–4) | | 309,001 |
| Tokens | | ≈ 65M Sonnet (writers 25.6M, checkers 39.6M) |
| Committed / on prod | | no / no |

Writer notes left 2,325 remarks, about 1,460 of them a conflict between the atlas and Wikipedia
(Liechtenstein's start 1806 vs 1719, Valašské Klobouky 1241 vs 1341). The atlas was not changed.

## Workstreams

| # | Work | Size | Engine | Tokens | Wall clock |
|---|---|---:|---|---:|---|
| A | Audit pass 1 independently, check the UI, commit, deploy | 150 sampled entities | Sonnet reviewer | ≈ 1.5M | ½ day |
| W1 | Date undated relationships from their ends' dates | ≈ 450k rows | SQL | 0 | minutes |
| W2 | Sort the writer notes into data corrections | 2,325 notes | Sonnet | ≈ 2M | hours |
| B0 | Engine pilot on band 2: Haiku writer vs Sonnet writer, both Sonnet-checked | 20 batches | both | ≈ 6M | 1 hour |
| B | Band-2 texts (summary, significance, description) | 57,384 entities | per B0 | 460–630M (Sonnet) | ≈ 28 h of workflow |
| C1 | Profiles, tranche 1: top states and cities | ≈ 520 entities | profile author + reviewer | 90–130M | ≈ 7 h |
| C2 | Relationship texts for campaign rows | 67,304 rows | writer + checker | 100–150M | ≈ 12 h |
| C3 | Profiles, tranche 2: the rest of the queue | ≈ 2,000 entities | as C1 | 330–500M | ≈ 1 day |
| D | Bands 3–4 (577k): nothing, or Haiku summaries for band 3 | 167,794 | Haiku | ≈ 340M if chosen | — |

Token figures are harness agent totals measured in pass 1 (writer ≈ 4.4k and checker ≈ 6.8k per
band-1 entity). Band-2 articles are shorter (median 29 Wikipedia editions; 19,562 entities are in
band 2 only through a chronicle), so the per-entity figure should fall. Treat them as ranges.

## A. Gate: audit and ship pass 1

1. **Independent audit.** Draw 150 band-1 entities across batches and types. A fresh Sonnet
   reviewer (not the checker's prompt) reads each loaded text against its brief. Measure residual
   unsupported and wrong claims per entity. Gate: wrong ≤ 0.1 per entity. If it fails, re-run the
   checker with a sharper prompt on the batch types that fail, before band 2.
2. **UI check.** Sidebar and entity page for a person, a city, a state and a battle at three
   timeline years (summary at the year, ≤ 8 relationships, "Read the full story").
3. **Commit.** On `feat/story-waves-and-era-themes`, staged by name, after checking in with any
   other session working in the same checkout (never move `main` by hand):
   - code: `pipeline/{triage,writer,profiles}`, the `entity_phases` migration and model, the ranked
     relationships endpoint, `entity-profiles:sync` and `entity-texts:load`, the sidebar changes,
     the three agents, the tests;
   - content: the five profiles and their descriptions.
   - `detect_changes()` first, per CLAUDE.md.
4. **Deploy** (the user pushes; auto mode cannot reach prod): migrate, then the content
   full-replace load carries `entities` texts and `entity_phases`.

## W1. Date undated relationships (deterministic)

576,225 relationships have no `start_year`, so no timeline window can show them (the Russian
Empire's Alaska rows at 1867). Fill only nulls, never move a date.

| Rule | Rows |
|---|---:|
| `born_in` gets the person's start year; `died_in` gets the end year | 374,347 |
| A row whose other end is a dated event gets the event's span (`participated_in` 75k undated) | ≈ 91,500 |
| `child_of`, `married_to`, `part_of`, … | left undated |

- Record the rule in `source_citations` (`{"derived": "born_in=person.start_year", "on": "2026-11-29"}`) so it can be undone.
- Then `php artisan timeline:rebuild` (the timeline copies relationship years) and re-run
  `pipeline.triage run`: more entities will qualify as long-lived (`profile`).
- Tooling: `pipeline.triage date-rels [--apply]` with a preview TSV, like `clean`.

## W2. Corrections from the writer notes

- `pipeline.writer notes` collects every `note` with batch, entity and brief excerpt.
- One Sonnet pass sorts them: entity date conflict, article about another thing, wrong or
  reversed relationship, duplicate entity, other.
- Output is `output/writer/corrections-<date>.csv` with the proposed fix and its evidence. **The user
  reviews it**; fixes go through the existing repair commands. A date is corrected only with
  evidence, and a fact from outside an entity's span is never re-dated to fit it.

## B. Band-2 texts

| Wave | Who | Entities | Note |
|---|---|---:|---|
| B1 | Campaign entities | 27,980 | About 24% have one-moment summaries: the highest value |
| B2 | Bulk entities | 28,269 | Mostly persons; cluttered or thin Wikipedia leads |
| B3 | Others (pipeline, audit) | 1,135 | |
| (all) | of which no Q-id | 5,346 | Summary from atlas facts only, no description |

**B0 pilot first:**
- Take 20 batches from B1 and B2. Write half with Haiku and half with Sonnet, and check all with Sonnet.
- A blind reviewer rates informs, style and residual faults.
- Choose Haiku if its checked output is within 0.1 on informs and has no more residual wrong claims. That would cut the writer share of the cost several times over.

Tooling before B (lessons from pass 1):

| Fault in pass 1 | Fix |
|---|---|
| All 416 checks failed: a workflow keeps the agent list from its start | Run writer and checker as general-purpose agents that follow the `.claude/agents/*.md` spec, or start the workflow only after the types are listed |
| Checks waited behind all 413 writers | Worker loops: each worker writes a batch, then checks it, then takes the next, so faults show in the first hour |
| One checker could not write `review.jsonl` with a heredoc | Give the checker the Write tool |
| `"description": false` passed `check` | `check` now rejects non-string fields (done) |
| A dropped connection stopped the brief builder | Fetch retries (done); run the builder ahead of the writers |
| Loading by hand | `pipeline.writer status <prefix>` and `pipeline.writer stage <prefix>` (copy checked batches to `api/storage/app/entity-texts/`), then `entity-texts:load` |

Shape:
- 16 entities a batch gives about 3,600 batches. A workflow holds at most 1,000 agents, so run 8 waves of 450 batches.
- Wikipedia allows one fetch a second, so 51k articles take about 14 h. Start the brief builder a day ahead.
- Load each wave once it is checked.
- An independent reviewer audits one batch in 20.

## C. Profiles and relationship texts

**C1 profiles** (the `entity-profile-author` and `-reviewer` agents from the pilot):
- Covers the 221 longest-lived states and the 300 busiest cities. That is ≈ 520 of the 1,178 in `profile`, plus the 1,316 long-lived cities and states that got batch texts in pass 1.
- A profile replaces the batch text, whose hash guard reads as untouched. It adds dated phases and claims those entities' relationship rows.
- Run after W1, so the phases see the newly dated rows.

**C2 relationship texts**, the user's "dry" relationships:
- There are 67,304 campaign rows, averaging 67 characters; 74% are under 80.
- Each row's brief holds both entities (with their new summaries), the dates, the current text, and the transcript fact behind the row (`pipeline.profiles` already maps rows to facts).
- The writer rewrites each row in 1–3 sentences (60–480 characters), from those sources only, and the checker checks it.
- Rows a profile owns are skipped, and so are the rows of entities still waiting in the `profile` queue.
- Batches hold about 40 rows, ordered by how often a row reaches a sidebar (`RankEntityRelationshipsAction` top 24 of band 1–2 entities first).
- New tooling:
  - `pipeline.writer rels plan|brief|check`;
  - `php artisan relationship-texts:load`, keyed by `relationship_id`;
  - a nullable `relationships.description_sync` (sha1) column as the edit guard;
  - the load refreshes the timeline copies, reusing `refreshTimelineCopies`.
- Bulk rows (`born_in`, `child_of`, …) get no generated text: W1 dates them, and the UI shows type and year.

**C3** the rest of the profile queue, if C1 reads well.

## D. Bands 3–4

The cleaned leads stay as they are. After pass 2, read a blind sample of band 3 again. If thin
summaries still dominate, a Haiku summary-only pass (no description) for band 3 is the option:
≈ 2k tokens per entity, ≈ 340M. Band 4 (409k) stays as is.

## Done means

| Measure | Target |
|---|---|
| Residual wrong claims (independent audit), per entity | ≤ 0.1 |
| Band 1–2 entities with a description | ≈ 55k (all but the no-article ones) |
| Campaign relationship rows with a 1–3 sentence text | ≥ 90% of 67k |
| Undated relationship rows | 576k → ≈ 110k |
| States and cities with dated phases | 5 → ≈ 520 (C1) |
| On prod | after each of A, B and C |

## Decisions for the user

1. Deploy pass 1 after the audit (A)? Recommended.
2. Band-2 engine: decided by the B0 pilot, or Sonnet for both from the start.
3. Profiles: tranche 1 only (≈ 520), or the whole queue (≈ 2,500).
4. Relationship texts for the 67k campaign rows (C2, ≈ 125M).
5. The corrections CSV from W2: review and approve.
6. Bands 3–4: leave as cleaned, or a Haiku summary pass for band 3.

Recommended path: A → W1 + W2 → B0 → B → C1 → C2. That is about 650–920M tokens and four to five days of
workflow time. C3 and D come after a look at the results.
