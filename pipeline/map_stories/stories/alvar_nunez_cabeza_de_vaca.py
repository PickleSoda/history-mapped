"""Cabeza de Vaca and the Narvaez expedition, 1527-1536 - map story builder (schema 3, exploration).
Sources: Wikipedia, Alvar Nunez Cabeza de Vaca (read through brief and research).
Anchors: towns from OSM/Wikidata points via places; reconstructed: the Atlantic crossing, the landing site (Tampa Bay,
the leaning opinion), the overland march, the coastal rafts, and the whole walk from Galveston to Culiacan.
The return voyage to Spain in 1537 and his later Rio de la Plata career lie outside the span and are not drawn."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

SANLUCAR = (-6.353, 36.776)
SANTO_DOMINGO = (-69.892, 18.471)
SANTIAGO = (-75.829, 20.022)
TRINIDAD = (-79.967, 21.8)
JAGUA = (-80.453, 22.146)
HAVANA = (-82.359, 23.135)
TAMPA = (-82.572, 27.689)
APALACHEE = (-84.281, 30.438)
AUTE = (-84.1, 30.0)
GALVESTON = (-94.79, 29.3)
CULIACAN = (-107.393, 24.798)
MEXICO = (-99.133, 19.433)
PANUCO = (-98.18, 22.056)

LEG_ATL = [SANLUCAR, (-17.0, 27.5), (-45.0, 22.5), (-62.0, 18.6), SANTO_DOMINGO]
LEG_CUBA = [SANTO_DOMINGO, (-72.5, 19.6), SANTIAGO]
LEG_TRINIDAD = [SANTIAGO, (-77.5, 19.8), (-79.2, 21.3), TRINIDAD]
LEG_HAV = [JAGUA, (-81.5, 22.0), (-83.0, 22.1), HAVANA]
LEG_GULF = [HAVANA, (-83.6, 24.8), (-83.5, 26.5), TAMPA]
LEG_MARCH = [TAMPA, (-82.4, 28.0), (-82.7, 29.0), (-83.4, 29.9), APALACHEE]
LEG_RAFTS = [AUTE, (-85.5, 29.8), (-87.5, 30.2), (-89.2, 29.1), (-91.5, 29.2), (-93.2, 29.5), GALVESTON]
LEG_TEXAS = [GALVESTON, (-96.5, 28.3), (-97.6, 27.4), (-98.8, 26.4)]
LEG_COAHUILA = [(-98.8, 26.4), (-100.5, 27.4), (-102.5, 27.8), (-104.5, 28.2)]
LEG_WEST = [(-104.5, 28.2), (-106.2, 27.0), (-107.0, 25.8), CULIACAN]
LEG_MEX = [CULIACAN, (-105.5, 22.5), (-103.0, 20.8), MEXICO]

CASTILE = ("Crown of Castile", "Q217196")
HABSBURG = ("Habsburg Spain", "Q600093")
FLORIDA = ("Spanish Florida", "Q555528")
NARVAEZ = ("Pánfilo de Narváez", "Q40524")
ESTEVAN = ("Estevanico", "Q1370004")
CABEZA = ("Álvar Núñez Cabeza de Vaca", "Q250763")


def build() -> dict:
    st = Story()
    st.step("departure", "Five ships leave Sanlúcar", "June 1527", """In December 1526 Charles V commissioned Pánfilo de Narváez to explore and settle La Florida, and named Álvar Núñez Cabeza de Vaca royal treasurer, second in rank. A veteran of the Italian wars and the Comunero revolt, Cabeza de Vaca sailed with Narváez on 17 June 1527 with five vessels carrying about 600 soldiers and colonists, a few married women and enslaved Africans. The Atlantic track on the map is a reconstruction between the departure port and the first stop at Hispaniola.""",
            date=when(1527, 6), camera={"center": [-38.0, 25.0], "zoom": 2.6},
            entities=[ent(*HABSBURG, role="the crown behind the venture", show=True),
                      ent(*CABEZA, role="treasurer"), ent(*NARVAEZ, role="commander")])
    st.state("route-atl", active=True, line=chain(LEG_ATL))
    st.state("sanlucar", active=True)
    st.put("fleet", start=list(SANLUCAR), at=list(SANTO_DOMINGO), move="sail", via=LEG_ATL[1:-1])
    conj(st)

    st.step("hispaniola", "Hispaniola and Santiago de Cuba", "Summer-autumn 1527", """At Hispaniola the expedition spent forty-five days reprovisioning and bought a sixth ship, but more than 140 men chose to stay behind. Horses were scarce, so the fleet went on to Cuba and anchored at Santiago. There Narváez sent Cabeza de Vaca with two ships to Trinidad on the south coast to gather supplies, while he himself stayed to recruit men and find horses.""",
            date=when(1527, 8, end=(1527, 10)), camera={"center": [-75.0, 20.5], "zoom": 5.0},
            entities=[ent(*CABEZA, role="sent to Trinidad"), ent(*NARVAEZ, role="stayed at Santiago")])
    st.state("route-atl", line=chain(LEG_ATL, LEG_CUBA))
    st.state("santo-domingo", active=True)
    st.state("santiago", active=True)
    st.put("fleet", at=list(SANTIAGO), move="sail", via=LEG_CUBA[1:-1])
    conj(st)

    st.step("hurricane", "Hurricane at Trinidad", "October 1527 - February 1528", """While Cabeza de Vaca was ashore negotiating for provisions at Trinidad, a hurricane struck in October and destroyed both his ships, killing sixty men and twenty horses. Narváez arrived in early November to collect the survivors and, fearing another storm, decided to winter in Cuba. The four remaining ships lay at the Bay of Jagua under Cabeza de Vaca. In February 1528 Narváez came back with one more ship, and another waited at Havana.""",
            date=when(1527, 10, end=(1528, 2)), camera={"center": [-79.5, 21.8], "zoom": 5.4},
            entities=[ent(*CABEZA, role="in charge of the ships"), ent(*NARVAEZ, role="recruiting in Cuba")])
    st.state("route-atl", line=chain(LEG_ATL, LEG_CUBA, LEG_TRINIDAD))
    st.state("trinidad", active=True, state="disrupted")
    st.state("jagua", active=True)
    st.put("fleet", at=list(JAGUA), move="sail", via=[TRINIDAD])
    conj(st)

    st.step("storm", "Blown into the Gulf", "February-April 1528", """The fleet set out to pick up the last ship at Havana, but another storm drove it off course into the Gulf of Mexico. Short of food and fresh water, the commanders chose to push on to Florida rather than fight their way back to Cuba. In April they sighted land and went ashore. The landing place has long been disputed, though more recent opinion favours the vicinity of Tampa Bay, where they met villages of the Safety Harbor culture.""",
            date=when(1528, 2, end=(1528, 4)), camera={"center": [-83.0, 25.5], "zoom": 5.0},
            entities=[ent(*FLORIDA, role="the land they came to claim"), ent(*NARVAEZ, role="commander")])
    st.state("route-gulf", active=True, line=chain(LEG_HAV, LEG_GULF))
    st.state("havana", active=True)
    st.state("tampa", active=True)
    st.put("fleet", at=list(TAMPA), move="sail", via=LEG_HAV + LEG_GULF[1:-1])
    conj(st)

    st.step("split", "The force divides", "May 1528", """Local people told the Spanish that a rich region called Apalachee lay to the north, and Narváez resolved to find it. Over the strong objections of Cabeza de Vaca, he split the expedition: about 300 men and 42 horses would march overland while the ships, with the women, sailed on to find a harbour. Cabeza de Vaca refused to stay behind and went with the land party. The two groups never met again.""",
            date=when(1528, 5), camera={"center": [-83.5, 28.5], "zoom": 6.0},
            entities=[ent(*NARVAEZ, role="led the land party"), ent(*CABEZA, role="marched north")])
    st.state("tampa", state="contested")
    st.put("army", start=list(TAMPA), at=[-82.7, 29.0], move="march", via=[(-82.4, 28.0)])
    conj(st)

    st.step("apalachee", "Through swamp to Apalachee", "June-July 1528", """After fifteen days without meeting anyone, the column fought off about 200 people at a swift river, probably the Withlacoochee. Cabeza de Vaca led a scouting party downriver and found neither ships nor harbour. Seven weeks after leaving the coast the Spanish reached a village of forty houses, which their guides called Apalachee. He took it with about fifty men and found food and hostages but no gold. Raids on the column killed and wounded some of the Spanish.""",
            date=when(1528, 6, end=(1528, 7)), camera={"center": [-83.5, 29.6], "zoom": 6.2},
            entities=[ent(*FLORIDA, role="the region of the march"), ent(*CABEZA, role="took the village")])
    st.state("route-march", active=True, line=chain(LEG_MARCH))
    st.state("apalachee", active=True, state="captured", by="s")
    st.put("army", at=list(APALACHEE), move="march", via=LEG_MARCH[2:-1])
    conj(st)

    st.step("rafts", "Horses eaten, five boats built", "August-September 1528", """Told that a village called Aute was rich, the Spanish pushed on through the swamps, only to find it burned and abandoned, though unharvested fields gave them food. They gave up the interior and tried for Pánuco. They ate their horses, melted stirrups and spurs into nails and tools with a deerskin bellows, and built five boats. On 22 September 1528 the 242 survivors set out westward along the coast, about fifty men to a boat, Cabeza de Vaca commanding one.""",
            date=when(1528, 8, end=(1528, 9)), camera={"center": [-84.5, 29.8], "zoom": 6.6},
            entities=[ent(*CABEZA, role="commanded one boat")])
    st.hide("fleet")
    st.state("aute", active=True, state="abandoned")
    st.put("army", at=list(AUTE), move="march")
    conj(st)
    st.hide("army")
    st.put("rafts", start=list(AUTE), at=[-85.5, 29.8], move="sail")
    conj(st)

    st.step("coast", "Wrecked on the Island of Doom", "September-November 1528", """The rafts followed the Gulf coast west until the current of the Mississippi swept them out to sea. A hurricane scattered them, and some men died, Narváez among them. In November 1528 two craft carrying some forty survivors each, Cabeza de Vaca's party among them, were wrecked on or near Galveston Island. They named it Malhado, Island of Doom. Of about eighty survivors only fifteen lived through the winter, and the last boats were lost to a wave.""",
            date=when(1528, 9, end=(1528, 11)), camera={"center": [-90.0, 29.4], "zoom": 5.0},
            entities=[ent(*NARVAEZ, role="lost at sea"), ent(*CABEZA, role="washed ashore")])
    st.state("route-rafts", active=True, line=chain(LEG_RAFTS))
    st.state("malhado", active=True, state="founded")
    st.put("rafts", at=list(GALVESTON), move="sail", via=LEG_RAFTS[2:-1])
    conj(st)

    st.step("captivity", "Years among the coastal peoples", "November 1528 - about 1532", """The survivors dwindled quickly and were held for about four years by nomadic groups of the upper Texas coast, including the Han and the Capoque. Only four men finally escaped: Cabeza de Vaca, Andrés Dorantes, Alonso del Castillo and Dorantes's enslaved African, Estevanico. Cabeza de Vaca became a trader and healer, which gave him the freedom to move between groups and to study how they lived.""",
            date=when(1528, 11, end=(1532, 12)), camera={"center": [-95.5, 29.0], "zoom": 6.4},
            entities=[ent(*ESTEVAN, role="one of the four survivors"), ent(*CABEZA, role="trader and healer")])
    st.state("area-coast", active=True, area=hull(GALVESTON, (-96.5, 28.3), (-95.0, 28.8), km=60))
    st.hide("rafts")
    st.put("four", start=list(GALVESTON), at=[-95.6, 28.7], move="explore")
    conj(st)

    st.step("texas", "South across Texas", "about 1532-1535", """The four walked generally south and then west through what is now Texas, keeping near the coast and then turning inland to avoid hostile peoples. Accounts say native followers joined them as they went, since many regarded the strangers as healers with the power of the sun. The exact line is argued by researchers: Cabeza de Vaca wrote only from memory in Spain, without instruments, and by his own admission erred in chronology and geography.""",
            date=when(1532, 12, end=(1535, 6)), camera={"center": [-100.5, 27.4], "zoom": 5.2},
            entities=[ent(*CABEZA, role="walked with three companions"), ent(*ESTEVAN, role="walked with him")])
    st.state("route-walk", active=True, line=chain(LEG_TEXAS, LEG_COAHUILA))
    st.put("four", at=[-104.5, 28.2], move="explore", via=LEG_TEXAS[1:] + LEG_COAHUILA[1:-1])
    conj(st)

    st.step("sinaloa", "Over the Sierra to Culiacán", "1535-1536", """From Coahuila the walkers continued through Nueva Vizcaya, the present Chihuahua and Durango, and then down toward the Gulf of California coast in Sinaloa. The route is traced differently by different scholars, and some place parts of it in New Mexico and Arizona. Near Culiacán they first met fellow Spaniards, the first Europeans Cabeza de Vaca had seen since the disaster in Florida.""",
            date=when(1535, 6, end=(1536, 3)), camera={"center": [-105.5, 26.5], "zoom": 5.6},
            entities=[ent(*CASTILE, role="New Spain's sovereign", show=True), ent(*CABEZA, role="reached Spanish settlers")])
    st.state("route-walk", line=chain(LEG_TEXAS, LEG_COAHUILA, LEG_WEST))
    st.state("culiacan", active=True)
    st.put("four", at=list(CULIACAN), move="explore", via=LEG_WEST[1:-1])
    conj(st)

    st.step("mexico", "Mexico City", "1536", """From Culiacán the survivors went on to Mexico City, the capital of New Spain, having walked and wandered for some eight years. Of the roughly 600 who sailed with Narváez, only these four are known to have come home. From Mexico Cabeza de Vaca sailed back to Europe in 1537, an event that lies beyond this story's span.""",
            date=when(1536, 4), camera={"center": [-103.0, 22.0], "zoom": 5.0},
            entities=[ent(*CASTILE, role="New Spain's sovereign", show=True), ent(*CABEZA, role="reached the viceregal capital")])
    st.state("route-walk", line=chain(LEG_TEXAS, LEG_COAHUILA, LEG_WEST, LEG_MEX))
    st.state("mexico-city", active=True)
    st.put("four", at=list(MEXICO), move="explore", via=LEG_MEX[1:-1])
    conj(st)

    features = [
        city("sanlucar", SANLUCAR, "Sanlúcar de Barrameda", name="Sanlúcar de Barrameda", kind="port"),
        city("santo-domingo", SANTO_DOMINGO, "Santo Domingo", name="Santo Domingo", kind="port"),
        city("santiago", SANTIAGO, "Santiago de Cuba", name="Santiago de Cuba", qid="Q117040", kind="port"),
        city("trinidad", TRINIDAD, "Trinidad", name="Trinidad", qid="Q319272", kind="port"),
        city("jagua", JAGUA, "Bay of Jagua", name="Bay of Jagua", kind="port"),
        city("havana", HAVANA, "Havana", name="Havana", kind="port"),
        site("tampa", TAMPA, "Landing (probably Tampa Bay)", "Tampa Bay landing", None),
        site("apalachee", APALACHEE, "Apalachee village", "Apalachee", None),
        site("aute", AUTE, "Aute", "Aute", None),
        site("malhado", GALVESTON, "Malhado (Galveston Island)", "Malhado", None),
        city("culiacan", CULIACAN, "Culiacán", name="Culiacán", kind="town"),
        city("mexico-city", MEXICO, "Mexico City", name="Mexico City", kind="city"),
        march("route-atl", "Atlantic crossing and Caribbean, 1527", sea_chain(LEG_ATL, LEG_CUBA, LEG_TRINIDAD), route_kind="voyage"),
        march("route-gulf", "To Florida, 1528", sea_chain(LEG_HAV, LEG_GULF), route_kind="voyage"),
        march("route-march", "Narváez's march to Apalachee, 1528", chain(LEG_MARCH), route_kind="campaign"),
        march("route-rafts", "The five boats, 1528", sea_chain(LEG_RAFTS), route_kind="voyage"),
        march("route-walk", "Walk to Mexico, c. 1532-1536", chain(LEG_TEXAS, LEG_COAHUILA, LEG_WEST, LEG_MEX), route_kind="pilgrimage"),
        region("area-coast", "extent", "Coast of captivity", hull(GALVESTON, (-96.5, 28.3), (-95.0, 28.8), km=60), side="s"),
    ]
    return st.doc(
        schema=3, slug="alvar-nunez-cabeza-de-vaca", kind="exploration",
        entity={"name": "Álvar Núñez Cabeza de Vaca", "wikidata": "Q250763"},
        title="Cabeza de Vaca: from Florida to Mexico, 1527-1536", date_label="1527-1536", year=1527,
        period={"start": {"year": 1527, "month": 6}, "end": {"year": 1536}},
        camera={"center": [-85.0, 26.0], "zoom": 3.2},
        intro="In 1527 about 600 men sailed from Spain under Pánfilo de Narváez to conquer La Florida. Hurricanes, desertions, a failed march to a gold-rich Apalachee that did not exist, and homemade boats wrecked on the Texas coast reduced them to a handful. Four survivors, among them the royal treasurer Álvar Núñez Cabeza de Vaca and the enslaved African Estevanico, lived for years among the peoples of the Gulf coast, then walked across Texas and northern Mexico until they met Spaniards near Culiacán in 1536. This story replays the voyage, the march, the rafts and the long walk, marking every reconstructed leg.",
        outcome="Four of some 600 men reached New Spain in 1536; Cabeza de Vaca's later account became a key early record of the peoples of the Gulf and the Southwest.",
        uncertainty="The Atlantic and Caribbean tracks, the Tampa Bay landing, the march to Apalachee, the coastal raft route and the entire walk from Galveston to Culiacán are reconstructions: Cabeza de Vaca wrote from memory, without instruments, and scholars disagree on the landing place and the inland route, some placing parts of it in New Mexico and Arizona. Dates between 1528 and 1536 are spread from the sources' 'four years' of captivity and 'roughly eight years' in all. The Aute point and the captivity area are approximate. His return to Spain in 1537 is not drawn.",
        legend=[{"swatch": "#1d4ed8", "label": "Sea route (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Overland march or walk (reconstructed)", "style": "line"},
                {"swatch": "#7c3aed", "label": "Area of captivity (approximate)", "style": "fill"}],
        sources=[{"title": "Álvar Núñez Cabeza de Vaca - Wikipedia", "url": "https://en.wikipedia.org/wiki/%C3%81lvar_N%C3%BA%C3%B1ez_Cabeza_de_Vaca", "kind": "web"}],
        sides=[{"id": "s", "name": "Narváez expedition", "color": "#b45309", "polity": {"name": CASTILE[0], "wikidata": CASTILE[1]}}],
        units=[{"id": "fleet", "side": "s", "kind": "fleet", "label": "Narváez's fleet"},
               {"id": "army", "side": "s", "kind": "army", "label": "Land party, about 300 men"},
               {"id": "rafts", "side": "s", "kind": "fleet", "label": "Five boats, 242 men"},
               {"id": "four", "side": "s", "kind": "expedition", "label": "The four survivors"}],
        features=features,
    )
