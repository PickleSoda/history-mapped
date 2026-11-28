"""Francisco Vázquez de Coronado's expedition to Cíbola and Quivira, 1540-1542 — map story builder (schema 3, exploration).
Sources: the Wikipedia article on Francisco Vázquez de Coronado, read through `brief` and `research`.
Anchors: Culiacán, Mexico City from the brief; Compostela, Hawikuh, Grand Canyon, Pecos, Blanco Canyon, Lyons, Dodge City from `places`.
Reconstructed: every route line, Chichilticalli, Corazones, Tusayan, Tiguex/Coofor, the Llano crossing, the Colorado mouth and the Quivira extent.
Left out: nothing crosses the 180th meridian."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

COMPOSTELA = (-104.899, 21.238)
CULIACAN = (-107.393, 24.798)
CORAZONES = (-110.6, 29.9)       # valley of Corazones: conjectural
CHICHIL = (-109.4, 32.0)         # Sulphur Springs Valley: conjectural
HAWIKUH = (-108.984, 34.932)
TUSAYAN = (-110.6, 35.8)         # Hopi mesas: conjectural
CANYON = (-112.096, 36.098)
TIGUEX = (-106.55, 35.3)         # Coofor area: conjectural
PECOS = (-105.69, 35.551)
LLANO = (-102.6, 34.8)
BLANCO = (-101.242, 33.802)
ARKANSAS = (-100.017, 37.753)
QUIVIRA = (-98.202, 38.345)
YUMA = (-114.6, 32.73)           # Colorado-Gila junction: conjectural
COLMOUTH = (-114.8, 31.8)
GULF1 = (-106.0, 22.0)
MEXICO = (-99.133, 19.433)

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
SEA = [(-105.3, 20.8), GULF1, (-109.0, 24.5), (-112.4, 28.6), (-114.0, 31.0), COLMOUTH, YUMA]
DIAZ = [CORAZONES, (-112.0, 31.0), (-113.3, 32.0), YUMA]

SPAIN = ("New Spain", "Q170603")
GAL = ("Nueva Galicia", "Q2437292")


def build() -> dict:
    st = Story()
    st.step("depart", "Setting out from Compostela", "February 1540",
            """Francisco Vázquez de Coronado, governor of Nueva Galicia, left Compostela on 23 February 1540 at the head of about 400 Europeans, between 1,300 and 2,000 Mexican Indian allies, four Franciscans and a crowd of slaves, relatives and servants. Viceroy Mendoza and the governor had sunk large sums into the venture, and he had borrowed 70,000 pesos against his wife's estates. The goal was Cíbola, the golden city that Friar Marcos de Niza claimed to have glimpsed. A second party, under Hernando de Alarcón, was to carry the bulk of the supplies by sea up the Gulf of California.""",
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
            """Coronado followed the Sinaloa coast north and reached San Miguel de Culiacán about 28 March, the northernmost Spanish settlement. Melchior Díaz, who had ridden toward Cíbola the previous autumn, warned that the country ahead could not feed a large body of men and animals. Coronado therefore split the force into small groups and timed their departures so that pasture and water could recover between them. He left Culiacán on 22 April with the quick horsemen and foot soldiers, the heavy baggage following later.""",
            date=when(1540, 3, end=(1540, 4)),
            entities=[ent(*SPAIN, show=True), ent("Melchor Díaz", "Q1376778", role="scouted the trail")])
    st.state("culiacan", active=True)
    st.state("route", line=chain(TO_CULIACAN))
    st.put("army", at=list(CULIACAN), move="march", via=TO_CULIACAN[1:-1])
    conj(st)

    st.step("trail", "North through Sonora to Chichilticalli", "Spring–summer 1540",
            """From Culiacán the vanguard worked up the river valleys, crossing from the Sinaloa to the Yaqui and then the Sonora, which it followed nearly to its head before finding a pass in the Huachuca Mountains. It then went north along a stream in what is now Arizona, probably the San Pedro, to Chichilticalli at the edge of the wilderness. In September Díaz stayed at San Jerónimo in the valley of Corazones with seventy or eighty of the weakest men. The exact line of the final stretch is debated, since recent fieldwork puts it nearer the New Mexico side.""",
            date=when(1540, 5, end=(1540, 6)), camera={"center": [-109.0, 29.0], "zoom": 5.0},
            entities=[ent(*SPAIN, show=True)])
    st.state("route", line=chain(TO_CULIACAN, TO_CORAZONES, TO_CHICHIL))
    st.state("chichil", active=True)
    st.state("corazones", active=True)
    st.put("army", at=list(CHICHIL), move="march", via=(TO_CORAZONES + TO_CHICHIL)[1:-1])
    conj(st)

    st.step("hawikuh", "Hawikuh: Cíbola is a Zuni village", "Summer 1540",
            """Near starvation, the vanguard came up the Zuni River and demanded entry to Hawikuh. The residents refused and the Spaniards attacked, Coronado being injured in a skirmish that was all the conquest of Cíbola amounted to. There was no golden city, only nondescript pueblos, and the soldiers blamed Marcos de Niza, whom Coronado sent back to New Spain in disgrace. The army stayed some weeks at Zuni while scouting parties went out in several directions.""",
            date=when(1540, 7, end=(1540, 8)), camera={"center": [-109.5, 34.5], "zoom": 6.0},
            entities=[ent(*SPAIN, show=True), ent("Marcos de Niza", "Q690830", role="sent home in disgrace")])
    st.state("route", line=chain(TO_CULIACAN, TO_CORAZONES, TO_CHICHIL, TO_ZUNI))
    st.state("hawikuh", active=True, state="contested")
    st.put("army", at=list(HAWIKUH), move="march", via=TO_ZUNI[1:-1])
    conj(st)

    st.step("alarcon", "Alarcón's ships up the Gulf", "Summer 1540",
            """The sea party under Hernando de Alarcón sailed up the Gulf of California and then ascended the Colorado River in boats. It was meant to meet the main body but the distance to Cíbola was too great. Alarcón hauled some supplies upstream, then buried them with a note in a bottle and turned back, because worms were eating holes in his boats. The route and timing of the voyage are not placed in detail by the article; the line here is a generalised reconstruction.""",
            date=when(1540, 8, end=(1540, 9)), camera={"center": [-110.0, 27.0], "zoom": 4.6},
            entities=[ent("Hernando de Alarcón", "Q685297", role="commanded the supply ships")])
    st.state("seaonly", active=True, line=chain(SEA))
    st.put("fleet", start=list(SEA[0]), at=list(YUMA), move="sail", via=SEA[1:-1])
    conj(st)

    st.step("canyon", "Tusayan and the Grand Canyon", "Late summer 1540",
            """From Zuni Pedro de Tovar went northwest to the Hopi towns, called Tusayan, where force was again used to enter a village. They held no gold either, but the Spaniards heard of a great river to the west. Coronado then sent García López de Cárdenas, who returned to the Hopi for guides and supplies and reached the South Rim of the Grand Canyon, the first outsiders to see it. They failed to climb down to the Colorado, so the river could not link up with Alarcón.""",
            date=when(1540, 9, end=(1540, 10)), camera={"center": [-110.5, 35.5], "zoom": 6.2},
            entities=[ent("García López de Cárdenas", "Q961953", role="reached the Grand Canyon")])
    st.hide("fleet")
    st.state("canyon", active=True)
    st.state("route2", active=True, line=chain(TO_CANYON))
    st.put("cardenas", start=list(HAWIKUH), at=list(CANYON), move="explore", via=TO_CANYON[1:-1])
    conj(st)

    st.step("diaz", "Díaz at the Colorado and Gila", "Autumn 1540",
            """Melchior Díaz left Corazones and travelled north-west to the junction of the Colorado and Gila rivers. Local people, probably Cocomaricopa, told him that Alarcón's sailors had buried supplies and a note. Díaz recovered them and called the stream the Tizón, the Firebrand River, from the burning sticks people carried for warmth. He died on the way back to the valley of Corazones. The note ended the hope of a sea connection with the army.""",
            date=when(1540, 10, end=(1540, 12)), camera={"center": [-112.0, 31.0], "zoom": 5.4},
            entities=[ent("Melchor Díaz", "Q1376778", role="reached the Colorado overland")])
    st.hide("cardenas")
    st.state("route3", active=True, line=chain(DIAZ))
    st.put("diaz", start=list(CORAZONES), at=list(YUMA), move="explore", via=DIAZ[1:-1])
    conj(st)

    st.step("tiguex", "Winter on the Rio Grande: the Tiguex War", "Winter 1540–41",
            """Hernando de Alvarado found villages along the Rio Grande, and Coronado took one, Coofor near present Bernalillo, as winter quarters. Over the winter the army came into conflict with the river pueblos. The brutal Tiguex War destroyed the Tiguex pueblos and killed hundreds of Native Americans. The Spaniards also captured a Wichita woman called Big Eyes, once enslaved by the Tiguex, who became a guide. The Rio Grande camp was to be the expedition's base for the rest of its stay.""",
            date=when(1540, 11, end=(1541, 3)), camera={"center": [-107.0, 35.4], "zoom": 6.6},
            entities=[ent(*SPAIN, show=True)])
    st.hide("diaz")
    st.state("route", line=chain(TO_CULIACAN, TO_CORAZONES, TO_CHICHIL, TO_ZUNI, [HAWIKUH, (-107.8, 35.1), TIGUEX]))
    st.state("tiguex", active=True, state="destroyed")
    st.put("army", at=list(TIGUEX), move="march", via=[(-107.8, 35.1)])
    conj(st)

    st.step("llano", "The Turk and the Llano Estacado", "Spring 1541",
            """An informant the Spanish called the Turk described a rich land named Quivira far to the east, and in spring 1541 Coronado led his army, friars and allies onto the Great Plains. He probably crossed the Llano Estacado in the Texas Panhandle, a flat, featureless country where men and horses were lost, and he felt swallowed by the sea. He saw bison herds beyond counting, and met nomadic Querechos, thought to be Apache, who showed no awe of the Spanish or their horses. The Turk may have been trying to lose the army on the plains.""",
            date=when(1541, 4, end=(1541, 5)), camera={"center": [-103.0, 35.0], "zoom": 6.0},
            entities=[ent(*SPAIN, show=True)])
    st.state("route4", active=True, line=chain([TIGUEX, PECOS, (-104.0, 35.0), LLANO]))
    st.state("pecos", active=True)
    st.put("army", at=list(LLANO), move="explore", via=[PECOS, (-104.0, 35.0)])
    conj(st)

    st.step("teyas", "The Teyas of the canyon country", "Summer 1541",
            """Descending from the Llano into canyon country, the army met the Teyas, enemies of the Querechos and also bison hunters, who lived among streams, plums and walnuts. An old blind man said he had met four others like the Spaniards, probably Cabeza de Vaca and his companions. A hailstorm shredded tents and smashed pottery. Crossbow points and horseshoe nails found in Blanco Canyon in Texas suggest a campsite there, though others place the Teyas elsewhere. A guide named Ysopete then said Quivira lay to the north.""",
            date=when(1541, 6, end=(1541, 7)), camera={"center": [-101.5, 34.5], "zoom": 6.4},
            entities=[ent(*SPAIN, show=True)])
    st.state("route4", line=chain([TIGUEX, PECOS, (-104.0, 35.0), LLANO, BLANCO]))
    st.state("blanco", active=True)
    st.put("army", at=list(BLANCO), move="explore")
    conj(st)

    st.step("quivira", "Quivira in Kansas", "29 July 1541",
            """Doubting that fortune lay ahead, Coronado sent most of the force back to New Mexico and went on with about forty Spanish soldiers and priests plus an unknown number of Indian allies. After more than thirty days he reached a river larger than any he had seen, the Arkansas, probably near Dodge City. Following it northeast, he reached Quivira itself on 29 July 1541. Archaeology places it in central Kansas, around Lyons, Cow Creek and the Little Arkansas. Its people, likely ancestors of the Wichita, lived in straw-thatched villages and grew corn, beans and squash.""",
            date=when(1541, 7, end=(1541, 8)), camera={"center": [-100.0, 37.0], "zoom": 5.8},
            entities=[ent(*SPAIN, show=True)])
    st.state("route4", line=chain([TIGUEX, PECOS, (-104.0, 35.0), LLANO, BLANCO], TO_KANSAS[1:]))
    st.state("quiviraxt", active=True, state="contested")
    st.state("quivira", active=True)
    st.put("army", at=list(QUIVIRA), move="explore", via=TO_KANSAS[1:-1])
    conj(st)

    st.step("harahey", "No gold in Quivira or Harahey", "August 1541",
            """Coronado stayed twenty-five days among the Quivirans, finding only a copper pendant as proof of wealth. He was guided to the far edge, Tabas, probably on the Smoky Hill River, where the lord of Harahey, a Caddoan people probably related to the Pawnee, came with two hundred followers. They were not rich either. Before turning back Coronado had the Turk garroted. In later memory the Turk's false tale, which led the army away from the pueblos, is treated as a hero's deceit.""",
            date=when(1541, 8, end=(1541, 9)), camera={"center": [-98.5, 38.4], "zoom": 7.2},
            entities=[ent(*SPAIN, show=True)])
    st.state("tabas", active=True)
    st.put("army", at=[-97.6, 38.55], move="explore")
    conj(st)

    st.step("return", "Back to the Rio Grande", "Autumn 1541 – March 1542",
            """The party returned to Tiguex and wintered. After the winter, probably in March 1542, Coronado was badly hurt in a fall from his horse, a fall that the chronicler Castañeda recorded. During a long convalescence he and the men decided to go home. Two friars, Juan de Padilla among them, stayed behind in New Mexico when the soldiers left. The hope of finding a richer kingdom beyond Quivira had been given up, and the injured commander no longer had the will to press on.""",
            date=when(1541, 10, end=(1542, 3)), camera={"center": [-102.0, 36.5], "zoom": 5.4},
            entities=[ent("Juan de Padilla", "Q6301304", role="friar who stayed behind")])
    st.state("route5", active=True, line=chain(BACK))
    st.put("army", at=list(TIGUEX), move="march", via=BACK[1:-1])
    conj(st)

    st.step("home", "The long road to Mexico", "April 1542",
            """The expedition left New Mexico in early April 1542, retracing the trail south and west to New Spain. By any measure it was a failure: no cities of gold, deaths among native peoples, and bankruptcy for its leader. Coronado stayed governor of Nueva Galicia until 1544 and faced war-crimes charges with his field master Cárdenas. Friends on the Audiencia cleared him, though Cárdenas was convicted in Spain. He died in Mexico City on 22 September 1554.""",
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
        city("pecos", PECOS, "Cicuye (Pecos)", name="Pecos Pueblo", kind="town"),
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
        region("quiviraxt", "extent", "Quivira (central Kansas)", hull((-98.9, 38.35), (-97.9, 38.35), (-97.9, 38.7), (-98.9, 38.7), km=15), side="s"),
    ]
    return st.doc(
        schema=3, slug="francisco-vazquez-de-coronado", kind="exploration",
        entity={"name": "Francisco Vázquez de Coronado", "wikidata": "Q271974"},
        title="Coronado's expedition to Cíbola and Quivira, 1540–1542", date_label="1540–1542", year=1540,
        period={"start": {"year": 1540, "month": 2}, "end": {"year": 1542, "month": 4}},
        camera={"center": [-105.0, 31.0], "zoom": 4.0},
        intro="""In February 1540 Francisco Vázquez de Coronado, governor of Nueva Galicia, led a large expedition north from Compostela to find the Seven Cities of Cíbola, reported by Friar Marcos de Niza. It marched through Sonora and southern Arizona to the Zuni pueblo of Hawikuh and found only a village. Detachments reached the Grand Canyon and the Colorado River, the army wintered on the Rio Grande, and a Native guide called the Turk led it across the Llano Estacado to Quivira in central Kansas. There too he found no gold. Coronado returned to Mexico in 1542, ruined, and he was later charged over the treatment of the Tiguex pueblos. The story follows the army and its detachments.""",
        outcome="The expedition found no wealthy cities, ruined Coronado financially, and produced the first European accounts of the Grand Canyon, the Pueblos and the southern Plains.",
        uncertainty="Every route line is reconstructed, as are Chichilticalli, the valley of Corazones, Tusayan, the Tiguex/Coofor site and the Colorado mouth; the dates of the scouting parties are loose. Historians disagree on the final leg to Zuni (Arizona or New Mexico side) and on where the Teyas camp was; this map uses Blanco Canyon, Texas. Quivira is placed around Lyons, Kansas, from archaeology. The Quivira region and Alarcón's sea track are generalised. The Wikipedia article does not date Hawikuh, so the step is given as a summer span.",
        legend=[{"swatch": "#b45309", "label": "Expedition route (reconstructed)", "style": "line"},
                {"swatch": "#2563eb", "label": "Alarcón's sea voyage", "style": "line"},
                {"swatch": "#16a34a", "label": "Quivira (approximate)", "style": "fill"}],
        sources=[{"title": "Francisco Vázquez de Coronado — Wikipedia", "url": "https://en.wikipedia.org/wiki/Francisco_V%C3%A1zquez_de_Coronado", "kind": "web"}],
        sides=[{"id": "s", "name": "Spanish expedition", "color": "#b45309", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}}],
        units=[{"id": "army", "side": "s", "kind": "army", "label": "Coronado's army"},
               {"id": "fleet", "side": "s", "kind": "fleet", "label": "Alarcón's ships"},
               {"id": "cardenas", "side": "s", "kind": "expedition", "label": "Cárdenas's party"},
               {"id": "diaz", "side": "s", "kind": "expedition", "label": "Díaz's party"}],
        features=features,
    )
