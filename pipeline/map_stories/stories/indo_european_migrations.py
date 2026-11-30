"""Indo-European migrations, c. 4000-1000 BCE — map story builder (schema 3, migration).

Sources: Wikipedia "Indo-European migrations" (Archaeology: migrations; Europe; Indo-Iranian
migrations; Alternative hypotheses), read through `brief` and `research`. Anchors: Khvalynsk,
Andronovo, Bactria-Margiana, Mitanni, Tarim Basin and the Pontic-Caspian steppe from Wikidata P625;
towns and rivers named as waypoints from general geography. Everything else is reconstructed: every
route and every region is a schematic, conjectural hull or line, not a mapped extent.
"""

from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, conj, hull, march, region, site

# ── places (lon, lat) ──
KHVALYNSK = (49.551, 52.741)       # P625
SREDNY = (34.8, 48.3)              # Dnieper steppe, conjectural centre
DON = (40.0, 49.0)
ANDRONOVO = (89.82, 55.32)         # Uzhursky District, Krasnoyarsk Krai (P625 of the district; the village itself is unplaced)
BMAC = (64.155, 37.301)            # P625
MITANNI = (39.892, 37.650)         # P625
TARIM = (76.05, 39.467)            # P625
PONTIC = (44.53, 48.357)           # P625
SINTASHTA = (60.3, 52.7)           # Southern Urals, conjectural centre

DANUBE_MOUTH = (29.0, 45.2)
BOSPORUS = (29.0, 41.1)
HATTUSA = (34.61, 40.02)
IRON_GATES = (22.5, 44.6)
BUDAPEST = (19.04, 47.5)
KRAKOW = (19.94, 50.06)
DRESDEN = (13.74, 51.05)
JUTLAND = (9.5, 56.2)              # central Jutland, inland
RIGA = (24.1, 56.95)
S_SWEDEN = (14.2, 57.4)            # southern Sweden (Denmark and southern Sweden, Mallory)
TAGUS = (-9.14, 38.72)
SEVILLE = (-5.99, 37.39)
MONTPELLIER = (3.88, 43.61)
MILAN = (9.19, 45.46)
BRITTANY = (-3.12, 47.48)
NANTES = (-1.55, 47.22)
PARIS = (2.35, 48.85)
NIJMEGEN = (5.85, 51.84)
SALONIKA = (22.94, 40.64)
ATHENS = (23.73, 37.98)

# routes, grown by joining segments
W1 = [(35.0, 47.5), (30.0, 46.8), DANUBE_MOUTH, (26.0, 44.0), IRON_GATES, BUDAPEST]            # Yamnaya up the Danube
W2 = [BUDAPEST, (21.0, 48.5), (20.0, 49.3), KRAKOW]                                            # over the Carpathians
W3 = [KRAKOW, DRESDEN, (10.5, 53.5), (9.2, 54.9), (9.2, 55.6), JUTLAND]                           # Corded Ware north-west, overland into Jutland
W4 = [KRAKOW, (21.0, 52.2), RIGA]                                                               # to the Baltic
LOWER_DANUBE = (27.4, 44.3)
A1 = [(37.0, 47.3), (33.5, 46.9), (30.3, 46.7), (28.8, 45.4), LOWER_DANUBE, (27.0, 43.3),
      (26.9, 42.3), (28.0, 41.3), BOSPORUS, (31.0, 40.7), HATTUSA]                              # Anatolian branch, round the western Black Sea by land
E1 = [DON, (47.0, 51.0), (55.0, 52.0), (63.0, 53.0), (69.4, 53.3)]                             # Afanasievo ancestors east
E2 = [(69.4, 53.3), (80.25, 50.4), (85.0, 50.2), (91.7, 53.7)]                                  # Irtysh to Altai and Minusinsk
E3 = [(85.0, 50.2), (85.5, 45.5), TARIM]                                                        # Dzungaria, Tarim (possible Tocharian)
G1 = [(26.0, 44.0), (24.0, 42.5), SALONIKA, (22.6, 40.6), (22.45, 40.25), (22.42, 39.64),
      (22.43, 38.9), (23.32, 38.32), ATHENS]                                                     # Proto-Greek to the Aegean, overland round the Thermaic Gulf
