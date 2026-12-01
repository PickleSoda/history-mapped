# Story maps: the fact-check pass and wave 5 — Implementation Plan

> **For agentic workers:** the orchestrator (the main session) runs this plan; workflow agents do the
> checking and writing. Steps use checkbox (`- [ ]`) syntax. Nothing here launches before the user
> answers the decisions below.

**Goal:** every map story is fact-checked before it reaches readers, at a measured cost, by a checker
whose accuracy we have tested; reader text carries no "the article says"; then a fifth wave of new
stories runs on the improved pipeline.

```mermaid
flowchart TB
    D["Decisions D1–D6 (user)"] --> P0["P0 tools: checker agent, ledger, hints, distance check"]
    P0 --> P1["P1 calibration, report-only, about $80"]
    P1 --> G{"Thresholds met?"}
    G -->|"pick model, batch size, passes"| P2["P2 backfill: live 37, sensitive 20, rest 147"]
    G -->|"residual too high"| P0
    P2 --> P3["P3 wording cleanup on checked stories"]
    P3 --> P4["P4 author and reviewer rules"]
    P4 --> P5["P5 wave 5 (size: D6)"]
    P5 --> P6["P6 land; publish only checked stories"]
```

## Decisions for the user (recommended defaults in bold)

| # | Decision | Options | Recommended |
|---|---|---|---|
| D1 | Backfill scope | all 204 unchecked stories · live 37 + sensitive 20 only · none | **all 204, in tiers, with a cost stop** |
| D2 | How the checker model, batch size and number of passes are chosen | the thresholds in P1 decide · user decides after seeing P1 | **thresholds decide** (they are written below, before any run) |
| D3 | Budget ceiling for P1–P3 | a dollar figure | **$800**; stop and report at 80% |
| D4 | Download Natural Earth land polygons (public domain, a few MB; size confirmed before download) for a "sea route crosses land" check | yes · no (the agents keep checking by eye) | **yes** |
| D5 | Publication | publish only stories in the fact-check ledger · publish everything | **ledger only**: the 167 unchecked, unpublished stories stay off prod until checked |
| D6 | Wave 5 size | 0 · 60 · 150 | **60**, as a measurement wave on the new pipeline |

## Where we stand (2026-11-29)

| Group | Stories | Fact-checked | Live on prod (`origin/main` = 2d0181a) |
|---|---|---|---|
| Wave 4 | 109 | all (Opus, one per agent) | no |
| Sample and sensitive audits, waves 1–3 | 11 | yes | no |
| Waves 1–3, the rest | 204 | **no** | 37 (33 battles and the 4 ambient stories) |
| All | 324 | 120 | 37 |

What wave 4's fact-check taught (playbook: `docs/implementation-docs/story-waves.md#the-fact-check`):

| Finding | Number | Consequence for this plan |
|---|---|---|
| Errors the reviewer passed, per story | 28 (7.1 factual, 9.1 unsupported, 3.7 attribution, 0.7 links, 7.4 geometry) | every story needs the check |
| Counts mix material errors and tightening | one integer per category | split the schema (P0) so totals mean something |
| Cost per story, one story per agent | median $3.03; p10 $2.31; p90 $4.34; +$0.36 with a long description | quote ranges; calibrate batching (P1) |
| Both earlier cost estimates | off by about half | stop-gated launches (P2) |
| Checkers wrote "the article says" into reader text | 181 hits in 51 wave-4 stories; 39 in 10 audited older stories; 135 in 64 backlog stories | a wording rule (P0, P3) |
| Wrong fixes, over-deletion | not measured: about 1,000 claims removed, no before/after kept | diff guard (P0), residual check (P1) |
| A known residual | `chocolate` links modern Ivory Coast (Q1008) on a step dated 1911–1977 | the residual is not zero |
| Spot checks of the checkers | 3 of 3 inverted-fact fixes right; 6 of 6 contact sheets right | the checker is useful; how good is P1's question |

## Ground rules

