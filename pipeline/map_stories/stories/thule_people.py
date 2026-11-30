"""Thule expansion from Alaska to Greenland, 1000-1500 - map story builder (schema 3, migration).
Sources: Wikipedia 'Thule people' (History, Genetics sections), read through brief/research.
Anchors: Utqiagvik, Point Hope, Cape Prince of Wales, Resolute, Cambridge Bay, Cape Dorset, Nuuk (OSM/Wikidata points),
Comer's Midden and Qilakitsoq (P625); straits, gulfs and Hudson Bay towns from `places` (OSM). Reconstructed: every route and
region (waypoints follow the routes the article names: Beaufort Sea, Amundsen Gulf, Parry Channel, Smith Sound; western Hudson Bay).
Other sources: Norse settlements in Greenland, Comer's Midden, Qilakitsoq, Dorset culture, Inuit, Greenland, Little Ice Age."""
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
DEZHNEV = (-169.65, 66.08)
LANC = (-84.95, 74.26)
DISKO = (-52.29, 69.11)
QMG = (-102.83, 68.38)
CHANTREY = (-95.95, 67.76)
NAUJAAT = (-86.23, 66.53)
ROES = (-86.55, 65.10)
CHESTER = (-90.71, 63.34)
ARVIAT = (-94.06, 61.11)

LEG1 = [PWALES, PHOPE, UTQ]
LEG2 = [UTQ, BARTER, MACK, CPARRY, CORON, CAMBR]
LEG3 = [CAMBR, (-100.0, 70.0), (-96.5, 72.5), RESOLUTE]
# Parry Channel (Barrow Strait, Lancaster Sound), then north up Baffin Bay to Smith Sound and across to Greenland.
LEG4 = [RESOLUTE, (-91.0, 74.35), LANC, (-80.5, 74.35), (-77.2, 75.8), (-75.8, 77.0), SMITH, COMER]
LEG5 = [COMER, (-62.0, 76.0), (-58.0, 74.0), (-57.5, 72.0), (-56.5, 70.3), (-55.0, 69.0), DISKO]
# The article's second route: south along the western coast of Hudson Bay; the overland link from the central Arctic is reconstructed.
LEG6 = [CAMBR, QMG, CHANTREY, NAUJAAT, ROES, (-88.0, 64.1), CHESTER, (-92.0, 62.25), ARVIAT]

DORSET = ("Dorset culture", "Q603749")
BIRNIRK = ("Birnirk culture", "Q4916900")
OBS = ("Old Bering Sea culture", "Q20712223")
THULE = ("Thule people", "Q72813")
INUIT = ("Inuit", "Q189975")
NORSE = ("Norse Greenland", "Q16488964")
LIA = ("Little Ice Age", "Q190530")


