"""Settlement of Madagascar by Austronesian and Bantu-speaking peoples, c. 500 BCE-1500 CE — map story builder (schema 3, migration).

SUPPORT:
origins: History of Madagascar > A common Austronesian origin: The Vahoaka Ntaolo; Archaeological evidence for date of first settlement; Madagascar > Early period
crossing: History of Madagascar > A common Austronesian origin: The Vahoaka Ntaolo; Madagascar > Early period
landfall: History of Madagascar > Archaeological evidence for date of first settlement; Vazimba and Vezo; Madagascar > Early period
highlands: History of Madagascar > Vazimba and Vezo; Madagascar > Early period
hova: History of Madagascar > Neo-Austronesians: Malays, Javanese, Bugis, and Orang Laut; Arabs
bantu-early: History of Madagascar > East African Bantus; Madagascar > lead
founders: Malagasy peoples > Genetics and origins of the populations
bantu-wave: Madagascar > Early period; History of Madagascar > Vazimba and Vezo
antalaotra: History of Madagascar > Arabs; Madagascar > Early period
filled: Madagascar > Early period; Hasina (Madagascar) > lead
merina: Madagascar > Rise of early kingdoms and contact with Europeans; History of Madagascar > Archaeological evidence for date of first settlement
contact: History of Madagascar > Europeans (from 1500); Madagascar > Rise of early kingdoms and contact with Europeans

Anchors: towns from OSM/Wikidata points via places. Everything about routes, landfalls and settled areas is reconstructed.
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

BORNEO = (114.6, -3.6)       # south-east Borneo coast, Barito region (approximate)
SUNDA = (105.8, -6.0)        # Sunda Strait
MALDIVES = (73.51, 4.18)     # places
CAPE_AMBRE = (49.28, -11.96)  # northern tip
ANTSIRANANA = (49.291, -12.278)
MAHILAKA = (48.308, -13.812)
IRODO = (49.661, -12.811)
MAHAJANGA = (46.317, -15.718)
TOLIARA = (43.670, -23.354)
ANTANANARIVO = (47.526, -18.910)
KILWA = (39.514, -8.975)
COMOROS = (43.3, -11.7)
MORONDAVA = (44.28, -20.28)
MANAKARA = (48.0, -22.15)
FORT_DAUPHIN_AREA = (47.0, -25.0)
ANTSIRABE = (47.033, -19.867)

AUS1 = [BORNEO, (110.0, -5.0), SUNDA]
AUS2 = [SUNDA, (104.0, -6.6), (100.0, -4.5), (95.0, -2.0), (88.0, 1.0), (80.0, 3.5), MALDIVES]
AUS3 = [MALDIVES, (62.0, -2.5), (52.0, -8.5), (49.6, -11.0), CAPE_AMBRE]
BANTU1 = [KILWA, (41.8, -10.4), (43.4, -10.9), (45.5, -13.9), (45.9, -15.6), MAHAJANGA]
HOVA = [SUNDA, (95.0, -7.5), (75.0, -4.0), (58.0, -6.5), (51.0, -9.5), (50.4, -12.2), IRODO]

AUS = ("Austronesian peoples", "Q861225")
BANTU = ("Bantu peoples", "Q173371")
MAD = ("Madagascar", "Q1019")


def build() -> dict:
    st = Story()

    st.step("origins", "From the Barito country", "from about 500 BCE", """Malagasy speech belongs to the Barito branch of the Austronesian languages, spoken in southern Borneo, and its nearest relative is Ma'anyan. Archaeologists and linguists therefore look to the seafaring peoples of the Sunda Islands for the first settlers. Dates are argued. Ardika and Bellwood suggest a migration between 500 and 200 BCE, Blench proposes the first century BCE at the earliest, and other archaeologists are cautious about anything before 250 CE. Ma'anyan people may have travelled in Malay and Javanese trading fleets, perhaps as labourers or slaves.""",
            date=when(-500, end=(250, 1)), camera={"center": [95.0, -4.0], "zoom": 3.0},
            entities=[ent(*AUS, role="ancestors of the Malagasy language", show=False),
                      ent("Southeast Asia", "Q11708", role="region of origin")])
    st.put("aus", start=list(BORNEO), at=list(BORNEO), move="advance")
    st.state("origin", active=True)

    st.step("crossing", "Across the Indian Ocean", "first centuries CE", """Outrigger canoes and trading ships carried the pioneers west. One possibility is a direct run from Java; another, thought likely because old Indonesian boat design and fishing technology persist in the Maldives, is a route through those islands. The Borobudur Ship Expedition of 2003-04 showed that a replica outrigger vessel could make the voyage. The crossing may have been tied to the trade in spices and timber between Southeast Asia and the Middle East, though the history of the Indian Ocean in these centuries is poorly understood.""",
            date=when(1, end=(500, 1)), camera={"center": [78.0, -4.0], "zoom": 2.4},
            entities=[ent(*AUS, role="seafarers", show=False)])
    st.state("route-aus", active=True, line=chain(AUS1, AUS2, AUS3))
    st.state("maldives", active=True)
    st.put("aus", at=list(CAPE_AMBRE), move="sail", via=(AUS1 + AUS2 + AUS3)[1:-1])
    conj(st)

    st.step("landfall", "First settlements", "about 490 CE", """The earliest unambiguous trace of continuous human presence is at Andavakoera, dated to 490 CE. Earlier signs are scattered: a purported elephant-bird kill site in south-central Madagascar with cut-marked bones dated to 8500 BCE, cut-marked bones in the north-west and stone tools in the north-east left by foragers around 2000 BCE, and a cut-marked lemur bone in the south-west. No settlement is tied to them, and transient visits that left no enduring settlement cannot be ruled out. The first landfall may have been made on the north coast, while the first known concentrated population grew up on the south-east coast.""",
            date=when(490), camera={"center": [48.5, -17.0], "zoom": 4.6})
    st.state("north-coast", active=True)
    st.state("southeast-coast", active=True)
    st.put("aus", at=list(MANAKARA), move="migrate", via=[(50.2, -14.0), (50.1, -18.0), (48.9, -21.0)])
    conj(st)

    st.step("highlands", "Into the central highlands", "by 600 CE", """By about 600 some of the early settlers had moved inland and begun clearing the forest of the central highlands, planting taro and probably rice. Tradition calls these forest people Vazimba and still regards them as the island's first inhabitants. Fishermen who stayed on the south-western coast are linked with the name Vezo, which survives there. The General History of Africa describes the Vazimba as a way of life rather than an ethnic group, and adds that by the eighth century they had absorbed or violently displaced the first settlers. Archaeology, though, finds no highland occupation before about 1200.""",
            date=when(600), camera={"center": [46.5, -20.0], "zoom": 5.0})
    st.state("highlands-area", active=True)
    st.state("vezo", active=True)
    st.put("aus", at=list(ANTANANARIVO), start=list(MANAKARA), move="migrate", via=[(47.8, -20.5)])
    conj(st)
    st.put("ausvezo", start=list(TOLIARA), at=list(TOLIARA), move="advance")

    st.step("bantu-early", "Bantu speakers cross the channel", "from the 6th-7th century", """From East Africa came a second stream of people. Archaeology suggests that Bantu-speaking agro-pastoralists may have begun crossing the Mozambique Channel as early as the sixth and seventh centuries. Other records point to Swahili sailors and merchants who took dhows to the western shore, and one theory holds that in the Middle Ages slave traders brought Bantu people over. Malagasy took many Swahili loanwords, especially in its domestic and farming vocabulary, and generations of intermarriage then made the Malagasy people.""",
            date=when(600, end=(700, 1)), camera={"center": [44.0, -12.0], "zoom": 4.2},
            entities=[ent(*BANTU, role="settlers from East Africa", show=False)])
    st.state("route-bantu", active=True, line=chain(BANTU1))
    st.state("northwest-coast", active=True)
    st.put("bantu", start=list(KILWA), at=list(MAHAJANGA), move="sail", via=BANTU1[1:-1])
    conj(st)

    st.step("hova", "Later Austronesian clans", "from the 7th century", """Oral tradition tells of further Austronesian clans, Malays, Javanese, Bugis and Orang Laut, all later called Hova, who landed on the north-west and east coasts. Adelaar's study of Old Malay, Old Javanese and Old Bugis borrowings in early Malagasy suggests that the first Hova waves came probably in the seventh century at the earliest. Marre and Dahl, from the small number of Sanskrit words in Malagasy, conclude that the Indonesian settlers came at an early stage of Hindu influence, about 400 CE. In the seventh century, too, Omanis established trading posts along the north-west coast and introduced Islam and the Arabic script.""",
            date=when(650), camera={"center": [55.0, -11.0], "zoom": 3.6},
            entities=[ent(*AUS, role="later clans", show=False)])
    st.state("route-hova", active=True, line=chain(HOVA))
    st.put("hova", start=list(SUNDA), at=list(IRODO), move="sail", via=HOVA[1:-1])
    conj(st)

    st.step("founders", "A small founding group", "about 1,200 years ago", """Genetics adds a count to the story. A study of the maternal lineage known as the Malagasy motif, carried by 50 percent of the Merina, 22 percent of the Vezo and 13 percent of the Mikea, suggested that the island was settled about 1,200 years ago by a very small group of around 30 women, of whom 28 were of maritime Southeast Asian descent and 2 of African descent. The closest Asian parent populations are the Banjar and other Dayak peoples of south-east Borneo. Across the island all people carry mixed African and Asian ancestry.""",
            date=when(800), camera={"center": [48.0, -17.0], "zoom": 4.8})
    st.hide("ausvezo")

    st.step("antalaotra", "Swahili merchants and port towns", "10th-11th century", """From the tenth century, Muslim Swahili-speaking traders, the Antalaotra, moved to the north-west coast and intermarried with local people. They controlled the Indian Ocean trade there and built port city-states such as Mahilaka and Irodo. Beginning in the tenth or eleventh century, Arab traders also worked their way down the Swahili coast in dhows and settled on the west coast of Madagascar; among them were the Zafiraminia, whom tradition makes ancestors of the Antemoro, Antanosy and other east-coast peoples. Arab immigrants were few in number compared with Austronesians and Bantu speakers, yet they left lasting marks, such as the names of months and days in some regions, circumcision and the sorabe script.""",
            date=when(950, end=(1100, 1)), camera={"center": [47.0, -14.5], "zoom": 5.0})
    st.state("route-swahili", active=True, line=chain(BANTU1))
    st.state("mahilaka", active=True)
    st.state("irodo", active=True)
    st.put("swahili", start=list(KILWA), at=[47.9, -13.4], move="trade", via=[(41.8, -10.4), (43.4, -10.9), (46.0, -12.2)])
    conj(st)

    st.step("bantu-wave", "Cattle and a Bantu wave", "about 1000", """A wave of Bantu-speaking migrants arrived around 1000, from south-eastern Africa in one account and from the African Great Lakes region in another; they kept large herds. Zebu cattle, which one account says these migrants introduced, were first brought from South India around this time and mingled with the sanga cattle of East Africa. By the seventeenth century, more intensive farming and the growing demand for zebu pasture had largely turned the central highlands from forest into grassland, a change also assisted by climate change.""",
            date=when(1000), camera={"center": [46.5, -17.0], "zoom": 4.6},
            entities=[ent(*BANTU, role="cattle herders", show=False)])
    st.put("bantu", start=[41.0, -15.5], at=list(MORONDAVA), move="sail", via=[(42.0, -17.5), (43.6, -20.0)])
    conj(st)

    st.step("filled", "A whole island inhabited", "by 1100", """By 1100 every region of Madagascar was inhabited, though the total population remained small. Societies organised around hasina, a concept of sanctity and imbued authority, then competed with one another over the island's estuaries and bridgeheads. Oral histories describe bloody clashes, and earlier settlers were often pushed along the coast or inland. An Arab geographer wrote in 1224 that the island held very many towns and kingdoms whose kings made war on each other.""",
            date=when(1100), camera={"center": [47.0, -18.5], "zoom": 4.2})
    st.state("settled", active=True)

    st.step("merina", "Highland settlers and kingdoms", "14th-15th century", """In the highlands, Merina traditions hold that the Merina met the Vazimba while gradually settling the highlands from the south-east, a settlement thought complete by the fifteenth century. Archaeological research places the start of that expansion in the fourteenth century. On the north coast, Vohemar replaced Mahilaka as a main port in the fifteenth century. The Merina kingdom grew out of this movement, later centred on Antananarivo, and the Vazimba were driven out or absorbed by the early seventeenth century.""",
            date=when(1300, end=(1500, 1)), camera={"center": [47.0, -18.5], "zoom": 4.6})
    st.state("highlands-area", area=hull(ANTANANARIVO, ANTSIRABE, (47.4, -18.1), km=45))
    st.state("antananarivo", active=True)

    st.step("contact", "Europeans sight the island", "10 August 1500", """On 10 August 1500 the Portuguese captain Diogo Dias sighted the island when his ship was separated from a fleet bound for India, and the Portuguese named it Sao Lourenco. Europe had known of it through Arab sources. By then, the island already had a long settlement history by Austronesian, Bantu-speaking and later Swahili and Arab groups. On the north-west coast, the Mahajanga area had been settled by the Antalaotra, Muslim immigrants from the Swahili colonies.""",
            date=when(1500, 8), camera={"center": [48.0, -17.0], "zoom": 4.4})
    st.state("mahajanga", active=True)

    features = [
        city("mahajanga", MAHAJANGA, "Mahajanga", name="Mahajanga", qid="Q218753", kind="port"),
        city("antananarivo", ANTANANARIVO, "Antananarivo", name="Antananarivo", qid="Q3915", kind="city"),
        city("mahilaka", MAHILAKA, "Mahilaka", name="Mahilaka", kind="port"),
        city("irodo", IRODO, "Irodo", name="Irodo", kind="port"),
        city("origin", BORNEO, "South-east Borneo", name="South-east Borneo", kind="site"),
        city("maldives", MALDIVES, "Maldives", name="Maldives", kind="site"),
        march("route-aus", "Austronesian voyage (reconstructed)", sea_chain(AUS1, AUS2, AUS3), route_kind="migration"),
        march("route-hova", "Later Austronesian voyages (reconstructed)", sea_chain(HOVA), route_kind="migration"),
        march("route-bantu", "Bantu and Swahili crossing (reconstructed)", sea_chain(BANTU1), route_kind="migration"),
        march("route-swahili", "Swahili trade crossing (reconstructed)", sea_chain(BANTU1), route_kind="trade"),
        region("north-coast", "spread", "Possible first landfall (north coast)", hull(ANTSIRANANA, MAHILAKA, IRODO, km=25), side="aus", conjectural=True),
        region("southeast-coast", "spread", "South-eastern concentration", hull(MANAKARA, (47.6, -23.0), km=25), side="aus", conjectural=True),
        region("highlands-area", "spread", "Highland clearing", hull(ANTANANARIVO, (47.4, -19.4), km=30), side="aus", conjectural=True),
        region("vezo", "spread", "Vezo coast", hull(TOLIARA, MORONDAVA, km=25), side="aus", conjectural=True),
        region("northwest-coast", "spread", "North-west shore", hull(MAHAJANGA, (46.0, -15.4), km=25), side="bantu", conjectural=True),
        region("settled", "extent", "Whole island inhabited", hull(CAPE_AMBRE, MAHAJANGA, TOLIARA, FORT_DAUPHIN_AREA, MANAKARA, km=40), side="aus", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="madagascar", kind="migration",
        entity={"name": "Madagascar", "wikidata": "Q1019"},
        title="The settling of Madagascar, c. 500 BCE-1500 CE", date_label="500 BCE-1500 CE", year=-500,
        period={"start": {"year": -500}, "end": {"year": 1500, "month": 8}},
        camera={"center": [70.0, -8.0], "zoom": 2.2},
        intro="""Madagascar was one of the last large landmasses to be settled by people, before Iceland and New Zealand. The people of the island speak an Austronesian language whose closest relative is spoken in southern Borneo, yet their ancestry is mixed African and Asian, and Bantu and Swahili words run through their vocabulary. This story follows the peopling in several streams: Austronesian canoe crews who crossed the Indian Ocean, Bantu-speaking migrants who came over the Mozambique Channel, and Swahili and Arab traders who built ports on the north-west coast. It ends in 1500, when a Portuguese ship first sighted an island that was already fully inhabited.""",
        outcome="By 1100 every region was inhabited; later kingdoms grew from this blend of Austronesian, Bantu and Swahili settlers.",
        uncertainty="Every route and area is reconstructed. The date of first settlement is disputed: archaeologists have traditionally estimated roughly 350 BCE to 550 CE, others are cautious about anything earlier than 250 CE, and the earliest unambiguous site is dated to 490 CE. Accounts place the first landing on the north coast, the west coast or the south-western coast. A direct crossing from Java is possible, though a route through the Maldives is thought likely. The first Bantu arrivals are placed as early as the sixth and seventh centuries in one account and around the ninth century in another, and a wave of Bantu-speaking migrants is dated to around 1000; the genetic estimate of settlement about 1,200 years ago comes from one study. Highland occupation is placed at about 600 by one account but 1200 by archaeology. Islam is said to have been introduced by Omani traders in the seventh century, by Arab traders who reached the island between the seventh and ninth centuries, or for the first time by the later Antalaotra. The Zafiraminia appear both as Arab traders who settled on the west coast from the tenth or eleventh century and as Muslim settlers found on the east coast, there since around 1500. Bantu people may have come as migrating agro-pastoralists or as descendants of Swahili sailors and merchants, or, in one theory, been brought by slave traders.",
        legend=[{"swatch": "#0d9488", "label": "Austronesian voyage", "style": "line"},
                {"swatch": "#b45309", "label": "Bantu and Swahili crossing", "style": "line"},
                {"swatch": "#0d9488", "label": "Settled area (reconstructed)", "style": "fill"}],
        sources=[{"title": "History of Madagascar — Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_Madagascar", "kind": "web"},
                 {"title": "Madagascar — Wikipedia", "url": "https://en.wikipedia.org/wiki/Madagascar", "kind": "web"}],
        sides=[{"id": "aus", "name": "Austronesian settlers", "color": "#0d9488", "polity": {"name": AUS[0], "wikidata": AUS[1]}},
               {"id": "bantu", "name": "Bantu-speaking settlers", "color": "#b45309", "polity": {"name": BANTU[0], "wikidata": BANTU[1]}}],
        units=[{"id": "aus", "side": "aus", "kind": "group", "label": "Austronesian settlers"},
               {"id": "ausvezo", "side": "aus", "kind": "group", "label": "Coastal fishers (Vezo)"},
               {"id": "hova", "side": "aus", "kind": "group", "label": "Later Austronesian clans"},
               {"id": "bantu", "side": "bantu", "kind": "group", "label": "Bantu-speaking migrants"},
               {"id": "swahili", "side": "bantu", "kind": "caravan", "label": "Swahili traders"}],
        features=features,
    )
