"""Peopling of the Americas, about 24,000-10,000 BCE - map story builder (schema 3, migration).
Sources: the Wikipedia articles "Peopling of the Americas", "Monte Verde", "Clovis culture", "Paleo-Indians", "Beringia", "Topper site"
and "Yana Rhinoceros Horn Site", read through brief and research.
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
NORTH_SA = (-75.5, 6.5)           # northern South America, conjectural end of the route south

# Siberian approach runs inland, not through Yana: the Yana site predates the glacial maximum, after which people withdrew south.
SIB = [BAIKAL, (118.0, 60.0), (135.0, 63.0), (155.0, 65.5), CHUKOTKA]
# Coastal route kept offshore: along the Alaska Peninsula, outside Baja California, along the Mexican, Central American and Andean coasts.
COAST1 = [(-166.0, 63.5), (-168.0, 60.0), (-166.3, 55.8), (-165.2, 54.2), (-161.0, 54.2), (-156.0, 55.7),
          (-152.0, 56.8), (-148.0, 59.3), (-140.0, 58.5), (-134.5, 55.8), (-131.0, 53.0)]
COAST2 = [COAST1[-1], (-128.8, 50.4), (-125.5, 47.5), (-124.7, 43.5), (-124.8, 40.4), (-123.3, 38.0), (-122.55, 37.6)]
COAST3 = [COAST2[-1], (-122.3, 36.6), (-121.0, 35.0), (-120.8, 34.3), (-119.3, 34.2), (-118.6, 33.75), (-117.5, 32.5),
          (-116.6, 30.5), (-115.8, 28.0), (-114.6, 26.5), (-112.6, 24.5), (-110.2, 22.6), (-106.0, 22.0), (-105.8, 20.2),
          (-104.6, 18.8), (-102.2, 17.6), (-99.9, 16.6), (-97.0, 15.6), (-96.0, 15.5), (-93.5, 15.0), (-91.5, 13.7),
          (-89.0, 13.2), (-87.6, 12.7), (-86.4, 11.3), (-85.9, 10.0), (-84.8, 9.3), (-83.9, 8.3), (-82.3, 7.2),
          (-80.9, 7.0), (-80.0, 7.4)]
COAST4 = [COAST3[-1], (-79.5, 5.0), (-80.6, 0.5), (-81.3, -1.8), (-81.6, -4.5), (-81.4, -6.0), (-79.2, -8.9),
          (-77.5, -12.0), (-76.6, -14.0), (-75.4, -15.6), (-72.8, -17.0), (-71.5, -18.0), (-71.7, -32.5),
          (-73.9, -37.0), (-74.0, -40.0), MONTE_VERDE]
IN1 = [BERINGIA_E, SWAN, (-135.0, 60.7), (-122.0, 57.5), (-115.0, 54.5)]
IN2 = [IN1[-1], (-111.5, 49.0), ANZICK, (-106.5, 40.0), BLACKWATER]
# Overland route south kept on land through Mexico and Central America.
SOUTH = [BLACKWATER, (-102.5, 24.0), (-98.5, 19.5), (-94.5, 17.0), (-92.0, 16.5), (-88.5, 14.3), (-86.9, 12.4),
         (-85.8, 11.3), (-84.0, 10.0), (-82.0, 8.6), (-78.5, 8.9), (-77.3, 7.9), NORTH_SA]
# Clovis localities: "from southern Canada to northern Mexico and across the east and west"; outline points conjectural.
CLOVIS_REACH = [(-113.5, 50.5), (-120.0, 46.5), (-119.0, 37.0), (-108.0, 29.0), BUTTERMILK, TOPPER, MEADOWCROFT,
                (-73.0, 42.5), (-83.5, 45.0), ANZICK, BLACKWATER]

PEOPLE = ("Paleo-Indians", "Q888099")
BERINGIA = ("Beringia", "Q190927")
CLOVIS = ("Clovis culture", "Q3485378")


def build() -> dict:
    st = Story()
    st.step("source", "Where the founders came from", "about 24,000-23,000 BCE", """Native American ancestry traces to a mixing of Ancient North Eurasians with an ancient East Asian population, which Jennifer Raff puts at around 25,000 years ago. Where it happened is debated: Lake Baikal in southern Siberia is one candidate, north-eastern Siberia another. People were already far north at the Yana Rhinoceros Horn Site over 31,000 years ago, but site dates across eastern Siberia suggest the cooling that led into the glacial maximum then pushed people south. The same cold lowered the seas and set the stage for the crossing.""",
            date=when(-24000, end=(-23000, 1)), camera={"center": [125.0, 62.0], "zoom": 3.0},
            entities=[ent(*PEOPLE, role="the first Americans' ancestors")])
    st.state("yana", active=True)
    st.put("sib", start=list(BAIKAL), at=list(BAIKAL))

    st.step("chukotka", "To the edge of Asia", "about 24,000-23,000 BCE", """If the standstill model is right, the ancestors moved north-east across Siberia as the last glacial maximum closed in, and gathered at the edge of the continent. The conditions were harsh, and archaeological sites near the maximum are lacking on both the Siberian and the Alaskan side. The reconstruction rests on genetic evidence, not on dated camps.""",
            date=when(-24000, end=(-23000, 1)), camera={"center": [140.0, 61.0], "zoom": 2.8},
            entities=[ent(*PEOPLE, role="migrants")])
    st.state("sib-route", active=True, line=chain(SIB))
    st.put("sib", at=list(CHUKOTKA), move="migrate", via=SIB[1:-1])
    conj(st)

    st.step("early", "Disputed early traces", "about 24,000-17,000 BCE", """Several sites claim a human presence during or before the glacial maximum, and each is argued over. Footprints at White Sands, New Mexico, are dated to between 18,000 and 26,000 years ago, up to 23,000 in a later study. Chiquihuite Cave in Mexico is put at about 26,000, though some doubt its stones are tools. Old Crow Flats and Bluefish Caves in the Yukon, and Pedra Furada in Brazil, are contested too. A long-chronology view takes them seriously, while a short one does not.""",
            date=when(-24000, end=(-17000, 1)), camera={"center": [-95.0, 20.0], "zoom": 2.4},
            entities=[ent("Bluefish Caves", "Q885987", role="disputed early site"),
                      ent("Pedra Furada", "Q2473573", role="disputed early site")])
    st.hide("sib")
    for f in ("white-sands", "chiqui", "bluefish", "pedra", "santa-elina"):
        st.state(f, active=True)

    st.step("standstill", "Standing still in Beringia", "about 23,000-15,000 BCE", """Lowered seas joined north-eastern Siberia to Alaska in a grassy land bridge, Beringia. The standstill hypothesis holds that a founding population stayed there for thousands of years, long enough for distinct American lineages to form. Lake sediments in northern Alaska hint at people there as early as 34,000 years ago. Glaciers walled off the south, and the oldest accepted Alaskan sites are only about 14,000 years old.""",
            date=when(-23000, end=(-15000, 1)), camera={"center": [-168.0, 65.0], "zoom": 4.0},
            entities=[ent(*BERINGIA, role="the land bridge"), ent(*PEOPLE, role="founding population")])
    st.state("beringia", active=True, state="new")
    st.put("beri", start=list(BERINGIA_E), at=list(BERINGIA_E))

    st.step("coast", "The coastal way south", "about 14,000 BCE", """As coastal Alaska and British Columbia lost their ice about 16,000 years ago, a sea-level route opened. Knute Fladmark proposed it in 1979. A marine variant has people travelling mainly by boat, and the kelp highway variant has them exploiting kelp forests, estuaries and reefs along the Pacific Rim from Japan as far as the Andean coast of South America. Rising seas drowned the old shoreline, so sites are hard to find. A rare mitochondrial lineage found along the west coast of the Americas, associated with coastal migration, is indirect support.""",
            date=when(-14000, end=(-13000, 1)), camera={"center": [-135.0, 48.0], "zoom": 3.0},
            entities=[ent(*PEOPLE, role="coastal migrants")])
    st.state("coast-route", active=True, line=chain(COAST1, COAST2))
    st.state("beringia", state="new")
    st.hide("beri")
    st.put("coast", start=list(BERINGIA_E), at=list(COAST2[-1]), move="migrate", via=COAST1 + COAST2[1:-1])
    conj(st)

    st.step("early-sites", "Sites far from Alaska", "about 14,000-13,000 BCE", """By about 15,000 years ago people were living at places far from Beringia. Topper in South Carolina is put at around 16,000 years ago, though human manufacture of its oldest artifacts is not proven, and the Buttermilk Creek Complex in Texas and Meadowcroft Rockshelter in Pennsylvania are both compatible with about 15,000. Recent studies date the opening of the inland ice-free corridor to around 13,800 years ago, later than these sites. Such dates are why the old Clovis-first model was abandoned.""",
            date=when(-14000, end=(-13000, 1)), camera={"center": [-95.0, 25.0], "zoom": 2.8},
            entities=[ent("Meadowcroft Rockshelter", "Q1896118", role="early site"),
                      ent("Topper", "Q1991259", role="early site"),
                      ent("Buttermilk Creek Complex", "Q919168", role="early site")])
    for f in ("meadowcroft", "topper", "buttermilk", "paisley"):
        st.state(f, active=True)
    st.state("coast-route", line=chain(COAST1, COAST2, COAST3))
    st.put("coast", at=list(COAST3[-1]), move="migrate", via=COAST3[1:-1])
    conj(st)

    st.step("monte-verde", "Monte Verde in southern Chile", "about 12,500 BCE", """Monte Verde II, near Puerto Montt, is generally dated to about 14,500 years ago. It is a camp of wooden tent-like structures, sealed by peat, where people worked rope and skins and ate seaweed, tubers, nuts, and extinct gomphothere and llama. It lay roughly 60 km from the coast then. It is largely accepted, though not without dissent, as showing that people lived in the far south at least 1,000 years before Clovis. An older layer, Monte Verde I, at 18,500 years, is much more doubtful, and a 2026 study argues the camp itself is mid-Holocene, a claim others contest.""",
            date=when(-12500, end=(-12000, 1)), camera={"center": [-72.0, -20.0], "zoom": 2.8},
            entities=[ent(*PEOPLE, role="settlers of the far south")])
    st.state("coast-route", line=chain(COAST1, COAST2, COAST3, COAST4))
    st.state("monte-verde", active=True)
    st.put("coast", at=list(MONTE_VERDE), move="migrate", via=COAST4[1:-1])
    conj(st)
    st.note(offset(MONTE_VERDE, east=-600_000, north=0), "Monte Verde II, about 14,500 years ago", "label")

    st.step("corridor", "The inland corridor question", "about 12,000-11,000 BCE", """The textbook route ran between the Laurentide and Cordilleran ice sheets, in what is now Alberta and British Columbia. A 2016 study found the corridor was slowly taken over by spruce and pine forest, and judged a crossing there unlikely to predate the earliest Clovis sites by much. On that view the Clovis people came from the south, perhaps tracking bison. Mark Swisher's cosmogenic exposure dating suggests an older ice-free corridor existed about 25,000 years ago, and he links sites such as Monte Verde, Meadowcroft and Paisley Caves to it.""",
            date=when(-12000, end=(-11000, 1)), camera={"center": [-120.0, 52.0], "zoom": 3.6},
            entities=[ent(*PEOPLE, role="possible inland travellers")])
    st.hide("coast")
    st.state("in-route", active=True, line=chain(IN1))
    st.state("swan", active=True)
    st.put("inland", start=list(BERINGIA_E), at=list(IN1[-1]), move="migrate", via=IN1[1:-1])
    conj(st)

    st.step("clovis", "Clovis on the Plains", "about 11,000 BCE", """Clovis culture appears across North America with its fluted spear points and mammoth hunting. Its sites are known from southern Canada to northern Mexico, in both the east and the west of the continent. Radiocarbon dates cluster around 13,000 years ago, and pre-Clovis dates now show it was not the first. Whether it spread from northern groups, southern ones, or an earlier population is argued.""",
            date=when(-11000, end=(-10500, 1)), camera={"center": [-102.0, 40.0], "zoom": 3.8},
            entities=[ent(*CLOVIS, role="the widespread toolmaking tradition")])
    st.state("in-route", line=chain(IN1, IN2))
    st.state("blackwater", active=True)
    st.state("clovis-area", active=True, state="new", area=hull(*CLOVIS_REACH, km=60))
    st.put("inland", at=list(BLACKWATER), move="migrate", via=IN2[1:-1])
    conj(st)

    st.step("anzick", "A Clovis child in Montana", "about 11,000-10,500 BCE", """Anzick-1, a young boy buried in Montana with Clovis artifacts, is the only human burial directly associated with Clovis tools. His genome places him in the same population as most modern Native Americans, on the southern branch ancestral to Indigenous peoples of Central and South America. He also carries the mitochondrial subhaplogroup D4h3a, a rare lineage found mainly along the Pacific coast and associated with coastal migration. One burial cannot show which road the ancestors took.""",
            date=when(-11000, end=(-10500, 1)), camera={"center": [-106.0, 40.0], "zoom": 4.0},
            entities=[ent(*CLOVIS, role="burial goods")])
    st.state("anzick", active=True)

    st.step("south", "Into South America", "about 10,500-10,000 BCE", """A number of authors suggest Clovis is ancestral to fluted-point cultures in Central and South America, such as the widespread Fishtail points, and ancestry related to the Clovis boy Anzick-1 was present among early populations of Central and South America by at least 11,000 years ago. South America itself was occupied no later than 14,000 years ago: Taima-Taima in Venezuela, dated to about then, is among the distant sites the coastal model would help explain.""",
            date=when(-10500, end=(-10000, 1)), camera={"center": [-80.0, 5.0], "zoom": 3.0},
            entities=[ent(*PEOPLE, role="spreading across the continents")])
    st.state("south-route", active=True, line=chain(SOUTH))
    st.state("taima", active=True)
    st.hide("inland")
    st.put("south", start=list(BLACKWATER), at=list(NORTH_SA), move="migrate", via=SOUTH[1:-1])
    conj(st)

    st.step("end", "Two continents peopled", "by about 10,000 BCE", """By the end of the glacial age people lived from the Arctic to southern Chile. Rising seas later drowned the Beringian land bridge, by one estimate about 11,000 years ago. Anthropologists call those people Paleo-Indians. The exact paths, the number of waves and the dates of arrival stay open: each new site or genome, from footprints in New Mexico to camps in Chile, can move the horizon of the first arrival.""",
            date=when(-10000), camera={"center": [-85.0, 10.0], "zoom": 2.2},
            entities=[ent(*PEOPLE, role="the first Americans"), ent(*BERINGIA, role="the land bridge, later drowned by rising seas")])
    st.hide("south")

    features = [
        march("sib-route", "Siberian approach (reconstructed)", chain(SIB), route_kind="migration"),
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
        region("clovis-area", "spread", "Clovis-period tool reach", hull(*CLOVIS_REACH, km=40), side="p"),
    ]
    return st.doc(
        schema=3, slug="peopling-of-the-americas", kind="migration",
        entity={"name": "peopling of the Americas", "wikidata": "Q13925462"},
        title="Peopling of the Americas, about 24,000-10,000 BCE", date_label="about 24,000-10,000 BCE", year=-24000,
        period={"start": {"year": -24000}, "end": {"year": -10000}},
        camera={"center": [-120.0, 40.0], "zoom": 2.0},
        intro="""The first people reached the Americas from north-eastern Asia, crossing or skirting the land bridge of Beringia that the lowered seas of the last glacial maximum exposed, and then spreading across two continents. Scholars agree on that outline and on little else. Some sites claim human presence before the glacial maximum, others set arrival after it. One route follows the Pacific coast, another an inland corridor between ice sheets. This story follows the ancestors from Siberia, through the standstill in Beringia, to early sites such as Monte Verde and the Clovis culture, with every route and date an estimate.""",
        outcome="By about 10,000 BCE people lived across both Americas, from Beringia to southern Chile. The old Clovis-first model has since given way to earlier, debated arrivals.",
        uncertainty="""All routes, group positions and areas are reconstructions, not traced journeys. Dates convert years-ago as 1950 minus N, rounded. Jennifer Raff puts the ancestral mixing at around 25,000 years ago; Grebenyuk puts the mixing in north-eastern Siberia after 20,000 BP. Paternal DNA does not support the Beringian standstill. Yana is dated to 31,300 BP or to around 32,000 cal BP. Pre-glacial-maximum claims (Bluefish, Old Crow, Chiquihuite, Pedra Furada, Santa Elina, White Sands) are disputed; David J. Meltzer stresses that no verified site older than 16,000 years is accepted by the academic community at large. White Sands dates are still debated; a 2025 study gives more than 23,600 to 17,000 calibrated years BP. Monte Verde II is generally put at 14,500 years ago, and 1982 radiocarbon dates gave the site 14,800 BP. Monte Verde I's dates of 18,500 cal BP and 33,000 BP are controversial, and Surovell et al. (2026) argue the camp is middle Holocene, which Dillehay and others contest. The ice-free corridor's opening is put at 13,000 to 12,000 BP, or around 13,800 ± 500 years ago in recent studies. Anzick-1 is dated to 12,500 years ago in one account and to about 12,990-12,840 years BP in another. The land bridge's final submergence is estimated at around 11,000 years BP; another account has the bridge existing until 12,000 BCE. Chiquihuite and the Clovis type area are approximate points, and the Beringia and Clovis areas are rough outlines.""",
        legend=[{"swatch": "#b45309", "label": "Migration route (reconstructed)", "style": "line"},
                {"swatch": "#0f766e", "label": "Archaeological site", "style": "dot"},
                {"swatch": "#7c3aed", "label": "Reconstructed area", "style": "fill"}],
        sources=[{"title": "Peopling of the Americas - Wikipedia", "url": "https://en.wikipedia.org/wiki/Peopling_of_the_Americas", "kind": "web"},
                 {"title": "Monte Verde - Wikipedia", "url": "https://en.wikipedia.org/wiki/Monte_Verde", "kind": "web"},
                 {"title": "Clovis culture - Wikipedia", "url": "https://en.wikipedia.org/wiki/Clovis_culture", "kind": "web"},
                 {"title": "Paleo-Indians - Wikipedia", "url": "https://en.wikipedia.org/wiki/Paleo-Indians", "kind": "web"},
                 {"title": "Beringia - Wikipedia", "url": "https://en.wikipedia.org/wiki/Beringia", "kind": "web"},
                 {"title": "Topper site - Wikipedia", "url": "https://en.wikipedia.org/wiki/Topper_site", "kind": "web"},
                 {"title": "Yana Rhinoceros Horn Site - Wikipedia", "url": "https://en.wikipedia.org/wiki/Yana_Rhinoceros_Horn_Site", "kind": "web"}],
        sides=[{"id": "p", "name": "Paleo-Indians", "color": "#b45309", "polity": {"name": PEOPLE[0], "wikidata": PEOPLE[1]}}],
        units=[{"id": "sib", "side": "p", "kind": "group", "label": "Ancestors in Siberia"},
               {"id": "beri", "side": "p", "kind": "group", "label": "Founders in Beringia"},
               {"id": "coast", "side": "p", "kind": "group", "label": "Coastal travellers"},
               {"id": "inland", "side": "p", "kind": "group", "label": "Inland travellers"},
               {"id": "south", "side": "p", "kind": "group", "label": "Groups moving south"}],
        features=features,
    )
