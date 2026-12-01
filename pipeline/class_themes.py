"""Which Wikidata classes give an entity a theme tag.

Tag derivation (DeriveTagsAction, step 5b) tags an entity with a theme when
one of its classes (`attributes._p31`, see pipeline/backfill_p31.py) is listed
in `api/database/data/tags/class-themes.json`. This script writes that file.

Each theme has ROOTS: a root and every subclass of it (P279*) count, except
classes under an EXCLUDE root. EXACT classes count only as themselves: their
subclass trees are too tangled to follow ("business" reaches universities and
Czech municipalities, "coin" has 144k subclasses, one per coin type). Only
classes that entities in the local database hold are written, so run this
again after a bulk import brings new classes:

    python -m pipeline.class_themes            # writes the JSON
    python -m pipeline.class_themes --dry-run  # prints counts
    php artisan tags:sync                      # then re-derive the tags
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import psycopg  # noqa: E402

from pipeline.bulk.wdqs import Client  # noqa: E402
from pipeline.local_db import dsn  # noqa: E402

OUT = _REPO_ROOT / "api" / "database" / "data" / "tags" / "class-themes.json"
QLEVER = "https://qlever.dev/api/wikidata"
ENTITY_URI = "http://www.wikidata.org/entity/"

# theme slug -> {"roots": [...], "exact": [...], "exclude": [...]}
THEMES: dict[str, dict[str, list[str]]] = {
    "trade": {
        "roots": [
            "Q22687",     # bank
            "Q650241",    # financial institution
            "Q11691",     # stock exchange
            "Q464780",    # mint
            "Q162157",    # chartered company
            "Q2865305",   # trading company
            "Q134161",    # joint-stock company
            "Q170161",    # guild
            "Q330284",    # marketplace
            "Q132510",    # market
            "Q2080521",   # market hall
            "Q510177",    # souq
            "Q219760",    # bazaar
            "Q288514",    # fair
            "Q186347",    # caravanserai
            "Q39463",     # trading post
            "Q181623",    # warehouse
            "Q1362225",   # warehouse (storage building)
            "Q44782",     # port
            "Q283202",    # harbor
            "Q820477",    # mine
            "Q188040",    # quarry
            "Q211748",    # oil field
            "Q1880708",   # saltworks
            "Q188913",    # plantation
            "Q83405",     # factory
            "Q380342",    # manufactory
            "Q1662011",   # industrial building
            "Q10832530",  # ironworks
            "Q190928",    # shipyard
            "Q131734",    # brewery
            "Q44494",     # mill
            "Q627236",    # company town
            "Q8142",      # currency
            "Q252550",    # trade agreement
            "Q273005",    # economic system
            # economic crises (also the event_economic_crisis type)
            "Q290178", "Q114380", "Q176494", "Q207781", "Q1020018", "Q185565", "Q1092023",
        ],
        "exact": [
            "Q4830453",   # business
            "Q6881511",   # enterprise
            "Q783794",    # company
            "Q41207",     # coin
            "Q15484785",  # coin hoard
            "Q860641",    # gold coin
            "Q610038",    # silver coin
            "Q11650194",  # bronze coin
            "Q405155",    # trade route
        ],
        "exclude": [
            "Q69391739",  # Greek colony (a settlement, reached via trading post)
            "Q1195942",   # fire station
            "Q746628",    # studio (recording, television, photographic…)
            "Q1324633",   # naval base
            "Q11637431",  # military port
            "Q721207",    # marina (leisure)
            "Q1745026",   # naval arsenal
            "Q1412205",   # armory
            "Q17504814",  # gunpowder magazine
            "Q2100004",   # powder tower
            "Q2153495",   # ammunition dump
            "Q124638970", # munitions factory
            "Q182683",    # biennale
            "Q1483341",   # chamber of rhetoric
            "Q39917125",  # railway building
            "Q2324835",   # national railway
            "Q47003909",  # printery
        ],
    },
    "massacres": {
        "roots": [],
        "exact": [
            "Q3199915",   # massacre
            "Q750215",    # mass murder
            "Q177716",    # pogrom
            "Q41397",     # genocide
            "Q135010",    # war crime
            "Q6983405",   # Nazi crime
        ],
        "exclude": [],
    },
}


def db_classes(conn: psycopg.Connection) -> set[str]:
    rows = conn.execute(
        """
        SELECT DISTINCT x FROM entities e, jsonb_array_elements_text(e.attributes->'_p31') x
        WHERE e.verification_status <> 'rejected' AND jsonb_typeof(e.attributes->'_p31') = 'array'
        """
    ).fetchall()
    return {r[0] for r in rows}


def subclasses(client: Client, roots: list[str]) -> set[str]:
    """Every class under `roots` (P279*), roots included."""
    if not roots:
        return set()
    values = " ".join(f"wd:{r}" for r in roots)
    rows = client.sparql(f"SELECT DISTINCT ?c WHERE {{ VALUES ?r {{ {values} }} ?c wdt:P279* ?r . }}")
    return {b["c"]["value"].removeprefix(ENTITY_URI) for b in rows}


def labels(client: Client, classes: set[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    ordered = sorted(classes)
    for i in range(0, len(ordered), 500):
        values = " ".join(f"wd:{c}" for c in ordered[i : i + 500])
        rows = client.sparql(
            f'SELECT ?c ?l WHERE {{ VALUES ?c {{ {values} }} ?c rdfs:label ?l . FILTER(LANG(?l) = "en") }}'
        )
        for b in rows:
            out[b["c"]["value"].removeprefix(ENTITY_URI)] = b["l"]["value"]
    return out


def build(held: set[str], client: Client) -> dict[str, dict]:
    themes_of: dict[str, set[str]] = {}
    for theme, spec in THEMES.items():
        wanted = (subclasses(client, spec["roots"]) - subclasses(client, spec["exclude"])) | set(spec["exact"])
        for cls in wanted & held:
            themes_of.setdefault(cls, set()).add(theme)
    names = labels(client, set(themes_of))
    return {
        cls: {"label": names.get(cls, ""), "themes": sorted(themes_of[cls])}
        for cls in sorted(themes_of, key=lambda c: int(c[1:]))
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--endpoint", default=QLEVER)
    args = ap.parse_args(argv)

    client = Client(min_interval=2.0, timeout=180.0, endpoint=args.endpoint)
    with psycopg.connect(dsn()) as conn:
        held = db_classes(conn)
    classes = build(held, client)
    per_theme: dict[str, int] = {}
    for entry in classes.values():
        for t in entry["themes"]:
            per_theme[t] = per_theme.get(t, 0) + 1
    print(f"{len(held)} classes held; {len(classes)} give a theme: {per_theme}")
    if args.dry_run:
        return 0
    doc = {
        "_comment": "Wikidata class (P31) -> theme tag slugs, read by DeriveTagsAction (step 5b). "
        "Generated by `python -m pipeline.class_themes` from the roots in pipeline/class_themes.py; "
        "edit those and regenerate rather than editing this file.",
        "classes": classes,
    }
    OUT.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(_REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
