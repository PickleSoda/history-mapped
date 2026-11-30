"""Content hints for a map-story reviewer: the mechanical part of what
reviewers kept fixing in the 2026-11 waves.

    python -m pipeline.map_stories hints <story.json> … [--no-sources]
    python -m pipeline.map_stories hints --all

Each hint is a lead to check, not an error: the reviewer decides.

- `anachronism`: a step outlines a polity (`show`) outside the years the DB
  gives it (the Holy Roman Empire in 1848). People are not checked: the DB's
  birth years are often a floruit or a century (Kerbogha "born 1100").
- `side-type`: a side's polity is a military unit, a person or a place
  (the Army of Condé standing for Prussia at Valmy).
- `order`: a step starts before the step it follows (compared at the
  precision both dates have: a year-only step never precedes its own year).
- `unsourced`: a number of 100 or more, a day-and-month or a clock time in
  the prose that the story's own Wikipedia sources never write (Kut "8,000"
  for 13,000; de Maizière's "4 April"; "About 11:00" at Actium). Only the
  cached text of the `sources` articles is searched, so a fact taken from a
  linked article shows up too: check it there.
- `anachronism-link`: a step or feature links a political entity whose DB
  years begin more than 10 years after the step (or the story) ends: a modern state named for a
  historical polity (Senegal, 1960, for Earhart's 1937 stop).
- `meta`: reader text that talks about the sources or the tools ("the
  article says", Wikipedia, the date line, the preview). State the fact,
  name the historian, or move it to the uncertainty block.
- `placement`: a city, port, battle site or monument point more than 15 km
  (towns, ports, markets) or 25 km (sites, outbreaks) from its linked
  entity's DB point: often a region's centroid used for its city.
- `land`: a voyage or trade route, or a fleet's move, that crosses land
  between two stretches of sea (25 km for voyages and fleets, 50 km for trade
  routes); also any other route or move (a migration, campaign, expedition)
  that runs at least 70% at sea, flagged `mostly-sea` (25 km). Flights are
  skipped. Needs Natural Earth's 1:10m land polygons at
  output/map-stories/geo/ne_10m_land.geojson (public domain; from
  github.com/nvkelso/natural-earth-vector, geojson/ne_10m_land.geojson);
  skipped without them. Canals and narrow straits the polygons close (Suez
  after 1869, the Bosporus) show up here too: check before moving a route.
"""

from __future__ import annotations

import functools
import json
import math
import re
from pathlib import Path
from urllib.parse import unquote

from pipeline.map_stories.queue import psql
from pipeline.map_stories.validate import META, _reader_text, date_key, step_dates

REPO = Path(__file__).resolve().parents[2]
STORIES = REPO / "api" / "resources" / "map-stories"
MONTHS = "January February March April May June July August September October November December".split()
_MONTH = "|".join(MONTHS)
_DAY_MONTH = re.compile(rf"\b(\d{{1,2}})(?:st|nd|rd|th)? ({_MONTH})\b|\b({_MONTH}) (\d{{1,2}})\b")
_NUMBER = re.compile(r"(?<![\w.,])(\d{1,3}(?:[,\u00a0\u202f ]\d{3})+(?!\d)|\d{3,})(?![\w,]*\d)")
_CLOCK = re.compile(r"\b(?:[01]?\d|2[0-3])[:.][0-5]\d\b(?!\s*(?:km|m\b|%))|\b\d{1,2}\s*(?:a\.m\.|p\.m\.|o'clock)", re.I)
NOT_A_POLITY = {"military_unit", "person", "city", "infrastructure_monument", "event_battle", "event_war"}
DESCRIPTIONS = REPO / "api" / "resources" / "entity-descriptions"
LAND = REPO / "output" / "map-stories" / "geo" / "ne_10m_land.geojson"
#: Reader text must not talk about where it came from or how the map is made.
#: DB entity types whose primary location is a real point (not a country's centroid).
POINT_TYPES = {"city", "event_battle", "infrastructure_monument", "extraction_infra"}
TOWN_KINDS = {"city", "town", "village", "port", "market", "mine"}
NAVAL_UNITS = {"fleet", "ship", "warship", "merchant_ship"}
LAND_RUN_KM = {"voyage": 25.0, "naval": 25.0, "trade": 50.0, "mostly-sea": 25.0}
#: Other routes and moves (migrations, campaigns, expeditions) are checked only when at least this
#: share of them lies at sea: a land run in such a line is nearly always a sea leg across a cape.
SEA_SHARE = 0.7
SAMPLE_KM = 2.0
LINK_MARGIN_YEARS = 10
PORT_CALL_KM = 10.0


