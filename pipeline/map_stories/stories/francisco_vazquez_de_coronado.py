"""Francisco Vázquez de Coronado's expedition to Cíbola and Quivira, 1540-1542 — map story builder (schema 3, exploration).
Sources: the Wikipedia article on Francisco Vázquez de Coronado, read through `brief` and `research`.
Anchors: Culiacán, Mexico City from the brief; Compostela, Hawikuh, Blanco Canyon, Lyons, Dodge City, Ures, Acapulco, Desert View, Lindsborg from `places`.
Reconstructed: every route line (the Pecos waypoint is unlabelled: no source names it), Chichilticalli, Tusayan, Tiguex/Coofor, the Llano crossing, the Colorado mouth and the Quivira extent.
Left out: nothing crosses the 180th meridian."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

COMPOSTELA = (-104.899, 21.238)
CULIACAN = (-107.393, 24.798)
CORAZONES = (-110.388, 29.426)   # valley of Corazones, now Ures (Díaz article)
CHICHIL = (-109.55, 32.05)       # Sulphur Springs Valley, in the Dos Cabezas–Chiricahua bend: conjectural
HAWIKUH = (-108.984, 34.932)
TUSAYAN = (-110.6, 35.8)         # Hopi mesas: conjectural
CANYON = (-111.9, 36.02)         # South Rim between Desert View and Grandview Point (Cárdenas article)
TIGUEX = (-106.58, 35.31)        # Coofor, across the river from Bernalillo: conjectural
PECOS = (-105.69, 35.551)
LLANO = (-102.6, 34.8)
BLANCO = (-101.242, 33.802)
ARKANSAS = (-100.017, 37.753)
QUIVIRA = (-98.202, 38.345)
YUMA = (-114.6, 32.73)           # Colorado-Gila junction: conjectural
COLMOUTH = (-114.8, 31.8)
GULF1 = (-106.0, 22.0)
MEXICO = (-99.133, 19.433)
ACAPULCO = (-99.9, 16.75)        # off Acapulco, Alarcón's port of departure

TO_CULIACAN = [COMPOSTELA, (-105.6, 22.6), (-106.5, 23.7), CULIACAN]
TO_CORAZONES = [CULIACAN, (-108.3, 26.6), (-109.0, 28.3), CORAZONES]
TO_CHICHIL = [CORAZONES, (-110.3, 31.0), (-110.0, 31.5), CHICHIL]
TO_ZUNI = [CHICHIL, (-109.0, 33.5), HAWIKUH]
TO_CANYON = [HAWIKUH, (-109.9, 35.2), TUSAYAN, (-111.4, 36.0), CANYON]
TO_TIGUEX = [HAWIKUH, (-107.8, 35.1), TIGUEX]
TO_LLANO = [TIGUEX, PECOS, (-104.0, 35.0), LLANO, BLANCO]
TO_KANSAS = [BLANCO, (-100.8, 35.6), (-100.4, 36.8), ARKANSAS, QUIVIRA]
BACK = [QUIVIRA, ARKANSAS, (-102.0, 36.0), PECOS, TIGUEX]
HOME = [TIGUEX, HAWIKUH, CHICHIL, CORAZONES, CULIACAN, COMPOSTELA, MEXICO]
SEA = [ACAPULCO, (-100.8, 16.85), (-101.8, 17.35), (-103.4, 18.0), (-104.45, 18.95), (-105.3, 19.3), (-105.85, 20.2), GULF1, (-109.0, 24.5), (-112.4, 28.6), (-114.0, 31.0), COLMOUTH, YUMA]
DIAZ = [CORAZONES, (-112.0, 31.0), (-113.3, 32.0), YUMA]

SPAIN = ("New Spain", "Q170603")
GAL = ("Nueva Galicia", "Q2437292")


def build() -> dict:
    st = Story()
    st.step("depart", "Setting out from Compostela", "February 1540",
            """Francisco Vázquez de Coronado, governor of Nueva Galicia, left Compostela on 23 February 1540 at the head of about 400 Europeans, between 1,300 and 2,000 Mexican Indian allies, four Franciscans and several slaves, native and African, with many family members and servants besides. Viceroy Mendoza and the governor had sunk large sums into the venture, and he had borrowed 70,000 pesos against his wife's estates. The goal was Cíbola, the golden city that Friar Marcos de Niza claimed to have glimpsed. A second party, under Hernando de Alarcón, was to carry the bulk of the supplies by sea up the Gulf of California.""",
            date=when(1540, 2), camera={"center": [-106.0, 23.0], "zoom": 5.2},
            entities=[ent(*SPAIN, role="the viceroyalty that sent the expedition", show=True),
                      ent(*GAL, role="the province Coronado governed", show=True),
                      ent("Antonio de Mendoza", "Q441300", role="viceroy and co-investor"),
                      ent("Marcos de Niza", "Q690830", role="friar whose report prompted it")])
    st.state("compostela", active=True)
    st.state("route", active=True, line=chain([COMPOSTELA, (-105.3, 21.8)]))
    st.put("army", start=list(COMPOSTELA), at=[-105.3, 21.8], move="march")
    conj(st)

    st.step("culiacan", "Culiacán, the last Spanish town", "March–April 1540",
            """Coronado followed the Sinaloa coast north and reached San Miguel de Culiacán about 28 March, the northernmost Spanish settlement. Melchior Díaz, who had ridden toward Cíbola the previous autumn, warned that the country ahead could not feed a large body of men and animals. Coronado therefore split the force into small groups and timed their departures so that pasture and water could recover between them. He left Culiacán on 22 April with the quick horsemen and foot soldiers, the main body following later.""",
            date=when(1540, 3, end=(1540, 4)),
            entities=[ent(*SPAIN, show=True), ent("Melchor Díaz", "Q1376778", role="scouted the trail")])
    st.state("culiacan", active=True)
    st.state("route", line=chain(TO_CULIACAN))
    st.put("army", at=list(CULIACAN), move="march", via=TO_CULIACAN[1:-1])
    conj(st)

    st.step("trail", "North through Sonora to Chichilticalli", "Spring–summer 1540",
            """From Culiacán the vanguard worked up the river valleys, crossing from the Sinaloa to the Yaqui and then the Sonora, which it followed nearly to its head before finding a pass, now called Montezuma Pass. On the southern side of the Huachuca Mountains it found a stream in what is now Arizona, most likely the San Pedro, and followed it to Chichilticalli at the edge of the wilderness. The line of the next leg, north from Chichilticalli to Zuni, is debated: fieldwork by Nugent Brasher from 2005 found evidence that it ran mainly on the New Mexico side of today's state line, not the Arizona side that historians had assumed since the 1940s.""",
            date=when(1540, 5, end=(1540, 6)), camera={"center": [-109.0, 29.0], "zoom": 5.0},
            entities=[ent(*SPAIN, show=True)])
    st.state("route", line=chain(TO_CULIACAN, TO_CORAZONES, TO_CHICHIL))
    st.state("chichil", active=True)
    st.state("corazones", active=True)
    st.put("army", at=list(CHICHIL), move="march", via=(TO_CORAZONES + TO_CHICHIL)[1:-1])
    conj(st)

    st.step("hawikuh", "Hawikuh: Cíbola is a Zuni village", "Summer 1540",
            """Near starvation, the vanguard came up the Zuni River and demanded entry to Hawikuh. The residents refused and the Spaniards attacked, Coronado being injured in a skirmish that was all the conquest of Cíbola amounted to. There was no golden city, only nondescript pueblos, and the soldiers blamed Marcos de Niza, whom Coronado sent back to New Spain in disgrace. During the weeks the army stayed at Zuni, Coronado sent out several scouting parties.""",
            date=when(1540, 7, end=(1540, 8)), camera={"center": [-109.5, 34.5], "zoom": 6.0},
            entities=[ent(*SPAIN, show=True), ent("Marcos de Niza", "Q690830", role="sent home in disgrace")])
    st.state("route", line=chain(TO_CULIACAN, TO_CORAZONES, TO_CHICHIL, TO_ZUNI))
    st.state("hawikuh", active=True, state="contested")
    st.put("army", at=list(HAWIKUH), move="march", via=TO_ZUNI[1:-1])
    conj(st)

    st.step("alarcon", "Alarcón's ships up the Gulf", "September 1540",
            """The sea party under Hernando de Alarcón had sailed from Acapulco on 9 May 1540 with two ships, the San Pedro and the Santa Catalina, and was joined by the San Gabriel at present-day Manzanillo. It sailed to the head of the Gulf of California, and on 26 September Alarcón entered the mouth of the Colorado, which he named the Buena Guía, and his men rowed up the river. He was meant to meet the main body but the distance to Cíbola was too great. Alarcón hauled some supplies upstream, then buried them with a note in a bottle and turned back, because worms were eating holes in his boats.""",
            date=when(1540, 9, end=(1540, 10)), camera={"center": [-107.0, 24.8], "zoom": 4.0},
            entities=[ent("Hernando de Alarcón", "Q685297", role="commanded the supply ships")])
    st.state("seaonly", active=True, line=chain(SEA))
    st.put("fleet", start=list(SEA[0]), at=list(YUMA), move="sail", via=SEA[1:-1])
    conj(st)

    st.step("canyon", "Tusayan and the Grand Canyon", "September 1540",
            """From Zuni Pedro de Tovar went northwest to the Hopi towns, called Tusayan, where force was again used to enter a village. They were as poor in precious metals as the Zuni, but the Spaniards learned of a large river to the west. In September 1540 Coronado sent García López de Cárdenas to find it. His party went back to the Hopi for guides and supplies and reached the South Rim of the Grand Canyon, the first Europeans to see it. They failed to climb down to the river, and reported that the Colorado could not be used to link up with Alarcón's fleet.""",
            date=when(1540, 9, end=(1540, 10)), camera={"center": [-110.5, 35.5], "zoom": 6.2},
            entities=[ent("García López de Cárdenas", "Q961953", role="reached the Grand Canyon")])
    st.hide("fleet")
    st.state("canyon", active=True)
    st.state("route2", active=True, line=chain(TO_CANYON))
    st.put("cardenas", start=list(HAWIKUH), at=list(CANYON), move="explore", via=TO_CANYON[1:-1])
    conj(st)

    st.step("diaz", "Díaz at the Colorado and Gila", "September 1540 – January 1541",
            """Melchior Díaz had been sent back down from Cíbola to take charge of the camp at San Jerónimo, in the valley of Corazones, and to make contact with the fleet; in September 1540 he was there with seventy or eighty of the weakest and least reliable men. Soon after, he set out overland, north and north-west, to the junction of the Colorado and Gila rivers. Local people, probably Cocomaricopa, told him that Alarcón's sailors had buried supplies and a note in a bottle. Díaz recovered them; the note said that Alarcón's men had rowed up the river as far as they could, searching in vain for the expedition, before turning back. He named the river the Tizón, the Firebrand River, because the people there used firebrands to keep warm in winter, and in December 1540 he crossed it. He died on the way back to the valley of Corazones, in January 1541.""",
            date=when(1540, 9, end=(1541, 1)), camera={"center": [-112.0, 31.0], "zoom": 5.4},
            entities=[ent("Melchor Díaz", "Q1376778", role="reached the Colorado overland")])
    st.hide("cardenas")
    st.state("route3", active=True, line=chain(DIAZ))
    st.put("diaz", start=list(CORAZONES), at=list(YUMA), move="explore", via=DIAZ[1:-1])
    conj(st)

    st.step("tiguex", "Winter on the Rio Grande: the Tiguex War", "Winter 1540–41",
            """Hernando de Alvarado found villages along the Rio Grande, and Coronado took one, Coofor near present Bernalillo, as winter quarters. Over the winter the army came into conflict with the river pueblos. The brutal Tiguex War destroyed the Tiguex pueblos and killed hundreds of Native Americans. The Spaniards also captured a Wichita woman called Big Eyes, once enslaved by the Tiguex, who became a guide.""",
            date=when(1540, 11, end=(1541, 3)), camera={"center": [-107.0, 35.4], "zoom": 6.6},
            entities=[ent(*SPAIN, show=True)])
    st.hide("diaz")
    st.state("route", line=chain(TO_CULIACAN, TO_CORAZONES, TO_CHICHIL, TO_ZUNI, [HAWIKUH, (-107.8, 35.1), TIGUEX]))
    st.state("tiguex", active=True, state="destroyed")
    st.put("army", at=list(TIGUEX), move="march", via=[(-107.8, 35.1)])
    conj(st)

    st.step("llano", "The Turk and the Llano Estacado", "Spring 1541",
            """An informant the Spanish called the Turk described a rich land named Quivira far to the east, and in spring 1541 Coronado led his army, friars and allies onto the Great Plains. With the Turk guiding, he may have crossed the Llano Estacado in the Texas Panhandle and eastern New Mexico, a flat, featureless country where men and horses became lost, and he felt swallowed up by the sea. He saw bison herds beyond counting, and met nomadic Querechos, thought to be Apache, who showed no awe of the Spanish or their horses. The Turk seems to have meant to lead the army astray and lose it on the plains, though he may instead have been leading it toward the mound-building kingdoms of the southeast.""",
            date=when(1541, 4, end=(1541, 5)), camera={"center": [-103.0, 35.0], "zoom": 6.0},
            entities=[ent(*SPAIN, show=True)])
    st.state("route4", active=True, line=chain([TIGUEX, PECOS, (-104.0, 35.0), LLANO]))
    st.put("army", at=list(LLANO), move="explore", via=[PECOS, (-104.0, 35.0)])
    conj(st)

    st.step("teyas", "The Teyas of the canyon country", "Summer 1541",
            """Descending from the Llano into canyon country, the army met the Teyas, enemies of the Querechos and also bison hunters, who lived among streams, plums and walnuts. An old blind man said he had met four others like the Spaniards, probably Cabeza de Vaca and his companions. A hailstorm shredded tents and smashed pottery. Where the army met the Teyas has been debated; crossbow points and horseshoe nails found in Blanco Canyon in Texas point to a likely campsite there. A guide named Ysopete then said Quivira lay to the north.""",
            date=when(1541, 6, end=(1541, 7)), camera={"center": [-101.5, 34.5], "zoom": 6.4},
            entities=[ent(*SPAIN, show=True)])
    st.state("route4", line=chain([TIGUEX, PECOS, (-104.0, 35.0), LLANO, BLANCO]))
    st.state("blanco", active=True)
    st.put("army", at=list(BLANCO), move="explore")
    conj(st)

    st.step("quivira", "Quivira in Kansas", "29 July 1541",
            """Doubting that fortune lay ahead, Coronado sent most of the force back to New Mexico and went on with only forty Spanish soldiers and priests plus an unknown number of Indian allies. After more than thirty days he reached a river larger than any he had seen, the Arkansas, probably near Dodge City. Following it northeast, he reached Quivira itself on 29 July 1541. Archaeology places it in central Kansas, around Lyons, Cow Creek and the Little Arkansas. Its people, likely ancestors of the Wichita, lived in straw-thatched villages and grew corn, beans and squash.""",
            date=when(1541, 7, end=(1541, 8)), camera={"center": [-100.0, 37.0], "zoom": 5.8},
            entities=[ent(*SPAIN, show=True)])
    st.state("route4", line=chain([TIGUEX, PECOS, (-104.0, 35.0), LLANO, BLANCO], TO_KANSAS[1:]))
    st.state("quiviraxt", active=True, state="contested")
    st.state("quivira", active=True)
    st.put("army", at=list(QUIVIRA), move="explore", via=TO_KANSAS[1:-1])
    conj(st)

    st.step("harahey", "No gold in Quivira or Harahey", "August 1541",
            """Coronado stayed twenty-five days among the Quivirans, finding only a copper pendant as proof of wealth. He was escorted to the far edge, Tabas, probably on the Smoky Hill River, where the land of Harahey began, and summoned its lord, who came with two hundred followers. The Harahey people seem to have been Caddoan, probably ancestors of the Pawnee, and they were not rich either. Before turning back Coronado had the Turk garroted. A display at Albuquerque's Indian Pueblo Cultural Center presents the Turk as a hero, because his false tale drew the army onto the plains and spared the pueblos Spanish depredations for at least a few months.""",
            date=when(1541, 8, end=(1541, 9)), camera={"center": [-98.5, 38.4], "zoom": 7.2},
            entities=[ent(*SPAIN, show=True)])
    st.state("tabas", active=True)
    st.put("army", at=[-97.6, 38.55], move="explore")
    conj(st)

    st.step("return", "Back to the Rio Grande", "Autumn 1541 – March 1542",
            """The party returned to Tiguex and wintered. After the winter, probably in March 1542, Coronado was badly hurt in a fall from his horse, a fall that the chronicler Castañeda recorded. During a long convalescence he and the men decided to go home. When the soldiers left, two friars stayed behind. Juan de Padilla, one of the expedition's Franciscans, went back to Kansas to preach to the Wichita and was killed there, near present-day Herington, in 1542.""",
            date=when(1541, 10, end=(1542, 3)), camera={"center": [-102.0, 36.5], "zoom": 5.4},
            entities=[ent("Juan de Padilla", "Q6301304", role="friar who went back to Kansas")])
    st.state("route5", active=True, line=chain(BACK))
    st.put("army", at=list(TIGUEX), move="march", via=BACK[1:-1])
    conj(st)

    st.step("home", "The long road to Mexico", "April 1542",
            """The expedition left New Mexico in early April 1542 to return to New Spain. It had been a failure: no cities of gold, deaths among native peoples, and bankruptcy for its leader. Coronado stayed governor of Nueva Galicia until 1544 and faced war-crimes charges with his field master Cárdenas. Friends on the Audiencia cleared him, but the Council of the Indies convicted Cárdenas in Spain of basically the same charges. He died in Mexico City on 22 September 1554.""",
            date=when(1542, 4), camera={"center": [-105.0, 28.0], "zoom": 4.4},
            entities=[ent(*SPAIN, show=True), ent(*GAL, show=True)])
    st.state("route6", active=True, line=chain(HOME))
    st.state("mexico", active=True)
    st.put("army", at=list(MEXICO), move="march", via=HOME[1:-1])
    conj(st)

    features = [
        city("compostela", COMPOSTELA, "Compostela", name="Compostela", kind="town"),
        city("culiacan", CULIACAN, "San Miguel de Culiacán", name="Culiacán", qid="Q211760", kind="town"),
        city("mexico", MEXICO, "Mexico City", name="Mexico City", qid="Q1489", kind="city"),
        city("hawikuh", HAWIKUH, "Hawikuh (Cíbola)", name="Hawikuh", kind="town"),
        city("tiguex", TIGUEX, "Tiguex pueblos (Coofor)", name="Tiguex", kind="town"),
        city("quivira", QUIVIRA, "Quivira", name="Quivira", kind="town"),
        city("tabas", (-97.6, 38.55), "Tabas / Harahey", name="Tabas", kind="town"),
        city("chichil", CHICHIL, "Chichilticalli", name="Chichilticalli", kind="site"),
        city("corazones", CORAZONES, "Valley of Corazones", name="Corazones", kind="site"),
        city("canyon", CANYON, "South Rim of the Grand Canyon", name="Grand Canyon", kind="site"),
        city("blanco", BLANCO, "Teyas camp (Blanco Canyon?)", name="Blanco Canyon", kind="site"),
        march("route", "Coronado's march to Cíbola and the Rio Grande", chain(TO_CULIACAN, TO_CORAZONES, TO_CHICHIL, TO_ZUNI, [HAWIKUH, (-107.8, 35.1), TIGUEX]), route_kind="campaign"),
        march("route2", "Cárdenas to the Grand Canyon", chain(TO_CANYON), route_kind="campaign"),
        march("route3", "Díaz to the Colorado", chain(DIAZ), route_kind="campaign"),
        march("route4", "To Quivira", chain([TIGUEX, PECOS, (-104.0, 35.0), LLANO, BLANCO], TO_KANSAS[1:]), route_kind="campaign"),
        march("route5", "Return to Tiguex", chain(BACK), route_kind="campaign"),
        march("route6", "Home to Mexico", chain(HOME), route_kind="campaign"),
        march("seaonly", "Alarcón's voyage", chain(SEA), route_kind="voyage"),
        region("quiviraxt", "extent", "Quivira (central Kansas)", hull((-98.22, 38.32), (-97.82, 38.32), (-97.66, 38.6), (-98.1, 38.56), km=8), side="s"),
    ]
    return st.doc(
        schema=3, slug="francisco-vazquez-de-coronado", kind="exploration",
        entity={"name": "Francisco Vázquez de Coronado", "wikidata": "Q271974"},
        title="Coronado's expedition to Cíbola and Quivira, 1540–1542", date_label="1540–1542", year=1540,
        period={"start": {"year": 1540, "month": 2}, "end": {"year": 1542, "month": 4}},
        camera={"center": [-105.0, 31.0], "zoom": 4.0},
        intro="""In February 1540 Francisco Vázquez de Coronado, governor of Nueva Galicia, led a large expedition north from Compostela to find the Seven Cities of Cíbola, reported by Friar Marcos de Niza. It marched through Sonora and southern Arizona to the Zuni pueblo of Hawikuh and found only a village. Detachments reached the Grand Canyon and the Colorado River, and the army wintered on the Rio Grande. In spring 1541, on the word of an informant called the Turk, Coronado led it onto the Great Plains in search of Quivira; another guide, Ysopete, turned him north, and he reached Quivira in central Kansas. There too he found no gold. The expedition left New Mexico in April 1542; it bankrupted Coronado and brought war-crimes charges against him and his field master. The story follows the army and its detachments.""",
        outcome="The expedition found no wealthy cities, bankrupted Coronado, and marked the first European sightings of the Grand Canyon and the Colorado River.",
        uncertainty="Every route line is reconstructed, as are Chichilticalli, Tusayan, the Tiguex/Coofor site and the Colorado mouth; the valley of Corazones is placed at Ures, Sonora. The European contingent is given as about 400 men-at-arms in one account and as 350 soldiers and clerics in another. Hawikuh is not precisely dated, but Díaz was sent to take Marcos de Niza back to Mexico in July 1540. The dates of the scouting parties are loose. One account lists the leaders who reached the Colorado as Alarcón first, then Díaz, then Cárdenas; Cárdenas is said to have been sent from Cíbola in September 1540, and Díaz to have crossed the Colorado in December 1540. The Tiguex War is said in one account to have destroyed the Tiguex pueblos; another says it damaged all of them, and that the Tiwa, who had abandoned them, reoccupied them once the expedition left for Kansas. Reports vary on whether Díaz's fatal accident ended his exploration or happened on the way back. Fieldwork by Nugent Brasher from 2005 puts the leg from Chichilticalli to Zuni mainly on the New Mexico side of today's state line, against the Arizona side historians had assumed since the 1940s. Where the army met the Teyas is debated; the crossbow points and horseshoe nails found in Blanco Canyon, Texas, convince some that the camp was there. Quivira's extent follows archaeology, from Lyons on Cow Creek east to the Little Arkansas and north to Lindsborg; Alarcón's sea track is generalised.",
        legend=[{"swatch": "#b45309", "label": "Expedition route (reconstructed)", "style": "line"},
                {"swatch": "#2563eb", "label": "Alarcón's sea voyage", "style": "line"},
                {"swatch": "#16a34a", "label": "Quivira (approximate)", "style": "fill"}],
        sources=[{"title": "Francisco Vázquez de Coronado — Wikipedia", "url": "https://en.wikipedia.org/wiki/Francisco_V%C3%A1zquez_de_Coronado", "kind": "web"},
                 {"title": "Hernando de Alarcón — Wikipedia", "url": "https://en.wikipedia.org/wiki/Hernando_de_Alarc%C3%B3n", "kind": "web"},
                 {"title": "Melchor Díaz — Wikipedia", "url": "https://en.wikipedia.org/wiki/Melchor_D%C3%ADaz", "kind": "web"},
                 {"title": "García López de Cárdenas — Wikipedia", "url": "https://en.wikipedia.org/wiki/Garc%C3%ADa_L%C3%B3pez_de_C%C3%A1rdenas", "kind": "web"},
                 {"title": "Juan de Padilla — Wikipedia", "url": "https://en.wikipedia.org/wiki/Juan_de_Padilla", "kind": "web"},
                 {"title": "Tiguex War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Tiguex_War", "kind": "web"}],
        sides=[{"id": "s", "name": "Spanish expedition", "color": "#b45309", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}}],
        units=[{"id": "army", "side": "s", "kind": "army", "label": "Coronado's army"},
               {"id": "fleet", "side": "s", "kind": "fleet", "label": "Alarcón's ships"},
               {"id": "cardenas", "side": "s", "kind": "expedition", "label": "Cárdenas's party"},
               {"id": "diaz", "side": "s", "kind": "expedition", "label": "Díaz's party"}],
        features=features,
    )
