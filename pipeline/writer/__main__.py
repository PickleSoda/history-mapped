"""Entity-text batches.

    python -m pipeline.writer batch --size 20 [--band 1] [--name pilot]
        -> output/writer/<batch>/brief.md + manifest.json
    python -m pipeline.writer check <batch> [--file texts.jsonl]
"""
from __future__ import annotations

import csv
from collections import Counter
import datetime as dt
import gzip
import json
import re
import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import click
import psycopg
from psycopg.rows import dict_row

from pipeline.local_db import dsn

TRIAGE = _REPO_ROOT / "output" / "triage"
OUT = _REPO_ROOT / "output" / "writer"
WIKI_CHARS = 3500          # article text per entity in the brief
LEAD_CHARS = 2000
SECTION_CHARS = 600
# Sections that carry the story, matched as substrings of the heading.
STORY = ("history", "biography", "life", "career", "reign", "rule", "background", "course", "battle", "siege",
         "aftermath", "legacy", "death", "founding", "decline", "fall", "description", "content", "plot",
         "composition", "reception", "works", "overview", "politics", "expedition", "voyage", "campaign")
NOT_STORY = ("etymology", "name", "toponymy", "pronunciation", "gallery", "see also", "notes", "references",
             "further reading", "external links", "bibliography", "sources", "citations", "footnotes",
             "popular culture", "filmography", "discography", "honours", "awards")
RELS_PER_ENTITY = 8

SUMMARY_MIN, SUMMARY_MAX = 80, 320
SIG_MAX = 300
DESC_MIN, DESC_MAX = 500, 4200
# A pronunciation, not a letter: stress/length marks, or IPA letters inside
# [ ] or / / ("[ˈteːtəʁoː]"). Plain ð, æ, ŋ are letters of real names (Suðuroy, Cædmon).
_IPA = re.compile(r"[ˈˌː]|\[[^\]]*[əɛɔʃʒθðŋɑæɪʊʌɒɜɐʁ][^\]]*\]|/[^/\s]*[əɛɔʃʒθðŋɑæɪʊʌɒɜɐʁ][^/\s]*/")
# Case-sensitive: "the Atlas Mountains" is a place, "the atlas" is the source.
_META = re.compile(r"\bWikipedia\b|\b[Tt]he atlas\b")


def fold(text: str) -> str:
    import unicodedata

    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def stripped_diacritics(name: str, text: str) -> bool:
    """The text spells the name without its accents ('Valasske' for 'Valašské')."""
    words = [w for w in re.findall(r"\w+", name) if fold(w) != w]
    return any(re.search(rf"\b{re.escape(fold(w))}\b", text) and w not in text for w in words)


@click.group()
def cli() -> None:
    """Entity-text batches for the entity-writer agents."""


def latest_triage() -> Path:
    dirs = sorted(p for p in TRIAGE.iterdir() if p.is_dir() and (p / "entities.tsv.gz").exists())
    if not dirs:
        raise SystemExit("run python -m pipeline.triage run first")
    return dirs[-1] / "entities.tsv.gz"


def assigned() -> set[str]:
    """Entities already in a batch (planned or briefed)."""
    ids: set[str] = set()
    for p in list(OUT.glob("*/manifest.json")) + list(OUT.glob("*/plan.json")):
        ids |= {x["id"] for x in json.loads(p.read_text())}
    return ids


