"""Entity-profile tooling for the profile author and reviewer agents.

    python -m pipeline.profiles brief russian-empire --qid Q34266
        -> output/profiles/russian-empire/brief.md (what the atlas knows now)
    python -m pipeline.profiles check russian-empire [--json]
        -> validates api/resources/entity-profiles/russian-empire.json against
           the rules and the DB (every relationship row must match one row)
    python -m pipeline.profiles show russian-empire --year 1770
        -> what the sidebar would show at that year (phase + ranked rows)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import click

from pipeline.profiles.sources import (
    CAMPAIGN_PREFIX, DESCRIPTIONS, PROFILES, WORK, EntityFacts, Rel, connect, find_entity, gather,
    load_rels, run_scope,
)

# Limits the checker enforces (errors) and prefers (warnings).
SUMMARY_MAX = 320
PHASE_SUMMARY_MIN, PHASE_SUMMARY_MAX = 200, 900
PHASES_MIN, PHASES_MAX = 3, 12
REL_TEXT_MIN, REL_TEXT_MAX = 60, 480
BRIEF_DATED_MAX = 400


@click.group()
def cli() -> None:
    """Entity profiles: general summary, dated phases, relationship texts."""


def _span(start: int | None, end: int | None) -> str:
    def y(v: int | None) -> str:
        if v is None:
            return "?"
        return f"{-v} BCE" if v < 0 else str(v)
    if start is not None and end == start:
        return y(start)
    return f"{y(start)}–{y(end) if end is not None else 'today'}"


def _rel_line(r: Rel) -> str:
    arrow = "→" if r.outgoing else "←"
    qid = f" ({r.other_qid})" if r.other_qid else ""
    text = f' "{r.description}"' if r.description else " (no text)"
    return f"{_span(r.start_year, r.end_year)} | {r.type} {arrow} {r.other_name}{qid} [{r.other_type}, impact {r.other_impact}] |{text}"


def _rank_key(r: Rel) -> tuple:
    return (not r.description, r.type not in ("rules", "capital_of"), -(r.other_impact or 0))


@cli.command("brief")
@click.argument("slug")
@click.option("--qid", default=None)
@click.option("--name", default=None)
def brief_cmd(slug: str, qid: str | None, name: str | None) -> None:
    """Write output/profiles/<slug>/brief.md: the entity's current text, each campaign
    run's note on it, and its dated relationships with the transcript fact behind each."""
    facts = gather(qid, name)
    if facts is None:
        raise SystemExit(f"no unique entity for {name or ''} {qid or ''}")
    out = WORK / slug
    out.mkdir(parents=True, exist_ok=True)
    (out / "brief.md").write_text(render_brief(facts))
    dated = sum(1 for r in facts.rels if r.start_year is not None)
    click.echo(f"{out / 'brief.md'}: {facts.name} ({facts.qid}) · {len(facts.rels)} relationships, "
               f"{dated} dated, {sum(1 for r in facts.rels if r.fact)} with a transcript fact, "
               f"{len(facts.run_notes)} campaign notes")


def render_brief(f: EntityFacts) -> str:
    lines = [
        f"# Brief: {f.name} ({f.qid or 'no Q-id'})",
        "",
        f"- type: {f.type} · life: {_span(f.start_year, f.end_year)} · impact: {f.impact}",
        f"- aliases: {', '.join(f.aliases) or '—'}",
        f"- created by: {f.created_by}",
        f"- current summary: {f.summary or '—'}",
        f"- current significance: {f.significance or '—'}",
        f"- long description: {'yes, ' + str(len(f.description)) + ' chars' if f.description else 'none'}",
        "",
        "## Campaign notes",
        "",
        "Each campaign run that touched this entity wrote one line about it, from its own era and angle.",
        "They are dated raw material for the phases, not general summaries.",
        "",
    ]
    for run, label, note in f.run_notes:
        lines.append(f"- **{run}** [{run_scope(run)}] as “{label}”: {note}")
    if not f.run_notes:
        lines.append("- (none)")

    dated = sorted((r for r in f.rels if r.start_year is not None), key=lambda r: (r.start_year, r.type))
    shown = dated
    if len(dated) > BRIEF_DATED_MAX:
        keep = set(id(r) for r in sorted(dated, key=_rank_key)[:BRIEF_DATED_MAX])
        shown = [r for r in dated if id(r) in keep]
    lines += [
        "",
        f"## Dated relationships ({len(shown)} of {len(dated)} dated; {len(f.rels)} in all)",
        "",
        "year | type → other (this entity is the source) / ← (it is the target) | current text",
        "  ▸ the campaign transcript fact the row was extracted from, when known",
        "",
    ]
    for r in shown:
        lines.append(f"- {_rel_line(r)}")
        if r.fact:
            lines.append(f"  ▸ {r.fact}")

    undated = [r for r in f.rels if r.start_year is None]
    if undated:
        by_type: dict[str, list[Rel]] = {}
        for r in undated:
            by_type.setdefault(r.type, []).append(r)
        lines += ["", f"## Undated relationships ({len(undated)}), by type", ""]
        for t, rs in sorted(by_type.items(), key=lambda kv: -len(kv[1])):
            top = sorted(rs, key=lambda r: -(r.other_impact or 0))[:6]
            lines.append(f"- {t} ({len(rs)}): " + "; ".join(r.other_name for r in top))
    return "\n".join(lines) + "\n"


