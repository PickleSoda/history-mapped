"""The Bantu expansion, c. 1500 BC to AD 500 — map story builder (schema 3, migration).

Anchors: Shum Laka, Urewe, Kwale, Mambilla, Nok and the Zambezi come from Wikidata P625 via `research`.
Every other waypoint (rainforest rivers, lakes, coastal capes) is a rounded point on a named geographic
feature and is reconstructed. Facts from Wikipedia "Bantu expansion" (lead, Theories on expansion,
Pre-expansion-era demography, History and development, Interactions, Criticism), read through `research`.
All routes and regions here are conjectural: they show the mainstream stream model, not traced paths.
"""

from pipeline.map_stories.geo import hull_region
from pipeline.map_stories.layout import Story, ent, route, when

SHUM_LAKA = [10.0778, 5.8586]
MAMBILLA = [11.7224, 7.3298]
NOK = [8.016, 9.503]
UREWE = [34.3376, -0.0474]
KWALE = [39.4603, -4.1744]
ZAMBEZI = [24.3083, -11.3702]

W_ROUTE = [SHUM_LAKA, [10.0, 4.3], [9.7, 3.0], [9.5, 1.0], [10.8, -1.5], [12.0, -4.0], [13.5, -7.0], [15.0, -10.5], [15.6, -12.5]]
RIVER_ROUTE = [[10.8, -1.5], [13.0, -1.0], [15.5, -3.0], [17.0, -6.0]]
E_ROUTE = [MAMBILLA, [13.5, 5.5], [16.5, 4.6], [20.5, 4.0], [25.0, 3.6], [29.5, 2.2], [31.0, 0.5], [32.5, -0.5], UREWE]
GL_WEST = [[30.5, -2.0], [28.5, -4.5], [25.0, -6.0], [21.5, -8.0], [18.5, -9.5]]
GL_SOUTH = [[31.0, -3.0], [30.0, -7.5], [29.5, -11.5], [28.3, -15.5], [28.5, -19.5], [29.5, -23.5]]
COAST = [UREWE, [37.0, -2.8], KWALE, [39.0, -6.5], [39.2, -9.5], [40.0, -12.5], [36.5, -17.5], [34.5, -22.0], [33.5, -25.0], [31.0, -29.3]]

HOMELAND = hull_region([SHUM_LAKA, MAMBILLA, [9.3, 5.0], [12.5, 6.0]], 60)
W1 = hull_region([SHUM_LAKA, [9.7, 3.0], [11.5, 3.8], [11.5, 6.5]], 70)
W2 = hull_region([SHUM_LAKA, [9.5, 1.0], [12.0, -4.0], [14.0, -0.5], [12.5, 5.0]], 80)
W3 = hull_region([SHUM_LAKA, [12.0, -4.0], [15.6, -12.5], [17.0, -6.0], [14.0, 0.0], [12.0, 4.5]], 90)
E1 = hull_region([MAMBILLA, [16.5, 4.6], [20.5, 4.0], [20.5, 6.0], [13.5, 6.5]], 70)
E2 = hull_region([MAMBILLA, [20.5, 4.0], [29.5, 2.2], [32.5, -0.5], [30.0, 5.0], [20.0, 6.0]], 80)
GL = hull_region([[30.5, -2.0], [32.5, -0.5], UREWE, [31.5, -3.5], [30.5, -3.5]], 70)
GLW = hull_region([[30.5, -2.0], [25.0, -6.0], [18.5, -9.5], [17.0, -6.0], [22.0, -4.0]], 80)
S1 = hull_region([UREWE, KWALE, [39.0, -6.5], [30.0, -7.5], [31.0, -3.0]], 80)
S2 = hull_region([KWALE, [39.2, -9.5], [40.0, -12.5], [29.5, -11.5], [28.3, -15.5], [30.0, -7.5]], 80)
S3 = hull_region([[28.3, -15.5], [36.5, -17.5], [34.5, -22.0], [31.0, -29.3], [28.5, -24.0], [28.5, -19.5]], 60)


CHRONICLE = "bantu-iron-age-and-azania-c-30-bce-500-ce"
CHRONICLE_ENTRIES = {"urewe": 4, "southern-africa": 18, "limpopo": 35}