def queue_rows(band: int | None, wanted: list[str] | None = None) -> list[dict]:
    """The triage's write queue (or exactly `wanted`), most important first."""
    csv.field_size_limit(2**31 - 1)
    taken = assigned() if wanted is None else set()
    rows: list[dict] = []
    with gzip.open(latest_triage(), "rt", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if wanted is not None:
                if r["id"] in wanted:
                    rows.append(r)
            elif r["bucket"] == "write" and r["id"] not in taken and (band is None or int(r["band"]) == band):
                rows.append(r)
    if wanted is not None:
        order = {i: n for n, i in enumerate(wanted)}
        rows.sort(key=lambda r: order[r["id"]])
    else:
        rows.sort(key=lambda r: (int(r["band"]), -int(r["sitelinks"] or 0), r["name"]))
    return rows


PLAN_KEYS = ("id", "name", "qid", "type", "start_year", "end_year", "band")


_EVENT_WORDS = {"bombing", "battle", "siege", "massacre", "attack", "war", "assassination", "fire", "riot", "uprising"}


def title_differs(name: str, title: str | None) -> bool:
    """The Q-id's article may be about a related thing (the bombing of a
    building, a broader dynasty): flag a title that shares no word with the
    name, or adds an event word the name lacks."""
    if not title:
        return False
    words = lambda t: {w for w in re.findall(r"\w+", fold(re.sub(r"\(.*?\)", "", t)).casefold()) if len(w) >= 4}
    n, t = words(name), words(title)
    return not (n & t) or bool((t - n) & _EVENT_WORDS)


def brief_sections(text: str) -> dict[str, str]:
    """Each entity's part of a brief, by id."""
    out: dict[str, str] = {}
    for part in re.split(r"(?m)^## \d+\. ", text)[1:]:
        m = re.search(r"^- id: (\S+)", part, re.M)
        if m:
            out[m.group(1)] = part
    return out


def brief_sections_rel(text: str) -> dict[str, str]:
    """Each relationship's part of a relationship brief, by id."""
    out: dict[str, str] = {}
    for part in re.split(r"(?m)^## \d+\. ", text)[1:]:
        m = re.search(r"^- id: (\S+)", part, re.M)
        if m:
            out[m.group(1)] = part
    return out


_NUMBER = re.compile(r"\d[\d,]*\d|\d")


def numbers_not_in(source: str, text: str) -> list[str]:
    """Numbers of two or more digits in `text` (thousands separators ignored)
    that `source` does not contain: the cheap guard against invented dates and
    figures."""
    have = {n.replace(",", "") for n in _NUMBER.findall(source)}
    out: list[str] = []
    for n in _NUMBER.findall(text):
        v = n.replace(",", "")
        if len(v) >= 2 and v not in have and v not in out:
            out.append(v)
    return out


def lost_accents(source: str, text: str) -> list[str]:
    """Words the source spells with accents that the text writes folded."""
    lost = []
    for w in sorted({w for w in re.findall(r"\w+", source) if fold(w) != w}):
        if re.search(rf"\b{re.escape(fold(w))}\b", source):
            continue  # the source spells it both ways ("Orléans", "New Orleans")
        if re.search(rf"\b{re.escape(fold(w))}\b", text) and not re.search(rf"\b{re.escape(w)}\b", text):
            lost.append(w)
    return lost


def wiki_titles(qids: list[str]) -> dict[str, str]:
    """English Wikipedia titles by Q-id, from the Wikidata API's sitelinks
    (50 ids a call; the query service rate-limits bulk runs). Cached in
    output/writer/titles.json, "" for an item with no English article."""
    import time

    import requests

    from pipeline.config import settings

    cache = OUT / "titles.json"
    known: dict[str, str] = json.loads(cache.read_text()) if cache.exists() else {}
    todo = sorted({q for q in qids if q and q not in known})
    session = requests.Session()
    session.headers["User-Agent"] = settings.wikidata_user_agent
    for i in range(0, len(todo), 50):
        chunk = todo[i:i + 50]
        for attempt in range(5):
            resp = session.get("https://www.wikidata.org/w/api.php", params={
                "action": "wbgetentities", "ids": "|".join(chunk), "props": "sitelinks",
                "sitefilter": "enwiki", "format": "json", "maxlag": "5"}, timeout=60)
            if resp.status_code == 200 and "error" not in resp.json():
                break
            time.sleep(10 * (attempt + 1))
        else:
            raise RuntimeError(f"Wikidata API failed for {chunk[:3]}")
        for q, ent in (resp.json().get("entities") or {}).items():
            known[q] = ((ent.get("sitelinks") or {}).get("enwiki") or {}).get("title", "")
        for q in chunk:
            known.setdefault(q, "")
        OUT.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(known, ensure_ascii=False))
        time.sleep(1.0)
    return {q: known[q] for q in qids if known.get(q)}


def clip(paras: list[str], limit: int) -> str:
    """Whole paragraphs, then whole sentences, up to `limit` characters."""
    from pipeline.campaign.wiki import split_sentences

    out: list[str] = []
    used = 0
    for p in paras:
        if used + len(p) <= limit:
            out.append(p)
            used += len(p)
            continue
        part = ""
        for sent in split_sentences(p):
            if used + len(part) + len(sent) + 1 > limit:
                break
            part += (" " if part else "") + sent
        if part:
            out.append(part)
        break
    return "\n".join(out)


