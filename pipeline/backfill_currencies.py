"""Link states to the currencies they used (Wikidata P38).

In December 2026 only 202 of ~10,600 states and dynasties were linked to a
currency: the bulk polity imports kept P38 as a relationship hint, and the
currency was usually not in the atlas, so the hint never resolved. This
backfill reads every P38 statement of our states (with its start and end
qualifiers), lists the currencies we lack for a bulk slice, and, once those
are imported, links each state to its currency through the app's own hint
resolver (`pipeline:resolve-relationships`).

    python -m pipeline.backfill_currencies plan            # statements + missing currencies
    python -m pipeline.backfill_currencies slice [--drop Q1,Q2]   # writes the bulk slice spec
    python -m pipeline.bulk import economy-currencies       # (the orchestrator runs this)
    python -m pipeline.backfill_currencies link [--yes]     # hints -> relationships

Dates come only from the statement's own P580/P582 qualifiers (year precision
or finer); without them the link stays undated. The links never derive a map
point (`derive_geometry_period` false): a currency has no place of its own,
and a state's point for "the years it used the lira" would be a duplicate.
Every created relationship id goes to `output/backfill-currencies/link-<stamp>.csv`.
"""
from __future__ import annotations

import argparse
import csv
import json
import logging
import subprocess
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import psycopg  # noqa: E402

from pipeline.bulk.fetch import rdf_year  # noqa: E402
from pipeline.bulk.wdqs import Client, qid_of, value  # noqa: E402
from pipeline.local_db import dsn  # noqa: E402

logger = logging.getLogger(__name__)

QLEVER = "https://qlever.dev/api/wikidata"
BATCH = 2000
OUT = _REPO_ROOT / "output" / "backfill-currencies"
SLICE_ID = "economy-currencies"
SLICE_PATH = _REPO_ROOT / "pipeline" / "bulk" / "slices" / f"{SLICE_ID}.json"
STATE_TYPES = ("political_entity", "dynasty")
CURRENCY_TYPE = "currency_monetary_system"
BATCH_ID = "backfill-currencies"
COMPOSE = str(_REPO_ROOT / "docker" / "docker-compose.yml")
YEAR_PRECISION = 9  # Wikidata time precision: 9 = year, 10 = month, 11 = day


def statements_query(qids: list[str]) -> str:
    vals = " ".join(f"wd:{q}" for q in qids)
    return f"""PREFIX pqv: <http://www.wikidata.org/prop/qualifier/value/>
SELECT ?s ?c ?rank ?start ?startPrec ?end ?endPrec WHERE {{
  VALUES ?s {{ {vals} }}
  ?s p:P38 ?st . ?st ps:P38 ?c ; wikibase:rank ?rank .
  OPTIONAL {{ ?st pqv:P580 ?sv . ?sv wikibase:timeValue ?start ; wikibase:timePrecision ?startPrec . }}
  OPTIONAL {{ ?st pqv:P582 ?ev . ?ev wikibase:timeValue ?end ; wikibase:timePrecision ?endPrec . }}
}}"""


def describe_query(qids: list[str]) -> str:
    vals = " ".join(f"wd:{q}" for q in qids)
    return f"""SELECT ?c ?label ?desc ?links (GROUP_CONCAT(DISTINCT ?classLabel; separator="; ") AS ?classes) WHERE {{
  VALUES ?c {{ {vals} }}
  OPTIONAL {{ ?c rdfs:label ?label FILTER(LANG(?label) = "en") }}
  OPTIONAL {{ ?c schema:description ?desc FILTER(LANG(?desc) = "en") }}
  OPTIONAL {{ ?c wikibase:sitelinks ?links }}
  OPTIONAL {{ ?c wdt:P31 ?class . ?class rdfs:label ?classLabel FILTER(LANG(?classLabel) = "en") }}
}} GROUP BY ?c ?label ?desc ?links"""


def dated(year_value: str | None, precision: str | None) -> int | None:
    if not year_value or precision is None or int(precision) < YEAR_PRECISION:
        return None
    return rdf_year(year_value)


