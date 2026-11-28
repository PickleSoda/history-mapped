"""Lapita culture, c. 1600-500 BCE - map story builder (schema 3, migration).
Sources: Wikipedia 'Lapita culture' (Origin, Distribution, Settlements, Burial customs, Discovery), read through brief/research.
Anchors: Teouma, Efate, Mulifanua, Moturiki, island groups from P625 in the brief. Reconstructed: every voyage line and area;
sites without a confirmed point (Mussau, Watom, Reef Islands, Kone, Tongatapu, Nagsabaran) are placed at the island or coast."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

TAIWAN = (121.0, 24.0)
LUZON_N = (121.6, 18.2)        # northern Luzon, Nagsabaran area (approximate)
BATANES = (121.9, 20.58)
MARIANAS = (145.78, 16.7)
MUSSAU = (149.65, -1.5)        # approximate
NEW_BRITAIN = (150.6, -5.75)
WATOM = (152.0, -4.1)          # approximate
REEFS = (166.9, -10.3)         # Reef Islands, Nenumbo, approximate
SOLOMONS = (159.8, -9.47)
EFATE = (168.41667, -17.66667)
TEOUMA = (168.3862, -17.7856)
GRANDE_TERRE = (165.49, -21.41)
KONE = (164.87, -21.05)       # approximate
MOTURIKI = (178.75, -17.75)
FIJI = (178.0, -18.0)
VANUA_LEVU = (179.2, -16.6)
NIUATOPUTAPU = (-173.8, -15.95)   # approximate
TONGATAPU = (-175.2, -21.15)      # approximate
MULIFANUA = (-171.98333, -13.83333)

L1 = [TAIWAN, (121.3, 21.5), BATANES, (121.5, 19.4), LUZON_N]
L1B = [LUZON_N, (128.0, 17.5), (137.0, 16.5), MARIANAS]
L2 = [MARIANAS, (146.0, 10.0), (147.0, 3.0), (148.5, 0.0), MUSSAU]
L3 = [MUSSAU, (150.0, -3.0), WATOM, NEW_BRITAIN]
L4 = [WATOM, (155.0, -5.5), (158.0, -7.0), SOLOMONS, (163.5, -9.2), REEFS]
L5 = [REEFS, (166.5, -13.0), (168.0, -15.5), EFATE]
L6 = [EFATE, (166.8, -19.5), GRANDE_TERRE]
L7 = [EFATE, (172.5, -17.0), (177.0, -17.5), FIJI]
L8 = [FIJI, (-179.0, -17.5), (-177.0, -17.0), NIUATOPUTAPU, (-175.0, -19.0), TONGATAPU]
L9 = [NIUATOPUTAPU, (-172.5, -14.8), MULIFANUA]




def build() -> dict:
    st = Story()
    AUS = ("Austronesian peoples", "Q861225")
    PHIL = ("Philippines", "Q928")
    TAI = ("Taiwan", "Q865")
    BIS = ("Bismarck Archipelago", "Q154628")
    VAN = ("Vanuatu", "Q686")
    NC = ("New Caledonia", "Q33788")
    FJ = ("Fiji", "Q712")
    TO = ("Tonga", "Q678")
    SA = ("Samoa", "Q683")
    SOL = ("Solomon Islands", "Q685")

    st.step("homeland", "Pottery makers of Taiwan and Luzon", "about 2000 BCE", """
        The story begins in the islands north of the Philippines. Austronesian farmers had spread out of Taiwan over the preceding millennia, bringing pigs, dogs, chickens, root crops and outrigger canoes. The dentate-stamped, red-slipped pottery that would become Lapita ware resembles most closely the pottery from Nagsabaran in northern Luzon, so northern Luzon and the Batanes are the likeliest school of the potters. The dates for this stage are loose approximations, not measured moments.""",
            date=when(-2000), camera={"center": [123.0, 20.0], "zoom": 5.0},
            entities=[ent(*AUS, role="ancestral population"), ent(*PHIL, role="source region"), ent(*TAI, role="deep origin")])
    st.state("route", active=True, line=chain(L1))
    st.state("homeland-area", active=True, area=hull(TAIWAN, BATANES, LUZON_N, km=90))
    st.put("voyagers", start=list(TAIWAN), at=list(LUZON_N), move="migrate", via=L1[1:-1])
    conj(st)

    st.step("marianas", "Across the sea to the Marianas", "about 1650 BCE", """
        One proposal sends seafarers eastward from northern Luzon to the Mariana Islands, a crossing of well over two thousand kilometres. Ancient DNA from early Marianas settlers and from early Lapita people in Vanuatu and Tonga points to the same Philippine source population, with no Papuan admixture, which suggests that the voyagers bypassed New Guinea. The Marianas were settled roughly 150 years before the Lapita horizon appears. An older view prefers a route through eastern Indonesia, and both may have happened.""",
            date=when(-1650), camera={"center": [135.0, 14.0], "zoom": 4.0},
            entities=[ent("Mariana Islands", "Q153732", role="stepping stone")])
    st.state("route", line=chain(L1, L1B))
    st.put("voyagers", at=list(MARIANAS), move="sail", via=L1B[1:-1])
    conj(st)

    st.step("bismarck", "Lapita appears in the Bismarcks", "about 1600-1500 BCE", """
        Around 3,500 years ago the Lapita complex appears in the Bismarck Archipelago fully formed, with no earlier stages found there, which is why most specialists see a migration rather than a local invention. Mussau and Watom are the earliest and best known clusters. Villages stood on beaches and offshore islets, some houses on stilts over lagoons, while inland New Britain settlements lay near obsidian sources. The newcomers met Papuan communities that had lived in the region for 30,000 to 40,000 years.""",
            date=when(-1550), camera={"center": [150.0, -3.0], "zoom": 5.5},
            entities=[ent(*BIS, role="first Lapita region")])
    st.state("route", line=chain(L1, L1B, L2, L3))
    st.state("bismarck-site", active=True)
    st.state("mussau-site", active=True)
    st.state("watom-site", active=True)
    st.state("bismarck-area", active=True, area=hull(MUSSAU, WATOM, NEW_BRITAIN, km=90))
    st.put("voyagers", at=list(WATOM), move="sail", via=L2[1:] + L3[1:-1])
    conj(st)

    st.step("triple-i", "Intrusion, innovation, integration", "about 1500-1300 BCE", """
        The orthodox account, put forward by Roger Green and Peter Bellwood, reads Lapita as three processes at once: the intrusion of Austronesian settlers into Near Oceania, innovation by those settlers once in Melanesia, and integration with the people already there. The older Papuan culture seems to have given Lapita only a few crops and tools. Lapita people traded obsidian, adzes and shell across long distances, and farmed taro, yam, coconut, banana and breadfruit. Intermarriage with Papuan populations varied from place to place.""",
            date=when(-1500, end=(-1300,)), camera={"center": [152.0, -5.0], "zoom": 5.0},
            entities=[ent("Island Melanesia", "Q6083292", role="meeting ground"), ent("New Guinea", "Q40285", role="Papuan homeland")])
    st.state("route", line=chain(L1, L1B, L2, L3))

    st.step("solomons", "Beyond sight of land: the Solomons and Reef Islands", "about 1300-1100 BCE", """
        From the Bismarcks the Western Lapita province runs southeast through the Solomon Islands. The Nenumbo site in the Reef Islands marks the first Lapita voyages out of Near Oceania into Remote Oceania, where the gaps between islands grow and no earlier people had lived. The dates for the more northerly Lapita-influenced settlements are still disputed, so the timing here and the line of this leg are a reconstruction from island geography.""",
            date=when(-1300, end=(-1100,)), camera={"center": [158.0, -8.0], "zoom": 5.0},
            entities=[ent(*SOL, role="Western Lapita province")])
    st.state("route", line=chain(L1, L1B, L2, L3, L4))
    st.state("reefs-site", active=True)
    st.state("solomons-area", active=True, area=hull(SOLOMONS, REEFS, km=110))
    st.put("voyagers", at=list(REEFS), move="sail", via=L4[1:-1], start=list(WATOM))
    conj(st)

    st.step("vanuatu", "Efate and the cemetery of Teouma", "about 1000 BCE", """
        In Vanuatu the Lapita left one of their most remarkable sites. A cemetery at Teouma on Efate, found in 2003, held 25 graves with burial jars and 36 skeletons, all without skulls. The heads had been taken out after burial and reburied, in one case three on an old man's chest, and cone-shell rings put in their place. Shell dating places its use near 1000 BCE. DNA from Vanuatu skeletons is among the evidence tying the Lapita to a Taiwanese and Philippine ancestry.""",
            date=when(-1000), camera={"center": [168.0, -17.0], "zoom": 6.0},
            entities=[ent(*VAN, role="Lapita settled"), ent("Teouma", "Q7701210", role="cemetery")])
    st.state("route", line=chain(L1, L1B, L2, L3, L4, L5))
    st.state("teouma", active=True)
    st.state("vanuatu-area", active=True, area=hull(EFATE, (167.2, -15.4), (168.2, -16.3), km=70))
    st.put("voyagers", at=list(EFATE), move="sail", via=L5[1:-1])
    conj(st)

    st.step("caledonia", "South to New Caledonia", "about 1000-800 BCE", """
        A second stream turned southwest from Vanuatu to Grande Terre in New Caledonia, the southernmost reach of the Lapita world. Pottery sites there, including the Koné peninsula beach that gave the culture its name, are among the best dated of the whole complex. The Wikipedia article's own date for New Caledonia is hard to reconcile with other Lapita chronologies, so treat the arrival date as uncertain. A single unit splits here: one party continues east, another settles the south.""",
            date=when(-1000, end=(-800,)), camera={"center": [166.5, -20.0], "zoom": 5.8},
            entities=[ent(*NC, role="southern limit"), ent("Grande Terre", "Q256293", role="main island")])
    st.state("route", line=chain(L1, L1B, L2, L3, L4, L5, L6))
    st.state("kone", active=True)
    st.state("caledonia-area", active=True, area=hull(GRANDE_TERRE, KONE, (167.0, -22.2), km=60))
    st.put("southern", start=list(EFATE), at=list(GRANDE_TERRE), move="sail", via=L6[1:-1])
    conj(st)

    st.step("fiji", "Fiji and the Mana woman", "about 1000-800 BCE", """
        Voyagers also pushed east from Vanuatu into Fiji, the gateway to the Eastern Lapita province. On Moturiki, in 2002, archaeologists found the burial of a Lapita woman who lived around 800 BCE or earlier, with a large shell under her neck and another between her knees. Facial reconstruction from her skull gave features that resemble Polynesian, Fijian and Asian ancestry without matching any single group, a hint of the mixed origins of the Lapita people.""",
            date=when(-1000, end=(-800,)), camera={"center": [178.0, -17.5], "zoom": 6.0},
            entities=[ent(*FJ, role="Eastern Lapita province")])
    st.state("route", line=chain(L1, L1B, L2, L3, L4, L5, L6))
    st.state("route-east", active=True, line=chain(L7))
    st.state("moturiki", active=True)
    st.state("fiji-area", active=True, area=hull(MOTURIKI, VANUA_LEVU, (177.4, -17.8), km=70))
    st.hide("southern")
    st.put("voyagers", start=list(EFATE), at=list(MOTURIKI), move="sail", via=L7[1:-1])
    conj(st)

    st.step("tonga", "Tonga: the oldest site in Polynesia", "about 1000-900 BCE", """
        The earliest archaeological site in Polynesia lies in Tonga, with Lapita pottery and the full kit of tools, ornaments and food animals seen in Fiji around the same time. Niuatoputapu and Tongatapu are the sites most often named. Ancient DNA from Tongan skeletons matches the Vanuatu Lapita ancestry.""",
            date=when(-1000, end=(-900,)), camera={"center": [-177.0, -18.0], "zoom": 5.5},
            entities=[ent(*TO, role="first site in Polynesia")])
    st.state("route-east", line=chain(L7, L8))
    st.state("tonga-area", active=True, area=hull(TONGATAPU, NIUATOPUTAPU, km=80))
    st.put("voyagers", start=list(MOTURIKI), at=list(TONGATAPU), move="sail", via=L8[1:-1])
    conj(st)

    st.step("samoa", "Samoa at the eastern edge", "about 1000-800 BCE", """
        The easternmost Lapita find is Mulifanua on Upolu, Samoa, where two adzes of Lapita type and dated material suggest a settlement around 1000 BCE. With Samoa the Lapita world stretches from Mussau to Upolu, a span the source calls very large. Beyond this the sea gaps grew wider and settlement of the central Pacific waited for later voyages, ancestors of the Polynesians, who gave up pottery altogether in eastern Polynesia.""",
            date=when(-1000, end=(-800,)), camera={"center": [-174.0, -16.0], "zoom": 5.0},
            entities=[ent(*SA, role="eastern limit"), ent("Mulifanua", "Q2270858", role="adze site")])
    st.state("route-east", line=chain(L7, L8))
    st.state("route-samoa", active=True, line=chain(L9))
    st.state("mulifanua", active=True)
    st.put("voyagers", at=list(MULIFANUA), move="sail", via=L9[1:-1], start=list(TONGATAPU))
    conj(st)

    st.step("plainware", "From dentate stamps to plain ware", "about 500 BCE to 1 CE", """
        The elaborate dentate decoration faded. In western Polynesia it gave way to plainware pottery, which shows continuity in most other aspects of the archaeological record. In Samoa plainware stops around 1 CE, and eastern Polynesians never made pottery at all. Some scholars, such as Matthew Spriggs, stress continuity between Lapita potters and later Melanesians, so Lapita is better seen as a phase of Pacific peoples than as a people who vanished.""",
            date=when(-500, end=(1,)), camera={"center": [175.0, -17.0], "zoom": 3.6},
            entities=[ent("Polynesians", "Q1042001", role="descendants"), ent("Polynesia", "Q35942", role="later spread")])
    st.state("route-east", line=chain(L7, L8))
    st.hide("southern")

    st.step("rediscovery", "Finding Lapita again", "1909-1960s", """
        Modern knowledge of the culture is recent. In 1909 the missionary Otto Meyer found decorated sherds exposed by a storm on Watom. In 1920 William McKern dug stamped pottery on Tongatapu, and a 1940 find on the Ile des Pins linked the two. In the 1950s Edward Winslow Gifford worked at the Koné beach, whose name gave the culture its name, and radiocarbon dating placed the finds around 2,800 to 2,450 years before the present. Jack Golson's work in the 1960s fixed the time scale.""",
            date=when(1909, end=(1960,)), camera={"center": [160.0, -12.0], "zoom": 3.4},
            entities=[ent("Edward Winslow Gifford", "Q5345957", role="excavated Kone"), ent("Roger Green", "Q7358050", role="archaeologist")])
    st.state("route", line=chain(L1, L1B, L2, L3, L4, L5, L6))
    st.state("route-east", line=chain(L7, L8))
    st.hide("voyagers")

    features = [
        city("bismarck-site", NEW_BRITAIN, "New Britain", name="New Britain", qid="Q59771", kind="site"),
        site("mussau-site", MUSSAU, "Mussau (Talepakemalai)", "Mussau", None),
        site("watom-site", WATOM, "Watom, sherds found 1909", "Watom", None),
        site("reefs-site", REEFS, "Nenumbo, Reef Islands", "Nenumbo", None),
        site("teouma", TEOUMA, "Teouma cemetery", "Teouma", "Q7701210"),
        site("kone", KONE, "Koné beach, type site", "Koné", None),
        site("moturiki", MOTURIKI, "Moturiki, Mana burial", "Moturiki", "Q2189562"),
        site("mulifanua", MULIFANUA, "Mulifanua, Samoa", "Mulifanua", "Q2270858"),
        march("route", "Lapita voyages to Remote Oceania (reconstructed)", sea_chain(L1, L1B, L2, L3, L4, L5, L6), route_kind="migration"),
        march("route-east", "Eastern branch to Fiji and Tonga (reconstructed)", sea_chain(L7, L8), route_kind="migration"),
        march("route-samoa", "Tonga to Samoa (reconstructed)", sea_chain(L9), route_kind="migration"),
        region("homeland-area", "spread", "Northern Luzon, Batanes, Taiwan", hull(TAIWAN, BATANES, LUZON_N, km=90), side="lap", conjectural=True),
        region("bismarck-area", "spread", "Bismarck Lapita cluster", hull(MUSSAU, WATOM, NEW_BRITAIN, km=90), side="lap", conjectural=True),
        region("solomons-area", "spread", "Solomons and Reef Islands", hull(SOLOMONS, REEFS, km=110), side="lap", conjectural=True),
        region("vanuatu-area", "spread", "Vanuatu", hull(EFATE, (167.2, -15.4), (168.2, -16.3), km=70), side="lap", conjectural=True),
        region("caledonia-area", "spread", "New Caledonia", hull(GRANDE_TERRE, KONE, (167.0, -22.2), km=60), side="lap", conjectural=True),
        region("fiji-area", "spread", "Fiji", hull(MOTURIKI, VANUA_LEVU, (177.4, -17.8), km=70), side="lap", conjectural=True),
        region("tonga-area", "spread", "Tonga", hull(TONGATAPU, NIUATOPUTAPU, km=80), side="lap", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="lapita-culture", kind="migration",
        entity={"name": "Lapita culture", "wikidata": "Q1021436"},
        title="The Lapita voyagers, 1600-500 BCE", date_label="c. 2000 BCE - 1 CE", year=-2000,
        period={"start": {"year": -2000}, "end": {"year": 1960}},
        camera={"center": [155.0, -10.0], "zoom": 3.2},
        intro="Between about 1600 and 500 BCE a seafaring people with a distinctive dentate-stamped pottery carried farming, domestic animals and canoe technology out of the Bismarck Archipelago and through the Solomons, Vanuatu, New Caledonia, Fiji, Tonga and Samoa. Most specialists trace them to Austronesian speakers from Taiwan and northern Luzon, who mixed to varying degrees with Papuan populations already in Near Oceania. Their villages stood on beaches and islets, and their trade carried obsidian and shell over long distances. They are the direct ancestors of Polynesians, eastern Micronesians and many Island Melanesians. The story follows the voyages as archaeologists now reconstruct them, up to the modern rediscovery of the pottery.",
        outcome="Lapita settlement reached from the Bismarcks to Samoa and became the base of Polynesian and Oceanic societies.",
        uncertainty="Every route and area here is reconstructed. The path from Taiwan and Luzon is disputed: via the Marianas, via the Philippines and eastern Indonesia, or both; DNA favours a path bypassing New Guinea. Dates are rounded approximations; the sources' dates for New Caledonia and the northern settlements conflict. Mussau, Watom, Nenumbo, Koné and Tongatapu are placed at the island or coast, not from a surveyed point. The grouping of voyagers into one unit is a device.",
        legend=[{"swatch": "#0e7490", "label": "Voyage route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Lapita area (reconstructed)", "style": "fill"}],
        sources=[{"title": "Lapita culture - Wikipedia", "url": "https://en.wikipedia.org/wiki/Lapita_culture", "kind": "web"}],
        sides=[{"id": "lap", "name": "Lapita voyagers", "color": "#0e7490"}],
        units=[{"id": "voyagers", "side": "lap", "kind": "group", "label": "Lapita voyagers"},
               {"id": "southern", "side": "lap", "kind": "group", "label": "Southern party"}],
        features=features,
    )
