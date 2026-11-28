"""Neanderthals, about 430,000 to 32,000 years ago — map story builder (schema 3, migration).
Sources: Wikipedia 'Neanderthal' (Evolution, Range, Population, Interbreeding, Extinction, Discovery), 'Mousterian',
'Châtelperronian', 'Aurignacian', 'Sima de los Huesos hominins', 'Nesher Ramla Homo', 'Gorham's Cave', via brief/research.
Anchors: cave and valley points from Wikidata/OSM (brief, places); Atapuerca, Teshik-Tash and Nesher Ramla (Ramla P625) are approximate.
Reconstructed: every route and every area (all conjectural); dates are 1950 minus the age, rounded."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

PECH = (1.2533, 44.8583)      # Pech de l'Aze P625
CHAP = (1.725, 44.987)        # La Chapelle-aux-Saints (places)
ATAP = (-3.507, 42.377)       # Atapuerca municipality centroid, approximate
ITALY = (12.5, 43.0)          # conjectural centre
NEAN = (6.9511, 51.2267)      # Neander valley P625
KRAP = (15.8632, 46.1654)     # Krapina P625
MEZ = (40.0, 44.1667)         # Mezmaiskaya (Wikidata)
SHAN = (44.2433, 36.8006)     # Shanidar P625
TESH = (67.2, 38.7)           # Teshik-Tash, approximate
DEN = (84.6762, 51.3974)      # Denisova Cave P625
TABUN = (34.9655, 32.6705)    # Tabun P625
GIB = (-5.34239, 36.12077)    # Gorham's Cave P625
NESHER = (34.8625, 31.9275)   # Nesher Ramla, "outskirts of Ramla": Ramla P625, approximate
S_SPAIN_W = (-6.0, 37.4)      # southern Spain, conjectural refuge edge
S_SPAIN_E = (-2.0, 37.3)      # southern Spain, conjectural refuge edge
EAST_CAMP = (8.5, 48.8)       # temporary eastward settlement, conjectural
LEVANT_N = (36.0, 34.5)
DANUBE = [(30.0, 36.0), (28.5, 41.0), (23.0, 44.0)]

E1 = [PECH, NEAN, KRAP]
E2 = [KRAP, (26.0, 45.5), MEZ]
E3 = [MEZ, (42.0, 40.5), SHAN]
E4 = [SHAN, (55.0, 38.0), TESH, (76.0, 45.0), DEN]
S1 = [TABUN, (36.5, 37.0), (30.0, 40.0), (23.0, 44.0)]
S2 = [(23.0, 44.0), (17.0, 47.0), KRAP, (9.0, 47.5), PECH]

def build() -> dict:
    st = Story()
    N = ent("Neanderthals", "Q40171", role="the people mapped", show=False)
    st.step("pre", "Pre-Neanderthals in the West", "about 430,000 years ago",
        """Before the Neanderthals there were their forerunners. Near the beginning of the Middle Pleistocene, Europe's fossils begin to show the skull traits later called Neanderthal, in specimens usually placed under Homo heidelbergensis. At Atapuerca in Spain the Sima de los Huesos hominins, a population about 430,000 years old, already fall within the Neanderthal clade. These pre-Neanderthals are found mainly in the west, with a continuous core in France, Spain and Italy. Adaptation to the cold, and glacial periods that forced populations into small refuges, are thought to have shaped the features.""",
        date=when(-428050), camera={"center": [3.0, 44.0], "zoom": 4.2},
        entities=[ent("Sima de los Huesos", "Q28952348", role="Atapuerca site of 430,000-year-old pre-Neanderthals")])
    st.state("core", active=True, area=hull(PECH, ATAP, ITALY, km=130))
    st.state("pech", active=True); st.state("atap", active=True)
    st.put("west", start=list(PECH), at=list(PECH))

    st.step("early", "The first recognisable Neanderthals", "after about 243,000 years ago",
        """Marine Isotope Stage 7 began roughly 243,000 years ago, and by its end the first recognisable early Neanderthals appear in the fossil record. Their home ground stays the western core of France, Spain and Italy, though some groups form temporary settlements further east, still inside Europe. Genetic work points to an older tangle: before they split, the ancestors of Neanderthals and Denisovans interbred with an unidentified "superarchaic" population already in Europe, and one episode of interbreeding with early modern humans is put at about 250,000 years ago. Early teeth from Payré in France may be older still, but their dating is uncertain.""",
        date=when(-241050), entities=[N])
    st.state("core", area=hull(PECH, ATAP, ITALY, km=140))
    st.put("west", at=list(EAST_CAMP), move="migrate", via=[(4.0, 48.0)]); conj(st)

    st.step("nesher", "A Levantine source population", "about 140,000 to 120,000 years ago",
        """Glacial periods may have forced populations into small refuges, cutting their genetic diversity. The Nesher Ramla remains, found on the outskirts of Ramla in Israel and 120,000 to 140,000 years old, may represent one such source population, which would recolonise Europe after the Penultimate Glacial Period. Israel Hershkovitz, who led the skull's analysis, has said the find challenges the view that Neanderthals originated in Europe rather than the Middle East. Tabun cave, one of the Mount Carmel human evolution sites, lies to the north. The sources used here give no route for that recolonisation, so none is drawn.""",
        date=when(-138050, end=(-118050,)), camera={"center": [22.0, 40.0], "zoom": 3.4},
        entities=[ent("Nesher Ramla Homo", "Q107340462", role="the Levantine population"),
                  ent("Levant", "Q81483", role="region of the refuge"), ent("Tabun cave", "Q2906739", role="Mount Carmel site")])
    st.state("levant", active=True, area=hull(TABUN, LEVANT_N, NESHER, km=70))
    st.state("tabun", active=True); st.state("nesherramla", active=True)
    st.put("west", at=list(PECH), start=list(EAST_CAMP), move="migrate", via=[(4.0, 48.0)]); conj(st)
    st.put("levant", start=list(NESHER), at=list(NESHER))

    st.step("east", "The classic range", "by about 50,000 years ago",
        """Classic Neanderthals are recorded across Europe and into south-west and central Asia, as far as the Altai Mountains of southern Siberia. Their easternmost presence is Denisova Cave, near 85 degrees east, where a 50,000-year-old toe bone yielded a high-quality Neanderthal genome. Their southernmost find is Shuqba Cave in Palestine; reports from Jebel Irhoud and Haua Fteah have been reidentified as Homo sapiens. The northern limit is generally put near 55 degrees north. In the Altai they interbred with the local Denisovans, and Shanidar Cave in the Zagros holds Neanderthal remains. South-western France has the densest cluster of sites. The sources used here do not date the eastward spread, and the route drawn is a reconstruction.""",
        date=when(-100000, end=(-50000,)), camera={"center": [45.0, 44.0], "zoom": 2.9},
        entities=[ent("Denisovan", "Q151055", role="neighbours in the Altai"), ent("Denisova Cave", "Q1029322", role="easternmost site"),
                  ent("Shanidar Cave", "Q909799", role="Zagros site")])
    st.state("core", area=hull(PECH, ATAP, ITALY, KRAP, NEAN, MEZ, km=130))
    st.state("eastrange", active=True, area=hull(MEZ, SHAN, TESH, DEN, (60.0, 46.0), km=120))
    st.state("routee", active=True, line=chain(E1, E2, E3, E4))
    for f in ("shanidar", "denisova", "krap", "neander"):
        st.state(f, active=True)
    st.put("east", start=list(KRAP), at=list(DEN), move="migrate", via=E2[1:] + E3[1:] + E4[1:-1]); conj(st)
    st.put("west", at=list(PECH))

    st.step("france", "Late Neanderthals from south-west France", "about 65,000 years ago",
        """Archaeogenetic evidence indicates that the late Neanderthals, the population that met modern humans in Europe, descended from a population originating in south-western France about 65,000 years ago, which then dispersed across Europe. Numbers stayed low: Neanderthals probably descended from a small population with an effective population, those able to bear or father children, of some 3,000 to 12,000, which weakened natural selection. In one sample of 206 Neanderthals, about 80 percent of those past twenty died before forty, probably because of a high-stress environment. Their tools are the Mousterian of this age.""",
        date=when(-63000), camera={"center": [10.0, 46.0], "zoom": 4.0},
        entities=[N, ent("Mousterian", "Q259118", role="stone-tool industry")])
    st.state("core", area=hull(PECH, ATAP, ITALY, KRAP, NEAN, km=150))
    st.state("francespread", active=True, area=hull(PECH, CHAP, NEAN, KRAP, km=110))
    st.hide("east"); st.hide("levant"); st.state("routee", active=False)
    st.put("west", at=list(KRAP), move="migrate", via=[NEAN]); conj(st)

    st.step("contact", "Modern humans in the Near East", "about 54,000 to 40,000 years ago",
        """Neanderthal-derived genes in living people descend from at least two interbreeding episodes outside Africa, the later one about 40,000 to 54,000 years ago. A person whose ancestry lies beyond sub-Saharan Africa may carry about two percent Neanderthal DNA. Genetic evidence, the absence of Neanderthal mitochondrial DNA and little Neanderthal admixture on the X chromosome, suggests that the interbreeding mainly took place between Neanderthal men and modern human women. The sources used here do not say where it happened; the map places the meeting in the Levant, where Mousterian sites in Israel hold remains of both peoples and where modern humans spreading out of Africa first developed the Upper Palaeolithic.""",
        date=when(-52050, end=(-38050,)), camera={"center": [34.0, 36.0], "zoom": 4.2},
        entities=[ent("Levant", "Q81483", role="where both left remains")])
    st.state("francespread", active=False)
    st.state("levant", area=hull(TABUN, LEVANT_N, NESHER, km=80))
    st.put("sapiens", start=[32.3, 30.4], at=list(TABUN), move="migrate", via=[(33.8, 31.0)]); conj(st)
    st.hide("west")

    st.step("aurignacian", "Modern humans enter Europe", "about 41,000 to 39,000 years ago",
        """Across Europe the Mousterian is almost wholly replaced by the Aurignacian of modern humans between about 41,000 and 39,000 years ago. Modern humans had first developed the Upper Palaeolithic in the Levant and then migrated into Europe; the route drawn across Anatolia and the Balkans is a reconstruction. Archaeological evidence suggests that the first Cro-Magnon population was about ten times larger than the Neanderthal one. Neanderthals may have lasted longer in Spain, though the dates of the latest Mousterian and earliest Aurignacian are poorly constrained.""",
        date=when(-39000, end=(-37000,)), camera={"center": [18.0, 45.0], "zoom": 4.0},
        entities=[ent("Aurignacian", "Q221901", role="the modern human industry")])
    st.state("routes", active=True, line=chain(S1))
    st.put("sapiens", at=[23.0, 44.0], move="migrate", via=S1[1:-1]); conj(st)
    st.state("core", area=hull(PECH, ATAP, ITALY, km=150))
    st.put("west", at=list(PECH), start=list(KRAP), move="migrate", via=[NEAN]); conj(st)
    st.state("levant", active=False)

    st.step("chatel", "Mixing, assimilation or acculturation", "about 40,000 to 35,000 years ago",
        """The Châtelperronian of central France and northern Spain, dated about 44,500 to 33,000 years ago, may show Neanderthals adopting modern human techniques, though its existence is debated and the French palaeoanthropologist Ludovic Slimak argues modern humans made it; the Uluzzian in Italy and the Szeletian in central Europe are other ambiguous transitional industries. Extinction is generally ascribed mainly to competition with modern humans and their higher birth rate and numbers. Some groups may instead have been assimilated; others stress a mutational meltdown from small numbers, or slow recolonising after Heinrich event 4 or the Campanian Ignimbrite eruption emptied areas.""",
        date=when(-38000, end=(-33000,)), camera={"center": [4.0, 45.0], "zoom": 4.4},
        entities=[ent("Châtelperronian", "Q1090851", role="possible Neanderthal industry")])
    st.state("routes", line=chain(S1, S2))
    st.put("sapiens", at=list(PECH), move="migrate", via=S2[1:-1]); conj(st)
    st.state("core", area=hull(PECH, ATAP, km=150)); st.state("eastrange", active=False)
    st.put("west", at=list(ATAP), start=list(PECH), move="retreat", via=[(-1.0, 43.5)]); conj(st)

    st.step("refuge", "The last refuges", "about 35,000 to 32,000 years ago",
        """The last Neanderthals may have held on longest in Spain. In Catalonia and Aragón the Mousterian may have survived to about 39,000 years ago, and in southern Spain and Gibraltar perhaps to 32,000 to 35,000 years ago, while others have presented evidence of Neanderthals in Gibraltar surviving even longer. Gorham's Cave there is considered one of their last known homes in Europe. Similar refuges have been proposed on other temperate peninsulas: Italy, the Balkans and Crimea. These end-dates are poorly constrained and contested.""",
        date=when(-33050, end=(-30050,)), camera={"center": [-4.0, 37.6], "zoom": 5.4},
        entities=[ent("Gibraltar", "Q1410", role="late refuge"), ent("Gorham's Cave", "Q1355749", role="late Neanderthal site"),
                  ent("Iberian Peninsula", "Q12837", role="refuge")])
    st.state("core", active=False)
    st.state("refuge", active=True, area=hull(GIB, S_SPAIN_W, S_SPAIN_E, km=12))
    st.state("gib", active=True, state="abandoned")
    st.put("west", at=list(GIB), move="retreat", via=[(-4.5, 40.0)]); conj(st)
    st.hide("sapiens")

    st.step("found", "A species rediscovered", "1856",
        """The species stayed unknown until 1856, when local schoolteacher Johann Carl Fuhlrott recognised bones from the Kleine Feldhofer Grotte in the Neander Valley in Germany, Neanderthal 1, as distinct from modern humans. Earlier finds had been misread: Engis 2, found in Belgium in 1829, was described as human but "poorly developed", and Gibraltar 1, presented in 1848, was classified as a modern human. In 2010 sequencing of the Neanderthal genome from ancient DNA validated that Neanderthals interbred with modern humans, a thread that ties these maps to people alive today.""",
        date=when(1856), camera={"center": [6.9, 51.2], "zoom": 6.0},
        entities=[N])
    st.state("refuge", active=False); st.state("neander", active=True)
    st.hide("west")

    features = [
        city("pech", PECH, "Pech de l'Aze", name="Pech de l'Aze", qid="Q2065991", kind="site"),
        city("atap", ATAP, "Atapuerca area", name="Atapuerca", kind="site"),
        city("neander", NEAN, "Neander Valley", name="Neander Valley", qid="Q170081", kind="site"),
        city("krap", KRAP, "Krapina", name="Krapina", qid="Q12632775", kind="site"),
        city("shanidar", SHAN, "Shanidar Cave", name="Shanidar Cave", qid="Q909799", kind="site"),
        city("denisova", DEN, "Denisova Cave", name="Denisova Cave", qid="Q1029322", kind="site"),
        city("tabun", TABUN, "Tabun cave", name="Tabun cave", qid="Q2906739", kind="site"),
        city("nesherramla", NESHER, "Nesher Ramla (approximate)", name="Nesher Ramla", kind="site"),
        city("gib", GIB, "Gorham's Cave, Gibraltar", name="Gorham's Cave", qid="Q1355749", kind="site"),
        region("core", "extent", "Western core of settlement", hull(PECH, ATAP, ITALY, km=130), conjectural=True),
        region("levant", "extent", "Levantine refuge", hull(TABUN, LEVANT_N, NESHER, km=70), conjectural=True),
        region("eastrange", "extent", "Eastern range, Caucasus to Altai", hull(MEZ, SHAN, km=100), conjectural=True),
        region("francespread", "spread", "Spread from south-west France", hull(PECH, CHAP, km=60), conjectural=True),
        region("refuge", "front", "Iberian refuge", hull(GIB, S_SPAIN_W, S_SPAIN_E, km=12), conjectural=True),
        march("routee", "Eastward range, reconstructed", chain(E1), route_kind="migration", conjectural=True),
        march("routes", "Modern human route, reconstructed", chain(S1), route_kind="migration", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="neanderthal", kind="migration",
        entity={"name": "Mousterian", "wikidata": "Q259118"},
        title="Neanderthals", date_label="about 430,000 to 32,000 years ago", year=-428050,
        period={"start": {"year": -428050}, "end": {"year": 1856}},
        camera={"center": [30.0, 45.0], "zoom": 2.6},
        intro="""Neanderthals were an archaic human species that lived across Europe and western and central Asia in the Middle and Late Pleistocene. Their features took shape gradually in Middle Pleistocene Europe, possibly as populations adapted to the cold and were forced into small refuges in glacial periods; 430,000-year-old fossils from Atapuerca in Spain already fall within the Neanderthal clade. They spread east as far as Siberia's Altai, shared ground and genes with Denisovans and modern humans, and disappeared from Asia and most of Europe by about 40,000 years ago, lingering perhaps longest in Iberia. The story follows the range as it grew, split and shrank. All dates are estimates, given as ranges and rounded; all routes and areas are reconstructions, not sightings.""",
        outcome="Neanderthals were gone from Asia and most of Europe by about 40,000 years ago, perhaps lasting in southern Spain and Gibraltar to 35,000 to 32,000 years ago or later; people with ancestry beyond sub-Saharan Africa may carry about two percent Neanderthal DNA.",
        uncertainty="Every route and area here is conjectural: the western core, the Levantine refuge, the eastern range and route, the south-west France spread, the modern human corridor and the Iberian refuge. The sources used here do not date the eastward spread or place the later interbreeding with modern humans. Dates are rounded estimates; the latest Mousterian and earliest Aurignacian dates are poorly constrained, and how long Neanderthals lasted in Gibraltar is contested. The Châtelperronian's existence, and who made it, is debated. Extinction is generally ascribed mainly to competition with modern humans; assimilation, small population, climate and an eruption are other proposals. The Nesher Ramla, Atapuerca and Teshik-Tash points are approximate.",
        legend=[{"swatch": "#b45309", "label": "Neanderthal range (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Modern human route (reconstructed)", "style": "line"}],
        sources=[{"title": "Neanderthal — Wikipedia", "url": "https://en.wikipedia.org/wiki/Neanderthal", "kind": "web"},
                 {"title": "Mousterian — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mousterian", "kind": "web"},
                 {"title": "Châtelperronian — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ch%C3%A2telperronian", "kind": "web"},
                 {"title": "Aurignacian — Wikipedia", "url": "https://en.wikipedia.org/wiki/Aurignacian", "kind": "web"},
                 {"title": "Sima de los Huesos hominins — Wikipedia", "url": "https://en.wikipedia.org/wiki/Sima_de_los_Huesos_hominins", "kind": "web"},
                 {"title": "Nesher Ramla Homo — Wikipedia", "url": "https://en.wikipedia.org/wiki/Nesher_Ramla_Homo", "kind": "web"},
                 {"title": "Gorham's Cave — Wikipedia", "url": "https://en.wikipedia.org/wiki/Gorham%27s_Cave", "kind": "web"}],
        sides=[{"id": "n", "name": "Neanderthals", "color": "#b45309"}, {"id": "s", "name": "Modern humans", "color": "#1d4ed8"}],
        units=[{"id": "west", "side": "n", "kind": "group", "label": "Western Neanderthals"},
               {"id": "levant", "side": "n", "kind": "group", "label": "Levantine group"},
               {"id": "east", "side": "n", "kind": "group", "label": "Eastern Neanderthals"},
               {"id": "sapiens", "side": "s", "kind": "group", "label": "Modern humans"}],
        features=features,
    )
