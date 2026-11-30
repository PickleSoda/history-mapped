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
VIVI = (13.481, -5.794)
MATADI = (13.461, -5.826)
ISANGILA = (13.60, -5.29)
LUOZI = (14.131, -4.947)
YAMBUYA = (24.55, 1.267)
LAKE_ALBERT = (30.9, 1.7)
ALBERT_SOUTH = (30.5, 1.25)

A1 = [BAGAMOYO, MPWAPWA, (34.8, -5.6), TABORA, (31.2, -4.9), UJIJI]
B1 = [BAGAMOYO, MPWAPWA, (34.6, -5.0), (33.2, -3.4), MWANZA]
B2 = [MWANZA, (33.9, -1.6), (33.6, 0.0), RUBAGA, (31.9, -0.2), BUKOBA, (32.2, -2.2), MWANZA]
B3 = [MWANZA, (31.6, -3.8), UJIJI]
B4 = [UJIJI, (29.4, -4.2), (29.3, -3.5), (29.2, -4.3), (29.25, -5.6), (29.65, -6.6), (30.2, -7.4), (30.7, -8.3),
      (31.0, -8.65), (30.8, -7.9), (30.3, -7.0), (29.6, -6.0), (29.6, -5.3), UJIJI]
B5 = [UJIJI, (28.0, -4.6), NYANGWE]
B6 = [NYANGWE, (26.0, -2.5), (25.6, -0.8), KISANGANI]
B7 = [KISANGANI, (23.6, 1.2), (21.5, 2.1), (18.3, 0.05), (16.3, -2.2), POOL]
B8 = [POOL, (14.7, -4.75), LUOZI, ISANGILA, VIVI, BOMA]
C1 = [VIVI, ISANGILA, LUOZI, (14.7, -4.75), POOL]
E1 = [MATADI, (14.4, -5.3), POOL, (16.3, -2.2), (18.3, 0.05), (21.5, 2.1), (23.6, 1.2), YAMBUYA, (27.5, 1.5),
      (29.6, 1.35), ALBERT_SOUTH]

PERSON_S = ("Henry Morton Stanley", "Q171421")
LIV = ("David Livingstone", "Q48373")


