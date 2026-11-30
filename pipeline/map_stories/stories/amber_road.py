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
ADRIATIC = [AQUILEIA, (13.0, 45.0), (15.0, 43.2), (18.9, 40.4), (20.0, 38.5), (20.4, 37.5), (21.4, 36.6), (22.5, 36.2),
            (22.95, 35.98), (23.45, 36.25), (23.25, 36.7), (23.0, 37.2), NAFPLIO]
LEVANT = [NAFPLIO, (23.0, 37.2), (23.25, 36.7), (23.45, 36.25), (23.5, 35.75), (23.35, 35.35), (24.0, 34.6), (25.5, 34.7),
          (30.0, 34.3), (33.5, 34.3), SYR_COAST]
BRANCH = [NAUPORTUS, (14.38, 45.62), RIJEKA]
ROMAN = ("Roman Empire", "Q2277")


def build() -> dict:
    st = Story()
    st.step("sicily-baltic", "Sicilian amber, then Baltic", "by the 16th century BC", """The oldest trade in amber started from Sicily. Sicilian amber went to Greece, North Africa and Spain; Heinrich Schliemann found it at Mycenae, and it appears at sites in southern Spain and Portugal. The consumption and trade of amber declined at the beginning of the Bronze Age, around 2000 BC. From at least the sixteenth century BC, amber was moved from Northern Europe to the Mediterranean, carried from the North Sea and Baltic coasts overland by way of the Vistula and Dnieper rivers.""",
            date=when(-1600, end=(-1550,)), camera={"center": [16.5, 46.5], "zoom": 3.9},
            entities=[ent("Amber Road", "Q239574", role="the subject")])
    st.state("sicily", active=True)
    st.state("baltic", active=True)
    st.state("land", active=True, line=chain(NORTH, SILESIA))
    st.put("caravan", start=list(TRUSO), at=list(WROCLAW), move="trade", via=NORTH[1:-1])
    conj(st)
    st.note(offset((14.3, 37.5), east=0, north=-150_000), "Sicilian amber: the older trade", "label")

    st.step("mycenae", "Northern amber reaches Greece", "from the 16th century BC", """Heinrich Schliemann found Baltic amber beads at Mycenae, as spectroscopic investigation showed. Amber from Northern Europe had reached Greece. In Scandinavia, the people of the Nordic Bronze Age exported amber and imported metals in return, and kept close trade links with Mycenaean Greece.""",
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

    st.step("pharaoh-qatna", "Amber for a pharaoh and a royal tomb", "about 1333 BC", """The breast ornament of the Egyptian pharaoh Tutankhamun contains large Baltic amber beads. In Syria, the quantity of amber in the Royal Hypogeum of Qatna, a tomb beneath the royal palace, is unparalleled among known second-millennium BC sites in the Levant and the Ancient Near East; its grave goods include a lion head of amber. The tomb was in use for around 350 years, until the destruction of the palace around 1350 BC.""",
            date=when(-1333, end=(-1324,)), camera={"center": [28.0, 37.5], "zoom": 4.2},
            entities=[ent("Tutankhamun", "Q12154", role="amber on his breast ornament"),
                      ent("Royal Hypogeum of Qatna", "Q113540761", role="amber in quantity")])
    st.state("sea", line=sea_chain(ADRIATIC, LEVANT[1:]))
    st.state("qatna", active=True)
    st.put("ship", at=list(SYR_COAST), move="sail", via=LEVANT[1:-1])
    conj(st)

    st.step("iberia", "Baltic amber reaches Iberia", "from about 1000 BC", """From around 1000 BC, Baltic amber gradually took the place of Sicilian amber throughout the Iberian Peninsula, on evidence from archaeological and geological sites there. In Scandinavia the amber road probably gave rise to the thriving Nordic Bronze Age culture, dated c. 2000/1750 to 500 BC, bringing influences from the Mediterranean to the northernmost countries of Europe.""",
            date=when(-1000, end=(-800,)), camera={"center": [6.0, 44.0], "zoom": 3.2},
            entities=[ent("Iberian Peninsula", "Q12837", role="region reached by Baltic amber")])
    st.hide("ship")
    st.hide("caravan")
    st.note((-4.24, 40.24), "Baltic amber replaces Sicilian", "event", conjectural=True)
    st.note((14.5, 57.3), "Nordic Bronze Age gains Mediterranean ideas", "label", conjectural=True)

    st.step("iron-age-biskupin", "Biskupin on the line", "8th century BC", """Biskupin, in north-central Poland, was a fortified settlement of the Biskupin group of the Lusatian culture from the 8th century BC. It lies on the later main route through Poland: in Roman times the road likely ran through Biskupin, and the shortest, possibly oldest road led through Biskupin, Milicz and Wrocław. On the Baltic coast, Kaup and Truso were the starting points of the route south, though both are later sites: Truso was a Viking Age port and Kaup an early medieval emporium.""",
            date=when(-800, end=(-181,)), camera={"center": [18.5, 53.0], "zoom": 5.0},
            entities=[ent("Biskupin", "Q866393", role="fortified settlement on the line"),
                      ent("Iron Age", "Q11764", role="Biskupin's period in one dating")])
    st.state("biskupin", active=True)
    st.state("truso", active=True)
    st.state("kaup", active=True)
    st.state("land", line=chain(NORTH, SILESIA))
    st.put("caravan", start=list(TRUSO), at=list(BISKUPIN), move="trade", via=NORTH[1:3], state="ready")
    conj(st)

    st.step("aquileia", "Aquileia founded", "181 BC", """Rome founded Aquileia as a military colony in 181 BC, on the river Natiso at the head of the Adriatic. The site had been of commercial importance as the end of the Baltic amber trade since the thirteenth century BC, and in Roman times amber was found and shaped there. Roads soon linked the colony with Bologna, and in 148 BC the Via Postumia linked it with Genua.""",
            date=when(-181), camera={"center": [14.0, 46.0], "zoom": 5.4},
            entities=[ent("Roman Republic", "Q17167", role="founder of the colony", show=True)])
    st.state("aquileia", state="founded")
    st.state("land", line=chain(NORTH, SILESIA, MORAVIA, SOUTH))
    st.put("caravan", at=list(AQUILEIA), move="trade", via=(WROCLAW, KLODZKO, (16.9, 49.2), CARNUNTUM, PTUJ, EMONA))
    conj(st)

    st.step("boii", "Through the land of the Boii", "from 27 BC", """In Roman times a main route ran south from the Baltic coast, the entire north-south length of modern Poland, through the land of the Boii, in what are now Czechia and Slovakia, to the head of the Adriatic. In 27 BC the Roman Senate gave Octavian the title of Augustus, marking his accession as the first Roman emperor. The shortest, possibly oldest road led through Wrocław and the Kłodzko Valley, less often through the Moravian Gate. At Partynice near Wrocław, an amber deposit dating from the 1st century BC is the world's largest archaeological find of amber.""",
            date=when(-27, end=(14,)), camera={"center": [17.0, 50.0], "zoom": 4.8},
            entities=[ent("Boii", "Q157676", role="people of the middle stretch"),
                      ent(*ROMAN, role="market and later ruler of the south", show=True),
                      ent("Wrocław", "Q1799", role="town on the Silesian leg")])
    st.state("boii", active=True)
    st.state("wroclaw", active=True)
    st.put("caravan", start=list(TRUSO), at=list(KLODZKO), move="trade", via=(BISKUPIN, WROCLAW))
    conj(st)

    st.step("danube-noricum", "Danube, Carnuntum and the Sava", "Roman imperial era", """Further south the road crossed the Danube near Carnuntum, a Roman legionary fortress and a major trading site of both the Amber Road and the Limes Road. It then headed southwest past Poetovio, Celeia and Emona to Nauportus, and reached Patavium and Aquileia at the Adriatic coast. One of the oldest directions of the last stage south of the Danube, noted in the myth of the Argonauts, used the rivers Sava and Kupa and ended with a short overland road from Nauportus to Tarsatica, now Rijeka.""",
            date=when(1, end=(100,)), camera={"center": [15.5, 47.0], "zoom": 5.2},
            entities=[ent("Carnuntum", "Q508815", role="Danube crossing"),
                      ent("Emona", "Q148327", role="station, now in Ljubljana"),
                      ent(*ROMAN, role="ruler of the southern stretch", show=True)])
    st.state("boii", active=False)
    st.state("roman-provinces", active=True)
    st.state("carnuntum", state="peak")
    st.state("emona", active=True)
    st.state("branch", active=True, line=chain(BRANCH))
    st.state("rijeka", active=True)
    st.put("caravan", at=list(CARNUNTUM), move="trade", via=(KLODZKO, (16.9, 49.2)))
    conj(st)

    st.step("goods-aquileia", "More than amber", "2nd century AD", """Amber was the smallest share of the goods transported. Animal fur and skin, honey and wax were exported to the Romans along with it, in exchange for Roman glass, brass, gold and non-ferrous metals such as tin and copper, imported into the early Baltic region. Aquileia, capital of the Augustan tenth region, was a major Roman city; there Jewish artisans established a flourishing trade in glass-work, and the ancient Venetic trade in amber from the Baltic continued.""",
            date=when(100, end=(150,)), camera={"center": [14.5, 45.8], "zoom": 5.8},
            entities=[ent(*ROMAN, role="trading partner and ruler", show=True)])
    st.put("caravan", at=list(AQUILEIA), move="trade", via=(SOPRON, PTUJ, CELJE, EMONA, NAUPORTUS))
    st.state("aquileia", state="peak")
    st.note(offset(AQUILEIA, east=-250_000, north=-120_000), "Glass, brass, gold, tin, copper go north", "event")

    st.step("fortified-road", "A road guarded from raids", "2nd century AD", """As the road was a lucrative trade route connecting the Baltic Sea to the Mediterranean, Roman military fortifications were built along it to protect merchants and traders from Germanic raids. Aquileia was hard pressed in the war against the Marcomanni in 167, its fortifications fallen into disrepair during the long peace; in 168 Marcus Aurelius made it the principal fortress of the empire against the barbarians of the North and East. The route developed into an important trading and military route for the Roman Empire.""",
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
        city("biskupin", BISKUPIN, "Biskupin", name="Biskupin", qid="Q866393", kind="town"),
        city("wroclaw", WROCLAW, "Wroclaw", name="Wrocław", qid="Q1799", kind="town"),
        city("carnuntum", CARNUNTUM, "Carnuntum", name="Carnuntum", qid="Q508815", kind="city"),
        city("emona", EMONA, "Emona", name="Emona", qid="Q148327", kind="town"),
        city("aquileia", AQUILEIA, "Aquileia", name="Aquileia", kind="port"),
        city("rijeka", RIJEKA, "Tarsatica", name="Tarsatica", kind="port"),
        city("mycenae", MYCENAE, "Mycenae", name="Mycenae", qid="Q132564", kind="city"),
        city("qatna", QATNA, "Qatna", name="Qatna", qid="Q630734", kind="city"),
        march("land", "Overland amber road (reconstructed)", chain(NORTH, SILESIA, MORAVIA, SOUTH), route_kind="trade"),
        march("sea", "Sea lane to Greece and Syria (reconstructed)", sea_chain(ADRIATIC, LEVANT[1:]), route_kind="voyage"),
        march("branch", "Road from Nauportus to Tarsatica", chain(BRANCH), route_kind="trade"),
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
        title="The Amber Road, 16th century BC to 2nd century AD", date_label="16th century BC to 2nd century AD", year=-1600,
        period={"start": {"year": -1600}, "end": {"year": 200}},
        camera={"center": [18.0, 46.0], "zoom": 3.6},
        intro="""For thousands of years amber, sometimes dubbed the gold of the north, was carried from the North Sea and Baltic coasts to the Mediterranean. From at least the sixteenth century BC amber moved from Northern Europe to the Mediterranean: Baltic amber beads were found at Mycenae and in the breast ornament of Tutankhamun, and a royal tomb at Qatna in Syria held more amber than any other known second-millennium BC site in the Levant. In Roman times a main route ran from the Baltic coast through Poland and the land of the Boii to Aquileia on the Adriatic. Amber was the smallest share of the goods it carried. This story follows the road in ten steps, from the Bronze Age to the second century AD.""",
        outcome="The road became a Roman trading and military axis to the Adriatic, and its line still guides modern roads and a cycle route.",
        uncertainty="""Amber went overland by way of the Vistula and Dnieper; the line through Silesia and Moravia, the sea lane by the Adriatic to Greece and Syria, and the areas of Sicily, the Baltic coast, the Boii and the Roman lands are reconstructions on later town names. How the Sava and Kupa joined the road from Nauportus to Tarsatica is not stated. The Mycenae beads carry no date of their own. Tutankhamun's reign is given as c. 1333-1324 BC and as c. 1332-1323 BC. Biskupin is called an Iron Age settlement, and also a late Bronze Age settlement of the Lusatian culture from the 8th century BC. Kaup and Truso are called Old Prussian towns, but Truso is also described as a Viking Age port set up by Scandinavians and Kaup as an early medieval emporium. Whether the Boii lived in Bohemia is disputed, some scholars placing them toward south-western Slovakia; they gave way to the Marcomanni near the end of the 1st century BC. Carnuntum is placed in the province of Noricum, and is also described as capital of Pannonia Superior after the 1st century. Aquileia's founding is given as 181 BC and as 180/181 BC; its population, with no estimator named, is put at close to 100,000 in the 2nd century AD and at 100,000 soon after 168. The Delphi offering and the forts are undated. Branches from Hamburg over the Brenner Pass to Brindisi and Ambracia, and routes from the Pyrenean amber finds, lie off this line.""",
        legend=[{"swatch": "#b45309", "label": "Overland road (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Sea lane (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Amber coast, Sicily", "style": "fill"},
                {"swatch": "#7c3aed", "label": "Boii and Roman lands", "style": "fill"}],
        sources=[{"title": "Amber Road — Wikipedia", "url": "https://en.wikipedia.org/wiki/Amber_Road", "kind": "web"},
                 {"title": "Aquileia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Aquileia", "kind": "web"},
                 {"title": "Royal Hypogeum of Qatna — Wikipedia", "url": "https://en.wikipedia.org/wiki/Royal_Hypogeum_of_Qatna", "kind": "web"},
                 {"title": "Biskupin — Wikipedia", "url": "https://en.wikipedia.org/wiki/Biskupin", "kind": "web"},
                 {"title": "Truso — Wikipedia", "url": "https://en.wikipedia.org/wiki/Truso", "kind": "web"},
                 {"title": "Boii — Wikipedia", "url": "https://en.wikipedia.org/wiki/Boii", "kind": "web"},
                 {"title": "Carnuntum — Wikipedia", "url": "https://en.wikipedia.org/wiki/Carnuntum", "kind": "web"},
                 {"title": "Nordic Bronze Age — Wikipedia", "url": "https://en.wikipedia.org/wiki/Nordic_Bronze_Age", "kind": "web"}],
        sides=[{"id": "n", "name": "Amber suppliers", "color": "#b45309"},
               {"id": "s", "name": "Mediterranean buyers", "color": "#1d4ed8"}],
        units=[{"id": "caravan", "side": "n", "kind": "caravan", "label": "Amber caravan"},
               {"id": "ship", "side": "s", "kind": "merchant_ship", "label": "Amber cargo by sea"}],
        features=features,
    )
