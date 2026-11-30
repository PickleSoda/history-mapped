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
W3 = [MOTYA, (10.5, 38.2), (9.3, 38.7), (10.15, 37.45), (10.5, 37.1), CARTHAGE]
W4 = [CARTHAGE, (10.5, 37.1), (10.15, 37.45), (9.4, 37.45), (7.3, 37.25), (5.0, 37.2), (0.0, 36.6), (-3.0, 36.2), (-5.6, 35.95),
      CADIZ]
EVIA = [(23.68, 38.42), (23.85, 38.33), (24.13, 38.15), (24.15, 37.92)]   # South Euboean Gulf, Chalcis outward
G1 = [KITION, (30.0, 35.4), (28.0, 35.65), (27.45, 35.9), (25.4, 36.4), (24.45, 37.75)] + EVIA[::-1] + [CHALCIS]
G2 = [CHALCIS] + EVIA + [(24.2, 37.5), (23.2, 36.3), (21.5, 36.2), (17.5, 37.9), (16.0, 37.8), (15.5, 37.9), (15.6, 38.2),
                         (15.66, 38.3), (15.2, 39.4), (14.2, 40.4), ISCHIA]
OVER = [BYBLOS, (36.0, 36.0), KARATEPE]   # inland tracks drawn as one line; conjectural
LAND = [CHALCIS, ATHENS]

PHOEN = ("Phoenicia", "Q41642")
GREEK = ("Greek alphabet", "Q8216")
ETRU = ("Etruscan alphabet", "Q271565")
ARAM = ("Aramaic script", "Q26978")