def article_text(page_text: str) -> str:
    """The lead, then the story sections (history, life, course, legacy…) in
    article order, each clipped, so a long etymology or prehistory cannot
    crowd out what happened."""
    from pipeline.campaign.wiki import LEAD, sections

    secs = sections(page_text)
    chunks = [clip(secs[0][2], LEAD_CHARS)] if secs and secs[0][0] == LEAD else []
    used = len(chunks[0]) if chunks else 0
    inside: int | None = None
    for heading, level, paras in secs[1:]:
        h = heading.casefold()
        if inside is not None and level <= inside:
            inside = None
        if any(w in h for w in NOT_STORY):
            continue
        if inside is None and any(w in h for w in STORY):
            inside = level
        if inside is None or not paras or used >= WIKI_CHARS:
            continue
        body = clip(paras, min(SECTION_CHARS, WIKI_CHARS - used))
        if body:
            chunks.append(f"== {heading} ==\n{body}")
            used += len(body)
    return "\n\n".join(c for c in chunks if c)


def year(v) -> str:
    if v in (None, ""):
        return "?"
    v = int(v)
    return f"{-v} BCE" if v < 0 else str(v)


def entity_facts(conn, ids: list[str]) -> dict[str, dict]:
    rows = conn.execute(
        """SELECT e.entity_id::text AS id, e.summary, e.significance, coalesce(length(e.description), 0) AS desc_len,
                  l.location_name AS place
             FROM entities e
             LEFT JOIN entity_locations l ON l.entity_id = e.entity_id AND l.is_primary
            WHERE e.entity_id = ANY(%s::uuid[])""", (ids,)).fetchall()
    facts = {r["id"]: dict(r) for r in rows}
    rels = conn.execute(
        """SELECT x.eid, x.type, x.start_year, x.end_year, o.name AS other, x.description, x.outgoing
             FROM (SELECT source_entity_id AS eid, target_entity_id AS oid, relationship_type::text AS type,
                          start_year, end_year, description, true AS outgoing FROM relationships WHERE source_entity_id = ANY(%s::uuid[])
                   UNION ALL
                   SELECT target_entity_id, source_entity_id, relationship_type::text, start_year, end_year, description, false
                     FROM relationships WHERE target_entity_id = ANY(%s::uuid[])) x
             JOIN entities o ON o.entity_id = x.oid
            ORDER BY (x.description IS NOT NULL AND x.description <> '') DESC, o.impact_score DESC NULLS LAST""",
        (ids, ids)).fetchall()
    for r in rels:
        f = facts.get(str(r["eid"]))
        if f is not None:
            f.setdefault("rels", [])
            if len(f["rels"]) < RELS_PER_ENTITY:
                f["rels"].append(r)
    return facts


@cli.command("batch")
@click.option("--size", default=20, show_default=True)
@click.option("--band", type=int, default=None, help="Only this importance band.")
@click.option("--name", default=None, help="Batch name (default: date + sequence).")
@click.option("--ids-file", type=click.Path(exists=True, dir_okay=False), default=None,
              help="Brief exactly these entity ids (one per line), in this order.")
def batch_cmd(size: int, band: int | None, name: str | None, ids_file: str | None) -> None:
    """Brief the next SIZE entities of the triage's write queue (most important first)."""
    wanted = Path(ids_file).read_text().split() if ids_file else None
    rows = queue_rows(band, wanted)
    picked = rows[:size] if wanted is None else rows
    if not picked:
        raise SystemExit("the write queue is empty")
    OUT.mkdir(parents=True, exist_ok=True)
    name = name or f"{dt.date.today():%Y%m%d}-{len(list(OUT.glob('*/manifest.json'))) + 1:04d}"
    build_brief(OUT / name, [{k: r[k] for k in PLAN_KEYS} for r in picked])


@cli.command("plan")
@click.option("--band", type=int, required=True)
@click.option("--size", default=14, show_default=True, help="Entities per batch.")
@click.option("--prefix", required=True, help="Batch names: <prefix>-0001, <prefix>-0002, …")
@click.option("--limit", type=int, default=None, help="At most this many entities.")
@click.option("--source", type=click.Choice(["campaign", "bulk", "other"]), default=None,
              help="Only entities from this source.")
