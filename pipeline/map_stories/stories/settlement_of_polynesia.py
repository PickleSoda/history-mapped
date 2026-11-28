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
NZ_SOUTH = (170.5, -45.0)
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
L14 = [NZ_NORTH, (175.5, -41.5), NZ_SOUTH]

POLY = ("Polynesians", "Q1042001")
REGION = ("Polynesia", "Q35942")


def build() -> dict:
    st = Story()

    st.step("lapita", "Lapita pottery in the Bismarcks", "about 1400 BC",
            """Polynesian languages trace back through Island Melanesia and Island Southeast Asia to Taiwan. By about 1400 BC the Lapita people, named for their stamped pottery, appear in the Bismarck Archipelago north-east of New Guinea. They carry the ancestral Austronesian crops, yams and taro, and add breadfruit. Here the long sea road into the Pacific begins, though exactly how mixed or direct the founding population was remains disputed.""",
            date=when(-1400, end=(-1300,)), camera={"center": [140.0, -2.0], "zoom": 3.4},
            entities=[ent(*POLY, role="ancestors of the settlers"), ent("Austronesian peoples", "Q861225", role="parent language family")])
    st.state("route", active=True, line=chain(L1))
    st.state("bismarck", active=True)
    st.put("lapita", start=list(TAIWAN), at=list(BISMARCK), move="migrate", via=L1[1:-1])
    conj(st)

    st.step("vanuatu", "Down the chain to Vanuatu", "about 1300 BC",
            """Lapita voyagers push south-east along the Solomon chain to Vanuatu. The Teouma cemetery on Efate holds some of the earliest settlers known, and their skulls and 2016 genetic work suggest an origin in mainland-Asian populations rather than in New Guinea. Papuan ancestry seems to have entered the mix later. Within three or four centuries the pottery culture covers some 6,000 km from its Bismarck homeland.""",
            date=when(-1300, end=(-1100,)), camera={"center": [160.0, -10.0], "zoom": 3.8},
            entities=[ent("Vanuatu", "Q686", role="Teouma Lapita site"), ent("Island Melanesia", "Q6083292", role="staging region")])
    st.state("route", line=chain(L1, L2))
    st.state("efate", active=True)
    st.put("lapita", at=list(EFATE), move="migrate", via=L2[1:-1])
    conj(st)

    st.step("fiji", "Fiji and the western edge", "about 1100 BC",
            """Fiji is reached and becomes the western doorstep of what will turn into Polynesia. A cultural divide opens between Fiji and the islands to its east, though the Tovata confederacy of Fiji kept contact with the east alive, and many shared words are now read as later borrowing. From Fiji the open-water crossing east to Tonga and Samoa still lies ahead.""",
            date=when(-1100, end=(-1000,)), camera={"center": [175.0, -17.0], "zoom": 4.4},
            entities=[ent("Fiji", "Q712", role="first landfall in the Fijian group")])
    st.state("route", line=chain(L1, L2, L3))
    st.state("fiji", active=True)
    st.put("lapita", at=list(FIJI), move="migrate", via=L3[1:-1])
    conj(st)

    st.step("west", "Tonga and Samoa", "about 1000-900 BC",
            """Lapita sailors push east from Fiji to Tonga and Samoa. Mulifanua on Upolu, with over 4,000 pottery sherds, is radiocarbon-dated to about 1000 BC and is the oldest site yet found in Polynesia; Tonga's own sequence begins around 900 BC, as at Talasiu near Nuku'alofa. In these two island groups the distinct Polynesian language and culture take shape, and the 2016 finds there back the fast 'Express Train' model.""",
            date=when(-1000, end=(-900,)), camera={"center": [-175.0, -18.0], "zoom": 4.8},
            entities=[ent("Tonga", "Q678", role="oldest dated settlement"), ent("Samoa", "Q683", role="Mulifanua site")])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("tonga", active=True)
    st.state("samoa", active=True)
    st.state("westarea", active=True, state="new", area=hull(TONGA, UPOLU, (-176.0, -15.5), km=90))
    st.put("lapita", at=list(UPOLU), move="migrate", via=[FIJI] + L4[1:] + L5[1:-1])
    conj(st)

    st.step("pause", "The long pause", "about 900 BC to AD 1000",
            """For roughly a thousand years the frontier stands still. Western Polynesia fills and its culture grows apart from its Melanesian roots, but no one settles the vast ocean to the east. Archaeologists argue over why: climate shifts, the need for new voyaging techniques and changes in society have all been proposed. The gap is a feature of the evidence, and the dates for its end are themselves debated.""",
            date=when(-900, end=(1000,)), camera={"center": [-172.0, -16.0], "zoom": 4.0},
            entities=[ent(*REGION, role="anchor region")])
    st.hide("lapita")
    st.note(UPOLU, "About a thousand years without new islands", "event")

    st.step("central", "Cook and Society Islands", "about 1000-1150",
            """After the pause, settlers sail from Samoa to the Cook Islands and on to the Society Islands. A 2021 genomic model puts the route Samoa to Rarotonga to the Societies in the eleventh century. The wider consensus dates the first settlement of central Polynesia between 1000 and 1150. These sailings run eastward against the usual trade winds, which makes the choice of season a matter of skill as well as luck.""",
            date=when(1000, end=(1150,)), camera={"center": [-160.0, -17.0], "zoom": 4.0},
            entities=[ent("Cook Islands", "Q26988", role="Rarotonga landfall"), ent("Society Islands", "Q118920", role="central Polynesian hub")])
    st.state("route", line=chain(L5, L6, L7))
    st.state("rarotonga", active=True)
    st.state("tahiti", active=True)
    st.state("centralarea", active=True, state="new", area=hull(RAROTONGA, TAHITI, (-152.0, -22.0), km=110))
    st.put("central", start=list(UPOLU), at=list(TAHITI), move="migrate", via=L6[1:] + L7[1:-1])
    conj(st)

    st.step("tuamotus", "Tuamotus and the Marquesas", "about 1100-1200",
            """From the Societies the migration branches. In the twelfth century settlers reach the Tuamotu atolls and the western Austral Islands, and a northern branch finds the Marquesas, a high-island group on the edge of the equatorial current. Raivavae to the south is settled on another branch. The Marquesas later serve as a springboard for the longest voyages yet made.""",
            date=when(1100, end=(1200,)), camera={"center": [-143.0, -15.0], "zoom": 4.4},
            entities=[ent("Tuamotus", "Q183963", role="atolls reached"), ent("French Polynesia", "Q30971", role="present-day territory")])
    st.state("route", line=chain(L5, L6, L7, L8, L9))
    st.state("tuamotus", active=True)
    st.state("marquesas", active=True)
    st.state("centralarea", area=hull(RAROTONGA, TAHITI, NUKU_HIVA, MANGAREVA, km=110))
    st.put("central", at=list(TUAMOTUS), move="migrate", via=[(-145.0, -18.0)])
    st.put("marquesasgrp", start=list(TUAMOTUS), at=list(NUKU_HIVA), move="migrate", via=[(-141.0, -13.0)])
    conj(st)

    st.step("rapanui", "Mangareva and Rapa Nui", "about 1200",
            """The south-eastern outlier of the triangle, Rapa Nui or Easter Island, is settled around 1200 via Mangareva, according to the 2021 genomic model. It lies about 2,000 km beyond the nearest inhabited island. The crossing shows deliberate, repeatable long-distance sailing. The reconstruction depends on dates and genetics that are still being refined, so the year is approximate.""",
            date=when(1200, end=(1250,)),
            entities=[ent("Easter Island", "Q14452", role="south-eastern vertex of the triangle")])
    st.state("route", line=chain(L5, L6, L7, L8, L9, L10, L11))
    st.state("mangareva", active=True)
    st.state("rapanui", active=True)
    st.put("central", at=list(MANGAREVA), move="migrate", via=[(-138.0, -21.0)])
    st.put("rapagrp", start=list(MANGAREVA), at=list(RAPA_NUI), move="migrate", via=L11[1:-1])
    conj(st)

    st.step("hawaii", "North to Hawaii", "about 1200-1300",
            """Another voyage runs north across the equator to the Hawaiian Islands, the northern vertex of the Polynesian Triangle. The start in the Marquesas or the Society Islands is the usual reconstruction, and the date lies in the 1200–1300 window the sources give for the far corners. Hawaii is the most isolated large island group in the world, yet a distinct and numerous culture grew up there.""",
            date=when(1200, end=(1300,)),
            entities=[ent("Hawaiian Islands", "Q192626", role="northern vertex of the triangle")])
    st.state("route", line=chain(L5, L6, L7, L8, L9, L10, L11), )
    st.state("hawaiiroute", active=True, line=chain(L12))
    st.state("hawaii", active=True)
    st.state("hawaiiarea", active=True, state="new", area=hull(HAWAII, OAHU, (-159.4, 22.0), km=60))
    st.put("hawaiigrp", start=list(NUKU_HIVA), at=list(HAWAII), move="migrate", via=L12[1:-1])
    conj(st)

    st.step("aotearoa", "Aotearoa New Zealand", "about 1250-1300",
            """The last great land is reached from central Polynesia in the late thirteenth and early fourteenth centuries, in waves of canoes that settle both main islands. Studies of the Otago team suggest a founding population in the hundreds rather than a single boat. In this southwest corner of the triangle Polynesians meet a temperate land with large flightless birds, and over the centuries they become the Māori.""",
            date=when(1250, end=(1300,)),
            entities=[ent("New Zealand", "Q664", role="south-western vertex of the triangle")])
    st.state("nzroute", active=True, line=chain(L13, L14))
    st.state("auckland", active=True)
    st.state("nzarea", active=True, state="new", area=hull(NZ_NORTH, (173.0, -35.2), (175.8, -39.5), (172.5, -41.0), km=60))
    st.put("nzgrp", start=list(RAROTONGA), at=list(NZ_NORTH), move="migrate", via=L13[1:-1])
    conj(st)

    st.step("chatham", "Outliers and a link to America", "about 1300",
            """By about 1300 the triangle is complete. Settlers on the Chatham Islands, far east of New Zealand, develop into the Moriori. Sweet potato, native to the Americas, was in the Cook Islands before 1400, which the present scholarly consensus reads as evidence that Polynesians reached South America and returned around 1300. Other possible contacts are far more contested, and Thor Heyerdahl's idea of an American origin is rejected.""",
            date=when(1300), camera={"center": [-150.0, -15.0], "zoom": 2.4},
            entities=[ent(*REGION, role="the completed triangle")])
    st.state("chatham", active=True)
    st.state("nzroute", line=chain(L13, L14))
    st.put("nzgrp", at=list(NZ_SOUTH), move="migrate", via=[(175.5, -41.5)])
    conj(st)

    features = [
        march("route", "Voyages into western and eastern Polynesia (reconstructed)", sea_chain(L1 + L2[1:] + L3[1:] + L4[1:] + L5[1:] + L6[1:] + L7[1:] + L8[1:] + L9[1:] + L10[1:] + L11[1:]), route_kind="migration"),
        march("hawaiiroute", "To Hawaii (reconstructed)", sea_chain(L12), route_kind="migration"),
        march("nzroute", "To Aotearoa (reconstructed)", sea_chain(L13 + L14[1:]), route_kind="migration"),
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
    ]
    return st.doc(
        schema=3, slug="settlement-of-polynesia", kind="migration",
        entity={"name": "Polynesia", "wikidata": "Q35942"},
        title="The settlement of Polynesia, about 1400 BC to 1300 AD",
        date_label="about 1400 BC – about 1300 AD", year=-1400,
        period={"start": {"year": -1400}, "end": {"year": 1300}},
        camera={"center": [-160.0, -10.0], "zoom": 2.3},
        intro="""Polynesia was the last large part of the habitable world to be settled, and it was reached by sailing. Austronesian speakers whose language traces back to Taiwan spread through the western Pacific, and the Lapita pottery people appear in the Bismarck Archipelago about 1400 BC. They reach Fiji, Tonga and Samoa within a few centuries. Then comes a pause of about a thousand years before voyagers, from around 1000 AD, fill central Polynesia, the Marquesas, Rapa Nui, Hawaii and finally Aotearoa New Zealand between about 1200 and 1300. No ship or route is recorded; the story follows the archaeological, linguistic and genetic reconstruction, and every line on the map is an inference.""",
        outcome="By about 1300 Polynesians had settled the whole triangle between Hawaii, Rapa Nui and New Zealand, crossing thousands of kilometres of open ocean.",
        uncertainty="""All sailing routes and spread areas are reconstructed; no source traces them. The dates of the later settlements, especially of the eastern islands, are debated, and the 2021 genomic model differs somewhat from archaeological and linguistic ones. Three models (Express Train, Entangled Bank, Slow Boat) disagree about how directly the first settlers came from Taiwan and how much they mixed in Melanesia. The reasons for the long pause, the sweet-potato link to South America and island points other than those from Wikidata are all uncertain.""",
        legend=[{"swatch": "#0e7490", "label": "Voyage (reconstructed)", "style": "line"},
                {"swatch": "#fbbf24", "label": "Area settled (conjectural)", "style": "fill"}],
        sources=[{"title": "Polynesia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Polynesia", "kind": "web"}],
        sides=[{"id": "p", "name": "Polynesian settlers", "color": "#0e7490", "polity": {"name": POLY[0], "wikidata": POLY[1]}}],
        units=[{"id": "lapita", "side": "p", "kind": "group", "label": "Lapita voyagers"},
               {"id": "central", "side": "p", "kind": "group", "label": "Central Polynesian voyagers"},
               {"id": "marquesasgrp", "side": "p", "kind": "group", "label": "Marquesas settlers"},
               {"id": "rapagrp", "side": "p", "kind": "group", "label": "Rapa Nui settlers"},
               {"id": "hawaiigrp", "side": "p", "kind": "group", "label": "Hawaii settlers"},
               {"id": "nzgrp", "side": "p", "kind": "group", "label": "Aotearoa settlers"}],
        features=features,
    )
