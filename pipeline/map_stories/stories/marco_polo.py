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
CEYLON = (80.4, 6.0)
TRABZON = (39.730, 41.005)
CONSTANTINOPLE = (28.976, 41.012)

SEA_OUT = [VENICE, (13.6, 44.0), (16.0, 41.9), (18.8, 39.9), (19.6, 37.4), (24.0, 35.0), (30.0, 33.5), ACRE]
LAND_A = [ACRE, (36.1, 34.6), (36.2, 36.2), AYAS, (36.5, 38.2), SIVAS, (41.3, 39.9), TABRIZ, (51.7, 32.7), (54.4, 31.9), KERMAN, HORMUZ]
LAND_B = [HORMUZ, KERMAN, (62.2, 34.4), BALKH, (70.5, 37.0), (74.2, 38.2), KASHGAR]
LAND_C = [KASHGAR, KHOTAN, (88.0, 39.3), DUNHUANG, ZHANGYE, (106.0, 40.5), (111.0, 41.8), XANADU]
SEA_BACK = [QUANZHOU, (113.0, 15.5), (108.5, 8.5), (104.2, 1.4), (100.0, 3.8), SUMATRA, (92.0, 6.0), CEYLON,
            (76.0, 8.5), (70.5, 14.5), (63.0, 21.5), (58.5, 25.6), HORMUZ]
LAND_BACK = [HORMUZ, KERMAN, (51.7, 32.7), TABRIZ, (41.3, 39.9), TRABZON]
SEA_HOME = [TRABZON, (35.2, 42.2), (29.4, 41.3), CONSTANTINOPLE, (26.0, 39.8), (24.0, 36.6), (19.6, 37.8), (18.0, 39.6),
            (16.0, 41.8), (13.6, 44.0), VENICE]

YUAN = ("Yuan dynasty", "Q7313")
VEN = ("Republic of Venice", "Q4948")


