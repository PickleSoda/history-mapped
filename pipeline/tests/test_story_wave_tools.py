"""Tests for the story-wave tools: the strict gate, layer keying, reviewer
hints, the wide skeleton and the catalogue. No network or DB: lookups are
monkeypatched."""

from __future__ import annotations

import json
from pathlib import Path

from click.testing import CliRunner

from pipeline.map_stories import catalogue as cat
from pipeline.map_stories import cheatsheet, hints, layer
from pipeline.map_stories.__main__ import cli
from pipeline.map_stories.validate import validate


def _skeleton_doc() -> dict:
    ns: dict = {}
    exec(compile(cheatsheet.WIDE_SKELETON, "skeleton", "exec"), ns)  # noqa: S102 - our own constant
    return ns["build"]()


def test_the_wide_skeleton_builds_a_valid_story() -> None:
    report = validate(_skeleton_doc())
    assert report.errors == []


def test_check_strict_fails_on_warnings_only_with_the_flag(tmp_path: Path) -> None:
    path = tmp_path / "s.json"
    path.write_text(json.dumps(_skeleton_doc()))  # placeholder prose: warnings, no errors
    runner = CliRunner()
    assert runner.invoke(cli, ["check", str(path)]).exit_code == 0
    strict = runner.invoke(cli, ["check", "--strict", str(path)])
    assert strict.exit_code == 1
    assert "STRICT" in strict.output


# ── layer ────────────────────────────────────────────────────────────────────


def _steps_and_entries() -> tuple[list[layer.Step], list[layer.Entry]]:
    steps = [
        layer.Step("hispaniola", "", 1518, 1518, set(), None, "Smallpox reaches Hispaniola and kills the Taino"),
        layer.Step("mexico", "", 1520, 1520, set(), None, "Smallpox spreads through Mexico during the siege"),
        layer.Step("chile", "", 1561, 1562, set(), None, "Smallpox in Chile among the Mapuche"),
    ]
    entries = [
        layer.Entry(1, 1518, 1518, "Smallpox was first recorded on Hispaniola in 1518, killing many Taino"),
        layer.Entry(2, 1520, 1520, "Cortes brought horses to the mainland in 1519"),
        layer.Entry(3, 1560, 1560, "Jean Nicot sent tobacco seeds from Lisbon to France"),
        layer.Entry(4, 1576, 1578, "Cocoliztli killed millions in New Spain"),
    ]
    layer._vectorise(steps, entries)
    return steps, entries


def test_layer_needs_a_shared_topic_not_just_the_year() -> None:
    steps, entries = _steps_and_entries()
    keyed = layer.align(steps, entries)
    assert keyed == {"hispaniola": 1}  # horses in 1520 and tobacco in 1560 share years, not topics


def test_layer_counts_specific_shared_qids() -> None:
    steps, entries = _steps_and_entries()
    entries[2].start = entries[2].end = 1561  # same years, no shared words: the Q-id alone decides
    steps[2].qids = {"Q123"}
    entries[2].qids = {"Q123"}
    assert layer.align(steps, entries)["chile"] == 3


# ── hints ────────────────────────────────────────────────────────────────────


def _doc(narratives: list[str], dates: list[dict] | None = None) -> dict:
    dates = dates or [{"year": 1900 + i} for i in range(len(narratives))]
    return {"intro": "", "outcome": "", "steps": [
        {"id": f"s{i}", "title": "", "narrative": n, "date": d, "entities": []} for i, (n, d) in enumerate(zip(narratives, dates))
    ], "sides": []}


def test_unsourced_numbers_dates_and_clocks() -> None:
    source = "About 13,000 men surrendered on 29 April. The attack began at 7:48 a.m."
    doc = _doc(["13 000 men surrendered on 29 April at 07:48.", "8,000 men marched on 4 April at 11:00."])
    out = hints.unsourced(doc, source)
    assert out == ["unsourced  step 's1': 8,000, 11:00, 4 April"]


def test_order_compares_only_the_precision_both_dates_have(monkeypatch) -> None:  # noqa: ANN001
    monkeypatch.setattr(hints, "_db_rows", lambda qids: {})
    year_only = _doc(["a", "b"], [{"year": 1812, "month": 9, "day": 7}, {"year": 1812}])
    assert hints.structural(year_only) == []
    backwards = _doc(["a", "b"], [{"year": 1812, "month": 9}, {"year": 1812, "month": 6}])
    assert hints.structural(backwards) == ["order  step 's1' starts 1812-6, before the step it follows (s0)"]


