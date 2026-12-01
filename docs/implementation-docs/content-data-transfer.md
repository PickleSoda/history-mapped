# Content Data Transfer — Dump Local DB → Droplet Prod

How to ship the historical-atlas **content** (entities, relationships, geometry,
chronicles, reference tables) from a local Postgres to the production droplet.

## When you need this

The remediation tooling in [data-quality-runbook.md](data-quality-runbook.md) and
[entity-reresolution.md](entity-reresolution.md) writes **directly to the
database** — geometry copies, the −753 cleanup, century-parse fixes, event
locations, merges. Those changes are **not** reflected in the `output/` JSONL
artifacts, so re-running the Laravel import on prod will **not** reproduce them.
Once you've hand-fixed data, the DB *is* the source of truth, and the only way to
get it to prod is a **database transfer** — not a re-import, not a pipeline re-run.

The [deployment-runbook.md](deployment-runbook.md) only ever runs `migrate --force`
on prod; it never seeds content. So prod's **schema** matches local (same
migrations) but its **content** is empty/stale. That's exactly the case this guide
covers: load content into prod's already-migrated schema.

> Scope here: the **droplet, self-hosted `db` container**, where you
> have Postgres superuser. DO Managed Postgres has no superuser, so
> `--disable-triggers` fails — there you'd take a full `pg_dump --clean` instead.

---

## The strategy: data-only, into the existing schema

We dump **data only** (no schema, no extensions) and load it into prod's existing
migrated schema. This sidesteps every PostGIS/pgvector restore headache — we never
recreate tables, extensions, or `spatial_ref_sys`.

What's deliberately **excluded** from the dump, and why:

| Excluded | Why |
|----------|-----|
| `users`, `roles`, `permissions`, `model_has_*`, `role_has_permissions` | Keep prod's own admin accounts — don't clobber them |
| `stars`, `saved_folders`, `saved_folder_star`, `contributions` | Per-user data created on prod (saved items, suggested edits) — never overwrite it, and never ship local test rows |
| `collections` | Curated sets for the public site's browse pages. They ship with the code, not the content: the rows come from `api/resources/collections/*.json` through `php artisan collections:sync`, which the prod `migrate` job runs on every deploy (format: [collections.md](../schemas/collections.md)). Entity refs are Wikidata ids resolved when served and the table has no foreign keys, so a load neither carries nor truncates it: `output/truncate-content.sql` must not list `collections` |
| `agent_conversations`, `agent_conversation_messages`, `agent_proposed_changes`, `agent_proposed_change_parts` | AI assistant chats and the proposals made in them: per environment and per user (`user_id` points at local users, which are not transferred). Local test chats must not ship. No content table references them, so the load's `TRUNCATE … CASCADE` leaves prod's own chats alone; `output/truncate-content.sql` must not list them |
| `persona_conversations`, `persona_messages`, `persona_daily_usage` | "Talk with" chats with person entities: per user (`user_id` points at local users, which are not transferred), so local test chats must not ship. `persona_conversations` references `entities`, so the load's `TRUNCATE entities … CASCADE` **empties prod's chats** (and their messages): back them up before the load and restore them after (Step 3). `persona_daily_usage` references only `users` and survives |
| `oauth_clients`, `oauth_access_tokens`, `oauth_auth_codes`, `oauth_device_codes`, `oauth_refresh_tokens` | The MCP connector's OAuth state: secrets and tokens per environment. Local test clients must never ship; no content table references them, so a load leaves prod's alone |
| `map_story_revisions` | Edit history of map stories, per environment: its `user_id`s are local users (not transferred), it holds up to 50 full documents per story (large, and useless on prod), and prod keeps its own history. Note that the load's `TRUNCATE map_stories … CASCADE` empties prod's revisions anyway |
| `cache`, `cache_locks`, `jobs`, `job_batches`, `failed_jobs`, `sessions`, `password_reset_tokens` | Laravel runtime/volatile state — rebuilt on demand |
| `migrations` | Prod's migration ledger is managed by `migrate`, not us |
| `spatial_ref_sys` + `tiger.*`, `tiger_data.*`, `topology.*` schemas | PostGIS extension-owned; already present on prod, would conflict |