def build() -> dict:
    st = Story()
    kublai = ent("Kublai Khan", "Q7523", role="the Great Khan")

    st.step("venice", "Leaving Venice", "1271", """In 1271 Marco Polo, seventeen and a merchant's son, set out from Venice with his father Niccolo and his uncle Maffeo. The two brothers had already been to the court of Kublai Khan and come back in 1269, when Marco met his father for the first time. Now they went east again to deliver a reply to the Great Khan and, as it turned out, to bring papal letters. The Venetian republic was a sea power with trading posts along the Levant, and its ships were the family's way out of Europe.""",
            date=when(1271), camera={"center": [22.0, 40.0], "zoom": 4.2},
            entities=[ent(*VEN, role="home port", show=True), ent("Marco Polo", "Q6101", role="traveller"), kublai])
    st.state("venice", active=True)
    st.state("sea-out", active=True, line=chain(SEA_OUT[:1] + [SEA_OUT[1]]))
    st.put("polos", start=list(VENICE), at=list(VENICE), move="sail")

    st.step("acre", "By sea to Acre", "1271", """The Polos sailed to Acre, the crusader port on the Syrian coast. There they spoke with Tedaldo Visconti, archdeacon of Piacenza, and learned that the papal throne, empty for years, had just been filled: he himself was elected, as Gregory X. They hurried back to the Holy Land and he gave them letters for the Great Khan, and two Dominican friars as legates. Where the friars went next is not covered here.""",
            date=when(1271), camera={"center": [24.0, 38.5], "zoom": 4.4},
            entities=[ent("Acre", "Q126084", role="port of arrival"), ent("Gregory X", "Q161740", role="new pope, sent letters")])
    st.state("sea-out", line=chain(SEA_OUT))
    st.state("acre", active=True)
    st.put("polos", at=list(ACRE), move="sail", via=SEA_OUT[1:-1])
    conj(st)

    st.step("hormuz", "Across Anatolia and Persia to Hormuz", "1271-1272", """From Acre the party went north into Cilicia and across Anatolia, then through Persia to the Gulf port of Hormuz. They hoped to take ship there for China but found the vessels not seaworthy, and chose the long road overland instead. The stops between Acre and Hormuz are the usual reconstruction from the book, not a dated itinerary, and nobody knows how many months each stretch took.""",
            date=when(1271, end=(1272, 12)), camera={"center": [44.0, 34.5], "zoom": 4.6},
            entities=[ent("Hormuz", "Q888643", role="planned sea departure")])
    st.state("land-out", active=True, line=chain(LAND_A))
    st.state("hormuz", active=True)
    st.put("polos", at=list(HORMUZ), move="march", via=LAND_A[1:-1])
    conj(st)

    st.step("pamir", "North-east through Khorasan to the Pamirs", "1272-1274", """Turning back from the coast, the Polos went north-east through Kerman and Khorasan to the high Pamir passes and down to Kashgar on the edge of the Tarim basin. In this stretch the book tells of a caravan attacked by bandits under cover of a sandstorm, with many merchants killed or enslaved; the Polos escaped through a nearby town. The path drawn is a conjecture from the places the Travels names, and dates are not given.""",
            date=when(1272, end=(1273, 12)), camera={"center": [68.0, 37.0], "zoom": 4.6},
            entities=[ent("Silk Road", "Q36288", role="the route they used", show=False)])
    st.state("land-out", line=chain(LAND_A, LAND_B))
    st.state("kashgar", active=True)
    st.put("polos", at=list(KASHGAR), move="march", via=LAND_B[1:-1])
    conj(st)

    st.step("gansu", "Along the southern desert road to Gansu", "1273-1274", """From Kashgar the road runs round the Taklamakan desert through oasis towns such as Khotan, past Dunhuang and into the Gansu corridor at Zhangye, then over the Gobi towards the Mongol heartland. This is the Silk Road proper, strung between wells and caravan towns. Marco later wrote about each, though how much he saw himself and how much he heard from other merchants is disputed by scholars.""",
            date=when(1273, end=(1274, 12)), camera={"center": [103.0, 39.5], "zoom": 3.7},
            entities=[ent(*YUAN, role="the empire they entered", show=True)])
    st.state("land-out", line=chain(LAND_A, LAND_B, LAND_C))
    st.state("dunhuang", active=True)
    st.state("zhangye", active=True)
    st.put("polos", at=list(XANADU), move="march", via=LAND_C[1:-1])
    conj(st)

    st.step("shangdu", "Kublai Khan's summer palace", "about 1275", """After about three and a half years on the road the Polos were received at Kublai's summer palace at Shangdu, north of the Great Wall. They gave him the sacred oil from Jerusalem and the papal letters. The exact date of arrival is unknown; scholars place it between 1271 and 1275, so the date here is the late end of that range. Kublai liked the young Marco, who knew four languages, and took him into service.""",
            date=when(1275), camera={"center": [112.0, 40.0], "zoom": 5.2},
            entities=[kublai, ent(*YUAN, role="ruling China", show=True), ent("Xanadu", "Q471765", role="summer capital")])
    st.state("xanadu", active=True)
    st.state("khanbaliq", active=True)

    st.step("service", "Seventeen years in the Great Khan's service", "1275-1291", """Marco stayed in the empire for seventeen years. Kublai sent him as emissary to the south and east of China and, according to the book, to Burma, and he wrote of Yangzhou and other cities of the Yuan realm. The Khan refused several times to let the Polos leave; they feared that after his death his enemies would turn on his foreigners. The missions are known only through the Travels, so no routes are drawn, just the capital and one southern city he names.""",
            date=when(1275, end=(1291, 12)), camera={"center": [114.0, 35.0], "zoom": 4.6},
            entities=[kublai, ent(*YUAN, role="ruling China", show=True)])
    st.state("yangzhou", active=True)
    st.put("polos", start=list(XANADU), at=list(KHANBALIQ), move="march")
    st.state("land-out", active=False)

    st.step("zaitun", "A princess for Persia", "1291-1292", """About 1291 Kublai at last granted leave. The Polos were to escort the young Mongol princess Kokochin, bride for Arghun, ruler of Persia. The wedding party, with a fleet the book numbers at fourteen junks, left from the great southern port of Zaitun, usually identified with Quanzhou in Fujian. The Polos travelled with it.""",
            date=when(1291, end=(1292, 12)), camera={"center": [117.0, 27.0], "zoom": 5.0},
            entities=[kublai, ent("Kököchin", "Q3263550", role="the bride")])
    st.state("quanzhou", active=True)
    st.put("polos", start=list(KHANBALIQ), at=list(QUANZHOU), move="march", via=[YANGZHOU, (117.5, 30.5)])
    conj(st)

    st.step("sumatra", "Through the South China Sea to Sumatra", "1292-1293", """The fleet sailed south by the coast of Vietnam, past the Strait of Singapore, and north along the Strait of Malacca to Sumatra. The Polos stopped there before the long crossing west. Marco told the Paduan scholar Pietro d'Abano that he saw a star with a great tail on the way home; a comet was recorded in China and Indonesia in 1293. The lane is a reconstruction, and the number of ships and months in port are not confirmed by other sources.""",
            date=when(1292, end=(1293, 12)), camera={"center": [106.0, 10.0], "zoom": 4.6},
            entities=[ent("Sumatra", "Q3492", role="stop on the way"), ent("Pietro d'Abano", "Q313174", role="recorded his comet sighting")])
    st.state("sea-back", active=True, line=chain(SEA_BACK[:6]))
    st.put("polos", at=list(SUMATRA), move="sail", via=SEA_BACK[1:5])
    conj(st)

    st.step("indian-ocean", "Round Ceylon and across the Arabian Sea", "1293-1294", """From Sumatra the fleet crossed the Bay of Bengal to Ceylon, passed the southern tip of India and followed the Malabar coast, then crossed the Arabian Sea to Hormuz. The voyage took about two years and was terrible: of some six hundred people in the convoy, not counting the crews, only eighteen are said to have lived, all three Polos among them. Ports of call along the Indian coast are not placed here because the sources used do not list them.""",
            date=when(1293, end=(1294, 12)), camera={"center": [72.0, 18.0], "zoom": 3.4},
            entities=[ent("Hormuz", "Q888643", role="landfall in Persia")])
    st.state("sea-back", line=chain(SEA_BACK))
    st.put("polos", at=list(HORMUZ), move="sail", via=SEA_BACK[6:-1])
    conj(st)

    st.step("trebizond", "Overland to Trebizond", "1294", """At Hormuz the Polos learned that Arghun had died, and the princess ended up as a wife of his son Ghazan. Their errand done, they left the party and went overland to Trebizond, today's Trabzon, on the Black Sea. The route via Kerman and Tabriz is a plausible reconstruction, as is the year; the sources say only that they travelled overland to Trebizond afterwards.""",
            date=when(1294), camera={"center": [48.0, 34.5], "zoom": 4.6},
            entities=[ent("Kököchin", "Q3263550", role="left at the Persian court")])
    st.state("land-back", active=True, line=chain(LAND_BACK))
    st.state("trebizond", active=True)
    st.put("polos", at=list(TRABZON), move="march", via=LAND_BACK[1:-1])
    conj(st)

    st.step("home", "Constantinople and Venice", "1295", """From Trebizond they took ship for Constantinople, where the brothers had lived before their first journey, and then home to Venice, arriving in 1295 after twenty-four years and some 24,000 kilometres, with their wealth carried as gemstones. Venice was at war with Genoa, and the next year Marco would be taken prisoner, which led to the book; that lies beyond this story. The sea road home through the Aegean and the Adriatic is assumed.""",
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
        city("hormuz", HORMUZ, "Hormuz", name="Hormuz", qid="Q888643", kind="port"),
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
        intro="""In 1271 a seventeen-year-old Venetian set out with his father and uncle for the court of Kublai Khan, the Mongol ruler of China. They went by sea to Acre, then by caravan across Anatolia and Persia, over the Pamirs and along the southern rim of the Taklamakan desert to the summer palace at Shangdu. Marco spent seventeen years in Yuan service, then escorted a Mongol princess by sea from southern China to Persia and made his own way home, arriving in Venice in 1295. His account, dictated soon after in a Genoese prison, was Europe's first extended picture of Asia. This replay follows the journey itself; the book and its disputed veracity come after.""",
        outcome="The three Polos reached Venice in 1295, after twenty-four years away, with their wealth in gemstones.",
        uncertainty="""Every route is a reconstruction: the overland line through Kerman, Balkh, the Pamirs, Kashgar and Khotan, the sea lane through the Strait of Malacca, Sumatra and Ceylon, the road to Trebizond and the sea home are all drawn from the places the Travels names, not from dated itineraries. Dates are rounded: arrival at Shangdu is placed between 1271 and 1275 in the sources. Scholars dispute how much Marco saw himself, and how many of the missions in Yuan service he made. The 1296 capture by Genoa and the dictation of the book lie after this story.""",
        legend=[{"swatch": "#1d4ed8", "label": "Sea voyage (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Overland route (reconstructed)", "style": "line"},
                {"swatch": "#7c3aed", "label": "Marco Polo and his party", "style": "dot"}],
        sources=[{"title": "Marco Polo - Wikipedia", "url": "https://en.wikipedia.org/wiki/Marco_Polo", "kind": "web"}],
        sides=[{"id": "p", "name": "The Polo party", "color": "#7c3aed", "polity": {"name": VEN[0], "wikidata": VEN[1]}}],
        units=[{"id": "polos", "side": "p", "kind": "expedition", "label": "Marco, Niccolo and Maffeo Polo"}],
        features=features,
    )
