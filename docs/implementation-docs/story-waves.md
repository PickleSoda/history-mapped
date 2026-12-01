# Story waves: map stories in bulk

How to write map stories by the dozen or the hundred with agents, what the 2026-11 waves taught, and
the tools that came out of them. The single-story how-to is [Authoring map stories](map-story-authoring.md).

> **Audience:** operators, developers · **Read time:** 11 minutes · **Last reviewed:** 2026-11-29 ·
> **Code:** `pipeline/map_stories/{catalogue,brief,hints,layer,wide}.py`, `scripts/story-wave-stats.py`,
> `.claude/agents/{wide-story,battle,chronicle}-*.md`

## At a glance

```mermaid
flowchart TB
    C["catalogue enumerate + scouts → resolve"] --> M["catalogue merge"]
    M --> T["triage agents → triage-apply: catalogue.tsv"]
    T --> E["catalogue emit: a wave's items"]
    E --> A{"Subject in the atlas?"}
    A -->|no| I["import-slice, or anchor to its leader"]
    A -->|yes| W["author: cheatsheet, brief, research, build, strict check"]
    I --> W
    W --> R["reviewer: check, digest, hints, sources, preview"]
    R -->|REDO once| W
    R -->|PASS or FIXED| F["fact-check: one Opus agent per story"]
    F --> L["layer: key steps to a chronicle"]
    L --> S["sync, MapStoryWarningsTest, story-wave-stats, commit"]
```

## What a story costs

Billed tokens per story (author plus reviewer), from the agents' own transcripts. About 90% of billed
tokens are cache reads, which cost a twentieth of an input token, so the dollar column is the fairer
comparison. It was priced at the old Sonnet 4.6 rate ($3/$15 per million); `story-wave-stats` now
prices each message at its own model's list rate, which puts Sonnet 5.5 a third lower. Wave 4's
figures are under [The fact-check](#the-fact-check).

| Agent | Wave 2, 2026-11-28 (n) | Billed per agent | $ per agent | Pilot with the new tools (n) | Billed | $ |
|---|---|---|---|---|---|---|
| wide-story-author | 29 | 1.98M, 22 turns | 1.78 | 4 | 0.77M, 16 turns | 0.80 |
| wide-story-reviewer | 29 | 0.13M | 0.15 | 5 | 0.20M | 0.20 |
| battle-author | 39 | 0.57M | 0.60 | — | — | — |
| battle-reviewer | 39 | 0.11M | 0.12 | — | — | — |
| chronicle-author | 7 | 1.10M | 1.13 | — | — | — |
| layer agent | 18 | 0.24M | 0.23 | replaced by `layer` | 0 | 0 |

The pilot (Blackbeard, the Medellín Cartel, the Indo-European migrations, Lewis and Clark) cost about
half of what the seven comparable voyage, trade and migration stories of wave 2 did (1.80M, $1.61 per
author). Its reviewers cost more because they now must read the sources (see below).

## Where the tokens went

| Finding | Evidence | Change |
|---|---|---|
| Every turn re-reads everything before it | wide authors: 22 turns × ~82k context = 1.8M cache reads | fewer, fuller turns: batch sections, one brief |
| Authors carried a 57k example builder all session | `second_punic_war.py` read 40 times in 29 runs | `cheatsheet --wide`: an 11.6k sheet with a worked skeleton |
| Each helper was re-written in every builder | `_line`, `_sea`, `_hull` in 20 builders | `pipeline/map_stories/wide.py` |
| Research took about 9 calls, plus psql and `places` | 8.8 `research` calls per wide author | `brief`: overview, lead and every linked subject checked in one call |
| Keying a layer was agent work | 18 agents, 4.3M | `layer`: deterministic, with a coverage floor |
| Reviewers are cheap and catch a third | 6% of spend; 21 of 62 items corrected | kept, and made to read sources |
| Reviewers miss facts | independent checks found errors in 11 of 11 passed stories | a fact-check agent per story |

## What reviewers kept fixing

| Pattern | Example | Caught now by |
|---|---|---|
| Invented precision | "About 11:00" at Actium; Kut "8,000" for 13,000; "4 April" | `hints`: numbers, dates and clock times the sources never write |
| A polity outlined outside its years | the Holy Roman Empire in 1848; the Achaemenid Empire after 330 BC | `hints`: anachronism |
| A unit or place standing for a side's polity | the Army of Condé for Prussia at Valmy (now also flagged: Tsushima's two fleets) | `hints`: side-type |
| Dates that contradict each other | Plataea's "Late August" step before "Early–mid August" | `hints`: order checks the `date` fields; the labels stay the reviewer's |
| A warning CI fails on | eight stories passed review and then failed `MapStoryWarningsTest` | `check --strict` in both briefs |
| A shallow review | a 14-second PASS; the full review then made 7 fixes | the reviewer must read 3–6 sections and report `sections_read` |
| A subject the atlas lacks | sync refuses the story ("not in the atlas") | anchor to the leader or culture, or `catalogue import-slice` |
| A thin chronicle layer | da Gama keyed 1 of 16 steps | `layer` THIN below 30% |
| Helper scripts colliding | two agents wrote the same `gen.py` | helper files named after the slug, in the agent's own folder |
| A miscounted tally | the `fbf13d1` message (50/19 for 41/21) | `scripts/story-wave-stats.py` tallies the verdicts |