def plan_cmd(band: int, size: int, prefix: str, limit: int | None, source: str | None) -> None:
    """Split the band's write queue into batches (plan.json only; `brief` builds each brief)."""
    rows = queue_rows(band)
    if source:
        rows = [r for r in rows if (r["source"] if r["source"] in ("campaign", "bulk") else "other") == source]
    rows = rows[:limit]
    if not rows:
        raise SystemExit("nothing left in that band's write queue")
    names = []
    for n in range(0, len(rows), size):
        name = f"{prefix}-{n // size + 1:04d}"
        out = OUT / name
        out.mkdir(parents=True, exist_ok=True)
        (out / "plan.json").write_text(json.dumps([{k: r[k] for k in PLAN_KEYS} for r in rows[n:n + size]],
                                                  indent=1, ensure_ascii=False))
        names.append(name)
    (OUT / f"{prefix}.batches").write_text("\n".join(names) + "\n")
    click.echo(f"{len(rows)} entities in {len(names)} batches -> {OUT / (prefix + '.batches')}")


@cli.command("brief")
@click.argument("batches", nargs=-1, required=True)
@click.option("--force", is_flag=True, help="Rebuild a brief that exists.")
def brief_cmd(batches: tuple[str, ...], force: bool) -> None:
    """Build the brief of planned batches (skips those already built)."""
    for name in batches:
        out = OUT / name
        if (out / "brief.md").exists() and not force:
            continue
        build_brief(out, json.loads((out / "plan.json").read_text()))


def fetch_with_retry(wiki, title: str, tries: int = 4):
    """wiki.fetch_page, retried on network errors; None if it keeps failing."""
    import time

    import requests

    for attempt in range(tries):
        try:
            return wiki.fetch_page(title)
        except (requests.RequestException, ValueError) as exc:
            print(f"fetch {title!r} failed ({exc.__class__.__name__}); retry {attempt + 1}", file=sys.stderr)
            time.sleep(15 * (attempt + 1))
    return None


def build_brief(out: Path, picked: list[dict]) -> None:
    from pipeline.campaign import wiki

    name = out.name
    out.mkdir(parents=True, exist_ok=True)
    titles = wiki_titles([r["qid"] for r in picked if r["qid"]])
    with psycopg.connect(dsn(), row_factory=dict_row) as conn:
        facts = entity_facts(conn, [r["id"] for r in picked])

    lines = [f"# Writer brief {name}", "",
             f"{len(picked)} entities. For each: the atlas's facts, its current text, its top relationships, and the "
             "English Wikipedia article (found by Wikidata Q-id). Write only from this brief.", ""]
    manifest = []
    for i, r in enumerate(picked, 1):
        f = facts.get(r["id"], {})
        title = titles.get(r["qid"] or "")
        article = ""
        if title:
            page = fetch_with_retry(wiki, title)
            article = article_text(page.text) if page and page.title else ""
        differs = title_differs(r["name"], title)
        has_desc = int(f.get("desc_len") or 0) > 0
        manifest.append({"id": r["id"], "name": r["name"], "qid": r["qid"], "type": r["type"],
                         "start_year": r["start_year"], "end_year": r["end_year"], "band": int(r["band"]),
                         "wiki": title, "wiki_chars": len(article), "title_differs": differs,
                         "had_description": has_desc})
        lines += [
            f"## {i}. {r['name']}",
            "",
            f"- id: {r['id']}",
            f"- type: {r['type']} · dates: {year(r['start_year'])} to {year(r['end_year'])} · place: {f.get('place') or '—'} · Q-id: {r['qid'] or '—'}",
            f"- current summary: {f.get('summary') or '—'}",
            f"- current significance: {f.get('significance') or '—'}",
            ("- has a description already: **do not write one** (leave `description` empty)"
             if has_desc else "- description: none yet"),
            "- atlas relationships (year | the link, read left to right | text):",
        ]
        for rel in f.get("rels", []):
            span = year(rel["start_year"]) + ("" if rel["end_year"] in (None, rel["start_year"]) else f"–{year(rel['end_year'])}")
            link = f"{r['name']} {rel['type']} {rel['other']}" if rel["outgoing"] else f"{rel['other']} {rel['type']} {r['name']}"
            lines.append(f"  - {span if rel['start_year'] is not None else 'undated'} | {link} | {rel['description'] or ''}")
        lines += ["", f"### Wikipedia: {title or '(no English article)'}", ""]
        if differs:
            lines += [f"⚠ The article's title differs from the entity's name. Check that it is about **{r['name']}** "
                      "itself; use only what applies to it, and add a note if the article is about something else.", ""]
        lines += [article or "(none)", ""]
    # manifest first, brief last and atomically: a brief on disk is always complete
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False))
    tmp = out / "brief.md.tmp"
    tmp.write_text("\n".join(lines) + "\n")
    tmp.replace(out / "brief.md")
    with_wiki = sum(1 for m in manifest if m["wiki_chars"])
    click.echo(f"{out}: {len(picked)} entities ({with_wiki} with a Wikipedia article), "
               f"brief {len((out / 'brief.md').read_text()) // 1000}k chars", err=False)


