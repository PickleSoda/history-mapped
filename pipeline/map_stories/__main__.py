"""Map-story CLI. `cheatsheet` prints everything an author needs on one screen.

    python -m pipeline.map_stories cheatsheet
    python -m pipeline.map_stories research "Battle of Waterloo" [--section Hougoumont …] [--qids Q131691 …]
    python -m pipeline.map_stories places "Hougoumont" "La Haye Sainte" --near 4.412,50.678 [--elevation]
    python -m pipeline.map_stories build battle_of_cannae          # run stories/battle_of_cannae.py, check, write JSON
    python -m pipeline.map_stories build --all
    python -m pipeline.map_stories build battle_of_cannae --force  # overwrite a file edited outside the builder
    python -m pipeline.map_stories check api/resources/map-stories/battle-of-cannae.json [--verbose | --json]
    python -m pipeline.map_stories preview <story.json> [--step ID | --all-steps]
    python -m pipeline.map_stories queue --limit 200
"""

from __future__ import annotations

import fcntl
import hashlib
import importlib
import json
import re
import sys
from pathlib import Path

import click

from pipeline.map_stories.lint import Issue, lint
from pipeline.map_stories.validate import validate

REPO = Path(__file__).resolve().parents[2]
STORIES = Path(__file__).resolve().parent / "stories"
OUT = REPO / "api" / "resources" / "map-stories"
#: Committed sidecar: file name → sha1 of what the builder last wrote there. A
#: file whose bytes match neither it nor the new build was edited outside the
#: builder (in the admin, by the AI agent, then `map-stories:export`ed).
HASHES = OUT / ".build-hashes.json"
MAX_LINES = 20
_STEP_MSG = re.compile(r"^step '([^']*)'[.:]?\s*(.*)$")


# ── reporting ─────────────────────────────────────────────────────────────


def analyse(doc: dict) -> dict:
    """Validation plus (when the document is structurally sound) lint."""
    rep = validate(doc)
    issues: list[Issue] = lint(doc) if rep.ok else []
    return {"ok": rep.ok, "errors": list(rep.errors), "warnings": list(rep.warnings), "lint": issues}


def _by_step(doc: dict, res: dict) -> list[tuple[str, list[str]]]:
    """Warnings and lint issues grouped by step id, in story order ('story' first)."""
    groups: dict[str, list[str]] = {}
    for w in res["warnings"]:
        m = _STEP_MSG.match(w)
        sid, msg = (m.group(1), m.group(2)) if m else ("story", w)
        groups.setdefault(sid, []).append(msg)
    for i in res["lint"]:
        groups.setdefault(i.step or "story", []).append(f"{i.code}: {i.msg}")
    order = ["story"] + [str(s.get("id")) for s in doc.get("steps", []) if isinstance(s, dict)]
    return sorted(groups.items(), key=lambda kv: order.index(kv[0]) if kv[0] in order else len(order))


def report_lines(name: str, doc: dict, res: dict, verbose: bool = False, max_lines: int = MAX_LINES) -> list[str]:
    steps = doc.get("steps") if isinstance(doc, dict) else None
    n_steps = len(steps) if isinstance(steps, list) else 0
    n_units = len(doc.get("units") or []) if isinstance(doc, dict) else 0
    head = (
        f"{name}: {'ok' if res['ok'] else 'FAILED'} — {len(res['errors'])} errors, {len(res['warnings'])} warnings, "
        f"{len(res['lint'])} lint ({n_steps} steps, {n_units} units)"
    )
    lines = [head] + [f"  ERROR {e}" for e in res["errors"]]
    for sid, msgs in _by_step(doc, res):
        if verbose:
            lines += [f"  [{sid}] {m}" for m in msgs]
        else:
            joined = " · ".join(msgs)
            lines.append(f"  [{sid}] {joined if len(joined) <= 230 else joined[:220] + f' … (+{len(msgs)} in all)'}")
    if not verbose and max_lines <= 1:
        more = len(lines) - 1
        return [head + (f" — {more} issue line(s): check this file alone" if more else "")]
    if not verbose and len(lines) > max_lines:
        cut = len(lines) - (max_lines - 1)
        lines = lines[: max_lines - 1] + [f"  … {cut} more lines (--verbose shows everything)"]
    return lines


