"""The Migration Period, 375-568 — map story builder (schema 3, migration; no `ambient`).

One route per people, settled lands as shaded regions, and the successor
kingdoms linked with `show=True` so the player outlines them from
OpenHistoricalMap for each step's year.

Anchors: towns from `places` (OSM) or the ancient town's own Wikidata P625
(Silistra for Durostorum, Devnya for Marcianopolis, Cosenza for Consentia,
Piacenza for Placentia). Battle sites from each battle's P625, except the two
that have map stories of their own: Adrianople (the Muratcali point of the
battle story) and the Catalaunian Plains (the Montgueux crest of the battle
story, which lies 90 km from the rounded Wikidata point). Facts from the
Wikipedia articles "Migration Period", "Gothic War (376-382)", "Alaric I",
"Vandals", "Crossing of the Rhine", "Visigothic Kingdom", "Kingdom of the
Burgundians", "Anglo-Saxon settlement of Britain", "Attila", "Odoacer",
"Theodoric the Great", "Clovis I", "Gothic War (535-554)" and "Lombards", read
through `research`. Every route and every shaded region is a reconstruction
(`conjectural`): the sources name towns and rivers, not roads.
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
CONSTANTINOPLE = (28.97602, 41.01224)   # P625
ADRIANOPLE = (26.61632, 41.80459)       # battle-of-adrianople story (Muratcali)
DUROSTORUM = (27.26, 44.11831)          # Silistra (OSM)
MARCIANOPOLIS = (27.55649, 43.21842)    # Devnya (OSM)
WILLOWS = (27.58333, 43.21667)          # Battle of the Willows P625
MOESIA_A = (26.5, 43.4)                 # conjectural: Gothic settlement ground in Moesia
AQUILEIA = (13.36667, 45.76667)         # P625
POLLENTIA = (7.85, 44.7)                # Battle of Pollentia P625
VERONA = (10.98574, 45.4425)            # OSM
MILAN = (9.18963, 45.46419)             # OSM
PAVIA = (9.15464, 45.186)               # OSM (Ticinum)
PIACENZA = (9.69475, 45.05348)          # OSM (Placentia)
CASSANO = (9.52149, 45.52633)           # Cassano d'Adda (OSM), on the Adda
RAVENNA = (12.20167, 44.41611)          # P625
RIMINI = (12.56833, 44.05944)           # P625 (ancient Ariminum)
ROME = (12.48293, 41.89332)             # OSM
CONSENTIA = (16.25019, 39.30999)        # Cosenza (OSM)
PISA = (10.4, 43.71667)                 # P625
GENUA = (8.93386, 44.40726)             # Genoa (OSM)
NARBONNE = (3.00419, 43.18378)          # OSM
TOULOUSE = (1.44424, 43.60446)          # OSM
BARCELONA = (2.17707, 41.38258)         # OSM
TARRACO = (1.25523, 41.11648)           # P625
TOLEDO = (-4.02426, 39.85589)           # OSM
MERIDA = (-6.3444, 38.91747)            # OSM
SEVILLA = (-5.99534, 37.38863)          # OSM
BRAGA = (-8.42833, 41.55111)            # Kingdom of the Suebi P625
CARTAGENA = (-0.98751, 37.6155)         # OSM
TARIFA = (-5.60502, 36.01291)           # OSM
ORAN = (-0.6503, 35.70444)              # OSM
ALGIERS = (3.05884, 36.77293)           # OSM
BEJAIA = (5.06437, 36.75118)            # OSM
HIPPO = (7.75, 36.8825)                 # Hippo Regius P625
CARTHAGE = (10.33099, 36.85481)         # OSM
AD_DECIMUM = (10.225, 36.765)           # Battle of Ad Decimum P625
TRICAMARUM = (10.31667, 36.85)          # Battle of Tricamarum P625
OSTIA = (12.28574, 41.75364)            # OSM
MAINZ = (8.27363, 49.99952)             # OSM; the crossing point is conjectural
GENEVA = (6.1466, 46.20176)             # OSM
NEUCHATEL = (6.92926, 46.98958)         # OSM
STRASBOURG = (7.75071, 48.58461)        # OSM
METZ = (6.17636, 49.1197)               # OSM
REIMS = (4.03193, 49.25779)             # OSM
TROYES = (4.07463, 48.29716)            # OSM
ORLEANS = (1.90861, 47.90273)           # OSM
CATALAUNIAN = (3.95752, 48.30533)       # battle-of-the-catalaunian-plains story (Montgueux)
PANNONIA_H = (19.5, 47.2)               # conjectural: the Hunnic heartland on the middle Danube
MINCIO = (10.79, 45.157)                # on the Mincio east of Mantua (OSM Mantua)
TOURNAI = (3.38782, 50.60565)           # OSM
CAMBRAI = (3.23, 50.18)                 # vertex
SOISSONS = (3.32361, 49.38167)          # Battle of Soissons P625
PARIS = (2.34839, 48.8535)              # OSM
VOUILLE = (0.33333, 46.58333)           # Battle of Vouillé P625
SINGIDUNUM = (20.44566, 44.81533)       # Belgrade (OSM)
ISONZO = (13.5, 45.76)                  # conjectural: lower Isonzo, 28 August 489
CIVIDALE = (13.43033, 46.09362)         # Cividale del Friuli (OSM)
VICENZA = (11.5475, 45.5455)            # vertex
BRESCIA = (10.22002, 45.5398)           # OSM
SYRACUSE = (15.28333, 37.08333)         # P625
NAPLES = (14.24877, 40.83588)           # OSM
NEDAO = (19.01667, 44.93333)            # Battle of Nedao P625 (conjectural)

# ── routes: waypoints in order of travel ────────────────────────────────────
H_STEPPE = [(47.0, 48.7), (40.0, 48.0), (33.0, 47.8), (29.5, 47.0)]
H_DANUBE = [(29.5, 47.0), (25.5, 46.9), (21.5, 47.2), PANNONIA_H]
G_DANUBE = [(30.0, 47.2), (28.5, 45.8), (27.4, 44.5), DUROSTORUM]
G_THRACE = [DUROSTORUM, MARCIANOPOLIS]
G_ADRIANOPLE = [MARCIANOPOLIS, (27.3, 42.5), (26.9, 42.1), ADRIANOPLE]
VALENS = [CONSTANTINOPLE, (28.1, 41.2), (27.4, 41.35), (26.9, 41.6), ADRIANOPLE]
ALARIC_402 = [MOESIA_A, (21.9, 43.4), (18.5, 44.7), (15.8, 45.6), AQUILEIA, VERONA, MILAN, POLLENTIA]
ALARIC_408 = [(14.5, 47.0), AQUILEIA, (11.9, 45.4), (11.62, 44.84), RAVENNA, RIMINI, (12.74, 42.74), ROME]
ALARIC_411 = [ROME, (14.0, 41.2), (15.3, 40.0), CONSENTIA]
V_GAUL = [CONSENTIA, (15.3, 40.0), (14.0, 41.2), ROME, (11.4, 43.3), PISA, GENUA, (7.5, 43.85), (5.5, 43.5), (4.4, 43.6),
          NARBONNE, TOULOUSE]
V_HISPANIA = [NARBONNE, (2.8, 42.3), BARCELONA, TARRACO, (-0.88, 41.65), TOLEDO, MERIDA, SEVILLA]
VANDAL_RHINE = [(18.5, 47.0), (14.0, 48.3), (11.0, 48.6), (9.5, 49.4), MAINZ, (6.5, 49.7), (4.0, 49.0), (2.5, 47.6), (1.0, 46.3),
                (-0.6, 45.0), (-1.75, 43.3)]
VANDAL_SPAIN = [(-1.75, 43.3), (-3.7, 42.35), (-4.0, 40.3), (-4.3, 38.8), SEVILLA]
SUEBI = [(-1.75, 43.3), (-4.0, 42.6), (-6.0, 42.3), (-7.8, 42.1), BRAGA]
VANDAL_AFRICA = [SEVILLA, TARIFA, (-5.45, 35.93), (-4.0, 35.2), (-2.2, 35.1), ORAN, ALGIERS, BEJAIA, HIPPO]
VANDAL_CARTHAGE = [HIPPO, (8.9, 36.75), (9.8, 36.7), CARTHAGE]
VANDAL_ROME = [CARTHAGE, (11.6, 38.4), (12.0, 40.0), OSTIA]
BURGUNDIAN = [(8.1, 49.6), (7.6, 48.6), (7.1, 47.5), (6.9, 46.7), GENEVA]
SAXON = [(8.7, 54.0), (6.5, 54.3), (4.0, 53.6), (2.4, 52.5), (1.7, 51.7), (1.3, 51.45)]
ATTILA_GAUL = [PANNONIA_H, (16.4, 48.2), (13.0, 48.5), (10.0, 48.6), (8.4, 48.9), STRASBOURG, METZ, REIMS, (2.9, 48.4), ORLEANS]
ATTILA_BACK = [ORLEANS, (2.9, 48.2), (3.5, 48.3), CATALAUNIAN]
ATTILA_ITALY = [PANNONIA_H, (16.0, 46.4), (14.5, 46.0), AQUILEIA, (11.9, 45.4), MINCIO]
ODOACER = [PIACENZA, (10.93, 44.65), (11.34, 44.49), RAVENNA]
FRANKS = [TOURNAI, (3.0, 50.0), SOISSONS, (2.9, 49.0), PARIS, (1.9, 47.9), (0.9, 47.0), VOUILLE]
OSTROGOTHS = [SINGIDUNUM, (18.0, 45.1), (16.0, 45.6), (14.5, 46.05), (13.9, 45.9), ISONZO, VERONA, MILAN, PAVIA, CASSANO,
              (10.93, 44.65), (11.34, 44.49), RAVENNA]
BYZ_FLEET = [CONSTANTINOPLE, (27.5, 40.7), (26.4, 40.2), (24.8, 39.2), (24.0, 37.7), (23.2, 36.3), (22.4, 36.2), (19.0, 36.0), (17.0, 35.8),
             (13.0, 35.4), (11.1, 37.2), (10.5, 36.95), AD_DECIMUM]
BELISARIUS = [SYRACUSE, (15.1, 37.5), (15.55, 38.19), (15.65, 38.11), (16.1, 39.0), (15.8, 40.0), (15.1, 40.6), NAPLES, ROME,
              (12.74, 42.74), (12.6, 43.5), RIMINI, RAVENNA]
LOMBARDS = [(17.8, 46.5), (16.0, 46.3), (14.5, 46.05), CIVIDALE, (12.4, 45.6), VICENZA, VERONA, BRESCIA, MILAN]


def _line(*segments: list) -> list:
    """Join waypoint segments (each starting where the last ended) into one route line."""
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts)


def _sea(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts, sea=True)


def _hull(*pts, km: float = 30) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── regions (schematic hulls around towns the sources name) ─────────────────
MOESIA_382 = _hull(DUROSTORUM, MARCIANOPOLIS, (25.6, 43.7), (24.0, 43.95), km=25)
GALLAECIA = _hull(BRAGA, (-8.5, 42.6), (-7.6, 42.0), km=25)
VANDAL_SPAIN_409 = merge_rings(_hull(SEVILLA, (-4.78, 37.89), (-3.8, 37.4), km=25), _hull(MERIDA, (-7.5, 39.3), km=30),
                               _hull(CARTAGENA, (-1.8, 38.4), km=25))
AQUITAINE_418 = _hull(TOULOUSE, (0.62, 44.2), (-0.58, 44.84), (2.0, 43.9), km=30)
VISIGOTH_476 = merge_rings(_hull(TOULOUSE, NARBONNE, (4.63, 43.68), ORLEANS, (-1.15, 46.16), km=30),
                           _hull(BARCELONA, TARRACO, (-0.88, 41.65), MERIDA, km=40))
AFRICA_435 = merge_rings(_hull(ORAN, ALGIERS, km=30), _hull(ALGIERS, BEJAIA, km=30), _hull(BEJAIA, HIPPO, km=30))
AFRICA_439 = merge_rings(AFRICA_435, _hull(HIPPO, (8.9, 36.75), (9.8, 36.7), CARTHAGE, km=30))
SAPAUDIA = _hull(GENEVA, NEUCHATEL, km=25)
KENT_WESSEX = _hull((1.35, 51.3), (0.6, 50.9), (-1.3, 50.75), (-1.4, 51.2), (0.3, 51.9), (1.0, 51.85), km=15)
FRANKS_480 = _hull(TOURNAI, CAMBRAI, (2.3, 49.9), km=30)
FRANKS_507 = merge_rings(_hull(TOURNAI, SOISSONS, PARIS, km=30), _hull(PARIS, ORLEANS, VOUILLE, km=30))
ITALY_FRONT = _hull(ISONZO, VERONA, MILAN, PAVIA, RAVENNA, km=25)
LOMBARD_569 = _hull(CIVIDALE, VICENZA, VERONA, BRESCIA, MILAN, km=25)

WEST_ROME = ("Western Roman Empire", "Q42834")
EAST_ROME = ("Byzantine Empire", "Q12544")


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    def on(*fids: str) -> None:
        for fid in fids:
            st.state(fid, active=True)

    # 1 ── 375–376
    st.step("huns-and-goths", "The Huns and the Danube", "375–376", """
        By 370 the Huns, nomads first reported east of the Volga, had arrived on that river; invading the Pontic
        steppe, they conquered the Alans and most of the Greuthungi and set the Goths moving west. In the summer of 376 two Gothic peoples stood on the lower Danube asking Rome for refuge:
        the Thervings of Fritigern and Alavivus, and the Greuthungi of Alatheus and Saphrax. Eunapius put their
        number at 200,000 with their families; the Cambridge Ancient History places modern estimates at around
        90,000. Valens, who was far away in Antioch preparing a Persian campaign, let the Thervings in, with leave
        to settle in Thrace; the Therving leader Athanaric was refused, and Roman troops and ships barred the river
        to the Greuthungi. Many of the crossing Thervings drowned.""",
        date=when(375, end=(376, 9)), camera={"center": [37.0, 46.0], "zoom": 4.0},
        entities=[ent("Huns", "Q45813", role="pressed the Goths and Alans from the east", show=True),
                  ent("Thervingi", "Q1290818", role="Fritigern's Goths, admitted in 376"), ent("Greuthungi", "Q1400317", role="refused entry"),
                  ent("Alans", "Q178054", role="driven west by the Huns"), ent("Valens", "Q172471", role="eastern emperor"),
                  ent("Fritigern", "Q159712", role="Therving leader"), ent("Roman Empire", "Q2277", role="Valens ruled the East", show=True)])
    on("huns-route", "goths-route", "constantinople")
    st.state("huns-route", line=_line(H_STEPPE))
    st.state("goths-route", line=_line(G_DANUBE))
    st.put("huns", start=(45.0, 48.6), move="migrate", via=H_STEPPE[1:], at=offset(H_STEPPE[-1], east=-6_000, north=2_000),
           mlabel="into the Pontic steppe, 370s")
    conj()
    st.put("goths", start=G_DANUBE[0], move="migrate", via=G_DANUBE[1:-1], at=offset(DUROSTORUM, north=-6_000), mlabel="Thervings ferried over, 376")
    conj()
    st.note(offset(DUROSTORUM, east=60_000, north=-10_000), "Many drown in the crossing; weapons largely kept", "event")

    # 2 ── 376–377
    st.step("revolt", "Marcianopolis and the Willows", "376–377", """
        The refugees were left hungry on the south bank while the officials of the Roman commander Lupicinus sold
        off their food. When Lupicinus moved the Thervings south to Marcianopolis he pulled out the troops guarding
        the Danube, and the Greuthungi crossed behind them. At a banquet in Marcianopolis Lupicinus had Fritigern's
        escort killed; the Thervings rose in revolt and the Greuthungi joined them at once. In 377 the Goths fought
        the Romans to a bloody draw at the Willows, near Marcianopolis; penned in by forts in the Haemus passes, they
        took Huns and Alans into their pay, and when the Romans gave up the blockade they raided as far as the
        Rhodope and the Hellespont. Valens,
        kept in the east by a Saracen uprising, later demoted his commander Traianus for the draw.""",
        date=when(376, 9, end=(377, 12)), camera={"center": [27.5, 43.2], "zoom": 6.2},
        entities=[ent("Gothic War (376–382)", "Q1366196", role="the revolt of the Goths"), ent("Battle of the Willows", "Q2154977", role="bloody draw, 377"),
                  ent("Thervingi", "Q1290818", role="rose in revolt"), ent("Greuthungi", "Q1400317", role="crossed the Danube"),
                  ent("Roman Empire", "Q2277", role="Valens ruled the East", show=True)])
    on("marcianopolis", "willows", "durostorum")
    st.state("goths-route", line=_line(G_DANUBE, G_THRACE))
    st.hide("huns")
    st.put("goths", move="march", at=offset(WILLOWS, east=-6_000, north=-4_000), mlabel="revolt in Thrace")
    st.note(offset(MARCIANOPOLIS, east=-30_000, north=18_000), "Fritigern's escort killed at Marcianopolis", "event")

    # 3 ── 378–382
    st.step("adrianople", "Adrianople and the peace of 382", "9 August 378 – 3 October 382", """
        In the summer of 378 Valens came back from the east and marched out of Constantinople to destroy the Goths.
        On 9 August the Roman army met Fritigern's Goths and their Alan allies near Adrianople and was cut to pieces;
        two thirds of the Eastern Roman army lay dead on the field, and Valens died with them. Theodosius, made
        emperor on 19 January 379, could not defeat the Goths: his new army melted away, and Western generals drove
        them back into Thrace by 381. On 3 October 382 a treaty let them settle as federates in Scythia and Moesia
        under their own authority and without being dispersed, a break with Roman practice.""",
        date=when(378, 8, 9, end=(382, 10, 3)), camera={"center": [26.5, 42.6], "zoom": 6.0},
        entities=[ent("Battle of Adrianople", "Q192473", role="Gothic and Alan victory, 9 August 378"), ent("Valens", "Q172471", role="killed in the battle"),
                  ent("Theodosius I", "Q46696", role="made the peace of 382"), ent("Fritigern", "Q159712", role="Gothic leader at Adrianople"),
                  ent("Gothic War (376–382)", "Q1366196", role="Gothic victory"), ent("Constantinople", "Q16869", role="Valens' base"),
                  ent("Roman Empire", "Q2277", role="Valens ruled the East", show=True)])
    on("adrianople-site", "moesia-382")
    st.state("goths-route", line=_line(G_DANUBE, G_THRACE, G_ADRIANOPLE))
    st.state("willows", state=None)
    st.state("moesia-382", active=True)
    st.put("goths", move="march", via=G_ADRIANOPLE[1:-1], at=offset(ADRIANOPLE, east=-4_000, north=4_000), state="engaged")
    conj()
    st.put("valens", start=CONSTANTINOPLE, move="march", via=VALENS[1:-1], at=offset(ADRIANOPLE, east=5_000, north=-3_000), state="destroyed",
           mlabel="Valens killed")
    st.note(offset(ADRIANOPLE, east=18_000, north=14_000), "About two thirds of the Roman army lost", "death")

    # 4 ── 401–403
    st.step("alaric-italy", "Alaric invades Italy", "c. 401–403", """
        Alaric, king of the Goths who held Moesia since Theodosius' day, had served in the Roman army and then
        left it, disappointed, after losing many men for little reward. The rivalry of the Eastern and Western
        courts worked to his advantage, and in the spring of 402 (by Michael Kulikowski's dating; perhaps late 401)
        he led his people into Italy, probably, Thomas Burns suggests, for want of provisions. The Western general
        Stilicho beat him, by Claudian's account, at Pollentia on Easter Sunday and again at Verona, then let the
        Goths withdraw into Pannonia. The Western court moved to Ravenna, safe behind its marshes.""",
        date=when(401, end=(403,)), camera={"center": [17.0, 44.2], "zoom": 4.5},
        entities=[ent("Alaric I", "Q102371", role="king of the Goths"), ent("Battle of Pollentia", "Q762717", role="fought 402"),
                  ent("Goths", "Q42193", role="Alaric's following"), ent("Western Roman Empire", "Q42834", role="Honorius' court", show=True),
                  ent("Honorius", "Q159798", role="Western emperor")])
    on("pollentia", "aquileia", "milan", "ravenna", "alaric-402")
    st.state("goths-route", active=False)
    st.state("adrianople-site", state=None)
    st.state("huns-route", active=False)
    st.hide("goths")
    st.hide("valens")
    st.put("alaric", start=MOESIA_A, move="march", via=ALARIC_402[1:-1], at=offset(POLLENTIA, east=6_000, north=4_000), state="engaged",
           mlabel="Italy, spring 402")
    conj()
    st.state("alaric-402", line=_line(ALARIC_402))
    st.note(offset(POLLENTIA, east=-20_000, north=30_000), "Pollentia, Easter 402", "clash")

    # 5 ── 31 December 406 – 409
    st.step("rhine", "Across the Rhine", "31 December 406 – 409", """
        While the West fought Alaric, the Rhine frontier gave way. On the last day of 406, perhaps over the ice,
        Vandals of the Hasdingi and Silingi, Alans and Suebi crossed into Gaul. Franks fought the Vandals and the
        Hasdingi king Godigisel fell, until the Alans came to their rescue; the invaders then plundered Gaul, and on
        13 October 409 crossed the Pyrenees. In Hispania the Romans gave the Hasdingi land in the north-west and the
        Silingi Baetica in the south, and the Alans Lusitania in the west and the region of Carthago Nova; the
        Suebi held part of Gallaecia.""",
        date=when(406, 12, 31, end=(409, 10, 13)), camera={"center": [6.0, 45.0], "zoom": 4.0},
        entities=[ent("Crossing of the Rhine", "Q684915", role="31 December 406 (or 405)"), ent("Vandals", "Q42211", role="Hasdingi and Silingi"),
                  ent("Alans", "Q178054", role="settled in Lusitania and the south-east"), ent("Suebi", "Q155085", role="took Gallaecia"),
                  ent("Godigisel", "Q313064", role="Hasdingi king, died fighting the Franks"), ent("Gunderic", "Q52995", role="Godigisel's son and successor"),
                  ent("Hasdingi", "Q499830", role="Vandal tribe"), ent("Silingi", "Q509437", role="Vandal tribe"),
                  ent("Western Roman Empire", "Q42834", role="Rhine frontier collapsed", show=True)])
    on("rhine-crossing", "vandal-route", "suebi-route", "vandals-spain-409", "suebi-gallaecia", "seville", "braga", "merida")
    st.state("alaric-402", active=False)
    st.state("pollentia", state=None)
    st.state("vandal-route", line=_line(VANDAL_RHINE, VANDAL_SPAIN))
    st.state("suebi-route", line=_line(SUEBI))
    st.hide("alaric")
    st.put("vandals", start=VANDAL_RHINE[0], move="migrate", via=VANDAL_RHINE[1:] + VANDAL_SPAIN[1:-1], at=offset(SEVILLA, east=14_000, north=10_000),
           mlabel="Rhine, Gaul, Pyrenees, Baetica")
    conj()
    st.put("suebi", start=offset(MAINZ, east=4_000, north=-3_000), move="migrate", via=VANDAL_RHINE[5:] + SUEBI[1:-1], at=offset(BRAGA, east=12_000, north=8_000),
           mlabel="to Gallaecia")
    conj()
    st.put("alans", at=offset(MERIDA, east=6_000, north=-6_000))
    st.note(offset(MAINZ, east=45_000, north=-30_000), "Franks beaten; Frigeridus: ~20,000 Vandals fall, Godigisel with them", "clash")

    # 6 ── 407–410
    st.step("sack-of-rome", "Three days in Rome", "407 – August 410", """
        In 407 Alaric stood in Noricum and demanded 4,000 pounds of gold to call off a new invasion; Stilicho paid
        it, and the bargain fatally weakened his standing at court. Stilicho was killed after a coup in 408.
        Alaric blockaded Rome that September and besieged it again in late 409, and when Sarus, a hereditary enemy,
        attacked his men, he took it for Ravenna's bad faith and marched on Rome a third and final time. On
        24 August 410 his Goths entered the city and plundered it for three days; the emperor Honorius was safe in
        Ravenna. Christian writers record that Alaric ordered those who took shelter in a church to be spared.
        Patrick Geary holds that he came for food rather than booty; Michael Kulikowski writes that the Goths
        stripped the city of the wealth of centuries. The fall of Rome shook the Roman world.""",
        date=when(407, end=(410, 8, 27)), camera={"center": [13.5, 44.0], "zoom": 5.4},
        entities=[ent("Sack of Rome (410)", "Q1463845", role="from 24 August 410, three days"), ent("Alaric I", "Q102371", role="king of the Visigoths"),
                  ent("Honorius", "Q159798", role="in Ravenna"), ent("Visigoths", "Q23693", role="Alaric's people"),
                  ent("Rome", "Q220", role="sacked"), ent("Ravenna", "Q13364", role="imperial court"),
                  ent("Western Roman Empire", "Q42834", role="Italy", show=True)])
    on("rome", "alaric-410")
    st.state("rhine-crossing", state=None)
    st.state("alaric-410", line=_line(ALARIC_408))
    st.state("moesia-382", active=False)
    st.state("rome", state="captured", by="visigoths", label="Rome (sacked, August 410)")
    for uid in ("vandals", "suebi", "alans"):
        st.hide(uid)
    st.put("alaric", start=ALARIC_408[0], move="march", via=ALARIC_408[1:-1], at=offset(ROME, east=-5_000, north=5_000), state="engaged",
           mlabel="408–410, third march on Rome")
    conj()
    st.note(offset(ROME, east=45_000, north=18_000), "From 24 August 410: three days of plunder", "capture")

    # 7 ── August 410 – 418
    st.step("visigoths-aquitaine", "From Consentia to the Garonne", "410–418", """
        Three days after the sack Alaric marched south to cross to Sicily, but a storm wrecked his ships. He died,
        probably of fever, in the early months of 411 at Consentia and, the story goes, was buried in the bed of the
        Busento. His brother-in-law
        Athaulf led the Visigoths out of Italy into Gaul, took Narbonne and Toulouse in 413 and married the emperor's
        sister Galla Placidia. Rome then used the Visigoths against the Vandals, Alans and Suebi: in 418 Wallia
        was given land in the Garonne valley and the Goths settled around Toulouse, a kingdom in all but name.""",
        date=when(410, 8, 28, end=(418,)), camera={"center": [5.0, 40.8], "zoom": 4.2},
        entities=[ent("Visigoths", "Q23693", role="Alaric's people", show=True), ent("Alaric I", "Q102371", role="died at Consentia, 411"),
                  ent("Ataulf", "Q159716", role="took Narbonne and Toulouse, 413"), ent("Visigothic Kingdom", "Q126936", role="Kingdom of Toulouse", show=True),
                  ent("Western Roman Empire", "Q42834", role="federate employers", show=True)])
    on("consentia", "visigoth-route", "visigoth-hispania", "aquitaine-418", "toulouse", "narbonne")
    st.state("alaric-410", active=False)
    st.state("rome", state=None)
    st.state("visigoth-route", line=_line(ALARIC_411, V_GAUL))
    st.state("visigoth-hispania", line=_line(V_HISPANIA))
    st.state("aquitaine-418", active=True)
    for fid in ("vandal-route", "suebi-route", "alaric-410"):
        st.state(fid, active=False)
    st.put("vandals", at=offset(SEVILLA, east=14_000, north=10_000), state="ready")
    st.put("suebi", at=offset(BRAGA, east=12_000, north=8_000))
    st.put("alans", at=offset(MERIDA, east=6_000, north=-6_000))
    st.put("alaric", move="march", via=ALARIC_411[1:] + V_GAUL[1:-1], at=offset(TOULOUSE, east=-6_000, north=-5_000),
           mlabel="out of Italy to Narbonne and Toulouse; 418 the Garonne")
    conj()
    st.put("alans", state="destroyed")
    st.note(offset(CONSENTIA, east=-60_000, north=40_000), "Alaric dies of fever, early 411", "death")
    st.note(offset(SEVILLA, east=60_000, north=70_000), "417–418: Visigoths crush the Silingi and the Alans", "clash")

    # 8 ── 429–439
    st.step("vandals-africa", "The Vandals reach Africa", "429 – 19 October 439", """
        In 429, under their new king Gaiseric, the Vandals and the Alans left Hispania for the Maghreb, some 80,000
        people by Procopius' reckoning, with an army Peter Heather puts at 15,000 to 20,000. They advanced eastward along the
        coast, beat the Roman general Bonifacius, and besieged Hippo Regius, where Saint Augustine died in
        August 430. A treaty of 435 gave them Mauretania and western Numidia. In 439 Gaiseric broke it, and on
        19 October the Vandals entered Carthage unopposed while its people were at the races.""",
        date=when(429, end=(439, 10, 19)), camera={"center": [2.5, 36.8], "zoom": 4.6},
        entities=[ent("Gaiseric", "Q152127", role="king of the Vandals and Alans"), ent("Vandal Kingdom", "Q10416611", role="435–534", show=True),
                  ent("Hippo Regius", "Q858024", role="besieged 430–431; first capital"), ent("Carthage", "Q6343", role="taken 19 October 439"),
                  ent("Vandals", "Q42211", role="crossed in 429"), ent("Western Roman Empire", "Q42834", role="lost Africa", show=True)])
    on("vandal-africa", "hippo", "carthage")
    st.state("vandals-spain-409", active=False)
    st.state("vandal-africa", line=_line(VANDAL_AFRICA, VANDAL_CARTHAGE))
    for fid in ("visigoth-route", "visigoth-hispania", "consentia"):
        st.state(fid, active=False)
    st.state("vandals-africa-435", active=True, area=AFRICA_435)
    st.hide("alaric")
    st.hide("alans")
    st.hide("suebi")
    st.put("vandals", move="migrate", via=VANDAL_AFRICA[1:] + VANDAL_CARTHAGE[1:-1], at=offset(CARTHAGE, east=-8_000, north=2_000),
           mlabel="429 to Africa; Hippo 430; Carthage 439")
    conj()
    st.note(offset(HIPPO, east=-30_000, north=-30_000), "Augustine dies in the siege, 28 August 430", "death")

    # 9 ── 443–c. 450
    st.step("burgundians-saxons", "Burgundians and Saxons", "441 – c. 450", """
        In the north-west two more peoples took ground. The Burgundians, who had crossed the Rhine before 409 and
        become Roman federates, were slaughtered by Romans and Huns in 436; in 443, by the account of the Gallic
        Chronicle of 452, the survivors were given Sapaudia, around Geneva and Neuchâtel, to share with its people.
        Across the North Sea, Roman rule in Britain had ended, and the Germanic soldiers it had recruited were
        joined by larger numbers; the same chronicle reports for 441 that the British provinces had passed, across
        a wide area, to the rule of the Saxons. Gildas tells of a vain British appeal to "Agitius thrice consul",
        usually read as Aetius, which would date it between 445 and 453; Bede, writing much
        later, tells of Hengist and Horsa and then of a bigger fleet of Angles, Saxons and Jutes.""",
        date=when(441, end=(450,)), camera={"center": [4.5, 51.0], "zoom": 4.9},
        entities=[ent("Kingdom of the Burgundians", "Q13590051", role="Sapaudia from 443", show=True),
                  ent("Anglo-Saxon settlement of Britain", "Q3435247", role="fifth century"),
                  ent("Gundobad", "Q364245", role="later Burgundian king")])
    on("geneva", "burgundian-route", "sapaudia-443", "saxon-route", "anglo-saxon-lands")
    st.state("vandals-africa-435", area=AFRICA_439)
    st.hide("alaric")
    st.hide("vandals")
    st.state("burgundian-route", line=_line(BURGUNDIAN))
    st.state("saxon-route", line=_sea(SAXON))
    st.state("sapaudia-443", active=True)
    st.state("vandal-africa", active=False)
    st.state("anglo-saxon-lands", active=True)
    st.put("burgundians", start=BURGUNDIAN[0], move="migrate", via=BURGUNDIAN[1:-1], at=offset(GENEVA, east=-5_000, north=8_000),
           mlabel="to Sapaudia, 443")
    conj()
    st.put("anglosaxons", start=SAXON[0], move="sail", via=SAXON[1:-1], at=offset(SAXON[-1], east=-3_000, north=0), mlabel="Angles, Saxons and Jutes")
    conj()

    # 10 ── April–June 451
    st.step("catalaunian", "Attila in Gaul", "April – 20 June 451", """
        Attila now ruled a vast Hunnic empire on the Danubian frontier. In 450 he claimed Honoria, the emperor's
        sister, and half the West as her dowry, and in 451 he led Gepids, Ostrogoths, Rugians, Alans and other
        subjects into Gaul, taking Metz on 7 April and Strasbourg; Reims was attacked and Troyes threatened, and he advanced on Orléans. Aetius gathered Franks,
        Burgundians and Celts, and a mission by Avitus brought the Visigoth king Theodoric into the alliance. They
        reached Orléans ahead of Attila and turned him back, then caught the Huns at a place usually assumed to be
        near Catalaunum. Theodoric fell in the fighting; the battle is commonly counted a strategic victory for
        the Visigoths and Romans, and Attila retreated.""",
        date=when(451, 4, end=(451, 6, 20)), camera={"center": [10.5, 47.6], "zoom": 4.3},
        entities=[ent("Battle of the Catalaunian Plains", "Q139808", role="20 June 451"), ent("Attila", "Q36724", role="king of the Huns"),
                  ent("Aëtius", "Q185476", role="Roman commander"), ent("Hunnic Empire", "Q10295972", role="Attila's realm", show=True),
                  ent("Visigothic Kingdom", "Q126936", role="Theodoric I joined Aetius", show=True),
                  ent("Western Roman Empire", "Q42834", role="Valentinian III's realm", show=True),
                  ent("Kingdom of the Burgundians", "Q13590051", role="fought with Aetius", show=True)])
    on("catalaunian-site", "metz", "orleans", "attila-gaul", "strasbourg", "reims", "troyes", "toulouse")
    st.state("anglo-saxon-lands", active=True)
    st.hide("anglosaxons")
    st.state("attila-gaul", line=_line(ATTILA_GAUL, ATTILA_BACK))
    st.state("catalaunian-site", state="contested")
    st.state("burgundian-route", active=False)
    st.state("saxon-route", active=False)
    st.put("huns", start=PANNONIA_H, move="march", via=ATTILA_GAUL[1:] + ATTILA_BACK[1:-1], at=offset(CATALAUNIAN, east=-8_000, north=6_000), state="engaged",
           mlabel="Metz 7 April; Orléans; the Plains")
    conj()
    st.put("aetius", start=offset(ORLEANS, east=-10_000, north=-6_000), move="march", via=[(2.9, 48.0)], at=offset(CATALAUNIAN, east=8_000, north=-5_000),
           state="engaged", mlabel="Aetius and his allies")
    conj()
    st.put("visigoths", start=offset(TOULOUSE, east=0, north=4_000), move="march", via=[(1.4, 45.0), (1.7, 46.5), ORLEANS], at=offset(CATALAUNIAN, east=10_000, north=6_000),
           state="engaged", mlabel="Theodoric I killed")
    conj()
    st.hide("burgundians")
    st.note(offset(METZ, east=40_000, north=20_000), "Metz taken 7 April 451", "capture")

    # 11 ── 452–454
    st.step("attila-italy", "Attila in Italy", "452–454", """
        Attila came back the next year to press Honoria's claim, this time into Italy. He razed Aquileia so
        thoroughly that its site was hard to recognise afterwards, and refugees fleeing the Huns settled the lagoon
        islands that became Venice. Aetius, too weak to fight, harried the column. Disease and hunger may have hit the
        Hunnic camp. Pope Leo I and two imperial envoys met Attila near Mantua, on the Mincio, and he withdrew;
        he died in 453. In 454 the Huns fought their former vassals at the Nedao, in Pannonia, and lost much of
        their empire.""",
        date=when(452, 4, end=(454,)), camera={"center": [14.5, 46.3], "zoom": 5.0},
        entities=[ent("Attila", "Q36724", role="turned back in 452, died 453"), ent("Hunnic Empire", "Q10295972", role="broke up after 454", show=True),
                  ent("Aquileia", "Q53216", role="razed"), ent("Battle of Nedao", "Q841211", role="c. 454, Huns lose their empire"),
                  ent("Aëtius", "Q185476", role="harried the invaders"), ent("Western Roman Empire", "Q42834", role="Italy", show=True)])
    on("aquileia", "attila-italy-route", "mincio", "nedao")
    st.state("attila-gaul", active=False)
    st.state("catalaunian-site", state=None)
    st.state("attila-italy-route", line=_line(ATTILA_ITALY))
    st.state("aquileia", state="destroyed")
    st.hide("aetius")
    st.hide("visigoths")
    st.put("huns", move="march", via=[PANNONIA_H] + ATTILA_ITALY[1:-1], at=offset(MINCIO, east=-8_000, north=6_000), state="ready", mlabel="Aquileia razed; met by Leo on the Mincio")
    conj()
    st.note(offset(NEDAO, east=-35_000, north=15_000), "Nedao c. 454: Hunnic rule collapses", "event")

    # 12 ── 455–476
    st.step("end-of-the-west", "The last emperor", "455 – 4 September 476", """
        In June 455 Vandal ships from Carthage took Rome and plundered it for two weeks; later they held Sicily,
        until Odoacer induced them to cede it. In Gaul and Hispania Euric of Toulouse took Mérida, then
        Tarraconensis, and by 476 held the land to the Loire and the Rhône. In 476 Odoacer, a soldier of the
        German federates, was proclaimed king after their request for land was refused by Orestes, who was killed at
        Piacenza. Odoacer took Ravenna and on 4 September deposed the boy emperor Romulus Augustulus; the Senate
        sent the Western regalia to Constantinople.""",
        date=when(455, 6, end=(476, 9, 4)), camera={"center": [3.5, 41.8], "zoom": 4.3},
        entities=[ent("Sack of Rome (455)", "Q1463832", role="Vandals, 2–16 June 455"), ent("Odoacer", "Q103333", role="king in Italy from 476"),
                  ent("Romulus Augustulus", "Q130601", role="last Western emperor, deposed 476"), ent("Vandal Kingdom", "Q10416611", role="held Africa and the islands", show=True),
                  ent("Visigothic Kingdom", "Q126936", role="Euric's expansion", show=True), ent("Kingdom of Italy (476–493)", "Q3755547", role="Odoacer's realm", show=True),
                  ent("Western Roman Empire", "Q42834", role="ended 476", show=True), ent("Kingdom of the Suebi", "Q1048918", role="Gallaecia", show=True)])
    on("piacenza", "vandal-rome-route", "odoacer-route", "visigoth-476", "ravenna", "rome")
    st.state("rome", state="captured", by="vandals", label="Rome (sacked by the Vandals, 455)")
    st.state("visigoth-476", active=True)
    st.state("vandal-rome-route", line=_sea(VANDAL_ROME))
    st.state("odoacer-route", line=_line(ODOACER))
    st.state("attila-italy-route", active=False)
    st.state("nedao", state=None)
    st.state("mincio", state=None)
    st.hide("huns")
    st.put("vandals", at=offset(CARTHAGE, east=-8_000, north=2_000), state="ready")
    st.put("suebi", at=offset(BRAGA, east=12_000, north=8_000))
    st.put("vandal-fleet", start=CARTHAGE, move="sail", via=VANDAL_ROME[1:-1], at=offset(OSTIA, east=-6_000, north=-4_000), mlabel="June 455")
    conj()
    st.put("orestes", at=offset(PIACENZA, east=-6_000, north=3_000), state="destroyed")
    st.put("odoacer", start=offset(PIACENZA, east=8_000, north=-2_000), move="march", via=ODOACER[1:-1], at=offset(RAVENNA, east=-6_000, north=6_000), mlabel="Ravenna, September 476")
    st.note(offset(PIACENZA, east=-25_000, north=30_000), "Orestes killed at Placentia", "death")

    # 13 ── 486–507
    st.step("franks", "Clovis and the Franks", "486–507", """
        The Salian Franks had held lands on the lower Rhine with Roman permission since 358, and under Chlodio about
        430 pushed to Tournai, Cambrai and the Somme. In 486 Clovis, who had succeeded his father Childeric in
        481, beat the Roman commander Syagrius at Soissons and ended the last Roman rump state in Gaul; Paris
        held out for years, then became his capital. In 507 he marched against the Visigoths of Toulouse and won at
        Vouillé, where king Alaric II fell. Visigothic power in Gaul north of the Pyrenees was over, apart from the
        Mediterranean coast.""",
        date=when(486, end=(507,)), camera={"center": [1.5, 47.2], "zoom": 5.3},
        entities=[ent("Clovis I", "Q82339", role="king of the Franks"), ent("Battle of Soissons", "Q39154", role="486"),
                  ent("Battle of Vouillé", "Q851504", role="507"), ent("Frankish kingdom", "Q146246", role="Francia", show=True),
                  ent("Franks", "Q43482", role="Salian and Ripuarian"), ent("Visigothic Kingdom", "Q126936", role="lost Gaul but not Septimania", show=True)])
    on("soissons", "vouille", "paris", "tournai", "franks-route", "franks-480", "toulouse")
    st.state("visigoth-476", area=VISIGOTH_476)
    st.state("franks-route", line=_line(FRANKS))
    st.state("franks-480", active=True)
    st.hide("vandal-fleet")
    st.hide("vandals")
    st.hide("suebi")
    st.hide("orestes")
    st.hide("odoacer")
    st.put("franks", start=TOURNAI, move="march", via=FRANKS[1:-1], at=offset(VOUILLE, east=-6_000, north=6_000), state="engaged", mlabel="Soissons 486; Vouillé 507")
    conj()
    st.put("visigoths", start=offset(TOULOUSE, east=0, north=4_000), move="march", via=[(0.9, 45.0)], at=offset(VOUILLE, east=6_000, north=-6_000), state="destroyed",
           mlabel="Alaric II killed")
    conj()
    st.state("franks-480", area=FRANKS_507)

    # 14 ── 489–493
    st.step("theodoric", "Theodoric takes Italy", "28 August 489 – March 493", """
        Born in Pannonia, Theodoric the Amal spent his boyhood as a hostage at Constantinople and returned to lead the
        Ostrogoths. With the emperor Zeno promising him Italy, he
        led them across the Julian Alps in 489 and beat Odoacer on the Isonzo on 28 August and at Verona on
        30 September, then again on the Adda on 11 August 490. Odoacer held out in Ravenna, under siege until
        5 March 493; ten days later Theodoric killed him at a shared meal and became master of Italy.""",
        date=when(489, 8, 28, end=(493, 3, 15)), camera={"center": [15.0, 45.2], "zoom": 4.9},
        entities=[ent("Theodoric the Great", "Q105105", role="king of the Ostrogoths"), ent("Odoacer", "Q103333", role="beaten, besieged, killed by Theodoric 493"),
                  ent("Battle of Verona (489)", "Q368842", role="30 September 489"), ent("Siege of Ravenna (490–493)", "Q354560", role="ended 5 March 493"),
                  ent("Ostrogoths", "Q103122", role="Theodoric's people"), ent("Kingdom of Italy (476–493)", "Q3755547", role="Odoacer's realm", show=True),
                  ent("Ostrogothic Kingdom", "Q583038", role="from 493", show=True)])
    on("verona", "milan", "pavia", "isonzo", "adda", "ostrogoth-route", "italy-front", "ravenna")
    st.state("franks-route", active=False)
    st.state("franks-480", active=False)
    st.state("odoacer-route", active=False)
    st.state("vandal-rome-route", active=False)
    st.state("ostrogoth-route", line=_line(OSTROGOTHS))
    st.state("italy-front", active=True)
    st.state("ravenna", state="contested", label="Ravenna (besieged 490–493)")
    st.hide("franks")
    st.hide("visigoths")
    st.put("ostrogoths", start=OSTROGOTHS[0], move="march", via=OSTROGOTHS[1:-1], at=offset(RAVENNA, east=-9_000, north=9_000), state="engaged",
           mlabel="Isonzo, Verona, Adda, Ravenna")
    conj()
    st.put("odoacer", start=offset(ISONZO, east=-8_000, north=0), move="retreat", via=[(12.3, 45.6)], at=offset(VERONA, east=6_000, north=-3_000), state="ready", mlabel="beaten, falls back")
    conj()

    # 15 ── 533–554
    st.step("justinian", "Justinian's reconquest", "533–554", """
        From Constantinople Justinian set out to win back the West. In 533, with much of the Vandal army and fleet
        away in Sardinia, Belisarius landed in Africa unopposed and advanced on Carthage; the Vandals lost at
        Ad Decimum on 13 September and again at Tricamarum on 15 December, and in 534 Gelimer surrendered, ending
        their kingdom. The Gothic War followed from 535: Belisarius took Sicily,
        Naples, Rome and in 540 Ravenna, then Totila's Gothic revival was beaten down by Narses. When it ended in 554
        Italy was devastated and some northern cities held out until 562, a victory for Constantinople that it
        could hardly afford.""",
        date=when(533, end=(554,)), camera={"center": [19.0, 39.0], "zoom": 4.2},
        entities=[ent("Justinian I", "Q41866", role="emperor"), ent("Belisarius", "Q174943", role="took Africa and Italy"),
                  ent("Narses", "Q294781", role="beat Totila"), ent("Vandalic War", "Q1136575", role="533–534"),
                  ent("Battle of Ad Decimum", "Q1127353", role="13 September 533"), ent("Battle of Tricamarum", "Q598261", role="15 December 533"),
                  ent("Gothic War (535–554)", "Q477973", role="Byzantine victory"), ent("Byzantine Empire", "Q12544", role="reconquered Africa and Italy", show=True),
                  ent("Vandal Kingdom", "Q10416611", role="ended 534", show=True), ent("Ostrogothic Kingdom", "Q583038", role="conquered by 554", show=True)])
    on("ad-decimum", "tricamarum", "byz-fleet-route", "belisarius-route", "constantinople")
    st.state("italy-front", active=False)
    st.state("ostrogoth-route", active=False)
    st.state("vandals-africa-435", active=False)
    st.state("vandal-africa", active=False)
    st.state("ravenna", state=None)
    st.state("byz-fleet-route", line=_sea(BYZ_FLEET))
    st.state("belisarius-route", line=_line(BELISARIUS))
    st.hide("odoacer")
    st.hide("ostrogoths")
    st.put("vandals", at=offset(CARTHAGE, east=-8_000, north=2_000), state="destroyed")
    st.put("byz-fleet", start=CONSTANTINOPLE, move="sail", via=BYZ_FLEET[1:-1], at=offset(AD_DECIMUM, east=-4_000, north=-6_000), mlabel="533: to Africa")
    conj()
    st.put("belisarius", start=SYRACUSE, move="march", via=BELISARIUS[1:-1], at=offset(RAVENNA, east=-8_000, north=-6_000), mlabel="535–540: Sicily to Ravenna")
    conj()
    st.note(offset(RAVENNA, east=-30_000, north=-40_000), "Ravenna falls, 540; Totila revives the war", "event")

    # 16 ── 568–569
    st.step("lombards", "The Lombards enter Italy", "Spring 568 – 569", """
        The Lombards had left the Elbe for the middle Danube, entered Roman Pannonia in 546–547 and with the Avars
        broke the Gepids in 567. Fearing their Avar allies, Alboin led them into Italy in spring 568 with their
        families and peoples who joined them, among them at least 20,000 Saxon warriors and their families.
        Cividale fell first, in 569, and Alboin made it a duchy for his nephew Gisulf. Vicenza, Verona and Brescia
        followed, then Milan in the summer of 569. The small Byzantine army could do almost nothing, and the exarch
        Longinus could defend only the coastal cities the fleet could supply.""",
        date=when(568, 4, end=(569,)), camera={"center": [13.8, 45.9], "zoom": 5.3},
        entities=[ent("Lombards", "Q130900", role="Alboin's people", show=True), ent("Alboin", "Q152877", role="king of the Lombards"),
                  ent("Gepids", "Q201706", role="broken in 567"), ent("Byzantine Empire", "Q12544", role="defended the coast", show=True)])
    on("cividale", "lombard-route", "lombards-569", "milan", "verona")
    st.state("byz-fleet-route", active=False)
    st.state("belisarius-route", active=False)
    st.state("ad-decimum", state=None)
    st.state("tricamarum", state=None)
    st.state("lombard-route", line=_line(LOMBARDS))
    st.state("lombards-569", active=True)
    st.hide("byz-fleet")
    st.hide("belisarius")
    st.hide("vandals")
    st.put("lombards", start=LOMBARDS[0], move="migrate", via=LOMBARDS[1:-1], at=offset(MILAN, east=-5_000, north=5_000), mlabel="Pannonia to Milan, 568–569")
    conj()

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, name: str | None = None, qid: str | None = None, side: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "active": False, **extra}
        if side:
            f["side"] = side
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "site", "label": label, "at": list(at), "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "migration", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("constantinople", CONSTANTINOPLE, "Constantinople", "Constantinople", "Q16869", "romans"),
        city("durostorum", DUROSTORUM, "Durostorum"),
        city("marcianopolis", MARCIANOPOLIS, "Marcianopolis"),
        city("aquileia", AQUILEIA, "Aquileia", "Aquileia", "Q53216"),
        city("milan", MILAN, "Milan"),
        city("verona", VERONA, "Verona"),
        city("pavia", PAVIA, "Ticinum (Pavia)"),
        city("ravenna", RAVENNA, "Ravenna", "Ravenna", "Q13364"),
        city("rome", ROME, "Rome", "Rome", "Q220"),
        city("piacenza", PIACENZA, "Placentia (Piacenza)"),
        city("consentia", CONSENTIA, "Consentia"),
        city("toulouse", TOULOUSE, "Toulouse"),
        city("narbonne", NARBONNE, "Narbonne"),
        city("seville", SEVILLA, "Seville"),
        city("merida", MERIDA, "Mérida"),
        city("braga", BRAGA, "Bracara (Braga)"),
        city("mainz", MAINZ, "Rhine crossing (site conjectural)", conjectural=True),
        city("hippo", HIPPO, "Hippo Regius", "Hippo Regius", "Q858024"),
        city("carthage", CARTHAGE, "Carthage", "Carthage", "Q6343"),
        city("geneva", GENEVA, "Geneva"),
        city("metz", METZ, "Metz"),
        city("strasbourg", STRASBOURG, "Strasbourg"),
        city("reims", REIMS, "Reims"),
        city("troyes", TROYES, "Troyes"),
        city("orleans", ORLEANS, "Orléans"),
        city("paris", PARIS, "Paris"),
        city("tournai", TOURNAI, "Tournai"),
        city("cividale", CIVIDALE, "Forum Iulii (Cividale)"),
        site("adrianople-site", ADRIANOPLE, "Adrianople, 378", "Battle of Adrianople", "Q192473"),
        site("willows", WILLOWS, "The Willows, 377 (site uncertain)", "Battle of the Willows", "Q2154977", conjectural=True),
        site("pollentia", POLLENTIA, "Pollentia, 402", "Battle of Pollentia", "Q762717"),
        site("rhine-crossing", MAINZ, "Rhine, 31 December 406 (place unknown)", "Crossing of the Rhine", "Q684915", conjectural=True),
        site("catalaunian-site", CATALAUNIAN, "Catalaunian Plains, 451", "Battle of the Catalaunian Plains", "Q139808", conjectural=True),
        site("mincio", MINCIO, "Attila meets Leo I, 452", conjectural=True),
        site("nedao", NEDAO, "Nedao, c. 454 (site uncertain)", "Battle of Nedao", "Q841211", conjectural=True),
        site("soissons", SOISSONS, "Soissons, 486", "Battle of Soissons", "Q39154"),
        site("vouille", VOUILLE, "Vouillé, 507", "Battle of Vouillé", "Q851504"),
        site("isonzo", ISONZO, "Isonzo, 28 August 489 (site conjectural)", conjectural=True),
        site("adda", CASSANO, "Adda, 11 August 490 (site conjectural)", conjectural=True),
        site("ad-decimum", AD_DECIMUM, "Ad Decimum, 533", "Battle of Ad Decimum", "Q1127353"),
        site("tricamarum", TRICAMARUM, "Tricamarum, 533", "Battle of Tricamarum", "Q598261"),
        region("moesia-382", "extent", "Gothic federate lands, 382", "goths", MOESIA_382),
        region("vandals-spain-409", "extent", "Vandals and Alans in Hispania, 409", "vandals", VANDAL_SPAIN_409),
        region("suebi-gallaecia", "extent", "Suebi in Gallaecia", "suebi", GALLAECIA),
        region("aquitaine-418", "extent", "Visigothic Aquitaine, 418", "visigoths", AQUITAINE_418),
        region("visigoth-476", "extent", "Visigothic gains by 476", "visigoths", VISIGOTH_476),
        region("vandals-africa-435", "extent", "Vandal Africa, 435–439", "vandals", AFRICA_435),
        region("sapaudia-443", "extent", "Sapaudia, 443", "burgundians", SAPAUDIA),
        region("anglo-saxon-lands", "spread", "Kent, Sussex, Essex and Wessex, as Bede tells it", "anglosaxons", KENT_WESSEX),
        region("franks-480", "extent", "Frankish lands, 480 and 507", "franks", FRANKS_480),
        region("italy-front", "front", "Italy contested, 489–493", "ostrogoths", ITALY_FRONT),
        region("lombards-569", "extent", "Lombard conquests, 569", "lombards", LOMBARD_569),
        march("huns-route", "Huns into the Pontic steppe", "huns", _line(H_STEPPE)),
        march("goths-route", "Goths to the Danube and Adrianople", "goths", _line(G_DANUBE)),
        march("alaric-402", "Alaric's first invasion of Italy, 402", "goths", _line(ALARIC_402), kind="campaign"),
        march("alaric-410", "Alaric to Rome, 408–410", "visigoths", _line(ALARIC_408), kind="campaign"),
        march("visigoth-route", "Visigoths to Toulouse, 411–413", "visigoths", _line(ALARIC_411, V_GAUL)),
        march("visigoth-hispania", "Visigoths in Hispania, 415–418", "visigoths", _line(V_HISPANIA), kind="campaign"),
        march("vandal-route", "Vandals, Alans and Suebi, 406–409", "vandals", _line(VANDAL_RHINE, VANDAL_SPAIN)),
        march("suebi-route", "Suebi to Gallaecia, 409", "suebi", _line(SUEBI)),
        march("vandal-africa", "Vandals to Africa, 429–439", "vandals", _line(VANDAL_AFRICA, VANDAL_CARTHAGE)),
        march("vandal-rome-route", "Vandal fleet to Rome, 455", "vandals", _sea(VANDAL_ROME), kind="voyage"),
        march("burgundian-route", "Burgundians to Sapaudia, 443", "burgundians", _line(BURGUNDIAN)),
        march("saxon-route", "Angles, Saxons and Jutes", "anglosaxons", _sea(SAXON), kind="voyage"),
        march("attila-gaul", "Attila in Gaul, 451", "huns", _line(ATTILA_GAUL), kind="campaign"),
        march("attila-italy-route", "Attila in Italy, 452", "huns", _line(ATTILA_ITALY), kind="campaign"),
        march("odoacer-route", "Odoacer to Ravenna, 476", "odoacer", _line(ODOACER), kind="campaign"),
        march("franks-route", "Clovis, 486–507", "franks", _line(FRANKS), kind="campaign"),
        march("ostrogoth-route", "Theodoric into Italy, 489–490", "ostrogoths", _line(OSTROGOTHS)),
        march("byz-fleet-route", "Belisarius' fleet to Africa, 533", "byzantines", _sea(BYZ_FLEET), kind="voyage"),
        march("belisarius-route", "Belisarius in Italy, 535–540", "byzantines", _line(BELISARIUS), kind="campaign"),
        march("lombard-route", "Lombards into Italy, 568–569", "lombards", _line(LOMBARDS)),
    ]

    return st.doc(
        schema=3,
        slug="migration-period",
        kind="migration",
        entity={"name": "Migration Period", "wikidata": "Q131192"},
        title="The Migration Period, 375–568",
        date_label="375–568",
        year=375,
        period={"start": {"year": 375}, "end": {"year": 569}},
        camera={"center": [14.0, 45.0], "zoom": 3.9},
        intro=(
            "The Migration Period is the age, conventionally from about 375 to 568, when groups from war bands of a few "
            "thousand to whole tribal peoples moved across Europe and the Western Roman Empire gave way to kingdoms ruled by their leaders. It opens with the Huns, who drove the "
            "Goths onto the Danube in 376, and closes with the Lombards entering Italy in 568. In between the Goths broke a "
            "Roman army at Adrianople and sacked Rome; Vandals, Alans and Suebi crossed the Rhine and reached Africa; "
            "Burgundians, Franks, Angles and Saxons took lands from Gaul to Britain; Attila was stopped in Gaul and Italy; "
            "and in 476 the last Western emperor was deposed. This map follows each people's route in sixteen steps and "
            "shades the lands they settled."
        ),
        outcome=("The Western Empire gave way to Visigothic, Vandal, Suebic, Burgundian, Frankish and Ostrogothic kingdoms. "
                 "Justinian's wars destroyed the Vandal and Ostrogothic kingdoms in 533–554, but in 568 the Lombards entered "
                 "Italy and by 569 held Cividale, Verona and Milan."),
        uncertainty=(
            "Every route and shaded area is a reconstruction through towns and rivers the sources name; none traces a road. "
            "The Rhine crossing is traditionally dated 31 December 406; Michael Kulikowski argues for 405, a dating Anthony "
            "Birley challenged, and another account spreads it over 407–409. A frozen Rhine is Edward Gibbon's surmise. The "
            "crossing coalition is put at up to 200,000 people in one account and at 200,000–400,000, some 50,000 of them "
            "warriors, in another. At Adrianople Peter Heather puts Valens' army at 15,000 and its dead at 10,000–15,000, "
            "Williams and Friel give 20,000 dead, and another estimate up to 26,000 lost of 40,000. Unattributed modern "
            "estimates put Theodoric's Ostrogoths at 100,000–200,000, the Lombards of 568 at about 150,000 and the "
            "Anglo-Saxon migrants at 20,000–200,000. The Vandals held Sicily from 468 to 476 in one account, from 469 to "
            "477 (Lilybaeum until 491) in another. Belisarius' landing is placed at Caputvada, or 16 km from Carthage. The "
            "Catalaunian Plains are counted a strategic victory for Aetius' allies, or inconclusive; Sidonius Apollinaris "
            "reports Burgundians on the Hun side too. The crossing's place, the Willows, the Isonzo, the Adda and Nedao are uncertain; "
            "the Catalaunian Plains are usually placed near Châlons, but the battle is also called the Battle of Troyes."
        ),
        legend=[
            {"swatch": "#475569", "label": "Roman Empire, East and West", "style": "dot"},
            {"swatch": "#ca8a04", "label": "Goths and Visigoths", "style": "line"},
            {"swatch": "#0ea5e9", "label": "Vandals, Alans and Suebi", "style": "line"},
            {"swatch": "#b91c1c", "label": "Huns", "style": "line"},
            {"swatch": "#16a34a", "label": "Franks and Burgundians", "style": "line"},
            {"swatch": "#7c3aed", "label": "Ostrogoths and Lombards", "style": "line"},
            {"swatch": "#0f766e", "label": "Odoacer", "style": "line"},
        ],
        sources=[
            {"title": "Migration Period — Wikipedia", "url": "https://en.wikipedia.org/wiki/Migration_Period", "kind": "web"},
            {"title": "Gothic War (376–382) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Gothic_War_(376%E2%80%93382)", "kind": "web"},
            {"title": "Vandals — Wikipedia", "url": "https://en.wikipedia.org/wiki/Vandals", "kind": "web"},
            {"title": "Visigothic Kingdom — Wikipedia", "url": "https://en.wikipedia.org/wiki/Visigothic_Kingdom", "kind": "web"},
            {"title": "Attila — Wikipedia", "url": "https://en.wikipedia.org/wiki/Attila", "kind": "web"},
            {"title": "Odoacer — Wikipedia", "url": "https://en.wikipedia.org/wiki/Odoacer", "kind": "web"},
            {"title": "Lombards — Wikipedia", "url": "https://en.wikipedia.org/wiki/Lombards", "kind": "web"},
            {"title": "Huns — Wikipedia", "url": "https://en.wikipedia.org/wiki/Huns", "kind": "web"},
            {"title": "Alaric I — Wikipedia", "url": "https://en.wikipedia.org/wiki/Alaric_I", "kind": "web"},
            {"title": "Crossing of the Rhine — Wikipedia", "url": "https://en.wikipedia.org/wiki/Crossing_of_the_Rhine", "kind": "web"},
            {"title": "Kingdom of the Burgundians — Wikipedia", "url": "https://en.wikipedia.org/wiki/Kingdom_of_the_Burgundians", "kind": "web"},
            {"title": "Anglo-Saxon settlement of Britain — Wikipedia", "url": "https://en.wikipedia.org/wiki/Anglo-Saxon_settlement_of_Britain", "kind": "web"},
            {"title": "Clovis I — Wikipedia", "url": "https://en.wikipedia.org/wiki/Clovis_I", "kind": "web"},
            {"title": "Theodoric the Great — Wikipedia", "url": "https://en.wikipedia.org/wiki/Theodoric_the_Great", "kind": "web"},
            {"title": "Battle of Verona (489) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Verona_(489)", "kind": "web"},
            {"title": "Battle of Ad Decimum — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Ad_Decimum", "kind": "web"},
            {"title": "Gothic War (535–554) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Gothic_War_(535%E2%80%93554)", "kind": "web"},
        ],
        sides=[
            {"id": "romans", "name": "Roman Empire", "color": "#475569", "polity": {"name": "Roman Empire", "wikidata": "Q2277"}},
            {"id": "byzantines", "name": "Eastern Roman Empire", "color": "#334155", "polity": {"name": "Byzantine Empire", "wikidata": "Q12544"},
             "commanders": [{"name": "Belisarius", "wikidata": "Q174943", "role": "general"}]},
            {"id": "huns", "name": "Huns", "color": "#b91c1c", "polity": {"name": "Hunnic Empire", "wikidata": "Q10295972"},
             "commanders": [{"name": "Attila", "wikidata": "Q36724", "role": "king of the Huns"}]},
            {"id": "goths", "name": "Goths", "color": "#ca8a04", "polity": {"name": "Goths", "wikidata": "Q42193"},
             "commanders": [{"name": "Fritigern", "wikidata": "Q159712", "role": "Therving leader"}]},
            {"id": "visigoths", "name": "Visigoths", "color": "#a16207", "polity": {"name": "Visigothic Kingdom", "wikidata": "Q126936"},
             "commanders": [{"name": "Alaric I", "wikidata": "Q102371", "role": "king, 395–410"}]},
            {"id": "vandals", "name": "Vandals and Alans", "color": "#0ea5e9", "polity": {"name": "Vandal Kingdom", "wikidata": "Q10416611"},
             "commanders": [{"name": "Gaiseric", "wikidata": "Q152127", "role": "king from 428"}]},
            {"id": "suebi", "name": "Suebi", "color": "#0891b2", "polity": {"name": "Kingdom of the Suebi", "wikidata": "Q1048918"}},
            {"id": "burgundians", "name": "Burgundians", "color": "#15803d", "polity": {"name": "Kingdom of the Burgundians", "wikidata": "Q13590051"}},
            {"id": "anglosaxons", "name": "Angles, Saxons and Jutes", "color": "#be185d"},
            {"id": "franks", "name": "Franks", "color": "#16a34a", "polity": {"name": "Frankish kingdom", "wikidata": "Q146246"},
             "commanders": [{"name": "Clovis I", "wikidata": "Q82339", "role": "king of the Franks"}]},
            {"id": "ostrogoths", "name": "Ostrogoths", "color": "#7c3aed", "polity": {"name": "Ostrogothic Kingdom", "wikidata": "Q583038"},
             "commanders": [{"name": "Theodoric the Great", "wikidata": "Q105105", "role": "king"}]},
            {"id": "odoacer", "name": "Odoacer's Italy", "color": "#0f766e", "polity": {"name": "Kingdom of Italy (476–493)", "wikidata": "Q3755547"},
             "commanders": [{"name": "Odoacer", "wikidata": "Q103333", "role": "king in Italy, 476–493"}]},
            {"id": "lombards", "name": "Lombards", "color": "#c026d3", "polity": {"name": "Lombards", "wikidata": "Q130900"},
             "commanders": [{"name": "Alboin", "wikidata": "Q152877", "role": "king"}]},
        ],
        units=[
            {"id": "huns", "side": "huns", "kind": "army", "label": "The Huns"},
            {"id": "goths", "side": "goths", "kind": "group", "label": "Thervings and Greuthungi"},
            {"id": "valens", "side": "romans", "kind": "army", "label": "Valens' army"},
            {"id": "alaric", "side": "visigoths", "kind": "army", "label": "Alaric's Goths"},
            {"id": "vandals", "side": "vandals", "kind": "group", "label": "Vandals"},
            {"id": "suebi", "side": "suebi", "kind": "group", "label": "Suebi"},
            {"id": "alans", "side": "vandals", "kind": "group", "label": "Alans"},
            {"id": "burgundians", "side": "burgundians", "kind": "group", "label": "Burgundians"},
            {"id": "anglosaxons", "side": "anglosaxons", "kind": "fleet", "label": "Angles, Saxons, Jutes"},
            {"id": "aetius", "side": "romans", "kind": "army", "label": "Aetius' Romans and allies"},
            {"id": "visigoths", "side": "visigoths", "kind": "army", "label": "Visigoths of Toulouse"},
            {"id": "vandal-fleet", "side": "vandals", "kind": "fleet", "label": "Vandal fleet"},
            {"id": "orestes", "side": "romans", "kind": "army", "label": "Orestes' army"},
            {"id": "odoacer", "side": "odoacer", "kind": "army", "label": "Odoacer's army"},
            {"id": "franks", "side": "franks", "kind": "army", "label": "Clovis' Franks"},
            {"id": "ostrogoths", "side": "ostrogoths", "kind": "army", "label": "Theodoric's Ostrogoths"},
            {"id": "byz-fleet", "side": "byzantines", "kind": "fleet", "label": "Byzantine fleet"},
            {"id": "belisarius", "side": "byzantines", "kind": "army", "label": "Belisarius' army"},
            {"id": "lombards", "side": "lombards", "kind": "group", "label": "Lombards"},
        ],
        features=features,
    )
