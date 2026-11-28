"""Last Glacial Maximum in Europe, about 25,500-11,000 BCE — map story builder (schema 3, event).
Sources: Wikipedia articles Last Glacial Maximum, Solutrean, Magdalenian, Epigravettian, Younger Dryas, Doggerland
(read through `brief` and `research`).
Anchors: Solutre, Altamira and Creswell Crags from their P625; Szeged, Les Eyzies and the other towns are approximate
modern points. Reconstructed: every ice margin, permafrost belt, culture range and migration route (conjectural).
The peak ice follows the LGM article's line: all of Ireland and the northern half of Britain, south Wales to north-east
England, across Doggerland to Denmark, through Germany and Poland, out to Svalbard, Franz Josef Land and Taymyr.
Years are 1950 minus years before present, rounded to 500; all ranges are estimates and scholars disagree on them."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

SOLUTRE = (4.7198, 46.2978)       # Parc archeologique de Solutre P625 (brief)
ALTAMIRA = (-4.11975, 43.37694)   # Cave of Altamira P625
CRESWELL = (-1.19793, 53.2612)    # Creswell Crags P625
SZEGED = (20.15, 46.25)           # modern town, approximate
LES_EYZIES = (1.01, 44.94)        # Dordogne, approximate
FIMON = (11.55, 45.47)            # Lake Fimon, Veneto, approximate
KYIV = (30.52, 50.45)
DNIEPR = (33.0, 48.5)
VORONEZH = (39.2, 51.7)
VOLGA = (46.0, 51.5)              # the Volga near Saratov
ATHENS = (23.73, 37.98)
SAR = (21.0, 42.0)                # Sar Mountains, approximate
LISBON = (-9.14, 38.72)
ROME = (12.5, 41.9)
SVALBARD = (15.0, 78.0)
NOVAYA = (55.0, 74.0)
FRANZ_JOSEF = (55.0, 81.0)
TAYMYR = (95.0, 76.0)             # Taymyr Peninsula, west coast, approximate
S_WALES = (-3.4, 51.7)            # the ice edge "from the south of Wales ..."
NE_ENGLAND = (-1.3, 54.6)         # "... to the north east of England"
DENMARK = (9.0, 56.3)             # central Jutland, approximate
SHETLAND = (-1.0, 60.6)
VILLABRUNA = (11.98, 46.08)       # Ripari Villabruna, Belluno, approximate

# the Magdalenian recolonisation, reconstructed
MAG_NORTH = [LES_EYZIES, (2.3, 48.8), (3.5, 50.8), (1.5, 52.0), CRESWELL]
MAG_EAST = [LES_EYZIES, (6.0, 47.5), (9.0, 49.5), (14.0, 51.0), (19.5, 51.2)]
# the Western Hunter-Gatherer expansion "northwards across the Alps" into western Europe, reconstructed
EPI_SPREAD = [VILLABRUNA, (11.5, 47.0), (10.5, 48.3), (7.5, 48.6), (4.0, 48.2), (1.5, 47.0)]
# the Magdalenian homeland, south-western France and northern Spain (Dordogne, Charente, Cantabria), reconstructed
MAG_CORE = hull(LES_EYZIES, (0.3, 45.7), (1.5, 43.6), (-1.5, 43.4), (-5.5, 43.3), (-4.0, 42.8), km=60)

SIDES = [
    {"id": "ice", "name": "Ice and cold", "color": "#60a5fa"},
    {"id": "sol", "name": "Solutrean peoples", "color": "#b45309",
     "polity": {"name": "Solutrean", "wikidata": "Q1121344"}},
    {"id": "epi", "name": "Epigravettian peoples", "color": "#15803d",
     "polity": {"name": "Epigravettian", "wikidata": "Q3589150"}},
    {"id": "mag", "name": "Magdalenian peoples", "color": "#7c3aed",
     "polity": {"name": "Magdalenian", "wikidata": "Q693549"}},
]

LGM = ("Last Glacial Maximum", "Q1979625")
SOL = ("Solutrean", "Q1121344")
EPI = ("Epigravettian", "Q3589150")
MAG = ("Magdalenian", "Q693549")
DOG = ("Doggerland", "Q1138308")


def ice(km=30):
    """The ice at its peak, as the LGM article traces it (conjectural): small hulls merged so the edge can bend."""
    return merge_rings(
        hull((-10.4, 51.5), (-10.6, 54.3), (-7.6, 58.5), SHETLAND, NE_ENGLAND, S_WALES, km=km),        # Ireland, northern Britain
        hull(NE_ENGLAND, SHETLAND, (5.0, 62.0), DENMARK, km=km),                                          # North Sea to Denmark
        hull((5.0, 62.0), DENMARK, (10.5, 54.0), (13.5, 52.6), (20.0, 52.3), (24.0, 54.0), (31.0, 57.5),
             (38.0, 64.0), (30.0, 70.5), (15.0, 69.5), km=km),                                           # Fennoscandia
        hull((15.0, 69.5), SVALBARD, FRANZ_JOSEF, NOVAYA, (60.0, 70.8), TAYMYR, (30.0, 70.5), km=km),   # Barents and Kara seas
        hull((-22.5, 64.0), (-24.0, 65.5), (-16.5, 66.5), (-13.5, 65.0), (-18.5, 63.4), km=km),         # Iceland
    )


def build() -> dict:
    st = Story()

    st.step("cold", "The cold closes in", "about 27,500 years ago", """The Last Glacial Maximum was the most recent time in the
        Last Glacial Period when the ice sheets stood at their greatest extent. There are no agreed dates for it: researchers choose them by
        their own criteria and data. Jennifer French, an archaeologist of the European Palaeolithic, dates its onset to about 27,500 years
        ago, around 25,500 BCE, with the ice at its maximum by about 26,000 years ago. In Britain the phase is called the Dimlington
        Stadial, dated to between 31,000 and 16,000 years ago. Here the story follows Europe, where people lived on the edge of the ice.""",
            date=when(-25500, end=(-24500,)), camera={"center": [15.0, 55.0], "zoom": 3.3},
            entities=[ent(*LGM, role="the glacial climax")])
    st.state("ice", active=True, area=hull((8.0, 62.0), (18.0, 68.0), (28.0, 64.0), (18.0, 57.0), (8.0, 58.5), km=60))

    st.step("peak", "The ice at its greatest", "about 24,000 BCE", """Between about 26,000 and 20,000 years ago the ice stood at its
        greatest extent. In Europe it covered all of Ireland and roughly the northern half of Britain, its edge running from south Wales to
        north-east England, across the now drowned land of Doggerland to Denmark and on through Germany and Poland. It covered Iceland,
        Svalbard and Franz Josef Land and filled the Barents and Kara seas, ending at the Taymyr Peninsula. Around 21,000 years ago the
        world was on average about 6 degrees colder than today, and the US Geological Survey puts sea level some 125 metres lower.""",
            date=when(-24000, end=(-18000,)), camera={"center": [15.0, 60.0], "zoom": 3.3}, entities=[ent(*LGM, role="peak of the ice"), ent(*DOG, role="dry land, its northern part under the ice")])
    st.state("ice", area=ice())
    st.state("doggerland", active=True)

    st.step("steppe", "Permafrost south of the ice", "about 22,000 BCE", """South of the ice sheet, permafrost covered Europe as far
        south as present-day Szeged in southern Hungary. Rodent remains suggest that winters cooled far more than summers: one
        reconstruction puts the coldest month almost 7 degrees below today and the warmest only 3.4 below. Megafaunal abundance in Europe
        peaked around 27,000 and 21,000 years ago, a plenty attributed to the cold climate. People fared worse: estimates suggest that
        Europe's human population fell by up to 60 percent. The extent of the permafrost band here is a schematic reconstruction.""",
            date=when(-22000), camera={"center": [18.0, 50.0], "zoom": 3.5}, entities=[ent(*LGM, role="permafrost and cold")])
    st.state("permafrost", active=True, area=hull((-2.0, 51.0), (8.0, 49.0), SZEGED, (35.0, 49.5), (38.0, 55.0), (15.0, 53.0), km=70))
    st.state("szeged", active=True)

    st.step("iberia", "The Solutrean refuge", "about 20,000 BCE", """In France, Spain and Portugal the Solutrean flint industry
        flourished from around 22,000 to 17,000 years ago, named after its type site at Solutre in east-central France. Its makers produced
        finely worked bifacial points by percussion and pressure flaking, and left beads, bone pins and mineral pigments. The industry first
        appeared in what is now Spain; Proto-Solutrean finds come even from Creswell Crags in England. In the Cantabrian Mountains of
        north-western Iberia the maximum brought a local retreat of the glaciers, as the growing ice sheets further north and east cut the
        snowfall there. The cave of Altamira, famed for its paintings, lies in Cantabria.""",
            date=when(-20000, end=(-15000,)), camera={"center": [0.0, 44.5], "zoom": 4.6},
            entities=[ent(*SOL, role="culture of France, Spain and Portugal"), ent("Cave of Altamira", "Q133575", role="painted cave in Cantabria"),
                      ent("Creswell Crags", "Q2580424", role="Proto-Solutrean finds in England")])
    st.state("refugewest", active=True, area=hull(LISBON, ALTAMIRA, LES_EYZIES, SOLUTRE, (2.5, 42.5), (-2.0, 37.5), km=60))
    st.state("solutre", active=True)
    st.state("altamira", active=True)
    st.state("creswell", active=True)
    st.put("sol", start=list(LES_EYZIES), at=list(LES_EYZIES))

    st.step("italy", "Italy and the Balkans", "about 19,000 BCE", """The Epigravettian, in effect the Gravettian tradition after about
        21,000 years ago, emerged around then and succeeded the Gravettian in Italy, where its lithic complex was first documented at
        numerous sites. Those sites are dominated by microliths such as backed blades, backed points and bladelets. Around Lake Fimon in
        north-eastern Italy, semi-desert, steppe and meadow-steppe replaced open boreal forest at the start of the maximum, and in Greece
        steppe vegetation predominated. In the Sar Mountains the glaciers' equilibrium line, roughly the snowline, lay about 450 metres
        lower than in the Holocene.""",
            date=when(-19000), camera={"center": [16.5, 42.5], "zoom": 4.4},
            entities=[ent(*EPI, role="culture of Italy and south-eastern Europe"), ent(*LGM, role="steppe and snowline")])
    st.state("refugesouth", active=True, area=hull(FIMON, ROME, (16.0, 38.5), ATHENS, SAR, (18.0, 44.0), km=60))
    st.state("fimon", active=True)
    st.put("epis", start=[12.5, 43.0], at=[12.5, 43.0])

    st.step("east", "The Epigravettian east", "about 18,000 BCE", """Further east, Epigravettian centres developed after about 22,000
        years ago across Ukraine and western Russia to the banks of the Volga, and in the Caucasus, where an Epigravettian man from
        Satsurblia Cave in Georgia has been studied genetically. Warming began in the high north around 20,000 years ago but stayed
        limited, and by Jennifer French's dating the ice began to retreat between 20,000 and 19,000 years ago. The outline here is
        schematic; the sources describe the culture's spread, not a mapped boundary.""",
            date=when(-18000), camera={"center": [32.0, 49.0], "zoom": 4.0},
            entities=[ent(*EPI, role="culture of Ukraine and western Russia")])
    st.state("ice", area=ice(km=15))
    st.state("refugeeast", active=True, area=hull(KYIV, DNIEPR, VORONEZH, VOLGA, (36.0, 47.0), km=80))
    st.hide("sol")
    st.put("epie", start=[36.0, 49.5], at=[36.0, 49.5])

    st.step("fade", "Solutrean gives way", "about 15,000 BCE", """By about 17,000 years ago the Solutrean had disappeared from the
        archaeological record. The Magdalenian is widely thought to have originated in south-western France and northern Spain, emerging
        from the preceding Solutrean and set apart from it by a greater use of bone points. Its earliest forms are known as the Archaic
        Magdalenian or the Badegoulian, and the Magdalenian as a whole is dated from about 21,000 to 13,000 years ago. Its people descended
        mainly from earlier western European groups who had retreated to south-western Europe during the maximum.""",
            date=when(-15000), camera={"center": [0.0, 45.0], "zoom": 4.6},
            entities=[ent(*SOL, role="gives way here"), ent(*MAG, role="successor culture")])
    st.state("refugewest", state="held")
    st.state("magdaleniancore", active=True, area=MAG_CORE)
    st.hide("epie")
    st.hide("epis")
    st.put("magn", start=list(LES_EYZIES), at=list(LES_EYZIES))
    st.put("mage", start=list(LES_EYZIES), at=list(LES_EYZIES))

    st.step("north", "Back to the north", "about 13,000 BCE", """As the harshest cold of the Oldest Dryas ended, Magdalenian groups spread north
        from their homeland in south-western France and northern Spain about 15,000 years ago, reaching Britain in one direction and Poland in the other. Their
        sites yield exotic sea shells and fossils from known sources, which suggests seasonal ranges and exchange networks that may have
        reached the British Isles. The routes drawn are a schematic reading of site distribution, not a documented track.""",
            date=when(-13000, end=(-12500,)), camera={"center": [8.0, 49.5], "zoom": 4.2},
            entities=[ent(*MAG, role="recolonisers of northern Europe"), ent("Creswell Crags", "Q2580424", role="Ice Age caves in England, end of the drawn route")])
    st.state("magrouten", active=True, line=chain(MAG_NORTH))
    st.state("magroutee", active=True, line=chain(MAG_EAST))
    st.state("ice", area=hull((8.0, 62.0), (18.0, 68.0), (28.0, 64.0), (18.0, 57.0), (8.0, 58.5), SVALBARD, km=60))
    st.put("magn", at=list(CRESWELL), move="migrate", via=MAG_NORTH[1:-1])
    st.put("mage", at=list(MAG_EAST[-1]), move="migrate", via=MAG_EAST[1:-1])
    conj(st)

    st.step("sea", "Warming and rising seas", "about 12,500 BCE", """Considerable warming did not reach the north until about 14,600
        years ago. Around 14,500 years ago sea level rose abruptly, in line with the decline of the West Antarctic ice sheet between 15,000
        and 14,000 years ago. Even so, around 12,000 BCE Britain and much of the North Sea and the English Channel were still an expanse of
        low-lying tundra. Doggerland, the land between Britain and the continent, was drowned only later, between 10,000 and 7,000 years
        ago, breaking first into low islands. The ice margin here is a schematic retreat inside Scandinavia.""",
            date=when(-12500), camera={"center": [10.0, 56.0], "zoom": 4.2},
            entities=[ent(*DOG, role="dry tundra, drowned only later"), ent(*LGM, role="deglaciation")])
    st.state("ice", area=hull((8.0, 62.0), (16.0, 67.0), (26.0, 65.0), (18.0, 60.0), (8.0, 60.0), km=50))
    st.state("permafrost", active=False)

    st.step("turnover", "A new population from the south", "about 11,500 BCE", """Genetic study of Epigravettian people in Italy, among
        them a man from Ripari Villabruna, places them in the Villabruna cluster: not closely related to the Gravettian people who had lived
        in the peninsula before them, and sharing affinities with West Asian peoples not found in earlier European hunter-gatherers. Around
        14,000 to 12,000 years ago the Western Hunter-Gatherer cluster, descended mainly from the Villabruna cluster, expanded northwards
        across the Alps and largely replaced the Magdalenian groups of western Europe. The arrow is a schematic reading of that result.""",
            date=when(-11500), camera={"center": [7.0, 46.5], "zoom": 4.6},
            entities=[ent(*EPI, role="source of the new ancestry"), ent(*MAG, role="largely replaced")])
    st.state("epiroute", active=True, line=chain(EPI_SPREAD))
    st.put("epis", start=list(VILLABRUNA), at=list(EPI_SPREAD[-1]), move="migrate", via=EPI_SPREAD[1:-1])
    st.hide("magn")
    st.hide("mage")
    conj(st)

    st.step("dryas", "The Younger Dryas", "about 11,000 BCE", """From about 12,900 to 11,700 years ago, roughly 10,900 to 9,700 BCE, the
        Younger Dryas, the final climatic phase of the Last Glacial Period, brought abrupt cold back to the north: temperatures fell by 2 to
        6 degrees in Europe and by up to 10 in Greenland within a few decades, and the phase ended as rapidly. Icefields and glaciers formed
        in the uplands of Great Britain, and glaciers held on in northern Scotland. The idea that Solutrean people crossed to the Americas
        remains controversial and lacks wide acceptance; the mainstream view brings the first settlers from Asia, over Beringia at least
        13,500 years ago, along the Pacific coast, or both.""",
            date=when(-11000), camera={"center": [10.0, 52.0], "zoom": 3.6},
            entities=[ent("Younger Dryas", "Q944279", role="last cold snap"), ent(*SOL, role="proposed, contested, American link")])
    st.state("ice", area=merge_rings(hull((8.0, 62.0), (14.0, 66.0), (24.0, 64.0), (18.0, 60.0), (8.0, 60.0), km=40),
                                     hull((-5.4, 56.5), (-4.8, 57.3), (-5.0, 58.2), (-6.0, 57.4), km=20)))

    features = [
        site("solutre", SOLUTRE, "Solutre", "Solutre", "Q5815109"),
        city("altamira", ALTAMIRA, "Altamira", name="Cave of Altamira", qid="Q133575", kind="site"),
        city("creswell", CRESWELL, "Creswell Crags", name="Creswell Crags", qid="Q2580424", kind="site"),
        city("szeged", SZEGED, "Szeged", name="Szeged", kind="town"),
        city("fimon", FIMON, "Lake Fimon", name="Lake Fimon", kind="site"),
        region("ice", "extent", "Ice sheet, conjectural", ice(), side="ice"),
        region("permafrost", "affected", "Permafrost belt", hull((-2.0, 51.0), (8.0, 49.0), SZEGED, (35.0, 49.5), (38.0, 55.0), (15.0, 53.0), km=70), side="ice"),
        region("doggerland", "extent", "Doggerland", hull((2.0, 52.0), (5.0, 54.5), (7.5, 55.5), (1.5, 55.0), km=40), side="ice"),
        region("refugewest", "extent", "Western refuge", hull(LISBON, ALTAMIRA, LES_EYZIES, SOLUTRE, (2.5, 42.5), (-2.0, 37.5), km=60), side="sol"),
        region("refugesouth", "extent", "Epigravettian south", hull(FIMON, ROME, (16.0, 38.5), ATHENS, SAR, (18.0, 44.0), km=60), side="epi"),
        region("refugeeast", "extent", "Epigravettian east", hull(KYIV, DNIEPR, VORONEZH, VOLGA, (36.0, 47.0), km=80), side="epi"),
        region("magdaleniancore", "extent", "Magdalenian heartland", MAG_CORE, side="mag"),
        march("magrouten", "Magdalenian route to Britain", chain(MAG_NORTH), route_kind="migration", side="mag"),
        march("magroutee", "Magdalenian route to Poland", chain(MAG_EAST), route_kind="migration", side="mag"),
        march("epiroute", "Western Hunter-Gatherer spread across the Alps", chain(EPI_SPREAD), route_kind="migration", side="epi"),
    ]
    return st.doc(
        schema=3, slug="last-glacial-maximum", kind="event",
        entity={"name": "Solutrean", "wikidata": "Q1121344"},
        title="Last Glacial Maximum in Europe, c. 25,500-11,000 BCE", date_label="c. 25,500-11,000 BCE", year=-25500,
        period={"start": {"year": -25500}, "end": {"year": -11000}},
        camera={"center": [15.0, 52.0], "zoom": 3.4},
        intro="""Between about 26,000 and 20,000 years ago, ice sheets stood at their greatest extent for the last time in the Last Glacial
            Period, covering much of northern North America, northern Europe and Asia; the US Geological Survey puts sea level then about 125
            metres lower than today. This story follows Europe, where the ice reached Germany and Poland and permafrost spread far south of it.
            Europe's human population fell, by some estimates by up to 60 percent. Western groups drew back into south-western Europe, where
            the Solutrean flourished, while Epigravettian centres grew up from Italy and south-eastern Europe to Ukraine and western Russia.
            As the ice retreated, Magdalenian groups spread back north. BCE dates are converted from years before 1950 and rounded.""",
        outcome="""By about 11,000 BCE the ice had shrunk far back, sea level had risen abruptly around 14,500 years ago, Magdalenians
            had recolonised the north and Epigravettian-associated Western Hunter-Gatherers were replacing them in the west; then the
            Younger Dryas brought back the cold.""",
        uncertainty="""Every ice margin, permafrost belt, culture range and migration route is a conjectural reconstruction drawn from named
            places, not a mapped boundary. There are no agreed dates for the maximum: the cited ranges run from 26,500 or 26,000 to 20,000
            years ago, Jennifer French puts its onset at 27,500 years ago and the start of deglaciation at 20,000 to 19,000, and Britain's
            Dimlington Stadial runs from 31,000 to 16,000 years ago. Sea level figures differ: 125 metres lower from the USGS, about 120 in
            the Doggerland article. BCE dates are rounded to 500 years. The 60 percent population drop is an upper estimate. The Magdalenian
            is thought, not known, to have grown out of the Solutrean, and the Solutrean link to the Americas is a minority hypothesis.
            Szeged, Les Eyzies, Lake Fimon, Ripari Villabruna and the other points are approximate.""",
        legend=[{"swatch": "#60a5fa", "label": "Ice, permafrost, Doggerland (conjectural)", "style": "fill"},
                {"swatch": "#b45309", "label": "Solutrean refuge", "style": "fill"},
                {"swatch": "#15803d", "label": "Epigravettian peoples", "style": "fill"},
                {"swatch": "#7c3aed", "label": "Magdalenian routes (conjectural)", "style": "line"}],
        sources=[{"title": "Last Glacial Maximum - Wikipedia", "url": "https://en.wikipedia.org/wiki/Last_Glacial_Maximum", "kind": "web"},
                 {"title": "Solutrean - Wikipedia", "url": "https://en.wikipedia.org/wiki/Solutrean", "kind": "web"},
                 {"title": "Magdalenian - Wikipedia", "url": "https://en.wikipedia.org/wiki/Magdalenian", "kind": "web"},
                 {"title": "Epigravettian - Wikipedia", "url": "https://en.wikipedia.org/wiki/Epigravettian", "kind": "web"},
                 {"title": "Younger Dryas - Wikipedia", "url": "https://en.wikipedia.org/wiki/Younger_Dryas", "kind": "web"},
                 {"title": "Doggerland - Wikipedia", "url": "https://en.wikipedia.org/wiki/Doggerland", "kind": "web"}],
        sides=SIDES,
        units=[{"id": "sol", "side": "sol", "kind": "group", "label": "Solutrean hunters"},
               {"id": "epis", "side": "epi", "kind": "group", "label": "Epigravettian hunters, Italy"},
               {"id": "epie", "side": "epi", "kind": "group", "label": "Epigravettian hunters, Ukraine"},
               {"id": "magn", "side": "mag", "kind": "group", "label": "Magdalenian group to Britain"},
               {"id": "mage", "side": "mag", "kind": "group", "label": "Magdalenian group to Poland"}],
        features=features,
    )