def _prose(doc: dict) -> list[tuple[str, str]]:
    out = [(f, doc[f]) for f in ("intro", "outcome") if isinstance(doc.get(f), str)]
    for s in doc.get("steps", []):
        out.append((f"step '{s.get('id')}'", " ".join(str(s.get(k) or "") for k in ("title", "time", "narrative"))))
    return out


def _source_text(doc: dict) -> str | None:
    """Every cached `sources` Wikipedia article, flattened (None: none usable)."""
    from pipeline.map_stories import research

    texts = []
    for src in doc.get("sources", []):
        m = re.match(r"https?://(\w+)\.wikipedia\.org/wiki/(.+)", str(src.get("url") or ""))
        if not m:
            continue
        try:
            art = research.fetch(unquote(m.group(2)).replace("_", " "), m.group(1))
        except SystemExit:
            continue
        texts.append("\n".join(line for sec in art.sections for line in sec.lines))
        texts.append(art.wikitext)
    return "\n".join(texts) if texts else None


def _norm_num(s: str) -> str:
    return re.sub(r"[,\s  ]", "", s)


def _clock_key(clock: str) -> tuple[int, int]:
    """'07:48', '7:48 a.m.' and '7.48' → (7, 48); '3 p.m.' → (3, 0): the 12-hour reading."""
    nums = [int(x) for x in re.findall(r"\d+", clock)][:2] + [0]
    return (nums[0] % 12, nums[1])


def unsourced(doc: dict, text: str) -> list[str]:
    flat = re.sub(r"(?<=\d)[,\s  ](?=\d{3}\b)", "", text)
    numbers = set(re.findall(r"\d+", flat))
    low = text.casefold()
    source_clocks = {_clock_key(c) for c in _CLOCK.findall(text)}
    out = []
    for where, prose in _prose(doc):
        miss: list[str] = []
        for m in _NUMBER.finditer(prose):
            if _norm_num(m.group(1)) not in numbers:
                miss.append(m.group(1))
        for m in _CLOCK.finditer(prose):
            if _clock_key(m.group(0)) not in source_clocks:
                miss.append(m.group(0))
        for m in _DAY_MONTH.finditer(prose):
            day, month = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(3))
            forms = (f"{day} {month}", f"{month} {day}", f"{day}{{{{nbsp}}}}{month}", f"{month}{{{{nbsp}}}}{day}")
            if not any(f.casefold() in low for f in forms):
                miss.append(f"{day} {month}")
        if miss:
            out.append(f"unsourced  {where}: {', '.join(dict.fromkeys(miss))}")
    return out


def _db_rows(qids: set[str]) -> dict[str, tuple[str, int | None, int | None]]:
    if not qids:
        return {}
    ids = ",".join(f"'{q}'" for q in sorted(qids) if re.fullmatch(r"Q\d+", q))
    rows = psql(
        "select e.wikidata_id, e.entity_type,"
        " (select coalesce(min(t.start_year) filter (where t.is_primary), min(t.start_year)) from entity_temporal_ranges t where t.entity_id = e.entity_id),"
        " (select coalesce(max(t.end_year) filter (where t.is_primary), max(t.end_year)) from entity_temporal_ranges t where t.entity_id = e.entity_id)"
        f" from entities e where e.wikidata_id in ({ids})"
    )
    num = lambda v: int(v) if v not in ("", None) else None  # noqa: E731
    return {r[0]: (r[1], num(r[2]), num(r[3])) for r in rows}


