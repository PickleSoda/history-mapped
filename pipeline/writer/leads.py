"""Summary-only batches for band 3: a 1–2 sentence summary written from the
entity's Wikipedia introduction (fetched in bulk) and its atlas facts.

    python -m pipeline.writer leads-plan --prefix l3 [--size 40] [--cut 100]
    python -m pipeline.writer leads-plan --prefix l2 --from-batches output/writer/b2-ranked.batches
    python -m pipeline.writer leads-fetch l3          # titles + introductions, 1 request a second
    python -m pipeline.writer leads-brief <batch>…
    python -m pipeline.writer leads-check <batch>

Only poor summaries are planned: a triage flag (one moment, clutter, verb
start, wrong type or era words, duplicate text, missing) or under `--cut`
characters. Load with `php artisan entity-texts:load` (summary only)."""
from __future__ import annotations

import csv
import gzip
import json
import re
import time
from pathlib import Path

import click
import psycopg
from psycopg.rows import dict_row

from pipeline.local_db import dsn

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "output" / "writer"
TITLES = OUT / "leads-titles.json"
LEADS = OUT / "leads.json"
LEAD_CHARS = 1600
SUM_MIN, SUM_MAX = 70, 320
FLAGS = ("f_missing", "f_one_angle", "f_verb_start", "f_artifacts", "f_text_type", "f_text_era", "f_dup_text")
_META = re.compile(r"\bWikipedia\b|\b[Tt]he atlas\b|\b[Tt]he brief\b")
_NUM = re.compile(r"\d+")
# Capitalised words that may start a sentence or are common in summaries without being a name.
_COMMON = {"the", "a", "an", "in", "on", "at", "it", "its", "he", "she", "his", "her", "they", "their", "this", "that",
           "from", "after", "before", "during", "between", "under", "with", "as", "by", "for", "of", "one", "born",
           "later", "today", "once", "known", "built", "founded", "ce", "bce", "bc", "ad", "c", "until", "since",
           "when", "while", "there", "these", "those", "who", "which", "an", "around", "about", "near"}


def _user_agent() -> str:
    from pipeline.config import settings

    return settings.wikidata_user_agent


def _load(path: Path) -> dict:
    return json.loads(path.read_text()) if path.exists() else {}


def _save(path: Path, data: dict) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False))
    tmp.replace(path)


