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
PYLOS = (21.695, 37.027)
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
NILE_MOUTH = (31.84, 31.56)
GAZA = (34.45, 31.5)
ACRE = (35.07, 32.93)

LEG1 = [LUKKA, (31.5, 35.7), (33.0, 35.2), ENKOMI]
LEG2 = [ENKOMI, (34.8, 35.3), UGARIT]
LEG3 = [UGARIT, (34.6, 34.0), (33.5, 32.8), (32.0, 31.6), NILE_MOUTH]

HITTITES = ("Hittites", "Q5406")
MYC = ("Mycenaean Greece", "Q181264")
EGYPT = ("Egyptian Empire", "Q180568")
ASSYRIA = ("Middle Assyrian Empire", "Q12642600")
SEAP = ("Sea Peoples", "Q193850")


def build() -> dict:
    st = Story()

    st.step("world", "A connected world", "About 1200 BC", """Around 1200 BC the eastern Mediterranean was bound together by palaces, treaties and shipping. The Hittite kingdom held Anatolia and part of northern Syria. Mycenaean palaces ruled the Aegean and the Peloponnese. Egypt's New Kingdom still claimed Canaan, and the Middle Assyrian Empire had destroyed Mitanni and annexed much of the Hittite empire. Cyprus exported copper, and Ugarit ruled a mercantile coastal kingdom. Within about fifty years most of these arrangements would be gone, and this story follows the sequence of failures and what survived, region by region.""",
            date=when(-1200, end=(-1200, 12)), camera={"center": [30.0, 36.0], "zoom": 3.4},
            entities=[ent(*HITTITES, role="Anatolian great kingdom", show=True), ent(*MYC, role="palace states of the Aegean", show=True),
                      ent(*EGYPT, role="held Canaan", show=True), ent(*ASSYRIA, role="rising power", show=True)])
    for f in ("hattusa", "mycenae", "ugarit", "ashkelon", "enkomi"):
        st.state(f, active=True)

    st.step("anatolia", "Hattusa burns", "About 1200 BC", """The Hittite state was already fraying under famine, plague and civil strife when its capital Hattusa was burned at a date the evidence does not fix; it may have been abandoned first. Karaoglan, near Ankara, burned with its dead left unburied. Many Anatolian sites show destruction layers of this age. Troy was rebuilt at once, while Kaymakci was abandoned. Some evidence suggests the Phrygians arrived in Anatolia in these years, possibly through the Bosporus or over the Caucasus.""",
            date=when(-1200, 6, end=(-1190,)), camera={"center": [31.0, 38.5], "zoom": 5.0}, entities=[ent(*HITTITES, role="kingdom dissolving", show=True), ent("Hattusa", "Q181007", role="capital"), ent("Troy", "Q22647", role="rebuilt after damage")])
    st.state("hattusa", active=True, state="burning")
    st.state("karaoglan", active=True, state="burning")
    st.state("anatoliazone", active=True, state="disrupted", area=hull(HATTUSA, KARAOGLAN, TROY, MILETUS, (34.9, 36.9), km=60))

    st.step("cyprus", "Cyprus and the Lukka coast", "About 1200 BC", """Cyprus, home of the copper-rich kingdom of Alashiya, shows a mixed picture. Hittite forces had briefly invaded the island under Tudhaliya IV, and his son Suppiluliuma II reconquered it around 1200 BC. Maa Palaeokastro is the only settlement with clear evidence of destruction around 1200 BC, likely in an attack by raiders the excavators could not name. Pyla Kokkinokremmos and other sites were abandoned without destruction, and Kition and Paphos prospered after 1200. The Lukka, a south-western Anatolian people with ties to Cyprus, were among the groups now called the Sea Peoples.""",
            date=when(-1200, 9, end=(-1185,)), entities=[ent("Alashiya", "Q1760729", role="Bronze Age kingdom on Cyprus"), ent(*SEAP, role="raiders and migrants")])
    st.state("maa", active=True, state="destroyed")
    st.put("seap", start=list(LUKKA), at=list(ENKOMI), move="sail", via=LEG1[1:-1])
    conj(st)
    st.state("route", active=True, line=sea_chain(LEG1))

    st.step("drought", "Dry years", "About 1198 BC", """Juniper tree rings in Anatolia show a severe dry period from about 1198 to 1196 BC, and around the Dead Sea the groundwater level fell by more than fifty metres toward the end of the second millennium BC. Other studies see a slow shift to a drier climate over several generations rather than one crisis, and plant remains from Syria show little sign of water stress. Drought, famine and plague are among the causes scholars weigh, alongside earthquakes, invasion and changes in warfare; none has won general agreement, and a combination of factors is thought likely.""",
            date=when(-1198, end=(-1196,)), camera={"center": [30.0, 37.0], "zoom": 4.2}, entities=[ent(*HITTITES, role="strained by famine")])
    st.state("stress", active=True, state="disrupted")

    st.step("greece", "The palaces fall", "About 1190 BC", """In Greece no Mycenaean palace survived, except perhaps the fortifications of the Athenian Acropolis. Thebes, one of the earliest to fall, had its palace sacked repeatedly between 1300 and 1200 BC and finally destroyed by fire. Mycenae, destroyed by an earthquake in 1250 BC and rebuilt, was ruined by a series of major fires in 1190 BC; Robert Drews suggests an attack, while Eric Cline points to the lack of evidence for one. At Tiryns an earthquake in 1200 BC destroyed much of the city and its palace, though it was likely still inhabited for some time. The palace at Pylos was destroyed by an intense fire, and its tablets mention watchers guarding the coast, though Eric Cline notes they do not say what was being watched for. Athens declined, up to ninety percent of small Peloponnesian sites were abandoned, and the Greek Dark Ages began. Food shortage, failing trade and attack have all been proposed as causes.""",
            date=when(-1190, end=(-1150,)), entities=[ent(*MYC, role="palace system ends", show=True), ent("Mycenae", "Q132564", role="burned"), ent("Tiryns", "Q217379", role="damaged"), ent("Palace of Nestor", "Q2047396", role="palace at Pylos")])
    st.state("stress", active=False)
    st.state("mycenae", active=True, state="burning")
    st.state("thebes", active=True, state="destroyed")
    st.state("greecezone", active=True, state="disrupted", area=hull(THEBES, ATHENS, MYCENAE, TIRYNS, PYLOS, km=45))

    st.step("ugarit", "Ugarit's last letters", "About 1190 BC", """At Ugarit the last king Ammurapi wrote that enemy ships had come, cities were burned, his army was in Hatti and his fleet in Lukka. Eshuwara, the senior governor of Cyprus, answered that the people and ships of Ugarit's own country had done this, and wrote "Be aware!" Ugarit was sacked, with arrowheads strewn in the streets, and it had fallen by about 1178 BC, the eighth year of Ramesses III. Emar on the Euphrates was emptied and its monuments destroyed between 1187 and 1175. Ugarit was clearly taken by assault, but the attacker is not known.""",
            date=when(-1190, end=(-1178,)), entities=[ent("Ugarit", "Q191369", role="sacked port"), ent(*SEAP, role="alleged attackers")])
    st.state("ugarit", active=True, state="destroyed")
    st.state("emar", active=True, state="abandoned")
    st.put("seap", at=list(UGARIT), move="sail", via=LEG2[1:-1])
    conj(st)
    st.state("route", line=sea_chain(LEG1, LEG2))
    st.state("syriazone", active=True, state="disrupted", area=hull(UGARIT, EMAR, km=30))

    st.step("babylon", "Assyria holds, Babylon falls back", "About 1185 BC", """Assyria was not threatened by the Sea Peoples and kept a stable monarchy and an efficient administration. In the twelfth century its provinces in Anatolia came under attack from the Mushki and those in the Levant from Arameans; Tiglath-Pileser I, who reigned from 1114 to 1076 BC, repelled them. Babylonia fared worse: Elamites under Shutruk-Nahhunte (about 1185–1155 BC) sacked Babylon, and Arameans and Suteans spread into it. Assyria withdrew toward its heartland only after 1056 BC, and asserted itself again from the late tenth century.""",
            date=when(-1185, end=(-1155,)), camera={"center": [40.0, 34.5], "zoom": 4.0}, entities=[ent(*ASSYRIA, role="survived", show=True), ent("Tiglath-Pileser I", "Q296295", role="king, later"), ent("Babylonia", "Q47690", role="sacked")])
    st.state("babylon", active=True, state="destroyed")
    st.state("assyriacore", active=True, state="held", area=hull(ASHUR, NINEVEH, (41.0, 36.7), km=70))

    st.step("egypt", "Ramesses III and the Delta", "About 1178 BC", """Under Ramesses III, Peleset, Tjeker, Shardana and Denyen attacked Egypt by land and sea. His army first defeated them on land in the Battle of Djahy, on Egypt's easternmost frontier; then in the Battle of the Delta he drew their ships into the mouth of the Nile, where a fleet waited in ambush and archers lined the shores. The defeat of the Sea Peoples, Libyans and Nubians secured Egypt's frontiers, but the cost of his wars nearly bankrupted the treasury.""",
            date=when(-1178, end=(-1175,)), entities=[ent("Ramesses III", "Q1528", role="pharaoh"), ent(*EGYPT, role="survived", show=True), ent(*SEAP, role="invaders in Egyptian record")])
    st.put("seap", at=list(NILE_MOUTH), move="sail", via=LEG3[1:-1])
    conj(st)
    st.put("egypt", start=list(DELTA), at=[31.7, 31.45], move="march")
    st.state("route", line=sea_chain(LEG1, LEG2, LEG3))

    st.step("settle", "Settlement on the coast", "Reign of Ramesses III", """After his victories Ramesses III settled the Sea Peoples in southern Canaan as subject peoples. Philistines were allowed to resettle the coastal strip from Gaza to Joppa, Denyen settled from Joppa to Acre, and Tjekker in Acre. As the Story of Wenamun shows, these sites soon achieved independence. Ashkelon and many other southern Levantine towns were not burned to the ground around 1200, and trade with other regions continued.""",
            date=when(-1175, end=(-1155,)), entities=[ent("Philistines", "Q193776", role="settled Gaza to Joppa"), ent("Ashkelon", "Q60956", role="coastal city")])
    st.hide("seap")
    st.put("egypt", at=list(GAZA), move="march", via=[(32.6, 30.95), (33.8, 31.05), (34.25, 31.25)])
    conj(st)
    st.state("philistia", active=True, state="new", area=hull(GAZA, JAFFA, ASHKELON, (34.6, 31.9), km=20))
    st.state("dan", active=True, state="new", area=hull(JAFFA, ACRE, (35.0, 32.5), km=15))

    st.step("withdraw", "Egypt leaves Canaan", "About 1150 BC", """Over about a century Egypt withdrew from the southern Levant. Many garrisons such as Deir al-Balah, Tel Mor and Tell Jemmeh were abandoned without destruction. Others fell: the garrison at Aphek was destroyed, likely by warfare, at the end of the thirteenth century, the Egyptian gate at Jaffa between 1134 and 1115, and Beit She'an was partly destroyed in the mid-twelfth century, perhaps by earthquake. Deir Alla was destroyed about 1150, likely by an earthquake. Lachish and Megiddo show no general destruction.""",
            date=when(-1150), camera={"center": [35.2, 32.6], "zoom": 6.0}, entities=[ent(*EGYPT, role="withdrawing", show=True), ent("Canaan", "Q163329", role="former province"), ent("Ashkelon", "Q60956", role="garrison abandoned")])
    st.hide("egypt")
    st.state("aphek", active=True, state="destroyed")
    st.state("jaffa", active=True, state="destroyed")
    st.state("deiralla", active=True, state="destroyed")
    st.state("egyptzone", active=True, state="disrupted", area=hull(APHEK, JAFFA, DEIRALLA, GAZA, km=30))

    st.step("after", "A new map", "About 1150 BC", """By about 1150 BC the old order had gone: no Hittite state, no Mycenaean palaces, Ugarit and Emar in ruins, and Egypt receding. Later, as the military presence of Egypt and Assyria waned, Phoenician cities gained autonomy. From the twelfth century Arameans spread across Syria, and the Philistines held the southern coast. Assyria and Egypt endured in weakened form. Many causes have been proposed, but none has won general agreement.""",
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
        region("stress", "affected", "Drought-stressed Anatolia", hull(HATTUSA, KARAOGLAN, (34.9, 36.9), (31.0, 37.5), km=60), side="hi"),
        region("anatoliazone", "affected", "Anatolian destruction zone", hull(HATTUSA, TROY, (34.9, 36.9), km=60), side="hi"),
        region("greecezone", "affected", "Aegean palace zone", hull(THEBES, PYLOS, km=45), side="my"),
        region("syriazone", "affected", "Ugarit and Emar destroyed", hull(UGARIT, EMAR, km=30), side="hi"),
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
        intro="""Between about 1200 and 1150 BC the palace world of the eastern Mediterranean broke apart. Anatolia's Hittite capital burned, the Mycenaean palaces of Greece and the Syrian cities of Ugarit and Emar were destroyed, and Egypt survived costly wars, including against the Sea Peoples, before withdrawing from Canaan. Assyria endured and the Phoenician cities gained autonomy. This story follows the sequence region by region, from drought and burning to the new order of the Iron Age. The causes are still argued: climate, earthquakes, famine, migration and war have all been proposed, and none has won general agreement.""",
        outcome="By about 1150 BC the Hittite kingdom and the Mycenaean palace system were gone and Egypt was receding, while Assyria endured and the Phoenician cities and coastal Philistines gained new roles.",
        uncertainty="The Sea Peoples' route, the Egyptian army's moves and the extent of the damaged zones are reconstructions. Most of the Sea Peoples appear to have travelled by land, and recent work tends to see them as refugees from a crisis already under way rather than its main cause. Jesse Millek finds that of 153 destruction events ascribed to about 1200 BC, 94 (61%) were misdated, assumed on little evidence or never happened. Hattusa may already have been abandoned when it burned; destruction dates at Ugarit and Emar span a decade or more; the cause of the fires at Mycenae is disputed. Ramesses III's eighth year is put at 1178 BC in one account and 1175 BC in another; the groups named for that attack differ, one list giving Shardana and another Shekelesh and Weshesh; and the land battle is placed only in Djahy, on Egypt's easternmost frontier in what is now southern Lebanon. The fire at the palace of Pylos is dated around 1180 BC in one account and around 1250 BC in another. Ashkelon appears both among sites not burned around 1200 BC and among states destroyed in this period. Assyria is described both as surviving the collapse intact and as temporarily weakened. The Elamite sack of Babylon is dated only by the years given for Shutruk-Nahhunte, about 1185 to 1155 BC.",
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