def batches_of(prefix: str) -> list[str]:
    f = OUT / f"{prefix}.batches"
    return f.read_text().split() if f.exists() else [prefix]


def stage_of(name: str) -> str:
    out = OUT / name
    if (out / "review.jsonl").exists():
        return "checked"
    if (out / "texts.jsonl").exists():
        return "written"
    if (out / "brief.md").exists():
        return "briefed"
    return "planned"


@cli.command("status")
@click.argument("prefixes", nargs=-1, required=True)
def status_cmd(prefixes: tuple[str, ...]) -> None:
    """Batches per stage (planned, briefed, written, checked, loaded) for each prefix."""
    for prefix in prefixes:
        names = batches_of(prefix)
        stages = Counter(stage_of(n) for n in names)
        loaded = sum(1 for n in names if (_REPO_ROOT / "api/storage/app/entity-texts" / n / "texts.jsonl").exists()
                     or (_REPO_ROOT / "api/storage/app/relationship-texts" / n / "texts.jsonl").exists())
        click.echo(f"{prefix}: {len(names)} batches · " + ", ".join(f"{k} {stages[k]}" for k in
                   ("planned", "briefed", "written", "checked")) + f" · staged {loaded}")


@cli.command("stage")
@click.argument("prefixes", nargs=-1, required=True)
@click.option("--unchecked", is_flag=True,
              help="Also stage written batches no fact-checker has reviewed (writer-only waves; `check` must still pass).")
def stage_cmd(prefixes: tuple[str, ...], unchecked: bool) -> None:
    """Copy every checked batch (review.jsonl present, `check` OK) into
    api/storage/app/entity-texts/<batch>/ for `php artisan entity-texts:load`."""
    import shutil
    import subprocess

    copied = skipped = 0
    for prefix in prefixes:
        for n in batches_of(prefix):
            rels = (OUT / n / "rels-plan.json").exists()
            leads = (OUT / n / "leads-plan.json").exists()  # summary-only batches: checked by leads-check alone
            if stage_of(n) != "checked" and not ((leads or unchecked) and stage_of(n) == "written"):
                continue
            staged = _REPO_ROOT / ("api/storage/app/relationship-texts" if rels else "api/storage/app/entity-texts")
            cmd = "rels-check" if rels else "leads-check" if leads else "check"
            ok = subprocess.run([sys.executable, "-m", "pipeline.writer", cmd, n],
                                cwd=_REPO_ROOT, capture_output=True, text=True).returncode == 0
            if not ok:
                skipped += 1
                click.echo(f"not staged (check fails): {n}")
                continue
            (staged / n).mkdir(parents=True, exist_ok=True)
            shutil.copyfile(OUT / n / "texts.jsonl", staged / n / "texts.jsonl")
            copied += 1
    click.echo(f"staged {copied} batches ({skipped} failing check) -> api/storage/app/{{entity,relationship}}-texts/")


@cli.command("notes")
@click.argument("prefixes", nargs=-1, required=True)
@click.option("--out", "out_path", default=None)
def notes_cmd(prefixes: tuple[str, ...], out_path: str | None) -> None:
    """Collect the writers' notes (source conflicts, article mismatches) into a TSV."""
    rows = []
    for prefix in prefixes:
        for n in batches_of(prefix):
            mpath, tpath = OUT / n / "manifest.json", OUT / n / "texts.jsonl"
            if not (mpath.exists() and tpath.exists()):
                continue
            man = {m["id"]: m for m in json.loads(mpath.read_text())}
            for line in tpath.read_text().splitlines():
                if not line.strip():
                    continue
                d = json.loads(line)
                note = (d.get("note") or "").strip() if isinstance(d.get("note"), str) else ""
                m = man.get(d.get("id"))
                if note and m and note.lower() not in ("thin sources",):
                    rows.append([n, m["id"], m["name"], m["type"], m["qid"] or "", m["start_year"] or "",
                                 m["end_year"] or "", m["wiki"] or "", note.replace("\t", " ").replace("\n", " ")])
    path = Path(out_path) if out_path else OUT / f"notes-{dt.date.today():%Y%m%d}.tsv"
    with path.open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["batch", "id", "name", "type", "qid", "start_year", "end_year", "wiki", "note"])
        w.writerows(rows)
    click.echo(f"{len(rows)} notes -> {path}")