def parse_statements(rows: list[dict]) -> list[dict]:
    """One record per (state, currency, start, end), deprecated statements dropped."""
    seen: set[tuple] = set()
    out = []
    for b in rows:
        if (value(b, "rank") or "").endswith("DeprecatedRank"):
            continue
        rec = {
            "state": qid_of(value(b, "s")),
            "currency": qid_of(value(b, "c")),
            "start": dated(value(b, "start"), value(b, "startPrec")),
            "end": dated(value(b, "end"), value(b, "endPrec")),
        }
        if not rec["currency"] or not rec["currency"].startswith("Q"):
            continue  # "unknown value" / "no value"
        key = (rec["state"], rec["currency"], rec["start"], rec["end"])
        if key not in seen:
            seen.add(key)
            out.append(rec)
    return out


def qid_rows(conn: psycopg.Connection, types: tuple[str, ...]) -> dict[str, list[str]]:
    """QID -> entity ids of these types (more than one id = an ambiguous QID)."""
    found: dict[str, list[str]] = defaultdict(list)
    for eid, qid in conn.execute(
        "SELECT entity_id::text, wikidata_id FROM entities WHERE entity_type::text = ANY(%s) "
        "AND wikidata_id ~ '^Q[1-9][0-9]*$' AND verification_status <> 'rejected'",
        (list(types),),
    ):
        found[qid].append(eid)
    return found


def cmd_plan(args: argparse.Namespace) -> int:
    client = Client(min_interval=2.0, timeout=120.0, endpoint=args.endpoint)
    with psycopg.connect(dsn()) as conn:
        states = qid_rows(conn, STATE_TYPES)
        currencies = qid_rows(conn, (CURRENCY_TYPE,))
        other = dict(conn.execute(
            "SELECT wikidata_id, entity_type::text FROM entities WHERE entity_type::text <> %s AND wikidata_id ~ '^Q'",
            (CURRENCY_TYPE,),
        ).fetchall())
    qids = sorted(states)
    statements: list[dict] = []
    for i in range(0, len(qids), BATCH):
        statements += parse_statements(client.sparql(statements_query(qids[i : i + BATCH])))
        logger.info("%d / %d states read, %d statements", min(i + BATCH, len(qids)), len(qids), len(statements))
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "statements.jsonl").open("w") as fh:
        for rec in statements:
            fh.write(json.dumps(rec) + "\n")

    per_currency = Counter(r["currency"] for r in statements)
    missing = sorted(q for q in per_currency if q not in currencies)
    described: dict[str, dict] = {}
    for i in range(0, len(missing), 400):
        for b in client.sparql(describe_query(missing[i : i + 400])):
            described[qid_of(value(b, "c"))] = {
                "label": value(b, "label") or "",
                "desc": value(b, "desc") or "",
                "sitelinks": int(value(b, "links") or 0),
                "classes": value(b, "classes") or "",
            }
    with (OUT / "missing-currencies.tsv").open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["qid", "label", "states", "sitelinks", "held_as", "classes", "description"])
        for q in sorted(missing, key=lambda q: -per_currency[q]):
            d = described.get(q, {})
            w.writerow([q, d.get("label", ""), per_currency[q], d.get("sitelinks", 0), other.get(q, ""),
                        d.get("classes", ""), d.get("desc", "")])
    dated_n = sum(1 for r in statements if r["start"] or r["end"])
    logger.info(
        "%d statements on %d states (%d dated); %d currencies, %d held, %d missing -> %s",
        len(statements), len({r["state"] for r in statements}), dated_n, len(per_currency),
        len(per_currency) - len(missing), len(missing), OUT / "missing-currencies.tsv",
    )
    return 0


def cmd_slice(args: argparse.Namespace) -> int:
    drop = {q.strip() for q in (args.drop or "").split(",") if q.strip()}
    with (OUT / "missing-currencies.tsv").open() as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    keep = [r["qid"] for r in rows if r["qid"] not in drop and not r["held_as"]]
    spec = {
        "id": SLICE_ID,
        "entity_type": CURRENCY_TYPE,
        "description": "Currencies our states used (Wikidata P38 of a state in the atlas), from pipeline.backfill_currencies",
        "where": "VALUES ?item { " + " ".join(f"wd:{q}" for q in keep) + " }",
        "min_sitelinks": 0,
        "enwiki": False,
        "require": [],
        "priority": 3,
        "notes": f"{len(keep)} currencies named by P38 on a state we hold; {len(drop)} dropped by hand "
                 f"({', '.join(sorted(drop)) or 'none'}); held under another type: skipped. "
                 "Then `python -m pipeline.backfill_currencies link`.",
    }
    SLICE_PATH.write_text(json.dumps(spec, indent=1) + "\n")
    logger.info("%s: %d currencies (%d dropped)", SLICE_PATH, len(keep), len(drop))
    return 0