- **Shared checkout** with peer session `history-mapped-c4`. Stage files by name; never `git add -A`;
  never move refs you don't own; check in with c4 before each commit; push only when the user asks
  (a push to main deploys).
- **Never stage or edit c4's files**: `api/resources/entity-descriptions/{constantinople,mali-empire,ming-dynasty,ottoman-empire,russian-empire}.md`,
  `api/resources/entity-profiles/`, `pipeline/{triage,writer,profiles}/`, `.claude/agents/entity-*.md`,
  the entity-phase model, migration, actions, commands and tests, and the web files listed in the
  session memory. Never stage `AGENTS.md`, `CLAUDE.md`, `api/AGENTS.md`, `raw_Q141562870.json`, `wd1.out`, `wd4.out`.
- **Running things:** PHP only in Docker (`docker compose -f docker/docker-compose.yml exec -T app …`);
  pytest only on targeted files under `scripts/capped.sh`; research only through the cached
  `pipeline.map_stories` tools, never WebFetch.
- **GitNexus:** `impact` before editing any symbol in `hints.py`, `lint.py`, `validate.py` or
  `MapStoryWarnings.php`; `detect-changes` before each commit.
- **Toolkit freeze:** while any workflow runs, no edits to `pipeline/map_stories/*.py` outside
  `stories/`, or to `MapStoryWarnings.php`.

## P0 — Tools before any spend (no agent cost)

- [ ] **P0.1 Durable checker.** Move the wave-4 fact-check prompt out of the scratchpad into
  `.claude/agents/story-fact-checker.md`, versioned. Input: `slugs:` (1–3), `mode: fix | report`,
  `leads:` (optional findings from an earlier report). It keeps the wave-4 standard and adds:
  - **The wording rule** (three cases, not a find-and-replace):
    | The claim is… | Reader text |
    |---|---|
    | supported plain fact | state it, without "the article says" |
    | contested, or a figure the article gives without a source | name the historian or body the article names; if it names none, move the claim to the uncertainty block as "an unsourced figure" |
    | contradicted within the source | the uncertainty block, both versions |
    Never mention the article, Wikipedia, the source, the map or the tools in reader text.
    Sensitive stories keep attribution even where a plain statement reads better.
  - **The split schema:** `material` {factual, inverted, numbers, attribution, links, geometry} and
    `tightening` (unsupported wording, precision trims), plus `removed_claims`, `wrong_fix_risk`
    (free text) and `unresolved`. Material means a reader would come away believing something false.
  - **Restraint:** keep a supported claim even when the source is terse; delete only what the article
    contradicts or never says; never delete a step's main event.
- [ ] **P0.2 Workflows in the repo.** `.claude/workflows/story-fact-check.js` (args: slugs, mode, batch
  size, model, sensitive list; `pipeline()` per batch; returns per-story results) and
  `.claude/workflows/story-wave.js` (author → reviewer → one redo → fact-check), replacing the
  scratchpad copies of `story-wave-4.js`.
- [ ] **P0.3 Ledger.** `pipeline/map_stories/factcheck.tsv` (slug, run, date, model, mode, material,
  tightening, removed_claims, text_delta_pct, verdict) and `scripts/factcheck-ledger.py`
  (`add <run results>`, `coverage`, `unchecked`, `slugs --checked` for prod sync). Seed it with the
  120 checked stories (wave 4 from `wave4-results.json`; the 11 audits by hand).
- [ ] **P0.4 Diff guard.** `factcheck-ledger.py add` computes each story's reader-text length before
  (HEAD) and after (working tree) and flags a shrink over 15%, or more than 10 removed claims. The
  orchestrator reads every flagged diff and restores supported claims that were cut.
- [ ] **P0.5 Meta-phrase hint.** `hints` reports reader text that mentions the article, Wikipedia, the
  source, the map, the date line or the tools. A hint, not strict: 355 hits stand today. It is
  promoted to `check --strict` and mirrored in `MapStoryWarnings.php` only after P3, with
  `MapStoryWarningsTest` green.