def report_json(name: str, res: dict) -> dict:
    return {
        "file": name,
        "ok": res["ok"],
        "errors": res["errors"],
        "warnings": res["warnings"],
        "lint": [{"step": i.step, "code": i.code, "msg": i.msg} for i in res["lint"]],
    }


def _rel(p: Path) -> str:
    try:
        return str(p.resolve().relative_to(REPO))
    except ValueError:
        return str(p)


# ── builder protection ────────────────────────────────────────────────────


def story_files(directory: Path | None = None) -> list[Path]:
    """The story JSON files (pathlib's glob also matches dotfiles: skip the sidecar)."""
    return sorted(p for p in (directory or OUT).glob("*.json") if not p.name.startswith("."))


def encode(doc: dict) -> str:
    """The file content: what `map-stories:export` writes too (api MapStoryFile)."""
    return json.dumps(doc, ensure_ascii=False, indent=1) + "\n"


def sha1(data: bytes) -> str:
    return hashlib.sha1(data).hexdigest()


def load_hashes() -> dict[str, str]:
    try:
        data = json.loads(HASHES.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    return {k: v for k, v in data.items() if isinstance(k, str) and isinstance(v, str)} if isinstance(data, dict) else {}


def save_hashes(hashes: dict[str, str]) -> None:
    HASHES.write_text(json.dumps(dict(sorted(hashes.items())), indent=1) + "\n")


def record_hash(name: str, digest: str) -> None:
    """Set one sidecar entry. Re-reads the file under a lock so builds running
    in parallel (one per author agent) don't drop each other's entries."""
    HASHES.parent.mkdir(parents=True, exist_ok=True)
    with open(HASHES, "a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        hashes = load_hashes()
        hashes[name] = digest
        save_hashes(hashes)


def edited_outside(target: Path, content: str, hashes: dict[str, str]) -> bool:
    """Whether `target` holds something the builder did not write last (and
    the new build would change it): a hand edit or an admin/AI export."""
    if not target.exists():
        return False
    on_disk = target.read_bytes()
    return on_disk != content.encode() and sha1(on_disk) != hashes.get(target.name)


# ── commands ──────────────────────────────────────────────────────────────


@click.group()
def cli() -> None:
    """Research, build, check and preview map stories (start with `cheatsheet`)."""


@cli.command()
@click.option("--wide", is_flag=True, help="The sheet for wide stories (war, voyage, trade, migration, spread): a worked skeleton.")
def cheatsheet(wide: bool) -> None:
    """Print the vocabulary, helper signatures, builder skeleton and commands (<150 lines)."""
    from pipeline.map_stories.cheatsheet import render, render_wide

    click.echo(render_wide() if wide else render())


@cli.command()
@click.argument("modules", nargs=-1)
@click.option("--all", "build_all", is_flag=True, help="Build every story module.")
@click.option("--verbose", is_flag=True, help="Print every issue.")
@click.option("--force", is_flag=True, help="Overwrite a JSON file that was edited outside the builder.")
def build(modules: tuple[str, ...], build_all: bool, verbose: bool, force: bool) -> None:
    """Run story builder modules, check them, and write their JSON to api/resources/map-stories/.

    A file edited outside the builder (exported from the admin, where humans
    and the AI agent edit stories) is not overwritten without --force: port
    those edits into the builder module first."""
    names = sorted(p.stem for p in STORIES.glob("*.py") if not p.stem.startswith("_")) if build_all else list(modules)
    if not names:
        raise click.UsageError("name a builder module or pass --all")
    failed = False
    OUT.mkdir(parents=True, exist_ok=True)
    hashes = load_hashes()
    for name in names:
        mod = importlib.import_module(f"pipeline.map_stories.stories.{Path(name).stem}")
        doc = mod.build()
        res = analyse(doc)
        lines = report_lines(Path(name).stem, doc, res, verbose, MAX_LINES if len(names) == 1 else 1)
        if not res["ok"]:
            failed = True
            click.echo("\n".join(lines))
            continue
        target = OUT / f"{doc['slug']}.json"
        content = encode(doc)
        if not force and edited_outside(target, content, hashes):
            failed = True
            lines.insert(1, f"  REFUSED {_rel(target)}: it was edited outside the builder (exported from the admin?) — "
                            f"port those edits into stories/{Path(name).stem}.py, or pass --force to overwrite them")
            click.echo("\n".join(lines))
            continue
        target.write_text(content)
        record_hash(target.name, sha1(content.encode()))
        lines.insert(1, f"  wrote {_rel(target)}")
        click.echo("\n".join(lines))
    sys.exit(1 if failed else 0)


@cli.command()
@click.argument("files", nargs=-1, type=click.Path(exists=True, path_type=Path))
@click.option("--verbose", is_flag=True, help="Print every issue, one per line.")
@click.option("--json", "as_json", is_flag=True, help="Machine-readable output (for the reviewer).")
@click.option("--strict", is_flag=True, help="Exit 1 on warnings too: the CI gate (MapStoryWarningsTest fails on any).")
def check(files: tuple[Path, ...], verbose: bool, as_json: bool, strict: bool) -> None:
    """Validate and lint story JSON. Exit 1 on errors; with --strict on warnings too (lint never fails)."""
    targets = list(files) or story_files()
    ok, out = True, []
    for f in targets:
        try:
            doc = json.loads(f.read_text())
        except json.JSONDecodeError as e:
            res = {"ok": False, "errors": [f"not JSON: {e}"], "warnings": [], "lint": []}
            doc = {}
        else:
            res = analyse(doc)
        ok = ok and res["ok"] and not (strict and res["warnings"])
        if as_json:
            out.append(report_json(_rel(f), res))
        else:
            # One file: up to 20 lines. Several: a summary line each (failures in full).
            budget = MAX_LINES if len(targets) == 1 or not res["ok"] else 1
            click.echo("\n".join(report_lines(_rel(f), doc, res, verbose, budget)))
    if as_json:
        click.echo(json.dumps(out[0] if len(out) == 1 else out, ensure_ascii=False, indent=1))
    if strict and not ok and not as_json:
        click.echo("STRICT: fails the CI gate (fix every warning, not only errors)")
    sys.exit(0 if ok else 1)


@cli.command()
@click.argument("file", type=click.Path(exists=True, path_type=Path))
@click.option("--step", "step", default=None, help="One step (its id or 1-based number), at 900×600.")
@click.option("--all-steps", is_flag=True, help="Every step at 760×560 (large image; prefer the contact sheet).")
def preview(file: Path, step: str | None, all_steps: bool) -> None:
    """Screenshot the story over a topographic map: a contact sheet of every step by default."""
    from pipeline.map_stories.preview import render, step_index

    doc = json.loads(file.read_text())
    png = render(doc, step_index(doc, step), "all" if all_steps else "contact")
    click.echo(_rel(png))


@cli.command()
@click.argument("file", type=click.Path(exists=True, path_type=Path))
@click.option("--step", default=None, help="Only this step's prose.")
@click.option("--links", "show_links", is_flag=True, help="Check every Q-id against its Wikidata label and class.")
def digest(file: Path, step: str | None, show_links: bool) -> None:
    """A story's prose without coordinates (for review), or a check of its Q-id links."""
    from pipeline.map_stories.digest import link_lines, prose

    doc = json.loads(file.read_text())
    click.echo("\n".join(link_lines(doc) if show_links else prose(doc, step)))


@cli.command(context_settings={"ignore_unknown_options": True, "allow_interspersed_args": False})
@click.argument("args", nargs=-1, type=click.UNPROCESSED)
def research(args: tuple[str, ...]) -> None:
    """Wikipedia/Wikidata facts in small cached pieces.

    \b
    research "<Wikipedia title>"|Qid [--outline] [--section NAME …] [--qids Q1 Q2 …]
             [--lang en] [--max-chars 6000] [--refresh]
    Default: outline (section sizes) + infobox basics with commander/polity Q-ids.
    --section: only those sections ('lead' = intro). --qids: check Q-ids in one batch.
    """
    from pipeline.map_stories.research import run

    opts: dict = {"section": [], "qids": [], "lang": "en", "max-chars": "6000", "outline": False, "refresh": False}
    ref, key = [], None
    for tok in args:
        if tok.startswith("--"):
            name, _, val = tok[2:].partition("=")
            if name in ("outline", "refresh"):
                opts[name], key = True, None
            elif name in opts:
                key = name
                if val:
                    opts[name] = opts[name] + [val] if isinstance(opts[name], list) else val
                    key = name if isinstance(opts[name], list) else None
            else:
                raise click.UsageError(f"unknown option --{name}")
        elif key in ("section", "qids"):
            opts[key].extend(t for t in re.split(r"[\s,]+", tok) if t) if key == "qids" else opts[key].append(tok)
        elif key in ("lang", "max-chars"):
            opts[key], key = tok, None
        else:
            ref.append(tok)
    if not ref and not opts["qids"]:
        raise click.UsageError("give a Wikipedia title or Q-id, or --qids")
    click.echo(run(" ".join(ref), opts["section"], opts["outline"], opts["qids"], opts["lang"], int(opts["max-chars"]), opts["refresh"]))


@cli.command()
@click.argument("ref")
@click.option("--links", multiple=True, help="A linked subject (title or Q-id); repeat, or space-separate.")
@click.option("--auto", type=int, default=30, show_default=True, help="Also list the article's first N links the DB knows (0: none).")
@click.option("--max-chars", type=int, default=9000, show_default=True)
def brief(ref: str, links: tuple[str, ...], auto: int, max_chars: int) -> None:
    """Start here: overview, lead and every linked subject checked (Wikidata + DB) in one call."""
    from pipeline.map_stories.brief import run

    names = [n for chunk in links for n in (re.split(r"\s*;\s*", chunk) if ";" in chunk else [chunk]) if n]
    click.echo(run(ref, names, auto, max_chars))


def _near(value: str | None) -> tuple[float, float] | None:
    if not value:
        return None
    if re.fullmatch(r"Q[1-9]\d*", value.strip()):
        from pipeline.map_stories.net import wd_entities

        coord = (wd_entities([value.strip()]).get(value.strip()) or {}).get("coord")
        if not coord:
            raise click.BadParameter(f"{value} has no P625 coordinates; pass LON,LAT")
        return (coord[0], coord[1])
    try:
        lon, lat = (float(x) for x in value.split(","))
    except ValueError as e:
        raise click.BadParameter("LON,LAT (e.g. 4.412,50.678) or a Q-id") from e
    return (lon, lat)


@cli.command()
@click.argument("names", nargs=-1, required=True)
@click.option("--near", help="LON,LAT or the battle's Q-id: rank and filter matches around it.")
@click.option("--radius-km", type=float, default=15.0, show_default=True)
@click.option("--elevation", is_flag=True, help="Add SRTM ground height at each point.")
@click.option("--geometry", type=click.Choice(["river", "stream", "coast", "lake", "ridge", "hill", "woods", "marsh", "road", "town"]), help="Print the feature's simplified line/outline.")
@click.option("--max-points", type=int, default=40, show_default=True, help="With --geometry: simplify to at most this many points.")
def places(names: tuple[str, ...], near: str | None, radius_km: float, elevation: bool, geometry: str | None, max_points: int) -> None:
    """Coordinates for many place names in one batch (OSM, then Wikidata), cached."""
    from pipeline.map_stories.places import run

    click.echo(run(list(names), _near(near), radius_km, geometry, elevation, max_points))


@cli.command()
@click.option("--limit", type=int, default=200, show_default=True)
@click.option("--kinds", default="battle,siege,naval_battle", show_default=True, help="Story kinds to include (also: campaign, other).")
@click.option("--show", type=int, default=10, show_default=True, help="Rows to print.")
def queue(limit: int, kinds: str, show: int) -> None:
    """Rank battles without a map story into output/map-stories/queue.tsv (reads the DB)."""
    from pipeline.map_stories import queue as q

    rows = q.build(limit, tuple(k.strip() for k in kinds.split(",") if k.strip()))
    click.echo(q.summary(rows, q.QUEUE, show))


@cli.command()
@click.argument("file", required=False, type=click.Path(exists=True, path_type=Path))
@click.option("--chronicle", help="The chronicle's slug (default: the story's own `chronicle`).")
@click.option("--floor", type=float, default=0.3, show_default=True, help="Share of steps that must find an entry.")
@click.option("--all", "all_layers", is_flag=True, help="Every story that is a chronicle layer now.")
@click.option("--json", "as_json", is_flag=True)
def layer(file: Path | None, chronicle: str | None, floor: float, all_layers: bool, as_json: bool) -> None:
    """Key story steps to chronicle entries (no agent): CHRONICLE_ENTRIES and coverage."""
    from pipeline.map_stories import layer as lay

    targets = lay.layered_stories() if all_layers else []
    if file:
        slug = chronicle or (json.loads(file.read_text()).get("chronicle") or {}).get("slug")
        if not slug:
            raise click.UsageError("give --chronicle <slug>")
        targets.append((file, slug))
    if not targets:
        raise click.UsageError("give a story file or --all")
    rows = []
    for path, slug in targets:
        lines, row = lay.report(path, slug, floor)
        rows.append(row)
        if not as_json:
            click.echo("\n".join(lines if len(targets) == 1 else lines[:1]))
    if as_json:
        click.echo(json.dumps(rows[0] if len(rows) == 1 else rows, ensure_ascii=False, indent=1))


@cli.command()
@click.argument("files", nargs=-1, type=click.Path(exists=True, path_type=Path))
@click.option("--all", "all_files", is_flag=True, help="Every committed story.")
@click.option("--no-sources", is_flag=True, help="Skip the number/date check against the cached source articles.")
def hints(files: tuple[Path, ...], all_files: bool, no_sources: bool) -> None:
    """Content leads for the reviewer: anachronisms, side types, step order, clock times, unsourced numbers."""
    from pipeline.map_stories import hints as h

    targets = story_files() if all_files else list(files)
    if not targets:
        raise click.UsageError("give story files or --all")
    for f in targets:
        found = h.hints(f, sources=not no_sources)
        click.echo(f"HINTS {_rel(f)}: {len(found)}")
        for line in found[:25]:
            click.echo("  " + line)
        if len(found) > 25:
            click.echo(f"  … {len(found) - 25} more")


@cli.group()
def catalogue() -> None:
    """Candidate subjects for map stories: enumerate, resolve, merge, summary, emit."""


@catalogue.command("enumerate")
@click.option("--battles", type=int, default=260, show_default=True, help="Top rows of the battle queue to include.")
@click.option("--no-occupations", is_flag=True, help="Skip the Wikidata occupation listing (explorers, pirates, outlaws…).")
def catalogue_enumerate(battles: int, no_occupations: bool) -> None:
    """DB entity types (wars, revolts, migrations, cultures…) + the battle queue + occupations → enumerated.tsv."""
    from pipeline.map_stories import catalogue as cat

    rows = cat.from_db() + (cat.from_battles(battles) if battles else []) + ([] if no_occupations else cat.from_occupations())
    out = cat.WORK / "enumerated.tsv"
    cat.write(rows, out)
    click.echo(f"{len(rows)} rows → {_rel(out)}: " + ", ".join(f"{k} {v}" for k, v in sorted(__import__('collections').Counter(r.theme for r in rows).items())))


@catalogue.command("resolve")
@click.argument("titles", type=click.Path(exists=True, path_type=Path))
def catalogue_resolve(titles: Path) -> None:
    """A scout list (TSV: title, kind, theme[, scope, start, end]) → Q-ids → <name>.resolved.tsv."""
    from pipeline.map_stories import catalogue as cat

    rows = cat.resolve_titles(titles)
    out = cat.WORK / f"{titles.stem}.resolved.tsv"
    cat.write(rows, out)
    missing = [r.title for r in rows if not r.qid]
    click.echo(f"{len(rows) - len(missing)}/{len(rows)} resolved → {_rel(out)}" + (f"; no article: {'; '.join(missing[:15])}" if missing else ""))


@catalogue.command("merge")
@click.argument("inputs", nargs=-1, required=True, type=click.Path(exists=True, path_type=Path))
@click.option("--out", "out_path", type=click.Path(path_type=Path), default=None, help="Default: pipeline/map_stories/catalogue.tsv")
def catalogue_merge(inputs: tuple[Path, ...], out_path: Path | None) -> None:
    """Enrich (sitelinks, article size, DB row), drop subjects that have a story, dedupe, tier → catalogue.tsv."""
    from pipeline.map_stories import catalogue as cat

    rows = cat.merge([r for p in inputs for r in cat.read(p)])
    out = out_path or cat.CATALOGUE
    cat.write(rows, out)
    click.echo(f"→ {_rel(out)}\n" + cat.summary(rows))


@catalogue.command("summary")
@click.option("--file", "path", type=click.Path(exists=True, path_type=Path), default=None)
def catalogue_summary(path: Path | None) -> None:
    """Counts by theme and tier, kinds, and the cost at measured rates."""
    from pipeline.map_stories import catalogue as cat

    click.echo(cat.summary(cat.read(path or cat.CATALOGUE)))


@catalogue.command("emit")
@click.option("--theme")
@click.option("--kind")
@click.option("--tier", help="e.g. A or AB")
@click.option("--limit", type=int, default=20, show_default=True)
def catalogue_emit(theme: str | None, kind: str | None, tier: str | None, limit: int) -> None:
    """JSON items (slug, qid, name, kind, span, scope, description) for a workflow's args."""
    from pipeline.map_stories import catalogue as cat

    from pipeline.map_stories.brief import _db

    rows = cat.read(cat.CATALOGUE)
    types = {q: t[0] for q, t in _db([r.qid for r in rows if r.status == "todo" and r.in_db == "y"]).items()}
    click.echo(json.dumps(cat.emit(rows, theme, kind, tier, limit, types), ensure_ascii=False, indent=1))


@catalogue.command("triage-apply")
@click.argument("merged", type=click.Path(exists=True, path_type=Path))
@click.argument("verdicts", nargs=-1, required=True, type=click.Path(exists=True, path_type=Path))
@click.option("--out", "out_path", type=click.Path(path_type=Path), default=None, help="Default: pipeline/map_stories/catalogue.tsv")
def catalogue_triage_apply(merged: Path, verdicts: tuple[Path, ...], out_path: Path | None) -> None:
    """Fold triage verdicts (slug, fit, kind, scope, reason) into a merged catalogue."""
    from pipeline.map_stories import catalogue as cat

    rows, tally = cat.apply_triage(cat.read(merged), list(verdicts))
    out = out_path or cat.CATALOGUE
    cat.write(rows, out)
    click.echo(f"triage: {dict(tally)} → {_rel(out)}\n" + cat.summary(rows))


@catalogue.command("import-slice")
@click.option("--kind", required=True, help="Story kind whose not-in-DB subjects to import (war, migration, trade_route…).")
@click.option("--id", "slice_id", default=None, help="Slice id (default: story-subjects-<kind>).")
def catalogue_import_slice(kind: str, slice_id: str | None) -> None:
    """Write a bulk slice that imports the catalogue's missing subjects of one kind (by explicit Q-ids)."""
    from pipeline.map_stories import catalogue as cat

    sid = slice_id or f"story-subjects-{kind.replace('_', '-')}"
    spec = cat.import_slice(cat.read(cat.CATALOGUE), kind, sid)
    out = REPO / "pipeline" / "bulk" / "slices" / f"{sid}.json"
    out.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n")
    n = spec["where"].count("wd:")
    click.echo(f"{n} Q-ids → {_rel(out)} (entity_type {spec['entity_type']}); then: python -m pipeline.bulk run {sid}")


if __name__ == "__main__":
    cli()
