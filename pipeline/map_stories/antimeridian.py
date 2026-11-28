"""Map stories across the 180° meridian, for the preview's contact sheet.

Stored coordinates stay in [-180, 180] (the validator requires it). To draw a
Pacific crossing the short way, a story is unwrapped before it is drawn, as the
web player does (web/src/lib/map-story/antimeridian.ts):

1. the whole story moves its cut to the widest empty band of longitude
   (Manila 121°, Guam 145°, Acapulco -100° → 121, 145, 260);
2. every line, path and ring is made continuous point to point;
3. each unit's position stays continuous from step to step, and each move's
   path starts on the copy of the world its unit stands in.

Leaflet and MapLibre both draw longitudes past ±180 continuously.
"""

from __future__ import annotations

import copy
from typing import Any

from pipeline.map_stories.geo import wrap_lon as _wrap

Point = list[float]


def _is_point(p: Any) -> bool:
    return isinstance(p, (list, tuple)) and len(p) == 2 and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in p)


def cut_meridian(lons: list[float]) -> float | None:
    """The meridian to cut at (longitudes west of it move east by 360°), or None
    when the widest empty band already spans ±180."""
    xs = sorted({_wrap(x) for x in lons})
    if len(xs) < 2:
        return None
    best, cut = xs[0] + 360 - xs[-1], None
    for a, b in zip(xs, xs[1:]):
        if b - a > best:
            best, cut = b - a, b
    return cut


def nearest_copy(p: Point, ref: float) -> Point:
    """`p` moved by ±360° to the copy of the world nearest longitude `ref`."""
    lon = p[0]
    while lon - ref > 180:
        lon -= 360
    while ref - lon > 180:
        lon += 360
    return p if lon == p[0] else [lon, p[1]]


def unwrap_line(line: list[Point], anchor: float | None = None) -> list[Point]:
    """A line continuous point to point, starting on `anchor`'s copy of the world."""
    if not line:
        return line
    out = [line[0] if anchor is None else nearest_copy(line[0], anchor)]
    for p in line[1:]:
        out.append(nearest_copy(p, out[-1][0]))
    return out


def _rings(area: Any) -> list[list[Point]]:
    if isinstance(area, list) and area and _is_point(area[0]):
        return [area]
    return area if isinstance(area, list) else []


def _lons(value: Any, out: list[float]) -> None:
    if _is_point(value):
        out.append(float(value[0]))
    elif isinstance(value, dict):
        for k, v in value.items():
            if k in ("at", "center", "line", "path", "area", "toward") or isinstance(v, (dict, list)):
                _lons(v, out)
    elif isinstance(value, list):
        for v in value:
            _lons(v, out)


def _jumps(line: Any) -> bool:
    return isinstance(line, list) and any(_is_point(a) and _is_point(b) and abs(b[0] - a[0]) > 180 for a, b in zip(line, line[1:]))


def _any_jump(value: Any) -> bool:
    if isinstance(value, dict):
        return any((k in ("line", "path") and _jumps(v)) or (k == "area" and any(_jumps(r) for r in _rings(v))) or _any_jump(v)
                   for k, v in value.items() if isinstance(v, (dict, list)))
    if isinstance(value, list):
        return any(_any_jump(v) for v in value)
    return False


def unwrap_doc(doc: dict) -> dict:
    """A copy of the story with its longitudes unwrapped across the date line;
    the same dict when nothing needs it."""
    lons: list[float] = []
    _lons({k: v for k, v in doc.items() if k in ("features", "terrain", "steps", "alt_sites")}, lons)
    if not lons:
        return doc
    cut = cut_meridian(lons)
    if cut is None and not _any_jump(doc):
        return doc

    def shift(p: Point) -> Point:
        return [p[0] + 360, p[1]] if cut is not None and p[0] < cut - 1e-9 else list(p)

    def line(ln: list[Point]) -> list[Point]:
        return unwrap_line([shift(p) for p in ln if _is_point(p)])

    def geom(obj: dict) -> None:
        if _is_point(obj.get("at")):
            obj["at"] = shift(obj["at"])
        if isinstance(obj.get("line"), list):
            obj["line"] = line(obj["line"])
        if isinstance(obj.get("area"), list):
            obj["area"] = [line(r) for r in _rings(obj["area"])]

    out = copy.deepcopy(doc)
    if isinstance(out.get("camera"), dict) and _is_point(out["camera"].get("center")):
        out["camera"]["center"] = shift(out["camera"]["center"])
    for key in ("features", "terrain", "alt_sites"):
        for f in out.get(key) or []:
            if isinstance(f, dict):
                geom(f)

    last: dict[str, float] = {}

    def moves(ms: Any) -> None:
        for m in ms or []:
            if not isinstance(m, dict) or not isinstance(m.get("path"), list):
                continue
            path = [shift(p) for p in m["path"] if _is_point(p)]
            m["path"] = unwrap_line(path, last.get(m.get("unit") or ""))
            cont = m.get("continues")
            if isinstance(cont, dict) and _is_point(cont.get("toward")):
                cont["toward"] = shift(cont["toward"])

    def positions(ps: Any) -> None:
        for uid, p in (ps or {}).items():
            if isinstance(p, dict) and _is_point(p.get("at")):
                at = shift(p["at"])
                if uid in last:
                    at = nearest_copy(at, last[uid])
                last[uid] = at[0]
                p["at"] = at

    def notes(ns: Any) -> None:
        for n in ns or []:
            if isinstance(n, dict) and _is_point(n.get("at")):
                n["at"] = shift(n["at"])

    for step in out.get("steps") or []:
        if not isinstance(step, dict):
            continue
        if isinstance(step.get("camera"), dict) and _is_point(step["camera"].get("center")):
            step["camera"]["center"] = shift(step["camera"]["center"])
        # Moves start where their units stood before the step's own positions.
        moves(step.get("moves"))
        positions(step.get("positions"))
        notes(step.get("notes"))
        for beat in step.get("beats") or []:
            if isinstance(beat, dict):
                moves(beat.get("moves"))
                positions(beat.get("positions"))
                notes(beat.get("notes"))
        for key in ("features", "terrain_state"):
            states = step.get(key)
            if isinstance(states, dict):
                for st in states.values():
                    if isinstance(st, dict):
                        geom(st)
    return out
