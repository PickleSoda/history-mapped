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
LA_ISABELA = (-71.079, 19.890)   # P625 Q1543031
SANTA_CATARINA = (-48.479, -27.552)  # P625 Q1191273
GEORGETOWN = (-58.151, 6.806)    # P625 Q10717 (Demerara)
PARAMARIBO = (-55.167, 5.867)    # P625 Q3001 (Surinam)

# New Guinea itself lies ~13,500 km from the story's centre, past the checker's 10,000 km limit, so the map
# starts the spread at the western edge of Island Southeast Asia.
SEA_SEA = [MALACCA, BENGAL_BAY]
IND_LEG = [BENGAL_BAY, GANGES_MOUTH, VARANASI]
NEAR = [INDUS_MOUTH, (62.0, 24.6), (57.8, 25.2), (56.8, 25.9), (56.55, 26.45), (56.0, 26.45), (55.0, 26.3),
        (53.8, 26.3), (52.3, 27.2), (50.9, 28.4), (49.8, 29.4), GULF_HEAD]
TO_PERSIA = [INDUS_MOUTH, (62.0, 27.5), (55.0, 30.0), GUNDESHAPUR]
TO_CHINA = [PATALIPUTRA, (91.1, 29.65), (98.0, 30.5), (104.0, 30.7), CHANGAN]
ABBASID = [GUNDESHAPUR, BAGHDAD, DAMASCUS, (34.5, 31.3), CAIRO]
WEST = [CAIRO, ALEXANDRIA, (25.5, 31.0), (22.0, 32.4), (20.2, 31.6), (20.2, 30.7), (18.5, 30.2), (16.5, 30.9),
        (14.5, 32.1), (13.0, 32.6), (11.0, 32.9), (10.0, 33.6), (10.4, 35.5), TUNIS, (6.6, 36.35), (3.0, 36.55),
        (-0.6, 35.55), (-2.0, 34.7), (-5.0, 34.0), (-5.8, 35.7), CADIZ]
VENETIAN = [VENICE, (13.3, 44.6), (16.0, 42.6), (18.9, 40.3), (19.3, 39.3), (21.0, 36.6), (22.5, 36.05), (24.0, 34.6),
            (33.0, 34.0), TYRE]
CYPRUS = [TYRE, FAMAGUSTA]
MADEIRA_LEG = [LAGOS_PT, (-12.5, 35.0), FUNCHAL]
CANARY_LEG = [FUNCHAL, LAS_PALMAS]
ATLANTIC = [LAS_PALMAS, (-30.0, 18.0), (-50.0, 15.5), (-60.9, 15.6), (-60.8, 16.9), (-61.4, 17.9), (-64.0, 18.6),
            (-64.6, 18.0), (-66.5, 17.8), (-67.6, 18.0), (-68.2, 19.0), (-69.5, 19.95), (-70.7, 20.05), LA_ISABELA]
