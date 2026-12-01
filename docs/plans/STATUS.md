# Plan Status Index

> **Verified:** 2026-07-05 against the live codebase (`api/`, `web/`, `pipeline/`); previous full pass 2026-06-15.
> **Partial update 2026-11-14** (docs review): public site, atlas tiles and map stories shipped and deployed 2026-11-03; production table refreshed; the standalone relationship-resolution commands exist.
> Plan checkboxes/headers are not authoritative — this index reflects what actually exists in code.
>
> Legend: ✅ Executed · 🟡 Partial (work remains) · ⬜ Not started

## How to read this

- **`docs/plans/*.md`** — the live product backlog. The OHM program keeps its `ohm-phase-N-*` names; cross-cutting efforts are named by topic. Fully-executed roadmap plans were moved to [`../archive/plans/`](../archive/plans/).
- **`docs/superpowers/plans/*.md`** — dated agent-driven implementation plans, each paired with a design spec in `docs/superpowers/specs/`. Completed plans + their specs were moved to [`../archive/superpowers-plans/`](../archive/superpowers-plans/) and [`../archive/superpowers-specs/`](../archive/superpowers-specs/).
- Only **in-progress / not-started** work remains in the live folders, so they read as the backlog.

---

## Live product backlog (`docs/plans/`)

| Plan | Status | Notes |
|------|--------|-------|
| [map-query-optimization](map-query-optimization.md) | 🟡 | Index/payload plumbing shipped; live remainder tracked in the superpowers map-bbox plan (resolver, spatial builder, MVT/caching, MQ-2 dashboard fetch). |
| [agentic-pipeline-improvements](agentic-pipeline-improvements.md) | 🟡 | Write-path (PP-1/2/3/4/7) fixed; confidence rework (PP-5) + structured I/O, checkpointing, observability, caching not started. |
| [pipeline-data-quality-remediation](pipeline-data-quality-remediation.md) | ⬜ | Empirical baseline from a real langgraph dataset. F1 OHM gate (places), F2 CE/BCE sign, F3 date precision, F4 ranking, F5 shallow text, F6 recall loop. |
| [bug-report](bug-report.md) | 🟡 | ~70% fixed. Open: **backend** MQ-2 (dashboard repoint), MQ-3/4/5/12/19 (perf rewrites, risky); **admin FE** FE-1…FE-11; **pipeline** PP-5/8/9/10/11/12. |
| [ohm-phase-2-timeline-map-interaction](ohm-phase-2-timeline-map-interaction.md) | 🟡 | Selection + relationship-geometry done; UI extraction (2.1), source/target distinction (2.4), FE interaction tests (2.5) remain. |
| [ohm-phase-3-reference-existing-ohm-objects](ohm-phase-3-reference-existing-ohm-objects.md) | 🟡 | Backend (`entity_geo_refs`, resolve-ohm-feature) done; editor attach/search/remove UI + OHM retrieval expansion remain. |
| [ohm-phase-4-ohm-id-editor-integration](ohm-phase-4-ohm-id-editor-integration.md) | ⬜ | No iD editor surface / postMessage bridge yet. |
| [ohm-phase-5-change-requests-and-contribution-pipeline](ohm-phase-5-change-requests-and-contribution-pipeline.md) | ⬜ | No change_requests tables/models; depends on Phase 4. |
| [experimental-inferred-boundary-fallback-pipeline](experimental-inferred-boundary-fallback-pipeline.md) | ⬜ | Explicitly experimental; no `pipeline/inference/` yet. |

### Executed roadmap (archived → [`../archive/plans/`](../archive/plans/))

`01-foundation-setup` · `02-app-scaffolding` · `03-runtime-and-client-alignment` · `04-entity-data-model` · `05-api-layer` · `06-entity-model-simplification` · `07-geoshape-territory-auto-population` · `08-ohm-phase-0-stabilize-rendering` · `09-ohm-phase-1-ohm-basemap-and-timeframe` · `15-ohm-bulk-border-ingestion` · `16-openapi-docs-exposure` (commit `fd6b69f`) · `17-rbac-write-authorization` (commit `7190bb2`) — all ✅ verified shipped.

---

