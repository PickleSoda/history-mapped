"""Content triage of every entity (read-only on the DB).

    python -m pipeline.triage sitelinks            # fetch sitelinks for non-bulk Q-ids (cached)
    python -m pipeline.triage run                  # -> output/triage/<date>/entities.tsv.gz
    python -m pipeline.triage sample --n 300       # blind labelling sample (no flags shown)
    python -m pipeline.triage score                # flags vs labels: precision / recall
    python -m pipeline.triage report               # -> output/triage/<date>/report.md
"""
from __future__ import annotations

import csv
import datetime as dt
import gzip
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from types import SimpleNamespace

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import click
import psycopg
from psycopg.rows import dict_row

from pipeline.local_db import dsn
from pipeline.triage import signals as sg

OUT = _REPO_ROOT / "output" / "triage"
SITELINKS = OUT / "sitelinks.json"
CSV_MAX = 2**31 - 1

# Work queues: the first that applies is the entity's treatment. The blind
# sample (score.json, 2026-11-28) showed the text flags cannot pick out a
# one-moment or thin summary (precision 0.2), so they do not choose the
# queue: in the writing queues the writer judges each summary itself.
BUCKETS = ["verified", "done", "profile", "write", "clean", "later"]
BUCKET_HELP = {
    "verified": "human- or expert-verified: hands off",
    "done": "already has a profile (phases)",
    "profile": "band 1-2 with a long, busy history: dated phases, summary, description, relationship texts (one agent each)",
    "write": "band 1-2: summary checked or rewritten, significance, description (batch writer)",
    "clean": "band 3-4 with raw-lead clutter (IPA, pronunciation, native-name brackets): deterministic cleanup",
    "later": "band 3-4, nothing mechanical to fix: written later if wanted",
}

SQL = """
WITH ends AS (
  SELECT source_entity_id AS eid, target_entity_id AS other, relationship_id, start_year, end_year,
         description, created_by, relationship_type::text IN ('born_in', 'died_in') AS vital FROM relationships
  UNION ALL
  SELECT target_entity_id, source_entity_id, relationship_id, start_year, end_year,
         description, created_by, relationship_type::text IN ('born_in', 'died_in') FROM relationships
),
rel AS (
  SELECT eid,
    count(*) AS rels,
    count(*) FILTER (WHERE start_year IS NOT NULL AND NOT vital) AS rels_dated,
    count(*) FILTER (WHERE coalesce(description, '') <> '') AS rels_text,
    count(*) FILTER (WHERE length(description) BETWEEN 1 AND 79) AS rels_thin,
    count(*) FILTER (WHERE created_by LIKE 'pipeline:campaign_%%' AND coalesce(description, '') <> '') AS rels_campaign,
    count(DISTINCT floor(start_year / 10.0)) FILTER (WHERE start_year IS NOT NULL AND NOT vital) AS decades,
    min(start_year) AS first_rel_year,
    max(coalesce(end_year, start_year)) AS last_rel_year,
    count(DISTINCT created_by) FILTER (WHERE created_by LIKE 'pipeline:campaign_%%') AS runs,
    mode() WITHIN GROUP (ORDER BY created_by) FILTER (WHERE created_by LIKE 'pipeline:campaign_%%') AS main_run
  FROM ends GROUP BY eid
),
dup AS (
  SELECT eid, sum(n - 1) AS rels_dup FROM (
    SELECT eid, other, count(*) AS n FROM ends GROUP BY eid, other HAVING count(*) > 1
  ) p GROUP BY eid
),
chron AS (
  SELECT eid, count(DISTINCT chronicle_id) AS chronicles FROM (
    SELECT cee.entity_id AS eid, ce.chronicle_id
      FROM chronicle_entry_entities cee JOIN chronicle_entries ce ON ce.entry_id = cee.entry_id
    UNION ALL
    SELECT e.eid, ce.chronicle_id
      FROM chronicle_entries ce JOIN ends e ON e.relationship_id = ce.primary_relationship_id
  ) x GROUP BY eid
),
stories AS (SELECT entity_id AS eid, count(*) AS n FROM map_stories WHERE entity_id IS NOT NULL GROUP BY 1),
phases AS (SELECT entity_id AS eid, count(*) AS n FROM entity_phases GROUP BY 1)
SELECT e.entity_id::text AS id, e.name, e.wikidata_id AS qid, e.entity_type::text AS type,
       e.entity_group::text AS grp, e.created_by, e.impact_score AS impact,
       e.verification_status::text AS verification, e.summary, e.significance,
       coalesce(length(e.description), 0) AS desc_len,
       (e.attributes->'_bulk'->>'sitelinks')::int AS bulk_sitelinks,
       tr.start_year, tr.end_year,
       coalesce(rel.rels, 0) AS rels, coalesce(rel.rels_dated, 0) AS rels_dated,
       coalesce(rel.rels_text, 0) AS rels_text, coalesce(rel.rels_thin, 0) AS rels_thin,
       coalesce(rel.rels_campaign, 0) AS rels_campaign, coalesce(rel.decades, 0) AS decades,
       rel.first_rel_year, rel.last_rel_year, coalesce(rel.runs, 0) AS runs, rel.main_run,
       coalesce(dup.rels_dup, 0) AS rels_dup, coalesce(chron.chronicles, 0) AS chronicles,
       coalesce(stories.n, 0) AS stories, coalesce(phases.n, 0) AS phases
FROM entities e
LEFT JOIN entity_temporal_ranges tr ON tr.entity_id = e.entity_id AND tr.is_primary
LEFT JOIN rel ON rel.eid = e.entity_id
LEFT JOIN dup ON dup.eid = e.entity_id
LEFT JOIN chron ON chron.eid = e.entity_id
LEFT JOIN stories ON stories.eid = e.entity_id
LEFT JOIN phases ON phases.eid = e.entity_id
"""