B2 = [TAGUS, (-9.6, 38.6), (-9.8, 39.5), (-9.6, 42.0), (-9.6, 43.3), BRITTANY, NANTES, PARIS, NIJMEGEN]  # by sea to Brittany, then Loire/Seine/Rhine
B3 = [TAGUS, (-9.6, 38.6), (-9.1, 36.95), (-8.0, 36.85), (-6.5, 36.65), (-6.3, 36.1), (-5.6, 35.95),
      (-2.0, 36.4), (0.0, 37.6), (0.8, 38.6), (1.5, 40.0), (3.6, 42.3), (3.75, 43.3), MONTPELLIER, MILAN]  # by sea past SW Spain to the Gulf of Lion, then the Po
S1 = [(52.0, 52.0), SINTASHTA, (65.0, 52.0)]
I1 = [SINTASHTA, (64.0, 46.0), (64.0, 41.0), BMAC, (66.9, 36.76)]                               # south via Kyzylkum to Bactria
I2 = [(66.9, 36.76), (70.0, 35.0), (72.4, 34.8), (74.35, 31.55)]                                 # Hindu Kush, Swat, Punjab
M1 = [BMAC, (59.6, 36.3), (53.0, 35.5), (48.5, 34.8), (44.0, 36.0), MITANNI]                     # Iranian plateau and west

SIDE = "ie"
LAST = ("last", None)