def test_anachronism_and_side_type(monkeypatch) -> None:  # noqa: ANN001
    monkeypatch.setattr(hints, "_db_rows", lambda qids: {"Q1": ("political_entity", 962, 1806), "Q2": ("military_unit", None, None),
                                                         "Q3": ("person", 1100, 1102)})
    doc = _doc(["x"], [{"year": 1848}])
    doc["steps"][0]["entities"] = [{"name": "HRE", "wikidata": "Q1", "show": True}, {"name": "K", "wikidata": "Q3"}]
    doc["sides"] = [{"id": "a", "polity": {"name": "Fleet", "wikidata": "Q2"}}]
    out = hints.structural(doc)
    assert "side-type  side 'a': polity Q2 is a military_unit in the DB" in out
    assert any(o.startswith("anachronism  step 's0': shows HRE") for o in out)
    assert not any("K (Q3)" in o for o in out)  # people are not checked


def test_link_anachronism_for_steps_and_features(monkeypatch) -> None:  # noqa: ANN001
    monkeypatch.setattr(hints, "_db_rows", lambda qids: {"Q1041": ("political_entity", 1960, None),
                                                         "Q9": ("political_entity", 1940, None)})
    doc = _doc(["x"], [{"year": 1937}])
    doc["steps"][0]["entities"] = [{"name": "Senegal", "wikidata": "Q1041"}, {"name": "Near", "wikidata": "Q9"}]
    doc["features"] = [{"id": "dakar", "kind": "port", "entity": {"name": "Senegal", "wikidata": "Q1041"}}]
    out = hints.structural(doc)
    assert "anachronism-link  step 's0': links Senegal (Q1041, from 1960) in 1937–1937" in out
    assert "anachronism-link  feature 'dakar': links Senegal (Q1041, from 1960); the story ends 1937" in out
    assert not any("Near" in o for o in out)  # within the 10-year margin


def test_meta_finds_talk_of_sources_and_tools() -> None:
    doc = _doc(["Hundreds were killed, the article says.", "The sources give no route.", "Its Wikipedia page disagrees."])
    doc["uncertainty"] = "The route crosses the date line."
    out = hints.meta(doc, "---\nwikidata: Q1\n---\nAccording to the article, it ended.")
    assert [o.split(":")[0] for o in out] == ["meta  step 's0'", "meta  step 's2'", "meta  uncertainty", "meta  description"]


def test_placement_flags_a_town_far_from_its_entity(monkeypatch) -> None:  # noqa: ANN001
    monkeypatch.setattr(hints, "_db_points", lambda qids: {"Q1": ("city", 100.0, 10.0), "Q2": ("event_battle", 100.0, 10.0)})
    doc = {"features": [
        {"id": "town", "kind": "city", "at": [100.2, 10.0], "entity": {"name": "T", "wikidata": "Q1"}},   # ~22 km: over 15
        {"id": "field", "kind": "site", "at": [100.2, 10.0], "entity": {"name": "F", "wikidata": "Q2"}},  # under 25
    ]}
    out = hints.placement(doc)
    assert len(out) == 1 and out[0].startswith("placement  feature 'town' (city): 22 km from T (Q1)")


def test_land_runs_need_sea_on_both_sides(monkeypatch) -> None:  # noqa: ANN001
    import shapely

    island = shapely.box(10.0, -1.0, 11.0, 1.0)  # about 111 km wide
    shapely.prepare(island)
    monkeypatch.setattr(hints, "_land", lambda: island)
    across = [[9.0, 0.0], [12.0, 0.0]]
    assert [round(r[0], -1) for r in hints.land_runs(across, 25)] == [110.0]
    assert hints.land_runs([[10.5, 0.0], [12.0, 0.0]], 25) == []  # starts on land: an inland start or a port
    assert hints.land_runs(across, 25, calls=[[10.5, 0.05]]) == []  # a port call on the coast
    # across the date line the short way: no land between 179° and -179°
    assert hints.land_runs([[179.0, 0.0], [-179.0, 0.0]], 25) == []


def test_mostly_sea_migrations_and_moves_are_checked_but_overland_ones_and_flights_are_not(monkeypatch) -> None:  # noqa: ANN001
    import shapely

    island = shapely.box(10.0, -1.0, 11.0, 1.0)
    shapely.prepare(island)
    monkeypatch.setattr(hints, "_land", lambda: island)
    sea_leg = [[2.0, 0.0], [12.0, 0.0]]  # about 10% over the island
    overland = [[10.05, 0.0], [10.3, 0.0], [10.6, 0.0], [10.95, 0.0]]  # all on land
    doc = {
        "features": [
            {"id": "m", "kind": "route", "route_kind": "migration", "line": sea_leg},
            {"id": "c", "kind": "route", "route_kind": "campaign", "line": overland},
        ],
        "units": [{"id": "g", "kind": "group", "label": "Settlers"}, {"id": "p", "kind": "expedition", "label": "Electra plane"}],
        "steps": [{"id": "s1", "moves": [{"unit": "g", "path": sea_leg}, {"unit": "p", "path": sea_leg}]}],
    }
    out = hints.land(doc)
    assert [o.split(" (")[0] for o in out] == ["land  feature 'm'", "land  step 's1' move of 'g'"]
    assert all("(mostly-sea)" in o for o in out)


