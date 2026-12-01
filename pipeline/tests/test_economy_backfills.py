"""pipeline.route_paths geometry, pipeline.backfill_currencies statements and
pipeline.maddison workbook reading (no network, no database)."""
from __future__ import annotations

import io
import zipfile

import pytest

from pipeline.backfill_currencies import dated, parse_statements
from pipeline.maddison import Workbook, read_series, read_sources
from pipeline.route_paths import central_point, multiline_wkt, split_antimeridian

WD = "http://www.wikidata.org/entity/"


def b(**kw: str) -> dict:
    return {k: {"value": v} for k, v in kw.items()}


# ---------------------------------------------------------------- routes

def test_split_antimeridian_cuts_a_pacific_crossing_into_two_parts():
    parts = split_antimeridian([[170.0, 10.0], [-170.0, 20.0]])
    assert len(parts) == 2
    assert parts[0] == [[170.0, 10.0], [180.0, 15.0]]
    assert parts[1] == [[-180.0, 15.0], [-170.0, 20.0]]


def test_split_antimeridian_leaves_an_ordinary_line_whole():
    line = [[10.0, 40.0], [20.0, 41.0], [30.0, 41.0]]
    assert split_antimeridian(line) == [line]


def test_central_point_is_a_vertex_near_the_middle_of_all_lines():
    west = [[0.0, 0.0], [10.0, 0.0], [20.0, 0.0]]
    east = [[20.0, 0.0], [40.0, 0.0]]
    assert central_point([west, east]) == [20.0, 0.0]


def test_central_point_across_the_date_line_stays_in_the_pacific():
    point = central_point([[[170.0, 0.0], [179.0, 0.0], [-179.0, 0.0], [-170.0, 0.0]]])
    assert abs(point[0]) > 170


def test_multiline_wkt():
    assert multiline_wkt([[[1, 2], [3, 4]], [[5, 6], [7, 8]]]) == "MULTILINESTRING((1 2, 3 4), (5 6, 7 8))"


# ---------------------------------------------------------------- currencies

def test_dated_keeps_year_precision_or_finer_and_converts_bce():
    assert dated("+1868-01-01T00:00:00Z", "9") == 1868
    assert dated("-0043-01-01T00:00:00Z", "11") == -44
    assert dated("+1800-01-01T00:00:00Z", "7") is None  # century precision
    assert dated(None, None) is None


def test_parse_statements_drops_deprecated_and_unknown_values_and_dedups():
    rows = [
        b(s=WD + "Q38", c=WD + "Q4916", rank="http://wikiba.se/ontology#NormalRank",
          start="+2002-01-01T00:00:00Z", startPrec="11"),
        b(s=WD + "Q38", c=WD + "Q4916", rank="http://wikiba.se/ontology#NormalRank",
          start="+2002-01-01T00:00:00Z", startPrec="11"),
        b(s=WD + "Q38", c=WD + "Q204992", rank="http://wikiba.se/ontology#DeprecatedRank"),
        b(s=WD + "Q38", c="http://www.wikidata.org/.well-known/genid/abc", rank="http://wikiba.se/ontology#NormalRank"),
    ]
    assert parse_statements(rows) == [{"state": "Q38", "currency": "Q4916", "start": 2002, "end": None}]


# ---------------------------------------------------------------- maddison

def _xlsx(sheets: dict[str, list[list[str | float | None]]]) -> io.BytesIO:
    """A minimal workbook with inline strings."""
    buf = io.BytesIO()
    ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
    rns = 'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    with zipfile.ZipFile(buf, "w") as z:
        entries = "".join(f'<sheet name="{n}" sheetId="{i + 1}" r:id="rId{i + 1}"/>' for i, n in enumerate(sheets))
        z.writestr("xl/workbook.xml", f"<workbook {ns} {rns}><sheets>{entries}</sheets></workbook>")
        rels = "".join(
            f'<Relationship Id="rId{i + 1}" Target="worksheets/sheet{i + 1}.xml"/>' for i in range(len(sheets))
        )
        z.writestr("xl/_rels/workbook.xml.rels",
                   f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{rels}</Relationships>')
        for i, rows in enumerate(sheets.values()):
            body = ""
            for r, row in enumerate(rows, start=1):
                cells = ""
                for c, v in enumerate(row):
                    if v is None:
                        continue
                    ref = f"{chr(65 + c)}{r}"
                    if isinstance(v, str):
                        cells += f'<c r="{ref}" t="inlineStr"><is><t>{v}</t></is></c>'
                    else:
                        cells += f'<c r="{ref}"><v>{v}</v></c>'
                body += f'<row r="{r}">{cells}</row>'
            z.writestr(f"xl/worksheets/sheet{i + 1}.xml", f"<worksheet {ns}><sheetData>{body}</sheetData></worksheet>")
    buf.seek(0)
    return buf


@pytest.fixture()
def workbook(tmp_path):
    data = _xlsx({
        "Full data": [
            ["countrycode", "country", "region", "year", "gdppc", "pop"],
            ["FRA", "France", "Western Europe", 1, 956, 5000],
            ["FRA", "France", "Western Europe", 730, None, None],
            ["FRA", "France", "Western Europe", 1820, 1809.4, 31250],
        ],
        "Sources": [
            ["List of sources included in the database"],
            ["GDP pc: 2008 - 2022: Total Economy Database"],
            ["ISO code", "Country", "Source"],
            ["FRA", "France"],
            [None, "1", "Scheidel and Friesen (2009)"],
            [None, "1276-1800", "Ridolfi and Nuvolari (2021)"],
        ],
    })
    path = tmp_path / "mpd.xlsx"
    path.write_bytes(data.read())
    return Workbook(path)


def test_read_series_keeps_filled_values_and_counts_people(workbook):
    countries, n = read_series(workbook)
    assert n == 4
    assert countries["FRA"]["gdppc"] == [[1, 956], [1820, 1809]]
    assert countries["FRA"]["pop"] == [[1, 5_000_000], [1820, 31_250_000]]


def test_read_sources_splits_notes_and_per_country_periods(workbook):
    notes, by_code = read_sources(workbook, "Sources")
    assert notes == ["List of sources included in the database", "GDP pc: 2008 - 2022: Total Economy Database"]
    assert by_code["FRA"] == [
        {"period": "1", "text": "Scheidel and Friesen (2009)"},
        {"period": "1276-1800", "text": "Ridolfi and Nuvolari (2021)"},
    ]
