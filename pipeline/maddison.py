"""Country GDP per person and population from the Maddison Project Database.

Reads the MPD workbook (`mpd2023_web.xlsx`, CC BY 4.0, from the dataset's DOI
https://doi.org/10.34894/INZBF2), maps each country code to its Wikidata item
(P298 ISO 3166-1 alpha-3; former states by hand, checked against Wikidata), and
writes `api/database/data/economy/maddison-2023.json`, which
`php artisan economy:sync` loads into `economic_series` and
`economic_series_sources`. Design: docs/superpowers/specs/2026-12-01-country-economy-series-design.md.

    python -m pipeline.maddison build --xlsx <path to mpd2023_web.xlsx>

The workbook is read with the standard library only (an xlsx is a zip of XML).
GDP per person is in 2011 international dollars; population, given in
thousands, is stored in people. The MPD citation policy asks that a chart cite
each country's original papers: they come from the *Sources* and *Maddison
original sources* sheets.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import logging
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterator

_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

logger = logging.getLogger(__name__)

OUT = _REPO_ROOT / "api" / "database" / "data" / "economy" / "maddison-2023.json"
QLEVER = "https://qlever.dev/api/wikidata"
SOURCE = {
    "key": "maddison-2023",
    "name": "Maddison Project Database 2023",
    "licence": "CC BY 4.0",
    "licence_url": "https://creativecommons.org/licenses/by/4.0/",
    "citation": (
        "Bolt, Jutta and Jan Luiten van Zanden (2024), \"Maddison style estimates of the evolution of the "
        "world economy: A new 2023 update\", Journal of Economic Surveys, 1–41. DOI: 10.1111/joes.12618"
    ),
    "url": "https://doi.org/10.34894/INZBF2",
    "gdp_unit": "2011 international dollars",
}
# Former states have no current ISO 3166-1 code in Wikidata: their items, by
# hand, checked by label at build time.
FORMER = {"CSK": ("Q33946", "Czechoslovakia"), "SUN": ("Q15180", "Soviet Union"), "YUG": ("Q83286", "Socialist Federal Republic of Yugoslavia")}
TERRITORY = {code: f"the territory of the former {name}" for code, (_, name) in FORMER.items()}
# Codes two Wikidata items carry: the one the series attaches to. PSE is the
# West Bank and Gaza; the atlas holds that as the State of Palestine (Q219060),
# and the Economy section names the territory (TERRITORY below).
CHOSEN = {"PSE": ("Q219060", "Palestine")}
TERRITORY["PSE"] = "the West Bank and the Gaza Strip"

_NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
       "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}


# ---------------------------------------------------------------- xlsx

def _col(ref: str) -> int:
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group(0):  # type: ignore[union-attr]
        n = n * 26 + (ord(ch) - 64)
    return n - 1


class Workbook:
    def __init__(self, path: Path) -> None:
        self.zip = zipfile.ZipFile(path)
        self.shared: list[str] = []
        if "xl/sharedStrings.xml" in self.zip.namelist():
            for si in ET.fromstring(self.zip.read("xl/sharedStrings.xml")).findall("m:si", _NS):
                self.shared.append("".join(t.text or "" for t in si.iter(f"{{{_NS['m']}}}t")))
        wb = ET.fromstring(self.zip.read("xl/workbook.xml"))
        rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(self.zip.read("xl/_rels/workbook.xml.rels"))}
        self.sheets = {}
        for s in wb.find("m:sheets", _NS):  # type: ignore[union-attr]
            target = rels[s.get(f"{{{_NS['r']}}}id")].lstrip("/")
            self.sheets[s.get("name")] = target if target.startswith("xl/") else "xl/" + target

    def rows(self, sheet: str) -> Iterator[list[str | None]]:
        for row in ET.fromstring(self.zip.read(self.sheets[sheet])).iter(f"{{{_NS['m']}}}row"):
            cells: dict[int, str] = {}
            for c in row.findall("m:c", _NS):
                v, t = c.find("m:v", _NS), c.get("t")
                if t == "inlineStr":
                    cells[_col(c.get("r"))] = "".join(x.text or "" for x in c.iter(f"{{{_NS['m']}}}t"))
                elif v is not None and v.text is not None:
                    cells[_col(c.get("r"))] = self.shared[int(v.text)] if t == "s" else v.text
            yield [cells.get(i) for i in range(max(cells) + 1)] if cells else []


def _clean(text: str | None) -> str:
    return re.sub(r"\s+", " ", (text or "")).strip()


def read_sources(wb: Workbook, sheet: str) -> tuple[list[str], dict[str, list[dict[str, str]]]]:
    """(notes before the table, {code: [{period, text}]}) from a sources sheet:
    a country row (code, name) followed by (blank, period, source) rows."""
    notes: list[str] = []
    by_code: dict[str, list[dict[str, str]]] = defaultdict(list)
    code = None
    in_table = False
    for r in wb.rows(sheet):
        cells = [_clean(x) for x in r]
        if not any(cells):
            continue
        if not in_table:
            if cells[:3] == ["ISO code", "Country", "Source"]:
                in_table = True
            elif cells[0]:
                notes.append(cells[0])
            continue
        first = cells[0] if cells else ""
        if first and re.fullmatch(r"[A-Z]{3}", first):
            code = first
            rest = [x for x in cells[2:] if x]
            if rest:  # a country row that carries its source on the same line
                by_code[code].append({"period": "", "text": " ".join(rest)})
            continue
        if code is None:
            continue
        period = cells[1] if len(cells) > 1 else ""
        text = " ".join(x for x in cells[2:] if x)
        if text:
            by_code[code].append({"period": period, "text": text})
        elif period:  # a source written in the period column
            by_code[code].append({"period": "", "text": period})
    return notes, by_code


def _country_names(wb: Workbook, sheet: str) -> Iterator[tuple[str, str]]:
    """(code, country name) of each country row of a sources sheet."""
    for r in wb.rows(sheet):
        cells = [_clean(x) for x in r]
        if len(cells) > 1 and re.fullmatch(r"[A-Z]{3}", cells[0] or "") and cells[1]:
            yield cells[0], cells[1]


def read_series(wb: Workbook) -> tuple[dict[str, dict[str, Any]], int]:
    countries: dict[str, dict[str, Any]] = {}
    rows = wb.rows("Full data")
    header = [_clean(x) for x in next(rows)]
    if header[:6] != ["countrycode", "country", "region", "year", "gdppc", "pop"]:
        raise SystemExit(f"unexpected 'Full data' header {header}")
    n = 0
    for r in rows:
        r = (r + [None] * 6)[:6]
        code, name, region, year, gdppc, pop = r
        if not code or year is None:
            continue
        c = countries.setdefault(code, {"name": _clean(name), "region": _clean(region), "gdppc": [], "pop": []})
        y = int(float(year))
        if gdppc not in (None, ""):
            c["gdppc"].append([y, round(float(gdppc))])
            n += 1
        if pop not in (None, ""):
            c["pop"].append([y, round(float(pop) * 1000)])
            n += 1
    return countries, n


# ---------------------------------------------------------------- wikidata

def iso_qids(codes: list[str]) -> dict[str, str]:
    from pipeline.bulk.wdqs import Client, qid_of, value

    client = Client(min_interval=2.0, timeout=120.0, endpoint=QLEVER)
    vals = " ".join(f'"{c}"' for c in codes)
    found: dict[str, set[str]] = defaultdict(set)
    for b in client.sparql(f"SELECT ?item ?code WHERE {{ VALUES ?code {{ {vals} }} ?item wdt:P298 ?code . }}"):
        found[value(b, "code")].add(qid_of(value(b, "item")))
    out = {}
    for code in codes:
        items = found.get(code, set())
        if len(items) == 1:
            out[code] = next(iter(items))
        elif items:
            logger.warning("%s: %d Wikidata items carry it (%s); skipped", code, len(items), sorted(items))
    labels = {qid_of(value(b, "i")): value(b, "l") for b in client.sparql(
        "SELECT ?i ?l WHERE { VALUES ?i { %s } ?i rdfs:label ?l FILTER(LANG(?l) = 'en') }"
        % " ".join(f"wd:{q}" for q, _ in [*FORMER.values(), *CHOSEN.values()]))}
    for code, (qid, label) in [*FORMER.items(), *CHOSEN.items()]:
        if code in codes and code not in out:
            if labels.get(qid) != label:
                raise SystemExit(f"{code}: {qid} is labelled {labels.get(qid)!r}, expected {label!r}")
            out[code] = qid
    return out


# ---------------------------------------------------------------- build

def cmd_build(args: argparse.Namespace) -> int:
    path = Path(args.xlsx)
    wb = Workbook(path)
    countries, n = read_series(wb)
    notes, sources = read_sources(wb, "Sources")
    _, original = read_sources(wb, "Maddison original sources")
    # The original-sources sheet keeps Maddison's own codes for a few countries
    # (DEN for Denmark): match those to the series by country name.
    by_name = {c["name"]: code for code, c in countries.items()}
    names = dict(_country_names(wb, "Maddison original sources"))
    for code in [c for c in original if c not in countries]:
        if names.get(code) in by_name:
            original[by_name[names[code]]] = original.pop(code)
        else:
            logger.warning("original sources for %s (%s): no such country in the series", code, names.get(code))
    qids = iso_qids(sorted(countries))
    out_countries = {}
    for code, c in sorted(countries.items()):
        if not c["gdppc"] and not c["pop"]:
            continue
        out_countries[code] = {
            "name": c["name"],
            "region": c["region"],
            "qid": qids.get(code),
            "territory": TERRITORY.get(code, "present-day borders"),
            "gdppc": c["gdppc"],
            "pop": c["pop"],
            "sources": sources.get(code, []),
            "original_sources": original.get(code, []),
        }
    doc = {
        "source": {**SOURCE, "file": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                   "general_sources": [x for x in notes if not x.lower().startswith("list of sources")]},
        "countries": out_countries,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")) + "\n")
    no_qid = [k for k, v in out_countries.items() if not v["qid"]]
    no_src = [k for k, v in out_countries.items() if not v["sources"] and not v["original_sources"]]
    logger.info("%s: %d countries, %d values, %d without a QID %s, %d without sources %s (%.0f KB)",
                OUT, len(out_countries), n, len(no_qid), no_qid, len(no_src), no_src, OUT.stat().st_size / 1024)
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--xlsx", required=True)
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    return {"build": cmd_build}[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
