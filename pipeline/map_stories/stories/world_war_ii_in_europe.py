"""World War II in Europe and Africa, 1939-1945 — map story builder (schema 3, war).

Whole-war scale: eighteen dated steps interleaving the fronts in start-date order,
routes that grow where an offensive is traced, point `army`/`fleet` units that are
hidden when their front is idle, and one schematic Axis-held region whose outline
is swapped step by step. The polities are linked with `show=True` so the player
outlines them from OpenHistoricalMap at each step's date.

Anchors: battle points from each battle's Wikidata P625 (Dunkirk, Crete, Moscow,
Leningrad, Kiev, Smolensk, Sevastopol, Stalingrad, Kursk, El Alamein, Gazala,
Tobruk, Compass, Sicily, Salerno, Monte Cassino, Normandy, Dragoon, Market Garden,
Warsaw, the Bulge, Berlin); towns from OpenStreetMap through `places`. Facts from
the Wikipedia articles "World War II", "Western Desert campaign", "Operation
Bagration", "Battle of Berlin", "Italian campaign", "Operation Overlord",
"Battle of Stalingrad", "Battle of Kursk", "Normandy landings", "Battle of the
Bulge", "Vistula-Oder offensive" and "Operation Torch", read through `research`.
Routes, fronts and the shaded areas are reconstructions (`conjectural`).
"""

from pipeline.map_stories.geo import buffer_ring, hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
# Germany and Poland
BERLIN = (13.39513, 52.51739)          # OSM
BERLIN_BATTLE = (13.37611, 52.51861)   # Battle of Berlin P625
HAMBURG = (10.00132, 53.55017)
KIEL = (10.13556, 54.32271)
FLENSBURG = (9.43333, 54.7833)
COLOGNE = (6.95997, 50.93836)
MUNICH = (11.57538, 48.13711)
SALZBURG = (13.04648, 47.79813)
VIENNA = (16.3725, 48.20835)
PRAGUE = (14.42125, 50.08747)
DRESDEN = (13.73814, 51.04933)
WROCLAW = (16.9782, 51.12631)
KUSTRIN = (14.63465, 52.57795)
SEELOW = (14.3807, 52.53182)
TORGAU = (12.99345, 51.53832)
KONIGSBERG = (20.45657, 54.70465)
GDANSK = (18.65402, 54.34829)
WESTERPLATTE = (18.66997, 54.40931)
POZNAN = (16.91973, 52.40066)
LODZ = (19.45699, 51.76873)
WARSAW = (21.00672, 52.23196)
WARSAW_UPRISING = (21.01083, 52.23)    # Warsaw Uprising P625
KRAKOW = (19.99715, 50.04694)
LUBLIN = (22.55468, 51.21819)
BIALYSTOK = (23.14705, 53.1275)
BREST_LITOVSK = (23.68519, 52.09375)
LVIV = (24.03159, 49.84195)
VILNIUS = (25.28291, 54.68705)
# Scandinavia and the Baltic
COPENHAGEN = (12.57007, 55.68672)
AARHUS = (10.2134, 56.14963)
OSLO = (10.73897, 59.91333)
BERGEN = (5.32592, 60.39431)
TRONDHEIM = (10.39521, 63.43045)
NARVIK = (17.4272, 68.43838)
TALLINN = (24.75727, 59.43724)
RIGA = (24.10518, 56.9494)
LIEPAJA = (21.00709, 56.50484)
# Western Europe
LONDON = (-0.12777, 51.50745)
DUNKIRK = (2.37725, 51.03477)
DUNKIRK_BATTLE = (2.3575, 51.0575)     # Dunkirk evacuation P625
LILLE = (3.06353, 50.63657)
PARIS = (2.34839, 48.8535)
SEDAN = (4.94334, 49.70338)
REIMS = (4.03193, 49.25779)
STRASBOURG = (7.75071, 48.58461)
CAEN = (-0.36356, 49.18134)
CHERBOURG = (-1.62496, 49.64253)
NORMANDY_BEACH = (-0.6, 49.34)         # Normandy landings P625
BREST_FR = (-4.48511, 48.39123)
NANTES = (-1.55414, 47.21864)
BORDEAUX = (-0.58004, 44.84123)
VICHY = (3.42037, 46.12402)
LYON = (4.83201, 45.75781)
MARSEILLE = (5.37779, 43.2964)
TOULOUSE = (1.44424, 43.60446)
PERPIGNAN = (2.89531, 42.69853)
TOULON = (5.93049, 43.12573)
DRAGOON = (6.6625, 43.2275)            # Operation Dragoon P625
AMSTERDAM = (4.89245, 52.37308)
ROTTERDAM = (4.47775, 51.92444)
BRUSSELS = (4.35249, 50.84674)
LUXEMBOURG = (6.12968, 49.81587)
AACHEN = (6.08386, 50.77635)
BASTOGNE = (5.71734, 50.00231)
DINANT = (4.91361, 50.25639)            # DB point; Foy-Notre-Dame lies a few km south-east
BULGE = (6.13724, 50.6243)             # Battle of the Bulge P625
MARKET_GARDEN = (5.48056, 51.43556)    # Operation Market Garden P625
ARNHEM = (5.87623, 52.00566)
# Italy and the Balkans
ROME = (12.48293, 41.89332)
ANZIO = (12.62856, 41.4471)
CASSINO = (13.83053, 41.49256)
CASSINO_BATTLE = (13.81389, 41.49)     # Battle of Monte Cassino P625
SALERNO_BEACH = (14.7566, 40.679)      # Allied invasion of Italy P625
SICILY_LANDING = (14.43333, 36.88333)  # Allied invasion of Sicily P625
PALERMO = (13.35244, 38.11123)
MESSINA = (15.55421, 38.19376)
MILAN = (9.18963, 45.46419)
GENOA = (8.93386, 44.40726)
LIVORNO = (10.30913, 43.55073)
FLORENCE = (11.25564, 43.7698)
BOLOGNA = (11.34263, 44.49382)
VENICE = (12.33459, 45.43719)
TRIESTE = (13.77728, 45.64965)
BELGRADE = (20.44566, 44.81533)
ZAGREB = (15.97728, 45.8131)
SARAJEVO = (18.41261, 43.85707)
SPLIT = (16.43997, 43.51164)
SKOPJE = (21.4317, 41.99609)
TIRANA = (19.81798, 41.32838)
THESSALONIKI = (22.93527, 40.64032)
ATHENS = (23.73483, 37.97556)
PATRAS = (21.73508, 38.24624)
CHANIA = (24.01915, 35.51208)
HERAKLION = (25.13328, 35.33908)
CRETE_BATTLE = (24.06111, 35.5)        # Battle of Crete P625
BUCHAREST = (26.10268, 44.43614)
BUDAPEST_V = (19.1, 47.5)              # unlabelled vertex (Budapest, schematic)
# North Africa
TRIPOLI = (13.17779, 32.89667)
SIRTE = (16.58362, 31.20596)
EL_AGHEILA = (19.19944, 30.25583)
BENGHAZI = (20.08122, 32.12002)
TOBRUK = (23.96, 32.07738)
TOBRUK_SIEGE = (23.9614, 32.0761)      # Siege of Tobruk P625
GAZALA = (23.45, 31.95)                # Battle of Gazala P625
BARDIA = (25.08182, 31.75602)
HALFAYA = (25.18302, 31.50131)
SIDI_BARRANI = (25.92585, 31.61129)
MERSA_MATRUH = (27.23953, 31.35286)
EL_ALAMEIN = (28.94306, 30.84139)      # Second Battle of El Alamein P625
CASABLANCA = (-7.62003, 33.59451)
ORAN = (-0.6503, 35.70444)
ALGIERS = (3.05884, 36.77293)
TUNIS = (10.18578, 36.80021)
# Soviet Union
LENINGRAD = (30.31917, 59.93028)       # Siege of Leningrad P625
PSKOV = (28.33435, 57.81739)
MINSK = (27.56182, 53.90247)
SMOLENSK = (32.04718, 54.77897)
SMOLENSK_BATTLE = (32.04528, 54.78278)  # Battle of Smolensk P625
VYAZMA = (34.29952, 55.21036)
MOSCOW = (37.63222, 55.75222)          # Battle of Moscow P625
BRYANSK = (34.36591, 53.2789)
OREL = (36.06421, 52.97093)
KURSK_BATTLE = (36.1, 51.7)            # Battle of Kursk P625
KURSK = (36.19225, 51.72704)
KYIV = (30.5164, 50.4536)              # Battle of Kiev P625
KHARKIV = (36.23101, 49.99232)
DNIPRO = (35.04177, 48.46802)
ZAPORIZHZHIA = (35.11829, 47.85079)
ODESSA = (30.73229, 46.4843)
SEVASTOPOL = (33.54111, 44.60472)      # Siege of Sevastopol P625
ROSTOV = (39.72491, 47.26104)
VORONEZH = (39.18373, 51.68001)
MAYKOP = (40.10405, 44.60621)
NOVOROSSIYSK = (37.76907, 44.72396)
STALINGRAD = (44.5325, 48.715)         # Battle of Stalingrad P625

# ── campaign lines: waypoints in marching order (unlabelled vertices are schematic) ──
P_WEST = [BERLIN, KUSTRIN, POZNAN, LODZ, WARSAW]
P_NORTH = [KONIGSBERG, (20.9, 53.3), WARSAW]
P_SOUTH = [WROCLAW, KRAKOW]
P_SOVIET_N = [MINSK, (25.8, 53.6), BIALYSTOK]
P_SOVIET_S = [KYIV, (27.5, 50.3), LVIV]

NOR_OSLO = [KIEL, (10.9, 55.3), (11.3, 56.6), (10.6, 58.3), (10.6, 59.5), OSLO]
NOR_WEST = [HAMBURG, (9.7, 53.575), (9.5, 53.66), (9.37, 53.79), (9.1, 53.87), (8.75, 53.92), (8.4, 53.9), (6.5, 56.0), (4.2, 58.5), (4.6, 60.0), BERGEN]
NOR_COAST = [BERGEN, (5.2, 62.0), (8.6, 63.9), TRONDHEIM, (9.8, 63.62), (9.6, 64.1), (10.5, 64.8), (11.6, 65.6), (12.5, 66.5),
             (15.2, 68.0), NARVIK]

F_ARDENNES = [COLOGNE, AACHEN, BASTOGNE, SEDAN, (3.5, 49.9), (1.85, 50.1)]
F_NORTH = [(7.0, 52.2), ROTTERDAM, BRUSSELS, LILLE, DUNKIRK]
F_PARIS = [(1.85, 50.1), (2.1, 49.5), PARIS]
DYNAMO = [DUNKIRK, (2.0, 51.2), (1.6, 51.15), (1.35, 51.1)]

M_COMPASS = [SIDI_BARRANI, BARDIA, TOBRUK, (22.64, 32.76), BENGHAZI]
M_ROMMEL = [TRIPOLI, SIRTE, EL_AGHEILA, BENGHAZI, (22.64, 32.76), TOBRUK, HALFAYA]
M_GREECE = [(23.3, 42.7), (23.0, 41.5), THESSALONIKI, ATHENS]
M_YUGO = [(22.5, 44.9), BELGRADE]
M_CRETE = [ATHENS, (23.8, 36.9), CRETE_BATTLE]

B_NORTH = [KONIGSBERG, (23.9, 54.9), RIGA, PSKOV, (29.8, 59.5)]
B_CENTRE = [BREST_LITOVSK, MINSK, SMOLENSK]
B_SOUTH = [LUBLIN, LVIV, (26.0, 50.1), (28.5, 50.2), KYIV]
B_MOSCOW = [SMOLENSK, VYAZMA, (36.2, 55.55)]
B_COUNTER = [(36.9, 55.7), (35.6, 55.5), (34.7, 55.4)]

