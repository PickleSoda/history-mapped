"""The Austronesian expansion, about 3000 BC to about 1250 AD — map story builder (schema 3, migration).
Sources: Wikipedia, Austronesian peoples (sections Paleolithic, Relations with other groups, Migration from Taiwan,
Alternative views, Ships and sailing, Rock art), with Polynesia (Origins and expansion, New Zealand, Languages),
Lapita culture, Easter Island (lead, Rapa Nui settlement), Māori people (Origins, Early history) and Madagascar
(Early period) for the later dates. Anchors: island points from Wikidata P625 (brief). Reconstructed: every route
and region; island points other than those from the brief are approximate, and sea routes keep offshore."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

TAIWAN = (121.0, 24.0)          # P625
LUZON = (121.0, 16.0)           # P625
BORNEO = (114.0, -1.0)          # P625
SULAWESI = (121.0, -2.0)        # P625
SUMATRA = (101.27, -0.30)       # P625
MADAGASCAR = (47.0, -20.0)      # P625
VANUATU = (168.02, -16.63)      # P625
TONGA = (-174.81, -20.59)       # P625
EASTER = (-109.35, -27.12)      # P625
PALAU = (134.55, 7.47)          # P625
SOLOMON = (159.82, -9.47)       # P625
# approximate points (not from the brief)
BATANES = (121.95, 20.45)
N_LUZON = (121.7, 18.3)
MARIANAS = (145.75, 15.18)      # Saipan, Northern Mariana Islands
MINDANAO = (125.5, 7.5)
SABAH = (118.0, 5.5)
SW_BORNEO = (111.5, -2.8)
PALEMBANG = (104.5, -3.0)
VIETNAM = (109.2, 12.0)
HALMAHERA = (127.8, 1.0)
BISMARCK = (150.0, -4.5)
FIJI = (178.0, -17.8)
SAMOA = (-172.0, -13.8)
COOK = (-159.8, -21.2)
TAHITI = (-149.5, -17.6)
MARQUESAS = (-139.5, -9.0)
HAWAII = (-155.5, 19.6)
MANGAREVA = (-134.9, -23.1)
NZ = (173.9, -35.2)
SRILANKA = (80.5, 6.0)
KENYA = (40.15, -3.2)           # coast near Malindi
MAD_N = (49.3, -13.5)

L_TAIWAN = [TAIWAN, (122.0, 22.2), BATANES, (121.95, 19.3), N_LUZON]
L_PHIL = [N_LUZON, (121.0, 14.0), (123.5, 10.5), MINDANAO, (122.0, 6.0), SABAH]
L_BORNEO = [SABAH, (116.0, 4.2), (113.5, 1.0), SW_BORNEO]
L_MARIANAS = [N_LUZON, (130.0, 16.0), (138.0, 15.3), MARIANAS]
# south of Belitung, through the Bangka Strait to the Musi mouth
L_WEST = [SW_BORNEO, (110.6, -3.4), (108.8, -3.7), (106.7, -3.5), (105.5, -2.6), (104.95, -2.3), PALEMBANG]
# round the west coast of Borneo by sea, not across it
L_CHAM = [SW_BORNEO, (110.6, -3.4), (109.6, -2.6), (108.8, -1.0), (108.4, 1.0), (109.3, 2.7), (109.6, 6.0), VIETNAM]
L_PALAU = [MINDANAO, (130.0, 7.5), PALAU, (138.1, 9.5)]
# offshore along the north coast of New Guinea (the interior was not Lapita land)
L_LAPITA1 = [MINDANAO, (126.5, 4.0), HALMAHERA, (131.5, 0.4), (135.8, -0.4), (138.5, -1.3), (140.5, -2.0),
             (142.5, -2.8), (145.5, -3.6), BISMARCK, (155.0, -6.5), SOLOMON]
L_LAPITA2 = [SOLOMON, (164.0, -13.0), VANUATU, (173.0, -17.5), FIJI, (-177.0, -19.0), TONGA, (-173.0, -17.0), SAMOA]
# past Cape Guardafui and down the Somali coast, offshore
L_AFRICA = [SUMATRA, (90.0, 4.0), SRILANKA, (65.0, 8.0), (52.5, 11.0), (50.0, 6.0), (47.0, 1.5), (42.5, -1.8), KENYA]
L_MAD = [KENYA, (45.0, -8.0), MAD_N]
L_CENTRAL = [SAMOA, (-166.0, -18.0), COOK, (-154.0, -20.0), TAHITI, (-144.0, -13.0), MARQUESAS]
L_HAWAII = [MARQUESAS, (-148.0, 2.0), (-152.0, 11.0), HAWAII]
L_RAPA = [TAHITI, (-141.0, -20.0), MANGAREVA, (-122.0, -25.0), EASTER]
L_NZ = [COOK, (-168.0, -28.0), (-179.0, -33.0), (176.0, -35.5), NZ]

ANCHOR = ("Austronesian peoples", "Q861225")


def build() -> dict:
    st = Story()
    ents = lambda *x: [ent(*ANCHOR, role="the peoples whose expansion is traced")] + list(x)

    st.step("taiwan", "A homeland on Taiwan", "about 3000 BC", """The Austronesian languages fan out from a single starting point, the island of Taiwan, where farming communities growing rice and millet, making pottery and building boats lived by about 3000 BC. Their ancestors are traced to Neolithic coastal China. Beyond them lay islands settled tens of thousands of years earlier by Paleolithic peoples, some of whom had crossed open water into Sahul; stone tools on Salibabu, reached across at least 100 km of sea some 32,000 to 35,000 years ago, may record the longest such voyage known. A minority of scholars instead place the homeland in drowned Sundaland; this story follows the mainstream out-of-Taiwan reading.""",
            date=when(-3000, end=(-2300,)), camera={"center": [121.0, 18.0], "zoom": 4.2},
            entities=ents(ent("Taiwan", "Q865", role="the homeland island")))
    st.state("taiwan", active=True)
    st.put("amain", at=list(TAIWAN))

    st.step("batanes", "Across to the Batanes and Luzon", "about 2200 BC", """Sailors reach the Batanes Islands in the strait south of Taiwan by about 2200 BC, then cross to northern Luzon. Sails were in use some time before 2000 BC, and outrigger canoes, catamarans and lashed-lug hulls made these hops practical. On Luzon the newcomers mix with the Australo-Melanesian hunter-gatherers living there for many millennia. Genetics shows both groups contributing to later Filipinos, and the process looks more like absorption than conquest.""",
            date=when(-2200, end=(-1800,)), camera={"center": [121.5, 19.0], "zoom": 5.4},
            entities=ents(ent("Luzon", "Q125384", role="first large landfall")))
    st.state("routephil", active=True, line=chain(L_TAIWAN))
    st.state("batanes", active=True)
    st.state("luzon", active=True)
    st.put("amain", at=list(N_LUZON), move="migrate", via=L_TAIWAN[1:-1])
    conj(st)

    st.step("isea", "Through the Philippines to Borneo", "about 2200 to 1200 BC", """Over the next thousand years the settlers spread southeast through the rest of the Philippines and into the islands of the Celebes Sea, then to Borneo. Population growth is the usual explanation for the push. The journey is slow at the scale of a human life, island hop by island hop. Newcomers and earlier peoples absorbed each other rather than one driving out the other, and in places, as in the Toalean culture of Sulawesi, the densely settled older foragers took in the incoming farmers rather than the reverse.""",
            date=when(-2200, end=(-1200,)), camera={"center": [120.0, 7.0], "zoom": 4.6},
            entities=ents(ent("Mindanao", "Q124873", role="stepping stone"), ent("Borneo", "Q36117", role="reached from the north"),
                          ent("Sulawesi", "Q3812", role="Celebes Sea shore")))
    st.state("routephil", line=chain(L_TAIWAN, L_PHIL))
    st.state("routeborneo", active=True, line=chain(L_BORNEO))
    st.state("iseaarea", active=True, area=hull(BATANES, N_LUZON, MINDANAO, SABAH, km=90))
    st.state("mindanao", active=True)
    st.state("borneo", active=True)
    st.put("amain", start=list(N_LUZON), at=list(SABAH), move="migrate", via=L_PHIL[1:-1])
    conj(st)

    st.step("marianas", "The first into Remote Oceania", "about 1500 BC", """Soon after reaching the Philippines a branch sails more than 2,500 km east into the open Pacific to the Mariana Islands, settled by about 1500 BC or perhaps earlier. These voyagers are the first humans to reach Remote Oceania, and their crossing is likely the first and longest ocean crossing anywhere at that time. The Chamorro of the Marianas also kept rice farming, the only Pacific Austronesians to do so. Palau and Yap are reached by separate voyages by about 1000 BC.""",
            date=when(-1500), camera={"center": [133.0, 15.0], "zoom": 4.0},
            entities=ents())
    st.state("routemar", active=True, line=chain(L_MARIANAS))
    st.state("marianas", active=True)
    st.put("amar", start=list(N_LUZON), at=list(MARIANAS), move="sail", via=L_MARIANAS[1:-1])
    conj(st)

    st.step("lapita", "Lapita sailors enter Melanesia", "about 1200 BC", """The other great branch is the Lapita culture, known for its dentate-stamped pottery. Its people are believed to come from the Philippines, and by about 1200 BC they have spread into the Bismarck Archipelago off northern New Guinea and down the Solomon chain, settling beaches and small offshore islets while the New Guinea interior stays in other hands. They keep pigs, dogs and chickens and grow taro, yams and breadfruit. Their route is debated: by eastern Indonesia and the New Guinea coast, or straight out from the Philippines, perhaps by way of the Marianas. Early Lapita skeletons from Vanuatu and Tonga show no Papuan ancestry; that came with later intermarriage.""",
            date=when(-1200, end=(-1000,)), camera={"center": [145.0, -3.0], "zoom": 4.0},
            entities=ents(ent("Lapita culture", "Q1021436", role="pottery culture of the voyagers"),
                          ent("Island Melanesia", "Q6083292", role="region entered"),
                          ent("Solomon Islands", "Q685", role="islands reached")))
    st.state("routelapita", active=True, line=chain(L_LAPITA1))
    st.state("lapitaarea", active=True, area=hull(BISMARCK, (155.0, -6.5), SOLOMON, km=130))
    st.state("solomons", active=True)
    st.put("alap", start=list(MINDANAO), at=list(SOLOMON), move="sail", via=L_LAPITA1[1:-1])
    conj(st)

    st.step("west", "West to Sumatra, Vietnam and Palau", "about 1000 BC", """From southwestern Borneo a single migration carries Austronesian speakers west to Sumatra and to the coast of southern Vietnam, the ancestors of the Malayic and Chamic branches of the language family. Sumatra and its neighbours, probably already home to Austroasiatic speakers, are reached roughly 3,000 years ago; the Cham settlement of southern Vietnam, likely from Borneo, is dated much later, about 2,100 to 1,900 years ago. Out in the western Pacific, Palau and Yap are settled by separate voyages by 1000 BC. In time the Chamic peoples will build the kingdom of Champa on the Vietnamese coast.""",
            date=when(-1000, end=(-500,)), camera={"center": [115.0, 3.0], "zoom": 3.8},
            entities=ents(ent("Sumatra", "Q3492", role="reached from Borneo"), ent("Palau", "Q695", role="settled by a separate voyage"),
                          ent("Champa", "Q216786", role="later Chamic kingdom")))
    st.state("routeborneo", line=chain(L_BORNEO))
    st.state("routewest", active=True, line=chain(L_WEST))
    st.state("routecham", active=True, line=chain(L_CHAM))
    st.state("routepalau", active=True, line=chain(L_PALAU))
    st.state("sumatra", active=True)
    st.state("palau", active=True)
    st.put("amain", start=list(SABAH), at=list(SW_BORNEO), move="migrate", via=L_BORNEO[1:-1])
    st.put("awest", start=list(SW_BORNEO), at=list(PALEMBANG), move="sail", via=L_WEST[1:-1])
    st.put("acham", start=list(SW_BORNEO), at=list(VIETNAM), move="sail", via=L_CHAM[1:-1])
    st.put("apal", start=list(MINDANAO), at=[138.1, 9.5], move="sail", via=L_PALAU[1:-1])
    conj(st)

    st.step("fiji", "Fiji, Tonga and Samoa", "about 900 to 800 BC", """Lapita voyagers push beyond Island Melanesia, through Vanuatu to Fiji, then east over open water to Tonga and Samoa by about 900 to 800 BC. A cultural divide opens between Fiji to the west and Tonga and Samoa to the east, where a distinct Polynesian language and culture takes shape. Here the frontier halts for what is called the long pause, usually reckoned at about 1,000 years, though on the earliest dates for the next push it lasts until about 700 AD. Its cause is contested, with climate shifts, the need for new voyaging techniques and cultural change all proposed.""",
            date=when(-900, end=(-800,)), camera={"center": [175.0, -16.0], "zoom": 4.4},
            entities=ents(ent("Vanuatu", "Q686", role="stepping stone"), ent("Tonga", "Q678", role="western Polynesian islands reached"),
                          ent("Polynesia", "Q35942", role="region taking shape")))
    st.state("routelapita", line=chain(L_LAPITA1, L_LAPITA2))
    st.state("westarea", active=True, area=hull(TONGA, SAMOA, km=150))
    st.state("vanuatu", active=True)
    st.state("fiji", active=True)
    st.state("tonga", active=True)
    st.put("alap", at=list(SAMOA), move="sail", via=L_LAPITA2[1:-1])
    conj(st)

    st.step("africa", "Indian Ocean trade and the African shore", "from about 500 BC, perhaps earlier", """Austronesians of maritime Southeast Asia sail the Indian Ocean. They trade with South Asia, where contacts dated about 1000 to 600 BC passed catamaran and outrigger building to Sri Lanka and southern India, and by the end of the first millennium BC they sail routes linking Han China with the trade of India, the Roman Empire and Africa. Contact with Africa may go back before 500 BC, on indirect evidence: banana phytoliths in Cameroon and Uganda and Neolithic chicken bones in Zanzibar. Genetic evidence suggests that some people of Austronesian descent reached Africa and the Arabian Peninsula.""",
            date=when(-500, end=(-1,)), camera={"center": [70.0, 2.0], "zoom": 2.7},
            entities=ents(ent("Maritime Southeast Asia", "Q2919361", role="source of the sailors")))
    st.state("routeafrica", active=True, line=chain(L_AFRICA))
    st.state("kenya", active=True)
    st.put("aind", start=list(SUMATRA), at=list(KENYA), move="trade", via=L_AFRICA[1:-1])
    conj(st)

    st.step("madagascar", "Madagascar", "about 400 to 700 AD", """The last great Austronesian settlement in the west is Madagascar. A group from the Makassar Strait region between Borneo and Sulawesi arrives there, either directly from Southeast Asia or from already mixed Austronesian and Bantu communities on the East African coast. Estimates of the date run from the fifth to the seventh century AD. A coastal route through South Asia and East Africa is thought likelier than a straight crossing of the ocean. Bantu groups from East Africa join them later, crossing the Mozambique Channel, yet Malagasy, the island's language, remains Austronesian.""",
            date=when(400, end=(700,)), camera={"center": [48.0, -14.0], "zoom": 3.8},
            entities=ents(ent("Madagascar", "Q1019", role="island settled")))
    st.state("routemad", active=True, line=chain(L_MAD))
    st.state("madagascar", active=True)
    st.state("madarea", active=True, area=hull((49.3, -13.5), (44.0, -17.0), (44.5, -23.5), (47.0, -25.0), (50.0, -15.5), km=60))
    st.put("amad", start=list(KENYA), at=list(MAD_N), move="sail", via=L_MAD[1:-1])
    conj(st)

    st.step("central", "The long pause ends: east to Tahiti and the Marquesas", "about 700 AD", """After the long pause a new surge of colonisation begins. Voyagers sail east from western Polynesia to the Cook Islands, Tahiti and the Marquesas, by about 700 AD on one reckoning, though a widely accepted dating puts the first settlement of these central groups between 1000 and 1150. A 2021 genomic study traces the path from Samoa to Rarotonga and on to the Society Islands in the 11th century. For a few centuries the islands stay linked by two-way long-distance sailing, probably steered by stars, swells, winds and the flight of birds.""",
            date=when(700, end=(1000,)), camera={"center": [-155.0, -15.0], "zoom": 3.6},
            entities=ents(ent("Polynesia", "Q35942", role="region being settled")))
    st.state("routecentral", active=True, line=chain(L_CENTRAL))
    st.state("cook", active=True)
    st.state("tahiti", active=True)
    st.state("marquesas", active=True)
    st.hide("alap")
    st.put("apoly", start=list(SAMOA), at=list(MARQUESAS), move="sail", via=L_CENTRAL[1:-1])
    conj(st)

    st.step("hawaii", "North to Hawaii", "about 900 AD", """Canoes head north across the equator to Hawaii, the northern vertex of what is called the Polynesian Triangle. Language hints that the oldest Hawaiian speech came from the Marquesas and was later overlaid by Tahitian speech, as Hawaiian oral histories also suggest. One account dates the settlement to about 900 AD; another puts Hawaii, New Zealand and Rapa Nui all between 1200 and 1300. The settlers bring dogs, pigs and chickens and canoe plants such as taro, bananas and breadfruit. Hawaii later holds Puʻuloa, the largest single petroglyph site in Polynesia, with over 21,000 engravings.""",
            date=when(900, end=(1200,)), camera={"center": [-150.0, 8.0], "zoom": 3.6},
            entities=ents())
    st.state("routehawaii", active=True, line=chain(L_HAWAII))
    st.state("hawaii", active=True)
    st.put("ahaw", start=list(MARQUESAS), at=list(HAWAII), move="sail", via=L_HAWAII[1:-1])
    conj(st)

    st.step("rapanui", "Rapa Nui, the far south-east", "about 1000 AD", """Easter Island, or Rapa Nui, at the south-eastern corner of the triangle, is reached by canoe, most likely from Mangareva or the Marquesas. Its settlement date is disputed: one account gives about 1000 AD and many researchers once argued for about 800, but radiocarbon work since 2007 points to about 1200, and a 2021 genomic model brings settlers then by way of Mangareva. Pitcairn, the nearest inhabited land today, lies 2,075 km away. Rapa Nui keeps only limited contact afterwards, the exception to the two-way voyaging of the other islands. Its people go on to raise the stone statues called moai.""",
            date=when(1000, end=(1200,)), camera={"center": [-128.0, -22.0], "zoom": 3.6},
            entities=ents(ent("Easter Island", "Q14452", role="south-eastern vertex")))
    st.state("routerapa", active=True, line=chain(L_RAPA))
    st.state("easter", active=True)
    st.put("arap", start=list(TAHITI), at=list(EASTER), move="sail", via=L_RAPA[1:-1])
    conj(st)

    st.step("aotearoa", "Aotearoa New Zealand", "about 1200 AD", """New Zealand, the south-western vertex of the triangle, is the last major land reached. Summaries of the expansion date the arrival to about 1200 or about 1250 AD; radiocarbon dates on rat bones point to about 1280, a 2022 study to 1250 to 1275 on the North Island, and the main settlement may belong to the first half of the 14th century. The settlers come in waves by canoe and find moa and other large birds and fur seals never hunted before. From them come the Māori. With New Zealand the expansion reaches from Madagascar to Rapa Nui and from Hawaii to the far south.""",
            date=when(1200, end=(1250,)), camera={"center": [-175.0, -30.0], "zoom": 3.4},
            entities=ents(ent("Māori", "Q6122670", role="people descended from the settlers")))
    st.state("routenz", active=True, line=chain(L_NZ))
    st.state("nz", active=True)
    st.put("anz", start=list(COOK), at=list(NZ), move="sail", via=L_NZ[1:-1])
    conj(st)

    features = [
        site("taiwan", TAIWAN, "Taiwan", "Taiwan", "Q865"),
        site("batanes", BATANES, "Batanes Islands", "Batanes Islands", None),
        site("luzon", LUZON, "Luzon", "Luzon", "Q125384"),
        site("marianas", MARIANAS, "Mariana Islands", "Mariana Islands", None),
        site("mindanao", MINDANAO, "Mindanao", "Mindanao", "Q124873"),
        site("borneo", BORNEO, "Borneo", "Borneo", "Q36117"),
        site("sumatra", SUMATRA, "Sumatra", "Sumatra", "Q3492"),
        site("palau", PALAU, "Palau", "Palau", "Q695"),
        site("solomons", SOLOMON, "Solomon Islands", "Solomon Islands", "Q685"),
        site("vanuatu", VANUATU, "Vanuatu", "Vanuatu", "Q686"),
        site("fiji", FIJI, "Fiji", "Fiji", None),
        site("tonga", TONGA, "Tonga", "Tonga", "Q678"),
        site("kenya", KENYA, "East African coast", "East African coast", None),
        site("madagascar", MAD_N, "Madagascar", "Madagascar", "Q1019"),
        site("cook", COOK, "Cook Islands", "Cook Islands", None),
        site("tahiti", TAHITI, "Tahiti", "Tahiti", None),
        site("marquesas", MARQUESAS, "Marquesas Islands", "Marquesas Islands", None),
        site("hawaii", HAWAII, "Hawaii", "Hawaii", None),
        site("easter", EASTER, "Rapa Nui", "Easter Island", "Q14452"),
        site("nz", NZ, "Aotearoa New Zealand", "New Zealand", None),
        march("routephil", "Taiwan to the Philippines", sea_chain(L_TAIWAN + L_PHIL[1:]), route_kind="migration"),
        march("routemar", "To the Marianas", sea_chain(L_MARIANAS), route_kind="migration"),
        march("routeborneo", "To Borneo", sea_chain(L_BORNEO), route_kind="migration"),
        march("routewest", "To Sumatra", sea_chain(L_WEST), route_kind="migration"),
        march("routecham", "To the Vietnamese coast", sea_chain(L_CHAM), route_kind="migration"),
        march("routepalau", "To Palau and Yap", sea_chain(L_PALAU), route_kind="migration"),
        march("routelapita", "The Lapita road to Samoa", sea_chain(L_LAPITA1 + L_LAPITA2[1:]), route_kind="migration"),
        march("routeafrica", "Across the Indian Ocean", sea_chain(L_AFRICA), route_kind="trade"),
        march("routemad", "To Madagascar", sea_chain(L_MAD), route_kind="migration"),
        march("routecentral", "East to the Marquesas", sea_chain(L_CENTRAL), route_kind="migration"),
        march("routehawaii", "North to Hawaii", sea_chain(L_HAWAII), route_kind="migration"),
        march("routerapa", "To Rapa Nui", sea_chain(L_RAPA), route_kind="migration"),
        march("routenz", "To New Zealand", sea_chain(L_NZ), route_kind="migration"),
        region("iseaarea", "spread", "Austronesian settlement of the Philippines", hull(BATANES, N_LUZON, MINDANAO, SABAH, km=90), side="a"),
        region("lapitaarea", "spread", "Lapita settlement zone", hull(BISMARCK, (155.0, -6.5), SOLOMON, km=130), side="a"),
        region("westarea", "spread", "Tonga and Samoa", hull(TONGA, SAMOA, km=150), side="a"),
        region("madarea", "spread", "Madagascar", hull((49.3, -13.5), (44.0, -17.0), (44.5, -23.5), (47.0, -25.0), (50.0, -15.5), km=60), side="a"),
    ]
    return st.doc(
        schema=3, slug="austronesian-peoples", kind="migration",
        entity={"name": "Austronesian peoples", "wikidata": "Q861225"},
        title="The Austronesian expansion, from Taiwan to Madagascar and New Zealand",
        date_label="about 3000 BC – about 1250 AD", year=-3000,
        period={"start": {"year": -3000}, "end": {"year": 1250}},
        camera={"center": [125.0, 0.0], "zoom": 2.2},
        intro="""Austronesian-speaking peoples live from Taiwan through maritime Southeast Asia, Micronesia, coastal New Guinea and Island Melanesia to Polynesia and Madagascar. Their ancestors set out from Taiwan about 3000 BC in what is called the Austronesian expansion, a seaborne migration fuelled by population growth and made possible by outrigger canoes, catamarans, lashed-lug boats and sails. They met earlier peoples of the islands, and mixed with them. This story follows the main strands: the Philippines and Borneo, the Marianas, the Lapita road into Melanesia and Polynesia, the western voyages to Madagascar, and the long pause before the last islands were reached. All routes are reconstructions.""",
        outcome="By about 1250 AD Austronesian-speaking peoples had settled islands from Madagascar in the west to Rapa Nui in the east, and from Hawaii in the north to New Zealand in the south.",
        uncertainty="""Every route and spread area is reconstructed from archaeology, linguistics and genetics; no voyage is recorded, and island points other than Wikidata's are approximate. The out-of-Taiwan model is mainstream, but a minority favour an origin in Sundaland. The span for the spread through the Philippines to Borneo is estimated from the Batanes date and the source's 'next thousand years', not given as such. The Lapita route is debated: by eastern Indonesia and the New Guinea coast, or straight from the Philippines, perhaps via the Marianas. No date is given for the single migration from Borneo to Sumatra and Vietnam; Sumatra is put at roughly 3,000 years ago, the Cham in Vietnam at about 2,100 to 1,900 years ago. Dates for east Polynesia conflict: the Austronesian peoples article gives about 700 AD for the Cooks, Tahiti and the Marquesas, 900 for Hawaii, 1000 for Rapa Nui and 1200 (or c. 1250) for New Zealand; the Polynesia article gives 1000 to 1150 for the central groups and 1200 to 1300 for the far ones; the Māori people article puts New Zealand at about 1250 to 1280 or later. The Madagascar date (5th to 7th century) and its route, and the African contacts before 500 BC, are debated.""",
        legend=[{"swatch": "#0e7490", "label": "Migration route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Area of settlement (reconstructed)", "style": "fill"}],
        sources=[{"title": "Austronesian peoples — Wikipedia", "url": "https://en.wikipedia.org/wiki/Austronesian_peoples", "kind": "web"},
                 {"title": "Polynesia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Polynesia", "kind": "web"},
                 {"title": "Lapita culture — Wikipedia", "url": "https://en.wikipedia.org/wiki/Lapita_culture", "kind": "web"},
                 {"title": "Easter Island — Wikipedia", "url": "https://en.wikipedia.org/wiki/Easter_Island", "kind": "web"},
                 {"title": "Māori people — Wikipedia", "url": "https://en.wikipedia.org/wiki/M%C4%81ori_people", "kind": "web"},
                 {"title": "Madagascar — Wikipedia", "url": "https://en.wikipedia.org/wiki/Madagascar", "kind": "web"}],
        sides=[{"id": "a", "name": "Austronesian-speaking voyagers", "color": "#0e7490", "polity": {"name": ANCHOR[0], "wikidata": ANCHOR[1]}}],
        units=[{"id": u, "side": "a", "kind": "group", "label": l} for u, l in [
            ("amain", "Settlers of the Philippines and Borneo"), ("amar", "Marianas voyagers"), ("alap", "Lapita voyagers"),
            ("awest", "Settlers of Sumatra"), ("acham", "Settlers of the Vietnamese coast"), ("apal", "Palau and Yap voyagers"),
            ("aind", "Indian Ocean sailors"), ("amad", "Settlers of Madagascar"), ("apoly", "East Polynesian voyagers"),
            ("ahaw", "Hawaii settlers"), ("arap", "Rapa Nui settlers"), ("anz", "Aotearoa settlers")]],
        features=features,
    )
