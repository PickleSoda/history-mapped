"""Relationship-text batches: rewrite the campaign's dry one-line relationship
texts in 1–3 sentences from the transcript fact behind each row.

    python -m pipeline.writer rels-plan --prefix r [--size 40] [--exclude-profiles]
    python -m pipeline.writer rels-brief <batch>…
    python -m pipeline.writer rels-check <batch> [--file texts.jsonl]

Load with `php artisan relationship-texts:load` (edit-guarded; rows a profile
owns are never touched)."""
from __future__ import annotations

import csv
import gzip
import json
import re
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

import click
import psycopg
from psycopg.rows import dict_row

from pipeline.local_db import dsn

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "output" / "writer"
CAMPAIGN = "pipeline:campaign_"
TEXT_MIN, TEXT_MAX = 60, 480
_META = re.compile(r"\bWikipedia\b|\b[Tt]he atlas\b|\b[Tt]he brief\b|\btranscript\b")


def year(v) -> str:
    if v is None:
        return "?"
    return f"{-v} BCE" if v < 0 else str(v)


@lru_cache(maxsize=4096)
def run_facts(run: str) -> dict[str, str]:
    """description -> transcript fact, for one campaign run."""
    from pipeline.profiles.sources import _candidates, transcript_facts

    cand = _candidates(run) or {}
    facts = transcript_facts(run)
    by_event = {ev.get("label"): ev.get("fact") for ev in cand.get("parsed_events", []) if isinstance(ev.get("fact"), int)}
    out: dict[str, str] = {}
    for cr in cand.get("candidate_relations", []):
        n = by_event.get(cr.get("source_event"))
        if cr.get("description") and n in facts:
            out[cr["description"]] = facts[n]
    return out


def profile_ids() -> set[str]:
    """Entities in the profile queue whose profile is not written yet: their
    profile author will rewrite their rows. (Rows a synced profile owns are
    excluded separately, from the DB.)"""
    ids: set[str] = set()
    q = REPO / "output" / "profiles" / "queue-20261130.json"
    if q.exists():
        profiles = REPO / "api" / "resources" / "entity-profiles"
        ids |= {x["id"] for x in json.loads(q.read_text())
                if not x.get("skip") and not (profiles / f"{x['slug']}.json").exists()}
    return ids


def ranked_top(n: int) -> set[str]:
    """Ids of the top `n` entities of the latest profile ranking (`pipeline` ranks the
    pending profile queue by how much dated history the atlas holds)."""
    ranked = sorted((REPO / "output" / "profiles").glob("ranked-*.tsv"))
    if not ranked:
        raise click.ClickException("no output/profiles/ranked-*.tsv to cut from")
    with ranked[-1].open(newline="") as fh:
        return {r["id"] for r in csv.DictReader(fh, delimiter="\t") if int(r["rank"]) <= n}


def bands() -> dict[str, int]:
    dirs = sorted(p for p in (REPO / "output" / "triage").iterdir() if (p / "entities.tsv.gz").exists())
    csv.field_size_limit(2**31 - 1)
    with gzip.open(dirs[-1] / "entities.tsv.gz", "rt", newline="") as fh:
        return {r["id"]: int(r["band"]) for r in csv.DictReader(fh, delimiter="\t")}


def rels_assigned() -> set[str]:
    ids: set[str] = set()
    for p in OUT.glob("*/rels-plan.json"):
        ids |= set(json.loads(p.read_text()))
    return ids


