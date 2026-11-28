"""Thule expansion from Alaska to Greenland, 1000-1500 - map story builder (schema 3, migration).
Sources: Wikipedia 'Thule people' (History, Genetics sections), read through brief/research.
Anchors: Utqiagvik, Point Hope, Cape Prince of Wales, Resolute, Cambridge Bay, Cape Dorset, Nuuk (OSM/Wikidata points),
Comer's Midden and Qilakitsoq (P625). Reconstructed: every route and region (waypoints follow coasts the article names;
no dated path is traced by the sources). The 'Second Expansion' south is only sketched in the text."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

PWALES = (-168.09, 65.60)
DIOMEDE = (-168.93, 65.75)
STLAW = (-170.04, 63.36)
PHOPE = (-166.74, 68.35)
UTQ = (-156.79, 71.29)
BARTER = (-143.66, 70.11)
MACK = (-134.0, 69.3)
CPARRY = (-124.7, 70.2)
CORON = (-112.34, 68.16)
CAMBR = (-105.06, 69.12)
RESOLUTE = (-94.84, 74.70)
IGLOOLIK = (-81.8, 69.4)
CDORSET = (-76.54, 64.23)
UNGAVA = (-68.0, 59.0)
JONES = (-83.0, 76.3)
ELLES = (-77.5, 78.5)
SMITH = (-74.0, 78.0)
COMER = (-68.83, 76.57)
QILAK = (-52.18, 70.61)
NUUK = (-51.74, 64.18)

LEG1 = [PWALES, PHOPE, UTQ]
LEG2 = [UTQ, BARTER, MACK, CPARRY, CORON, CAMBR]
LEG3 = [CAMBR, (-100.0, 70.0), (-96.5, 72.5), RESOLUTE]
LEG4 = [RESOLUTE, (-88.0, 74.8), (-85.0, 76.0), JONES, ELLES, SMITH, COMER]
LEG5 = [COMER, (-62.0, 76.0), (-58.0, 74.0), (-55.0, 72.0), QILAK, (-53.5, 67.5), NUUK]
LEG6 = [CAMBR, (-95.0, 68.5), IGLOOLIK, (-80.0, 66.5), CDORSET, (-71.0, 61.5), UNGAVA]

DORSET = ("Dorset culture", "Q603749")
BIRNIRK = ("Birnirk culture", "Q4916900")
OBS = ("Old Bering Sea culture", "Q20712223")
THULE = ("Thule people", "Q72813")
INUIT = ("Inuit", "Q189975")
NORSE = ("Norse Greenland", "Q16488964")
LIA = ("Little Ice Age", "Q190530")


def build() -> dict:
    st = Story()

    st.step("alaska", "Whalers of the Alaskan coast", "About 1000", """By around 1000 CE the people who would be called Thule were living along the coasts of northern and western Alaska. They were heirs of the Birnirk hunters of the north coast and of the older Old Bering Sea and Punuk peoples of the Bering Strait islands, and they lived by sea mammals: seal, walrus and, above all, bowhead whales taken from skin boats. They had kayaks, large umiaks, sledges and the toolkit of ground slate. Their winter houses were dug into the ground and held up with whale jaws and ribs.""",
            date=when(1000), camera={"center": [-160.0, 68.5], "zoom": 4.4},
            entities=[ent(*THULE, role="the people in question", show=False), ent(*BIRNIRK, role="north-coast ancestors"),
                      ent(*OBS, role="Bering Strait predecessors")])
    st.state("alaska-area", active=True)
    st.state("route", active=True, line=chain(LEG1))
    st.put("thule-w", start=list(PWALES), at=list(UTQ), move="migrate", via=LEG1[1:-1])
    conj(st)

    st.step("punuk", "Punuk islands and the strait", "About 1000 to 1100", """Across the strait the Punuk stage, a development of Old Bering Sea life, held the Diomede and St. Lawrence islands and the Chukchi shore. Punuk villages were larger and more numerous, whaling mattered more, and bone armour and the reinforced bow appeared, along with iron-tipped engraving tools. The article treats these island peoples and the Birnirk people of the Alaskan coast as strands of one sequence; genetic work points to the Birnirk of north-west Alaska as the closest ancestors of the Thule.""",
            date=when(1000, end=(1100,)), camera={"center": [-163.0, 68.0], "zoom": 4.2},
            entities=[ent(*OBS, role="ancestral tradition"), ent(*BIRNIRK, role="direct ancestors")])
    st.state("punuk-area", active=True)
    st.state("diomede", active=True)
    st.state("stlaw", active=True)

    st.step("why", "Warm seas and open water", "900 to 1200", """Scholars offer several reasons for leaving the strait. One model ties the move to the warm spell of 900 to 1200, which opened the sea along the north Alaskan coast for longer each summer and drew bowhead whales into the Beaufort Sea and east among the Arctic islands. Thule families may have followed the whales. Others suggest fighting in Alaska, or a search for iron, as motives. None of these is settled, and the people of the day left no record of their reasons.""",
            date=when(1000, end=(1200,)), camera={"center": [-150.0, 70.5], "zoom": 4.6},
            entities=[ent(*THULE, show=False)])
    st.state("route", line=chain(LEG1, LEG2[:3]))
    st.put("thule-w", at=list(BARTER), move="migrate", via=[list(UTQ)])
    st.state("utq", active=True)
    conj(st)

    st.step("beaufort", "Along the Beaufort Sea", "About 1100", """Around the start of the second millennium the first groups moved east along the Arctic coast of Alaska and onto the Canadian mainland. They carried dog sleds, umiaks and kayaks, which let them range farther after whales and seals and haul heavier loads. Western groups stayed on the northern and western Alaskan coasts, while the eastward movers pressed past the Mackenzie delta. The pace of this advance, and whether it came as one wave or many, cannot be read from the archaeology.""",
            date=when(1100), camera={"center": [-125.0, 69.5], "zoom": 4.4},
            entities=[ent(*THULE, show=False), ent(*DORSET, role="earlier occupants of the east")])
    st.state("route", line=chain(LEG1, LEG2))
    st.put("thule-e", start=list(UTQ), at=list(CORON), move="migrate", via=LEG2[1:-1])
    st.hide("thule-w")
    conj(st)
    st.state("dorset-area", active=True)

    st.step("central", "Into the central Arctic", "1100 to 1200", """The eastern movers reached the Coronation Gulf and Victoria Island region and then the channels leading to the Arctic archipelago. In the east they had met the Dorset, who held the central and eastern Canadian Arctic before 1000. Evidence that the two peoples actually met is scarce, and how the Dorset gave way is still poorly understood; what the sources do show is that within a few centuries Dorset culture had gone entirely.""",
            date=when(1100, end=(1200,)), camera={"center": [-100.0, 71.0], "zoom": 3.8},
            entities=[ent(*DORSET, role="displaced"), ent(*THULE, show=False)])
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.put("thule-e", at=list(RESOLUTE), move="migrate", via=LEG3[1:-1])
    st.state("cambridge", active=True)
    st.state("resolute", active=True)
    conj(st)

    st.step("high", "Ellesmere and the High Arctic", "About 1200", """By the thirteenth century Thule groups had gone along the Parry Channel and Smith Sound route and across Ellesmere Island. At the time the warm sea let bowhead whales and umiak hunters work channels that later froze. From Ellesmere the short crossing of the sound toward north-west Greenland could be made over ice or water. The Thule Comer's Midden site on that Greenland shore later gave the whole tradition its name.""",
            date=when(1200), camera={"center": [-82.0, 76.5], "zoom": 4.6},
            entities=[ent(*THULE, show=False)])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4))
    st.put("thule-e", at=list(COMER), move="migrate", via=LEG4[1:-1])
    st.state("highx", active=True)
    st.state("comer", active=True)
    conj(st)

    st.step("greenland", "Reaching Greenland", "13th century", """The lead gives the thirteenth century for the arrival in Greenland. Thule hunters settled the north-west coast and then moved south along the western shore to the Disko Bay region and beyond. There the Norse had farmed since about 985, and the Thule met the people the sagas call Skrælingjar. Some iron probably came from Norse trade, though a 2014 genetic study found no mixing between the Thule and the Greenland Norse in the centuries both lived there.""",
            date=when(1250), camera={"center": [-62.0, 70.0], "zoom": 3.4},
            entities=[ent(*NORSE, role="neighbours and iron source", show=True), ent("Greenland", "Q223"), ent(*THULE, show=False)])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5))
    st.put("thule-e", at=list(NUUK), move="migrate", via=LEG5[1:-1])
    st.state("qilak", active=True)
    st.state("nuuk", active=True)
    st.state("gl-area", active=True)
    conj(st)

    st.step("south", "The second expansion south", "13th to 14th century", """From the central Arctic a second movement ran south and east: Thule people occupied the Hudson Strait coasts, Hudson Bay, the shores of Foxe Basin and the mainland from the Mackenzie delta to the Melville Peninsula. By the 13th or 14th century the Thule had taken over land the Dorset had held, and by the 15th century they had replaced the Dorset altogether. The route drawn here to Ungava follows that coast and is a sketch, not a traced path.""",
            date=when(1300), camera={"center": [-78.0, 64.0], "zoom": 3.6},
            entities=[ent(*DORSET, role="replaced", show=False), ent(*THULE, show=False)])
    st.hide("thule-e")
    st.state("route2", active=True, line=chain(LEG6))
    st.put("thule-s", start=list(CAMBR), at=list(UNGAVA), move="migrate", via=LEG6[1:-1])
    st.state("south-area", active=True)
    st.state("cdorset", active=True)
    conj(st)

    st.step("classic", "Classic Thule", "1100 to 1400", """Archaeologists call the people of these centuries Classic Thule. They wintered in semi-subterranean houses and spent summers in skin tents weighted with stones. Iron was in use long before Europeans came, from meteorites and from Norse trade, but the supply was never steady. Eastern groups liked soapstone vessels better than pottery. By 1300 genetic and archaeological evidence has Thule populations largely replacing the Dorset across northern Canada and Greenland.""",
            date=when(1300, end=(1400,)), camera={"center": [-95.0, 70.0], "zoom": 2.7},
            entities=[ent(*THULE, show=False), ent(*INUIT, role="their descendants")])
    st.hide("thule-s")
    st.state("classic-area", active=True)

    st.step("cooling", "The cold closes in", "1400 to 1500", """From about 1400 the Little Ice Age shortened the season of open water. Whales became scarce in the High Arctic and umiak whaling there had stopped by the 16th century. The Post-Classic Thule turned more to caribou, seal and fish and spread out. Where open water remained near the coast the effect was smaller. Local groups such as the Copper Inuit, Netsilik and the Inglulingmuit of Igloolik began to take shape in this period.""",
            date=when(1400, end=(1500,)), camera={"center": [-95.0, 70.0], "zoom": 2.7},
            entities=[ent(*LIA, role="climate shift"), ent(*INUIT, role="regional peoples emerge")])
    st.state("highx", state="abandoned")
    st.state("abandon-area", active=True)
    st.state("classic-area", state="recovered")

    st.step("legacy", "From Thule to Inuit", "By 1500", """By 1500 the High Arctic was being left behind, and the Thule world was breaking into regional peoples across Alaska, Canada and Greenland. These are the ancestors of the modern Inuit and Yupik. Intense European contact came only in the 18th century, so this story ends before the era in which the name Thule faded behind others. The people stayed; what ended was the unified expansion, and the tradition's name now lives mostly in archaeology.""",
            date=when(1500), camera={"center": [-95.0, 70.0], "zoom": 2.7},
            entities=[ent(*INUIT, role="descendants", show=False), ent("Greenland", "Q223")])

    features = [
        city("utq", UTQ, "Utqiagvik", name="Utqiagvik", kind="site"),
        city("diomede", DIOMEDE, "Diomede Islands", kind="site"),
        city("stlaw", STLAW, "St. Lawrence Island", kind="site"),
        city("cambridge", CAMBR, "Cambridge Bay", name="Cambridge Bay", kind="site"),
        city("resolute", RESOLUTE, "Resolute", name="Resolute", kind="site"),
        site("comer", COMER, "Comer's Midden", "Comer's Midden", "Q5151521"),
        site("qilak", QILAK, "Qilakitsoq", "Qilakitsoq", "Q1817250"),
        city("nuuk", NUUK, "Nuuk", name="Nuuk", kind="site"),
        city("cdorset", CDORSET, "Cape Dorset", name="Cape Dorset", kind="site"),
        city("highx", ELLES, "High Arctic whaling grounds", kind="site"),
        march("route", "Eastward route, 1000-1250", chain(LEG1, LEG2, LEG3, LEG4, LEG5), route_kind="migration"),
        march("route2", "Southern route toward Hudson Strait", chain(LEG6), route_kind="migration"),
        region("alaska-area", "extent", "Thule homeland, Alaska", hull(PWALES, PHOPE, UTQ, (-160.0, 66.0), km=60), side="t", conjectural=True),
        region("punuk-area", "extent", "Punuk and Bering Strait islands", hull(DIOMEDE, STLAW, PWALES, (-172.0, 64.5), km=50), side="t", conjectural=True),
        region("dorset-area", "extent", "Dorset lands of the central Arctic", hull(CAMBR, RESOLUTE, IGLOOLIK, CDORSET, (-100.0, 66.0), km=60), side="d", conjectural=True),
        region("gl-area", "spread", "Thule in west Greenland", hull(COMER, QILAK, NUUK, (-56.0, 68.0), km=50), side="t", conjectural=True),
        region("south-area", "spread", "Thule in Hudson Strait and Foxe Basin", hull(IGLOOLIK, CDORSET, UNGAVA, (-86.0, 65.0), km=60), side="t", conjectural=True),
        region("classic-area", "extent", "Classic Thule range", hull(MACK, CAMBR, IGLOOLIK, CDORSET, UNGAVA, COMER, QILAK, NUUK, RESOLUTE, km=80), side="t", conjectural=True),
        region("abandon-area", "affected", "High Arctic given up", hull(RESOLUTE, JONES, ELLES, COMER, km=70), side="d", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="thule-people", kind="migration",
        entity={"name": "Thule people", "wikidata": "Q72813"},
        title="Thule expansion from Alaska to Greenland, 1000-1500", date_label="c. 1000-1500", year=1000,
        period={"start": {"year": 1000}, "end": {"year": 1500}},
        camera={"center": [-110.0, 70.0], "zoom": 3.0},
        intro="""The Thule were the ancestors of all later Inuit and Yupik peoples. They formed on the coasts of Alaska by about 1000 CE, out of the Birnirk, Punuk and older Old Bering Sea traditions of the Bering Strait, and they lived by hunting sea mammals, especially bowhead whales, from skin boats. Within a few centuries their descendants had spread east along the Arctic coast across what is now northern Canada, reached Greenland in the thirteenth century and replaced the earlier Dorset people of the eastern Arctic. This story follows that movement from the Alaskan side of the Bering Strait. The routes are reconstructions: the sources give the direction and the centuries, not dated paths.""",
        outcome="By 1500 the Thule had replaced the Dorset across northern Canada and Greenland; cooling then split them into the regional Inuit peoples.",
        uncertainty="""Every route and region here is reconstructed: the eastward route along the Beaufort coast and through the archipelago, the southern route to Hudson Strait and Ungava, the homeland, Dorset and Greenland areas, and the Classic and High Arctic hulls. The sources give centuries, not dates, so step dates are rounded, and whether the move was one wave or many is unsettled. The warm-climate, whale-following and iron explanations are competing models. How the Dorset disappeared is poorly understood; contact evidence is scarce. A 2019 study even has the ancestors going back to Siberia and returning. The Bering Strait crossing from Siberia is left out of the map.""",
        legend=[{"swatch": "#0e7490", "label": "Thule routes and areas (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Dorset lands and abandoned High Arctic", "style": "fill"}],
        sources=[{"title": "Thule people - Wikipedia", "url": "https://en.wikipedia.org/wiki/Thule_people", "kind": "web"}],
        sides=[{"id": "t", "name": "Thule", "color": "#0e7490"}, {"id": "d", "name": "Dorset", "color": "#b45309"}],
        units=[{"id": "thule-w", "side": "t", "kind": "group", "label": "Thule hunters, Alaska"},
               {"id": "thule-e", "side": "t", "kind": "group", "label": "Eastward Thule"},
               {"id": "thule-s", "side": "t", "kind": "group", "label": "Thule moving south"}],
        features=features,
    )
