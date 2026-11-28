"""One research call to start a story: what the author used to piece together
from about ten `research`, `--qids`, psql and `places` calls.

    python -m pipeline.map_stories brief "<Wikipedia title>"|Qid [--links "A" Q123 …] [--auto 40] [--max-chars 9000]

It prints, capped at `--max-chars`:

1. the subject's overview (infobox, Wikidata dates and point, section sizes),
2. its lead (up to 1,500 characters),
3. one line per linked subject: Q-id, label, class, dates, P625 point,
   sitelinks, the DB row (type, so a namesake shows) and any map story it
   already has. `--links` are the ones the orchestrator named; `--auto N` adds
   the first N links of the article that the DB knows as events, polities,
   places, people or movements (most linked first).

Q-ids on these lines are confirmed (Wikidata label and class, and the DB
row): link them without a separate `--qids` call. Read sections afterwards
with `research <ref> --section …` as before.
"""

from __future__ import annotations

import re

from pipeline.map_stories import research
from pipeline.map_stories.net import wd_entities, wd_labels
from pipeline.map_stories.queue import psql

LEAD_CHARS = 1500
AUTO_TYPES = (
    "event_battle", "event_war", "event_treaty", "event_rebellion", "event_natural_disaster", "political_entity",
    "dynasty", "city", "person", "migration", "trade_route", "epidemic_disease", "archaeological_culture",
    "religious_movement", "infrastructure_monument", "military_unit",
)
_LINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")


def _db(qids: list[str]) -> dict[str, tuple[str, str, str]]:
    ids = ",".join(f"'{q}'" for q in qids if re.fullmatch(r"Q\d+", q))
    if not ids:
        return {}
    rows = psql(
        "select e.wikidata_id, e.entity_type, e.name, coalesce((select m.slug from map_stories m where m.entity_id = e.entity_id limit 1), '')"
        f" from entities e where e.wikidata_id in ({ids})"
    )
    return {r[0]: (r[1], r[2], r[3]) for r in rows}


def _line(qid: str, wd: dict, classes: dict[str, str], db: dict[str, tuple[str, str, str]]) -> str:
    dates = " ".join(f"{k}={v}" for k, v in (wd.get("dates") or {}).items())
    point = ",".join(str(c) for c in wd["coord"]) if wd.get("coord") else "-"
    cls = ", ".join(classes.get(c, c) for c in (wd.get("p31") or [])[:2]) or "?"
    row = db.get(qid)
    dbs = f"DB {row[0]}" + (f" '{row[1]}'" if row[1] != wd.get("label") else "") if row else "not in DB"
    story = f" · story {row[2]}" if row and row[2] else ""
    return f"{qid} {wd.get('label') or '?'} · {cls} · {dates or 'undated'} · P625 {point} · {wd.get('sitelinks', 0)} sl · {dbs}{story}"


def auto_links(article: research.Article, limit: int) -> list[str]:
    """The article's own links that the DB knows, most often linked first (ties: first seen)."""
    counts: dict[str, int] = {}
    for m in _LINK.finditer(article.wikitext):
        title = m.group(1).strip()
        if ":" in title or not title:
            continue
        title = title[0].upper() + title[1:]
        counts[title] = counts.get(title, 0) + 1
    titles = sorted(counts, key=lambda t: -counts[t])[:400]
    qids = research.title_qids(titles)
    ordered = list(dict.fromkeys(qids[t] for t in titles if t in qids and qids[t] != article.qid))
    db = _db(ordered)
    return [q for q in ordered if q in db and db[q][0] in AUTO_TYPES][:limit]


def run(ref: str, links: list[str], auto: int, max_chars: int) -> str:
    art = research.fetch(ref)
    out = [f"BRIEF {art.title} [{art.qid or '?'}]  (Q-ids below are checked against Wikidata and the DB)"]
    out += research.overview(art)
    lead = research.section_text(art, [research.LEAD], LEAD_CHARS)
    out += ["", "LEAD"] + lead
    named = [x for x in links if re.fullmatch(r"Q\d+", x)]
    titles = [x for x in links if not re.fullmatch(r"Q\d+", x)]
    resolved = research.title_qids(titles) if titles else {}
    unknown = [t for t in titles if t not in resolved]
    named += [resolved[t] for t in titles if t in resolved]
    extra = [q for q in auto_links(art, auto) if q not in named] if auto else []
    qids = list(dict.fromkeys(named + extra))
    if qids:
        wd = wd_entities(qids)
        classes = wd_labels({c for q in qids for c in (wd.get(q, {}).get("p31") or [])[:2]})
        db = _db(qids)
        out += ["", f"LINKS ({len(named)} named, {len(extra)} from the article)"]
        out += [_line(q, wd.get(q, {}), classes, db) for q in qids]
    if unknown:
        out.append("no article for: " + "; ".join(unknown))
    text = "\n".join(out)
    if len(text) > max_chars:
        text = text[:max_chars].rsplit("\n", 1)[0] + f"\n… cut at {max_chars} characters (--max-chars)"
    return text