def structural(doc: dict) -> list[str]:
    out = []
    dates = step_dates(doc)
    qids = {e["wikidata"] for s in doc.get("steps", []) for e in s.get("entities", []) if e.get("wikidata")}
    qids |= {(sd.get("polity") or {}).get("wikidata") for sd in doc.get("sides", []) if (sd.get("polity") or {}).get("wikidata")}
    qids |= {(f.get("entity") or {}).get("wikidata") for f in doc.get("features", []) if (f.get("entity") or {}).get("wikidata")}
    db = _db_rows(qids)
    for sd in doc.get("sides", []):
        q = (sd.get("polity") or {}).get("wikidata")
        if q in db and db[q][0] in NOT_A_POLITY:
            out.append(f"side-type  side '{sd.get('id')}': polity {q} is a {db[q][0]} in the DB")
    prev = None
    for s, d in zip(doc.get("steps", []), dates):
        where = f"step '{s.get('id')}'"
        start = date_key(d) if d else None
        last = (d.get("end") if isinstance(d, dict) and isinstance(d.get("end"), dict) else d) if d else None
        end = date_key(last, latest=True) if last else None
        if start and prev:
            # Compare only as precisely as both dates go (a year-only date is not "January").
            depth = 1 + (isinstance(d.get("month"), int) and isinstance(prev[2].get("month"), int)) \
                + (isinstance(d.get("day"), int) and isinstance(prev[2].get("day"), int))
            if start[:depth] < prev[0][:depth]:
                out.append(f"order  {where} starts {'-'.join(str(x) for x in start[:depth])}, before the step it follows ({prev[1]})")
        if start:
            prev = (start, s.get("id"), d)
        if not (start and end):
            continue
        for e in s.get("entities", []):
            q = e.get("wikidata")
            if q not in db:
                continue
            etype, born, died = db[q]
            if e.get("show") and etype != "person" and ((died is not None and died < start[0]) or (born is not None and born > end[0])):
                out.append(f"anachronism  {where}: shows {e.get('name')} ({q}, {born}–{died}) in {start[0]}–{end[0]}")
            elif not e.get("show") and etype == "political_entity" and born is not None and born > end[0] + LINK_MARGIN_YEARS:
                out.append(f"anachronism-link  {where}: links {e.get('name')} ({q}, from {born}) in {start[0]}–{end[0]}")
    story_end = max((date_key(d.get("end") if isinstance(d.get("end"), dict) else d, latest=True)[0] for d in dates if d), default=None)
    for f in doc.get("features", []):
        q = (f.get("entity") or {}).get("wikidata")
        if story_end is not None and q in db and db[q][0] == "political_entity" and db[q][1] is not None and db[q][1] > story_end + LINK_MARGIN_YEARS:
            out.append(f"anachronism-link  feature '{f.get('id')}': links {f['entity'].get('name')} ({q}, from {db[q][1]}); the story ends {story_end}")
    return out


def meta(doc: dict, description: str | None = None) -> list[str]:
    """Reader text that mentions the article, Wikipedia, the date line or the tools."""
    texts: list[tuple[str, str]] = []
    for k, v in doc.items():
        if k == "steps":
            for s in v or []:
                _reader_text(s, f"step '{s.get('id')}'", texts)
        elif k not in ("sources", "schema", "slug", "kind"):
            _reader_text(v, k, texts)
    if description:
        texts.append(("description", re.sub(r"\A---.*?---", "", description, flags=re.S)))
    out = []
    for where, text in texts:
        for m in META.finditer(text):
            out.append(f"meta  {where}: …{text[max(0, m.start() - 40):m.end() + 30].strip()}…")
    return out


def _db_points(qids: set[str]) -> dict[str, tuple[str, float, float]]:
    """Q-id → (entity type, lon, lat) of its primary point location, for POINT_TYPES only."""
    ids = ",".join(f"'{q}'" for q in sorted(qids) if re.fullmatch(r"Q\d+", q))
    if not ids:
        return {}
    types = ",".join(f"'{t}'" for t in sorted(POINT_TYPES))
    rows = psql(
        "select e.wikidata_id, e.entity_type, ST_X(l.geom), ST_Y(l.geom) from entities e"
        " join entity_locations l on l.entity_id = e.entity_id and l.is_primary"
        f" where e.wikidata_id in ({ids}) and e.entity_type in ({types}) and GeometryType(l.geom) = 'POINT'"
    )
    return {r[0]: (r[1], float(r[2]), float(r[3])) for r in rows}


def placement(doc: dict) -> list[str]:
    """Linked point features placed far from their entity's DB point."""
    from pipeline.map_stories.geo import distance

    feats = [f for f in doc.get("features", []) if isinstance(f.get("at"), list) and (f.get("entity") or {}).get("wikidata")]
    db = _db_points({f["entity"]["wikidata"] for f in feats})
    out = []
    for f in feats:
        q = f["entity"]["wikidata"]
        if q not in db:
            continue
        km = distance(f["at"], db[q][1:]) / 1000
        limit = 15 if f.get("kind") in TOWN_KINDS else 25
        if km > limit:
            out.append(f"placement  feature '{f.get('id')}' ({f.get('kind')}): {km:.0f} km from {f['entity'].get('name')} ({q}) at {db[q][1]:.3f},{db[q][2]:.3f}")
    return out


@functools.cache
def _land():  # noqa: ANN202 - a prepared shapely geometry, or None without the polygons
    if not LAND.exists():
        return None
    import shapely

    geom = shapely.union_all([shapely.geometry.shape(f["geometry"]) for f in json.loads(LAND.read_text())["features"]])
    shapely.prepare(geom)
    return geom


def _samples(line: list) -> tuple[list[float], list[float]]:
    """The line's points every SAMPLE_KM, the short way across the date line."""
    from pipeline.map_stories.geo import distance, wrap_lon

    pts = [p for p in line if isinstance(p, list) and len(p) == 2]
    if len(pts) < 2:
        return [], []
    xs, ys = [pts[0][0]], [pts[0][1]]
    for a, b in zip(pts, pts[1:]):
        bx = a[0] + ((b[0] - a[0] + 180) % 360 - 180)
        n = max(1, math.ceil(distance(a, b) / 1000 / SAMPLE_KM))
        for i in range(1, n + 1):
            xs.append(wrap_lon(a[0] + (bx - a[0]) * i / n))
            ys.append(a[1] + (b[1] - a[1]) * i / n)
    return xs, ys


