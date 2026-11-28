"""The Phoenician alphabet and its offspring, 1050-500 BC — map story builder (schema 3, diffusion).
Sources: Wikipedia 'Phoenician alphabet' (Origin, Spread and adaptations, Notable inscriptions, Greek-derived, Paleohispanic,
Aramaic-derived, Brahmic sections) and 'Greek alphabet' (Origins), read through brief and research.
Anchors: city points from P625 or places (Karatepe, Zincirli, Nora, Pyrgi, Cumae, Chalcis, Eretria, Athens, Cadiz, Gordion,
Sardis, Damascus, Motya, Tharros). Reconstructed: every sea lane, every area of use, and the Anatolian, Etruscan and Iberian
hulls, which only outline where inscriptions of a kind are found or assumed."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

BYBLOS = (35.65, 34.11667)       # P625
SIDON = (35.37583, 33.56056)     # P625
TYRE = (35.1964, 33.27212)       # places
KITION = (33.5615, 34.91991)     # places
ALKHADER = (35.16644, 31.69274)  # P625
SINAI = (33.45819, 29.03053)     # Proto-Sinaitic P625
KARATEPE = (36.25375, 37.29585)  # places
ZINCIRLI = (36.67673, 37.10392)  # places
CHALCIS = (23.59461, 38.46227)   # places
ERETRIA = (23.79527, 38.39229)   # places
ATHENS = (23.73483, 37.97556)    # places
ISCHIA = (13.89556, 40.73111)    # P625
CUMAE = (14.05361, 40.84861)     # places
NORA = (9.01638, 38.98442)       # places
THARROS = (8.44112, 39.87466)    # places
MOTYA = (12.46864, 37.86715)     # places
CARTHAGE = (10.32346, 36.85256)  # P625
CADIZ = (-6.2929, 36.52974)      # places
PYRGI = (11.96242, 42.01582)     # places
GORDION = (31.9782, 39.65051)    # places
SARDIS = (28.04017, 38.48845)    # places
DAMASCUS = (36.30958, 33.51307)  # places
BABYLON = (44.42, 32.54)         # Achaemenid P625 (heartland point)

W1 = [TYRE, (34.6, 33.9), (34.0, 34.6), KITION]
W2 = [KITION, (30.0, 34.3), (25.0, 34.3), (19.0, 34.8), (14.4, 35.7), (13.2, 36.7), MOTYA]
W3 = [MOTYA, (10.5, 38.2), (9.3, 38.7), (9.5, 37.6), CARTHAGE]
W4 = [CARTHAGE, (5.0, 37.2), (0.0, 36.6), (-3.0, 36.2), (-5.6, 35.95), CADIZ]
G1 = [KITION, (30.0, 35.4), (28.3, 36.2), (25.4, 36.4), (24.4, 37.6), CHALCIS]
G2 = [CHALCIS, (24.2, 37.5), (23.2, 36.3), (21.5, 36.2), (17.5, 37.9), (15.6, 38.2), (15.2, 39.4), (14.2, 40.4), ISCHIA]
OVER = [BYBLOS, (36.0, 36.0), KARATEPE]   # inland tracks drawn as one line; conjectural
LAND = [CHALCIS, ATHENS]

PHOEN = ("Phoenicia", "Q41642")
GREEK = ("Greek alphabet", "Q8216")
ETRU = ("Etruscan alphabet", "Q271565")
ARAM = ("Aramaic script", "Q26978")


def build() -> dict:
    st = Story()
    base = ent("Phoenician alphabet", "Q26752", role="the script")

    st.step("proto", "From Sinai to Canaan", "about 1100 BC", """Before the Phoenician script there was a cruder alphabet. Workers in the Sinai
        and in Canaan had scratched simple letter signs, loosely based on Egyptian hieroglyphs, from the Middle Bronze Age on, but
        the habit stayed rare until the small states of Syria and the Levant grew up in the 13th and 12th centuries BC. Arrowheads
        found at al-Khader near Bethlehem, about 1100 BC, are the missing link between that Proto-Canaanite writing and the
        Phoenician letters proper. The story starts with these scattered scratches.""",
            date=when(-1100, end=(-1051,)), camera={"center": [34.8, 32.0], "zoom": 5.2},
            entities=[base, ent("Canaan", "Q163329", role="homeland of the script"),
                      ent("Proto-Canaanite script", "Q1065250", role="ancestor script")])
    st.state("sinai", active=True)
    st.state("alkhader", active=True)
    st.state("canaan", active=True, state="new", area=hull(SINAI, ALKHADER, BYBLOS, km=60))

    st.step("byblos", "The script takes shape at Byblos", "about 1050–1000 BC", """By convention the Phoenician alphabet begins about 1050
        BC, although no inscription is securely dated to the 11th century and the oldest belong to the 10th. Its 22 letters
        stood only for consonants and ran from right to left. The Ahiram sarcophagus at Byblos, around 1000 BC, already shows
        the fully formed script, though its date is argued over. Some early Byblian texts were cut over an older, still
        undeciphered local syllabary, so Proto-Canaanite may not be the whole ancestry.""",
            date=when(-1050, end=(-1000,)), camera={"center": [35.2, 33.2], "zoom": 6.4},
            entities=[base, ent(*PHOEN, role="the cities of the script", show=True),
                      ent("Byblos", "Q173532", role="oldest royal inscriptions"),
                      ent("Sarcophagus of Ahiram", "Q1972397", role="earliest long text")])
    st.state("byblos", active=True)
    st.state("ahiram", active=True)
    st.state("coast", active=True, state="new", area=hull(BYBLOS, SIDON, TYRE, km=30))
    st.state("sinai", active=False)

    st.step("sea", "Traders carry it to Cyprus", "10th–9th centuries BC", """The alphabet's reach followed the ships of the coastal cities.
        Only a few dozen signs had to be learned, against hundreds in cuneiform or hieroglyphs, and that made it easy to take up
        wherever merchants called. Cyprus, a few days' sail west of Tyre, was the first great stage on the route. The sources
        trace the lanes only in outline, so the line drawn here is a plausible track, not a documented one.""",
            date=when(-950, end=(-850,)), camera={"center": [34.4, 34.0], "zoom": 6.0},
            entities=[base, ent(*PHOEN, role="seafaring merchants", show=True),
                      ent("Sidon", "Q163490", role="Phoenician city")])
    st.state("tyre", active=True)
    st.state("sidon", active=True)
    st.state("kition", active=True)
    st.state("lanew", active=True, line=chain(W1))
    st.state("cyprus", active=True, state="new", area=hull(KITION, (32.4, 35.3), (34.5, 35.0), (33.2, 34.65), km=25))
    st.put("traders", start=list(TYRE), at=list(KITION), move="sail", via=W1[1:-1])
    conj(st)

    st.step("anatolia", "Inscriptions in the Syro-Hittite states", "9th–8th centuries BC", """North of Phoenicia the script was cut into the stone of
        local rulers. The Kilamuwa stela from Zincirli is dated to the 9th century BC, and the bilingual from Karatepe and the
        Phoenician-Luwian text from Cineköy to the 8th. Kings who spoke other languages used the new letters because they were
        already the way scribes in the cities of the coast wrote. These finds show the alphabet working at a royal court far from
        its home.""",
            date=when(-850, end=(-700,)), camera={"center": [35.8, 36.2], "zoom": 6.2},
            entities=[base, ent("Neo-Hittite states", "Q770281", role="rulers who commissioned texts")])
    st.state("zincirli", active=True)
    st.state("karatepe", active=True)
    st.state("syro", active=True, state="new", area=hull(KARATEPE, ZINCIRLI, (35.26, 36.8), BYBLOS, km=40))
    st.state("lanen", active=True, line=chain(OVER))

    st.step("west1", "Sardinia and the central sea", "about 800–700 BC", """The Nora stone from Sardinia, around 800 BC, is one of the
        earliest Phoenician inscriptions in the west. Traders working the metal routes left texts at Nora and, later, at Tharros,
        and Motya off Sicily became a Phoenician base in the same sea. The line drawn here, from Cyprus past Crete and Malta to
        Sardinia and Sicily, is a reconstruction of where ships would have gone, anchored by the finds.""",
            date=when(-800, end=(-700,)), camera={"center": [16.0, 37.0], "zoom": 4.4},
            entities=[base, ent(*PHOEN, role="trading cities", show=True)])
    st.state("lanew", line=chain(W1, W2, W3))
    st.state("nora", active=True)
    st.state("tharros", active=True)
    st.state("motya", active=True)
    st.state("carthage", active=True)
    st.put("traders", at=list(CARTHAGE), move="sail", via=W2[1:] + W3[1:-1])
    conj(st)

    st.step("euboea", "Greeks adopt the letters", "about 800–750 BC", """Greeks took the Phoenician letters, which they called Phoenician
        letters themselves, around 800 BC, probably in the Aegean world of Euboea, and adapted them. Letters for sounds that
        Greek lacked were given vowel values, so that the script could mark vowels for the first time. The earliest samples reach
        back to about 775 BC, and the substantial texts on the Dipylon vase at Athens and the cup of Nestor from about 740 or 730.
        Herodotus later credited the prince Cadmus with bringing the letters.""",
            date=when(-800, end=(-740,)), camera={"center": [27.0, 37.0], "zoom": 5.4},
            entities=[base, ent(*GREEK, role="the adapted script"),
                      ent("Euboea", "Q173096", role="likely early centre"),
                      ent("Herodotus", "Q26825", role="gave the Cadmus tradition")])
    st.state("laneg", active=True, line=chain(G1))
    st.state("chalcis", active=True)
    st.state("athens", active=True)
    st.state("aegean", active=True, state="new", area=hull(CHALCIS, ERETRIA, ATHENS, (25.4, 36.4), (27.0, 37.5), km=60))
    st.hide("traders")
    st.put("greeks", start=list(KITION), at=list(CHALCIS), move="sail", via=G1[1:-1])
    conj(st)

    st.step("italy", "Greeks carry it to Italy", "about 775–700 BC", """The Greek alphabet then moved west. Early Greek texts turn up in
        the Bay of Naples, where settlers from Euboea were established on Ischia and at Cumae, and from there the letters were
        adopted by the Etruscans, whose earliest known alphabet tablet dates from about 700 BC. The Etruscan script and its Old Italic relatives
        later gave rise to the Latin alphabet. Which Greek dialect and which place passed the letters on is argued, so the route
        shown is a likely one.""",
            date=when(-775, end=(-700,)), camera={"center": [17.0, 39.5], "zoom": 4.6},
            entities=[base, ent(*GREEK, role="source of the Italian scripts"), ent(*ETRU, role="first Italian adaptation"),
                      ent("Ischia", "Q189387", role="Greek settlement")])
    st.state("laneg", line=chain(G1, G2))
    st.state("ischia", active=True)
    st.state("cumae", active=True)
    st.state("etruria", active=True, state="new", area=hull((11.2, 42.4), (12.4, 42.6), (11.6, 41.9), (12.1, 41.6), km=40))
    st.put("greeks", at=list(ISCHIA), move="sail", via=G2[1:-1])
    conj(st)

    st.step("anatoliagr", "Alphabets of Asia Minor", "8th–7th centuries BC", """Further east the Greek letters were reshaped into the alphabets of
        Asia Minor, which are generally taken to be offshoots of archaic Greek forms. Phrygia, with its capital near Gordion, and
        Lydia, with Sardis, belong in that belt. The sources give no single line of descent, and the shaded belt only marks
        the region where such scripts are found.""",
            date=when(-725, end=(-650,)), camera={"center": [29.5, 38.8], "zoom": 5.4},
            entities=[base, ent("Phrygia", "Q32579", role="Anatolian kingdom", show=True),
                      ent(*GREEK, role="the model")])
    st.state("gordion", active=True)
    st.state("sardis", active=True)
    st.state("anat", active=True, state="new", area=hull(GORDION, SARDIS, (30.4, 37.4), (27.3, 37.9), km=70))
    st.hide("greeks")

    st.step("carthage", "Carthage and the far west", "7th–6th centuries BC", """The Phoenician colony of Carthage, with Cadiz at the Atlantic gate
        and Motya in Sicily, became a western centre of writing. Its script drew away from the Levantine hand over time and
        ended in the cursive Neo-Punic of Roman Africa. Texts from these ports show how a merchant script moved by sea along a
        chain of harbours, each a day or two from the next. Dates for individual finds differ, so the track
        from Carthage to Cadiz is a reconstruction.""",
            date=when(-700, end=(-550,)), camera={"center": [3.0, 37.0], "zoom": 4.0},
            entities=[base, ent("Ancient Carthage", "Q2429397", role="western centre", show=True),
                      ent("Carthage", "Q6343", role="port city")])
    st.state("lanew", line=chain(W1, W2, W3, W4))
    st.state("cadiz", active=True)
    st.state("westphoen", active=True, state="new", area=hull(CARTHAGE, CADIZ, MOTYA, NORA, km=70))
    st.put("traders", start=list(CARTHAGE), at=list(CADIZ), move="sail", via=W4[1:-1])
    conj(st)

    st.step("iberia", "A script of its own in Iberia", "6th century BC", """In the Iberian peninsula the Paleohispanic scripts took a different
        turn. They are semisyllabaries, half of whose signs stand for a consonant plus a vowel, and they fit the Tartessian,
        Iberian and Celtiberian languages. Their link to the Phoenician or the Greek letters is argued: the first scholar to
        decipher them saw a joint Phoenician-Greek origin, but later authors see no tie to Greek. They are shown here
        as scripts of a region in touch with the Phoenician west, not as direct copies.""",
            date=when(-600, end=(-500,)), camera={"center": [-3.0, 39.0], "zoom": 4.6},
            entities=[base])
    st.state("iberia", active=True, state="new", area=hull(CADIZ, (-7.5, 37.2), (-0.5, 38.5), (0.7, 41.4), (-1.5, 41.6), km=60))
    st.state("aegean", active=False)
    st.state("syro", active=False)

    st.step("aramaic", "Aramaic and the Persian world", "6th–5th centuries BC", """Another branch ran inland. Aramaic, an early descendant of
        Phoenician, became the common language of the Middle East and the working script of the Persian empire. Assyria, Babylonia
        and Adiabene kept cuneiform for law and ritual long after, but by the 5th century BC the Jews had mostly changed from the
        Phoenician hand to the Aramaic script, from which the later Hebrew square letters came. Whether Brahmi came
        from it is unproven.""",
            date=when(-550, end=(-500,)), camera={"center": [40.0, 34.0], "zoom": 4.8},
            entities=[base, ent(*ARAM, role="inland descendant"),
                      ent("Achaemenid Empire", "Q389688", role="used Aramaic officially", show=True),
                      ent("Assyria", "Q41137", role="kept cuneiform", show=False)])
    st.state("damascus", active=True)
    st.state("aramaic", active=True, state="new", area=hull(DAMASCUS, BABYLON, (35.5, 32.0), (38.5, 36.5), km=90))

    st.step("pyrgi", "Phoenician and Etruscan side by side", "about 500 BC", """About 500 BC the Pyrgi tablets from the coast of Etruria set a Phoenician
        text beside an Etruscan one. They show the circle closing: the script that the Phoenicians had spread by sea lay on an
        Italian shore next to a descendant of its own Greek offspring. Carthaginians and Etruscans were then in contact on the
        Tyrrhenian coast. From Italy came the Latin letters, and from Greek and Aramaic most of the writing systems that followed.""",
            date=when(-500, end=(-500,)), camera={"center": [11.5, 41.0], "zoom": 5.4},
            entities=[base, ent(*ETRU, role="beside Phoenician at Pyrgi"),
                      ent("Ancient Carthage", "Q2429397", role="Phoenician partner", show=True)])
    st.state("pyrgi", active=True)
    st.state("etruria", state="peak")
    st.state("aramaic", state="peak")

    features = [
        city("sinai", SINAI, "Sinai (Proto-Sinaitic)", name="Proto-Sinaitic script", qid="Q1065250", kind="site"),
        city("alkhader", ALKHADER, "al-Khader arrowheads", name="al-Khader", qid="Q1996562", kind="site"),
        city("byblos", BYBLOS, "Byblos", name="Byblos", qid="Q173532", kind="city"),
        site("ahiram", offset(BYBLOS, east=8_000, north=6_000), "Ahiram sarcophagus", "Sarcophagus of Ahiram", "Q1972397"),
        city("sidon", SIDON, "Sidon", name="Sidon", qid="Q163490", kind="port"),
        city("tyre", TYRE, "Tyre", name="Tyre", kind="port"),
        city("kition", KITION, "Kition", name="Kition", kind="port"),
        city("zincirli", ZINCIRLI, "Zincirli (Kilamuwa stela)", name="Zincirli", kind="site"),
        city("karatepe", KARATEPE, "Karatepe", name="Karatepe", kind="site"),
        city("nora", NORA, "Nora", name="Nora", kind="port"),
        city("tharros", THARROS, "Tharros", name="Tharros", kind="port"),
        city("motya", MOTYA, "Motya", name="Motya", kind="port"),
        city("carthage", CARTHAGE, "Carthage", name="Carthage", qid="Q6343", kind="port"),
        city("cadiz", CADIZ, "Cadiz", name="Cadiz", kind="port"),
        city("chalcis", CHALCIS, "Chalcis", name="Chalcis", kind="port"),
        city("athens", ATHENS, "Athens (Dipylon vase)", name="Athens", kind="city"),
        city("ischia", ISCHIA, "Ischia", name="Ischia", qid="Q189387", kind="port"),
        city("cumae", CUMAE, "Cumae", name="Cumae", kind="port"),
        city("gordion", GORDION, "Gordion", name="Gordion", kind="city"),
        city("sardis", SARDIS, "Sardis", name="Sardis", kind="city"),
        city("damascus", DAMASCUS, "Damascus", name="Damascus", kind="city"),
        city("pyrgi", PYRGI, "Pyrgi tablets", name="Pyrgi", kind="site"),
        march("lanew", "Phoenician sea lane west (reconstructed)", sea_chain(W1, W2, W3, W4), route_kind="trade"),
        march("laneg", "Greek letters to Italy (reconstructed)", sea_chain(G1, G2), route_kind="trade"),
        march("lanen", "Letters to the Syro-Hittite courts (reconstructed)", chain(OVER), route_kind="trade"),
        region("canaan", "spread", "Early alphabetic finds", hull(SINAI, ALKHADER, BYBLOS, km=60), side="ph"),
        region("coast", "extent", "Phoenician coast", hull(BYBLOS, SIDON, TYRE, km=30), side="ph"),
        region("cyprus", "spread", "Cyprus", hull(KITION, (32.4, 35.3), (34.5, 35.0), (33.2, 34.65), km=25), side="ph"),
        region("syro", "spread", "Syro-Hittite texts", hull(KARATEPE, ZINCIRLI, (35.26, 36.8), BYBLOS, km=40), side="ph"),
        region("aegean", "spread", "Aegean Greek use", hull(CHALCIS, ERETRIA, ATHENS, (25.4, 36.4), (27.0, 37.5), km=60), side="gr"),
        region("etruria", "spread", "Etruscan use", hull((11.2, 42.4), (12.4, 42.6), (11.6, 41.9), (12.1, 41.6), km=40), side="et"),
        region("anat", "spread", "Alphabets of Asia Minor", hull(GORDION, SARDIS, (30.4, 37.4), (27.3, 37.9), km=70), side="gr"),
        region("westphoen", "extent", "Phoenician west", hull(CARTHAGE, CADIZ, MOTYA, NORA, km=70), side="ph"),
        region("iberia", "spread", "Paleohispanic scripts", hull(CADIZ, (-7.5, 37.2), (-0.5, 38.5), (0.7, 41.4), (-1.5, 41.6), km=60), side="ib"),
        region("aramaic", "spread", "Aramaic in use", hull(DAMASCUS, BABYLON, (35.5, 32.0), (38.5, 36.5), km=90), side="ar"),
    ]
    return st.doc(
        schema=3, slug="phoenician-alphabet", kind="diffusion",
        entity={"name": "Phoenician alphabet", "wikidata": "Q26752"},
        title="The Phoenician alphabet and its offspring, 1050–500 BC", date_label="1100–500 BC", year=-1100,
        period={"start": {"year": -1100}, "end": {"year": -500}},
        camera={"center": [22.0, 37.0], "zoom": 3.6},
        intro="""The Phoenician alphabet, of 22 consonant letters written from right to left, took shape on the coast of present-day Lebanon in the
            centuries after the Bronze Age collapse, as a direct heir to the Proto-Canaanite scratchings of Sinai and Canaan. It
            was one of the first alphabets, and its simplicity let ordinary people learn to write at a time when other scripts
            needed years of training. Carried by merchants along the sea lanes of the Mediterranean, it was reshaped by Greeks, who
            added vowels, and by Aramaic speakers who took it inland. This story follows the main steps of that spread to about
            500 BC, using the finds the sources name.""",
        outcome="By 500 BC the letters had travelled from Byblos to Cadiz and Etruria, and given rise to the Greek and Aramaic lines from which most alphabets descend.",
        uncertainty="""All sea lanes, the lane inland to the Syro-Hittite courts, and every shaded area of use are reconstructions, drawn
            between the named find-spots; the sources give no routes. The 1050 BC start is a convention (no 11th-century inscription is
            secure; the oldest are 10th-century), and the date of the Ahiram sarcophagus is disputed. The place where Greeks first took
            the script is not known, and Euboea is only a likely centre. The kinship of Anatolian, Etruscan and Paleohispanic scripts
            with the Greek and Phoenician ones is argued. A possible Aramaic origin of Brahmi is unproven, so the story stops short
            of India.""",
        legend=[{"swatch": "#b45309", "label": "Phoenician use", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Greek-derived use", "style": "fill"},
                {"swatch": "#047857", "label": "Etruscan, Iberian and Aramaic use", "style": "fill"},
                {"swatch": "#b45309", "label": "Sea lane (reconstructed)", "style": "line"}],
        sources=[{"title": "Phoenician alphabet — Wikipedia", "url": "https://en.wikipedia.org/wiki/Phoenician_alphabet", "kind": "web"},
                 {"title": "Greek alphabet — Wikipedia", "url": "https://en.wikipedia.org/wiki/Greek_alphabet", "kind": "web"}],
        sides=[{"id": "ph", "name": "Phoenician", "color": "#b45309", "polity": {"name": PHOEN[0], "wikidata": PHOEN[1]}},
               {"id": "gr", "name": "Greek", "color": "#1d4ed8"},
               {"id": "et", "name": "Etruscan", "color": "#047857"},
               {"id": "ib", "name": "Iberian", "color": "#7c3aed"},
               {"id": "ar", "name": "Aramaic", "color": "#be123c"}],
        units=[{"id": "traders", "side": "ph", "kind": "merchant_ship", "label": "Phoenician traders"},
               {"id": "greeks", "side": "gr", "kind": "merchant_ship", "label": "Greek seafarers"}],
        features=features,
    )