# ── catalogue ────────────────────────────────────────────────────────────────


def test_catalogue_round_trip_emit_and_import_slice(tmp_path: Path) -> None:
    rows = [
        cat.Row(slug="blackbeard", title="Blackbeard", qid="Q213518", kind="campaign", theme="piracy", tier="A", in_db="y", cost=2.11),
        cat.Row(slug="norse", title="Norse colonization of North America", qid="Q1", kind="migration", theme="exploration", tier="B", in_db="n"),
        cat.Row(slug="out-of-africa", title="Early expansions of hominins out of Africa", qid="Q2", kind="migration", theme="prehistory",
                in_db="n", status="blocked:before-timeline"),
    ]
    path = tmp_path / "c.tsv"
    cat.write(rows, path)
    back = cat.read(path)
    assert [r.slug for r in back] == ["blackbeard", "norse", "out-of-africa"] and back[0].cost == 2.11
    assert [e["slug"] for e in cat.emit(back, None, "migration", None, 10)] == ["norse"]  # blocked rows never emit
    person = cat.emit(back, "piracy", None, "A", 10, {"Q213518": "person"})[0]
    assert person["description"] == "no" and "anchor" in person["note"]  # a pirate's story never rewrites his biography
    spec = cat.import_slice(back, "migration", "story-subjects-migration")
    assert spec["where"] == "VALUES ?item { wd:Q1 }" and spec["entity_type"] == "migration"


def test_triage_verdicts_fold_into_the_rows(tmp_path: Path) -> None:
    rows = [
        cat.Row(slug="kidd", title="Captain Kidd", kind="event", scope="old"),
        cat.Row(slug="tin", title="Tin", kind="diffusion"),
        cat.Row(slug="renaissance", title="Renaissance", kind="diffusion", scope="Florence outwards [article: Renaissance art]"),
        cat.Row(slug="deep", title="Out of Africa", status="blocked:before-timeline"),
    ]
    verdicts = tmp_path / "t.tsv"
    verdicts.write_text("slug\tfit\tkind\tscope\treason\n"
                        "kidd\tkeep\tcampaign\tFrom New York to Madagascar and the gallows\t\n"
                        "tin\tdrop\tdiffusion\t\ta metal, no route\n"
                        "renaissance\tweak\tnonsense\tItaly to the north\tbroad\n"
                        "deep\tkeep\tmigration\t\t\n")
    out, tally = cat.apply_triage(rows, [verdicts])
    kidd, tin, ren, deep = out
    assert (kidd.status, kidd.kind, kidd.scope) == ("todo", "campaign", "From New York to Madagascar and the gallows")
    assert tin.status == "dropped:a metal, no route"
    assert ren.status == "weak:broad" and ren.kind == "diffusion"  # an unknown kind is ignored
    assert ren.scope == "Italy to the north [article: Renaissance art]"  # the redirect note survives
    assert deep.status == "blocked:before-timeline"  # only todo rows are triaged
    assert tally == {"keep": 1, "drop": 1, "weak": 1}


def test_emit_writes_a_description_only_when_the_entity_is_the_event() -> None:
    rows = [
        cat.Row(slug="war", title="Pequot War", qid="Q1", kind="war", in_db="y"),
        cat.Row(slug="jazz", title="History of jazz", qid="Q2", kind="diffusion", in_db="y", scope="New Orleans outwards [article: Jazz]"),
        cat.Row(slug="madagascar", title="Madagascar", qid="Q3", kind="migration", in_db="y"),
        cat.Row(slug="new", title="Darien scheme", qid="Q4", kind="migration", in_db="n"),
    ]
    out = {i["slug"]: i for i in cat.emit(rows, None, None, None, 10, {"Q1": "event_war", "Q2": "event_war", "Q3": "political_entity"})}
    assert out["war"]["description"] == "yes" and "note" not in out["war"]
    assert out["jazz"]["description"] == "no" and out["jazz"]["scope"] == "New Orleans outwards" and "'Jazz'" in out["jazz"]["note"]
    assert out["madagascar"]["description"] == "no" and "political_entity" in out["madagascar"]["note"]
    assert out["new"]["description"] == "no" and "note" not in out["new"]
