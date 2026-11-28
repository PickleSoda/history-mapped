"""Neolithic Europe, 7000-3000 BC: the spread of farming from Anatolia — map story builder (schema 3, diffusion).
Sources: Wikipedia articles Neolithic Europe, Linear Pottery culture, Cardium pottery, Starčevo culture, Neolithic British
Isles, Funnelbeaker culture, Cucuteni-Trypillia culture, Varna Necropolis, Carnac stones, Newgrange, Skara Brae, read through
`brief` and `research`.
Anchors: sites from their Wikidata P625 (Çatalhöyük, Knossos, Franchthi, Sesklo, Varna, Carnac, Newgrange, Skara Brae,
Herxheim, Talheim, Antequera, Kuyavia).
Reconstructed (conjectural): every route and spread area, the approximate centres of cultures (Starčevo, Cucuteni, Funnelbeaker,
Britain, Iberia, Danube), and the sea legs of the Cardial route."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

CATAL = (32.828, 37.667)       # Çatalhöyük P625
KNOSSOS = (25.163, 35.298)     # P625
FRANCHTHI = (23.131, 37.422)   # P625
SESKLO = (22.841, 39.356)      # P625
STARCEVO = (20.65, 44.83)      # approximate: north bank of the Danube opposite Belgrade (conjectural)
VRABLE = (18.317, 48.25)       # municipality P625, used for the LBK Slovak sites
HERXHEIM = (8.191, 49.145)     # P625
TALHEIM = (9.186, 49.083)      # P625
KUYAVIA = (18.55, 52.7)        # P625
VARNA = (27.864, 43.213)       # P625
CUCUTENI = (27.0, 47.2)        # approximate centre (Moldova), conjectural
CARNAC = (-3.080, 47.593)      # P625
ANTEQUERA = (-4.548, 37.023)   # P625
NEWGRANGE = (-6.476, 53.695)   # P625
SKARA = (-3.342, 59.049)       # P625
PARIS_BASIN = (2.5, 49.0)      # conjectural centre
KENT = (0.9, 51.2)             # conjectural landing area
JUTLAND = (9.5, 56.0)          # conjectural centre of the northern funnel-beaker group
ELBE = (10.0, 53.5)

ANATOLIA_LEG = [CATAL, (29.5, 38.0), (27.0, 38.5)]
AEGEAN_LEG = [(27.0, 38.5), (25.163, 35.5), FRANCHTHI, SESKLO]
BALKAN_LEG = [SESKLO, (21.7, 41.6), (21.0, 43.5), STARCEVO]
DANUBE_LEG = [STARCEVO, (19.0, 46.5), VRABLE]
RHINE_LEG = [VRABLE, (14.0, 49.0), (11.0, 49.3), HERXHEIM, PARIS_BASIN]
# Cardial sea route: starts in Epirus/Corfu (earliest impressed ware, 6400-6200 BC), Albania and Dalmatia, Coppa Nevigata
# (Gulf of Manfredonia), round Italy through the Strait of Messina, Gulf of Genoa, Provence, Catalonia, Gibraltar, to the
# Mondego estuary. route(sea=True) does no land avoidance, so every waypoint is set offshore by hand.
CORFU = (19.9, 39.6)            # approximate
MONDEGO = (-8.95, 40.15)        # approximate: Mondego estuary, Figueira da Foz
CARDIAL_LEG1 = [CORFU, (19.0, 40.4), (18.9, 41.5), (15.8, 43.2), (16.5, 42.0), (16.15, 41.55)]
CARDIAL_LEG2 = [(16.15, 41.55), (17.4, 41.4), (18.8, 40.3), (18.5, 39.5), (17.2, 38.8), (16.4, 38.0), (16.0, 37.8),
                (15.6, 37.85), (15.58, 38.1), (15.68, 38.26), (15.7, 38.5), (14.8, 39.6), (12.2, 41.0), (10.6, 42.1),
                (9.85, 42.6), (9.63, 43.05), (9.5, 43.6), (8.9, 44.2), (8.0, 43.6), (6.5, 42.85), (5.4, 42.9), (3.7, 42.4),
                (3.2, 41.6)]
CARDIAL_LEG3 = [(3.2, 41.6), (1.4, 40.6), (0.5, 39.5), (0.5, 38.6), (-0.4, 37.4), (-2.0, 36.5), (-4.4, 36.4), (-5.4, 36.0),
                (-6.0, 35.9), (-9.3, 36.85), (-9.3, 37.9), (-9.7, 38.7), (-9.8, 39.4), MONDEGO]
CUCUTENI_AREA = [(25.6, 45.7), (28.0, 45.5), (30.2, 46.6), (31.3, 49.6), (30.4, 50.4), (26.5, 49.6), (24.5, 48.2)]  # Brașov to Kyiv
ATLANTIC_LEG = [PARIS_BASIN, (0.0, 48.5), (-2.0, 47.8), CARNAC]
BRITAIN_LEG = [PARIS_BASIN, (1.5, 50.5), KENT, (-2.0, 51.5), (-3.0, 53.5), NEWGRANGE]
NORTH_LEG = [HERXHEIM, (8.5, 51.5), ELBE, JUTLAND]

FARMERS = ("Early European Farmers", "Q85758238")
WHG = ("Western Hunter-Gatherers", "Q84405810")


def build() -> dict:
    st = Story()

    st.step("origins", "Farmers on the Anatolian edge", "about 7000 BC",
            """Farming began in the Near East after the last glaciation, and by the eighth millennium BC the region had
            several distinct farming cultures. Çatalhöyük, a very large settlement on the Konya Plain of southern Anatolia
            occupied from about 7500 to 5600 BC, is one of the Anatolian groups with which Europe's first farming cultures
            show continuity. The crop and herd package that reached Europe was einkorn, emmer, barley, lentils, pigs, goats,
            sheep and cattle, with pottery made by hand. The evidence points to western Anatolia as the way in, and genetic
            data suggest no animal was domesticated independently in Europe. Beyond the Aegean, Europe was still home to
            Mesolithic foragers, among them the western hunter-gatherers.""",
            date=when(-7000, end=(-6500,)),
            camera={"center": [28.0, 38.5], "zoom": 5.0},
            entities=[ent(*FARMERS, role="the migrating farming population"),
                      ent(*WHG, role="the foragers already in Europe")])
    st.state("route", active=True, line=chain(ANATOLIA_LEG))
    st.state("catal", active=True)
    st.state("reach", active=True, area=hull(CATAL, (27.0, 38.5), (30.0, 40.0), (30.0, 37.0), km=40))
    st.put("farmers", start=list(CATAL), at=[27.0, 38.5], move="migrate", via=[(29.5, 38.0)])
    conj(st)

    st.step("aegean", "Crete, the Peloponnese and Thessaly", "about 6500 BC",
            """By about 6500 BC food-producing communities appear at Knossos on Crete, at Franchthi Cave in the Argolid and
            at a number of mainland sites in Thessaly, the radiocarbon dates putting them among the earliest in Europe.
            Their material culture shows some continuity with Anatolia. Franchthi had sheltered people since the Upper
            Palaeolithic and is counted as Europe's first Neolithic site. Sesklo in Thessaly later became one of the heavily
            fortified settlements of 3,000 to 4,000 people found in southeastern Europe.""",
            date=when(-6500, end=(-6200,)),
            camera={"center": [24.5, 38.0], "zoom": 5.6},
            entities=[ent(*FARMERS, role="settlers of the Aegean")])
    st.state("route", line=chain(ANATOLIA_LEG, AEGEAN_LEG))
    st.state("knossos", active=True)
    st.state("franchthi", active=True)
    st.state("sesklo", active=True)
    st.state("reach", area=hull(CATAL, (30.0, 40.0), SESKLO, (22.0, 37.5), KNOSSOS, (30.0, 36.8), km=40))
    st.put("farmers", at=list(SESKLO), move="migrate", via=[KNOSSOS, FRANCHTHI])
    conj(st)

    st.step("balkans", "Up into the Balkans", "about 6200 BC",
            """The Starčevo culture, dated about 6200 to 4500 BC, carried farming and pottery from central Greece into the
            inland Balkans, probably along the river valleys of North Macedonia and the Morava. Its oldest dated sites, in
            Serbia and Kosovo, go back to about 6200 BC; by about 6000 BC settlements had reached northern Serbia, where the
            type site lies on the Danube opposite Belgrade. Settlers favoured patches of fertile alluvial soil and bypassed
            the mountains, a leapfrogging pattern that archaeologists call saltatory.""",
            date=when(-6200, end=(-5500,)),
            camera={"center": [22.0, 42.5], "zoom": 5.4},
            entities=[ent("Starčevo culture", "Q1483547", role="Balkan farming culture"),
                      ent(*FARMERS, role="settlers")])
    st.state("route", line=chain(ANATOLIA_LEG, AEGEAN_LEG, BALKAN_LEG))
    st.state("starcevo", active=True)
    st.state("reach", area=hull(SESKLO, (20.6, 40.5), STARCEVO, (23.5, 44.8), (26.0, 42.5), (23.5, 40.5), km=50))
    st.put("farmers", at=list(STARCEVO), move="migrate", via=BALKAN_LEG[1:-1])
    conj(st)

    st.step("cardial", "Cardial farmers along the Mediterranean", "about 6000 to 5500 BC",
            """While farming moved inland, a second stream followed the coasts. The Cardial or impressed ware culture,
            named for pottery imprinted with cockle shells, began in Epirus and Corfu about 6400 to 6200 BC. Settlements
            followed in Albania and Dalmatia between 6100 and 5900 BC, and at Coppa Nevigata in southern Italy perhaps by
            6000 BC; along the Adriatic its pottery stayed distinct from the inland Balkan wares for almost 1,000 years.
            Farther west the secure radiocarbon dates are all about 5500 BC from the Gulf of Genoa to the Mondego estuary
            in Portugal, 2,000 km in perhaps 100 to 200 years, which suggests colonies planted by sea along the coast.""",
            date=when(-6000, end=(-5500,)),
            camera={"center": [5.5, 40.5], "zoom": 4.2},
            entities=[ent("Cardial Ware", "Q1035710", role="Mediterranean coastal farming culture"),
                      ent(*FARMERS, role="coastal settlers")])
    st.state("cardialroute", active=True, line=sea_chain(CARDIAL_LEG1, CARDIAL_LEG2, CARDIAL_LEG3))
    st.hide("farmers")
    st.put("sailors", start=list(CORFU), at=list(MONDEGO), move="sail",
           via=CARDIAL_LEG1[1:] + CARDIAL_LEG2[1:] + CARDIAL_LEG3[1:-1])
    conj(st)

    st.step("lbk", "The Linear Pottery villages", "about 5500 BC",
            """About 700 years after farmers first spread towards the northern Balkans, the Linear Pottery culture,
            Linearbandkeramik, appeared on the middle Danube and flourished about 5500 to 4500 BC. Important sites include
            Nitra and Vráble in Slovakia and Bylany in the Czech Republic; its pottery was simple cups, bowls and jugs with
            incised decoration. Settlement of the Pannonian plain itself was delayed. In Kuyavia in Poland, traces of
            cheese-making date to about 5500 BC, the earliest evidence known. The culture was a major event in the spread
            of farming across Europe.""",
            date=when(-5500, end=(-5000,)),
            camera={"center": [17.0, 47.5], "zoom": 4.8},
            entities=[ent("Linear Pottery culture", "Q806348", role="Danubian farming culture"),
                      ent(*FARMERS, role="Danube farmers")])
    st.state("route", line=chain(ANATOLIA_LEG, AEGEAN_LEG, BALKAN_LEG, DANUBE_LEG))
    st.state("vrable", active=True)
    st.state("kuyavia", active=True)
    st.state("reach", area=hull(SESKLO, STARCEVO, (23.5, 47.0), VRABLE, KUYAVIA, (14.0, 49.5), (23.5, 40.5), km=50))
    st.hide("sailors")
    st.put("farmers", start=list(STARCEVO), at=list(VRABLE), move="migrate", via=[(19.0, 46.5)])
    conj(st)

    st.step("rhine", "Westward to the Rhine, and violence", "about 5300 to 5000 BC",
            """Linear Pottery settlement spread along the rivers, some 1,500 km in about 360 years, down the Rhine and Elbe
            and west as far as the Paris Basin. Violence between its communities left its mark: the Talheim pit in southern
            Germany holds victims of organised violence from about 5000 BC. Herxheim, in southwest Germany, held the
            scattered remains of more than a thousand people from different, in some cases faraway, regions who died about
            5000 BC; whether they were war captives or sacrificed is unclear. The genome of a woman buried in a Linear
            Pottery grave at Stuttgart was used in 2014 to define the Early European Farmer ancestry.""",
            date=when(-5300, end=(-5000,)),
            camera={"center": [9.0, 49.5], "zoom": 5.0},
            entities=[ent("Linear Pottery culture", "Q806348", role="Rhine settlements"),
                      ent("Herxheim", "Q5745145", role="mass-deposit site"),
                      ent("Talheim Death Pit", "Q1907404", role="mass grave")])
    st.state("route", line=chain(ANATOLIA_LEG, AEGEAN_LEG, BALKAN_LEG, DANUBE_LEG, RHINE_LEG))
    st.state("herxheim", active=True)
    st.state("talheim", active=True)
    st.state("reach", area=hull(SESKLO, STARCEVO, (23.5, 47.0), KUYAVIA, (10.0, 51.0), HERXHEIM, PARIS_BASIN,
                                 (13.0, 47.5), km=50))
    st.put("farmers", at=list(PARIS_BASIN), move="migrate", via=RHINE_LEG[1:-1])
    conj(st)

    st.step("cucuteni", "Mega-settlements in the east", "about 5000 to 3500 BC",
            """From the Carpathians to the Dnieper the Cucuteni-Trypillia culture, about 5050 to 2950 BC, came to cover some
            350,000 square kilometres of Moldova, Ukraine and Romania, roughly from Brașov to Kyiv. In its middle phase, about 4100
            to 3500 BC, it built some of the largest settlements in Eurasia, with up to three thousand structures and
            perhaps 20,000 to 46,000 people. Talianki in Ukraine, with some 15,000, was as large as the cities of Sumer,
            which came more than five centuries later. With some exceptions, population across Europe fell sharply after
            5000 BC and stayed low for about 1,500 years.""",
            date=when(-5000, end=(-3500,)),
            camera={"center": [27.5, 47.8], "zoom": 4.8},
            entities=[ent("Cucuteni–Trypillia culture", "Q1162419", role="eastern farming culture")])
    st.state("cucuteni", active=True, area=hull(*CUCUTENI_AREA, km=30))
    st.state("reach", area=hull(SESKLO, STARCEVO, VRABLE, KUYAVIA, (30.0, 49.0), (28.0, 43.8), (23.5, 40.5),
                                 (10.0, 51.0), HERXHEIM, PARIS_BASIN, km=50))

    st.step("varna", "Copper and gold at Varna", "about 4600 to 4200 BC",
            """In the Balkans the Neolithic merged into the Copper Age, as copper smelting spread and copper tools became
            common. The Varna Necropolis in Bulgaria holds the gold treasure most often called the oldest in the world,
            dated 4600 to 4200 BC and laid in graves as offerings, though other Bulgarian finds are considered no less old.
            The graves show marked differences in status, and trade links with distant lands, possibly the lower Volga and
            the Cyclades, even while Europe's population was low.""",
            date=when(-4600, end=(-4200,)),
            camera={"center": [27.0, 43.5], "zoom": 5.8},
            entities=[ent("Varna Necropolis", "Q946052", role="gold-rich Copper Age cemetery")])
    st.state("varna", active=True, state="peak")

    st.step("atlantic", "Iberia and the Atlantic coast", "about 4500 to 4000 BC",
            """The coastal and inland streams eventually met the Atlantic. In Iberia and along the Atlantic, farmers and the
            local foragers lived side by side for as long as a thousand years, and radiocarbon dates show the overlap clearly.
            A 2017 study of ancient DNA from Hungary, Germany and Spain found forager ancestry rising slowly in the farmers:
            by the late Neolithic about 10 percent in Hungary, 25 percent in Germany and as much as 50 percent in Iberia.
            In Brittany, stone rows and tombs at Carnac were set up between 4500 and 3300 BC.""",
            date=when(-4500, end=(-4000,)),
            camera={"center": [-3.0, 43.0], "zoom": 4.4},
            entities=[ent("Carnac stones", "Q833850", role="Breton megaliths"),
                      ent(*WHG, role="foragers living alongside")])
    st.state("route", line=chain(ANATOLIA_LEG, AEGEAN_LEG, BALKAN_LEG, DANUBE_LEG, RHINE_LEG, ATLANTIC_LEG))
    st.state("carnac", active=True)
    st.state("iberia", active=True, area=hull((-0.4, 39.5), (-8.8, 38.8), (-7.5, 37.2), (-2.0, 36.8), (-1.5, 41.0), km=40))
    st.put("farmers", at=list(CARNAC), move="migrate", via=ATLANTIC_LEG[1:-1])
    conj(st)

    st.step("britain", "Across to Britain and Ireland", "about 4000 BC",
            """Around 4000 BC migrants from the continent began arriving in the British Isles, where the Neolithic lasted
            from about 4100 to 2500 BC. They cleared forest for fields and made polished stone tools. DNA studies show the
            newcomers mixed little with the earlier foragers; there was a substantial population replacement. Groups in
            Britain may have been small, possibly 50 to 100 people, and highly mobile cattle-herders. The earliest
            monuments were chambered tombs; stone circles took over in the Late Neolithic.""",
            date=when(-4100, end=(-3800,)),
            camera={"center": [-3.0, 52.5], "zoom": 5.2},
            entities=[ent("Neolithic British Isles", "Q6993183", role="Neolithic of Britain and Ireland"),
                      ent("Great Britain (island)", "Q23666", role="destination"),
                      ent(*WHG, role="displaced foragers")])
    st.state("routebritain", active=True, line=chain(BRITAIN_LEG))
    st.state("britain", active=True, area=hull(KENT, (-2.0, 51.0), (-3.0, 53.0), (0.0, 53.0), km=40))
    st.put("farmers", start=list(PARIS_BASIN), at=list(KENT), move="sail", via=[(1.5, 50.5)])
    conj(st)

    st.step("north", "Funnel beakers in the north", "about 4100 to 3500 BC",
            """The Funnelbeaker culture, about 4100 to 2800 BC, emerged in northern Germany. It is described as a merger of
            local farming and forager traditions between the lower Elbe and middle Vistula, though archaeology points
            strongly to colonists from the Michelsberg culture of central Europe. It spread rapidly into southern
            Scandinavia and Poland, replacing the Ertebølle foragers and bringing farming and herding to the north. The
            Baltic region, reached about 3500 BC, came last. Naked barley and emmer wheat dominate the crop remains, and
            its people carried 30 to 50 percent forager ancestry, depending on the region.""",
            date=when(-4100, end=(-3500,)),
            camera={"center": [12.0, 54.5], "zoom": 5.0},
            entities=[ent("Funnelbeaker culture", "Q875115", role="northern farming culture"),
                      ent("Ertebølle culture", "Q1362485", role="local forager predecessors")])
    st.state("routenorth", active=True, line=chain(NORTH_LEG))
    st.state("north", active=True, area=hull(ELBE, JUTLAND, (13.5, 55.7), KUYAVIA, (11.0, 51.5), km=40))
    st.put("farmers", start=list(HERXHEIM), at=list(JUTLAND), move="migrate", via=NORTH_LEG[1:-1])
    conj(st)

    st.step("monuments", "Tombs, villages and stone circles", "about 3300 to 3000 BC",
            """By the late fourth millennium BC the farming landscape carried its own monuments. Newgrange in County Meath, a
            great passage tomb, was built around 3100 BC, older than Stonehenge; its white quartz front is a disputed
            20th-century reconstruction. On Orkney the stone-built village at Skara Brae was occupied from about 3180 to
            2500 BC, the most complete Neolithic village in Europe. The dolmens at Antequera in Andalusia, begun about 3700
            BC, belong to the same age of megalith building, which ran mainly along Europe's Atlantic coast.""",
            date=when(-3300, end=(-3000,)),
            camera={"center": [-4.0, 54.0], "zoom": 4.6},
            entities=[ent("Newgrange", "Q339503", role="passage tomb"),
                      ent("Skara Brae", "Q816437", role="Neolithic village"),
                      ent("Antequera Dolmens Site", "Q97633694", role="Andalusian dolmens")])
    st.state("newgrange", active=True)
    st.state("skara", active=True)
    st.state("antequera", active=True)
    st.hide("farmers")

    st.step("end", "Decline and the next wave", "about 3000 BC",
            """Between 3000 and 2500 BC populations fell across most of Europe, possibly from climate, plague or mass
            migration; a study of twelve regions pointed to an internal rather than a climatic cause. The Neolithic ended at
            different times: about 3000 BC in the southeast, nearer 1700 BC in the northwest. Near its close, about 2500 BC,
            herders from the Pontic-Caspian steppe, linked to the Yamnaya culture, moved west in large numbers, and the
            farmers' male lines were almost entirely replaced in the genetic record while their female lines remained
            frequent. That later story is told separately.""",
            date=when(-3000),
            camera={"center": [15.0, 49.0], "zoom": 3.6},
            entities=[ent("Yamnaya culture", "Q426737", role="steppe herders arriving next"),
                      ent("Neolithic Europe", "Q1275904", role="the period")])
    st.state("reach", area=hull(SESKLO, (23.5, 40.5), (28.0, 43.8), (30.0, 48.5), KUYAVIA, ELBE, (2.5, 49.0), (13.0, 47.0),
                                 km=50))

    features = [
        city("catal", CATAL, "Çatalhöyük", name="Çatalhöyük", qid="Q192522", kind="site"),
        city("knossos", KNOSSOS, "Knossos", name="Knossos", qid="Q173527", kind="site"),
        city("franchthi", FRANCHTHI, "Franchthi Cave", name="Franchthi Cave", qid="Q1441331", kind="site"),
        city("sesklo", SESKLO, "Sesklo", name="Sesklo", qid="Q38281192", kind="site"),
        site("starcevo", STARCEVO, "Starčevo", "Starčevo culture", "Q1483547"),
        site("vrable", VRABLE, "Vráble and the Linear Pottery sites", "Linear Pottery culture", "Q806348"),
        site("kuyavia", KUYAVIA, "Kuyavia, early cheese about 5500 BC", "Kuyavia", "Q836693"),
        site("herxheim", HERXHEIM, "Herxheim", "Herxheim", "Q5745145"),
        site("talheim", TALHEIM, "Talheim", "Talheim Death Pit", "Q1907404"),
        site("varna", VARNA, "Varna Necropolis", "Varna Necropolis", "Q946052"),
        site("carnac", CARNAC, "Carnac stones", "Carnac stones", "Q833850"),
        site("antequera", ANTEQUERA, "Antequera Dolmens", "Antequera Dolmens Site", "Q97633694"),
        site("newgrange", NEWGRANGE, "Newgrange", "Newgrange", "Q339503"),
        site("skara", SKARA, "Skara Brae", "Skara Brae", "Q816437"),
        march("route", "Overland spread, Anatolia to the Rhine", chain(ANATOLIA_LEG, AEGEAN_LEG, BALKAN_LEG, DANUBE_LEG,
                                                                         RHINE_LEG, ATLANTIC_LEG), route_kind="migration"),
        march("cardialroute", "Cardial coastal spread", sea_chain(CARDIAL_LEG1, CARDIAL_LEG2, CARDIAL_LEG3),
              route_kind="migration"),
        march("routebritain", "To Britain and Ireland", chain(BRITAIN_LEG), route_kind="migration"),
        march("routenorth", "Into the north European plain", chain(NORTH_LEG), route_kind="migration"),
        region("reach", "spread", "Farming reached (reconstructed)", hull(CATAL, (30.0, 40.0), (27.0, 38.5), km=40),
               side="farmers"),
        region("cucuteni", "extent", "Cucuteni-Trypillia area", hull(*CUCUTENI_AREA, km=30), side="farmers"),
        region("iberia", "spread", "Iberian farming, reconstructed", hull((-0.4, 39.5), (-8.8, 38.8), (-2.0, 36.8), km=40),
               side="farmers"),
        region("britain", "spread", "Britain, reconstructed", hull(KENT, (-2.0, 51.0), (-3.0, 53.0), km=40), side="farmers"),
        region("north", "spread", "Funnelbeaker area, reconstructed", hull(ELBE, JUTLAND, KUYAVIA, km=40), side="farmers"),
    ]
    return st.doc(
        schema=3, slug="neolithic-europe", kind="diffusion",
        entity={"name": "Neolithic Europe", "wikidata": "Q1275904"},
        title="Neolithic Europe: the spread of farming, 7000 to 3000 BC",
        date_label="7000-3000 BC", year=-7000,
        period={"start": {"year": -7000}, "end": {"year": -3000}},
        camera={"center": [15.0, 45.0], "zoom": 3.4},
        intro="""Farming reached Europe from western Anatolia, with its crops, domestic animals and pottery already formed, and
        spread across the continent over about 2,500 years, from the Aegean by about 6500 BC to Britain about 4000 BC. Across
        the whole sweep the front moved at roughly a kilometre a year, unevenly: it leapfrogged from one patch of fertile soil
        to another, followed the Danube and the Mediterranean coasts, and met a Mesolithic population that survived beside the
        farmers for centuries. This story follows the Danube and Rhine route, the coastal Cardial route, the crossing to Britain,
        the northern funnel-beaker lands and the megalithic monuments, then closes about 3000 BC as populations fell.""",
        outcome="""By about 3000 BC farming was established from the Aegean to Orkney. In the southeast the Neolithic was giving way
        to the Copper and Bronze Ages; in the northwest it lasted to about 1700 BC.""",
        uncertainty="""No written sources survive. All routes and spread areas are reconstructions from radiocarbon dates and ancient DNA: the
        Anatolia-to-Rhine corridor, the Cardial sea legs, the crossing to Britain and the route into the north are drawn
        as conjectural, and the farmed area and culture areas (Cucuteni, Funnelbeaker, Iberia, Britain) are approximate hulls.
        The Cardial boat routes are unknown; the line is drawn round the coasts between the dated sites. The earliest farming
        evidence in the British Isles comes from Ireland and probably the Isle of Man, not southern Britain, so the landing
        drawn in Kent is a guess. Scholars have long argued between replacement by incoming farmers and the adoption of
        farming by foragers (demic versus cultural diffusion); ancient DNA favours substantial migration with regionally
        varying mixing. The dates given are ranges, not sharp events.""",
        legend=[{"swatch": "#b45309", "label": "Spread route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Area farmed (reconstructed)", "style": "fill"}],
        sources=[{"title": "Neolithic Europe - Wikipedia", "url": "https://en.wikipedia.org/wiki/Neolithic_Europe", "kind": "web"},
                 {"title": "Linear Pottery culture - Wikipedia", "url": "https://en.wikipedia.org/wiki/Linear_Pottery_culture", "kind": "web"},
                 {"title": "Cardium pottery - Wikipedia", "url": "https://en.wikipedia.org/wiki/Cardium_pottery", "kind": "web"},
                 {"title": "Neolithic British Isles - Wikipedia", "url": "https://en.wikipedia.org/wiki/Neolithic_British_Isles", "kind": "web"},
                 {"title": "Starčevo culture - Wikipedia", "url": "https://en.wikipedia.org/wiki/Star%C4%8Devo_culture", "kind": "web"},
                 {"title": "Cucuteni–Trypillia culture - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Cucuteni%E2%80%93Trypillia_culture", "kind": "web"},
                 {"title": "Funnelbeaker culture - Wikipedia", "url": "https://en.wikipedia.org/wiki/Funnelbeaker_culture", "kind": "web"},
                 {"title": "Newgrange - Wikipedia", "url": "https://en.wikipedia.org/wiki/Newgrange", "kind": "web"}],
        sides=[{"id": "farmers", "name": "Early European Farmers", "color": "#b45309"}],
        units=[{"id": "farmers", "side": "farmers", "kind": "group", "label": "Farming settlers"},
               {"id": "sailors", "side": "farmers", "kind": "group", "label": "Coastal Cardial settlers"}],
        features=features,
    )