def build() -> dict:
    st = Story()

    st.step("zanzibar", "Outfitting at Zanzibar", "March 1871", """James Gordon Bennett Jr., publisher of the New York Herald, funded a search for the missionary David Livingstone, who had been out of touch with the world for years. Stanley reached Zanzibar in March 1871 to organise the caravan. Bennett was slow to send the money he had promised, so Stanley borrowed from the United States consul. Stanley later claimed 192 porters, but in his first dispatch to the Herald he put the whole expedition at only 111, in line with his diaries.""",
            date=when(1871, 3), camera={"center": [37.0, -5.5], "zoom": 5.2},
            entities=[ent(*PERSON_S, role="journalist leading the search"), ent(*LIV, role="the man sought"),
                      ent("Zanzibar", "Q2222874", role="starting port")])
    st.state("zanzibar", active=True)
    st.state("bagamoyo", active=True)
    st.put("exp1", start=list(ZANZIBAR), at=list(BAGAMOYO), move="sail")
    conj(st)

    st.step("inland", "Into the interior", "1871", """From the coast the caravan struggled inland, a journey of about 700 miles through tropical country. Stanley's thoroughbred stallion died within a few days of a tsetse bite. Many porters deserted, and tropical disease decimated those who stayed.""",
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

    st.step("tanganyika1", "Exploring with Livingstone", "1871-1872", """Within weeks of the meeting Stanley joined Livingstone in exploring the northern part of the lake. Together they established that no waterway ran from Lake Tanganyika to the Nile, a question that had occupied European geographers. On his return Stanley wrote How I Found Livingstone (1872). Despite Stanley's urging, Livingstone stayed in Africa and died on 1 May 1873, without returning to the coast.""",
            date=when(1871, 11, end=(1872, 12)), camera={"center": [30.0, -4.0], "zoom": 6.2},
            entities=[ent(*PERSON_S, role="explorer and author"), ent(*LIV, role="still searching for the Nile")])
    st.put("exp1", at=[29.4, -3.6], move="explore")
    conj(st)

    st.step("departure2", "The second expedition sets out", "November 1874", """In 1874 the New York Herald and the Daily Telegraph financed another expedition, meant to complete the exploration and mapping of the Central African lakes and rivers and to locate the source of the Nile. Muster lists and Stanley's diary entry for 12 November 1874 give 228 people at the start. In Through the Dark Continent (1878) he later put the number at 356, an exaggeration that detracts from his achievement. Four of those who set out, Stanley included, were Europeans.""",
            date=when(1874, 11), camera={"center": [36.0, -4.5], "zoom": 5.2},
            entities=[ent(*PERSON_S, role="commander")])
    st.hide("exp1")
    st.state("bagamoyo", active=True)
    st.put("exp2", start=list(BAGAMOYO), at=list(MPWAPWA), move="march", via=[(37.7, -6.4)])
    conj(st)

    st.step("victoria", "Circling Lake Victoria", "1875-1876", """Between 1875 and 1876 Stanley circumnavigated Lake Victoria and established that it had a single outlet, the one John Hanning Speke had found in 1862 and named Ripon Falls. If that was not the Nile's true source, then the great northward river that Livingstone called the Lualaba might connect to the Nile. Stanley also encountered the Gambaragara, a people of the mountains west of the lake of whom he had first heard on the Livingstone journey. He described them as an African "white tribe", and his account became a key source for explorers and scientists supporting the Hamitic hypothesis.""",
            date=when(1875, 1, end=(1876, 12)), camera={"center": [33.0, -1.5], "zoom": 5.8},
            entities=[ent(*PERSON_S, role="explorer"), ent("John Hanning Speke", "Q125084", role="named Ripon Falls")])
    st.state("route2", active=True, line=chain(B1, B2))
    st.state("mwanza", active=True)
    st.state("rubaga", active=True)
    st.put("exp2", at=list(MWANZA), move="march", via=B1[1:4])
    conj(st)

    st.step("tanganyika2", "Around Lake Tanganyika", "1876", """With the Nile question narrowed, Stanley turned to Lake Tanganyika, which he also circumnavigated. He later credited his success to 20 of his leading African porters, saying that without them he could not have gone beyond a few days' journey.""",
            date=when(1876, 1, end=(1876, 12)), camera={"center": [29.8, -5.0], "zoom": 6.0},
            entities=[ent(*PERSON_S, role="explorer")])
    st.state("route2", line=chain(B1, B2, B3, B4))
    st.put("exp2", at=list(UJIJI), move="march", via=B3[1:-1])
    conj(st)

    st.step("nyangwe", "Nyangwe and the Lualaba", "November 1876", """In November 1876 Stanley set out to trace the Lualaba downstream from Nyangwe, the point where Livingstone had left the river in July 1871. If it flowed on north to join the Nile through Lake Albert, it would be the Nile's main source. Stanley and his men followed the river from November 1876 until August 1877.""",
            date=when(1876, 11), camera={"center": [27.5, -3.0], "zoom": 5.8},
            entities=[ent(*PERSON_S, role="commander"), ent(*LIV, role="had left the river here in 1871")])
    st.state("route2", line=chain(B1, B2, B3, B4, B5))
    st.state("nyangwe", active=True)
    st.put("exp2", at=list(NYANGWE), move="march", via=B5[1:-1])
    conj(st)

    st.step("lualaba", "North along the Lualaba", "1877", """Following the Lualaba north, Stanley and his people reached the point where it bends sharply westward, away from the Nile, which showed the river was the Congo. Repeated attacks came from riverside people in canoes.""",
            date=when(1877, 1, end=(1877, 3)), camera={"center": [25.5, -1.8], "zoom": 5.8},
            entities=[ent(*PERSON_S, role="commander")])
    st.state("route2", line=chain(B1, B2, B3, B4, B5, B6))
    st.state("kisangani", active=True)
    st.put("exp2", at=list(KISANGANI), move="sail", via=B6[1:-1])
    conj(st)

    st.step("congo", "Down the Congo", "1877", """From the bend Stanley used sectional boats and dug-out canoes, carrying the boats round the cataracts that divide the Congo into separate reaches and reassembling them downstream. Many men drowned in the rapids, including Frank Pocock, his last white colleague. Hostile canoes, probably those of Ngobila, a lord of the Tio kingdom, attacked repeatedly.""",
            date=when(1877, 3, end=(1877, 7)), camera={"center": [19.0, -1.5], "zoom": 5.0},
            entities=[ent(*PERSON_S, role="commander")])
    st.state("route2", line=chain(B1, B2, B3, B4, B5, B6, B7))
    st.state("kinshasa", active=True)
    st.put("exp2", at=list(POOL), move="sail", via=B7[1:-1])
    conj(st)

    st.step("boma", "Arrival at Boma", "9 August 1877", """After 999 days, Stanley's party reached the Portuguese outpost of Boma, about 100 kilometres from the mouth of the Congo, on 9 August 1877. Muster lists and his diary show 228 people at the start and 114 survivors at Boma, with Stanley the only European left alive of four. He had established the connection between the Lualaba and the Congo, confirmed that Lake Victoria had a single outlet and crossed the continent from east to west.""",
            date=when(1877, 8), camera={"center": [14.0, -5.2], "zoom": 7.0},
            entities=[ent(*PERSON_S, role="completed the crossing"), ent("Boma", "Q223917", role="end of the journey")])
    st.state("route2", line=chain(B1, B2, B3, B4, B5, B6, B7, B8))
    st.state("boma", active=True)
    st.put("exp2", at=list(BOMA), move="sail", via=B8[1:-1])
    conj(st)

    st.step("leopold", "Leopold's agent on the Congo", "1879-1882", """Rebuffed in Britain, Stanley signed a five-year contract with King Leopold II in November 1878. In 1879 he left for Africa as Leopold's agent. He left a post at Vivi, near Matadi, on 21 February 1880 and built a road from Vivi to Isangila, taking almost two years to get past the rapids with 50 tonnes of equipment, including two dismantled steamboats and a barge. He reached Stanley Pool on 3 December 1882. Pierre de Brazza was meanwhile making treaties for France on the northern shore.""",
            date=when(1879, 1, end=(1882, 12)), camera={"center": [14.5, -5.0], "zoom": 6.6},
            entities=[ent(*PERSON_S, role="agent of Leopold II"), ent("Pierre Savorgnan de Brazza", "Q319834", role="rival for France"),
                      ent("Kinshasa", "Q3838", role="Leopoldville founded here")])
    st.hide("exp2")
    st.state("route2", active=True)
    st.state("route3", active=True, line=chain(C1))
    st.state("kinshasa", active=True, state="founded")
    st.state("vivi", active=True)
    st.put("exp3", start=list(VIVI), at=list(POOL), move="march", via=C1[1:-1])
    conj(st)

    st.step("emin", "The Emin Pasha Relief Expedition", "1887-1889", """In 1886 Stanley took on the relief of Emin Pasha, governor of Equatoria in the southern Sudan, threatened by Mahdist forces. Leopold insisted that he go by the longer Congo route, hoping to gain territory. Stanley went up the Congo and the Aruwimi to Yambuya, then through the Ituri rainforest. He met Emin at the south end of Lake Albert in 1888 and mapped the Ruwenzori range and Lake Edward. The conduct of other Europeans on the expedition tarnished Stanley's name; Major Edmund Musgrave Barttelot was shot dead after behaving with extreme cruelty.""",
            date=when(1887, 1, end=(1889, 12)), camera={"center": [22.0, -0.5], "zoom": 4.4},
            entities=[ent(*PERSON_S, role="commander"), ent("Emin Pasha", "Q60271", role="the governor to be relieved"),
                      ent("Emin Pasha Relief Expedition", "Q3062431", role="the expedition")])
    st.state("route4", active=True, line=chain(E1))
    st.state("yambuya", active=True)
    st.state("albert", active=True)
    st.hide("exp3")
    st.put("exp4", start=list(MATADI), at=list(ALBERT_SOUTH), move="march", via=E1[1:-1])
    conj(st)

    features = [
        city("zanzibar", ZANZIBAR, "Zanzibar", name="Zanzibar", qid="Q2222874", kind="port"),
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
        city("vivi", VIVI, "Vivi", name="Vivi", qid="Q3085535", kind="town"),
        city("yambuya", YAMBUYA, "Yambuya", name="Yambuya", kind="town"),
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
        intro="""Between 1871 and 1889 the Welsh-born journalist and explorer Henry Morton Stanley led the Central African expeditions for which he is famous. The first, paid for by the New York Herald, reached Ujiji on Lake Tanganyika, where he found the missionary David Livingstone. The second, from 1874 to 1877, crossed the continent from east to west: Stanley circled Lakes Victoria and Tanganyika, followed the Lualaba north and then showed it to be the Congo, reaching the Atlantic side at Boma after 999 days and heavy losses. Later he served King Leopold II on the Congo and led the Emin Pasha Relief Expedition. His reputation has since suffered from accounts of brutality and from his part in founding the Congo Free State.""",
        outcome="Stanley found Livingstone, proved the Lualaba is the Congo and opened the river to Leopold II, with consequences for central Africa that remain controversial.",
        uncertainty="""Every overland, lake and river line is a reconstruction from named stops rather than recorded tracks: the road from Bagamoyo through Mpwapwa and Tabora to Ujiji, the circuits of Lakes Victoria and Tanganyika, the Lualaba and Congo waypoints, the 1880-82 road and the Emin Pasha route. The river's westward bend is placed at Stanley Falls, near today's Kisangani. Stanley's numbers conflict: 192 porters or an expedition of 111 in 1871, 356 or 228 people in 1874. Tim Jeal, comparing Stanley's diary with Frank Pocock's, found that on almost every occasion of conflict with Africans on the Congo in 1875-76 Stanley exaggerated its scale and the deaths on both sides; separately, Pocock records eight hostile canoes on 14 February 1877, where Through the Dark Continent has 60. The famous greeting is probably a later invention, as Jeal argues. The Emin Pasha Relief Expedition is dated 1887 to 1889, with Stanley leaving London in January 1887; other accounts start it in 1886 and have Stanley and Emin reach Bagamoyo in 1890, or emerge from the interior at the end of 1890. Barttelot's death is told two ways: killed by an African porter after behaving with extreme cruelty, or shot while trying to interfere with a Manyema festival.""",
        legend=[{"swatch": "#b45309", "label": "Route (reconstructed)", "style": "line"}],
        sources=[{"title": "Henry Morton Stanley - Wikipedia", "url": "https://en.wikipedia.org/wiki/Henry_Morton_Stanley", "kind": "web"},
                 {"title": "Emin Pasha Relief Expedition - Wikipedia", "url": "https://en.wikipedia.org/wiki/Emin_Pasha_Relief_Expedition", "kind": "web"},
                 {"title": "David Livingstone - Wikipedia", "url": "https://en.wikipedia.org/wiki/David_Livingstone", "kind": "web"},
                 {"title": "Ujiji - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ujiji", "kind": "web"}],
        sides=[{"id": "s", "name": "Stanley's expeditions", "color": "#b45309"}],
        units=[{"id": "exp1", "side": "s", "kind": "expedition", "label": "Herald expedition, 1871"},
               {"id": "exp2", "side": "s", "kind": "expedition", "label": "Trans-Africa expedition"},
               {"id": "exp3", "side": "s", "kind": "expedition", "label": "Leopold's agent, 1879-82"},
               {"id": "exp4", "side": "s", "kind": "expedition", "label": "Emin Pasha relief column"}],
        features=features,
    )