What's **included** — the 33 content + reference tables (2026-12-02): `entities`,
`economic_series`, `economic_series_sources`,
`entity_names`, `entity_personas`, `discover_anniversaries`,
`entity_aliases`, `entity_geo_refs`, `entity_locations`, `entity_phases` (also reloadable from files with `entity-profiles:sync`), `entity_tags`, `tags`,
`chronicle_tags`, `map_stories` (also reloadable from files with `map-stories:sync`; see the gotcha on admin edits below),
`entity_temporal_ranges`, `entity_timeline_entries`, `relationships`,
`geometry_periods`, `chronicles`, `chronicle_entries`,
`chronicle_entry_entities`, `sources`, `pipeline_relationship_hints`, and all
`ref_*` reference tables.

---

## Step 1 — Create the cleaned dump (local)

Read-only; safe to run anytime. Produces `output/history-mapped-content-<date>.sql`.

```bash
cd /path/to/history-mapped
STAMP=$(date +%Y%m%d)
OUT=output/history-mapped-content-$STAMP.sql
EXCLUDES="cache cache_locks failed_jobs job_batches jobs migrations \
password_reset_tokens sessions spatial_ref_sys users roles permissions \
model_has_permissions model_has_roles role_has_permissions \
stars saved_folders saved_folder_star contributions map_story_revisions \
collections agent_conversations agent_conversation_messages \
agent_proposed_changes agent_proposed_change_parts \
persona_conversations persona_messages persona_daily_usage \
oauth_clients oauth_access_tokens oauth_auth_codes oauth_device_codes oauth_refresh_tokens"
ARGS=""
for t in $EXCLUDES; do ARGS="$ARGS --exclude-table-data=public.$t"; done

docker compose -f docker/docker-compose.yml exec -T db \
  pg_dump -U history-mapped -d history-mapped \
  --data-only --no-owner --no-privileges --disable-triggers \
  -N tiger -N tiger_data -N topology \
  $ARGS > "$OUT"
```

Flag notes:
- `--data-only` — no `CREATE TABLE`/extensions; load into the migrated schema.
- `--disable-triggers` — load ignores FK ordering. **Needs superuser** (fine on the
  self-hosted droplet db). This is also why the dump warns about *circular
  foreign-key constraints among `entities`/`entity_geo_refs`* — expected and
  handled, not an error.
- `--no-owner --no-privileges` — portable across roles.
- `-N tiger -N tiger_data -N topology` — drop the PostGIS extension schemas;
  without these the dump pulls in `tiger.pagc_*`, `topology.layer`, etc.

**Verify** the dump contains only the intended tables:

```bash
grep '^COPY ' "$OUT" | sed 's/ (.*//' | sort   # should list the 33 content tables only: no users, oauth_*, persona_* or agent_*
```

In zsh, `$ARGS` doesn't word-split, so run the block above inside `bash -c '…'` (or build
`ARGS` as an array). On 2026-12-02 the dump took 17 s (3.1 GB), and `pigz` cut it to 771 MB
in 15 s.

Before dumping, check that every table the dump carries gets emptied on prod first. If one
doesn't, the load duplicates its rows and the whole transaction rolls back. A table is emptied if
it is in `truncate-content.sql`, or if it has a foreign key to a table that is. Compare
`pg_stat_user_tables` with the exclude list and the truncate list, and follow the foreign keys
from `pg_constraint`.

`output/` is gitignored — the dump never lands in a commit.

## Step 2 — Companion artifacts

Two files live in `output/` alongside the dump (committed as templates is
unnecessary — regenerate or copy from this doc):

- **`output/truncate-content.sql`** — `TRUNCATE ... RESTART IDENTITY CASCADE` over 28
  tables. `CASCADE` resolves the circular FKs, and its cascade from `entities` also empties
  five tables the dump carries: `entity_names`, `entity_personas`, `discover_anniversaries`,
  `economic_series`, `economic_series_sources`. It also empties three tables the dump does not
  carry: the persona chats, which the loader backs up and restores, and `map_story_revisions`,
  which is lost. The list must stay in sync with the dump's table set.
- **`output/load-content-on-droplet.sh`** — the loader (Step 3). Runs *on the
  droplet*.

