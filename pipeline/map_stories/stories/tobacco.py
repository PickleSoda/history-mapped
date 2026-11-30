"""Tobacco from the Americas to the Old World, 1492-1700 — map story builder (schema 3, diffusion).
Sources: Wikipedia 'Tobacco', 'History of tobacco', 'Tobacco smoking', read through `brief` and `research`.
Anchors: cities at their well-known positions (DB-listed Q-ids); the Jamestown, Toledo and Roanoke points come from the brief.
Reconstructed: every sea and caravan route, every spread region, and the dispatch of tobacco to Ottoman, Chinese and Javanese ports."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

HAVANA = (-82.37, 23.14)
HISPANIOLA = (-69.90, 18.47)
CUBA_NE = (-76.25, 20.9)
CUBA_COAST = (-76.0, 21.3)
ROME = (12.48, 41.89)
TABASCO = (-92.9, 18.0)
SEVILLE = (-5.98, 37.39)
LISBON = (-9.139, 38.722)
TOLEDO = (-4.033, 39.867)
PARIS = (2.35, 48.86)
LONDON = (-0.12, 51.51)
BRISTOL = (-2.59, 51.45)
JAMESTOWN = (-76.778, 37.209)
ROANOKE = (-75.655, 35.883)
ISTANBUL = (28.98, 41.01)
MANILA = (120.98, 14.60)
SALVADOR = (-38.50, -12.97)
TIMBUKTU = (-3.0, 16.77)
SENEGAL = (-16.5, 14.7)
LUANDA = (13.23, -8.84)
MOROCCO = (-6.84, 34.02)
DAMASCUS = (36.30, 33.51)
MOSCOW = (37.62, 55.75)
GOA = (73.91, 15.50)
COSTA_MINA = (-1.0, 5.0)
CAPE = (18.474, -34.357)
CHESAPEAKE = (-76.2, 37.0)

TAGUS = (-9.32, 38.65)          # mouth of the Tagus below Lisbon
GUADALQUIVIR = (-6.4, 36.75)    # off the Guadalquivir mouth, Gulf of Cadiz
ST_VINCENT = (-9.3, 36.7)       # off Cape St Vincent
SEN_COAST = (-17.05, 14.3)      # Petite Cote, south of Cap-Vert
# Up the Channel and the Thames to London.
CHANNEL = [(-5.6, 49.75), (-2.5, 50.2), (0.0, 50.5), (1.45, 50.95), (1.6, 51.3), (1.0, 51.5), (0.45, 51.47), LONDON]
# Down the Moroccan and Saharan coast, east of the outer Canaries.
AFR_W = [(-12.0, 33.0), (-13.4, 28.4), (-15.5, 26.0), (-17.0, 23.5), (-17.8, 20.5)]

ATL1 = [HAVANA, (-80.5, 23.8), (-79.7, 25.8), (-78.5, 28.5), (-72.0, 30.0), (-40.0, 33.0), (-20.0, 37.0), ST_VINCENT, GUADALQUIVIR, SEVILLE]
LIS = [SEVILLE, GUADALQUIVIR, ST_VINCENT, (-9.5, 38.4), TAGUS, LISBON]
# Round the Cape of Good Hope, up the Mozambique Channel and across to Goa.
EAST = [LISBON, (-17.0, 28.0), (-20.0, 5.0), (3.0, -30.0), CAPE, (20.0, -35.3), (27.0, -34.6), (33.0, -30.5),
        (36.0, -25.5), (40.0, -20.0), (42.5, -15.0), (42.0, -10.5), (42.0, -4.0), GOA]
FR = [LISBON, TAGUS, (-9.6, 38.6), (-9.9, 40.0), (-9.6, 43.1), (-8.0, 44.0), (-3.0, 47.0), PARIS]
# Down the Avon and the Bristol Channel, past Land's End.
ENG = [BRISTOL, (-2.75, 51.5), (-3.2, 51.33), (-4.5, 51.35), (-6.2, 50.3), (-30.0, 40.0), (-60.0, 36.0), ROANOKE]
RETURN = [CHESAPEAKE, (-60.0, 38.0), (-25.0, 46.0), (-8.0, 49.6)] + CHANNEL
HOME = [ROANOKE] + RETURN[1:]
# Through the Strait of Gibraltar, the Sicilian channel, the Aegean and the Dardanelles.
OTT = [SEVILLE, GUADALQUIVIR, (-6.4, 36.2), (-5.6, 35.95), (-2.0, 36.3), (3.0, 37.8), (8.5, 37.9), (11.5, 37.4),
       (13.0, 36.4), (14.5, 35.5), (23.15, 36.02), (25.0, 36.1), (26.2, 36.3), (26.15, 37.1), (25.8, 37.45),
       (25.2, 38.4), (25.6, 39.45), (25.85, 39.85), (26.19, 40.02), (26.39, 40.14), (26.68, 40.38),
       (27.0, 40.47), (27.3, 40.6), (27.42, 40.72), (28.0, 40.85), (28.5, 40.85), ISTANBUL]
CARAV = [MOROCCO, (-6.0, 30.0), (-5.0, 23.0), TIMBUKTU]
GAMB = [(-1.5, 46.0), (-8.5, 44.5), (-10.0, 43.0), (-10.2, 38.5)] + AFR_W + [(-17.0, 17.0), (-17.7, 15.0), (-17.7, 14.55), SEN_COAST]
SOUTH = [LISBON, TAGUS, (-10.2, 38.5)] + AFR_W + [(-20.0, 10.0), (3.0, -15.0), LUANDA]
BRAZ = [SALVADOR, (-25.0, -5.0), (-10.0, 0.0), COSTA_MINA]
LEVANT = [ISTANBUL, (32.0, 38.0), (36.5, 36.5), DAMASCUS]

SPAIN = ("Spanish Empire", "Q80702")
PORT = ("Kingdom of Portugal", "Q45670")
ENGL = ("Kingdom of England", "Q179876")
FRAN = ("Kingdom of France", "Q70972")
OTTO = ("Ottoman Empire", "Q12560")
TOKU = ("Tokugawa shogunate", "Q205662")
MING = ("Ming dynasty", "Q9903")
VIRGC = ("Colony of Virginia", "Q1070529")
DUTCH = ("Dutch Republic", "Q170072")
SAADI = ("Saadi dynasty", "Q1136188")


def build() -> dict:
    st = Story()

    st.step("cuba", "A smoke in Cuba", "1492", """Tobacco was an old American plant long before any European saw it. Archaeological finds point to human use thousands of years back, and many peoples smoked it, took it as medicine or offered it in ceremony and carried it as a trade item. Columbus landed on the northeast coast of Cuba in October 1492, and scouts he sent inland found men with lit rolls of dried leaf, as Bartolome de las Casas later described, drawing in smoke through the other end. From this island and from Hispaniola the plant first entered Spanish hands. The lands round the Gulf and the Caribbean were only part of the plant's far wider American range, and their outline is approximate.""",
            date=when(1492, 10, end=(1492, 12)), camera={"center": [-80.0, 24.0], "zoom": 3.4},
            entities=[ent(*SPAIN, role="the first Europeans to meet tobacco", show=True),
                      ent("Christopher Columbus", "Q7322", role="leader of the first voyage"),
                      ent("Bartolomé de las Casas", "Q207416", role="chronicler of the Cuban scouts")])
    st.state("homeland", active=True, area=hull(TABASCO, HAVANA, HISPANIOLA, (-85.0, 32.0), (-78.0, 40.0), km=250))
    st.note(CUBA_NE, "Rolls of leaf smoked inland, northeast Cuba", "event")

    st.step("spain", "A tobacco merchant in Lisbon", "1528-1533", """The Spanish introduced tobacco to Europeans in about 1528, and the traffic sprang up quickly: by 1533 Diego Columbus had mentioned a tobacco merchant of Lisbon in his will. The French, Spanish and Portuguese at first called the plant the sacred herb, for its perceived medicinal value. The Caribbean ports of departure and the many crossings to Seville and on to Lisbon are not recorded; Havana and Santo Domingo are representative ports, and the route is a reconstruction.""",
            date=when(1528, end=(1533, 12)), camera={"center": [-40.0, 33.0], "zoom": 2.9},
            entities=[ent(*SPAIN, role="first carriers to Europe", show=True), ent(*PORT, role="early port of call", show=True)])
    st.state("havana", active=True)
    st.state("santodomingo", active=True)
    st.state("atlantic", active=True, line=chain(ATL1, LIS))
    st.state("seville", active=True)
    st.state("lisbon", active=True)
    st.put("spanish-ship", start=list(HAVANA), at=list(LISBON), move="sail", via=ATL1[1:] + LIS[1:-1])
    conj(st)

    st.step("japan", "Portuguese ships towards Japan", "1542", """The Japanese were introduced to tobacco by Portuguese sailors in 1542. The year and the carriers are recorded, but neither the route nor the landing. The line from Lisbon round the Cape of Good Hope to Goa in India is a reconstruction of the Portuguese sea road to Asia; Japan itself lies far to the east of Goa. Later, in the Edo period, the shogunate would scorn some of the earliest Japanese tobacco plantations for wasting farmland that should have grown food.""",
            date=when(1542), camera={"center": [30.0, -5.0], "zoom": 2.4},
            entities=[ent(*PORT, role="carriers", show=True), ent(*TOKU, role="later critic of tobacco farming")])
    st.state("indian", active=True, line=chain(EAST))
    st.state("goa", active=True)
    st.hide("spanish-ship")
    st.put("port-ship", start=list(LISBON), at=list(GOA), move="sail", via=EAST[1:-1])
    conj(st)

    st.step("england", "A sailor in Bristol", "1556-1573", """The first report of a smoking Englishman is of a sailor in Bristol in 1556, seen sending smoke from his nostrils. John Hawkins is credited with bringing the first tobacco seeds to England, and by 1573 William Harrison's chronology mentions smoking in the country, well before Raleigh's men sent Virginia leaf home. Bristol was the port of that first sighting.""",
            date=when(1556, end=(1573, 12)), camera={"center": [-5.0, 48.0], "zoom": 4.0},
            entities=[ent(*ENGL, role="smokers before colonies", show=True)])
    st.state("bristol", active=True)
    st.state("london", active=True)
    st.hide("port-ship")

    st.step("france", "Nicot sends snuff to Paris", "1559-1560", """In 1559 Jean Nicot, French ambassador in Lisbon, sent leaves and seeds to Paris, with instructions that the king and Catherine de Medici use them as snuff for headaches. French cultivation of the queen's herb began in 1560. The Spanish chronicler Francisco Hernandez de Toledo took seeds to Spain on Philip II's orders in 1559 as well, and they were planted near Toledo. A route by sea and road from Lisbon is reconstructed.""",
            date=when(1559, end=(1560, 12)), camera={"center": [-3.0, 42.0], "zoom": 4.4},
            entities=[ent(*FRAN, role="court that took up snuff", show=True), ent(*SPAIN, role="seeds planted near Toledo", show=True),
                      ent("Francisco Hernández de Toledo", "Q940017", role="brought seeds on royal orders"),
                      ent("Philip II of Spain", "Q34417", role="ordered the seeds"),
                      ent("Toledo", "Q5836", role="first Old World tobacco fields")])
    st.state("toledo", active=True)
    st.state("paris", active=True)
    st.state("spread-eu", active=True, state="infected", area=hull(LISBON, TOLEDO, PARIS, BRISTOL, (-1.0, 43.0), km=120))
    st.put("nicot", start=list(LISBON), at=list(PARIS), move="march", via=FR[1:-1])
    conj(st)

    st.step("roanoke", "Harriot at Roanoke", "1585-1595", """Thomas Harriot, who sailed with Sir Richard Grenville to Roanoke Island in 1585, praised the local leaf as a plant that opened the pores and kept the people free of English ailments. Raleigh's men took Virginia tobacco home, and in 1595 Anthony Chute published Tabaco, stressing its healthfulness. For the first time a leaf travelled from an English post on the American coast to English smokers, along a route here reconstructed.""",
            date=when(1585, end=(1595, 12)), camera={"center": [-40.0, 43.0], "zoom": 3.3},
            entities=[ent(*ENGL, role="Roanoke colonisers", show=True),
                      ent("Thomas Harriot", "Q315402", role="astronomer who praised the plant"),
                      ent("Richard Grenville", "Q389665", role="led the 1585 expedition"),
                      ent("Anthony Chute", "Q4772267", role="author of Tabaco, 1595"),
                      ent("Roanoke Island", "Q1636839", role="site of the colony")])
    st.state("roanoke", active=True)
    st.hide("nicot")
    st.state("eng-lane", active=True, line=chain(ENG, HOME))
    st.put("english-ship", start=list(BRISTOL), at=list(ROANOKE), move="sail", via=ENG[1:-1])
    conj(st)

    st.step("africa", "Leaf into Africa", "c. 1600-1650", """Around 1600 French merchants brought tobacco to what are now Gambia and Senegal. At the same time caravans from Morocco carried it to the country around Timbuktu, and the Portuguese took the plant to southern Africa, so that by the 1650s tobacco was established across the continent. The carriers and regions are recorded but not the roads, so the caravan and ship routes are reconstructions.""",
            date=when(1600, end=(1650, 12)), camera={"center": [0.0, 12.0], "zoom": 3.2},
            entities=[ent(*PORT, role="took the plant to southern Africa", show=True),
                      ent(*SAADI, role="Morocco, whose caravans reached Timbuktu", show=True)])
    st.state("africa-lane", active=True, line=chain(CARAV))
    st.state("gambia-lane", active=True, line=chain(GAMB))
    st.state("south-lane", active=True, line=chain(SOUTH))
    st.state("timbuktu", active=True)
    st.state("luanda", active=True)
    st.state("spread-af", active=True, state="infected", area=hull(SENEGAL, TIMBUKTU, MOROCCO, LUANDA, (30.0, -25.0), km=300))
    st.hide("english-ship")
    st.put("caravan", start=list(MOROCCO), at=list(TIMBUKTU), move="trade", via=CARAV[1:-1])
    st.put("port-ship", start=list(LISBON), at=list(LUANDA), move="sail", via=SOUTH[1:-1])
    conj(st)

    st.step("ottoman", "Smoke in the Ottoman world", "1602", """Tobacco came to the Ottoman Empire in the late sixteenth century, brought by the Spanish, and doctors first prescribed it as medicine before further study blamed it for dizziness, fatigue and a foul mouth. In the wider Islamic world the earliest known fatwa against tobacco dates from 1602. The Spanish are named as the carriers, but no port or route is recorded, so the sea lane from Seville via the central Mediterranean to Istanbul is a reconstruction.""",
            date=when(1602), camera={"center": [20.0, 38.0], "zoom": 4.0},
            entities=[ent(*OTTO, role="adopted tobacco and debated it", show=True), ent("Istanbul", "Q406", role="imperial capital")])
    st.state("ott-lane", active=True, line=chain(OTT))
    st.state("istanbul", active=True)
    st.hide("caravan")
    st.hide("port-ship")
    st.put("spanish-ship", start=list(SEVILLE), at=list(ISTANBUL), move="sail", via=OTT[1:-1])
    conj(st)

    st.step("counterblaste", "A king writes against it", "1604", """In 1604 James VI and I published A Counterblaste to Tobacco, calling the custom loathsome to the eye and hateful to the nose, and that year a statute raised the duty on imported leaf about forty-fold. Demand stayed strong all the same: Barnabee Rych reported 7,000 shops selling tobacco in London. Other rulers and clergy would also try to stop it, and several governments ended by turning the trade into a state monopoly instead.""",
            date=when(1604), camera={"center": [-2.0, 51.0], "zoom": 5.5},
            entities=[ent(*ENGL, role="King James tried to curb the trade", show=True)])
    st.hide("spanish-ship")

    st.step("rolfe", "Brown gold in Virginia", "1612", """In 1612 John Rolfe was credited as the first settler at Jamestown to raise tobacco successfully as a cash crop in Virginia. Demand quickly grew, and the leaf, called brown gold, revived the Virginia joint stock company after its failed gold expeditions. Grown crop after crop, tobacco exhausted the soil, which pushed planters west and widened production, and the settlers used it as money. By 1620 the colony shipped 40,000 pounds of tobacco to England, and from the 1620s the Chesapeake was heavily planted with it.""",
            date=when(1612), camera={"center": [-60.0, 38.0], "zoom": 3.5},
            entities=[ent(*VIRGC, role="colony saved by tobacco", show=True), ent(*ENGL, role="importing kingdom", show=True),
                      ent("Jamestown", "Q323813", role="first successful crop")])
    st.state("jamestown", active=True)
    st.state("chesapeake", active=True, state="peak", area=hull((-77.5, 38.8), (-76.0, 38.8), (-75.8, 36.8), (-77.2, 36.8), km=40))
    st.put("english-ship", start=list(LONDON), at=list(CHESAPEAKE), move="sail", via=RETURN[::-1][1:-1])
    conj(st)

    st.step("bans", "Bans that failed", "1624-1642", """Rulers and clergy tried to stamp tobacco out. Pope Urban VIII condemned smoking in holy places in a papal bull of 1624. Murad IV banned smoking in the Ottoman Empire in 1633; his successor Ibrahim lifted the ban and taxed tobacco instead. In 1634 the Patriarch of Moscow forbade its sale on pain of harsh punishment. In China the Chongzhen Emperor issued an edict banning smoking two years before his death in 1644, beyond this frame. The bans were largely ignored, and several states instead turned tobacco into a sometimes lucrative monopoly.""",
            date=when(1624, end=(1642, 12)), camera={"center": [30.0, 46.0], "zoom": 3.1},
            entities=[ent(*OTTO, role="Murad IV's ban", show=True), ent(*MING, role="Chongzhen Emperor's edict", show=True)])
    st.state("moscow", active=True)
    st.note(ROME, "Urban VIII condemns smoking in churches, 1624", "event")
    st.note(ISTANBUL, "Murad IV bans smoking, 1633", "event")
    st.note(MOSCOW, "Patriarch forbids the sale of tobacco, 1634", "event")
    st.hide("english-ship")
    st.put("ottoman-trader", at=list(ISTANBUL), start=list(ISTANBUL))

    st.step("brazil", "Bahia leaf for Guinea", "17th-18th c.", """In colonial Brazil, tobacco grown in the Captaincy of Bahia became a commodity of the Atlantic trade between the seventeenth and eighteenth centuries. Ships carried it to Costa da Mina in West Africa, where tobacco, with gold, was among the central goods in exchanges bound up with the trade in enslaved Africans; the planting itself relied on enslaved African labour, under Portuguese oversight. Ever since the Europeans arrived, tobacco had been one of the products fuelling colonization and a driving factor in the introduction of African slave labour.""",
            date=when(1650, end=(1700, 12)), camera={"center": [-15.0, 0.0], "zoom": 3.3},
            entities=[ent(*PORT, role="colonial rulers of Bahia", show=True)])
    st.state("salvador", active=True)
    st.state("brazil-lane", active=True, line=chain(BRAZ))
    st.hide("ottoman-trader")
    st.put("bahia-ship", start=list(SALVADOR), at=list(COSTA_MINA), move="trade", via=BRAZ[1:-1])
    conj(st)

    st.step("java", "Smoke across Islam and Java", "1682-1700", """In 1682 the Damascene jurist al-Nabulsi wrote that tobacco had become extremely famous in all the countries of Islam, and that children of five took to it. By the end of the seventeenth century it had also reached Java, where Dutch East India Company mercenaries recorded it grown and smoked as a crude wrapped roll. The road from Istanbul to Damascus is a reconstruction.""",
            date=when(1682, end=(1700, 12)), camera={"center": [30.0, 38.0], "zoom": 4.2},
            entities=[ent(*DUTCH, role="company men who recorded it in Java", show=True),
                      ent(*OTTO, role="al-Nabulsi's remark on Islamic lands", show=True)])
    st.state("damascus", active=True)
    st.state("levant-lane", active=True, line=chain(LEVANT))
    st.hide("bahia-ship")
    st.put("levant-trader", start=list(ISTANBUL), at=list(DAMASCUS), move="trade", via=LEVANT[1:-1])
    conj(st)

    st.step("world1700", "A world that smokes", "c. 1700", """By the middle of the seventeenth century most major civilisations had been introduced to tobacco and in many cases had made it their own. It followed the great trade routes to ports and markets, then into the hinterlands. Production of tobacco for smoking, chewing and snuffing was a major industry in Europe and its colonies by 1700, with the Chesapeake and Bahia among its plantation lands; Cuba's rise as a great cash crop came in the next century. The shaded areas are only a loose hint of its reach.""",
            date=when(1700), camera={"center": [10.0, 20.0], "zoom": 1.7},
            entities=[ent(*SPAIN, role="Spanish American tobacco trade", show=True), ent(*ENGL, role="Chesapeake planters", show=True),
                      ent(*PORT, role="Bahia planters", show=True)])
    st.hide("levant-trader")

    features = [
        city("havana", HAVANA, "Havana", name="Havana", qid="Q1563", kind="port"),
        city("santodomingo", HISPANIOLA, "Santo Domingo", name="Santo Domingo", qid="Q34820", kind="port"),
        city("seville", SEVILLE, "Seville", name="Seville", qid="Q8717", kind="port"),
        city("lisbon", LISBON, "Lisbon", name="Lisbon", qid="Q597", kind="port"),
        city("toledo", TOLEDO, "Toledo", name="Toledo", qid="Q5836", kind="city"),
        city("paris", PARIS, "Paris", name="Paris", kind="city"),
        city("bristol", BRISTOL, "Bristol", name="Bristol", kind="port"),
        city("london", LONDON, "London", name="London", qid="Q84", kind="port"),
        city("goa", GOA, "Goa", name="Old Goa", qid="Q553907", kind="port"),
        city("istanbul", ISTANBUL, "Istanbul", name="Istanbul", qid="Q406", kind="city"),
        city("timbuktu", TIMBUKTU, "Timbuktu", name="Timbuktu", kind="market"),
        city("luanda", LUANDA, "Luanda", name="Luanda", qid="Q3897", kind="port"),
        city("moscow", MOSCOW, "Moscow", name="Moscow", kind="city"),
        city("salvador", SALVADOR, "Salvador (Bahia)", name="Salvador", qid="Q36947", kind="port"),
        city("damascus", DAMASCUS, "Damascus", name="Damascus", kind="city"),
        site("jamestown", JAMESTOWN, "Jamestown, 1607", "Jamestown", "Q323813"),
        site("roanoke", ROANOKE, "Roanoke Island", "Roanoke Island", "Q1636839"),
        march("atlantic", "Caribbean to Seville and Lisbon", sea_chain(ATL1, LIS), route_kind="trade"),
        march("indian", "Portuguese sea road to Goa", sea_chain(EAST), route_kind="trade"),
        march("eng-lane", "English lane to Roanoke and back", sea_chain(ENG, HOME), route_kind="trade"),
        march("africa-lane", "Morocco to Timbuktu", chain(CARAV), route_kind="trade"),
        march("gambia-lane", "French lane to Senegambia", sea_chain(GAMB), route_kind="trade"),
        march("south-lane", "Portuguese lane to Luanda", sea_chain(SOUTH), route_kind="trade"),
        march("ott-lane", "Seville to Istanbul", sea_chain(OTT), route_kind="trade"),
        march("brazil-lane", "Bahia to Costa da Mina", sea_chain(BRAZ), route_kind="trade"),
        march("levant-lane", "Istanbul to Damascus", chain(LEVANT), route_kind="trade"),
        region("homeland", "extent", "Tobacco lands round the Caribbean (part of a wider range)", hull(TABASCO, HAVANA, HISPANIOLA, (-85.0, 32.0), (-78.0, 40.0), km=250)),
        region("spread-eu", "spread", "Western Europe by 1560", hull(LISBON, TOLEDO, PARIS, BRISTOL, (-1.0, 43.0), km=120)),
        region("spread-af", "spread", "Africa by 1650", hull(SENEGAL, TIMBUKTU, MOROCCO, LUANDA, (30.0, -25.0), km=300)),
        region("chesapeake", "extent", "Chesapeake tobacco country", hull((-77.5, 38.8), (-76.0, 38.8), (-75.8, 36.8), (-77.2, 36.8), km=40), side="england"),
    ]
    return st.doc(
        schema=3, slug="tobacco", kind="diffusion",
        entity={"name": "Tobacco", "wikidata": "Q1566"},
        title="Tobacco from the Americas to the Old World, 1492-1700", date_label="1492-1700", year=1492,
        period={"start": {"year": 1492, "month": 10}, "end": {"year": 1700, "month": 12}},
        camera={"center": [10.0, 25.0], "zoom": 1.9},
        intro="""Tobacco was grown and smoked in the Americas for thousands of years before Europeans met it in Cuba in 1492. Within two centuries it crossed the Atlantic, reached Africa, the Ottoman lands, Japan and Java, and became a heavily traded commodity. It went in ships and caravans along the lanes of empire and the Atlantic slave trade, used first as medicine and then for pleasure. A sultan, a patriarch and an emperor banned it, a king taxed it and a pope condemned it in churches, mostly in vain, and by the 1650s it was established across Africa. This replay follows the leaf from the Caribbean to the plantations of Virginia and Bahia and to the smokers of three continents.""",
        outcome="By 1700 tobacco was a major industry in Europe and its colonies, and most major civilisations had been introduced to it, many making it their own.",
        uncertainty="Every route is a reconstruction. The carriers are recorded (the Spanish to the Ottoman lands, Moroccan caravans to Timbuktu, French and Portuguese ships to Africa) but no ports or roads; for Japan only the year and the Portuguese sailors are recorded, and for the road from Istanbul to Damascus no carrier at all. No route is reconstructed beyond Goa towards Japan, or to Java. The scouts' sighting in Cuba is recorded only as in the interior of the island; its place inland from the northeast-coast landing is a reconstruction. Seville, Istanbul, Luanda, Costa da Mina and the other named places are representative of wider coasts, and every regional outline is approximate. Accounts differ on the first arrival in Spain: one gives about 1528, another the seeds Francisco Hernandez de Toledo brought in 1559. The will of Diego Columbus naming a Lisbon tobacco merchant is dated only as 'by 1533'. One account dates Rolfe's first cash crop to 1612, another ties it to his arrival in 1609. The Ottoman arrival is dated only to the late sixteenth century, the 1602 fatwa is given without a place of issue, and the Bahia trade is dated only to the seventeenth and eighteenth centuries.",
        legend=[{"swatch": "#92400e", "label": "Tobacco lane (reconstructed)", "style": "line"},
                {"swatch": "#65a30d", "label": "Spread of the leaf", "style": "fill"}],
        sources=[{"title": "Tobacco, Wikipedia", "url": "https://en.wikipedia.org/wiki/Tobacco", "kind": "web"},
                 {"title": "History of tobacco, Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_tobacco", "kind": "web"},
                 {"title": "Tobacco smoking, Wikipedia", "url": "https://en.wikipedia.org/wiki/Tobacco_smoking", "kind": "web"},
                 {"title": "Christopher Columbus, Wikipedia", "url": "https://en.wikipedia.org/wiki/Christopher_Columbus", "kind": "web"}],
        sides=[{"id": "spain", "name": "Spain", "color": "#b91c1c", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}},
               {"id": "portugal", "name": "Portugal", "color": "#15803d", "polity": {"name": PORT[0], "wikidata": PORT[1]}},
               {"id": "england", "name": "England", "color": "#1d4ed8", "polity": {"name": ENGL[0], "wikidata": ENGL[1]}},
               {"id": "france", "name": "France", "color": "#7c3aed", "polity": {"name": FRAN[0], "wikidata": FRAN[1]}},
               {"id": "ottoman", "name": "Ottoman Empire", "color": "#c2410c", "polity": {"name": OTTO[0], "wikidata": OTTO[1]}},
               {"id": "dutch", "name": "Dutch", "color": "#0e7490", "polity": {"name": DUTCH[0], "wikidata": DUTCH[1]}},
               {"id": "morocco", "name": "Morocco", "color": "#a16207", "polity": {"name": SAADI[0], "wikidata": SAADI[1]}}],
        units=[{"id": "spanish-ship", "side": "spain", "kind": "merchant_ship", "label": "Spanish tobacco ship"},
               {"id": "port-ship", "side": "portugal", "kind": "merchant_ship", "label": "Portuguese ship"},
               {"id": "nicot", "side": "france", "kind": "expedition", "label": "Nicot's consignment"},
               {"id": "english-ship", "side": "england", "kind": "merchant_ship", "label": "English ship"},
               {"id": "caravan", "side": "morocco", "kind": "caravan", "label": "Moroccan caravan"},
               {"id": "ottoman-trader", "side": "ottoman", "kind": "caravan", "label": "Ottoman leaf trade"},
               {"id": "bahia-ship", "side": "portugal", "kind": "merchant_ship", "label": "Bahia tobacco ship"},
               {"id": "levant-trader", "side": "ottoman", "kind": "caravan", "label": "Leaf trade to Damascus"}],
        features=features,
    )
