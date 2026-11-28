"""The Aurignacian spread across Europe, c. 41,000-24,000 BCE — map story builder (schema 3, diffusion).
Sources: Wikipedia 'Aurignacian' (lead, Location, Genetics, Population, Association with modern humans), read through brief and research.
Anchors: sites from their Wikidata P625 (Ksar Akil, Levantine Aurignacian, Oase, Dolni Vestonice, Hohle Fels, Vogelherd, Potok, Aurignac, Vezere);
Bacho Kiro, Goyet, Chauvet, central Ukraine and the Iberian coast are approximate and marked as such.
Reconstructed: every route and spread area (conjectural). Dates: 'N years ago' converted as 1950 - N and rounded to 500."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

KSAR_AKIL = (35.6, 33.917)        # P625
LEV_AUR = (36.318, 33.097)        # P625 Levantine Aurignacian
BACHO = (25.43, 42.95)            # approximate, not from the brief
OASE = (21.833, 45.017)           # P625
DOLNI = (16.65, 48.883)           # P625
MLADEC = (17.0167, 49.7064)       # P625 Mladeč Caves (Q11087651)
HOHLE = (9.756, 48.379)           # P625
VOGEL = (10.194, 48.556)          # P625
POTOK = (14.669, 46.449)          # P625
AURIGNAC = (0.865, 43.2225)       # P625
VEZERE = (1.17, 45.058)           # P625
CHAUVET = (4.415, 44.39)          # approximate
GOYET = (5.0, 50.43)              # approximate
CANTABRIA = (-4.0, 43.3)          # approximate, Iberian north coast
UKRAINE = (31.0, 48.5)            # approximate, central Ukraine (Epi-Aurignacian)

# Overland: up the Levant inland of the coast, through the Cilician Gates and
# the Anatolian plateau, north of the Gulf of Izmit, over the Bosphorus and Thrace.
LEG1 = [KSAR_AKIL, (36.0, 34.5), (36.2, 35.3), (36.6, 36.4), (36.6, 37.1), (34.8, 37.3), (32.5, 38.5),
        (30.6, 40.5), (30.4, 40.85), (29.9, 40.95), (29.05, 41.05), (28.0, 41.3), (26.8, 42.2), BACHO]
LEG2 = [BACHO, (23.5, 44.2), OASE, (19.0, 47.0), (16.5, 48.2), DOLNI]
LEG3 = [DOLNI, (13.0, 48.0), HOHLE]
LEG4 = [HOHLE, (6.5, 48.0), (3.0, 46.5), VEZERE]
LEG5 = [VEZERE, AURIGNAC, (-1.5, 43.2), CANTABRIA]
LEG6 = [HOHLE, (8.5, 49.3), (8.3, 49.95), (7.9, 49.97), (7.6, 50.36), (7.1, 50.73), (6.0, 50.75), (5.6, 50.6), GOYET]  # down the Rhine to Bonn, west to the Meuse
MOUS = ("Mousterian", "Q259118")
CHAT = ("Châtelperronian", "Q1090851")
LEVA = ("Levantine Aurignacian", "Q4771138")
AHM = ("Ahmarian", "Q55649032")
LEV = ("Levant", "Q81483")


def build() -> dict:
    st = Story()
    st.step("levant", "Upper Palaeolithic in the Levant", "before 41,000 BCE",
        """Before any Aurignacian stood in Europe, the Upper Palaeolithic had taken shape in the Levant, where the Emiran and then the Ahmarian, the latter dated about 46,000 to 42,000 years ago, form its first periods and mark the first stages of modern humans spreading out of Africa. The deep stratified rock shelter of Ksar Akil in Lebanon holds Ahmarian finds; the Ahmarian was once called Ksar Akil Phase B. A Levantine Aurignacian with very similar blade technology followed them there. Whether it came before the European one or was an echo of it is unsettled, so the starting point on this map is a reading, not a proof.""",
        date=when(-41500, end=(-41000,)), camera={"center": [35.9, 33.5], "zoom": 5.6},
        entities=[ent(*LEV, role="homeland of the first Upper Palaeolithic"), ent(*AHM, role="early Upper Palaeolithic industry"), ent(*LEVA, role="related blade technology"), ent(*MOUS, role="Neanderthal industry that came before")])
    st.state("levcore", active=True, area=hull(KSAR_AKIL, LEV_AUR, (35.3, 31.7), km=70))
    st.state("ksar", active=True)
    st.state("levaur", active=True)
    st.put("glev", at=list(LEV_AUR), start=list(KSAR_AKIL))

    st.step("anatolia", "Towards the Bosphorus", "about 41,000 BCE",
        """The Proto-Aurignacian and Early Aurignacian stages together are dated to roughly 43,000 to 37,000 years ago, which is about 41,000 to 35,000 BCE. Their makers are thought to belong to a wave of modern humans spreading from Africa through West Asia into Europe. No excavated chain of sites links the Levant to the Balkans here, so the path through Anatolia and across the Bosphorus is a plausible line, not a trace. It ends at Bacho Kiro cave in Bulgaria, listed among Aurignacian sites, where an earlier human from before the Aurignacian is genetically closer to East Eurasian populations.""",
        date=when(-41000, end=(-40000,)), camera={"center": [30.0, 39.0], "zoom": 4.0},
        entities=[ent(*LEV, role="starting region")])
    st.state("route", active=True, line=chain(LEG1))
    st.put("glev", at=list(BACHO), move="migrate", via=LEG1[1:-1])
    conj(st)

    st.step("danube", "Up the Danube corridor", "about 40,000-38,000 BCE",
        """The story draws the next leg up the Danube valley from the Balkans into central Europe; the sources read here do not name this corridor. At Peștera cu Oase in Romania, at least three robust but typically modern individuals were dated directly to about 35,000 to 36,000 years ago, roughly 34,000 to 33,000 BCE, later than this step's span. They lack a direct tie to tools but lie within the range of the Early Aurignacian of south-eastern Europe. In Moravia the line meets Dolní Věstonice, a Gravettian site of about 26,000 years ago. No dated chain of sites marks this corridor in these sources, so the pace is a guess.""",
        date=when(-40000, end=(-38000,)), camera={"center": [20.0, 46.0], "zoom": 4.6},
        entities=[ent("Peștera cu Oase", "Q946978", role="human bones, about 35,000-36,000 years old"), ent("Dolní Věstonice", "Q2915044", role="later Gravettian site")])
    st.state("route", line=chain(LEG1, LEG2))
    st.state("oase", active=True)
    st.state("balkan", active=True, area=hull(BACHO, OASE, (19.0, 47.0), (16.5, 48.2), km=80))
    st.put("glev", at=list(DOLNI), move="migrate", via=LEG2[1:-1])
    conj(st)

    st.step("swabia", "The Swabian Jura", "about 38,000-33,000 BCE",
        """In the caves of the Swabian Jura in south-west Germany the Aurignacian left some of its most striking works. A female figurine from Hohle Fels, found in 2008, is dated to between 40,000 and 35,000 years ago, about 38,000 to 33,000 BCE, and the Lion-man from Hohlenstein-Stadel is given a similar range. At Vogelherd, in the eastern Swabian Jura, mammoth-ivory animal figurines found in 1931 are attributed to the Aurignacian. Ivory beads and pendants belong to the same culture. The Hohle Fels figurine itself is assigned either to the Aurignacian or to the Proto-Gravettian.""",
        date=when(-38000, end=(-33000,)), camera={"center": [11.0, 48.0], "zoom": 5.4},
        entities=[ent("Hohle Fels", "Q875927", role="figurine cave"), ent("Vogelherd cave", "Q2529989", role="carved animal figures"), ent("Hohlenstein-Stadel", "Q1498134", role="Lion-man find")])
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.state("hohle", active=True)
    st.state("vogel", active=True)
    st.state("danubezone", active=True, area=hull(OASE, DOLNI, HOHLE, VOGEL, (13.0, 48.0), km=90))
    st.put("glev", at=list(HOHLE), move="migrate", via=[(13.0, 48.0)])
    conj(st)

    st.step("chatel", "The Châtelperronian in the west", "about 37,000-34,000 BCE",
        """In central and south-western France and northern Spain the earliest Upper Palaeolithic industry is the Châtelperronian, dated from about 44,500 to 33,000 years ago, roughly 42,500 to 31,000 BCE. It followed the Mousterian and was followed by the Aurignacian, and on these dates the Châtelperronian and the Aurignacian overlap for a long time. It is attributed to Neanderthals, though the French palaeoanthropologist Ludovic Slimak argues it was made by Homo sapiens, and some scholars doubt it exists at all, reading it as a mix of Mousterian and Aurignacian layers. The western extent shown here is reconstructed and its leading edge could be millennia off.""",
        date=when(-37000, end=(-34000,)), camera={"center": [3.0, 45.5], "zoom": 5.0},
        entities=[ent(*CHAT, role="contemporary western industry"), ent(*MOUS, role="earlier industry")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4))
    st.state("vezere", active=True)
    st.state("chatelzone", active=True, area=hull((-1.5, 43.2), (2.5, 46.5), (-1.0, 46.5), km=60))
    st.put("glev", at=list(VEZERE), move="migrate", via=LEG4[1:-1])
    conj(st)

    st.step("aurignac", "The type site and the Vézère", "about 36,000-33,000 BCE",
        """The culture takes its name from its type site, the cave of Aurignac in Haute-Garonne in south-west France. About 200 km to the north, the Vézère valley in the Dordogne holds more than 150 prehistoric sites, including 25 decorated caves; its Cro-Magnon rock shelter, whose finds date to the Aurignacian, gave its name to Europe's early modern humans. The Aurignacians also made some of the earliest known cave art, such as the animal engravings at Trois Frères and the paintings at Chauvet Cave in southern France; the Chauvet paintings are dated to the Aurignacian. Chauvet is placed here by an approximate point.""",
        date=when(-36000, end=(-33000,)), camera={"center": [2.5, 44.5], "zoom": 5.8},
        entities=[ent("Cave of Aurignac", "Q3117113", role="type site"), ent("Vézère Valley decorated caves", "Q463159", role="decorated caves")])
    st.state("aurignac", active=True)
    st.state("chauvet", active=True)
    st.state("westzone", active=True, area=hull(VEZERE, AURIGNAC, CHAUVET, (-1.5, 43.2), km=70))
    st.put("glev", at=list(AURIGNAC), move="migrate", via=[(1.0, 44.2)])
    conj(st)

    st.step("iberia", "Iberia and the north coast", "about 35,000-33,000 BCE",
        """From the Pyrenees the culture is drawn along the north coast of Spain to the Cantabrian shore. The sources read here date no single Iberian site, so the arrival is placed within the Aurignacian proper, about 37,000 to 33,000 years ago (roughly 35,000 to 31,000 BCE), and kept conjectural. What the source does say of northern Spain is that its hunters took a wide range of game from many habitats, including red and roe deer, boar, horse, bovids, ibex and chamois. By this step the area drawn on the map runs from the Bay of Biscay to the Danube.""",
        date=when(-35000, end=(-33000,)), camera={"center": [-2.0, 43.5], "zoom": 5.2},
        entities=[ent("Cave of Aurignac", "Q3117113", role="type site")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5))
    st.state("iberiazone", active=True, area=hull(CANTABRIA, (-1.5, 43.2), (-6.5, 43.3), (-5.0, 42.8), km=50))
    st.put("glev", at=list(CANTABRIA), move="migrate", via=LEG5[2:-1])
    conj(st)

    st.step("goyet", "North-west Europe and Belgium", "about 35,000-33,000 BCE",
        """An early Aurignacian individual, Goyet Q116-1, comes from Belgium. Genetic work published in 2016 placed him in the paternal haplogroup C1a and the maternal haplogroup M. About 17 to 23 percent of his ancestry is Ancient East Eurasian, possibly represented by the earlier Bacho Kiro cave people. Aurignacian sites in the Rhineland hold small amounts of stone or fossils from sources 50 to over 200 km away. The branch here runs from the Swabian Jura down the Rhine and west to the Meuse; its date and course are inferred, not sourced.""",
        date=when(-35000, end=(-33000,)), camera={"center": [7.0, 49.0], "zoom": 5.4},
        entities=[ent("Hohle Fels", "Q875927", role="Swabian source area")])
    st.state("branch", active=True, line=chain(LEG6))
    st.state("goyet", active=True)
    st.state("nwzone", active=True, area=hull(GOYET, HOHLE, (8.3, 49.95), (7.1, 50.73), (6.0, 49.0), (3.0, 50.5), km=60))
    st.put("gnw", start=list(HOHLE), at=list(GOYET), move="migrate", via=LEG6[1:-1])
    st.hide("glev")
    conj(st)

    st.step("mladec", "Moravia, Slovenia and the east", "about 33,000-29,000 BCE",
        """The best dated link between Aurignacian industries and human bones comes from the Mladeč caves in the Czech Republic: at least five people, dated directly to at least 31,000 to 32,000 years ago, about 30,000 to 29,000 BCE or earlier. Potok Cave, a high-elevation site in northern Slovenia, was occupied by Aurignacian modern humans about 35,000 years ago, roughly 33,000 BCE. In eastern Europe the 38,000-year-old Kostenki-14 individual shows no sign of the older admixture seen in Goyet Q116-1. Aurignacian sites are also known in Siberia, around Lake Baikal, the Ob valley and Minusinsk, but the story does not trace them.""",
        date=when(-33000, end=(-29000,)), camera={"center": [15.5, 47.5], "zoom": 5.4},
        entities=[ent("Potok Cave", "Q4863757", role="Slovenian site"), ent("Dolní Věstonice", "Q2915044", role="later Gravettian site")])
    st.hide("gnw")
    st.state("mladec", active=True)
    st.state("potok", active=True)
    st.state("centralzone", active=True, area=hull(MLADEC, DOLNI, POTOK, (13.0, 48.0), km=60))

    st.step("population", "Small groups on a big continent", "about 31,000 BCE",
        """Numbers are very rough. A 2019 analysis gave a mean of 1,500 people (800 to 3,300) for western and central Europe over the Aurignacian years, about 42,000 to 33,000 years before the present. An earlier 2005 study put all of Upper Palaeolithic Europe, 40,000 to 30,000 years ago, at 1,738 to 28,359 people, with an average of 4,424. The two ranges differ in area and period. Either way the Aurignacian world was a thin network of bands linked by shared tools, ornaments and art.""",
        date=when(-31000, end=(-30000,)), camera={"center": [10.0, 47.0], "zoom": 3.8},
        entities=[ent("Cave of Aurignac", "Q3117113", role="type site")])
    st.state("wholezone", active=True, area=hull(CANTABRIA, GOYET, MLADEC, POTOK, VEZERE, km=70))

    st.step("late", "Late Aurignacian and the Gravettian", "about 31,000-24,000 BCE",
        """A Late Aurignacian phase from about 33,000 to 26,000 years ago (31,000 to 24,000 BCE) overlaps with the Gravettian and merges into it. Genetic work in 2023 found the Gravettian people in two clusters, Fournol in France and Spain and Věstonice in Czechia, Poland, Austria and Italy, both descended from earlier Aurignacian makers. The Aurignacian, Gravettian, Solutrean and later Magdalenian are then seen as a related line. In Ukraine an Epi-Aurignacian continued until about 17,000 years ago.""",
        date=when(-31000, end=(-24000,)), camera={"center": [12.0, 47.0], "zoom": 4.2},
        entities=[ent("Dolní Věstonice", "Q2915044", role="Gravettian site"), ent("Solutrean", "Q1121344", role="later industry")])
    st.state("latezone", active=True, area=hull(VEZERE, DOLNI, UKRAINE, POTOK, km=80))

    features = [
        city("ksar", KSAR_AKIL, "Ksar Akil", name="Ksar Akil", qid="Q3817236", kind="site"),
        city("levaur", LEV_AUR, "Levantine Aurignacian", name="Levantine Aurignacian", qid="Q4771138", kind="site"),
        city("oase", OASE, "Peștera cu Oase", name="Peștera cu Oase", qid="Q946978", kind="site"),
        city("hohle", HOHLE, "Hohle Fels", name="Hohle Fels", qid="Q875927", kind="site"),
        city("vogel", VOGEL, "Vogelherd", name="Vogelherd cave", qid="Q2529989", kind="site"),
        city("vezere", VEZERE, "Vézère valley", name="Vézère Valley", qid="Q463159", kind="site"),
        city("aurignac", AURIGNAC, "Aurignac", name="Cave of Aurignac", qid="Q3117113", kind="site"),
        city("potok", POTOK, "Potok Cave", name="Potok Cave", qid="Q4863757", kind="site"),
        site("chauvet", CHAUVET, "Chauvet Cave (approx.)", "Chauvet Cave (approx.)", None),
        site("mladec", MLADEC, "Mladeč Caves", "Mladeč Caves", "Q11087651"),
        site("goyet", GOYET, "Goyet (approx.)", "Goyet (approx.)", None),
        march("route", "Presumed path of the Aurignacian carriers", chain(LEG1, LEG2, LEG3, LEG4, LEG5), route_kind="migration"),
        march("branch", "Rhine branch (inferred)", chain(LEG6), route_kind="migration"),
    ]
    for fid, label in [("levcore", "Levantine core"), ("balkan", "Balkan and lower Danube"), ("danubezone", "Upper Danube"),
                       ("chatelzone", "Châtelperronian area"), ("westzone", "Aquitaine and Pyrenees"), ("iberiazone", "Cantabrian Iberia"),
                       ("nwzone", "North-west Europe"), ("centralzone", "Moravia and Alps"), ("wholezone", "Western and central Europe"),
                       ("latezone", "Late Aurignacian transition")]:
        kind = "influence" if "zone" in fid and fid.startswith(("chatel", "late")) else "spread"
        features.append(region(fid, kind, label, hull((0, 0), (1, 1), (1, 0), km=10), side="a"))

    return st.doc(
        schema=3, slug="aurignacian", kind="diffusion",
        entity={"name": "Aurignacian", "wikidata": "Q221901"},
        title="The Aurignacian spreads across Europe, about 41,000-24,000 BCE",
        date_label="c. 41,000-24,000 BCE", year=-41500,
        period={"start": {"year": -41500}, "end": {"year": -24000}},
        camera={"center": [15.0, 45.0], "zoom": 3.6},
        intro="""The Aurignacian is an Upper Palaeolithic stone, bone and art tradition, tied to the first modern humans in Europe. The sources read here date it to about 43,000 to 26,000 years ago, which is roughly 41,000 to 24,000 BCE after a conversion of 1950 minus the age and rounding to 500. Its roots lie in the first Upper Palaeolithic industries of the Levant, and the story follows a possible path through Anatolia, the Balkans and the Danube to the Swabian Jura, the French south-west and the Cantabrian coast, with a branch to Belgium. Every route and area here is reconstructed. It was the first European culture of modern humans, and a prelude to the Gravettian.""",
        outcome="In most areas the Aurignacian faded into the Gravettian about 26,000 years ago, though an Epi-Aurignacian lasted in Ukraine until about 17,000 years ago. Its people were ancestors of the later Gravettian groups and closely related to the Solutreans and Magdalenians.",
        uncertainty="""All routes and spread areas (Levant to the Balkans, the Danube corridor, the Rhine branch, the Pyrenees and Cantabria, and the eastern fringe) are reconstructed and conjectural, drawn between dated sites. No dated site in the sources fixes when the culture reached the Danube, Iberia or Belgium; those step dates are placed within the source's stage ranges. The conversion of ages to years is rounded. The order of Levantine and European Aurignacian is unsettled, and the maker, even the existence, of the Châtelperronian is debated. Approximate points: Bacho Kiro, Goyet, Chauvet, central Ukraine, and the Iberian coast. The Venus of Hohle Fels is assigned either to the Aurignacian or to the Proto-Gravettian. Population numbers are model estimates.""",
        legend=[{"swatch": "#b45309", "label": "Presumed route (reconstructed)", "style": "line"},
                {"swatch": "#d97706", "label": "Area reached (reconstructed)", "style": "fill"}],
        sources=[{"title": "Aurignacian — Wikipedia", "url": "https://en.wikipedia.org/wiki/Aurignacian", "kind": "web"},
                 {"title": "Ahmarian — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ahmarian", "kind": "web"},
                 {"title": "Ksar Akil — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ksar_Akil", "kind": "web"},
                 {"title": "Vogelherd Cave — Wikipedia", "url": "https://en.wikipedia.org/wiki/Vogelherd_Cave", "kind": "web"},
                 {"title": "Châtelperronian — Wikipedia", "url": "https://en.wikipedia.org/wiki/Châtelperronian", "kind": "web"},
                 {"title": "Prehistoric Sites and Decorated Caves of the Vézère Valley — Wikipedia", "url": "https://en.wikipedia.org/wiki/Prehistoric_Sites_and_Decorated_Caves_of_the_Vézère_Valley", "kind": "web"},
                 {"title": "Potok Cave — Wikipedia", "url": "https://en.wikipedia.org/wiki/Potok_Cave", "kind": "web"},
                 {"title": "Dolní Věstonice (archaeological site) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Dolní_Věstonice_(archaeological_site)", "kind": "web"}],
        sides=[{"id": "a", "name": "Aurignacian carriers", "color": "#b45309"}],
        units=[{"id": "glev", "side": "a", "kind": "group", "label": "Aurignacian bands"},
               {"id": "gnw", "side": "a", "kind": "group", "label": "Rhine branch"}],
        features=features,
    )
