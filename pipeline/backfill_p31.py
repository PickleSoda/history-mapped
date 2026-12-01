"""Store each entity's Wikidata classes (P31) in `attributes._p31`.

Bulk imports keep up to eight P31 values per row (pipeline/bulk/build.py), and
tag derivation reads them (DeriveTagsAction, "theme from the Wikidata class").
Rows from the older campaigns and backfills hold a QID but no classes, so no
class-based theme reaches them: the Great Depression was never tagged Trade &
Economy. This fills `_p31` for every row with a QID and no `_p31`, in batches
from a Wikidata SPARQL endpoint (QLever by default: one query per 2,000 QIDs).

A QID with no P31 gets `[]`, so it is not asked for again. Nothing else in the
row changes (not `updated_at`).

    python -m pipeline.backfill_p31 --dry-run     # counts only
    python -m pipeline.backfill_p31               # write
"""
from __future__ import annotations

import argparse
import json
import logging
import re
import sys
from collections import defaultdict
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import psycopg  # noqa: E402

from pipeline.bulk.wdqs import Client  # noqa: E402
from pipeline.local_db import dsn  # noqa: E402

logger = logging.getLogger(__name__)

QLEVER = "https://qlever.dev/api/wikidata"
BATCH = 2000
MAX_CLASSES = 8  # as the bulk import keeps
QID_RE = re.compile(r"^Q[1-9][0-9]*$")
ENTITY_URI = "http://www.wikidata.org/entity/"


def classes_query(qids: list[str]) -> str:
    values = " ".join(f"wd:{q}" for q in qids)
    return f"SELECT ?item ?class WHERE {{ VALUES ?item {{ {values} }} ?item wdt:P31 ?class . }}"


def parse_classes(bindings: list[dict], qids: list[str]) -> dict[str, list[str]]:
    """QID -> its P31 QIDs (sorted, at most MAX_CLASSES); every asked QID present."""
    found: dict[str, set[str]] = defaultdict(set)
    for b in bindings:
        item = b["item"]["value"].removeprefix(ENTITY_URI)
        cls = b["class"]["value"].removeprefix(ENTITY_URI)
        if QID_RE.match(item) and QID_RE.match(cls):
            found[item].add(cls)
    return {q: sorted(found.get(q, ()), key=lambda c: int(c[1:]))[:MAX_CLASSES] for q in qids}


def pending(conn: psycopg.Connection) -> list[tuple[str, str]]:
    rows = conn.execute(
        """
        SELECT entity_id::text, wikidata_id FROM entities
        WHERE wikidata_id ~ '^Q[1-9][0-9]*$'
          AND verification_status <> 'rejected'
          AND NOT (COALESCE(attributes, '{}'::jsonb) ? '_p31')
        ORDER BY wikidata_id
        """
    ).fetchall()
    return [(r[0], r[1]) for r in rows]


def write(conn: psycopg.Connection, rows: list[tuple[str, str]], classes: dict[str, list[str]]) -> int:
    ids = [r[0] for r in rows]
    values = [json.dumps(classes.get(r[1], [])) for r in rows]
    cur = conn.execute(
        """
        UPDATE entities e
        SET attributes = jsonb_set(COALESCE(e.attributes, '{}'::jsonb), '{_p31}', v.p31)
        FROM (SELECT unnest(%s::uuid[]) AS id, unnest(%s::jsonb[]) AS p31) v
        WHERE e.entity_id = v.id
        """,
        (ids, values),
    )
    return cur.rowcount


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--dry-run", action="store_true", help="count, fetch one batch, write nothing")
    ap.add_argument("--endpoint", default=QLEVER)
    ap.add_argument("--limit", type=int, default=0, help="stop after this many rows (0 = all)")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    client = Client(min_interval=1.0, timeout=120.0, endpoint=args.endpoint)
    with psycopg.connect(dsn()) as conn:
        rows = pending(conn)
        if args.limit:
            rows = rows[: args.limit]
        logger.info("%d rows with a QID and no _p31", len(rows))
        written = with_classes = 0
        for start in range(0, len(rows), BATCH):
            batch = rows[start : start + BATCH]
            qids = sorted({q for _, q in batch})
            classes = parse_classes(client.sparql(classes_query(qids)), qids)
            with_classes += sum(1 for _, q in batch if classes[q])
            if args.dry_run:
                logger.info("dry run: first batch %d rows, %d with classes", len(batch), with_classes)
                return 0
            written += write(conn, batch, classes)
            conn.commit()
            logger.info("%d / %d written (%d with classes)", written, len(rows), with_classes)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
