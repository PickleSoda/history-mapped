"""Doukhobor migration from the Caucasus via Cyprus to Canada, 1841-1899 — map story builder (schema 3, migration).
Sources: Wikipedia "Doukhobors" (Transcaucasian exile, Religious revival and crises, First emigrants, Canadian prairies, Loss of land rights),
read through `brief` and `research`.
Anchors: towns from their P625 / `places`; reconstructed: every sea and rail route, the Atlantic landfall, the extent hulls of settlement.
Left out: later migrations (to 1938) and everything after 1899, kept to the intro and outcome."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

MELITOPOL = (35.375, 46.848)
AKHALKALAKI = (43.485, 41.408)
TIFLIS = (44.801, 41.693)
KARS = (43.096, 40.607)
SALEKHARD = (66.615, 66.53)
BATUMI = (41.636, 41.651)
LIMASSOL = (33.033, 34.685)
LARNACA = (33.624, 34.924)
HALIFAX = (-63.586, 44.649)
MONTREAL = (-73.57, 45.5)
WINNIPEG = (-97.138, 49.896)
YORKTON = (-102.461, 51.212)
KAMSACK = (-101.895, 51.565)
ROSTHERN = (-106.335, 52.664)
SASKATOON = (-106.661, 52.132)

BLACK = [BATUMI, (38.0, 42.2), (32.0, 42.0), (29.3, 41.3), (28.3, 40.5), (26.3, 40.1)]
TO_CYPRUS = [(26.3, 40.1), (25.4, 37.6), (27.3, 35.6), (30.5, 35.0), LIMASSOL]
TO_ATLANTIC = [(26.3, 40.1), (25.4, 37.6), (22.5, 35.6), (18.0, 36.6), (11.8, 37.6), (8.0, 38.1), (2.0, 37.7), (-2.0, 36.2), (-5.4, 36.0), (-15.0, 38.0), (-35.0, 43.0), (-52.5, 45.8), (-58.0, 44.2), HALIFAX]
FROM_CYPRUS = [LIMASSOL, (30.5, 35.0), (25.0, 34.6), (18.0, 36.2)]
RAIL = [HALIFAX, MONTREAL, (-80.0, 46.5), (-88.0, 48.5), WINNIPEG, YORKTON]
EXILE = [(44.8, 41.7), (46.0, 48.0), (58.0, 60.0), SALEKHARD]
RESETTLE = [MELITOPOL, (38.5, 44.5), (41.5, 43.2), AKHALKALAKI]

RUSSIA = ("Russian Empire", "Q34266")
CANADA = ("Dominion of Canada", "Q16")
QUAKERS = ("Quakers", "Q170208")
TOLSTOY = ("Leo Tolstoy", "Q7243")
VERIGIN = ("Peter Verigin", "Q4107818")
DOUKH = ("Doukhobors", "Q1144579")


def build() -> dict:
    st = Story()

    st.step("exile", "Sent to the Caucasus", "1841–1845",
            """Tsar Nicholas I wanted the Doukhobors absorbed into the state church and its army. His decree of 1830 sent the able-bodied of the dissenting sects into the Caucasus forces and moved their families to the empire's new Transcaucasian lands. Between 1841 and 1845 about 5,000 Doukhobors were resettled in Georgia, mainly in Akhalkalaki district of Tiflis Governorate, where they founded villages with Russian names such as Gorelovka and Bogdanovka. The route from the Melitopol area is a straight reconstruction.""",
            date=when(1841, end=(1845, 12)), camera={"center": [40.0, 44.0], "zoom": 4.2},
            entities=[ent(*RUSSIA, role="ruled and exiled them", show=True), ent(*DOUKH, role="resettled community")])
    st.state("exile-route", active=True, line=chain(RESETTLE))
    st.state("melitopol", active=True)
    st.state("akhalkalaki", active=True)
    st.state("settled", active=True, area=hull(AKHALKALAKI, TIFLIS, (44.6, 41.2), km=45))
    st.put("main", start=list(MELITOPOL), at=list(AKHALKALAKI), move="migrate", via=RESETTLE[1:-1])
    conj(st)

    st.step("verigin", "Verigin arrested", "January 1887",
            """After Lukerya Kalmykova died in 1886, about 20,000 Doukhobors lived in Transcaucasia and a quarrel over leadership split them. Most accepted Peter Verigin, her chosen heir, but a minority backed rivals with the local authorities on their side. On 26 January 1887 police arrested Verigin and exiled him to Obdorsk in Siberia. From there he sent instructions that shaped the community's stand: no tobacco or alcohol, shared property and refusal of military service. Universal conscription reached the region the same year.""",
            date=when(1887, 1), camera={"center": [55.0, 53.0], "zoom": 3.0},
            entities=[ent(*VERIGIN, role="leader, exiled", show=False), ent(*RUSSIA, show=True)])
    st.state("exile-route", line=chain(RESETTLE))
    st.state("verigin-route", active=True, line=chain(EXILE))
    st.state("salekhard", active=True)
    st.state("tiflis", active=True)
    st.put("verigin-u", start=list(TIFLIS), at=list(SALEKHARD), move="march", via=EXILE[1:-1])
    conj(st)

    st.step("burning", "The burning of the arms", "June 1895",
            """Following Verigin's instructions, about 7,000 of the most zealous Doukhobors, roughly a third of those in the three Transcaucasian governorates, destroyed their weapons and refused to serve. They gathered on the night of 28 to 29 June 1895 (10 to 11 July in the Gregorian calendar) to burn their guns while singing psalms. Cossacks arrested and beat them, then quartered troops in their villages. About 4,000 were scattered to other parts of Georgia, and many died of hunger and exposure.""",
            date=when(1895, 6), camera={"center": [44.0, 41.5], "zoom": 5.5},
            entities=[ent(*RUSSIA, role="persecuting state", show=True), ent(*DOUKH, show=False)])
    st.state("settled", state="contested")
    st.hide("verigin-u")
    st.state("burning", active=True, state="burning")
    st.state("kars", active=True)
    st.put("main", at=[44.0, 41.3], move="march")
    st.note(AKHALKALAKI, "About 7,000 burn their arms", "event")

    st.step("permission", "Leave, with conditions", "1897",
            """International attention to the persecution led the Russian government in 1897 to allow the Doukhobors to go, on three terms. They could never return, they paid their own fare, and leaders in prison or Siberian exile had to finish their sentences first. This left the community without its head for the first crossing. Money came from outside, since the Quakers and Tolstoyans paid most passage costs. Tolstoy gave the royalties of Resurrection and other works, and raised about 30,000 rubles, half the fund.""",
            date=when(1897), camera={"center": [44.0, 41.5], "zoom": 4.6},
            entities=[ent(*QUAKERS, role="helped fund passage"), ent(*TOLSTOY, role="raised half the fund"), ent(*RUSSIA, show=True)])
    st.state("burning", state="recovered")
    st.state("batumi", active=True)
    st.put("main", at=list(BATUMI), move="march", via=[(43.0, 41.5)])
    conj(st)

    st.step("cyprus", "To Cyprus", "Second half of 1898",
            """The first destination was Cyprus. The island was nominally Ottoman but had been administered by Britain since 1878, which made a Russian dissenter colony politically touchy. Quaker assurances and financial guarantees won the officials over, and over 1,000 Doukhobors founded farming settlements on the island from the second half of 1898. They sailed from the Black Sea coast through the Bosphorus and across the eastern Mediterranean. The port of embarkation and the sea route are inferred.""",
            date=when(1898, 7, end=(1898, 12)), camera={"center": [34.0, 38.5], "zoom": 4.0},
            entities=[ent(*QUAKERS, role="guaranteed the settlers"), ent(*DOUKH, show=False)])
    st.state("voyage1", active=True, line=sea_chain(BLACK, TO_CYPRUS))
    st.state("limassol", active=True)
    st.state("larnaca", active=True)
    st.state("cyprus-area", active=True, area=hull(LIMASSOL, LARNACA, (33.3, 34.95), km=30))
    st.put("cyprus-g", start=list(BATUMI), at=list(LIMASSOL), move="sail", via=(BLACK + TO_CYPRUS)[1:-1])
    conj(st)

    st.step("canada-offer", "Canada's offer", "Late 1898",
            """Canada offered more land, transport and help for settlement in the Saskatchewan area. Under the Dominion Lands Act a homesteader paid 10 dollars for 160 acres, and a Hamlet Clause already used for other communal groups let the Doukhobors live in villages within three miles of their fields. In late 1898 Section 21 of the Dominion Military Act exempted them from military service, the point that mattered most to them. Cyprus, meanwhile, was going badly.""",
            date=when(1898, 11, end=(1898, 12)), camera={"center": [-100.0, 50.0], "zoom": 3.2},
            entities=[ent(*CANADA, role="offered land and exemption", show=True)])
    st.state("winnipeg", active=True)
    st.state("yorkton", active=True)
    st.hide("main")
    st.hide("cyprus-g")

    st.step("cyprus-toll", "Disease on Cyprus", "Early 1899",
            """The island experiment collapsed within months. Disease was worse because the food available did not meet the settlers' religious requirements, and there were quarrels over how to organise the colony. By early 1899 nearly a tenth of the colony had died. The survivors, with the Quakers' help, prepared to follow the others to Canada. The Cyprus settlements are placed around Limassol and Larnaca from sources that name only the island.""",
            date=when(1899, 1, end=(1899, 3)), camera={"center": [33.3, 35.0], "zoom": 7.0},
            entities=[ent(*DOUKH, show=False)])
    st.state("cyprus-area", state="disrupted")
    st.put("cyprus-g", start=list(LIMASSOL), at=[33.1, 34.75])
    st.note(LIMASSOL, "Nearly 10% dead by early 1899", "death")

    st.step("main-crossing", "The main crossing", "First half of 1899",
            """Around 6,000 Doukhobors emigrated to Canada in the first half of 1899, most of them directly from Transcaucasia. The ships left the Black Sea, passed the Bosphorus and the Strait of Gibraltar and crossed the North Atlantic. They landed at Canadian Atlantic ports (conventionally Halifax and Saint John, which the article does not name) and went on by rail. The sea line is a reconstruction.""",
            date=when(1899, 1, end=(1899, 6)), camera={"center": [-20.0, 42.0], "zoom": 2.4},
            entities=[ent(*CANADA, role="destination", show=True)])
    st.state("voyage2", active=True, line=sea_chain(BLACK, TO_ATLANTIC))
    st.state("halifax", active=True)
    st.hide("cyprus-g")
    st.put("crossers", start=list(BATUMI), at=list(HALIFAX), move="sail", via=(BLACK + TO_ATLANTIC)[1:-1])
    conj(st)

    st.step("cyprus-leaves", "Cyprus colony joins", "1899",
            """The remaining Cyprus colony left for Canada to join the others, and by the end of the year around 7,500 emigrants, about a third of the Doukhobors in Russia, had arrived. Later groups followed, among them 110 leaders who first had to finish their sentences. The Cyprus party's Atlantic track is again a reconstruction that follows the main crossing, and the sources do not give its date or ships.""",
            date=when(1899, 4, end=(1899, 9)), camera={"center": [-15.0, 40.0], "zoom": 2.3},
            entities=[ent(*QUAKERS, role="aided the removal")])
    st.state("voyage3", active=True, line=sea_chain(FROM_CYPRUS, TO_ATLANTIC[3:]))
    st.put("cyprus-g2", start=list(LIMASSOL), at=list(HALIFAX), move="sail", via=(FROM_CYPRUS + TO_ATLANTIC[3:])[1:-1])
    conj(st)

    st.step("rail", "By rail to the prairies", "Spring 1899",
            """From the Atlantic ports the emigrants travelled west on the railways by way of Winnipeg to the Yorkton district. The government had set aside land in the North-West Territories, in what would become Saskatchewan in 1905. The rail line shown is a reconstructed path that joins only places the sources name or imply. Many men soon took wage work, especially in railway construction, while women ran much of the farm work.""",
            date=when(1899, 5, end=(1899, 10)), camera={"center": [-88.0, 49.0], "zoom": 3.4},
            entities=[ent(*CANADA, show=True)])
    st.state("rail-route", active=True, line=chain(RAIL))
    st.state("yorkton", state="founded")
    st.hide("crossers")
    st.hide("cyprus-g2")
    st.put("settlers", start=list(HALIFAX), at=list(YORKTON), move="march", via=RAIL[1:-1])
    conj(st)

    st.step("reserves", "Four reserves", "1899",
            """The land grant, 773,400 acres in all, came in three block reserves and an annex. The North Colony around Thunder Hill took 2,400 people from Tiflis Governorate. The South Colony around Canora, Veregin and Kamsack took 3,500 from Tiflis, Elisabethpol and Kars. The Good Spirit Lake annex took 1,000 from Elisabethpol and Kars. The Saskatchewan (Rosthern) colony, 1,500 people from Kars Oblast, lay far to the north-west. Villages bore Russian names or spiritual ones such as Patience and Liberation.""",
            date=when(1899, 8, end=(1899, 12)), camera={"center": [-103.0, 51.8], "zoom": 5.6},
            entities=[ent(*CANADA, show=True)])
    st.state("north-col", active=True, area=hull((-102.1, 52.0), (-101.6, 52.2), (-102.3, 52.3), km=25))
    st.state("south-col", active=True, area=hull(KAMSACK, (-102.55, 51.6), (-102.2, 51.35), km=30))
    st.state("annex", active=True, area=hull((-102.1, 51.3), (-101.7, 51.2), (-102.0, 51.45), km=18))
    st.state("rosthern-col", active=True, area=hull(ROSTHERN, (-106.8, 52.7), (-106.5, 52.5), km=30))
    st.state("saskatoon", active=True)
    st.put("settlers", at=list(KAMSACK), move="march")
    conj(st)

    st.step("aftermath", "A new life, a new quarrel", "Late 1899",
            """The first years were hard. There was no money for livestock, so women hitched themselves to the plows. Winters were harsher than in the Caucasus. The early arrivals lacked leadership and varied in their commitment to communal life, until Peter Verigin reached Canada in December 1902 and reimposed it. The Canadian government began requiring individual land titles in 1906, and in 1907 more than a third of the land was returned to the Crown. That story lies beyond this map.""",
            date=when(1899, 12), camera={"center": [-103.0, 51.8], "zoom": 5.0},
            entities=[ent(*CANADA, show=True), ent(*VERIGIN, role="arrived 1902", show=False)])
    st.state("north-col", state="held")
    st.state("south-col", state="held")
    st.state("annex", state="held")
    st.state("rosthern-col", state="held")

    features = [
        city("melitopol", MELITOPOL, "Melitopol", name="Melitopol", qid="Q33349", kind="city"),
        city("akhalkalaki", AKHALKALAKI, "Akhalkalaki", name="Akhalkalaki", kind="town"),
        city("tiflis", TIFLIS, "Tiflis", name="Tbilisi", kind="city"),
        city("kars", KARS, "Kars", name="Kars", qid="Q127063", kind="city"),
        city("salekhard", SALEKHARD, "Obdorsk (Salekhard)", name="Salekhard", kind="town"),
        city("batumi", BATUMI, "Batum", name="Batumi", kind="port"),
        city("limassol", LIMASSOL, "Limassol", name="Limassol", kind="port"),
        city("larnaca", LARNACA, "Larnaca", name="Larnaca", kind="port"),
        city("halifax", HALIFAX, "Halifax (conjectural landfall)", name="Halifax", kind="port"),
        city("winnipeg", WINNIPEG, "Winnipeg", name="Winnipeg", kind="city"),
        city("yorkton", YORKTON, "Yorkton", name="Yorkton", kind="town"),
        city("saskatoon", SASKATOON, "Saskatoon", name="Saskatoon", kind="city"),
        city("burning", (44.0, 41.3), "Arms burned, 1895 (area)", name="Burning of arms", kind="site"),
        march("exile-route", "Resettlement to Transcaucasia, 1841–45", chain(RESETTLE), route_kind="migration"),
        march("verigin-route", "Verigin's exile, 1887", chain(EXILE), route_kind="migration"),
        march("voyage1", "To Cyprus, 1898", sea_chain(BLACK, TO_CYPRUS), route_kind="voyage"),
        march("voyage2", "Main crossing, 1899", sea_chain(BLACK, TO_ATLANTIC), route_kind="voyage"),
        march("voyage3", "Cyprus to Canada, 1899", sea_chain(FROM_CYPRUS, TO_ATLANTIC[3:]), route_kind="voyage"),
        march("rail-route", "Rail to the prairies, 1899", chain(RAIL), route_kind="migration"),
        region("settled", "extent", "Doukhobor villages, Akhalkalaki", hull(AKHALKALAKI, TIFLIS, (44.6, 41.2), km=45), side="d"),
        region("cyprus-area", "extent", "Cyprus settlements", hull(LIMASSOL, LARNACA, (33.3, 34.95), km=30), side="d"),
        region("north-col", "extent", "North Colony", hull((-102.1, 52.0), (-101.6, 52.2), (-102.3, 52.3), km=25), side="d"),
        region("south-col", "extent", "South Colony", hull(KAMSACK, (-102.55, 51.6), (-102.2, 51.35), km=30), side="d"),
        region("annex", "extent", "Good Spirit Lake annex", hull((-102.1, 51.3), (-101.7, 51.2), (-102.0, 51.45), km=18), side="d"),
        region("rosthern-col", "extent", "Saskatchewan (Rosthern) Colony", hull(ROSTHERN, (-106.8, 52.7), (-106.5, 52.5), km=30), side="d"),
    ]
    return st.doc(
        schema=3, slug="doukhobors", kind="migration",
        entity={"name": "Doukhobors", "wikidata": "Q1144579"},
        title="The Doukhobor migration to Canada, 1841–1899", date_label="1841–1899", year=1841,
        period={"start": {"year": 1841}, "end": {"year": 1899, "month": 12}},
        camera={"center": [10.0, 42.0], "zoom": 2.2},
        intro="""The Doukhobors, a Spiritual Christian community that rejected the Orthodox priesthood, icons and military service, were persecuted by the Russian state for generations. Sent in the 1840s to the Caucasus, they were drawn into a crisis in the 1880s and 1890s, when their leader Peter Verigin was exiled and thousands burned their arms in 1895. In 1897 Russia let them leave on harsh conditions. With Quaker, Tolstoyan and Canadian help, about 7,500 of them, a third of the community, reached Canada by the end of 1899, some by way of a short and costly stay on Cyprus. This map follows that path from Melitopol to the prairies of Saskatchewan.""",
        outcome="By the end of 1899 around 7,500 Doukhobors, a third of those in Russia, were settled on four reserves in the North-West Territories, in what became Saskatchewan.",
        uncertainty="""All sea and rail routes, the Atlantic landfall (Halifax is a convention; the article names no port) and the Batum embarkation are reconstructed. The resettlement and exile lines are straight conjectural paths. The extents of the Akhalkalaki villages, the Cyprus settlements and the four Canadian reserves are hulls around named districts, not surveyed boundaries. The article gives 6,000 emigrants in early 1899 and 7,500 by year end, counting the Cyprus group, and does not say how the totals divide by ship.""",
        legend=[{"swatch": "#b45309", "label": "Migration route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Sea voyage (reconstructed)", "style": "line"},
                {"swatch": "#15803d", "label": "Doukhobor settlement area", "style": "fill"}],
        sources=[{"title": "Doukhobors — Wikipedia", "url": "https://en.wikipedia.org/wiki/Doukhobors", "kind": "web"}],
        sides=[{"id": "d", "name": "Doukhobors", "color": "#15803d"}],
        units=[{"id": "main", "side": "d", "kind": "group", "label": "Doukhobors in Transcaucasia"},
               {"id": "verigin-u", "side": "d", "kind": "group", "label": "Peter Verigin, exiled"},
               {"id": "cyprus-g", "side": "d", "kind": "group", "label": "Settlers to Cyprus"},
               {"id": "crossers", "side": "d", "kind": "expedition", "label": "Emigrants, about 6,000"},
               {"id": "cyprus-g2", "side": "d", "kind": "group", "label": "Cyprus colony to Canada"},
               {"id": "settlers", "side": "d", "kind": "group", "label": "Settlers on the prairies"}],
        features=features,
    )