# ── check ────────────────────────────────────────────────────────────────────

def _match(rels: list[Rel], row: dict) -> list[Rel]:
    other, other_name = row.get("other") or "", row.get("other_name") or ""
    year = row.get("year")
    out = []
    for r in rels:
        if r.type != row.get("type"):
            continue
        if not ((re.fullmatch(r"Q[1-9]\d*", other) and r.other_qid == other) or (other_name and r.other_name == other_name)):
            continue
        if year is not None and r.start_year != year:
            continue
        out.append(r)
    return out


def check_profile(slug: str) -> dict:
    path = PROFILES / f"{slug}.json"
    errors: list[str] = []
    warnings: list[str] = []
    report = {"file": str(path), "errors": errors, "warnings": warnings}
    if not path.exists():
        errors.append("no such file")
        return report
    try:
        doc = json.loads(path.read_text())
    except json.JSONDecodeError as exc:
        errors.append(f"invalid JSON: {exc}")
        return report

    with connect() as conn:
        ent = find_entity(conn, doc.get("wikidata"), doc.get("name"))
        if ent is None:
            errors.append(f"no unique atlas entity for {doc.get('name')} {doc.get('wikidata')}")
            return report
        rels = load_rels(conn, ent["id"])
    report["entity"] = f"{ent['name']} ({ent['qid']})"

    summary = (doc.get("summary") or "").strip()
    if not summary:
        warnings.append("no general summary: the current one stays")
    elif len(summary) > SUMMARY_MAX:
        errors.append(f"summary is {len(summary)} chars (max {SUMMARY_MAX})")
    if summary and re.search(r"\b(in|on|by) \d{3,4}\b", summary) and not re.search(r"\d{3,4}\s*(–|-|to)\s*\d{3,4}", summary):
        warnings.append("summary names one year: a general summary covers the whole life (a span is fine)")

    significance = (doc.get("significance") or "").strip()
    if not significance:
        warnings.append("no significance: the current one stays")
    elif len(significance) > SUMMARY_MAX:
        errors.append(f"significance is {len(significance)} chars (max {SUMMARY_MAX})")

    phases = doc.get("phases") or []
    if not (PHASES_MIN <= len(phases) <= PHASES_MAX):
        errors.append(f"{len(phases)} phases (want {PHASES_MIN}–{PHASES_MAX})")
    prev_end: int | None = None
    life_start, life_end = ent["start_year"], ent["end_year"]
    for i, p in enumerate(phases, 1):
        start, end = p.get("start"), p.get("end")
        title, text = (p.get("title") or "").strip(), (p.get("summary") or "").strip()
        if not isinstance(start, int) or (end is not None and not isinstance(end, int)):
            errors.append(f"phase {i}: start/end must be integers (end may be null)")
            continue
        if end is not None and end < start:
            errors.append(f"phase {i}: ends before it starts")
        if prev_end is not None and start < prev_end:
            errors.append(f"phase {i}: overlaps phase {i - 1} (a shared boundary year is fine)")
        if i < len(phases) and end is None:
            errors.append(f"phase {i}: only the last phase may be open-ended")
        if prev_end is not None and start - prev_end > 1:
            warnings.append(f"phase {i}: gap of {start - prev_end} years before it ({prev_end}–{start})")
        prev_end = end if end is not None else 10**6
        if not title or len(title) > 70:
            errors.append(f"phase {i}: title missing or over 70 chars")
        if not (PHASE_SUMMARY_MIN <= len(text) <= PHASE_SUMMARY_MAX):
            errors.append(f"phase {i}: summary is {len(text)} chars (want {PHASE_SUMMARY_MIN}–{PHASE_SUMMARY_MAX})")
        if life_start is not None and start < life_start - 50:
            warnings.append(f"phase {i} starts {start}, well before the entity's life ({life_start}); check the entity's dates or the phase")
        if life_end is not None and end is not None and end > life_end + 50:
            warnings.append(f"phase {i} ends {end}, well after the entity's life ({life_end})")
    if phases and life_start is not None and isinstance(phases[0].get("start"), int) and phases[0]["start"] > life_start + 25:
        warnings.append(f"first phase starts {phases[0]['start']}, {phases[0]['start'] - life_start} years into its life ({life_start})")

    seen: set[str] = set()
    matched = 0
    for i, row in enumerate(doc.get("relationships") or [], 1):
        text = (row.get("description") or "").strip()
        label = f"relationship {i} ({row.get('other_name') or row.get('other')} {row.get('type')} {row.get('year')})"
        if not (REL_TEXT_MIN <= len(text) <= REL_TEXT_MAX):
            errors.append(f"{label}: text is {len(text)} chars (want {REL_TEXT_MIN}–{REL_TEXT_MAX})")
        hits = _match(rels, row)
        if not hits:
            errors.append(f"{label}: matches no relationship of this entity (other Q-id or exact name + type + start year)")
        elif len(hits) > 1:
            errors.append(f"{label}: matches {len(hits)} relationships; add the year or the Q-id")
        else:
            if hits[0].id in seen:
                errors.append(f"{label}: the same relationship is listed twice")
            seen.add(hits[0].id)
            matched += 1
    if seen:
        with connect() as conn:
            owners = {r["id"]: r["name"] for r in conn.execute(
                """SELECT k AS id, e.name FROM entities e,
                          jsonb_object_keys(e.attributes->'_profile_sync'->'relationships') k
                    WHERE e.attributes @> '{"_profile_sync": {}}'::jsonb
                      AND jsonb_typeof(e.attributes->'_profile_sync'->'relationships') = 'object'
                      AND e.entity_id <> %s::uuid""", (ent["id"],)).fetchall()}
        for rel_id in sorted(seen & owners.keys()):
            r = next(x for x in rels if x.id == rel_id)
            warnings.append(f"{r.other_name} {r.type} {r.start_year}: already written by the {owners[rel_id]} profile; "
                            "sync skips this row, so drop it or agree a text there")
    report["phases"] = len(phases)
    report["relationships"] = {"listed": len(doc.get("relationships") or []), "matched": matched}

    desc = DESCRIPTIONS / f"{slug}.md"
    report["description"] = desc.exists()
    if not desc.exists():
        warnings.append(f"no long description at {desc.relative_to(_REPO_ROOT)}")
    return report


