"""Trade-route lines for the atlas map.

A trade route was a point at best (93 rows, one point in December 2026). Each
route that gets a line has one file, `api/resources/route-paths/<slug>.json`:

    {
      "slug": "silk-road",
      "entity": {"name": "Silk Road", "wikidata": "Q36288"},   # or "entity_id" for a row with no QID
      "period": {"start": -138, "end": 1453},
      "period_source": "map story silk-road (fact-checked)",
      "provenance": "story:silk-road" | "drawn",
      "lines": [{"id": "hexi", "label": "Hexi Corridor road", "kind": "road",
                 "waypoints": [{"name": "Chang'an", "at": [108.94, 34.26]}, ...],   # drawn files
                 "line": [[lon, lat], ...]}],
      "sources": [{"title": "Silk Road", "url": "https://en.wikipedia.org/wiki/Silk_Road"}],
      "notes": "..."
    }

Line kinds: road, caravan (overland), river, sea. A drawn file lists named
waypoints (ports, towns, passes, capes, straits, with coordinates); `build`
turns them into the line, each leg along the great circle (layout.route).

    python -m pipeline.route_paths from-story silk-road   # lines from a map story about the route itself
    python -m pipeline.route_paths build <slug>           # waypoints -> line (drawn files)
    python -m pipeline.route_paths check [slug ...]       # entity, period, geometry, land/sea
    python -m pipeline.route_paths load [slug ...] [--yes]

`load` replaces the entity's earlier route period (created_by
`pipeline:route-paths`) with one `route` geometry period: the lines in
`territory_geom` (split at the 180th meridian), a point on the route near its
centre in `geom` (so the queries that read a point keep working; an empty
primary location takes it too), the file's period as
its years. The period's years come from the story or the sources, never from
the entity's own dates when those are missing. Remove them all with
`DELETE FROM geometry_periods WHERE created_by = 'pipeline:route-paths'`.
"""
from __future__ import annotations

import argparse
import csv
import json
import logging
import math
import sys
import time
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

logger = logging.getLogger(__name__)

ROUTES_DIR = _REPO_ROOT / "api" / "resources" / "route-paths"
STORIES_DIR = _REPO_ROOT / "api" / "resources" / "map-stories"
LOG_DIR = _REPO_ROOT / "output" / "route-paths"
CREATED_BY = "pipeline:route-paths"
KINDS = ("road", "caravan", "river", "sea")
# Story route kinds -> ours. A story's "voyage" and "trade" lanes are at sea
# unless they run mostly over land (the Silk Road's trade lanes are caravans).
STORY_KINDS = {"road": "road", "river": "river", "voyage": "sea", "naval": "sea", "caravan": "caravan"}
SEA_LAND_RUN_KM = 80  # a sea line may not cross this much land between two seas
LAND_SEA_SHARE = 0.25  # an overland line may not run more than this share at sea


# ---------------------------------------------------------------- geometry

def split_antimeridian(line: list[list[float]]) -> list[list[list[float]]]:
    """Cut a line where it crosses the 180th meridian (a jump of more than 180
    degrees between two points), so each part stays within [-180, 180]."""
    parts: list[list[list[float]]] = [[list(line[0])]]
    for a, b in zip(line, line[1:]):
        if abs(b[0] - a[0]) > 180:
            edge = 180.0 if a[0] > 0 else -180.0
            bx = b[0] + (360 if edge > 0 else -360)
            t = (edge - a[0]) / (bx - a[0]) if bx != a[0] else 0.5
            lat = a[1] + (b[1] - a[1]) * t
            parts[-1].append([edge, round(lat, 4)])
            parts.append([[-edge, round(lat, 4)]])
        parts[-1].append(list(b))
    return [p for p in parts if len(p) >= 2]


def length_km(line: list[list[float]]) -> float:
    from pipeline.map_stories.geo import distance

    return sum(distance(a, b) for a, b in zip(line, line[1:])) / 1000


def central_point(lines: list[list[list[float]]]) -> list[float]:
    """The vertex nearest the length-weighted centre of all the lines (taken
    the short way across the 180th meridian): a point on the route near its
    heart, not the middle of whichever lane happens to be longest."""
    from pipeline.map_stories.antimeridian import nearest_copy, unwrap_line
    from pipeline.map_stories.geo import distance, wrap_lon

    ref = lines[0][0][0]
    unwrapped = []
    for ln in lines:
        u = unwrap_line([list(p) for p in ln])
        shifted = nearest_copy(u[0], ref)
        dx = shifted[0] - u[0][0]
        unwrapped.append([[x + dx, y] for x, y in u])
    sx = sy = total = 0.0
    for ln in unwrapped:
        for a, b in zip(ln, ln[1:]):
            w = distance(a, b)
            sx += w * (a[0] + b[0]) / 2
            sy += w * (a[1] + b[1]) / 2
            total += w
    centre = [sx / total, sy / total] if total else unwrapped[0][0]
    best = min((p for ln in unwrapped for p in ln), key=lambda p: distance(p, centre))
    return [round(wrap_lon(best[0]), 5), round(best[1], 5)]