COLUMNS = ["id", "name", "qid", "type", "grp", "source", "bucket", "band", "sitelinks", "impact", "verification",
           "start_year", "end_year", "rels", "rels_dated", "rels_text", "rels_thin", "rels_campaign", "rels_dup",
           "decades", "runs", "creator_is_main_run", "chronicles", "stories", "in_collection", "phases", "desc_len",
           "sum_len", "f_missing", "f_one_angle", "f_mid_years", "f_verb_start", "f_states_life", "f_raw_lead",
           "f_artifacts", "f_text_type", "f_text_era", "f_dup_text", "f_time_depth",
           "sig_missing", "sig_one_angle", "needs_description", "rels_need_text", "summary", "significance"]


def source_of(created_by: str | None) -> str:
    c = created_by or ""
    if c.startswith("pipeline:campaign"):
        return "campaign"
    if c.startswith("pipeline:bulk"):
        return "bulk"
    return c.split(":")[0] or "unknown"


def band_of(sitelinks: int, chronicles: int, stories: int, in_collection: bool) -> int:
    """Importance band, comparable across sources (impact_score is not)."""
    if sitelinks >= 80 or chronicles >= 3 or stories > 0 or in_collection:
        return 1
    if sitelinks >= 25 or chronicles >= 1:
        return 2
    if sitelinks >= 8:
        return 3
    return 4


def time_depth(r: dict) -> bool:
    """Its relationships spread over many decades: one summary cannot fit every year."""
    return r["rels_dated"] >= 12 and r["decades"] >= 4


def bucket_of(f: dict) -> str:
    if f["verification"] in ("human_verified", "expert_verified"):
        return "verified"
    if f["phases"]:
        return "done"
    if f["band"] <= 2:
        return "profile" if f["f_time_depth"] else "write"
    return "clean" if f["f_artifacts"] else "later"


def collection_qids(conn) -> set[str]:
    rows = conn.execute("SELECT items::text AS t FROM collections").fetchall()
    return {q for r in rows for q in re.findall(r"\bQ[1-9]\d*\b", r["t"])}


