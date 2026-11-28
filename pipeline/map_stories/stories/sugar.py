"""Sugarcane from New Guinea to India, Persia, the Mediterranean and the Caribbean, 500 BC-1700 — map story builder (schema 3, diffusion).
Sources: Wikipedia 'History of sugar' and 'Sugarcane' (History), read through `brief` and `research`.
Anchors: city points from OSM/Wikidata via `places`; Nearchus, Columbus, Madeira, the Canaries and Cuba confirmed in the brief.
Reconstructed: every route and area (the sources give no paths), the Island Southeast Asia and India start.
Left out: the Austronesian canoe carriage of cane into Polynesia (a trans-Pacific leg, outside this wave's one-side rule)
and everything after 1700 (beet sugar, indenture, Louisiana, Queensland)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

# ── places (lon, lat) ──
NEW_GUINEA = (144.0, -5.5)       # conjectural: centre of diversity, no single point
BORNEO = (114.0, 0.5)            # conjectural waypoint in Island Southeast Asia
MALACCA = (99.0, 5.0)           # strait waypoint
BENGAL_BAY = (88.0, 14.0)        # sea waypoint
GANGES_MOUTH = (89.0, 21.8)      # delta waypoint
PATALIPUTRA = (85.19, 25.58)     # places (nearest hit, 9 km off)
VARANASI = (83.01, 25.34)        # places
INDUS_MOUTH = (67.4, 24.0)       # waypoint
HORMUZ = (56.4, 26.5)            # strait waypoint
GULF_HEAD = (48.4, 29.9)         # waypoint
SUSA = (48.26, 32.19)            # waypoint (Nearchus's landfall region)
GUNDESHAPUR = (48.517, 32.283)   # P625 Q1302971
CHANGAN = (108.94, 34.26)        # places (Xi'an)
BAGHDAD = (44.4, 33.3)           # waypoint
DAMASCUS = (36.3, 33.5)          # waypoint
CAIRO = (31.236, 30.044)         # places
ALEXANDRIA = (29.895, 31.199)    # places
TUNIS = (10.2, 36.8)             # waypoint
CADIZ = (-6.293, 36.53)          # places
TYRE = (35.196, 33.272)          # places
VENICE = (12.335, 45.437)        # places
PALERMO = (13.352, 38.111)       # places
FAMAGUSTA = (33.939, 35.121)     # places (Cyprus)
LAGOS_PT = (-8.673, 37.103)      # places
FUNCHAL = (-16.909, 32.650)      # places (Madeira)
LAS_PALMAS = (-15.435, 28.129)   # places (Canaries)
SANTO_DOMINGO = (-69.892, 18.471)
PORT_AU_PRINCE = (-72.34, 18.547)
HAVANA = (-82.359, 23.135)
KINGSTON = (-76.793, 17.971)
SALVADOR = (-38.481, -12.982)
RECIFE = (-34.885, -8.058)
BRIDGETOWN = (-59.618, 13.098)
GOLD_COAST = (-1.5, 4.8)         # conjectural West African landing, the slave-trade leg

SEA_SEA = [MALACCA, BENGAL_BAY]
IND_LEG = [BENGAL_BAY, GANGES_MOUTH, VARANASI]
NEAR = [INDUS_MOUTH, (60.0, 24.8), HORMUZ, (52.0, 27.4), (49.8, 29.4), GULF_HEAD]
TO_PERSIA = [INDUS_MOUTH, (62.0, 27.5), (55.0, 30.0), GUNDESHAPUR]
TO_CHINA = [PATALIPUTRA, (91.1, 29.65), (98.0, 30.5), (104.0, 30.7), CHANGAN]
ABBASID = [GUNDESHAPUR, BAGHDAD, DAMASCUS, (34.5, 31.3), CAIRO]
WEST = [CAIRO, ALEXANDRIA, (20.0, 32.4), (10.2, 34.2), TUNIS, (0.0, 35.7), (-5.6, 35.9), CADIZ]
VENETIAN = [VENICE, (18.0, 40.0), (25.0, 35.5), (33.0, 34.5), TYRE]
CYPRUS = [TYRE, FAMAGUSTA]
MADEIRA_LEG = [LAGOS_PT, (-12.5, 35.0), FUNCHAL]
CANARY_LEG = [FUNCHAL, LAS_PALMAS]
ATLANTIC = [LAS_PALMAS, (-30.0, 25.0), (-50.0, 21.0), (-65.0, 19.5), SANTO_DOMINGO]
CUBA_LEG = [SANTO_DOMINGO, (-74.0, 20.5), HAVANA]
JAMAICA_LEG = [SANTO_DOMINGO, (-72.5, 18.0), KINGSTON]
BRAZIL_LEG = [FUNCHAL, (-25.0, 22.0), (-32.0, 5.0), (-35.5, -6.0), RECIFE, SALVADOR]
DUTCH_LEG = [RECIFE, (-42.0, -1.0), (-52.0, 8.0), BRIDGETOWN]
TRIANGLE = [BRIDGETOWN, (-35.0, 10.0), (-15.0, 6.0), GOLD_COAST]

SUGAR = ("Sugar", "Q11002")
SEEN: dict = {}


def S(st, fid, **kw):
    for k in ("area", "line"):
        if k in kw:
            SEEN.setdefault(fid, kw[k])
    st.state(fid, **kw)

SIDE = "c"


def build() -> dict:
    st = Story()

    # 1 ── the eastern start
    st.step("east", "Cane in the islands and India", "About 500 BC", """Sugarcane is a cultivated grass, and its first
        domestication lay far to the east. Papuans bred Saccharum officinarum from a wild cane in New Guinea from about 4000 BC,
        and a second cane, Saccharum sinense, belonged to Austronesian farmers in Taiwan and southern China. Austronesian voyagers
        carried the New Guinea cane west through the islands, and by about 1000 BC traders had brought it to India, where it crossed
        with local canes. By this date cane was chewed and its juice boiled, not yet refined to crystals. The map shows that reach.""",
            date=when(-500), camera={"center": [105.0, 8.0], "zoom": 2.6},
            entities=[ent(*SUGAR, role="subject of the story")])
    S(st, "east-area", active=True, state="new", area=hull(MALACCA, (96.5, 5.5), (98.5, 8.0), km=100))
    S(st, "india-area", active=True, state="new", area=hull(VARANASI, GANGES_MOUTH, PATALIPUTRA, km=150))
    S(st, "route-east", active=True, line=sea_chain(SEA_SEA, IND_LEG))
    S(st, "varanasi", active=True)
    st.put("carriers", at=list(GANGES_MOUTH), start=list(MALACCA), move="spread", via=[BENGAL_BAY])
    conj(st)

    # 2 ── Nearchus
    st.step("nearchus", "Nearchus carries the news west", "325 BC", """When Alexander the Great marched into India, his admiral
        Nearchus sailed from the mouth of the Indus along the coast to the head of the Persian Gulf, and in the campaign he learned of
        the cane that gave honey without bees. Later writers credited this contact with bringing knowledge of sugar west. The record
        shows only that the Greeks heard of it; it does not show cane planted in Persia, and the line here is the commonly drawn coastal
        voyage.""",
            date=when(-325, end=(-324,)), camera={"center": [62.0, 27.0], "zoom": 4.0},
            entities=[ent("Alexander the Great", "Q8409", role="conqueror of the Indus"),
                      ent("Nearchus", "Q320132", role="admiral who heard of cane")])
    S(st, "route-nearchus", active=True, line=sea_chain(NEAR))
    st.put("fleet-n", start=list(INDUS_MOUTH), at=list(GULF_HEAD), move="sail", via=NEAR[1:-1])
    conj(st)
    st.hide("carriers")

    # 3 ── Indian crystals
    st.step("khanda", "Sugar becomes a stored good", "About 350 AD", """Sugar stayed minor until about AD 350, when Indian
        makers found how to turn cane juice into hard crystals that kept and travelled well. The crystals were called khanda, the root
        of the word candy, and they were sold as a sweet spice. Indian sailors carried sugar with clarified butter as ship's stores and
        so spread the knowledge along their trade routes, and early written accounts of crystalline sugar come from northern India.
        The northern Indian plains become the centre of refining.""",
            date=when(350), camera={"center": [80.0, 24.0], "zoom": 4.0},
            entities=[ent(*SUGAR, role="now sold as crystals")])
    st.hide("fleet-n")
    S(st, "india-area", state="peak")
    S(st, "patali", active=True)
    st.put("traders-w", start=list(VARANASI), at=list(INDUS_MOUTH), move="trade", via=[(78.0, 26.5), (72.0, 25.5)])
    conj(st)

    # 4 ── Persia
    st.step("persia", "Cane and crystals reach Persia", "6th century", """By the sixth century AD cultivation and processing
        had reached Persia. The river plains of Khuzestan at the head of the Gulf, with the city of Gundeshapur, are the usual
        setting, a region that also took in Indian learning. The sources give the date and the country rather than a route, so the
        path from the Indus mouth is a reconstruction, as is the shaded Persian plain.""",
            date=when(550, end=(599,)), camera={"center": [58.0, 29.0], "zoom": 4.0})
    S(st, "persia-area", active=True, state="new", area=hull(SUSA, GUNDESHAPUR, GULF_HEAD, km=110))
    S(st, "gundeshapur", active=True)
    S(st, "route-persia", active=True, line=chain(TO_PERSIA))
    st.put("traders-w", start=list(INDUS_MOUTH), at=list(GUNDESHAPUR), move="trade", via=TO_PERSIA[1:-1])
    conj(st)

    # 5 ── China
    st.step("china", "Envoys carry the craft to China", "647", """China began its first sugarcane plantations in the seventh
        century. Under Harsha in northern India, envoys at the Tang court taught how to grow cane after Emperor Taizong showed an
        interest in sugar, and Chinese records confirm at least two missions to India from 647 to learn refining. Travelling Buddhist
        monks are also credited with taking the crystallising method north. The overland path drawn from Pataliputra is only the
        shape of the exchange.""",
            date=when(647, end=(650,)), camera={"center": [97.0, 29.0], "zoom": 3.6})
    st.hide("traders-w")
    S(st, "route-china", active=True, line=chain(TO_CHINA))
    S(st, "china-area", active=True, state="new", area=hull(CHANGAN, (104.0, 30.7), (119.4, 32.4), km=140))
    S(st, "changan", active=True)
    st.put("envoys", start=list(PATALIPUTRA), at=list(CHANGAN), move="trade", via=TO_CHINA[1:-1])
    conj(st)

    # 6 ── Abbasid world
    st.step("abbasid", "Through the Caliphate to Egypt and Iberia", "8th–12th century", """From about the eighth century Muslim and
        Arab traders brought sugar from India to the lands of the Abbasid Caliphate, Mesopotamia, Egypt, North Africa and Andalusia.
        By the tenth century sources say that every Mesopotamian village grew cane, and Egypt grew into a major producer. A
        twelfth-century agricultural handbook by Ibn al-Awwam already treats cane growing in Spain. The route is the commonly
        described path of the technique, not a dated itinerary.""",
            date=when(750, end=(1150,)), camera={"center": [25.0, 33.0], "zoom": 3.2})
    st.hide("envoys")
    S(st, "meso-area", active=True, state="new", area=hull(BAGHDAD, GUNDESHAPUR, (47.0, 31.0), km=100))
    S(st, "egypt-area", active=True, state="new", area=hull(CAIRO, ALEXANDRIA, (31.9, 31.4), km=60))
    S(st, "andalus-area", active=True, state="new", area=hull(CADIZ, (-4.4, 36.7), (-5.9, 37.4), km=60))
    S(st, "cairo", active=True)
    S(st, "cadiz", active=True)
    S(st, "route-abbasid", active=True, line=chain(ABBASID, WEST))
    st.put("traders-w", start=list(GUNDESHAPUR), at=list(CADIZ), move="trade", via=ABBASID[1:] + WEST[1:-1])
    conj(st)

    # 7 ── Venice at Tyre
    st.step("tyre", "Crusaders meet the sweet salt", "12th century", """Crusaders met caravans carrying what they called sweet salt
        in the Holy Land and brought a taste for sugar home. Early in the twelfth century the Republic of Venice took villages near
        Tyre and set up estates producing sugar for export. William of Tyre called sugar very necessary for the use and health of
        mankind. Until then honey had been Europe's only sweetener, and sugar was priced as a fine spice. The Adriatic voyage is
        the usual run, drawn schematically.""",
            date=when(1110, end=(1190,)), camera={"center": [24.0, 39.0], "zoom": 3.6})
    S(st, "route-venice", active=True, line=sea_chain(VENETIAN))
    S(st, "tyre", active=True)
    S(st, "venice", active=True)
    S(st, "levant-area", active=True, state="new", area=hull(TYRE, DAMASCUS, (35.3, 32.0), km=50))
    st.put("venetians", start=list(VENICE), at=list(TYRE), move="sail", via=VENETIAN[1:-1])
    conj(st)

    # 8 ── Cyprus and Sicily
    st.step("islands", "Cyprus and Sicily", "13th century", """Refined sugar reached the Mediterranean proper in the thirteenth
        century, and Cyprus and Sicily became important producing centres, each island run by landowners who sold to Italian merchants.
        By the fifteenth century Venice was the chief sugar refining and distribution centre of Europe. The areas shaded here are
        conjectural outlines of the cane lands, built around Famagusta and Palermo; the sources name the islands, not their fields.""",
            date=when(1250, end=(1299,)), camera={"center": [22.0, 38.0], "zoom": 4.0})
    st.hide("traders-w")
    S(st, "cyprus-area", active=True, state="new", area=hull(FAMAGUSTA, (32.9, 34.8), km=45))
    S(st, "sicily-area", active=True, state="new", area=hull(PALERMO, (15.0, 37.5), (12.5, 37.9), km=50))
    S(st, "palermo", active=True)
    S(st, "famagusta", active=True)
    st.put("venetians", start=list(TYRE), at=list(FAMAGUSTA), move="trade", via=[(34.5, 34.2)])
    conj(st)

    # 9 ── Madeira and Canaries
    st.step("madeira", "Cane leaves the Mediterranean", "1425–1492", """Portugal and Spain carried the cane southwest into the
        Atlantic. Henry the Navigator introduced it to Madeira in 1425, and the Spanish, once they had subdued the Canary Islands,
        planted it there too. By 1492 Madeira was making more than 1,400,000 kilograms of sugar a year. Known worldwide by the end of
        the medieval period, sugar was still dear, and the Atlantic islands set the model of plantation, mill and export that crossed
        the ocean next.""",
            date=when(1425, end=(1492,)), camera={"center": [-12.0, 33.0], "zoom": 4.6},
            entities=[ent("Madeira", "Q26253", role="first Atlantic sugar island", show=True),
                      ent("Canary Islands", "Q5813", role="second Atlantic sugar island", show=False)])
    st.hide("venetians")
    S(st, "madeira-area", active=True, state="new", area=hull(FUNCHAL, (-16.7, 32.8), km=25))
    S(st, "canary-area", active=True, state="new", area=hull(LAS_PALMAS, (-16.3, 28.4), (-17.9, 28.7), km=45))
    S(st, "funchal", active=True)
    S(st, "route-atl", active=True, line=sea_chain(MADEIRA_LEG, CANARY_LEG))
    st.put("fleet-atl", start=list(LAGOS_PT), at=list(LAS_PALMAS), move="sail", via=[(-12.5, 35.0), FUNCHAL])
    conj(st)

    # 10 ── Columbus
    st.step("hispaniola", "Seedlings cross the Atlantic", "1493–1501", """On his second voyage in 1493 Christopher Columbus took
        sugarcane seedlings to Hispaniola, the first cane in the New World. The first sugar harvest came there in 1501, and a colonial
        industry began to form on an island that already had the Spanish town of Santo Domingo. The sailing line is the usual track of
        the second voyage by the Canaries, drawn schematically; the ships carried many other plants and animals, and the cane was one
        cargo among them.""",
            date=when(1493, end=(1501,)), camera={"center": [-45.0, 24.0], "zoom": 3.0},
            entities=[ent("Christopher Columbus", "Q7322", role="brought the first cane", show=False)])
    S(st, "hispaniola-area", active=True, state="new", area=hull(SANTO_DOMINGO, PORT_AU_PRINCE, (-70.5, 19.7), km=60))
    S(st, "santo-domingo", active=True)
    S(st, "route-columbus", active=True, line=sea_chain(ATLANTIC))
    st.put("fleet-atl", start=list(LAS_PALMAS), at=list(SANTO_DOMINGO), move="sail", via=ATLANTIC[1:-1])
    conj(st)

    # 11 ── Cuba and Jamaica
    st.step("greater-antilles", "Mills in Cuba and Jamaica", "1520s–1550", """By the 1520s many sugar mills stood in Cuba and
        Jamaica, and about 3,000 small mills were built in the New World before 1550. They created an unprecedented demand for cast iron
        gears, levers and axles, so mould making and iron casting developed in Europe, trades some historians link to the technical
        skills of the later Industrial Revolution. Cuba, with its wide rolling plains, would in the nineteenth century become the richest
        land in the Caribbean.""",
            date=when(1520, end=(1550,)), camera={"center": [-76.0, 20.5], "zoom": 4.6},
            entities=[ent("Captaincy General of Cuba", "Q2039931", role="later sugar colony", show=False)])
    S(st, "cuba-area", active=True, state="new", area=hull(HAVANA, (-77.0, 21.5), (-75.0, 20.0), km=60))
    S(st, "jamaica-area", active=True, state="new", area=hull(KINGSTON, (-77.4, 18.3), km=40))
    S(st, "havana", active=True)
    S(st, "route-greater", active=True, line=sea_chain(CUBA_LEG))
    st.put("fleet-atl", start=list(SANTO_DOMINGO), at=list(HAVANA), move="sail", via=CUBA_LEG[1:-1])
    conj(st)

    # 12 ── Brazil
    st.step("brazil", "Brazil takes the lead", "About 1540", """The Portuguese introduced cane to Brazil, and colonial Brazil
        soon became the epicentre of the trade. By 1540 the sources count about 800 cane mills on Santa Catarina Island and another
        2,000 on the north coast of Brazil, Demerara and Surinam; those figures come from a single article and sit awkwardly with
        the rest, so treat them as an order of magnitude. The sailing line from Madeira is a schematic reconstruction.""",
            date=when(1540, end=(1599,)), camera={"center": [-40.0, 3.0], "zoom": 3.2})
    st.hide("fleet-atl")
    S(st, "brazil-area", active=True, state="new", area=hull(SALVADOR, RECIFE, (-36.0, -9.8), km=90))
    S(st, "recife", active=True)
    S(st, "route-brazil", active=True, line=sea_chain(BRAZIL_LEG))
    st.put("fleet-pt", start=list(FUNCHAL), at=list(SALVADOR), move="sail", via=BRAZIL_LEG[1:-1])
    conj(st)

    # 13 ── Dutch, Barbados, triangle
    st.step("barbados", "Barbados and the Atlantic triangle", "1625–1700", """After 1625 the Dutch carried sugarcane from South America
        to the Caribbean islands, and cultivation spread across Barbados, the Virgin Islands and beyond. Sugar, rum and molasses were
        shipped to Europe or New England, goods bought there went to West Africa to be bartered for enslaved people, and the enslaved
        were brought to the sugar planters. Toil on the plantations became a main basis of the Atlantic slave trade. In Barbados and the
        Leeward Islands sugar made up 93 and 97 percent of exports.""",
            date=when(1625, end=(1700,)), camera={"center": [-40.0, 10.0], "zoom": 3.0})
    S(st, "barbados-area", active=True, state="peak", area=hull(BRIDGETOWN, (-59.5, 13.3), (-59.4, 13.05), km=25))
    S(st, "bridgetown", active=True)
    S(st, "route-dutch", active=True, line=sea_chain(DUTCH_LEG))
    S(st, "route-triangle", active=True, line=sea_chain(TRIANGLE))
    st.put("fleet-pt", start=list(SALVADOR), at=list(BRIDGETOWN), move="sail", via=[RECIFE] + DUTCH_LEG[1:-1])
    conj(st)
    st.put("ship-tri", start=list(BRIDGETOWN), at=list(GOLD_COAST), move="sail", via=TRIANGLE[1:-1])
    conj(st)

    features = [
        city("varanasi", VARANASI, "Varanasi", name="Varanasi", kind="city"),
        city("patali", PATALIPUTRA, "Pataliputra", name="Pataliputra", kind="city"),
        city("gundeshapur", GUNDESHAPUR, "Gundeshapur", name="Gundeshapur", qid="Q1302971", kind="city"),
        city("changan", CHANGAN, "Chang'an", name="Xi'an", kind="city"),
        city("cairo", CAIRO, "Cairo", name="Cairo", kind="city"),
        city("cadiz", CADIZ, "Cadiz", name="Cadiz", kind="port"),
        city("tyre", TYRE, "Tyre", name="Tyre", kind="port"),
        city("venice", VENICE, "Venice", name="Venice", kind="port"),
        city("palermo", PALERMO, "Palermo", name="Palermo", kind="port"),
        city("famagusta", FAMAGUSTA, "Famagusta", name="Famagusta", kind="port"),
        city("funchal", FUNCHAL, "Funchal", name="Funchal", kind="port"),
        city("santo-domingo", SANTO_DOMINGO, "Santo Domingo", name="Santo Domingo", kind="port"),
        city("havana", HAVANA, "Havana", name="Havana", kind="port"),
        city("recife", RECIFE, "Recife", name="Recife", kind="port"),
        city("bridgetown", BRIDGETOWN, "Bridgetown", name="Bridgetown", kind="port"),
        region("east-area", "spread", "Cane on the Malay coast", SEEN["east-area"], side=SIDE),
        region("india-area", "spread", "Gangetic cane lands", SEEN["india-area"], side=SIDE),
        region("persia-area", "spread", "Khuzestan cane lands", SEEN["persia-area"], side=SIDE),
        region("china-area", "spread", "First Chinese plantations", SEEN["china-area"], side=SIDE),
        region("meso-area", "spread", "Mesopotamian cane", SEEN["meso-area"], side=SIDE),
        region("egypt-area", "spread", "Egyptian cane", SEEN["egypt-area"], side=SIDE),
        region("andalus-area", "spread", "Andalusian cane", SEEN["andalus-area"], side=SIDE),
        region("levant-area", "spread", "Venetian estates near Tyre", SEEN["levant-area"], side=SIDE),
        region("cyprus-area", "spread", "Cyprus cane", SEEN["cyprus-area"], side=SIDE),
        region("sicily-area", "spread", "Sicilian cane", SEEN["sicily-area"], side=SIDE),
        region("madeira-area", "spread", "Madeira cane", SEEN["madeira-area"], side=SIDE),
        region("canary-area", "spread", "Canary cane", SEEN["canary-area"], side=SIDE),
        region("hispaniola-area", "spread", "Hispaniola cane", SEEN["hispaniola-area"], side=SIDE),
        region("cuba-area", "spread", "Cuban mills", SEEN["cuba-area"], side=SIDE),
        region("jamaica-area", "spread", "Jamaican mills", SEEN["jamaica-area"], side=SIDE),
        region("brazil-area", "spread", "Brazilian mills", SEEN["brazil-area"], side=SIDE),
        region("barbados-area", "spread", "Barbados plantations", SEEN["barbados-area"], side=SIDE),
        march("route-east", "Cane west through the islands", SEEN["route-east"], side=SIDE, route_kind="migration"),
        march("route-nearchus", "Nearchus's coastal voyage", SEEN["route-nearchus"], side=SIDE, route_kind="voyage"),
        march("route-persia", "Indus to Persia", SEEN["route-persia"], side=SIDE, route_kind="trade"),
        march("route-china", "India to China", SEEN["route-china"], side=SIDE, route_kind="trade"),
        march("route-abbasid", "Through the Caliphate to Iberia", SEEN["route-abbasid"], side=SIDE, route_kind="trade"),
        march("route-venice", "Venice to Tyre", SEEN["route-venice"], side=SIDE, route_kind="trade"),
        march("route-atl", "Portugal to Madeira and the Canaries", SEEN["route-atl"], side=SIDE, route_kind="voyage"),
        march("route-columbus", "Canaries to Hispaniola, 1493", SEEN["route-columbus"], side=SIDE, route_kind="voyage"),
        march("route-greater", "Hispaniola to Cuba", SEEN["route-greater"], side=SIDE, route_kind="voyage"),
        march("route-brazil", "Madeira to Brazil", SEEN["route-brazil"], side=SIDE, route_kind="voyage"),
        march("route-dutch", "Brazil to Barbados", SEEN["route-dutch"], side=SIDE, route_kind="voyage"),
        march("route-triangle", "Caribbean to West Africa, the triangle leg", SEEN["route-triangle"], side=SIDE, route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="sugar", kind="diffusion",
        entity={"name": "Sugar", "wikidata": "Q11002"},
        title="Sugarcane across the world, 500 BC to 1700", date_label="500 BC–1700", year=-500,
        period={"start": {"year": -500}, "end": {"year": 1700}},
        camera={"center": [20.0, 20.0], "zoom": 1.8},
        intro="""Sugar began as a grass that people chewed. Sugarcane was bred in New Guinea from about 4000 BC and in Taiwan and
        southern China, and Austronesian voyagers carried it through the islands to India, where by the first centuries AD makers
        learned to turn its juice into storable crystals. From there the craft moved to Persia, China, the Abbasid world, Egypt and
        Iberia, to Venetian estates at Tyre, to Cyprus and Sicily, to Madeira and the Canaries, and then across the Atlantic. This
        story follows that diffusion from 500 BC to 1700, ending where cane sugar had become a cheap bulk commodity of the Atlantic
        economy, grown by enslaved labour. Austronesian cane in Polynesia, and the beet and indenture eras that follow, are left out.""",
        outcome="""By 1700 cane sugar had moved from a Papuan food plant to a bulk commodity grown across the Caribbean and Brazil and
        sold in Europe, resting on the labour of enslaved people.""",
        uncertainty="""Every route and spread area here is reconstructed, since the sources name countries and dates but not paths: the
        island and India start, Nearchus's coast line, the Persia, China and Abbasid-to-Iberia trade lines, the Venice to Tyre run, the
        Atlantic voyages and the triangle leg to West Africa. Dates are given as the sources round them: domestication is given as
        about 4000 BC in one article and 6,000 years ago in another, and the 1540 Brazil mill counts come from one article and are
        uncertain. The Pacific carriage of cane into Polynesia is omitted.""",
        legend=[{"swatch": "#b45309", "label": "Cane spread area (reconstructed)", "style": "fill"},
                {"swatch": "#b45309", "label": "Route of the crop (reconstructed)", "style": "line"}],
        sources=[{"title": "History of sugar — Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_sugar", "kind": "web"},
                 {"title": "Sugarcane — Wikipedia", "url": "https://en.wikipedia.org/wiki/Sugarcane", "kind": "web"}],
        sides=[{"id": SIDE, "name": "Cane and sugar", "color": "#b45309"}],
        units=[{"id": "carriers", "side": SIDE, "kind": "group", "label": "Austronesian cane carriers"},
               {"id": "fleet-n", "side": SIDE, "kind": "fleet", "label": "Nearchus's fleet"},
               {"id": "traders-w", "side": SIDE, "kind": "caravan", "label": "Sugar traders"},
               {"id": "envoys", "side": SIDE, "kind": "expedition", "label": "Envoys and monks"},
               {"id": "venetians", "side": SIDE, "kind": "merchant_ship", "label": "Venetian merchants"},
               {"id": "fleet-atl", "side": SIDE, "kind": "fleet", "label": "Spanish and Portuguese ships"},
               {"id": "fleet-pt", "side": SIDE, "kind": "fleet", "label": "Portuguese and Dutch ships"},
               {"id": "ship-tri", "side": SIDE, "kind": "ship", "label": "Triangle trade ship"}],
        features=features,
    )