- [ ] **P0.6 Distance hint.** For every feature, note or step entity that links a Q-id with a DB point
  (or P625): flag a placed point farther than 10 km from it for a city, port or market and 25 km for a
  site, landfall or outbreak. This catches the recurring centroid error (a state's centroid used for its
  city). Regions and routes are exempt.
- [ ] **P0.7 Land check (only if D4 = yes).** Download Natural Earth 1:10m land once into
  `output/map-stories/geo/` (git-ignored). `hints` samples every `sea` route leg every 5 km and flags
  runs on land longer than 3 km, ignoring the first and last 5 km of a leg (ports).
- [ ] **P0.8 Tests** in `pipeline/tests/test_story_wave_tools.py` for P0.3–P0.7, run targeted under the cap.
- [ ] **P0.9 Baseline.** Run the new hints over all 324 stories and record the counts in the ledger
  notes: the deterministic error rate before any agent runs.

## P1 — Calibration (report-only, about $80, ceiling $100)

Report-only means the checker lists findings and edits nothing, so two checkers can read the same
story and an adjudicator can compare them. Each finding gets its step id, quote, correction and the
supporting source sentence.

| Test | Stories | Runs | Measures |
|---|---|---|---|
| C1 residual | 6 checked wave-4 stories: `the-holocaust`, `bosnian-war`, `battle-of-shiloh`, `battle-of-crete`, `cotton`, `chocolate` | 1 fresh Opus checker each | material errors still there after one pass, and errors the first pass introduced |
| C2 model | 6 live backlog stories: `battle-of-waterloo`, `battle-of-gettysburg`, `battle-of-lepanto`, `battle-of-hattin`, `black-death`, `indian-ocean-dhow-trade` | Opus and Sonnet on each | recall and precision against the adjudicated set; cost |
| C3 batching | 6 more live stories in 2 batches of 3: `battle-of-cannae`, `battle-of-zama`, `battle-of-carrhae`; `battle-of-austerlitz`, `battle-of-trafalgar`, `battle-of-navarino` | Opus, 3 per agent | cost per story; findings by position in the batch |
| Adjudication | the 12 stories with two or more finding sets | 1 Opus adjudicator each, against the source | labels each finding material, tightening or wrong |

**Thresholds, set before running:**

| Question | Rule |
|---|---|
| Passes | mean residual material errors per story ≤ 1: one pass for all. 1–3: a second pass for sensitive stories. > 3, or any wrong fix in a sensitive story: stop; rework the checker (P0.1) and re-run C1 |
| Model | Sonnet if it finds ≥ 85% of the adjudicated material errors Opus finds, its wrong-finding rate is no more than 5 points above Opus's, and it costs ≤ 60% of Opus. Otherwise Opus |
| Batch size | 3 per agent if cost per story ≤ 75% of single and the third story's material recall ≥ 85% of the first's. Otherwise 1 |

Outputs: `output/map-stories/factcheck/calibration.md` (tables, the decision, its cost), and the
finding lists kept as `leads` for the same stories in P2.

**Outcome (2026-11-30, run wf_fe3744cd-3b1, $55.63).** C3 ran on C2's six stories, so all three
checkers share one adjudicated reference.

| Test | Result | Decision |
|---|---|---|
| C1 residual | 3.0 material errors per story left by one pass; 2 introduced in Bosnian War | rework the checker (done: edits rest on a passage just re-read, conflicts go to the uncertainty block, a final diff review); re-test it on stage 1; a second pass for sensitive stories |
| C2 model | Opus 94% recall, 3% wrong, $2.44; Sonnet 31%, 29% wrong, $0.39 | **Opus** |
| C3 batch | three per agent: 61% recall, $1.62 | **one per agent**. The written rule said three, but it compared positions within a batch, not batch with single |

## P2 — Backfill (204 stories, stop-gated)

Mode `fix`, with the settings P1 chose. The 12 backlog stories from C2 and C3 go first, with their
adjudicated findings as `leads`; C1's six wave-4 stories get their residual findings fixed in the same
run.

