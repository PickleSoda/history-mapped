"""The Bantu expansion, c. 1500 BC to AD 500 — map story builder (schema 3, migration).

Anchors: Shum Laka, Urewe, Kwale, Mambilla and Nok come from Wikidata P625 via `research`; Kagera and the inland
Nkope branch route follow Wikipedia "Urewe" (lead, Chronology). Every other waypoint (rainforest rivers, lakes, coastal capes) is a rounded point on a named geographic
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
# Urewe's earliest dated artefacts are in the Kagera Region of Tanzania, west of Lake Victoria (rounded point).
KAGERA = [31.3, -1.6]
LIMPOPO = [29.5, -23.9]

W_ROUTE = [SHUM_LAKA, [10.0, 4.3], [9.7, 3.0], [9.5, 1.0], [10.8, -1.5], [12.0, -4.0], [13.5, -7.0], [15.0, -10.5], [15.6, -12.5]]
RIVER_ROUTE = [[10.8, -1.5], [13.0, -1.0], [15.5, -3.0], [17.0, -6.0]]
E_ROUTE = [MAMBILLA, [13.5, 5.5], [16.5, 4.6], [20.5, 4.0], [25.0, 3.6], [29.5, 2.2], [30.6, 0.3], KAGERA]
GL_WEST = [[30.5, -2.0], [28.5, -4.5], [25.0, -6.0], [21.5, -8.0], [18.5, -9.5]]
# Inland Nkope branch (Urewe article): southern Tanzania, Malawi, eastern Zambia, Zimbabwe, Limpopo.
GL_SOUTH = [[31.0, -3.0], [32.8, -6.0], [33.6, -9.0], [33.7, -11.5], [32.6, -13.6], [31.0, -17.5], [30.3, -20.5], LIMPOPO]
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




def build() -> dict:
    st = Story()

    # 1 ── c. 1500 BC
    st.step("homeland", "The homeland on the Cameroon highlands", "c. 1500 BC", """
        Bantu specialists place the most likely start of the expansion on the highlands between Cameroon and
        Nigeria, where the Mambilla region is thought to hold remnants of "the Bantu who stayed home"; archaeological work there by
        Jean Hurault and Rigobert Tueché indicates cultural continuity from 3000 BC until today. Shum Laka
        rockshelter in north-western Cameroon holds the oldest pottery found in a Bantu-speaking area, from about
        5000 BC. The Proto-Bantu speakers were villagers who grew oil palm, nuts and grains and perhaps yams, used
        stone tools, kept goats and guinea fowl, and built boats for fishing.""",
        date=when(-1500, end=(-1200,)), camera={"center": [14.0, 2.0], "zoom": 4.4},
        entities=[ent("Bantu expansion", "Q130251", role="the migrations followed here"), ent("Shum Laka", "Q10667178", role="oldest pottery, c. 5000 BC"),
                  ent("Nok culture", "Q927291", role="culture to the north in central Nigeria, perhaps from c. 1500 BC")])
    st.state("homeland", active=True)
    st.put("w-group", at=SHUM_LAKA, mlabel="Proto-Bantu villagers")

    # 2 ── -1500..-1000
    st.step("western-stream", "The Western Stream feels its way south", "c. 1500–1000 BC", """
        The Western Stream is thought to have begun between 5000 and 3000 BC and moved very slowly, reaching central
        Cameroon only about 1500 BC. Without iron tools the forest was hard to clear, so settlers probably followed
        the coast and the major rivers of the Congo system southward, and may also have gone by sea to reach the
        southern end of the rainforest. Climate change that degraded the forest between 2000 and 500 BC is thought
        to have eased the way.""",
        date=when(-1500, end=(-1000,)), camera={"center": [12.0, 0.0], "zoom": 5.0},
        entities=[ent("Congo Basin", role="the rainforest the stream passed through")])
    st.state("w-coast", active=True, line=route(*W_ROUTE[:6]))
    st.state("extent-west", active=True, area=W2)
    st.put("w-group", start=SHUM_LAKA, move="migrate", via=W_ROUTE[1:4], at=W_ROUTE[4], conjectural=True)

    # 3 ── -1000..-500 Eastern stream
    st.step("eastern-stream", "The Eastern Stream turns along the forest edge", "c. 1000–500 BC", """
        The Eastern Stream is thought to have set out later than the Western. It went east, perhaps along the
        northern edge of the rainforest or along the Ubangi River. Only its arrival west of Lake Victoria by
        about 500 BC is fixed; its path across the northern Congo Basin is a reconstruction.""",
        date=when(-1000, end=(-500,)), camera={"center": [20.0, 3.0], "zoom": 4.6})
    st.state("e-north", active=True, line=route(*E_ROUTE[:7]))
    st.state("extent-east", active=True, area=E1)
    st.put("e-group", start=MAMBILLA, move="migrate", via=E_ROUTE[1:6], at=E_ROUTE[6], conjectural=True)

    # 4 ── -500 Urewe
    st.step("urewe", "Urewe and the iron smelters", "c. 500 BC", """
        Urewe pottery shows Bantu speakers west of Lake Victoria by about 500 BC. The Urewe culture's earliest
        dated artefacts lie in the Kagera Region of Tanzania, and it spread round the lake as far east as western
        Kenya. It was one of Africa's oldest iron-smelting centres, and by the first century BC Bantu-speaking
        communities in the Great Lakes region could forge carbon steel. Older models had held that farming,
        pottery and iron, by opening new ecological zones, caused the whole expansion.""",
        date=when(-500, end=(-100,)), camera={"center": [32.0, 0.0], "zoom": 5.6},
        entities=[ent("Urewe", "Q3552272", role="Iron Age culture round Lake Victoria"), ent("Lake Victoria", "Q5505", role="Great Lakes core")])
    st.state("e-north", line=route(*E_ROUTE))
    st.state("urewe", active=True)
    st.state("extent-east", area=E2)
    st.state("extent-gl", active=True, area=GL)
    st.put("e-group", move="migrate", at=KAGERA, conjectural=True)
    st.hide("w-group")

    # 5 ── -500 W stream southern fringe
    st.step("southern-fringe", "The Western Stream clears the rainforest", "c. 500 BC", """
        By about 500 BC the Western Stream had reached the southern fringe of the rainforest, and
        settlements are traced toward central Angola. The river corridors of the Congo system and the coast
        probably carried them, though Manfred Eggert calls the archaeological record in the Central African
        rainforest extremely spotty. Pygmy foragers probably already lived in these woods, and the newcomers
        mixed and often intermarried with them.""",
        date=when(-500, end=(-300,)), camera={"center": [15.0, -6.0], "zoom": 4.8})
    st.hide("e-group")
    st.state("w-coast", line=route(*W_ROUTE))
    st.state("w-river", active=True, line=route(*RIVER_ROUTE))
    st.state("extent-west", area=W3)
    st.put("w-group", move="migrate", via=W_ROUTE[5:8], at=W_ROUTE[-1], conjectural=True)

    # 6 ── -400..-100 meets pastoralists
    st.step("herders-and-hunters", "Farmers among herders and foragers", "c. 400–100 BC", """
        East of the forest the settlers met people with different ways: Southern Cushitic herders who had settled
        around Lake Turkana and in parts of Tanzania from about 5,000 years ago, Nilo-Saharan herders and Khoisan
        foragers. Bantu speakers may have taken up livestock keeping from Cushitic- and Nilotic-speaking
        neighbours, and herding had reached the far south several centuries before Bantu-speaking migrants did.
        With hunter-gatherers intermarriage was common and languages and technologies were shared, and oral
        traditions suggest that displacement was sometimes the result of conflict.""",
        date=when(-400, end=(-100,)), camera={"center": [34.0, -3.0], "zoom": 5.2})
    st.hide("w-group")
    st.put("s-group", start=KAGERA, move="migrate", via=[[31.5, -3.2], [33.5, -3.7]], at=[37.0, -2.8], conjectural=True)
    st.state("extent-gl", area=hull_region([[30.5, -2.0], UREWE, [37.0, -3.0], [35.0, -6.0], [30.5, -5.0]], 80))

    # 7 ── -100..100 two streams
    st.step("two-streams", "From the lakes, one stream west and one south", "c. 100 BC–AD 100", """
        From the Great Lakes the Eastern Stream divided again. One branch went west to meet the Western Stream
        in what is now the DR Congo and Angola, so the two currents of the migration rejoined. The other went
        south and spread across eastern and southern Africa. There is consensus that there were multiple
        dispersal events, but it is unclear whether the first was a single migration or several smaller
        dispersals at different times.""",
        date=when(-100, end=(100,)), camera={"center": [26.0, -8.0], "zoom": 4.6})
    st.state("gl-west", active=True, line=route(*GL_WEST))
    st.state("gl-south", active=True, line=route(*GL_SOUTH[:4]))
    st.state("extent-gl", area=GLW)
    st.put("g-west", start=[30.5, -2.0], move="migrate", via=GL_WEST[1:-1], at=GL_WEST[-1], conjectural=True)
    st.put("s-group", start=[37.0, -2.8], move="migrate", via=[[34.5, -5.5], GL_SOUTH[2]], at=GL_SOUTH[3], conjectural=True)
    st.put("g-west", state="ready")

    # 8 ── 100 BC..300 AD coast
    st.step("kwale-coast", "Down the East African coast", "100 BC–AD 300", """
        Between about 100 BC and AD 300 Bantu-speaking communities settled the coastal strip at Kwale in Kenya and
        Misasa in Tanzania, where they integrated and intermarried with the communities already living there.
        The Urewe tradition, recognised as the first Iron Age community to reach southern Africa, went partly
        by a Kwale branch associated with the eastern coast from Kenya down to KwaZulu-Natal.""",
        date=when(-100, end=(300,)), camera={"center": [37.0, -6.0], "zoom": 5.2},
        entities=[ent("Kwale", "Q635215", role="modern town in the coastal Kwale area")])
    st.state("coast", active=True, line=route(*COAST[:5]))
    st.state("kwale", active=True)
    st.state("extent-south", active=True, area=S1)
    st.hide("g-west")
    st.hide("s-group")
    st.put("c-group", start=UREWE, move="migrate", via=COAST[1:3], at=COAST[4], conjectural=True)

    # 9 ── 300 AD
    st.step("southern-africa", "South to KwaZulu-Natal", "c. AD 300", """
        Pioneer groups pushed south along the coast and reached what is now KwaZulu-Natal by about AD 300, as the
        expansion probably entered South Africa. Inland, a Nkope branch of the Urewe tradition ran from
        southern Tanzania through Malawi and eastern Zambia into Zimbabwe. Khoisan-speaking peoples lived in
        southern Africa before them, and click sounds in southern Bantu languages are read as a trace of the
        mingling that followed.""",
        date=when(300), camera={"center": [33.0, -22.0], "zoom": 4.3})
    st.state("coast", line=route(*COAST))
    st.state("gl-south", line=route(*GL_SOUTH[:7]))
    st.state("extent-south", area=S2)
    st.put("c-group", move="migrate", via=COAST[5:9], at=COAST[-1], conjectural=True)
    st.put("s-group", start=GL_SOUTH[3], move="migrate", via=GL_SOUTH[4:6], at=GL_SOUTH[6], conjectural=True)

    # 10 ── 500 AD
    st.step("limpopo", "Limpopo by AD 500", "c. AD 500", """
        By about AD 500 pioneer groups had reached the modern Limpopo Province, where there is evidence of the
        inland Nkope branch arriving. The expansion, believed to have begun about 4000 BC, left closely
        related Bantu languages spoken across much of sub-Equatorial Africa and radically reshaped the
        continent's genetic structure, with Bantu speakers receiving significant gene flow from local groups in
        the regions they entered; in Angola, evidence of such admixture is lacking. The cause of the movement
        and the directions it took are still unclear.""",
        date=when(500), camera={"center": [30.0, -18.0], "zoom": 4.2})
    st.state("gl-south", line=route(*GL_SOUTH))
    st.state("extent-south", area=S3)
    st.state("limpopo", active=True)
    st.put("s-group", move="migrate", at=LIMPOPO, conjectural=True)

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
        feat("limpopo", "site", "Limpopo Province", at=LIMPOPO),
    ]
    # route/region ids start inactive; steps switch them on

    return st.doc(
        schema=3, slug="bantu-expansion", kind="migration",
        entity={"name": "Bantu expansion", "wikidata": "Q130251"},
        title="The Bantu expansion, c. 1500 BC to AD 500",
        date_label="c. 1500 BC–AD 500", year=-1500,
        period={"start": {"year": -1500}, "end": {"year": 500}},
        camera={"center": [22.0, -6.0], "zoom": 3.6},
        intro=(
            "Over several thousand years, speakers of the Bantu languages spread from the highlands where Nigeria meets "
            "Cameroon across the equatorial forest and on to the Great Lakes, the East African coast and the far south of "
            "the continent. The expansion is believed to have run from about 4000 BC to AD 500; by about 1500 BC the "
            "Western Stream had only reached central Cameroon. Linguistic analysis suggests two currents: a Western Stream "
            "south along the Atlantic coast or the rivers through the Congo rainforest, and an Eastern Stream east along the "
            "forest's northern edge or the Ubangi River to the lakes, from which branches ran west and south. Farming, pottery "
            "and, later, iron went with them, and they absorbed or displaced hunter-gatherer and pastoralist groups. The "
            "dates are loose, and the routes and areas are reconstructions."
        ),
        outcome=(
            "By about AD 500 Bantu-speaking pioneers had reached the modern Limpopo Province, and closely related Bantu "
            "languages were spoken across much of sub-Equatorial Africa."
        ),
        uncertainty=(
            "Every route and region is conjectural. Few places and dates are fixed: Shum Laka, the Mambilla region, central "
            "Cameroon by about 1500 BC, central Angola and the land west of Lake Victoria by about 500 BC, Kwale and Misasa "
            "between about 100 BC and AD 300, KwaZulu-Natal by about AD 300 and Limpopo Province by about AD 500. Paths "
            "through the rainforest, along the forest edge and down the coast are reconstructions, not traced routes. Dates "
            "are broad: the expansion as a whole is believed to span about 4000 BC to AD 500, sites south of Shum Laka "
            "suggest the Western Stream began between 5000 and 3000 BC, and a 2023 genetic study of 1,487 Bantu speakers "
            "placed the expansion about 4,000 years ago in western Africa. Definitive evidence of iron use appears only "
            "from about 400 BC. For the far south, one account has pioneer groups reach KwaZulu-Natal along the coast by "
            "AD 300 and Limpopo Province by AD 500; another dates pioneers of the coastal Kwale branch in KwaZulu-Natal to "
            "between AD 200 and 300, and evidence of the inland Nkope branch reaching Limpopo Province to AD 400. Manfred "
            "Eggert calls the archaeological record in the Central African rainforest extremely spotty, and Seidensticker "
            "(2024) argues that the prevailing model wrongly treats the earliest pottery in an area as evidence of the "
            "earliest Bantu speakers. In Angola a lack of evidence for admixture has led to speculation that the earlier "
            "population was replaced, but there is not enough evidence to decide."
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
