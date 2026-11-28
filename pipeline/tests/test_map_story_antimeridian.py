"""The preview's date-line unwrap mirrors the web player's (web/src/lib/map-story/antimeridian.ts)."""

from __future__ import annotations

from pipeline.map_stories.antimeridian import cut_meridian, nearest_copy, unwrap_doc, unwrap_line

MANILA, GUAM, ACAPULCO = [120.98, 14.6], [144.79, 13.44], [-99.89, 16.85]


def _galleon() -> dict:
    return {
        "schema": 3, "slug": "manila-galleon", "kind": "trade_route", "year": 1565,
        "camera": {"center": [-170, 20], "zoom": 2},
        "features": [{"id": "route", "kind": "route", "line": [MANILA, GUAM, ACAPULCO]}],
        "steps": [
            {"id": "manila", "positions": {"galleon": {"at": MANILA}}},
            {"id": "crossing", "camera": {"center": [175, 30], "zoom": 3},
             "positions": {"galleon": {"at": ACAPULCO}},
             "moves": [{"unit": "galleon", "type": "sail", "path": [MANILA, [170, 35], [-150, 35], ACAPULCO]}],
             "notes": [{"at": [-160, 34], "text": "Kuroshio current"}]},
        ],
    }


def test_cut_meridian_and_lines() -> None:
    assert cut_meridian([121, 145, -100]) == 121
    assert cut_meridian([-10, 5, 30, 60]) is None
    assert nearest_copy([-170, 0], 175) == [190, 0]
    assert unwrap_line([[170, 0], [-170, 1], [-150, 2]]) == [[170, 0], [190, 1], [210, 2]]


def test_a_story_away_from_the_date_line_is_untouched() -> None:
    doc = {"features": [{"id": "r", "line": [[-10, 40], [20, 45]]}], "steps": [{"id": "a"}]}
    assert unwrap_doc(doc) is doc


def test_a_pacific_crossing_goes_over_the_date_line() -> None:
    doc = _galleon()
    out = unwrap_doc(doc)
    assert out["features"][0]["line"] == [MANILA, GUAM, [ACAPULCO[0] + 360, ACAPULCO[1]]]
    crossing = out["steps"][1]
    assert crossing["positions"]["galleon"]["at"][0] == ACAPULCO[0] + 360
    assert [p[0] for p in crossing["moves"][0]["path"]] == [120.98, 170, 210, ACAPULCO[0] + 360]
    assert crossing["notes"][0]["at"][0] == 200
    assert out["camera"]["center"][0] == 190
    assert doc["features"][0]["line"][2] == ACAPULCO  # the input is not changed


def test_geometry_helpers_step_across_the_date_line() -> None:
    from pipeline.map_stories.geo import dest, dlon, hull_region, lerp, local, merge_rings, offset, wrap_lon

    assert wrap_lon(181) == -179 and wrap_lon(-180) == -180 and dlon(179, -179) == 2
    assert lerp([179, 0], [-179, 0], 0.5)[0] in (180.0, -180.0)
    assert dest([179.9, 0], 90, 50_000)[0] < -179  # wrapped, not 180.35
    assert offset([179.9, 0], east=50_000)[0] < -179
    east, _ = local([-179.9, 0], [179.9, 0])
    assert 20_000 < east < 25_000  # 0.2° east, not 359.8° west
    fiji_samoa = hull_region([[178.4, -18.1], [-171.8, -13.8]], 50)
    assert all(-180 <= p[0] <= 180 for p in fiji_samoa)
    assert max(abs(dlon(178.4, p[0])) for p in fiji_samoa) < 15  # a Pacific band, not round the world
    merged = merge_rings(hull_region([[179.5, -17]], 60), hull_region([[-179.5, -17]], 60))
    assert len(merged) == 1 and all(-180 <= p[0] <= 180 for p in merged[0])


def test_lint_frames_a_crossing_by_its_real_width() -> None:
    from pipeline.map_stories.geo import local

    xs = [local(p, [179, -17])[0] for p in ([178, -17], [-178, -17])]
    assert max(xs) - min(xs) < 500_000