## The fact-check

The reviewer checks structure and lint; it is not a fact check. On 2026-11-28 independent agents
re-read eleven passed stories (five sensitive, six picked at random) against the same cached
articles and found material errors in every one. From wave 4 on, every story gets a third agent
after review: Opus, one story each, told the reviewer passed it and that earlier checks still found
errors, with the reviewer's tools and rebuild flow. It fixes in place and returns counts.

| Wave 4 (109 stories) | Found | Per story | Example |
|---|---|---|---|
| Wrong fact: date, number, place or actor | 777 | 7.1 | Bosworth: "Northumberland's signal goes unanswered"; he received Richard's signal and ignored it |
| Claim the article does not make | 997 | 9.1 | the opium ban of 1729 "weakly enforced" |
| Unattributed figure, loaded wording | 404 | 3.7 | "Callaghan meant to cross the T", which the source hedges |
| Wrong link | 75 | 0.7 | Senegal, Eritrea, Indonesia: modern states for Earhart's 1937 stops |
| Geometry | 807 | 7.4 | Assyria's Nile 90 km off the river; Motecuhzoma's death 72 km from Tenochtitlan |

Inverted facts were the most common serious kind: which side silenced which guns at New Orleans,
who had the cover at Shiloh, Rome's allies "kept in the field" after Cannae. Every story came back
FIXED, none CONCERN. Spot checks of three inverted-fact fixes against the articles (Bosworth, New
Orleans, Shiloh) and of six contact sheets found the fixes right. One side effect: told to keep
every claim to "the article", the checkers wrote "the article says" into reader text (183 times in
52 stories; 175 times in 74 older stories too). Reader text should name the historian, or say
"by one estimate", instead; the next run's prompt says so.

| Wave 4 cost (Opus 5.5 and Sonnet 5.5 list prices) | Billed per agent | $ per story | $ total |
|---|---|---|---|
| author + reviewer (Sonnet) | 0.74–0.95M + 0.19–0.25M | 0.57 | 62 |
| fact-check (Opus, 43 turns) | 5.45M | 3.22 | 351 |

The 204 stories of waves 1–3 outside the sample had only the reviewer.

## The tools

| Command (`python -m pipeline.map_stories …`) | What it does |
|---|---|
| `cheatsheet --wide` | Commands, vocabulary, kind notes and a worked skeleton that imports the `wide` helpers |
| `brief "<title>"\|Qid --links "A;B"` | Overview, lead, and one checked line per linked subject: class, dates, P625 point, DB type, existing story |
| `check --strict <json>` | Exit 1 on any warning: the same gate as `MapStoryWarningsTest`. Reader text that mentions the article, Wikipedia, the date line or the tools is a warning, so it fails here and in CI |
| `hints <json>` / `hints --all` | Reviewer and checker leads: anachronism, side-type, order, unsourced numbers, dates and clock times; modern states linked for old polities (`anachronism-link`), talk of the article or the tools in reader text (`meta`), a town or site placed far from its entity's point (`placement`), a sea route or fleet crossing land (`land`, with Natural Earth's land polygons in `output/map-stories/geo/`; migrations, campaigns and moves are checked too when at least 70% of the line lies at sea, marked `mostly-sea`) |
| `layer <json> --chronicle <slug>` / `layer --all` | Aligns steps with entries by shared Q-ids and wording, gated by year; prints `CHRONICLE_ENTRIES` and the coverage |
| `catalogue enumerate` | Candidates from the DB's entity types, the battle queue and Wikidata occupations |
| `catalogue resolve <tsv>` | A scout's titles → Q-ids through Wikipedia's own item link (never from memory) |
| `catalogue merge <tsv…>` | Sitelinks, article size, DB row; drops subjects that have a story; tiers and prices them |
| `catalogue triage-apply <merged> <verdicts…>` | Folds triage verdicts (keep / weak / drop, corrected kind and scope) in → `catalogue.tsv` |
| `catalogue summary` / `emit` | Counts and cost by theme; JSON items for a workflow's `args` |
| `catalogue import-slice --kind K` | A bulk slice that imports the missing subjects of one kind by explicit Q-id |
| `scripts/story-wave-stats.py <dir>` | Per agent type: turns, billed tokens, dollars and the verdict tally |
| `scripts/factcheck-ledger.py add/coverage/unchecked/slugs --checked/delta` | The fact-check ledger `pipeline/map_stories/factcheck.tsv`: which run checked which story; flags stories whose reader text shrank |

