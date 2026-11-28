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
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import unquote

from pipeline.map_stories.queue import psql
from pipeline.map_stories.validate import date_key, step_dates

REPO = Path(__file__).resolve().parents[2]
STORIES = REPO / "api" / "resources" / "map-stories"
MONTHS = "January February March April May June July August September October November December".split()
_MONTH = "|".join(MONTHS)
_DAY_MONTH = re.compile(rf"\b(\d{{1,2}})(?:st|nd|rd|th)? ({_MONTH})\b|\b({_MONTH}) (\d{{1,2}})\b")
_NUMBER = re.compile(r"(?<![\w.,])(\d{1,3}(?:[,\u00a0\u202f ]\d{3})+(?!\d)|\d{3,})(?![\w,]*\d)")
_CLOCK = re.compile(r"\b(?:[01]?\d|2[0-3])[:.][0-5]\d\b(?!\s*(?:km|m\b|%))|\b\d{1,2}\s*(?:a\.m\.|p\.m\.|o'clock)", re.I)
NOT_A_POLITY = {"military_unit", "person", "city", "infrastructure_monument", "event_battle", "event_war"}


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
    return out


def hints(path: Path, sources: bool = True) -> list[str]:
    doc = json.loads(path.read_text())
    out = structural(doc)
    if sources:
        text = _source_text(doc)
        out += unsourced(doc, text) if text else ["unsourced  (no cached Wikipedia source to compare with)"]
    return out
