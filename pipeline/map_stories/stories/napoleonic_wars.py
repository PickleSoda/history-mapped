"""The Napoleonic Wars, 1803-1815 - map story builder (schema 3, war).

Whole-war scale: seventeen dated steps from the camp at Boulogne to Waterloo,
growing campaign routes, point `army`/`fleet`/`group` units, two shaded areas
that change step by step (France with its annexations; the client and allied
states) and the main polities linked with `show=True` so the player draws their
own OpenHistoricalMap outlines.

Anchors: battle sites from each battle's Wikidata P625 (Trafalgar, Austerlitz,
Waterloo, Borodino, Leipzig, Friedland and Wagram agree with their own battle
stories); towns from OpenStreetMap through `places`; a few well-known towns used
only as corners of schematic hulls or route waypoints are rounded and every
route and shaded area is `conjectural`. Facts from the Wikipedia articles
"Napoleonic Wars" (all sections), "Peninsular War", "Battle of Trafalgar" and
the battle articles read through `research`.
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# -- places (lon, lat) -------------------------------------------------------
BOULOGNE = (1.61188, 50.726)           # OSM
CAMP_SITE = (1.62, 50.74)
FINISTERRE = (-9.27222, 42.8825)       # Cape Finisterre (OSM)
FIN_SEA = (-9.7, 42.85)                # offshore, west of the cape
CADIZ = (-6.2929, 36.52974)
TRAFALGAR = (-6.2, 36.25)              # Battle of Trafalgar P625
ULM = (9.98333, 48.38333)              # Battle of Ulm P625
VIENNA = (16.3725, 48.20835)
AUSTERLITZ = (16.7625, 49.12806)       # Battle of Austerlitz P625
MAINZ = (8.27363, 49.99952)
STRASBOURG = (7.75, 48.58)
WURZBURG = (9.93, 49.79)
ERFURT = (11.03, 50.98)
JENA = (11.575, 50.95)                 # Battle of Jena-Auerstedt P625
BERLIN = (13.39513, 52.51739)
POSEN = (16.93, 52.41)
WARSAW = (21.00672, 52.23196)
EYLAU = (20.63333, 54.4)               # Battle of Eylau P625
FRIEDLAND = (21.01667, 54.45)          # Battle of Friedland P625
TILSIT = (21.88694, 55.09083)          # Treaties of Tilsit P625
DANZIG = (18.6333, 54.3667)            # Siege of Danzig P625
BAYONNE = (-1.47367, 43.49451)
IRUN = (-1.79, 43.34)
VITORIA_TOWN = (-2.66145, 42.85058)
VITORIA = (-2.68333, 42.85)            # Battle of Vitoria P625
BURGOS = (-3.68125, 42.34485)
VALLADOLID = (-4.72, 41.65)
SOMOSIERRA = (-3.58, 41.15)
MADRID = (-3.70351, 40.41678)
SALAMANCA_TOWN = (-5.66402, 40.96516)
SALAMANCA = (-5.62472, 40.88917)       # Battle of Salamanca P625
CIUDAD_RODRIGO = (-6.53372, 40.59749)
ALMEIDA_GAP = (-7.0, 40.6)
ALCANTARA = (-6.89, 39.72)
ABRANTES = (-8.2, 39.46)
LISBON = (-9.13659, 38.70775)
OPORTO = (-8.61, 41.15)
COIMBRA = (-8.43, 40.21)
ASTORGA = (-6.06, 42.46)
LUGO = (-7.56, 43.0)
CORUNNA = (-8.4125, 43.3325)           # Battle of Corunna P625
BAILEN = (-3.8, 38.1)                  # Battle of Bailén P625
TORRES_VEDRAS = (-9.26575, 39.1005)    # Lines of Torres Vedras P625
ZARAGOZA = (-0.88, 41.65)
SEVILLE = (-5.98, 37.39)
VALENCIA = (-0.38, 39.47)
PRAGUE = (14.42125, 50.08747)
REGENSBURG = (12.1, 49.01)
ASPERN = (16.5025, 48.21306)           # Battle of Aspern-Essling P625
WAGRAM = (16.55778, 48.29556)          # Battle of Wagram P625
KRAKOW = (19.94, 50.06)
KAUNAS = (23.90448, 54.89821)
VILNIUS = (25.28291, 54.68705)
MINSK = (27.56182, 53.90247)
VITEBSK = (30.2, 55.19)
SMOLENSK = (32.05, 54.78333)           # Battle of Smolensk P625
VYAZMA = (34.29952, 55.21036)
BORODINO = (35.81667, 55.51667)        # Battle of Borodino P625
MOSCOW = (37.6175, 55.7505)
MALOYAROSLAVETS = (36.45833, 55.02167) # P625
ORSHA = (30.42944, 54.51077)
BEREZINA = (28.35453, 54.32479)        # Battle of Berezina P625
LUTZEN = (12.1833, 51.2167)            # Battle of Lutzen P625
DRESDEN = (13.73333, 51.03333)         # Battle of Dresden P625
LEIPZIG = (12.41333, 51.31222)         # Battle of Leipzig P625
HANAU = (8.92, 50.13)
FRANKFURT = (8.68209, 50.11064)
BASEL = (7.59, 47.56)
LANGRES = (5.34, 47.86)
TROYES = (4.08, 48.3)
CHALONS = (4.36, 48.96)
ARCIS = (4.14194, 48.53806)            # Battle of Arcis-sur-Aube P625
PARIS = (2.32004, 48.85889)
PARIS_1814 = (2.35183, 48.8566)        # Battle of Paris P625
FONTAINEBLEAU = (2.70159, 48.40494)
LYON = (4.83201, 45.75781)
FREJUS = (6.74, 43.43)
PORTOFERRAIO = (10.30, 42.81)
CANNES = (7.01344, 43.55152)
GRASSE = (6.92, 43.66)
DIGNE = (6.24, 44.09)
GAP = (6.08, 44.56)
GRENOBLE = (5.73578, 45.18756)
AUXERRE = (3.57, 47.8)
TOLENTINO = (13.28441, 43.20875)
BRUSSELS = (4.35249, 50.84674)
CHARLEROI = (4.44453, 50.41162)
LIGNY = (4.575, 50.51222)              # Battle of Ligny P625
QUATRE_BRAS = (4.45332, 50.57144)
WAVRE = (4.61042, 50.71697)
WATERLOO = (4.41222, 50.67806)         # Battle of Waterloo P625
ROCHEFORT = (-0.96164, 45.93666)

# corners of the shaded areas (towns, rounded)
DUNKIRK = (2.37, 51.03)
DIEPPE = (1.08, 49.93)
LE_HAVRE = (0.11, 49.49)
CHERBOURG = (-1.62496, 49.64253)
ST_MALO = (-2.03, 48.65)
BREST = (-4.48511, 48.39123)
LORIENT = (-3.37, 47.75)
NANTES = (-1.55, 47.22)
LA_ROCHELLE = (-1.15, 46.16)
BORDEAUX = (-0.58, 44.84)
TOULOUSE = (1.44, 43.6)
PERPIGNAN = (2.9, 42.7)
MONTPELLIER = (3.88, 43.61)
MARSEILLE = (5.37, 43.3)
TOULON = (5.93049, 43.12573)
NICE = (7.26, 43.7)
TURIN = (7.68, 45.07)
GENEVA = (6.14, 46.2)
COLOGNE = (6.96, 50.94)
GENOA = (8.93386, 44.40726)
MILAN = (9.18963, 45.46419)
VERONA = (10.99, 45.44)
VENICE = (12.33, 45.44)
BOLOGNA = (11.34, 44.49)
RAVENNA = (12.2, 44.42)
RIMINI = (12.57, 44.06)
ANCONA = (13.5, 43.62)
PISA = (10.4, 43.72)
FLORENCE = (11.25, 43.77)
GROSSETO = (11.11, 42.76)
CIVITAVECCHIA = (11.8, 42.09)
ROME = (12.48293, 41.89332)
NAPLES = (14.24877, 40.83588)
POTENZA = (15.8, 40.64)
COSENZA = (16.25, 39.3)
REGGIO = (15.65, 38.11)
PESCARA = (14.21, 42.46)
BARI = (16.87, 41.12)
TRIESTE = (13.77728, 45.64965)
LJUBLJANA = (14.51, 46.05)
ZADAR = (15.23, 44.12)
SPLIT = (16.44, 43.51)
DUBROVNIK = (18.09, 42.65)
AMSTERDAM = (4.89245, 52.37308)
ROTTERDAM = (4.48, 51.92)
GRONINGEN = (6.57, 53.22)
EMDEN = (7.2, 53.37)
BREMEN = (8.8, 53.08)
HAMBURG = (10.00132, 53.55017)
LUBECK = (10.69, 53.87)
BERN = (7.45, 46.95)
ZURICH = (8.54, 47.37)
LAUSANNE = (6.63, 46.52)
MUNICH = (11.57538, 48.13711)
STUTTGART = (9.18, 48.78)
KASSEL = (9.48, 51.31)
MAGDEBURG = (11.63, 52.13)
MUNSTER = (7.63, 51.96)
BRUNSWICK = (10.52, 52.27)
THORN = (18.6, 53.01)
KALISZ = (18.09, 51.76)
LUBLIN = (22.57, 51.25)

# -- routes: waypoints in marching order -----------------------------------
V_ROUTE = [FIN_SEA, (-9.7, 41.0), (-9.7, 38.6), (-9.4, 36.9), (-7.4, 36.4), CADIZ]
BRIT_ROUTE = [(1.4, 50.95), (-1.0, 50.1), (-3.5, 49.6), (-5.8, 48.6), (-7.5, 46.0), (-9.4, 43.9), (-10.0, 40.5), (-9.8, 38.0), (-9.3, 36.8)]
N1805 = [BOULOGNE, (3.2, 49.9), (5.5, 49.5), (6.18, 49.12), STRASBOURG, (9.0, 48.7), ULM, (11.6, 48.4), (13.0, 48.3),
         (14.3, 48.3), VIENNA, AUSTERLITZ]
N1806 = [WURZBURG, (10.4, 50.3), JENA, (12.65, 51.87), BERLIN]
N1807 = [BERLIN, POSEN, WARSAW, (20.4, 53.4), EYLAU, FRIEDLAND, TILSIT]
JUNOT = [BAYONNE, IRUN, VITORIA_TOWN, BURGOS, VALLADOLID, SALAMANCA_TOWN, (-6.2, 40.4), ALCANTARA, ABRANTES, LISBON]
NAP_SPAIN = [BAYONNE, VITORIA_TOWN, BURGOS, SOMOSIERRA, MADRID]
MOORE = [SALAMANCA_TOWN, ASTORGA, LUGO, CORUNNA]
N1809 = [STRASBOURG, ULM, (11.4, 48.75), (12.3, 48.9), (13.47, 48.57), (14.3, 48.3), (15.6, 48.2), VIENNA, ASPERN, WAGRAM]
WELL_IBERIA = [TORRES_VEDRAS, (-8.0, 39.9), ALMEIDA_GAP, CIUDAD_RODRIGO, SALAMANCA_TOWN, MADRID, BURGOS, ALMEIDA_GAP, (-6.5, 41.6),
               (-5.0, 42.3), BURGOS, VITORIA_TOWN]
R1812 = [KAUNAS, VILNIUS, (27.0, 54.6), VITEBSK, SMOLENSK, VYAZMA, BORODINO, MOSCOW]
RETREAT_1812 = [MOSCOW, MALOYAROSLAVETS, VYAZMA, SMOLENSK, ORSHA, BEREZINA, VILNIUS, KAUNAS]
N1813 = [MAINZ, ERFURT, LUTZEN, (13.0, 51.2), DRESDEN]
N1813B = [DRESDEN, (12.9, 51.2), LEIPZIG]
N1813C = [LEIPZIG, ERFURT, (9.9, 50.4), HANAU, MAINZ]
N1814 = [PARIS, CHALONS, ARCIS, (3.4, 48.4), FONTAINEBLEAU]
ALLIED_1814 = [BASEL, LANGRES, TROYES, (3.3, 48.6), PARIS]
ELBA_SEA = [FREJUS, (7.8, 43.15), (9.0, 43.22), (9.8, 43.15), (10.1, 42.93), PORTOFERRAIO]
RETURN_SEA = [PORTOFERRAIO, (10.1, 42.93), (9.8, 43.15), (9.0, 43.22), (7.8, 43.2), (7.2, 43.45), CANNES]
RETURN_ROAD = [CANNES, GRASSE, DIGNE, GAP, GRENOBLE, LYON, AUXERRE, PARIS]
N1815 = [(4.0, 50.15), CHARLEROI, LIGNY, WATERLOO]


def _line(*segments: list) -> list:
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


def _chain(*pts, km: float = 25) -> list:
    """Capsules along a coast, so a curved shore is not bridged across the sea."""
    return [_hull(a, b, km=km) for a, b in zip(pts, pts[1:])]


# -- shaded areas (schematic hulls; not borders) --------------------------
FR_CORE = merge_rings(
    _hull(PARIS, BRUSSELS, COLOGNE, MAINZ, STRASBOURG, GENEVA, TURIN, NICE, LYON, MONTPELLIER, TOULOUSE, BORDEAUX, NANTES, LE_HAVRE, km=15),
    *_chain(DUNKIRK, BOULOGNE, DIEPPE, LE_HAVRE, CHERBOURG, ST_MALO, BREST, LORIENT, NANTES, LA_ROCHELLE, BORDEAUX, BAYONNE, PERPIGNAN,
            MONTPELLIER, MARSEILLE, TOULON, NICE),
)
ITALY_W = merge_rings(_hull(GENOA, FLORENCE, km=25), *_chain(GENOA, PISA, GROSSETO, CIVITAVECCHIA, ROME), _hull(PISA, FLORENCE, km=25))
ILLYRIA = merge_rings(*_chain(TRIESTE, ZADAR, SPLIT, DUBROVNIK), _hull(TRIESTE, LJUBLJANA, km=30))
HOLLAND = _hull(AMSTERDAM, ROTTERDAM, GRONINGEN, (5.9, 51.98), km=25)
NORTH_COAST = merge_rings(HOLLAND, *_chain(GRONINGEN, EMDEN, BREMEN, HAMBURG, LUBECK))
ANNEX_1810 = merge_rings(FR_CORE, ITALY_W, ILLYRIA, NORTH_COAST)

SWITZERLAND = _hull(BERN, ZURICH, LAUSANNE, km=25)
ITALY_K05 = merge_rings(_hull(MILAN, VERONA, BOLOGNA, RAVENNA, km=25), *_chain(VENICE, RAVENNA, RIMINI, ANCONA), _hull(VENICE, VERONA, km=25))
BAV_WUR = _hull(MUNICH, STUTTGART, WURZBURG, REGENSBURG, km=30)
CONFED = _hull(MUNICH, STUTTGART, FRANKFURT, KASSEL, DRESDEN, REGENSBURG, km=30)
WESTPHALIA = _hull(KASSEL, MAGDEBURG, MUNSTER, BRUNSWICK, km=30)
WARSAW_07 = _hull(POSEN, THORN, WARSAW, KALISZ, km=30)
WARSAW_09 = merge_rings(WARSAW_07, _hull(WARSAW, KRAKOW, LUBLIN, km=30))
NAPLES_K = merge_rings(*_chain(NAPLES, POTENZA, COSENZA, REGGIO, km=40), *_chain(NAPLES, PESCARA, BARI, km=30))
SPAIN_N = _hull(MADRID, VALLADOLID, BURGOS, ZARAGOZA, km=35)
SPAIN_FULL = _hull(MADRID, VALLADOLID, BURGOS, ZARAGOZA, SEVILLE, VALENCIA, km=35)
PORTUGAL_07 = _hull(LISBON, OPORTO, COIMBRA, km=25)
RUSSIA_1812 = _hull(KAUNAS, VILNIUS, MINSK, SMOLENSK, MOSCOW, km=60)

CL_1803 = merge_rings(HOLLAND, SWITZERLAND)
CL_1805 = merge_rings(HOLLAND, SWITZERLAND, ITALY_K05, BAV_WUR)
CL_1807 = merge_rings(HOLLAND, SWITZERLAND, ITALY_K05, CONFED, WESTPHALIA, WARSAW_07, NAPLES_K)
CL_1808 = merge_rings(CL_1807, SPAIN_N)
CL_1809 = merge_rings(HOLLAND, SWITZERLAND, ITALY_K05, CONFED, WESTPHALIA, WARSAW_09, NAPLES_K, SPAIN_N)
CL_1810 = merge_rings(SWITZERLAND, ITALY_K05, CONFED, WESTPHALIA, WARSAW_09, NAPLES_K, SPAIN_FULL)
CL_1812 = merge_rings(SWITZERLAND, ITALY_K05, CONFED, WESTPHALIA, WARSAW_09, NAPLES_K, SPAIN_N)
CL_1813 = merge_rings(ITALY_K05, NAPLES_K)

FRANCE = ("First French Empire", "Q71084")
BRITAIN = ("United Kingdom of Great Britain and Ireland", "Q174193")
AUSTRIA = ("Austrian Empire", "Q131964")
RUSSIA = ("Russian Empire", "Q34266")
PRUSSIA = ("Kingdom of Prussia", "Q27306")

CHRONICLE = "revolutionary-and-napoleonic-wars-campaigns-and-empire-c-1796-1815-ce"
CHRONICLE_ENTRIES = {
    "boulogne": 42, "ulm-austerlitz": 50, "jena": 55, "eylau-tilsit": 60, "peninsula": 66,
    "wagram": 74, "height": 85, "russia-advance": 76, "retreat-1812": 93, "germany-1813": 98,
    "france-1814": 103, "elba": 106, "return": 109, "waterloo": 112,
}


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    def fr(role: str | None = None) -> dict:
        return ent(*FRANCE, role=role, show=True)

    # 1 -- May 1803 - July 1805
    st.step("boulogne", "War, and the camp at Boulogne", "May 1803 - July 1805", """
        Britain declared war on France on 18 May 1803, after quarrels over Malta, Holland and Switzerland that
        followed the Treaty of Amiens. Napoleon, first consul and from 1804 emperor, massed some 180,000
        troops at Boulogne to invade Britain, but the army could not cross the Channel unless the Royal Navy
        was beaten or drawn away. In April 1805 Britain and Russia signed a treaty to drive the French out of
        the Netherlands and Switzerland, and Austria joined after the annexation of Genoa and Napoleon's
        proclamation as King of Italy on 17 March. France and the states around it are shaded.""",
        date=when(1803, 5, end=(1805, 7)), camera={"center": [6.0, 47.5], "zoom": 4.5},
        entities=[fr("emperor from 1804"), ent(*BRITAIN, role="declared war, 18 May 1803", show=True),
                  ent("Napoleon", "Q517", role="first consul, then emperor"), ent("Camp of Boulogne", "Q2935241", role="invasion army, 1803-1805")])
    for fid in ("empire-core", "client-states", "boulogne-camp", "paris"):
        st.state(fid, active=True)
    st.put("army-1805", at=offset(CAMP_SITE, east=7_000, north=-2_000))
    st.put("british-fleet", at=offset((1.40, 50.95), east=0, north=0))
    st.note(offset(BOULOGNE, east=-40_000, north=-25_000), "About 180,000 men massed for the invasion", "event")

    # 2 -- July - 21 October 1805
    st.step("trafalgar", "Villeneuve, Cadiz and Trafalgar", "July - 21 October 1805", """
        Napoleon's plan was to draw the British fleet toward the West Indies and slip across the Channel. It
        failed when the Franco-Spanish fleet under Admiral Villeneuve turned back after an indecisive action
        off Cape Finisterre on 22 July 1805. The Royal Navy then blockaded him in Cadiz until he sailed for
        Naples on 19 October. Two days later, on 21 October, a British squadron caught and overwhelmingly
        defeated the Franco-Spanish fleet at Trafalgar, and Nelson died in the battle. Napoleon never again
        had the chance to challenge the British at sea or to threaten an invasion, and he turned back to the
        Continent.""",
        date=when(1805, 7, end=(1805, 10, 21)), camera={"center": [-3.0, 43.5], "zoom": 4.3},
        entities=[fr(), ent(*BRITAIN, role="mastered the sea", show=True),
                  ent("Battle of Trafalgar", "Q171416", role="British victory, 21 October 1805"),
                  ent("Horatio Nelson", "Q83235", role="killed in the battle"),
                  ent("Pierre-Charles Villeneuve", "Q315255", role="commanded the Franco-Spanish fleet")])
    st.state("villeneuve-route", active=True, line=_sea(V_ROUTE))
    for fid in ("finisterre", "trafalgar", "cadiz"):
        st.state(fid, active=True)
    st.put("french-fleet", start=FIN_SEA, move="sail", via=V_ROUTE[1:], at=offset(TRAFALGAR, east=4_000, north=4_000),
           state="routed", mlabel="blockaded in Cadiz, sails 19 October")
    conj()
    st.put("british-fleet", start=(1.40, 50.95), move="sail", via=BRIT_ROUTE[1:], at=offset(TRAFALGAR, east=-9_000, north=2_000), mlabel="Nelson's squadron")
    conj()
    st.note(offset(FINISTERRE, east=-30_000, north=-80_000), "22 July: indecisive action off Finisterre", "clash")
    st.note(offset(TRAFALGAR, east=25_000, north=-40_000), "Nelson dies; the combined fleet overwhelmed", "death")

    # 3 -- August - December 1805
    st.step("ulm-austerlitz", "Ulm and Austerlitz", "July - 26 December 1805", """
        The army that had waited at Boulogne marched out in late July 1805 to meet Austria, which invaded
        Bavaria on 8 September with about 72,000 men under Karl Mack. At Ulm, between 25 September and 20
        October, Napoleon surrounded Mack and forced his surrender without heavy losses. He occupied Vienna on
        13 November and faced a larger Austro-Russian army under Kutuzov, with Tsar Alexander present. On 2
        December he crushed it in Moravia at Austerlitz, usually reckoned his greatest victory, against a
        numerically superior enemy that lost far more men than he did. Austria left the war by the Treaty of
        Pressburg on 26 December, giving Venetia to the Kingdom of Italy and the Tyrol to Bavaria.""",
        date=when(1805, 7, end=(1805, 12, 26)), camera={"center": [11.5, 48.9], "zoom": 5.4},
        entities=[fr(), ent(*AUSTRIA, role="beaten at Ulm and Austerlitz", show=True), ent(*RUSSIA, role="beaten at Austerlitz", show=True),
                  ent("Battle of Ulm", "Q159072", role="Mack surrendered, 20 October"),
                  ent("Battle of Austerlitz", "Q134114", role="French victory, 2 December 1805"),
                  ent("Mikhail Kutuzov", "Q185801", role="Russian commander"), ent("Peace of Pressburg", "Q154102", role="26 December 1805")])
    st.state("villeneuve-route", active=False)
    st.state("nap-1805", active=True, line=_line(N1805))
    for fid in ("ulm", "austerlitz", "vienna"):
        st.state(fid, active=True)
    st.state("client-states", area=CL_1805)
    st.hide("french-fleet")
    st.hide("british-fleet")
    st.put("army-1805", move="march", via=N1805[1:-1], at=offset(AUSTERLITZ, east=-6_000, north=-2_000), mlabel="Boulogne to the Rhine, Ulm, Vienna")
    conj()
    st.put("mack", at=offset(ULM, east=7_000, north=4_000), state="captured", by="france")
    st.put("allied-1805", at=offset(AUSTERLITZ, east=8_000, north=6_000), state="routed")
    st.note(offset(VIENNA, east=-40_000, north=-30_000), "13 November: Vienna occupied", "capture")

    # 4 -- July - October 1806
    st.step("jena", "Jena and Auerstadt", "July - 27 October 1806", """
        In July 1806 Napoleon gathered the German states of the Rhineland and the west into the Confederation
        of the Rhine, raising the rulers of Saxony and Bavaria to kings. Prussia decided in August to go to
        war independently of any other great power; its Russian ally was too far away to help. On 8 October
        Napoleon sent all the French forces east of the Rhine into Prussia, and on 14
        October he beat a Prussian detachment at Jena while Davout's single corps defeated the bulk of the
        Prussian army at Auerstadt. The French pursued so fast that the Prussians ceased to exist as an
        effective army, and Napoleon entered Berlin on 27 October, 19 days after the campaign began.""",
        date=when(1806, 7, end=(1806, 10, 27)), camera={"center": [11.8, 51.2], "zoom": 5.8},
        entities=[fr(), ent(*PRUSSIA, role="beaten at Jena and Auerstadt", show=True),
                  ent("Confederation of the Rhine", "Q154741", role="formed July 1806", show=True),
                  ent("Battle of Jena-Auerstedt", "Q154426", role="14 October 1806"),
                  ent("Louis-Nicolas Davout", "Q158778", role="won at Auerstadt"), ent("Frederick William III", "Q37134", role="king of Prussia")])
    st.state("nap-1805", active=False)
    st.state("nap-1806", active=True, line=_line(N1806))
    for fid in ("jena", "berlin"):
        st.state(fid, active=True)
    st.state("client-states", area=CL_1807)
    st.hide("army-1805")
    st.hide("mack")
    st.hide("allied-1805")
    st.put("army-1806", start=WURZBURG, move="march", via=N1806[1:-1], at=offset(BERLIN, east=-8_000, north=-3_000), mlabel="19 days to Berlin")
    conj()
    st.put("prussian-army", at=offset(JENA, east=-8_000, north=4_000), state="routed")

    # 5 -- February - July 1807
    st.step("eylau-tilsit", "Eylau, Friedland and Tilsit", "February - 9 July 1807", """
        With Prussia broken, Napoleon turned on the Russians in Poland and East Prussia. A tactical draw at
        Eylau on 7 and 8 February 1807 was followed by the surrender of Danzig on 24 May and the clash at
        Heilsberg on 10 June, which forced the Russians back. On 14 June he beat them decisively at
        Friedland, and Alexander made peace at Tilsit on 7 July. The settlement created new client states
        for the emperor: the Kingdom of Westphalia, the Duchy of Warsaw and the Republic of Danzig. Britain
        was left as France's one major enemy.""",
        date=when(1807, 2, end=(1807, 7, 9)), camera={"center": [17.0, 53.3], "zoom": 5.3},
        entities=[fr(), ent(*RUSSIA, role="beaten at Friedland", show=True),
                  ent("Battle of Eylau", "Q331347", role="draw, 7-8 February 1807"), ent("Battle of Friedland", "Q241108", role="French victory, 14 June 1807"),
                  ent("Treaties of Tilsit", "Q154596", role="peace, 7 July 1807"), ent("Duchy of Warsaw", "Q152115", role="client state", show=True),
                  ent("Kingdom of Westphalia", "Q153943", role="client state", show=True)])
    st.state("nap-1806", line=_line(N1806, N1807))
    for fid in ("eylau", "friedland", "tilsit", "warsaw"):
        st.state(fid, active=True)
    st.state("client-states", area=CL_1807)
    st.hide("prussian-army")
    st.put("army-1806", move="march", via=N1807[1:-1], at=offset(TILSIT, east=-6_000, north=-4_000), mlabel="Berlin to Warsaw and the Niemen")
    conj()
    st.put("russian-1807", start=offset(WARSAW, east=30_000, north=10_000), move="retreat", via=[(21.5, 53.6), (20.9, 54.1)],
           at=offset(FRIEDLAND, east=7_000, north=-3_000), state="routed")
    conj()
    st.note(offset(DANZIG, east=-30_000, north=15_000), "Danzig surrenders, 24 May", "capture")

    # 6 -- November 1807 - January 1809
    st.step("peninsula", "Portugal and Spain", "November 1807 - 16 January 1809", """
        Hoping to isolate and weaken Britain economically through his Continental System, Napoleon sent troops against
        Portugal, its last ally on the Continent, and they occupied Lisbon in November 1807. With French
        troops spread across Spain he then turned on his Spanish ally, deposed the royal family and made his
        brother Joseph king in 1808. Spain rose, and joined Britain and Portugal. France suffered defeats,
        notably at Bailen in July 1808; Napoleon took charge, retook Madrid and forced the outnumbered British
        army to withdraw after Corunna on 16 January 1809. The guerrilla war went on without him.""",
        date=when(1807, 11, end=(1809, 1, 16)), camera={"center": [-5.0, 40.5], "zoom": 5.4},
        entities=[fr(), ent(*BRITAIN, role="entered the Peninsular War", show=True), ent("Peninsular War", "Q152499", role="1808-1814"),
                  ent("Continental System", "Q258081", role="closing French-controlled lands to British trade"),
                  ent("Kingdom of Spain", "Q3399982", role="rose against Joseph", show=True), ent("Kingdom of Portugal", "Q45670", role="invaded, 1807", show=True),
                  ent("Joseph Bonaparte", "Q7726", role="made king of Spain, 1808"), ent("Battle of Corunna", "Q708088", role="16 January 1809"),
                  ent("Battle of Bailén", "Q1364346", role="French defeat, July 1808")])
    st.state("nap-1806", active=False)
    st.state("junot-route", active=True, line=_line(JUNOT))
    st.state("nap-spain", active=True, line=_line(NAP_SPAIN))
    st.state("moore-route", active=True, line=_line(MOORE))
    for fid in ("madrid", "lisbon", "bailen", "corunna"):
        st.state(fid, active=True)
    st.state("portugal-front", active=True)
    st.state("client-states", area=CL_1808)
    st.hide("army-1806")
    st.hide("russian-1807")
    st.put("french-portugal", start=BAYONNE, move="march", via=JUNOT[1:-1], at=offset(LISBON, east=5_000, north=6_000), mlabel="Lisbon, November 1807")
    conj()
    st.put("napoleon-spain", start=BAYONNE, move="march", via=NAP_SPAIN[1:-1], at=offset(MADRID, east=-8_000, north=10_000), mlabel="Madrid retaken, 1808")
    conj()
    st.put("moore", start=SALAMANCA_TOWN, move="retreat", via=MOORE[1:-1], at=offset(CORUNNA, east=5_000, north=-6_000), mlabel="withdraws after Corunna")
    conj()
    st.note(offset(BAILEN, east=0, north=-30_000), "July 1808: a French army beaten at Bailen", "clash")

    # 7 -- April - October 1809
    st.step("wagram", "Aspern-Essling and Wagram", "April - 14 October 1809", """
        Austria, hoping to win back what it had lost at Austerlitz, formed the Fifth Coalition with Britain in
        April 1809 while French armies were tied down in Spain. It made early gains against the thin French
        line in Germany but failed in the Duchy of Warsaw at Raszyn on 19 April. Napoleon took personal
        command, drove the Austrians out of Bavaria and advanced on Vienna. His hurried crossing of the Danube
        ended at Aspern-Essling on 22 May in his first significant tactical defeat, yet Archduke Charles did
        not follow up his indecisive victory. Napoleon crossed the Danube again on the night of 4 July and
        beat the Austrians at Wagram on 5 and 6 July; the Treaty of Schonbrunn followed on 14 October.""",
        date=when(1809, 4, end=(1809, 10, 14)), camera={"center": [14.0, 48.9], "zoom": 5.5},
        entities=[fr(), ent(*AUSTRIA, role="Fifth Coalition", show=True), ent("Battle of Wagram", "Q467777", role="French victory, 5-6 July 1809"),
                  ent("Battle of Aspern-Essling", "Q541626", role="Napoleon's first tactical defeat, 22 May"),
                  ent("Archduke Charles of Austria", "Q84201", role="Austrian commander"), ent("Duchy of Warsaw", "Q152115", role="gained West Galicia", show=True)])
    st.state("junot-route", active=False)
    st.state("nap-spain", active=False)
    st.state("moore-route", active=False)
    st.state("portugal-front", active=False)
    st.state("nap-1809", active=True, line=_line(N1809))
    for fid in ("aspern", "wagram", "vienna"):
        st.state(fid, active=True)
    st.state("client-states", area=CL_1809)
    for uid in ("french-portugal", "napoleon-spain", "moore"):
        st.hide(uid)
    st.put("army-1809", start=STRASBOURG, move="march", via=N1809[1:-1], at=offset(WAGRAM, east=-6_000, north=-3_000), mlabel="from Bavaria down the Danube")
    conj()
    st.put("austrian-1809", start=(12.6, 48.9), move="retreat", via=[(14.5, 49.0), (15.5, 48.65)], at=offset(WAGRAM, east=9_000, north=4_000))
    conj()
    st.note(offset(ASPERN, east=-30_000, north=-30_000), "22 May: first major French tactical defeat", "clash")

    # 8 -- 1810
    st.step("height", "The empire at its height", "1810", """
        In 1810 the French Empire reached its greatest extent. Napoleon married the Austrian archduchess
        Marie-Louise, hoping for a steadier Austrian alliance and an heir. Beyond France and the lands annexed
        to it, he controlled the Swiss Confederation, the Confederation of the Rhine, the Duchy of Warsaw and
        the Kingdom of Italy, and his allies included Spain under Joseph, Westphalia, Naples and
        Denmark-Norway. Britain held the sea and, behind the Lines of Torres Vedras, a foothold at Lisbon, while
        the Spanish were besieged in Cadiz. Napoleon later blamed the war in the peninsula for his ruin.""",
        date=when(1810), camera={"center": [11.0, 46.5], "zoom": 3.8},
        entities=[fr("greatest extent, 1810"), ent("Confederation of the Rhine", "Q154741", role="client confederation", show=True),
                  ent("Kingdom of Italy (Napoleonic)", "Q223936", role="client kingdom", show=True),
                  ent("Duchy of Warsaw", "Q152115", role="client state", show=True), ent("Lines of Torres Vedras", "Q1826718", role="British hold on Lisbon"),
                  ent(*BRITAIN, role="held the sea", show=True)])
    st.state("nap-1809", active=False)
    for fid in ("aspern", "wagram", "madrid", "lisbon"):
        st.state(fid, active=False)
    for fid in ("torres-vedras", "cadiz", "madrid", "lisbon"):
        st.state(fid, active=True)
    st.state("empire-core", area=ANNEX_1810)
    st.state("client-states", area=CL_1810)
    st.hide("army-1809")
    st.hide("austrian-1809")
    st.put("wellington", at=offset(TORRES_VEDRAS, east=4_000, north=1_000))
    st.note(offset(CADIZ, east=60_000, north=45_000), "The Spanish regency besieged in Cadiz", "event")

    # 9 -- January 1812 - June 1813
    st.step("iberia-1812", "Salamanca and Vitoria", "January 1812 - 21 June 1813", """
        Wellington advanced from Portugal in the new year of 1812, took the fortress towns of Ciudad Rodrigo
        and Badajoz and crushed a French army at Salamanca. He entered Madrid and pushed on to Burgos, then
        fell back to Portugal when French forces gathered against him. The French had to end their siege of
        Cadiz and leave Andalusia and Asturias for good. In May 1813, moving his base from Lisbon to
        Santander, he swept north, took Burgos, and on 21 June at Vitoria the allied armies beat Joseph
        Bonaparte's, finally breaking French power in Spain. The French fell back over the Pyrenees.""",
        date=when(1812, 1, end=(1813, 6, 21)), camera={"center": [-4.5, 40.5], "zoom": 5.4},
        entities=[fr(), ent(*BRITAIN, role="Anglo-Portuguese army", show=True), ent("Kingdom of Portugal", "Q45670", role="ally", show=True),
                  ent("Arthur Wellesley, 1st Duke of Wellington", "Q131691", role="allied commander"),
                  ent("Battle of Salamanca", "Q708580", role="Wellington's victory, 22 July 1812"),
                  ent("Battle of Vitoria", "Q276059", role="allied victory, 21 June 1813")])
    st.state("torres-vedras", active=False)
    st.state("wellington-iberia", active=True, line=_line(WELL_IBERIA))
    for fid in ("salamanca", "vitoria"):
        st.state(fid, active=True)
    st.state("client-states", area=CL_1812)
    st.put("wellington", move="advance", via=WELL_IBERIA[1:-1], at=offset(VITORIA, east=-6_000, north=-3_000),
           mlabel="1812: Ciudad Rodrigo, Salamanca, Madrid; 1813: Vitoria")
    conj()
    st.put("french-spain", start=offset(SALAMANCA, east=-9_000, north=-4_000), move="retreat", via=[VALLADOLID, BURGOS],
           at=offset(VITORIA, east=6_000, north=2_000), state="routed", mlabel="Salamanca to Vitoria")
    conj()
    st.note(offset(CADIZ, east=20_000, north=25_000), "Siege of Cadiz lifted; Andalusia lost", "event")

    # 10 -- June - September 1812
    st.step("russia-advance", "Into Russia", "24 June - 14 September 1812", """
        Russia had refused to enforce the Continental System, and both emperors wanted control of Poland. On
        24 June 1812 Napoleon crossed the Niemen with a Grande Armee of about 450,000 men, perhaps 200,000 of
        them Frenchmen and the rest from allied and subject states. Barclay de Tolly's Russians retreated and
        burned the land behind them, and typhus, dysentery and hunger thinned the French before any great
        battle. Smolensk fell after fighting on 16 to 18 August. Kutuzov, given command, fought at Borodino on
        7 September, the bloodiest single day of the wars with at least 70,000 casualties. The French held
        the field but did not destroy the Russians, and entered Moscow on 14 September, a largely empty city
        that had been set afire.""",
        date=when(1812, 6, 24, end=(1812, 9, 14)), camera={"center": [31.0, 54.8], "zoom": 5.0},
        entities=[fr(), ent(*RUSSIA, role="invaded, 1812", show=True), ent("French invasion of Russia", "Q179250", role="June-December 1812"),
                  ent("Battle of Smolensk", "Q1071578", role="16-18 August 1812"), ent("Battle of Borodino", "Q184320", role="7 September 1812"),
                  ent("Mikhail Kutuzov", "Q185801", role="took command before Borodino"), ent("Alexander I of Russia", "Q15193", role="refused to treat")])
    st.state("wellington-iberia", active=False)
    st.state("russia-front", active=True)
    st.state("russia-advance", active=True, line=_line(R1812))
    for fid in ("smolensk", "borodino", "moscow", "warsaw"):
        st.state(fid, active=True)
    for fid in ("salamanca", "vitoria", "madrid", "lisbon", "cadiz"):
        st.state(fid, active=False)
    st.hide("wellington")
    st.hide("french-spain")
    st.put("grande-armee", start=offset(KAUNAS, east=-45_000, north=-20_000), move="march", via=R1812[:-1], at=offset(MOSCOW, east=-8_000, north=-3_000),
           mlabel="Niemen to Moscow")
    conj()
    st.put("russian-main", start=offset(VILNIUS, east=15_000, north=10_000), move="retreat", via=[VITEBSK, SMOLENSK, BORODINO],
           at=offset((38.0, 55.2), east=0, north=0), mlabel="the Russians fall back, then south of Moscow")
    conj()
    st.note(offset(BORODINO, east=-35_000, north=30_000), "Borodino: at least 70,000 casualties in a day", "clash")

    # 11 -- October - December 1812
    st.step("retreat-1812", "The retreat from Moscow", "October - 14 December 1812", """
        Alexander would not treat for peace, and in October Napoleon began the retreat. He tried to reach
        Kaluga and the unravaged south, but at Maloyaroslavets on 24 October the rebuilt Russian army blocked
        the road, and he had to go back along the Smolensk road he had already stripped bare. Horses died,
        supply collapsed, and winter and the raids of peasants and irregulars finished what hunger had begun.
        Only remnants of the army struggled across the Berezina in late November, with the Russians in
        pursuit. Napoleon left the army for Paris, and the last enemy troops left Russia on 14 December.""",
        date=when(1812, 10, end=(1812, 12, 14)), camera={"center": [31.0, 54.8], "zoom": 5.0},
        entities=[fr("army all but destroyed"), ent(*RUSSIA, role="pursued the retreat", show=True),
                  ent("Battle of Maloyaroslavets", "Q598090", role="24 October 1812"), ent("Battle of the Berezina", "Q555839", role="26-29 November 1812"),
                  ent("French invasion of Russia", "Q179250", role="the Great Retreat")])
    st.state("russia-front", active=False)
    st.state("retreat-1812", active=True, line=_line(RETREAT_1812))
    for fid in ("maloyaroslavets", "berezina"):
        st.state(fid, active=True)
    st.put("grande-armee", move="retreat", via=RETREAT_1812[1:-1], at=offset(KAUNAS, east=-6_000, north=-3_000), state="routed",
           mlabel="remnants across the Berezina, late November")
    conj()
    st.put("russian-main", move="pursuit", via=[MALOYAROSLAVETS, VYAZMA], at=offset(BEREZINA, east=20_000, north=4_000))
    conj()
    st.note(offset(MOSCOW, east=30_000, north=-30_000), "Napoleon turns back; the road to Kaluga is closed", "event")

    # 12 -- May - August 1813
    st.step("germany-1813", "Lutzen, Bautzen and Dresden", "May - 27 August 1813", """
        After the Russian disaster Prussia, Sweden and several German states changed sides. Napoleon built a
        new army, from 30,000 to 130,000 men and in the end some 400,000. He beat the allies at Lutzen on 2
        May and Bautzen on 20 and 21 May, both battles of over 250,000 men. An armistice ran from 4 June to 13
        August, during which Austria came out against him. When it ended the allies had about 800,000
        front-line soldiers in Germany, while he could count on no more than 450,000 men. He won again at Dresden on 26 and
        27 August, but his marshals' failures and a slow follow-up wasted the gain.""",
        date=when(1813, 5, end=(1813, 8, 27)), camera={"center": [12.5, 51.0], "zoom": 5.8},
        entities=[fr(), ent(*PRUSSIA, role="changed sides, 1813", show=True), ent(*AUSTRIA, role="joined the coalition, August 1813", show=True),
                  ent("Battle of Lützen", "Q329534", role="2 May 1813"), ent("Battle of Dresden", "Q17594", role="26-27 August 1813"),
                  ent(*RUSSIA, role="Sixth Coalition", show=True)])
    st.state("retreat-1812", active=False)
    for fid in ("maloyaroslavets", "berezina", "smolensk", "borodino", "moscow"):
        st.state(fid, active=False)
    st.state("nap-1813", active=True, line=_line(N1813))
    for fid in ("lutzen", "dresden-battle", "dresden"):
        st.state(fid, active=True)
    st.state("client-states", area=CL_1812)
    st.hide("grande-armee")
    st.hide("russian-main")
    st.put("army-1813", start=MAINZ, move="march", via=N1813[1:-1], at=offset(DRESDEN, east=-6_000, north=3_000), mlabel="Mainz to Lutzen and Dresden")
    conj()
    st.put("allies-1813", start=PRAGUE, move="advance", via=[(13.9, 50.5)], at=offset(DRESDEN, east=14_000, north=-12_000))
    conj()

    # 13 -- October - November 1813
    st.step("leipzig", "Leipzig, the Battle of the Nations", "16 October - November 1813", """
        At Leipzig, from 16 to 19 October, some 191,000 French faced more than 300,000 allies in the
        Battle of the Nations, and the beaten French had to withdraw from Germany. The Confederation of the
        Rhine fell apart, and Denmark-Norway, Napoleon's last ally, was left isolated. In November Metternich
        offered the Frankfurt proposals: Napoleon would remain emperor, but of a France reduced to its natural
        frontiers, losing control of most of Italy and Germany and the Netherlands. Still expecting to win, he
        refused.""",
        date=when(1813, 10, 16, end=(1813, 11)), camera={"center": [11.0, 51.0], "zoom": 5.8},
        entities=[fr(), ent("Battle of Leipzig", "Q151005", role="allied victory, 16-19 October 1813"),
                  ent("Confederation of the Rhine", "Q154741", role="dissolved by December 1813", show=True),
                  ent(*PRUSSIA, role="Sixth Coalition", show=True), ent(*AUSTRIA, role="Sixth Coalition", show=True)])
    st.state("nap-1813", line=_line(N1813, N1813B))
    st.state("nap-1813-retreat", active=True, line=_line(N1813C))
    st.state("leipzig", active=True, state="contested")
    st.state("lutzen", active=False)
    st.state("dresden-battle", active=False)
    st.state("client-states", area=CL_1813)
    st.put("army-1813", move="retreat", via=[DRESDEN, LEIPZIG, ERFURT, (9.9, 50.4), HANAU], at=offset(MAINZ, east=6_000, north=-3_000), state="routed",
           mlabel="Dresden, Leipzig, back to the Rhine")
    conj()
    st.put("allies-1813", move="advance", via=[(12.9, 51.0)], at=offset(LEIPZIG, east=9_000, north=4_000))
    conj()
    st.note(offset(LEIPZIG, east=45_000, north=30_000), "191,000 French against over 300,000 allies", "clash")

    # 14 -- January - April 1814
    st.step("france-1814", "The campaign of France", "January - 11 April 1814", """
        The allies invaded France on two fronts: Russians, Austrians and Prussians from the east, British,
        Spanish and Portuguese from the west. With never more than 70,000 men against over half a million,
        Napoleon fought his Six Days' Campaign and won many battles against the forces advancing on Paris, but
        numbers steadily forced him back, and at Chaumont on 9 March the allies agreed to hold together until
        his total defeat. After Arcis-sur-Aube on 20 and 21 March they entered Paris on 30 March. As they
        closed in he agreed to the Frankfurt terms, but too late, and he rejected the harsher terms they now
        offered. He abdicated on 6 April, and the Treaty of Fontainebleau of 11 April ended his rule as emperor
        and sent him into exile on Elba.""",
        date=when(1814, 1, end=(1814, 4, 11)), camera={"center": [3.0, 47.8], "zoom": 5.3},
        entities=[fr("France invaded"), ent(*RUSSIA, role="Sixth Coalition", show=True), ent(*AUSTRIA, role="Sixth Coalition", show=True),
                  ent(*PRUSSIA, role="Sixth Coalition", show=True), ent(*BRITAIN, role="Sixth Coalition", show=True),
                  ent("Battle of Paris", "Q780921", role="30-31 March 1814"), ent("Battle of Arcis-sur-Aube", "Q776552", role="20-21 March 1814"),
                  ent("Treaty of Fontainebleau", "Q690989", role="abdication, 11 April 1814")])
    st.state("nap-1813", active=False)
    st.state("nap-1813-retreat", active=False)
    st.state("leipzig", active=False)
    st.state("dresden", active=False)
    st.state("paris", active=False)
    st.state("nap-1814", active=True, line=_line(N1814))
    st.state("allied-1814", active=True, line=_line(ALLIED_1814))
    for fid in ("arcis", "paris-1814", "fontainebleau"):
        st.state(fid, active=True)
    st.state("empire-core", area=FR_CORE)
    st.state("client-states", active=False)
    st.hide("army-1813")
    st.hide("allies-1813")
    st.put("army-1814", start=PARIS, move="march", via=N1814[1:-1], at=offset(FONTAINEBLEAU, east=-3_000, north=5_000), mlabel="Six Days, Arcis, Fontainebleau")
    conj()
    st.put("allied-1814", start=BASEL, move="advance", via=ALLIED_1814[1:-1], at=offset(PARIS_1814, east=9_000, north=2_000), mlabel="Langres, Troyes, Paris")
    conj()
    st.put("wellington", start=VITORIA, move="advance", via=[(-1.9, 43.2)], at=offset(BAYONNE, east=12_000, north=-3_000), mlabel="from the Pyrenees")
    conj()

    # 15 -- April 1814 - February 1815
    st.step("elba", "Exile on Elba", "April 1814 - February 1815", """
        The allies exiled Napoleon to the island of Elba off the Tuscan coast and restored power to the
        Bourbons in France. While he governed his small island, the great powers began to redraw the map of
        Europe; the Congress of Vienna produced a balance of power by resizing the main powers so that they
        could balance each other, and it enlarged Prussia and gave her the Rhineland and Westphalia. Britain
        emerged as the leading economic power, with a navy that ruled the seas. On 26 February 1815, after
        nearly ten months on the island, Napoleon escaped.""",
        date=when(1814, 4, end=(1815, 2)), camera={"center": [8.0, 44.5], "zoom": 5.2},
        entities=[ent("Elba", "Q45328", role="Napoleon's place of exile"), ent("Napoleon", "Q517", role="emperor in exile"),
                  ent(*BRITAIN, role="leading power after 1815", show=True), fr("overthrown, April 1814")])
    st.state("nap-1814", active=False)
    st.state("allied-1814", active=False)
    st.state("arcis", active=False)
    st.state("paris-1814", active=False)
    st.state("fontainebleau", active=False)
    st.state("paris", active=True)
    st.state("elba-voyage", active=True, line=_sea(ELBA_SEA))
    st.state("portoferraio", active=True)
    st.hide("army-1814")
    st.hide("allied-1814")
    st.hide("wellington")
    st.put("napoleon-elba", start=FREJUS, move="sail", via=ELBA_SEA[1:-1], at=offset(PORTOFERRAIO, east=-1_000, north=0), mlabel="to Portoferraio, 4 May 1814")
    conj()

    # 16 -- March - May 1815
    st.step("return", "The Hundred Days begin", "1 March - May 1815", """
        Napoleon slipped away from Elba in February 1815 and landed at Cannes on 1 March. He travelled north
        to Paris, gathering support as he went, and overthrew Louis XVIII, opening the Hundred Days. The
        Seventh Coalition of Britain, Russia, Prussia, Sweden, Switzerland, Austria, the Netherlands and
        smaller German states rapidly gathered its armies. Napoleon raised 280,000 men, recalling well over a
        quarter of a million veterans to add to the 90,000-strong standing army; an initial coalition force
        of about 700,000 faced him. In Italy, Murat, still king of Naples, took up his cause and was crushed by the Austrians at
        Tolentino on 2 and 3 May.""",
        date=when(1815, 3, end=(1815, 5)), camera={"center": [5.5, 45.5], "zoom": 5.0},
        entities=[fr("restored, March 1815"), ent(*AUSTRIA, role="Seventh Coalition", show=True), ent(*BRITAIN, role="Seventh Coalition", show=True),
                  ent(*PRUSSIA, role="Seventh Coalition", show=True), ent(*RUSSIA, role="Seventh Coalition", show=True),
                  ent("Hundred Days", "Q199955", role="20 March - 8 July 1815"), ent("Joachim Murat", "Q151173", role="beaten at Tolentino")])
    st.state("elba-voyage", active=False)
    st.state("return-sea", active=True, line=_sea(RETURN_SEA))
    st.state("return-road", active=True, line=_line(RETURN_ROAD))
    st.state("cannes", active=True)
    st.hide("napoleon-elba")
    st.put("napoleon-1815", start=CANNES, move="march", via=RETURN_ROAD[1:-1], at=offset(PARIS, east=0, north=-6_000), mlabel="Cannes 1 March, Paris 20 March")
    conj()
    st.note(offset(TOLENTINO, east=-10_000, north=-60_000), "2-3 May: Murat crushed at Tolentino", "clash")

    # 17 -- June - July 1815
    st.step("waterloo", "Ligny, Waterloo and the end", "15 June - 15 July 1815", """
        Napoleon took about 124,000 men of the Army of the North in a surprise strike into Belgium on 15 June,
        to attack the allied armies before they combined. On 16 June he beat the Prussians at Ligny, while at
        Quatre Bras Ney's blocking action kept Wellington's forces from coming to Blucher's aid but failed to
        clear the crossroads; with the Prussians in retreat, Wellington fell back to a ridge south of Waterloo. Grouchy was sent after the
        Prussians, but they had regrouped at Wavre. On 18 June, after delaying the start for the ground to dry,
        Napoleon failed to dislodge Wellington, and when the Prussians struck his right flank a general allied
        advance broke his army. He abdicated again on 22 June, surrendered to the British at Rochefort on 15
        July and was sent to Saint Helena.""",
        date=when(1815, 6, 15, end=(1815, 7, 15)), camera={"center": [3.0, 48.5], "zoom": 5.0},
        entities=[fr("Hundred Days"), ent(*BRITAIN, role="Wellington's army", show=True), ent(*PRUSSIA, role="Blucher's army", show=True),
                  ent("Battle of Waterloo", "Q48314", role="allied victory, 18 June 1815"), ent("Battle of Ligny", "Q855429", role="16 June 1815"),
                  ent("Michel Ney", "Q40756", role="blocking action at Quatre Bras"), ent("Gebhard Leberecht von Blucher", "Q153522", role="Prussian commander"),
                  ent("Arthur Wellesley, 1st Duke of Wellington", "Q131691", role="allied commander")])
    st.state("return-sea", active=False)
    st.state("return-road", active=False)
    st.state("cannes", active=False)
    st.state("paris", active=True)
    st.state("waterloo-march", active=True, line=_line(N1815))
    for fid in ("ligny", "waterloo", "rochefort", "brussels"):
        st.state(fid, active=True)
    st.hide("napoleon-1815")
    st.put("armee-du-nord", start=(4.0, 50.15), move="march", via=N1815[1:-1], at=offset(WATERLOO, east=0, north=-3_500), state="engaged",
           mlabel="Charleroi, Ligny, Waterloo")
    conj()
    st.put("wellington-1815", start=BRUSSELS, move="march", via=[QUATRE_BRAS], at=offset(WATERLOO, east=-1_000, north=1_500), state="engaged")
    conj()
    st.put("blucher", start=offset(LIGNY, east=-3_000, north=0), move="retreat", via=[WAVRE], at=offset(WATERLOO, east=8_000, north=2_000), state="engaged",
           mlabel="regroups at Wavre, arrives on the right flank")
    conj()
    st.note(offset(ROCHEFORT, east=60_000, north=-45_000), "15 July: Napoleon surrenders to the British", "capture")

    # -- features ------------------------------------------------------------
    def city(fid: str, at, label: str, side: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "city", "label": label, "at": list(at), "side": side, "active": False, **extra}

    def site(fid: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("paris", PARIS, "Paris", "france"),
        city("cadiz", CADIZ, "Cadiz", "coalition"),
        city("vienna", VIENNA, "Vienna", "coalition"),
        city("berlin", BERLIN, "Berlin", "coalition"),
        city("warsaw", WARSAW, "Warsaw", "france"),
        city("madrid", MADRID, "Madrid", "france"),
        city("lisbon", LISBON, "Lisbon", "coalition"),
        city("moscow", MOSCOW, "Moscow", "coalition"),
        city("smolensk", SMOLENSK, "Smolensk", "coalition"),
        city("dresden", DRESDEN, "Dresden", "france"),
        city("cannes", CANNES, "Cannes", "france"),
        city("portoferraio", PORTOFERRAIO, "Portoferraio, Elba", "france"),
        city("brussels", BRUSSELS, "Brussels", "coalition"),
        city("fontainebleau", FONTAINEBLEAU, "Fontainebleau", "france"),
        city("rochefort", ROCHEFORT, "Rochefort", "coalition"),
        site("boulogne-camp", CAMP_SITE, "Camp of Boulogne", "Camp of Boulogne", "Q2935241"),
        {"id": "finisterre", "kind": "site", "label": "Cape Finisterre, 22 July", "at": list(FINISTERRE), "active": False},
        site("trafalgar", TRAFALGAR, "Trafalgar, 1805", "Battle of Trafalgar", "Q171416"),
        site("ulm", ULM, "Ulm, 1805", "Battle of Ulm", "Q159072"),
        site("austerlitz", AUSTERLITZ, "Austerlitz, 1805", "Battle of Austerlitz", "Q134114"),
        site("jena", JENA, "Jena-Auerstadt, 1806", "Battle of Jena-Auerstedt", "Q154426"),
        site("eylau", EYLAU, "Eylau, 1807", "Battle of Eylau", "Q331347"),
        site("friedland", FRIEDLAND, "Friedland, 1807", "Battle of Friedland", "Q241108"),
        site("tilsit", TILSIT, "Tilsit, 1807", "Treaties of Tilsit", "Q154596"),
        site("bailen", BAILEN, "Bailen, 1808", "Battle of Bailén", "Q1364346"),
        site("corunna", CORUNNA, "Corunna, 1809", "Battle of Corunna", "Q708088"),
        site("aspern", ASPERN, "Aspern-Essling, 1809", "Battle of Aspern-Essling", "Q541626"),
        site("wagram", WAGRAM, "Wagram, 1809", "Battle of Wagram", "Q467777"),
        site("torres-vedras", TORRES_VEDRAS, "Lines of Torres Vedras", "Lines of Torres Vedras", "Q1826718"),
        site("salamanca", SALAMANCA, "Salamanca, 1812", "Battle of Salamanca", "Q708580"),
        site("vitoria", VITORIA, "Vitoria, 1813", "Battle of Vitoria", "Q276059"),
        site("borodino", BORODINO, "Borodino, 1812", "Battle of Borodino", "Q184320"),
        site("maloyaroslavets", MALOYAROSLAVETS, "Maloyaroslavets, 1812", "Battle of Maloyaroslavets", "Q598090"),
        site("berezina", BEREZINA, "Berezina, 1812", "Battle of the Berezina", "Q555839"),
        site("lutzen", LUTZEN, "Lutzen, 1813", "Battle of Lützen", "Q329534"),
        site("dresden-battle", offset(DRESDEN, east=2_000, north=2_500), "Dresden, 1813", "Battle of Dresden", "Q17594"),
        site("leipzig", LEIPZIG, "Leipzig, 1813", "Battle of Leipzig", "Q151005"),
        site("arcis", ARCIS, "Arcis-sur-Aube, 1814", "Battle of Arcis-sur-Aube", "Q776552"),
        site("paris-1814", PARIS_1814, "Paris, 30 March 1814", "Battle of Paris", "Q780921"),
        site("ligny", LIGNY, "Ligny, 1815", "Battle of Ligny", "Q855429"),
        site("waterloo", WATERLOO, "Waterloo, 1815", "Battle of Waterloo", "Q48314"),
        region("empire-core", "extent", "France and the lands annexed to it", "france", FR_CORE),
        region("client-states", "influence", "Client and allied states", "france", CL_1803),
        region("portugal-front", "front", "Portugal occupied, 1807", "france", PORTUGAL_07),
        region("russia-front", "front", "Ground overrun, 1812", "france", RUSSIA_1812),
        march("villeneuve-route", "Villeneuve to Cadiz, 1805", "france", _sea(V_ROUTE), kind="voyage"),
        march("nap-1805", "The army of the Ocean Coasts to Austerlitz", "france", _line(N1805)),
        march("nap-1806", "Napoleon in Prussia and Poland, 1806-1807", "france", _line(N1806)),
        march("junot-route", "Occupation of Portugal, 1807", "france", _line(JUNOT)),
        march("nap-spain", "Napoleon to Madrid, 1808", "france", _line(NAP_SPAIN)),
        march("moore-route", "British retreat to Corunna", "coalition", _line(MOORE)),
        march("nap-1809", "Napoleon down the Danube, 1809", "france", _line(N1809)),
        march("wellington-iberia", "Wellington, 1812-1813", "coalition", _line(WELL_IBERIA)),
        march("russia-advance", "Grande Armee into Russia, 1812", "france", _line(R1812)),
        march("retreat-1812", "The retreat from Moscow", "france", _line(RETREAT_1812)),
        march("nap-1813", "Napoleon in Saxony, 1813", "france", _line(N1813)),
        march("nap-1813-retreat", "Retreat from Leipzig", "france", _line(N1813C)),
        march("nap-1814", "Napoleon's campaign in France, 1814", "france", _line(N1814)),
        march("allied-1814", "The allied advance on Paris, 1814", "coalition", _line(ALLIED_1814)),
        march("elba-voyage", "Napoleon to Elba, 1814", "france", _sea(ELBA_SEA), kind="voyage"),
        march("return-sea", "Return from Elba, February 1815", "france", _sea(RETURN_SEA), kind="voyage"),
        march("return-road", "Cannes to Paris, March 1815", "france", _line(RETURN_ROAD)),
        march("waterloo-march", "Army of the North, June 1815", "france", _line(N1815)),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        slug="napoleonic-wars",
        kind="war",
        entity={"name": "Napoleonic Wars", "wikidata": "Q78994"},
        chronicle={"slug": CHRONICLE},
        title="The Napoleonic Wars, 1803–1815",
        date_label="1803-1815",
        year=1803,
        period={"start": {"year": 1803, "month": 5}, "end": {"year": 1815}},
        camera={"center": [14.0, 48.0], "zoom": 3.7},
        intro=(
            "The Napoleonic Wars were a series of conflicts fought from 1803 to 1815 between France under Napoleon and "
            "changing coalitions of European powers, begun when Britain declared war on 18 May 1803. Napoleon beat "
            "Austria and Russia at Austerlitz in 1805, Prussia at Jena in 1806 and Russia again at Friedland in 1807, "
            "while Britain won the sea at Trafalgar and tied down French armies in Spain and Portugal. By 1810 the "
            "French Empire and its client states covered most of the Continent. The invasion of Russia in 1812 all but "
            "destroyed the Grande Armee, the German states and Austria turned on Napoleon, and the allies beat him at Leipzig in "
            "1813 and took Paris in 1814. He escaped from Elba and was beaten at Waterloo in 1815. This map follows the "
            "wars in seventeen steps: the marches, the fleets, the battles and the shifting reach of the empire."
        ),
        outcome="The coalition won. Napoleon was exiled to Saint Helena, the Bourbons were restored in France and the Congress of Vienna redrew Europe; the Second Treaty of Paris of 20 November 1815 ended the wars.",
        uncertainty=(
            "Every route and shaded area is a reconstruction: the marches and sea passages run through named towns and "
            "passes and are otherwise schematic, as are the fleets and the armies' positions at the end of each step. "
            "The shaded areas are hulls drawn around named towns, not borders: the 1810 annexations, the client states "
            "and the Iberian ground were ragged and shifting, and in late 1813 only the Kingdoms of Italy and Naples are "
            "still shaded as clients. Counts differ between accounts. At Austerlitz one gives 25,000 allied casualties "
            "against fewer than 7,000 French; another gives 27,000-36,000 allied losses, 12,000-20,000 of them captured, "
            "against 8,569-9,288 French. At Leipzig one has 191,000 French against more than 300,000 allies; another has "
            "Napoleon's 177,000 against 257,000 allies on 16-17 October and 195,000 against 359,000 on 18-19 October. "
            "The Russian figures are the least certain: at the Berezina one account counts only 27,000 fit soldiers "
            "left, with 380,000 dead or missing and 100,000 captured; another has Napoleon there with about 49,000 "
            "troops and 40,000 stragglers, and puts the campaign's loss at about 380,000 dead, missing or taken "
            "prisoner. Napoleon took Vienna at the beginning of May 1809 in one account, in early July in another; "
            "in 1815 he raised 280,000 men in one, about 300,000 by June in another."
        ),
        legend=[
            {"swatch": "#1d4ed8", "label": "French march or voyage (reconstructed)", "style": "line"},
            {"swatch": "#b91c1c", "label": "Coalition march or voyage (reconstructed)", "style": "line"},
            {"swatch": "#1d4ed8", "label": "France and its client states (schematic)", "style": "fill"},
        ],
        sources=[
            {"title": "Napoleonic Wars - Wikipedia", "url": "https://en.wikipedia.org/wiki/Napoleonic_Wars", "kind": "web"},
            {"title": "Peninsular War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Peninsular_War", "kind": "web"},
            {"title": "French invasion of Russia - Wikipedia", "url": "https://en.wikipedia.org/wiki/French_invasion_of_Russia", "kind": "web"},
            {"title": "Battle of Trafalgar - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Trafalgar", "kind": "web"},
            {"title": "Battle of Waterloo - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Waterloo", "kind": "web"},
        ],
        sides=[
            {"id": "france", "name": "France and its client states", "color": "#1d4ed8", "polity": {"name": "First French Empire", "wikidata": "Q71084"},
             "commanders": [{"name": "Napoleon", "wikidata": "Q517", "role": "emperor and commander-in-chief"},
                            {"name": "Joseph Bonaparte", "wikidata": "Q7726", "role": "king of Spain"},
                            {"name": "Joachim Murat", "wikidata": "Q151173", "role": "king of Naples"},
                            {"name": "Louis-Nicolas Davout", "wikidata": "Q158778", "role": "marshal"},
                            {"name": "Michel Ney", "wikidata": "Q40756", "role": "marshal"}]},
            {"id": "coalition", "name": "The coalitions", "color": "#b91c1c", "polity": {"name": "United Kingdom of Great Britain and Ireland", "wikidata": "Q174193"},
             "commanders": [{"name": "Arthur Wellesley, 1st Duke of Wellington", "wikidata": "Q131691", "role": "Peninsula and Waterloo"},
                            {"name": "Horatio Nelson", "wikidata": "Q83235", "role": "Trafalgar"},
                            {"name": "Mikhail Kutuzov", "wikidata": "Q185801", "role": "Russia, 1805 and 1812"},
                            {"name": "Gebhard Leberecht von Blucher", "wikidata": "Q153522", "role": "Prussia, 1813-1815"},
                            {"name": "Archduke Charles of Austria", "wikidata": "Q84201", "role": "Austria, 1809"},
                            {"name": "Alexander I of Russia", "wikidata": "Q15193", "role": "tsar"}]},
        ],
        units=[
            {"id": "army-1805", "side": "france", "kind": "army", "label": "Army at Boulogne, then the Grande Armee"},
            {"id": "french-fleet", "side": "france", "kind": "fleet", "label": "Villeneuve's Franco-Spanish fleet"},
            {"id": "army-1806", "side": "france", "kind": "army", "label": "Napoleon's army, 1806-1807"},
            {"id": "french-portugal", "side": "france", "kind": "army", "label": "French army in Portugal"},
            {"id": "napoleon-spain", "side": "france", "kind": "army", "label": "Napoleon in Spain, 1808"},
            {"id": "army-1809", "side": "france", "kind": "army", "label": "Napoleon's army, 1809"},
            {"id": "french-spain", "side": "france", "kind": "army", "label": "Joseph Bonaparte's army"},
            {"id": "grande-armee", "side": "france", "kind": "army", "label": "Grande Armee in Russia"},
            {"id": "army-1813", "side": "france", "kind": "army", "label": "Napoleon's army, 1813"},
            {"id": "army-1814", "side": "france", "kind": "army", "label": "Napoleon's army, 1814"},
            {"id": "napoleon-elba", "side": "france", "kind": "group", "label": "Napoleon to Elba"},
            {"id": "napoleon-1815", "side": "france", "kind": "group", "label": "Napoleon from Elba"},
            {"id": "armee-du-nord", "side": "france", "kind": "army", "label": "Army of the North"},
            {"id": "british-fleet", "side": "coalition", "kind": "fleet", "label": "Royal Navy"},
            {"id": "mack", "side": "coalition", "kind": "army", "label": "Mack's Austrian army"},
            {"id": "allied-1805", "side": "coalition", "kind": "army", "label": "Austro-Russian army"},
            {"id": "prussian-army", "side": "coalition", "kind": "army", "label": "Prussian army"},
            {"id": "russian-1807", "side": "coalition", "kind": "army", "label": "Russian army, 1807"},
            {"id": "moore", "side": "coalition", "kind": "army", "label": "British army in Spain"},
            {"id": "austrian-1809", "side": "coalition", "kind": "army", "label": "Archduke Charles' army"},
            {"id": "wellington", "side": "coalition", "kind": "army", "label": "Wellington's Anglo-Portuguese army"},
            {"id": "russian-main", "side": "coalition", "kind": "army", "label": "Russian main army"},
            {"id": "allies-1813", "side": "coalition", "kind": "army", "label": "Allied armies in Saxony"},
            {"id": "allied-1814", "side": "coalition", "kind": "army", "label": "Allied army to Paris"},
            {"id": "wellington-1815", "side": "coalition", "kind": "army", "label": "Wellington's army"},
            {"id": "blucher", "side": "coalition", "kind": "army", "label": "Blucher's Prussians"},
        ],
        features=features,
    )
