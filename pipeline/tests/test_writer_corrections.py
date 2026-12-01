from pipeline.writer.corrections import first_type, parse_place, parse_year, rel_types_in


def test_parse_year_reads_single_years_and_clears():
    assert parse_year("1719") == ("year", 1719)
    assert parse_year("-347") == ("year", -347)
    assert parse_year("348 BCE") == ("year", -348)
    assert parse_year("c. 800") == ("year", 800)
    assert parse_year("-600 (6th century BC)") == ("year", -600)
    for t in ("", "(remove)", "blank (unknown)", "(blank, ongoing)", "clear (dates belong to LBK, not the river)"):
        assert parse_year(t) == ("clear", None), t


def test_parse_year_never_picks_between_alternatives():
    for t in ("1955 or 1956", "~774 (Carolingian palace) or blank", "~800-900 (9th century)", "138-129 BCE", "0"):
        assert parse_year(t)[0] == "unclear", t


def test_first_type_needs_a_real_type():
    types = {"city", "political_entity", "infrastructure_monument"}
    assert first_type("infrastructure_monument (necropolis / archaeological site)", types) == "infrastructure_monument"
    assert first_type("region (no such type)", types) is None


def test_parse_place_strips_qualifiers_and_refuses_clears():
    assert parse_place("place: Scotland") == "Scotland"
    assert parse_place("Sardinia (Italy)") == "Sardinia"
    assert parse_place("Lusatia, eastern Germany (Saxony/Brandenburg)") is None
    assert parse_place("Eswatini (primary)") == "Eswatini"
    for t in ("clear", "clear place field (language spans Portugal, Brazil, ...)", "remove/replace place", "Serbia or Montenegro"):
        assert parse_place(t) is None, t


def test_rel_types_in_finds_types_only():
    assert rel_types_in("775 succeeded_by al-Mansur", {"succeeded_by", "rules"}) == ["succeeded_by"]
    assert rel_types_in("Kelantan fell to Malacca 1506", {"succeeded_by"}) == []