## Step 3 — Load on the droplet (full replace)

Copy the three artifacts up and run the loader. It **backs up current prod content
first**, then runs truncate + load in a **single transaction** — any error rolls
back and prod is untouched.

```bash
# from your laptop
scp output/history-mapped-content-<date>.sql \
    output/truncate-content.sql \
    output/load-content-on-droplet.sh \
    user@droplet:/opt/history-mapped/output/

# on the droplet
ssh user@droplet
cd /opt/history-mapped
bash output/load-content-on-droplet.sh output/history-mapped-content-<date>.sql
```

The loader (`output/load-content-on-droplet.sh`) does:

0. Back up prod's persona chats (`pg_dump --data-only -t persona_conversations -t persona_messages` →
   `output/persona-backup-<stamp>.sql`): the truncate below cascades to them.
1. `pg_dump` current prod content → `output/prod-content-backup-<stamp>.sql` (rollback insurance).
2. `cat truncate-content.sql <dump> | psql -1 -v ON_ERROR_STOP=1` — **atomic** truncate + load.
3. `php artisan db:repair-sequences`: move every sequence back up to its column's max (see Gotchas).
4. `php artisan tiles:refresh --force`: rebuild the atlas tile features. A data-only dump carries no materialized-view rows
   and the load runs with triggers disabled, so the tiles would otherwise keep the old content (see
   [Atlas vector tiles](../schemas/atlas-tiles.md#the-feature-table-tilesatlas_features)).
5. Print row counts (`entities`, `relationships`, `geometry_periods`) to confirm the load.
6. `php artisan cache:clear` + `config:clear`.
7. Restore the persona chats from step 0 (`psql -1 -f`); if an entity they reference is gone the
   restore fails and the backup stays for a hand fix.
8. Null the local user ids the dump carries: `map_stories.edited_by` and `entities.reviewer_id`.

Then, from a shell on the droplet: `VACUUM (ANALYZE, PARALLEL 0)` (about 2 minutes at 640k
entities), `map-stories:sync`, `entities:sync-descriptions`, `chronicles:import resources/chronicles --all`,
`collections:sync`, and `restart martin`. A full replace needs about 12 GB free: the dump, the prod
backup, and the old and new rows side by side until the load commits (2026-12-01: 3.1 GB dump,
2.5 GB backup).

`discover_anniversaries`, the table behind the "on this day" card, references `entities`, so the
truncate cascades to it; the dump ships its rows, so it comes back with the load. If it is ever left
empty, the scheduler rebuilds it within the hour (`discover:build-anniversaries --if-empty`), or run
`php artisan discover:build-anniversaries` (see [Discover](../architecture/discover.md#operations)).

If your prod compose file or service names differ, edit the `COMPOSE=` line at the
top of the loader — it's the only environment-specific knob.

**Running it, as done on 2026-12-02:**

| Step | Note |
|---|---|
| Deploy the code first | A migration that creates a table the dump carries (the economy tables on 2026-12-02), or adds an enum value its rows use (`geometry_period` in `entities.location_method`, 2026-12-02), must run on prod before the load, or the `COPY` fails and the load rolls back. PHP enums must know the value too, or the API fails on those rows. Push, wait for the CI deploy, and check prod's `migrations` table. |
| Copy | `scp` the `.gz`, `truncate-content.sql`, the loader and a wrapper script that unzips, runs the loader, then does the post-load steps above (about 4 min for 771 MB). Check the copy with `gzip -t` on the droplet. |
| Run detached | `ssh root@… 'cd /opt/history-mapped && nohup bash output/prod-load-<date>.sh > output/prod-load-<date>.log 2>&1 < /dev/null &'`. The ssh call can stay attached until its timeout, but the job keeps running. Poll the log from a second ssh and never start a second copy. |
| Time | 25 min in all: backups and load about 21 min, `VACUUM` 2 min, syncs and the Martin restart 30 s. |
| Verify | Compare the loader's counts with local, then call the public API (a story list, an entity, a z0 tile). |
| Disk | Needs about 12 GB free. Afterwards, delete superseded dumps and backups, keeping the newest prod backup (the rollback) and its persona backup. That took the droplet from 11 GB to 18 GB free on 2026-12-02. |

## Rollback

The pre-load backup is data-only over the same tables, so restoring it is the
mirror of the load:

```bash
cat output/truncate-content.sql output/prod-content-backup-<stamp>.sql \
  | docker compose --env-file docker/.env.prod -f docker/docker-compose.prod.yml \
      exec -T db psql -U history-mapped -d history-mapped -1 -v ON_ERROR_STOP=1
```

## Gotchas

- **Managed Postgres** (if the droplet is ever pointed at one) has no superuser → `--disable-triggers` fails on
  load. Use a full `pg_dump --clean --if-exists` into a fresh DB instead, or drop
  FKs around a data-only load.
- **Keep the table list in three places in sync**: the dump's `--exclude-table-data`
  set, `truncate-content.sql`, and this doc. **Every migration that creates a table** must class it
  in the same commit: per-user or secret data goes to EXCLUDES (and the table above), content goes
  to `truncate-content.sql` (unless a foreign key to `entities` already cascades to it). The list
  drifted once (the OAuth and persona tables would have shipped local secrets and test chats);
  before each dump, compare the live tables with both lists:
  `psql -At -c "select relname from pg_stat_user_tables where schemaname='public' order by 1"`.
- **This is a destructive full replace of prod content.** It assumes prod has no
  hand-entered content worth keeping (true while `migrate` is the only seeding
  path). The auto-backup covers you regardless.
- Auth/admin users are **not** transferred — create prod admins separately.
- **The dump resets sequences of excluded tables.** `--exclude-table-data` drops a
  table's rows but not the `setval` of its sequence, so the load sets
  `migrations_id_seq`, `users_id_seq`, `roles_id_seq`, … to the *local* values,
  below prod's rows. The next `migrate` then failed with a `migrations_pkey`
  duplicate (2026-10-18 and 2026-10-31), and new sign-ups would collide on
  `users_pkey`. The loader runs `php artisan db:repair-sequences` after the load,
  and the deploy's `migrate` job runs it before migrating. It only ever moves a
  sequence up.
- **Map stories edited in the prod admin** (or by the AI agent there) live only in
  prod's `map_stories` row until exported, and a full replace overwrites them.
  Before a replace, list them — `SELECT slug FROM map_stories WHERE edited_at > synced_at`
  — and carry them back (run `php artisan map-stories:export --edited --path=/tmp/stories`
  in the prod `app` container, copy the files into `api/resources/map-stories/`, commit).
  After the load, local `map_stories.edited_by` ids may point at no prod user
  (triggers are disabled during the load, so the FK isn't checked); clear them with
  `UPDATE map_stories SET edited_by = NULL WHERE edited_by NOT IN (SELECT id FROM users);`.
- **`spatial_ref_sys` must keep its PostGIS rows.** The dump excludes the table
  on purpose and the loader never truncates it, yet prod was found without its
  rows on 2026-11-03 ("Cannot find SRID (3857) in spatial_ref_sys" on every atlas
  tile; the tile function is the only code that calls `ST_Transform`). Reload it
  any time with the file PostGIS ships in the db container:
  `psql -U history-mapped -d history-mapped -f /usr/share/postgresql/16/contrib/postgis-3.5/spatial_ref_sys.sql`
  (one `INSERT … ON CONFLICT DO NOTHING`, safe to re-run). The
  `2026_11_03_000001_ensure_tile_srids` migration re-inserts the two rows the
  tiles need on every deploy.
- **Approved contributions live in prod content.** A reviewer approving a
  suggested edit on prod writes to prod's `entities` / `relationships` /
  `chronicles` / `chronicle_entries` / `entity_aliases`; the next full replace
  from local overwrites those edits. Before a replace, pull prod's approved
  `contributions` (`base_text` → `proposed_text` per target/field) and apply
  them locally, or review on prod only between replaces. Approved fact
  corrections from the contributor connector (`kind` = `fact_edit`: years, type,
  map point) are the same case: apply each one locally through the same path
  (`ApplyEntityEditsAction` + `BackfillEntityAction`) before the next replace. User saved items
  reference content by UUID without FKs, so they survive a replace and show as
  "no longer available" only if a target's id disappears.
