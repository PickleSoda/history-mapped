#!/usr/bin/env python3
"""The map-story fact-check ledger: which story was checked, when, by which run and model.

    scripts/factcheck-ledger.py add <results.json> --run wf_… --model opus --mode fix [--date 2026-11-30]
    scripts/factcheck-ledger.py coverage
    scripts/factcheck-ledger.py unchecked            # stories with no fix-mode check
    scripts/factcheck-ledger.py slugs --checked      # space-separated, for `map-stories:sync --slug …`
    scripts/factcheck-ledger.py delta <slug> …       # reader text now vs HEAD

`results.json` is a list of per-story results ({slug, audit | material, tightening,
removed_claims, verdict}) or a workflow return value holding `results`. `add` measures
each story's reader text (the story JSON's prose and its long description) against
HEAD and flags a story that shrank by more than 15% or lost more than 10 claims:
read those diffs before committing (a checker may cut supported text).

The ledger is pipeline/map_stories/factcheck.tsv, one row per check; the latest row
per story counts. Only `fix` rows make a story "checked".
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
LEDGER = REPO / "pipeline" / "map_stories" / "factcheck.tsv"
STORIES = REPO / "api" / "resources" / "map-stories"
DESCRIPTIONS = REPO / "api" / "resources" / "entity-descriptions"
FIELDS = ["slug", "run", "date", "model", "mode", "verdict", "material", "tightening", "removed_claims",
          "text_delta_pct", "flag", "counts"]
SHRINK_PCT, REMOVED_MAX = -15.0, 10
SKIP = {"sources", "id", "kind", "route_kind", "region_kind", "wikidata", "slug", "schema", "unit", "side", "color", "url"}


def _prose(value: object) -> int:
    if isinstance(value, str):
        return len(value)
    if isinstance(value, list):
        return sum(_prose(v) for v in value)
    if isinstance(value, dict):
        return sum(_prose(v) for k, v in value.items() if k not in SKIP)
    return 0


def _body(md: str | None) -> int:
    if not md:
        return 0
    parts = md.split("---", 2)
    return len(parts[2] if md.startswith("---") and len(parts) == 3 else md)


def _head(path: Path) -> str | None:
    r = subprocess.run(["git", "show", f"HEAD:{path.relative_to(REPO)}"], cwd=REPO, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def reader_chars(slug: str, at_head: bool = False) -> int | None:
    js, md = STORIES / f"{slug}.json", DESCRIPTIONS / f"{slug}.md"
    if at_head:
        doc = _head(js)
        return None if doc is None else _prose(json.loads(doc)) + _body(_head(md))
    if not js.exists():
        return None
    return _prose(json.loads(js.read_text())) + _body(md.read_text() if md.exists() else None)


def delta_pct(slug: str) -> float | None:
    before, after = reader_chars(slug, at_head=True), reader_chars(slug)
    if not before or after is None:
        return None
    return round(100 * (after - before) / before, 1)


def read() -> list[dict]:
    if not LEDGER.exists():
        return []
    return list(csv.DictReader(LEDGER.open(), delimiter="\t"))


def write(rows: list[dict]) -> None:
    with LEDGER.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def _results(path: Path) -> list[dict]:
    data = json.loads(path.read_text())
    if isinstance(data, dict):
        data = data.get("results") or data.get("result", {}).get("results") or []
    out = []
    for r in data:
        if not r:
            continue
        for s in r.get("stories") or [r]:  # a batch result holds several stories
            out.append(s)
    return out


def _row(r: dict, run: str, date: str, model: str, mode: str) -> dict:
    a = r.get("audit") or r
    if isinstance(a.get("material"), dict):
        material = sum(int(v or 0) for v in a["material"].values())
        counts = ",".join(f"{k}={v}" for k, v in a["material"].items())
    else:  # wave 4's schema: one count per category, material and tightening mixed
        keys = ("factual", "unsupported", "attribution", "links", "geometry")
        material = ""
        counts = ",".join(f"{k}={a.get(k)}" for k in keys if a.get(k) is not None)
    removed = a.get("removed_claims", "")
    delta = delta_pct(r["slug"]) if mode == "fix" else None
    flag = "shrank" if delta is not None and delta < SHRINK_PCT else ""
    if isinstance(removed, int) and removed > REMOVED_MAX:
        flag = (flag + " " if flag else "") + "removed"
    return {"slug": r["slug"], "run": run, "date": date, "model": model, "mode": mode, "verdict": a.get("verdict", ""),
            "material": material, "tightening": a.get("tightening", ""), "removed_claims": removed,
            "text_delta_pct": "" if delta is None else delta, "flag": flag, "counts": counts}


def latest(rows: list[dict], mode: str | None = "fix") -> dict[str, dict]:
    out: dict[str, dict] = {}
    for r in rows:
        if mode is None or r["mode"] == mode:
            out[r["slug"]] = r
    return out


def all_slugs() -> list[str]:
    return sorted(p.stem for p in STORIES.glob("*.json") if not p.name.startswith("."))


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("results", type=Path)
    a.add_argument("--run", required=True)
    a.add_argument("--model", required=True)
    a.add_argument("--mode", choices=("fix", "report"), required=True)
    a.add_argument("--date", default=dt.date.today().isoformat())
    sub.add_parser("coverage")
    sub.add_parser("unchecked")
    s = sub.add_parser("slugs")
    s.add_argument("--checked", action="store_true", required=True)
    d = sub.add_parser("delta")
    d.add_argument("slugs", nargs="+")
    args = ap.parse_args(argv)

    rows = read()
    if args.cmd == "add":
        new = [_row(r, args.run, args.date, args.model, args.mode) for r in _results(args.results)]
        write(rows + new)
        for r in new:
            if r["flag"]:
                print(f"FLAG {r['slug']}: {r['flag']} (text {r['text_delta_pct']}%, removed {r['removed_claims']})")
        print(f"added {len(new)} rows ({sum(1 for r in new if r['flag'])} flagged)")
    elif args.cmd == "coverage":
        checked = latest(rows)
        slugs = all_slugs()
        print(f"{sum(1 for s in slugs if s in checked)} of {len(slugs)} stories checked; "
              f"{len(latest(rows, 'report'))} with a report-only check")
    elif args.cmd == "unchecked":
        checked = latest(rows)
        print("\n".join(s for s in all_slugs() if s not in checked))
    elif args.cmd == "slugs":
        checked = latest(rows)
        print(" ".join(s for s in all_slugs() if s in checked))
    elif args.cmd == "delta":
        for slug in args.slugs:
            print(f"{slug}: {reader_chars(slug, True)} -> {reader_chars(slug)} chars ({delta_pct(slug)}%)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
