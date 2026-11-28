"""Key a map story's steps to a chronicle's entries, without an agent.

    python -m pipeline.map_stories layer <story.json> --chronicle <slug> [--floor 0.3]
    python -m pipeline.map_stories layer --all            # every story that is a layer now

A story played as a chronicle's map layer shows, for each chronicle entry, the
story step keyed to it (`step.entry` = the entry's `sequence_order`). This
aligns the two chronological sequences one-to-one and in order (a step never
jumps back past an earlier step's entry), scoring each pair by year overlap
and by what they share: specific Q-ids (not the ones every step links, like
the protagonist) and wording (TF-IDF cosine over the entries). A pair needs a
shared topic; matching years alone pair a smallpox step with a tobacco ban of
the same year in a dense survey chronicle. It prints the
CHRONICLE_ENTRIES block for the builder and the coverage, and calls the layer
THIN when fewer than `--floor` of the steps find an entry: such a story is
better left unattached (the chronicle then plays without a layer).
"""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from pipeline.map_stories.queue import psql
from pipeline.map_stories.validate import date_key, step_dates

REPO = Path(__file__).resolve().parents[2]
STORIES = REPO / "api" / "resources" / "map-stories"
FLOOR = 0.3
MIN_SCORE = 1.0
MIN_COSINE = 0.12
NEAR_BEST = 0.8
_STOP = set("""about after again against along also among another around because been before being between both
could during each every first from further great have having into itself later little made many might more most
much must never other over same several shall should since some such than that their them then there these they
this those through under until upon very were what when where which while whom with within without would years
year army fleet king city cities people forces force first second third took sent left came went made""".split())


@dataclass
class Entry:
    seq: int
    start: int | None
    end: int | None
    text: str
    qids: set[str] = field(default_factory=set)
    vec: dict[str, float] = field(default_factory=dict)


@dataclass
class Step:
    id: str
    title: str
    start: int | None
    end: int | None
    qids: set[str]
    entry: int | None
    text: str = ""
    vec: dict[str, float] = field(default_factory=dict)


def _tokens(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-zà-ÿ]{4,}", text.casefold()) if w not in _STOP]