def build() -> dict:
    st = Story()
    base = ent("Phoenician alphabet", "Q26752", role="the script")

    st.step("proto", "From Sinai to Canaan", "about 1100 BC", """Before the Phoenician script there was an older alphabet. Workers in the Sinai,
        and writers in Canaan, had scratched simple letter signs derived from Egyptian hieroglyphs in the late Middle and Late
        Bronze Age, but the script was not widely used until the rise of the Syro-Hittite states in the 13th and 12th centuries BC. Arrowheads
        found at al-Khader near Bethlehem, about 1100 BC, are the missing link between that Proto-Canaanite writing and the
        Phoenician letters proper. The story starts with these scattered scratches.""",
            date=when(-1100, end=(-1051,)), camera={"center": [34.8, 32.0], "zoom": 5.2},
            entities=[base, ent("Canaan", "Q163329", role="homeland of the script"),
                      ent("Proto-Canaanite script", "Q1065250", role="ancestor script")])
    st.state("sinai", active=True)
    st.state("alkhader", active=True)
    st.state("canaan", active=True, state="new", area=hull(SINAI, ALKHADER, BYBLOS, km=60))

    st.step("byblos", "Early royal inscriptions at Byblos", "about 1050–1000 BC", """By convention the Phoenician alphabet begins about 1050
        BC, although no inscription is securely dated to the 11th century and the oldest belong to the 10th. Its 22 letters
        stood only for consonants and ran from right to left. The Ahiram sarcophagus at Byblos, around 1000 BC, already shows
        the fully formed script, though its date is argued over. Some of the oldest known Phoenician inscriptions were written
        over older texts in the still undeciphered Byblos syllabary, whose letter shapes resemble Phoenician ones, so
        Proto-Canaanite may not be the whole ancestry.""",
            date=when(-1050, end=(-1000,)), camera={"center": [35.2, 33.2], "zoom": 6.4},
            entities=[base, ent(*PHOEN, role="the cities of the script", show=True),
                      ent("Byblos", "Q173532", role="oldest royal inscriptions"),
                      ent("Sarcophagus of Ahiram", "Q1972397", role="earliest fully developed script")])
    st.state("byblos", active=True)
    st.state("ahiram", active=True)
    st.state("coast", active=True, state="new", area=hull(BYBLOS, SIDON, TYRE, km=30))
    st.state("sinai", active=False)

    st.step("sea", "Traders carry it to Cyprus", "10th–9th centuries BC", """The alphabet's reach followed the ships of the coastal cities.
        Only a few dozen signs had to be learned, against the many complex characters of cuneiform and Egyptian hieroglyphs,
        and that made it easy to adapt to other languages. Cyprus and Crete held the earliest Phoenician settlements outside
        the Levant: Kition, on the south coast of Cyprus, was founded by Phoenicians at the beginning of the 10th century BC,
        and Phoenician inscriptions are found on the island.""",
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
        Phoenician-Luwian text from Cineköy to the 8th. Many of these kingdoms cut their monuments in Luwian hieroglyphs,
        often with Aramaic, Phoenician or Akkadian versions beside them, and the inscriptions of Karatepe and Cineköy both
        trace the kings of ancient Adana. When it was found, the stela of King Kilamuwa was the northernmost Phoenician text
        known in Syria.""",
            date=when(-850, end=(-700,)), camera={"center": [35.8, 36.2], "zoom": 6.2},
            entities=[base, ent("Neo-Hittite states", "Q770281", role="rulers who commissioned texts")])
    st.state("zincirli", active=True)
    st.state("karatepe", active=True)
    st.state("syro", active=True, state="new", area=hull(KARATEPE, ZINCIRLI, (35.26, 36.8), BYBLOS, km=40))
    st.state("lanen", active=True, line=chain(OVER))

    st.step("west1", "Sardinia and the central sea", "about 800–700 BC", """The Nora stone from the south coast of Sardinia, of about
        800 BC, is still considered the oldest Phoenician inscription found anywhere outside the Levant. Sardinia may have been
        settled almost wholly for its metals, and its Phoenician settlements were concentrated in the south, close to sources
        of copper and lead; Tharros, on the west coast, was inhabited by Phoenicians from the 8th century BC. Settlement had
        spread west from Cyprus and Crete towards Sardinia, Sicily and the Maghreb: Motya, on an island off western Sicily,
        was founded in the first half of the 8th century BC, and Carthage, founded from Tyre, is dated to 814 BC, the
        year given by the Greek historian Timaeus and generally accepted by modern historians.""",
            date=when(-800, end=(-700,)), camera={"center": [16.0, 37.0], "zoom": 4.4},
            entities=[base, ent(*PHOEN, role="trading cities", show=True)])
    st.state("lanew", line=chain(W1, W2, W3))
    st.state("nora", active=True)
    st.state("tharros", active=True)
    st.state("motya", active=True)
    st.state("carthage", active=True)
    st.put("traders", at=list(CARTHAGE), move="sail", via=W2[1:] + W3[1:-1])
    conj(st)

    st.step("euboea", "Greeks adopt the letters", "about 800–740 BC", """Greeks took the Phoenician letters, which they called 'Phoenician
        letters' themselves, conventionally around 800 BC, and adapted them. Where this happened is debated: the classicist Barry
        B. Powell has proposed Euboea, about 775–750 BC, and Alessandro Pierattini counts the Apollo sanctuary at Eretria among
        the possible places, while another view finds it more plausible that Phoenician immigrants brought the letters to
        Crete. Letters for consonants that Greek lacked were given vowel values, making Greek the earliest known
        alphabet to write vowels systematically. The earliest samples date from at least 775 BC, and the substantial texts on
        the Dipylon vase at Athens and the cup of Nestor from about 740 or 730. Herodotus later credited the Phoenician prince
        Cadmus with bringing the letters.""",
            date=when(-800, end=(-740,)), camera={"center": [27.0, 37.0], "zoom": 5.4},
            entities=[base, ent(*GREEK, role="the adapted script"),
                      ent("Euboea", "Q173096", role="proposed early centre"),
                      ent("Herodotus", "Q26825", role="gave the Cadmus tradition")])
    st.state("laneg", active=True, line=chain(G1))
    st.state("chalcis", active=True)
    st.state("athens", active=True)
    st.state("aegean", active=True, state="new", area=hull(CHALCIS, ERETRIA, ATHENS, (25.4, 36.4), (27.0, 37.5), km=60))
    st.hide("traders")
    st.put("greeks", start=list(KITION), at=list(CHALCIS), move="sail", via=G1[1:-1])
    conj(st)

    st.step("italy", "Greeks carry it to Italy", "late 8th century BC", """The Greek alphabet then moved west with Greek colonists in the
        late 8th century BC. Euboean Greeks from Eretria and Chalcis settled on Ischia, at Pithekoussai, and at Cumae on the
        mainland opposite, and the cup of Nestor, of about 730 BC, was found in a grave on Ischia. The Etruscans adapted the
        Euboean alphabet of these first colonies; their earliest known abecedarium, on an ivory tablet from Marsiliana, dates
        from about 700 BC. The Latin alphabet and several other Old Italic scripts came from the Etruscan one, or grew up
        alongside it.""",
            date=when(-730, end=(-700,)), camera={"center": [17.0, 39.5], "zoom": 4.6},
            entities=[base, ent(*GREEK, role="source of the Italian scripts"), ent(*ETRU, role="first Italian adaptation"),
                      ent("Ischia", "Q189387", role="Greek settlement")])
    st.state("laneg", line=chain(G1, G2))
    st.state("ischia", active=True)
    st.state("cumae", active=True)
    st.state("etruria", active=True, state="new", area=hull((11.2, 42.4), (12.4, 42.6), (11.6, 41.9), (12.1, 41.6), km=40))
    st.put("greeks", at=list(ISCHIA), move="sail", via=G2[1:-1])
    conj(st)

    st.step("anatoliagr", "Alphabets of Asia Minor", "8th–7th centuries BC", """Further east, most of the Iron Age alphabets of Asia Minor were
        adopted at about the same time as the Greek one. They are generally assumed to be offshoots of archaic Greek forms, and
        the Lydian alphabet, of the kingdom whose capital was Sardis, is generally believed to derive from Greek, though from
        which variant is not clear. At Gordium (Gordion), the Phrygian capital, writing in the Phrygian language developed and flourished
        in the 8th century BC with a Phoenician-derived alphabet similar to the Greek one. Accounts differ on whether these scripts came through Greek
        or straight from the Phoenician letters.""",
            date=when(-725, end=(-650,)), camera={"center": [29.5, 38.8], "zoom": 5.4},
            entities=[base, ent("Phrygia", "Q32579", role="Anatolian kingdom", show=True),
                      ent(*GREEK, role="possible model")])
    st.state("gordion", active=True)
    st.state("sardis", active=True)
    st.state("anat", active=True, state="new", area=hull(GORDION, SARDIS, (30.4, 37.4), (27.3, 37.9), km=70))
    st.hide("greeks")

    st.step("carthage", "Carthage and the far west", "7th–6th centuries BC", """Carthage had grown into a major power by the 7th century BC, when,
        by one account, the western Phoenician colonies came under its control. Phoenician inscriptions are found there, and the
        Phoenician alphabet stayed in use at Carthage until the 2nd century BC, writing the Punic language; its letters grew
        more cursive over time, ending in the Neo-Punic script of Roman North Africa. Beyond the Strait of Gibraltar,
        Phoenicians from Tyre had founded Gadir, modern Cádiz, as a trading post for gold, tin and silver, and they
        established a port there in the 7th century BC.""",
            date=when(-700, end=(-550,)), camera={"center": [3.0, 37.0], "zoom": 4.0},
            entities=[base, ent("Ancient Carthage", "Q2429397", role="western power", show=True),
                      ent("Carthage", "Q6343", role="port city")])
    st.state("lanew", line=chain(W1, W2, W3, W4))
    st.state("cadiz", active=True)
    st.state("westphoen", active=True, state="new", area=hull(CARTHAGE, CADIZ, MOTYA, NORA, km=70))
    st.put("traders", start=list(CARTHAGE), at=list(CADIZ), move="sail", via=W4[1:-1])
    conj(st)

    st.step("iberia", "A script of its own in Iberia", "7th–5th centuries BC", """In the Iberian peninsula the Paleohispanic scripts took a
        different turn. Most are semisyllabaries, half of whose signs stand for a consonant plus a vowel, and they fit the
        Tartessian, Iberian and Celtiberian languages. They are known from the 5th century BC, and from as early as the 7th
        according to some researchers. Apart from the Greco-Iberian alphabet, taken straight from Greek, they derive from the
        Phoenician alphabet, but whether archaic Greek letters also played a part is not known: Manuel Gómez-Moreno, who
        deciphered them in 1922, pointed to a joint Phoenician-Greek origin, while later authors see no tie to Greek.""",
            date=when(-650, end=(-500,)), camera={"center": [-3.0, 39.0], "zoom": 4.6},
            entities=[base, ent("Paleohispanic scripts", "Q1816166", role="the Iberian scripts")])
    st.state("iberia", active=True, state="new", area=hull(CADIZ, (-7.5, 37.2), (-0.5, 38.5), (0.7, 41.4), (-1.5, 41.6), km=60))
    st.state("aegean", active=False)
    st.state("syro", active=False)

    st.step("aramaic", "Aramaic and the Persian world", "6th–5th centuries BC", """Another branch ran inland. The Aramaic script, an early
        descendant of Phoenician, wrote the lingua franca of the Middle East, and around 500 BC, under Darius I, after the
        Achaemenid conquest of Mesopotamia, the Persians adopted Aramaic as the single official written language of their empire. Assyria, Babylonia
        and Adiabene kept cuneiform for legal and liturgical matters well into the Common Era, but by the 5th century BC the
        Jews had mostly changed from the Phoenician letters to the Aramaic script, from which the later Hebrew square script
        came. Whether the Brahmi script of India also came from it is disputed.""",
            date=when(-550, end=(-500,)), camera={"center": [40.0, 34.0], "zoom": 4.8},
            entities=[base, ent(*ARAM, role="inland descendant"),
                      ent("Achaemenid Empire", "Q389688", role="used Aramaic officially", show=True),
                      ent("Assyria", "Q41137", role="kept cuneiform", show=False)])
    st.state("damascus", active=True)
    st.state("aramaic", active=True, state="new", area=hull(DAMASCUS, BABYLON, (35.5, 32.0), (38.5, 36.5), km=90))

    st.step("pyrgi", "Phoenician and Etruscan side by side", "about 500 BC", """About 500 BC the Pyrgi tablets, three gold plates from Pyrgi on the
        Tyrrhenian coast, near the city of Caere, set a Phoenician text beside an Etruscan one in the dedication of a temple.
        They show the circle closing: the script that the Phoenicians had spread by sea lay on an Italian shore next to a
        descendant of its own Greek offspring. They also suggest that Carthage was involved in central Italy at the time. From
        the Etruscan letters came the Latin alphabet, from Greek also the Cyrillic, and from Aramaic the Hebrew, Syriac and
        Arabic scripts.""",
            date=when(-500, end=(-500,)), camera={"center": [11.5, 41.0], "zoom": 5.4},
            entities=[base, ent("Pyrgi Tablets", "Q1246014", role="Phoenician-Etruscan bilingual"),
                      ent(*ETRU, role="beside Phoenician at Pyrgi"),
                      ent("Ancient Carthage", "Q2429397", role="involved in central Italy", show=True)])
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
        city("kition", KITION, "Kition", name="Kition", qid="Q1743884", kind="port"),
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
        intro="""The Phoenician alphabet, of 22 consonant letters written from right to left, took shape on the Levantine coast,
            primarily in present-day Lebanon, as a direct continuation of the Proto-Canaanite script of Sinai and Canaan. It was
            one of the first alphabets, and its simplicity let common people learn to write at a time when other scripts needed
            long professional training. Carried across the Mediterranean by Phoenician merchants, it was adapted by Greeks, who
            turned some of its letters into vowels, and it gave rise to the Aramaic script of the Middle East. This story follows
            the main steps of that spread to about 500 BC, through the inscriptions that mark it.""",
        outcome="By 500 BC the letters had travelled from Byblos to Cádiz and Etruria, and given rise to the Greek and Aramaic scripts, ancestors of the Latin, Cyrillic, Hebrew and Arabic alphabets among others.",
        uncertainty="""All sea lanes, the inland lane to the Syro-Hittite courts and every area of use are reconstructions. The
            script is said to have originated in the Late Bronze Age, but the name Phoenician is given by convention to
            inscriptions from about 1050 BC; none is securely dated to the 11th century, and the Ahiram sarcophagus's date is
            disputed. The Greek adoption is put conventionally around 800 BC, or probably in the 8th century; besides Euboea and
            Crete, one account places it, for Greeks and Phrygians alike, on the Levantine coast and in North Syria in the 10th to
            8th centuries BC. The alphabets of Asia Minor are generally taken as offshoots of archaic Greek, yet several are also
            counted as direct descendants of Phoenician. Whether Greek letters played a part in the Paleohispanic scripts is not
            known. Carthage's rise is dated differently: the western colonies came under its control in the 7th century BC by one
            account, while others have it independent of Tyre in the 7th century or only in the mid-6th, and Phoenician control
            of southern Iberia ending by the 6th century, with Carthage filling the gap later. One account lists Brahmi among the
            descendants of Aramaic, but Georg Bühler's 1898 proposal of that origin has never been proven conclusively, so the
            story stops short of India.""",
        legend=[{"swatch": "#b45309", "label": "Phoenician use", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Greek-derived use", "style": "fill"},
                {"swatch": "#047857", "label": "Etruscan, Iberian and Aramaic use", "style": "fill"},
                {"swatch": "#b45309", "label": "Sea lane (reconstructed)", "style": "line"}],
        sources=[{"title": "Phoenician alphabet — Wikipedia", "url": "https://en.wikipedia.org/wiki/Phoenician_alphabet", "kind": "web"},
                 {"title": "Greek alphabet — Wikipedia", "url": "https://en.wikipedia.org/wiki/Greek_alphabet", "kind": "web"},
                 {"title": "Phoenicia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Phoenicia", "kind": "web"},
                 {"title": "Euboea — Wikipedia", "url": "https://en.wikipedia.org/wiki/Euboea", "kind": "web"},
                 {"title": "Etruscan alphabet — Wikipedia", "url": "https://en.wikipedia.org/wiki/Etruscan_alphabet", "kind": "web"},
                 {"title": "Paleohispanic scripts — Wikipedia", "url": "https://en.wikipedia.org/wiki/Paleohispanic_scripts", "kind": "web"},
                 {"title": "Aramaic alphabet — Wikipedia", "url": "https://en.wikipedia.org/wiki/Aramaic_alphabet", "kind": "web"}],
        sides=[{"id": "ph", "name": "Phoenician", "color": "#b45309", "polity": {"name": PHOEN[0], "wikidata": PHOEN[1]}},
               {"id": "gr", "name": "Greek", "color": "#1d4ed8"},
               {"id": "et", "name": "Etruscan", "color": "#047857"},
               {"id": "ib", "name": "Iberian", "color": "#7c3aed"},
               {"id": "ar", "name": "Aramaic", "color": "#be123c"}],
        units=[{"id": "traders", "side": "ph", "kind": "merchant_ship", "label": "Phoenician traders"},
               {"id": "greeks", "side": "gr", "kind": "merchant_ship", "label": "Greek seafarers"}],
        features=features,
    )
