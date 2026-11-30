"""The settlement of Polynesia, about 1400 BC to about 1300 AD — map story builder (schema 3, migration).
Sources: Wikipedia 'Polynesia' (Origins and expansion, New Zealand, Links to the Americas), read through brief and research.
Anchors: Tonga, Samoa, Fiji, Easter Island, Society Islands, Tuamotus, Hawaiian Islands, Cook Islands from the brief's P625
points; other island points are the islands' approximate centres.
Reconstructed: every sailing route and spread area (no sailing line survives; the mainstream reconstruction is used)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

TAIWAN = (121.0, 24.0)
BISMARCK = (150.5, -4.5)
EFATE = (168.2, -17.7)
FIJI = (178.0, -18.0)
TONGA = (-175.2, -21.2)
UPOLU = (-172.0, -13.9)
KERMADEC = (-177.9, -29.3)
RAROTONGA = (-159.8, -21.2)
TAHITI = (-149.4, -17.7)
TUAMOTUS = (-141.76, -18.75)
NUKU_HIVA = (-140.1, -8.9)
MANGAREVA = (-135.0, -23.1)
RAPA_NUI = (-109.35, -27.12)
HAWAII = (-155.5, 19.6)
OAHU = (-157.9, 21.4)
NZ_NORTH = (174.8, -36.8)
NZ_SOUTH_ISLAND = [(172.7, -40.8), (173.95, -41.5), (172.6, -43.5), (170.5, -45.9), (168.35, -46.4), (167.7, -45.4), (171.2, -42.45)]
NZ_EAST_COAST = (172.75, -43.35)
CHATHAM = (-176.5, -44.0)

L1 = [TAIWAN, (127.0, 12.0), (140.0, 0.0), BISMARCK]
L2 = [BISMARCK, (160.0, -9.0), EFATE]
L3 = [EFATE, (173.0, -18.0), FIJI]
L4 = [FIJI, (-179.0, -19.5), TONGA]
L5 = [TONGA, (-174.0, -17.0), UPOLU]
L6 = [UPOLU, (-166.0, -17.0), RAROTONGA]
L7 = [RAROTONGA, (-155.0, -19.0), TAHITI]
L8 = [TAHITI, (-145.0, -18.0), TUAMOTUS]
L9 = [TUAMOTUS, (-141.0, -13.0), NUKU_HIVA]
L10 = [TUAMOTUS, MANGAREVA]
L11 = [MANGAREVA, (-122.0, -25.5), RAPA_NUI]
L12 = [NUKU_HIVA, (-148.0, 2.0), (-153.0, 12.0), HAWAII]
L13 = [RAROTONGA, (-170.0, -26.0), (-178.5, -29.0), (176.0, -33.0), NZ_NORTH]

POLY = ("Polynesians", "Q1042001")
REGION = ("Polynesia", "Q35942")


def build() -> dict:
    st = Story()

    st.step("lapita", "Lapita pottery in the Bismarcks", "about 1400 BC",
            """Polynesian languages trace back through Island Melanesia and Island Southeast Asia to Taiwan. By about 1400 BC the Lapita people, named for their stamped pottery, appear in the Bismarck Archipelago north-east of New Guinea. They carry the ancestral Austronesian crops, yams and taro, and add breadfruit. Here the long sea road into the Pacific begins, though exactly how mixed or direct the founding population was remains disputed.""",
            date=when(-1400, end=(-1300,)), camera={"center": [140.0, -2.0], "zoom": 3.4},
            entities=[ent("Lapita culture", "Q1021436", role="direct ancestors of the Polynesians"), ent(*POLY, role="descendants of the Lapita people"), ent("Austronesian peoples", "Q861225", role="wider Austronesian group")])
    st.state("route", active=True, line=chain(L1))
    st.state("bismarck", active=True)
    st.put("lapita", start=list(TAIWAN), at=list(BISMARCK), move="migrate", via=L1[1:-1])
    conj(st)

    st.step("vanuatu", "Down the chain to Vanuatu", "about 1200 BC",
            """Lapita voyagers push south-east into the Solomon Islands and on to Vanuatu; pottery in Lapita style from after 1200 BC is found in the Solomons, Vanuatu and New Caledonia. Teouma on Efate holds the oldest known cemetery in the Pacific Islands. DNA taken in 2016 from three women buried there is closest to peoples of Taiwan and the northern Philippines and shares little with modern Papuans, and the skulls have affinities to mainland Asian populations rather than Papuan ones. Papuan ancestry seems to have entered the mix later. Within three or four centuries, between 1300 and 900 BC, the pottery culture spreads some 6,000 km east of the Bismarck Archipelago, as far as Fiji, Tonga and Samoa.""",
            date=when(-1200, end=(-1000,)), camera={"center": [160.0, -10.0], "zoom": 3.8},
            entities=[ent("Teouma", "Q7701210", role="Lapita cemetery on Efate"), ent("Island Melanesia", "Q6083292", role="region the Lapita settled")])
    st.state("route", line=chain(L1, L2))
    st.state("efate", active=True)
    st.put("lapita", at=list(EFATE), move="migrate", via=L2[1:-1])
    conj(st)

    st.step("fiji", "Fiji and the western edge", "about 1000 BC",
            """Lapita pottery reaches Fiji about 1000 BC, and Fiji becomes the western doorstep of what will turn into Polynesia. A cultural divide opens between Fiji and the islands to its east; contacts ran especially through the Tovata confederacy of Fiji, and many shared Fijian and Polynesian words are now read as later borrowing. From Fiji the open-water crossing east to Tonga and Samoa still lies ahead.""",
            date=when(-1000), camera={"center": [175.0, -17.0], "zoom": 4.4},
            entities=[ent("Viti Levu", "Q208198", role="largest island of Fiji")])
    st.state("route", line=chain(L1, L2, L3))
    st.state("fiji", active=True)
    st.put("lapita", at=list(FIJI), move="migrate", via=L3[1:-1])
    conj(st)

    st.step("west", "Tonga and Samoa", "about 1000-900 BC",
            """Lapita sailors push east from Fiji to Tonga and Samoa. Mulifanua on Upolu, the easternmost Lapita site yet found, with over 4,000 pottery sherds, is radiocarbon-dated to about 1000 BC; a 2010 study puts the start of Tonga's archaeological sequence at 900 BC. In these two island groups the distinct Polynesian language and culture take shape. Research published in 2016 on the Talasiu site near Nuku'alofa and on Teouma backs the 'Express Train' model, with the qualification that the migration bypassed New Guinea and Island Melanesia.""",
            date=when(-1000, end=(-900,)), camera={"center": [-175.0, -18.0], "zoom": 4.8},
            entities=[ent("Tongatapu", "Q620452", role="Talasiu Lapita site"), ent("Samoan Islands", "Q162126", role="Mulifanua site on Upolu")])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("tonga", active=True)
    st.state("samoa", active=True)
    st.state("westarea", active=True, state="new", area=hull(TONGA, UPOLU, (-176.0, -15.5), km=90))
    st.put("lapita", at=list(UPOLU), move="migrate", via=[FIJI] + L4[1:] + L5[1:-1])
    conj(st)

    st.step("pause", "The long pause", "about 900 BC to AD 1000",
            """For roughly a thousand years the frontier stands still at Fiji, Tonga and Samoa, and no one settles the vast ocean to the east. In these islands the Lapita people lose the craft of pottery, for reasons unknown. Archaeologists argue over why the voyaging stopped: climate shifts, the need for new voyaging techniques and cultural shifts have all been proposed. The length of the gap and the dates for its end are themselves debated.""",
            date=when(-900, end=(1000,)), camera={"center": [-172.0, -16.0], "zoom": 4.0},
            entities=[ent(*REGION, role="anchor region")])
    st.hide("lapita")
    st.note(UPOLU, "About a thousand years without new islands", "event")

    st.step("central", "Cook and Society Islands", "about 1000-1150",
            """After the pause, settlers sail east into central Polynesia. A 2021 genomic model traces the route from Samoa to Rarotonga in the Cook Islands and on to the Society Islands in the eleventh century; the wider consensus dates the first settlement of central Polynesia between 1000 and 1150. Navigators found their way by the stars, swells, winds, clouds and the flight of birds, knowledge passed down orally from navigator to apprentice.""",
            date=when(1000, end=(1150,)), camera={"center": [-160.0, -17.0], "zoom": 4.0},
            entities=[ent("Rarotonga", "Q471793", role="Cook Islands landfall in the 2021 model"), ent("Society Islands", "Q118920", role="central Polynesian hub")])
    st.state("route", line=chain(L5, L6, L7))
    st.state("rarotonga", active=True)
    st.state("tahiti", active=True)
    st.state("centralarea", active=True, state="new", area=hull(RAROTONGA, TAHITI, (-152.0, -22.0), km=110))
    st.put("central", start=list(UPOLU), at=list(TAHITI), move="migrate", via=L6[1:] + L7[1:-1])
    conj(st)

    st.step("tuamotus", "Tuamotus and the Marquesas", "about 1100-1200",
            """In the 2021 genomic model the migration reaches the western Austral Islands and the Tuamotu atolls in the twelfth century and then branches: north to the Marquesas, a group of volcanic islands, south to Raivavae, and east towards Rapa Nui. The Marquesas are one of the suggested starting points for the voyages to both Hawaii and Rapa Nui.""",
            date=when(1100, end=(1200,)), camera={"center": [-143.0, -15.0], "zoom": 4.4},
            entities=[ent("Tuamotus", "Q183963", role="atolls reached"), ent("Austral Islands", "Q930426", role="western Austral Islands reached"), ent("Marquesas Islands", "Q172697", role="northern branch")])
    st.state("route", line=chain(L5, L6, L7, L8, L9))
    st.state("tuamotus", active=True)
    st.state("marquesas", active=True)
    st.state("centralarea", area=hull(RAROTONGA, TAHITI, NUKU_HIVA, MANGAREVA, km=110))
    st.put("central", at=list(TUAMOTUS), move="migrate", via=[(-145.0, -18.0)])
    st.put("marquesasgrp", start=list(TUAMOTUS), at=list(NUKU_HIVA), move="migrate", via=[(-141.0, -13.0)])
    conj(st)

    st.step("rapanui", "Mangareva and Rapa Nui", "about 1200",
            """The south-eastern corner of the triangle, Rapa Nui or Easter Island, is settled around 1200 via Mangareva, according to the 2021 genomic model; radiocarbon dates from the earliest layers at Anakena also point to about 1200. The nearest inhabited land today, Pitcairn Island, lies 2,075 km away. In 1999 reconstructed Polynesian boats reached the island from Mangareva in seventeen and a half days. The reconstruction depends on dates and genetics that are still being refined, so the year is approximate.""",
            date=when(1200, end=(1250,)),
            entities=[ent("Easter Island", "Q14452", role="south-eastern vertex of the triangle")])
    st.state("route", line=chain(L5, L6, L7, L8, L9, L10, L11))
    st.state("mangareva", active=True)
    st.state("rapanui", active=True)
    st.put("central", at=list(MANGAREVA), move="migrate", via=[(-138.0, -21.0)])
    st.put("rapagrp", start=list(MANGAREVA), at=list(RAPA_NUI), move="migrate", via=L11[1:-1])
    conj(st)

    st.step("hawaii", "North to Hawaii", "about 1200-1300",
            """Another voyage runs north across the equator to the Hawaiian Islands, the northern vertex of the Polynesian Triangle. The first settlers are thought to have come from Tahiti in the Society Islands or from the Marquesas. Hawaii is widely grouped with the far corners settled between 1200 and 1300, though the date of its first settlement is much debated. The islands lie about 3,000 km from the nearest continent.""",
            date=when(1200, end=(1300,)),
            entities=[ent("Hawaiian Islands", "Q192626", role="northern vertex of the triangle")])
    st.state("route", line=chain(L5, L6, L7, L8, L9, L10, L11), )
    st.state("hawaiiroute", active=True, line=chain(L12))
    st.state("hawaii", active=True)
    st.state("hawaiiarea", active=True, state="new", area=hull(HAWAII, OAHU, (-159.4, 22.0), km=60))
    st.put("hawaiigrp", start=list(NUKU_HIVA), at=list(HAWAII), move="migrate", via=L12[1:-1])
    conj(st)

    st.step("aotearoa", "Aotearoa New Zealand", "about 1250-1300",
            """Aotearoa New Zealand, the last large habitable land to be settled by humans, is reached by East Polynesians. Mitochondrial DNA among Māori points to a first settlement between 1250 and 1300, and canoes arrive in waves from the late thirteenth and early fourteenth centuries, settling both main islands; Māori tradition has the migration canoes pass through Rarotonga on the way. Professor Matisoo-Smith of the Otago study puts the founding Māori population in the hundreds, much larger than previously thought. The settlers meet a temperate land whose forests were dominated by birds, some of them flightless, and over the centuries they become the Māori.""",
            date=when(1250, end=(1300,)),
            entities=[ent("North Island", "Q118863", role="main island settled"), ent("South Island", "Q120755", role="main island settled")])
    st.state("nzroute", active=True, line=chain(L13))
    st.state("auckland", active=True)
    st.state("nzarea", active=True, state="new", area=hull(NZ_NORTH, (173.0, -35.2), (175.8, -39.5), (172.5, -41.0), km=60))
    st.state("nzsouth", active=True, state="new", area=hull(*NZ_SOUTH_ISLAND, km=40))
    st.put("nzgrp", start=list(RAROTONGA), at=list(NZ_NORTH), move="migrate", via=L13[1:-1])
    conj(st)

    st.step("chatham", "Outliers and a link to America", "about 1300",
            """By about 1300 the triangle is complete. Settlers on the Chatham Islands, far east of New Zealand, develop into the Moriori. Sweet potato, native to the Americas, was in the Cook Islands before 1400, which the present scholarly consensus reads as evidence that Polynesians reached South America and returned around 1300. Other suggested evidence of contact, such as chickens, coconuts and bottle gourds, varies in plausibility, and whether Polynesians reached the Americas, and how much such contact left behind, remains highly contentious among anthropologists. Thor Heyerdahl's idea of an American origin has not been accepted by scientists.""",
            date=when(1300), camera={"center": [-150.0, -15.0], "zoom": 2.4},
            entities=[ent(*REGION, role="the completed triangle"), ent("Chatham Islands", "Q115459", role="settled from New Zealand")])
    st.state("chatham", active=True)
    st.state("nzroute", line=chain(L13))
    st.put("chathamgrp", start=list(NZ_EAST_COAST), at=list(CHATHAM), move="migrate", via=[(178.5, -43.7)])
    conj(st)

    features = [
        march("route", "Voyages into western and eastern Polynesia (reconstructed)", sea_chain(L1 + L2[1:] + L3[1:] + L4[1:] + L5[1:] + L6[1:] + L7[1:] + L8[1:] + L9[1:] + L10[1:] + L11[1:]), route_kind="migration"),
        march("hawaiiroute", "To Hawaii (reconstructed)", sea_chain(L12), route_kind="migration"),
        march("nzroute", "To Aotearoa (reconstructed)", sea_chain(L13), route_kind="migration"),
        city("bismarck", BISMARCK, "Bismarck Archipelago", name="Bismarck Archipelago", kind="site"),
        city("efate", EFATE, "Efate (Teouma)", name="Efate", kind="site"),
        city("fiji", FIJI, "Fiji", name="Fiji", kind="site"),
        city("tonga", TONGA, "Tongatapu", name="Tongatapu", kind="site"),
        city("samoa", UPOLU, "Upolu (Mulifanua)", name="Upolu", kind="site"),
        city("rarotonga", RAROTONGA, "Rarotonga", name="Rarotonga", kind="site"),
        city("tahiti", TAHITI, "Society Islands", name="Tahiti", kind="site"),
        city("tuamotus", TUAMOTUS, "Tuamotus", name="Tuamotus", kind="site"),
        city("marquesas", NUKU_HIVA, "Marquesas", name="Marquesas Islands", kind="site"),
        city("mangareva", MANGAREVA, "Mangareva", name="Mangareva", kind="site"),
        city("rapanui", RAPA_NUI, "Rapa Nui", name="Easter Island", qid="Q14452", kind="site"),
        city("hawaii", HAWAII, "Hawaii", name="Hawaiian Islands", qid="Q192626", kind="site"),
        city("auckland", NZ_NORTH, "Aotearoa", name="New Zealand", kind="site"),
        city("chatham", CHATHAM, "Chatham Islands", name="Chatham Islands", kind="site"),
        region("westarea", "spread", "Western Polynesia, about 900 BC", hull(TONGA, UPOLU, km=90), side="p", conjectural=True),
        region("centralarea", "spread", "Central Polynesia, 1000-1200", hull(RAROTONGA, TAHITI, km=110), side="p", conjectural=True),
        region("hawaiiarea", "spread", "Hawaiian Islands", hull(HAWAII, OAHU, km=60), side="p", conjectural=True),
        region("nzarea", "spread", "Settled New Zealand", hull(NZ_NORTH, (175.8, -39.5), km=60), side="p", conjectural=True),
        region("nzsouth", "spread", "Settled New Zealand", hull(*NZ_SOUTH_ISLAND, km=40), side="p", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="settlement-of-polynesia", kind="migration",
        entity={"name": "Polynesia", "wikidata": "Q35942"},
        title="The settlement of Polynesia, about 1400 BC to 1300 AD",
        date_label="about 1400 BC – about 1300 AD", year=-1400,
        period={"start": {"year": -1400}, "end": {"year": 1300}},
        camera={"center": [-160.0, -10.0], "zoom": 2.3},
        intro="""Polynesia was settled by sea, by voyagers whose canoes reached the most remote corners of the Pacific, and its south-western corner, New Zealand, was the last large habitable land to be settled by humans. Austronesian speakers whose languages trace back to Taiwan spread into Island Southeast Asia, and the Lapita pottery people appear in the Bismarck Archipelago about 1400 BC. They reach Fiji, Tonga and Samoa within a few centuries. Then comes a pause of about a thousand years before voyagers settle central Polynesia, including the Marquesas, between about 1000 and 1150, and the far corners, Rapa Nui, Hawaii and finally Aotearoa New Zealand, between about 1200 and 1300. No ship or route is recorded; the story follows the archaeological, linguistic and genetic reconstruction, and every route is an inference.""",
        outcome="By about 1300 Polynesians had settled the whole triangle between Hawaii, Rapa Nui and New Zealand, crossing thousands of kilometres of open ocean.",
        uncertainty="""All routes and spread areas are reconstructed. Three models (Express Train, Entangled Bank, Slow Boat) disagree about how directly the first settlers came from Taiwan and how much they mixed in Melanesia. The Lapita are dated from roughly 1400 BC in one account and around 1500 BC in another. Polynesia's oldest site is given as Mulifanua on Upolu (about 1000 BC, or around 1050 BC) or as a site in Tonga. One chronology has a pause of roughly 1,000 years and the far corners settled between 1200 and 1300; another has a pause of about 1,500 years, voyaging resuming around AD 700, and Hawaii reached by 900, Rapa Nui by 1000 and New Zealand by 1200. Archaeology puts the Marquesas in the 10th century, and the Cook Islands are thought to have been settled around 1000 from Tahiti, against the 2021 model's direction. Hawaii: Kirch's textbooks gave about 300, his later estimates as late as 600; recent surveys of carbon dates give 940–1130. Rapa Nui: estimates range from 400 to 1300; many researchers cited about 800, a 2007 study about 1200. New Zealand: mitochondrial DNA suggests 1250–1300, but no human remains, artefacts or structures can be reliably dated before the Kaharoa eruption of about 1314; settlers are believed to have arrived in waves between about 1280 and 1350. The Moriori came from mainland New Zealand by 1500, possibly around the mid-15th century, likely with earlier arrivals from East Polynesia; the Moriori Claims Settlement Act puts their arrival between 1000 and 1400.""",
        legend=[{"swatch": "#0e7490", "label": "Voyage (reconstructed)", "style": "line"},
                {"swatch": "#fbbf24", "label": "Area settled (conjectural)", "style": "fill"}],
        sources=[{"title": "Polynesia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Polynesia", "kind": "web"},
                 {"title": "Polynesians — Wikipedia", "url": "https://en.wikipedia.org/wiki/Polynesians", "kind": "web"},
                 {"title": "Lapita culture — Wikipedia", "url": "https://en.wikipedia.org/wiki/Lapita_culture", "kind": "web"},
                 {"title": "Teouma — Wikipedia", "url": "https://en.wikipedia.org/wiki/Teouma", "kind": "web"},
                 {"title": "Easter Island — Wikipedia", "url": "https://en.wikipedia.org/wiki/Easter_Island", "kind": "web"},
                 {"title": "Hawaiian Islands — Wikipedia", "url": "https://en.wikipedia.org/wiki/Hawaiian_Islands", "kind": "web"},
                 {"title": "New Zealand — Wikipedia", "url": "https://en.wikipedia.org/wiki/New_Zealand", "kind": "web"},
                 {"title": "Moriori — Wikipedia", "url": "https://en.wikipedia.org/wiki/Moriori", "kind": "web"}],
        sides=[{"id": "p", "name": "Polynesian settlers", "color": "#0e7490", "polity": {"name": POLY[0], "wikidata": POLY[1]}}],
        units=[{"id": "lapita", "side": "p", "kind": "group", "label": "Lapita voyagers"},
               {"id": "central", "side": "p", "kind": "group", "label": "Central Polynesian voyagers"},
               {"id": "marquesasgrp", "side": "p", "kind": "group", "label": "Marquesas settlers"},
               {"id": "rapagrp", "side": "p", "kind": "group", "label": "Rapa Nui settlers"},
               {"id": "hawaiigrp", "side": "p", "kind": "group", "label": "Hawaii settlers"},
               {"id": "nzgrp", "side": "p", "kind": "group", "label": "Aotearoa settlers"},
               {"id": "chathamgrp", "side": "p", "kind": "group", "label": "Chatham settlers"}],
        features=features,
    )