def build() -> dict:
    st = Story()

    st.step("alaska", "Whalers of the Alaskan coast", "About 1000", """By around 1000 CE the people who would be called Thule were living along the coasts of northern and western Alaska. They were heirs of the Birnirk hunters of the north coast and of the older Old Bering Sea and Punuk peoples of the Bering Strait islands, and they lived by sea mammals: seal, walrus and, above all, bowhead whales taken from skin boats. They had kayaks, large umiaks, sledges and the toolkit of ground slate. Their winter houses were dug into the ground and held up with whale jawbones.""",
            date=when(1000), camera={"center": [-160.0, 68.5], "zoom": 4.4},
            entities=[ent(*THULE, role="the people in question", show=False), ent(*BIRNIRK, role="north-coast ancestors"),
                      ent(*OBS, role="Bering Strait predecessors")])
    st.state("alaska-area", active=True)
    st.state("route", active=True, line=chain(LEG1))
    st.put("thule-w", start=list(PWALES), at=list(UTQ), move="migrate", via=LEG1[1:-1])
    conj(st)

    st.step("punuk", "Punuk islands and the strait", "About 1000 to 1100", """In the strait the Punuk stage, a development of Old Bering Sea life, held the Diomede and St. Lawrence islands and the Chukchi shore. Punuk villages were larger and more numerous, whaling mattered more, and bone armour and the reinforced bow appeared, along with iron-tipped engraving tools. Old Bering Sea, Punuk and Birnirk are counted as three stages leading up to Thule culture, variations of one tradition as it spread; a 2014 genetic study traced the Thule to populations of the Birnirk culture of north-west Alaska, whose roots lay across the strait in north-eastern Siberia.""",
            date=when(1000, end=(1100,)), camera={"center": [-163.0, 68.0], "zoom": 4.2},
            entities=[ent(*OBS, role="ancestral tradition"), ent(*BIRNIRK, role="direct ancestors")])
    st.state("punuk-area", active=True)
    st.state("diomede", active=True)
    st.state("stlaw", active=True)

    st.step("why", "Warm seas and open water", "900 to 1200", """Scholars offer several reasons for leaving the strait. One, the cultural-ecological model of R. McGhee, ties the move to a warm spell between 900 and 1200, which lengthened the season of open water along the north Alaskan coast and drew bowhead whales into the Beaufort Sea and east into the Arctic Archipelago; in this view the first Thule families to move followed the whales. Others suggest warfare in Alaska, or a search for new sources of iron, as motives. None of these is settled.""",
            date=when(1000, end=(1200,)), camera={"center": [-150.0, 70.5], "zoom": 4.6},
            entities=[ent(*THULE, show=False)])
    st.state("route", line=chain(LEG1, LEG2[:3]))
    st.put("thule-w", at=list(BARTER), move="migrate", via=[list(UTQ)])
    st.state("utq", active=True)
    conj(st)

    st.step("beaufort", "Along the Beaufort Sea", "11th century", """Around the start of the second millennium the first groups moved east along the Arctic coast of Alaska and onto the Canadian mainland. They carried dog sleds, umiaks and kayaks, which let them range farther after whales and seals and haul heavier loads. Western groups stayed on the northern and western Alaskan coasts, while the eastward movers pressed past the Mackenzie delta. Archaeologists track the way they went by the spread of early Alaskan-style harpoon heads: one route followed the Beaufort Sea coast and Amundsen Gulf.""",
            date=when(1100), camera={"center": [-129.0, 69.5], "zoom": 3.9},
            entities=[ent(*THULE, show=False), ent(*DORSET, role="earlier occupants of the east")])
    st.state("route", line=chain(LEG1, LEG2))
    st.put("thule-e", start=list(UTQ), at=list(CORON), move="migrate", via=LEG2[1:-1])
    conj(st)
    st.state("dorset-area", active=True)

    st.step("central", "Into the central Arctic", "1100 to 1200", """The eastern movers followed the coast past Amundsen Gulf and along the mainland shore toward the channels of the Arctic archipelago. Ahead lay the lands of the Dorset, who had occupied the central and eastern Canadian Arctic before 1000. Evidence of contact between the two peoples is scarce, and how the Dorset gave way is still poorly understood; within a few centuries Dorset culture had been completely displaced by Thule immigrants from the west.""",
            date=when(1100, end=(1200,)), camera={"center": [-100.0, 71.0], "zoom": 3.8},
            entities=[ent(*DORSET, role="displaced"), ent(*THULE, show=False)])
    st.hide("thule-w")
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.put("thule-e", at=list(RESOLUTE), move="migrate", via=LEG3[1:-1])
    st.state("cambridge", active=True)
    st.state("resolute", active=True)
    conj(st)

    st.step("high", "Into the High Arctic", "About 1200", """By the thirteenth century Thule groups had entered the High Arctic by the route archaeologists trace through Parry Channel and Smith Sound. A warmer climate may have thinned the pack ice, letting bowhead whales and umiak hunters into channels where whaling later ceased. On the far shore, in north-west Greenland facing Canada, Comer's Midden is the find after which the Thule culture was later named.""",
            date=when(1200), camera={"center": [-82.0, 76.5], "zoom": 4.6},
            entities=[ent(*THULE, show=False)])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4))
    st.put("thule-e", at=list(COMER), move="migrate", via=LEG4[1:-1])
    st.state("highx", active=True)
    st.state("comer", active=True)
    conj(st)

    st.step("greenland", "Reaching Greenland", "13th century", """The Thule had reached Greenland by the thirteenth century. Thule migrants reached west Greenland and settled there; Comer's Midden in the north-west was lived in from the 14th century. Around Disko Bay, the probable site of the northern grounds where the Norse hunted each summer, the two peoples may have met. The Norse had farmed in two settlements farther south, around today's Qaqortoq and Nuuk, since settlers from Iceland arrived after 986. Evidence supports contact between the Thule and the Norse, whose records call the Thule and the Dorset the Skrælingjar. Some iron probably came from Norse trade, though a 2014 genetic study found no mixing between the Thule and the Greenland Norse in the centuries both lived there.""",
            date=when(1250), camera={"center": [-62.0, 70.0], "zoom": 3.4},
            entities=[ent(*NORSE, role="neighbours and iron source", show=True), ent(*THULE, show=False)])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5))
    st.put("thule-e", at=list(DISKO), move="migrate", via=LEG5[1:-1])
    st.state("nuuk", active=True)
    st.state("gl-area", active=True)
    conj(st)

    st.step("south", "The second expansion south", "13th to 14th century", """Some Thule turned south in what is called the Second Expansion. Archaeologists trace a second route that led south along the western coast of Hudson Bay, and in these centuries Thule people were living along the Hudson Strait coasts, around Hudson Bay, on the shores of Foxe Basin and on the mainland from the Mackenzie delta to the Melville Peninsula. By the 13th or 14th century the Thule had taken over land the Dorset had held, and by the 15th century they had replaced the Dorset altogether.""",
            date=when(1300), camera={"center": [-86.0, 65.0], "zoom": 3.2},
            entities=[ent(*DORSET, role="replaced", show=False), ent(*THULE, show=False)])
    st.hide("thule-e")
    st.state("route2", active=True, line=chain(LEG6))
    st.put("thule-s", start=list(CAMBR), at=list(ARVIAT), move="migrate", via=LEG6[1:-1])
    st.state("south-area", active=True)
    st.state("cdorset", active=True)
    conj(st)

    st.step("classic", "Classic Thule", "1100 to 1400", """Archaeologists call the people of these centuries Classic Thule. They wintered in semi-subterranean houses and spent summers in skin tents weighted with stones. Iron was in use long before Europeans came, from meteorites and from Norse trade, but the supply was never steady. Eastern groups preferred soapstone household goods to pottery. By 1300 genetic and archaeological evidence has Thule populations largely replacing the Dorset across northern Canada and Greenland.""",
            date=when(1300, end=(1400,)), camera={"center": [-95.0, 70.0], "zoom": 2.7},
            entities=[ent(*THULE, show=False), ent(*INUIT, role="their descendants")])
    st.hide("thule-s")
    st.state("dorset-area", active=False)
    st.state("classic-area", active=True)

    st.step("cooling", "The cold closes in", "1400 to 1500", """The onset of the Little Ice Age, placed between 1400 and 1600, limited the use of boats and the number of whales and shortened the season for open-water whale hunting. Umiak and kayak whaling in the High Arctic had ceased by the 16th century, and by 1600 the High Arctic had been abandoned. The Post-Classic Thule turned more to caribou, seal and fish and spread out. Those who lived near open water were less affected. Local groups such as the Copper Inuit, Netsilik and the Inglulingmuit of Igloolik emerged in this period. At Qilakitsoq, on the Nuussuaq Peninsula in western Greenland, eight people of the Thule period were buried around 1475; their mummified bodies were found there.""",
            date=when(1400, end=(1500,)), camera={"center": [-95.0, 70.0], "zoom": 2.7},
            entities=[ent(*LIA, role="climate shift"), ent(*INUIT, role="regional peoples emerge")])
    st.state("qilak", active=True)
    st.state("highx", state="abandoned")
    st.state("abandon-area", active=True)
    st.state("classic-area", state="recovered")

    st.step("legacy", "From Thule to Inuit", "By 1500", """By the 16th century whaling had ceased in the High Arctic, which was abandoned by 1600, and local groups were emerging across the Thule world. The Thule were the ancestors of the modern Inuit and Yupik. Intensified contact with Europeans began only in the 18th century, after this story ends; with the disruptive effects of the Little Ice Age, the Thule communities then broke apart, and the people came to be known by other names, in time Inuit and Yupik.""",
            date=when(1500), camera={"center": [-95.0, 70.0], "zoom": 2.7},
            entities=[ent(*INUIT, role="descendants", show=False)])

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
        city("highx", LANC, "High Arctic whaling grounds", kind="site"),
        march("route", "Eastward route", chain(LEG1, LEG2, LEG3, LEG4, LEG5), route_kind="migration"),
        march("route2", "Southern route along western Hudson Bay", chain(LEG6), route_kind="migration"),
        region("alaska-area", "extent", "Thule homeland, Alaska", hull(PWALES, PHOPE, UTQ, (-160.0, 66.0), km=60), side="t", conjectural=True),
        region("punuk-area", "extent", "Punuk and Bering Strait islands", hull(DIOMEDE, STLAW, DEZHNEV, (-172.0, 64.5), km=50), side="t", conjectural=True),
        region("dorset-area", "extent", "Dorset lands of the central Arctic", hull(CAMBR, RESOLUTE, IGLOOLIK, CDORSET, (-100.0, 66.0), km=60), side="d", conjectural=True),
        region("gl-area", "spread", "Thule in west Greenland", hull(COMER, QILAK, DISKO, (-56.5, 70.3), km=50), side="t", conjectural=True),
        region("south-area", "spread", "Thule in Hudson Strait and Foxe Basin", hull(IGLOOLIK, CDORSET, UNGAVA, (-86.0, 65.0), km=60), side="t", conjectural=True),
        region("classic-area", "extent", "Classic Thule range", hull(MACK, CAMBR, IGLOOLIK, CDORSET, UNGAVA, COMER, QILAK, NUUK, RESOLUTE, km=80), side="t", conjectural=True),
        region("abandon-area", "affected", "High Arctic, abandoned by 1600", hull(RESOLUTE, JONES, ELLES, COMER, km=70), side="d", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="thule-people", kind="migration",
        entity={"name": "Thule people", "wikidata": "Q72813"},
        title="Thule expansion from Alaska to Greenland, 1000-1500", date_label="c. 1000-1500", year=1000,
        period={"start": {"year": 1000}, "end": {"year": 1500}},
        camera={"center": [-110.0, 70.0], "zoom": 3.0},
        intro="""The Thule were the ancestors of all later Inuit and Yupik peoples. They formed on the coasts of Alaska by about 1000 CE, out of the Birnirk, Punuk and older Old Bering Sea traditions of the Bering Strait, and they lived by hunting sea mammals, especially bowhead whales, from skin boats. Within a few centuries their descendants had spread east along the Arctic coast across what is now northern Canada, reached Greenland by the thirteenth century and replaced the earlier Dorset people of the eastern Arctic. This story follows that movement from the Alaskan side of the Bering Strait. The routes are reconstructions; archaeologists trace the main ones from the spread of early Alaskan-style harpoon heads.""",
        outcome="By 1500 the Thule had replaced the Dorset across northern Canada and Greenland, while a colder climate was ending whaling in the High Arctic and scattering them into local groups such as the Copper Inuit and Netsilik.",
        uncertainty="""Every route and region here is reconstructed: the eastward route along the Beaufort coast, through the archipelago and down the west coast of Greenland, the southern route along western Hudson Bay and its overland link from the central Arctic, the homeland, Dorset and Greenland areas, and the Classic Thule and abandoned High Arctic areas. Most dates are given only to the century, so step dates are rounded. Accounts of the arrival in Greenland vary: by the 13th century, a start around 1200, around 1300, and by 1100 for west Greenland. The Thule are said to have replaced the Dorset by the 15th century; accounts of a 2014 genetic study have them replacing the Dorset largely, or completely, by about 1300; and the Dorset may have died out as early as 1000, and by 1500 at the latest. How the Dorset disappeared is poorly understood, and evidence of contact between the two peoples is scarce. The Little Ice Age is dated variously: its onset between 1400 and 1600, colder weather after about 1350, or 1650 to 1850; it is conventionally placed from the 16th to the 19th century, though some experts prefer about 1300 to about 1850. McGhee's model of whales following a warmer climate east, and the warfare and iron explanations, are competing theories. A 2019 genetic analysis has the ancestors of the Thule emerging in Alaska, going back to Siberia as the Old Bering Sea people and later returning; those earlier crossings of the Bering Strait are not followed here.""",
        legend=[{"swatch": "#0e7490", "label": "Thule routes and areas (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Dorset lands and abandoned High Arctic", "style": "fill"}],
        sources=[{"title": "Thule people - Wikipedia", "url": "https://en.wikipedia.org/wiki/Thule_people", "kind": "web"},
                 {"title": "Norse settlements in Greenland - Wikipedia", "url": "https://en.wikipedia.org/wiki/Norse_settlements_in_Greenland", "kind": "web"},
                 {"title": "Dorset culture - Wikipedia", "url": "https://en.wikipedia.org/wiki/Dorset_culture", "kind": "web"},
                 {"title": "Inuit - Wikipedia", "url": "https://en.wikipedia.org/wiki/Inuit", "kind": "web"},
                 {"title": "Birnirk culture - Wikipedia", "url": "https://en.wikipedia.org/wiki/Birnirk_culture", "kind": "web"},
                 {"title": "Comer's Midden - Wikipedia", "url": "https://en.wikipedia.org/wiki/Comer%27s_Midden", "kind": "web"},
                 {"title": "Qilakitsoq - Wikipedia", "url": "https://en.wikipedia.org/wiki/Qilakitsoq", "kind": "web"},
                 {"title": "Greenland - Wikipedia", "url": "https://en.wikipedia.org/wiki/Greenland", "kind": "web"},
                 {"title": "Little Ice Age - Wikipedia", "url": "https://en.wikipedia.org/wiki/Little_Ice_Age", "kind": "web"}],
        sides=[{"id": "t", "name": "Thule", "color": "#0e7490"}, {"id": "d", "name": "Dorset", "color": "#b45309"}],
        units=[{"id": "thule-w", "side": "t", "kind": "group", "label": "Thule hunters, Alaska"},
               {"id": "thule-e", "side": "t", "kind": "group", "label": "Eastward Thule"},
               {"id": "thule-s", "side": "t", "kind": "group", "label": "Thule moving south"}],
        features=features,
    )