def multiline_wkt(lines: list[list[list[float]]]) -> str:
    parts = ["(" + ", ".join(f"{x} {y}" for x, y in ln) + ")" for ln in lines]
    return "MULTILINESTRING(" + ", ".join(parts) + ")"


# ---------------------------------------------------------------- files

def path_of(slug: str) -> Path:
    return ROUTES_DIR / f"{slug}.json"


def read(slug: str) -> dict[str, Any]:
    return json.loads(path_of(slug).read_text())


def write(doc: dict[str, Any]) -> None:
    ROUTES_DIR.mkdir(parents=True, exist_ok=True)
    path_of(doc["slug"]).write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")


def all_slugs() -> list[str]:
    return sorted(p.stem for p in ROUTES_DIR.glob("*.json"))


def story_kind(feature: dict[str, Any]) -> str:
    from pipeline.map_stories.hints import sea_share

    kind = STORY_KINDS.get(str(feature.get("route_kind") or ""), "")
    if kind:
        return kind
    return "sea" if sea_share(feature["line"]) > 0.5 else "caravan"


def cmd_from_story(args: argparse.Namespace) -> int:
    story = json.loads((STORIES_DIR / f"{args.story}.json").read_text())
    entity = story.get("entity") or {}
    if not entity.get("wikidata"):
        raise SystemExit(f"{args.story}: the story has no entity QID; it is not about one route row")
    period = story.get("period") or {}
    start, end = (period.get("start") or {}).get("year"), (period.get("end") or {}).get("year")
    lines = []
    for f in story.get("features", []):
        if f.get("kind") == "route" and isinstance(f.get("line"), list) and len(f["line"]) >= 2:
            lines.append({"id": f["id"], "label": f.get("label") or f["id"], "kind": story_kind(f),
                          "line": [[round(x, 4), round(y, 4)] for x, y in f["line"]]})
    doc = {
        "slug": args.slug or args.story,
        "entity": {"name": entity.get("name"), "wikidata": entity["wikidata"]},
        "period": {"start": start, "end": end},
        "period_source": f"map story {args.story} (fact-checked), its period",
        "provenance": f"story:{args.story}",
        "lines": lines,
        "sources": story.get("sources") or [],
        "notes": f"Every route line of the map story {args.story}.",
    }
    write(doc)
    logger.info("%s: %d lines from story %s", path_of(doc["slug"]), len(lines), args.story)
    return 0


def cmd_build(args: argparse.Namespace) -> int:
    from pipeline.map_stories.layout import route

    for slug in args.slugs:
        doc = read(slug)
        for ln in doc["lines"]:
            wps = ln.get("waypoints") or []
            if len(wps) < 2:
                if not ln.get("line"):
                    raise SystemExit(f"{slug}/{ln.get('id')}: needs two waypoints or a line")
                continue
            ln["line"] = route(*[w["at"] for w in wps], sea=ln.get("kind") == "sea")
        write(doc)
        logger.info("%s: built %d lines", slug, len(doc["lines"]))
    return 0


# ---------------------------------------------------------------- check

def resolve_entity(conn: Any, entity: dict[str, Any]) -> tuple[str | None, str]:
    """(entity_id, problem): the one trade_route row the file is about."""
    if entity.get("entity_id"):
        rows = conn.execute(
            "SELECT entity_id::text, entity_type::text FROM entities WHERE entity_id = %s", (entity["entity_id"],)
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT entity_id::text, entity_type::text FROM entities WHERE wikidata_id = %s AND verification_status <> 'rejected'",
            (entity.get("wikidata"),),
        ).fetchall()
    if len(rows) != 1:
        return None, f"{len(rows)} rows for {entity}"
    if rows[0][1] != "trade_route":
        return None, f"the row is a {rows[0][1]}, not a trade_route"
    return rows[0][0], ""


def check_doc(conn: Any, doc: dict[str, Any]) -> list[str]:
    from pipeline.map_stories.hints import land_runs, sea_share

    problems = []
    _, why = resolve_entity(conn, doc.get("entity") or {})
    if why:
        problems.append(f"entity: {why}")
    period = doc.get("period") or {}
    start, end = period.get("start"), period.get("end")
    if not isinstance(start, int):
        problems.append("period: no start year (a map line needs one; take it from the sources, never guess)")
    elif end is not None and (not isinstance(end, int) or end < start):
        problems.append(f"period: end {end} before start {start}")
    if not doc.get("period_source"):
        problems.append("period_source: say where the years come from")
    if not doc.get("lines"):
        problems.append("no lines")
    if str(doc.get("provenance", "")).startswith("drawn") and not doc.get("sources"):
        problems.append("sources: a drawn route needs its sources")
    for ln in doc.get("lines", []):
        lid = ln.get("id")
        line = ln.get("line") or []
        if ln.get("kind") not in KINDS:
            problems.append(f"line {lid}: kind {ln.get('kind')!r} not one of {KINDS}")
        if len(line) < 2:
            problems.append(f"line {lid}: fewer than two points (run build)")
            continue
        if any(not (-180 <= x <= 180 and -90 <= y <= 90) for x, y in line):
            problems.append(f"line {lid}: a coordinate out of range")
        if ln.get("kind") == "sea":
            calls = [w["at"] for w in ln.get("waypoints") or []]
            for km, x, y in land_runs(line, SEA_LAND_RUN_KM, calls):
                problems.append(f"line {lid}: sea route crosses {km:.0f} km of land near {x:.2f},{y:.2f} (add a cape or strait)")
        elif sea_share(line) > LAND_SEA_SHARE:
            problems.append(f"line {lid}: overland route {sea_share(line):.0%} at sea (wrong kind, or a waypoint off the coast?)")
    return problems