def _vectorise(steps: list[Step], entries: list[Entry]) -> None:
    """TF-IDF vectors, IDF over the entries (the larger, more varied corpus)."""
    docs = [set(_tokens(e.text)) for e in entries]
    df = Counter(w for d in docs for w in d)
    n = len(docs)
    idf = {w: math.log((n + 1) / (c + 1)) + 1 for w, c in df.items()}
    default = math.log(n + 1) + 1

    def vec(text: str) -> dict[str, float]:
        tf = Counter(_tokens(text))
        v = {w: c * idf.get(w, default) for w, c in tf.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        return {w: x / norm for w, x in v.items()}

    for e in entries:
        e.vec = vec(e.text)
    for s in steps:
        s.vec = vec(s.text)


def _cosine(a: dict[str, float], b: dict[str, float]) -> float:
    if len(a) > len(b):
        a, b = b, a
    return sum(x * b.get(w, 0.0) for w, x in a.items())


def chronicle_entries(slug: str) -> list[Entry]:
    rows = psql(
        "select ce.sequence_order, ce.start_year, ce.end_year, regexp_replace(coalesce(ce.narrative_text, ''), '\\s+', ' ', 'g'),"
        " coalesce(string_agg(e.wikidata_id, ',') filter (where e.wikidata_id is not null), '')"
        " from chronicle_entries ce join chronicles c on c.chronicle_id = ce.chronicle_id"
        " left join chronicle_entry_entities cee on cee.entry_id = ce.entry_id"
        " left join entities e on e.entity_id = cee.entity_id"
        f" where c.slug = '{slug.replace(chr(39), '')}' group by 1, 2, 3, 4 order by 1"
    )
    if not rows:
        raise SystemExit(f"no chronicle '{slug}' in the DB (or it has no entries)")
    num = lambda v: int(v) if v not in ("", None) else None  # noqa: E731
    return [Entry(int(r[0]), num(r[1]), num(r[2]), r[3], {q for q in r[4].split(",") if q}) for r in rows]


def story_steps(doc: dict) -> list[Step]:
    out = []
    for step, date in zip(doc.get("steps", []), step_dates(doc)):
        start = end = None
        if date:
            start = (date_key(date) or (None,))[0]
            last = date.get("end") if isinstance(date.get("end"), dict) else date
            end = (date_key(last, latest=True) or (start,))[0]
        qids = {e["wikidata"] for e in step.get("entities", []) if e.get("wikidata")}
        names = " ".join(str(e.get("name") or "") for e in step.get("entities", []))
        text = " ".join([step.get("title", ""), str(step.get("narrative") or ""), names])
        out.append(Step(step["id"], step.get("title", ""), start, end, qids, step.get("entry"), text))
    # Q-ids most steps link (the protagonist, the main polities) say nothing about which entry fits.
    common = {q for q, c in Counter(q for s in out for q in s.qids).items() if c > max(2, len(out) // 2)}
    for s in out:
        s.qids -= common
    return out


def score(s: Step, e: Entry) -> float:
    """A shared topic (specific Q-ids, wording) scaled by how close the years are; 0 without one."""
    shared = len(s.qids & e.qids)
    cos = _cosine(s.vec, e.vec)
    if shared == 0 and cos < MIN_COSINE:
        return 0.0
    years = 0.5
    if None not in (s.start, s.end, e.start):
        e_end = e.end if e.end is not None else e.start
        gap = max(e.start - s.end, s.start - e_end, 0)  # type: ignore[operator]
        years = 1.0 if gap == 0 else (0.7 if gap <= 2 else (0.3 if gap <= 10 else 0.0))
    topic = 1.2 * min(shared, 3) + 5.0 * cos  # one specific shared Q-id in the same years is enough
    return years * topic


def align(steps: list[Step], entries: list[Entry]) -> dict[str, int]:
    """Best one-to-one, order-preserving matching (Needleman-Wunsch without gap
    costs) over the pairs where the step is the entry's best fit, or nearly:
    maximising the sum alone lets a step take a neighbour's entry."""
    n, m = len(steps), len(entries)
    grid = [[score(st, en) for en in entries] for st in steps]
    col_best = [max((grid[i][j] for i in range(n)), default=0.0) for j in range(m)]
    for i in range(n):
        for j in range(m):
            if grid[i][j] < NEAR_BEST * col_best[j]:
                grid[i][j] = 0.0
    best = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            s = grid[i][j]
            take = s + best[i + 1][j + 1] if s >= MIN_SCORE else -1.0
            best[i][j] = max(take, best[i + 1][j], best[i][j + 1])
    out: dict[str, int] = {}
    i = j = 0
    while i < n and j < m:
        s = grid[i][j]
        if s >= MIN_SCORE and best[i][j] == s + best[i + 1][j + 1]:
            out[steps[i].id] = entries[j].seq
            i, j = i + 1, j + 1
        elif best[i][j] == best[i + 1][j]:
            i += 1
        else:
            j += 1
    return out


def report(path: Path, chronicle: str, floor: float = FLOOR) -> tuple[list[str], dict]:
    doc = json.loads(path.read_text())
    steps, entries = story_steps(doc), chronicle_entries(chronicle)
    _vectorise(steps, entries)
    keyed = align(steps, entries)
    by_seq = {e.seq: e for e in entries}
    current = {s.id: s.entry for s in steps if s.entry is not None}
    cover = len(keyed) / max(len(steps), 1)
    verdict = "OK" if cover >= floor else "THIN"
    lines = [f"LAYER {doc.get('slug')} → {chronicle}: {len(keyed)}/{len(steps)} steps keyed ({cover:.0%}), "
             f"{len(entries)} entries; {verdict} (floor {floor:.0%})"
             + (f"; now keyed {len(current)}, same as proposed" if current == keyed else
                (f"; now keyed {len(current)}, differs" if current else ""))]
    for s in steps:
        e = by_seq.get(keyed.get(s.id, -1))
        span = f"{s.start}" if s.start == s.end else f"{s.start}..{s.end}"
        lines.append(f"  {s.id:<24} {span:<12} → " + (f"#{e.seq} {e.start} ({score(s, e):.1f}): {e.text[:64]}" if e else "—")
                     + (f"   [now #{s.entry}]" if s.entry is not None and s.entry != keyed.get(s.id) else ""))
    lines.append("CHRONICLE_ENTRIES = {" + ", ".join(f'"{k}": {v}' for k, v in keyed.items()) + "}")
    return lines, {"slug": doc.get("slug"), "chronicle": chronicle, "keyed": keyed, "coverage": round(cover, 3), "verdict": verdict, "current": current}


def layered_stories() -> list[tuple[Path, str]]:
    out = []
    for p in sorted(STORIES.glob("*.json")):
        doc = json.loads(p.read_text())
        slug = (doc.get("chronicle") or {}).get("slug")
        if slug:
            out.append((p, slug))
    return out
