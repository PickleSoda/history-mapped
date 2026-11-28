"""Peopling of the Americas, about 25,000-10,000 BCE - map story builder (schema 3, migration).
Sources: the Wikipedia articles "Peopling of the Americas" and "Monte Verde", read through brief and research.
Anchors: archaeological sites from their own P625 (brief / places); Blackwater Draw, Chiquihuite Cave and the
Clovis type area are approximate. Reconstructed: every route, the Beringia and Clovis-period areas, all group positions.
Dates: 'N years ago' converted as 1950 - N and rounded to the nearest 500; all are estimates."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

BAIKAL = (104.0, 53.0)
YANA = (135.43, 70.72)
CHUKOTKA = (176.5, 66.3)
BERINGIA_E = (-166.0, 65.0)
SWAN = (-146.07, 64.27)
BLUEFISH = (-140.52, 64.14)
WHITE_SANDS = (-106.33, 32.76)
CHIQUI = (-100.3, 24.6)           # approximate (Zacatecas), conjectural
PEDRA = (-42.55, -8.83)
SANTA_ELINA = (-56.52, -15.31)
MEADOWCROFT = (-80.49, 40.29)
TOPPER = (-81.24, 33.01)
BUTTERMILK = (-97.71, 30.89)
PAISLEY = (-120.55, 42.76)
MONTE_VERDE = (-73.20, -41.50)
BLACKWATER = (-103.3, 34.27)      # Clovis type area, approximate
ANZICK = (-110.65, 45.99)
TAIMA = (-69.52, 11.50)

SIB1 = [BAIKAL, (118.0, 60.0), YANA]
SIB2 = [YANA, (160.0, 68.5), CHUKOTKA]
COAST1 = [(-166.0, 63.5), (-152.0, 59.5), (-140.0, 58.5), (-130.0, 54.0)]
COAST2 = [COAST1[-1], (-127.5, 50.5), (-124.5, 45.0), (-122.5, 37.5)]
COAST3 = [COAST2[-1], (-117.5, 32.5), (-106.0, 22.0), (-96.0, 16.0), (-87.0, 13.0), (-80.0, 8.0)]
COAST4 = [COAST3[-1], (-80.5, -1.5), (-78.0, -9.0), (-71.5, -18.0), (-71.7, -32.5), MONTE_VERDE]
IN1 = [BERINGIA_E, SWAN, (-135.0, 60.7), (-122.0, 57.5), (-115.0, 54.5)]
IN2 = [IN1[-1], (-111.5, 49.0), ANZICK, (-106.5, 40.0), BLACKWATER]
SOUTH = [BLACKWATER, (-102.5, 24.0), (-92.0, 16.5), (-79.5, 9.0), TAIMA]

PEOPLE = ("Paleo-Indians", "Q888099")
BERINGIA = ("Beringia", "Q190927")
CLOVIS = ("Clovis culture", "Q3485378")


def build() -> dict:
    st = Story()
    st.step("source", "Where the founders came from", "about 25,000 BCE", """Native American ancestry traces to a mixing of Ancient North Eurasians with an ancient East Asian population, put at around 25,000 years ago. Where it happened is debated: Lake Baikal in southern Siberia is one candidate, north-eastern Siberia another. Hunters were already far north at the Yana Rhinoceros Horn Site, dated to about 31,000 years ago, but cold then pushed people south. The ice-age cooling that followed set the stage for the crossing.""",
            date=when(-25000, end=(-24000, 1)), camera={"center": [125.0, 62.0], "zoom": 3.0},
            entities=[ent(*PEOPLE, role="the first Americans' ancestors")])
    st.state("sib-route", active=True, line=chain(SIB1))
    st.state("yana", active=True)
    st.put("sib", start=list(BAIKAL), at=list(YANA), move="migrate", via=SIB1[1:-1])
    conj(st)

    st.step("chukotka", "To the edge of Asia", "about 24,000 BCE", """If the standstill model is right, the ancestors moved north-east across Siberia as the last glacial maximum closed in, and gathered at the edge of the continent. The conditions were harsh, and archaeological sites near the maximum are lacking on both the Siberian and the Alaskan side. The route drawn here is only the mainstream outline of a reconstruction fed mostly by genetics, not by dated camps.""",
            date=when(-24000, end=(-22000, 1)), camera={"center": [160.0, 66.0], "zoom": 3.2},
            entities=[ent(*PEOPLE, role="migrants")])
    st.state("sib-route", line=chain(SIB1, SIB2))
    st.put("sib", at=list(CHUKOTKA), move="migrate", via=SIB2[1:-1])
    conj(st)

    st.step("early", "Disputed early traces", "about 24,000-19,000 BCE", """Several sites claim a human presence during the glacial maximum, and each is argued over. Footprints at White Sands, New Mexico, are dated to between 18,000 and 26,000 years ago, up to 23,000 in a later study. Chiquihuite Cave in Mexico is put at about 26,000, though some doubt its stones are tools. Old Crow Flats and Bluefish Caves in the Yukon, and Pedra Furada in Brazil, are contested too. A long-chronology view takes them seriously, while a short one does not.""",
            date=when(-24000, end=(-19000, 1)), camera={"center": [-95.0, 20.0], "zoom": 2.4},
            entities=[ent("Bluefish Caves", "Q885987", role="disputed early site"),
                      ent("Pedra Furada", "Q2473573", role="disputed early site")])
    st.hide("sib")
    for f in ("white-sands", "chiqui", "bluefish", "pedra", "santa-elina"):
        st.state(f, active=True)

    st.step("standstill", "Standing still in Beringia", "about 22,000-17,000 BCE", """Lowered seas joined north-eastern Siberia to Alaska in a grassy land bridge, Beringia. The standstill hypothesis holds that a founding population stayed there for thousands of years, long enough for distinct American lineages to form. Lake sediments in northern Alaska hint at people there as early as 34,000 years ago. Glaciers walled off the south, and the oldest accepted Alaskan sites are only about 14,000 years old.""",
            date=when(-22000, end=(-17000, 1)), camera={"center": [-168.0, 65.0], "zoom": 4.0},
            entities=[ent(*BERINGIA, role="the land bridge"), ent(*PEOPLE, role="founding population")])
    st.state("beringia", active=True, state="new")
    st.put("beri", start=list(BERINGIA_E), at=list(BERINGIA_E))

    st.step("coast", "The coastal way south", "about 14,000 BCE", """As coastal Alaska and British Columbia lost their ice about 16,000 years ago, a sea-level route opened. Knute Fladmark proposed it in 1979, and the kelp highway version imagines boat-using people following forests, estuaries and reefs from Japan to Chile. Rising seas drowned the old shoreline, so sites are hard to find. The line shown is a reconstruction, with a suggested genetic marker on the west coast of the Americas as indirect support.""",
            date=when(-14000, end=(-13000, 1)), camera={"center": [-135.0, 48.0], "zoom": 3.0},
            entities=[ent(*PEOPLE, role="coastal migrants")])
    st.state("coast-route", active=True, line=chain(COAST1, COAST2))
    st.state("beringia", state="new")
    st.hide("beri")
    st.put("coast", start=list(BERINGIA_E), at=list(COAST2[-1]), move="migrate", via=COAST1 + COAST2[1:-1])
    conj(st)

    st.step("early-sites", "Sites far from Alaska", "about 14,000-13,000 BCE", """By about 15,000 years ago people were living at places far from Beringia. Topper in South Carolina is put at around 16,000 years ago, and the Buttermilk Creek Complex in Texas and Meadowcroft Rockshelter in Pennsylvania both near 15,000. A 2016 study questions whether the inland corridor was even open then. Such dates are why the old Clovis-first model was abandoned.""",
            date=when(-14000, end=(-13000, 1)), camera={"center": [-95.0, 25.0], "zoom": 2.8},
            entities=[ent("Meadowcroft Rockshelter", "Q1896118", role="early site"),
                      ent("Topper", "Q1991259", role="early site"),
                      ent("Buttermilk Creek Complex", "Q919168", role="early site")])
    for f in ("meadowcroft", "topper", "buttermilk", "paisley"):
        st.state(f, active=True)
    st.state("coast-route", line=chain(COAST1, COAST2, COAST3))
    st.put("coast", at=list(COAST3[-1]), move="migrate", via=COAST3[1:-1])
    conj(st)

    st.step("monte-verde", "Monte Verde in southern Chile", "about 12,500 BCE", """Monte Verde II, near Puerto Montt, is generally dated to about 14,500 years ago. It is a camp of wooden tent-like structures, sealed by peat, where people worked rope and skins and ate seaweed, tubers, nuts, and extinct gomphothere and llama. It lay roughly 60 km from the coast then. Most scholars take it as proof that people lived in the far south more than 1,000 years before Clovis. An older layer, Monte Verde I, at 18,500 years, is much more doubtful, and a 2026 study argues the camp itself is mid-Holocene, a claim others contest.""",
            date=when(-12500, end=(-12000, 1)), camera={"center": [-72.0, -20.0], "zoom": 2.8},
            entities=[ent(*PEOPLE, role="settlers of the far south")])
    st.state("coast-route", line=chain(COAST1, COAST2, COAST3, COAST4))
    st.state("monte-verde", active=True)
    st.put("coast", at=list(MONTE_VERDE), move="migrate", via=COAST4[1:-1])
    conj(st)
    st.note(offset(MONTE_VERDE, east=-600_000, north=0), "Monte Verde II, about 14,500 years ago", "label")

    st.step("corridor", "The inland corridor question", "about 12,000-11,000 BCE", """The textbook route ran between the Laurentide and Cordilleran ice sheets through what is now Alberta. A 2016 study found the corridor was slowly taken over by spruce and pine forest, and judged a crossing there unlikely to predate the earliest Clovis sites by much. On that view the Clovis people came from the south, perhaps tracking bison. An older cosmogenic-dating argument for an ice-free corridor about 25,000 years ago remains a minority view.""",
            date=when(-12000, end=(-11000, 1)), camera={"center": [-120.0, 52.0], "zoom": 3.6},
            entities=[ent(*PEOPLE, role="possible inland travellers")])
    st.hide("coast")
    st.state("in-route", active=True, line=chain(IN1))
    st.state("swan", active=True)
    st.put("inland", start=list(BERINGIA_E), at=list(IN1[-1]), move="migrate", via=IN1[1:-1])
    conj(st)

    st.step("clovis", "Clovis on the Plains", "about 11,000 BCE", """Clovis culture appears across North America with its fluted spear points and mammoth hunting. Its stone tools turn up from the northern plains to the south-east. Radiocarbon dates cluster around 13,000 years ago, and pre-Clovis dates now show it was not the first. Whether it spread from northern groups, southern ones, or an earlier population is argued.""",
            date=when(-11000, end=(-10500, 1)), camera={"center": [-102.0, 40.0], "zoom": 3.8},
            entities=[ent(*CLOVIS, role="the widespread toolmaking tradition")])
    st.state("in-route", line=chain(IN1, IN2))
    st.state("blackwater", active=True)
    st.state("clovis-area", active=True, state="new", area=hull(ANZICK, BLACKWATER, TOPPER, MEADOWCROFT, BUTTERMILK, km=90))
    st.put("inland", at=list(BLACKWATER), move="migrate", via=IN2[1:-1])
    conj(st)

    st.step("anzick", "A Clovis child in Montana", "about 10,500 BCE", """The Anzick-1 burial in Montana, dated to about 12,500 years ago, lay with Clovis artifacts. Its DNA ties Clovis-era people to later Native Americans in both North and South America. It also carries the mitochondrial subhaplogroup D4h3a, a lineage associated with the west-coast route. One burial cannot show which road the ancestors took, but the genetic thread joins the two routes.""",
            date=when(-10500, end=(-10000, 1)), camera={"center": [-106.0, 40.0], "zoom": 4.0},
            entities=[ent(*CLOVIS, role="burial goods")])
    st.state("anzick", active=True)

    st.step("south", "Down the length of South America", "about 10,500-10,000 BCE", """From the continent's interior groups spread south through Mexico and Central America into northern South America, where Taima-Taima in Venezuela is among the sites a coastal model has to explain. South America was occupied no later than 14,000 years ago according to the sources. The far-southern leg drawn here is a reconstruction between dated sites, not a traced journey.""",
            date=when(-10500, end=(-10000, 1)), camera={"center": [-80.0, 5.0], "zoom": 3.0},
            entities=[ent(*PEOPLE, role="spreading across the continents")])
    st.state("south-route", active=True, line=chain(SOUTH))
    st.state("taima", active=True)
    st.hide("inland")
    st.put("south", start=list(BLACKWATER), at=list(TAIMA), move="migrate", via=SOUTH[1:-1])
    conj(st)

    st.step("end", "Two continents peopled", "by about 10,000 BCE", """By the end of the glacial age people lived from the Arctic to southern Chile. Rising seas drowned Beringia, which is dated to about 9,000 BCE. Anthropologists call those people Paleo-Indians. The exact paths, the number of waves and the dates of arrival stay open: each new site or genome, from footprints in New Mexico to camps in Chile, can move the horizon of the first arrival.""",
            date=when(-10000), camera={"center": [-85.0, 10.0], "zoom": 2.2},
            entities=[ent(*PEOPLE, role="the first Americans"), ent(*BERINGIA, role="the land bridge, drowned by about 9000 BCE")])
    st.hide("south")

    features = [
        march("sib-route", "Siberian approach (reconstructed)", chain(SIB1, SIB2), route_kind="migration"),
        march("coast-route", "Pacific coastal route (reconstructed)", chain(COAST1, COAST2, COAST3, COAST4), route_kind="migration"),
        march("in-route", "Inland route (reconstructed)", chain(IN1, IN2), route_kind="migration"),
        march("south-route", "Route south from the plains (reconstructed)", chain(SOUTH), route_kind="migration"),
        site("yana", YANA, "Yana Rhinoceros Horn Site", "Yana Rhinoceros Horn Site", "Q18399201"),
        site("white-sands", WHITE_SANDS, "White Sands footprints", "White Sands footprints", None),
        site("chiqui", CHIQUI, "Chiquihuite Cave", "Chiquihuite Cave", None),
        site("bluefish", BLUEFISH, "Bluefish Caves", "Bluefish Caves", "Q885987"),
        site("pedra", PEDRA, "Pedra Furada", "Pedra Furada", "Q2473573"),
        site("santa-elina", SANTA_ELINA, "Santa Elina", "Santa Elina shelter", "Q98115650"),
        site("meadowcroft", MEADOWCROFT, "Meadowcroft Rockshelter", "Meadowcroft Rockshelter", "Q1896118"),
        site("topper", TOPPER, "Topper", "Topper", "Q1991259"),
        site("buttermilk", BUTTERMILK, "Buttermilk Creek", "Buttermilk Creek Complex", "Q919168"),
        site("paisley", PAISLEY, "Paisley Caves", "Paisley Caves", "Q837970"),
        site("swan", SWAN, "Swan Point", "Swan Point Archaeological Site", "Q7653482"),
        site("monte-verde", MONTE_VERDE, "Monte Verde", "Monte Verde", "Q975775"),
        site("blackwater", BLACKWATER, "Clovis type area", "Clovis", None),
        site("anzick", ANZICK, "Anzick burial", "Anzick site", None),
        site("taima", TAIMA, "Taima-Taima", "Taima-Taima", None),
        region("beringia", "extent", "Beringia at the glacial maximum",
               hull((-178.0, 65.5), (-168.0, 69.0), (-160.0, 66.5), (-164.0, 60.5), (-175.0, 61.0), km=40), side="p"),
        region("clovis-area", "spread", "Clovis-period tool reach", hull(ANZICK, BLACKWATER, TOPPER, km=40), side="p"),
    ]
    return st.doc(
        schema=3, slug="peopling-of-the-americas", kind="migration",
        entity={"name": "peopling of the Americas", "wikidata": "Q13925462"},
        title="Peopling of the Americas, about 25,000-10,000 BCE", date_label="about 25,000-10,000 BCE", year=-25000,
        period={"start": {"year": -25000}, "end": {"year": -10000}},
        camera={"center": [-120.0, 40.0], "zoom": 2.0},
        intro="""The first people reached the Americas from north-eastern Asia, crossing or skirting the land bridge of Beringia that the lowered seas of the last glacial maximum exposed, and then spreading across two continents. Scholars agree on that outline and on little else. Some sites claim human presence before the glacial maximum, others set arrival after it. One route follows the Pacific coast, another an inland corridor between ice sheets. This story follows the ancestors from Siberia, through the standstill in Beringia, to early sites such as Monte Verde and the Clovis culture, with every route and date an estimate drawn from the sources.""",
        outcome="By about 10,000 BCE people lived across both Americas, from Beringia to southern Chile, and the old Clovis-first model had given way to earlier, debated arrivals.",
        uncertainty="""All routes and groups are conjectural: the Siberian approach, the Beringian standstill area, the coastal route, the inland route and the route south. Dates convert years-ago as 1950 minus N, rounded. Pre-glacial-maximum claims (Bluefish, Old Crow, Chiquihuite, Pedra Furada, Santa Elina, White Sands) are disputed, and White Sands dating is itself debated. Monte Verde's age is contested, including a 2026 mid-Holocene claim. The ice-free corridor's date is argued. Chiquihuite and the Clovis type area are approximate points, and the Beringia area is a rough outline.""",
        legend=[{"swatch": "#b45309", "label": "Migration route (reconstructed)", "style": "line"},
                {"swatch": "#0f766e", "label": "Archaeological site", "style": "dot"},
                {"swatch": "#7c3aed", "label": "Reconstructed area", "style": "fill"}],
        sources=[{"title": "Peopling of the Americas - Wikipedia", "url": "https://en.wikipedia.org/wiki/Peopling_of_the_Americas", "kind": "web"},
                 {"title": "Monte Verde - Wikipedia", "url": "https://en.wikipedia.org/wiki/Monte_Verde", "kind": "web"}],
        sides=[{"id": "p", "name": "Paleo-Indians", "color": "#b45309", "polity": {"name": PEOPLE[0], "wikidata": PEOPLE[1]}}],
        units=[{"id": "sib", "side": "p", "kind": "group", "label": "Ancestors in Siberia"},
               {"id": "beri", "side": "p", "kind": "group", "label": "Founders in Beringia"},
               {"id": "coast", "side": "p", "kind": "group", "label": "Coastal travellers"},
               {"id": "inland", "side": "p", "kind": "group", "label": "Inland travellers"},
               {"id": "south", "side": "p", "kind": "group", "label": "Groups moving south"}],
        features=features,
    )