| Tier | Stories | Why first |
|---|---|---|
| T1 live | 37: 33 battles and the 4 ambient stories, all on prod now with unknown errors | readers see them today |
| T2 sensitive | 20 unpublished: `alhambra-decree`, `atlantic-slave-trade`, `deportation-of-the-crimean-tatars`, `expulsion-of-the-acadians`, `expulsion-of-the-moriscos`, `jewish-exodus-from-arab-and-muslim-countries`, `kindertransport`, `population-exchange-between-greece-and-turkey`, `trail-of-tears`, `smallpox-in-the-americas`, `scramble-for-africa`, `great-famine-ireland`, `great-trek`, `great-migration-african-american`, `early-muslim-conquests`, `first-crusade`, `world-war-ii-in-europe`, `siege-of-baghdad-1258`, `battle-of-badr`, `battle-of-kosovo` (`siege-of-tenochtitlan` is in T1) | the sensitive-subject rules; always Opus; a second pass if P1 says so |
| T3 the rest | 147 | in catalogue-theme batches, so a batch shares context |

- [ ] **Stage 1:** the first 20 stories (calibration stories plus T1). Run `story-wave-stats` on the
  partial run. Go on only if the mean cost per story is within 25% of P1's estimate and the projected
  total stays inside D3.
- [ ] **Stage 2:** the rest of T1 and T2. **Stage 3:** T3, stopping at 80% of the D3 budget to report.
- [ ] **After each stage:** `check --strict` on every touched story, `factcheck-ledger.py add`, read
  the flagged diffs (P0.4), `map-stories:sync --slug …`, `entities:sync-descriptions`,
  `php artisan test --filter=MapStoryWarningsTest`, then commit by name with the stage's tally.

**Cost:** 204 × $2.31–4.34 = **$470–890** at wave 4's single-Opus rate (likely about $620). Batching or
Sonnet, if P1 allows, lowers that; the stage-1 measurement replaces this estimate.

**Outcome (2026-11-30): stopped at the 80% mark ($644 of $800) with 145 of 204 done; 59 left.**

| Stage | Stories | Cost | Material errors fixed per story | Commit |
|---|---|---|---|---|
| 1 | 20 live + the 6 C1 stories, adjudicated leads | $62 | ~17 (live) | 962c92d |
| re-test + targeted second pass | 6 + 5, then The Holocaust | $32 | residual 3.0 → 1.83, then fixed | 962c92d |
| 2a | 16 live | $42 | ~16 | b3871b9, 7cbc6c9 |
| 2b | 21 sensitive (5 with an in-run second pass), Teutoburg and Zama second pass | $81 | ~20 | 943593b, dfa72ca, 77aaae9 |
| sensitive audit + targeted fixes + final audit of 4 | 21, 18, 4 | $109 | residual 2.7 one pass / 0.8 two passes → fixed | same |
| 3a | 50 | $138 | ~16.5 | 14c9810 |
| 3b | 38 + 3 second passes + Adwa geometry | $126 | ~18.6 | (this stage) |

All 37 live stories and all 21 sensitive stories are checked; every sensitive story was also audited
by a fresh report-only check and an Opus adjudicator. The ledger counts 265 of 324 stories checked.
The 59 left are T3 stories (explorers, pirates, trades, migrations, late battles): about $165 at
$2.80 a story.

**2026-11-30, the user raised the cap and asked to carry on.** New cap $1,050: the independent audit
(report check, adjudicator, targeted fix) of the 14 older sensitive stories that only the wave-3/4
checker saw plus Bosnian War, then the 59, then c4's unused description leads on four wave-4 stories,
then P4.

**Final outcome (2026-11-30): $1,003 of $1,050. Every story checked; P1–P4 done; P6 published 2026-12-01. P5 (wave 5) done locally 2026-12-01: 60 stories, $265, see P5.**

