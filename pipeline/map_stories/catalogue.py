"""The story catalogue: candidate subjects for map stories, with the facts an
orchestrator needs to pick and price a wave.

    python -m pipeline.map_stories catalogue enumerate          # DB entity types + Wikidata occupations → output/…/enumerated.tsv
    python -m pipeline.map_stories catalogue resolve <titles.tsv>   # scout lists (title, kind, theme, scope) → Q-ids
    python -m pipeline.map_stories catalogue merge <tsv> …      # enrich, dedupe, tier → pipeline/map_stories/catalogue.tsv
    python -m pipeline.map_stories catalogue summary            # counts by theme and kind, cost by kind
    python -m pipeline.map_stories catalogue emit --theme piracy --limit 20   # JSON items for a workflow's args

Q-ids come from tools (the DB, a SPARQL listing, Wikipedia's own title →
item link), never from memory. A row is `blocked:<why>` when the atlas cannot
play it yet (before the timeline's first year).
"""

from __future__ import annotations

import csv
import json
import math
import re
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, fields
from pathlib import Path

from pipeline.map_stories.net import get_json, wd_entities
from pipeline.map_stories.queue import QUEUE, psql, slugify

REPO = Path(__file__).resolve().parents[2]
CATALOGUE = Path(__file__).resolve().parent / "catalogue.tsv"
WORK = REPO / "output" / "map-stories" / "catalogue"
STORIES = REPO / "api" / "resources" / "map-stories"
TIMELINE_MIN = -3_000_000  # web/src/lib/timeline/year.ts YEAR_MIN (logarithmic before -10,000)
BATTLE_KINDS = ("battle", "naval_battle", "siege")
#: Billed tokens (millions) per story, author + reviewer: wave 2 of 2026-11-28, and the pilot of the
#: new tools (brief, cheatsheet --wide, strict gate; 4 wide stories). Battles were not piloted.
COST_M = {"battle": 0.68, "naval_battle": 0.68, "siege": 0.68, "wide": 2.11}
COST_PILOT_M = {"battle": 0.68, "naval_battle": 0.68, "siege": 0.68, "wide": 0.97}
#: One theme per subject area, whichever source (DB type, occupation, scout) found it.
THEMES = {
    "piracy": "piracy-and-crime", "crime": "piracy-and-crime", "piracy-banditry-crime": "piracy-and-crime",
    "outlaws-and-bandits": "piracy-and-crime",
    "explorers": "exploration", "travellers": "exploration",
    "conquests": "wars-and-conquests", "conquests-and-campaigns": "wars-and-conquests", "wars": "wars-and-conquests",
    "migrations": "migrations-and-pilgrimages",
    "trade": "trade-and-technology", "technology": "trade-and-technology",
    "disasters": "disasters-epidemics-science", "epidemics": "disasters-epidemics-science",
    "disasters-science-culture": "disasters-epidemics-science",
}

#: DB entity type → (story kind, theme, how many to take, minimum sitelinks).
DB_TYPES: dict[str, tuple[str, str, int, int]] = {
    "event_war": ("war", "wars", 260, 12),
    "event_rebellion": ("war", "revolts-and-revolutions", 120, 12),
    "migration": ("migration", "migrations", 120, 3),
    "trade_route": ("trade_route", "trade", 80, 3),
    "epidemic_disease": ("epidemic", "epidemics", 40, 8),
    "event_natural_disaster": ("event", "disasters", 60, 20),
    "archaeological_culture": ("migration", "prehistory", 90, 15),
    "religious_movement": ("diffusion", "religions-and-ideas", 50, 30),
    "event_tech_adoption": ("diffusion", "technology", 40, 5),
    "political_entity": ("expansion", "empires", 110, 70),
    "dynasty": ("expansion", "empires", 30, 50),
}
#: Wikidata occupation label → (story kind, theme). The Q-ids are looked up by label at run time.
OCCUPATIONS = {
    "explorer": ("exploration", "explorers"), "navigator": ("exploration", "explorers"),
    "pirate": ("campaign", "piracy"), "privateer": ("campaign", "piracy"), "corsair": ("campaign", "piracy"),
    "outlaw": ("campaign", "outlaws-and-bandits"), "bandit": ("campaign", "outlaws-and-bandits"),
    "drug lord": ("trade_route", "crime"), "drug trafficker": ("trade_route", "crime"),
    "conquistador": ("expansion", "conquests"), "traveler": ("exploration", "travellers"),
}