A_GAZALA = [EL_AGHEILA, BENGHAZI, GAZALA, TOBRUK, MERSA_MATRUH, EL_ALAMEIN]
A_EIGHTH = [EL_ALAMEIN, TOBRUK, BENGHAZI, EL_AGHEILA, SIRTE, TRIPOLI, (11.5, 33.1)]
S_AGB = [KHARKIV, (38.9, 49.5), (41.5, 49.2), (43.2, 48.9), STALINGRAD]
S_AGA = [ROSTOV, (40.1, 45.8), MAYKOP]
URANUS_N = [(43.0, 50.4), (43.3, 49.3), (43.6, 48.7)]
URANUS_S = [(44.7, 47.0), (44.0, 47.9), (43.6, 48.7)]
T_TORCH_E = [ALGIERS, (6.0, 36.8), (8.0, 36.9), TUNIS]

K_NORTH = [(36.4, 52.6), (36.28, 52.33)]   # stalled about Ponyri, some 64 km north of Kursk
K_SOUTH = [KHARKIV, (36.6, 50.6), (36.4, 51.1)]
K_KUTUZOV = [(36.1, 53.8), OREL]
K_SMOLENSK = [VYAZMA, SMOLENSK]
K_DNIEPER = [KURSK, (35.9, 50.8), KHARKIV, DNIPRO, ZAPORIZHZHIA]

I_SICILY_SEA = [TUNIS, (10.9, 37.1), (12.6, 36.7), SICILY_LANDING]
I_SICILY_W = [SICILY_LANDING, (13.9, 37.2), PALERMO]
I_SICILY_E = [SICILY_LANDING, (14.7, 37.3), (15.2, 37.8), MESSINA]
I_SALERNO_SEA = [PALERMO, (14.2, 39.2), SALERNO_BEACH]
I_NORTH = [SALERNO_BEACH, (14.25, 40.85), CASSINO, (13.2, 41.6), ROME]
I_ANZIO_SEA = [(14.0, 40.9), (13.3, 41.1), ANZIO]

N_CHANNEL = [(-1.3, 50.75), (-0.9, 50.2), (-0.6, 49.5), NORMANDY_BEACH]
N_LAND = [NORMANDY_BEACH, CAEN, (-0.2, 48.75), (1.2, 48.9), PARIS]
N_CHERBOURG = [(-1.2, 49.3), (-1.4, 49.5), CHERBOURG]

BG_MAIN = [SMOLENSK, MINSK, BIALYSTOK, (21.05, 52.25)]
BG_SOUTH = [LVIV, (22.5, 50.6), (21.7, 50.7)]

D_DRAGOON_SEA = [(8.7, 41.9), (7.5, 42.8), DRAGOON]
D_DRAGOON_LAND = [DRAGOON, (5.8, 44.3), (5.0, 45.2), LYON]
D_PURSUIT = [PARIS, BRUSSELS, AACHEN]
D_MARKET = [MARKET_GARDEN, (5.7, 51.7), ARNHEM]
D_BALKANS = [BUCHAREST, (22.4, 44.6), BELGRADE, (19.8, 46.1), BUDAPEST_V]

BU_GERMAN = [(6.4, 50.1), (5.2, 50.2), (4.9, 50.4), (4.4, 51.2)]

V_ZHUKOV = [WARSAW, LODZ, POZNAN, KUSTRIN]
V_KONEV = [(21.7, 50.7), KRAKOW, WROCLAW]
V_PRUSSIA = [(21.8, 53.0), (21.0, 54.0), KONIGSBERG]

E_ZHUKOV = [SEELOW, (13.9, 52.5), BERLIN]
E_KONEV = [(14.8, 51.5), (13.9, 51.9), (13.4, 52.3), BERLIN]
E_WEST = [(7.5, 51.4), (10.0, 51.5), TORGAU]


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
GERMANY_1939 = _hull(HAMBURG, KIEL, COLOGNE, MUNICH, SALZBURG, VIENNA, PRAGUE, WROCLAW, KONIGSBERG, GDANSK, BERLIN, km=20)
POLAND_GERMAN = _hull(POZNAN, GDANSK, WARSAW, LUBLIN, KRAKOW, km=25)
SOVIET_POLAND = _hull(VILNIUS, BIALYSTOK, BREST_LITOVSK, LVIV, (25.5, 50.0), (27.5, 53.0), km=25)
BALTICS_1940 = _hull(TALLINN, RIGA, LIEPAJA, VILNIUS, km=25)
DENMARK = _hull(COPENHAGEN, AARHUS, FLENSBURG, km=25)
NORWAY = merge_rings(_hull(OSLO, (8.0, 58.15), BERGEN, km=35), _hull(BERGEN, (5.2, 62.0), TRONDHEIM, km=35),
                     _hull(TRONDHEIM, (12.5, 66.5), NARVIK, km=35))
LOWLANDS = _hull(AMSTERDAM, ROTTERDAM, BRUSSELS, LUXEMBOURG, LILLE, DUNKIRK, km=25)
NL_NORTH = _hull(AMSTERDAM, ROTTERDAM, ARNHEM, km=15)   # Netherlands still held after Market Garden failed
RHINELAND_44 = _hull(COLOGNE, (6.4, 50.1), (6.64, 49.75), (7.0, 49.23), (7.6, 50.36), km=15)  # west of the Rhine, held until 1945
FRANCE_OCC = merge_rings(
    _hull(LILLE, DUNKIRK, PARIS, CAEN, CHERBOURG, SEDAN, REIMS, STRASBOURG, km=25),
    _hull(CAEN, CHERBOURG, BREST_FR, NANTES, PARIS, km=25),
    _hull(PARIS, NANTES, BORDEAUX, (-1.78, 43.37), (1.7, 46.8), km=25),
)
VICHY_ZONE = _hull(VICHY, LYON, MARSEILLE, TOULON, TOULOUSE, PERPIGNAN, km=25)
BALKANS_41 = merge_rings(
    _hull(BELGRADE, ZAGREB, SARAJEVO, SPLIT, SKOPJE, TIRANA, km=25),
    _hull(SKOPJE, THESSALONIKI, ATHENS, PATRAS, TIRANA, km=25),
    _hull(CHANIA, HERAKLION, km=25),
)
USSR_SEP41 = _hull(TALLINN, PSKOV, SMOLENSK, KYIV, ODESSA, LVIV, RIGA, VILNIUS, MINSK, km=25)
USSR_DEC41 = merge_rings(
    _hull(TALLINN, PSKOV, VYAZMA, BRYANSK, KHARKIV, DNIPRO, ODESSA, LVIV, RIGA, VILNIUS, km=25),
    _hull(SEVASTOPOL, (35.4, 45.2), km=40),
)
USSR_AUG42 = merge_rings(
    _hull(TALLINN, PSKOV, VYAZMA, OREL, VORONEZH, STALINGRAD, MAYKOP, NOVOROSSIYSK, ODESSA, LVIV, RIGA, VILNIUS, km=25),
    _hull(SEVASTOPOL, (35.4, 45.2), km=40),
)
USSR_FEB43 = merge_rings(
    _hull(TALLINN, PSKOV, VYAZMA, OREL, KHARKIV, ZAPORIZHZHIA, ODESSA, LVIV, RIGA, VILNIUS, km=25),
    _hull(SEVASTOPOL, (35.4, 45.2), km=40),
)
USSR_AUG43 = merge_rings(
    _hull(TALLINN, PSKOV, SMOLENSK, BRYANSK, KHARKIV, ZAPORIZHZHIA, ODESSA, LVIV, RIGA, VILNIUS, km=25),
    _hull(SEVASTOPOL, (35.4, 45.2), km=40),
)
ITALY_43 = _hull(MILAN, GENOA, LIVORNO, ROME, CASSINO, TRIESTE, VENICE, km=25)
ITALY_GOTHIC = _hull(MILAN, GENOA, BOLOGNA, VENICE, TRIESTE, FLORENCE, km=25)
FRANCE_E_44 = _hull(STRASBOURG, SEDAN, REIMS, LUXEMBOURG, LILLE, km=20)
POLAND_44 = _hull(KONIGSBERG, WARSAW, KRAKOW, LODZ, POZNAN, GDANSK, km=25)
BALTIC_44 = _hull(TALLINN, RIGA, LIEPAJA, (27.0, 57.5), km=25)
BALKANS_44 = merge_rings(_hull(ZAGREB, SARAJEVO, SPLIT, km=25), _hull(BUDAPEST_V, VIENNA, ZAGREB, (21.6, 47.9), km=25))
GERMANY_45 = _hull(HAMBURG, KIEL, COLOGNE, MUNICH, SALZBURG, VIENNA, PRAGUE, DRESDEN, BERLIN, KUSTRIN, km=20)
POCKET_BERLIN = buffer_ring(BERLIN, 25)
POCKET_NORTH = _hull(HAMBURG, KIEL, FLENSBURG, km=30)
POCKET_SOUTH = _hull(MUNICH, SALZBURG, PRAGUE, km=30)
POCKET_COURLAND = buffer_ring(LIEPAJA, 40)

SOVIET_GAINS_39 = merge_rings(SOVIET_POLAND)
SOVIET_GAINS_40 = merge_rings(SOVIET_POLAND, BALTICS_1940)
AX_1939 = merge_rings(GERMANY_1939, POLAND_GERMAN)
AX_APR40 = merge_rings(AX_1939, DENMARK, NORWAY)
AX_JUN40 = merge_rings(AX_APR40, LOWLANDS, FRANCE_OCC)
AX_1941 = merge_rings(AX_JUN40, BALKANS_41)
AX_SEP41 = merge_rings(AX_1941, USSR_SEP41)
AX_DEC41 = merge_rings(AX_1941, USSR_DEC41)
AX_AUG42 = merge_rings(AX_1941, USSR_AUG42)
AX_FEB43 = merge_rings(AX_1941, USSR_FEB43)
AX_MAY43 = merge_rings(AX_FEB43, VICHY_ZONE)
AX_AUG43 = merge_rings(AX_1941, VICHY_ZONE, USSR_AUG43)
AX_ITALY43 = merge_rings(AX_AUG43, ITALY_43)
AX_AUG44 = merge_rings(GERMANY_1939, POLAND_44, DENMARK, NORWAY, LOWLANDS, FRANCE_E_44, ITALY_GOTHIC, BALKANS_41, BALTIC_44)
AX_DEC44 = merge_rings(GERMANY_1939, POLAND_44, DENMARK, NORWAY, NL_NORTH, RHINELAND_44, ITALY_GOTHIC, BALKANS_44, POCKET_COURLAND)
AX_FEB45 = merge_rings(GERMANY_45, DENMARK, NORWAY, NL_NORTH, ITALY_GOTHIC, BALKANS_44, POCKET_COURLAND,
                       _hull(KONIGSBERG, (21.0, 54.0), km=30))
AX_END = merge_rings(POCKET_BERLIN, POCKET_NORTH, POCKET_SOUTH, POCKET_COURLAND, DENMARK, NORWAY, ITALY_GOTHIC)

LIBYA_40 = _hull(TRIPOLI, SIRTE, EL_AGHEILA, BENGHAZI, TOBRUK, BARDIA, SIDI_BARRANI, km=35)
LIBYA_41 = _hull(TRIPOLI, SIRTE, EL_AGHEILA, BENGHAZI, TOBRUK, HALFAYA, km=35)
LIBYA_42 = _hull(TRIPOLI, SIRTE, EL_AGHEILA, BENGHAZI, TOBRUK, MERSA_MATRUH, EL_ALAMEIN, km=35)
LIBYA_43 = merge_rings(_hull(TRIPOLI, (11.5, 33.1), km=35), buffer_ring(TUNIS, 90))
FRENCH_NA = _hull(CASABLANCA, ORAN, ALGIERS, km=60)
BRITAIN_AIR = _hull(LONDON, DUNKIRK, CAEN, (-1.4, 50.9), km=30)
BEACHHEAD = _hull(CHERBOURG, CAEN, NORMANDY_BEACH, (-1.2, 49.3), km=15)
ALLIED_ITALY_43 = merge_rings(_hull(PALERMO, MESSINA, SICILY_LANDING, km=30), _hull(SALERNO_BEACH, (14.25, 40.85), (16.0, 39.3), km=30))
ALLIED_ITALY_44 = merge_rings(_hull(PALERMO, MESSINA, SICILY_LANDING, km=30),
                              _hull(ROME, CASSINO, SALERNO_BEACH, ANZIO, (16.0, 39.3), (16.2, 38.2), km=30))
