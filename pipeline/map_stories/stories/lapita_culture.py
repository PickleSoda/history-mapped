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
REEFS = (166.17, -10.25)       # Reef Islands (P625 of the group); Nenumbo not surveyed
SOLOMONS = (159.8, -9.47)
EFATE = (168.41667, -17.66667)
TEOUMA = (168.3862, -17.7856)
GRANDE_TERRE = (165.49, -21.41)
KONE = (164.799, -21.103)     # P625 of Lapita culture (the type site)
MOTURIKI = (178.75, -17.75)
FIJI = (178.0, -18.0)
VANUA_LEVU = (179.2, -16.6)
NIUATOPUTAPU = (-173.8, -15.95)   # approximate
TONGATAPU = (-175.2, -21.15)      # approximate
MULIFANUA = (-171.98333, -13.83333)

L1 = [TAIWAN, (121.3, 21.5), BATANES, (121.5, 19.4), LUZON_N]
L1B = [LUZON_N, (128.0, 17.5), (137.0, 16.5), MARIANAS]
L2 = [MARIANAS, (146.0, 10.0), (147.0, 3.0), (148.5, 0.0), MUSSAU]
L3 = [MUSSAU, (150.0, -3.0), WATOM]
L4 = [WATOM, (152.4, -3.95), (152.55, -4.5), (152.75, -5.3), (154.6, -6.6), (156.0, -7.6), (157.5, -9.1),
      (160.2, -10.3), (161.5, -10.9), (162.8, -11.05), (164.8, -10.6), REEFS]
L5 = [REEFS, (166.5, -13.0), (168.0, -15.5), EFATE]
L6 = [EFATE, (166.8, -19.5), GRANDE_TERRE]
L7 = [EFATE, (172.5, -17.0), (177.0, -17.2), (178.2, -17.0), (178.6, -17.3), (178.85, -17.55), MOTURIKI]
L8 = [MOTURIKI, (179.5, -17.8), (-179.0, -17.5), (-177.0, -17.0), NIUATOPUTAPU, (-175.0, -19.0), TONGATAPU]
L9 = [NIUATOPUTAPU, (-172.5, -14.8), MULIFANUA]




