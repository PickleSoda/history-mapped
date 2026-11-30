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
SHENKURSK = (42.9, 62.1)
KOLA = (33.02, 68.881)
GORELOVKA = (43.694, 41.215)
BOGDANOVKA = (43.593, 41.265)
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
PELLY = (-101.927, 51.853)
ARRAN = (-101.72, 51.883)
CANORA = (-102.431, 51.636)
VEREGIN = (-102.077, 51.582)
BUCHANAN = (-102.756, 51.704)
GOOD_SPIRIT_LAKE = (-102.669, 51.555)
LANGHAM = (-106.96, 52.359)
BLAINE_LAKE = (-106.878, 52.828)

BLACK = [BATUMI, (38.0, 42.2), (32.0, 42.0), (29.3, 41.3), (29.13, 41.22), (29.06, 41.1), (29.0, 41.0),
         (28.6, 40.88), (27.5, 40.78), (27.0, 40.47), (26.68, 40.375), (26.52, 40.25), (26.39, 40.145),
         (26.28, 40.08), (26.19, 40.02), (25.95, 39.92), (25.6, 39.2), (25.3, 38.6), (25.4, 37.6)]
TO_CYPRUS = [(25.4, 37.6), (27.5, 35.85), (30.5, 35.0), LIMASSOL]
WEST_MED = [(18.0, 36.6), (15.6, 36.4), (14.2, 36.45), (11.8, 37.6), (8.0, 38.1), (2.0, 37.7), (-2.0, 36.2),
            (-5.33, 36.0), (-5.6, 35.95), (-6.2, 35.95), (-15.0, 38.0), (-35.0, 43.0), (-52.5, 45.8), (-58.0, 44.2), HALIFAX]
TO_ATLANTIC = [(25.4, 37.6), (22.5, 35.6)] + WEST_MED
FROM_CYPRUS = [LIMASSOL, (30.5, 35.0), (25.0, 34.6), (18.0, 36.2)]
RAIL = [HALIFAX, MONTREAL, (-80.0, 46.5), (-88.0, 48.5), WINNIPEG, YORKTON]
EXILE = [AKHALKALAKI, (43.2, 50.0), SHENKURSK]
RESETTLE = [MELITOPOL, (37.6, 47.3), (39.7, 47.25), (41.5, 43.2), AKHALKALAKI]

RUSSIA = ("Russian Empire", "Q34266")
CANADA = ("Dominion of Canada", "Q16")
QUAKERS = ("Quakers", "Q170208")
TOLSTOY = ("Leo Tolstoy", "Q7243")
VERIGIN = ("Peter Verigin", "Q4107818")
DOUKH = ("Doukhobors", "Q1144579")


