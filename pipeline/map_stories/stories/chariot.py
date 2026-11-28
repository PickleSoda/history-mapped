"""The spread of the spoke-wheeled chariot, c. 1950-1000 BC — map story builder (schema 3, diffusion).
Sources: the Wikipedia articles Chariot, Sintashta culture and Hyksos, read through `brief` and `research`.
Anchors: sites and towns from their own P625 (Arkaim, Kanesh, Avaris, Hattusa, Mycenae, Anyang, Kivik).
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
ANYANG = (114.34614, 36.09561)   # P625
KIVIK = (14.22026, 55.6851)      # P625 of the town; the grave lies nearby
ANDRONOVO = (55.7, 55.88333)     # P625 of the culture
CAUCASUS = (44.0, 42.0)          # conjectural waypoint
LEVANT = (36.0, 34.0)            # conjectural waypoint
AEGEAN = (26.5, 38.3)            # conjectural waypoint
STEPPE = [ARKAIM, (68.0, 50.5), (80.0, 47.0), (92.0, 43.5), (104.0, 39.5), ANYANG]
R_ANAT = [ARKAIM, (52.0, 49.0), (47.0, 44.0), CAUCASUS, (40.0, 40.5), KANESH]
R_EGY = [KANESH, (36.5, 37.0), LEVANT, (33.5, 31.5), AVARIS]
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
            """The oldest known chariots come from burials of the Sintashta culture in what is now Chelyabinsk Oblast, dated to about 1950-1880 BC. The people lived in fortified settlements and mined copper on an unusual scale for the steppe. The enabling invention was the spoked wheel, which let a vehicle be light enough for horses to pull fast. A few scholars doubt that these finds are true chariots and call them carts, so the exact moment of invention is not settled.""",
            date=when(-1950, end=(-1880,)),
            camera={"center": [58.0, 53.0], "zoom": 5.0},
            entities=[ent(*T, role="earliest chariot burials", show=True)])
    st.state("arkaim", active=True)
    st.state("origin", active=True, state="peak", area=hull(ARKAIM, (61.4, 55.16), (58.0, 51.5), km=120))
    st.put("steppe", start=list(ARKAIM), at=list(ARKAIM))

    st.step("kanesh", "A seal at Kanesh", "about 1900 BC",
            """Cylinder seals from Kultepe in central Anatolia, dated to about 1900 BC, show chariots, so the vehicle was known in the Near East almost as early as in the Urals. How it travelled so far is not recorded. The usual picture sends the idea south through the Caucasus, but that line is only a reconstruction between two dated points, with nothing found along the way.""",
            date=when(-1900),
            camera={"center": [45.0, 46.0], "zoom": 3.6},
            entities=[ent(*T, show=True), ent("Kanesh", "Q538605", role="seal evidence")])
    st.state("kanesh", active=True)
    st.state("ranat", active=True, line=chain(R_ANAT))
    st.put("steppe", at=list(KANESH), move="spread", via=R_ANAT[1:-1])
    conj(st)

    st.step("andronovo", "The steppe belt", "about 1800 BC",
            """Chariot burials of the Andronovo or Timber-Grave sites, in Russia and Kazakhstan, carry the Sintashta tradition across the steppe from about 2000 BC onward. These are the earliest fully developed spoke-wheeled horse chariots in the sources. The area shaded here is a rough hull around the culture's known centre, not a surveyed boundary, and it widens through the following centuries.""",
            date=when(-1800),
            camera={"center": [68.0, 50.0], "zoom": 3.8},
            entities=[ent(*AND, role="steppe heirs of Sintashta", show=True)])
    st.state("andronovo", active=True, area=hull(ARKAIM, ANDRONOVO, (70.0, 52.0), (68.0, 46.0), (60.0, 47.0), km=250))
    st.state("origin", state="recovered")
    st.hide("steppe")

    st.step("hyksos", "Into the Nile Delta", "about 1650 BC",
            """Chariot use reached Egypt around 1650 BC with the Hyksos, who ruled from Avaris and founded the Fourteenth Dynasty. They are credited with bringing the horse and chariot, though that credit is disputed by some scholars. The Hyksos did not hold all of Egypt: the Theban dynasties lived beside them in the south. The route from the Levant to the Delta is assumed here, as no source traces it.""",
            date=when(-1650, end=(-1550,)),
            camera={"center": [34.0, 32.0], "zoom": 5.2},
            entities=[ent(*HYK, role="brought the chariot to Egypt", show=True)])
    st.state("avaris", active=True)
    st.state("thebes", active=True)
    st.state("regy", active=True, line=chain(R_EGY))
    st.put("hyksos", start=list(KANESH), at=list(AVARIS), move="spread", via=R_EGY[1:-1])
    conj(st)

    st.step("mycenae", "Mycenaean Greece adopts it", "about 1600 BC",
            """The Mycenaean Greeks used chariots heavily from about 1600 BC, most probably copying the Hittites. Linear B tablets from the palaces list chariots in large inventories, even noting which were stored in pieces. The rocky Greek mainland suited wheeled war poorly, and the vehicle later served mostly in games and processions. The sea crossing from Anatolia is drawn only to show direction of borrowing.""",
            date=when(-1600),
            camera={"center": [28.0, 38.5], "zoom": 5.2},
            entities=[ent(*MYC, role="adopted the chariot", show=True), ent(*HIT, role="probable source")])
    st.state("mycenae", active=True)
    st.state("hattusa", active=True)
    st.hide("hyksos")
    st.state("rgre", active=True, line=chain(R_GRE))
    st.put("myc", start=list(HATTUSA), at=list(MYCENAE), move="spread", via=R_GRE[1:-1])
    conj(st)

    st.step("ahmose", "Egypt turns the weapon on its inventors", "about 1550 BC",
            """Warfare between the Hyksos and the late Seventeenth Dynasty ended with Ahmose I defeating them and founding the Eighteenth Dynasty. In the New Kingdom that followed, Egyptians used the chariot as a mobile archery platform, with a driver and a bowman in each. Around 1500 BC they also invented the yoke-saddle harness. The best preserved Egyptian examples, four from the tomb of Tutankhamun, belong to the dynasty that followed.""",
            date=when(-1550, end=(-1500,)),
            camera={"center": [32.5, 29.5], "zoom": 5.4},
            entities=[ent(*NK, role="Egypt after the Hyksos", show=True), ent(*HYK, role="defeated")])
    st.state("avaris", state="captured", by="egypt")
    st.state("thebes", state="held")
    st.hide("myc")
    st.put("hyksos", start=list(AVARIS), at=list(THEBES), move="retreat")
    st.hide("hyksos")
    st.put("egypt", start=list(THEBES), at=list(AVARIS), move="march")

    st.step("shaft", "A stele at Mycenae", "about 1500 BC",
            """A gravestone from Shaft Grave V at Mycenae, dated to the Late Helladic II period about 1500 BC, carries one of the earliest Achaean images of the chariot: a single man driving a small two-wheeled box. Greek chariots of the time ran on two horses hitched to a central pole, wheels of four to eight spokes fitted with bronze or iron, and had no seat. The picture is evidence that the vehicle was by then a mark of elite status.""",
            date=when(-1500),
            camera={"center": [24.0, 38.0], "zoom": 6.0},
            entities=[ent(*MYC, show=True), ent("Mycenae", "Q132564", role="gravestone")])
    st.hide("egypt")

    st.step("hittites", "Hittite war chariots", "about 1400 BC",
            """The Hittites were famous charioteers. Their design had lighter, four-spoked wheels set near the vehicle's centre for balance, and a body wide enough for three men: a driver, an archer and a shield-bearer. Mitanni, a neighbour in the south-east, also appears in this chariot-using Near East. The date is loose; the source speaks only of the Late Bronze Age, so this step stands for a long period rather than one year.""",
            date=when(-1400, end=(-1300,)),
            camera={"center": [37.0, 38.0], "zoom": 5.4},
            entities=[ent(*HIT, role="chariot-based power", show=True), ent(*MIT, role="neighbouring kingdom", show=True)])
    st.state("hittitearea", active=True, area=hull(HATTUSA, KANESH, KADESH, (33.0, 37.0), km=120))
    st.put("hit", start=list(HATTUSA), at=list(HATTUSA))
    st.hide("steppe")

    st.step("kadesh", "Kadesh, the great chariot battle", "May 1274 BC",
            """At Kadesh in 1274 BC the Egyptian Empire met the Hittites in one of the largest chariot engagements the sources describe. Both sides brought masses of the vehicles drawn from the same technical tradition that began on the Urals steppe seven centuries before. The battle shows chariots at the centre of Late Bronze Age war. Its site on the Orontes is taken from the battle's own coordinates.""",
            date=when(-1274, 5),
            camera={"center": [35.5, 35.5], "zoom": 6.0},
            entities=[ent("Battle of Kadesh", "Q203729", role="chariot battle"), ent(*HIT, show=True), ent(*NK, show=True)])
    st.state("kadesh", active=True)
    st.put("hit", at=[36.3, 34.9], move="march", via=[(35.5, 36.5)])
    st.put("egypt", start=list(AVARIS), at=[36.6, 34.2], move="march", via=[(34.0, 32.0)])

    st.step("shang", "The Shang receive chariots", "about 1250 BC",
            """The earliest archaeological evidence for chariots in China is Late Shang, about 1250 BC. Oracle bone texts suggest that the Shang's western enemies used a few in battle, while the Shang themselves used them as command vehicles and in royal hunts. Elite burials included a chariot, horses and a charioteer. The path from the steppe to Anyang is entirely reconstructed, since the sources do not describe the transfer.""",
            date=when(-1250),
            camera={"center": [88.0, 42.0], "zoom": 3.2},
            entities=[ent(*SHANG, role="Late Shang chariots", show=True), ent("Anyang", "Q324293", role="burials")])
    st.state("anyang", active=True)
    st.state("rchn", active=True, line=chain(R_CHN))
    st.put("shang", start=list(ARKAIM), at=list(ANYANG), move="spread", via=R_CHN[1:-1])
    conj(st)
    st.hide("egypt")
    st.hide("hit")

    st.step("zhou", "Peak use in China", "from 1046 BC",
            """Under the Zhou the chariot saw more use than under the Shang. A new four-horse harness is credited to them, and a crew of an archer, a driver and sometimes a spearman or dagger-axe bearer. From the 8th to the 5th century BC Chinese chariot use reached its height; masses of chariots became obsolete only after the Warring States period as cavalry proved better. This step marks the start of that era, not its peak.""",
            date=when(-1046),
            camera={"center": [108.0, 36.0], "zoom": 4.6},
            entities=[ent(*ZHOU, role="expanded chariot warfare", show=True)])
    st.hide("shang")

    st.step("north", "Images in the north", "by about 1000 BC",
            """In Sweden, the Kivik grave of the Nordic Bronze Age has carved slabs, one showing a two-wheeled vehicle often read as a chariot. It is the northernmost image in this story and, like the Iron Age that begins around 1200 BC in the Near East, it marks a world where the vehicle was widely known. The source gives no date for the slab, so this step is a loose end-point, and any route from the steppe is imagined.""",
            date=when(-1000),
            camera={"center": [30.0, 48.0], "zoom": 3.4},
            entities=[ent("Kivik", "Q1743988", role="chariot image")])
    st.state("kivik", active=True)
    st.state("reu", active=True, line=chain(R_EU))
    st.put("north", start=list(ARKAIM), at=list(KIVIK), move="spread", via=R_EU[1:-1])
    conj(st)

    features = [
        city("arkaim", ARKAIM, "Arkaim", name="Arkaim", qid="Q672602", kind="site"),
        city("kanesh", KANESH, "Kanesh", name="Kanesh", qid="Q538605", kind="city"),
        city("hattusa", HATTUSA, "Hattusa", name="Hattusa", qid="Q181007", kind="city"),
        city("avaris", AVARIS, "Avaris", name="Tell el-Daba", qid="Q309282", kind="city"),
        city("thebes", THEBES, "Thebes", name="Thebes", qid="Q101583", kind="city"),
        city("mycenae", MYCENAE, "Mycenae", name="Mycenae", qid="Q132564", kind="city"),
        city("anyang", ANYANG, "Anyang", name="Anyang", qid="Q324293", kind="city"),
        city("kivik", KIVIK, "Kivik", name="Kivik", qid="Q1743988", kind="town"),
        site("kadesh", KADESH, "Battle of Kadesh, 1274 BC", "Battle of Kadesh", "Q203729"),
        march("ranat", "Steppe to Anatolia (reconstructed)", chain(R_ANAT), route_kind="migration"),
        march("regy", "Anatolia to the Delta (reconstructed)", chain(R_EGY), route_kind="migration"),
        march("rgre", "Anatolia to Mycenae (reconstructed)", chain(R_GRE), route_kind="migration"),
        march("rchn", "Steppe to Anyang (reconstructed)", chain(R_CHN), route_kind="migration"),
        march("reu", "Steppe to the Baltic (reconstructed)", chain(R_EU), route_kind="migration"),
        region("origin", "spread", "Sintashta heartland", hull(ARKAIM, (61.4, 55.16), (58.0, 51.5), km=120), conjectural=True),
        region("andronovo", "spread", "Andronovo steppe belt", hull(ARKAIM, ANDRONOVO, (70.0, 52.0), (68.0, 46.0), (60.0, 47.0), km=250), conjectural=True),
        region("hittitearea", "extent", "Hittite heartland", hull(HATTUSA, KANESH, KADESH, (33.0, 37.0), km=120), conjectural=True),
    ]
    return st.doc(
        schema=3, slug="chariot", kind="diffusion",
        entity={"name": "chariot", "wikidata": "Q203788"},
        title="The spread of the chariot, 1950-1000 BC", date_label="1950-1000 BC", year=-1950,
        period={"start": {"year": -1950}, "end": {"year": -1000}},
        camera={"center": [55.0, 45.0], "zoom": 2.6},
        intro="""The spoked-wheel horse chariot first appears in burials of the Sintashta culture in the southern Urals, about 1950 BC, and within a thousand years it was the lead weapon of the Near East, Egypt, Mycenaean Greece and Shang China. This story follows the idea outward from the steppe: a seal in Anatolia, the Hyksos in the Nile Delta, the Mycenaeans' borrowing from the Hittites, the clash at Kadesh in 1274 BC, the vehicle's arrival in China, and a carved slab in Sweden. The sources give dates for finds and images, not for journeys, so every route here is a reconstruction between dated points, and the Pacific is never crossed.""",
        outcome="By 1000 BC the chariot was known from Sweden to China, but cavalry was already beginning to replace it in war.",
        uncertainty="Every route (steppe to Anatolia, Egypt, Greece, China and Sweden) and the Andronovo, Sintashta and Hittite areas are reconstructed, since the sources give no paths or borders. Some scholars say the Sintashta finds are carts, not true chariots, and the Hyksos credit for the chariot is disputed. The Hittite and Kivik steps are loosely dated. The Shang route and the Kivik date are the least secure. Positions of units are symbolic.",
        legend=[{"swatch": "#b45309", "label": "Route (reconstructed)", "style": "line"},
                {"swatch": "#2563eb", "label": "Area of chariot use (approximate)", "style": "fill"}],
        sources=[{"title": "Chariot - Wikipedia", "url": "https://en.wikipedia.org/wiki/Chariot", "kind": "web"},
                 {"title": "Sintashta culture - Wikipedia", "url": "https://en.wikipedia.org/wiki/Sintashta_culture", "kind": "web"},
                 {"title": "Hyksos - Wikipedia", "url": "https://en.wikipedia.org/wiki/Hyksos", "kind": "web"}],
        sides=[{"id": "s", "name": "Steppe peoples", "color": "#b45309", "polity": {"name": T[0], "wikidata": T[1]}},
               {"id": "h", "name": "Hyksos and Egypt", "color": "#2563eb", "polity": {"name": HYK[0], "wikidata": HYK[1]}},
               {"id": "g", "name": "Mycenaean Greece", "color": "#0d9488", "polity": {"name": MYC[0], "wikidata": MYC[1]}},
               {"id": "t", "name": "Hittites", "color": "#dc2626", "polity": {"name": HIT[0], "wikidata": HIT[1]}},
               {"id": "c", "name": "Shang China", "color": "#7c3aed", "polity": {"name": SHANG[0], "wikidata": SHANG[1]}}],
        units=[{"id": "steppe", "side": "s", "kind": "group", "label": "Steppe charioteers"},
               {"id": "hyksos", "side": "h", "kind": "group", "label": "Hyksos charioteers"},
               {"id": "egypt", "side": "h", "kind": "army", "label": "Egyptian chariots"},
               {"id": "myc", "side": "g", "kind": "group", "label": "Mycenaean chariots"},
               {"id": "hit", "side": "t", "kind": "army", "label": "Hittite chariots"},
               {"id": "shang", "side": "c", "kind": "group", "label": "Shang chariots"},
               {"id": "north", "side": "s", "kind": "group", "label": "Northern image"}],
        features=features,
    )