@dataclass
class Row:
    slug: str = ""
    title: str = ""
    qid: str = ""
    kind: str = ""
    theme: str = ""
    start: str = ""
    end: str = ""
    tier: str = ""
    in_db: str = ""
    sitelinks: int = 0
    article_kb: int = 0
    cost: float = 0.0
    status: str = "todo"
    source: str = ""
    scope: str = ""


COLUMNS = tuple(f.name for f in fields(Row))


def read(path: Path) -> list[Row]:
    if not path.exists():
        return []
    with path.open(newline="") as fh:
        out = []
        for rec in csv.DictReader(fh, delimiter="\t"):
            r = Row(**{k: rec.get(k, "") or "" for k in COLUMNS if k not in ("sitelinks", "article_kb", "cost")})
            r.sitelinks = int(rec.get("sitelinks") or 0)
            r.article_kb = int(rec.get("article_kb") or 0)
            r.cost = float(rec.get("cost") or 0)
            out.append(r)
        return out


def write(rows: list[Row], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(asdict(r))


# ── sources ──────────────────────────────────────────────────────────────────


def from_db() -> list[Row]:
    rows: list[Row] = []
    for etype, (kind, theme, limit, min_sl) in DB_TYPES.items():
        found = psql(
            "select e.name, e.wikidata_id,"
            " (select min(t.start_year) from entity_temporal_ranges t where t.entity_id = e.entity_id),"
            " (select max(t.end_year) from entity_temporal_ranges t where t.entity_id = e.entity_id)"
            f" from entities e where e.entity_type = '{etype}' and e.wikidata_id ~ '^Q[0-9]+$'"
            " and not exists (select 1 from map_stories m where m.entity_id = e.entity_id)"
        )
        cands = [Row(title=f[0], qid=f[1], kind=kind, theme=theme, start=f[2], end=f[3], source=f"db:{etype}") for f in found]
        wd = wd_entities([c.qid for c in cands])
        for c in cands:
            c.sitelinks = int((wd.get(c.qid) or {}).get("sitelinks") or 0)
        if etype == "epidemic_disease":
            cands = [c for c in cands if re.search(r"(?i)pandemic|epidemic|plague|outbreak|influenza|cholera|great pox", c.title)]
        if etype in ("event_war", "event_rebellion"):
            for c in cands:
                if c.start and c.end and c.start.lstrip("-").isdigit() and c.end.lstrip("-").isdigit() and int(c.end) - int(c.start) < 1:
                    c.kind = "campaign" if etype == "event_war" else "event"
        if etype in ("political_entity", "dynasty"):
            # An empire's rise and fall, not a modern state (France, Turkey) or a continent typed as a polity.
            cands = [c for c in cands if _year(c.end) is not None and _year(c.end) < 1950]
        cands = sorted((c for c in cands if c.sitelinks >= min_sl), key=lambda c: -c.sitelinks)[:limit]
        rows += cands
    return rows


def from_battles(limit: int = 260) -> list[Row]:
    """The battle queue's top rows (it ranks by sitelinks, relations, chronicles and description)."""
    from pipeline.map_stories import queue as q

    ranked = q.build(limit, BATTLE_KINDS)
    return [Row(title=r.name, qid=r.qid, kind=r.kind, theme="battles", start=str(r.year or ""), source="db:queue") for r in ranked]


def occupation_qids() -> dict[str, str]:
    """{label: Q-id} for OCCUPATIONS, by exact English label on Wikidata (not from memory)."""
    from pipeline.map_stories.net import wd_search

    from pipeline.map_stories.net import wd_labels

    out = {}
    for label in OCCUPATIONS:
        hits = wd_search(label, limit=7)
        info = wd_entities(hits)
        classes = wd_labels({c for h in hits for c in (info.get(h, {}).get("p31") or [])})
        for h in hits:
            kinds = " ".join(classes.get(c, "") for c in info.get(h, {}).get("p31") or []).casefold()
            # The label alone matches films and surnames: keep the item that is an occupation.
            if (info.get(h, {}).get("label") or "").casefold() == label and re.search(r"occupation|profession", kinds):
                out[label] = h
                break
    return out


def from_occupations(min_sitelinks: int = 25, limit_each: int = 80) -> list[Row]:
    from pipeline.bulk.wdqs import LIST_ENDPOINT, Client, qid_of, value

    client = Client(endpoint=LIST_ENDPOINT)
    rows: list[Row] = []
    for label, occ in occupation_qids().items():
        kind, theme = OCCUPATIONS[label]
        query = f"""
SELECT ?p ?label ?sl WHERE {{
  ?p wdt:P106 wd:{occ} ; wdt:P31 wd:Q5 ; wikibase:sitelinks ?sl .
  FILTER(?sl >= {min_sitelinks})
  ?p rdfs:label ?label . FILTER(LANG(?label) = "en")
}} ORDER BY DESC(?sl) LIMIT {limit_each}"""
        for b in client.sparql(query):
            rows.append(Row(title=value(b, "label") or "", qid=qid_of(value(b, "p")) or "", kind=kind, theme=theme,
                            sitelinks=int(value(b, "sl") or 0), source=f"wd:{label}"))
    return rows


def resolve_titles(path: Path) -> list[Row]:
    """Scout lists: TSV with title, kind, theme[, scope, start, end]. Q-ids from Wikipedia's own item link."""
    from pipeline.map_stories.research import title_qids

    with path.open(newline="") as fh:
        recs = list(csv.DictReader(fh, delimiter="\t"))
    qids = title_qids([r["title"] for r in recs])
    out = []
    for r in recs:
        out.append(Row(title=r["title"], qid=qids.get(r["title"], ""), kind=r.get("kind", ""), theme=r.get("theme", ""),
                       scope=r.get("scope", ""), start=r.get("start", ""), end=r.get("end", ""), source=f"scout:{path.stem}",
                       status="todo" if qids.get(r["title"]) else "blocked:no-article"))
    return out


# ── enrich, dedupe, tier ─────────────────────────────────────────────────────


def article_sizes(titles: list[str]) -> dict[str, int]:
    """{title: wikitext bytes} from the Wikipedia API, 50 titles a call (cached)."""
    out: dict[str, int] = {}
    titles = [t for t in dict.fromkeys(titles) if t]
    for i in range(0, len(titles), 50):
        chunk = titles[i : i + 50]
        data = get_json("https://en.wikipedia.org/w/api.php", {"action": "query", "prop": "info", "redirects": 1,
                        "titles": "|".join(chunk), "format": "json", "formatversion": 2})
        q = data.get("query", {})
        back = {m["to"]: m["from"] for m in q.get("normalized", []) + q.get("redirects", [])}
        for page in q.get("pages", []):
            out[back.get(page.get("title"), page.get("title"))] = int(page.get("length") or 0)
    return out


def _norm_title(t: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", t.casefold())


def _year(s: str) -> int | None:
    m = re.match(r"^-?\d+", str(s or ""))
    return int(m.group(0)) if m else None


def existing() -> tuple[set[str], set[str]]:
    """Q-ids and slugs that already have a story (committed files and the DB)."""
    qids, slugs = set(), set()
    for p in STORIES.glob("*.json"):
        doc = json.loads(p.read_text())
        slugs.add(doc.get("slug") or p.stem)
        if (doc.get("entity") or {}).get("wikidata"):
            qids.add(doc["entity"]["wikidata"])
    for r in psql("select m.slug, coalesce(e.wikidata_id, '') from map_stories m left join entities e on e.entity_id = m.entity_id"):
        slugs.add(r[0])
        if r[1]:
            qids.add(r[1])
    return qids, slugs


def merge(rows: list[Row]) -> list[Row]:
    have_q, have_s = existing()
    seen: dict[str, Row] = {}
    for r in rows:
        key = r.qid or f"title:{r.title.casefold()}"
        if r.qid in have_q:
            continue
        if key in seen:  # keep the first source's kind/theme; fill gaps
            old = seen[key]
            old.scope = old.scope or r.scope
            old.source = old.source if r.source in old.source else f"{old.source},{r.source}"
            continue
        seen[key] = r
    out = list(seen.values())
    for r in out:
        r.theme = THEMES.get(r.theme, r.theme)
    wd = wd_entities([r.qid for r in out if r.qid])
    for r in out:
        w = wd.get(r.qid) or {}
        r.sitelinks = r.sitelinks or int(w.get("sitelinks") or 0)
        article = w.get("enwiki") or r.title
        if r.source.startswith("scout:") and _norm_title(article) != _norm_title(r.title):
            # A redirect into a broader article ("Settlement of Madagascar" → "Madagascar"): keep the subject's name.
            r.scope = f"{r.scope} [article: {article}]".strip()
        else:
            r.title = article
        dates = w.get("dates") or {}
        r.start = r.start or next((dates[p] for p in ("P580", "P585", "P571", "P569") if p in dates), "")
        r.end = r.end or next((dates[p] for p in ("P582", "P576", "P570") if p in dates), "")
    sizes = article_sizes([(re.search(r"\[article: (.+)\]$", r.scope) or [None, r.title])[1] for r in out])
    ids = [r.qid for r in out if r.qid]
    in_db = set()
    for i in range(0, len(ids), 500):
        chunk = ",".join(f"'{q}'" for q in ids[i : i + 500])
        in_db |= {x[0] for x in psql(f"select wikidata_id from entities where wikidata_id in ({chunk})")}
    taken = set(have_s)
    for r in out:
        r.article_kb = round(sizes.get((re.search(r"\[article: (.+)\]$", r.scope) or [None, r.title])[1], 0) / 1000)
        r.in_db = "y" if r.qid in in_db else "n"
        base = slugify(r.title)
        r.slug = base if base not in taken else f"{base}-{(_year(r.start) or 'x')}"
        taken.add(r.slug)
        wide = r.kind not in BATTLE_KINDS
        r.cost = COST_PILOT_M["wide" if wide else r.kind]
        score = math.log1p(r.sitelinks) * 10 + min(r.article_kb, 120) / 4
        r.tier = "A" if score >= 60 else ("B" if score >= 45 else "C")
        y = _year(r.start)
        if r.status == "todo" and y is not None and y < TIMELINE_MIN:
            r.status = "blocked:before-timeline"
        if r.status == "todo" and r.article_kb < (8 if not wide else 15):
            r.status = "blocked:thin-article"
    tier_rank = {"A": 0, "B": 1, "C": 2}
    return sorted(out, key=lambda r: (r.theme, tier_rank.get(r.tier, 3), -r.sitelinks))


def summary(rows: list[Row]) -> str:
    todo = [r for r in rows if r.status == "todo"]
    lines = [f"CATALOGUE {len(rows)} rows: {len(todo)} todo, " + ", ".join(f"{v} {k}" for k, v in Counter(r.status.split(":")[0] for r in rows if r.status != "todo").most_common())]
    by_theme: dict[str, Counter] = defaultdict(Counter)
    for r in todo:
        by_theme[r.theme][r.tier] += 1
    lines.append(f"{'theme':<26} {'A':>4} {'B':>4} {'C':>4} {'todo':>5}  not in DB")
    for theme in sorted(by_theme):
        c = by_theme[theme]
        nodb = sum(1 for r in todo if r.theme == theme and r.in_db == "n")
        lines.append(f"{theme:<26} {c['A']:>4} {c['B']:>4} {c['C']:>4} {sum(c.values()):>5}  {nodb}")
    kinds = Counter(r.kind for r in todo)
    lines.append("by kind: " + ", ".join(f"{k} {v}" for k, v in kinds.most_common()))

    def cost(rates: dict[str, float], rows: list[Row]) -> float:
        return sum(rates[r.kind] if r.kind in BATTLE_KINDS else rates["wide"] for r in rows)

    tier_a = [r for r in todo if r.tier == "A"]
    lines.append(f"cost, billed tokens (author + reviewer): all {len(todo)} todo rows {cost(COST_PILOT_M, todo):,.0f}M at the pilot rate "
                 f"({cost(COST_M, todo):,.0f}M at wave 2's); tier A ({len(tier_a)} rows) {cost(COST_PILOT_M, tier_a):,.0f}M")
    return "\n".join(lines)


#: DB types whose entity *is* the story's subject, so the author may write its long description.
#: A person, a polity, a culture or a place is only the story's anchor: its description stays its own.
STORY_SUBJECT_TYPES = {"migration", "trade_route", "epidemic_disease"}


def _is_story_subject(db_type: str | None) -> bool:
    return bool(db_type) and (db_type.startswith("event_") or db_type in STORY_SUBJECT_TYPES)


def emit(rows: list[Row], theme: str | None, kind: str | None, tier: str | None, limit: int,
         types: dict[str, str] | None = None) -> list[dict]:
    """Workflow items for the `todo` rows. `types` maps Q-id → DB entity type (the CLI looks them up):
    `description: yes` only when the entity is the event itself, and a `note` when the Q-id is an anchor
    (a person, a polity, a place, or the broader article a redirected title landed on)."""
    pick = [r for r in rows if r.status == "todo" and (not theme or r.theme == theme) and (not kind or r.kind == kind)
            and (not tier or r.tier in tier)]
    types = types or {}
    items = []
    for r in pick[:limit]:
        redirect = re.search(r"\s*\[article: (.+)\]$", r.scope)
        db_type = types.get(r.qid)
        item = {"slug": r.slug, "qid": r.qid, "name": r.title, "kind": r.kind, "span": f"{r.start}..{r.end}",
                "scope": r.scope[: redirect.start()] if redirect else r.scope,
                "description": "yes" if r.in_db == "y" and not redirect and _is_story_subject(db_type) else "no"}
        if redirect:
            item["note"] = f"{r.qid} is the article '{redirect.group(1)}', not this title: anchor to it, no description"
        elif r.in_db == "y" and not _is_story_subject(db_type):
            item["note"] = f"{r.qid} is a {db_type or 'non-event'} in the atlas: the story's anchor, not its subject"
        items.append(item)
    return items


#: Story kind → the bulk importer's entity type for a subject that is not in the atlas yet.
IMPORT_TYPE = {"war": "event_war", "campaign": "event_war", "expansion": "event_war", "event": "event_rebellion",
               "migration": "migration", "trade_route": "trade_route", "epidemic": "epidemic_disease",
               "diffusion": "event_tech_adoption", "battle": "event_battle", "naval_battle": "event_battle", "siege": "event_battle"}


def import_slice(rows: list[Row], kind: str, slice_id: str) -> dict:
    """A bulk slice (pipeline/bulk/slices/<id>.json) that imports the catalogue's
    not-in-DB subjects of one kind by explicit Q-id: `python -m pipeline.bulk run <id>`.
    People and expeditions have no fitting type: anchor those stories to their leader instead."""
    qids = sorted({r.qid for r in rows if r.kind == kind and r.in_db == "n" and r.qid and r.status == "todo"})
    if not qids:
        raise SystemExit(f"no not-in-DB '{kind}' rows to import")
    return {"id": slice_id, "entity_type": IMPORT_TYPE[kind],
            "description": f"Map-story subjects of kind {kind} that the atlas lacks (catalogue.tsv)",
            "where": "VALUES ?item { " + " ".join(f"wd:{q}" for q in qids) + " }",
            "min_sitelinks": 0, "require": [], "priority": 1,
            "notes": "generated by `map_stories catalogue import-slice`; review the class mix before running"}


def apply_triage(rows: list[Row], verdict_files: list[Path]) -> tuple[list[Row], Counter]:
    """Fold triage verdicts (TSV: slug, fit, kind, scope, reason) into the rows: keep stays `todo`,
    weak becomes `weak:<reason>`, drop `dropped:<reason>`; kind and scope take the triage's."""
    verdicts: dict[str, dict] = {}
    for f in verdict_files:
        with f.open(newline="") as fh:
            for rec in csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE):
                if rec.get("slug"):
                    verdicts[rec["slug"]] = rec
    tally: Counter = Counter()
    allowed = {"war", "campaign", "expansion", "exploration", "trade_route", "migration", "diffusion", "epidemic", "event", *BATTLE_KINDS}
    for r in rows:
        v = verdicts.get(r.slug)
        if not v or r.status != "todo":
            continue
        fit = (v.get("fit") or "").strip().lower()
        tally[fit] += 1
        if (v.get("kind") or "").strip() in allowed:
            r.kind = v["kind"].strip()
        note = re.search(r"\[article: .+\]$", r.scope)
        if (v.get("scope") or "").strip():
            r.scope = v["scope"].strip() + (f" {note.group(0)}" if note and note.group(0) not in v["scope"] else "")
        reason = re.sub(r"[\t\n]", " ", (v.get("reason") or "").strip())[:80]
        if fit == "weak":
            r.status = f"weak:{reason or 'thin'}"
        elif fit == "drop":
            r.status = f"dropped:{reason or 'not mappable'}"
    return rows, tally


def queue_slugs() -> set[str]:
    return {r["slug"] for r in csv.DictReader(QUEUE.open(), delimiter="\t")} if QUEUE.exists() else set()
