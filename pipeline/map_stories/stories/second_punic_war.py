"""The Second Punic War, 218–201 BC — map story builder (schema 3, war; the map layer of the Punic Wars chronicle).

The reference example for `war`-kind stories: whole-war scale, dated steps,
campaign routes that grow step by step, point `army` units, region areas for
what changed hands, and the two polities linked with `show=True` so the player
draws their own OpenHistoricalMap outlines for each step's year.

Anchors: battle sites from each battle's Wikidata P625 (Cannae and Zama from
the existing battle stories, so the war and battle maps agree); towns from the
ancient-name article's P625 via `research`, else `places` (OSM). The Upper
Baetis and Great Plains P625 are wrong on Wikidata (Cádiz; Utica) and are
replaced by conjectural points. Facts from the Wikipedia articles "Second
Punic War", "Hannibal's crossing of the Alps", "Battle of the Rhône Crossing",
"Battle of the Metaurus", "Battle of Zama", "Battle of New Carthage" and
"Battle of Ilipa", read through `research`. Routes and regions are
reconstructions (`conjectural`).
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
# Iberia
NEW_CARTHAGE = (-0.98333, 37.6)        # Carthago Nova P625
SAGUNTUM = (-0.27833, 39.68)           # Sagunto P625
DERTOSA = (0.52111, 40.8125)           # Tortosa P625 (the Ebro crossing)
DERTOSA_BATTLE = (0.51667, 40.8)       # Battle of Dertosa P625
TARRACO = (1.25523, 41.11648)          # Tarraco P625
BARCINO = (2.17707, 41.38258)          # Barcelona (OSM)
GERUNDA = (2.81667, 41.98333)          # Girona P625
EMPORIAE = (3.12056, 42.13472)         # Empúries P625
ILLIBERIS = (2.97000, 42.60172)        # Elne (OSM); unlabelled vertex
CASTULO = (-3.62386, 38.03618)         # Castulo P625
BAECULA = (-3.1, 38.01667)             # Battle of Baecula P625
ILIPA = (-5.93633, 37.54883)           # Battle of Ilipa P625
ILIPA_TOWN = (-5.97833, 37.51833)      # Ilipa P625
GADES = (-6.2975, 36.535)              # Cádiz P625
# Gaul and the Alps
NARBO = (3.00419, 43.18378)            # vertex
RHONE_X = (4.80972, 44.13833)          # Battle of the Rhône Crossing P625
RHONE_MOUTH = (4.83, 43.40)            # conjectural landing at the eastern mouth
MASSALIA = (5.36989, 43.29635)         # Massalia P625
ISLAND = (4.87, 44.98)                 # "the Island" at the Isère confluence (conjectural)
EMBRUN = (6.49582, 44.56418)           # vertex
TRAVERSETTE = (7.06635, 44.71089)      # Col de la Traversette (OSM)
TAURINI = (7.67611, 45.07917)          # Turin P625
# Italy
TICINUS = (8.86667, 45.25)             # Battle of Ticinus P625
TREBIA = (9.5675, 44.9875)             # Battle of the Trebia P625
PLACENTIA = (9.69475, 45.05348)        # Piacenza (OSM); vertex
MUTINA = (10.92557, 44.64589)          # Modena (OSM)
MILAN = (9.18963, 45.46419)            # Insubria; vertex
ARRETIUM = (11.87806, 43.46306)        # Arezzo P625
TRASIMENE = (12.085, 43.1975)          # Battle of Lake Trasimene P625
ARIMINUM = (12.56833, 44.05944)        # Rimini P625
SENA = (13.21833, 43.71306)            # Senigallia P625
METAURUS = (13.01451, 43.78237)        # Battle of the Metaurus P625
ROME = (12.48293, 41.89332)
CAPUA = (14.25, 41.08333)              # Siege of Capua P625 (ancient Capua)
ARPI = (15.61128, 41.55303)            # Arpi P625
HERDONIA = (15.63333, 41.31667)        # Ordona P625
CANUSIUM = (16.06667, 41.21667)        # Canosa P625
CANNAE = (16.143275, 41.307738)        # battle-of-cannae story centre
TARENTUM = (17.24306, 40.47111)        # Taranto P625
GRUMENTUM = (15.90611, 40.28389)       # Grumentum P625
CROTON = (17.12720, 39.08062)          # Crotone (OSM)
LOCRI = (16.23677, 38.20779)           # Epizephyrian Locris P625
PISAE = (10.4, 43.71667)               # Pisa P625
GENUA = (8.93386, 44.40726)            # Genoa (OSM)
# Sicily and Africa
LILYBAEUM = (12.43417, 37.79806)       # Marsala P625; unlabelled vertex
SYRACUSE = (15.28333, 37.08333)        # Siege of Syracuse P625
AGRIGENTUM = (13.57465, 37.3123)       # Agrigento P625
CARTHAGE = (10.32645, 36.84392)        # Ancient Carthage P625
UTICA = (10.06226, 37.05653)           # Utica P625
CAPE_FARINA = (10.2788, 37.1799)       # Cape Farina P625
GREAT_PLAINS = (9.0, 36.6)             # conjectural: by the Bagradas (Wikidata P625 is Utica's)
CIRTA = (6.61194, 36.3675)             # Cirta P625
LEPTIS_MINOR = (10.89722, 35.66667)    # Leptis Parva P625
HADRUMETUM = (10.63889, 35.82444)      # Hadrumetum P625
ZAMA = (9.44917, 36.29889)             # Battle of Zama P625 = battle-of-zama story anchor

# ── campaign lines: waypoints in marching order ─────────────────────────────
H_IBERIA = [NEW_CARTHAGE, (-0.75, 38.2), (-0.55, 38.95), SAGUNTUM, (0.05, 40.25), DERTOSA, TARRACO, BARCINO, GERUNDA,
            EMPORIAE, (2.86, 42.46), ILLIBERIS]
H_GAUL = [ILLIBERIS, NARBO, (3.6, 43.5), (4.36, 43.84), RHONE_X]
H_ALPS = [RHONE_X, (4.75, 44.55), ISLAND, (5.37, 44.75), (5.75, 44.5), (6.08, 44.56), EMBRUN, (6.64939, 44.65978),
          (6.92791, 44.79406), TRAVERSETTE, (7.1197, 44.70306), (7.49, 44.64), TAURINI]
H_PO = [TAURINI, (8.3, 45.2), TICINUS, (9.3, 45.1), TREBIA]
H_ETRURIA = [TREBIA, (10.1, 44.75), (10.6, 44.45), (10.95, 43.95), (11.3, 43.75), (11.75, 43.55), (11.98506, 43.2753), TRASIMENE]
H_APULIA = [TRASIMENE, (12.70348, 42.95597), (13.2, 43.05), (13.71822, 43.16159), (14.2, 42.45), (14.75, 42.0), (15.3, 41.7), ARPI]
H_CANNAE = [ARPI, (15.9, 41.42), CANNAE]

FLEET_218 = [PISAE, (9.7, 43.9), (8.6, 43.85), (7.5, 43.6), (6.5, 43.05), (5.6, 43.1), MASSALIA, RHONE_MOUTH]
FLEET_IBERIA = [RHONE_MOUTH, (4.4, 43.2), (3.6, 42.9), (3.4, 42.35), EMPORIAE]

S_COAST = [TARRACO, DERTOSA, SAGUNTUM, (-0.42, 39.3), (-0.6, 38.75), (-0.85, 38.2), NEW_CARTHAGE]
S_BAECULA = [NEW_CARTHAGE, (-2.0, 37.9), (-2.8, 38.0), BAECULA]
S_ILIPA = [BAECULA, (-4.0, 37.9), (-4.78, 37.88), ILIPA]

HASDRUBAL = [BAECULA, (-3.2, 39.2), (-2.6, 40.6), (-2.0, 41.8), (-1.6, 42.8), (-1.32, 43.01), (-0.5, 43.6), (1.4, 44.0),
             (3.0, 44.4), (4.75, 44.8), (5.7, 45.1), (6.6, 45.3), (7.3, 45.1), TAURINI, (8.7, 45.15), PLACENTIA,
             (10.9, 44.7), (11.8, 44.35), ARIMINUM, METAURUS]
NERO = [GRUMENTUM, (15.8, 40.9), (15.55, 41.45), (14.95, 41.95), (14.3, 42.35), (13.8, 42.9), (13.5, 43.4), SENA]
MAGO = [NEW_CARTHAGE, (-0.3, 37.75), (1.0, 38.4), (2.0, 38.9), (2.0, 39.3), (3.5, 40.6), (5.5, 42.4), (7.6, 43.5), GENUA]
SCIPIO_AFRICA = [LILYBAEUM, (11.6, 37.55), CAPE_FARINA, (10.15, 37.1), UTICA]
H_RECALL = [CROTON, (16.9, 38.6), (16.3, 37.85), (15.4, 36.6), (13.5, 36.3), (12.3, 36.1), (11.3, 35.75), LEPTIS_MINOR]
H_ZAMA = [LEPTIS_MINOR, HADRUMETUM, (10.0, 36.05), ZAMA]



CHRONICLE = "punic-wars-carthage-against-rome-c-264146-bce"
CHRONICLE_ENTRIES = {
    "war-declared": 33, "ebro-pyrenees": 36, "rhone": 35, "alps": 37, "trebia": 39,
    "trasimene": 41, "fabius": 42, "cannae": 44, "defections": 45, "scipios-in-iberia": 49,
    "capua": 56, "new-carthage": 60, "metaurus": 64, "ilipa": 66, "africa": 69, "zama": 74,
}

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


def _hull(*pts, km: float = 35) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── regions (schematic hulls around towns the sources name) ─────────────────
BARCID_218 = _hull(GADES, ILIPA_TOWN, CASTULO, BAECULA, (0.45, 40.72), SAGUNTUM, NEW_CARTHAGE, km=40)
BARCID_212 = _hull(GADES, ILIPA_TOWN, CASTULO, BAECULA, (-1.0, 39.3), NEW_CARTHAGE, km=40)
BARCID_209 = _hull(GADES, ILIPA_TOWN, CASTULO, BAECULA, km=45)
BARCID_207 = _hull(GADES, ILIPA_TOWN, (-4.78, 37.88), km=45)
EBRO_218 = _hull(EMPORIAE, GERUNDA, TARRACO, (0.6, 40.88), (1.0, 41.6), (2.0, 42.2), km=30)
# the coastal strip Scipio held after 209, built as capsules along the coast so it does not swallow the sea
EBRO_209 = merge_rings(EBRO_218, _hull((0.6, 40.88), DERTOSA, SAGUNTUM, km=30), _hull(SAGUNTUM, (-0.42, 39.3), (-0.6, 38.75), km=30),
                       _hull((-0.6, 38.75), (-0.85, 38.2), NEW_CARTHAGE, km=30))
IBERIA_206 = merge_rings(EBRO_209, _hull(NEW_CARTHAGE, BAECULA, CASTULO, km=40), BARCID_209)
GAULS_218 = _hull(TICINUS, MILAN, (10.8, 45.25), (11.9, 45.0), MUTINA, TREBIA, km=30)
SOUTH_215 = _hull(CAPUA, ARPI, TARENTUM, CROTON, LOCRI, (16.0, 38.7), km=25)
SOUTH_209 = _hull((15.6, 40.9), (16.6, 40.4), CROTON, LOCRI, (16.0, 38.7), km=25)
BRUTTIUM = _hull((16.1, 39.6), (16.6, 39.55), CROTON, LOCRI, (16.0, 38.7), km=20)

ROMAN_REPUBLIC = ("Roman Republic", "Q17167")
CARTHAGE_STATE = ("Ancient Carthage", "Q2429397")


def polities(rome_role: str | None = None, carthage_role: str | None = None) -> list[dict]:
    return [ent(*ROMAN_REPUBLIC, role=rome_role, show=True), ent(*CARTHAGE_STATE, role=carthage_role, show=True)]


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    # 1 ── spring 218
    st.step("war-declared", "Saguntum and the Ebro", "Spring 218 BC", """
        Stripped of Sicily, Sardinia and Corsica after the first war, Carthage rebuilt its strength in Iberia.
        Hamilcar Barca, then his son-in-law Hasdrubal and from 221 BC his son Hannibal governed an almost
        royal domain in the south and east, rich in silver and soldiers, from the new harbour city of New
        Carthage. A treaty of 226 BC had made the Ebro the northern limit of Carthaginian power, but Rome
        later took up the cause of Saguntum, well to the south of the river. Hannibal besieged the town in
        219 and took it after eight months. A Roman embassy led by Quintus Fabius Maximus put its demands
        to the Carthaginian senate and was refused, and in the spring of 218 Rome declared war.""",
        date=when(-218, 3, end=(-218, 5)), camera={"center": [5.0, 39.5], "zoom": 4.3},
        entities=polities("declared war, spring 218", "Barcid domain in Iberia")
        + [ent("Hannibal", "Q36456", role="commander in Iberia from 221"), ent("Siege of Saguntum", "Q815210", role="219 BC, eight months"),
           ent("Ebro Treaty", "Q188322", role="226 BC: the Ebro as boundary"), ent("Quintus Fabius Maximus", "Q274545", role="led the embassy to Carthage"),
           ent("New Carthage", "Q2727884", role="Barcid capital in Iberia")])
    for fid in ("barcid-iberia", "new-carthage", "gades", "massalia", "rome", "carthage"):
        st.state(fid, active=True)
    st.state("saguntum", active=True, state="destroyed")
    st.put("hannibal", at=offset(NEW_CARTHAGE, east=0, north=18_000))
    st.put("sempronius", at=offset(LILYBAEUM, east=25_000, north=-5_000))
    st.note(offset(SAGUNTUM, east=60_000, north=10_000), "Saguntum taken after an eight-month siege, 219", "capture")

    # 2 ── May–August 218
    st.step("ebro-pyrenees", "Across the Ebro to the Pyrenees", "May–August 218 BC", """
        Hannibal wintered at New Carthage and marched north in May or June with troops from Africa and Iberia,
        leaving his brother Hasdrubal to hold the peninsula. At the Ebro he divided his army into three
        columns, which crossed at different points and forced their way through the tribes between the river
        and the Pyrenees, storming their towns; his own column, with the cavalry, the baggage and the war
        chest, followed the coast by Tarraco and Emporiae. The two months of fighting cost about 13,000 men.
        He left an officer named Hanno with 10,000 foot and 1,000 horse to hold the new ground, sent as many
        men home again, and went on with some 50,000 infantry and 9,000 cavalry.""",
        date=when(-218, 5, end=(-218, 8)), camera={"center": [1.0, 40.2], "zoom": 5.6},
        entities=polities() + [ent("Hannibal's crossing of the Alps", "Q1337302", role="the march, 218 BC"),
                               ent("Hasdrubal Barca", "Q311702", role="left to hold Iberia"),
                               ent("Tarraco", "Q1501940", role="on the coastal column's road"), ent("Empúries", "Q1229367", role="Emporiae")])
    st.state("hannibal-march", active=True, line=_line(H_IBERIA))
    st.put("hannibal", move="march", via=H_IBERIA[1:-1], at=offset(ILLIBERIS, east=-8_000, north=5_000), mlabel="three columns over the Ebro")
    st.put("hasdrubal", at=offset(NEW_CARTHAGE, east=-15_000, north=10_000))
    st.hide("sempronius")
    st.note(offset(TARRACO, east=20_000, north=55_000), "Hanno left with 11,000 men north of the Ebro", "event")

    # 3 ── September 218
    st.step("rhone", "The Rhône crossing", "September 218 BC", """
        Beyond the Pyrenees Hannibal kept inland, clear of Rome's allies on the coast, and reached the Rhône
        about four days' march from the sea. Gauls of the Volcae gathered on the far bank to stop him. He
        sent Hanno, son of Bomilcar, upstream to cross out of sight and come down behind them, and when the
        main army began to cross, Hanno fell on the Gauls' rear and routed them. Meanwhile the consul
        Publius Cornelius Scipio, bound for Iberia, had shipped his army from Pisae and landed at the mouth
        of the Rhône near Massalia, believing Hannibal still far away. His scouting horsemen met and beat 500
        Numidian riders, but when the consul marched up the river the Carthaginian camp was empty.""",
        date=when(-218, 9), camera={"center": [4.2, 43.6], "zoom": 6.4},
        entities=polities() + [ent("Battle of the Rhône Crossing", "Q870783", role="Volcae routed"),
                               ent("Hanno, son of Bomilcar", "Q2525841", role="crossed upstream"),
                               ent("Publius Cornelius Scipio", "Q3293507", role="consul, 218"), ent("Massalia", "Q2566850", role="Greek city allied to Rome")])
    st.state("hannibal-march", line=_line(H_IBERIA, H_GAUL))
    st.state("rhone-crossing", active=True, state="contested")
    st.state("fleet-218", active=True, line=_sea(FLEET_218))
    st.put("hannibal", move="march", via=H_GAUL[1:-1], at=offset(RHONE_X, east=8_000, north=4_000))
    conj()
    st.put("roman-fleet", start=offset(PISAE, east=-12_000, north=-6_000), move="sail", via=FLEET_218[1:-1],
           at=offset(RHONE_MOUTH, east=4_000, north=-12_000), mlabel="from Pisae")
    st.put("consul-218", at=offset(RHONE_MOUTH, east=6_000, north=8_000))
    st.hide("hasdrubal")
    st.note(offset(RHONE_X, east=20_000, north=-40_000), "Numidian scouts beaten by Roman horse", "clash")

    # 4 ── October–November 218
    st.step("alps", "Over the Alps", "Autumn 218 BC", """
        Hannibal would not fight the consul. He turned north up the Rhône to a district the sources call
        the Island, where he settled a quarrel between two rival chiefs in favour of the elder, Brancus, and
        was given supplies for the mountains. He reached the foot of the Alps by late autumn, and the crossing
        took fifteen days of cold, hunger and ambush by the mountain peoples. On the descent a landslide had
        carried away the track, and the troops rebuilt it before the horses, the mules and at last the
        starving elephants could pass. He came down into Italy in November with about 20,000 infantry and
        6,000 cavalry. Scipio sent most of his army on to Iberia under his brother Gnaeus and sailed back to
        meet the invader in Italy.""",
        date=when(-218, 10, end=(-218, 11)), camera={"center": [5.3, 43.9], "zoom": 5.5},
        entities=polities() + [ent("Hannibal's crossing of the Alps", "Q1337302", role="fifteen days over the mountains"),
                               ent("Gnaeus Cornelius Scipio Calvus", "Q316475", role="led the army on to Iberia")])
    st.state("rhone-crossing", state=None)
    st.state("hannibal-march", line=_line(H_IBERIA, H_GAUL, H_ALPS))
    st.state("fleet-218", line=_sea(FLEET_218, FLEET_IBERIA))
    st.put("hannibal", move="march", via=H_ALPS[1:-1], at=offset(TAURINI, east=-10_000, north=-12_000), mlabel="pass uncertain")
    conj()
    st.put("roman-fleet", move="sail", via=FLEET_IBERIA[1:-1], at=offset(EMPORIAE, east=12_000, north=-4_000), mlabel="Gnaeus Scipio to Iberia")
    st.put("rome-spain", at=offset(EMPORIAE, east=-12_000, north=-6_000))
    st.hide("consul-218")
    st.note(offset(TRAVERSETTE, east=14_000, north=-16_000), "Landslide on the descent: the path rebuilt", "event")

    # 5 ── November–December 218
    st.step("trebia", "The Ticinus and the Trebia", "November–December 218 BC", """
        Hannibal's first act in Italy was to take the chief town of the hostile Taurini and its stores of food.
        Late in November his cavalry routed Scipio's horsemen and light troops by the Ticinus; most of the
        Gallic tribes of the Po valley declared for Carthage, and his army grew to more than 40,000. The Senate
        called the second consul, Tiberius Sempronius Longus, north from Sicily, giving up the planned landing
        in Africa. In December Hannibal drew the combined Roman army into battle at the Trebia on ground of his
        own choosing and closed round it; only about 10,000 of 40,000 men cut their way out. He wintered among
        the Gauls, who joined him in such numbers that his army reached 60,000. In north-east Iberia Gnaeus
        Scipio won over the local tribes and defeated a Carthaginian army under Hanno at Cissa.""",
        date=when(-218, 11, end=(-218, 12)), camera={"center": [6.2, 43.4], "zoom": 5.2},
        entities=polities() + [ent("Battle of Ticinus", "Q378957", role="cavalry victory, November 218"),
                               ent("Battle of the Trebia", "Q271873", role="Carthaginian victory, December 218"),
                               ent("Tiberius Sempronius Longus", "Q382276", role="consul; beaten at the Trebia"),
                               ent("Publius Cornelius Scipio", "Q3293507", role="beaten at the Ticinus"),
                               ent("Battle of Cissa", "Q1500211", role="first Roman victory in Iberia")])
    st.state("hannibal-march", line=_line(H_IBERIA, H_GAUL, H_ALPS, H_PO))
    st.state("fleet-218", active=False)
    for fid in ("gallic-allies", "roman-ebro", "tarraco"):
        st.state(fid, active=True)
    st.state("ticinus", active=True)
    st.state("trebia", active=True, state="contested")
    st.put("hannibal", move="march", via=H_PO[1:-1], at=offset(TREBIA, east=-6_000, north=-10_000))
    st.put("consul-218", start=offset(TICINUS, east=10_000, north=-8_000), move="retreat", via=[(9.3, 45.12)],
           at=offset(TREBIA, east=8_000, north=8_000), state="routed")
    st.put("sempronius", start=offset(LILYBAEUM, east=25_000, north=-5_000), move="march",
           via=[(13.4, 37.95), (14.5, 37.95), (15.5, 38.2), (15.75, 38.2), (16.1, 38.55), (16.3, 38.95), (16.1, 39.6), (15.8, 40.4), (15.2, 41.0),
                (14.3, 41.5), (13.3, 42.2), (12.6, 43.2), (11.2, 44.6)],
           at=offset(TREBIA, east=14_000, north=2_000), mlabel="recalled from Sicily")
    conj()
    st.put("rome-spain", move="march", via=[(2.4, 41.6)], at=offset(TARRACO, east=-8_000, north=14_000))
    st.hide("roman-fleet")
    st.note(offset(TARRACO, east=-30_000, north=40_000), "Cissa: Hanno's army defeated", "clash")

    # 6 ── spring – 21 June 217
    st.step("trasimene", "Lake Trasimene", "Spring – 21 June 217 BC", """
        For 217 BC Rome posted two armies to bar the roads south, one at Arretium and one on the Adriatic
        coast. Early in the spring Hannibal crossed the Apennines by a hard route that nobody was guarding and
        began to burn the country Gaius Flaminius had been sent to protect, and the consul hurried after him.
        On 21 June Hannibal caught the Roman column in an ambush beside Lake Trasimene and destroyed it: about
        15,000 Romans died, Flaminius among them, and thousands more were taken prisoner. A force of 4,000 cavalry from the
        other consular army was then caught and wiped out. Hannibal kept his Roman prisoners in hard captivity
        but sent many of the Latin and Italian allies home, hoping they would speak well of him.""",
        date=when(-217, 3, end=(-217, 6, 21)), camera={"center": [11.3, 43.9], "zoom": 6.6},
        entities=polities() + [ent("Battle of Lake Trasimene", "Q207250", role="ambush, 21 June 217"),
                               ent("Gaius Flaminius", "Q318879", role="consul; killed"), ent("Arezzo", "Q13378", role="Arretium, Roman base")])
    st.state("trebia", state=None)
    st.state("trasimene", active=True, state="contested")
    st.state("hannibal-march", line=_line(H_IBERIA, H_GAUL, H_ALPS, H_PO, H_ETRURIA))
    st.hide("consul-218")
    st.hide("sempronius")
    st.hide("rome-spain")
    st.put("hannibal", move="march", via=H_ETRURIA[1:-1], at=offset(TRASIMENE, east=-4_000, north=8_000), mlabel="over the Apennines")
    conj()
    st.put("flaminius", start=offset(ARRETIUM, east=6_000, north=6_000), move="pursuit", via=[(11.95, 43.32)],
           at=offset(TRASIMENE, east=-9_000, north=1_000), state="destroyed")
    st.note(offset(TRASIMENE, east=6_000, north=-20_000), "15,000 Romans killed, Flaminius among them", "death")

    # 7 ── July 217 – spring 216
    st.step("fabius", "Fabius the Delayer", "Summer 217 – spring 216 BC", """
        From Trasimene Hannibal marched through Umbria to the Adriatic and turned south into Apulia, hoping
        to win over the Greek and Italian cities of the south. In Rome the assembly made Quintus Fabius
        Maximus dictator. Fabius would not risk another pitched battle: he shadowed the invaders, harassed
        them and waited for Rome to rebuild its legions, while Hannibal laid waste some of the richest land in
        Italy to goad him into fighting. Many Romans despised the caution and called him Cunctator, the
        Delayer. For 216 they elected two new consuls, Gaius Terentius Varro, who wanted to attack, and Lucius
        Aemilius Paullus, who stood somewhere between the two views.""",
        date=when(-217, 7, end=(-216, 5)), camera={"center": [14.0, 42.3], "zoom": 6.1},
        entities=polities() + [ent("Quintus Fabius Maximus", "Q274545", role="dictator, 217"), ent("Fabian strategy", "Q1376011", role="avoid battle, wear him down"),
                               ent("Gaius Terentius Varro", "Q315274", role="consul, 216"), ent("Lucius Aemilius Paullus", "Q432244", role="consul, 216")])
    st.state("trasimene", state=None)
    st.state("hannibal-march", line=_line(H_IBERIA, H_GAUL, H_ALPS, H_PO, H_ETRURIA, H_APULIA))
    st.hide("flaminius")
    st.put("hannibal", move="march", via=H_APULIA[1:-1], at=offset(ARPI, east=-6_000, north=-14_000), mlabel="to the Adriatic and Apulia")
    conj()
    st.put("fabius", start=offset(ROME, east=15_000, north=8_000), move="march", via=[(13.6, 41.6), (14.6, 41.6)],
           at=offset(ARPI, east=-45_000, north=-10_000), mlabel="shadowing, never fighting")
    conj()

    # 8 ── 2 August 216
    st.step("cannae", "Cannae", "2 August 216 BC", """
        In the spring of 216 Hannibal seized the Roman supply depot at Cannae on the Apulian plain. The
        Senate gave the consuls a doubled army of about 86,000 men, the largest Rome had ever put in the field,
        and they camped some ten kilometres from him. On 2 August the legions pushed deep into the
        deliberately thin Carthaginian centre while the Libyan infantry on the wings turned in on their flanks,
        and Hannibal's cavalry, having driven off the Roman horse, came round behind them. Surrounded, at least
        67,500 Romans were killed or captured, Paullus among the dead. Within weeks a second army of 25,000 was
        ambushed and destroyed by the Boii in Cisalpine Gaul.""",
        date=when(-216, 8, 2), camera={"center": [15.4, 41.6], "zoom": 6.7},
        entities=polities() + [ent("Battle of Cannae", "Q179591", role="Carthaginian victory, 2 August 216"),
                               ent("Lucius Aemilius Paullus", "Q432244", role="consul; killed"), ent("Gaius Terentius Varro", "Q315274", role="consul, 216")])
    st.state("hannibal-march", line=_line(H_IBERIA, H_GAUL, H_ALPS, H_PO, H_ETRURIA, H_APULIA, H_CANNAE))
    st.state("cannae", active=True, state="contested")
    st.hide("fabius")
    st.put("hannibal", move="march", via=H_CANNAE[1:-1], at=offset(CANNAE, east=-3_000, north=6_000), state="engaged")
    st.put("consuls-216", start=offset(CANUSIUM, east=-20_000, north=-5_000), move="advance", via=[offset(CANUSIUM, east=0, north=4_000)],
           at=offset(CANNAE, east=4_000, north=-6_000), state="destroyed")
    st.note(offset(CANNAE, east=12_000, north=-22_000), "At least 67,500 Romans killed or captured", "death")

    # 9 ── 216–212
    st.step("defections", "The south goes over", "216–212 BC", """
        Cannae shook Rome's alliance in the south. Capua, the second city of Italy, came over to Hannibal in
        216, two of the great Samnite tribes joined him, and Tarentum and other towns were opened to him by
        factions inside. Philip V of Macedon promised his support in 215, and after the death of Rome's old
        ally Hiero II, Syracuse changed sides too. Yet the new allies sent few soldiers, and every town that
        joined was one more for Hannibal to defend. Rome enrolled slaves, criminals and the poor until it had
        22 legions under arms by 213. Only once, through Locri, did Carthage send reinforcements from home.
        In Sicily Claudius Marcellus besieged Syracuse, despite the war machines of Archimedes, and took it in
        the autumn of 212.""",
        date=when(-216, 9, end=(-212, 11)), camera={"center": [15.2, 39.6], "zoom": 5.4},
        entities=polities() + [ent("Taranto", "Q13498", role="Tarentum, opened to Hannibal"), ent("Locri", "Q3836325", role="reinforcements landed, 215"),
                               ent("Philip V of Macedon", "Q237248", role="allied with Hannibal, 215"), ent("First Macedonian War", "Q75626", role="214–205 BC"),
                               ent("Siege of Syracuse", "Q533090", role="taken autumn 212"), ent("Marcus Claudius Marcellus", "Q312306", role="took Syracuse"),
                               ent("Archimedes", "Q8739", role="defended Syracuse; killed")])
    st.state("cannae", state=None)
    st.state("hannibal-march", active=False)
    st.state("south-italy", active=True, area=SOUTH_215)
    st.state("capua", active=True, state="held", held_by="carthage", label="Capua (with Hannibal, 216)")
    st.state("tarentum", active=True, state="held", held_by="carthage", label="Tarentum (with Hannibal)")
    st.state("locri", active=True, state="held", held_by="carthage")
    st.state("syracuse", active=True, state="captured", held_by="rome", label="Syracuse (taken by Rome, 212)")
    st.hide("consuls-216")
    st.put("hannibal", state="ready", move="march", via=[(15.2, 41.25)], at=offset(CAPUA, east=22_000, north=6_000), mlabel="into Campania")
    st.put("marcellus", at=offset(SYRACUSE, east=-12_000, north=8_000))
    st.note(offset(SYRACUSE, east=30_000, north=-30_000), "Archimedes killed as the city falls", "death")

    # 10 ── 215–211
    st.step("scipios-in-iberia", "The Scipios in Iberia", "215–211 BC", """
        In Iberia the Scipio brothers held their ground north of the Ebro and then pushed south. In 217 a
        Roman and Massaliot squadron had beaten a Carthaginian fleet off the river mouth, sinking or
        taking 29 ships. In 215 Hasdrubal, under orders to march to his brother, was beaten at Dertosa when
        the Romans broke his centre, and no help for Hannibal could now come from Iberia. Celtiberian tribes
        changed sides, and in 212 the Romans retook Saguntum. In 211 they hired 20,000 Celtiberian
        mercenaries and, finding the Carthaginians divided into three armies, split their own forces, but
        Hasdrubal bribed the mercenaries to leave. In two battles on the upper Baetis both brothers were defeated and killed,
        and the survivors fell back behind the Ebro.""",
        date=when(-215, end=(-211,)), camera={"center": [-1.2, 39.4], "zoom": 5.7},
        entities=polities() + [ent("Battle of the Ebro River", "Q2286942", role="naval victory, 217"), ent("Battle of Dertosa", "Q1788933", role="Roman victory, 215"),
                               ent("Battle of the Upper Baetis", "Q1458235", role="both Scipios killed, 211"),
                               ent("Gnaeus Cornelius Scipio Calvus", "Q316475", role="killed 211"), ent("Publius Cornelius Scipio", "Q3293507", role="killed 211"),
                               ent("Hasdrubal Barca", "Q311702", role="won on the upper Baetis"), ent("Sagunto", "Q47483", role="Saguntum, retaken 212")])
    st.state("dertosa", active=True)
    st.state("upper-baetis", active=True, state="contested")
    st.state("barcid-iberia", area=BARCID_212)
    st.state("saguntum", state="captured", held_by="rome", label="Saguntum (retaken by Rome, 212)")
    st.hide("hannibal")
    st.hide("marcellus")
    st.put("rome-spain", start=offset(TARRACO, east=-8_000, north=14_000), move="march", via=[DERTOSA, SAGUNTUM, (-1.2, 39.0), (-2.8, 38.3)], at=offset(CASTULO, east=8_000, north=12_000),
           state="destroyed", mlabel="211: the army divided and beaten")
    conj()
    st.put("hasdrubal", start=offset(NEW_CARTHAGE, east=-15_000, north=10_000), move="march", via=[(-1.5, 38.2)], at=offset(CASTULO, east=-10_000, north=-6_000), state="engaged")
    conj()
    st.note(offset(DERTOSA_BATTLE, east=-50_000, north=-25_000), "Dertosa 215: Hasdrubal's centre broken", "clash")

    # 11 ── 211–209
    st.step("capua", "Capua falls", "211–209 BC", """
        Rome now turned its armies on Capua. Hannibal destroyed Roman forces on the Silarus and at Herdonia in
        212 and twice attacked the siege lines without breaking through. In 211 he marched on Rome itself,
        hoping to pull the besiegers away, but they held their ground, and Capua surrendered and lost its
        self-government. In 210 he caught another Roman army off guard at Herdonia and cut it to pieces, and in
        209 he fought a hard battle at Canusium; meanwhile a second Roman army took Tarentum by treachery. In
        Sicily, Agrigentum, the main Carthaginian stronghold, was betrayed to the Romans in 210, and the
        island's grain flowed to Rome again.""",
        date=when(-211, end=(-209,)), camera={"center": [14.5, 40.4], "zoom": 5.7},
        entities=polities() + [ent("Battle of Capua", "Q233373", role="Capua taken, 211"), ent("Battle of Herdonia", "Q233386", role="Roman army destroyed, 210"),
                               ent("Taranto", "Q13498", role="retaken by Rome, 209"), ent("Agrigento", "Q13678", role="Agrigentum, betrayed to Rome 210")])
    st.state("upper-baetis", state=None)
    st.state("herdonia", active=True)
    st.state("south-italy", area=SOUTH_209)
    st.state("capua", state="captured", held_by="rome", label="Capua (retaken by Rome, 211)")
    st.state("tarentum", state="captured", held_by="rome", label="Tarentum (retaken by Rome, 209)")
    st.state("agrigentum", active=True, state="captured", held_by="rome")
    st.state("syracuse", state=None)
    st.put("capua-siege", at=offset(CAPUA, east=-6_000, north=-12_000))
    st.put("hannibal", start=offset(CAPUA, east=22_000, north=6_000), move="march", via=[offset(ROME, east=14_000, north=6_000), (14.6, 41.6)], at=offset(CANUSIUM, east=-10_000, north=12_000),
           mlabel="211: march on Rome, then Apulia")
    st.hide("rome-spain")
    st.hide("hasdrubal")
    st.note(offset(ROME, east=40_000, north=30_000), "211: Hannibal before Rome; the siege holds", "event")

    # 12 ── 210–209
    st.step("new-carthage", "Scipio takes New Carthage", "Early 209 BC", """
        In 210 Claudius Nero brought reinforcements that steadied the Roman hold north of the Ebro, and later
        that year a new commander arrived with more: the younger Publius Cornelius Scipio, the future
        Africanus. Early in 209 he struck at New Carthage,
        the centre of their power in the peninsula, with his army and 35 galleys. The city was lightly held,
        and a carefully planned assault took it. Scipio seized a vast haul of gold, silver and siege engines,
        let the citizens go and freed the Iberian hostages the Carthaginians had kept there, a gesture
        meant to win their tribes to Rome.""",
        date=when(-209), camera={"center": [-0.3, 39.2], "zoom": 6.0},
        entities=polities() + [ent("Scipio Africanus", "Q2253", role="took command in Iberia, 210"), ent("Battle of New Carthage", "Q1591145", role="city stormed, 209"),
                               ent("New Carthage", "Q2727884", role="taken by Rome"), ent("Gaius Claudius Nero", "Q441191", role="brought reinforcements, 210")])
    st.state("herdonia", state=None)
    st.state("new-carthage", state="captured", held_by="rome", label="New Carthage (Roman from 209)")
    st.state("barcid-iberia", area=BARCID_209)
    st.state("roman-ebro", area=EBRO_209)
    st.state("scipio-spain", active=True, line=_line(S_COAST))
    st.hide("capua-siege")
    st.put("scipio", start=offset(TARRACO, east=-8_000, north=14_000), move="march", via=S_COAST[1:-1], at=offset(NEW_CARTHAGE, east=-12_000, north=10_000))
    st.put("roman-fleet", start=offset(TARRACO, east=10_000, north=-20_000), move="sail",
           via=[(1.0, 40.6), (0.4, 39.8), (0.5, 38.9), (-0.2, 38.0)], at=offset(NEW_CARTHAGE, east=6_000, north=-10_000), mlabel="35 galleys")
    st.hide("hannibal")

    # 13 ── 208–24 June 207
    st.step("metaurus", "Hasdrubal's march and the Metaurus", "208–207 BC", """
        In the spring of 208 Scipio beat Hasdrubal at Baecula, but the Carthaginian saved most of his army and
        slipped away over the western passes of the Pyrenees. After recruiting in Gaul he crossed the Alps in
        207, as his brother had done, and came into Italy with some 35,000 men. His messengers to Hannibal
        were caught, and the consul Claudius Nero, who faced Hannibal in the south, left his camp manned and
        hurried north with 7,000 picked men to join his colleague Livius Salinator at Sena. Outnumbered,
        betrayed by his guides and caught on the banks of the Metaurus, Hasdrubal had to fight and was killed
        with much of his army. Hannibal, who had known nothing of his brother's coming, fell back into
        Bruttium.""",
        date=when(-208, end=(-207, 6, 24)), camera={"center": [5.0, 41.6], "zoom": 4.5},
        entities=polities() + [ent("Battle of Baecula", "Q728550", role="Roman victory, 208"), ent("Battle of the Metaurus", "Q848056", role="Hasdrubal killed, 207"),
                               ent("Hasdrubal Barca", "Q311702", role="crossed the Alps; killed"), ent("Gaius Claudius Nero", "Q441191", role="forced march north"),
                               ent("Marcus Livius Salinator", "Q703448", role="consul at Sena"), ent("Grumentum", "Q1550380", role="where Nero faced Hannibal"),
                               ent("Senigallia", "Q124925", role="Sena, the Roman camp")])
    st.state("baecula", active=True)
    st.state("metaurus", active=True, state="contested")
    st.state("barcid-iberia", area=BARCID_207)
    st.state("south-italy", area=BRUTTIUM, label="Bruttium, Hannibal's last ground")
    st.state("scipio-spain", line=_line(S_COAST, S_BAECULA))
    st.state("hasdrubal-march", active=True)
    st.state("nero-march", active=True)
    st.hide("roman-fleet")
    st.put("scipio", move="march", via=S_BAECULA[1:-1], at=offset(BAECULA, east=12_000, north=-10_000))
    st.put("hasdrubal", start=offset(BAECULA, east=-6_000, north=10_000), move="march", via=HASDRUBAL[1:-1],
           at=offset(METAURUS, east=-6_000, north=4_000), state="destroyed", mlabel="over the Pyrenees and the Alps")
    conj()
    st.put("nero", start=offset(GRUMENTUM, east=8_000, north=8_000), move="march", via=NERO[1:-1], at=offset(SENA, east=-4_000, north=-6_000),
           mlabel="7,000 picked men")
    conj()
    st.put("livius", at=offset(SENA, east=-10_000, north=4_000))
    st.put("hannibal", start=offset(CANUSIUM, east=-10_000, north=12_000), move="retreat", via=[offset(GRUMENTUM, east=-10_000, north=0), (16.3, 39.5)], at=offset(CROTON, east=-20_000, north=8_000),
           mlabel="back into Bruttium")
    st.note(offset(METAURUS, east=-40_000, north=30_000), "Hasdrubal killed, 24 June 207", "death")

    # 14 ── 206–205
    st.step("ilipa", "Ilipa: Iberia lost to Carthage", "206–205 BC", """
        In 206 Scipio, his army half Italian and half Iberian, met the Carthaginian army of Hasdrubal Gisco
        and Mago near Ilipa: Polybius gives him 48,000 men against 74,000 and 32 elephants, Livy 55,000
        against 54,500. He destroyed it, and Gades, the last city Carthage held in Iberia, went over to Rome. Scipio then had to put down a
        mutiny in his own army and a rising of Iberian chiefs who had hoped the Romans would leave with the
        Carthaginians. In 205 Mago tried and failed to retake New Carthage, then sailed with what was left of
        his forces to Genua in north-west Italy, where Gauls and Ligurians joined him.""",
        date=when(-206, end=(-205,)), camera={"center": [0.5, 39.6], "zoom": 4.8},
        entities=polities() + [ent("Battle of Ilipa", "Q1055755", role="Roman victory, 206"), ent("Hasdrubal Gisco", "Q452048", role="beaten at Ilipa"),
                               ent("Mago Barca", "Q335604", role="sailed to Genua, 205"), ent("Cádiz", "Q15682", role="Gades, went over to Rome"),
                               ent("Genoa", "Q1449", role="Genua, where Mago landed")])
    st.state("metaurus", state=None)
    st.state("ilipa", active=True, state="contested")
    st.state("barcid-iberia", active=False)
    st.state("roman-ebro", active=False)
    st.state("roman-iberia", active=True)
    st.state("gades", state="captured", held_by="rome", label="Gades (went over to Rome, 206)")
    st.state("scipio-spain", line=_line(S_COAST, S_BAECULA, S_ILIPA))
    st.state("hasdrubal-march", active=False)
    st.state("nero-march", active=False)
    st.state("mago-205", active=True)
    for uid in ("hasdrubal", "nero", "livius", "hannibal"):
        st.hide(uid)
    st.put("scipio", move="march", via=S_ILIPA[1:-1], at=offset(ILIPA, east=10_000, north=10_000), state="engaged")
    st.put("gisco", at=offset(ILIPA, east=-8_000, north=-6_000), state="destroyed")
    st.put("mago", start=offset(NEW_CARTHAGE, east=10_000, north=-14_000), move="sail", via=MAGO[1:-1], at=offset(GENUA, east=0, north=-14_000),
           mlabel="205: to Genua")
    conj()

    # 15 ── 204–203
    st.step("africa", "Scipio in Africa", "204–203 BC", """
        Given command in Sicily and leave to raise volunteers, Scipio crossed to Africa in the summer of 204
        and landed at Cape Farina, north of Utica, where the Numidian prince Masinissa, driven out by his
        rival Syphax, joined him. Utica held out, and in the spring of 203 Scipio set fire to the camps of
        Syphax and Hasdrubal Gisco by night and scattered both armies; a month or two later he beat their
        rebuilt force on the Great Plains by the Bagradas. Syphax was run down and captured, and Cirta, his
        capital, surrendered to Masinissa, who took most of his kingdom. Carthage opened talks and recalled
        its generals from Italy. Mago died of his wounds at sea; Hannibal sailed from Croton to Leptis Minor
        with 15,000 to 20,000 veterans.""",
        date=when(-204, 6, end=(-203,)), camera={"center": [11.5, 37.6], "zoom": 5.5},
        entities=polities()
        + [ent("Massylii", "Q603588", role="Masinissa's people", show=True), ent("Masaesyli", "Q1288728", role="Syphax's kingdom", show=True),
           ent("Masinissa", "Q314685", role="joined Scipio"), ent("Syphax", "Q353141", role="captured, 203"),
           ent("Battle of Utica", "Q2888065", role="camps burned, spring 203"), ent("Battle of the Great Plains", "Q1353773", role="Roman victory, 203"),
           ent("Battle of Cirta", "Q1660792", role="Syphax taken"), ent("Utica", "Q166523", role="besieged, held out"),
           ent("Leptis Parva", "Q1820152", role="Leptis Minor, where Hannibal landed")])
    st.state("ilipa", state=None)
    st.state("great-plains", active=True, state="contested")
    st.state("utica", active=True, state="contested")
    st.state("south-italy", active=False)
    st.state("gallic-allies", active=False)
    st.state("scipio-spain", active=False)
    st.state("mago-205", active=False)
    st.state("scipio-africa", active=True)
    st.state("hannibal-recall", active=True, line=_sea(H_RECALL))
    st.hide("mago")
    st.hide("gisco")
    st.hide("scipio")
    st.put("scipio-africa", start=offset(CAPE_FARINA, east=-6_000, north=-4_000), move="march", via=[(10.15, 37.1), UTICA, (9.6, 36.85)],
           at=offset(GREAT_PLAINS, east=14_000, north=6_000), state="ready", mlabel="204: Cape Farina; 203: the Great Plains")
    st.put("masinissa", start=offset(CAPE_FARINA, east=-14_000, north=-8_000), move="pursuit", via=[(9.6, 36.85), GREAT_PLAINS, (7.8, 36.45)],
           at=offset(CIRTA, east=12_000, north=10_000), mlabel="pursues Syphax to Cirta")
    conj()
    st.put("syphax", at=offset(CIRTA, east=-6_000, north=-8_000), state="captured", by="rome")
    st.put("hannibal", start=offset(CROTON, east=-20_000, north=8_000), move="sail", via=H_RECALL[1:-1], at=offset(LEPTIS_MINOR, east=-6_000, north=8_000), mlabel="recalled, 203")
    st.note(offset(UTICA, east=10_000, north=-25_000), "Night attack: the camps burned, spring 203", "clash")

    # 16 ── October 202 – 201
    st.step("zama", "Zama and the peace", "October 202 – 201 BC", """
        With Hannibal home, Carthage rejected the draft peace, and Scipio began storming the towns of its
        hinterland and selling their people. Hannibal, reinforced at Hadrumetum by 2,000 Numidian horsemen,
        marched inland for five days and camped near Zama, close to the Romans, whom Masinissa had just joined
        with 10,000 Numidians. In October 202 his 80 elephants failed to break the Roman lines, the Roman and
        Numidian cavalry drove his horsemen off and returned to fall on the rear of his infantry, and his army
        was destroyed; Hannibal himself escaped. By the peace accepted in 201 Carthage gave up every territory
        outside Africa and some within it, surrendered its elephants and all but ten warships, and agreed to
        pay 10,000 talents over fifty years.""",
        date=when(-202, 10, end=(-201,)), camera={"center": [7.0, 39.0], "zoom": 4.4},
        entities=polities("victor; Iberia gained", "confined to Africa")
        + [ent("Battle of Zama", "Q200056", role="Roman victory, October 202"), ent("Hannibal", "Q36456", role="escaped the field; backed the peace"),
           ent("Scipio Africanus", "Q2253", role="victor; awarded the name Africanus"), ent("Masinissa", "Q314685", role="brought 10,000 Numidians"),
           ent("Hadrumetum", "Q2736539", role="Hannibal's base"), ent("Zama Regia", "Q1892445", role="town near the battlefield")])
    st.state("great-plains", state=None)
    st.state("utica", state=None)
    st.state("zama", active=True, state="contested")
    st.state("hannibal-recall", line=_line(H_RECALL, H_ZAMA))
    st.hide("syphax")
    st.put("hannibal", move="march", via=H_ZAMA[1:-1], at=offset(ZAMA, east=6_000, north=-8_000), state="routed")
    st.put("scipio-africa", move="march", via=[(9.25, 36.45)], at=offset(ZAMA, east=-6_000, north=8_000), state="engaged")
    st.put("masinissa", move="march", via=[(8.0, 36.35)], at=offset(ZAMA, east=-14_000, north=0), mlabel="10,000 Numidians")
    st.note(offset(ZAMA, east=20_000, north=30_000), "Hannibal's last battle: his army destroyed", "clash")

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "side": side, "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("new-carthage", NEW_CARTHAGE, "New Carthage", "carthage", "New Carthage", "Q2727884"),
        city("saguntum", SAGUNTUM, "Saguntum (sacked 219)", "rome", "Sagunto", "Q47483"),
        city("gades", GADES, "Gades", "carthage", "Cádiz", "Q15682"),
        city("tarraco", TARRACO, "Tarraco (Roman base)", "rome", "Tarraco", "Q1501940"),
        city("massalia", MASSALIA, "Massalia (Roman ally)", "rome", "Massalia", "Q2566850"),
        city("rome", ROME, "Rome", "rome", "Rome", "Q220"),
        city("capua", CAPUA, "Capua", "rome"),
        city("tarentum", TARENTUM, "Tarentum", "rome", "Taranto", "Q13498"),
        city("locri", LOCRI, "Locri", "carthage", "Locri", "Q3836325"),
        city("syracuse", SYRACUSE, "Syracuse", "rome", "Syracuse", "Q13670"),
        city("agrigentum", AGRIGENTUM, "Agrigentum (Roman from 210)", "rome", "Agrigento", "Q13678"),
        city("carthage", CARTHAGE, "Carthage", "carthage", "Carthage", "Q6343"),
        city("utica", UTICA, "Utica", "carthage", "Utica", "Q166523"),
        site("rhone-crossing", RHONE_X, "Rhône crossing, 218", "Battle of the Rhône Crossing", "Q870783", conjectural=True),
        site("ticinus", TICINUS, "Ticinus, 218", "Battle of Ticinus", "Q378957"),
        site("trebia", TREBIA, "Trebia, 218", "Battle of the Trebia", "Q271873"),
        site("trasimene", TRASIMENE, "Lake Trasimene, 217", "Battle of Lake Trasimene", "Q207250"),
        site("cannae", CANNAE, "Cannae, 216", "Battle of Cannae", "Q179591"),
        site("dertosa", DERTOSA_BATTLE, "Dertosa, 215", "Battle of Dertosa", "Q1788933"),
        site("upper-baetis", CASTULO, "Upper Baetis, 211", "Battle of the Upper Baetis", "Q1458235", conjectural=True),
        site("herdonia", HERDONIA, "Herdonia, 210", "Battle of Herdonia", "Q233386"),
        site("baecula", BAECULA, "Baecula, 208", "Battle of Baecula", "Q728550"),
        site("metaurus", METAURUS, "Metaurus, 207", "Battle of the Metaurus", "Q848056"),
        site("ilipa", ILIPA, "Ilipa, 206", "Battle of Ilipa", "Q1055755"),
        site("great-plains", GREAT_PLAINS, "Great Plains, 203 (site approximate)", "Battle of the Great Plains", "Q1353773", conjectural=True),
        site("zama", ZAMA, "Zama, 202", "Battle of Zama", "Q200056"),
        region("barcid-iberia", "extent", "Carthaginian Iberia", "carthage", BARCID_218),
        region("roman-ebro", "front", "Roman lodgement north of the Ebro", "rome", EBRO_218),
        region("roman-iberia", "extent", "Roman Iberia, from 206", "rome", IBERIA_206),
        region("gallic-allies", "influence", "Gallic tribes allied to Hannibal", "carthage", GAULS_218),
        region("south-italy", "influence", "Italian towns and peoples with Hannibal", "carthage", SOUTH_215),
        march("hannibal-march", "Hannibal's march, 218–216", "carthage", _line(H_IBERIA)),
        march("fleet-218", "Roman fleet, 218", "rome", _sea(FLEET_218), kind="voyage"),
        march("scipio-spain", "Scipio in Iberia, 209–206", "rome", _line(S_COAST)),
        march("hasdrubal-march", "Hasdrubal's march, 208–207", "carthage", _line(HASDRUBAL)),
        march("nero-march", "Nero's forced march, 207", "rome", _line(NERO)),
        march("mago-205", "Mago to Genua, 205", "carthage", _sea(MAGO), kind="voyage"),
        march("scipio-africa", "Scipio to Africa, 204", "rome", _sea(SCIPIO_AFRICA)),
        march("hannibal-recall", "Hannibal recalled, 203–202", "carthage", _sea(H_RECALL)),
    ]

    # The map layer of the Punic Wars chronicle: each step shows under the entry
    # (sequence_order as stored) it illustrates; the chronicle's other entries keep
    # its default map. Entries 31-75 tell this war.
    for step in st.steps:
        step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        slug="second-punic-war",
        kind="war",
        entity={"name": "Second Punic War", "wikidata": "Q6271"},
        chronicle={"slug": CHRONICLE},
        title="The Second Punic War, 218–201 BC",
        date_label="218–201 BC",
        year=-218,
        period={"start": {"year": -218}, "end": {"year": -201}},
        camera={"center": [7.0, 40.0], "zoom": 4.2},
        intro=(
            "The Second Punic War was the second of Rome's three wars with Carthage, fought from 218 to 201 BC "
            "across Iberia, Gaul, Italy, Sicily and North Africa. It began when Hannibal, who ruled Carthage's new domain in "
            "Iberia, took the Roman-allied town of Saguntum and then, instead of waiting to be attacked, marched an army "
            "overland from New Carthage across the Ebro, the Pyrenees, the Rhône and the Alps into Italy. There he destroyed "
            "three Roman armies in three years, at the Trebia, Lake Trasimene and Cannae, and drew much of the south away "
            "from Rome, yet he could not win a decisive victory. Rome raised legion after legion, wore down his "
            "Italian allies and carried the war into Iberia, which Scipio conquered, and at last into Africa, where Scipio "
            "beat Hannibal at Zama. This map follows the war in sixteen steps: the marches, the armies, the battles and the "
            "shifting ground each side held. The routes and shaded areas are reconstructions."
        ),
        outcome="Rome won. Carthage gave up Iberia and every land outside Africa, its elephants and nearly all its fleet, owed 10,000 talents over fifty years, and could make war in Africa only with Rome's leave and not at all outside it.",
        uncertainty=(
            "The march routes are reconstructions: the ancient writers name few places, so the lines north "
            "of the Ebro, across southern Gaul, over the Apennines and down the Adriatic, Hasdrubal's route of 208–207, the "
            "marches of Nero and Sempronius and every sea passage are schematic. Hannibal's pass over the Alps is unknown; the "
            "line follows the Col de la Traversette, favoured by de Beer and Seibert and by recent sediment studies, and the "
            "Little St Bernard, the Col de Clapier, Montgenèvre and Mont Cenis are shown as alternatives. The crossing took "
            "fifteen days in one account and an estimated four to five weeks, with losses of up to 20,000 men, in another. "
            "Publius Scipio's fleet sailed from Pisae in one account and from Ostia in another, and the Gauls on the far "
            "bank of the Rhône are named as Volcae, perhaps joined by the Cavari, or as Cavares. Of the roughly 25,000 Romans "
            "at Lake Trasimene, Polybius has 15,000 killed and most of the rest captured, Fabius Pictor 15,000 killed and "
            "10,000 scattered. Returning in 203, Hannibal landed at Leptis Minor in one account, at Carthage in another. The shaded areas are hulls drawn around towns the sources name, not borders; the real holdings "
            "had shifting edges. The sites of the Rhône crossing, the Upper Baetis and the Great Plains are uncertain; the "
            "battlefield of Zama is generally, but not universally, placed on the Draa el Metnan, a plain south of Sicca "
            "(El Kef). For the years after Cannae the main surviving source is Livy, often unreliable."
        ),
        alt_sites=[
            {"at": [6.88294, 45.67925], "label": "Little St Bernard Pass", "note": "argued by Dodge (19th century)"},
            {"at": [6.92318, 45.16818], "label": "Col de Clapier", "note": "Lazenby's choice"},
            {"at": [6.72571, 44.93127], "label": "Col de Montgenèvre", "note": "proposed route"},
            {"at": [6.90088, 45.25983], "label": "Mont Cenis", "note": "proposed route"},
        ],
        legend=[
            {"swatch": "#6d28d9", "label": "Campaign route (reconstructed)", "style": "line"},
        ],
        sources=[
            {"title": "Second Punic War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Second_Punic_War", "kind": "web"},
            {"title": "Hannibal's crossing of the Alps — Wikipedia", "url": "https://en.wikipedia.org/wiki/Hannibal%27s_crossing_of_the_Alps", "kind": "web"},
            {"title": "Battle of the Rhône Crossing — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Rh%C3%B4ne_Crossing", "kind": "web"},
            {"title": "Battle of the Metaurus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Metaurus", "kind": "web"},
            {"title": "Battle of Zama — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Zama", "kind": "web"},
            {"title": "Battle of New Carthage — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_New_Carthage", "kind": "web"},
            {"title": "Battle of Ilipa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Ilipa", "kind": "web"},
        ],
        sides=[
            {"id": "rome", "name": "Rome and its allies", "color": "#b91c1c", "polity": {"name": "Roman Republic", "wikidata": "Q17167"},
             "commanders": [{"name": "Scipio Africanus", "wikidata": "Q2253", "role": "commander in Iberia and Africa"},
                            {"name": "Quintus Fabius Maximus", "wikidata": "Q274545", "role": "dictator, 217"},
                            {"name": "Publius Cornelius Scipio", "wikidata": "Q3293507", "role": "consul, 218; killed 211"},
                            {"name": "Gaius Claudius Nero", "wikidata": "Q441191", "role": "consul, 207"},
                            {"name": "Marcus Claudius Marcellus", "wikidata": "Q312306", "role": "took Syracuse, 212"}]},
            {"id": "carthage", "name": "Carthage and its allies", "color": "#6d28d9", "polity": {"name": "Ancient Carthage", "wikidata": "Q2429397"},
             "commanders": [{"name": "Hannibal", "wikidata": "Q36456", "role": "commander-in-chief"},
                            {"name": "Hasdrubal Barca", "wikidata": "Q311702", "role": "Iberia; killed 207"},
                            {"name": "Mago Barca", "wikidata": "Q335604", "role": "Iberia and Liguria; died 203"},
                            {"name": "Hasdrubal Gisco", "wikidata": "Q452048", "role": "Iberia and Africa"}]},
        ],
        units=[
            {"id": "hannibal", "side": "carthage", "kind": "army", "label": "Hannibal's army"},
            {"id": "hasdrubal", "side": "carthage", "kind": "army", "label": "Hasdrubal Barca's army"},
            {"id": "gisco", "side": "carthage", "kind": "army", "label": "Hasdrubal Gisco and Mago"},
            {"id": "mago", "side": "carthage", "kind": "army", "label": "Mago's army"},
            {"id": "syphax", "side": "carthage", "kind": "group", "label": "Syphax's Numidians"},
            {"id": "consul-218", "side": "rome", "kind": "army", "label": "Publius Scipio's army"},
            {"id": "roman-fleet", "side": "rome", "kind": "fleet", "label": "Roman fleet"},
            {"id": "sempronius", "side": "rome", "kind": "army", "label": "Sempronius Longus' army"},
            {"id": "flaminius", "side": "rome", "kind": "army", "label": "Flaminius' army"},
            {"id": "fabius", "side": "rome", "kind": "army", "label": "Fabius Maximus' army"},
            {"id": "consuls-216", "side": "rome", "kind": "army", "label": "Varro and Paullus"},
            {"id": "marcellus", "side": "rome", "kind": "army", "label": "Marcellus before Syracuse"},
            {"id": "capua-siege", "side": "rome", "kind": "army", "label": "Roman siege army at Capua"},
            {"id": "rome-spain", "side": "rome", "kind": "army", "label": "The Scipios' army in Iberia"},
            {"id": "scipio", "side": "rome", "kind": "army", "label": "Scipio's army"},
            {"id": "scipio-africa", "side": "rome", "kind": "army", "label": "Scipio's army in Africa"},
            {"id": "nero", "side": "rome", "kind": "army", "label": "Claudius Nero's column"},
            {"id": "livius", "side": "rome", "kind": "army", "label": "Livius Salinator's army"},
            {"id": "masinissa", "side": "rome", "kind": "group", "label": "Masinissa's Numidians"},
        ],
        features=features,
    )
