"""Late Bronze Age collapse, 1200-1150 BC — map story builder (schema 3, event).
Sources: Wikipedia 'Late Bronze Age collapse' (Anatolia, Cyprus, Greece, Egypt, Levant, Syria, Mesopotamia, causes), read through brief/research.
Anchors: towns and sites from OSM/Wikidata points via `places`; Hattusa, Ugarit, Mycenae, Tiryns, Troy, Ashkelon from their P625.
Reconstructed: the Sea Peoples' route and moves, the damaged-zone regions, and the Egyptian army's moves."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

HATTUSA = (34.615, 40.020)
KARAOGLAN = (32.83, 39.74)
TROY = (26.239, 39.958)
MILETUS = (27.28, 37.53)
LUKKA = (30.0, 36.3)
ENKOMI = (33.87, 35.166)
MAA = (32.363, 34.855)
KITION = (33.63, 34.92)
UGARIT = (35.786, 35.602)
EMAR = (38.11, 35.987)
CARCHEMISH = (38.015, 36.83)
THEBES = (23.318, 38.32)
ATHENS = (23.735, 37.976)
MYCENAE = (22.756, 37.731)
TIRYNS = (22.80, 37.60)
PYLOS = (21.696, 36.914)
ASHKELON = (34.566, 31.666)
APHEK = (34.883, 32.083)
JAFFA = (34.751, 32.044)
BEITSHEAN = (35.497, 32.497)
DEIRALLA = (35.621, 32.198)
HAZOR = (35.569, 33.018)
LACHISH = (34.841, 31.561)
BABYLON = (44.432, 32.545)
ASHUR = (43.261, 35.455)
NINEVEH = (43.162, 36.356)
DELTA = (31.3, 31.3)
GAZA = (34.45, 31.5)
ACRE = (35.07, 32.93)

LEG1 = [LUKKA, (31.5, 35.7), (33.0, 35.2), ENKOMI]
LEG2 = [ENKOMI, (34.8, 35.3), UGARIT]
LEG3 = [UGARIT, (34.6, 34.0), (33.5, 32.8), (32.0, 31.6), DELTA]

HITTITES = ("Hittites", "Q5406")
MYC = ("Mycenaean Greece", "Q181264")
EGYPT = ("Egyptian Empire", "Q180568")
ASSYRIA = ("Middle Assyrian Empire", "Q12642600")
SEAP = ("Sea Peoples", "Q193850")


def build() -> dict:
    st = Story()

    st.step("world", "A connected world", "About 1200 BC", """Around 1200 BC the eastern Mediterranean was bound together by palaces, treaties and shipping. The Hittite kingdom held Anatolia and part of northern Syria. Mycenaean palaces ruled the Aegean and the Peloponnese. Egypt's New Kingdom still claimed Canaan, and Assyria was growing in the upper Tigris. Cyprus exported copper, Ugarit ran a busy port. Within about fifty years most of these arrangements would be gone, and this story follows the sequence of failures and what survived, region by region.""",
            date=when(-1200, end=(-1200, 12)), camera={"center": [30.0, 36.0], "zoom": 3.4},
            entities=[ent(*HITTITES, role="Anatolian great kingdom", show=True), ent(*MYC, role="palace states of the Aegean", show=True),
                      ent(*EGYPT, role="held Canaan", show=True), ent(*ASSYRIA, role="rising power", show=True)])
    for f in ("hattusa", "mycenae", "ugarit", "ashkelon", "enkomi"):
        st.state(f, active=True)

    st.step("anatolia", "Hattusa burns", "About 1200 BC", """The Hittite state was already fraying under famine, plague and civil strife when its capital Hattusa was burned at a date the evidence does not fix; it may have been abandoned first. Karaoglan, near Ankara, burned with its dead left unburied. Many Anatolian sites show destruction layers of this age. Troy was rebuilt at once, while Kaymakci was abandoned. Some sources suggest the Phrygians entered Anatolia in these years, but the route is unsettled.""",
            date=when(-1200, 6, end=(-1190,)), camera={"center": [31.0, 38.5], "zoom": 5.0}, entities=[ent(*HITTITES, role="kingdom dissolving", show=True), ent("Hattusa", "Q181007", role="capital"), ent("Troy", "Q22647", role="rebuilt after damage")])
    st.state("hattusa", active=True, state="burning")
    st.state("karaoglan", active=True, state="burning")
    st.state("anatoliazone", active=True, state="disrupted", area=hull(HATTUSA, KARAOGLAN, TROY, MILETUS, (34.9, 36.9), km=60))

    st.step("cyprus", "Cyprus and the Lukka coast", "About 1200 BC", """Cyprus shows a mixed picture. Hittite forces had briefly invaded the island under Tudhaliya IV, and his son Suppiluliuma II is said to have retaken it around 1200 BC. Only Maa Palaeokastro bears clear signs of attack, by raiders the excavators could not name. Pyla Kokkinokremmos and other sites were left without destruction, and Kition and Paphos prospered after 1200. In the story the Sea Peoples are first shown off the Lukka coast, a reconstruction from Egyptian and Ugaritic texts.""",
            date=when(-1200, 9, end=(-1185,)), entities=[ent("Cyprus", "Q229", role="copper island"), ent(*SEAP, role="seaborne raiders and migrants")])
    st.state("maa", active=True, state="destroyed")
    st.put("seap", start=list(LUKKA), at=list(ENKOMI), move="sail", via=LEG1[1:-1])
    conj(st)
    st.state("route", active=True, line=sea_chain(LEG1))

    st.step("drought", "Dry years", "About 1198 BC", """Several kinds of evidence point to a run of dry years around the end of the thirteenth century. Juniper tree rings in Anatolia show a severe dry spell from about 1198 to 1196 BC, and the Dead Sea's groundwater level fell by more than fifty metres by the close of the millennium. Drought, famine and plague are among the causes scholars weigh, alongside earthquakes, invasion and changes in warfare. None of them is proven to have acted alone, and the shaded zone only marks where such stress is argued to have fallen.""",
            date=when(-1198, end=(-1196,)), camera={"center": [30.0, 37.0], "zoom": 4.2}, entities=[ent(*HITTITES, role="strained by famine")])
    st.state("stress", active=True, state="disrupted")

    st.step("greece", "The palaces fall", "About 1190 BC", """In Greece no Mycenaean palace survived. Thebes was sacked and burned. Mycenae burned in 1190 BC after an earlier earthquake, and Tiryns suffered a quake near 1200; fire is certain there, its cause is not, since archaeologists find little proof of attack. Athens shrank and up to ninety percent of small Peloponnesian sites were abandoned. Earthquakes, drought and conflict all have advocates, and the Greek Dark Ages began.""",
            date=when(-1190, end=(-1150,)), entities=[ent(*MYC, role="palace system ends", show=True), ent("Mycenae", "Q132564", role="burned"), ent("Tiryns", "Q217379", role="damaged"), ent("Pylos", "Q7263152", role="palace centre")])
    st.state("stress", active=False)
    st.state("mycenae", active=True, state="burning")
    st.state("thebes", active=True, state="destroyed")
    st.state("greecezone", active=True, state="disrupted", area=hull(THEBES, ATHENS, MYCENAE, TIRYNS, PYLOS, km=45))

    st.step("ugarit", "Ugarit's last letters", "About 1190 BC", """At Ugarit the last king Ammurapi wrote that enemy ships had come, cities were burned, his army was in Hatti and his fleet in Lukka. Cyprus's governor replied with warnings. Ugarit was sacked, with arrowheads strewn in the streets, and it had fallen by about 1178 BC, the eighth year of Ramesses III. Emar on the Euphrates was emptied and its monuments destroyed between 1187 and 1175. Who attacked Ugarit is unknown; the map shows the fleet there by reconstruction.""",
            date=when(-1190, end=(-1178,)), entities=[ent("Ugarit", "Q191369", role="sacked port"), ent(*SEAP, role="alleged attackers")])
    st.state("ugarit", active=True, state="destroyed")
    st.state("emar", active=True, state="abandoned")
    st.put("seap", at=list(UGARIT), move="sail", via=LEG2[1:-1])
    conj(st)
    st.state("route", line=sea_chain(LEG1, LEG2))
    st.state("syriazone", active=True, state="disrupted", area=hull(UGARIT, EMAR, CARCHEMISH, (36.4, 36.2), km=50))

    st.step("babylon", "Assyria holds, Babylon falls back", "About 1185 BC", """Assyria came through intact. Its provinces in Anatolia and the Levant were pressed by Mushki and Arameans, and Tiglath-Pileser I repelled these attacks. Babylonia fared worse: Elamites under Shutruk-Nahhunte sacked Babylon, and Arameans and Suteans spread into it. Assyria withdrew toward its heartland only after 1056, and later rose again. The Elamite attack is placed from the reign dates given as 1185 to 1155.""",
            date=when(-1185, end=(-1155,)), camera={"center": [40.0, 34.5], "zoom": 4.0}, entities=[ent(*ASSYRIA, role="survived", show=True), ent("Tiglath-Pileser I", "Q296295", role="king, later"), ent("Babylonia", "Q47690", role="sacked")])
    st.state("babylon", active=True, state="destroyed")
    st.state("assyriacore", active=True, state="held", area=hull(ASHUR, NINEVEH, (41.0, 36.7), km=70))

    st.step("egypt", "Ramesses III and the Delta", "About 1178 BC", """Egyptian records of Ramesses III describe attacks by Peleset, Tjeker, Shardana and Denyen in what are called the Battle of Djahy and the Battle of the Delta. The pharaoh claimed victory, and the defence kept Egypt's frontiers, yet the wars strained the treasury. The Egyptian inscriptions give the land and sea approach but not a mapped path, so the army and the fleet are drawn on conjectural lines through Djahy to the Nile mouths.""",
            date=when(-1178, end=(-1175,)), entities=[ent("Ramesses III", "Q1528", role="pharaoh"), ent(*EGYPT, role="survived", show=True), ent(*SEAP, role="invaders in Egyptian record")])
    st.put("seap", at=[32.3, 31.55], move="sail", via=LEG3[1:-1])
    conj(st)
    st.put("egypt", start=list(DELTA), at=[31.7, 31.45], move="march")
    st.state("route", line=sea_chain(LEG1, LEG2, LEG3))

    st.step("settle", "Settlement on the coast", "About 1170 BC", """After the victories, the Egyptian account has Philistines allowed to settle the coastal strip from Gaza to Joppa, Denyen from Joppa to Acre and Tjekker at Acre. Several settlements soon acted independently, as the story of Wenamun shows. Ashkelon and many other southern Levantine towns show no great burning around 1200, and trade with other regions appears to have continued. The shaded strips are approximations of the Egyptian text.""",
            date=when(-1170, end=(-1150,)), entities=[ent("Philistines", "Q193776", role="settled Gaza to Joppa"), ent("Ashkelon", "Q60956", role="coastal city")])
    st.hide("seap")
    st.put("egypt", at=list(GAZA), move="march", via=[(32.7, 31.3)])
    conj(st)
    st.state("philistia", active=True, state="new", area=hull(GAZA, JAFFA, ASHKELON, (34.6, 31.9), km=20))
    st.state("dan", active=True, state="new", area=hull(JAFFA, ACRE, (35.0, 32.5), km=15))

    st.step("withdraw", "Egypt leaves Canaan", "About 1150 BC", """Over about a century Egypt withdrew from the southern Levant. Many garrisons such as Deir al-Balah, Tel Mor and Tell Jemmeh were abandoned without destruction. Others fell: the garrison at Aphek was destroyed by warfare about 1200, the Jaffa gate between 1134 and 1115, and Beit She'an was partly destroyed in the mid-twelfth century, perhaps by earthquake. Deir Alla fell about 1150, probably to a quake. Lachish and Megiddo show no general destruction.""",
            date=when(-1150), camera={"center": [35.2, 32.6], "zoom": 6.0}, entities=[ent(*EGYPT, role="withdrawing", show=True), ent("Canaan", "Q163329", role="former province"), ent("Ashkelon", "Q60956", role="garrison abandoned")])
    st.hide("egypt")
    st.state("aphek", active=True, state="destroyed")
    st.state("jaffa", active=True, state="destroyed")
    st.state("deiralla", active=True, state="destroyed")
    st.state("egyptzone", active=True, state="disrupted", area=hull(APHEK, JAFFA, DEIRALLA, GAZA, km=30))

    st.step("after", "A new map", "About 1150 BC", """By 1150 BC the old order had gone: no Hittite state, no Mycenaean palaces, Egypt shrunk, Ugarit and Emar in ruins. Phoenician cities gained autonomy as Egypt and Assyria drew back. Arameans spread across Syria and the Philistines held the coast. Assyria and Egypt endured in weakened form. Theories of the cause range widely and the sources do not settle among them.""",
            date=when(-1150, end=(-1150, 12)), camera={"center": [32.0, 36.0], "zoom": 3.4},
            entities=[ent("Phoenicia", "Q41642", role="gained autonomy", show=True), ent("Greek Dark Ages", "Q210443", role="Aegean aftermath"), ent(*ASSYRIA, show=True), ent(*EGYPT, show=True)])

    features = [
        city("hattusa", HATTUSA, "Hattusa", name="Hattusa", qid="Q181007", kind="city"),
        city("karaoglan", KARAOGLAN, "Karaoglan", name="Karaoglan", kind="site"),
        city("mycenae", MYCENAE, "Mycenae", name="Mycenae", qid="Q132564", kind="city"),
        city("thebes", THEBES, "Thebes", name="Thebes", kind="city"),
        city("ugarit", UGARIT, "Ugarit", name="Ugarit", qid="Q191369", kind="port"),
        city("emar", EMAR, "Emar", name="Emar", kind="city"),
        city("ashkelon", ASHKELON, "Ashkelon", name="Ashkelon", qid="Q60956", kind="port"),
        city("enkomi", ENKOMI, "Enkomi", name="Enkomi", kind="port"),
        city("maa", MAA, "Maa Palaeokastro", name="Maa Palaeokastro", kind="site"),
        city("aphek", APHEK, "Aphek", name="Aphek", kind="site"),
        city("jaffa", JAFFA, "Jaffa", name="Jaffa", kind="port"),
        city("deiralla", DEIRALLA, "Deir Alla", name="Deir Alla", kind="site"),
        city("babylon", BABYLON, "Babylon", name="Babylon", kind="city"),
        march("route", "Sea Peoples' route (reconstructed)", sea_chain(LEG1), route_kind="migration"),
        region("stress", "affected", "Drought-stressed Anatolia and Levant", hull(HATTUSA, KARAOGLAN, (34.9, 36.9), (31.0, 37.5), km=60), side="sp"),
        region("anatoliazone", "affected", "Anatolian destruction zone", hull(HATTUSA, TROY, (34.9, 36.9), km=60), side="hi"),
        region("greecezone", "affected", "Aegean palace zone", hull(THEBES, PYLOS, km=45), side="my"),
        region("syriazone", "affected", "Syrian destruction zone", hull(UGARIT, EMAR, km=50), side="sp"),
        region("philistia", "spread", "Philistine coast", hull(GAZA, JAFFA, km=20), side="sp"),
        region("dan", "spread", "Denyen and Tjeker coast", hull(JAFFA, ACRE, km=15), side="sp"),
        region("assyriacore", "extent", "Assyrian heartland", hull(ASHUR, NINEVEH, km=70), side="as"),
        region("egyptzone", "affected", "Egyptian garrison zone", hull(APHEK, DEIRALLA, km=30), side="eg"),
    ]
    return st.doc(
        schema=3, slug="late-bronze-age-collapse", kind="event",
        entity={"name": "Late Bronze Age collapse", "wikidata": "Q1059758"},
        title="Late Bronze Age collapse, 1200–1150 BC", date_label="1200–1150 BC", year=-1200,
        period={"start": {"year": -1200}, "end": {"year": -1150}},
        camera={"center": [30.0, 36.0], "zoom": 3.4},
        intro="""Between about 1200 and 1150 BC the palace world of the eastern Mediterranean broke apart. Anatolia's Hittite capital burned, the Mycenaean palaces of Greece were destroyed, Ugarit and other Syrian cities were sacked, and Egypt survived only after costly wars against seaborne invaders and withdrew from Canaan. Assyria endured and the Phoenician cities gained freedom. This story replays the sequence region by region, from drought and burning to the new map of the Iron Age. The causes are still argued: climate, earthquakes, famine, migration and war all have advocates, and the map shows effects, not a single cause.""",
        outcome="By 1150 BC the Hittite kingdom and Mycenaean palace system were gone and Egypt had receded, while Assyria, Phoenicia and the coastal Philistines took new roles.",
        uncertainty="The Sea Peoples' route and moves are reconstructions from Egyptian and Ugaritic texts, as are the shaded damage zones and the Egyptian army's moves. Hattusa may have been abandoned before burning; dates of destruction at Ugarit and Emar span a decade or more; the causes of the fires at Mycenae and Tiryns are disputed; Cyprus shows little destruction. The Elamite sack of Babylon is dated from reign years, not a fixed year.",
        legend=[{"swatch": "#b45309", "label": "Sea Peoples' route (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Destruction or stress zone", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Surviving heartland", "style": "fill"}],
        sources=[{"title": "Late Bronze Age collapse — Wikipedia", "url": "https://en.wikipedia.org/wiki/Late_Bronze_Age_collapse", "kind": "web"}],
        sides=[{"id": "sp", "name": "Sea Peoples", "color": "#b45309", "polity": {"name": SEAP[0], "wikidata": SEAP[1]}},
               {"id": "hi", "name": "Hittites", "color": "#7c3aed", "polity": {"name": HITTITES[0], "wikidata": HITTITES[1]}},
               {"id": "my", "name": "Mycenaean Greece", "color": "#0d9488", "polity": {"name": MYC[0], "wikidata": MYC[1]}},
               {"id": "eg", "name": "Egypt", "color": "#ca8a04", "polity": {"name": EGYPT[0], "wikidata": EGYPT[1]}},
               {"id": "as", "name": "Assyria", "color": "#1d4ed8", "polity": {"name": ASSYRIA[0], "wikidata": ASSYRIA[1]}}],
        units=[{"id": "seap", "side": "sp", "kind": "fleet", "label": "Sea Peoples (conjectural)"},
               {"id": "egypt", "side": "eg", "kind": "army", "label": "Egyptian army"}],
        features=features,
    )
