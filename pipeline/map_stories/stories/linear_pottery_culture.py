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
L_VIS = [BYLANY, (16.5, 50.1), (18.0, 49.8), (19.94, 50.06), (21.75, 50.68), (21.97, 51.42),
         (21.01, 52.23), (19.70, 52.55), TORUN]   # over the Moravian Gate, then down the Vistula (Krakow-Warsaw-Plock)

CUL = ("Linear Pottery culture", "Q806348")
STARC = ("Starčevo–Kőrös–Criş culture", "Q7602903")

def build() -> dict:
    st = Story()
    def cult(show=False):
        return [ent(*CUL, role="the farming culture", show=show)]

    st.step("roots", "Farmers on the middle Danube", "about 5600-5500 BC", """The Linear Pottery culture begins in the regions of densest occupation on the middle Danube, in Hungary, Moravia and Bohemia. The earliest view derives it from the Starčevo-Kőrös farmers to the south: a local group on the upper Tisza, perhaps formed by contact with local foragers, began incising its pots instead of painting them. A second view makes it a home-grown development out of the local Mesolithic, and a third looks to influence from the south-eastern European steppe. At Brunn am Gebirge, just south of Vienna, the lower layers hold plain Starčevo-type pottery; over time LBK pottery and animal husbandry increase while the use of stone tools declines.""",
        date=when(-5600, end=(-5500,)), camera={"center": [17.0, 47.8], "zoom": 5.2},
        entities=cult() + [ent(*STARC, role="southern farming neighbour")])
    st.state("core", active=True, area=hull(ORIGIN, BRUNN, NITRA, km=70))
    st.state("brunn", active=True); st.state("nitra", active=True)
    st.put("farmersw", start=list(ORIGIN), at=list(ORIGIN), move="migrate")

    st.step("moravia", "Across Moravia, Slovakia and Bohemia", "about 5500 BC", """The early, Western phase begins conventionally at 5500 BC, possibly as early as 5700 BC, on the middle Danube including western Hungary; in Hungarian it is called Transdanubian Linear Pottery. Houses are long timber buildings, one at Bylany 45 metres long, and the settlers choose river terraces in regions of fertile loess. Vráble and Nitra in Slovakia and Bylany in Bohemia are among the important sites. The culture spread about 1,500 kilometres along the rivers in some 360 years, about four kilometres a year; Dolukhanov and colleagues, assuming a spread from Transdanubia to the Paris Basin, find it four to six times faster than the European Neolithic in general.""",
        date=when(-5500, end=(-5400,)), entities=cult(),
        camera={"center": [16.5, 48.8], "zoom": 5.4})
    st.state("core", area=hull(ORIGIN, BRUNN, NITRA, VRABLE, BYLANY, km=80))
    st.state("route", active=True, line=chain(L1, [BRUNN, (15.8, 49.3), BYLANY]))
    st.state("vrable", active=True); st.state("bylany", active=True)
    st.put("farmersw", at=list(BYLANY), move="migrate", via=[BRUNN, (15.8, 49.3)])
    conj(st)

    st.step("alfold", "A parallel eastern branch", "about 5330-4940 BC", """East of the Danube, the Eastern Linear Pottery culture takes shape in eastern Hungary and Transylvania, roughly at the same time as the Transdanubian or perhaps a few hundred years later. Around 5330 BC the classical Alföld group appears on the Hungarian plain north of the Körös farmers, whose territory ended at the edge of the upper Tisza, and flourishes until about 4940. It keeps cattle and pigs rather than the sheep of the Balkans, and paints white bands with incised edges on its pots. In one view it came directly out of the Körös, but no major population movement crossed that border, and the Körös went on in its own area.""",
        date=when(-5330, end=(-4940,)), entities=cult() + [ent("Bükk culture", "Q855546", role="mountain group of the eastern complex")],
        camera={"center": [19.5, 47.6], "zoom": 5.4})
    st.state("east", active=True, area=hull(ALFOLD, (21.5, 48.2), (19.8, 48.2), (21.0, 46.6), km=60))
    st.put("farmerse", start=list(ALFOLD), at=list(ALFOLD), move="migrate")
    conj(st)

    st.step("elbe", "Down the Elbe", "before 5200 BC", """Settlers follow the Elbe and its tributaries north-west from Bohemia. Zwenkau (Eythra) in Germany is one of the important sites, and Rössen and Sonderhausen lie on the middle Elbe; Rössen later gives its name to a successor culture. LBK groups keep somewhat inland and are not found on the northern coastal strips, where Mesolithic peoples exploiting the rich Atlantic salmon runs hold on. The farmers and the Mesolithic peoples evidently did not exclude each other.""",
        date=when(-5330, end=(-5200,)), entities=cult(), camera={"center": [13.5, 50.5], "zoom": 5.3})
    st.state("route", line=chain(L1, [BRUNN, (15.8, 49.3), BYLANY], L_ELBE))
    st.state("core", area=hull(ORIGIN, BRUNN, NITRA, BYLANY, ZWENKAU, (14.5, 48.7), km=80))
    st.state("zwenkau", active=True)
    st.put("farmersw", at=list(ZWENKAU), move="migrate", via=L_ELBE[1:-1]); conj(st)

    st.hide("farmerse")
    st.step("danube", "To the upper Danube and the Rhine", "before 5200 BC", """A second thread runs west along the upper Danube, where Lautereck and Hienheim are known sites, to the Rhine basin, where Flomborn is one of the important sites. Herxheim, near Landau in Rhineland-Palatinate, was a ritual centre and mass grave used between 5300 and 4950 BC; human remains went into its ditches only in the last 50 years of occupation. They came from people of different, sometimes faraway regions: at least 500 by minimum count, and more than 1,000 by the excavators' estimate, since barely half the enclosure has been dug. Whether they were captives or sacrificial victims is unclear; the excavators conclude they were butchered, roasted and eaten, while other archaeologists have argued for reburial after defleshing. Talheim in southern Germany holds 34 bodies in a pit from around 5000 BC and is read as one of the first signs of organised violence in Early Neolithic Europe.""",
        date=when(-5300, end=(-5200,)), entities=cult(), camera={"center": [10.5, 49.5], "zoom": 5.5})
    st.state("route2", active=True, line=chain(L_RHINE))
    st.state("west", active=True, area=hull(FLOMBORN, HERXHEIM, TALHEIM, (11.5, 48.8), (10.0, 48.5), km=60))
    st.state("flomborn", active=True); st.state("herxheim", active=True)
    st.put("farmersr", start=list(BRUNN), at=list(FLOMBORN), move="migrate", via=L_RHINE[:-1]); conj(st)

    st.step("netherlands", "Into the Netherlands", "about 5200 BC", """The early phase reaches the Netherlands and the lower Rhine by about 5200 BC. Elsloo, Aldenhoven and Langweiler are among the important sites of the region, though LBK concentrations in the Netherlands are lighter, as at Elsloo, with further sites at Darion, Remicourt, Fexhe and Waremme-Longchamps. The population there was already food-producing to some extent.""",
        date=when(-5200, end=(-5150,)), entities=cult(), camera={"center": [7.5, 50.4], "zoom": 5.8})
    st.state("route2", line=chain(L_RHINE, L_NL))
    st.state("west", area=hull(FLOMBORN, HERXHEIM, TALHEIM, LANGWEILER, ELSLOO, (10.0, 48.5), km=60))
    st.state("elsloo", active=True); st.state("langweiler", active=True)
    st.put("farmersr", at=list(ELSLOO), move="migrate", via=L_NL[1:-1]); conj(st)

    st.hide("farmersr")
    st.step("notes", "Music Note pottery turns east", "about 5200 BC", """As the western edge reaches the Dutch lowlands, a new fashion appears in Austria: Music Note pottery, whose incised lines are broken or ended by punctures that look like musical notes. This Middle phase moves eastward into Romania and Ukraine. A variant on the Dniester and Southern Bug, the late Bug-Dniester culture, shows how far the style travels east of the Carpathians. The Linear Pottery culture reaches its greatest extent in this phase.""",
        date=when(-5200, end=(-5000,)), entities=cult(), camera={"center": [22.0, 48.4], "zoom": 5.0})
    st.state("route3", active=True, line=chain(L_EAST))
    st.state("eastfar", active=True, area=hull(DNIESTER, MOLDOVA, (24.5, 48.6), (26.0, 46.3), km=70))
    st.put("farmersn", start=list(BRUNN), at=list(MOLDOVA), move="migrate", via=L_EAST[1:-1]); conj(st)

    st.hide("farmersn")
    st.step("paris", "The Paris Basin edge", "by about 5000 BC", """Farmers press on to the line of the Seine and Oise, the western limit of the culture in the Paris Basin. At its maximum extent the culture reaches from that line east to the Dnieper and south to the upper Danube. Behind the frontier, settlement fills up: in an 18-square-kilometre area of the Wetterau in Hesse, Ebersbach and Schade trace a start of 14 settlements and 318 people and a late maximum of 47 settlements and 732 people. They conclude that grazing land for cattle was the limiting factor, and when it was all in use people moved elsewhere in search of more.""",
        date=when(-5100, end=(-5000,)), entities=cult(), camera={"center": [4.5, 49.8], "zoom": 5.6})
    st.state("route2", line=chain(L_RHINE, L_NL, L_PARIS))
    st.state("west", area=hull(FLOMBORN, HERXHEIM, TALHEIM, LANGWEILER, ELSLOO, SEINE, (3.5, 50.0), km=60))
    st.put("farmersr", at=list(SEINE), move="migrate", via=L_PARIS[1:-1]); conj(st)

    st.step("vistula", "Along the Vistula and Oder", "about 5000 BC", """The early phase had already been carried down the Oder and the Vistula. The late phase, Stroke-ornamented ware, evolves in central Europe and goes eastward, down the Vistula and Elbe, in a spread that was basically the transmission of cultural objects. Its lines of punctures replace the incised lines of earlier pots. LBK concentrations at the mouths of the Oder and Vistula are lighter, and the culture is not found on the northern coastal strips of Germany and Poland. In 2019 two large rondel complexes were found east of the Vistula near Toruń in Poland.""",
        date=when(-5000, end=(-4900,)), entities=cult() + [ent("Stichbandkeramik", "Q1932196", role="late pottery phase")],
        camera={"center": [17.5, 51.5], "zoom": 5.2})
    st.state("route4", active=True, line=chain(L_VIS))
    st.state("north", active=True, area=hull(BYLANY, ODER, ELBE, TORUN, (17.0, 51.0), (19.94, 50.06), (21.01, 52.23), km=60))
    st.put("farmersv", start=list(BYLANY), at=list(TORUN), move="migrate", via=L_VIS[1:-1]); conj(st)

    st.hide("farmersv"); st.hide("farmersr"); st.hide("farmersw")
    st.step("break", "A crowded frontier", "about 5000-4900 BC", """By around 5000 BC organised violence is visible in the record: the Talheim Death Pit, with 34 bodies, is one of the earliest known sites to show it, against an earlier view of a peaceful, unfortified culture. Findings from Herxheim and Vráble show significant changes in ritual practice at the end of the LBK. According to Bocquet-Appel, population growth disappeared at the end of the LBK as mortality rose, a rise speculatively put down to new pathogens passed along by increased social contact. In the Wetterau study of Ebersbach and Schade, the population suddenly dropped back to its initial level even though much of the arable land was still available.""",
        date=when(-5000, end=(-4900,)), entities=cult(), camera={"center": [9.5, 49.3], "zoom": 6.0})
    st.state("talheim", active=True, state="destroyed")

    st.step("successors", "Successor cultures", "about 4900-4500 BC", """A number of cultures replace the Linear Pottery culture over its range, without a one-to-one match between its variants and the cultures that follow. Stroke-ornamented ware runs on to about 4500 BC, or 4400 BC in other datings. In the west the Hinkelstein and Großgartach groups come between the LBK and the Rössen culture of central Europe. The Lengyel, Cucuteni-Trypillia and Boian cultures are among the other successors, while in Belgium the LBK survives as late as 4100 BC.""",
        date=when(-4900, end=(-4500,)), entities=cult() + [ent("Rössen culture", "Q1886212", role="successor"), ent("Hinkelstein culture", "Q1619406", role="successor")],
        camera={"center": [13.0, 49.5], "zoom": 4.3})

    features = [
        city("brunn", BRUNN, "Brunn am Gebirge", name="Brunn am Gebirge", kind="site"),
        city("nitra", NITRA, "Nitra", name="Nitra", kind="site"),
        city("vrable", VRABLE, "Vráble", name="Vráble", kind="site"),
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
        outcome="The culture carried farming across central Europe, and by about 4500 BC regional successor cultures had replaced it over most of its range, though it survived in Belgium as late as 4100 BC.",
        uncertainty="All routes and areas are reconstructions drawn round named sites. No tracks or dates are recorded for the Elbe, upper Danube and Paris Basin advances, or for the early phase's spread down the Oder and Vistula, so those steps are only bracketed by the arrival in the Netherlands at about 5200 BC and the start of Stroke-ornamented ware. The culture began in the regions of densest occupation on the middle Danube (Bohemia, Moravia, Hungary); a spread out of Transdanubia, as Dolukhanov and colleagues assume, is a reconstruction. Three origins are proposed: the Starčevo-Kőrös culture, the local Mesolithic, or influence from the south-eastern European steppe. Stadler and Lennais set 68.2% confidence limits at about 5430-5040 BC and a 95.4% interval of 5600-4750 BC. Stroke-ornamented ware is dated 5000-4500 BC, about 4900-4400 BC, or 5000-4400 cal. BC in different accounts, with one study giving 4950-4400 cal. BC. Herxheim's dead are given as at least 450 individuals in some accounts; a minimum-number count gives at least 500, and the excavators estimate more than 1,000, since barely half the enclosure has been dug. Whether they were captives or sacrifices is unclear, and the excavators' reading of cannibalism is disputed by archaeologists who see reburial after defleshing. Herxheim is described both as showing systematic violence between groups and as a ritual centre whose changes in practice were not necessarily tied to violence.",
        legend=[{"swatch": "#b45309", "label": "Farming spread (reconstructed)", "style": "fill"},
                {"swatch": "#b45309", "label": "Spread route (reconstructed)", "style": "line"}],
        sources=[{"title": "Linear Pottery culture — Wikipedia", "url": "https://en.wikipedia.org/wiki/Linear_Pottery_culture", "kind": "web"},
                 {"title": "Herxheim — Wikipedia", "url": "https://en.wikipedia.org/wiki/Herxheim_(archaeological_site)", "kind": "web"},
                 {"title": "Talheim Death Pit — Wikipedia", "url": "https://en.wikipedia.org/wiki/Talheim_Death_Pit", "kind": "web"},
                 {"title": "Stroke-ornamented ware culture — Wikipedia", "url": "https://en.wikipedia.org/wiki/Stroke-ornamented_ware_culture", "kind": "web"},
                 {"title": "Bylany (archaeological site) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bylany_(archaeological_site)", "kind": "web"},
                 {"title": "Rössen culture — Wikipedia", "url": "https://en.wikipedia.org/wiki/Rössen_culture", "kind": "web"}],
        sides=[{"id": "lbk", "name": "Linear Pottery farmers", "color": "#b45309"}],
        units=[{"id": u, "side": "lbk", "kind": "group", "label": l} for u, l in
               [("farmersw", "Western Danube farmers"), ("farmerse", "Alföld farmers"), ("farmersr", "Rhine farmers"),
                ("farmersn", "Music Note groups"), ("farmersv", "Vistula farmers")]],
        features=features,
    )