def build() -> dict:
    st = Story()

    st.step("exile", "Sent to the Caucasus", "1841–1845",
            """Tsar Nicholas I wanted the Doukhobors absorbed into the state church and its army. His decree of 1830 sent able-bodied dissenters who spread their faith to the army in the Caucasus, and resettled the rest, with women and children, in the empire's new Transcaucasian provinces. Between 1841 and 1845 about 5,000 Doukhobors were resettled in Georgia, mainly in Akhalkalaki district of Tiflis Governorate, where they founded villages with Russian names such as Gorelovka and Bogdanovka. Some came from their homes near Melitopol; the route they took is a reconstruction.""",
            date=when(1841, end=(1845, 12)), camera={"center": [40.0, 44.0], "zoom": 4.2},
            entities=[ent(*RUSSIA, role="ruled and exiled them", show=True), ent(*DOUKH, role="resettled community")])
    st.state("exile-route", active=True, line=chain(RESETTLE))
    st.state("melitopol", active=True)
    st.state("akhalkalaki", active=True)
    st.state("tiflis", active=True)
    st.state("settled", active=True, area=hull(AKHALKALAKI, GORELOVKA, BOGDANOVKA, km=20))
    st.put("main", start=list(MELITOPOL), at=list(AKHALKALAKI), move="migrate", via=RESETTLE[1:-1])
    conj(st)

    st.step("verigin", "Verigin arrested", "January 1887",
            """After Lukerya Kalmykova died in 1886, about 20,000 Doukhobors lived in Transcaucasia and a quarrel over leadership split them. Most accepted Peter Verigin, her chosen heir, but a minority backed rivals with the local authorities on their side. On 26 January 1887, at the service where he was to be acclaimed, police arrested Verigin. He spent the next 16 years in custody in the north: at Shenkursk in Arkhangelsk Governorate from October 1887, at Kola on the Barents Sea from 1890, and, after he left Kola in November 1894, at Obdorsk (now Salekhard) in Siberia. From exile he sent instructions that shaped the community's stand: no tobacco or alcohol, shared property, pacifism and non-violence. Universal conscription reached the region in 1887.""",
            date=when(1887, 1), camera={"center": [46.0, 55.0], "zoom": 2.9},
            entities=[ent(*VERIGIN, role="leader, exiled", show=False), ent(*RUSSIA, show=True)])
    st.state("exile-route", line=chain(RESETTLE))
    st.state("verigin-route", active=True, line=chain(EXILE))
    st.state("shenkursk", active=True)
    st.state("kola", active=True)
    st.state("salekhard", active=True)
    st.put("verigin-u", start=list(AKHALKALAKI), at=list(SHENKURSK), move="march", via=EXILE[1:-1])
    conj(st)

    st.step("burning", "The burning of the arms", "10–11 July 1895",
            """Following Verigin's instructions, about 7,000 of the most zealous Doukhobors, roughly a third of those in the three Transcaucasian governorates, destroyed their weapons and refused to serve. They gathered in three villages on the night of 28 to 29 June 1895 (10 to 11 July in the Gregorian calendar) to burn their guns while singing psalms. Government Cossacks arrested and beat them, and Cossacks were then billeted in many of their villages. About 4,000 were forced to disperse to villages in other parts of Georgia, and many died of hunger and exposure.""",
            date=when(1895, 7, 10, end=(1895, 7, 11)), camera={"center": [44.0, 41.5], "zoom": 5.5},
            entities=[ent(*RUSSIA, role="persecuting state", show=True), ent(*DOUKH, show=False)])
    st.state("settled", state="contested")
    st.hide("verigin-u")
    st.state("burning", active=True, state="burning")
    st.state("kars", active=True)
    st.note(AKHALKALAKI, "About 7,000 burn their arms", "event")

    st.step("permission", "Leave, with conditions", "1897",
            """The Doukhobors' resistance drew international attention and criticism of the Russian Empire, and in 1897 the government agreed to let them go, on three terms. They could never return, they paid their own fare, and leaders in prison or Siberian exile had to finish their sentences first. This left the community without its head for the first crossing. Money came from outside, since the Quakers and Tolstoyans paid most passage costs. Tolstoy gave the royalties of Resurrection and other works and raised money from wealthy friends; his efforts provided about 30,000 rubles, half the fund.""",
            date=when(1897), camera={"center": [44.0, 41.5], "zoom": 4.6},
            entities=[ent(*QUAKERS, role="helped fund passage"), ent(*TOLSTOY, role="provided half the fund"), ent(*RUSSIA, show=True)])
    st.state("burning", active=False)
    st.state("batumi", active=True)

    st.step("cyprus", "To Cyprus", "Second half of 1898",
            """The first destination was Cyprus. The island was nominally Ottoman but had been administered by Britain since 1878, which made a Russian dissenter colony politically touchy. Quaker assurances and financial guarantees won the officials over, and over 1,000 Doukhobors founded farming settlements in several places on the island from the second half of 1898. Their port of embarkation and their course through the Bosphorus and across the eastern Mediterranean are a reconstruction.""",
            date=when(1898, 7, end=(1898, 12)), camera={"center": [34.0, 38.5], "zoom": 4.0},
            entities=[ent(*QUAKERS, role="guaranteed the settlers"), ent(*DOUKH, show=False)])
    st.state("voyage1", active=True, line=sea_chain(BLACK, TO_CYPRUS))
    st.state("limassol", active=True)
    st.state("larnaca", active=True)
    st.state("cyprus-area", active=True, area=hull(LIMASSOL, LARNACA, (33.3, 34.95), km=30))
    st.put("cyprus-g", start=list(BATUMI), at=list(LIMASSOL), move="sail", via=(BLACK + TO_CYPRUS)[1:-1])
    conj(st)

    st.step("canada-offer", "Canada's offer", "Late 1898",
            """Canada offered more land, transport and help for settlement in the Saskatchewan area. Under the Dominion Lands Act a homesteader paid 10 dollars for 160 acres, and a Hamlet Clause already used for other communal groups let the Doukhobors live in villages within three miles of their fields. In late 1898 Section 21 of the Dominion Military Act exempted them from military service. Cyprus, meanwhile, was going badly.""",
            date=when(1898, 11, end=(1898, 12)), camera={"center": [-100.0, 50.0], "zoom": 3.2},
            entities=[ent(*CANADA, role="offered land and exemption", show=True)])
    st.state("winnipeg", active=True)
    st.state("yorkton", active=True)
    st.hide("main")
    st.hide("cyprus-g")

    st.step("cyprus-toll", "Disease on Cyprus", "Early 1899",
            """The island experiment soon proved disastrous. Disease was worse because the food available did not meet the settlers' religious requirements, and there were quarrels over how to organise the colony. By early 1899 nearly a tenth of the colony had died. The survivors, with the Quakers' help, prepared to follow the others to Canada.""",
            date=when(1899, 1, end=(1899, 3)), camera={"center": [33.3, 35.0], "zoom": 7.0},
            entities=[ent(*DOUKH, show=False)])
    st.state("cyprus-area", state="disrupted")
    st.put("cyprus-g", start=list(LIMASSOL), at=[33.1, 34.75])
    st.note(LIMASSOL, "Nearly 10% dead by early 1899", "death")

    st.step("main-crossing", "The main crossing", "First half of 1899",
            """Around 6,000 Doukhobors emigrated to Canada in the first half of 1899. Doukhobor emigrants sailed for Canada from Batum, on the Black Sea coast. Their course through the Bosphorus and the Strait of Gibraltar and across the North Atlantic, to a landfall placed at Halifax, is a reconstruction.""",
            date=when(1899, 1, end=(1899, 6)), camera={"center": [-20.0, 42.0], "zoom": 2.4},
            entities=[ent(*CANADA, role="destination", show=True)])
    st.state("voyage2", active=True, line=sea_chain(BLACK, TO_ATLANTIC))
    st.state("halifax", active=True)
    st.hide("cyprus-g")
    st.put("crossers", start=list(BATUMI), at=list(HALIFAX), move="sail", via=(BLACK + TO_ATLANTIC)[1:-1])
    conj(st)

    st.step("cyprus-leaves", "Cyprus colony joins", "1899",
            """The remaining Cyprus colony left for Canada to join the others, and by the end of the year around 7,500 emigrants, about a third of the Doukhobors in Russia, had arrived. Later groups followed, among them 110 leaders who first had to finish their sentences.""",
            date=when(1899, 4, end=(1899, 9)), camera={"center": [-15.0, 40.0], "zoom": 2.3},
            entities=[ent(*QUAKERS, role="helped fund passage")])
    st.state("voyage3", active=True, line=sea_chain(FROM_CYPRUS, WEST_MED))
    st.put("cyprus-g2", start=list(LIMASSOL), at=list(HALIFAX), move="sail", via=(FROM_CYPRUS + WEST_MED)[1:-1])
    conj(st)

    st.step("rail", "On to the prairies", "1899",
            """From their landfall the emigrants went on west to the land the government had set aside for them in the North-West Territories, in what would become Saskatchewan in 1905. Three of the four reserves lay around Yorkton. Women greatly outnumbered men, and many women worked the farms while many men took non-farm jobs, especially in railway construction.""",
            date=when(1899, 5, end=(1899, 10)), camera={"center": [-88.0, 49.0], "zoom": 3.4},
            entities=[ent(*CANADA, show=True)])
    st.state("rail-route", active=True, line=chain(RAIL))
    st.hide("crossers")
    st.hide("cyprus-g2")
    st.put("settlers", start=list(HALIFAX), at=list(YORKTON), move="march", via=RAIL[1:-1])
    conj(st)

    st.step("reserves", "Four reserves", "1899",
            """The land grant, 773,400 acres in all, came in three block reserves and an annex. The North Colony, or Thunder Hill Colony, in the Pelly and Arran districts took 2,400 people from Tiflis Governorate. The South Colony around Canora, Veregin and Kamsack took 3,500 from Tiflis, Elisabethpol and Kars. The Good Spirit Lake annex in the Buchanan district took 1,000 from Elisabethpol and Kars. The Saskatchewan (Rosthern) colony, 1,500 people from Kars Oblast, lay along the North Saskatchewan River north-west of Saskatoon, far from the other three. Villages bore Russian names or spiritual ones such as Patience and Liberation.""",
            date=when(1899, 8, end=(1899, 12)), camera={"center": [-103.0, 51.8], "zoom": 5.6},
            entities=[ent(*CANADA, show=True)])
    st.state("north-col", active=True, area=hull(PELLY, ARRAN, (-101.85, 52.05), km=15))
    st.state("south-col", active=True, area=hull(KAMSACK, CANORA, VEREGIN, (-102.2, 51.5), km=10))
    st.state("annex", active=True, area=hull(BUCHANAN, GOOD_SPIRIT_LAKE, (-102.78, 51.6), km=10))
    st.state("rosthern-col", active=True, area=hull(LANGHAM, BLAINE_LAKE, (-106.6, 52.6), km=15))
    st.state("saskatoon", active=True)
    st.put("settlers", at=list(KAMSACK), move="march")
    conj(st)

    st.step("aftermath", "A new life, a new quarrel", "Late 1899",
            """The first years were hard. There was no money for livestock, so women hitched themselves to the plows. Winters were harsher than in the Caucasus. The early arrivals lacked leadership and varied in their commitment to communal life, until Peter Verigin reached Canada in December 1902 and reimposed it. By 1906 the Canadian government was requiring land to be registered to individual owners; many Doukhobors refused, and in 1907 more than a third of their land reverted to the Crown. That later story lies beyond 1899.""",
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
        city("shenkursk", SHENKURSK, "Shenkursk", name="Shenkursk", kind="town"),
        city("kola", KOLA, "Kola", name="Kola", kind="town"),
        city("salekhard", SALEKHARD, "Obdorsk (Salekhard)", name="Salekhard", kind="town"),
        city("batumi", BATUMI, "Batum", name="Batumi", kind="port"),
        city("limassol", LIMASSOL, "Limassol", name="Limassol", kind="port"),
        city("larnaca", LARNACA, "Larnaca", name="Larnaca", kind="port"),
        city("halifax", HALIFAX, "Halifax (conjectural landfall)", name="Halifax", kind="port"),
        city("winnipeg", WINNIPEG, "Winnipeg", name="Winnipeg", kind="city"),
        city("yorkton", YORKTON, "Yorkton", name="Yorkton", kind="town"),
        city("saskatoon", SASKATOON, "Saskatoon", name="Saskatoon", kind="city"),
        city("burning", (44.0, 41.3), "Arms burned, 1895 (place conjectural)", name="Burning of arms", kind="site"),
        march("exile-route", "Resettlement to Transcaucasia, 1841–45", chain(RESETTLE), route_kind="migration"),
        march("verigin-route", "Verigin to Shenkursk, 1887", chain(EXILE), route_kind="migration"),
        march("voyage1", "To Cyprus, 1898", sea_chain(BLACK, TO_CYPRUS), route_kind="voyage"),
        march("voyage2", "Main crossing, 1899", sea_chain(BLACK, TO_ATLANTIC), route_kind="voyage"),
        march("voyage3", "Cyprus to Canada, 1899", sea_chain(FROM_CYPRUS, WEST_MED), route_kind="voyage"),
        march("rail-route", "To the prairies, 1899", chain(RAIL), route_kind="migration"),
        region("settled", "extent", "Doukhobor villages, Akhalkalaki", hull(AKHALKALAKI, GORELOVKA, BOGDANOVKA, km=20), side="d"),
        region("cyprus-area", "extent", "Cyprus settlements", hull(LIMASSOL, LARNACA, (33.3, 34.95), km=30), side="d"),
        region("north-col", "extent", "North Colony", hull(PELLY, ARRAN, (-101.85, 52.05), km=15), side="d"),
        region("south-col", "extent", "South Colony", hull(KAMSACK, CANORA, VEREGIN, (-102.2, 51.5), km=10), side="d"),
        region("annex", "extent", "Good Spirit Lake annex", hull(BUCHANAN, GOOD_SPIRIT_LAKE, (-102.78, 51.6), km=10), side="d"),
        region("rosthern-col", "extent", "Saskatchewan (Rosthern) Colony", hull(LANGHAM, BLAINE_LAKE, (-106.6, 52.6), km=15), side="d"),
    ]
    return st.doc(
        schema=3, slug="doukhobors", kind="migration",
        entity={"name": "Doukhobors", "wikidata": "Q1144579"},
        title="The Doukhobor migration to Canada, 1841–1899", date_label="1841–1899", year=1841,
        period={"start": {"year": 1841}, "end": {"year": 1899, "month": 12}},
        camera={"center": [10.0, 42.0], "zoom": 2.2},
        intro="""The Doukhobors, a Spiritual Christian community that rejected the Orthodox priesthood, icons and military service, were repeatedly persecuted by the Russian state. Sent in the 1840s to the Caucasus, they were drawn into a crisis in the 1880s and 1890s, when their leader Peter Verigin was exiled and thousands burned their arms in 1895. In 1897 Russia let them leave, on condition that they never return. With Quaker, Tolstoyan and Canadian help, about 7,500 of them, a third of the community, reached Canada by the end of 1899, some by way of a short and costly stay on Cyprus. Their path ran from Melitopol to the prairies of Saskatchewan.""",
        outcome="By the end of 1899 around 7,500 Doukhobors, a third of those in Russia, had arrived in Canada, where the government had set aside land for them in four reserves in the North-West Territories, in what became Saskatchewan.",
        uncertainty="""Batum was the emigrants' port for Canada; an unattributed figure has more than 7,400 Doukhobor emigrants sailing from it, in the late 1880s and after. Permission to leave Russia is dated to 1897, an agreement with the interior minister to let them leave for Canada to 1898. The Cyprus party's port, the sea tracks through the Bosphorus, the Dardanelles and the Strait of Gibraltar, the landfall placed at Halifax, the date and track of the Cyprus party's voyage and the overland line by way of Montreal and Winnipeg are reconstructions, and the resettlement and exile lines are conjectural. The arms were burned in three villages; the single burning site is conjectural. The Akhalkalaki villages and the four reserves are hulls around their named districts, not surveyed boundaries; the Cyprus settlements are placed around Limassol and Larnaca by conjecture. About 6,000 emigrated in the first half of 1899 and around 7,500 had arrived by the end of the year, the remaining Cyprus colony and others with them; the figures are not broken down by ship or port. One account calls Verigin's exile Siberian; a more detailed one has him at Shenkursk and then Kola in Russia's north, and moved to Obdorsk in Siberia only from November 1894. One account puts all four reserves in what became Saskatchewan; others speak of land granted in modern Manitoba, Saskatchewan and Alberta, or of settlement in Manitoba and Saskatchewan.""",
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