## Active agent-driven plans (`docs/superpowers/plans/`)

| Plan | Status | Remaining |
|------|--------|-----------|
| [2026-04-08-entity-show-edit-crud-alignment](../superpowers/plans/2026-04-08-entity-show-edit-crud-alignment.md) | 🟡 | Geometry-period CRUD + timeline reads shipped; **hierarchy controls** (`parent_entity_id`/`successor_entity_id` in `entity-form.tsx`) not built; note those columns do not exist (hierarchy is modelled as `part_of` / `succeeded_by` relationships). |
| [2026-06-02-ohm-border-event-extraction](../superpowers/plans/2026-06-02-ohm-border-event-extraction.md) | 🟡 | Extractor/scan/build + CLI exist; **enrich path is a stub** (`search_event_by_title` raises `NotImplementedError`). |
| [2026-06-12-agentic-pipeline-write-path](../superpowers/plans/2026-06-12-agentic-pipeline-write-path.md) | 🟡 | Write-path gating + error capture + dead-code removal done; **state reducers (T10) and SqliteSaver checkpointer (T12)** deliberately not adopted; verify T4/T9/T13/T15. |
| [2026-06-12-confidence-scoring-rework](../superpowers/plans/2026-06-12-confidence-scoring-rework.md) | ⬜ | Entire plan open — `validate.py` still seeds flat `0.95`; no weights/flags/scorer/hard-block. Depends on the write-path sub-project. |
| [2026-10-18-content-bundles-export-validate](../superpowers/plans/2026-10-18-content-bundles-export-validate.md) | 🟡 | Part 1 built: `content:export` + `content:validate`, format guide [schemas/content-bundle.md](../schemas/content-bundle.md). **Import (part 2) not started.** Spec: `2026-10-18-content-bundles-import-export-design`. |
| [2026-11-29-entity-enrichment-pass-2](../superpowers/plans/2026-11-29-entity-enrichment-pass-2.md) | 🟡 | Mostly done and on prod since the 2026-12-02 content load. Shipped: band 1 audited (0.04 wrong per entity); W1 dated 450k relationships; band 2 ranks 1–600 got full texts; ranks 601+ and band 3 got Haiku summaries; 1,128 profiles; ≈ 47k campaign relationship texts. W2 corrections: 360 of 680 applied locally on 2026-12-02, 302 parked; they ship with the next load. **On hold (user, 2026-12-02):** 1,416 profiles (≈ $800), band-2 descriptions past rank 600 (≈ $820), bands 3–4 summaries (≈ $325), Wikidata link texts (≈ $280). Runbook: [entity-writer-runbook](../implementation-docs/entity-writer-runbook.md). |
| [2026-10-31-map-story-schema-v2](../superpowers/plans/2026-10-31-map-story-schema-v2.md) | ✅ | Shipped: pipeline/API validators, web renderer, five battles upgraded. On main and deployed 2026-11-03. |
| [2026-10-31-generic-map-stories](../superpowers/plans/2026-10-31-generic-map-stories.md) | 🟡 | Schema 3 is built: chronicle layers, dated steps, step entities, routes/regions, the ambient endpoint and layer, and 4 samples. Story waves 2026-11-28/29: 324 stories (88 battlefield, 236 wide), 20 chronicle layers, 9 short story chronicles, 4 new curated sets, all independently fact-checked and **deployed 2026-12-01** ([fact-check plan](../superpowers/plans/2026-11-29-story-fact-check-and-wave-5.md)); wave 5 added 60 more on 2026-12-01 (384 in all, checked, deployed 2026-12-02); agents `wide-story-author`/`-reviewer`, `chronicle-author`/`-reviewer`; search covers story and chronicle text. Wave tooling (`brief`, `hints`, `layer`, `check --strict`, `cheatsheet --wide`, `catalogue`) and the candidate catalogue: [Story waves](../implementation-docs/story-waves.md). **Remaining:** arrows in side-less stories; antimeridian; regional winds. |
| [2026-10-31-map-story-admin-and-ai-editing](../superpowers/plans/2026-10-31-map-story-admin-and-ai-editing.md) | ✅ | Admin editor with live SPA preview, revisions, export/sync policy, builder protection, and 4 AI tools. Deployed 2026-11-03 (`VITE_ADMIN_ORIGINS` falls back to the API origin, which is right for prod). |
| [2026-10-31-identity-audit](../superpowers/plans/2026-10-31-identity-audit.md) | 🟡 | `pipeline/audit` is built. 2,569 safe fixes applied locally. **User:** 119 merges (42 high reviewed), type, relation and text flags; prod gets the fixes with the next content load. |
| [2026-10-31-battle-bulk-run-readiness](../superpowers/plans/2026-10-31-battle-bulk-run-readiness.md) | 🟡 | Tooling and Sonnet author/reviewer agents are built. Pilot measured 2026-11-01 (Carrhae, Navarino, Blenheim): 0.3M tokens and 1–3 min per author on the first pass, which came out thin. With the raised depth floor (runbook §5), it took 0.7–1.0M and 4–5 min for Opus-like depth, against the 8M / 15 min target. **Remaining:** the first full batch from `queue.tsv`. |
| [2026-06-12-map-bbox-query-optimization](../superpowers/plans/2026-06-12-map-bbox-query-optimization.md) | 🟡 | Phases 1–3 shipped. **Remaining:** single-statement `ResolveOhmFeatureAction` (T12), EntityBuilder spatial EXISTS/LATERAL rewrite (T13), destructive borders-from-OHM storage migration (T15–17), admin dashboard FE (T10/11, intentionally skipped). |
| [2026-10-31-atlas-tiles-ohm-correlation](../archive/superpowers-plans/2026-10-31-atlas-tiles-ohm-correlation.md) | ✅ | Merged to main 2026-11-01 and deployed 2026-11-03; spec and plan archived. The first prod tiles failed with `Cannot find SRID (3857)` (prod's `spatial_ref_sys` was empty); migration `2026_11_03_000001_ensure_tile_srids` fixed it. Shipped: `tiles` schema and `tiles.atlas_entities` MVT (rank cap per tile and century, ETag, `has_map_story`); Martin 1.16.1 sidecar and Caddy `/tiles`, or the app serving the same tiles itself (`TILES_DRIVER=martin|app` in `docker/.env.prod`, `api/routes/tiles.php`; Martin runs only as the driver); SPA tile mode behind `VITE_MAP_TILES_URL`; signed-`osm_id` resolver and click resolution; OHM label/polygon highlight with two-way hover; `ohm-links` Overpass fetch and `pipeline:import-ohm-links`; CI deploy recreates caddy + martin. Contract: [schemas/atlas-tiles.md](../schemas/atlas-tiles.md). Prod: the SPA is built in CI into the `web` image (2026-11-01, after an on-droplet `vite build` hung a deploy); tile mode is on only when the repository variable `VITE_MAP_TILES_URL=https://<APP_DOMAIN>/tiles` is set. Backfill (dev DB, 2026-10-31): 4,476 refs created, 3,120 updated; entities with an OHM ref 3,305 → 3,593; polities linked 766 → 958; refs with years 0 → 7,391 / 7,781; linked tile features 62 → 299. **Remaining:** the same backfill on prod, then `map-stories:relink` (dated step borders read the filled temporal years). **Follow-ups:** ~3,294 OHM-linked entities have no map geometry (only 41 have a location point, so `entity:backfill` cannot place the rest; a cheap next step is fetching `out center` for linked refs); a `tiles.story_features` source over `map_stories.ambient_steps` once ambient stories grow beyond a handful; one shared signed-id helper (`map-story/layers.ts` and `ohm-resolve.ts` each convert `relation/123`); `story_slug`/`story_kind` on entity tiles; live-network tests in `pipeline/tests/test_ohm_borders_cli.py`; a read-only DB role for Martin. |
| [2026-11-01-public-site](../archive/superpowers-plans/2026-11-01-public-site.md) | ✅ | On main (cd9039f, then 8ab3fcc) and deployed 2026-11-03; plan and spec archived 2026-11-14. `/docs` was restructured on 2026-11-14 into 28 pages in 7 sections. Shipped: landing at `/`, the atlas at `/app` (a query string on `/` redirects there), site frame, standalone `/entities/:id` and `/chronicles/:slug` through a link-mode context, `/browse` (tag facets, chronicles, battle maps, curated sets), `/docs` rendered from 15 repo markdown pages with mermaid, `GET /api/v1/map-stories` index, `collections` table + `collections:sync` from `api/resources/collections/*.json` (7 seed sets, refs by Wikidata id) + `GET /api/v1/collections`, backend links to `/app`, docs-only chunks out of the service-worker precache, the atlas as a lazy chunk. Since 2026-11-22 every control on the entity and chronicle pages that opens another page is an `<a href>` on the site (`PageLink`), so crawlers follow it. Spec: [archive/superpowers-specs/2026-11-01-public-site-design.md](../archive/superpowers-specs/2026-11-01-public-site-design.md). **Follow-ups:** landing copy (`TODO(copy)` in `LandingPage.tsx`); no prerendering (landing, docs and browse could be prerendered; entity pages would need SSR); admin UI for curated sets; collection covers have no image until the entity summary carries one; the university report (PDF) was deferred. |

### Completed this cycle (archived → [`../archive/superpowers-plans/`](../archive/superpowers-plans/))

`2026-06-09-historical-entity-agentic-pipeline` · `2026-06-10-chronicle-model-implementation` · `2026-06-11-chronicle-id-resolution` · `2026-06-11-chronicle-model-extension` · `2026-06-12-chronicle-data-model-completion` · `2026-06-12-temporal-semantics-unification` · `2026-06-19-bottom-timeline-timescope` · `2026-06-19-mobile-responsive-drawer` · `2026-06-24-admin-ai-agent` · `2026-06-24-ai-create-mode` · `2026-06-24-ai-sessions-phase-a` · `2026-06-25-create-with-ai-page` (Phase B) · `2026-06-25-ai-sessions-replay-phase-c` · `2026-06-25-ai-sidebar-sessions-phase-d` · `2026-07-04-web-pwa-caching` · `2026-07-10-web-warm-theme-dark-mode` · `2026-07-11-admin-dashboard-map-and-branding` — all ✅ (verified against merge commits and live code, 2026-07-05). Their design specs moved to [`../archive/superpowers-specs/`](../archive/superpowers-specs/).

The AI program (admin agent → create mode → sessions phases A–D) is now operated per
[../implementation-docs/admin-ai-agent.md](../implementation-docs/admin-ai-agent.md); the Atlas SPA timeline/mobile work is described in
[../architecture/frontend-app.md](../architecture/frontend-app.md).

### Design specs without an active plan (`docs/superpowers/specs/`)

Forward-looking / partial design material kept live for direction:

- **Web/Atlas frontend foundation**: `2026-06-12-web-interaction-model-design`, `2026-06-12-web-frontend-design-brief`, `2026-06-13-atlas-frontend-plumbing-design` — the SPA foundation they describe has since shipped (shells, timeline, chronicle player); kept live as the design rationale → see [architecture/frontend-app.md](../architecture/frontend-app.md) for the as-built description.
- **`2026-06-28-ai-proposal-visual-diff-design`** — visual (field-level) diff in the AI proposal apply UI. **Not implemented** (proposal cards render only `human_diff.summary` text); no plan yet.
- **`2026-06-02-standalone-relationship-resolution-design`** — the standalone `pipeline:resolve-relationships` and `pipeline:report-relationship-hints` commands now exist (checked 2026-11-14). Compare with the spec before archiving it.
- **`2026-06-12-audit-open-questions-decisions`** — cross-cutting decision record.
- **`2026-11-20-discover-feed-design`** — the Today cards on the browse page and in the atlas sidebar (on this day, meanwhile, the daily expedition, for you). **Built and verified locally 2026-11-20; not yet committed or deployed.** As built: [architecture/discover.md](../architecture/discover.md); the spec's §10 lists where the build differs. Archive it once it is deployed.

---

## Production: steps and decisions (updated 2026-11-14)

Main 8ab3fcc is deployed (2026-11-03, 12:25 UTC): tiles, the CI-built SPA, the tile driver and the public site.
Steps, in order, with who does what:

| # | Step | Owner | State / decision |
|---|------|-------|------------------|
| 1 | Set GitHub repository variables `VITE_API_URL=https://api.historymapped.org` and `VITE_MAP_TILES_URL=https://api.historymapped.org/tiles` (Settings → Secrets and variables → Actions → Variables). `VITE_APP_NAME` is unused by the SPA; `VITE_ADMIN_ORIGINS` defaults to the API origin. | user | ✅ Set 2026-11-03. |
| 2 | Push the branch to `main`; CI builds the `api` + `web` images and deploys (`web-dist` → `migrate` → `up -d` → recreate caddy + martin). Then check `https://api.historymapped.org/tiles/atlas_entities` (TileJSON) and `/tiles/atlas_entities/0/0/0` (200, `application/x-protobuf`). | user says go; Claude pushes | ✅ Deployed 2026-11-03 (CI 41617227708). Tile 500s fixed by the SRID guard migration, deployed in 8ab3fcc. Never re-run the old failed run 41291976458. |
| 3 | Tile driver | decided | ✅ `TILES_DRIVER` stays `martin` on prod (own pool and cache; Octane has one PHP worker per vCPU). `app` is the fallback: one env line, no SPA rebuild. |
| 4 | GHCR `web` package visibility | watch | ✅ The 2026-11-03 deploys pulled the image. If a future deploy fails at `compose pull`, check the package visibility (or set `GHCR_USERNAME`/`GHCR_TOKEN`). |
| 5 | Map stories on prod (`map_stories` is empty) | user | ✅ Done by hand 2026-11-03: 12 stories synced, 11 descriptions set (after the `.dockerignore` fix in 8ab3fcc). Not a post-deploy step: re-run after new story files ship. |
| 6 | OHM link backfill on prod (`pipeline:import-ohm-links` + `map-stories:relink`) | user decides | ⬜ Recommended: skip it; the next full content load carries the 2026-10-31 backfill, the 1,063 deactivated name-only refs and the new map points. Alternative: scp `output/ohm_links/2026-10-31/ohm_links.jsonl` to `/opt/history-mapped/output/ohm_links/2026-10-31/` and run the import (auto mode denies ssh/scp to the droplet; needs a permission rule or the user's terminal). |
| 8 | Public site branch `feat/public-site` (landing at `/`, atlas at `/app`, `/browse`, `/docs`, curated sets) | user says go; Claude pushes | ✅ Deployed 2026-11-03 with the tiles. The `migrate` job runs `collections:sync` on every deploy. |
| 7 | Full content load to prod | user | ⬜ After the peer session reports the local DB final (date/QID/merge cleanup, backfill_geo). Pull prod's approved contributions first ([content-data-transfer](../implementation-docs/content-data-transfer.md)); `load-content-on-droplet.sh` repairs sequences. |

## What still needs execution (priority view)

**Pipeline / data quality**
- `confidence-scoring-rework` (⬜) — replace the flat 0.95 floor with weighted scoring + hard-blocks. Highest-leverage data-quality gap.
- `ohm-border-event-extraction` enrich stub (🟡) — wire live Wikidata event search.
- `agentic-pipeline-improvements` P3+ (🟡) — structured LLM I/O, checkpointing, observability.

**Map / API performance**
- Single-statement `ResolveOhmFeatureAction` (T12), EntityBuilder spatial EXISTS/LATERAL (T13) — perf, optional.
- Borders-from-OHM storage cleanup (T15–17) — destructive; serving path already correct, low urgency.
- MQ-2 (dashboard unbounded `/entities/map/year` fetch) + MQ-15 (display_priority NULLS ordering).
- Atlas tiles follow-up: give OHM-linked entities without map geometry a point (≈3,294 on 2026-10-31, before the 2026-11-01 geo backfill; re-measure).

**Frontend (admin)**
- FE-1 admin date padding, FE-5/7/10/11 viewer bugs (bug-report).
- Entity-form hierarchy controls (2026-04-08 plan).
- Phase 2 UI extraction + interaction tests.

**Editorial / contribution program (OHM phases 4–5)**
- iD editor integration (phase 4), change-requests pipeline (phase 5) — large, not started.

**Experimental**
- Inferred-boundary fallback pipeline — explicitly experimental, no code.
