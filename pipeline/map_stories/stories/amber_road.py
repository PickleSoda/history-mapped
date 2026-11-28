"""The Amber Road, c. 1600 BC to AD 200 — map story builder (schema 3, trade_route).
Sources: Wikipedia "Amber Road" (Antiquity, Known roads by country), "Aquileia" lead, read through `brief` and `research`.
Anchors: city and site points from their P625 (brief) or OSM place points (`places`); Sicily's hull is built from four
Sicilian towns. Reconstructed: every route line (waypoints between named towns), the sea lanes to Greece and Syria, the
Boii and Roman-provinces regions, the Sava-Kupa branch. Dates are rounded as the article rounds them."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

GDANSK = (18.654, 54.348)
TRUSO = (19.264, 54.267)
KAUP = (20.473, 54.933)
BISKUPIN = (17.745, 52.788)
WROCLAW = (17.0325, 51.11)
KLODZKO = (16.642, 50.434)
CARNUNTUM = (16.861, 48.113)
SOPRON = (16.598, 47.680)
PTUJ = (15.872, 46.420)
CELJE = (15.262, 46.229)
EMONA = (14.501, 46.048)
NAUPORTUS = (14.288, 45.948)
AQUILEIA = (13.370, 45.770)
RIJEKA = (14.442, 45.327)
MYCENAE = (22.756, 37.731)
NAFPLIO = (22.80, 37.55)
DELPHI = (22.501, 38.482)
QATNA = (36.866, 34.835)
SYR_COAST = (35.9, 34.9)

NORTH = [TRUSO, (18.8, 53.5), (18.6, 53.0), BISKUPIN, (17.3, 51.9), WROCLAW]
SILESIA = [WROCLAW, (16.9, 50.8), KLODZKO]
MORAVIA = [KLODZKO, (16.6, 49.9), (16.9, 49.2), CARNUNTUM]
SOUTH = [CARNUNTUM, SOPRON, PTUJ, CELJE, EMONA, NAUPORTUS, AQUILEIA]
ADRIATIC = [AQUILEIA, (13.0, 45.0), (15.0, 43.2), (18.4, 40.3), (20.0, 38.5), (22.4, 36.5), (23.2, 36.43), (23.0, 37.2), NAFPLIO]
LEVANT = [NAFPLIO, (23.2, 36.43), (25.5, 34.7), (30.0, 34.3), (33.5, 34.3), SYR_COAST]
BRANCH = [PTUJ, (16.0, 45.8), (15.55, 45.49), RIJEKA]
ROMAN = ("Roman Empire", "Q2277")


def build() -> dict:
    st = Story()
    st.step("sicily-baltic", "Sicilian amber, then Baltic", "from about 1600 BC", """The article places the oldest amber trade in Sicily, whose amber went to Greece, North Africa and Spain, and was found at Mycenae and in southern Iberia. A decline around 2000 BC opened the way for the north. From at least the sixteenth century BC, Baltic amber was moved south to the Mediterranean. On the amber coast near the later Old Prussian places of Truso and Kaup, caravans gathered the gem and took it up the Vistula toward the Oder lands. Every line here is a reconstruction.""",
            date=when(-1600, end=(-1550,)), camera={"center": [16.5, 46.5], "zoom": 3.9},
            entities=[ent("Amber Road", "Q239574", role="the subject")])
    st.state("sicily", active=True)
    st.state("baltic", active=True)
    st.state("truso", active=True)
    st.state("kaup", active=True)
    st.state("land", active=True, line=chain(NORTH, SILESIA))
    st.put("caravan", start=list(TRUSO), at=list(WROCLAW), move="trade", via=NORTH[1:-1])
    conj(st)
    st.note(offset((14.3, 37.5), east=0, north=-150_000), "Sicilian amber: the older trade", "label")

    st.step("mycenae", "Baltic beads at Mycenae", "16th century BC", """Spectroscopic work on beads from Mycenae, found by Heinrich Schliemann, showed that they were Baltic amber. The gem had crossed the continent and then the Adriatic. Here the road runs on from Silesia over Moravia to the Danube at the later Carnuntum, down to the head of the Adriatic, and by sea toward the Peloponnese. Which towns served the Bronze Age trade is unknown, so the stations are later names set on a plausible line.""",
            date=when(-1550, end=(-1334,)), camera={"center": [18.0, 44.0], "zoom": 3.8},
            entities=[ent("Mycenae", "Q132564", role="amber found by Schliemann"),
                      ent("Heinrich Schliemann", "Q57106", role="excavator")])
    st.state("land", line=chain(NORTH, SILESIA, MORAVIA, SOUTH))
    st.state("sea", active=True, line=sea_chain(ADRIATIC))
    st.state("aquileia", active=True)
    st.state("mycenae", active=True)
    st.state("carnuntum", active=True)
    st.put("caravan", at=list(AQUILEIA), move="trade", via=(KLODZKO, (16.9, 49.2), CARNUNTUM, PTUJ, EMONA))
    conj(st)
    st.put("ship", start=list(AQUILEIA), at=list(NAFPLIO), move="sail", via=ADRIATIC[1:-1])
    conj(st)

    st.step("pharaoh-qatna", "Amber for a pharaoh and a king", "about 1333 BC", """The breast ornament of Tutankhamun, who reigned about 1333 to 1324 BC, holds large beads of Baltic amber. In Syria the royal hypogeum of Qatna holds more amber than any other second-millennium site in the Levant and Near East. The beads reached these courts over a chain of hands, so no merchant is known to have made the whole journey. The Levant leg is drawn along the coast of the Aegean, Crete and Cyprus. Egypt itself lies off this frame, and no route to it is traced.""",
            date=when(-1333, end=(-1324,)), camera={"center": [28.0, 37.5], "zoom": 4.2},
            entities=[ent("Tutankhamun", "Q12154", role="amber on his breast ornament"),
                      ent("Royal Hypogeum of Qatna", "Q113540761", role="amber in quantity")])
    st.state("sea", line=sea_chain(ADRIATIC, LEVANT[1:]))
    st.state("qatna", active=True)
    st.put("ship", at=list(SYR_COAST), move="sail", via=LEVANT[1:-1])
    conj(st)

    st.step("iberia", "Baltic amber reaches Iberia", "from about 1000 BC", """From about 1000 BC, Baltic amber gradually took the place of Sicilian amber across the Iberian Peninsula, according to finds there. In Scandinavia the amber road probably fed the Nordic Bronze Age culture and brought it influences from the Mediterranean. The northern end thus drew goods and ideas in as well as sending amber out. No overland path to Iberia is traced in the article, so none is drawn: the arrow shows only that the stream spread west.""",
            date=when(-1000, end=(-800,)), camera={"center": [6.0, 44.0], "zoom": 3.2},
            entities=[ent("Iberian Peninsula", "Q12837", role="region reached by Baltic amber")])
    st.hide("ship")
    st.note((-4.24, 40.24), "Baltic amber replaces Sicilian", "event", conjectural=True)
    st.note(offset(GDANSK, east=0, north=250_000), "Nordic Bronze Age gains Mediterranean ideas", "label", conjectural=True)

    st.step("iron-age-biskupin", "Iron Age: through Biskupin", "Iron Age, about 800 BC", """In the Iron Age the northern road is tied to the settlement of Biskupin, which the article names as a likely stop on the main north-south line through Poland. Truso and Kaup, towns of the Old Prussians on the Baltic coast, were the starting points of the route south. The article gives no date for the stop, so the year used here is a round placeholder.""",
            date=when(-800, end=(-181,)), camera={"center": [18.5, 53.0], "zoom": 5.0},
            entities=[ent("Biskupin", "Q866393", role="Iron Age settlement on the road"),
                      ent("Old Prussians", "Q109073", role="people of Kaup and Truso"),
                      ent("Iron Age", "Q11764", role="the period")])
    st.state("biskupin", active=True)
    st.state("land", line=chain(NORTH, SILESIA))
    st.put("caravan", start=list(TRUSO), at=list(BISKUPIN), move="trade", via=NORTH[1:3])
    conj(st)

    st.step("aquileia", "Aquileia founded", "181 BC", """Rome founded Aquileia in 181 BC as a military colony at the head of the Adriatic. It stood on the Natiso, about ten kilometres from the sea, and became the Adriatic end of the amber road, where the amber was found and worked into goods. From here Mediterranean trade lines led west to Italy and east across the sea. For the story the town marks the date at which the southern terminus gets a fixed, Roman name.""",
            date=when(-181), camera={"center": [14.0, 46.0], "zoom": 5.4},
            entities=[ent("Roman Republic", "Q17167", role="founder of the colony", show=True)])
    st.state("aquileia", state="founded")
    st.state("land", line=chain(NORTH, SILESIA, MORAVIA, SOUTH))
    st.put("caravan", at=list(AQUILEIA), move="trade", via=(WROCLAW, KLODZKO, (16.9, 49.2), CARNUNTUM, PTUJ, EMONA))
    conj(st)

    st.step("boii", "Through the land of the Boii", "from 27 BC", """In Roman times the main road ran south from the Baltic coast, along the length of modern Poland, through the land of the Boii in what are now Czechia and Slovakia, to the head of the Adriatic. The Roman Empire counted its own beginning in 27 BC, and the trade now fed a rich market. The shortest, possibly oldest line crossed Silesia by Wroclaw and the Klodzko valley, less often by the Moravian Gate.""",
            date=when(-27, end=(14,)), camera={"center": [17.0, 50.0], "zoom": 4.8},
            entities=[ent("Boii", "Q157676", role="people of the middle stretch"),
                      ent(*ROMAN, role="market and later ruler of the south", show=True),
                      ent("Wrocław", "Q1799", role="town on the Silesian leg")])
    st.state("boii", active=True)
    st.state("wroclaw", active=True)
    st.state("gdansk", active=True)
    st.put("caravan", start=list(TRUSO), at=list(KLODZKO), move="trade", via=(BISKUPIN, WROCLAW))
    conj(st)

    st.step("danube-noricum", "Danube, Noricum and the Sava", "Roman imperial era", """South of the Boii the road crossed the Danube near Carnuntum, a major trading site that also stood on the Limes road. It then went past Poetovio, Celeia and Emona to Nauportus, with Patavium and Aquileia beyond. An older direction of the final stage, linked to the Argonaut myth, followed the Sava and Kupa and ended with a short road from Nauportus to Tarsatica, now Rijeka. The branch is drawn from this single text description.""",
            date=when(1, end=(100,)), camera={"center": [15.5, 47.0], "zoom": 5.2},
            entities=[ent("Carnuntum", "Q508815", role="Danube crossing"),
                      ent("Emona", "Q148327", role="station near Ljubljana"),
                      ent(*ROMAN, role="ruler of Noricum", show=True)])
    st.state("roman-provinces", active=True)
    st.state("carnuntum", state="peak")
    st.state("emona", active=True)
    st.state("branch", active=True, line=chain(BRANCH))
    st.state("rijeka", active=True)
    st.put("caravan", at=list(CARNUNTUM), move="trade", via=(KLODZKO, (16.9, 49.2)))
    conj(st)

    st.step("goods-aquileia", "More than amber", "2nd century AD", """The gem was the smallest share of what moved. From the north came furs and hides, honey and wax. Rome sent back glass, brass, gold and non-ferrous metals such as tin and copper to the early Baltic region. In the second century AD, Aquileia is estimated at close to 100,000 people and was the capital of Augustus's tenth region. The caravan completes the journey at the Adriatic, where the amber was shaped, and ships take it on.""",
            date=when(100, end=(150,)), camera={"center": [14.5, 45.8], "zoom": 5.8},
            entities=[ent(*ROMAN, role="trading partner and ruler", show=True),
                      ent("Italy", "Q38", role="modern country of Aquileia")])
    st.put("caravan", at=list(AQUILEIA), move="trade", via=(SOPRON, PTUJ, CELJE, EMONA, NAUPORTUS))
    st.state("aquileia", state="peak")
    st.note(offset(AQUILEIA, east=-250_000, north=-120_000), "Glass, brass, gold, tin, copper go north", "event")

    st.step("fortified-road", "A road guarded from raids", "AD 150 to 200", """As the road became a lucrative link between the Baltic and the Mediterranean, the Romans built military fortifications along it to shield merchants and traders from Germanic raids. The article does not say when or where each work stood, so the stations shown, Carnuntum, Poetovio and Emona, are only the places it names on the road. By the end of the second century the road was a trading and military axis, and later cycling routes follow it again.""",
            date=when(150, end=(200,)), camera={"center": [15.5, 47.0], "zoom": 5.0},
            entities=[ent(*ROMAN, role="builder of the fortifications", show=True)])
    st.state("land", line=chain(NORTH, SILESIA, MORAVIA, SOUTH))
    st.state("carnuntum", state="held")
    st.put("caravan", start=list(AQUILEIA), at=list(CARNUNTUM), move="trade", via=(NAUPORTUS, EMONA, CELJE, PTUJ, SOPRON))
    conj(st)
    st.note(offset(CARNUNTUM, east=250_000, north=0), "Forts guard merchants from Germanic raids", "event")

    features = [
        city("truso", TRUSO, "Truso", name="Truso", qid="Q1752073", kind="port"),
        city("kaup", KAUP, "Kaup", name="Kaup", qid="Q4217616", kind="port"),
        city("gdansk", GDANSK, "Gdansk", name="Gdańsk", qid="Q1792", kind="port"),
        city("biskupin", BISKUPIN, "Biskupin", name="Biskupin", qid="Q866393", kind="town"),
        city("wroclaw", WROCLAW, "Wroclaw", name="Wrocław", qid="Q1799", kind="town"),
        city("carnuntum", CARNUNTUM, "Carnuntum", name="Carnuntum", qid="Q508815", kind="city"),
        city("emona", EMONA, "Emona", name="Emona", qid="Q148327", kind="town"),
        city("aquileia", AQUILEIA, "Aquileia", name="Aquileia", kind="port"),
        city("rijeka", RIJEKA, "Tarsatica", name="Tarsatica", kind="port"),
        city("mycenae", MYCENAE, "Mycenae", name="Mycenae", qid="Q132564", kind="city"),
        city("qatna", QATNA, "Qatna", name="Qatna", qid="Q113540761", kind="city"),
        march("land", "Overland amber road (reconstructed)", chain(NORTH, SILESIA, MORAVIA, SOUTH), route_kind="trade"),
        march("sea", "Sea lane to Greece and Syria (reconstructed)", sea_chain(ADRIATIC, LEVANT[1:]), route_kind="voyage"),
        march("branch", "Sava-Kupa branch to Tarsatica", chain(BRANCH), route_kind="trade"),
        region("sicily", "extent", "Sicily, source of the older amber",
               hull((13.36, 38.12), (15.55, 38.19), (15.29, 37.07), (13.58, 37.31), km=10)),
        region("baltic", "extent", "Baltic amber coast", hull(GDANSK, TRUSO, KAUP, km=25)),
        region("boii", "influence", "Land of the Boii",
               hull((14.42, 50.09), (17.11, 48.15), (18.09, 48.31), (16.61, 49.19), km=30)),
        region("roman-provinces", "influence", "Roman lands along the road",
               hull(CARNUNTUM, SOPRON, PTUJ, EMONA, AQUILEIA, km=30)),
    ]
    for f in features:
        if f.get("kind") in ("extent", "influence") or f.get("region_kind"):
            f["conjectural"] = True
    return st.doc(
        schema=3, slug="amber-road", kind="trade_route",
        entity={"name": "Amber Road", "wikidata": "Q239574"},
        title="The Amber Road, c. 1600 BC to AD 200", date_label="c. 1600 BC to AD 200", year=-1600,
        period={"start": {"year": -1600}, "end": {"year": 200}},
        camera={"center": [18.0, 46.0], "zoom": 3.6},
        intro="""For thousands of years amber, the gold of the north, was carried from the Baltic and North Sea coasts to the Mediterranean. The article sets the first Baltic shipments at least as early as the sixteenth century BC, when beads reached Mycenae. Later, amber was set in a pharaoh's ornament and stored in a Syrian royal tomb, and in Roman times a road ran from the Baltic through Poland and the Boii lands to Aquileia on the Adriatic. Amber was only a small share of the goods, and no single merchant is thought to have made the whole trip. This story follows the line in ten steps, from the Bronze Age to about AD 200, as a chain of hands.""",
        outcome="The road became a Roman trading and military axis to the Adriatic, and its line still guides modern roads and a cycle route.",
        uncertainty="""No Bronze Age route is traced in the sources. The land line, the sea lane to Greece and Syria, the Sava-Kupa branch, the regions of the Boii and the Roman lands, and the Sicilian and Baltic hulls are reconstructions on later town names. Step dates are round: Biskupin is dated only to the Iron Age, and the Delphi offering, the Boii and the forts are undated in the article. Other branches from Hamburg over the Brenner Pass to Brindisi, and the Iberian and Pyrenean finds, are in the text but not drawn. The Wikipedia article is short; it is the single source.""",
        legend=[{"swatch": "#b45309", "label": "Overland road (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Sea lane (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Amber coast, Sicily", "style": "fill"},
                {"swatch": "#7c3aed", "label": "Boii and Roman lands", "style": "fill"}],
        sources=[{"title": "Amber Road — Wikipedia", "url": "https://en.wikipedia.org/wiki/Amber_Road", "kind": "web"},
                 {"title": "Aquileia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Aquileia", "kind": "web"}],
        sides=[{"id": "n", "name": "Amber suppliers", "color": "#b45309"},
               {"id": "s", "name": "Mediterranean buyers", "color": "#1d4ed8", "polity": {"name": ROMAN[0], "wikidata": ROMAN[1]}}],
        units=[{"id": "caravan", "side": "n", "kind": "caravan", "label": "Amber caravan"},
               {"id": "ship", "side": "s", "kind": "merchant_ship", "label": "Amber cargo by sea"}],
        features=features,
    )