ALLIED_FRANCE_44 = _hull(PARIS, CAEN, CHERBOURG, BREST_FR, NANTES, km=30)
ALLIED_FRANCE_SEP = merge_rings(ALLIED_FRANCE_44, _hull(PARIS, BORDEAUX, NANTES, km=30), _hull(DRAGOON, LYON, MARSEILLE, km=30),
                                _hull(BRUSSELS, PARIS, AACHEN, km=25))
RED_ARMY_44 = merge_rings(_hull(MINSK, BIALYSTOK, LVIV, KYIV, km=25), _hull(VILNIUS, BIALYSTOK, MINSK, km=25))
RED_ARMY_AUTUMN = merge_rings(RED_ARMY_44, _hull(BUCHAREST, BELGRADE, BUDAPEST_V, km=30))
RED_ARMY_JAN45 = _hull(WARSAW, LODZ, POZNAN, KRAKOW, WROCLAW, KUSTRIN, km=25)

NAZI_GERMANY = ("Nazi Germany", "Q7318")
SOVIET_UNION = ("Soviet Union", "Q15180")
UNITED_KINGDOM = ("United Kingdom", "Q145")
UNITED_STATES = ("United States", "Q30")
ITALY = ("Kingdom of Italy", "Q172579")
POLAND = ("Second Polish Republic", "Q207272")
FRANCE3 = ("French Third Republic", "Q70802")
VICHY_FRANCE = ("Vichy France", "Q69808")


def p(*names_roles, **kw) -> list[dict]:
    """Polity chips: pass (name, qid, role) triples; all drawn from OpenHistoricalMap."""
    return [ent(n, q, role=r, show=True) for n, q, r in names_roles]


CHRONICLE = "world-war-ii-in-europe-and-africa-c-1939-1945-ce"
CHRONICLE_ENTRIES = {
    "poland": 0, "phoney-war": 10, "france": 14, "britain": 19, "mediterranean": 30,
    "moscow": 48, "alamein": 62, "tunisia": 63, "italy": 74, "bagration": 87,
    "autumn-1944": 96, "bulge": 100, "vistula-oder": 103, "berlin": 113,
}


