"""The Sea Peoples, c. 1208-1175 BC — map story builder (schema 3, migration).
Sources: the Wikipedia articles Sea Peoples, Battle of Perire, Battle of Djahy and Battle of the Delta,
read through `brief` and `research`.
Anchors: towns and sites from their own P625 (Ugarit, Hattusa, Byblos, Carchemish, Ascalon, Dora,
Athribis, Medinet Habu, Alashiya). Battle of Perire has no P625: placed in the western Delta
(conjectural). Djahy is a conjectural point in southern Lebanon (the battle's P625 is in Galilee); the Delta
battle sits offshore of the eastern Delta (its P625 is mid-Delta). Reconstructed: every march and voyage, every
region, the Libyan and Anatolian starting points. The story opens with Perire, c. 1208 (Ramesses II's Sherden raid in the intro)."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
UGARIT = (35.786, 35.602)       # P625
HATTUSA = (34.615, 40.020)      # P625
BYBLOS = (35.65, 34.117)        # P625
CARCHEMISH = (38.015, 36.830)   # P625
PELUSIUM = (32.6, 31.05)        # P625 of the later city; used only as an unnamed eastern-Delta point
ASCALON = (34.546, 31.662)      # P625
DORA = (34.916, 32.617)         # P625
DJAHY = (35.35, 33.25)          # conjectural: southern Lebanon, as the battle articles put Djahy
                                # (the battle's own P625, 35.333,32.767, lies in Lower Galilee)
DELTA = (32.1, 31.48)          # off the eastern Delta shore (reconstructed)
NILE_MOUTH = (31.88, 31.53)     # conjectural: at the Damietta mouth, where the Egyptian fleet lay hidden
ATHRIBIS = (31.183, 30.467)     # P625
MEDINET = (32.601, 25.72)       # P625
ALASHIYA = (33.433, 35.1)       # P625 (central Cyprus)
ALASHIYA_SEA = (34.05, 35.15)   # conjectural landfall in the bay off Enkomi, east coast of Cyprus
AMURRU = (36.232, 34.570)       # P625
PERIRE = (30.4, 30.9)           # conjectural: "western boundary", western Delta
LIBYA = (22.0, 32.2)            # conjectural start, Cyrenaica coast
LUKKA = (29.8, 36.6)            # conjectural centre of Lukka lands (Lycia)
WANATOL = (28.0, 38.2)          # conjectural: western Anatolia (Arzawa)
CILICIA = (35.0, 36.7)          # conjectural landing, Cilician coast

LIB_LEG = [LIBYA, (26.5, 31.9), (29.0, 31.4), PERIRE]
ANAT_LEG = [WANATOL, (31.5, 37.4), (34.0, 37.4), CILICIA]
SEA_LEG1 = [(34.5, 36.4), (35.3, 36.0), UGARIT]
SEA_LEG2 = [UGARIT, (34.8, 35.3), ALASHIYA_SEA]
LAND_LEG1 = [AMURRU, BYBLOS, (35.45, 33.6), DJAHY]
LAND_LEG2 = [DJAHY, DORA, ASCALON, (33.6, 31.3), PELUSIUM]
SEA_LEG3 = [(34.7, 33.3), (34.3, 32.5), (33.6, 31.7), (32.8, 31.5), DELTA]
# land column into Amurru from the Cilician plain, round the head of the Gulf of Iskenderun (reconstructed)
AMOR_LEG = [(35.3, 36.95), (36.25, 36.9), (36.25, 36.45), (36.15, 36.2), (36.0, 35.55), AMURRU]

HATTI = ("Hittites", "Q5406")
SEAP = ("Sea Peoples", "Q193850")
EGY_R3 = ("Ramesses III", "Q1528")


def build() -> dict:
    st = Story()

    st.step("perire", "A Libyan coalition at the Delta", "c. 1208 BC",
            """In the fifth year of Merneptah the Libyan chief Meryey fell upon the land of Tehenu with his
            bowmen, his wife and his children. With him came Sherden, Shekelesh, Ekwesh, Lukka and Teresh, whom the
            Great Karnak Inscription calls northerners coming from all lands. They reached the fields of Perire on
            the western edge of the Delta, where Egyptian bowmen broke them after six hours. The inscription claims
            6,000 Libyans, 2,201 Ekwesh, 722 Teresh and 200 Shekelesh killed and 9,000 captured, numbers the
            Egyptologist Ian Shaw says cannot be taken at face value. With those of Ramesses II and Ramesses III,
            this is one of three Egyptian narratives that name several of the later Sea Peoples together. Perire
            was most likely a city in the Nile Delta.""",
            date=when(-1208, 7), camera={"center": [27.0, 31.4], "zoom": 5.0},
            entities=[ent("Merneptah", "Q158043", role="pharaoh"),
                      ent("Battle of Perire", "Q1152668", role="Egyptian victory"),
                      ent(*SEAP, role="named among the allies")])
    st.state("libya-route", active=True, line=chain(LIB_LEG))
    st.state("perire", active=True)
    st.state("athribis", active=True)
    st.put("libyans", start=list(LIBYA), at=list(PERIRE), move="march", via=LIB_LEG[1:-1])
    conj(st)
    st.put("egypt-army", start=list(ATHRIBIS), at=offset(PERIRE, east=60_000, north=-20_000), move="march")
    conj(st)

    st.step("anatolia", "Upheaval in the Hittite world", "c. 1200 BC",
            """Around 1200 BC the Hittite state disintegrated. Its capital, Hattusa, was gradually abandoned over
            several decades, and the city's final burning probably came after the royal family had left. Later
            Egyptian texts name Hatti, Kode, Carchemish, Arzawa and Alashiya among the countries that could not
            stand and were cut down. Hittite and Egyptian records describe the Lukka as raiders, rebels and
            pirates, a people who appear to have been highly mobile, and recent work tends to see the Sea Peoples
            as refugees from a crisis already under way rather than its cause. Carchemish survived.""",
            date=when(-1200, end=(-1190,)), camera={"center": [33.0, 37.8], "zoom": 5.2},
            entities=[ent(*HATTI, role="empire in collapse", show=True),
                      ent("Hattusa", "Q181007", role="Hittite capital"),
                      ent("Arzawa", "Q649262", role="western Anatolian land"),
                      ent("Lukka", "Q1194390", role="people of Lycia")])
    st.state("anatolia-unrest", active=True, area=hull(HATTUSA, CARCHEMISH, LUKKA, WANATOL, km=30))
    st.state("hattusa", active=True, state="destroyed")
    st.state("carchemish", active=True)
    st.state("anat-route", active=True, line=chain(ANAT_LEG))
    st.hide("libyans")
    st.hide("egypt-army")
    st.put("anatolians", start=list(WANATOL), at=list(CILICIA), move="migrate", via=ANAT_LEG[1:-1])
    conj(st)

    st.step("shikala", "People who lived on ships", "early 12th century BC",
            """Early in the twelfth century a Hittite great king, probably Suppiluliuma II, wrote to the prefect of
            Ugarit about a man named Ibnadushu, who had been kidnapped by and lived among the Shikala, perhaps
            the Shekelesh, a people the letter says lived on ships. The king wanted him sent for questioning. The
            young Ammurapi, last king of Ugarit, was apparently too immature to reply. It is the earliest of the
            four letters from Ugarit that mention Sea Peoples, and it is generally read as a sign of the king's
            interest in military intelligence.""",
            date=when(-1192, end=(-1188,)), camera={"center": [35.0, 36.2], "zoom": 6.0},
            entities=[ent("Ugarit", "Q191369", role="coastal city-state", show=True),
                      ent("Shekelesh", "Q391390", role="the Shikala of the letter"),
                      ent(*HATTI, role="writer of the letter", show=True)])
    st.state("ugarit", active=True)
    st.state("sea-route", active=True, line=sea_chain(SEA_LEG1))
    st.hide("anatolians")
    st.put("sea-fleet", start=[34.2, 36.5], at=[35.3, 36.0], move="sail", via=[[34.8, 36.3]])
    conj(st)

    st.step("ugarit-fleet", "Twenty enemy ships", "early 12th century BC",
            """The last letters from Ugarit seem to foreshadow its destruction. Ammurapi told Eshuwara, the grand
            supervisor of Alashiya, that an enemy fleet of twenty ships had been sighted at sea. Eshuwara wrote
            back asking where Ammurapi's own forces were, and where the twenty ships were now. Answering an appeal
            for help from the king of Alashiya, Ammurapi described his own plight: enemy ships had burned his
            towns, while his troops were in the land of Hatti and his ships in the land of Lukka. He also appealed
            to the viceroy of Carchemish, a city that survived. Ugarit's fall followed.""",
            date=when(-1190, end=(-1185,)), camera={"center": [34.8, 35.6], "zoom": 6.4},
            entities=[ent("Ugarit", "Q191369", role="appealing for help", show=True),
                      ent("Alashiya", "Q1760729", role="asked about the fleet", show=True),
                      ent("Carchemish", "Q283680", role="appealed to for troops")])
    st.state("sea-route", line=sea_chain(SEA_LEG1, SEA_LEG2))
    st.state("alashiya", active=True)
    st.put("sea-fleet", at=list(UGARIT), move="sail")
    st.note(offset(UGARIT, east=-60_000, north=-30_000), "Enemy fleet of 20 ships sighted", "event", conjectural=True)

    st.step("ugarit-falls", "Ugarit and Alashiya fall", "c. 1180 BC",
            """Neither Ugarit nor Alashiya, the copper-exporting kingdom on Cyprus, could fend off the onslaught,
            and both were destroyed. Ugarit was sacked and abandoned; a letter written after its fall reports the
            army humiliated, the food on the threshing floors burnt and the vineyards destroyed. Cyprus too was
            overwhelmed and its capital sacked. Some archaeologists have proposed identifying the Sherden with the
            Nuragic civilization of Sardinia, and 12th-century Nuragic pottery found at Pyla-Kokkinokremos, a fortified
            settlement in Cyprus, may support the link.""",
            date=when(-1180), camera={"center": [34.6, 35.4], "zoom": 6.4},
            entities=[ent("Ugarit", "Q191369", role="destroyed", show=True),
                      ent("Alashiya", "Q1760729", role="destroyed", show=True),
                      ent("Sherden", "Q1894673", role="possible Sardinian link")])
    st.state("ugarit", state="destroyed")
    st.state("alashiya", state="destroyed")
    st.put("sea-fleet", at=list(ALASHIYA_SEA), move="sail", via=SEA_LEG2[1:-1])
    conj(st)

    st.step("amor", "A camp in Amurru", "c. 1179 BC",
            """In the eighth year of Ramesses III, the Medinet Habu text says, the foreign countries made a
            conspiracy in their isles, and the lands were removed and scattered in the fray. A camp was set up in
            one place in Amor, the kingdom of Amurru in the Akkar plain of modern Lebanon, and its people were
            desolated. The confederation named is the Peleset, Tjeker, Shekelesh, Denyen and Weshesh. The reliefs
            show the Peleset and Tjeker warriors of the land battle accompanied by women and children in ox-carts,
            and the Hittitologist Trevor Bryce stresses that the invasions involved the movements of large
            populations, by land and sea, seeking new lands to settle. Year 8 is dated to between about 1179 and
            1175 BC.""",
            date=when(-1179, end=(-1178,)), camera={"center": [35.4, 34.6], "zoom": 6.0},
            entities=[ent(*SEAP, role="confederation", show=True),
                      ent("Amurru", "Q481766", role="where the camp stood", show=True),
                      ent("Tjeker", "Q2142852", role="confederate"),
                      ent("Denyen", "Q901929", role="confederate"),
                      ent("Weshesh", "Q25384507", role="confederate")])
    st.state("amor-area", active=True, area=hull(AMURRU, BYBLOS, offset(AMURRU, east=40_000, north=-20_000), km=25))
    st.state("amurru", active=True)
    st.hide("sea-fleet")
    st.put("sea-land", start=list(AMOR_LEG[0]), at=list(AMURRU), move="march",
           via=[list(p) for p in AMOR_LEG[1:-1]])
    conj(st)
    st.put("sea-fleet2", start=list(UGARIT), at=[35.4, 34.3], move="sail", via=[[35.3, 35.0]])

    st.step("march-south", "Toward Egypt, by land and sea", "c. 1178 BC",
            """The Egyptian record says the invaders came on toward Egypt with fire prepared before them. Their
            land forces, Trevor Bryce writes, moved south along the Levantine coast and through Palestine, and from
            Amor they sent a fleet toward the Nile. Ascalon and Hazor were destroyed around this time, while
            Egyptian presence is still attested as far north as Byblos. The sack of Amurru gave Ramesses III time
            to prepare: he equipped his frontier in Djahy against them.""",
            date=when(-1178), camera={"center": [34.8, 33.0], "zoom": 5.8},
            entities=[ent(*SEAP, role="advancing", show=True),
                      ent("Byblos", "Q173532", role="coastal city on the route"),
                      ent(*EGY_R3, role="pharaoh preparing the frontier")])
    st.state("land-route", active=True, line=chain(LAND_LEG1))
    st.state("byblos", active=True)
    st.state("ascalon", active=True)
    st.put("sea-land", at=[35.45, 33.6], move="march", via=[list(BYBLOS)])
    st.put("sea-fleet2", at=[34.7, 33.3], move="sail", via=[[35.0, 33.9]])
    conj(st)
    st.put("egypt-army", start=list(PELUSIUM), at=list(ASCALON), move="march", via=[[33.6, 31.3]])
    conj(st)

    st.step("djahy", "The land battle in Djahy", "c. 1178 BC",
            """Ramesses III met the land army on the easternmost frontier of his empire, in Djahy, in what is now
            southern Lebanon, and routed it. The Medinet Habu reliefs show Egyptian troops, chariots and auxiliaries
            fighting an enemy that also used chariots, and many bound prisoners. The captive chiefs included those
            of Hatti, Amor and the Shasu, and of the Tjeker, the Peleset, and the Sherden and Teresh described as
            of the sea. Almost everything known about the battle comes from the walls of that temple, and the
            exact battlefield is unknown.""",
            date=when(-1178), camera={"center": [35.1, 33.0], "zoom": 6.6},
            entities=[ent("Battle of Djahy", "Q844639", role="land battle", show=False),
                      ent(*EGY_R3, role="victorious pharaoh"),
                      ent("Peleset", "Q193776", role="defeated"),
                      ent("Tjeker", "Q2142852", role="defeated")])
    st.state("djahy", active=True)
    st.state("land-route", line=chain(LAND_LEG1))
    st.put("egypt-army", at=offset(DJAHY, east=0, north=-22_000), move="march", via=[list(DORA)])
    conj(st)
    st.put("sea-land", at=list(DJAHY), move="attack", state="routed")
    st.hide("sea-fleet2")

    st.step("delta", "The ambush in the Nile mouths", "c. 1178-1175 BC",
            """The inscriptions say Ramesses built a fleet for the occasion, hid it in the mouths of the Nile
            and set coast watchers. When the enemy fleet entered, it was ambushed, its ships were overturned, and
            the crews were dragged ashore and killed. Papyrus Harris I suggests a punitive voyage as well: the
            king claims he killed the Denyen in their isles and burned Tjeker and Peleset. The fighting was on the
            shores of the eastern Delta and on the empire's border in Syria, and the precise sites are unknown.""",
            date=when(-1178, end=(-1175,)), camera={"center": [32.6, 31.6], "zoom": 6.8},
            entities=[ent("Battle of the Delta", "Q1036947", role="naval battle"),
                      ent(*EGY_R3, role="pharaoh")])
    st.state("delta", active=True)
    st.state("sea-route", line=sea_chain(SEA_LEG1, SEA_LEG2, SEA_LEG3))
    st.put("sea-fleet2", start=list(SEA_LEG3[0]), at=list(DELTA), move="sail", via=[list(p) for p in SEA_LEG3[1:-1]],
           state="sunk")
    conj(st)
    st.hide("sea-land")
    st.put("egypt-fleet", start=list(NILE_MOUTH), at=offset(DELTA, east=30_000, north=10_000), move="sail")
    conj(st)
    st.hide("egypt-army")

    st.step("aftermath", "Prisoners, settlers and a changed coast", "c. 1175 BC",
            """Ramesses had the victory carved at Medinet Habu, his mortuary temple in western Thebes, and Papyrus
            Harris I says he settled captured Sherden and Weshesh in Egypt. Historians generally identify the
            Peleset with the later Philistines, and the excavators of Ascalon date the founding of Philistine
            Ashkelon, on top of the Egyptian-ruled Canaanite city, to about 1170 BC. Hatti, Ugarit, Ascalon and
            Hazor had all gone under, yet Egypt and Carchemish survived. Ramesses recorded another campaign against
            the Sea Peoples in his twelfth year, and modern scholars debate whether the Sea Peoples caused the
            Bronze Age collapse or were swept up in it.""",
            date=when(-1175), camera={"center": [34.5, 31.5], "zoom": 5.4},
            entities=[ent(*EGY_R3, role="pharaoh", show=True),
                      ent("Medinet Habu", "Q932622", role="temple recording the victory"),
                      ent("Peleset", "Q193776", role="Philistines of the southern coast"),
                      ent(*SEAP, role="confederation")])
    st.state("medinet", active=True)
    st.state("philistia", active=True, area=hull(ASCALON, offset(ASCALON, east=20_000, north=22_000),
                                                 offset(ASCALON, east=18_000, north=-12_000), km=18))
    st.hide("sea-fleet2")
    st.hide("egypt-fleet")

    features = [
        city("ugarit", UGARIT, "Ugarit", name="Ugarit", qid="Q191369", kind="port"),
        city("hattusa", HATTUSA, "Hattusa", name="Hattusa", qid="Q181007", kind="city"),
        city("carchemish", CARCHEMISH, "Carchemish", name="Carchemish", qid="Q283680", kind="city"),
        city("byblos", BYBLOS, "Byblos", name="Byblos", qid="Q173532", kind="port"),
        city("ascalon", ASCALON, "Ascalon", name="Ascalon", qid="Q104664899", kind="port"),
        city("alashiya", ALASHIYA, "Alashiya", name="Alashiya", qid="Q1760729", kind="port"),
        city("amurru", AMURRU, "Amurru", name="Amurru", qid="Q481766", kind="city"),
        city("athribis", ATHRIBIS, "Athribis", name="Athribis", qid="Q755734", kind="city"),
        city("medinet", MEDINET, "Medinet Habu", name="Medinet Habu", qid="Q932622", kind="site"),
        site("perire", PERIRE, "Battle of Perire, c. 1208 BC", "Battle of Perire", "Q1152668", conjectural=True),
        site("djahy", DJAHY, "Battle of Djahy, c. 1178 BC", "Battle of Djahy", "Q844639", conjectural=True),
        site("delta", DELTA, "Battle of the Delta, c. 1175 BC", "Battle of the Delta", "Q1036947", conjectural=True),
        march("libya-route", "Libyan coalition to Perire", chain(LIB_LEG), route_kind="campaign"),
        march("anat-route", "Westerners toward Cilicia", chain(ANAT_LEG), route_kind="migration"),
        march("sea-route", "Sea Peoples fleet", sea_chain(SEA_LEG1), route_kind="voyage"),
        march("land-route", "Land column down the coast", chain(LAND_LEG1), route_kind="migration"),
        region("anatolia-unrest", "affected", "Hittite lands in upheaval, c. 1200 BC",
               hull(HATTUSA, CARCHEMISH, LUKKA, WANATOL, km=30), side="hatti", conjectural=True),
        region("amor-area", "front", "Camp in Amurru", hull(AMURRU, BYBLOS, km=25), side="sea", conjectural=True),
        region("philistia", "extent", "Southern coast later held by the Philistines",
               hull(ASCALON, offset(ASCALON, east=20_000, north=22_000), offset(ASCALON, east=18_000, north=-12_000),
                    km=18), side="sea", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="sea-peoples", kind="migration",
        entity={"name": "Sea Peoples", "wikidata": "Q193850"},
        title="The Sea Peoples, c. 1208-1175 BC", date_label="c. 1208-1175 BC", year=-1208,
        period={"start": {"year": -1208, "month": 7}, "end": {"year": -1175}},
        camera={"center": [32.0, 34.5], "zoom": 4.6},
        intro="""Around 1200 BC the eastern Mediterranean lost most of its Late Bronze Age order. Egyptian temple
        inscriptions name a string of peoples who came by land and sea: Sherden, Shekelesh, Lukka, Ekwesh, Teresh,
        Peleset, Tjeker, Denyen and Weshesh. This story follows the written trail from a Libyan coalition at the
        Delta in about 1208 BC, through the letters of doomed Ugarit, to Ramesses III's victories at Djahy and in
        the Nile mouths. The name Sea Peoples is a modern coinage, and most of the groups appear to have travelled
        by land. Earlier still, Ramesses II claimed to have defeated Sherden raiders on Egypt's coast in his second
        year.""",
        outcome="Ramesses III halted the invasion at Egypt's frontier, while the Hittite empire, Ugarit and other coastal states did not survive.",
        uncertainty="""Every march, voyage, starting point, battlefield and area is reconstructed. Ramesses III's
        Year 8 is dated to about 1179, 1178 or 1175 BC, and Perire to probably 1208 BC, or 1207 or 1205 BC; it is possible, though not generally believed, that the Year 5 and Year 8 inscriptions describe one campaign. Ugarit's destruction
        is put around 1180 BC, around 1185 BC, or, from radiocarbon dates, texts and an eclipse of 1192 BC, between
        1192 and 1190 BC. Merneptah's claim at Perire is also given as 6,000 soldiers killed and 9,000 taken, and
        the Shekelesh dead as 200 to 222. The Shikala are called probably the Shekelesh, but the link is also
        described as speculative. Ammurapi's letter on his plight is read both as a reply to Alashiya's appeal
        and as his own plea for help; the viceroy of Carchemish is said to have offered only
        advice, or to have sent troops who arrived after Ugarit was sacked. Papyrus Harris I has been read as
        recording a punitive voyage, but no pursuit of the defeated fleet is documented. Ramesses III is said to
        have settled the Sea Peoples in southern Canaan as subject peoples; other accounts have the Peleset settle
        in the southern Levant after his death, or decades later. Early scholarship often saw the Sea Peoples as a
        primary cause of the Bronze Age collapse, recent work as refugees from it. Egyptian claims of numbers and
        victories come from royal inscriptions.""",
        legend=[{"swatch": "#b45309", "label": "Sea Peoples routes (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Areas (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Egyptian forces", "style": "dot"}],
        sources=[{"title": "Sea Peoples — Wikipedia", "url": "https://en.wikipedia.org/wiki/Sea_Peoples", "kind": "web"},
                 {"title": "Battle of Djahy — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Djahy", "kind": "web"},
                 {"title": "Battle of Perire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Perire", "kind": "web"},
                 {"title": "Battle of the Delta — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Delta", "kind": "web"},
                 {"title": "Ugarit — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ugarit", "kind": "web"},
                 {"title": "Ramesses III — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ramesses_III", "kind": "web"},
                 {"title": "Ascalon — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ascalon", "kind": "web"},
                 {"title": "Hattusa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Hattusa", "kind": "web"}],
        sides=[{"id": "sea", "name": "Sea Peoples", "color": "#b45309", "polity": {"name": SEAP[0], "wikidata": SEAP[1]}},
               {"id": "egypt", "name": "Egypt", "color": "#1d4ed8"},
               {"id": "hatti", "name": "Hittite world", "color": "#6b7280", "polity": {"name": HATTI[0], "wikidata": HATTI[1]}}],
        units=[{"id": "libyans", "side": "sea", "kind": "group", "label": "Libyan coalition with Sherden, Ekwesh and others"},
               {"id": "egypt-army", "side": "egypt", "kind": "army", "label": "Egyptian army"},
               {"id": "anatolians", "side": "sea", "kind": "group", "label": "Displaced western groups"},
               {"id": "sea-fleet", "side": "sea", "kind": "fleet", "label": "Raiding fleet"},
               {"id": "sea-land", "side": "sea", "kind": "group", "label": "Land column with ox-carts"},
               {"id": "sea-fleet2", "side": "sea", "kind": "fleet", "label": "Invasion fleet"},
               {"id": "egypt-fleet", "side": "egypt", "kind": "fleet", "label": "Egyptian fleet"}],
        features=features,
    )