def cmd_link(args: argparse.Namespace) -> int:
    statements = [json.loads(line) for line in (OUT / "statements.jsonl").open()]
    stamp = time.strftime("%Y%m%d-%H%M%S")
    batch = f"{BATCH_ID}-{stamp}"
    with psycopg.connect(dsn()) as conn:
        states = qid_rows(conn, STATE_TYPES)
        currencies = qid_rows(conn, (CURRENCY_TYPE,))
        hints, skipped = [], Counter()
        for r in statements:
            s, c = states.get(r["state"], []), currencies.get(r["currency"], [])
            if not s or not c:
                skipped["currency not held" if s else "state not held"] += 1
                continue
            if len(s) > 1 or len(c) > 1:
                skipped["ambiguous QID"] += 1
                continue
            hints.append((s[0], r["currency"], r["start"], r["end"]))
        logger.info("%d hints to add, skipped %s", len(hints), dict(skipped))
        if not args.yes:
            logger.info("dry run (pass --yes to write)")
            return 0
        conn.execute(
            """INSERT INTO pipeline_relationship_hints
               (source_entity_id, relationship_type, target_wikidata_id, confidence, wikidata_property,
                batch_id, resolved, temporal_start, temporal_end, created_at)
               SELECT h.s::uuid, 'used_currency', h.c, 'medium', 'wikidata:P38', %s, false, h.ts, h.te, now()
               FROM unnest(%s::text[], %s::text[], %s::text[], %s::text[]) AS h(s, c, ts, te)""",
            (
                batch,
                [h[0] for h in hints],
                [h[1] for h in hints],
                [str(h[2]) if h[2] is not None else None for h in hints],
                [str(h[3]) if h[3] is not None else None for h in hints],
            ),
        )
        conn.commit()

    subprocess.run(
        ["docker", "compose", "-f", COMPOSE, "exec", "-T", "app", "php", "artisan",
         "pipeline:resolve-relationships", batch, "--sync"],
        check=True,
    )

    created_by = f"pipeline:{batch}"
    with psycopg.connect(dsn()) as conn:
        derived = conn.execute(
            """DELETE FROM geometry_periods WHERE provenance_mode = 'derived' AND relationship_id IN
               (SELECT relationship_id FROM relationships WHERE created_by = %s) RETURNING geometry_period_id""",
            (created_by,),
        ).rowcount
        conn.execute("UPDATE relationships SET derive_geometry_period = false WHERE created_by = %s", (created_by,))
        rows = conn.execute(
            """SELECT r.relationship_id::text, s.name, s.wikidata_id, t.name, t.wikidata_id, r.start_year, r.end_year
               FROM relationships r JOIN entities s ON s.entity_id = r.source_entity_id
               JOIN entities t ON t.entity_id = r.target_entity_id WHERE r.created_by = %s ORDER BY s.name""",
            (created_by,),
        ).fetchall()
        notes = conn.execute(
            "SELECT resolution_note, count(*) FROM pipeline_relationship_hints WHERE batch_id = %s GROUP BY 1",
            (batch,),
        ).fetchall()
        conn.commit()
    log = OUT / f"link-{stamp}.csv"
    with log.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["relationship_id", "state", "state_qid", "currency", "currency_qid", "start_year", "end_year"])
        w.writerows(rows)
    logger.info("batch %s: %s; %d relationships (log %s); %d derived periods removed",
                batch, dict(notes), len(rows), log, derived)
    logger.info("rollback: DELETE FROM relationships WHERE created_by = '%s'", created_by)
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan", help="read P38 statements, list the currencies we lack")
    p.add_argument("--endpoint", default=QLEVER)
    s = sub.add_parser("slice", help="write the bulk slice spec for the missing currencies")
    s.add_argument("--drop", help="comma-separated QIDs to leave out (not currencies)")
    l_ = sub.add_parser("link", help="add hints for held pairs and resolve them")
    l_.add_argument("--yes", action="store_true")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    return {"plan": cmd_plan, "slice": cmd_slice, "link": cmd_link}[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
