"""The spread of the spoke-wheeled chariot, c. 1950-1000 BC — map story builder (schema 3, diffusion).
Sources: the Wikipedia articles Chariot, Sintashta culture and Hyksos, read through `brief` and `research`.
Anchors: sites from their own P625 (Arkaim, Kanesh, Avaris, Hattusa, Mycenae, Yinxu, the King's Grave at Kivik).
Reconstructed: every route (the sources name no paths), the Andronovo and Aegean areas, the unit moves.
Left out: nothing crosses the 180th meridian; the story stops at about 1000 BC."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

ARKAIM = (59.5715, 52.64926)     # P625, Sintashta-type settlement
KANESH = (35.63333, 38.85)       # Kultepe P625
HATTUSA = (34.61528, 40.01972)   # P625
AVARIS = (31.82253, 30.78623)    # P625
THEBES = (32.61028, 25.72056)    # P625
MYCENAE = (22.75611, 37.73083)   # P625
KADESH = (36.49803, 34.55549)    # P625 (battle story)
ANYANG = (114.31861, 36.1225)    # Yinxu P625, the Late Shang capital at Anyang
KIVIK = (14.23389, 55.6825)      # The King's Grave P625, near Kivik
ANDRONOVO = (55.7, 55.88333)     # P625 of the culture
BMAC = (64.15531, 37.30111)      # P625 of the Bactria-Margiana complex (Sintashta metal trade)
LEVANT = (36.0, 34.0)            # conjectural waypoint
AEGEAN = (26.5, 38.3)            # conjectural waypoint
COAST = [(35.15, 32.5), (34.6, 31.4), (34.0, 31.05), (33.3, 30.9), (32.6, 30.85)]  # inland of the coast road, Canaan to the Delta
STEPPE = [ARKAIM, (68.0, 50.5), (80.0, 47.0), (92.0, 43.5), (104.0, 39.5), ANYANG]
R_ANAT = [ARKAIM, (62.5, 47.5), (63.5, 42.0), BMAC, (58.5, 37.0), (54.5, 36.3), (48.5, 35.5), (43.5, 36.8), (39.5, 37.8), KANESH]
R_EGY = [LEVANT, *COAST, AVARIS]
R_GRE = [KANESH, (30.0, 38.8), AEGEAN, MYCENAE]
R_CHN = STEPPE
R_EU = [ARKAIM, (40.0, 52.0), (28.0, 53.5), KIVIK]

T = ("Sintashta culture", "Q656393")
AND = ("Andronovo culture", "Q459376")
HIT = ("Hittites", "Q5406")
HYK = ("Hyksos", "Q192319")
NK = ("New Kingdom", "Q180568")
MYC = ("Mycenaean Greece", "Q181264")
SHANG = ("Shang dynasty", "Q128938")
ZHOU = ("Zhou", "Q35216")
MIT = ("Mitanni", "Q178665")


def build() -> dict:
    st = Story()

    st.step("sintashta", "Burials in the southern Urals", "about 1950 BC",
            """The oldest known chariots come from burials of the Sintashta culture in what is now Chelyabinsk Oblast, dated to about 1950-1880 BC. The people lived in fortified settlements and mined copper on an unusual scale for the steppe. The enabling invention was the spoked wheel, which made light, horse-drawn chariots possible. The culture is considered a strong candidate for the origin of the technology, but Littauer and Crouwel (1996) and Raulwing and Burmeister (2012) class these finds as carts rather than true chariots.""",
            date=when(-1950, end=(-1880,)),
            camera={"center": [58.0, 53.0], "zoom": 5.0},
            entities=[ent(*T, role="earliest chariot burials", show=True)])
    st.state("arkaim", active=True)
    st.state("origin", active=True, state="peak", area=hull(ARKAIM, (61.4, 55.16), (58.0, 51.5), km=120))
    st.put("steppe", start=list(ARKAIM), at=list(ARKAIM))

    st.step("kanesh", "A seal at Kanesh", "about 1900 BC",
            """Cylinder seals from Kultepe in central Anatolia, dated to about 1900 BC, show chariots, so the vehicle was known in the Near East almost as early as in the Urals. Much Sintashta metal went to the cities of the Bactria-Margiana complex in Central Asia, a trade that linked the steppe to the metal markets of Iran and Mesopotamia, and those trade routes later carried horses and chariots from the steppe into the Near East. The way the vehicle reached Anatolia by 1900 BC is reconstructed along that link.""",
            date=when(-1900),
            camera={"center": [50.0, 44.0], "zoom": 3.2},
            entities=[ent(*T, show=True), ent("Kanesh", "Q538605", role="seal evidence")])
    st.state("kanesh", active=True)
    st.state("ranat", active=True, line=chain(R_ANAT))
    st.put("steppe", at=list(KANESH), move="spread", via=R_ANAT[1:-1])
    conj(st)

    st.step("andronovo", "The steppe belt", "about 1800 BC",
            """The earliest fully developed spoke-wheeled horse chariots come from chariot burials at Andronovo (Timber-Grave) sites of the Sintashta-Petrovka culture in Russia and Kazakhstan, from around 2000 BC. The Andronovo culture, a collection of similar local Late Bronze Age cultures of about 2000-1150 BC, was at first limited to the northern and western steppes of the southern Urals and Kazakhstan. Through its Alakul, Fedorovo and Alekseyevka phases it moved east as far as the upper Yenisei, and its sites reached south into Tajikistan and Uzbekistan.""",
            date=when(-1800),
            camera={"center": [68.0, 50.0], "zoom": 3.8},
            entities=[ent(*AND, role="steppe heirs of Sintashta", show=True)])
    st.state("andronovo", active=True, area=hull(ARKAIM, ANDRONOVO, (70.0, 52.0), (68.0, 46.0), (60.0, 47.0), km=250))
    st.state("origin", state="recovered")
    st.hide("steppe")

    st.step("hyksos", "Into the Nile Delta", "about 1650 BC",
            """Chariot use reached Egypt around 1650 BC, in the time of the Hyksos, the Fifteenth Dynasty kings who ruled from Avaris in the Nile Delta. They have been credited with bringing the horse and chariot to Egypt, a disputed theory: their horse burials suggest it, but no archaeological, pictorial or textual evidence shows that they possessed chariots. The Hyksos did not hold all of Egypt; they coexisted with the Sixteenth and Seventeenth Dynasties, based at Thebes.""",
            date=when(-1650, end=(-1550,)),
            camera={"center": [34.0, 32.0], "zoom": 5.2},
            entities=[ent(*HYK, role="credited, disputedly, with bringing the chariot", show=True)])
    st.state("avaris", active=True)
    st.state("thebes", active=True)
    st.state("regy", active=True, line=chain(R_EGY))
    st.put("hyksos", start=list(LEVANT), at=list(AVARIS), move="spread", via=R_EGY[1:-1])
    conj(st)

    st.step("mycenae", "Mycenaean Greece adopts it", "about 1600 BC",
            """The Mycenaean Greeks used chariots heavily from about 1600 BC, most probably copying the Hittites. Linear B tablets from the palaces list chariots in large inventories, even noting which were stored in pieces. The rocky terrain of the Greek mainland was unsuitable for wheeled vehicles, and later Greeks used chariots in games and processions, notably for races at the Olympic and Panathenaic Games.""",
            date=when(-1600),
            camera={"center": [28.0, 38.5], "zoom": 5.2},
            entities=[ent(*MYC, role="adopted the chariot", show=True), ent(*HIT, role="probable source")])
    st.state("mycenae", active=True)
    st.state("hattusa", active=True)
    st.hide("hyksos")
    st.state("rgre", active=True, line=chain(R_GRE))
    st.put("myc", start=list(HATTUSA), at=list(MYCENAE), move="spread", via=R_GRE[1:-1])
    conj(st)

    st.step("ahmose", "Egyptian chariots after the Hyksos", "about 1550 BC",
            """Warfare between the Hyksos and the late Seventeenth Dynasty ended with Ahmose I defeating them and founding the Eighteenth Dynasty. Chariots are first mentioned at the close of Hyksos rule, by Ahmose, son of Ebana, as ridden by Egyptians in the war against them, though they do not appear to have played a large part in the Hyksos expulsion. Egyptians used the chariot as a mobile archery platform, with a driver and an archer in each, and invented the yoke-saddle harness around 1500 BC. The best preserved Egyptian chariots, four from the tomb of Tutankhamun, come from the same Eighteenth Dynasty.""",
            date=when(-1550, end=(-1500,)),
            camera={"center": [32.5, 29.5], "zoom": 5.4},
            entities=[ent(*NK, role="Egypt after the Hyksos", show=True), ent(*HYK, role="defeated")])
    st.state("avaris", state="captured", by="egypt")
    st.state("thebes", state="held")
    st.hide("myc")
    st.hide("hyksos")
    st.put("egypt", start=list(THEBES), at=list(AVARIS), move="march")

    st.step("shaft", "A stele at Mycenae", "about 1500 BC",
            """A gravestone from the royal Shaft Grave V at Mycenae, dated to the Late Helladic II period about 1500 BC, carries one of the earliest Achaean images of the chariot: a single man driving a small two-wheeled box. Greek chariots were made to be drawn by two horses attached to a central pole. Their wheels, usually of wood, had four to eight spokes, and the basket rested directly on the axle, with no suspension.""",
            date=when(-1500),
            camera={"center": [24.0, 38.0], "zoom": 6.0},
            entities=[ent(*MYC, show=True), ent("Mycenae", "Q132564", role="gravestone")])
    st.hide("egypt")

    st.step("north", "A chariot carved in Sweden", "15th century BC",
            """In Scania, in southern Sweden, the King's Grave near Kivik is an unusually grand Nordic Bronze Age burial cairn, dated to about the 15th century BC. Eight of the ten stone slabs lining its burial chamber are carved with people, ships, birds, fish, horses and other figures, among them a two-wheeled vehicle drawn by two horses on four-spoked wheels, often interpreted as a chariot. Radiocarbon dates show that the chamber went on receiving burials for about 600 years, between about 1400 and 800 BC.""",
            date=when(-1500, end=(-1400,)),
            camera={"center": [30.0, 48.0], "zoom": 3.4},
            entities=[ent("King's Grave", "Q1540741", role="chariot carving")])
    st.state("kivik", active=True)
    st.state("reu", active=True, line=chain(R_EU))
    st.put("north", start=list(ARKAIM), at=list(KIVIK), move="spread", via=R_EU[1:-1])
    conj(st)

    st.step("hittites", "Hittite war chariots", "about 1400 BC",
            """The Hittites were renowned charioteers. Their design had lighter wheels, typically with four spokes, set near the centre of the vehicle for balance, and a body wide enough for three warriors: one steered, one was the main archer and the third a shield-bearer or close-combat fighter. To the south-east lay Mitanni, whose army received chariots made in local workshops and whose chariot drivers, the maryannu, formed a social category of their own. Chariots played a major role in Late Bronze Age warfare.""",
            date=when(-1400, end=(-1300,)),
            camera={"center": [37.0, 38.0], "zoom": 5.4},
            entities=[ent(*HIT, role="chariot-based power", show=True), ent(*MIT, role="neighbouring kingdom", show=True)])
    st.state("hittitearea", active=True, area=hull(HATTUSA, KANESH, (33.6, 39.6), (34.3, 40.9), (35.8, 40.6), km=60))
    st.put("hit", start=list(HATTUSA), at=list(HATTUSA))
    st.hide("steppe")
    st.hide("north")

    st.step("kadesh", "Kadesh, the great chariot battle", "May 1274 BC",
            """At Kadesh on the Orontes, in May 1274 BC by the standard chronology, Ramesses II of Egypt attacked the Hittite king Muwatalli II. It is believed to be the largest battle ever fought with chariots, some 5,000 to 6,000 of them. Ramesses had marched from his capital Pi-Ramesses, past the fortress of Tjaru and along the coast to Gaza. Ambushed and surrounded, he led a charge through the Hittite ranks with his bodyguard and, when an Egyptian rearguard arrived, drove the Hittites off; the outcome is considered a stalemate.""",
            date=when(-1274, 5),
            camera={"center": [35.5, 34.5], "zoom": 5.4},
            entities=[ent("Battle of Kadesh", "Q203729", role="chariot battle"), ent(*HIT, show=True), ent(*NK, show=True)])
    st.state("kadesh", active=True)
    st.put("hit", at=[36.5, 34.75], move="march", via=[(35.3, 37.1), (36.3, 37.1), (36.75, 36.2), (36.75, 35.2)])
    st.put("egypt", start=list(AVARIS), at=[36.55, 34.3], move="march", via=[*reversed(COAST), (35.95, 33.9)])

    st.step("shang", "The Shang receive chariots", "about 1250 BC",
            """The earliest archaeological evidence for chariots in China dates to the Late Shang period, about 1250 BC, when Yin, at modern Anyang, was the Shang capital; chariot burials appear there along with its first large buildings. Oracle bone inscriptions suggest that the Shang's western enemies used limited numbers of chariots in battle, while the Shang themselves used them as mobile command vehicles and in royal hunts. Members of the royal family were buried with attendants, including a chariot, horses and a charioteer. Andronovo influence is thought to have reached the Shang, bringing chariots, likely through the Karasuk variant of Andronovo and possibly other intermediary cultures.""",
            date=when(-1250),
            camera={"center": [88.0, 42.0], "zoom": 3.2},
            entities=[ent(*SHANG, role="Late Shang chariots", show=True), ent("Yinxu", "Q464904", role="Late Shang capital, chariot burials")])
    st.state("anyang", active=True)
    st.state("rchn", active=True, line=chain(R_CHN))
    st.put("shang", start=list(ARKAIM), at=list(ANYANG), move="spread", via=R_CHN[1:-1])
    conj(st)
    st.hide("egypt")
    st.hide("hit")

    st.step("zhou", "Chariots under the Zhou", "from about 1046 BC",
            """According to the historian Jacques Gernet, the Zhou, who took power about 1046 BC, made more use of the chariot than the Shang and invented a new harness with four horses abreast. The Zhou period saw the first major use of chariots in battle in China. A crew was an archer, a driver and sometimes a third warrior armed with a spear or dagger-axe. Chinese chariot use reached its peak from the 8th to the 5th century BC, and massed-chariot warfare became largely obsolete after the Warring States period (476-221 BC), as cavalry became more effective.""",
            date=when(-1046),
            camera={"center": [108.0, 36.0], "zoom": 4.6},
            entities=[ent(*ZHOU, role="expanded chariot warfare", show=True)])
    st.hide("shang")

    features = [
        city("arkaim", ARKAIM, "Arkaim", name="Arkaim", qid="Q672602", kind="site"),
        city("kanesh", KANESH, "Kanesh", name="Kanesh", qid="Q538605", kind="city"),
        city("hattusa", HATTUSA, "Hattusa", name="Hattusa", qid="Q181007", kind="city"),
        city("avaris", AVARIS, "Avaris", name="Tell el-Daba", qid="Q309282", kind="city"),
        city("thebes", THEBES, "Thebes", name="Thebes", qid="Q101583", kind="city"),
        city("mycenae", MYCENAE, "Mycenae", name="Mycenae", qid="Q132564", kind="city"),
        city("anyang", ANYANG, "Yinxu", name="Yinxu", qid="Q464904", kind="site"),
        city("kivik", KIVIK, "King's Grave, Kivik", name="King's Grave", qid="Q1540741", kind="site"),
        site("kadesh", KADESH, "Battle of Kadesh, 1274 BC", "Battle of Kadesh", "Q203729"),
        march("ranat", "Steppe to Anatolia by way of Central Asia (reconstructed)", chain(R_ANAT), route_kind="migration"),
        march("regy", "Levant to the Delta (reconstructed)", chain(R_EGY), route_kind="migration"),
        march("rgre", "Anatolia to Mycenae (reconstructed)", chain(R_GRE), route_kind="migration"),
        march("rchn", "Steppe to Yinxu (reconstructed)", chain(R_CHN), route_kind="migration"),
        march("reu", "Steppe to the Baltic (reconstructed)", chain(R_EU), route_kind="migration"),
        region("origin", "spread", "Sintashta heartland", hull(ARKAIM, (61.4, 55.16), (58.0, 51.5), km=120), conjectural=True),
        region("andronovo", "spread", "Andronovo steppe belt", hull(ARKAIM, ANDRONOVO, (70.0, 52.0), (68.0, 46.0), (60.0, 47.0), km=250), conjectural=True),
        region("hittitearea", "extent", "Hittite heartland", hull(HATTUSA, KANESH, (33.6, 39.6), (34.3, 40.9), (35.8, 40.6), km=60), conjectural=True),
    ]
    return st.doc(
        schema=3, slug="chariot", kind="diffusion",
        entity={"name": "chariot", "wikidata": "Q203788"},
        title="The spread of the chariot, about 1950-1046 BC", date_label="about 1950-1046 BC", year=-1950,
        period={"start": {"year": -1950}, "end": {"year": -1046}},
        camera={"center": [55.0, 45.0], "zoom": 2.6},
        intro="""The spoked-wheel horse chariot first appears in burials of the Sintashta culture in the southern Urals, about 1950 BC, and over the following centuries it spread to the Near East, Egypt, Mycenaean Greece, Scandinavia and Shang China. This story follows it outward from the steppe: seals in Anatolia, Egypt in the time of the Hyksos, the Mycenaeans' probable borrowing from the Hittites, a carving in a Swedish grave, the clash at Kadesh in 1274 BC and the vehicle's arrival in China. Finds and images carry dates; the journeys between them do not, so every route is a reconstruction between dated points.""",
        outcome="By the time the Zhou took power, about 1046 BC, the chariot was known from Sweden to China. Cavalry replaced it only later: in the Near East, where heavy Assyrian chariots of the 7th century BC added to a growing preference for cavalry, and in China after the Warring States period (476-221 BC).",
        uncertainty="Every route and the Sintashta, Andronovo and Hittite areas are reconstructions; the route to Anatolia follows the Sintashta metal trade with Central Asia, whose routes later carried chariots into the Near East. The first chariots are dated in several ways: about 1950-1880 BC for the Sintashta burials; around 2000 BC for the earliest fully developed chariots at Andronovo (Timber-Grave) sites; about 2050-1750 BC for their appearance in the southern Trans-Urals; and, according to Chechuskov and Epimakhov (2018), likely before 2000 BC in a Sintashta homeland between the Don and the Volga. Littauer and Crouwel (1996) and Raulwing and Burmeister (2012) class the Sintashta vehicles as carts, not true chariots. One account has the Hyksos using chariots extensively from the 16th century BC; another finds no archaeological, pictorial or textual evidence that they possessed any. One account ties the chariot's arrival in Egypt to the establishment of the Fourteenth Dynasty; the Hyksos kings were the Fifteenth Dynasty, which replaced the Fourteenth at Avaris. The King's Grave is dated to about the 15th century BC, and radiocarbon dates put burials in it between about 1400 and 800 BC. Kadesh is generally dated to May 1274 BC by the low chronology; the high chronology puts it about 20 years earlier. The Hittite step stands for the Late Bronze Age as a whole. Positions of units are symbolic.",
        legend=[{"swatch": "#b45309", "label": "Route (reconstructed)", "style": "line"},
                {"swatch": "#2563eb", "label": "Area of chariot use (approximate)", "style": "fill"}],
        sources=[{"title": "Chariot - Wikipedia", "url": "https://en.wikipedia.org/wiki/Chariot", "kind": "web"},
                 {"title": "Sintashta culture - Wikipedia", "url": "https://en.wikipedia.org/wiki/Sintashta_culture", "kind": "web"},
                 {"title": "Hyksos - Wikipedia", "url": "https://en.wikipedia.org/wiki/Hyksos", "kind": "web"},
                 {"title": "Andronovo culture - Wikipedia", "url": "https://en.wikipedia.org/wiki/Andronovo_culture", "kind": "web"},
                 {"title": "Hittites - Wikipedia", "url": "https://en.wikipedia.org/wiki/Hittites", "kind": "web"},
                 {"title": "Mitanni - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mitanni", "kind": "web"},
                 {"title": "Battle of Kadesh - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Kadesh", "kind": "web"},
                 {"title": "Tutankhamun - Wikipedia", "url": "https://en.wikipedia.org/wiki/Tutankhamun", "kind": "web"},
                 {"title": "The King's Grave - Wikipedia", "url": "https://en.wikipedia.org/wiki/The_King%27s_Grave", "kind": "web"},
                 {"title": "Yinxu - Wikipedia", "url": "https://en.wikipedia.org/wiki/Yinxu", "kind": "web"},
                 {"title": "Zhou dynasty - Wikipedia", "url": "https://en.wikipedia.org/wiki/Zhou_dynasty", "kind": "web"}],
        sides=[{"id": "s", "name": "Steppe peoples", "color": "#b45309", "polity": {"name": T[0], "wikidata": T[1]}},
               {"id": "h", "name": "Hyksos", "color": "#2563eb", "polity": {"name": HYK[0], "wikidata": HYK[1]}},
               {"id": "e", "name": "New Kingdom Egypt", "color": "#65a30d", "polity": {"name": NK[0], "wikidata": NK[1]}},
               {"id": "g", "name": "Mycenaean Greece", "color": "#0d9488", "polity": {"name": MYC[0], "wikidata": MYC[1]}},
               {"id": "t", "name": "Hittites", "color": "#dc2626", "polity": {"name": HIT[0], "wikidata": HIT[1]}},
               {"id": "c", "name": "Shang China", "color": "#7c3aed", "polity": {"name": SHANG[0], "wikidata": SHANG[1]}}],
        units=[{"id": "steppe", "side": "s", "kind": "group", "label": "Steppe charioteers"},
               {"id": "hyksos", "side": "h", "kind": "group", "label": "Chariot use"},
               {"id": "egypt", "side": "e", "kind": "army", "label": "Egyptian chariots"},
               {"id": "myc", "side": "g", "kind": "group", "label": "Mycenaean chariots"},
               {"id": "hit", "side": "t", "kind": "army", "label": "Hittite chariots"},
               {"id": "shang", "side": "c", "kind": "group", "label": "Shang chariots"},
               {"id": "north", "side": "s", "kind": "group", "label": "Kivik carving"}],
        features=features,
    )