## The catalogue

`pipeline/map_stories/catalogue.tsv` ranks every candidate subject, so a wave starts from a list
instead of from memory. It was built on 2026-11-28 in four passes:

| Pass | What it does | Rows |
|---|---|---|
| Enumerate | DB entities of the story-shaped types (wars, rebellions, migrations, trade routes, epidemics, disasters, cultures, movements, empires that ended before 1950), the battle queue, Wikidata occupations (explorers, pirates, outlaws) | 1,253 + 188 |
| Scout | Seven agents list subjects per theme (piracy and crime, prehistory, exploration, migrations, trade and technology, disasters and science, conquests); `resolve` turns titles into Q-ids | 745 |
| Merge | Joins the three, drops subjects that have a story, prices and tiers the rest by sitelinks and article size | 1,817 |
| Triage | Eight Sonnet agents (0.5M in all) judge each non-battle row from their own knowledge: keep, weak or drop. Then every overlap cluster that triage demoted whole (Calico Jack, Anne Bonny and Mary Read; the five Barbary rows; the Sinaloa, Cali and Guadalajara cartels) gets its best-covered member back | 1,377 judged, 13 restored |

| Status | Rows | Meaning |
|---|---|---|
| `todo` | 471 (257 wide, 214 battles) on 2026-12-01 | Ready for a wave |
| `done:<slug>` | 275 | Has a story; set after waves 3, 4 and 5 (`emit` only takes `todo`) |
| `weak:<reason>` | 550 | Mappable but thin, very broad, or overlapping another row; a wave takes them last, or merges them |
| `dropped:<reason>` | 365 | Not a map story: a modern state, a concept, a single site, a person with no journey |
| `blocked:<reason>` | 184 | A thin article (153), before the timeline (30), no article (1) |

At wave 5's rate ($4.42 per story with the fact-check and the sensitive audits) the 471 `todo`
rows cost about $2,100. Battles never went through triage: they come from the
battle queue, which was already vetted. Triage worked from the agents' own knowledge, so it is a
first pass: the `weak` rows are where the next few hundred stories come from.

`emit` gives `description: yes` only when the row's atlas entity is the event itself (an `event_*`
type, a migration, a trade route or an epidemic). For a person, a polity, a culture, a place, or a
title that redirected into another article (`[article: …]` in the scope), the item carries a `note`
that the Q-id is the story's anchor, and the author leaves that entity's description alone.

## Running a wave

1. **Pick.** `catalogue summary`, then `catalogue emit --theme piracy-and-crime --tier AB --limit 40`.
   Mix kinds: battles cost a third of a wide story.
2. **Anchor.** Rows with `in_db n` need their subject imported (`import-slice`, then
   `python -m pipeline.bulk run <id>`) or an in-atlas anchor: a voyage hangs on its leader (as Magellan's
   does), a cartel on its head, a prehistoric movement on the culture it starts from.
   Then check descriptions: a subject whose entity already has a long description (the entity
   writer's, `attributes._description_by = writer:…`, or a `.md` with its Q-id) gets
   `description: no`, because `entities:sync-descriptions` would overwrite it. Battle authors always
   write one, so a battle item also gets a `note` to skip Step 4 and a `review_note` for the
   reviewer; before syncing, list the new `.md` files and remove any the wave was told not to write.
3. **Write, review, check.** A workflow `pipeline()` per item: author → reviewer, one redo on REDO,
   then the fact-check; at most about 300 items per workflow (each item is three agents; the cap is
   1,000). Stage the files by name.
4. **Layer.** `layer <json> --chronicle <slug>` for stories that tell part of a survey chronicle;
   attach only when the coverage is OK, and let the orchestrator paste `CHRONICLE_ENTRIES`.
5. **Land.** `map-stories:sync`, `entities:sync-descriptions`, then
   `php artisan test --filter MapStoryWarningsTest`, `scripts/story-wave-stats.py` on the run, the
   rows set to `done:<slug>` in `catalogue.tsv`, and a commit message that quotes its tally.

## Limits

| Limit | Effect | Workaround |
|---|---|---|
| The timeline reaches 3 million BCE, logarithmic before 10,000 BCE | scrubbing there lands on years rounded to two significant figures | none: a story step keeps its own year (-63,500 stays -63,500) |
| OpenHistoricalMap lacks some polities' borders | Nazi Germany outside 1940–41, the Kingdom of Italy, the Union | the story draws its own regions |
| `research --section` matches the first section that starts with the name | a broad name returns a long parent section and cuts the rest | name the subsection; one long section per call |
| Nominatim allows one call a second across all agents | `places` loops queue up | prefer the brief's P625 points |