def cmd_check(args: argparse.Namespace) -> int:
    import psycopg

    from pipeline.local_db import dsn

    bad = 0
    with psycopg.connect(dsn()) as conn:
        for slug in args.slugs or all_slugs():
            doc = read(slug)
            problems = check_doc(conn, doc)
            km = sum(length_km(ln["line"]) for ln in doc.get("lines", []) if len(ln.get("line") or []) >= 2)
            if problems:
                bad += 1
                print(f"FAIL {slug}:")
                for p in problems:
                    print(f"  - {p}")
            else:
                print(f"ok   {slug}: {len(doc['lines'])} lines, {km:,.0f} km, {doc['period']['start']}..{doc['period'].get('end')}")
    return 1 if bad else 0


# ---------------------------------------------------------------- load

def cmd_load(args: argparse.Namespace) -> int:
    import psycopg

    from pipeline.local_db import dsn

    slugs = args.slugs or all_slugs()
    stamp = time.strftime("%Y%m%d-%H%M%S")
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    log_rows = []
    with psycopg.connect(dsn()) as conn:
        for slug in slugs:
            doc = read(slug)
            problems = check_doc(conn, doc)
            if problems:
                logger.warning("%s: skipped, check fails (%s)", slug, "; ".join(problems))
                continue
            eid, _ = resolve_entity(conn, doc["entity"])
            parts = [p for ln in doc["lines"] for p in split_antimeridian(ln["line"])]
            point = central_point([ln["line"] for ln in doc["lines"]])
            # Reader-facing: the entity's timeline shows it as the period's title.
            labels = [ln["label"] for ln in doc["lines"]]
            more = f" and {len(labels) - 3} more" if len(labels) > 3 else ""
            description = f"Mapped route: {', '.join(labels[:3])}{more}"[:300]
            if not args.yes:
                logger.info("dry run %s: %d parts, point %s, %s..%s", slug, len(parts), point,
                            doc["period"]["start"], doc["period"].get("end"))
                continue
            old = conn.execute(
                "DELETE FROM geometry_periods WHERE entity_id = %s AND created_by = %s "
                "RETURNING geometry_period_id::text, geom",
                (eid, CREATED_BY),
            ).fetchall()
            # A primary location filled from the old route point (the
            # geometry_periods_set_primary_point trigger fills an empty one)
            # moves to the new point.
            for _, old_geom in old:
                conn.execute(
                    "UPDATE entity_locations SET geom = ST_SetSRID(ST_MakePoint(%s, %s), 4326), updated_at = now() "
                    "WHERE entity_id = %s AND is_primary AND ST_Equals(geom, %s::geometry)",
                    (point[0], point[1], eid, old_geom),
                )
            new = conn.execute(
                """INSERT INTO geometry_periods (entity_id, period_type, start_year, end_year, geom, territory_geom,
                       description, provenance_mode, created_by, created_at, updated_at)
                   VALUES (%s, 'route', %s, %s, ST_SetSRID(ST_MakePoint(%s, %s), 4326),
                           ST_SetSRID(ST_GeomFromText(%s), 4326), %s, 'manual', %s, now(), now())
                   RETURNING geometry_period_id::text""",
                (eid, doc["period"]["start"], doc["period"].get("end"), point[0], point[1],
                 multiline_wkt(parts), description, CREATED_BY),
            ).fetchone()[0]
            log_rows.append([slug, eid, new, ";".join(r[0] for r in old), doc["provenance"]])
            logger.info("%s: route period %s (%d parts; replaced %d)", slug, new, len(parts), len(old))
        conn.commit()
    if log_rows:
        with (LOG_DIR / f"load-{stamp}.csv").open("w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["slug", "entity_id", "geometry_period_id", "replaced", "provenance"])
            w.writerows(log_rows)
        logger.info("log %s; then `php artisan tiles:refresh --force`", LOG_DIR / f"load-{stamp}.csv")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("from-story", help="a route file from a map story about the route")
    s.add_argument("story")
    s.add_argument("--slug")
    b = sub.add_parser("build", help="waypoints -> lines")
    b.add_argument("slugs", nargs="+")
    c = sub.add_parser("check")
    c.add_argument("slugs", nargs="*")
    ld = sub.add_parser("load")
    ld.add_argument("slugs", nargs="*")
    ld.add_argument("--yes", action="store_true")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    return {"from-story": cmd_from_story, "build": cmd_build, "check": cmd_check, "load": cmd_load}[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
