"""Helpers every wide story (war, voyage, trade, migration, spread) needs.

Until 2026-11 each builder re-defined these (`_line`, `_sea`, `_hull`, `city`,
`site`, `region`, `march`) after copying them from `second_punic_war.py`; new
builders import them:

    from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

`cheatsheet --wide` prints a worked skeleton that uses them.
"""

from __future__ import annotations

from pipeline.map_stories.geo import hull_region
from pipeline.map_stories.layout import Story, ent, route


def chain(*segments: list) -> list:
    """Join waypoint segments (each starting where the last ended) into one land route line."""
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts)


def sea_chain(*segments: list) -> list:
    """The same for a sea passage (`route(..., sea=True)`: kept off the land)."""
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts, sea=True)


def hull(*pts, km: float = 35) -> list:
    """A reconstructed area around named places, `km` of margin. Across a curved
    coast build several small hulls and join them with `geo.merge_rings`."""
    return hull_region(list(pts), km, max_points=32)


def conj(st: Story) -> None:
    """Mark the move arrow just drawn (the last `put(..., move=...)`) as reconstructed."""
    st.s["moves"][-1]["conjectural"] = True


def city(fid: str, at, label: str, side: str | None = None, name: str | None = None, qid: str | None = None,  # noqa: ANN001
         kind: str = "city", **extra) -> dict:
    """A city, port or market point (kind 'city' | 'port' | 'market' | 'mine'), linked when named."""
    f = {"id": fid, "kind": kind, "label": label, "at": list(at), "active": False, **extra}
    if side:
        f["side"] = side
    if name:
        f["entity"] = ent(name, qid)
    return f


def site(fid: str, at, label: str, name: str, qid: str | None, kind: str = "site", **extra) -> dict:  # noqa: ANN001
    """A battle site, landfall or outbreak (kind 'site' | 'outbreak'), always linked."""
    return {"id": fid, "kind": kind, "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}


def region(fid: str, region_kind: str, label: str, area: list, side: str | None = None, **extra) -> dict:
    """A shaded area: region_kind 'extent' | 'front' | 'influence' | 'spread' | 'affected'; conjectural by default."""
    f = {"id": fid, "kind": "region", "region_kind": region_kind, "label": label, "area": area,
         "active": False, "conjectural": True, **extra}
    if side:
        f["side"] = side
    return f


def march(fid: str, label: str, line: list, side: str | None = None, route_kind: str = "campaign", **extra) -> dict:
    """A route that grows step by step: route_kind 'campaign' | 'voyage' | 'trade' | 'migration' | 'pilgrimage' | 'road'."""
    f = {"id": fid, "kind": "route", "route_kind": route_kind, "label": label, "line": line,
         "active": False, "conjectural": True, **extra}
    if side:
        f["side"] = side
    return f