def sea_share(line: list) -> float:
    """The share of the line that lies at sea (0 without the land polygons)."""
    import shapely

    land = _land()
    xs, ys = _samples(line)
    if land is None or not xs:
        return 0.0
    return 1 - float(shapely.intersects_xy(land, xs, ys).mean())


def land_runs(line: list, min_km: float, calls: list | None = None) -> list[tuple[float, float, float]]:
    """Stretches of `line` over land between two stretches of sea, at least `min_km`
    long, as (km, lon, lat of the middle). A run that touches either end (a port
    or an inland start), or passes within PORT_CALL_KM of a point in `calls` (the
    story's ports and towns: a coarse coastline round a harbour), is not counted."""
    import shapely

    from pipeline.map_stories.geo import distance

    land = _land()
    xs, ys = _samples(line)
    if land is None or len(xs) < 2:
        return []
    on = shapely.intersects_xy(land, xs, ys)
    runs, i = [], 0
    while i < len(on):
        if not on[i]:
            i += 1
            continue
        j = i
        while j + 1 < len(on) and on[j + 1]:
            j += 1
        km = sum(distance((xs[k], ys[k]), (xs[k + 1], ys[k + 1])) for k in range(i, j)) / 1000 + SAMPLE_KM
        near_call = any(distance((xs[k], ys[k]), c) <= PORT_CALL_KM * 1000 for k in range(i, j + 1) for c in calls or [])
        if i > 0 and j < len(on) - 1 and km >= min_km and not near_call:
            mid = (i + j) // 2
            runs.append((km, xs[mid], ys[mid]))
        i = j + 1
    return runs


def land(doc: dict) -> list[str]:
    """Voyage and trade routes, fleets' moves, and other routes and moves that run mostly at sea,
    that cut across land."""
    if _land() is None:
        return []
    lines: list[tuple[str, str, list]] = []
    aerial = re.search(r"\bflights?\b", json.dumps([doc.get("title"), doc.get("legend")], ensure_ascii=False), re.I)
    for f in doc.get("features", []):
        flight = aerial or re.search(r"\bfl(?:ight|ew|ying)\b|\bair\b", str(f.get("label") or ""), re.I)
        if f.get("kind") == "route" and f.get("route_kind") in ("voyage", "trade") and isinstance(f.get("line"), list) and not flight:
            lines.append((f"feature '{f.get('id')}'", f["route_kind"], f["line"]))
        elif f.get("kind") == "route" and isinstance(f.get("line"), list) and not flight:
            # Migrations, campaigns, pilgrimages: checked only when they run mostly at sea.
            lines.append((f"feature '{f.get('id')}'", "mostly-sea", f["line"]))
    units = {u.get("id"): u for u in doc.get("units", []) if isinstance(u, dict)}
    for s in doc.get("steps", []):
        for holder in [s, *(s.get("beats") or [])]:
            for m in holder.get("moves") or []:
                u = units.get(m.get("unit")) if isinstance(m, dict) else None
                if u is None or not isinstance(m.get("path"), list):
                    continue
                if u.get("kind") in NAVAL_UNITS:
                    lines.append((f"step '{s.get('id')}' move of '{m['unit']}'", "naval", m["path"]))
                elif not (aerial or re.search(r"\bplane\b|\baircraft\b|\bairship\b|\bfl(?:ight|ew|ying)\b|\bair\b", str(u.get("label") or ""), re.I)):
                    lines.append((f"step '{s.get('id')}' move of '{m['unit']}'", "mostly-sea", m["path"]))
    calls = [f["at"] for f in doc.get("features", []) if f.get("kind") in TOWN_KINDS and isinstance(f.get("at"), list)]
    out = []
    for where, kind, line in lines:
        if kind == "mostly-sea" and sea_share(line) < SEA_SHARE:
            continue
        for km, lon, lat in land_runs(line, LAND_RUN_KM[kind], calls)[:3]:
            out.append(f"land  {where} ({kind}): {km:.0f} km over land around {lat:.2f},{lon:.2f}")
    return out


def hints(path: Path, sources: bool = True) -> list[str]:
    doc = json.loads(path.read_text())
    md = DESCRIPTIONS / f"{doc.get('slug') or path.stem}.md"
    out = structural(doc) + meta(doc, md.read_text() if md.exists() else None) + placement(doc) + land(doc)
    if sources:
        text = _source_text(doc)
        out += unsourced(doc, text) if text else ["unsourced  (no cached Wikipedia source to compare with)"]
    return out
