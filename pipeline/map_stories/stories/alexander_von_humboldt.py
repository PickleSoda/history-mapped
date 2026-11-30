"""Alexander von Humboldt's Spanish American expedition (1799-1804) and Russian journey (1829) - map story (schema 3, exploration).
Sources: the Wikipedia article on Alexander von Humboldt (lead, "Spanish American expedition" and "Expedition in Russia" sections), read through brief and research.
Anchors: town and volcano points from OpenStreetMap/Wikidata via `places`; Havana, Quito, Mexico City, Caripe, Cuernavaca, New Spain from the brief.
Reconstructed: every route line (waypoints are named stops joined by straight or coastal legs), the Orinoco waypoints, the 1804 sea legs, the Siberian road.
Left out: nothing crosses the 180th meridian; the Pacific legs of the 1803 voyage run along the American coast."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

MADRID = (-3.70, 40.42)
CORUNA = (-8.414, 43.345)
TENERIFE = (-16.251, 28.467)
CUMANA = (-64.158, 10.450)
CARACAS = (-66.915, 10.506)
VALENCIA = (-67.725, 10.183)
CARIPE = (-63.505, 10.172)
APURE = (-67.471, 7.884)
ATURES = (-67.60, 5.66)
ESMERALDA = (-65.543, 3.177)
ANGOSTURA = (-63.547, 8.103)
HAVANA = (-82.359, 23.135)
CARTAGENA = (-75.544, 10.427)
HONDA = (-74.736, 5.210)
BOGOTA = (-74.084, 4.653)
QUITO = (-78.512, -0.220)
CHIMBORAZO = (-78.816, -1.469)
LIMA = (-77.031, -12.046)
CALLAO = (-77.139, -12.052)
GUAYAQUIL = (-79.887, -2.190)
ACAPULCO = (-99.894, 16.868)
TAXCO = (-99.605, 18.557)
CUERNAVACA = (-99.234, 18.919)
MEXICO = (-99.136, 19.354)
GUANAJUATO = (-101.253, 21.016)
VERACRUZ = (-96.138, 19.200)
PHILA = (-75.164, 39.953)
WASH = (-77.036, 38.895)
DELAWARE = (-74.95, 38.75)
BORDEAUX = (-0.580, 44.841)
SPB = (30.316, 59.939)
MOSCOW = (37.617, 55.751)
YEKAT = (60.601, 56.838)
TOBOLSK = (68.251, 58.200)
OMSK = (73.372, 54.991)
YENISEI = (92.85, 56.01)

SPAIN = ("Spanish Empire", "Q80702")
NSPAIN = ("New Spain", "Q170603")
USA = ("United States", "Q30")
RUSSIA = ("Russian Empire", "Q34266")
PRUSSIA = ("Kingdom of Prussia", "Q27306")
HUMBOLDT = ("Alexander von Humboldt", "Q6694")
BONPLAND = ("Aimé Bonpland", "Q405702")

# Sea legs keep off land: round Cape Finisterre, south of Tenerife, past the Araya peninsula into the Gulf of
# Cariaco, south of Jamaica and round Cape San Antonio to Havana, off the Peruvian coast and down the Guayas
# estuary, through the Florida Straits, up Delaware Bay, and up the Gironde to Bordeaux.
CUBA_WEST = [(-84.2, 23.2), (-85.3, 21.9), (-84.3, 20.6)]  # Havana's coast west to Cape San Antonio and south
GUAYAS = [(-79.86, -2.4), (-79.8, -2.5), (-79.85, -2.65), (-79.9, -2.85), (-79.95, -3.07), (-80.4, -3.12)]  # Guayaquil down the estuary
DEL_BAY = [(-75.14, 39.9), (-75.3, 39.85), (-75.43, 39.8), (-75.5, 39.7), (-75.56, 39.6), (-75.55, 39.5),
           (-75.49, 39.4), (-75.37, 39.3), (-75.27, 39.2), (-75.1, 39.0)]  # Philadelphia down the Delaware
L_ATL = [CORUNA, (-8.5, 43.48), (-9.5, 43.25), (-9.75, 42.6), (-12.0, 36.0), (-15.9, 28.6), TENERIFE,
         (-16.15, 28.25), (-16.4, 27.9), (-40.0, 19.0), (-62.5, 11.6), (-63.6, 10.85), (-64.45, 10.75), (-64.4, 10.52), CUMANA]
L_VEN = [CUMANA, CARIPE, CUMANA, CARACAS, VALENCIA]
L_ORI = [VALENCIA, APURE, ATURES, ESMERALDA, ANGOSTURA]
L_CUBA = [ANGOSTURA, CUMANA, (-64.4, 10.52), (-64.45, 10.75), (-70.0, 14.5), (-77.5, 16.8)] + CUBA_WEST[::-1] + [(-82.4, 23.2), HAVANA]
L_MAG = [HAVANA, (-82.4, 23.2)] + CUBA_WEST + [(-76.0, 14.0), CARTAGENA, HONDA, BOGOTA]
L_AND = [BOGOTA, QUITO, CHIMBORAZO, QUITO, (-78.5, -7.2), LIMA, CALLAO]
L_PAC = ([CALLAO, (-79.3, -10.0), (-81.6, -6.0), (-81.6, -4.2), (-81.0, -3.0)] + GUAYAS[::-1] + [GUAYAQUIL] + GUAYAS
         + [(-81.3, -2.8), (-82.5, -1.5), (-86.0, 5.0), (-93.0, 12.0), (-99.9, 16.7), ACAPULCO])
L_MEX1 = [ACAPULCO, TAXCO, CUERNAVACA, MEXICO]
L_MEX2 = [MEXICO, GUANAJUATO, MEXICO, VERACRUZ]
L_GULF = [VERACRUZ, (-93.0, 21.8), (-89.5, 23.0), (-85.5, 23.2), HAVANA]
L_USA = ([HAVANA, (-82.36, 23.25), (-81.2, 23.6), (-80.0, 24.6), (-79.75, 25.6), (-79.8, 27.0), (-77.5, 32.0), (-75.0, 35.3),
          (-74.5, 37.0), DELAWARE] + DEL_BAY[::-1] + [PHILA, WASH])
L_HOME = ([WASH, PHILA] + DEL_BAY + [DELAWARE, (-60.0, 41.0), (-30.0, 43.5), (-10.0, 44.8), (-1.3, 45.6), (-1.0, 45.57),
          (-0.85, 45.45), (-0.74, 45.33), (-0.712, 45.22), (-0.665, 45.14), (-0.62, 45.06), (-0.56, 45.03), (-0.55, 44.96), BORDEAUX])
L_RU1 = [SPB, MOSCOW, YEKAT]
L_RU2 = [YEKAT, TOBOLSK, OMSK, YENISEI]


def build() -> dict:
    st = Story()
    st.step("madrid", "A permit in Madrid", "Spring 1799",
        """Humboldt, a Prussian mining official turned private scholar, had wanted a berth on a French voyage round the world, but the voyage was postponed. A plan to join the French in Egypt also failed. With the botanist Aimé Bonpland he went to Madrid instead. There, helped by the Saxon envoy, he was presented to the Spanish king in March 1799 and received leave to travel in Spain's American realms at his own cost. Under the Habsburgs Spain had guarded those realms against foreign travellers; the Bourbon monarch was open to the proposal and gave him access to crown officials and records.""",
        date=when(1799, 3, end=(1799, 5)), camera={"center": [-5.0, 41.5], "zoom": 5.0},
        entities=[ent(*HUMBOLDT, role="traveller"), ent(*BONPLAND, role="botanist and companion"),
                  ent(*SPAIN, role="granted the permit", show=True), ent(*PRUSSIA, role="Humboldt's home state")])
    st.state("madrid", active=True)

    st.step("crossing", "Across the Atlantic", "June-July 1799",
        """The two men sailed from La Coruna on the ship Pizarro on 5 June 1799. They spent six days at Tenerife, where Humboldt climbed the Teide volcano, then crossed to South America. Typhoid on board made the captain give up Havana and land in northern Venezuela instead, at Cumana on 16 July. Humboldt had no fixed plan of exploration, and he later wrote that the diversion made his journeys along the Orinoco possible. Off the coast the ship met two dugout canoes, and the captain accepted one of the Indians in them as pilot; Humboldt hired this man, Carlos del Pino, as a guide.""",
        date=when(1799, 6, end=(1799, 7)), camera={"center": [-38.0, 28.0], "zoom": 3.2},
        entities=[ent(*SPAIN, role="realm they entered", show=True)])
    st.state("route", active=True, line=chain(L_ATL))
    st.state("coruna", active=True); st.state("tenerife", active=True); st.state("cumana", active=True)
    st.put("exp", start=list(CORUNA), at=list(CUMANA), move="sail", via=L_ATL[1:-1]); conj(st)

    st.step("aragua", "Cumana, Caracas and the Aragua valley", "July 1799 - February 1800",
        """After landing, Humboldt worked on the Venezuelan coast. He visited the mission at Caripe and the Guacharo cave, where he found the oilbird, watched the Leonid meteors on the night of 11-12 November, and spent about two months in Caracas as guest of the captain general. In the valley of Aragua he studied Lake Valencia and blamed the fall of its waters on the clearing of the forest; it is here that he is said to have developed his idea of human-made climate change. He climbed the Avila with the young poet Andres Bello.""",
        date=when(1799, 7, end=(1800, 2)), camera={"center": [-65.5, 10.0], "zoom": 6.0},
        entities=[ent(*SPAIN, role="ruling Venezuela", show=True), ent("Caripe", "Q1912111", role="mission visited")])
    st.state("route", line=chain(L_ATL, L_VEN))
    st.state("caracas", active=True); st.state("caripe", active=True); st.state("valencia", active=True)
    st.put("exp", at=list(VALENCIA), move="march", via=L_VEN[1:-1]); conj(st)

    st.step("orinoco", "Up the Orinoco", "February - June 1800",
        """In February 1800 the pair set out inland on a four-month trip of some 2,776 km, hoping to establish the link between the Orinoco and Amazon systems through the Casiquiare channel. It had been known for decades, but Humboldt fixed the exact point where the rivers divide, recorded the Maipure and the vanished Atures peoples, and in March met the electric eels. He also dismissed the myth of Raleigh's Lake Parime.""",
        date=when(1800, 2, end=(1800, 6)), camera={"center": [-65.5, 6.5], "zoom": 6.0},
        entities=[ent(*SPAIN, role="claimed the region", show=True), ent(*BONPLAND, role="companion")])
    st.state("route", line=chain(L_ATL, L_VEN, L_ORI))
    st.state("orinocoarea", active=True, area=hull(APURE, ATURES, ESMERALDA, ANGOSTURA, km=45))
    st.state("apure", active=True); st.state("esmeralda", active=True); st.state("angostura", active=True)
    st.put("exp", at=list(ANGOSTURA), move="explore", via=L_ORI[1:-1]); conj(st)

    st.step("cuba1", "The second discoverer of Cuba", "November 1800 - March 1801",
        """Humboldt and Bonpland set sail for Cuba on 24 November 1800 and landed on 19 December. At Havana Humboldt surveyed the city and nearby towns, befriended the landowner Francisco de Arango y Parreno, and travelled with him through the sugar districts of Guines, Matanzas and Trinidad, gathering figures on population, production and trade. He also helped the shipwrecked botanist John Fraser win leave to stay and trusted him with specimen cases bound for Berlin. They sailed for the mainland on 5 March 1801.""",
        date=when(1800, 11, end=(1801, 3)), camera={"center": [-76.0, 17.0], "zoom": 4.4},
        entities=[ent("Havana", "Q1563", role="base in Cuba"), ent(*SPAIN, role="ruling Cuba", show=True)])
    st.state("route", line=chain(L_ATL, L_VEN, L_ORI, L_CUBA))
    st.state("havana", active=True)
    st.put("exp", start=list(ANGOSTURA), at=list(HAVANA), move="sail", via=L_CUBA[1:-1]); conj(st)

    st.step("mutis", "Cartagena, the Magdalena and Bogota", "March - September 1801",
        """Back on the mainland at Cartagena de Indias on 30 March 1801, they went up the swollen Magdalena to Honda and reached Bogota on 6 July. There, staying until 8 September, they met the botanist Jose Celestino Mutis, who let Humboldt study the great collection of plant paintings made by the Royal Botanical Expedition of New Granada. Humboldt was so impressed that he dedicated his first botanical volume to Mutis. Word that the French Baudin expedition was at last under way then pushed them south in haste.""",
        date=when(1801, 3, end=(1801, 9)), camera={"center": [-76.5, 8.0], "zoom": 5.4},
        entities=[ent(*SPAIN, role="ruling New Granada", show=True)])
    st.state("route", line=chain(L_ATL, L_VEN, L_ORI, L_CUBA, L_MAG))
    st.state("cartagena", active=True); st.state("bogota", active=True)
    st.put("exp", start=list(HAVANA), at=list(BOGOTA), move="sail", via=L_MAG[1:-1]); conj(st)

    st.step("quito", "Quito, the volcanoes and Chimborazo", "1802",
        """They crossed the frozen ridges of the Cordillera Real and reached Quito on 6 January 1802. In Ecuador Humboldt climbed the active volcano Pichincha and, in 1802, with Bonpland, a number of Indians and the Ecuadorian noble Carlos Montufar, the extinct volcano Chimborazo. The party reached 19,286 feet (5,878 m), 1,000 feet short of the summit, then a record altitude for a Westerner. His cross-section of Chimborazo, first sketched in South America, showed the plants and animals found at each elevation with the temperature, humidity and air pressure there; it appeared as a fold-out in his Essay on the Geography of Plants (1807).""",
        date=when(1802, 1, end=(1802, 12)), camera={"center": [-78.3, -1.0], "zoom": 6.4},
        entities=[ent("Quito", "Q2900", role="base in Ecuador"), ent(*SPAIN, role="ruling the Audiencia of Quito", show=True)])
    st.state("route", line=chain(L_ATL, L_VEN, L_ORI, L_CUBA, L_MAG, [BOGOTA, QUITO, CHIMBORAZO]))
    st.state("quito", active=True); st.state("chimborazo", active=True)
    st.put("exp", at=list(CHIMBORAZO), move="explore", via=[QUITO]); conj(st)

    st.step("lima", "Down to Lima and Callao", "Late 1802",
        """Humboldt's Andean journey ended with a trip towards the headwaters of the Amazon on the way to Lima. At Callao, the port of Peru, he observed the transit of Mercury across the sun on 9 November 1802 and studied guano, whose nitrogen made it a fertiliser; its later introduction into Europe was due mainly to his writings. Unable to join a voyage to the Pacific, the pair headed instead for New Spain, which they had not intended to visit.""",
        date=when(1802, 9, end=(1802, 12)), camera={"center": [-77.5, -7.0], "zoom": 5.0},
        entities=[ent(*SPAIN, role="ruling the Viceroyalty of Peru", show=True)])
    st.state("route", line=chain(L_ATL, L_VEN, L_ORI, L_CUBA, L_MAG, L_AND))
    st.state("lima", active=True); st.state("callao", active=True)
    st.put("exp", at=list(CALLAO), move="march", via=[QUITO, (-78.5, -7.2), LIMA]); conj(st)

    st.step("acapulco", "By sea to Acapulco, then up to Mexico City", "January - spring 1803",
        """Sailing from the Ecuadorian port of Guayaquil, they landed at Acapulco on 15 February 1803. Humboldt noticed that the ship's captain had misplaced the port and measured its longitude with his instruments. Then they rode the mule road inland through Taxco, a silver town, and in April to Cuernavaca, which he called the city of eternal spring. At every stage he recorded heights, which later became a profile chart of the road. They arrived in Mexico City with a letter of welcome from the viceroy.""",
        date=when(1803, 1, end=(1803, 4)), camera={"center": [-92.0, 12.0], "zoom": 3.6},
        entities=[ent(*NSPAIN, role="viceroyalty entered", show=True), ent("Cuernavaca", "Q204245", role="visited April 1803"),
                  ent("Mexico City", "Q1489", role="capital of New Spain")])
    st.state("route", line=chain(L_ATL, L_VEN, L_ORI, L_CUBA, L_MAG, L_AND, L_PAC, L_MEX1))
    st.state("acapulco", active=True); st.state("taxco", active=True); st.state("cuernavaca", active=True); st.state("mexico", active=True)
    st.put("exp", start=list(CALLAO), at=list(MEXICO), move="sail", via=L_PAC[1:] + L_MEX1[1:-1]); conj(st)

    st.step("mexico", "Mexico City and the Guanajuato silver mines", "1803 - early 1804",
        """Humboldt spent about a year in New Spain, working with a passport that opened crown records, mines and old monuments. Mexico City, then the largest city in the Americas, impressed him: he declared that no city of the new continent, the United States included, had such great and solid scientific establishments, and pointed to its Royal College of Mines, Royal Botanical Garden and Royal Academy of San Carlos. At the Valenciana silver mine in Guanajuato, then the most important in the Spanish empire, he studied the whole mining operation and its output; his report on silver mining is considered the strongest section of his Political Essay on New Spain. He left for the Gulf through Veracruz.""",
        date=when(1803, 5, end=(1804, 1)), camera={"center": [-99.0, 19.8], "zoom": 6.0},
        entities=[ent(*NSPAIN, role="host viceroyalty", show=True), ent("Mexico City", "Q1489", role="base for the year")])
    st.state("route", line=chain(L_ATL, L_VEN, L_ORI, L_CUBA, L_MAG, L_AND, L_PAC, L_MEX1, L_MEX2))
    st.state("newspain", active=True, area=hull(TAXCO, MEXICO, GUANAJUATO, VERACRUZ, km=40))
    st.state("guanajuato", active=True); st.state("veracruz", active=True)
    st.put("exp", at=list(VERACRUZ), move="march", via=[GUANAJUATO, MEXICO]); conj(st)

    st.step("cuba2", "A second stay in Cuba", "January - April 1804",
        """From Veracruz the travellers returned to Cuba, arriving on 7 January 1804 and staying until 29 April. Humboldt collected plants, took notes, did mineral surveys, met his scientific and landowner friends and finished his collection of the island's plants and animals, which he later published in his Political Essay on Cuba.""",
        date=when(1804, 1, end=(1804, 4)), camera={"center": [-90.0, 22.0], "zoom": 4.8},
        entities=[ent(*SPAIN, role="ruling Cuba", show=True), ent("Havana", "Q1563", role="base in Cuba")])
    st.state("route", line=chain(L_ATL, L_VEN, L_ORI, L_CUBA, L_MAG, L_AND, L_PAC, L_MEX1, L_MEX2, L_GULF))
    st.put("exp", start=list(VERACRUZ), at=list(HAVANA), move="sail", via=L_GULF[1:-1]); conj(st)

    st.step("usa", "An unplanned visit to Jefferson", "May - June 1804",
        """Leaving Cuba, Humboldt chose to visit the United States and wrote to President Thomas Jefferson, who invited him to Washington. He met scientists in Philadelphia, including Caspar Wistar, Benjamin Smith Barton and Benjamin Rush, then held many intense discussions with Jefferson in Washington and exchanged information with the Treasury Secretary Albert Gallatin. He gave Jefferson the latest information on the population, trade, agriculture and military of New Spain, and, as Jefferson was unsure where the border of newly purchased Louisiana lay, a two-page report on it.""",
        date=when(1804, 5, end=(1804, 6)), camera={"center": [-77.0, 33.0], "zoom": 4.4},
        entities=[ent("Thomas Jefferson", "Q11812", role="host and president"), ent(*USA, role="visited", show=True)])
    st.state("route", line=chain(L_ATL, L_VEN, L_ORI, L_CUBA, L_MAG, L_AND, L_PAC, L_MEX1, L_MEX2, L_GULF, L_USA))
    st.state("phila", active=True); st.state("wash", active=True)
    st.put("exp", start=list(HAVANA), at=list(WASH), move="sail", via=L_USA[1:-1]); conj(st)

    st.step("home", "Home to Bordeaux", "3 August 1804",
        """After about six weeks in the United States Humboldt sailed from the mouth of the Delaware and landed at Bordeaux on 3 August 1804, five years after leaving Spain. He brought back thousands of plant specimens, a diary of some 4,000 pages, instrument readings and an encyclopedic mass of scientific, political and archaeological material. In 1808 he settled in Paris to see the work through the press; he had hoped it would take two years, but it took twenty-one and even then remained incomplete.""",
        date=when(1804, 8), camera={"center": [-38.0, 40.0], "zoom": 3.2},
        entities=[ent(*HUMBOLDT, role="returned"), ent(*PRUSSIA, role="his home state")])
    st.state("route", line=chain(L_ATL, L_VEN, L_ORI, L_CUBA, L_MAG, L_AND, L_PAC, L_MEX1, L_MEX2, L_GULF, L_USA, L_HOME))
    st.state("bordeaux", active=True)
    st.put("exp", at=list(BORDEAUX), move="sail", via=L_HOME[1:-1]); conj(st)

    st.step("russia1", "Twenty-five years later: to the Urals", "From May 1829",
        """In 1829, aged almost sixty, Humboldt made the Asian journey he had long dreamed of, at the invitation and expense of the Russian government. Its finance minister, Count Georg von Cancrin, had asked him whether a platinum-based currency was possible and invited him to the Urals; the Russians wanted expert knowledge of their resources. With the mineralogist Gustav Rose and others, travelling by coach with an iron-free tent for magnetic readings, he went from the Neva towards the Ural Mountains over post roads, changing horses at stations. The Russians controlled the programme closely at each stop.""",
        date=when(1829, 5, end=(1829, 7)), camera={"center": [42.0, 57.5], "zoom": 3.6},
        entities=[ent(*RUSSIA, role="host and sponsor", show=True)])
    st.state("russia", active=True, line=chain(L_RU1))
    st.state("spb", active=True); st.state("moscow", active=True); st.state("yekat", active=True)
    st.put("exp", start=list(SPB), at=list(YEKAT), move="march", via=[MOSCOW]); conj(st)

    st.step("russia2", "On to Tobolsk and the Yenisei", "July - November 1829",
        """Tobolsk was meant to be the farthest point, but Humboldt wrote to Cancrin that he was extending the trip and went on east along the Siberian highway, sometimes covering 160 km in a day. At the end of July the party was halted and warned of an anthrax outbreak, but he decided to go on. Between May and November 1829 the expedition crossed the empire from the Neva to the Yenisei, 9,614 miles (15,472 km) in twenty-five weeks; in the end the expedition took eight months, travelled 15,500 km, stopped at 658 post stations and used 12,244 horses. The journey was too rapid to be of much scientific use, but it corrected the exaggerated estimate of the height of the Central Asian plateau.""",
        date=when(1829, 7, end=(1829, 11)), camera={"center": [65.0, 57.0], "zoom": 3.2},
        entities=[ent(*RUSSIA, role="host and sponsor", show=True)])
    st.state("russia", line=chain(L_RU1, L_RU2))
    st.state("tobolsk", active=True); st.state("yenisei", active=True)
    st.put("exp", at=list(YENISEI), move="march", via=L_RU2[1:-1]); conj(st)

    features = [
        city("madrid", MADRID, "Madrid", name="Madrid", kind="city"),
        city("coruna", CORUNA, "La Coruna", name="A Coruña", kind="port"),
        city("tenerife", TENERIFE, "Tenerife", name="Santa Cruz de Tenerife", kind="port"),
        city("cumana", CUMANA, "Cumana", name="Cumaná", kind="port"),
        city("caracas", CARACAS, "Caracas", name="Caracas", kind="city"),
        city("caripe", CARIPE, "Caripe", name="Caripe", qid="Q1912111", kind="town"),
        city("valencia", VALENCIA, "Lake Valencia", name="Lake Valencia", kind="site"),
        city("apure", APURE, "San Fernando de Apure", name="San Fernando de Apure", kind="town"),
        city("esmeralda", ESMERALDA, "Esmeralda", name="Esmeralda", kind="town"),
        city("angostura", ANGOSTURA, "Angostura", name="Ciudad Bolívar", kind="port"),
        city("havana", HAVANA, "Havana", name="Havana", qid="Q1563", kind="port"),
        city("cartagena", CARTAGENA, "Cartagena", name="Cartagena", kind="port"),
        city("bogota", BOGOTA, "Bogota", name="Bogotá", kind="city"),
        city("quito", QUITO, "Quito", name="Quito", qid="Q2900", kind="city"),
        city("chimborazo", CHIMBORAZO, "Chimborazo", name="Chimborazo", kind="site"),
        city("lima", LIMA, "Lima", name="Lima", kind="city"),
        city("callao", CALLAO, "Callao", name="Callao", kind="port"),
        city("acapulco", ACAPULCO, "Acapulco", name="Acapulco", kind="port"),
        city("taxco", TAXCO, "Taxco", name="Taxco", kind="town"),
        city("cuernavaca", CUERNAVACA, "Cuernavaca", name="Cuernavaca", qid="Q204245", kind="town"),
        city("mexico", MEXICO, "Mexico City", name="Mexico City", qid="Q1489", kind="city"),
        city("guanajuato", GUANAJUATO, "Guanajuato", name="Guanajuato", kind="city"),
        city("veracruz", VERACRUZ, "Veracruz", name="Veracruz", kind="port"),
        city("phila", PHILA, "Philadelphia", name="Philadelphia", kind="city"),
        city("wash", WASH, "Washington", name="Washington, D.C.", kind="city"),
        city("bordeaux", BORDEAUX, "Bordeaux", name="Bordeaux", kind="port"),
        city("spb", SPB, "Saint Petersburg", name="Saint Petersburg", kind="city"),
        city("moscow", MOSCOW, "Moscow", name="Moscow", kind="city"),
        city("yekat", YEKAT, "Urals (Yekaterinburg)", name="Yekaterinburg", kind="city"),
        city("tobolsk", TOBOLSK, "Tobolsk", name="Tobolsk", kind="city"),
        city("yenisei", YENISEI, "Yenisei", name="Krasnoyarsk", kind="city"),
        march("route", "Humboldt's route, 1799-1804", chain(L_ATL, L_VEN, L_ORI, L_CUBA, L_MAG, L_AND, L_PAC, L_MEX1, L_MEX2, L_GULF, L_USA, L_HOME), route_kind="voyage"),
        march("russia", "Humboldt's Russian road, 1829", chain(L_RU1, L_RU2), route_kind="road"),
        region("orinocoarea", "extent", "Orinoco country surveyed", hull(APURE, ATURES, ESMERALDA, ANGOSTURA, km=45), side="h"),
        region("newspain", "extent", "New Spain, the central plateau", hull(TAXCO, MEXICO, GUANAJUATO, VERACRUZ, km=40), side="h"),
    ]
    return st.doc(
        schema=3, slug="alexander-von-humboldt", kind="exploration",
        entity={"name": "Alexander von Humboldt", "wikidata": "Q6694"},
        title="Alexander von Humboldt in the Americas, 1799-1804, and Russia, 1829",
        date_label="1799-1804, 1829", year=1799,
        period={"start": {"year": 1799, "month": 3}, "end": {"year": 1829, "month": 11}},
        camera={"center": [-70.0, 12.0], "zoom": 2.6},
        intro="""In 1799 a former Prussian mining official and polymath, Alexander von Humboldt, received an unusual permit from the Spanish crown: leave to travel at his own cost through its American realms. With the botanist Aime Bonpland he spent five years on the road, from the Venezuelan coast and the Orinoco to Cuba, the Colombian and Ecuadorian Andes, Lima, Mexico and, last, the young United States. He made systematic measurements of heights, climate, magnetism and other natural phenomena and recorded where plants and animals lived in relation to them. Twenty-five years later, at nearly sixty, he made a state-sponsored journey from Saint Petersburg across the Urals into Siberia. The story follows both journeys.""",
        outcome="""Humboldt came home with a huge body of measurements and specimens, from which he helped found biogeography and the study of the climate-vegetation link; the Russian trip added comparative data.""",
        uncertainty="""All routes are reconstructions: the recorded stops are joined by straight, coastal or river legs, and every sea leg (the Atlantic crossings, Venezuela to Havana, Havana to Cartagena, Callao by Guayaquil to Acapulco, Veracruz to Havana, Havana to the Delaware) is conjectural. The Venezuelan port they sailed from for Cuba is not recorded; Cumana is assumed. On the Orinoco the stops at San Fernando de Apure, Atures, Esmeralda and Angostura (now Ciudad Bolivar) are assumed, and the extent of the country surveyed is approximate. Cajamarca is an assumed waypoint between Quito and Lima. The Chimborazo climb is dated only to 1802. The dates of the US visit are inferred from the departure from Cuba on 29 April 1804, a stay of six weeks and the landing at Bordeaux on 3 August. In Russia, Moscow, the Urals stop at Yekaterinburg, Omsk and Krasnoyarsk as the Yenisei point are assumed, and the split of the journey into the Urals and Siberian stages is inferred: only the span from May to November and the anthrax warning at the end of July are dated. The Russian journey is given both as twenty-five weeks and 15,472 km from the Neva to the Yenisei and as eight months and 15,500 km for the whole expedition.""",
        legend=[{"swatch": "#b45309", "label": "Route (reconstructed)", "style": "line"},
                {"swatch": "#2563eb", "label": "Area explored (approximate)", "style": "fill"}],
        sources=[{"title": "Alexander von Humboldt - Wikipedia", "url": "https://en.wikipedia.org/wiki/Alexander_von_Humboldt", "kind": "web"}],
        sides=[{"id": "h", "name": "Humboldt's expedition", "color": "#b45309"}],
        units=[{"id": "exp", "side": "h", "kind": "expedition", "label": "Humboldt's party"}],
        features=features,
    )
