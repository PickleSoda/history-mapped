"""Bell Beaker culture, c. 2800-1800 BCE: map story builder (schema 3, diffusion).
Sources: the Wikipedia article on the Bell Beaker culture (Origins, Expansion and Corded Ware contacts, Migration,
Iberia, Central Europe, Britain, Ireland, Italy, Sardinia, Netherlands, End of a distinct Beaker culture).
Anchors: named sites from their P625 in the brief; the other points are regional centres.
Reconstructed: every route and area; the sources describe insular concentrations, not a contiguous territory."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

TAGUS = (-9.139, 38.722)
VNSP = (-8.840, 39.220)       # Vila Nova de Sao Pedro P625
MILLARES = (-2.522, 36.963)   # Los Millares P625
STONEHENGE = (-1.826, 51.179)
NEWGRANGE = (-6.476, 53.695)
ROSS = (-9.537, 52.038)       # Ross Island P625
PETIT = (7.348, 46.231)       # Le Petit-Chasseur P625
BREST = (-3.0, 48.0)          # Brittany P625 centroid
VELUWE = (5.9, 52.15)         # Veluwe, regional centre
CSEPEL = (19.07, 47.40)       # Csepel Island, Budapest
POMMELTE = (11.85, 51.95)     # Pommelte enclosure, regional
TIEL = (5.43, 51.89)          # Tiel, regional
GARDA = (10.7, 45.6)          # Lake Garda, regional
MALLORCA = (2.95, 39.6)
SARD = (9.0, 40.0)            # Sardinia P625
NJUT = (9.8, 57.0)
WJUT = (8.4, 56.0)
CORNWALL = (-4.8, 50.4)
VISTULA = (20.0, 50.0)
BOHEMIA = (14.4, 50.0)
BAVARIA = (11.5, 48.5)
MORAVIA = (17.0, 49.2)
GOLFE = (3.6, 43.2)

IB1 = [TAGUS, (-8.0, 38.0), (-5.5, 37.4), MILLARES]
ATL = [TAGUS, (-9.3, 38.66), (-9.65, 38.7), (-9.75, 39.5), (-9.5, 41.5), (-9.7, 42.8), (-9.65, 43.35),
       (-8.6, 43.9), (-7.6, 44.1), (-6.0, 44.5), (-3.0, 47.0), (-2.9, 47.6)]  # offshore round Roca, Finisterre, Ortegal
LOIRE = [(-2.9, 47.6), (-1.5, 47.2), (1.9, 48.0), (2.35, 48.85), (4.0, 50.0), (4.9, 51.5), VELUWE]
MED = [MILLARES, (-0.6, 38.4), (2.2, 41.0), GOLFE, (4.8, 44.0), (7.0, 45.1), (9.7, 45.3), GARDA]
ISLES = [GOLFE, (5.5, 41.0), SARD]
CHAN = [VELUWE, (3.3, 51.6), (0.6, 51.3), (-1.0, 51.1), STONEHENGE]
IRL = [STONEHENGE, (-3.0, 51.5), (-5.0, 52.6), (-6.2, 53.3), NEWGRANGE]
CORK = [(-6.2, 53.3), (-8.0, 52.6), ROSS]
EAST = [VELUWE, (8.5, 50.1), BAVARIA, BOHEMIA, MORAVIA, CSEPEL]
VIS = [MORAVIA, (18.5, 49.8), VISTULA]
NORTH = [VELUWE, (7.5, 53.5), WJUT, NJUT]
WCORN = [STONEHENGE, (-3.0, 51.0), CORNWALL]

POLY = ("Bell Beaker culture", "Q470867")
CW = ("Corded Ware", "Q933996")
UN = ("Unetice culture", "Q773818")


def build() -> dict:
    st = Story()

    st.step("tagus", "The Tagus estuary", "About 2800 BCE", """Some of the earliest maritime Beaker pots come from the Tagus estuary in Portugal, with radiocarbon dates in the twenty-eighth century BCE and some at about 2750. Researchers differ on what lay behind them. One view derives the style from small impressed Copoz beakers around the estuary; another sees seaborne contact with Morocco. Newer work treats the Beaker phenomenon as an idea and a style that joined different traditions, not one people. In the Vila Nova culture, the presence or absence of Beaker material divides the sequence into two periods.""",
            date=when(-2800, end=(-2700,)), camera={"center": [-7.0, 39.0], "zoom": 5.0},
            entities=[ent(*POLY, role="the phenomenon", show=True)])
    st.state("tagus", active=True, state="founded")
    st.state("vnsp", active=True)
    st.state("origin", active=True, state="new", area=hull(TAGUS, VNSP, (-8.9, 38.2), km=35))
    st.put("w", at=list(TAGUS))

    st.step("brittany", "By sea to Brittany and up the Loire", "About 2600 BCE", """The first moves out of the Tagus were by sea. A northern move reached the southern coast of Armorica, where an enclave formed in what is now Brittany. From there the Beaker network followed an old axe-exchange corridor: the Loire, then across the Gatinais to the Seine, then to the lower Rhine. Maritime Beakers are thought to have reached the lower Rhine around 2600 BCE. The exact track of that corridor is not recorded and is a reconstruction.""",
            date=when(-2600, end=(-2500,)), camera={"center": [-1.0, 46.5], "zoom": 4.6},
            entities=[ent(*POLY, role="the phenomenon", show=True)])
    st.state("route-atl", active=True, line=chain(ATL))
    st.state("brittany", active=True)
    st.state("route-loire", active=True, line=chain(LOIRE))
    st.put("n", start=list(TAGUS), at=list(VELUWE), move="spread", via=ATL[1:] + LOIRE[1:-1])
    st.state("veluwe", active=True)
    conj(st)

    st.step("iberia", "Into the Iberian interior", "About 2500 BCE", """Later dates come from Andalusia, c. 2500 to 2200 BCE, so the style reached the south later than Portugal. Corded beakers turn up near the coasts, in three zones: the western Pyrenees, the lower Ebro with the east coast, and the north-west. At Los Millares, Beaker material likewise marks the line between two periods of the local Copper Age culture. Beaker use here marks the late Chalcolithic and runs into the first centuries of the Bronze Age.""",
            date=when(-2500, end=(-2200,)), camera={"center": [-5.0, 39.5], "zoom": 5.0},
            entities=[ent(*POLY, role="the phenomenon", show=True)])
    st.state("origin", area=hull(TAGUS, VNSP, MILLARES, (-1.0, 41.5), (-8.5, 42.5), km=60))
    st.state("route-ib", active=True, line=chain(IB1))
    st.state("millares", active=True)
    st.put("w", at=list(MILLARES), move="spread", via=IB1[1:-1])
    conj(st)

    st.step("med", "The Mediterranean enclaves", "About 2500 BCE", """A southern move reached the Mediterranean. Enclaves appeared in south-western Spain and in southern France around the Gulf of Lion, and Beaker material reached the Po Valley, probably along the western Alpine routes once used to distribute jadeite axes. In Italy the style, from about 2500 to 2200 BCE, was adopted selectively beside the older Remedello and Rinaldone cultures. It is strongest around Lake Garda and in Tuscany. The north-west shows links to the Rhone, the east to Central Europe.""",
            date=when(-2500, end=(-2200,)), camera={"center": [5.0, 42.5], "zoom": 4.6},
            entities=[ent(*POLY, role="the phenomenon", show=True)])
    st.state("route-med", active=True, line=chain(MED))
    st.state("garda", active=True)
    st.state("po", active=True, state="new", area=hull((8.5, 45.2), GARDA, (11.8, 45.0), (10.5, 44.6), km=40))
    st.put("s", start=list(MILLARES), at=list(GARDA), move="spread", via=MED[1:-1])
    conj(st)

    st.step("rhine", "Where Beaker met Corded Ware", "About 2500 BCE", """The Rhine formed the western edge of the great Corded Ware zone, and the two traditions met there. Beaker settlements in Central Europe have proved hard to identify. Single burials with weapons, often under barrows, differ from the collective, weaponless burials of earlier western Europe. A 2014 review found that single and communal burial both occur across the Beaker zone, which undercuts the older idea that single burial was borrowed from Corded Ware and carried west.""",
            date=when(-2500), camera={"center": [6.0, 51.0], "zoom": 5.2},
            entities=[ent(*POLY, role="the phenomenon", show=True), ent(*CW, role="eastern neighbour", show=True)])
    st.state("rhine", active=True, state="new", area=hull(VELUWE, (4.0, 50.0), (7.5, 50.0), (7.0, 53.0), km=40))

    st.step("danube", "Up the rivers to Hungary", "About 2500 BCE", """Radiocarbon work puts the start of Beaker in Central Europe at about 2500 BCE, and the culture reached Csepel Island in Hungary by about that time. The great river systems shaped the spread. In the Carpathian Basin the Beaker people met the Vucedol and Makó-Kosihy-Caka communities, and took up local forms such as the polypod cup. Southern Germany and Bohemia show Beaker house pottery with no local ancestor, which is why some see an intrusion there.""",
            date=when(-2500, end=(-2300,)), camera={"center": [13.0, 49.0], "zoom": 4.9},
            entities=[ent(*POLY, role="the phenomenon", show=True), ent(*CW, role="neighbour", show=True)])
    st.state("route-east", active=True, line=chain(EAST))
    st.state("csepel", active=True)
    st.state("central", active=True, state="new", area=hull(BAVARIA, BOHEMIA, MORAVIA, CSEPEL, (11.5, 47.5), km=50))
    st.put("e", start=list(VELUWE), at=list(CSEPEL), move="spread", via=EAST[1:-1])
    conj(st)

    st.step("britain", "Across the Channel", "About 2500 BCE", """Beakers reached Britain in about 2500 BCE. The earliest British types resemble those of the Rhine, and later ones those of Ireland. Genetic work reports arrivals of Corded Ware related people that ended in a near total turnover of the British population, though the pots themselves mostly come from graves. In Ireland the beakers also arrive in about 2500 BCE, and there they appear more in houses than in graves. The crossing routes are not recorded; they are inferred from pottery styles.""",
            date=when(-2500, end=(-2400,)), camera={"center": [-3.0, 52.5], "zoom": 5.0},
            entities=[ent(*POLY, role="the phenomenon", show=True)])
    st.state("route-chan", active=True, line=chain(CHAN))
    st.state("route-irl", active=True, line=chain(IRL))
    st.state("stonehenge", active=True)
    st.state("newgrange", active=True)
    st.state("britain", active=True, state="new", area=hull(STONEHENGE, (0.5, 51.4), (-2.5, 52.5), (-2.5, 50.8), km=50))
    st.put("b", start=list(VELUWE), at=list(NEWGRANGE), move="sail", via=CHAN[1:] + IRL[1:-1])
    conj(st)

    st.step("eastward", "Eastward into the Corded Ware horizon", "From about 2400 BCE", """From about 2400 BCE the Beaker network spread east into the Corded Ware horizon. It replaced Corded Ware as far as the Vistula in Poland. Heyd concluded in 1998 that Beaker was intrusive in southern Germany and lived alongside local Corded Ware for a time. Meanwhile the Single Grave tradition of the north shared this period. The Vistula leg is a conjectural extension of the Danube line.""",
            date=when(-2400), camera={"center": [16.0, 50.5], "zoom": 5.0},
            entities=[ent(*POLY, role="the phenomenon", show=True), ent(*CW, role="displaced", show=True)])
    st.state("route-vis", active=True, line=chain(VIS))
    st.state("vistula", active=True, state="new", area=hull(MORAVIA, VISTULA, (18.0, 51.5), (15.0, 51.0), km=40))
    st.put("e", at=list(VISTULA), move="spread", via=VIS[1:-1])
    conj(st)

    st.step("ross", "Copper in Ireland", "2400 to 2200 BCE", """The earliest copper production in Ireland, found at Ross Island in the south-west and dated to 2400 to 2200 BCE, goes with early Beaker pottery. Local sulpharsenide ores were smelted to make the first copper axes of Britain and Ireland. The same techniques were in use around the Tagus and in western and southern France, so the technology can be set against the same western network. The route from the Irish Sea coast to Ross Island is not recorded and is a simple reconstruction.""",
            date=when(-2400, end=(-2200,)), camera={"center": [-7.0, 52.8], "zoom": 5.8},
            entities=[ent(*POLY, role="the phenomenon", show=True)])
    st.state("route-cork", active=True, line=chain(CORK))
    st.state("ross", active=True, state="founded")
    st.put("b", at=list(ROSS), move="spread", via=CORK[1:-1])
    conj(st)

    st.step("amesbury", "Beaker burials near Stonehenge", "About 2300 BCE", """In Wessex, rich Beaker burials gather around Stonehenge, whose Neolithic form was elaborated at this time. The Amesbury Archer is one example, and the later Bush Barrow another. Similar circular enclosures were built in central Germany, and Pommelte, made by Beaker people about 2300 BCE, resembles Stonehenge closely. Its excavators hold that the two monuments were built by the same culture with the same view of the world.""",
            date=when(-2300), camera={"center": [3.0, 52.0], "zoom": 4.6},
            entities=[ent(*POLY, role="the phenomenon", show=True)])
    st.state("pommelte", active=True)
    st.state("stonehenge", state="peak")

    st.step("unetice", "Central Europe's Beaker ends", "About 2300 BCE", """In Central Europe the distinct Beaker culture was over by about 2300 BCE, when the Unetice culture took its place. Here, as in the north, Beaker ways blended into local Late Neolithic tradition, which challenges older ideas of a purely elite phenomenon. In northern Jutland the typical Beaker features lasted 200 to 300 years at most; Denmark's ties with the Beaker East Group of Unetice then intensified, bringing social change and new metalworking that opened the Northern Bronze Age.""",
            date=when(-2300), camera={"center": [13.0, 50.0], "zoom": 4.9},
            entities=[ent(*UN, role="successor", show=True), ent(*POLY, role="fading here", show=True)])
    st.state("central", state="recovered")
    st.state("unetice-area", active=True, state="new", area=hull(BOHEMIA, MORAVIA, (13.0, 51.5), (16.0, 51.0), km=40))

    st.step("jutland", "Flint daggers in Jutland", "About 2300 to 2000 BCE", """Beaker reached Denmark by way of the lower Rhine. Western Jutland linked the Veluwe group with northern Jutland, where Beaker people made lanceolate flint daggers from the area's high quality flint, a new form modelled on daggers circulating across Beaker Europe. Early copper and gold work in Denmark, flat axes and gold sheet ornaments, shows western Beaker influence. These Danish Beakers are contemporary with the earliest Early Bronze Age of the eastern group.""",
            date=when(-2300, end=(-2000,)), camera={"center": [9.0, 55.5], "zoom": 5.4},
            entities=[ent(*POLY, role="the phenomenon", show=True)])
    st.state("route-north", active=True, line=chain(NORTH))
    st.state("njut", active=True, state="new", area=hull(WJUT, NJUT, (10.3, 56.3), km=40))
    st.put("n", start=list(VELUWE), at=list(NJUT), move="spread", via=NORTH[1:-1])
    conj(st)
    st.hide("e")

    st.step("tin", "Tin and bronze", "2200 to 2100 BCE", """Britain's one distinctive export of the time was probably tin, taken from streams in Cornwall and Devon as raw cassiterite pebbles. Tin turned copper into bronze from about 2200 BCE, and Britain was the first region of Europe to move all its metalwork to full tin-bronze, between 2200 and 2100 BCE. The metal travelled across Britain, into Ireland and over to the continent. Scandinavia and Central Europe adopted full tin-bronze by about 1800 BCE.""",
            date=when(-2200, end=(-2100,)), camera={"center": [-2.5, 51.0], "zoom": 5.4},
            entities=[ent(*POLY, role="the phenomenon", show=True)])
    st.state("route-cornwall", active=True, line=chain(WCORN))
    st.state("cornwall", active=True)
    st.put("b", start=list(ROSS), at=list(CORNWALL), move="trade", via=[NEWGRANGE, STONEHENGE])
    conj(st)

    st.step("sardinia", "Islands and the late phase", "2100 to 1800 BCE", """In Sardinia Beaker influence was stronger and longer-lasting than on the Italian mainland, and fed into the Bonnanaro culture. The island's Beaker phase is dated 2100 to 1800 BCE, with typical banded pots, V-pierced buttons and brassards, and gold items for the first time, such as the torc of Bingia 'e Monti. On Mallorca pottery spans about 2475 to 1300 BCE. Near Tiel in the Netherlands a large ring enclosure of about 2000 BCE shows the tradition still at work.""",
            date=when(-2100, end=(-1800,)), camera={"center": [6.0, 43.0], "zoom": 4.4},
            entities=[ent(*POLY, role="the phenomenon", show=True)])
    st.state("route-isles", active=True, line=chain(ISLES))
    st.state("sardinia", active=True)
    st.state("mallorca", active=True)
    st.state("tiel", active=True)
    st.put("s", at=list(SARD), move="sail", via=[(5.5, 41.0)])
    conj(st)

    st.step("end", "The end of the Beaker world", "To 1800 BCE", """The Beaker phenomenon faded unevenly. It disappeared as early as 2300 BCE in some areas and lasted to about 1650 in others. In Britain it declined about 2200 to 2100 as food vessels and cinerary urns replaced beakers, and it was out of use by about 1700 BCE. Ireland shows a similar end about 1700. Where the Beaker packages disappeared, the Unetice culture and, in the north, the Northern Bronze Age followed.""",
            date=when(-1800), camera={"center": [3.0, 50.0], "zoom": 3.8},
            entities=[ent(*POLY, role="ended", show=True)])
    st.hide("w"); st.hide("n"); st.hide("s"); st.hide("b")
    st.state("britain", state="recovered")
    st.state("rhine", state="recovered")
    st.state("origin", state="recovered")

    features = [
        city("tagus", TAGUS, "Tagus estuary", name="Tagus estuary", kind="port"),
        site("vnsp", VNSP, "Vila Nova de Sao Pedro", "Castro de Vila Nova de São Pedro", "Q1792866"),
        city("millares", MILLARES, "Los Millares", name="Los Millares", qid="Q1579766", kind="town"),
        city("brittany", BREST, "Brittany", name="Brittany", qid="Q327", kind="site"),
        city("veluwe", VELUWE, "Lower Rhine (Veluwe)", name="Veluwe", kind="site"),
        city("garda", GARDA, "Lake Garda", name="Lake Garda", kind="site"),
        city("csepel", CSEPEL, "Csepel Island", name="Csepel Island", kind="site"),
        site("stonehenge", STONEHENGE, "Stonehenge", "Stonehenge", "Q39671"),
        site("newgrange", NEWGRANGE, "Newgrange", "Newgrange", "Q339503"),
        city("ross", ROSS, "Ross Island", name="Ross Island", qid="Q379254", kind="site"),
        city("pommelte", POMMELTE, "Pommelte enclosure", name="Pommelte", kind="site"),
        city("sardinia", SARD, "Sardinia", name="Sardinia", kind="site"),
        city("mallorca", MALLORCA, "Mallorca", name="Mallorca", kind="site"),
        city("tiel", TIEL, "Tiel enclosure", name="Tiel", kind="site"),
        city("cornwall", CORNWALL, "Cornwall tin", name="Cornwall", kind="site"),
        city("vistula-pt", VISTULA, "Vistula", name="Vistula", kind="site"),
        march("route-ib", "Into Andalusia", chain(IB1), route_kind="migration"),
        march("route-atl", "Atlantic sea leg", chain(ATL), route_kind="voyage"),
        march("route-loire", "Loire, Seine and Rhine", chain(LOIRE), route_kind="migration"),
        march("route-med", "Mediterranean to the Po", chain(MED), route_kind="migration"),
        march("route-east", "Rhine to the Danube", chain(EAST), route_kind="migration"),
        march("route-chan", "Rhine to Wessex", chain(CHAN), route_kind="migration"),
        march("route-irl", "Britain to Ireland", chain(IRL), route_kind="migration"),
        march("route-vis", "To the Vistula", chain(VIS), route_kind="migration"),
        march("route-cork", "To Ross Island", chain(CORK), route_kind="migration"),
        march("route-north", "To Jutland", chain(NORTH), route_kind="migration"),
        march("route-cornwall", "Tin to Wessex", chain(WCORN), route_kind="trade"),
        march("route-isles", "To Sardinia", chain(ISLES), route_kind="voyage"),
        region("origin", "spread", "Early Iberian zone", hull(TAGUS, VNSP, km=30), side="b"),
        region("po", "spread", "Po Valley Beaker zone", hull(GARDA, (8.5, 45.2), km=30), side="b"),
        region("rhine", "spread", "Lower Rhine contact zone", hull(VELUWE, (5.0, 50.5), km=30), side="b"),
        region("central", "spread", "Central European Beaker zone", hull(BAVARIA, CSEPEL, km=30), side="b"),
        region("britain", "spread", "Britain", hull(STONEHENGE, (-2.0, 52.0), km=30), side="b"),
        region("vistula", "spread", "Eastern edge, Vistula", hull(MORAVIA, VISTULA, km=30), side="b"),
        region("unetice-area", "spread", "Unetice area", hull(BOHEMIA, MORAVIA, km=30), side="c"),
        region("njut", "spread", "Jutland Beaker zone", hull(WJUT, NJUT, km=30), side="b"),
    ]
    return st.doc(
        schema=3, slug="bell-beaker-culture", kind="diffusion",
        entity={"name": "Bell Beaker culture", "wikidata": "Q470867"},
        title="The Bell Beaker network, 2800-1800 BCE", date_label="2800-1800 BCE", year=-2800,
        period={"start": {"year": -2800}, "end": {"year": -1800}},
        camera={"center": [3.0, 47.0], "zoom": 3.6},
        intro="The Bell Beaker phenomenon takes its name from an inverted-bell drinking vessel and appears in Europe from about 2800 BCE. Its pots are found not in one connected territory but in clusters scattered from Iberia to Britain, Ireland, Central Europe and the islands of the western Mediterranean. Some of the earliest dated examples come from the Tagus estuary in Portugal. From there, and along the Rhine, the network carried a package of pots, daggers, bows, buttons and early copper working. Archaeologists have argued for generations whether it was an idea, a trading elite or a migration, and genetic work now suggests that migration played a limited part in the early spread but a strong one later, above all in Britain, where most of the population was replaced.",
        outcome="By about 1800 BCE the typical Beaker features had faded in most regions, lasting to about 1650 BCE in a few, and local Bronze Age cultures such as Unetice and the Northern Bronze Age had taken their place.",
        uncertainty="Every route and area is reconstructed from the distribution of pottery and burials, not recorded. The Atlantic sea leg, the Loire to Rhine corridor, the Channel and Irish Sea crossings, the Danube and Vistula lines, the Jutland leg and the tin route are conjectural. Whether the spread was migration, trade or imitation is debated, with the genetic evidence differing by region. Dates are rounded and vary by region; many rest on radiocarbon dating. The Veluwe, Lake Garda and Csepel are centres of wider regional Beaker groups.",
        legend=[{"swatch": "#b45309", "label": "Beaker spread (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Beaker zone", "style": "fill"}],
        sources=[{"title": "Bell Beaker culture: Wikipedia", "url": "https://en.wikipedia.org/wiki/Bell_Beaker_culture", "kind": "web"}],
        sides=[{"id": "b", "name": "Bell Beaker network", "color": "#b45309", "polity": {"name": POLY[0], "wikidata": POLY[1]}},
               {"id": "c", "name": "Unetice", "color": "#2563eb", "polity": {"name": UN[0], "wikidata": UN[1]}}],
        units=[{"id": "w", "side": "b", "kind": "group", "label": "Iberian Beaker users"},
               {"id": "n", "side": "b", "kind": "group", "label": "Atlantic and Rhine network"},
               {"id": "s", "side": "b", "kind": "group", "label": "Mediterranean network"},
               {"id": "e", "side": "b", "kind": "group", "label": "Central European network"},
               {"id": "b", "side": "b", "kind": "group", "label": "Britain and Ireland"}],
        features=features,
    )
