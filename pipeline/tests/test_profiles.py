"""pipeline.profiles: brief rendering and relationship matching (no DB)."""
from pipeline.profiles.__main__ import _match, _span, render_brief
from pipeline.profiles.sources import EntityFacts, Rel


def _rel(**kw) -> Rel:
    base = dict(id="r1", type="victorious_at", outgoing=True, start_year=1770, end_year=1770,
                other_id="o1", other_name="Battle of Chesma", other_qid="Q190313", other_type="event_battle",
                other_impact=92, description="Russia won.", created_by="pipeline:campaign_x")
    base.update(kw)
    return Rel(**base)


def test_match_needs_type_other_and_year():
    rels = [_rel(), _rel(id="r2", start_year=1771)]
    assert [r.id for r in _match(rels, {"type": "victorious_at", "other": "Q190313", "year": 1770})] == ["r1"]
    assert len(_match(rels, {"type": "victorious_at", "other_name": "Battle of Chesma"})) == 2
    assert _match(rels, {"type": "defeated_at", "other": "Q190313", "year": 1770}) == []
    assert _match(rels, {"type": "victorious_at", "other": "not-a-qid", "year": 1770}) == []


def test_span_formats_bce_and_open_ends():
    assert _span(-753, -509) == "753 BCE–509 BCE"
    assert _span(1991, None) == "1991–today"
    assert _span(1770, 1770) == "1770"


def test_brief_lists_notes_dated_rows_with_facts_and_undated_counts():
    facts = EntityFacts(id="e", name="Russian Empire", qid="Q34266", type="political_entity", impact=98,
                        start_year=1721, end_year=1917, summary="Sold Alaska.", significance=None,
                        description=None, aliases=[], created_by="pipeline:campaign_x",
                        rels=[_rel(fact="A Russian fleet burns the Ottoman fleet at Chesma."),
                              _rel(id="r3", type="born_in", outgoing=False, start_year=None, end_year=None,
                                   other_name="Someone", other_qid=None, description=None)],
                        run_notes=[("e10__europe__x", "Russia", "Empire that expanded under Catherine.")])
    text = render_brief(facts)
    assert "Empire that expanded under Catherine." in text
    assert '1770 | victorious_at → Battle of Chesma (Q190313)' in text
    assert "▸ A Russian fleet burns" in text
    assert "born_in (1): Someone" in text