def build() -> dict:
    st = Story()

    st.step("steppe", "Homeland on the steppe", "c. 4000–3500 BCE",
            """On the Pontic-Caspian steppe, herders with cattle, wagons and horses formed the cultural root that the steppe hypothesis ties to early Proto-Indo-European. Khvalynsk on the middle Volga and Sredny Stog on the Dnieper are the cultures proposed as roots of the later Yamnaya, with the Don-based Repin culture between them. Anthony dates the roots of Early Proto-Indo-European, in the Khvalynsk culture, to about 4500 BCE, so the story opens on a society that already exists. A drying, cooling climate between 3500 and 3000 BCE favoured mobile herding with wagons and riding. The shaded area is a loose hull around these named regions, not a boundary.""",
            date=when(-4000, end=(-3500, 12)),
            camera={"center": [42.0, 49.5], "zoom": 4.4},
            entities=[ent("Proto-Indo-Europeans", "Q1145774", role="speakers of the reconstructed language"),
                      ent("Khvalynsk culture", "Q113965", role="Volga root"),
                      ent("Kurgan hypothesis", "Q221513", role="the model followed here")])
    st.state("homeland", active=True, area=hull(KHVALYNSK, DON, SREDNY, (45.0, 51.5), km=140))
    st.state("khvalynsk", active=True)
    st.put("steppe", start=list(KHVALYNSK), at=list(KHVALYNSK), move="migrate")
    st.note(offset_pt(KHVALYNSK, 1.5, 1.2), "Wagons and horses", "event")

    st.step("rivals", "Rival homelands", "c. 4000–1000 BCE overall",
            """The steppe model is the widely accepted one but not the only one proposed. Renfrew's Anatolian hypothesis has the languages spread peacefully from Asia Minor with farming from about 7000 BCE; it is now generally rejected because it does not fit the genetic data on the Yamnaya. The Armenian hypothesis of Gamkrelidze and Ivanov puts the homeland south of the Caucasus in the fifth and fourth millennia BCE and rests on a glottalic theory that never caught on. The two hulls, in Anatolia and south of the Caucasus, are alternatives drawn for comparison, not claims of this map; the steppe homeland stays faint at the top. The Armenian idea has had renewed attention in the 2010s and 2020s.""",
            date=when(-4000, end=(-1000, 12)),
            camera={"center": [42.0, 41.0], "zoom": 4.4},
            entities=[ent("Kurgan hypothesis", "Q221513", role="the steppe model")])
    st.hide("steppe")
    st.state("rival-a", active=True, area=hull((32.48, 37.87), (32.86, 39.93), (35.5, 38.7), (27.1, 38.4), HATTUSA, km=170))
    st.state("rival-b", active=True, area=hull((43.0, 38.6), (44.51, 40.18), (44.8, 41.7), (43.1, 36.34), km=130))

    st.step("anatolia", "Towards Anatolia and the Danube", "c. 4000–3500 BCE",
            """The earliest movement out is the least secure. Anthony places steppe herders in the lower Danube valley about 4200–4000 BCE, either causing or exploiting the collapse of the pre-Indo-European Neolithic and Copper Age culture of the lower Danube called Old Europe. On his view the Anatolian branch, the Hittites among them, reached Anatolia by way of the Danube valley, which is why the route here runs around the western Black Sea and across the Bosporus. He puts their move on into Anatolia at an unknown time, perhaps as early as 3000 BCE, and Mallory has the Anatolians arrive from the north, by the Balkans or the Caucasus, in the 3rd millennium BCE. Genetic studies of Bronze Age Anatolia (Damgaard 2018) found no large steppe ancestry there, and Lazaridis and Anthony (2025) instead bring the branch through the Caucasus, so this line is only one reading. The Hittites appear in writing only in the 2nd millennium BCE.""",
            date=when(-4000, end=(-3500, 12)),
            camera={"center": [33.0, 44.0], "zoom": 4.6},
            entities=[ent("Old Europe", "Q1241067", role="pre-Indo-European culture that collapsed"),
                      ent("Anatolian languages", "Q147085", role="the branch, attested later")])
    st.state("r-anat", active=True, line=chain(A1))
    st.put("anat", start=list(A1[0]), at=list(LOWER_DANUBE), move="migrate", via=A1[1:4])
    conj(st)
    st.hide("steppe")

    st.step("yamnaya", "The Yamnaya horizon", "c. 3300–2600 BCE",
            """Late Proto-Indo-European is linked to the Yamnaya culture, which on Anthony's reading began in the Don-Volga area about 3400 BCE and filled the steppes quickly. Its pit graves under mounds and its wagons made it a recognisable horizon across the Pontic-Caspian steppe. From it the later movements radiate, both west into Europe and east towards Siberia. The area drawn is a hull around the named river regions, not a surveyed extent.""",
            date=when(-3300, end=(-2600, 12)),
            camera={"center": [44.0, 49.0], "zoom": 4.4},
            entities=[ent("Yamnaya culture", "Q426737", role="Late PIE horizon"),
                      ent("Pontic-Caspian steppe", "Q599529", role="its range")])
    st.state("homeland", area=hull(KHVALYNSK, DON, SREDNY, (30.0, 46.5), (51.5, 51.0), km=160))
    st.put("steppe", start=list(KHVALYNSK), at=list(DON), move="migrate", via=[(45.0, 51.0)])
    conj(st)
    st.hide("anat")

    st.step("afanasievo", "East to the Altai", "c. 3300–2500 BCE",
            """From the Repin group on the Don, migrants crossed the steppe to the Minusinsk Basin, the Altai and eastern Kazakhstan, where the Afanasievo culture appears about 3300 BCE. A radiocarbon date near 3700 BCE has been rejected. The culture is tied to the Tocharians, whose languages were written down in the Tarim Basin only 500 to 1000 CE. A 2021 study found the Tarim mummies to be local people, and suggested Afanasievo migrants may instead have carried Proto-Tocharian into Dzungaria in the Early Bronze Age.""",
            date=when(-3300, end=(-2500, 12)),
            camera={"center": [65.0, 49.0], "zoom": 3.4},
            entities=[ent("Afanasievo culture", "Q80974", role="eastern branch"),
                      ent("Tarim Basin", "Q216622", role="Tocharian record, later")])
    st.state("r-east", active=True, line=chain(E1, E2))
    st.state("afan", active=True, area=hull((91.7, 53.7), (85.0, 50.2), (82.6, 49.95), (87.0, 49.8), km=110))
    st.put("east", start=list(DON), at=[91.7, 53.7], move="migrate", via=[*E1[1:], *E2[:-1]])
    conj(st)

    st.step("danube", "Up the Danube", "c. 3000 BCE",
            """Around 3000 BCE a stream of Yamnaya-linked people moved west along the Danube; the intrusive burial mounds in eastern Hungary mark it, and Anthony relates the origin of the Corded Ware horizon to the continuation of this stream across the Carpathians into southern Poland. Anthony's own earlier account (2007) had a migration up the Dniester instead. The two routes differ and both are reconstructions, so the line here follows the river valley and the mountain gap only as the 2017 account implies.""",
            date=when(-3000, end=(-2800, 12)),
            camera={"center": [26.0, 46.5], "zoom": 4.6},
            entities=[ent("Yamnaya culture", "Q426737", role="source population")])
    st.state("r-dan", active=True, line=chain(W1, W2))
    st.put("west", start=[35.0, 47.5], at=list(KRAKOW), move="migrate", via=[*W1[1:], *W2[1:-1]])
    conj(st)
    st.hide("east")

    st.step("greek", "Proto-Greek in the south", "c. 3000–2500 BCE",
            """Proto-Greek speakers are placed in the Early Helladic period, with proposed arrival dates from about 3200 BCE or early in the third millennium. In the late Neolithic, speakers of the dialect that became Proto-Greek moved from a homeland north-east of the Black Sea into the Balkans and the Greek peninsula. Mallory notes that the Corded Ware cannot account for Greek, Illyrian or Thracian, which may come from south-east Europe, so this line branches from the Danube corridor, not from the north. A closer link between Greek and Armenian has been proposed but remains thinly supported.""",
            date=when(-3000, end=(-2500, 12)),
            camera={"center": [24.5, 42.5], "zoom": 5.0},
            entities=[ent("Proto-Indo-Europeans", "Q1145774", role="ancestral speakers")])
    st.state("r-greek", active=True, line=chain(G1))
    st.hide("west")
    st.put("greek", start=[26.0, 44.0], at=list(ATHENS), move="migrate", via=G1[1:-1])
    conj(st)

    st.step("corded", "Corded Ware across the north", "c. 2900–2400 BCE",
            """The Corded Ware horizon, with an initial rapid spread between 2900 and 2700 BCE, grew up north-east of the Carpathians and spread over northern Europe. Mallory suggests it may be the common prehistoric ancestor of the later Celtic, Germanic, Baltic and Slavic languages, and possibly some in Italy; Anthony names Germanic, Baltic and Slavic. Furholt argues instead that it was a local network and not a migration, and Cunliffe calls most of the expansion clearly intrusive. The shaded zone and the arrows are conjectural hulls over the named regions.""",
            date=when(-2900, end=(-2400, 12)),
            camera={"center": [16.0, 52.0], "zoom": 4.4},
            entities=[ent("Corded Ware culture", "Q933996", role="north European horizon")])
    st.state("r-dan", line=chain(W1, W2, W3))
    st.state("r-baltic", active=True, line=chain(W4))
    st.state("cw", active=True, area=hull(KRAKOW, DRESDEN, JUTLAND, RIGA, S_SWEDEN, NIJMEGEN, km=90))
    st.hide("greek")
    st.put("west", start=list(KRAKOW), at=list(JUTLAND), move="migrate", via=W3[1:-1])
    conj(st)

    st.step("beaker", "Bell Beaker by sea and river", "c. 2900–1800 BCE",
            """The Bell Beaker phenomenon may be ancestral to Proto-Celtic, which spread west from the Alpine regions and formed a north-west Indo-European sprachbund with Italic, Germanic and Balto-Slavic. Its first moves left the Tagus estuary by sea. One branch founded enclaves in south-west Spain and around the Gulf of Lion and on to the Po valley; another reached southern Brittany and then travelled by the Loire and Seine to the lower Rhine about 2600 BCE. The link between Beaker people and any language is inference, not record, and the lines show a pattern of contacts only.""",
            date=when(-2900, end=(-1800, 12)),
            camera={"center": [2.0, 46.0], "zoom": 3.9},
            entities=[ent("Bell Beaker culture", "Q470867", role="Atlantic and Alpine network")])
    st.state("r-beaker", active=True, line=chain(B2))
    st.state("r-beaker-s", active=True, line=chain(B3))
    st.put("beaker", start=list(TAGUS), at=list(NIJMEGEN), move="migrate", via=B2[1:-1])
    conj(st)
    st.hide("west")
    st.hide("greek")

    st.step("sintashta", "Chariots in the Urals", "c. 2100–1800 BCE",
            """The eastern part of the Corded Ware world contributed to the Sintashta culture of the southern Urals, dated about 2100 to 1800 BCE. Its fortified settlements, such as Sintashta itself and later Petrovka and Arkaim, are probably the archaeological form of the Indo-Iranian group, and the chariot is believed to have been invented here. Because Sintashta is placed at the meeting of steppe and Central Asia, it is the base from which the next movements south and east are drawn.""",
            date=when(-2100, end=(-1800, 12)),
            camera={"center": [62.0, 52.0], "zoom": 5.0},
            entities=[ent("Sintashta culture", "Q656393", role="Indo-Iranian cradle")])
    st.state("sintashta", active=True)
    st.state("sint-area", active=True, area=hull(SINTASHTA, (61.4, 55.16), (58.98, 53.4), (63.6, 53.2), (55.1, 51.77), km=70))
    st.put("iran", start=[52.0, 52.0], at=list(SINTASHTA), move="migrate", via=[(56.0, 52.0)])
    conj(st)
    st.hide("beaker")

    st.step("aryan", "Indo-Aryans reach South Asia", "c. 1900–1400 BCE",
            """The route into South Asia is argued from language, archaeology and the Rig Veda. Parpola posits a first wave as early as 1900 BCE, tied to Cemetery H and the Copper Hoard cultures, and a later arrival in the Punjab about 1700 to 1400 BCE. The older picture of a large-scale invasion has given way to a slow spread of small groups with large social effect. The line passes the Bactria-Margiana complex, whose role is debated, and the Hindu Kush, and ends in the Punjab; it is a schematic path.""",
            date=when(-1900, end=(-1400, 12)),
            camera={"center": [67.0, 40.0], "zoom": 4.2},
            entities=[ent("Indo-Aryan migrations", "Q269145", role="the movement"),
                      ent("Bactria–Margiana Archaeological Complex", "Q1054850", role="stopover and contact")])
    st.state("bmac", active=True)
    st.state("r-aryan", active=True, line=chain(I1, I2))
    st.state("punjab", active=True, area=hull((71.58, 34.01), (74.35, 31.55), (77.2, 28.6), (76.78, 30.38), km=90))
    st.put("aryan", start=list(SINTASHTA), at=[74.35, 31.55], move="migrate", via=[*I1[1:], *I2[1:-1]])
    conj(st)
    st.hide("iran")

    st.step("andronovo", "The Andronovo horizon", "c. 1800–1000 BCE",
            """Andronovo is a family of related Bronze Age cultures in western Siberia and the steppe of Central Asia, about 1800 to 900 BCE, probably better seen as a horizon than a single culture. Its sub-cultures run from Alakul between the Oxus and Jaxartes to Fedorovo in southern Siberia, and expand south and east. Sintashta is now treated as its predecessor. The shaded area is a hull around named centres, not a surveyed extent. Most researchers associate the horizon with early Indo-Iranian languages.""",
            date=when(-1800, end=(-1000, 12)),
            camera={"center": [70.0, 47.0], "zoom": 3.8},
            entities=[ent("Andronovo culture", "Q459376", role="Indo-Iranian horizon")])
    st.state("andronovo", active=True)
    st.hide("aryan")
    st.state("andr-area", active=True,
             area=hull(ANDRONOVO, SINTASHTA, (73.37, 54.99), (83.77, 53.35), (73.1, 49.8), (69.24, 41.3), (66.96, 39.65), (56.0, 47.0), km=110))

    st.step("iranian", "Iranian plateau and Mitanni", "c. 1500–1300 BCE",
            """Other Indo-Iranian speakers turned west. Iranian-speaking peoples such as the Medes and Persians appear on the western plateau only from about 800 BCE, long after this step, though the Iranians may have reached western Iran before 1300 BCE. In northern Syria and south-east Anatolia the kingdom of Mitanni, recorded about 1500 to 1300 BCE, shows Indo-Aryan names and terms in an otherwise Hurrian setting. That evidence is why scholars follow an Indo-Aryan trail west as well as east. The Indo-Aryans split off around 1800–1600 BCE, or between 2000 and 1600 BCE in another account, and from the Bactria-Margiana area groups then moved into northern Syria; the path through Iran is a reconstruction.""",
            date=when(-1500, end=(-1300, 12)),
            camera={"center": [52.0, 36.0], "zoom": 4.2},
            entities=[ent("Mitanni", "Q178665", role="Indo-Aryan elite in the west", show=True)])
    st.state("r-mit", active=True, line=chain(M1))
    st.state("mitanni", active=True)
    st.put("iran", start=list(BMAC), at=list(MITANNI), move="migrate", via=M1[1:-1])
    conj(st)
    st.hide("aryan")

    features = [
        site("khvalynsk", KHVALYNSK, "Khvalynsk", "Khvalynsk culture", "Q113965"),
        site("sintashta", SINTASHTA, "Sintashta (approx.)", "Sintashta culture", "Q656393", conjectural=True),
        site("andronovo", ANDRONOVO, "Andronovo (approx.)", "Andronovo culture", "Q459376", conjectural=True),
        site("bmac", BMAC, "Bactria-Margiana", "Bactria–Margiana Archaeological Complex", "Q1054850"),
        site("mitanni", MITANNI, "Mitanni heartland", "Mitanni", "Q178665"),
        region("homeland", "extent", "Steppe homeland", hull(KHVALYNSK, DON, SREDNY, km=140), side=SIDE),
        region("afan", "spread", "Afanasievo area", hull((91.7, 53.7), (85.0, 50.2), km=110), side=SIDE),
        region("cw", "spread", "Corded Ware zone", hull(KRAKOW, DRESDEN, JUTLAND, km=90), side=SIDE),
        region("sint-area", "extent", "Sintashta zone", hull(SINTASHTA, (61.4, 55.16), km=70), side=SIDE),
        region("punjab", "spread", "Punjab", hull((74.35, 31.55), (71.58, 34.01), km=90), side=SIDE),
        region("andr-area", "extent", "Andronovo horizon", hull(ANDRONOVO, (73.1, 49.8), km=110), side=SIDE),
        region("rival-a", "influence", "Anatolian hypothesis", hull(HATTUSA, (32.48, 37.87), km=170), side=SIDE),
        region("rival-b", "influence", "Armenian hypothesis", hull((43.0, 38.6), (44.51, 40.18), km=130), side=SIDE),
        march("r-anat", "Anatolian branch (conjectural)", chain(A1), route_kind="migration"),
        march("r-east", "Eastward to the Altai", chain(E1, E2), route_kind="migration"),
        march("r-dan", "Danube and Carpathians to the north", chain(W1, W2, W3), route_kind="migration"),
        march("r-baltic", "To the Baltic", chain(W4), route_kind="migration"),
        march("r-greek", "Proto-Greek towards the Aegean", chain(G1), route_kind="migration"),
        march("r-beaker", "Bell Beaker: Atlantic and Loire-Seine", chain(B2), route_kind="migration"),
        march("r-beaker-s", "Bell Beaker: Mediterranean and Po", chain(B3), route_kind="migration"),
        march("r-aryan", "Towards South Asia", chain(I1, I2), route_kind="migration"),
        march("r-mit", "West to Mitanni", chain(M1), route_kind="migration"),
    ]
    return st.doc(
        schema=3, slug="indo-european-migrations", kind="migration",
        entity={"name": "Yamnaya culture", "wikidata": "Q426737"},  # Indo-European migrations (Q28445743) is not in the atlas
        title="Indo-European migrations, c. 4000–1000 BCE", date_label="c. 4000–1000 BCE", year=-4000,
        period={"start": {"year": -4000}, "end": {"year": -1000}},
        camera={"center": [48.0, 46.0], "zoom": 2.8},
        intro="""How the Indo-European languages came to be spoken from the Atlantic to the Indian subcontinent is explained, in the steppe or Kurgan reading, by movements out of the Pontic-Caspian steppe between about 4000 and 1000 BCE. This story follows that reading: the Yamnaya horizon, eastward groups to the Altai, westward streams up the Danube and into Corded Ware and Bell Beaker Europe, a Greek branch, Anatolian speakers, then Sintashta, Andronovo and the southward and westward Indo-Iranian movements. It rests on linguistics, archaeology and ancient DNA, not on texts. Every route and every shaded area is a reconstruction and the dates are approximate.""",
        outcome="By 1000 BCE Indo-European languages were spoken from Atlantic Europe to the Punjab, though how far this came through migration, elite recruitment or older networks is still debated.",
        uncertainty="""All routes are conjectural: the Anatolian route, the Afanasievo line east (a 2021 study found the Tarim mummies unrelated to the Afanasievo people), the Danube and Carpathian line against Anthony's older Dniester route, the Proto-Greek line, the Bell Beaker lines, the Indo-Aryan path via Bactria and the passage to Mitanni. Every shaded area is a hull around named places, not a surveyed extent. Sintashta is placed in the southern Urals by estimate. The village of Andronovo lies in the Uzhursky District of Krasnoyarsk Krai in one account, at 55°53′N 55°42′E in another; the first is followed. Scholars disagree whether Corded Ware was a migration (Anthony, Cunliffe) or a local network (Furholt). The Anatolian and Armenian hypotheses are shown only as rivals. Anthony puts the Yamnaya origin in the Don-Volga area about 3400 BCE; archaeological and genetic data place the core Yamnaya culture (3750–3350 BCE) in the lower Dnieper–Don steppe. Anthony's accounts start the Afanasievo founders from the Repin culture on the Don, or as Repin-type migrants probably from the middle Volga-Ural region, about 3700–3300 BCE. Narasimhan et al. (2018) put the Andronovo expansion towards the Bactria-Margiana complex through the Inner Asia Mountain Corridor. Dates vary: Sintashta about 2100–1800 or 2200–1900 BCE; Andronovo about 1800–900, 1800–800, 2000–1450 or 2000–1150 BCE; Mitanni about 1500–1300 or 1550–1260 BCE; Bell Beaker from about 2900 BCE, or arising as early as 2800 BCE.""",
        legend=[{"swatch": "#b45309", "label": "Migration route (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Culture area (schematic)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Archaeological site", "style": "dot"}],
        sources=[{"title": "Indo-European migrations — Wikipedia", "url": "https://en.wikipedia.org/wiki/Indo-European_migrations", "kind": "web"}],
        sides=[{"id": SIDE, "name": "Indo-European speakers", "color": "#b45309"}],
        units=[{"id": "steppe", "side": SIDE, "kind": "group", "label": "Steppe herders"},
               {"id": "anat", "side": SIDE, "kind": "group", "label": "Anatolian branch"},
               {"id": "east", "side": SIDE, "kind": "group", "label": "Afanasievo migrants"},
               {"id": "west", "side": SIDE, "kind": "group", "label": "Danube and Corded Ware"},
               {"id": "greek", "side": SIDE, "kind": "group", "label": "Proto-Greek speakers"},
               {"id": "beaker", "side": SIDE, "kind": "group", "label": "Bell Beaker groups"},
               {"id": "iran", "side": SIDE, "kind": "group", "label": "Indo-Iranian speakers"},
               {"id": "aryan", "side": SIDE, "kind": "group", "label": "Indo-Aryan speakers"}],
        features=features,
    )


def offset_pt(p, dlon, dlat):
    return [p[0] + dlon, p[1] + dlat]