@cli.command("check")
@click.argument("batch")
@click.option("--file", "fname", default="texts.jsonl", show_default=True)
def check_cmd(batch: str, fname: str) -> None:
    """Validate a batch's texts.jsonl against its manifest (exit 1 on errors)."""
    out = OUT / batch
    manifest = {m["id"]: m for m in json.loads((out / "manifest.json").read_text())}
    sources = brief_sections((out / "brief.md").read_text())
    errors: list[str] = []
    warnings: list[str] = []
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
        for k in ("summary", "significance", "description"):
            if k in d and not isinstance(d[k], str):
                errors.append(f"{m['name']}: {k} must be a string (use \"\" for none), not {d[k]!r}")
        s, sig, desc = ((d.get(k) if isinstance(d.get(k), str) else "").strip() for k in ("summary", "significance", "description"))
        if d.get("skip"):
            warnings.append(f"{m['name']}: skipped ({d.get('note') or 'no reason'})")
            continue
        if not (SUMMARY_MIN <= len(s) <= SUMMARY_MAX):
            errors.append(f"{m['name']}: summary {len(s)} chars (want {SUMMARY_MIN}–{SUMMARY_MAX})")
        if sig and len(sig) > SIG_MAX:
            errors.append(f"{m['name']}: significance {len(sig)} chars (max {SIG_MAX})")
        paras = [p for p in desc.split("\n\n") if p.strip()]
        if desc and not (DESC_MIN <= len(desc) <= DESC_MAX):
            errors.append(f"{m['name']}: description {len(desc)} chars (want {DESC_MIN}–{DESC_MAX})")
        if desc and not (2 <= len(paras) <= 6):
            errors.append(f"{m['name']}: description has {len(paras)} paragraphs (want 2–6)")
        for label, text in (("summary", s), ("significance", sig), ("description", desc)):
            if _META.search(text):
                errors.append(f"{m['name']}: {label} talks about its sources ({_META.search(text).group(0)!r}); conflicts go in `note`")
            if _IPA.search(text) or re.search(r"^\s*[#*-] ", text, re.M):
                errors.append(f"{m['name']}: {label} has IPA, a heading or a list")
        lost = lost_accents(sources.get(d["id"], m["name"]), " ".join((s, sig, desc)))
        if lost:
            errors.append(f"{m['name']}: accents dropped ({', '.join(lost[:4])}); spell names as the brief does")
        bad_numbers = numbers_not_in(sources.get(d["id"], ""), " ".join((s, sig, desc)))
        if bad_numbers:
            errors.append(f"{m['name']}: numbers not in the brief: {', '.join(bad_numbers[:6])}; remove them or use the "
                          "brief's own figures (a duration you computed can be said with its two years instead)")
        if m["had_description"] and desc:
            errors.append(f"{m['name']}: already has a description; leave `description` empty")
        if not m["wiki_chars"] and desc:
            warnings.append(f"{m['name']}: description written without a Wikipedia article; check it is grounded in the atlas facts")
    for i, m in manifest.items():
        if i not in seen:
            errors.append(f"{m['name']}: missing from {fname}")
    for e in errors:
        click.echo(f"ERROR   {e}")
    for w in warnings:
        click.echo(f"warning {w}")
    click.echo("OK" if not errors else f"{len(errors)} errors")
    if errors:
        raise SystemExit(1)


from pipeline.writer import leads as _leads  # noqa: E402
from pipeline.writer import corrections as _corrections  # noqa: E402
from pipeline.writer import rels as _rels  # noqa: E402

_rels.register(cli)
_corrections.register(cli)
_leads.register(cli)

if __name__ == "__main__":
    cli()
