"""pipeline.triage.signals: the per-entity text flags."""
from pipeline.triage import signals as sg


def test_one_angle_catches_moment_summaries_of_long_lives():
    assert sg.one_angle("POLITY", "Sold Alaska to the United States in 1867 for $7.2 million.", 1721, 1917)
    assert sg.one_angle("POLITY", "Ancient region east of Mesopotamia that Seleucus I conquered in 310 BCE.", -700, -100)
    assert sg.one_angle("POLITY", "Chinese empire that received embassies from Majapahit 1370–1381.", 1368, 1644)


def test_one_angle_spares_identity_summaries_and_events():
    assert not sg.one_angle("POLITY", "Existed from 1871 to 1918 as a federal empire led by Prussia.", 1871, 1918)
    assert not sg.one_angle("POLITY", "Mahajanapada kingdom of the Ganges plain centred on Kaushambi.", -600, -300)
    assert not sg.one_angle("EVENT", "Russian fleet destroyed the Ottoman fleet at Chesma in 1770.", 1770, 1770)
    assert not sg.one_angle("POLITY", "", 1721, 1917)


def test_lead_artifacts_and_raw_lead():
    s = "Antoine Duquesne (French: [ɑ̃twan dykɛːn]; 3 February 1941 – 4 November 2010) was a Belgian politician."
    assert sg.lead_artifacts(s)
    assert sg.raw_lead(s, "Antoine Duquesne")
    assert not sg.lead_artifacts("West African empire of the Mandinka, founded around 1235.")
    assert not sg.raw_lead("West African empire of the Mandinka.", "Mali Empire")


def test_verb_start_skips_names_and_adjectives():
    assert sg.verb_start("Captured by the Ottomans in 1453.")
    assert sg.verb_start("Sold Alaska.")
    assert not sg.verb_start("United Kingdom of Great Britain.")
    assert not sg.verb_start("Ahmed Pasha was an Ottoman governor.")


def test_writer_catches_folded_accents_and_mismatched_articles():
    from pipeline.writer.__main__ import lost_accents, title_differs

    src = "Valašské Klobouky lies in the Zlín Region. Hernán Cortés landed in 1519."
    assert lost_accents(src, "Valasske Klobouky lies in the Zlin Region.") == ["Valašské", "Zlín"]
    assert lost_accents(src, "Hernan Cortes landed.") == ["Cortés", "Hernán"]
    assert lost_accents(src, "Valašské Klobouky lies in the Zlín Region.") == []
    assert title_differs("Khobar Towers", "Khobar Towers bombing")
    assert title_differs("Aikshvaka", "Solar dynasty")
    assert not title_differs("Veracruz", "Veracruz (city)")
    assert not title_differs("Maria Isabella of Spain", "María Isabel of Spain")
    assert not title_differs("Rogneda", None)


def test_writer_checks_spare_correct_text():
    from pipeline.writer.__main__ import _META, lost_accents

    assert _META.search("which the atlas dates to 1838")
    assert _META.search("Wikipedia gives 1378")
    assert not _META.search("It lies at the foot of the Atlas Mountains.")
    assert not _META.search("After the brief reign of his brother, he took the throne.")
    assert lost_accents("Orléans in France gave its name to New Orleans.", "New Orleans grew on the river.") == []


def test_writer_ipa_check_spares_real_letters():
    from pipeline.writer.__main__ import _IPA

    assert _IPA.search("Teterow [ˈteːtəʁoː] is a town")
    assert _IPA.search("pronounced /ˈbɛlə/")
    assert not _IPA.search("Suðuroy is the southernmost island; Cædmon was a poet.")


def test_numbers_not_in_finds_invented_figures_only():
    from pipeline.writer.__main__ import numbers_not_in

    source = "Founded in 1243. Its population was 42,000 in 2010. It lies 3 km from the coast."
    assert numbers_not_in(source, "Founded in 1243, it had 42,000 people in 2010, 3 km inland.") == []
    assert numbers_not_in(source, "Founded in 1234 with 5,000 people.") == ["1234", "5000"]