def build() -> dict:
    st = Story()

    # 1 ── c. 1500 BC
    st.step("homeland", "The homeland on the Cameroon highlands", "from c. 1500 BC", """
        Linguists place the Proto-Bantu speakers on the highlands between southern Nigeria and Cameroon, where the
        Mambilla region is read as a remnant of the Bantu who stayed home. Shum Laka rockshelter in western
        Cameroon holds the oldest pottery found in a Bantu-speaking area, from about 5000 BC. These were villagers
        who grew oil palm, nuts and grains and perhaps yams, kept goats and guinea fowl, and fished from boats. Here the
        map begins; the first millennia of slow movement are mostly unwritten in the ground.""",
        date=when(-1500, end=(-1200,)), camera={"center": [14.0, 2.0], "zoom": 4.4},
        entities=[ent("Bantu expansion", "Q130251", role="the migrations followed here"), ent("Shum Laka", "Q10667178", role="oldest pottery, c. 5000 BC"),
                  ent("Nok culture", "Q927291", role="iron-using neighbour to the north")])
    st.state("homeland", active=True)
    st.put("w-group", at=SHUM_LAKA, mlabel="Proto-Bantu villagers")

    # 2 ── -1500..-1000
    st.step("western-stream", "The Western Stream feels its way south", "c. 1500–1000 BC", """
        The Western Stream is thought to have begun between 5000 and 3000 BC and moved very slowly, reaching central
        Cameroon only about 1500 BC. Without iron axes the dense forest was hard to clear, so settlers probably kept to
        the Atlantic coast and the great Congo rivers, and may have used boats to reach the southern end of the
        rainforest. Climate change that thinned the forest between 2000 and 500 BC probably eased the way.""",
        date=when(-1500, end=(-1000,)), camera={"center": [12.0, 0.0], "zoom": 5.0},
        entities=[ent("Congo Basin", role="the rainforest to be skirted")])
    st.state("w-coast", active=True, line=route(*W_ROUTE[:6]))
    st.state("extent-west", active=True, area=W2)
    st.put("w-group", start=SHUM_LAKA, move="migrate", via=W_ROUTE[1:4], at=W_ROUTE[4], conjectural=True)

    # 3 ── -1000..-500 Eastern stream
    st.step("eastern-stream", "The Eastern Stream turns along the forest edge", "c. 1000–500 BC", """
        The Eastern Stream is thought to have set out later. It went east, perhaps along the northern edge of the
        rainforest or up the Ubangi River, through the open country where forest meets savanna. Because the
        sources only fix its arrival near Lake Victoria by about 500 BC, the path across the northern Congo
        Basin is drawn as a plausible line and no more.""",
        date=when(-1000, end=(-500,)), camera={"center": [20.0, 3.0], "zoom": 4.6})
    st.state("e-north", active=True, line=route(*E_ROUTE[:7]))
    st.state("extent-east", active=True, area=E1)
    st.put("e-group", start=MAMBILLA, move="migrate", via=E_ROUTE[1:5], at=E_ROUTE[6], conjectural=True)

    # 4 ── -500 Urewe
    st.step("urewe", "Urewe and the iron smelters", "c. 500 BC", """
        Urewe pottery shows Bantu speakers west of Lake Victoria by about 500 BC, and the site on the Kenyan
        shore of the lake gives the culture its name. The Great Lakes were one of Africa's oldest iron-smelting
        centres, and by the first century BC the smiths there could forge carbon steel. Iron tools suited
        forest clearing and farming of new soils, which the older models treated as the engine of the whole expansion.""",
        date=when(-500, end=(-100,)), camera={"center": [32.0, 0.0], "zoom": 5.6},
        entities=[ent("Urewe", "Q3552272", role="type site of the Urewe pottery"), ent("Lake Victoria", "Q5505", role="Great Lakes core")])
    st.state("e-north", line=route(*E_ROUTE))
    st.state("urewe", active=True)
    st.state("extent-east", area=E2)
    st.state("extent-gl", active=True, area=GL)
    st.put("e-group", move="migrate", via=[E_ROUTE[7]], at=UREWE, conjectural=True)
    st.hide("w-group")

    # 5 ── -500 W stream southern fringe
    st.step("southern-fringe", "The Western Stream clears the rainforest", "c. 500 BC", """
        By about 500 BC the Western Stream had reached the southern fringe of the rainforest, and
        settlements are traced toward central Angola. The river corridors of the Congo system and the coast
        probably carried them, though archaeologists warn that the evidence in the forest itself is thin and
        scattered. Pygmy hunter-gatherers already lived in these woods, and the newcomers mixed with them.""",
        date=when(-500, end=(-300,)), camera={"center": [15.0, -6.0], "zoom": 4.8})
    st.hide("e-group")
    st.state("w-coast", line=route(*W_ROUTE))
    st.state("w-river", active=True, line=route(*RIVER_ROUTE))
    st.state("extent-west", area=W3)
    st.put("w-group", move="migrate", via=W_ROUTE[5:8], at=W_ROUTE[-1], conjectural=True)

    # 6 ── -400..-100 meets pastoralists
    st.step("herders-and-hunters", "Farmers among herders and foragers", "c. 400–100 BC", """
        East of the forest the settlers met people with different ways: Southern Cushitic herders who had come to
        the Turkana and Tanzania country about 5,000 years ago, Nilo-Saharan herders and Khoisan foragers. Bantu
        speakers may have taken up cattle and sheep from these neighbours, and herding had reached the far south
        centuries before the farmers did. Marriage, borrowing and some conflict followed everywhere.""",
        date=when(-400, end=(-100,)), camera={"center": [34.0, -3.0], "zoom": 5.2})
    st.hide("w-group")
    st.put("s-group", start=UREWE, move="migrate", via=[[31.0, -3.0], [36.0, -3.5]], at=[37.0, -2.8], conjectural=True)
    st.state("extent-gl", area=hull_region([[30.5, -2.0], UREWE, [37.0, -3.0], [35.0, -6.0], [30.5, -5.0]], 80))

    # 7 ── -100..100 two streams
    st.step("two-streams", "From the lakes, one stream west and one south", "c. 100 BC–AD 100", """
        From the Great Lakes the Eastern Stream divided again. One branch went west across the southern Congo
        savanna to meet the Western Stream in the Congo basin and Angola, so the two currents of the migration
        rejoined. The other went south toward eastern and southern Africa. Linguists and archaeologists still
        disagree over how far dates for these splits can be trusted.""",
        date=when(-100, end=(100,)), camera={"center": [26.0, -8.0], "zoom": 4.6})
    st.state("gl-west", active=True, line=route(*GL_WEST))
    st.state("gl-south", active=True, line=route(*GL_SOUTH[:4]))
    st.state("extent-gl", area=GLW)
    st.put("g-west", start=[30.5, -2.0], move="migrate", via=GL_WEST[1:-1], at=GL_WEST[-1], conjectural=True)
    st.put("s-group", start=[37.0, -2.8], move="migrate", via=[[33.0, -4.5], [30.0, -7.5]], at=GL_SOUTH[3], conjectural=True)
    st.put("g-west", state="ready")

    # 8 ── 100 BC..300 AD coast
    st.step("kwale-coast", "Down the East African coast", "100 BC–AD 300", """
        Between about 100 BC and AD 300 Bantu-speaking communities settled the coastal strip at Kwale in Kenya and
        Misasa in Tanzania, where they intermarried with people already living there. The coast and its rivers gave
        a route south that avoided the dry interior. Kwale pottery is the archaeological marker of this line of
        villages, linked with farming and ironworking.""",
        date=when(-100, end=(300,)), camera={"center": [37.0, -6.0], "zoom": 5.2},
        entities=[ent("Kwale", "Q635215", role="coastal Bantu-speaking settlement site")])
    st.state("coast", active=True, line=route(*COAST[:5]))
    st.state("kwale", active=True)
    st.state("extent-south", active=True, area=S1)
    st.hide("g-west")
    st.hide("s-group")
    st.put("c-group", start=UREWE, move="migrate", via=COAST[1:3], at=COAST[4], conjectural=True)

    # 9 ── 300 AD
    st.step("southern-africa", "South to the Zambezi and Natal", "c. AD 300", """
        Pioneer groups pushed south along the coast and reached what is now KwaZulu-Natal by about AD 300, as the
        expansion probably entered South Africa. The Zambezi, a river corridor through the savanna, offered the
        inland way for the other branch. Khoisan-speaking foragers held these lands before, and click sounds in
        southern Bantu languages are read as a trace of the mingling that followed.""",
        date=when(300), camera={"center": [33.0, -22.0], "zoom": 4.3},
        entities=[ent("Zambezi", "Q43106", role="river corridor to the south")])
    st.state("coast", line=route(*COAST))
    st.state("gl-south", line=route(*GL_SOUTH))
    st.state("extent-south", area=S2)
    st.put("c-group", move="migrate", via=COAST[5:9], at=COAST[-1], conjectural=True)
    st.put("s-group", start=GL_SOUTH[3], move="migrate", via=GL_SOUTH[4:5], at=GL_SOUTH[5], conjectural=True)

    # 10 ── 500 AD
    st.step("limpopo", "Limpopo by AD 500", "c. AD 500", """
        By about AD 500 farming settlers had reached the modern Limpopo Province, the far end of the long story
        this map follows. The expansion over about 4,000 years left Bantu languages spoken across most of the
        continent south of the equator and changed the continent's genetic make-up, with local groups
        contributing to the mix in every region. Historians still ask what drove the movement and by what paths.""",
        date=when(500), camera={"center": [30.0, -18.0], "zoom": 4.2})
    st.hide("s-group")
    st.state("extent-south", area=S3)
    st.state("limpopo", active=True)
    st.put("c-group", move="migrate", via=[[31.0, -27.0]], at=[29.5, -23.9], conjectural=True)

    def feat(fid, kind, label, **extra):
        return {"id": fid, "kind": kind, "label": label, "active": False, **extra}

    def rte(fid, label, line):
        return feat(fid, "route", label, route_kind="migration", line=route(*line), conjectural=True, side="bantu")

    def rgn(fid, label, area):
        return feat(fid, "region", label, region_kind="extent", area=area, conjectural=True, side="bantu")

    features = [
        rgn("homeland", "Proto-Bantu homeland", HOMELAND),
        rgn("extent-west", "Western Stream's reach", W1),
        rgn("extent-east", "Eastern Stream's reach", E1),
        rgn("extent-gl", "Great Lakes core", GL),
        rgn("extent-south", "Southern and eastern spread", S1),
        rte("w-coast", "Western Stream: coast and rivers", W_ROUTE),
        rte("w-river", "Congo river corridors", RIVER_ROUTE),
        rte("e-north", "Eastern Stream: forest edge", E_ROUTE),
        rte("gl-west", "Branch west from the lakes", GL_WEST),
        rte("gl-south", "Branch south from the lakes", GL_SOUTH),
        rte("coast", "East African coastal route", COAST),
        feat("urewe", "site", "Urewe", at=UREWE, entity=ent("Urewe", "Q3552272")),
        feat("kwale", "site", "Kwale", at=KWALE, entity=ent("Kwale", "Q635215")),
        feat("limpopo", "site", "Limpopo Province", at=[29.5, -23.9]),
    ]
    # route/region ids start inactive; steps switch them on
    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        chronicle={"slug": CHRONICLE},
        schema=3, slug="bantu-expansion", kind="migration",
        entity={"name": "Bantu expansion", "wikidata": "Q130251"},
        title="The Bantu expansion, c. 1500 BC to AD 500",
        date_label="c. 1500 BC–AD 500", year=-1500,
        period={"start": {"year": -1500}, "end": {"year": 500}},
        camera={"center": [22.0, -6.0], "zoom": 3.6},
        intro=(
            "Over several thousand years, speakers of the Bantu languages spread from the highlands where Nigeria meets "
            "Cameroon across the equatorial forest and on to the Great Lakes, the East African coast and the far south of "
            "the continent. Most scholars describe a Western Stream through and around the Congo rainforest and an Eastern "
            "Stream along its northern edge to the lakes, from which branches ran west and south. Farming, pottery and, "
            "later, iron went with them, and they absorbed or displaced foragers and herders. The sources date the whole "
            "process loosely; every route and area on this map is a reconstruction."
        ),
        outcome="By about AD 500 Bantu-speaking farmers had reached Limpopo, and Bantu languages came to dominate sub-equatorial Africa.",
        uncertainty=(
            "Every route and region is conjectural. The sources fix few places: Shum Laka, the Mambilla highlands, Urewe, Kwale, "
            "central Angola by about 500 BC and KwaZulu-Natal by about 300 AD. Paths through the rainforest, along the forest edge and "
            "down the coast are drawn through rounded points. Dates are broad: the early start (up to 3000 BC) rests on linguistics, "
            "iron appears archaeologically only from about 400 BC, and some scholars argue that pottery sequences and languages "
            "have been wrongly equated and that forest evidence is too sparse. Rival early-split and late-split models are not mapped."
        ),
        legend=[
            {"swatch": "#b45309", "label": "Bantu-speaking settlers (conjectural)", "style": "dot"},
            {"swatch": "#b45309", "label": "Migration route", "style": "line"},
            {"swatch": "#fcd34d", "label": "Area reached", "style": "fill"},
        ],
        sources=[{"title": "Bantu expansion — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bantu_expansion", "kind": "web"}],
        sides=[{"id": "bantu", "name": "Bantu-speaking peoples", "color": "#b45309"}],
        units=[
            {"id": "w-group", "side": "bantu", "kind": "group", "label": "Western Stream"},
            {"id": "e-group", "side": "bantu", "kind": "group", "label": "Eastern Stream"},
            {"id": "g-west", "side": "bantu", "kind": "group", "label": "Branch west"},
            {"id": "s-group", "side": "bantu", "kind": "group", "label": "Branch south"},
            {"id": "c-group", "side": "bantu", "kind": "group", "label": "Coastal branch"},
        ],
        features=features,
    )
