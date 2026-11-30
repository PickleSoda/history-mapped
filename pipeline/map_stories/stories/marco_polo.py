"""Marco Polo's journey to the court of Kublai Khan and home again, 1271-1295 — map story builder (schema 3, exploration).
Sources: Wikipedia, Marco Polo (Early life and Asian travel; Narrative; Genoese captivity), read through `brief` and `research`.
Anchors: Venice, Acre, Hormuz, Shangdu, Khanbaliq, Constantinople, Sumatra from their P625; other towns from OSM via `places`.
Reconstructed: every route (the sources name only a few stops), the timing of each leg, the sea lane through the Strait of Malacca.
Left out: the 1296 Genoese capture and captivity (after the span)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain

VENICE = (12.332, 45.440)
ACRE = (35.084, 32.926)
AYAS = (35.792, 36.768)
SIVAS = (37.040, 39.747)
TABRIZ = (46.298, 38.074)
KERMAN = (57.065, 30.285)
HORMUZ = (56.453, 27.095)
BALKH = (66.898, 36.758)
KASHGAR = (75.990, 39.467)
KHOTAN = (79.921, 37.111)
DUNHUANG = (94.664, 40.141)
ZHANGYE = (100.456, 38.937)
XANADU = (116.185, 42.358)
KHANBALIQ = (116.400, 39.933)
YANGZHOU = (119.436, 32.391)
QUANZHOU = (118.672, 24.876)
SUMATRA = (97.6, 5.3)
CEYLON = (80.5, 5.75)
TRABZON = (39.730, 41.005)
CONSTANTINOPLE = (28.976, 41.012)

ADRIATIC = [VENICE, (13.6, 44.0), (16.3, 42.3), (17.6, 41.3), (18.9, 40.2), (19.0, 39.3)]
SEA_OUT = ADRIATIC + [(19.6, 37.4), (24.0, 35.0), (30.0, 33.5), ACRE]
LAND_A = [ACRE, (36.1, 34.6), (36.2, 36.2), AYAS, (36.5, 38.2), SIVAS, (41.3, 39.9), TABRIZ, (51.7, 32.7), (54.4, 31.9), KERMAN, HORMUZ]
LAND_B = [HORMUZ, KERMAN, (62.2, 34.4), BALKH, (70.5, 37.0), (74.2, 38.2), KASHGAR]
LAND_C = [KASHGAR, KHOTAN, (88.0, 39.3), DUNHUANG, ZHANGYE, (106.0, 40.5), (111.0, 41.8), XANADU]
SEA_EAST = [QUANZHOU, (113.0, 15.5), (108.5, 8.5), (104.5, 1.3), (103.8, 1.2), (103.0, 1.5), (102.3, 1.95),
            (101.3, 2.55), (100.3, 3.6), (98.6, 4.6), SUMATRA]
SEA_WEST = [SUMATRA, (96.0, 5.75), (95.0, 6.1), (92.0, 6.0), CEYLON, (76.0, 8.5), (70.5, 14.5), (63.0, 21.5), (58.3, 25.2),
            (57.2, 25.6), (56.75, 26.3), (56.6, 26.85), HORMUZ]
SEA_BACK = SEA_EAST + SEA_WEST[1:]
LAND_BACK = [HORMUZ, KERMAN, (51.7, 32.7), TABRIZ, (41.3, 39.9), TRABZON]
SEA_HOME = [TRABZON, (37.5, 41.6), (35.2, 42.25), (33.5, 42.25), (31.5, 41.6), (29.4, 41.35), (29.15, 41.25), CONSTANTINOPLE,
            (28.2, 40.85), (27.8, 40.8), (27.3, 40.66), (26.68, 40.38), (26.39, 40.15), (26.2, 40.03), (25.85, 39.97),
            (25.5, 39.4), (24.65, 38.4), (24.62, 38.07), (24.21, 37.6), (23.9, 37.0), (23.2, 36.0), (22.3, 36.2),
            (21.5, 36.6), (20.6, 37.4), (19.6, 37.8)] + ADRIATIC[::-1]

YUAN = ("Yuan dynasty", "Q7313")
VEN = ("Republic of Venice", "Q4948")


def build() -> dict:
    st = Story()
    kublai = ent("Kublai Khan", "Q7523", role="the Great Khan")

    st.step("venice", "Leaving Venice", "1271", """In 1271 Marco Polo, seventeen and a merchant's son, set out from Venice with his father Niccolo and his uncle Maffeo. The two brothers had already been to the court of Kublai Khan and come back in 1269, when Marco met his father for the first time. Now they went east again to fulfil the Great Khan's requests and, as it turned out, to bring him papal letters. The Venetian republic was a sea power with trading posts along the Levant, and its ships were the family's way out of Europe.""",
            date=when(1271), camera={"center": [22.0, 40.0], "zoom": 4.2},
            entities=[ent(*VEN, role="home port", show=True), ent("Marco Polo", "Q6101", role="traveller"), kublai])
    st.state("venice", active=True)
    st.state("sea-out", active=True, line=chain(SEA_OUT[:1] + [SEA_OUT[1]]))
    st.put("polos", start=list(VENICE), at=list(VENICE), move="sail")

    st.step("acre", "By sea to Acre", "1271", """The Polos sailed to Acre, the crusader port on the Levantine coast, and stayed there a few months. There they spoke with the archdeacon Tedaldo Visconti of Piacenza and regretted that the papal throne had stood empty so long. They had set out again when news reached them that the conclave, after 33 months, had elected Visconti himself, who became Gregory X. The three hurried back to the Holy Land, where the new pope gave them letters for the Great Khan and sent two Dominican friars, Guglielmo of Tripoli and Nicola of Piacenza, with them as his legates. The friars turned back soon after the party left.""",
            date=when(1271), camera={"center": [24.0, 38.5], "zoom": 4.4},
            entities=[ent("Acre", "Q126084", role="port of arrival"), ent("Gregory X", "Q161740", role="new pope, sent letters")])
    st.state("sea-out", line=chain(SEA_OUT))
    st.state("acre", active=True)
    st.put("polos", at=list(ACRE), move="sail", via=SEA_OUT[1:-1])
    conj(st)

    st.step("hormuz", "By camel to Hormuz", "1271-1272", """From Acre the party rode on camels to the Persian port of Hormuz. Marco visited Kerman in 1271, when it was a major trade emporium linking the Persian Gulf with Khorasan and Central Asia. At Hormuz they hoped to take ship for China but found the vessels not seaworthy, and went on overland instead. Which way they went between Acre and Kerman, and how long each stretch took, is a reconstruction.""",
            date=when(1271, end=(1272, 12)), camera={"center": [44.0, 34.5], "zoom": 4.6},
            entities=[ent("Kingdom of Hormuz", "Q2478280", role="its port, the planned sea departure")])
    st.state("land-out", active=True, line=chain(LAND_A))
    st.state("hormuz", active=True)
    st.put("polos", at=list(HORMUZ), move="march", via=LAND_A[1:-1])
    conj(st)

    st.step("pamir", "North-east to Balkh and Kashgar", "1272-1273", """Turning back from the coast, the Polos went north-east towards Central Asia. Marco described Balkh as "a noble city and a great seat of learning", and around 1273 or 1274 he reached Kashgar, where he recorded many Nestorian Christians with their own churches. Somewhere on the overland road the book tells of a merchant caravan the Polos had joined being ambushed by bandits under cover of a sandstorm; the Polos fought their way out and escaped through a nearby town, but many in the caravan were killed or enslaved.""",
            date=when(1272, end=(1273, 12)), camera={"center": [68.0, 37.0], "zoom": 4.6},
            entities=[ent("Silk Road", "Q36288", role="the route they used", show=False)])
    st.state("land-out", line=chain(LAND_A, LAND_B))
    st.state("kashgar", active=True)
    st.put("polos", at=list(KASHGAR), move="march", via=LAND_B[1:-1])
    conj(st)

    st.step("gansu", "Along the southern desert road to Gansu", "1273-1274", """From Kashgar the road ran east along the southern edge of the Taklamakan desert through oasis towns such as Khotan, whose people, Marco reported, "all worship Mohamet". It led on into the Hexi Corridor at Ganzhou, today's Zhangye, which appears in the book as Campichu; by Marco's own account he spent a year there. Many have questioned how much of what he described he saw himself, and how much he took from his father and uncle or other travellers.""",
            date=when(1273, end=(1274, 12)), camera={"center": [103.0, 39.5], "zoom": 3.7},
            entities=[ent(*YUAN, role="the empire they entered", show=True)])
    st.state("land-out", line=chain(LAND_A, LAND_B, LAND_C[:5]))
    st.state("zhangye", active=True)
    st.put("polos", at=list(ZHANGYE), move="march", via=LAND_C[1:4])
    conj(st)

    st.step("shangdu", "Kublai Khan's summer palace", "about 1275", """Three and a half years after leaving Venice, when Marco was about 21, the Polos were received at Kublai's summer palace at Shangdu, in the grasslands north of the Great Wall. They gave him the sacred oil from Jerusalem and the papal letters. The exact date of arrival is unknown; scholars estimate it to be between 1271 and 1275. Impressed by the young Marco's intelligence and humility, Kublai took him into his service; Marco knew four languages.""",
            date=when(1275), camera={"center": [112.0, 40.0], "zoom": 5.2},
            entities=[kublai, ent(*YUAN, role="ruling China", show=True), ent("Xanadu", "Q471765", role="summer capital")])
    st.state("land-out", line=chain(LAND_A, LAND_B, LAND_C))
    st.state("xanadu", active=True)
    st.state("khanbaliq", active=True)
    st.put("polos", at=list(XANADU), move="march", via=LAND_C[5:-1])
    conj(st)

    st.step("service", "Seventeen years in the Great Khan's service", "1275-1291", """Marco lived in the Khan's lands for seventeen years. Kublai made him an emissary and sent him on missions across the empire and to Myanmar and India, and he wrote of the southern and eastern provinces of China; the book has him rule Yangzhou for three years, a claim that has been disputed. Kublai refused several times to let the Polos leave, and they feared that if he died his enemies might turn on them for their closeness to him. According to the historian David Morgan no Chinese source mentions Marco at all, though the Chinese scholar Peng Hai has identified him with a courtier named Boluo in the History of Yuan.""",
            date=when(1275, end=(1291, 12)), camera={"center": [114.0, 35.0], "zoom": 4.6},
            entities=[kublai, ent(*YUAN, role="ruling China", show=True)])
    st.state("yangzhou", active=True)
    st.put("polos", start=list(XANADU), at=list(KHANBALIQ), move="march")
    st.state("land-out", active=False)

    st.step("zaitun", "A princess for Persia", "1291-1292", """About 1291 Kublai at last granted leave. The Polos were to escort the 17-year-old Mongol princess Kököchin, chosen as a bride for Arghun, Kublai's great-nephew and ruler of Persia. The wedding party, with a fleet the book numbers at fourteen junks, sailed from Zaitun, as foreign traders called Quanzhou, then China's major port for foreign trade. The Polos travelled with it.""",
            date=when(1291, end=(1292, 12)), camera={"center": [117.0, 27.0], "zoom": 5.0},
            entities=[kublai, ent("Kököchin", "Q3263550", role="the bride")])
    st.state("quanzhou", active=True)
    st.put("polos", start=list(KHANBALIQ), at=list(QUANZHOU), move="march", via=[YANGZHOU, (117.5, 30.5)])
    conj(st)

    st.step("sumatra", "Through the South China Sea to Sumatra", "1292-1293", """The fleet sailed to the port of Singapore and then north to Sumatra, where bad weather held it for five months. Marco later told Pietro d'Abano, a philosopher and physician in Padua, that on the return trip through the South China Sea he had seen a star "shaped like a sack" with a big tail, most likely a comet; a comet was recorded in China and Indonesia in 1293.""",
            date=when(1292, end=(1293, 12)), camera={"center": [106.0, 10.0], "zoom": 4.6},
            entities=[ent("Sumatra", "Q3492", role="stop on the way"), ent("Pietro d'Abano", "Q313174", role="recorded his comet sighting")])
    st.state("sea-back", active=True, line=chain(SEA_EAST))
    st.put("polos", at=list(SUMATRA), move="sail", via=SEA_EAST[1:-1])
    conj(st)

    st.step("indian-ocean", "Round Ceylon and across the Arabian Sea", "1293-1294", """From Sumatra the fleet went on by Sri Lanka and round the southern tip of India, where it was again held up and where Marco's visits included Mylapore, Madurai and Alleppey, then crossed the Arabian Sea to Hormuz. The two-year voyage was perilous: by the book's count, of the six hundred people in the convoy, not counting the crews, only eighteen survived, all three Polos among them.""",
            date=when(1293, end=(1294, 12)), camera={"center": [72.0, 18.0], "zoom": 3.4},
            entities=[ent("Kingdom of Hormuz", "Q2478280", role="its port, landfall in Persia")])
    st.state("sea-back", line=chain(SEA_BACK))
    st.put("polos", at=list(HORMUZ), move="sail", via=SEA_WEST[1:-1])
    conj(st)

    st.step("trebizond", "Overland to Trebizond", "1294", """At Hormuz the Polos learned that Arghun had died, and the princess ended up as a wife of his son Ghazan. Their errand done, they left the wedding party and went overland to the port of Trebizond, today's Trabzon, on the Black Sea. Trebizond had grown rich through its link with the Mongols' capital at Tabriz, and Western travellers used it as their starting point for journeys into Asia.""",
            date=when(1294), camera={"center": [48.0, 34.5], "zoom": 4.6},
            entities=[ent("Kököchin", "Q3263550", role="left at the Persian court")])
    st.state("land-back", active=True, line=chain(LAND_BACK))
    st.state("trebizond", active=True)
    st.put("polos", at=list(TRABZON), move="march", via=LAND_BACK[1:-1])
    conj(st)

    st.step("home", "Constantinople and Venice", "1295", """From Trebizond they went on to Constantinople, where the brothers had lived before their first journey, and then home to Venice, arriving in 1295 after twenty-four years and almost 24,000 kilometres of travel, with their fortune converted into gemstones. Venice was at war with Genoa; Marco was probably captured by the Genoese in 1296, and in prison he dictated his book. The sea road home through the Aegean and the Adriatic is assumed.""",
            date=when(1295), camera={"center": [24.0, 41.0], "zoom": 4.4},
            entities=[ent(*VEN, role="home", show=True), ent("Constantinople", "Q16869", role="stop on the way home")])
    st.state("home-sea", active=True, line=chain(SEA_HOME))
    st.state("constantinople", active=True)
    st.state("venice", state="held")
    st.put("polos", at=list(VENICE), move="sail", via=SEA_HOME[1:-1])
    conj(st)

    features = [
        city("venice", VENICE, "Venice", name="Venice", qid="Q641", kind="port"),
        city("acre", ACRE, "Acre", name="Acre", qid="Q126084", kind="port"),
        city("hormuz", HORMUZ, "Hormuz", name="Hormuz", kind="port"),
        city("kashgar", KASHGAR, "Kashgar", name="Kashgar", kind="city"),
        city("dunhuang", DUNHUANG, "Dunhuang", name="Dunhuang", kind="city"),
        city("zhangye", ZHANGYE, "Zhangye", name="Zhangye", kind="city"),
        city("xanadu", XANADU, "Shangdu", name="Xanadu", qid="Q471765", kind="city"),
        city("khanbaliq", KHANBALIQ, "Khanbaliq", name="Khanbaliq", qid="Q101186473", kind="city"),
        city("yangzhou", YANGZHOU, "Yangzhou", name="Yangzhou", qid="Q57906", kind="city"),
        city("quanzhou", QUANZHOU, "Zaitun (Quanzhou)", name="Quanzhou", kind="port"),
        city("trebizond", TRABZON, "Trebizond", name="Trabzon", kind="port"),
        city("constantinople", CONSTANTINOPLE, "Constantinople", name="Constantinople", qid="Q16869", kind="port"),
        march("sea-out", "By sea to Acre, 1271", sea_chain(SEA_OUT), route_kind="voyage"),
        march("land-out", "Overland to Shangdu, 1271-1275", chain(LAND_A, LAND_B, LAND_C), route_kind="trade"),
        march("sea-back", "Zaitun to Hormuz by sea, 1292-1294", sea_chain(SEA_BACK), route_kind="voyage"),
        march("land-back", "Hormuz to Trebizond, 1294", chain(LAND_BACK), route_kind="trade"),
        march("home-sea", "Trebizond to Venice, 1294-1295", sea_chain(SEA_HOME), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="marco-polo", kind="exploration",
        entity={"name": "Marco Polo", "wikidata": "Q6101"},
        title="Marco Polo to the Great Khan and home, 1271-1295", date_label="1271-1295", year=1271,
        period={"start": {"year": 1271}, "end": {"year": 1295}},
        camera={"center": [70.0, 35.0], "zoom": 2.6},
        intro="""In 1271 a seventeen-year-old Venetian set out with his father and uncle for the court of Kublai Khan, the Mongol ruler of China. They sailed to Acre, rode on camels to the Persian port of Hormuz and then went overland along the Silk Road, by Kashgar and along the southern edge of the Taklamakan desert through Khotan, to Kublai's summer palace at Shangdu. Marco spent seventeen years in the Khan's lands, then escorted a Mongol princess by sea from southern China to Persia and made his own way home, arriving in Venice in 1295. His account, dictated soon after in a Genoese prison, was Europe's first extended picture of Asia. The book, and the long dispute over how far it can be trusted, came after the journey.""",
        outcome="The three Polos reached Venice in 1295, after twenty-four years away, with their wealth in gemstones.",
        uncertainty="""Every route is a reconstruction from the few places named: the road from Acre to Hormuz, the line through Kerman and Balkh to Kashgar and on by Khotan and Zhangye, the sea lane through the Strait of Malacca and past Sri Lanka, the road from Hormuz to Trebizond, and the sea legs from Trebizond to Constantinople and on to Venice. Only a few dates on the way out are recorded, Kerman in 1271 and Kashgar around 1273 or 1274; the others are spread between them. The journey out took three and a half years by one account and three years by another, and scholars estimate the arrival at Shangdu at between 1271 and 1275. The brothers' return from their first journey is given as 1269, and elsewhere as 1269 or 1270. The departure from China is put in late 1290 or early 1291, in the spring of 1291, and in 1292; the arrival in Persia around 1293, or two years or more after sailing. One account has the Polos travel overland from Persia to Constantinople, another overland to Trebizond on the Black Sea. Scholars dispute how much Marco saw himself and how important his place in Yuan service was. Marco's capture by the Genoese, probably in a skirmish off the Anatolian coast in 1296 rather than at the Battle of Curzola in 1298 as a 16th-century tradition recorded by Ramusio has it, and the dictation of the book lie after this story.""",
        legend=[{"swatch": "#1d4ed8", "label": "Sea voyage (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Overland route (reconstructed)", "style": "line"},
                {"swatch": "#7c3aed", "label": "Marco Polo and his party", "style": "dot"}],
        sources=[{"title": "Marco Polo - Wikipedia", "url": "https://en.wikipedia.org/wiki/Marco_Polo", "kind": "web"},
                 {"title": "The Travels of Marco Polo - Wikipedia", "url": "https://en.wikipedia.org/wiki/The_Travels_of_Marco_Polo", "kind": "web"},
                 {"title": "Kököchin - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kököchin", "kind": "web"},
                 {"title": "Pope Gregory X - Wikipedia", "url": "https://en.wikipedia.org/wiki/Pope_Gregory_X", "kind": "web"},
                 {"title": "Kerman - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kerman", "kind": "web"},
                 {"title": "Kingdom of Hormuz - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kingdom_of_Hormuz", "kind": "web"},
                 {"title": "Balkh - Wikipedia", "url": "https://en.wikipedia.org/wiki/Balkh", "kind": "web"},
                 {"title": "Kashgar - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kashgar", "kind": "web"},
                 {"title": "Kingdom of Khotan - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kingdom_of_Khotan", "kind": "web"},
                 {"title": "Zhangye - Wikipedia", "url": "https://en.wikipedia.org/wiki/Zhangye", "kind": "web"},
                 {"title": "Shangdu - Wikipedia", "url": "https://en.wikipedia.org/wiki/Shangdu", "kind": "web"},
                 {"title": "Quanzhou - Wikipedia", "url": "https://en.wikipedia.org/wiki/Quanzhou", "kind": "web"},
                 {"title": "Empire of Trebizond - Wikipedia", "url": "https://en.wikipedia.org/wiki/Empire_of_Trebizond", "kind": "web"}],
        sides=[{"id": "p", "name": "The Polo party", "color": "#7c3aed", "polity": {"name": VEN[0], "wikidata": VEN[1]}}],
        units=[{"id": "polos", "side": "p", "kind": "expedition", "label": "Marco, Niccolo and Maffeo Polo"}],
        features=features,
    )