@cli.command("check")
@click.argument("slug")
@click.option("--json", "as_json", is_flag=True)
def check_cmd(slug: str, as_json: bool) -> None:
    """Validate api/resources/entity-profiles/<slug>.json (exit 1 on errors)."""
    report = check_profile(slug)
    if as_json:
        click.echo(json.dumps(report, indent=1, ensure_ascii=False))
    else:
        click.echo(f"{report.get('entity', slug)}: {report.get('phases', 0)} phases, "
                   f"relationships {report.get('relationships', {})}, description: {report.get('description')}")
        for e in report["errors"]:
            click.echo(f"ERROR   {e}")
        for w in report["warnings"]:
            click.echo(f"warning {w}")
        click.echo("OK" if not report["errors"] else f"{len(report['errors'])} errors")
    if report["errors"]:
        raise SystemExit(1)


@cli.command("show")
@click.argument("slug")
@click.option("--year", type=int, required=True)
def show_cmd(slug: str, year: int) -> None:
    """Preview what the sidebar shows at YEAR from the profile file (before sync)."""
    doc = json.loads((PROFILES / f"{slug}.json").read_text())
    phase = None
    for p in doc.get("phases") or []:
        if p["start"] <= year <= (p.get("end") if p.get("end") is not None else 10**6):
            phase = p
    click.echo(f"Summary: {doc.get('summary')}")
    click.echo(f"Significance: {doc.get('significance')}")
    if phase:
        click.echo(f"\nIn {year} · {phase['title']} ({_span(phase['start'], phase.get('end'))})\n{phase['summary']}")
        lo, hi = phase["start"], phase.get("end") if phase.get("end") is not None else 2026
    else:
        click.echo(f"\n(no phase covers {year})")
        lo, hi = year - 25, year + 25
    with connect() as conn:
        ent = find_entity(conn, doc.get("wikidata"), doc.get("name"))
        rels = load_rels(conn, ent["id"]) if ent else []
    texts = {}
    for row in doc.get("relationships") or []:
        hits = _match(rels, row)
        if len(hits) == 1:
            texts[hits[0].id] = row["description"]
    window = [r for r in rels if r.start_year is not None and r.start_year <= hi and (r.end_year if r.end_year is not None else r.start_year) >= lo]
    for r in window:
        r.description = texts.get(r.id, r.description)
    window.sort(key=_rank_key)
    click.echo(f"\nRelationships in {lo}–{hi}: {len(window)}; the sidebar's top 8:")
    for r in window[:8]:
        click.echo(f"- {_rel_line(r)}{'  [new text]' if r.id in texts else ''}")


if __name__ == "__main__":
    cli()
