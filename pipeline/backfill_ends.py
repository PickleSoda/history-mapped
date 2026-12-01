#!/usr/bin/env python3
"""End-year backfill: close the open ranges of entities that ended, from their own Wikidata item.

An entity whose range has a start and no end "exists" in every later year, so the
year map and the MCP connector's what-was-happening show it long after it was gone
(the Minoan civilization in 44 BC). This fills only the missing end year, from the
item's own end statement, by the same rules as pipeline.backfill_dates:

  political_entity, military_unit          P576 dissolved, else P582 end time
  dynasty, diplomatic_relationship,         P576, else P582
    intellectual_movement
  archaeological_culture                    P582, else P576
  event_*, migration, epidemic_disease      P582, else P585 (a point in time)

Never: a start year is never changed, an open end that Wikidata also leaves open
stays open, a value is never invented or shifted. Skipped and listed instead:
  - start_disagrees   the item's own start is far from the row's (Nigeria at 2000 BC
                      against P571 1960): the row's start is suspect, not its end;
  - end_before_start, end_before_evidence (a dated relationship or chronicle step of
                      the entity's own after the end), coarse values the importer
                      would not store, conflicting properties, QIDs in doubt.

Writes, in one transaction, guarded on the QID and on the end still being open:
the range's end_year and end_date, and the end of each of the entity's map periods
that copied the range (end open, same start year), so the map ends it too. Then
`timeline:rebuild` for each changed entity. Dry run by default; --plan-json writes the
plan for a data migration that replays it elsewhere.

    pipeline/.venv/bin/python3 -m pipeline.backfill_ends --types political_entity    # dry run
    pipeline/.venv/bin/python3 -m pipeline.backfill_ends --apply
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from datetime import date
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import psycopg

from pipeline.local_db import dsn
from pipeline.audit.wd import QID_RE, WikidataClient
from pipeline.backfill_dates import (
    CONF_RANK,
    DECADE_PRECISION,
    END_SLACK,
    RULES,
    SPOT_CHECK_REJECTS,
    century_year,
    choose,
    confidence,
    date_text,
    fact_bounds,
    fetch_claims,
    in_doubt,
    load_facts,
    rebuild_timelines,
    resolve,
)

NOTE = "backfill_ends"
# The row's start and the item's own start this far apart: the row's start is suspect.
START_AGREE_YEARS = 50
DEFAULT_TYPES = (
    "political_entity", "military_unit", "dynasty", "archaeological_culture", "intellectual_movement",
    "diplomatic_relationship", "event_war", "event_battle", "event_treaty", "event_rebellion",
    "event_natural_disaster", "event_tech_adoption", "event_legal_reform", "event_economic_crisis",
    "migration", "epidemic_disease",
)


def load_state(cur, types: list[str]) -> list[dict]:
    """Entities with a QID whose primary range has a start and no end."""
    cur.execute("""
        SELECT e.entity_id::text AS entity_id, e.name, e.entity_type::text AS entity_type,
               e.wikidata_id, e.verification_status::text AS verification_status,
               CASE WHEN jsonb_typeof(e.attributes->'validation_flags') = 'array'
                    THEN e.attributes->'validation_flags' ELSE '[]'::jsonb END AS flags,
               t.temporal_range_id::text AS range_id, t.start_year
        FROM entities e
        JOIN entity_temporal_ranges t ON t.entity_id = e.entity_id AND t.is_primary
        WHERE e.wikidata_id IS NOT NULL AND e.wikidata_id <> ''
          AND t.start_year IS NOT NULL AND t.end_year IS NULL
          AND e.entity_type::text = ANY(%s)
        ORDER BY e.entity_id
    """, (types,))
    cols = [d[0] for d in cur.description]
    return [dict(zip(cols, r)) for r in cur.fetchall()]


def plan_end(e: dict, rec: dict | None, facts: list[tuple]) -> dict:
    """The end to write for one entity, or a skip with its reason."""
    def skip(reason: str, **kw) -> dict:
        return {"action": "skip", "reason": reason, **kw}

    rule = RULES.get(e["entity_type"])
    if rule is None or (not rule.ends and rule.end != "event"):
        return skip("type_not_covered")
    if in_doubt(e):
        return skip("qid_in_doubt")
    if not rec or rec.get("status") != "ok":
        return skip("qid_missing")
    if e["wikidata_id"] in SPOT_CHECK_REJECTS:
        return skip(f"spot_check:{SPOT_CHECK_REJECTS[e['wikidata_id']]}")
    dates = rec.get("dates") or {}

    point = rule.end == "event" and not dates.get("P582")
    eprop, end, why = choose(dates, ("P585",) if point else rule.ends)
    if end is None:
        return skip("still_open_on_wikidata" if why == "none" else f"end_{why}", end_prop=eprop)
    year = end["y"]
    end_text = date_text(end)
    if end["p"] < DECADE_PRECISION:
        year = century_year(end, e["entity_type"])
        if year is None:
            return skip("end_not_storable", end_prop=eprop)
        end_text = str(year)

    starts = ("P585",) if rule.end == "event" and not dates.get("P580") else rule.starts
    sprop, start, _ = choose(dates, starts)
    plan = {"end": year, "end_date": end_text, "end_prop": eprop,
            "wd_start": start["y"] if start else None, "start_prop": sprop,
            "confidence": confidence(end, dates[eprop])}
    if year < e["start_year"]:
        return skip("end_before_start", **plan)
    if start is not None and abs(start["y"] - e["start_year"]) > START_AGREE_YEARS:
        return skip("start_disagrees", **plan)
    _, latest = fact_bounds(facts)
    if latest and year < latest[0] - END_SLACK:
        return skip("end_before_evidence", latest=f"{latest[0]} {latest[1]}", **plan)
    return {"action": "update", "reason": "", **plan}


def load_structured_facts(cur, rows: list[dict]) -> dict[str, list[tuple]]:
    """load_facts without the years quoted in the entity's own prose (a description
    that mentions its 1900 excavation is no evidence the culture lasted until then),
    and without the open map periods this pass is about to close."""
    for r in rows:
        r.setdefault("summary", None)
        r.setdefault("description", None)
    facts = load_facts(cur, rows)
    starts = {r["entity_id"]: r["start_year"] for r in rows}
    return {eid: [f for f in fs if f[2] not in ("summary", "description")
                  and not (f[2].startswith("geometry ") and f[1] is None and f[0] == starts.get(eid))]
            for eid, fs in facts.items()}


def apply_plan(cur, plans: list[tuple[dict, dict]]) -> list[str]:
    applied: list[str] = []
    for e, p in plans:
        args = {"rid": e["range_id"], "eid": e["entity_id"], "qid": e["wikidata_id"], "sy": e["start_year"],
                "ey": p["end"], "ed": p["end_date"], "note": f"{NOTE}:{p['end_prop']}"}
        cur.execute("""
            UPDATE entity_temporal_ranges
            SET end_year = %(ey)s, end_date = %(ed)s,
                notes = CASE WHEN coalesce(notes, '') = '' THEN %(note)s ELSE notes || ' ' || %(note)s END,
                updated_at = now()
            WHERE temporal_range_id = %(rid)s::uuid AND end_year IS NULL AND start_year = %(sy)s
              AND EXISTS (SELECT 1 FROM entities WHERE entity_id = %(eid)s::uuid AND wikidata_id = %(qid)s)
        """, args)
        if cur.rowcount == 0:
            continue
        cur.execute("""
            UPDATE geometry_periods SET end_year = %(ey)s, updated_at = now()
            WHERE entity_id = %(eid)s::uuid AND end_year IS NULL AND start_year IS NOT DISTINCT FROM %(sy)s
        """, args)
        applied.append(e["entity_id"])
    return applied


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="write rows (default: dry run)")
    ap.add_argument("--types", nargs="*", default=list(DEFAULT_TYPES), help="entity types to cover")
    ap.add_argument("--no-timelines", action="store_true", help="skip the timeline rebuild after --apply")
    ap.add_argument("--cache", type=Path, default=Path("output/audit/cache"), help="Wikidata cache dir")
    ap.add_argument("--out", type=Path, default=Path(f"output/audit/ends-backfill-{date.today():%Y%m%d}"),
                    help="directory for planned.csv")
    ap.add_argument("--plan-json", type=Path, default=None, help="also write the plan as JSON for a data migration")
    args = ap.parse_args()

    conn = psycopg.connect(dsn())
    cur = conn.cursor()
    rows = load_state(cur, args.types)
    print(f"{len(rows)} entities with a QID, a start year and no end year\n")

    client = WikidataClient(args.cache, max_rps=1.0, workers=1)
    qids = sorted({r["wikidata_id"] for r in rows if QID_RE.match(r["wikidata_id"])})
    print(f"Fetching date claims for {len(qids)} QIDs…", flush=True)
    claims = fetch_claims(client, qids)
    facts = load_structured_facts(cur, rows)

    results = []
    for e in rows:
        rec = resolve(claims, e["wikidata_id"])[1] if QID_RE.match(e["wikidata_id"]) else None
        results.append((e, plan_end(e, rec, facts.get(e["entity_id"], []))))
    todo = [(e, p) for e, p in results if p["action"] == "update"]

    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / "planned.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["entity_id", "name", "type", "qid", "action", "reason", "start_year", "end_year", "end_date",
                    "end_prop", "wd_start", "start_prop", "confidence", "latest"])
        for e, p in results:
            w.writerow([e["entity_id"], e["name"], e["entity_type"], e["wikidata_id"], p["action"], p["reason"],
                        e["start_year"], p.get("end"), p.get("end_date"), p.get("end_prop"), p.get("wd_start"),
                        p.get("start_prop"), p.get("confidence"), p.get("latest", "")])
    if args.plan_json:
        args.plan_json.parent.mkdir(parents=True, exist_ok=True)
        args.plan_json.write_text(json.dumps({"ends": [
            {"entity_id": e["entity_id"], "wikidata_id": e["wikidata_id"], "name": e["name"],
             "range_id": e["range_id"], "start_year": e["start_year"], "end_year": p["end"],
             "end_date": p["end_date"], "end_prop": p["end_prop"]}
            for e, p in todo]}, ensure_ascii=False, indent=1) + "\n")

    print("=" * 72)
    print("END BACKFILL" + ("  (APPLYING)" if args.apply else "  (DRY RUN)"))
    print("=" * 72)
    print(f"Ends to write: {len(todo)} / {len(rows)}   (plan: {args.out / 'planned.csv'})")
    for t, n in Counter(e["entity_type"] for e, _ in todo).most_common():
        print(f"   {t:28s} {n}")
    print("By confidence: " + ", ".join(f"{k} {n}" for k, n in sorted(
        Counter(p["confidence"] for _, p in todo).items(), key=lambda kv: -CONF_RANK[kv[0]])))
    print("Skipped:")
    for reason, n in Counter(p["reason"] for _, p in results if p["action"] == "skip").most_common():
        print(f"   {reason:28s} {n}")

    if args.apply:
        print("\nApplying in a single transaction…")
        try:
            applied = apply_plan(cur, todo)
            conn.commit()
            print(f"  committed {len(applied)} ends.")
        except Exception:
            conn.rollback()
            print("  ROLLED BACK on error.")
            raise
        if not args.no_timelines and applied:
            rebuild_timelines(applied)
    else:
        print("\nDry run: re-run with --apply to write.")
    conn.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