def register(cli: click.Group) -> None:
    @cli.command("rels-plan")
    @click.option("--prefix", required=True)
    @click.option("--size", default=40, show_default=True)
    @click.option("--exclude-profiles/--include-profiles", default=True, show_default=True,
                  help="Skip rows touching an entity in the profile queue (its profile writes them).")
    @click.option("--profile-top", type=int, default=None,
                  help="Leave out only rows of the top N entities of the latest output/profiles/ranked-*.tsv "
                       "(the ones that will get a profile), instead of the whole profile queue.")
    def rels_plan(prefix: str, size: int, exclude_profiles: bool, profile_top: int | None) -> None:
        """Batch the campaign relationship rows nobody has rewritten yet, most important first."""
        skip = (ranked_top(profile_top) if profile_top is not None else profile_ids()) if exclude_profiles else set()
        band = bands()
        taken = rels_assigned()
        with psycopg.connect(dsn(), row_factory=dict_row) as conn:
            owned = {r["k"] for r in conn.execute(
                """SELECT k FROM entities e, jsonb_object_keys(e.attributes->'_profile_sync'->'relationships') k
                    WHERE e.attributes @> '{"_profile_sync": {}}'::jsonb
                      AND jsonb_typeof(e.attributes->'_profile_sync'->'relationships') = 'object'""").fetchall()}
            rows = conn.execute(
                """SELECT relationship_id::text AS id, source_entity_id::text AS s, target_entity_id::text AS t
                     FROM relationships
                    WHERE created_by LIKE 'pipeline:campaign%%' AND description_sync IS NULL""").fetchall()
        keep = [r for r in rows if r["id"] not in owned and r["id"] not in taken
                and not (skip and (r["s"] in skip or r["t"] in skip))]
        keep.sort(key=lambda r: (min(band.get(r["s"], 4), band.get(r["t"], 4)), r["s"], r["id"]))
        names = []
        for n in range(0, len(keep), size):
            name = f"{prefix}-{n // size + 1:04d}"
            (OUT / name).mkdir(parents=True, exist_ok=True)
            (OUT / name / "rels-plan.json").write_text(json.dumps([r["id"] for r in keep[n:n + size]]))
            names.append(name)
        (OUT / f"{prefix}.batches").write_text("\n".join(names) + "\n")
        click.echo(f"{len(rows):,} campaign rows; {len(owned):,} profile-owned; {len(keep):,} planned in {len(names)} batches"
                   f"{' (rows of profile-queue entities left out)' if skip else ''}")

    @cli.command("rels-brief")
    @click.argument("batches", nargs=-1, required=True)
    @click.option("--force", is_flag=True)
    def rels_brief(batches: tuple[str, ...], force: bool) -> None:
        """Build the brief of planned relationship batches."""
        with psycopg.connect(dsn(), row_factory=dict_row) as conn:
            for name in batches:
                out = OUT / name
                if (out / "brief.md").exists() and not force:
                    continue
                ids = json.loads((out / "rels-plan.json").read_text())
                rows = conn.execute(
                    """SELECT r.relationship_id::text AS id, r.relationship_type::text AS type, r.start_year, r.end_year,
                              r.description, r.created_by,
                              a.name AS a_name, a.entity_type::text AS a_type, ta.start_year AS a_s, ta.end_year AS a_e, a.summary AS a_sum,
                              b.name AS b_name, b.entity_type::text AS b_type, tb.start_year AS b_s, tb.end_year AS b_e, b.summary AS b_sum
                         FROM relationships r
                         JOIN entities a ON a.entity_id = r.source_entity_id
                         JOIN entities b ON b.entity_id = r.target_entity_id
                         LEFT JOIN entity_temporal_ranges ta ON ta.entity_id = a.entity_id AND ta.is_primary
                         LEFT JOIN entity_temporal_ranges tb ON tb.entity_id = b.entity_id AND tb.is_primary
                        WHERE r.relationship_id = ANY(%s::uuid[])""", (ids,)).fetchall()
                order = {i: n for n, i in enumerate(ids)}
                rows.sort(key=lambda r: order[r["id"]])
                lines = [f"# Relationship brief {name}", "",
                         f"{len(rows)} relationships. For each: the two entities, the relation and its years, the current "
                         "text, and the campaign transcript fact it came from. Write only from this brief.", ""]
                manifest = []
                for i, r in enumerate(rows, 1):
                    run = (r["created_by"] or "")[len(CAMPAIGN):] if (r["created_by"] or "").startswith(CAMPAIGN) else ""
                    fact = run_facts(run).get(r["description"] or "", "") if run else ""
                    span = year(r["start_year"]) + ("" if r["end_year"] in (None, r["start_year"]) else f"–{year(r['end_year'])}")
                    manifest.append({"id": r["id"], "source": r["a_name"], "target": r["b_name"], "type": r["type"],
                                     "has_fact": bool(fact)})
                    lines += [
                        f"## {i}. {r['a_name']} — {r['type']} → {r['b_name']} ({span})",
                        "",
                        f"- id: {r['id']}",
                        f"- source: {r['a_name']} ({r['a_type']}, {year(r['a_s'])}–{year(r['a_e'])}): {r['a_sum'] or '—'}",
                        f"- target: {r['b_name']} ({r['b_type']}, {year(r['b_s'])}–{year(r['b_e'])}): {r['b_sum'] or '—'}",
                        f"- current text: {r['description'] or '—'}",
                        f"- campaign fact: {fact or '(none found)'}",
                        "",
                    ]
                (out / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False))
                tmp = out / "brief.md.tmp"
                tmp.write_text("\n".join(lines) + "\n")
                tmp.replace(out / "brief.md")
                click.echo(f"{out}: {len(rows)} rows ({sum(m['has_fact'] for m in manifest)} with a campaign fact)")

    @cli.command("rels-check")
    @click.argument("batch")
    @click.option("--file", "fname", default="texts.jsonl", show_default=True)
    def rels_check(batch: str, fname: str) -> None:
        """Validate a relationship batch's texts.jsonl (exit 1 on errors)."""
        from pipeline.writer.__main__ import brief_sections_rel, lost_accents

        out = OUT / batch
        manifest = {m["id"]: m for m in json.loads((out / "manifest.json").read_text())}
        sources = brief_sections_rel((out / "brief.md").read_text())
        errors: list[str] = []
        seen: set[str] = set()
        for n, line in enumerate((out / fname).read_text().splitlines(), 1):
            if not line.strip():
                continue
            try:
                d = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"line {n}: invalid JSON ({exc})")
                continue
            m = manifest.get(d.get("id"))
            if m is None:
                errors.append(f"line {n}: id not in this batch")
                continue
            label = f"{m['source']} {m['type']} {m['target']}"
            if d["id"] in seen:
                errors.append(f"{label}: listed twice")
            seen.add(d["id"])
            text = d.get("description")
            if not isinstance(text, str):
                errors.append(f"{label}: description must be a string")
                continue
            if d.get("kept") is True or d.get("skip") is True:
                continue
            t = text.strip()
            if not (TEXT_MIN <= len(t) <= TEXT_MAX):
                errors.append(f"{label}: {len(t)} chars (want {TEXT_MIN}–{TEXT_MAX})")
            if _META.search(t):
                errors.append(f"{label}: talks about its sources ({_META.search(t).group(0)!r})")
            lost = lost_accents(sources.get(d["id"], ""), t)
            if lost:
                errors.append(f"{label}: accents dropped ({', '.join(lost[:3])})")
        for i, m in manifest.items():
            if i not in seen:
                errors.append(f"{m['source']} {m['type']} {m['target']}: missing from {fname}")
        for e in errors:
            click.echo(f"ERROR   {e}")
        click.echo("OK" if not errors else f"{len(errors)} errors")
        if errors:
            raise SystemExit(1)