def audit_flags(rows: list[dict]) -> dict[str, set[str]]:
    """text_type / text_era / dup_text from pipeline.audit.text, by entity id."""
    from pipeline.audit.text import text_flags

    objs = [SimpleNamespace(id=r["id"], name=r["name"], type=r["type"], qid=r["qid"], start=r["start_year"],
                            end=r["end_year"], span=f"{r['start_year']}..{r['end_year']}",
                            text=r["summary"] or "", summary=r["summary"] or "") for r in rows]
    out: dict[str, set[str]] = defaultdict(set)
    for f in text_flags(objs):
        out[f["entity_id"]].add(f["check"])
    return out


def today_dir() -> Path:
    return OUT / dt.date.today().strftime("%Y%m%d")


@click.group()
def cli() -> None:
    """Content triage of every entity."""


@cli.command("sitelinks")
def sitelinks_cmd() -> None:
    """Fetch Wikipedia sitelink counts for Q-ids without attributes._bulk (cached)."""
    from pipeline.triage.sitelinks import fetch

    with psycopg.connect(dsn(), row_factory=dict_row) as conn:
        qids = [r["q"] for r in conn.execute(
            "SELECT DISTINCT wikidata_id AS q FROM entities WHERE wikidata_id ~ '^Q[1-9][0-9]*$' AND NOT attributes ? '_bulk'"
        ).fetchall()]
    known = fetch(qids, SITELINKS)
    click.echo(f"{len(qids)} Q-ids, {sum(1 for q in qids if q in known)} with a count -> {SITELINKS}")