def build() -> dict:
    st = Story()
    AUS = ("Austronesian peoples", "Q861225")
    PHIL = ("Luzon", "Q125384")
    TAI = ("Taiwan", "Q22502")
    BIS = ("Bismarck Archipelago", "Q154628")
    VAN = ("Efate", "Q266594")
    FJ = ("Moturiki", "Q2189562")
    TO = ("Tongatapu", "Q620452")
    SA = ("Samoan Islands", "Q162126")

    st.step("homeland", "Pottery makers of Taiwan and Luzon", "about 2000 BCE", """
        The story begins in Taiwan and the northern Philippines. Austronesian farmers had spread out of Taiwan over the preceding millennia, and the pigs, dogs, chickens, crops and outrigger canoes the Lapita later carried are Southeast Asian in origin. Red-slipped and stamped pottery associated with the Austronesian migrations is first documented outside Taiwan around 2000 to 1800 BCE, at sites in the Batanes and the Cagayan Valley of northern Luzon, and Lapita pottery resembles the pottery of Nagsabaran in northern Luzon more closely than any other. The dates for this stage are loose approximations, not measured moments.""",
            date=when(-2000), camera={"center": [123.0, 20.0], "zoom": 5.0},
            entities=[ent(*AUS, role="ancestral population"), ent(*PHIL, role="source region"), ent(*TAI, role="deep origin")])
    st.state("route", active=True, line=chain(L1))
    st.state("homeland-area", active=True, area=hull(TAIWAN, BATANES, LUZON_N, km=90))
    st.put("voyagers", start=list(TAIWAN), at=list(LUZON_N), move="migrate", via=L1[1:-1])
    conj(st)

    st.step("marianas", "Across the sea to the Marianas", "about 1500-1400 BCE", """
        In 2011 Peter Bellwood proposed that the first Malayo-Polynesian speakers to enter Oceania sailed east from the northern Philippines to the Mariana Islands, then south to the Bismarcks. Migrants from the Philippines first settled the Marianas around 1500 to 1400 BCE; Hung and colleagues argued for a deliberate voyage from eastern Luzon, which would have been the longest sea crossing made by that time. A 2020 study points to the same Austronesian source population in the Philippines for early Marianas settlers and early Lapita people in Vanuatu and Tonga, and the absence of Papuan admixture in their remains suggests that the voyagers bypassed eastern Indonesia and New Guinea; its authors put the Marianas colonists about 150 years ahead of the Lapita people. An older view sends the settlers through eastern Indonesia, and Bellwood allowed that both routes may have been used.""",
            date=when(-1500, end=(-1400,)), camera={"center": [135.0, 14.0], "zoom": 4.0},
            entities=[ent("Mariana Islands", "Q153732", role="stepping stone")])
    st.state("route", line=chain(L1, L1B))
    st.put("voyagers", at=list(MARIANAS), move="sail", via=L1B[1:-1])
    conj(st)

    st.step("bismarck", "Lapita appears in the Bismarcks", "about 1500 BCE", """
        Around 3,500 years ago the Lapita complex appears in the Bismarck Archipelago fully formed, with no earlier stages found there. That suggests a migrating population brought it, rather than, as Jim Allen and J. Peter White proposed in the 1980s and 1990s, that it evolved locally. The Talepakemalai site on Mussau exemplifies the earliest Lapita group in the archipelago. In Remote Oceania Lapita villages tended to stand on beaches or small offshore islets, some houses on stilts over lagoons, but New Britain also had inland settlements near obsidian sources. The newcomers met Papuan communities that had lived in western Melanesia for 30,000 to 40,000 years.""",
            date=when(-1500), camera={"center": [150.0, -3.0], "zoom": 5.5},
            entities=[ent(*BIS, role="first Lapita region")])
    st.state("route", line=chain(L1, L1B, L2, L3))
    st.state("bismarck-site", active=True)
    st.state("mussau-site", active=True)
    st.state("watom-site", active=True)
    st.state("bismarck-area", active=True, area=hull(MUSSAU, WATOM, NEW_BRITAIN, km=90))
    st.put("voyagers", at=list(WATOM), move="sail", via=L2[1:] + L3[1:-1])
    conj(st)

    st.step("triple-i", "Intrusion, innovation, integration", "about 1500-1200 BCE", """
        The orthodox account, put forward by Roger Green and Peter Bellwood, reads Lapita as the result of a three-part process: the intrusion of Austronesian settlers into Near Oceania, innovation by those settlers once in Melanesia, and integration with the people already there. The older Papuan culture seems to have given Lapita only a few crops and tools. Lapita people traded obsidian, adzes and shell across long distances, and farmed taro, yam, coconut, banana and breadfruit. Intermarriage with Papuan populations varied from place to place.""",
            date=when(-1500, end=(-1200,)), camera={"center": [152.0, -5.0], "zoom": 5.0},
            entities=[ent("Island Melanesia", "Q6083292", role="meeting ground"), ent("New Guinea", "Q40285", role="Papuan homeland"),
                      ent("Roger Green", "Q7358050", role="archaeologist, Triple-I model")])
    st.state("route", line=chain(L1, L1B, L2, L3))

    st.step("solomons", "Past the Solomons to the Reef Islands", "about 1200-800 BCE", """
        Between about 1200 and 800 BCE Lapita people began arriving from the Bismarcks in the Solomon Islands, part of the Western Lapita province, and evidence of them has been found across the archipelago and on the Santa Cruz Islands to the south-east. Linguistic and genetic evidence suggests that they leap-frogged the main Solomon Islands, already inhabited, settled first on the Santa Cruz group and only later carried their culture back to the main group. The Nenumbo site in the Reef Islands is one of the notable sites of this expansion. The dates and places of the more northerly Lapita-influenced settlements are still largely debated.""",
            date=when(-1200, end=(-800,)), camera={"center": [158.0, -8.0], "zoom": 5.0},
            entities=[ent("Santa Cruz Islands", "Q148839", role="settled first"), ent("Reef Islands", "Q1917496", role="Nenumbo site")])
    st.state("route", line=chain(L1, L1B, L2, L3, L4))
    st.state("reefs-site", active=True)
    st.state("solomons-area", active=True, area=hull(SOLOMONS, REEFS, km=110))
    st.put("voyagers", at=list(REEFS), move="sail", via=L4[1:-1], start=list(WATOM))
    conj(st)

    st.step("vanuatu", "Efate and the cemetery of Teouma", "about 1000 BCE", """
        In Vanuatu the Lapita left the oldest known cemetery in the Pacific Islands. The cemetery at Teouma on Efate, found in 2003, held 25 graves with burial jars and 36 skeletons, all without skulls. After burial the skulls had been removed and replaced with cone-shell rings, and the heads reburied; one grave held an elderly man with three skulls on his chest. Shell dating places its use near 1000 BCE. DNA from Vanuatu skeletons is among the evidence tying the Lapita to a Taiwanese and Philippine ancestry.""",
            date=when(-1000), camera={"center": [168.0, -17.0], "zoom": 6.0},
            entities=[ent(*VAN, role="Lapita settled"), ent("Teouma", "Q7701210", role="cemetery")])
    st.state("route", line=chain(L1, L1B, L2, L3, L4, L5))
    st.state("teouma", active=True)
    st.state("vanuatu-area", active=True, area=hull(EFATE, (167.2, -15.4), (168.2, -16.3), km=70))
    st.put("voyagers", at=list(EFATE), move="sail", via=L5[1:-1])
    conj(st)

    st.step("caledonia", "South to New Caledonia", "about 1000-800 BCE", """
        A second stream turned southwest from Vanuatu to Grande Terre in New Caledonia, the southernmost reach of the Lapita world. The type site that gave the culture its name lies on a beach of the Koné, or Foué, peninsula of Grande Terre. Edward Gifford and Richard Shutler excavated it in 1952, and its settlement and sherds were later dated to 800 BCE. The name itself comes from the archaeologists mishearing a word in the local Haveke language, xapeta'a, "to dig a hole".""",
            date=when(-1000, end=(-800,)), camera={"center": [166.5, -20.0], "zoom": 5.8},
            entities=[ent("Grande Terre", "Q256293", role="southern limit, type site")])
    st.state("route", line=chain(L1, L1B, L2, L3, L4, L5, L6))
    st.state("kone", active=True)
    st.state("caledonia-area", active=True, area=hull(GRANDE_TERRE, KONE, (167.0, -22.2), km=60))
    st.put("southern", start=list(EFATE), at=list(GRANDE_TERRE), move="sail", via=L6[1:-1])
    conj(st)

    st.step("fiji", "Fiji and the Mana woman", "about 1000-800 BCE", """
        Voyagers also pushed east from Vanuatu into Fiji, which with Tonga and Samoa forms the Eastern Lapita province. On Moturiki, in 2002, archaeologists found the burial of a Lapita woman who lived around 800 BCE or earlier, with a large shell under her neck and another between her knees. A computer reconstruction of her face shows features associated with Polynesian, Fijian and Asian ancestry, though she does not clearly align with any one of these groups.""",
            date=when(-1000, end=(-800,)), camera={"center": [178.0, -17.5], "zoom": 6.0},
            entities=[ent(*FJ, role="Mana burial, Fiji")])
    st.state("route", line=chain(L1, L1B, L2, L3, L4, L5, L6))
    st.state("route-east", active=True, line=chain(L7))
    st.state("moturiki", active=True)
    st.state("fiji-area", active=True, area=hull(MOTURIKI, VANUA_LEVU, (177.4, -17.8), km=70))
    st.hide("southern")
    st.put("voyagers", start=list(EFATE), at=list(MOTURIKI), move="sail", via=L7[1:-1])
    conj(st)

    st.step("tonga", "Tonga: the oldest site in Polynesia", "about 1000-900 BCE", """
        The earliest archaeological site in Polynesia is in Tonga. Other early Lapita sites there, dating back to 900 BCE, hold the typical pottery and the rest of the archaeological kit of Lapita sites in Fiji and eastern Melanesia of about that time. Thorium dating shows settlers at Nukuleka, the earliest known inhabited town, by 888 BCE, give or take eight years, though when Tonga was first settled is still debated. Named sites include Lolokoka on Niuatoputapu, and ancient DNA from a Lapita sample taken at Talasiu on Tongatapu clusters with that from Teouma in Vanuatu.""",
            date=when(-1000, end=(-900,)), camera={"center": [-177.0, -18.0], "zoom": 5.5},
            entities=[ent(*TO, role="Talasiu sample"), ent("Niuatoputapu", "Q1144842", role="Lolokoka site")])
    st.state("route-east", line=chain(L7, L8))
    st.state("tonga-area", active=True, area=hull(TONGATAPU, NIUATOPUTAPU, km=80))
    st.put("voyagers", start=list(MOTURIKI), at=list(TONGATAPU), move="sail", via=L8[1:-1])
    conj(st)

    st.step("samoa", "Samoa at the eastern edge", "about 1000-800 BCE", """
        The easternmost Lapita find is Mulifanua on Upolu, Samoa, where two adzes of Lapita type and dated material suggest a settlement around 1000 BCE. With Samoa the Lapita world covered a very large region, more than 4,000 km from coastal and island Melanesia to its eastern limit in Samoa. Fiji, Tonga and Samoa remained the furthest extent of the Austronesian expansion into Polynesia until around 700 CE, when another surge of voyaging reached the Cook Islands, Tahiti and the Marquesas.""",
            date=when(-1000, end=(-800,)), camera={"center": [-174.0, -16.0], "zoom": 5.0},
            entities=[ent(*SA, role="eastern limit"), ent("Mulifanua", "Q2270858", role="adze site")])
    st.state("route-east", line=chain(L7, L8))
    st.state("route-samoa", active=True, line=chain(L9))
    st.state("mulifanua", active=True)
    st.put("voyagers", at=list(MULIFANUA), move="sail", via=L9[1:-1], start=list(TONGATAPU))
    conj(st)

    st.step("plainware", "From dentate stamps to plain ware", "about 500 BCE to 1 CE", """
        In Western Polynesia Lapita pottery grew less decorated and simpler over time and gave way to plainware. Anita Smith finds no new kinds of evidence with it, only the loss of a minor part of the material culture, and continuity in most other aspects of the archaeological record. Plainware marks a transition to a later period, before the settlement of Eastern Polynesia, when Western Polynesians gave up pottery altogether; in Samoa it ceases abruptly around 1 CE. According to Smith, East Polynesian societies never made ceramics. Matthew Spriggs argues that the possibility of cultural continuity between Lapita potters and Melanesians deserves more consideration than it has had: in most sites styles overlap with no stratigraphic break, and pottery temper, obsidian imports and non-ceramic artefacts continue.""",
            date=when(-500, end=(1,)), camera={"center": [175.0, -17.0], "zoom": 3.6},
            entities=[ent("Polynesians", "Q1042001", role="descendants"), ent("Polynesia", "Q35942", role="later spread")])
    st.state("route-east", line=chain(L7, L8))
    st.hide("southern")

    st.step("rediscovery", "Finding Lapita again", "1909-1960s", """
        Modern knowledge of the culture is recent. In 1909 the missionary Otto Meyer found decorated sherds exposed by a storm on Watom. In 1920 William McKern dug stamped pottery on Tongatapu, and a 1940 find on the Ile des Pins linked the two. In the 1950s Edward Winslow Gifford, who had assisted McKern in 1920, led expeditions centred on the beach of the Koné peninsula, where the term Lapita was coined, and radiocarbon dating placed the finds around 2,800 to 2,450 years before the present. Jack Golson's work in the 1960s fixed the time scale.""",
            date=when(1909, end=(1960,)), camera={"center": [160.0, -12.0], "zoom": 3.4},
            entities=[ent("Edward Winslow Gifford", "Q5345957", role="excavated Kone")])
    st.state("route", line=chain(L1, L1B, L2, L3, L4, L5, L6))
    st.state("route-east", line=chain(L7, L8))
    st.hide("voyagers")

    features = [
        city("bismarck-site", NEW_BRITAIN, "New Britain", name="New Britain", qid="Q59771", kind="site"),
        site("mussau-site", MUSSAU, "Mussau (Talepakemalai)", "Mussau", "Q1589522"),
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
        uncertainty="Every route and area here is reconstructed. The path from Taiwan and Luzon is disputed: via the Marianas, via the Philippines and eastern Indonesia, or both. Ancient DNA favours a path bypassing eastern Indonesia and New Guinea; a direct voyage from the northern Philippines to the Marianas is disputed, and Winter and colleagues (2012) proposed one from Mindanao or Morotai instead. Dates differ between accounts. One puts the Lapita horizon in the Bismarcks around 3,500 years ago, with classic Lapita pottery made there from 1600 to 1200 BCE, and the Marianas colonists about 150 years earlier; another dates the first Marianas settlement to around 1500-1400 BCE and the earliest Lapita artifacts to about 1350-1300 BCE. The New Caledonian type site is dated to 800 BCE, while radiocarbon dates are also cited for Lapita settlements there 'as early as 1,110 years ago'. Tonga holds the earliest site in Polynesia, but another account has the Lapita reaching Samoa before Tonga. Teouma is described both as 25 graves with burial jars and 36 skeletons and as 26 inhumations of 36 individuals, dated near 1000 BCE or to about 3,200 to 3,000 years ago. The end of pottery is also dated differently: by about 2,800 years ago in Samoa and 2,000 years ago in Tonga, or with plainware ceasing in Samoa around 1 CE and pottery gone from Tonga by around 400 BCE. Mussau, Watom, Nenumbo and Tongatapu are placed at the island, not a surveyed site. The grouping of voyagers into one unit is a device.",
        legend=[{"swatch": "#0e7490", "label": "Voyage route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Lapita area (reconstructed)", "style": "fill"}],
        sources=[{"title": "Lapita culture - Wikipedia", "url": "https://en.wikipedia.org/wiki/Lapita_culture", "kind": "web"},
                 {"title": "Austronesian peoples - Wikipedia", "url": "https://en.wikipedia.org/wiki/Austronesian_peoples", "kind": "web"},
                 {"title": "Mariana Islands - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mariana_Islands", "kind": "web"},
                 {"title": "Solomon Islands - Wikipedia", "url": "https://en.wikipedia.org/wiki/Solomon_Islands", "kind": "web"},
                 {"title": "Teouma - Wikipedia", "url": "https://en.wikipedia.org/wiki/Teouma", "kind": "web"},
                 {"title": "Tonga - Wikipedia", "url": "https://en.wikipedia.org/wiki/Tonga", "kind": "web"}],
        sides=[{"id": "lap", "name": "Lapita voyagers", "color": "#0e7490"}],
        units=[{"id": "voyagers", "side": "lap", "kind": "group", "label": "Lapita voyagers"},
               {"id": "southern", "side": "lap", "kind": "group", "label": "Southern party"}],
        features=features,
    )
