"""Linear Pottery culture (LBK) expansion, c. 5600-4500 BC — map story builder (schema 3, expansion).
Sources: Wikipedia articles Linear Pottery culture, Herxheim, Talheim Death Pit, read through brief and research.
Anchors: named sites from their P625 or the places tool (Elsloo, Flomborn, Brunn am Gebirge, Zwenkau, Aldenhoven, Herxheim, Talheim, Nitra, Vrable, Bylany).
Reconstructed: every route and spread area (hulls round named sites), Toruń/Vistula, Dniester and Seine-Oise positions; dates are the article's rounded ones."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

ORIGIN = (17.6, 47.0)        # Transdanubia / Lake Balaton area (conjectural centre)
BRUNN = (16.28, 48.10)       # Brunn am Gebirge, places
NITRA = (18.0875, 48.31472)  # P625
VRABLE = (18.31667, 48.25)   # P625
BYLANY = (15.24172, 49.93529)
ZWENKAU = (12.324, 51.218)
LANGWEILER = (6.25278, 50.88167)
ELSLOO = (5.771, 50.950)
FLOMBORN = (8.151, 49.692)
HERXHEIM = (8.19065, 49.14533)
TALHEIM = (9.18604, 49.0826)
ALFOLD = (20.2, 47.2)        # Alföld centre, conjectural
TORUN = (18.6, 53.0)         # Vistula, near the 2019 rondels
SEINE = (2.6, 49.1)          # Seine-Oise, Paris Basin edge
DNIESTER = (27.5, 48.5)      # middle Dniester, conjectural
MOLDOVA = (26.5, 47.0)       # east of Carpathians, conjectural
ELBE = (13.0, 51.8)
ODER = (15.5, 51.5)

L1 = [ORIGIN, BRUNN]
L_ELBE = [BYLANY, (13.6, 50.7), ZWENKAU]
L_RHINE = [(14.5, 48.7), (12.5, 48.9), (10.0, 49.0), FLOMBORN]
L_NL = [FLOMBORN, (7.2, 50.3), LANGWEILER, ELSLOO]
L_PARIS = [ELSLOO, (4.5, 50.0), (3.2, 49.4), SEINE]
L_EAST = [BRUNN, (19.5, 48.8), (22.5, 48.9), DNIESTER, MOLDOVA]
L_VIS = [BYLANY, (16.5, 51.0), (17.5, 52.0), TORUN]

CUL = ("Linear Pottery culture", "Q806348")
STARC = ("Starčevo–Kőrös–Criş culture", "Q7602903")

def build() -> dict:
    st = Story()
    def cult(show=False):
        return [ent(*CUL, role="the farming culture", show=show)]

    st.step("roots", "Farmers on the middle Danube", "about 5600-5500 BC", """The Linear Pottery culture begins in the densest early-farming zone of the middle Danube, in western Hungary and nearby Moravia and Austria. One long-standing view derives it from the Starčevo-Kőrös farmers to the south, whose contact with local foragers produced pottery decorated by incising instead of painting. A rival view makes it a home-grown development out of the local Mesolithic. At Brunn am Gebirge, south of Vienna, plain Starčevo-type pottery lies beneath the first incised wares, and the stone tools gradually change.""",
        date=when(-5600, end=(-5500,)), camera={"center": [17.0, 47.8], "zoom": 5.2},
        entities=cult() + [ent(*STARC, role="southern farming neighbour")])
    st.state("core", active=True, area=hull(ORIGIN, BRUNN, NITRA, km=70))
    st.state("brunn", active=True); st.state("nitra", active=True)
    st.put("farmersw", start=list(ORIGIN), at=list(ORIGIN), move="migrate")

    st.step("moravia", "Up into Moravia and Slovakia", "about 5500 BC", """By the conventional start date of 5500 BC the early, Western phase holds Transdanubia and spreads north along the river valleys into Slovakia, Moravia and Bohemia. Houses are long timber buildings, and the settlers prefer fertile loess valleys. Sites such as Nitra and Vráble in Slovakia and Bylany in Bohemia stand for this first wave. Nothing suggests a rush: the article estimates an average advance of only about four kilometres a year over 360 years.""",
        date=when(-5500, end=(-5400,)), entities=cult(),
        camera={"center": [16.5, 48.8], "zoom": 5.4})
    st.state("core", area=hull(ORIGIN, BRUNN, NITRA, VRABLE, BYLANY, km=80))
    st.state("route", active=True, line=chain(L1, [BRUNN, (15.8, 49.3), BYLANY]))
    st.state("vrable", active=True); st.state("bylany", active=True)
    st.put("farmersw", at=list(BYLANY), move="migrate", via=[BRUNN, (15.8, 49.3)])
    conj(st)

    st.step("alfold", "A parallel eastern branch", "about 5330-4940 BC", """East of the Danube, the Eastern Linear Pottery culture takes shape on the Hungarian Alföld and in Transylvania. Around 5330 BC the Alföld group appears north of the Körös farmers, whose territory ended near the upper Tisza, and lasts until about 4940. It keeps cattle and pigs, with fewer sheep than the Balkan tradition, and paints white bands with incised edges on its pots. Whether it grew out of the Körös is disputed; the article stresses that no major population movement crossed that border.""",
        date=when(-5330, end=(-4940,)), entities=cult() + [ent("Bükk culture", "Q855546", role="mountain group of the eastern complex")],
        camera={"center": [19.5, 47.6], "zoom": 5.4})
    st.state("east", active=True, area=hull(ALFOLD, (21.5, 48.2), (19.8, 48.2), (21.0, 46.6), km=60))
    st.put("farmerse", start=list(NITRA), at=list(ALFOLD), move="migrate", via=[(19.0, 48.0)])
    conj(st)

    st.step("elbe", "Down the Elbe", "before 5200 BC", """Settlers follow the Elbe and its tributaries north-west from Bohemia. Zwenkau on the middle Elbe is one of the sites named for this stretch, and the Rössen culture later holds the same area. LBK groups keep inland, on loess, and avoid the northern coastal strips, where Mesolithic fishers living on salmon runs hold on. The evidence points to neighbours who coexisted rather than excluded one another.""",
        date=when(-5330, end=(-5200,)), entities=cult(), camera={"center": [13.5, 50.5], "zoom": 5.3})
    st.state("route", line=chain(L1, [BRUNN, (15.8, 49.3), BYLANY], L_ELBE))
    st.state("core", area=hull(ORIGIN, BRUNN, NITRA, BYLANY, ZWENKAU, (14.5, 48.7), km=80))
    st.state("zwenkau", active=True)
    st.put("farmersw", at=list(ZWENKAU), move="migrate", via=L_ELBE[1:-1]); conj(st)

    st.hide("farmerse")
    st.step("danube", "To the upper Danube and the Rhine", "before 5200 BC", """A second thread runs west along the upper Danube to the Rhine basin. Flomborn on the Rhine gives its name to an early western pottery style, and Herxheim in the Palatinate is dated to 5300-4950 BC. The site held the scattered, processed remains of more than a thousand people from different regions. Whether they were captives or sacrificial victims is unclear, and the evidence suggests they were cut up, roasted and eaten. Talheim, near Heilbronn, holds 34 bodies in a pit from around 5000 BC and is read as organised violence.""",
        date=when(-5300, end=(-5200,)), entities=cult(), camera={"center": [10.5, 49.5], "zoom": 5.5})
    st.state("route2", active=True, line=chain(L_RHINE))
    st.state("west", active=True, area=hull(FLOMBORN, HERXHEIM, TALHEIM, (11.5, 48.8), (10.0, 48.5), km=60))
    st.state("flomborn", active=True); st.state("herxheim", active=True)
    st.put("farmersr", start=list(BRUNN), at=list(FLOMBORN), move="migrate", via=L_RHINE[:-1]); conj(st)

    st.step("netherlands", "The Lower Rhine and the Meuse", "about 5200 BC", """The early phase reaches the Netherlands and the lower Rhine by about 5200 BC. Elsloo, Langweiler and Aldenhoven are among the best-known settlement sites in the region, and the Belgian groups at Darion, Remicourt and Waremme belong to the same push. The population here was already food-producing to some extent, so incoming farmers met neighbours who partly shared their way of life. The Rhine and Meuse valleys now form the north-western edge of the culture.""",
        date=when(-5200, end=(-5150,)), entities=cult(), camera={"center": [7.5, 50.4], "zoom": 5.8})
    st.state("route2", line=chain(L_RHINE, L_NL))
    st.state("west", area=hull(FLOMBORN, HERXHEIM, TALHEIM, LANGWEILER, ELSLOO, (10.0, 48.5), km=60))
    st.state("elsloo", active=True); st.state("langweiler", active=True)
    st.put("farmersr", at=list(ELSLOO), move="migrate", via=L_NL[1:-1]); conj(st)

    st.hide("farmersr")
    st.step("notes", "Music Note pottery turns east", "about 5200 BC", """As the western edge reaches the Dutch lowlands, a new fashion appears in Austria: Music Note pottery, whose incised lines end in punctures that look like musical notes. This Middle phase moves eastward into Romania and Ukraine. A variant on the Dniester and Southern Bug, the later Bug-Dniester group, shows how far the style travels east of the Carpathians. The Linear Pottery culture reaches its greatest extent in this phase.""",
        date=when(-5200, end=(-5000,)), entities=cult(), camera={"center": [22.0, 48.4], "zoom": 5.0})
    st.state("route3", active=True, line=chain(L_EAST))
    st.state("eastfar", active=True, area=hull(DNIESTER, MOLDOVA, (24.5, 48.6), (26.0, 46.3), km=70))
    st.put("farmersn", start=list(BRUNN), at=list(MOLDOVA), move="migrate", via=L_EAST[1:-1]); conj(st)

    st.hide("farmersn")
    st.step("paris", "The Paris Basin edge", "by about 5000 BC", """Farmers press on to the line of the Seine and Oise, the south-western limit of the culture in the Paris Basin. The article places the maximum extent here, from that line east to the Dnieper and south to the upper Danube. Behind the frontier, settlement fills up: a detailed study of the Wetterau in Hesse finds an early 14 settlements and 318 people growing to 47 settlements and 732 people. Cattle grazing appears to have been the limiting factor, which drove people to look for new land.""",
        date=when(-5100, end=(-5000,)), entities=cult(), camera={"center": [4.5, 49.8], "zoom": 5.6})
    st.state("route2", line=chain(L_RHINE, L_NL, L_PARIS))
    st.state("west", area=hull(FLOMBORN, HERXHEIM, TALHEIM, LANGWEILER, ELSLOO, SEINE, (3.5, 50.0), km=60))
    st.put("farmersr", at=list(SEINE), move="migrate", via=L_PARIS[1:-1]); conj(st)

    st.step("vistula", "Along the Vistula and Oder", "about 5000 BC", """The late phase, Stroke-ornamented ware, evolves in central Europe and goes eastward, down the Vistula and Elbe. Its lines of punctures replace the incised lines of earlier pots. LBK settlement is also thicker at the mouths of the Oder and Vistula, though the coasts remain thinly occupied. In 2019 two large rondel complexes were found east of the Vistula near Toruń in Poland, a reminder that new finds keep reshaping the northern picture.""",
        date=when(-5000, end=(-4900,)), entities=cult() + [ent("Stichbandkeramik", "Q1932196", role="late pottery phase")],
        camera={"center": [16.0, 51.8], "zoom": 5.2})
    st.state("route4", active=True, line=chain(L_VIS))
    st.state("north", active=True, area=hull(BYLANY, ODER, ELBE, TORUN, (17.0, 51.0), km=60))
    st.put("farmersv", start=list(BYLANY), at=list(TORUN), move="migrate", via=L_VIS[1:-1]); conj(st)

    st.hide("farmersv"); st.hide("farmersr"); st.hide("farmersw")
    st.step("break", "A crowded frontier", "about 5000-4900 BC", """By around 5000 BC violence is visible in the record. Talheim's pit of 34 bodies and the mass deposit at Herxheim, which dates between 5300 and 4950 BC, mark an end to the apparent calm. A demographic reading suggests the population rise was reversed at the end of the culture: higher mortality, perhaps from new infections spread by closer contact, cut growth. In the Wetterau study the population dropped back to its starting level even though arable land remained.""",
        date=when(-5000, end=(-4900,)), entities=cult(), camera={"center": [9.5, 49.3], "zoom": 6.0})
    st.state("talheim", active=True, state="destroyed")
    st.state("herxheim", state="destroyed")

    st.step("successors", "Successor cultures", "about 4900-4500 BC", """The Linear Pottery culture does not so much end as turn into regional successors, without a one-to-one match between its variants and the cultures that follow. Stroke-ornamented ware runs until about 4500 BC, and the Hinkelstein, Großgartach and Rössen groups appear in the west and centre. In the east the Lengyel, Tisza and Boian cultures follow, while in Belgium a late survival reaches as late as 4100 BC.""",
        date=when(-4900, end=(-4500,)), entities=cult() + [ent("Rössen culture", "Q1886212", role="successor"), ent("Hinkelstein culture", "Q1619406", role="successor")],
        camera={"center": [13.0, 49.5], "zoom": 4.3})
    st.state("zwenkau", state="founded")

    features = [
        city("brunn", BRUNN, "Brunn am Gebirge", name="Brunn am Gebirge", kind="site"),
        city("nitra", NITRA, "Nitra", name="Nitra", qid="Q26397", kind="site"),
        city("vrable", VRABLE, "Vráble", name="Vráble", qid="Q264708", kind="site"),
        city("bylany", BYLANY, "Bylany", name="Bylany", qid="Q28152342", kind="site"),
        city("zwenkau", ZWENKAU, "Zwenkau", name="Zwenkau", kind="site"),
        city("flomborn", FLOMBORN, "Flomborn", name="Flomborn", kind="site"),
        city("herxheim", HERXHEIM, "Herxheim", name="Herxheim", qid="Q5745145", kind="site"),
        site("talheim", TALHEIM, "Talheim Death Pit", "Talheim Death Pit", "Q1907404"),
        city("elsloo", ELSLOO, "Elsloo", name="Elsloo", kind="site"),
        city("langweiler", LANGWEILER, "Langweiler", name="Langweiler", qid="Q316372", kind="site"),
        march("route", "Western spread, Danube to Bohemia and Elbe", chain(L1, [BRUNN, (15.8, 49.3), BYLANY], L_ELBE), route_kind="migration"),
        march("route2", "Rhine, Meuse and Seine", chain(L_RHINE, L_NL, L_PARIS), route_kind="migration"),
        march("route3", "Music Note spread to the Dniester", chain(L_EAST), route_kind="migration"),
        march("route4", "Bohemia to the Vistula", chain(L_VIS), route_kind="migration"),
        region("core", "spread", "Middle Danube core", hull(ORIGIN, BRUNN, NITRA, km=70), side="lbk"),
        region("east", "spread", "Alföld branch", hull(ALFOLD, (21.5, 48.2), km=60), side="lbk"),
        region("west", "spread", "Rhine and Neckar groups", hull(FLOMBORN, HERXHEIM, km=60), side="lbk"),
        region("eastfar", "spread", "Dniester and Moldavian groups", hull(DNIESTER, MOLDOVA, km=70), side="lbk"),
        region("north", "spread", "Oder, Elbe and Vistula groups", hull(ODER, TORUN, km=60), side="lbk"),
    ]
    return st.doc(
        schema=3, slug="linear-pottery-culture", kind="expansion",
        entity={"name": "Linear Pottery culture", "wikidata": "Q806348"},
        title="The Linear Pottery farmers, from the Danube to the Rhine and Paris Basin",
        date_label="c. 5600-4500 BC", year=-5600,
        period={"start": {"year": -5600}, "end": {"year": -4500}},
        camera={"center": [14.0, 49.5], "zoom": 4.4},
        intro="""Around 5500 BC farming families on the middle Danube began a spread that carried cereals, cattle and long timber houses across central Europe. The Linear Pottery culture, in German Linearbandkeramik, took its name from the incised line decoration of its pots. In about 360 years it covered roughly 1,500 kilometres along river valleys, from Hungary and Moravia to the Rhine and the edge of the Paris Basin, and eastwards towards the Dniester. This replay follows the western, eastern and northern branches in turn, with the pottery phases and a few named sites, and ends with the successor cultures. Dates come from radiocarbon models whose confidence limits are wide, so every route and boundary shown is a reconstruction.""",
        outcome="Farming became the norm across central Europe, and the culture broke into regional successors by about 4500 BC.",
        uncertainty="All routes and areas are conjectural hulls drawn round named sites; the sources give no tracks or dates for the Elbe, upper Danube and Paris Basin advances, so those steps only bracket them by the Dutch arrival at 5200 BC and the SBK start at 5000 BC. Origin is disputed between a Starčevo-Kőrös source and a local Mesolithic one. The 95.4% interval for the LBK is 5600-4750 BC; Belgian survival to 4100 BC; the Herxheim victims' fate (captives or sacrifice) is unclear.",
        legend=[{"swatch": "#b45309", "label": "Farming spread (reconstructed)", "style": "fill"},
                {"swatch": "#b45309", "label": "Spread route (reconstructed)", "style": "line"}],
        sources=[{"title": "Linear Pottery culture — Wikipedia", "url": "https://en.wikipedia.org/wiki/Linear_Pottery_culture", "kind": "web"},
                 {"title": "Herxheim — Wikipedia", "url": "https://en.wikipedia.org/wiki/Herxheim_(archaeological_site)", "kind": "web"},
                 {"title": "Talheim Death Pit — Wikipedia", "url": "https://en.wikipedia.org/wiki/Talheim_Death_Pit", "kind": "web"}],
        sides=[{"id": "lbk", "name": "Linear Pottery farmers", "color": "#b45309"}],
        units=[{"id": u, "side": "lbk", "kind": "group", "label": l} for u, l in
               [("farmersw", "Western Danube farmers"), ("farmerse", "Alföld farmers"), ("farmersr", "Rhine farmers"),
                ("farmersn", "Music Note groups"), ("farmersv", "Vistula farmers")]],
        features=features,
    )