def build() -> dict:
    st = Story()
    vis: set[str] = set()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    def go(uid: str, at, start=None, via=(), label: str | None = None, move: str = "march", **kw) -> None:
        """Place or move a unit; every move is a reconstruction."""
        if start is not None:
            st.put(uid, start=start, move=move, via=list(via), at=at, mlabel=label, **kw)
            conj()
        else:
            st.put(uid, at=at, **kw)
        vis.add(uid)

    def keep(*uids: str) -> None:
        """Hide every visible unit not listed."""
        for uid in sorted(vis - set(uids)):
            st.hide(uid)
            vis.discard(uid)

    # 1 ── September–October 1939
    st.step("poland", "Poland falls", "1 September – 6 October 1939", """
        Germany attacked Poland on 1 September 1939, beginning at Westerplatte beside Danzig, after staging
        border incidents as a pretext. Britain and France declared war on 3 September but sent no direct help.
        By 8 September German troops stood in the suburbs of Warsaw; a Polish counter-offensive to the west
        halted them for some days before it was outflanked and encircled. On 17 September, two days after a
        cease-fire with Japan, the Soviet Union invaded from the east. The Warsaw garrison gave up on 27
        September and the last large Polish unit on 6 October. Germany annexed the west and occupied the centre;
        the Soviets took the east.""",
        date=when(1939, 9, 1, end=(1939, 10, 6)), camera={"center": [20.5, 52.3], "zoom": 5.3},
        entities=p((*NAZI_GERMANY, "invaded 1 September"), (*POLAND, "attacked from west, north and south"), (*SOVIET_UNION, "invaded 17 September"))
        + [ent("Invasion of Poland", "Q150812", role="1 September – 6 October 1939"), ent("Adolf Hitler", "Q352", role="German leader"),
           ent("Joseph Stalin", "Q855", role="Soviet leader")])
    st.state("axis-europe", active=True, area=AX_1939)
    st.state("soviet-gains", active=True, area=SOVIET_GAINS_39)
    for fid in ("berlin", "warsaw", "westerplatte", "moscow-city"):
        st.state(fid, active=True)
    st.state("poland-west", active=True, line=_line(P_WEST))
    st.state("poland-north", active=True, line=_line(P_NORTH))
    st.state("poland-south", active=True, line=_line(P_SOUTH))
    st.state("soviet-poland-n", active=True, line=_line(P_SOVIET_N))
    st.state("soviet-poland-s", active=True, line=_line(P_SOVIET_S))
    go("german-poland", offset(WARSAW, east=-15_000, north=0), start=offset(POZNAN, east=-40_000, north=0),
       via=[POZNAN, LODZ], label="from three sides", state="engaged")
    go("red-army-poland", offset(BREST_LITOVSK, east=-10_000, north=0), start=offset(MINSK, east=0, north=20_000),
       via=[(25.8, 53.6), BIALYSTOK], label="17 September")
    st.note(offset(WARSAW, east=-120_000, north=60_000), "Warsaw surrenders 27 September", "capture")

    # 2 ── September 1939 – June 1940
    st.step("phoney-war", "The Phoney War and Norway", "September 1939 – June 1940", """
        For eight months the Western Allies and Germany scarcely fought on land. France made a cautious probe
        into the Saarland, Britain and France began a naval blockade, and Germany answered with U-boat warfare,
        which later escalated into the Battle of the Atlantic. In the east the Soviet Union forced bases on the Baltic states
        and in November attacked Finland; the Winter War ended in March 1940 with Finnish concessions. On 9 April
        Germany struck Denmark and Norway to protect Swedish iron ore: Denmark gave in after six hours and Norway
        was conquered within two months despite Allied help. The failure there cost Chamberlain his office, and
        Churchill replaced him on 10 May.""",
        date=when(1939, 9, 3, end=(1940, 6, 10)), camera={"center": [13.0, 62.0], "zoom": 4.0},
        entities=p((*NAZI_GERMANY, "occupied Denmark and Norway"), (*UNITED_KINGDOM, "declared war 3 September"), (*FRANCE3, "declared war 3 September"),
                   (*SOVIET_UNION, "Baltic bases, Winter War"))
        + [ent("Phoney War", "Q190882", role="September 1939 – May 1940"), ent("Operation Weserübung", "Q150939", role="Denmark and Norway, April 1940"),
           ent("Winston Churchill", "Q8016", role="prime minister from 10 May 1940")])
    st.state("axis-europe", area=AX_APR40)
    st.state("soviet-gains", area=SOVIET_GAINS_40)
    for fid in ("poland-west", "poland-north", "poland-south", "soviet-poland-n", "soviet-poland-s"):
        st.state(fid, active=False)
    for fid in ("oslo", "copenhagen", "narvik", "bergen"):
        st.state(fid, active=True)
    st.state("norway-oslo", active=True, line=_sea(NOR_OSLO))
    st.state("norway-west", active=True, line=_sea(NOR_WEST, NOR_COAST))
    keep()
    go("kriegsmarine-norway", offset(OSLO, east=-5_000, north=-25_000), start=offset(KIEL, east=5_000, north=10_000), move="sail",
       via=NOR_OSLO[1:-1], label="9 April: Oslo, Bergen, Narvik")
    go("allies-norway", offset(NARVIK, east=-20_000, north=-15_000), state="engaged")
    st.note(offset(COPENHAGEN, east=40_000, north=60_000), "Denmark capitulates after six hours", "capture")

    # 3 ── May–June 1940
    st.step("france", "The fall of France and Dunkirk", "10 May – 25 June 1940", """
        On 10 May 1940 Germany attacked Belgium, the Netherlands and Luxembourg and went round the Maginot Line
        through the Ardennes, which the Allies had wrongly judged impassable to armour. Fast columns reached the
        Channel and trapped the main Allied armies in Belgium and north-west France. More than 340,000 Allied
        troops were taken off at Dunkirk by early June, leaving almost all their equipment. Italy declared war
        on 10 June, Paris fell on 14 June, and France signed an armistice on 22 June: German and Italian
        occupation zones, and an unoccupied state at Vichy. In June the Soviet Union also occupied Estonia,
        Latvia and Lithuania.""",
        date=when(1940, 5, 10, end=(1940, 6, 25)), camera={"center": [4.0, 49.5], "zoom": 5.5},
        entities=p((*NAZI_GERMANY, "attacked 10 May"), (*FRANCE3, "defeated; armistice 22 June"), (*UNITED_KINGDOM, "evacuated from Dunkirk"),
                   (*ITALY, "declared war 10 June"))
        + [ent("Battle of France", "Q151340", role="10 May – 25 June 1940"), ent("Operation Dynamo", "Q911972", role="Dunkirk evacuation")])
    st.state("axis-europe", area=AX_JUN40)
    for fid in ("norway-oslo", "norway-west", "oslo", "copenhagen", "narvik", "bergen"):
        st.state(fid, active=False)
    for fid in ("paris", "dunkirk", "sedan"):
        st.state(fid, active=True)
    st.state("dunkirk-site", active=True, state="contested")
    st.state("france-ardennes", active=True, line=_line(F_ARDENNES))
    st.state("france-north", active=True, line=_line(F_NORTH))
    st.state("france-paris", active=True, line=_line(F_PARIS))
    st.state("dynamo", active=True, line=_sea(DYNAMO))
    keep()
    go("wehrmacht-west", offset(F_ARDENNES[-1], east=-3_000, north=-4_000), start=offset(COLOGNE, east=0, north=10_000), via=F_ARDENNES[1:-1],
       label="through the Ardennes to the Channel")
    go("allied-armies-belgium", offset(LILLE, east=15_000, north=10_000), state="engaged")
    go("dunkirk-fleet", offset(DUNKIRK, east=15_000, north=10_000), start=offset((1.35, 51.1), east=0, north=-5_000), move="sail",
       via=DYNAMO[1:][::-1][1:], label="340,000 taken off")
    st.note(offset(PARIS, east=-70_000, north=-30_000), "Paris falls 14 June; armistice 22 June", "capture")

    # 4 ── July 1940 – May 1941
    st.step("britain", "The Battle of Britain and the Blitz", "July 1940 – May 1941", """
        With France beaten, Germany turned on Britain. The air battle opened in early July with attacks on
        shipping and harbours, and from August the Luftwaffe tried to win control of the skies. It could not
        defeat RAF Fighter Command, so the planned invasion was postponed indefinitely. Night raids on London
        and other cities, the Blitz, went on until May 1941 without crippling the British war effort. At sea,
        U-boats working from captured French ports preyed on British shipping, though the Home Fleet sank the
        battleship Bismarck on 27 May 1941. The United States traded destroyers for British bases, and
        Roosevelt promoted Lend-Lease aid to support the British war effort.""",
        date=when(1940, 7, 10, end=(1941, 5, 27)), camera={"center": [-5.5, 50.0], "zoom": 4.8},
        entities=p((*NAZI_GERMANY, "air offensive against Britain"), (*UNITED_KINGDOM, "held"), (*UNITED_STATES, "destroyers, Lend-Lease"))
        + [ent("Battle of Britain", "Q154720", role="10 July – 31 October 1940"), ent("Franklin D. Roosevelt", "Q8007", role="American president")])
    for fid in ("dunkirk-site", "france-ardennes", "france-north", "france-paris", "dynamo", "sedan"):
        st.state(fid, active=False)
    st.state("london", active=True)
    st.state("britain-air", active=True, state="contested")
    keep()
    go("luftwaffe", offset(DUNKIRK, east=-60_000, north=-30_000), state="engaged")
    go("raf", offset(LONDON, east=20_000, north=-25_000), state="engaged")
    st.note(offset(BREST_FR, east=-650_000, north=0), "Bismarck sunk in the Atlantic, 27 May 1941", "event")

    # 5 ── September 1940 – June 1941
    st.step("mediterranean", "Libya, Greece and Crete", "September 1940 – June 1941", """
        Italy besieged Malta from June 1940, took British Somaliland, and in September pushed into Egypt.
        In December the British struck back in Operation Compass, destroying the Italian Tenth Army, and by early
        February 1941 had taken eastern Libya. Italy's October attack on Greece had failed, and Germany sent
        Rommel's Afrika Korps to Africa: from late March it drove the Commonwealth back to western Egypt and
        besieged Tobruk. On 6 April Germany and Italy invaded Yugoslavia and Greece, and both were beaten within
        the month; an airborne assault took Crete at the end of May. Armed resistance soon emerged in Yugoslavia
        and Greece.""",
        date=when(1940, 9, end=(1941, 6)), camera={"center": [22.0, 36.0], "zoom": 4.6},
        entities=p((*NAZI_GERMANY, "Afrika Korps, Balkans, Crete"), (*ITALY, "Egypt, Greece, Libya"), (*UNITED_KINGDOM, "Compass; Tobruk"))
        + [ent("Operation Compass", "Q696018", role="December 1940 – February 1941"), ent("Siege of Tobruk", "Q611089", role="April – November 1941"),
           ent("Battle of Greece", "Q2888837", role="April 1941"), ent("Invasion of Yugoslavia", "Q697842", role="6–18 April 1941"),
           ent("Battle of Crete", "Q153316", role="airborne, from 20 May 1941")])
    st.state("axis-europe", area=AX_1941)
    st.state("axis-africa", active=True, area=LIBYA_40)
    for fid in ("london", "britain-air"):
        st.state(fid, active=False)
    for fid in ("tripoli", "benghazi", "athens", "belgrade"):
        st.state(fid, active=True)
    st.state("tobruk-site", active=True, state="contested")
    st.state("crete-site", active=True, state="contested")
    st.state("compass-line", active=True, line=_line(M_COMPASS))
    st.state("rommel-line", active=True, line=_line(M_ROMMEL))
    st.state("balkan-greece", active=True, line=_line(M_GREECE))
    st.state("balkan-yugoslavia", active=True, line=_line(M_YUGO))
    st.state("crete-air", active=True, line=_line(M_CRETE))
    keep()
    go("commonwealth-desert", offset(TOBRUK, east=-8_000, north=-3_000), start=offset(SIDI_BARRANI, east=-5_000, north=-5_000),
       via=M_COMPASS[1:-1], label="Compass: eastern Libya taken")
    go("afrika-korps", offset(HALFAYA, east=-25_000, north=15_000), start=offset(TRIPOLI, east=10_000, north=-5_000), via=M_ROMMEL[1:-1],
       label="from March 1941")
    go("axis-balkans", offset(ATHENS, east=15_000, north=10_000), start=offset((23.3, 42.7), east=0, north=10_000), via=M_GREECE[1:-1],
       label="6 April: Yugoslavia and Greece")
    go("allies-greece", offset(THESSALONIKI, east=-5_000, north=-30_000), state="engaged")
    st.note(offset(CRETE_BATTLE, east=-90_000, north=-60_000), "Crete falls to an airborne assault", "capture")

    # 6 ── June–September 1941
    st.step("barbarossa", "Barbarossa", "22 June – September 1941", """
        On 22 June 1941 Germany, with Italy and Romania and soon Finland and Hungary, invaded the Soviet Union in
        Operation Barbarossa, aiming at the Baltic, Moscow and Ukraine. Great encirclements at Minsk, Smolensk
        and Uman cost the Red Army immense losses, though over 1,500 factories were moved east. In mid-August
        the German command halted a depleted Army Group Centre and sent part of it south and north; the
        Kiev offensive then trapped four Soviet armies. The Wehrmacht murdered or starved Soviet prisoners:
        2.8 million had died by the end of that winter. Britain and the Soviet Union became allies in July.""",
        date=when(1941, 6, 22, end=(1941, 9, 26)), camera={"center": [28.0, 54.0], "zoom": 4.9},
        entities=p((*NAZI_GERMANY, "attacked 22 June"), (*SOVIET_UNION, "invaded"), (*UNITED_KINGDOM, "allied with the USSR from July"))
        + [ent("Operation Barbarossa", "Q83055", role="22 June – 5 December 1941"), ent("Battle of Smolensk", "Q162357", role="July – September 1941"),
           ent("Battle of Kiev", "Q162284", role="August – September 1941; four armies lost")])
    st.state("axis-europe", area=AX_SEP41)
    st.state("soviet-gains", active=False)
    st.state("axis-africa", active=False)
    for fid in ("compass-line", "rommel-line", "balkan-greece", "balkan-yugoslavia", "crete-air", "tobruk-site", "crete-site", "tripoli", "benghazi", "athens", "belgrade"):
        st.state(fid, active=False)
    for fid in ("riga", "minsk", "smolensk-site", "kiev-site", "moscow-city"):
        st.state(fid, active=True)
    st.state("barbarossa-north", active=True, line=_line(B_NORTH))
    st.state("barbarossa-centre", active=True, line=_line(B_CENTRE))
    st.state("barbarossa-south", active=True, line=_line(B_SOUTH))
    keep()
    go("ag-north", offset(PSKOV, east=15_000, north=20_000), start=offset(KONIGSBERG, east=-10_000, north=10_000), via=B_NORTH[1:-1], label="Army Group North")
    go("ag-centre", offset(SMOLENSK, east=-20_000, north=0), start=offset(BREST_LITOVSK, east=-10_000, north=0), via=B_CENTRE[1:-1], label="Army Group Centre")
    go("ag-south", offset(KYIV, east=-8_000, north=-6_000), start=offset(LUBLIN, east=-10_000, north=0), via=B_SOUTH[1:-1], label="Army Group South")
    go("red-army-west", offset(MINSK, east=40_000, north=0), state="engaged")
    st.note(offset(KYIV, east=60_000, north=-60_000), "Four Soviet armies encircled at Kiev", "death")

    # 7 ── September 1941 – January 1942
    st.step("moscow", "Leningrad and Moscow", "September 1941 – January 1942", """
        By October the Axis had gained its aims in Ukraine and the Baltic, and only the sieges of Leningrad,
        begun on 8 September and lasting until January 1944, and of Sevastopol continued. A renewed drive on
        Moscow, in worsening weather, brought the German army almost to the outer suburbs before the exhausted
        troops had to stop. On 5 December freshly mobilised Soviet reserves, now level in number with the
        Axis, counter-attacked along the whole front and threw the Germans back 100 to 250 kilometres. The
        blitzkrieg phase of the war in Europe was over: the Axis campaign had failed in its main objectives, and two
        key cities remained in Soviet hands.""",
        date=when(1941, 9, 8, end=(1942, 1)), camera={"center": [34.0, 56.0], "zoom": 5.0},
        entities=p((*NAZI_GERMANY, "Moscow offensive fails"), (*SOVIET_UNION, "counter-offensive 5 December"))
        + [ent("Battle of Moscow", "Q151290", role="2 October 1941 – 7 January 1942"), ent("Siege of Leningrad", "Q151860", role="8 September 1941 – 27 January 1944"),
           ent("Siege of Sevastopol", "Q154860", role="from 30 October 1941")])
    st.state("axis-europe", area=AX_DEC41)
    for fid in ("barbarossa-north", "barbarossa-south", "riga", "minsk", "smolensk-site", "kiev-site"):
        st.state(fid, active=False)
    st.state("barbarossa-centre", line=_line(B_CENTRE, B_MOSCOW))
    st.state("moscow-battle", active=True, state="contested")
    st.state("leningrad-site", active=True, state="contested")
    st.state("sevastopol-site", active=True, state="contested")
    st.state("soviet-december", active=True, line=_line(B_COUNTER))
    keep()
    go("ag-centre", offset(MOSCOW, east=-70_000, north=0), start=offset(SMOLENSK, east=-20_000, north=0), via=B_MOSCOW[1:-1], label="almost to the suburbs")
    go("red-army-moscow", offset(MOSCOW, east=-18_000, north=-5_000), state="engaged")
    st.note(offset(LENINGRAD, east=60_000, north=-30_000), "Leningrad besieged from 8 September", "event")

    # 8 ── May–November 1942
    st.step("alamein", "Gazala to El Alamein", "May – November 1942", """
        In North Africa the pendulum swung again. Operation Crusader at the end of 1941 had driven the Axis back to
        El Agheila, but in early 1942 Rommel advanced once more, took Tobruk after the Battle of Gazala and
        pursued the Eighth Army into Egypt. At El Alamein the British stood and fought two defensive battles,
        and the Axis advance was stopped. On 23 October Montgomery's Eighth Army attacked in the Second Battle of
        El Alamein, broke the Axis army and began a drive west across Libya. In August a convoy had fought
        through, at high cost, to supply besieged Malta.""",
        date=when(1942, 5, 26, end=(1942, 11, 11)), camera={"center": [24.0, 31.5], "zoom": 5.4},
        entities=p((*NAZI_GERMANY, "Afrika Korps"), (*ITALY, "Axis in Libya"), (*UNITED_KINGDOM, "Eighth Army"))
        + [ent("Operation Crusader", "Q327085", role="November – December 1941"), ent("Battle of Gazala", "Q327035", role="26 May – 21 June 1942"),
           ent("Second Battle of El Alamein", "Q153376", role="23 October – 4 November 1942")])
    st.state("axis-europe", area=AX_AUG42)
    st.state("moscow-battle", active=False)
    for fid in ("leningrad-site", "sevastopol-site", "soviet-december", "barbarossa-centre", "moscow-city"):
        st.state(fid, active=False)
    st.state("axis-africa", active=True, area=LIBYA_42)
    for fid in ("tobruk", "benghazi", "tripoli"):
        st.state(fid, active=True)
    st.state("gazala-site", active=True, state="contested")
    st.state("alamein-site", active=True, state="contested")
    st.state("axis-gazala", active=True, line=_line(A_GAZALA))
    keep()
    go("afrika-korps", offset(EL_ALAMEIN, east=-25_000, north=-10_000), start=offset(EL_AGHEILA, east=10_000, north=10_000), via=A_GAZALA[1:-1],
       label="Tobruk taken; stopped at El Alamein")
    go("eighth-army", offset(EL_ALAMEIN, east=15_000, north=-10_000), start=offset(GAZALA, east=-10_000, north=0),
       via=[TOBRUK, MERSA_MATRUH], label="falls back to Egypt", state="engaged", move="retreat")
    st.note(offset(EL_ALAMEIN, east=-130_000, north=60_000), "23 October: the Eighth Army attacks", "clash")

    # 9 ── June 1942 – February 1943
    st.step("stalingrad", "Stalingrad", "June 1942 – 2 February 1943", """
        In June 1942 Germany opened its summer offensive in southern Russia to seize the oil of the Caucasus. Army
        Group A struck from the lower Don towards the oil fields, while Army Group B headed for the Volga to guard
        its flank and cut Soviet communications; Sevastopol fell in early July after nearly 250 days of siege.
        The Soviets chose to make their stand at Stalingrad, and by mid-November the Germans had almost taken
        it in street fighting. Then the Red Army struck on 19 November, encircling the German Sixth Army. Starving
        and cut off, it surrendered by early February 1943 and the front was thrown back beyond its summer
        starting line. A Soviet attack at Rzhev, near Moscow, failed.""",
        date=when(1942, 6, end=(1943, 2, 2)), camera={"center": [40.0, 48.5], "zoom": 5.2},
        entities=p((*NAZI_GERMANY, "Sixth Army destroyed"), (*SOVIET_UNION, "held the city; encircled the Sixth Army"))
        + [ent("Battle of Stalingrad", "Q38789", role="17 July 1942 – 2 February 1943"), ent("Operation Uranus", "Q155008", role="encirclement from 19 November 1942")])
    for fid in ("axis-gazala", "gazala-site", "alamein-site", "tobruk", "benghazi", "tripoli"):
        st.state(fid, active=False)
    st.state("axis-africa", active=False)
    st.state("stalingrad-site", active=True, state="contested")
    st.state("rostov", active=True)
    st.state("stalingrad-agb", active=True, line=_line(S_AGB))
    st.state("stalingrad-aga", active=True, line=_line(S_AGA))
    st.state("uranus-north", active=True, line=_line(URANUS_N))
    st.state("uranus-south", active=True, line=_line(URANUS_S))
    keep()
    go("army-group-b", offset(STALINGRAD, east=-15_000, north=5_000), start=offset(KHARKIV, east=10_000, north=0), via=S_AGB[1:-1],
       label="to the Volga", state="engaged")
    go("army-group-a", offset(MAYKOP, east=-10_000, north=15_000), start=offset(ROSTOV, east=-5_000, north=5_000), via=S_AGA[1:-1], label="toward the oil")
    go("red-army-stalingrad", offset(STALINGRAD, east=12_000, north=0), state="engaged")
    go("red-army-uranus", offset(STALINGRAD, east=-70_000, north=-10_000), start=offset(STALINGRAD, east=-70_000, north=100_000),
       via=URANUS_N[1:], label="19 November: encirclement")
    st.note(offset(STALINGRAD, east=60_000, north=-90_000), "Sixth Army surrenders, early February 1943", "capture")

    # 10 ── November 1942 – May 1943
    st.step("tunisia", "Torch and Tunisia", "November 1942 – May 1943", """
        On 8 November 1942 American and British forces landed at Casablanca, Oran and Algiers, intending to race
        for Tunis while the Eighth Army pressed from the east. Casablanca fell after a short siege and Oran
        surrendered after bombardment by British battleships; French North Africa joined the Allies. Hitler answered
        by ordering the occupation of Vichy France, whose forces did not resist but scuttled their fleet. The
        Axis forces in Africa fell back into Tunisia, which the Allies conquered in May 1943. At Casablanca in
        early 1943 they demanded unconditional surrender and chose Sicily as their next objective.""",
        date=when(1942, 11, 8, end=(1943, 5, 13)), camera={"center": [4.0, 34.0], "zoom": 4.5},
        entities=p((*UNITED_STATES, "Torch landings"), (*UNITED_KINGDOM, "Eighth Army; First Army"), (*VICHY_FRANCE, "occupied by Germany, November 1942"),
                   (*NAZI_GERMANY, "held Tunisia until May 1943"))
        + [ent("Operation Torch", "Q194132", role="8–16 November 1942"), ent("Tunisian campaign", "Q852365", role="17 November 1942 – 13 May 1943")])
    st.state("axis-europe", area=AX_MAY43)
    for fid in ("stalingrad-site", "rostov", "stalingrad-agb", "stalingrad-aga", "uranus-north", "uranus-south"):
        st.state(fid, active=False)
    st.state("french-north-africa", active=True, area=FRENCH_NA)
    st.state("axis-africa", active=True, area=LIBYA_43)
    for fid in ("casablanca", "oran", "algiers", "tunis", "vichy"):
        st.state(fid, active=True)
    st.state("torch-route", active=True, line=_line(T_TORCH_E))
    st.state("eighth-army-west", active=True, line=_line(A_EIGHTH))
    keep()
    go("torch-west", offset(CASABLANCA, east=0, north=0), start=offset(CASABLANCA, east=-60_000, north=40_000), move="landing", label="Casablanca")
    go("torch-centre", offset(ORAN, east=0, north=0), start=offset(ORAN, east=30_000, north=60_000), move="landing", label="Oran")
    go("torch-east", offset(TUNIS, east=-80_000, north=-20_000), start=offset(ALGIERS, east=0, north=0), via=T_TORCH_E[1:-1], label="Algiers to Tunis")
    go("eighth-army", offset((11.5, 33.1), east=-5_000, north=0), start=offset(EL_ALAMEIN, east=-25_000, north=-10_000), via=A_EIGHTH[1:-1],
       label="west across Libya")
    go("axis-tunisia", offset(TUNIS, east=-20_000, north=-20_000), start=offset(EL_ALAMEIN, east=-35_000, north=-5_000), via=A_EIGHTH[1:-1][::-1][:0] + A_EIGHTH[1:-1],
       label="into Tunisia", state="engaged", move="retreat")
    st.note(offset(VICHY, east=-20_000, north=40_000), "Germany occupies Vichy France; the fleet scuttled", "event")

    # 11 ── July–August 1943
    st.step("kursk", "Kursk and the turn in the east", "5 July – August 1943", """
        After Stalingrad the Germans struck at Kharkov in mid-February, leaving a salient around Kursk; both sides
        spent the spring preparing. On 5 July Germany attacked the Kursk bulge from north and south, but within a
        week had worn itself out on well-built Soviet defences, and for the first time Hitler broke off an
        operation before it had succeeded. The Allied landing in Sicily, begun on 9 July, weighed on that
        decision. On 12 July the Soviets launched their own offensives, beginning with Operation Kutuzov against
        the rear of the northern pincer. Kursk gave the Red Army the initiative; the hastily fortified Panther-Wotan
        line was broken at Smolensk and on the lower Dnieper.""",
        date=when(1943, 7, 5, end=(1943, 8)), camera={"center": [34.0, 50.5], "zoom": 5.0},
        entities=p((*NAZI_GERMANY, "Operation Citadel"), (*SOVIET_UNION, "initiative from July"))
        + [ent("Battle of Kursk", "Q130861", role="from 5 July 1943")])
    st.state("axis-europe", area=AX_AUG43)
    for fid in ("french-north-africa", "casablanca", "oran", "algiers", "tunis", "vichy", "torch-route", "eighth-army-west"):
        st.state(fid, active=False)
    st.state("axis-africa", active=False)
    for fid in ("kharkiv", "orel"):
        st.state(fid, active=True)
    st.state("kursk-site", active=True, state="contested")
    st.state("kursk-north", active=True, line=_line(K_NORTH))
    st.state("kursk-south", active=True, line=_line(K_SOUTH))
    st.state("kutuzov", active=True, line=_line(K_KUTUZOV))
    st.state("soviet-smolensk", active=True, line=_line(K_SMOLENSK))
    st.state("soviet-dnieper", active=True, line=_line(K_DNIEPER))
    keep()
    go("german-kursk", offset(KURSK, east=3_000, north=70_000), start=offset(OREL, east=0, north=-5_000), label="5 July: Citadel", state="engaged")
    go("red-army-kursk", offset(KURSK, east=10_000, north=-8_000), state="engaged")
    go("red-army-dnieper", offset(ZAPORIZHZHIA, east=30_000, north=15_000), start=offset(KURSK, east=25_000, north=-10_000), via=K_DNIEPER[1:-1],
       label="to the Dnieper")
    st.note(offset(KURSK, east=60_000, north=45_000), "Hitler halts Citadel; Soviets attack 12 July", "event")

    # 12 ── July 1943 – June 1944
    st.step("italy", "Sicily, Italy and Rome", "July 1943 – 4 June 1944", """
        The Allies landed in Sicily on 9 July 1943, which helped bring down Mussolini later that month. On 3
        September they crossed to the mainland, the day Italy agreed to an armistice, announced on 8 September.
        Germany disarmed the Italian
        forces, seized military control of the north and centre, built a series of defensive lines and rescued
        Mussolini, who set up the Italian Social Republic. By mid-November the Allies had reached the main German
        line. In January 1944 they attacked it at Monte Cassino and tried to outflank it with landings at
        Anzio, and after these Axis defeats Rome was liberated on 4 June.""",
        date=when(1943, 7, 9, end=(1944, 6, 4)), camera={"center": [14.0, 40.0], "zoom": 5.4},
        entities=p((*ITALY, "armistice with the Allies"), (*NAZI_GERMANY, "occupied northern and central Italy"), (*UNITED_STATES, "Fifth Army"),
                   (*UNITED_KINGDOM, "Eighth Army"))
        + [ent("Allied invasion of Sicily", "Q217981", role="from 9 July 1943"), ent("Allied invasion of Italy", "Q714777", role="from 3 September 1943"),
           ent("Battle of Monte Cassino", "Q335288", role="17 January – 18 May 1944"), ent("Benito Mussolini", "Q23559", role="deposed; German client")])
    st.state("axis-europe", area=AX_ITALY43)
    for fid in ("kharkiv", "orel", "kursk-site", "kursk-north", "kursk-south", "kutuzov", "soviet-smolensk", "soviet-dnieper"):
        st.state(fid, active=False)
    st.state("allied-italy", active=True, area=ALLIED_ITALY_43)
    for fid in ("palermo", "messina", "rome", "anzio"):
        st.state(fid, active=True)
    st.state("sicily-site", active=True, state="contested")
    st.state("salerno-site", active=True, state="contested")
    st.state("cassino-site", active=True, state="contested")
    st.state("sicily-sea", active=True, line=_sea(I_SICILY_SEA))
    st.state("sicily-west", active=True, line=_line(I_SICILY_W))
    st.state("sicily-east", active=True, line=_line(I_SICILY_E))
    st.state("salerno-sea", active=True, line=_sea(I_SALERNO_SEA))
    st.state("italy-north", active=True, line=_line(I_NORTH))
    st.state("anzio-sea", active=True, line=_sea(I_ANZIO_SEA))
    keep()
    go("allied-med", offset(SICILY_LANDING, east=-5_000, north=5_000), start=offset(TUNIS, east=0, north=-10_000), move="sail", via=I_SICILY_SEA[1:-1],
       label="9 July: Sicily")
    go("german-italy", offset(CASSINO, east=8_000, north=8_000), start=offset(MILAN, east=0, north=-10_000), via=[BOLOGNA, (12.0, 43.5), ROME],
       move="march", label="Germans seize the north and centre", state="ready")
    st.note(offset(ROME, east=-60_000, north=40_000), "Armistice announced 8 September; Germans take the north", "event")

    # 13 ── June–August 1944
    st.step("normandy", "Normandy and the liberation of France", "6 June – 25 August 1944", """
        On 6 June 1944, D-Day, the Western Allies landed in Normandy: nearly 160,000 troops crossed the Channel
        behind a night airborne assault and a deception plan, in the largest seaborne invasion in history. The
        Allies failed to meet their first-day objectives, but the foothold grew, and Cherbourg fell on 26 June and
        Caen on 21 July. A failed German counterattack on 7 August left 50,000 German troops trapped in the
        Falaise pocket. Paris was liberated on 25 August by its own resistance with the Free French, and
        mobile Allied columns began racing across France and Belgium.""",
        date=when(1944, 6, 6, end=(1944, 8, 25)), camera={"center": [0.0, 49.0], "zoom": 6.0},
        entities=p((*UNITED_STATES, "Utah and Omaha"), (*UNITED_KINGDOM, "Sword and Gold"), (*NAZI_GERMANY, "Atlantic Wall; Normandy"))
        + [ent("Normandy landings", "Q16470", role="6 June 1944"), ent("Winston Churchill", "Q8016", role="British prime minister")])
    st.state("axis-europe", area=AX_AUG44)
    for fid in ("sicily-site", "salerno-site", "cassino-site", "sicily-sea", "sicily-west", "sicily-east", "salerno-sea", "italy-north", "anzio-sea",
                "palermo", "messina", "anzio", "rome"):
        st.state(fid, active=False)
    st.state("allied-italy", active=False)
    st.state("normandy-site", active=True, state="contested")
    for fid in ("paris", "caen", "cherbourg"):
        st.state(fid, active=True)
    st.state("allied-bridgehead", active=True, area=BEACHHEAD)
    st.state("normandy-channel", active=True, line=_sea(N_CHANNEL))
    st.state("normandy-cherbourg", active=True, line=_line(N_CHERBOURG))
    st.state("normandy-land", active=True, line=_line(N_LAND))
    keep()
    go("allied-fleet-overlord", offset(NORMANDY_BEACH, east=0, north=18_000), start=offset((-1.3, 50.75), east=0, north=0), move="sail",
       via=N_CHANNEL[1:-1], label="D-Day, 6 June")
    go("allied-normandy", offset(PARIS, east=-50_000, north=5_000), start=offset(NORMANDY_BEACH, east=0, north=0), via=N_LAND[1:-1],
       label="Falaise pocket, then Paris")
    go("german-normandy", offset(CAEN, east=12_000, north=-18_000), state="engaged")
    st.note(offset(CAEN, east=15_000, north=-48_000), "Falaise pocket: 50,000 Germans trapped", "capture")

    # 14 ── June–August 1944
    st.step("bagration", "Operation Bagration", "22 June – 19 August 1944", """
        On 22 June 1944, just over two weeks after D-Day, the Red Army attacked Army Group Centre in Byelorussia,
        and the German front collapsed. The German 4th Army was destroyed, along with most of the 3rd Panzer and
        9th Armies; Soviet forces closed a ring west of Minsk, which fell on 4 July, and reduced the pocket east of
        the city, from which only a fraction of the trapped soldiers escaped. It was the largest defeat in German
        military history, and for the first time in the war Germany had to fight on two major fronts at once. The
        offensive ran on into Lithuania and Poland. The Soviets reached the Vistula, but halted at Warsaw's Praga
        district while the Germans quelled the Warsaw Uprising: an estimated 16,000 members of the resistance were
        killed, and 150,000 to 200,000 Polish civilians died, mostly in mass executions.""",
        date=when(1944, 6, 22, end=(1944, 8, 19)), camera={"center": [25.0, 52.5], "zoom": 5.0},
        entities=p((*SOVIET_UNION, "Bagration"), (*NAZI_GERMANY, "Army Group Centre destroyed"))
        + [ent("Polish Underground State", "Q116080", role="Home Army rising in Warsaw"), ent("Operation Bagration", "Q151052", role="22 June – 19 August 1944"), ent("Warsaw Uprising", "Q1402078", role="from 1 August 1944")])
    st.state("axis-europe", area=AX_AUG44)
    st.state("red-army-gains", active=True, area=RED_ARMY_44)
    for fid in ("normandy-site", "paris", "caen", "cherbourg", "allied-bridgehead", "normandy-channel", "normandy-cherbourg", "normandy-land"):
        st.state(fid, active=False)
    for fid in ("minsk", "warsaw"):
        st.state(fid, active=True)
    st.state("warsaw-uprising", active=True, state="contested")
    st.state("bagration-main", active=True, line=_line(BG_MAIN))
    st.state("bagration-south", active=True, line=_line(BG_SOUTH))
    keep()
    go("red-army-bagration", offset(WARSAW, east=20_000, north=0), start=offset(SMOLENSK, east=0, north=10_000), via=BG_MAIN[1:-1],
       label="Minsk 4 July; the Vistula")
    go("german-centre", offset(MINSK, east=0, north=-10_000), state="destroyed")
    st.note(offset(WARSAW, east=-50_000, north=-60_000), "Soviets halt as the Uprising is quelled", "event")

    # 15 ── August–December 1944
    st.step("autumn-1944", "Southern France, Arnhem and the Balkans", "15 August – December 1944", """
        On 15 August the Western Allies also landed in southern France, in Operation Dragoon, and their columns
        approached the Siegfried Line; in September an airborne thrust through the Netherlands, Market Garden,
        failed to open the way into northern Germany. In the east the Soviet offensive in Romania destroyed the
        German forces there and brought coups in Romania and Bulgaria, which changed sides. In September Soviet
        troops entered Yugoslavia, German Army Groups E and F withdrew from Greece, and Belgrade was freed with
        Tito's Partisans on 20 October. The assault on Hungary began and lasted until Budapest fell in February.""",
        date=when(1944, 8, 15, end=(1944, 12, 15)), camera={"center": [14.0, 47.5], "zoom": 4.7},
        entities=p((*UNITED_STATES, "Dragoon; Market Garden"), (*UNITED_KINGDOM, "Market Garden"), (*SOVIET_UNION, "Romania, Yugoslavia, Hungary"),
                   (*NAZI_GERMANY, "forced out of France and the Balkans"))
        + [ent("Operation Dragoon", "Q221111", role="15 August 1944"), ent("Operation Market Garden", "Q189930", role="17–25 September 1944")])
    st.state("axis-europe", area=AX_DEC44)
    st.state("red-army-gains", area=RED_ARMY_AUTUMN)
    st.state("allied-france", active=True, area=ALLIED_FRANCE_SEP)
    for fid in ("bagration-main", "bagration-south", "warsaw-uprising", "minsk"):
        st.state(fid, active=False)
    for fid in ("belgrade", "lyon", "arnhem"):
        st.state(fid, active=True)
    st.state("dragoon-site", active=True, state="contested")
    st.state("market-site", active=True, state="contested")
    st.state("dragoon-sea", active=True, line=_sea(D_DRAGOON_SEA))
    st.state("dragoon-land", active=True, line=_line(D_DRAGOON_LAND))
    st.state("pursuit", active=True, line=_line(D_PURSUIT))
    st.state("market-line", active=True, line=_line(D_MARKET))
    st.state("balkans-red", active=True, line=_line(D_BALKANS))
    keep()
    go("allied-dragoon", offset(LYON, east=-30_000, north=-50_000), start=offset((8.7, 41.9), east=0, north=0), move="sail",
       via=D_DRAGOON_SEA[1:-1] + D_DRAGOON_LAND[1:-1], label="15 August: southern France")
    go("market-garden", offset(ARNHEM, east=-8_000, north=-6_000), start=offset(MARKET_GARDEN, east=0, north=0), via=D_MARKET[1:-1],
       label="airborne, 17 September", state="engaged")
    go("red-army-balkans", offset(BUDAPEST_V, east=15_000, north=-25_000), start=offset(BUCHAREST, east=20_000, north=20_000), via=D_BALKANS[1:-1],
       label="Romania, Belgrade 20 October, Hungary")
    st.note(offset(BUCHAREST, east=-60_000, north=40_000), "Romania and Bulgaria change sides", "event")

    # 16 ── December 1944 – January 1945
    st.step("bulge", "The Battle of the Bulge", "16 December 1944 – 25 January 1945", """
        On 16 December 1944 Germany attacked through the Ardennes and along the Franco-German border, hoping to
        encircle large Allied forces and seize the port of Antwerp, which might force a political settlement. It
        gained total surprise: the forest sector was thinly held by tired American troops and new replacements,
        and heavy cloud kept the Allied air forces on the ground. The advance pushed a deep bulge into the Allied
        line, but by 16 January 1945 it had been thrown back with none of its strategic aims met, and the fighting
        ended on 25 January. In Italy the Western Allies were still stalled at the German defensive line.""",
        date=when(1944, 12, 16, end=(1945, 1, 25)), camera={"center": [5.8, 50.4], "zoom": 6.6},
        entities=p((*NAZI_GERMANY, "last great offensive in the west"), (*UNITED_STATES, "First Army, thinly held"))
        + [ent("Battle of the Bulge", "Q151018", role="16 December 1944 – 25 January 1945")])
    for fid in ("dragoon-site", "market-site", "dragoon-sea", "dragoon-land", "pursuit", "market-line", "balkans-red", "belgrade", "lyon", "arnhem"):
        st.state(fid, active=False)
    st.state("red-army-gains", active=False)
    st.state("allied-france", active=False)
    st.state("bulge-site", active=True, state="contested")
    st.state("bastogne", active=True)
    st.state("bulge-german", active=True, line=_line(BU_GERMAN))
    keep()
    go("german-bulge", offset(DINANT, east=5_000, north=-2_000), start=offset((6.4, 50.1), east=0, north=0), via=BU_GERMAN[1:2],
       label="toward Antwerp; halted short of the Meuse", state="engaged")
    go("us-first-army", offset(BASTOGNE, east=10_000, north=10_000), state="engaged")
    st.note(offset(BULGE, east=-60_000, north=70_000), "Antwerp, the intended prize, is never reached", "event")

    # 17 ── January–March 1945
    st.step("vistula-oder", "From the Vistula to the Oder", "12 January – March 1945", """
        In mid-January 1945 the Red Army attacked from its Vistula bridgeheads with two fronts under Zhukov and
        Konev against a German Army Group A outnumbered five to one. Kraków, Warsaw and Poznań fell, East Prussia
        was overrun, and in a little over two weeks the Soviets advanced 480 kilometres from the Vistula
        to the Oder. Zhukov halted because of German resistance on his northern flank in Pomerania. Camp
        prisoners were driven west on death marches. At Yalta on 4 February the three leaders agreed the
        occupation of Germany; in February the Soviets entered Silesia and Pomerania while the Western Allies
        closed on the Rhine.""",
        date=when(1945, 1, 12, end=(1945, 3)), camera={"center": [18.0, 52.0], "zoom": 5.3},
        entities=p((*SOVIET_UNION, "Zhukov and Konev"), (*NAZI_GERMANY, "Army Group A broken"))
        + [ent("Vistula-Oder Offensive", "Q159065", role="12 January – 2 February 1945"), ent("Joseph Stalin", "Q855", role="at Yalta, 4 February")])
    st.state("axis-europe", area=AX_FEB45)
    for fid in ("bulge-site", "bastogne", "bulge-german"):
        st.state(fid, active=False)
    st.state("red-army-gains", active=True, area=RED_ARMY_JAN45)
    st.state("krakow", active=True)
    st.state("konigsberg", active=True)
    st.state("vistula-zhukov", active=True, line=_line(V_ZHUKOV))
    st.state("vistula-konev", active=True, line=_line(V_KONEV))
    st.state("vistula-prussia", active=True, line=_line(V_PRUSSIA))
    keep()
    go("zhukov", offset(KUSTRIN, east=15_000, north=0), start=offset(WARSAW, east=0, north=0), via=V_ZHUKOV[1:-1], label="Vistula to the Oder")
    go("konev", offset(WROCLAW, east=0, north=0), start=offset((21.7, 50.7), east=0, north=0), via=V_KONEV[1:-1], label="Silesia")
    go("german-army-group-a", offset(POZNAN, east=-10_000, north=0), state="routed")
    st.note(offset(KUSTRIN, east=10_000, north=-40_000), "The Red Army reaches the Oder", "event")

    # 18 ── April–May 1945
    st.step("berlin", "The fall of Berlin and the German surrender", "16 April – 8 May 1945", """
        When the Soviet offensive resumed on 16 April, two fronts attacked Berlin from the east and south while a
        third overran the Germans to the north; after battles at the Seelow Heights and Halbe the Red Army
        encircled the city. On 20 April Zhukov began
        shelling the city centre, and the Red Army gradually took the whole city. American and Soviet forces met
        at the Elbe on 25 April; Mussolini was killed on 28 April; Hitler killed himself on 30 April; and the
        garrison surrendered on 2 May. In Italy the Germans surrendered at the end of April. Unconditional
        surrender in Europe was signed on 7 and 8 May; Army Group Centre held out in Prague until 11 May.""",
        date=when(1945, 4, 16, end=(1945, 5, 8)), camera={"center": [13.5, 51.8], "zoom": 5.8},
        entities=p((*SOVIET_UNION, "Berlin Strategic Offensive"), (*NAZI_GERMANY, "unconditional surrender"), (*UNITED_STATES, "met the Soviets at the Elbe"),
                   (*UNITED_KINGDOM, "Western Allies in Germany"))
        + [ent("Battle of Berlin", "Q154182", role="16 April – 2 May 1945"), ent("Adolf Hitler", "Q352", role="suicide, 30 April"),
           ent("Benito Mussolini", "Q23559", role="killed by partisans, 28 April")])
    st.state("axis-europe", area=AX_END)
    st.state("red-army-gains", active=False)
    for fid in ("vistula-zhukov", "vistula-konev", "vistula-prussia", "krakow", "konigsberg"):
        st.state(fid, active=False)
    for fid in ("berlin-site", "torgau", "prague"):
        st.state(fid, active=True)
    st.state("berlin-zhukov", active=True, line=_line(E_ZHUKOV))
    st.state("berlin-konev", active=True, line=_line(E_KONEV))
    st.state("elbe-west", active=True, line=_line(E_WEST))
    keep()
    go("zhukov", offset(BERLIN, east=12_000, north=-3_000), start=offset(KUSTRIN, east=15_000, north=0), via=[SEELOW] + E_ZHUKOV[1:-1], label="from the Oder", state="engaged")
    go("konev", offset(BERLIN, east=0, north=-14_000), start=offset(WROCLAW, east=0, north=0), via=[(15.5, 51.3)] + E_KONEV[:-1], label="from the Neisse")
    go("western-allies-45", offset(TORGAU, east=-10_000, north=0), start=offset((7.5, 51.4), east=0, north=0), via=E_WEST[1:-1], label="to the Elbe, 25 April")
    go("german-berlin", offset(BERLIN, east=0, north=3_000), state="destroyed")
    st.note(offset(BOLOGNA, east=-10_000, north=-60_000), "German forces in Italy surrender, end of April", "event")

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
        # regions
        region("axis-europe", "extent", "Axis-held Europe (schematic)", "axis", AX_1939),
        region("soviet-gains", "extent", "Soviet gains, 1939-40", "ussr", SOVIET_GAINS_39),
        region("axis-africa", "front", "Axis-held Libya", "axis", LIBYA_40),
        region("britain-air", "affected", "Air battle over south-east England", "allies", BRITAIN_AIR),
        region("french-north-africa", "extent", "French North Africa joins the Allies", "allies", FRENCH_NA),
        region("allied-italy", "front", "Allied-held southern Italy", "allies", ALLIED_ITALY_43),
        region("allied-bridgehead", "front", "Normandy beachhead", "allies", BEACHHEAD),
        region("allied-france", "extent", "France and Belgium freed", "allies", ALLIED_FRANCE_SEP),
        region("red-army-gains", "front", "Ground retaken by the Red Army", "ussr", RED_ARMY_44),
        # cities (no entity links: labels only)
        city("berlin", BERLIN, "Berlin", "axis"),
        city("warsaw", WARSAW, "Warsaw", "axis"),
        city("moscow-city", MOSCOW, "Moscow", "ussr"),
        city("oslo", OSLO, "Oslo", "axis"),
        city("copenhagen", COPENHAGEN, "Copenhagen", "axis"),
        city("bergen", BERGEN, "Bergen", "axis"),
        city("narvik", NARVIK, "Narvik", "axis"),
        city("paris", PARIS, "Paris", "axis"),
        city("dunkirk", DUNKIRK, "Dunkirk", "allies"),
        city("sedan", SEDAN, "Sedan", "axis"),
        city("london", LONDON, "London", "allies"),
        city("tripoli", TRIPOLI, "Tripoli", "axis"),
        city("benghazi", BENGHAZI, "Benghazi", "axis"),
        city("tobruk", TOBRUK, "Tobruk", "axis"),
        city("athens", ATHENS, "Athens", "axis"),
        city("belgrade", BELGRADE, "Belgrade", "axis"),
        city("riga", RIGA, "Riga", "axis"),
        city("minsk", MINSK, "Minsk", "ussr"),
        city("rostov", ROSTOV, "Rostov", "ussr"),
        city("casablanca", CASABLANCA, "Casablanca", "allies"),
        city("oran", ORAN, "Oran", "allies"),
        city("algiers", ALGIERS, "Algiers", "allies"),
        city("tunis", TUNIS, "Tunis", "axis"),
        city("vichy", VICHY, "Vichy", "axis"),
        city("kharkiv", KHARKIV, "Kharkov", "axis"),
        city("orel", OREL, "Orel", "axis"),
        city("palermo", PALERMO, "Palermo", "allies"),
        city("messina", MESSINA, "Messina", "allies"),
        city("rome", ROME, "Rome", "axis"),
        city("anzio", ANZIO, "Anzio", "allies"),
        city("caen", CAEN, "Caen", "axis"),
        city("cherbourg", CHERBOURG, "Cherbourg", "axis"),
        city("lyon", LYON, "Lyon", "axis"),
        city("arnhem", ARNHEM, "Arnhem", "axis"),
        city("bastogne", BASTOGNE, "Bastogne", "allies"),
        city("krakow", KRAKOW, "Kraków", "axis"),
        city("konigsberg", KONIGSBERG, "Königsberg", "axis"),
        city("torgau", TORGAU, "Torgau", "allies"),
        city("prague", PRAGUE, "Prague", "axis"),
        # sites
        {"id": "westerplatte", "kind": "site", "label": "Westerplatte, 1 September 1939", "at": list(WESTERPLATTE), "active": False},
        site("dunkirk-site", DUNKIRK_BATTLE, "Dunkirk, May-June 1940", "Operation Dynamo", "Q911972"),
        site("tobruk-site", TOBRUK_SIEGE, "Siege of Tobruk, 1941", "Siege of Tobruk", "Q611089"),
        site("crete-site", CRETE_BATTLE, "Crete, May 1941", "Battle of Crete", "Q153316"),
        site("smolensk-site", SMOLENSK_BATTLE, "Smolensk, 1941", "Battle of Smolensk", "Q162357"),
        site("kiev-site", KYIV, "Kiev, 1941", "Battle of Kiev", "Q162284"),
        site("moscow-battle", MOSCOW, "Battle of Moscow, 1941", "Battle of Moscow", "Q151290"),
        site("leningrad-site", LENINGRAD, "Leningrad besieged, 1941-44", "Siege of Leningrad", "Q151860"),
        site("sevastopol-site", SEVASTOPOL, "Sevastopol, 1941-42", "Siege of Sevastopol", "Q154860"),
        site("gazala-site", GAZALA, "Gazala, May-June 1942", "Battle of Gazala", "Q327035"),
        site("alamein-site", EL_ALAMEIN, "El Alamein, October 1942", "Second Battle of El Alamein", "Q153376"),
        site("stalingrad-site", STALINGRAD, "Stalingrad, 1942-43", "Battle of Stalingrad", "Q38789"),
        site("kursk-site", KURSK_BATTLE, "Kursk, July 1943", "Battle of Kursk", "Q130861"),
        site("sicily-site", SICILY_LANDING, "Sicily landings, 9 July 1943", "Allied invasion of Sicily", "Q217981"),
        site("salerno-site", SALERNO_BEACH, "Salerno, September 1943", "Allied invasion of Italy", "Q714777"),
        site("cassino-site", CASSINO_BATTLE, "Monte Cassino, 1944", "Battle of Monte Cassino", "Q335288"),
        site("normandy-site", NORMANDY_BEACH, "Normandy beaches, 6 June 1944", "Normandy landings", "Q16470"),
        site("warsaw-uprising", WARSAW_UPRISING, "Warsaw Uprising, August 1944", "Warsaw Uprising", "Q1402078"),
        site("dragoon-site", DRAGOON, "Dragoon landings, 15 August 1944", "Operation Dragoon", "Q221111"),
        site("market-site", MARKET_GARDEN, "Market Garden, September 1944", "Operation Market Garden", "Q189930"),
        site("bulge-site", BULGE, "The Ardennes, December 1944", "Battle of the Bulge", "Q151018"),
        site("berlin-site", BERLIN_BATTLE, "Berlin, April-May 1945", "Battle of Berlin", "Q154182"),
        # routes
        march("poland-west", "German thrust from the west, 1939", "axis", _line(P_WEST)),
        march("poland-north", "German thrust from East Prussia, 1939", "axis", _line(P_NORTH)),
        march("poland-south", "German thrust from Silesia, 1939", "axis", _line(P_SOUTH)),
        march("soviet-poland-n", "Soviet entry from Belarus, 17 September 1939", "ussr", _line(P_SOVIET_N)),
        march("soviet-poland-s", "Soviet entry from Ukraine, 17 September 1939", "ussr", _line(P_SOVIET_S)),
        march("norway-oslo", "Landing at Oslo, 9 April 1940", "axis", _sea(NOR_OSLO), kind="voyage"),
        march("norway-west", "Landings on the Norwegian coast, 1940", "axis", _sea(NOR_WEST, NOR_COAST), kind="voyage"),
        march("france-ardennes", "Thrust through the Ardennes, May 1940", "axis", _line(F_ARDENNES)),
        march("france-north", "Drive through the Low Countries, May 1940", "axis", _line(F_NORTH)),
        march("france-paris", "Drive on Paris, June 1940", "axis", _line(F_PARIS)),
        march("dynamo", "Dunkirk evacuation", "allies", _sea(DYNAMO), kind="voyage"),
        march("compass-line", "Operation Compass, December 1940 - February 1941", "allies", _line(M_COMPASS)),
        march("rommel-line", "Afrika Korps advance, spring 1941", "axis", _line(M_ROMMEL)),
        march("balkan-greece", "German advance into Greece, April 1941", "axis", _line(M_GREECE)),
        march("balkan-yugoslavia", "German advance into Yugoslavia, April 1941", "axis", _line(M_YUGO)),
        march("crete-air", "Airborne assault on Crete, May 1941", "axis", _line(M_CRETE)),
        march("barbarossa-north", "Army Group North, 1941", "axis", _line(B_NORTH)),
        march("barbarossa-centre", "Army Group Centre, 1941", "axis", _line(B_CENTRE)),
        march("barbarossa-south", "Army Group South, 1941", "axis", _line(B_SOUTH)),
        march("soviet-december", "Soviet counter-offensive, December 1941", "ussr", _line(B_COUNTER)),
        march("axis-gazala", "Axis advance to El Alamein, 1942", "axis", _line(A_GAZALA)),
        march("stalingrad-agb", "Army Group B to the Volga, 1942", "axis", _line(S_AGB)),
        march("stalingrad-aga", "Army Group A toward the Caucasus, 1942", "axis", _line(S_AGA)),
        march("uranus-north", "Operation Uranus, northern pincer", "ussr", _line(URANUS_N)),
        march("uranus-south", "Operation Uranus, southern pincer", "ussr", _line(URANUS_S)),
        march("torch-route", "Torch: Algiers to Tunis, 1942", "allies", _line(T_TORCH_E)),
        march("eighth-army-west", "Eighth Army west across Libya, 1942-43", "allies", _line(A_EIGHTH)),
        march("kursk-north", "Citadel, northern attack", "axis", _line(K_NORTH)),
        march("kursk-south", "Citadel, southern attack", "axis", _line(K_SOUTH)),
        march("kutuzov", "Operation Kutuzov, July 1943", "ussr", _line(K_KUTUZOV)),
        march("soviet-smolensk", "Soviet advance to Smolensk, 1943", "ussr", _line(K_SMOLENSK)),
        march("soviet-dnieper", "Soviet advance to the Dnieper, 1943", "ussr", _line(K_DNIEPER)),
        march("sicily-sea", "Sicily convoys, July 1943", "allies", _sea(I_SICILY_SEA), kind="voyage"),
        march("sicily-west", "Sicily: toward Palermo", "allies", _line(I_SICILY_W)),
        march("sicily-east", "Sicily: toward Messina", "allies", _line(I_SICILY_E)),
        march("salerno-sea", "Salerno landings, September 1943", "allies", _sea(I_SALERNO_SEA), kind="voyage"),
        march("italy-north", "Allied advance, Salerno to Rome", "allies", _line(I_NORTH)),
        march("anzio-sea", "Anzio landing, January 1944", "allies", _sea(I_ANZIO_SEA), kind="voyage"),
        march("normandy-channel", "Cross-Channel assault, 6 June 1944", "allies", _sea(N_CHANNEL), kind="voyage"),
        march("normandy-cherbourg", "To Cherbourg, June 1944", "allies", _line(N_CHERBOURG)),
        march("normandy-land", "Breakout to Paris, July-August 1944", "allies", _line(N_LAND)),
        march("bagration-main", "Bagration: to Minsk and the Vistula", "ussr", _line(BG_MAIN)),
        march("bagration-south", "Lvov-Sandomierz offensive, summer 1944", "ussr", _line(BG_SOUTH)),
        march("dragoon-sea", "Dragoon convoys, August 1944", "allies", _sea(D_DRAGOON_SEA), kind="voyage"),
        march("dragoon-land", "Up the Rhône valley, 1944", "allies", _line(D_DRAGOON_LAND)),
        march("pursuit", "Pursuit across France and Belgium, 1944", "allies", _line(D_PURSUIT)),
        march("market-line", "Market Garden, September 1944", "allies", _line(D_MARKET)),
        march("balkans-red", "Red Army: Romania to Hungary, 1944", "ussr", _line(D_BALKANS)),
        march("bulge-german", "Ardennes offensive, toward Antwerp", "axis", _line(BU_GERMAN)),
        march("vistula-zhukov", "Zhukov: Vistula to the Oder", "ussr", _line(V_ZHUKOV)),
        march("vistula-konev", "Konev: Kraków to Silesia", "ussr", _line(V_KONEV)),
        march("vistula-prussia", "Into East Prussia, 1945", "ussr", _line(V_PRUSSIA)),
        march("berlin-zhukov", "Zhukov on Berlin, April 1945", "ussr", _line(E_ZHUKOV)),
        march("berlin-konev", "Konev on Berlin, April 1945", "ussr", _line(E_KONEV)),
        march("elbe-west", "Western Allies to the Elbe, April 1945", "allies", _line(E_WEST)),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        slug="world-war-ii-in-europe",
        kind="war",
        entity={"name": "World War II", "wikidata": "Q362"},
        chronicle={"slug": CHRONICLE},
        title="World War II in Europe and Africa, 1939-1945",
        date_label="1939-1945",
        year=1939,
        period={"start": {"year": 1939, "month": 9, "day": 1}, "end": {"year": 1945, "month": 5, "day": 8}},
        camera={"center": [18.0, 48.0], "zoom": 3.6},
        intro=(
            "The war in Europe began on 1 September 1939 when Germany invaded Poland, and ended with the German surrender "
            "of 7 and 8 May 1945. This map follows it in eighteen steps across Europe, the Mediterranean and North Africa: "
            "the conquest of Poland and the Phoney War, the fall of Norway and France and the evacuation from Dunkirk, the "
            "air battle over Britain, the desert and the Balkans, then Barbarossa, Moscow and Stalingrad in the east, "
            "El Alamein, Torch and Tunisia in the south, Kursk and Italy in 1943, and in 1944 and 1945 Normandy, Bagration, "
            "the Bulge, the Vistula-Oder offensive and the fall of Berlin. A shaded area shows the ground the Axis held as "
            "it grew and then shrank; routes show the main offensives, and the armies and fleets move with them. The "
            "Pacific war lies outside this story. The routes and shaded areas are schematic reconstructions."
        ),
        outcome="The Allies won in Europe. Germany surrendered unconditionally on 7-8 May 1945 after the Red Army took Berlin; the war continued against Japan in the Pacific.",
        uncertainty=(
            "Every march, sea passage and front line is a schematic reconstruction through named places; "
            "unlabelled bends are unplaced. The shaded Axis area is drawn round named towns, not borders: it "
            "leaves out Axis allies such as Hungary, Romania, Bulgaria and Finland, and is only a rough "
            "guide to what Germany occupied or held. The 1939-40 Soviet area is drawn the same way. "
            "The Bulge is dated to 25 January 1945, though the offensive had been repulsed by 16 January. "
            "The German surrender in Italy is dated 29 April in one account and 2 May, when Army Group C surrendered "
            "unconditionally, in another. The Italian armistice was agreed on 3 September 1943 and announced on 8 September; "
            "it is also described as signed on 8 September. The Falaise pocket is said to have trapped 50,000 soldiers of the "
            "German 7th Army by 19 August; another account has the gap closed on 21 August, trapping 50,000 German troops while "
            "more than a third of the 7th Army escaped. German casualties in Bagration are put at around 450,000 "
            "(Glantz and House: about 450,000 combat casualties); newer estimates give 400,000-540,000 killed, missing or "
            "wounded, and Zaloga 300,000-375,000 killed, missing or captured. One account has the German 4th "
            "Army destroyed by 28 June; another has its main body crossing the Berezina from 30 June to 2 July and the entire "
            "army trapped in the Minsk encirclement. At the end of the Vistula-Oder offensive "
            "the Soviet line on the Oder was 69 km from Berlin in one account, 60 km east of it in another."
        ),
        legend=[
            {"swatch": "#4b5563", "label": "Axis forces and the ground they held (schematic)", "style": "fill"},
            {"swatch": "#2563eb", "label": "Western Allies", "style": "line"},
            {"swatch": "#dc2626", "label": "Soviet Union", "style": "line"},
        ],
        sources=[
            {"title": "World War II — Wikipedia", "url": "https://en.wikipedia.org/wiki/World_War_II", "kind": "web"},
            {"title": "Western Desert campaign — Wikipedia", "url": "https://en.wikipedia.org/wiki/Western_Desert_campaign", "kind": "web"},
            {"title": "Operation Bagration — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Bagration", "kind": "web"},
            {"title": "Battle of Berlin — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Berlin", "kind": "web"},
            {"title": "Italian campaign (World War II) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Italian_campaign_(World_War_II)", "kind": "web"},
            {"title": "Operation Overlord — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Overlord", "kind": "web"},
            {"title": "Vistula–Oder offensive — Wikipedia", "url": "https://en.wikipedia.org/wiki/Vistula%E2%80%93Oder_offensive", "kind": "web"},
            {"title": "Warsaw Uprising — Wikipedia", "url": "https://en.wikipedia.org/wiki/Warsaw_Uprising", "kind": "web"},
        ],
        sides=[
            {"id": "allies", "name": "The Western Allies", "color": "#2563eb", "polity": {"name": "United Kingdom", "wikidata": "Q145"},
             "commanders": [{"name": "Winston Churchill", "wikidata": "Q8016", "role": "British prime minister"},
                            {"name": "Franklin D. Roosevelt", "wikidata": "Q8007", "role": "American president"}]},
            {"id": "ussr", "name": "The Soviet Union", "color": "#dc2626", "polity": {"name": "Soviet Union", "wikidata": "Q15180"},
             "commanders": [{"name": "Joseph Stalin", "wikidata": "Q855", "role": "Soviet leader"}]},
            {"id": "axis", "name": "Germany and its allies", "color": "#4b5563", "polity": {"name": "Nazi Germany", "wikidata": "Q7318"},
             "commanders": [{"name": "Adolf Hitler", "wikidata": "Q352", "role": "German leader"},
                            {"name": "Benito Mussolini", "wikidata": "Q23559", "role": "Italian leader"}]},
        ],
        units=[
            {"id": "german-poland", "side": "axis", "kind": "army", "label": "German armies in Poland"},
            {"id": "red-army-poland", "side": "ussr", "kind": "army", "label": "Red Army entering Poland"},
            {"id": "kriegsmarine-norway", "side": "axis", "kind": "fleet", "label": "German landing fleet, Norway"},
            {"id": "allies-norway", "side": "allies", "kind": "army", "label": "Allied force at Narvik"},
            {"id": "wehrmacht-west", "side": "axis", "kind": "army", "label": "German armoured columns, May 1940"},
            {"id": "allied-armies-belgium", "side": "allies", "kind": "army", "label": "Allied armies in Belgium"},
            {"id": "dunkirk-fleet", "side": "allies", "kind": "fleet", "label": "Dunkirk evacuation fleet"},
            {"id": "luftwaffe", "side": "axis", "kind": "group", "label": "Luftwaffe"},
            {"id": "raf", "side": "allies", "kind": "group", "label": "RAF Fighter Command"},
            {"id": "commonwealth-desert", "side": "allies", "kind": "army", "label": "Commonwealth forces, Compass"},
            {"id": "afrika-korps", "side": "axis", "kind": "army", "label": "Afrika Korps"},
            {"id": "axis-balkans", "side": "axis", "kind": "army", "label": "German armies in the Balkans"},
            {"id": "allies-greece", "side": "allies", "kind": "army", "label": "British and Greek forces"},
            {"id": "ag-north", "side": "axis", "kind": "army", "label": "Army Group North"},
            {"id": "ag-centre", "side": "axis", "kind": "army", "label": "Army Group Centre"},
            {"id": "ag-south", "side": "axis", "kind": "army", "label": "Army Group South"},
            {"id": "red-army-west", "side": "ussr", "kind": "army", "label": "Red Army, western armies"},
            {"id": "red-army-moscow", "side": "ussr", "kind": "army", "label": "Red Army before Moscow"},
            {"id": "eighth-army", "side": "allies", "kind": "army", "label": "Eighth Army"},
            {"id": "army-group-b", "side": "axis", "kind": "army", "label": "Army Group B"},
            {"id": "army-group-a", "side": "axis", "kind": "army", "label": "Army Group A"},
            {"id": "red-army-stalingrad", "side": "ussr", "kind": "army", "label": "Soviet defenders of Stalingrad"},
            {"id": "red-army-uranus", "side": "ussr", "kind": "army", "label": "Soviet pincer forces"},
            {"id": "torch-west", "side": "allies", "kind": "army", "label": "Torch: Western Task Force"},
            {"id": "torch-centre", "side": "allies", "kind": "army", "label": "Torch: Centre Task Force"},
            {"id": "torch-east", "side": "allies", "kind": "army", "label": "Torch: Eastern force"},
            {"id": "axis-tunisia", "side": "axis", "kind": "army", "label": "Axis forces in Tunisia"},
            {"id": "german-kursk", "side": "axis", "kind": "army", "label": "German armies at Kursk"},
            {"id": "red-army-kursk", "side": "ussr", "kind": "army", "label": "Soviet defenders of the salient"},
            {"id": "red-army-dnieper", "side": "ussr", "kind": "army", "label": "Red Army to the Dnieper"},
            {"id": "allied-med", "side": "allies", "kind": "army", "label": "Allied armies in Sicily and Italy"},
            {"id": "german-italy", "side": "axis", "kind": "army", "label": "German forces in Italy"},
            {"id": "allied-fleet-overlord", "side": "allies", "kind": "fleet", "label": "Normandy invasion fleet"},
            {"id": "allied-normandy", "side": "allies", "kind": "army", "label": "Allied armies in Normandy"},
            {"id": "german-normandy", "side": "axis", "kind": "army", "label": "German armies in Normandy"},
            {"id": "red-army-bagration", "side": "ussr", "kind": "army", "label": "Red Army, Bagration"},
            {"id": "german-centre", "side": "axis", "kind": "army", "label": "German Army Group Centre"},
            {"id": "allied-dragoon", "side": "allies", "kind": "army", "label": "Dragoon landing force"},
            {"id": "market-garden", "side": "allies", "kind": "army", "label": "Market Garden airborne force"},
            {"id": "red-army-balkans", "side": "ussr", "kind": "army", "label": "Red Army in the Balkans"},
            {"id": "german-bulge", "side": "axis", "kind": "army", "label": "German Ardennes offensive"},
            {"id": "us-first-army", "side": "allies", "kind": "army", "label": "American forces in the Ardennes"},
            {"id": "zhukov", "side": "ussr", "kind": "army", "label": "Zhukov's front"},
            {"id": "konev", "side": "ussr", "kind": "army", "label": "Konev's front"},
            {"id": "german-army-group-a", "side": "axis", "kind": "army", "label": "German Army Group A"},
            {"id": "western-allies-45", "side": "allies", "kind": "army", "label": "Western Allies to the Elbe"},
            {"id": "german-berlin", "side": "axis", "kind": "army", "label": "German defenders of Berlin"},
        ],
        features=features,
    )