def fetch_titles(qids: list[str]) -> dict[str, str]:
    import requests

    known = _load(TITLES)
    todo = sorted({q for q in qids if q and q not in known})
    s = requests.Session()
    s.headers["User-Agent"] = _user_agent()
    for i in range(0, len(todo), 50):
        chunk = todo[i:i + 50]
        for attempt in range(6):
            try:
                r = s.get("https://www.wikidata.org/w/api.php", params={
                    "action": "wbgetentities", "ids": "|".join(chunk), "props": "sitelinks", "sitefilter": "enwiki",
                    "format": "json", "maxlag": "5"}, timeout=60)
                if r.status_code == 200 and "error" not in r.json():
                    break
            except (requests.RequestException, ValueError):
                pass
            time.sleep(10 * (attempt + 1))
        else:
            raise RuntimeError(f"Wikidata API failed for {chunk[:3]}")
        for q, ent in (r.json().get("entities") or {}).items():
            known[q] = ((ent.get("sitelinks") or {}).get("enwiki") or {}).get("title", "")
        for q in chunk:
            known.setdefault(q, "")
        if (i // 50) % 20 == 0:
            _save(TITLES, known)
            click.echo(f"titles {i + len(chunk):,}/{len(todo):,}", err=True)
        time.sleep(1.0)
    _save(TITLES, known)
    return known


def fetch_leads(titles: list[str]) -> dict[str, str]:
    """Plain-text introductions, 20 titles a request (the extracts limit for intros)."""
    import requests

    leads = _load(LEADS)
    todo = sorted({t for t in titles if t and t not in leads})
    s = requests.Session()
    s.headers["User-Agent"] = _user_agent()
    for i in range(0, len(todo), 20):
        chunk = todo[i:i + 20]
        for attempt in range(6):
            try:
                r = s.get("https://en.wikipedia.org/w/api.php", params={
                    "action": "query", "prop": "extracts", "exintro": 1, "explaintext": 1, "exlimit": 20,
                    "titles": "|".join(chunk), "redirects": 1, "format": "json", "formatversion": 2,
                    "maxlag": "5"}, timeout=60)
                if r.status_code == 200 and "error" not in r.json():
                    break
            except (requests.RequestException, ValueError):
                pass
            time.sleep(10 * (attempt + 1))
        else:
            raise RuntimeError(f"Wikipedia API failed for {chunk[:3]}")
        q = r.json().get("query") or {}
        alias = {x["from"]: x["to"] for x in (q.get("normalized") or []) + (q.get("redirects") or [])}
        text = {p["title"]: p.get("extract") or "" for p in q.get("pages") or []}
        for t in chunk:
            final = t
            for _ in range(3):
                final = alias.get(final, final)
            leads[t] = text.get(final, "")
        if (i // 20) % 25 == 0:
            _save(LEADS, leads)
            click.echo(f"leads {i + len(chunk):,}/{len(todo):,}", err=True)
        time.sleep(1.0)
    _save(LEADS, leads)
    return leads


def year(v) -> str:
    if v in (None, ""):
        return "?"
    v = int(v)
    return f"{-v} BCE" if v < 0 else str(v)


def batches_of(prefix: str) -> list[str]:
    return (OUT / f"{prefix}.batches").read_text().split()


def sources_of(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for part in re.split(r"(?m)^## \d+\. ", text)[1:]:
        m = re.search(r"^- id: (\S+)", part, re.M)
        if m:
            out[m.group(1)] = part
    return out


def unsupported(source: str, text: str) -> list[str]:
    """Numbers and capitalised words in `text` that `source` does not contain."""
    from pipeline.writer.__main__ import fold

    src = fold(source).lower()
    src_nums = set(_NUM.findall(source))
    bad = [n for n in _NUM.findall(text) if n not in src_nums]
    words = re.findall(r"[^\W\d_][\w'’-]*", text)
    for w in words:
        if not w[0].isupper():
            continue
        lw = fold(w).lower().strip("'’-")
        if lw in _COMMON or len(lw) < 3:
            continue
        stem = re.sub(r"(?:'s|’s|s|es|n|an|ian|ese|ish)$", "", lw)
        if lw not in src and (len(stem) < 4 or stem not in src):
            bad.append(w)
    return bad


def register(cli: click.Group) -> None:
    @cli.command("leads-plan")
    @click.option("--prefix", required=True)
    @click.option("--band", default=3, show_default=True)
    @click.option("--size", default=40, show_default=True)
    @click.option("--cut", default=100, show_default=True, help="Also plan summaries shorter than this.")
    @click.option("--from-batches", "from_batches", type=click.Path(exists=True, dir_okay=False),
                  help="Instead of the triage: every entity of the listed writer batches that have no texts.jsonl, "
                       "in list order (band 2 left to summaries only). No flag filter: the flags miss one-moment summaries.")
    def leads_plan(prefix: str, band: int, size: int, cut: int, from_batches: str | None) -> None:
        from pipeline.writer.__main__ import latest_triage

        keys = ("id", "name", "qid", "type", "start_year", "end_year")
        rows = []
        if from_batches:
            seen: set[str] = set()
            for b in Path(from_batches).read_text().split():
                if (OUT / b / "texts.jsonl").exists():
                    continue
                for r in json.loads((OUT / b / "plan.json").read_text()):
                    if r["id"] not in seen:
                        seen.add(r["id"])
                        rows.append({k: r[k] for k in keys})
        else:
            csv.field_size_limit(2**31 - 1)
            with gzip.open(latest_triage(), "rt", newline="") as fh:
                for r in csv.DictReader(fh, delimiter="\t"):
                    if r["band"] != str(band) or r["bucket"] in ("verified", "done", "profile", "write"):
                        continue
                    if any(r[f] == "1" for f in FLAGS) or int(r["sum_len"] or 0) < cut:
                        rows.append({k: r[k] for k in keys})
            rows.sort(key=lambda r: r["name"])
        names = []
        for n in range(0, len(rows), size):
            name = f"{prefix}-{n // size + 1:04d}"
            (OUT / name).mkdir(parents=True, exist_ok=True)
            (OUT / name / "leads-plan.json").write_text(json.dumps(rows[n:n + size], ensure_ascii=False))
            names.append(name)
        (OUT / f"{prefix}.batches").write_text("\n".join(names) + "\n")
        click.echo(f"{len(rows):,} {'listed-batch' if from_batches else f'band-{band}'} summaries planned "
                   f"in {len(names)} batches of {size}")

    @cli.command("leads-fetch")
    @click.argument("prefix")
    def leads_fetch(prefix: str) -> None:
        qids = [x["qid"] for b in batches_of(prefix) for x in json.loads((OUT / b / "leads-plan.json").read_text()) if x["qid"]]
        titles = fetch_titles(qids)
        wanted = [titles[q] for q in qids if titles.get(q)]
        leads = fetch_leads(wanted)
        click.echo(f"{len(qids):,} Q-ids, {len(wanted):,} English articles, {sum(1 for t in wanted if leads.get(t)):,} introductions")

    @cli.command("leads-brief")
    @click.argument("batches", nargs=-1, required=True)
    @click.option("--force", is_flag=True)
    def leads_brief(batches: tuple[str, ...], force: bool) -> None:
        from pipeline.writer.__main__ import clip

        titles, leads = _load(TITLES), _load(LEADS)
        with psycopg.connect(dsn(), row_factory=dict_row) as conn:
            for name in batches:
                out = OUT / name
                if (out / "brief.md").exists() and not force:
                    continue
                plan = json.loads((out / "leads-plan.json").read_text())
                ids = [x["id"] for x in plan]
                facts = {r["id"]: r for r in conn.execute(
                    """SELECT e.entity_id::text AS id, e.summary, l.location_name AS place,
                              e.attributes->>'_wikipedia_extract' AS extract, e.attributes->>'_summary_before' AS before
                         FROM entities e LEFT JOIN entity_locations l ON l.entity_id = e.entity_id AND l.is_primary
                        WHERE e.entity_id = ANY(%s::uuid[])""", (ids,)).fetchall()}
                rels: dict[str, list] = {}
                for r in conn.execute(
                    """SELECT x.eid::text AS eid, x.type, x.start_year, o.name AS other, x.outgoing
                         FROM (SELECT source_entity_id AS eid, target_entity_id AS oid, relationship_type::text AS type, start_year,
                                      true AS outgoing
                                 FROM relationships WHERE source_entity_id = ANY(%s::uuid[])
                               UNION ALL
                               SELECT target_entity_id, source_entity_id, relationship_type::text, start_year, false
                                 FROM relationships WHERE target_entity_id = ANY(%s::uuid[])) x
                         JOIN entities o ON o.entity_id = x.oid
                        ORDER BY o.impact_score DESC NULLS LAST""", (ids, ids)).fetchall():
                    if len(rels.setdefault(r["eid"], [])) < 6:
                        rels[r["eid"]].append(r)
                lines = [f"# Summary brief {name}", "",
                         f"{len(plan)} entities. For each: atlas facts, the current summary, a few atlas links, and the "
                         "English Wikipedia introduction when there is one. Write only from this brief.", ""]
                manifest = []
                for i, x in enumerate(plan, 1):
                    f = facts.get(x["id"], {})
                    title = titles.get(x["qid"] or "", "")
                    lead = leads.get(title, "") if title else ""
                    if not lead:
                        lead = f.get("extract") or ""
                    lead = clip([p for p in lead.split("\n") if p.strip()], LEAD_CHARS) if lead else ""
                    manifest.append({"id": x["id"], "name": x["name"], "type": x["type"], "has_lead": bool(lead)})
                    place = f.get("place") if f.get("place") and f.get("place") != x["name"] else None
                    current = (f.get("summary") or "").strip()
                    if current and lead and current[:120] in lead:
                        current = "(the introduction's opening)"
                    lines += [f"## {i}. {x['name']}", "", f"- id: {x['id']}",
                              f"- type: {x['type']} · life: {year(x['start_year'])}–{year(x['end_year'])}"
                              + (f" · place: {place}" if place else ""),
                              f"- current summary: {current or '—'}"]
                    for r in rels.get(x["id"], []):
                        link = f"{x['name']} {r['type']} {r['other']}" if r["outgoing"] else f"{r['other']} {r['type']} {x['name']}"
                        lines.append(f"- link: {link}" + (f" ({year(r['start_year'])})" if r["start_year"] is not None else ""))
                    if title and title != x["name"]:
                        lines.append(f"- article title: {title}")
                    lines += ["", "Introduction:", "", lead or "(no article)", ""]
                (out / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False))
                tmp = out / "brief.md.tmp"
                tmp.write_text("\n".join(lines) + "\n")
                tmp.replace(out / "brief.md")
                click.echo(f"{out}: {len(plan)} entities ({sum(m['has_lead'] for m in manifest)} with an introduction)")

    @cli.command("leads-check")
    @click.argument("batch")
    @click.option("--file", "fname", default="texts.jsonl", show_default=True)
    def leads_check(batch: str, fname: str) -> None:
        """Validate a summary batch (exit 1 on errors): lengths, and no number or
        name that its brief entry does not contain."""
        from pipeline.writer.__main__ import _IPA, lost_accents

        out = OUT / batch
        manifest = {m["id"]: m for m in json.loads((out / "manifest.json").read_text())}
        sources = sources_of((out / "brief.md").read_text())
        errors: list[str] = []
        seen: set[str] = set()
        for n, line in enumerate((out / fname).read_text().splitlines(), 1):
            if not line.strip():
                continue
            try:
                d = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"line {n}: invalid JSON ({exc})")
                continue
            m = manifest.get(d.get("id"))
            if m is None:
                errors.append(f"line {n}: id not in this batch")
                continue
            if d["id"] in seen:
                errors.append(f"{m['name']}: listed twice")
            seen.add(d["id"])
            if d.get("skip") is True:
                continue
            s = d.get("summary")
            if not isinstance(s, str):
                errors.append(f"{m['name']}: summary must be a string (or set skip)")
                continue
            s = s.strip()
            src = sources.get(d["id"], "")
            if not (SUM_MIN <= len(s) <= SUM_MAX):
                errors.append(f"{m['name']}: summary {len(s)} chars (want {SUM_MIN}–{SUM_MAX})")
            if _META.search(s):
                errors.append(f"{m['name']}: talks about its sources")
            if _IPA.search(s):
                errors.append(f"{m['name']}: pronunciation or IPA")
            bad = unsupported(src, s)
            if bad:
                errors.append(f"{m['name']}: not in the brief: {', '.join(dict.fromkeys(bad))}")
            lost = lost_accents(src, s)
            if lost:
                errors.append(f"{m['name']}: accents dropped ({', '.join(lost[:3])})")
        for i, m in manifest.items():
            if i not in seen:
                errors.append(f"{m['name']}: missing from {fname}")
        for e in errors:
            click.echo(f"ERROR   {e}")
        click.echo("OK" if not errors else f"{len(errors)} errors")
        if errors:
            raise SystemExit(1)