@cli.command("run")
def run_cmd() -> None:
    """Triage every entity into output/triage/<date>/entities.tsv.gz."""
    sitelinks = json.loads(SITELINKS.read_text()) if SITELINKS.exists() else {}
    with psycopg.connect(dsn(), row_factory=dict_row) as conn:
        conn.execute("SET statement_timeout = 0")
        conn.execute("SET work_mem = '256MB'")
        in_coll = collection_qids(conn)
        rows = conn.execute(SQL).fetchall()
    click.echo(f"{len(rows)} entities read")
    flagged = audit_flags(rows)

    out = today_dir()
    out.mkdir(parents=True, exist_ok=True)
    path = out / "entities.tsv.gz"
    counts: Counter = Counter()
    with gzip.open(path, "wt", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            f = triage_row(r, sitelinks, in_coll, flagged.get(r["id"], set()))
            counts[f["bucket"]] += 1
            w.writerow(f)
    click.echo(f"{path}: " + ", ".join(f"{b} {counts[b]}" for b in BUCKETS))


def triage_row(r: dict, sitelinks: dict[str, int], in_coll: set[str], audit: set[str]) -> dict:
    summary = (r["summary"] or "").strip()
    significance = (r["significance"] or "").strip()
    start, end = r["start_year"], r["end_year"]
    links = r["bulk_sitelinks"] if r["bulk_sitelinks"] is not None else sitelinks.get(r["qid"] or "", 0)
    in_collection = bool(r["qid"]) and r["qid"] in in_coll
    creator = r["created_by"] or ""
    f = {
        **{k: r[k] for k in ("id", "name", "qid", "type", "grp", "impact", "verification", "start_year", "end_year",
                             "rels", "rels_dated", "rels_text", "rels_thin", "rels_campaign", "rels_dup", "decades",
                             "runs", "chronicles", "stories", "phases", "desc_len")},
        "source": source_of(creator),
        "sitelinks": links,
        "in_collection": int(in_collection),
        "creator_is_main_run": "" if not r["main_run"] else int(creator == r["main_run"]),
        "sum_len": len(summary),
        "f_missing": int(not summary),
        "f_one_angle": int(sg.one_angle(r["grp"], summary, start, end)),
        "f_mid_years": " ".join(str(y) for y in sg.mid_life_years(summary, start, end)[:4]),
        "f_verb_start": int(sg.verb_start(summary)),
        "f_states_life": int(sg.states_life(summary, start, end)),
        "f_raw_lead": int(sg.raw_lead(summary, r["name"])),
        "f_artifacts": int(sg.lead_artifacts(summary)),
        "f_text_type": int("text_type" in audit),
        "f_text_era": int("text_era" in audit),
        "f_dup_text": int("dup_text" in audit),
        "f_time_depth": int(time_depth(r)),
        "sig_missing": int(not significance),
        "sig_one_angle": int(sg.one_angle(r["grp"], significance, start, end)),
        "summary": summary.replace("\t", " ").replace("\n", " "),
        "significance": significance.replace("\t", " ").replace("\n", " "),
    }
    f["band"] = band_of(links, r["chronicles"], r["stories"], in_collection)
    f["needs_description"] = int(r["desc_len"] == 0 and f["band"] <= 2)
    f["rels_need_text"] = r["rels_thin"] + (r["rels"] - r["rels_text"]) if f["band"] <= 2 else r["rels_thin"]
    f["bucket"] = bucket_of(f)
    return f


def read_latest() -> tuple[Path, list[dict]]:
    dirs = sorted(p for p in OUT.iterdir() if p.is_dir() and (p / "entities.tsv.gz").exists())
    if not dirs:
        raise SystemExit("no triage run yet: python -m pipeline.triage run")
    csv.field_size_limit(CSV_MAX)
    with gzip.open(dirs[-1] / "entities.tsv.gz", "rt", newline="") as fh:
        return dirs[-1], list(csv.DictReader(fh, delimiter="\t"))


@cli.command("sample")
@click.option("--n", default=300, show_default=True)
@click.option("--seed", default=20261128, show_default=True)
def sample_cmd(n: int, seed: int) -> None:
    """A blind labelling sample stratified by source x group x flagged; the
    label file shows only name, type, dates, summary and significance."""
    out, rows = read_latest()
    rng = random.Random(seed)
    strata: dict[tuple, list[dict]] = defaultdict(list)
    for r in rows:
        if r["bucket"] in ("verified", "done") or not r["summary"]:
            continue
        flagged = r["f_one_angle"] == "1" or r["f_artifacts"] == "1" or r["f_text_type"] == "1" or r["f_text_era"] == "1"
        strata[(r["source"] if r["source"] in ("campaign", "bulk") else "other", r["grp"], flagged)].append(r)
    keys = sorted(strata)
    per = max(1, n // len(keys))
    picked: list[dict] = []
    for k in keys:
        picked += rng.sample(strata[k], min(per, len(strata[k])))
    rng.shuffle(picked)
    picked = picked[:n]
    blind = [{"i": i, "id": r["id"], "name": r["name"], "type": r["type"],
              "dates": f"{r['start_year'] or '?'} to {r['end_year'] or '?'}",
              "summary": r["summary"], "significance": r["significance"]} for i, r in enumerate(picked)]
    (out / "sample-blind.jsonl").write_text("".join(json.dumps(b, ensure_ascii=False) + "\n" for b in blind))
    click.echo(f"{len(blind)} rows from {len(keys)} strata -> {out / 'sample-blind.jsonl'}")


LABELS = ["identity", "one_moment", "raw_lead", "wrong_subject", "thin"]


@cli.command("score")
def score_cmd() -> None:
    """Compare the flags with the labels in sample-labels*.jsonl (label per row)."""
    out, rows = read_latest()
    by_id = {r["id"]: r for r in rows}
    labels: dict[str, dict] = {}
    for p in sorted(out.glob("sample-labels*.jsonl")):
        for line in p.read_text().splitlines():
            if line.strip():
                d = json.loads(line)
                labels[d["id"]] = d
    if not labels:
        raise SystemExit("no sample-labels*.jsonl yet")
    report = {"labelled": len(labels), "label_counts": Counter(d["summary_label"] for d in labels.values())}

    def pr(flag_fn, label_set: set[str], name: str) -> dict:
        tp = fp = fn = tn = 0
        for i, d in labels.items():
            flagged = flag_fn(by_id[i])
            positive = d["summary_label"] in label_set
            tp += flagged and positive
            fp += flagged and not positive
            fn += (not flagged) and positive
            tn += (not flagged) and not positive
        return {"signal": name, "tp": tp, "fp": fp, "fn": fn, "tn": tn,
                "precision": round(tp / (tp + fp), 2) if tp + fp else None,
                "recall": round(tp / (tp + fn), 2) if tp + fn else None}

    checks = [
        pr(lambda r: r["f_one_angle"] == "1", {"one_moment"}, "f_one_angle -> one_moment"),
        pr(lambda r: r["f_mid_years"] != "" and r["f_states_life"] == "0" and r["grp"] != "EVENT", {"one_moment"}, "mid-life year -> one_moment"),
        pr(lambda r: r["f_verb_start"] == "1", {"one_moment"}, "verb start -> one_moment"),
        pr(lambda r: r["creator_is_main_run"] == "0", {"one_moment"}, "created by a minor run -> one_moment"),
        pr(lambda r: r["f_artifacts"] == "1", {"raw_lead"}, "f_artifacts -> raw_lead"),
        pr(lambda r: r["f_raw_lead"] == "1", {"raw_lead"}, "f_raw_lead -> raw_lead"),
        pr(lambda r: r["f_text_type"] == "1" or r["f_text_era"] == "1", {"wrong_subject"}, "audit text flags -> wrong_subject"),
        pr(lambda r: r["f_one_angle"] == "1" or r["f_artifacts"] == "1" or r["f_missing"] == "1",
           {"one_moment", "raw_lead", "wrong_subject", "thin"}, "any text flag -> any problem"),
    ]
    report["checks"] = checks
    (out / "score.json").write_text(json.dumps(report, indent=1, default=dict))
    click.echo(f"labelled {len(labels)}: {dict(report['label_counts'])}")
    for c in checks:
        click.echo(f"  {c['signal']:<45} precision {c['precision']}  recall {c['recall']}  (tp {c['tp']} fp {c['fp']} fn {c['fn']})")


@cli.command("clean")
@click.option("--apply", "do_apply", is_flag=True, help="Write the cleaned summaries (default: preview only).")
@click.option("--bucket", default="clean", show_default=True)
def clean_cmd(do_apply: bool, bucket: str) -> None:
    """Strip Wikipedia-lead clutter from the summaries of a triage queue.

    Previews to output/triage/<date>/clean-preview.tsv. With --apply, writes
    the summary and keeps the old one in attributes._summary_before; skips
    entities whose summary a profile or writer batch set (_profile_sync)."""
    from pipeline.triage.clean import clean_summary

    out, rows = read_latest()
    ids = [r["id"] for r in rows if r["bucket"] == bucket]
    stamp = dt.date.today().isoformat()
    changes: list[tuple[str, str, str, str]] = []
    with psycopg.connect(dsn(), row_factory=dict_row) as conn:
        for i in range(0, len(ids), 5000):
            for r in conn.execute(
                """SELECT entity_id::text AS id, name, summary FROM entities
                    WHERE entity_id = ANY(%s::uuid[]) AND NOT (attributes ? '_profile_sync')""",
                (ids[i:i + 5000],),
            ).fetchall():
                new = clean_summary(r["name"], r["summary"] or "")
                if new:
                    changes.append((r["id"], r["name"], r["summary"], new))
        prev = out / "clean-preview.tsv"
        with prev.open("w", newline="") as fh:
            w = csv.writer(fh, delimiter="\t")
            w.writerow(["id", "name", "before", "after"])
            w.writerows(changes)
        click.echo(f"{len(ids):,} in `{bucket}`; {len(changes):,} summaries would change -> {prev}")
        if not do_apply:
            return
        with conn.cursor() as cur:
            for i in range(0, len(changes), 2000):
                cur.executemany(
                    """UPDATE entities SET summary = %(new)s,
                              attributes = jsonb_set(
                                  CASE WHEN attributes ? '_summary_before' THEN attributes
                                       ELSE jsonb_set(coalesce(attributes, '{}'::jsonb), '{_summary_before}', to_jsonb(%(old)s::text)) END,
                                  '{_summary_cleaned}', to_jsonb(%(stamp)s::text)),
                              updated_at = now()
                        WHERE entity_id = %(id)s::uuid AND summary = %(old)s""",
                    [{"id": c[0], "old": c[2], "new": c[3], "stamp": stamp} for c in changes[i:i + 2000]],
                )
        conn.commit()
        click.echo(f"applied {len(changes):,}")


DATE_RULES = {
    # rule -> (SQL to pick (relationship_id, start, end), description)
    "born_in": ("""SELECT r.relationship_id, t.start_year AS s, t.start_year AS e
                     FROM relationships r JOIN entity_temporal_ranges t ON t.entity_id = r.source_entity_id AND t.is_primary
                    WHERE r.relationship_type::text = 'born_in' AND r.start_year IS NULL AND r.end_year IS NULL
                      AND t.start_year IS NOT NULL""", "born_in takes the person's start year"),
    "died_in": ("""SELECT r.relationship_id, t.end_year AS s, t.end_year AS e
                     FROM relationships r JOIN entity_temporal_ranges t ON t.entity_id = r.source_entity_id AND t.is_primary
                    WHERE r.relationship_type::text = 'died_in' AND r.start_year IS NULL AND r.end_year IS NULL
                      AND t.end_year IS NOT NULL""", "died_in takes the person's end year"),
    "event_end": ("""SELECT r.relationship_id, t.start_year AS s, coalesce(t.end_year, t.start_year) AS e
                       FROM relationships r
                       JOIN entities a ON a.entity_id = r.source_entity_id
                       JOIN entities b ON b.entity_id = r.target_entity_id
                       JOIN entity_temporal_ranges t ON t.is_primary AND t.entity_id =
                            CASE WHEN a.entity_group::text = 'EVENT' THEN a.entity_id ELSE b.entity_id END
                      WHERE r.start_year IS NULL AND r.end_year IS NULL
                        AND r.relationship_type::text NOT IN ('born_in', 'died_in')
                        AND (a.entity_group::text = 'EVENT') <> (b.entity_group::text = 'EVENT')
                        AND t.start_year IS NOT NULL
                        AND coalesce(t.end_year, t.start_year) >= t.start_year""",
                  "a row with exactly one dated event end takes the event's span"),
}


@cli.command("date-rels")
@click.option("--apply", "do_apply", is_flag=True, help="Write the years (default: preview counts and samples).")
def date_rels_cmd(do_apply: bool) -> None:
    """Fill the years of undated relationships from their ends' dates (never
    moves a year that is set). Each changed row records its rule in
    source_citations, so the pass can be undone."""
    stamp = dt.date.today().isoformat()
    with psycopg.connect(dsn(), row_factory=dict_row) as conn:
        conn.execute("SET statement_timeout = 0")
        for rule, (pick, why) in DATE_RULES.items():
            n = conn.execute(f"SELECT count(*) AS n FROM ({pick}) x").fetchone()["n"]
            sample = conn.execute(
                f"""SELECT x.s, x.e, r.relationship_type::text AS type, a.name AS src, b.name AS dst
                      FROM ({pick}) x JOIN relationships r USING (relationship_id)
                      JOIN entities a ON a.entity_id = r.source_entity_id JOIN entities b ON b.entity_id = r.target_entity_id
                     LIMIT 3""").fetchall()
            click.echo(f"{rule}: {n:,} rows ({why})")
            for x in sample:
                click.echo(f"    {x['src']} {x['type']} {x['dst']} -> {x['s']}..{x['e']}")
            if not do_apply:
                continue
            prov = json.dumps({"title": f"Derived date: {why}", "source_type": "derived", "reliability": "derived",
                               "rule": rule, "on": stamp})
            done = conn.execute(
                # The relationships_sync_years trigger derives start_year/end_year
                # from temporal_start/temporal_end, so those are what we set.
                f"""UPDATE relationships r SET temporal_start = x.s::text, temporal_end = x.e::text,
                           source_citations = CASE
                               WHEN r.source_citations::text LIKE '%%"source_type": "derived"%%' THEN r.source_citations
                               WHEN jsonb_typeof(r.source_citations) = 'array' THEN r.source_citations || jsonb_build_array(%(p)s::jsonb)
                               WHEN jsonb_typeof(r.source_citations) = 'object' THEN r.source_citations || jsonb_build_object('_derived', %(p)s::jsonb)
                               ELSE jsonb_build_array(%(p)s::jsonb) END
                      FROM ({pick}) x
                     WHERE r.relationship_id = x.relationship_id AND r.start_year IS NULL""", {"p": prov}).rowcount
            conn.commit()
            click.echo(f"    applied {done:,}")


def stratum(r: dict) -> tuple:
    """The sample's strata: source class x group x flagged (see sample_cmd)."""
    flagged = r["f_one_angle"] == "1" or r["f_artifacts"] == "1" or r["f_text_type"] == "1" or r["f_text_era"] == "1"
    return (r["source"] if r["source"] in ("campaign", "bulk") else "other", r["grp"], flagged)


def weighted_labels(rows: list[dict], labels: dict[str, dict]) -> tuple[Counter, int]:
    """Population estimate of each summary label: every stratum's labelled
    share scaled to the stratum's size (the sample drew equally per stratum)."""
    sizes: Counter = Counter()
    for r in rows:
        if r["bucket"] not in ("verified", "done") and r["summary"]:
            sizes[stratum(r)] += 1
    by_stratum: dict[tuple, Counter] = defaultdict(Counter)
    by_id = {r["id"]: r for r in rows}
    for i, d in labels.items():
        if i in by_id:
            by_stratum[stratum(by_id[i])][d["summary_label"]] += 1
    est: Counter = Counter()
    covered = 0
    for k, n in sizes.items():
        got = by_stratum.get(k)
        if not got:
            continue
        covered += n
        total = sum(got.values())
        for lab, c in got.items():
            est[lab] += n * c / total
    return est, covered


@cli.command("report")
@click.option("--examples", default=3, show_default=True)
def report_cmd(examples: int) -> None:
    """Write output/triage/<date>/report.md: queues x band x source, examples,
    the blind sample's population estimates and the signal scores."""
    out, rows = read_latest()
    labels: dict[str, dict] = {}
    for p in sorted(out.glob("sample-labels*.jsonl")):
        for line in p.read_text().splitlines():
            if line.strip():
                d = json.loads(line)
                labels[d["id"]] = d
    n = len(rows)
    pct = lambda a, b: f"{100 * a / b:.0f}%" if b else "—"
    L = [f"# Entity triage {out.name}", "", f"{n:,} entities, read-only pass over the local DB. "
         "Per-entity rows: `entities.tsv.gz` (one line each, all flags).", ""]

    L += ["## Work queues", "", "| Queue | What | " + " | ".join(f"Band {b}" for b in "1234") + " | Total |",
          "|---|---|" + "---:|" * 5]
    qb = Counter((r["bucket"], r["band"]) for r in rows)
    for b in BUCKETS:
        tot = sum(qb[(b, x)] for x in "1234")
        L.append(f"| `{b}` | {BUCKET_HELP[b]} | " + " | ".join(f"{qb[(b, x)]:,}" for x in "1234") + f" | {tot:,} |")
    bands = Counter(r["band"] for r in rows)
    L += ["", "Bands (comparable across sources; `impact_score` is not): 1 = ≥ 80 Wikipedia language editions, "
          "or in ≥ 3 chronicles, a map story or a curated set; 2 = ≥ 25 editions or in a chronicle; "
          "3 = ≥ 8 editions; 4 = the rest. " + ", ".join(f"band {b}: {bands[b]:,}" for b in "1234") + ".", ""]

    src = Counter((r["source"], r["bucket"]) for r in rows)
    sources = [s for s, _ in Counter(r["source"] for r in rows).most_common()]
    L += ["| Source | " + " | ".join(f"`{b}`" for b in BUCKETS) + " |", "|---|" + "---:|" * len(BUCKETS)]
    for s_ in sources:
        L.append(f"| {s_} | " + " | ".join(f"{src[(s_, b)]:,}" for b in BUCKETS) + " |")

    # What every entity lacks.
    no_desc = sum(1 for r in rows if r["desc_len"] == "0")
    no_sum = sum(1 for r in rows if r["f_missing"] == "1")
    no_sig = sum(1 for r in rows if r["sig_missing"] == "1")
    rels = sum(int(r["rels"]) for r in rows)
    rels_text = sum(int(r["rels_text"]) for r in rows)
    rels_dated = sum(int(r["rels_dated"]) for r in rows)
    L += ["", "## What the entities have", "", "| | Entities | Share |", "|---|---:|---:|",
          f"| No long description | {no_desc:,} | {pct(no_desc, n)} |",
          f"| No summary | {no_sum:,} | {pct(no_sum, n)} |",
          f"| No significance line | {no_sig:,} | {pct(no_sig, n)} |",
          f"| Summary with raw-lead clutter (IPA, pronunciation, native-name brackets) | {sum(r['f_artifacts'] == '1' for r in rows):,} | {pct(sum(r['f_artifacts'] == '1' for r in rows), n)} |",
          f"| Long, busy history (≥ 12 dated relationships over ≥ 4 decades) | {sum(r['f_time_depth'] == '1' for r in rows):,} | {pct(sum(r['f_time_depth'] == '1' for r in rows), n)} |",
          "", "Relationship ends (each relationship counted at both ends): "
          f"{rels:,}; with a text {pct(rels_text, rels)}, dated {pct(rels_dated, rels)}.", ""]

    if labels:
        est, covered = weighted_labels(rows, labels)
        raw = Counter(d["summary_label"] for d in labels.values())
        informs1 = sum(1 for d in labels.values() if int(d.get("informs", 0)) == 1)
        L += ["## Blind sample", "",
              f"{len(labels)} summaries labelled by two Sonnet readers who saw only name, type, dates and text "
              "(no flags). The sample drew equally from each source × group × flagged stratum, so the population "
              f"column reweights each stratum by its size ({covered:,} entities with a summary are covered).", "",
              "| Label | Meaning | In sample | Population estimate |", "|---|---|---:|---:|"]
        meaning = {"identity": "says what it is and why it matters", "thin": "true but tells the reader little",
                   "one_moment": "one event or angle of a longer life", "raw_lead": "Wikipedia lead with clutter",
                   "wrong_subject": "about something else"}
        for lab in ("identity", "thin", "one_moment", "raw_lead", "wrong_subject"):
            L.append(f"| {lab} | {meaning[lab]} | {raw[lab]} | {est[lab]:,.0f} ({pct(est[lab], covered)}) |")
        L += ["", "By source (same reweighting):", "", "| Source | Covered | identity | thin | one_moment | raw_lead | wrong_subject |",
              "|---|---:|---:|---:|---:|---:|---:|"]
        for sc in ("campaign", "bulk", "other"):
            part = [r for r in rows if (r["source"] if r["source"] in ("campaign", "bulk") else "other") == sc]
            e, c = weighted_labels(part, labels)
            L.append(f"| {sc} | {c:,} | " + " | ".join(pct(e[lab], c) for lab in ("identity", "thin", "one_moment", "raw_lead", "wrong_subject")) + " |")
        L += ["", "These are rough: about 9 labelled rows per stratum. The readers counted a long birth/death "
              "parenthesis as raw-lead clutter, which the `f_artifacts` flag (IPA, pronunciation, native names) does not catch.",
              "", f"Rated as informing the reader \"almost nothing\": {informs1} of {len(labels)}.", ""]
        score = out / "score.json"
        if score.exists():
            L += ["How well the cheap text flags find these (sample counts):", "",
                  "| Flag → label | Precision | Recall |", "|---|---:|---:|"]
            for c in json.loads(score.read_text())["checks"]:
                L.append(f"| {c['signal']} | {c['precision']} | {c['recall']} |")
            L.append("")

    L += ["## Examples", ""]
    rng = random.Random(1)
    for b in BUCKETS:
        pool = [r for r in rows if r["bucket"] == b]
        if not pool:
            continue
        L += [f"**`{b}`**", ""]
        for r in rng.sample(pool, min(examples, len(pool))):
            L.append(f"- {r['name']} ({r['type']}, band {r['band']}, {r['source']}, {r['rels']} relationships): "
                     f"\"{(r['summary'] or '—')[:220]}\"")
        L.append("")
    (out / "report.md").write_text("\n".join(L) + "\n")
    click.echo(out / "report.md")


if __name__ == "__main__":
    cli()