| Step after the raise | Stories | Cost | Result |
|---|---|---|---|
| Audit of the older sensitive stories (report check + adjudicator) | 15 | $41 | 3.9 material errors per story left by the first checker (Six-Day War 0) |
| Targeted fixes, then a second audit of the five heaviest and a last targeted pass | 14, 5, 5 | $43 | second audit: no introduced error, 1-2 misses each, fixed |
| Stage 4: the last 59 backlog stories + four description-lead passes | 63 | $207 | ~18 material errors per story; all 324 stories now have a fix-mode check |
| Second passes (Leif Erikson, Lewis and Clark, Rum-running, Champlain's map) | 4 | $7 | two clean, Lakota standoff restored, one unsupported clause cut |
| P3 wording pass: no reader text mentions the article, the map or the tools | 52 | $27 | 0 `meta` hints left |
| Map-and-link pass on the 35 wave-4 stories checked before `hints` measured land | 35 | $34 | 137 geometry faults (sea legs over land) and 32 anachronistic links fixed |

A last hand pass (no agents) replaced "X is not recorded" with "X is a reconstruction" in 19
stories where the wording pass had turned "the article does not say" into a claim about the
historical record, and gave Lesnaya's 28 September as the Julian date it is.

Open:
- `hints` after all passes: 0 `meta`; 50 `land` lines in 13 stories, 11 `anachronism-link`, 21
  `placement` (most stand by design: overland spreads, rivers, forward references).
- Done 2026-12-01: `meta` is a warning in `validate` and `MapStoryWarnings::META`, so `check --strict`
  and CI fail on it (all 324 pass); `hints land` also checks migrations, campaigns and moves that
  run at least 70% at sea (`mostly-sea`). Of its 91 new lines, five real sea legs were fixed by hand
  (Halifax twice, the Dardanelles, Octavian round the heel and Crete, Hannibal to Croton); the rest
  are island hops, rivers, coastal ports and real overland legs. The other leftover hints were
  triaged: rivers, overland lanes, forward links ("later state") and DB date edges. Brattahlíð
  (Q798672) and the Lewis and Clark Expedition (Q505802) were imported (slices
  `story-subjects-places`, `story-subjects-expeditions`) and the stories now link them.
- CONCERN rows for Cannae, Carrhae, Megiddo and Granicus (disclosed reconstructions).
- Wave 5 (P5) done locally 2026-12-01 (not deployed); the plan moves to the archive once it ships.

## P3 — Wording cleanup on stories already checked

The 61 checked stories with meta-phrases (51 from wave 4 with 181 hits, 10 audited earlier with 39);
P2's checker handles the backlog.

- [ ] A script lists every hit with its builder file, line, step id and the sentence, plus the source
  sentence it leans on (`hints` from P0.5).
- [ ] **Sensitive stories** (15 of the 16 checked sensitive stories have hits): the Opus checker in
  `fix` mode with `leads` = the hits only.
- [ ] **The rest:** a Sonnet pass, 5 stories per agent, the three-case rule only, no other edits.
  Measure the first 5 stories before running the rest; expected under $30 in all, not yet measured.
- [ ] Done when the meta-phrase hint reports 0 across all 324 stories. Then promote it to strict and
  mirror it in PHP (P0.5).

## P4 — Upstream: fewer errors to check

- [x] Add to `wide-story-author.md`, `battle-author.md` and both reviewer docs the patterns the
  fact-check kept fixing, each with a wave-4 example:
  - inverted actions (who signalled, attacked or silenced whom);
  - date labels more precise than the source;
  - contested numbers without their source;
  - a modern state linked for a historical polity;
  - a state centroid used for a city;
  - sea legs across land.
- [x] Reviewers must resolve every `hints` lead, or say why it stands; wave 4's reviewers ignored
  anachronism leads.
- [x] The author returns a support map: for each step, the article section each claim comes from. The
  reviewer checks it against the source; the checker reads it.
- [x] Done 2026-11-30: the authors keep the support map as a `SUPPORT:` block in the builder's docstring
  (not in the return lines), and `story-wave.js` now runs the audit route (report check, adjudicator,
  targeted fix) on every sensitive item after its fix pass.

## P5 — Wave 5 (size from D6)

- [x] `catalogue emit` from the 531 `todo` rows (305 wide, 226 battles), tier A first, mixing kinds.
  Picked 60: 48 wide (18 not wars) and 12 battles; nothing after 2000, no subject that repeats a
  story (Timurid Empire, Cortés, Homo erectus, Protestantism, American Revolution, Seljuk dynasty).
  Five subjects were imported first (slices `story-subjects-wave5-*`). The Romani story hangs on the
  Romani language, because the atlas has no type for a people.
- [x] Run `.claude/workflows/story-wave.js` (P0.2): author → reviewer → fact-check, with the P1 settings.
  A 6-story pilot `wf_3bb7afe7-f75` ($34), then 54 stories in `wf_ecd398b7-4bd` ($231); 13 sensitive
  items took the audit route. The other session's writer had already written long descriptions
  for 54 of the 60 subjects, so only 4 stories wrote one (Aliyah, the Hungarian conquest, Mohács,
  the German Revolution); the rest carry `description: no`, and battles get a note to skip theirs
  (`review_note` tells the reviewer). One pilot battle author wrote one anyway; it was removed.
- [ ] **Success measure:** material errors per story at the fact-check at least a third below the
  backfill's rate, which shows P4 worked. Cost at wave 4's rates: $3.79 per story (60 stories ≈ $230).
  **Not met (2026-12-01):** 13.4 per story against the backfill's 17.9 in the same six categories,
  25% lower. Wrong facts fell from 6.5 to 3.8, misattributions from 2.9 to 1.6 and wrong links from 0.8 to
  0.4, but map errors barely moved (6.0 to 5.3) and contested numbers rose (1.4 to 1.9). The 13
  sensitive audits then confirmed 54 more, 4.2 per story (the pilot's three 5–6 each), all fixed
  by the targeted pass. Cost $265, $4.42 per story.
- [x] Land as in P2; mark the rows `done:<slug>` in `catalogue.tsv`. All 60 pass `check --strict`;
  two fact-checks ended CONCERN on points left as disclosed reconstructions (the Seljuk march through
  Georgia; the Irodo point on Madagascar).

## P6 — Land and publish (only when the user asks to deploy)

- [x] Docs: the playbook's fact-check section (calibration results, the ledger, the wording rule);
  `docs/architecture/map-stories.md` "What exists"; `docs/plans/STATUS.md`.
- [x] Published 2026-12-01 (Tbilisi) with the user's go-ahead: main c4095f90, then a full content
  replace from the local DB, which carried the story subjects, tags and descriptions; all 324
  stories are checked, so D5 holds for every one. Superseded plan for the record: on prod, the bulk slices that import the story subjects
  (`story-subjects-migration`, `-trade-route`, `-resources`, `-migration-2`, `-cultures`, `-war`,
  `-religion`) before `map-stories:sync --slug $(factcheck-ledger.py slugs --checked)`; then
  `entities:sync-descriptions`, `tags:sync` and the migrations listed in the session memory.
- [ ] Move this plan to `docs/archive/` when it ships.

## Not in this pass (noted)

| Item | Size | Note |
|---|---|---|
| Heavy payloads | Cook's second voyage 458 KB, Ibn Battuta 396 KB, Drake 209 KB | densified routes repeat per step; a separate slimming change |
| Highlighted polities with no outline | 15% of shown step entities draw nothing (16% in older stories) | border data gap (OHM); not a story error |
| Linked Q-ids missing from the atlas | 109 in wave 4, 208 in older stories (5–7%) | a bulk slice could import them; they render as plain names today |

## Cost summary

| Phase | Agents | Estimate | Measured basis |
|---|---|---|---|
| P0 | none | $0 | orchestrator work |
| P1 | about 30 | about $80 (ceiling $100) | wave-4 checker $3.03 median |
| P2 | 70–204 | $470–890 before P1's choices | wave-4 p10–p90 |
| P3 | about 15 | under $50 (unmeasured; the first 5 stories set it) | none yet |
| P5 | 3 per story | about $230 for 60 stories | wave 4: $0.57 writing + $3.22 checking |
| **P1–P3** | | **about $600–1,000** without savings; D3 caps it | |
