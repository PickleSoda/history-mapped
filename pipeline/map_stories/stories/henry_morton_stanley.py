"""Henry Morton Stanley in Africa, 1871-1889 — map story builder (schema 3, exploration).
Sources: Wikipedia, Henry Morton Stanley (sections on the Livingstone search, the first
trans-Africa expedition, the Upper Congo expedition and the Emin Pasha Relief Expedition),
read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points via `places`; Boma and Kinshasa from their P625.
Reconstructed: every overland and river line (the sources name stops, not tracks), the
lake circuits, and the Emin Pasha leg."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, site

ZANZIBAR = (39.19, -6.16)
BAGAMOYO = (38.906, -6.442)
MPWAPWA = (36.487, -6.348)
TABORA = (32.81, -5.02)
UJIJI = (29.692, -4.908)
NYANGWE = (26.183, -4.217)
MWANZA = (32.90, -2.52)
BUKOBA = (31.813, -1.331)
RUBAGA = (32.58, 0.32)
KISANGANI = (25.21, 0.52)
POOL = (15.34, -4.32)
BOMA = (13.05, -5.85)
VIVI = (13.80, -5.70)
LAKE_ALBERT = (30.9, 1.7)

A1 = [BAGAMOYO, MPWAPWA, (34.8, -5.6), TABORA, (31.2, -4.9), UJIJI]
B1 = [BAGAMOYO, MPWAPWA, (34.6, -5.0), (33.2, -3.4), MWANZA]
B2 = [MWANZA, (33.9, -1.6), (33.6, 0.0), RUBAGA, (31.9, -0.2), BUKOBA, (32.2, -2.2), MWANZA]
B3 = [MWANZA, (31.6, -3.8), UJIJI]
B4 = [UJIJI, (29.3, -3.4), (29.4, -5.2), (30.5, -6.6), (29.6, -5.4), UJIJI]
B5 = [UJIJI, (28.0, -4.6), NYANGWE]
B6 = [NYANGWE, (26.0, -2.5), (25.6, -0.8), KISANGANI]
B7 = [KISANGANI, (23.6, 1.2), (21.5, 2.1), (18.3, 0.05), (16.3, -2.2), POOL]
B8 = [POOL, (14.4, -5.3), VIVI, BOMA]
C1 = [BOMA, VIVI, (14.4, -5.3), POOL]
E1 = [BOMA, (13.5, -4.0), (18.3, 0.05), KISANGANI, (27.5, 1.5), LAKE_ALBERT]

PERSON_S = ("Henry Morton Stanley", "Q171421")
LIV = ("David Livingstone", "Q48373")


def build() -> dict:
    st = Story()

    st.step("zanzibar", "Outfitting at Zanzibar", "March 1871", """James Gordon Bennett Jr., publisher of the New York Herald, funded a search for the missionary David Livingstone, who had been out of touch with the world for years. Stanley reached Zanzibar in March 1871 to organise the caravan. Bennett was slow to send the money he had promised, so Stanley borrowed from the United States consul. Stanley later claimed 192 porters, but his first dispatch and his diaries give 111, the smaller figure that fits the contemporary record.""",
            date=when(1871, 3), camera={"center": [37.0, -5.5], "zoom": 5.2},
            entities=[ent(*PERSON_S, role="journalist leading the search"), ent(*LIV, role="the man sought"),
                      ent("Zanzibar", "Q1774", role="starting port")])
    st.state("zanzibar", active=True)
    st.state("bagamoyo", active=True)
    st.put("exp1", start=list(ZANZIBAR), at=list(BAGAMOYO), move="sail")
    conj(st)

    st.step("inland", "Into the interior", "1871", """From the coast the caravan struggled inland, a journey of about 700 miles through tropical country. Stanley's thoroughbred stallion died within a few days of a tsetse bite. Many porters deserted, and tropical disease decimated those who stayed. The line on the map follows the trade road from Bagamoyo through Mpwapwa and Tabora to Lake Tanganyika, which the sources imply but do not trace, so it is drawn as a reconstruction.""",
            date=when(1871, 3, end=(1871, 11)), camera={"center": [34.0, -5.3], "zoom": 5.2},
            entities=[ent(*PERSON_S, role="leader of the caravan")])
    st.state("route1", active=True, line=chain(A1[:4]))
    st.state("tabora", active=True)
    st.put("exp1", at=list(TABORA), move="march", via=A1[1:3])
    conj(st)

    st.step("ujiji", "Livingstone found at Ujiji", "10 November 1871", """Stanley found Livingstone on 10 November 1871 at Ujiji, on Lake Tanganyika in present-day Tanzania. The famous greeting, Doctor Livingstone, I presume, is missing from Stanley's journal, where two pages after the sighting were torn out. Neither man mentioned it in letters of the time, and Livingstone's servant Susi is recorded crying out that an Englishman was coming. The phrase first appears in print in 1872, so it may be a later invention.""",
            date=when(1871, 11, end=(1871, 11)), camera={"center": [30.5, -4.9], "zoom": 6.4},
            entities=[ent(*PERSON_S, role="found Livingstone"), ent(*LIV, role="found alive at Ujiji")])
    st.state("route1", line=chain(A1))
    st.state("ujiji", active=True)
    st.put("exp1", at=list(UJIJI), move="march", via=A1[4:5])
    conj(st)

    st.step("tanganyika1", "Exploring with Livingstone", "1872", """Stanley joined Livingstone in exploring the surroundings of the lake. Together they established that no waterway ran from Lake Tanganyika to the Nile, a question that had occupied European geographers. Stanley then wrote up the episode as How I Found Livingstone (1872), the book that made his name. Livingstone stayed in Africa and died on 1 May 1873, without returning to the coast.""",
            date=when(1872), camera={"center": [30.0, -4.0], "zoom": 6.2},
            entities=[ent(*PERSON_S, role="explorer and author"), ent(*LIV, role="still searching for the Nile")])
    st.put("exp1", at=[29.4, -3.6], move="explore")
    conj(st)

    st.step("departure2", "The second expedition sets out", "November 1874", """In 1874 the New York Herald and the Daily Telegraph paid for a far larger undertaking: to complete the mapping of the Central African lakes and rivers and to find the source of the Nile. Stanley's diary entry for 12 November 1874 gives 228 people at the start. In his book he later said 356, an exaggeration that, as the article observes, detracts from his achievement. Only four Europeans started with him.""",
            date=when(1874, 11), camera={"center": [36.0, -4.5], "zoom": 5.2},
            entities=[ent(*PERSON_S, role="commander"), ent("Zanzibar", "Q1774", role="base")])
    st.hide("exp1")
    st.state("bagamoyo", active=True)
    st.put("exp2", start=list(BAGAMOYO), at=list(MPWAPWA), move="march", via=[(37.7, -6.4)])
    conj(st)

    st.step("victoria", "Circling Lake Victoria", "1875", """Between 1875 and 1876 Stanley circumnavigated Lake Victoria in a boat and showed it had a single outlet, the one John Hanning Speke had found in 1862 and named Ripon Falls. If that was not the Nile's true source, then the great northward river that Livingstone called the Lualaba might connect to the Nile. Stanley also heard of the Gambaragara people west of the lake, whom he described, wrongly, as an African white tribe, a claim later used to support the Hamitic hypothesis.""",
            date=when(1875, 1, end=(1876, 12)), camera={"center": [33.0, -1.5], "zoom": 5.8},
            entities=[ent(*PERSON_S, role="explorer"), ent("John Hanning Speke", "Q125084", role="named Ripon Falls")])
    st.state("route2", active=True, line=chain(B1, B2))
    st.state("mwanza", active=True)
    st.state("rubaga", active=True)
    st.put("exp2", at=list(MWANZA), move="march", via=B1[1:4])
    conj(st)

    st.step("tanganyika2", "Around Lake Tanganyika", "1876", """With the Nile question narrowed, Stanley turned to Lake Tanganyika, which he also circumnavigated, again in the company of porters whom he praised. He later credited his success to about twenty leading African men, saying that without them he could not have gone more than a few days. The exact track around the lake is not given in the sources used, so the loop is shown as a rough reconstruction.""",
            date=when(1876, 1, end=(1876, 12)), camera={"center": [29.8, -5.0], "zoom": 6.0},
            entities=[ent(*PERSON_S, role="explorer")])
    st.state("route2", line=chain(B1, B2, B3, B4))
    st.put("exp2", at=list(UJIJI), move="march", via=B3[1:-1])
    conj(st)

    st.step("nyangwe", "Nyangwe and the Lualaba", "November 1876", """From November 1876 Stanley set out to trace the Lualaba downstream from Nyangwe, the town where Livingstone had been forced to stop in July 1871. Nobody knew whether the river flowed north to the Nile or turned toward another basin. The decision to follow it into unmapped country was the high-risk heart of the whole expedition, and it committed Stanley and his men to nine months on the river and its banks.""",
            date=when(1876, 11), camera={"center": [27.5, -3.0], "zoom": 5.8},
            entities=[ent(*PERSON_S, role="commander"), ent(*LIV, role="had left the river here in 1871")])
    st.state("route2", line=chain(B1, B2, B3, B4, B5))
    st.state("nyangwe", active=True)
    st.put("exp2", at=list(NYANGWE), move="march", via=B5[1:-1])
    conj(st)

    st.step("lualaba", "North along the Lualaba", "1877", """Following the Lualaba north, Stanley and his people reached the point where it bends sharply westward, away from the Nile, which showed the river was the Congo. Repeated attacks came from riverside people in canoes. The map places the turning at Stanley Falls near today's Kisangani. The sources do not give a dated track, so the line between Nyangwe and the bend is a reconstruction.""",
            date=when(1877, 1, end=(1877, 3)), camera={"center": [25.5, -1.8], "zoom": 5.8},
            entities=[ent(*PERSON_S, role="commander")])
    st.state("route2", line=chain(B1, B2, B3, B4, B5, B6))
    st.state("kisangani", active=True)
    st.put("exp2", at=list(KISANGANI), move="sail", via=B6[1:-1])
    conj(st)

    st.step("congo", "Down the Congo", "1877", """From the bend Stanley used sectional boats and dug-out canoes, carrying the boats round the cataracts that divide the Congo into separate reaches and reassembling them downstream. Many men drowned in the rapids, including Frank Pocock, his last white colleague. Hostile canoes, probably those of Ngobila, a lord of the Tio kingdom, attacked repeatedly. The line follows the great arc of the river to Stanley Pool, with waypoints reconstructed.""",
            date=when(1877, 3, end=(1877, 7)), camera={"center": [19.0, -1.5], "zoom": 5.0},
            entities=[ent(*PERSON_S, role="commander"), ent("Kinshasa", "Q3838", role="at Stanley Pool")])
    st.state("route2", line=chain(B1, B2, B3, B4, B5, B6, B7))
    st.state("kinshasa", active=True)
    st.put("exp2", at=list(POOL), move="sail", via=B7[1:-1])
    conj(st)

    st.step("boma", "Arrival at Boma", "9 August 1877", """After 999 days, Stanley's party reached the Portuguese outpost of Boma, about 100 kilometres from the mouth of the Congo, on 9 August 1877. Muster lists and his diary show 228 people at the start and 114 survivors at Boma, with Stanley the only European left alive of four. He had linked the Lualaba to the Congo, found the lake outlets and crossed the continent from east to west.""",
            date=when(1877, 8), camera={"center": [14.0, -5.2], "zoom": 7.0},
            entities=[ent(*PERSON_S, role="completed the crossing"), ent("Boma", "Q223917", role="end of the journey")])
    st.state("route2", line=chain(B1, B2, B3, B4, B5, B6, B7, B8))
    st.state("boma", active=True)
    st.put("exp2", at=list(BOMA), move="sail", via=B8[1:-1])
    conj(st)

    st.step("leopold", "Leopold's agent on the Congo", "1879-1882", """Rebuffed in Britain, Stanley signed a five-year contract with King Leopold II in November 1878. In 1879 he left for Africa as Leopold's agent. From a post at Vivi he started on 21 February 1880 to build a road past the rapids to Isangila and on, taking almost two years to haul 50 tonnes of equipment including dismantled steamboats. He reached Stanley Pool on 3 December 1882. Pierre de Brazza was meanwhile making treaties for France on the northern shore.""",
            date=when(1879, 1, end=(1882, 12)), camera={"center": [14.5, -5.0], "zoom": 6.6},
            entities=[ent(*PERSON_S, role="agent of Leopold II"), ent("Pierre Savorgnan de Brazza", "Q319834", role="rival for France"),
                      ent("Kinshasa", "Q3838", role="Leopoldville founded here")])
    st.hide("exp2")
    st.state("route2", active=True)
    st.state("route3", active=True, line=chain(C1))
    st.state("kinshasa", active=True, state="founded")
    st.put("exp3", start=list(BOMA), at=list(POOL), move="march", via=C1[1:-1])
    conj(st)

    st.step("emin", "The Emin Pasha Relief Expedition", "1887-1889", """In 1886 Stanley took on the relief of Emin Pasha, governor of Equatoria in the southern Sudan, threatened by Mahdist forces. Leopold insisted that he go by the longer Congo route, hoping to gain territory. Stanley met Emin in 1888 and mapped the Ruwenzori range and Lake Edward. The expedition is darkened by the conduct of some Europeans, and Major Barttelot was killed by a porter after cruelty. The line is a schematic reconstruction from the Congo to the lake country.""",
            date=when(1887, 1, end=(1889, 12)), camera={"center": [22.0, -0.5], "zoom": 4.4},
            entities=[ent(*PERSON_S, role="commander"), ent("Emin Pasha", "Q60271", role="the governor to be relieved"),
                      ent("Emin Pasha Relief Expedition", "Q3062431", role="the expedition")])
    st.state("route4", active=True, line=chain(E1))
    st.state("kisangani", active=True)
    st.state("albert", active=True)
    st.put("exp3", start=list(POOL), at=list(LAKE_ALBERT), move="march", via=E1[1:-1])
    conj(st)

    features = [
        city("zanzibar", ZANZIBAR, "Zanzibar", name="Zanzibar", qid="Q1774", kind="port"),
        city("bagamoyo", BAGAMOYO, "Bagamoyo", name="Bagamoyo", kind="port"),
        city("tabora", TABORA, "Tabora", name="Tabora", kind="town"),
        city("ujiji", UJIJI, "Ujiji", name="Ujiji", kind="town"),
        city("mwanza", MWANZA, "Mwanza", name="Mwanza", kind="town"),
        city("rubaga", RUBAGA, "Mutesa's court, Buganda", name="Kampala", kind="town"),
        city("nyangwe", NYANGWE, "Nyangwe", name="Nyangwe", kind="town"),
        city("kisangani", KISANGANI, "Stanley Falls", name="Kisangani", kind="town"),
        city("kinshasa", POOL, "Stanley Pool", name="Kinshasa", qid="Q3838", kind="city"),
        city("boma", BOMA, "Boma", name="Boma", qid="Q223917", kind="port"),
        city("albert", LAKE_ALBERT, "Lake Albert", name="Lake Albert", kind="site"),
        march("route1", "Search for Livingstone, 1871", chain(A1), route_kind="campaign"),
        march("route2", "Trans-Africa expedition, 1874-77", chain(B1, B2, B3, B4, B5, B6, B7, B8), route_kind="campaign"),
        march("route3", "Road and boats up the Congo, 1880-82", chain(C1), route_kind="campaign"),
        march("route4", "Emin Pasha relief, 1887-89 (schematic)", chain(E1), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="henry-morton-stanley", kind="exploration",
        entity={"name": "Henry Morton Stanley", "wikidata": "Q171421"},
        title="Stanley in Africa: Livingstone, the Congo and Emin Pasha, 1871-1889",
        date_label="1871-1889", year=1871,
        period={"start": {"year": 1871, "month": 3}, "end": {"year": 1889, "month": 12}},
        camera={"center": [27.0, -3.0], "zoom": 3.6},
        intro="""Between 1871 and 1889 the Welsh-born journalist Henry Morton Stanley made three of the best-known journeys in African exploration. The first, paid for by the New York Herald, ended at Ujiji on Lake Tanganyika, where he found the missionary David Livingstone. The second, from 1874 to 1877, crossed the continent from east to west: Stanley circled Lakes Victoria and Tanganyika, followed the Lualaba north and then showed it to be the Congo, reaching the Atlantic side at Boma after 999 days and heavy losses. Later he served King Leopold II on the Congo and led the Emin Pasha Relief Expedition. His reputation has since suffered from accounts of brutality and from his part in founding the Congo Free State.""",
        outcome="Stanley found Livingstone, proved the Lualaba is the Congo and opened the river to Leopold II, with consequences for central Africa that remain controversial.",
        uncertainty="""Every overland, lake and river line is a reconstruction: the sources name stops, not tracks. The Bagamoyo to Ujiji road, the circuits of Lakes Victoria and Tanganyika, the Lualaba and Congo waypoints, the 1880-82 road and the Emin Pasha leg are all conjectural. Stanley's numbers conflict: 192 or 111 porters in 1871, 356 or 228 people in 1874. The famous greeting is probably his later invention. The 1887-89 dates follow the article's 1886 to 1890 span only loosely, and the Emin line is schematic.""",
        legend=[{"swatch": "#b45309", "label": "Route (reconstructed)", "style": "line"}],
        sources=[{"title": "Henry Morton Stanley - Wikipedia", "url": "https://en.wikipedia.org/wiki/Henry_Morton_Stanley", "kind": "web"}],
        sides=[{"id": "s", "name": "Stanley's expeditions", "color": "#b45309"}],
        units=[{"id": "exp1", "side": "s", "kind": "expedition", "label": "Herald expedition, 1871"},
               {"id": "exp2", "side": "s", "kind": "expedition", "label": "Trans-Africa expedition"},
               {"id": "exp3", "side": "s", "kind": "expedition", "label": "Leopold's agent / relief column"}],
        features=features,
    )