CUBA_LEG = [LA_ISABELA, (-74.0, 20.5), (-75.5, 21.4), (-77.0, 22.0), (-78.5, 22.85), (-80.5, 23.5), HAVANA]
JAMAICA_LEG = [SANTO_DOMINGO, (-72.5, 18.0), KINGSTON]
BRAZIL_LEG = [FUNCHAL, (-25.0, 22.0), (-32.0, 5.0), (-35.5, -6.0), RECIFE, SALVADOR]
DUTCH_LEG = [RECIFE, (-42.0, -1.0), (-52.0, 8.0), BRIDGETOWN]
TRIANGLE = [GOLD_COAST, (-2.1, 4.4), (-7.8, 4.0), (-15.0, 6.0), (-35.0, 10.0), BRIDGETOWN]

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
    st.step("east", "Cane in the islands and India", "About 500 BC", """Sugarcane is a cultivated grass with two centres of
        domestication. Papuans bred Saccharum officinarum from a wild cane in New Guinea from about 4000 BC, and Saccharum sinense
        was a primary crop of Austronesian farmers in Taiwan and southern China; both peoples first grew cane mainly as food for
        their pigs. From New Guinea the cane spread west into Island Southeast Asia after contact with Austronesians, and by about
        1000 BC Austronesian traders had brought it to India, where it crossed with local canes. Sanskrit literature, conventionally
        dated to roughly 1500 to 500 BC, holds the first references to growing cane and making sugar in India.""",
            date=when(-500), camera={"center": [105.0, 8.0], "zoom": 2.6},
            entities=[ent(*SUGAR, role="subject of the story")])
    S(st, "east-area", active=True, state="new", area=hull(MALACCA, (96.5, 5.5), (98.5, 8.0), km=100))
    S(st, "india-area", active=True, state="new", area=hull(VARANASI, GANGES_MOUTH, PATALIPUTRA, km=150))
    S(st, "route-east", active=True, line=sea_chain(SEA_SEA, IND_LEG))
    S(st, "varanasi", active=True)
    st.put("carriers", at=list(GANGES_MOUTH), start=list(MALACCA), move="spread", via=[BENGAL_BAY])
    conj(st)

    # 2 ── Nearchus
    st.step("nearchus", "Nearchus learns of sugar", "325 BC", """Nearchus, admiral of Alexander the Great, learned of sugar in
        325 BC through his part in Alexander's campaign in India, and led the fleet from the Indus through the Persian Gulf to the mouth
        of the Tigris. The spread of cane to the Middle East is often attributed to his influence. Persians and Greeks, in
        Strabo's words, found "that reeds in India yield honey without bees", and they adopted and then spread cane growing; in time
        this knowledge led to major production in Persia, Syria, Cyprus, Sicily and above all Egypt.""",
            date=when(-325, end=(-324,)), camera={"center": [62.0, 27.0], "zoom": 4.0},
            entities=[ent("Alexander the Great", "Q8409", role="conqueror of the Indus"),
                      ent("Nearchus", "Q320132", role="admiral who heard of cane")])
    S(st, "route-nearchus", active=True, line=sea_chain(NEAR))
    st.put("fleet-n", start=list(INDUS_MOUTH), at=list(GULF_HEAD), move="sail", via=NEAR[1:-1])
    conj(st)
    st.hide("carriers")

    # 3 ── Indian crystals
    st.step("khanda", "Sugar becomes a stored good", "About 350 AD", """Sugar remained relatively unimportant until about AD 350,
        when Indians found how to turn cane juice into granulated crystals that were easier to store and transport. The crystals were
        called khanda, the root of the word candy, and sugar was then treated as a sweet spice that Indian traders sold outside India.
        Indian sailors carried sugar with clarified butter as supplies and so spread the knowledge along their trade routes. The
        earliest known production of crystalline sugar was in northern India.""",
            date=when(350), camera={"center": [80.0, 24.0], "zoom": 4.0},
            entities=[ent(*SUGAR, role="now sold as crystals")])
    st.hide("fleet-n")
    S(st, "india-area", state="peak")
    S(st, "patali", active=True)
    st.put("traders-w", start=list(VARANASI), at=list(INDUS_MOUTH), move="trade", via=[(78.0, 26.5), (72.0, 25.5)])
    conj(st)

    # 4 ── Persia
    st.step("persia", "Cane and crystals reach Persia", "6th century", """By the sixth century AD sugar cultivation and
        processing had reached Persia. In the same century Khosrow I sent the physician Borzuya to invite Indian and Chinese scholars to
        Gundeshapur, in Khuzestan, where they translated Indic texts on astronomy, mathematics and medicine.""",
            date=when(550, end=(599,)), camera={"center": [58.0, 29.0], "zoom": 4.0})
    S(st, "persia-area", active=True, state="new", area=hull(SUSA, GUNDESHAPUR, GULF_HEAD, km=110))
    S(st, "gundeshapur", active=True)
    S(st, "route-persia", active=True, line=chain(TO_PERSIA))
    st.put("traders-w", start=list(INDUS_MOUTH), at=list(GUNDESHAPUR), move="trade", via=TO_PERSIA[1:-1])
    conj(st)

    # 5 ── China
    st.step("china", "Envoys carry the craft to China", "647", """China began its first sugarcane plantations in the seventh
        century. During the reign of Harsha in northern India, Indian envoys in Tang China taught how to grow cane after Emperor
        Taizong made known his interest in sugar, and Chinese records confirm at least two missions to India, begun in 647, to obtain
        the technique of sugar refining. Travelling Buddhist monks also took sugar crystallisation methods to China.""",
            date=when(647, end=(650,)), camera={"center": [97.0, 29.0], "zoom": 3.6})
    st.hide("traders-w")
    S(st, "route-china", active=True, line=chain(TO_CHINA))
    S(st, "china-area", active=True, state="new", area=hull(CHANGAN, (104.0, 30.7), (116.5, 31.8), km=140))
    S(st, "changan", active=True)
    st.put("envoys", start=list(PATALIPUTRA), at=list(CHANGAN), move="trade", via=TO_CHINA[1:-1])
    conj(st)

    # 6 ── Abbasid world
    st.step("abbasid", "Through the Caliphate to Egypt and Iberia", "8th–12th century", """From about the eighth century Muslim and
        Arab traders brought sugar from India to the other parts of the Abbasid Caliphate, in Mesopotamia, Egypt, North Africa and
        Andalusia. By the tenth century every village in Mesopotamia was said to grow cane, and Egypt grew into a major producer. A
        twelfth-century agricultural handbook by Ibn al-Awwam includes an article on cane growing in Spain.""",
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
    st.step("tyre", "Crusaders meet the sweet salt", "12th century", """Crusaders brought sugar back to Europe from the Holy Land,
        where they had met caravans carrying "sweet salt". Early in the twelfth century the Republic of Venice acquired villages near
        Tyre and set up estates producing sugar for export to Europe. Sugar supplemented honey, until then the only sweetener
        available, and William of Tyre, writing late in the century, called it "very necessary for the use and health of
        mankind".""",
            date=when(1110, end=(1190,)), camera={"center": [24.0, 39.0], "zoom": 3.6})
    S(st, "route-venice", active=True, line=sea_chain(VENETIAN))
    S(st, "tyre", active=True)
    S(st, "venice", active=True)
    S(st, "levant-area", active=True, state="new", area=hull(TYRE, (35.25, 33.1), (35.35, 33.4), km=20))
    st.put("venetians", start=list(VENICE), at=list(TYRE), move="sail", via=VENETIAN[1:-1])
    conj(st)

    # 8 ── Cyprus and Sicily
    st.step("islands", "Cyprus and Sicily", "13th century", """The refining technique reached the Mediterranean in the
        thirteenth century, and Cyprus and Sicily became important centres of sugar production. In the fifteenth century Venice was
        the chief sugar refining and distribution centre of Europe.""",
            date=when(1250, end=(1299,)), camera={"center": [22.0, 38.0], "zoom": 4.0})
    st.hide("traders-w")
    S(st, "cyprus-area", active=True, state="new", area=hull(FAMAGUSTA, (32.9, 34.8), km=45))
    S(st, "sicily-area", active=True, state="new", area=hull(PALERMO, (15.0, 37.5), (12.5, 37.9), km=50))
    S(st, "palermo", active=True)
    S(st, "famagusta", active=True)
    st.put("venetians", start=list(TYRE), at=list(FAMAGUSTA), move="trade", via=[(34.5, 34.2)])
    conj(st)

    # 9 ── Madeira and Canaries
    st.step("madeira", "Cane leaves the Mediterranean", "1425–1492", """Spanish and Portuguese exploration and conquest in the
        fifteenth century carried sugar southwest of Iberia. Henry the Navigator introduced cane to Madeira in 1425, and the Spanish,
        once they had subdued the Canary Islands, introduced it there too. By 1492 Madeira was producing more than 1,400,000
        kilograms of sugar a year. Known worldwide by the end of the medieval period, sugar was still very expensive, a "fine spice",
        and cane from the fields of the Canaries and Madeira was among the early crops the Spanish and Portuguese took to the
        Americas.""",
            date=when(1425, end=(1492,)), camera={"center": [-12.0, 33.0], "zoom": 4.6})
    st.hide("venetians")
    S(st, "madeira-area", active=True, state="new", area=hull(FUNCHAL, (-16.7, 32.8), km=25))
    S(st, "canary-area", active=True, state="new", area=hull(LAS_PALMAS, (-16.3, 28.4), (-17.9, 28.7), km=45))
    S(st, "funchal", active=True)
    S(st, "route-atl", active=True, line=sea_chain(MADEIRA_LEG, CANARY_LEG))
    st.put("fleet-atl", start=list(LAGOS_PT), at=list(LAS_PALMAS), move="sail", via=[(-12.5, 35.0), FUNCHAL])
    conj(st)

    # 10 ── Columbus
    st.step("hispaniola", "Seedlings cross the Atlantic", "1493–1501", """On his second voyage in 1493 Christopher Columbus carried
        sugarcane seedlings to Hispaniola, the first cane in the New World. His fleet took on supplies in the Canary Islands, sailed a
        more southerly course than on his first voyage, reached Dominica, passed Puerto Rico and came to Hispaniola, where he
        established the settlement of La Isabela. The first sugar harvest on the island came in 1501; by then it also had the Spanish
        town of Santo Domingo, founded in 1496.""",
            date=when(1493, end=(1501,)), camera={"center": [-45.0, 22.0], "zoom": 3.0},
            entities=[ent("Christopher Columbus", "Q7322", role="brought the first cane", show=False)])
    S(st, "hispaniola-area", active=True, state="new", area=hull(SANTO_DOMINGO, PORT_AU_PRINCE, (-70.5, 19.7), km=60))
    S(st, "santo-domingo", active=True)
    S(st, "la-isabela", active=True)
    S(st, "route-columbus", active=True, line=sea_chain(ATLANTIC))
    st.put("fleet-atl", start=list(LAS_PALMAS), at=list(LA_ISABELA), move="sail", via=ATLANTIC[1:-1])
    conj(st)

    # 11 ── Cuba and Jamaica
    st.step("greater-antilles", "Mills in Cuba and Jamaica", "1520s–1550", """By the 1520s many sugar mills had been built in Cuba
        and Jamaica, and about 3,000 small mills were built in the New World before 1550. They created an unprecedented demand for cast
        iron gears, levers and axles, specialist trades in mould making and iron casting developed in Europe, and building the mills
        developed technical skills needed for a nascent Industrial Revolution in the early seventeenth century. Cuba, nearly three
        quarters of it rolling plain, would in the nineteenth century become the richest land in the Caribbean, with sugar its
        dominant crop.""",
            date=when(1520, end=(1550,)), camera={"center": [-76.0, 20.5], "zoom": 4.6})
    S(st, "cuba-area", active=True, state="new", area=hull(HAVANA, (-77.0, 21.5), (-75.0, 20.0), km=60))
    S(st, "jamaica-area", active=True, state="new", area=hull(KINGSTON, (-77.4, 18.3), km=40))
    S(st, "havana", active=True)
    S(st, "route-greater", active=True, line=sea_chain(CUBA_LEG))
    st.put("fleet-atl", start=list(LA_ISABELA), at=list(HAVANA), move="sail", via=CUBA_LEG[1:-1])
    conj(st)

    # 12 ── Brazil
    st.step("brazil", "Brazil takes the lead", "About 1540", """The Portuguese introduced cane to Brazil, and colonial Brazil
        soon became the epicentre of sugar production. By 1540 there were 800 cane sugar mills on Santa Catarina Island and another
        2,000 on the north coast of Brazil, Demerara and Surinam.""",
            date=when(1540, end=(1599,)), camera={"center": [-45.0, -8.0], "zoom": 2.6})
    st.hide("fleet-atl")
    S(st, "brazil-area", active=True, state="new", area=hull(SALVADOR, RECIFE, (-36.0, -9.8), km=90))
    S(st, "catarina-area", active=True, state="new", area=hull(SANTA_CATARINA, (-48.45, -27.75), km=20))
    S(st, "guiana-area", active=True, state="new", area=hull(GEORGETOWN, PARAMARIBO, km=50))
    S(st, "recife", active=True)
    S(st, "route-brazil", active=True, line=sea_chain(BRAZIL_LEG))
    st.put("fleet-pt", start=list(FUNCHAL), at=list(SALVADOR), move="sail", via=BRAZIL_LEG[1:-1])
    conj(st)

    # 13 ── Dutch, Barbados, triangle
    st.step("barbados", "Barbados and the Atlantic triangle", "1625–1700", """After 1625 the Dutch carried sugarcane from South America
        to the Caribbean islands, and cultivation spread across the region, to Barbados, the Virgin Islands and beyond. Sugar, often as
        molasses, was shipped from the Caribbean to Europe or New England, where it was made into rum; the profits bought manufactured
        goods that went to West Africa to be bartered for enslaved people, who were brought to the Caribbean and sold to the sugar
        planters. Toil on the plantations became a main basis of the Atlantic slave trade. As European demand grew in the eighteenth
        century, sugar came to provide 93 percent of the exports of Barbados and 97 percent of those of the British Leeward
        Islands.""",
            date=when(1625, end=(1700,)), camera={"center": [-40.0, 10.0], "zoom": 3.0})
    S(st, "barbados-area", active=True, state="peak", area=hull(BRIDGETOWN, (-59.5, 13.3), (-59.4, 13.05), km=25))
    S(st, "bridgetown", active=True)
    S(st, "route-dutch", active=True, line=sea_chain(DUTCH_LEG))
    S(st, "route-triangle", active=True, line=sea_chain(TRIANGLE))
    st.put("fleet-pt", start=list(SALVADOR), at=list(BRIDGETOWN), move="sail", via=[RECIFE] + DUTCH_LEG[1:-1])
    conj(st)
    st.put("ship-tri", start=list(GOLD_COAST), at=list(BRIDGETOWN), move="sail", via=TRIANGLE[1:-1])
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
        city("la-isabela", LA_ISABELA, "La Isabela", name="La Isabela", qid="Q1543031", kind="port"),
        city("havana", HAVANA, "Havana", name="Havana", kind="port"),
        city("recife", RECIFE, "Recife", name="Recife", kind="port"),
        city("bridgetown", BRIDGETOWN, "Bridgetown", name="Bridgetown", kind="port"),
        region("east-area", "spread", "Cane in Island Southeast Asia (western edge)", SEEN["east-area"], side=SIDE),
        region("india-area", "spread", "Gangetic cane lands", SEEN["india-area"], side=SIDE),
        region("persia-area", "spread", "Persian cane (placement reconstructed)", SEEN["persia-area"], side=SIDE),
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
        region("catarina-area", "spread", "Santa Catarina Island mills", SEEN["catarina-area"], side=SIDE),
        region("guiana-area", "spread", "Demerara and Surinam mills", SEEN["guiana-area"], side=SIDE),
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
        march("route-triangle", "West Africa to the Caribbean, the triangle leg", SEEN["route-triangle"], side=SIDE, route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="sugar", kind="diffusion",
        entity={"name": "Sugar", "wikidata": "Q11002"},
        title="Sugarcane across the world, 500 BC to 1700", date_label="500 BC–1700", year=-500,
        period={"start": {"year": -500}, "end": {"year": 1700}},
        camera={"center": [20.0, 20.0], "zoom": 1.8},
        intro="""Sugar began as a grass that Papuans and Austronesians grew mainly as food for their pigs. Sugarcane was bred in New
        Guinea from about 4000 BC and grown in Taiwan and southern China, and Austronesian voyagers and traders carried it through the
        islands to India, where makers learned to turn its juice into storable crystals. From there the craft moved to Persia, China,
        the Abbasid world, Egypt and Iberia, to Venetian estates at Tyre, to Cyprus and Sicily, to Madeira and the Canaries, and then
        across the Atlantic. This story follows that diffusion from 500 BC to 1700, as cane sugar, from about 1500, began to become a
        much cheaper bulk commodity of the Atlantic economy, grown by enslaved labour. Austronesian cane in Polynesia, and the beet and
        indenture eras that follow, are left out.""",
        outcome="""By 1700 sugarcane, first grown in New Guinea mainly as food for pigs, had become a bulk commodity grown across the
        Caribbean and Brazil for European markets, with enslaved Africans the main labour force on the plantations.""",
        uncertainty="""No path is recorded, only countries and dates, so every route and spread area is reconstructed, from the
        island start to the triangle leg from West Africa; where in Persia cane first grew is not recorded. Accounts differ on dates.
        The Persian and Greek discovery of the cane that Strabo reports is placed between the sixth and fourth centuries BC and
        their adoption of it is undated, while cultivation and processing reached Persia by the sixth century AD. Cane reached China and India by about
        1000 BC in one account, India and then southern China by 500 BC in another. Granulated crystals are dated to about AD 350 in
        India, refined sugar also to about 2,500 years ago, and Dioscorides and Pliny the Elder described Indian sugar in the first
        century AD. Arab traders brought sugar to Egypt, North Africa and Andalusia from about the eighth century, while the refining
        technique is said to have reached the Mediterranean in the thirteenth. Cane plantations in the Caribbean and South America
        are also said to begin in the eighteenth century, against the Hispaniola harvest of 1501 and the mills of 1520–1540. The
        1540 Brazil mill counts are unattributed figures. Cane's Pacific carriage into Polynesia is omitted.""",
        legend=[{"swatch": "#b45309", "label": "Cane spread area (reconstructed)", "style": "fill"},
                {"swatch": "#b45309", "label": "Route of the crop (reconstructed)", "style": "line"}],
        sources=[{"title": "History of sugar — Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_sugar", "kind": "web"},
                 {"title": "Sugarcane — Wikipedia", "url": "https://en.wikipedia.org/wiki/Sugarcane", "kind": "web"},
                 {"title": "Nearchus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Nearchus", "kind": "web"},
                 {"title": "Gundeshapur — Wikipedia", "url": "https://en.wikipedia.org/wiki/Gundeshapur", "kind": "web"},
                 {"title": "Christopher Columbus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Christopher_Columbus", "kind": "web"},
                 {"title": "Santo Domingo — Wikipedia", "url": "https://en.wikipedia.org/wiki/Santo_Domingo", "kind": "web"}],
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
