"""World War I, 1914–1918 — map story builder (schema 3, war).

Anchors: battle and town points from each article's Wikidata P625 as read through
`research` (Tannenberg, Jutland, Caporetto, Vittorio Veneto, Megiddo, Marne, Verdun,
Somme, Gallipoli, Kut, Sarikamish, Dobro Pole, Beersheba, Romani, Mărășești,
Michael, Amiens, Meuse–Argonne, the armistice at Compiègne); towns from
OpenStreetMap through `places`. Facts from the Wikipedia articles "World War I",
"Battle of Tannenberg", "Gallipoli campaign", "Battle of Jutland", "Brusilov
offensive", "Battle of Caporetto", "Siege of Kut", "Battle of Megiddo (1918)",
"Battle of Vittorio Veneto" and "First Battle of the Marne". All routes, army
positions and shaded areas are reconstructions (`conjectural`): the front lines
are strips drawn through towns the sources name, not surveyed trench lines.
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
CHRONICLE = "world-war-i-campaigns-c-1914-1918-ce"
CHRONICLE_ENTRIES = {
    "frontiers": 0,
    "eastern-front": 5,
    "race-to-the-sea": 12,
    "ottoman-fronts": 14,
    "italian-front": 22,
    "kut-hejaz": 30,
    "verdun-somme": 31,
    "jutland": 35,
    "brusilov-romania": 36,
    "palestine-baghdad": 52,
    "caporetto": 63,
    "spring-offensive": 67,
    "hundred-days": 76,
    "collapse-armistice": 79,
}

SARAJEVO = (18.42886, 43.85792)        # assassination P625
BELGRADE = (20.44566, 44.81533)
VIENNA = (16.3725, 48.20835)
BERLIN = (13.39513, 52.51739)
LONDON = (-0.12777, 51.50745)
PARIS = (2.32004, 48.85889)
PETROGRAD = (30.31623, 59.94)          # St Petersburg centre (OSM first hit was 9 km off)
LIEGE = (5.57361, 50.64509)
BRUSSELS = (4.35249, 50.84674)
MONS = (3.95196, 50.45496)
GHENT = (3.72, 51.05)
LILLE = (3.06353, 50.63657)
SAINT_QUENTIN = (3.28768, 49.84653)
COMPIEGNE = (2.82632, 49.41795)
NOYON = (3.00003, 49.58056)
SOISSONS = (3.32761, 49.38376)
CHATEAU_THIERRY = (3.40271, 49.04574)
REIMS = (4.03193, 49.25779)
SEDAN = (4.94334, 49.70338)
AMIENS = (2.2957, 49.89417)
ALBERT = (2.65092, 50.0018)
PERONNE = (2.93235, 49.92908)
MONTDIDIER = (2.5702, 49.64602)
ARRAS = (2.77722, 50.29105)
CAMBRAI = (3.23461, 50.17575)
YPRES = (2.8846, 50.85219)
NIEUWPOORT = (2.75167, 51.12943)
CALAIS = (1.85384, 50.95248)
NANCY = (6.18341, 48.69372)
METZ = (6.17636, 49.1197)
MARNE = (3.38333, 49.01667)            # First Battle of the Marne P625
VERDUN = (5.42194, 49.20806)           # Battle of Verdun P625
SOMME = (2.6975, 50.01556)             # Battle of the Somme P625
MEUSE_ARGONNE = (5.14194, 49.2725)     # P625
MICHAEL = (3.28333, 49.85)             # Operation Michael P625
MARNE_1918 = (3.66667, 49.08333)       # Second Battle of the Marne P625
COMPIEGNE_ARMISTICE = (2.90611, 49.4275)
KIEL = (10.13556, 54.32271)
WILHELMSHAVEN = (8.1063, 53.52788)
SCAPA = (-3.07578, 58.89504)
JUTLAND = (5.9, 56.7)                  # P625
# East
WARSAW = (21.00672, 52.23196)
LUBLIN = (22.55468, 51.21819)
GUMBINNEN = (22.20148, 54.59217)
TANNENBERG = (20.5, 53.75)             # P625 (the fighting was near Allenstein)
NEIDENBURG = (20.42757, 53.36138)
OSTROLEKA = (21.57484, 53.07796)
LVIV = (24.03159, 49.84195)
PRZEMYSL = (22.77389, 49.78611)
GORLICE = (21.15938, 49.65829)
LUTSK = (25.32008, 50.74507)
BRODY = (25.14379, 50.0833)
KOLOMYIA = (25.03805, 48.52592)
CHERNIVTSI = (25.93765, 48.28647)
BUCHAREST = (26.10268, 44.43614)
BRASOV = (25.61057, 45.65251)
GIURGIU = (25.96564, 43.89613)
CONSTANTA = (28.65076, 44.17672)
BREST_LITOVSK = (23.6569, 52.0847)     # treaty P625
RIGA = (24.10518, 56.9494)
TALLINN = (24.7536, 59.437)
VILNIUS = (25.28, 54.69)
KYIV = (30.52414, 50.45003)
TARTU = (26.72, 58.38)
# Ottoman fronts
ERZURUM = (41.27277, 39.90632)
SARIKAMISH = (42.573, 40.3381)
BASRA = (47.8091, 30.49524)
KUT = (45.82472, 32.50556)             # siege P625
BAGHDAD = (44.38722, 33.30617)
SUEZ = (32.53709, 29.9745)
ROMANI = (32.648, 30.992)
RAFAH = (34.23636, 31.28771)
GAZA = (34.45814, 31.51287)
BEERSHEBA = (34.79971, 31.24977)
JERUSALEM = (35.22579, 31.77885)
MEGIDDO = (34.883, 32.4)
DAMASCUS = (36.30958, 33.51307)
MECCA = (39.82687, 21.42085)
MEDINA = (39.61112, 24.47115)
AQABA = (35.00754, 29.52665)
MAAN = (35.73333, 30.2)
DARAA = (36.10676, 32.62278)
CONSTANTINOPLE = (28.97587, 41.00638)
MUDROS = (25.27, 39.87)
HELLES = (26.18892, 40.04467)          # Seddülbahir
ANZAC = (26.274, 40.247)               # conjectural: Anzac Cove landing area
GALLIPOLI = (26.2775, 40.2375)         # campaign P625
CANAKKALE = (26.40289, 40.14627)
GELIBOLU = (26.67225, 40.40541)
# Italy and the Balkans
UDINE = (13.23584, 46.06346)
KOBARID = (13.6425, 46.21444)          # Caporetto P625
GORIZIA = (13.62523, 45.94413)
TRIESTE = (13.77728, 45.64965)
TRENTO = (11.12974, 46.10295)
ASIAGO = (11.50252, 45.91331)
PORDENONE = (12.65972, 45.95625)
VITTORIO_VENETO = (12.34694, 45.95583)  # P625
ISONZO = (13.55, 46.05)
SALONICA = (22.93527, 40.64032)
DOBRO_POLE = (21.885, 41.035)
SKOPJE = (21.4317, 41.99609)
SOFIA = (23.32174, 42.6977)
NEW_YORK = (-74.0, 40.6)

# ── routes: waypoints in marching order ──────────────────────────────────────
R_SCHLIEFFEN = [LIEGE, BRUSSELS, MONS, (3.5, 50.1), SAINT_QUENTIN]
R_TO_MARNE = [SAINT_QUENTIN, COMPIEGNE, (3.05, 49.2), (3.1, 49.0)]
R_RU1 = [(22.72, 54.62), GUMBINNEN]
R_RU2 = [OSTROLEKA, (21.0, 53.2), NEIDENBURG, (20.6, 53.62)]
R_GALICIA = [LUTSK, (24.7, 50.3), LVIV, (23.4, 49.8), PRZEMYSL]
R_GORLICE = [GORLICE, (21.6, 50.3), (22.1, 50.8), LUBLIN]
R_RACE = [(3.45, 49.45), NOYON, (2.9, 50.0), ARRAS, (2.95, 50.55), YPRES, NIEUWPOORT]
R_SARIKAMISH = [ERZURUM, (42.0, 40.2), SARIKAMISH]
R_BASRA = [(49.3, 29.6), (48.7, 29.95), BASRA]
R_FLEET_DARD = [MUDROS, (25.9, 39.95), (26.2, 40.02), (26.29, 40.077), (26.35, 40.115)]  # stops below the narrows
R_KUT = [BASRA, (47.4, 31.0), (47.15, 31.84), (46.7, 32.4), KUT]
R_KUT_BAGHDAD = [KUT, (45.0, 32.9), BAGHDAD]
R_SINAI = [SUEZ, ROMANI, RAFAH]
R_PALESTINE = [RAFAH, GAZA, BEERSHEBA, (34.95, 31.55), JERUSALEM]
R_MEGIDDO = [JERUSALEM, (35.0, 32.4), MEGIDDO, (35.3, 32.7), DAMASCUS]
R_ARAB = [MECCA, (39.1, 23.5), (37.2, 26.0), AQABA, offset(MAAN, east=-17_000, north=-17_000), (36.0, 31.6), DARAA, DAMASCUS]
R_GF = [SCAPA, (-1.0, 58.0), (2.5, 57.3), JUTLAND]
R_HSF = [WILHELMSHAVEN, (7.6, 54.0), (7.0, 55.0), (6.4, 56.0), JUTLAND]
R_AEF = [NEW_YORK, (-73.8, 40.4), (-71.0, 40.6), (-60.0, 42.0), (-40.0, 45.0), (-20.0, 47.5), (-8.0, 47.3), (-2.4, 47.1)]
R_BRUSILOV_N = [(26.4, 50.6), LUTSK, BRODY]
R_BRUSILOV_S = [(26.5, 48.2), CHERNIVTSI, KOLOMYIA]
R_ROMANIA = [(25.4, 45.3), BRASOV]
R_ISONZO_PUSH = [KOBARID, UDINE, PORDENONE, (12.45, 45.75)]
R_SALONICA = [SALONICA, DOBRO_POLE, SKOPJE]
R_ITALY_FINAL = [(12.3, 45.8), VITTORIO_VENETO, UDINE, TRIESTE]

# fronts as chains of points (conjectural)
FRONT_1914 = [NIEUWPOORT, (2.95, 50.85), (2.9, 50.65), (2.85, 50.3), ALBERT, (2.78, 49.7), NOYON, (3.3, 49.45), (4.0, 49.3),
              (5.0, 49.3), (5.35, 49.2), (5.55, 48.88), (6.05, 48.95), (6.4, 48.7), (7.0, 48.3), (7.3, 47.6), (7.5, 47.5)]
FRONT_1918 = [NIEUWPOORT, (2.95, 50.85), (2.8, 50.6), (2.7, 50.2), (2.55, 49.95), MONTDIDIER, (3.0, 49.55), (3.3, 49.45),
              CHATEAU_THIERRY, (3.95, 49.15), (5.0, 49.3), (5.35, 49.2), (5.55, 48.88), (6.05, 48.95), (6.4, 48.7), (7.0, 48.3),
              (7.3, 47.6), (7.5, 47.5)]
FRONT_HINDENBURG = [NIEUWPOORT, (2.95, 50.85), (3.0, 50.5), (3.1, 50.2), (3.2, 49.95), (3.3, 49.75), (3.4, 49.5), (3.7, 49.45),
                    (4.1, 49.4), (5.1, 49.4), (5.35, 49.2), (5.55, 48.88), (6.05, 48.95), (6.4, 48.7), (7.0, 48.3), (7.3, 47.6),
                    (7.5, 47.5)]
FRONT_ISONZO = [(13.7, 46.45), (13.58, 46.25), (13.57, 46.0), (13.5, 45.85), (13.55, 45.72)]
FRONT_PIAVE = [(11.85, 46.1), (11.85, 45.88), (12.05, 45.85), (12.3, 45.8), (12.5, 45.72), (12.7, 45.57)]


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


def _hull(*pts, km: float = 25) -> list:
    return hull_region(list(pts), km, max_points=32)


def _strip(pts: list, km: float = 6) -> list:
    """A thin band along a chain of points (a front line), built from small hulls so it follows the bends."""
    return merge_rings(*[_hull(a, b, km=km) for a, b in zip(pts, pts[1:])])


# ── regions (schematic) ──────────────────────────────────────────────────────
GERMAN_AUG = _hull(LIEGE, GHENT, LILLE, SAINT_QUENTIN, SEDAN, (5.4, 49.6), km=15)
GERMAN_SEPT = _hull(LIEGE, GHENT, LILLE, AMIENS, COMPIEGNE, (3.05, 49.0), (4.0, 48.95), SEDAN, (5.4, 49.3), km=15)
GERMAN_OCC_1914 = _hull(LIEGE, GHENT, LILLE, (2.85, 50.3), NOYON, SOISSONS, (4.1, 49.3), (5.4, 49.3), SEDAN, km=15)
EAST_1915 = _hull(WARSAW, LUBLIN, PRZEMYSL, LVIV, (21.3, 50.4), km=25)
BRUSILOV_GAINS = _hull(LUTSK, BRODY, KOLOMYIA, CHERNIVTSI, (25.0, 49.3), km=25)
ROMANIA_1916 = _hull(BUCHAREST, CONSTANTA, GIURGIU, (25.0, 44.9), (26.0, 45.1), km=30)
CEDED_1918 = _hull(TALLINN, TARTU, RIGA, VILNIUS, BREST_LITOVSK, KYIV, (31.0, 52.3), (30.0, 57.0), km=15)
ITALY_LOST = _hull(KOBARID, GORIZIA, UDINE, PORDENONE, (12.45, 45.75), km=12)
GAINS_1918 = merge_rings(_hull(SAINT_QUENTIN, ALBERT, MONTDIDIER, NOYON, PERONNE, km=12),
                         _hull(SOISSONS, CHATEAU_THIERRY, REIMS, MARNE_1918, km=12))
RECOVERED_1918 = _hull(AMIENS, ALBERT, SAINT_QUENTIN, CAMBRAI, ARRAS, MONTDIDIER, km=12)

G = ("German Empire", "Q43287")
AH = ("Austria-Hungary", "Q28513")
OTT = ("Ottoman Empire", "Q12560")
FRA = ("French Third Republic", "Q70802")
GBR = ("Britain", "Q174193")
RUS = ("Russian Empire", "Q34266")
ITA = ("Kingdom of Italy", "Q172579")
SRB = ("Kingdom of Serbia", "Q241748")
ROM = ("Kingdom of Romania", "Q203493")
BUL = ("Kingdom of Bulgaria", "Q147909")
USA = ("United States", "Q30")


def P(pair: tuple, role: str | None = None, show: bool = True) -> dict:
    return ent(*pair, role=role, show=show)


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    def go(uid: str, *pts, kind: str = "march", label: str | None = None, start=None, **extra) -> None:  # noqa: ANN001
        """Move a unit to the last point, through the others (a reconstructed path)."""
        st.put(uid, start=list(start) if start else None, move=kind, via=[list(p) for p in pts[:-1]], at=list(pts[-1]), mlabel=label, **extra)
        conj()

    def on(*fids: str, **kw) -> None:
        for f in fids:
            st.state(f, active=True, **kw)

    def off(*fids: str) -> None:
        for f in fids:
            st.state(f, active=False)

    # 1 ── June–August 1914
    st.step("july-crisis", "From Sarajevo to general war", "June–4 August 1914", """
        A political murder at Sarajevo at the end of June 1914 set off a month of diplomacy that ended in war.
        Believing that Serbian intelligence had helped plan the killing of Archduke Franz Ferdinand, Austrian
        officials sent Serbia a ten-point ultimatum on 23 July, drafted so that it could not be wholly accepted.
        Serbia yielded on almost everything, but Austria-Hungary broke off relations and declared war on 28 July,
        shelling Belgrade. Russia mobilised for Serbia on 30 July, and Germany, which had always planned for two
        fronts, mobilised the next day and was at war with Russia on 1 August. It declared war on France on 3
        August, invaded Belgium on the 4th, and Britain was at war with Germany by midnight.""",
        date=when(1914, 6, end=(1914, 8, 4)), camera={"center": [12.0, 49.0], "zoom": 4.0},
        entities=[P(G, "mobilised 31 July"), P(AH, "declared war on Serbia, 28 July"), P(SRB, "ultimatum, 23 July"),
                  P(RUS, "mobilised 30 July"), P(FRA, "ordered general mobilisation"), P(GBR, "war on Germany, 4 August"),
                  ent("Assassination of Archduke Franz Ferdinand", "Q192050", role="Sarajevo, end of June 1914")])
    on("sarajevo", "belgrade", "vienna", "berlin", "paris", "london", "petrograd")
    st.note(offset(SARAJEVO, east=45_000, north=-15_000), "Franz Ferdinand killed at Sarajevo", "death")
    st.note(offset(BELGRADE, east=-80_000, north=40_000), "28 July: Belgrade shelled", "clash")

    # 2 ── August 1914
    st.step("frontiers", "The Schlieffen sweep and the Battle of the Frontiers", "4–31 August 1914", """
        Under the Schlieffen Plan about 80 per cent of the German army stood in the west, its right wing swinging
        through Belgium to wheel round Paris and pin the French against the Swiss border. Helmuth von Moltke had
        shifted strength to his left and dropped the march through the Netherlands, so any delay in Belgium
        threatened the plan; the historian Richard Holmes argues that this left the right wing too weak for
        decisive success. French Plan XVII meanwhile threw offensives into Alsace-Lorraine, which failed
        disastrously, with casualties exceeding 260,000. The Germans won at Mons and in the Battle of the
        Frontiers, and by the end of August the Allied left, the British Expeditionary Force among it, was in
        full retreat.""",
        date=when(1914, 8, 4, end=(1914, 8, 31)), camera={"center": [4.8, 49.6], "zoom": 6.3},
        entities=[P(G, "right wing through Belgium"), P(FRA, "Plan XVII offensive"), P(GBR, "expeditionary force in retreat"),
                  ent("Battle of the Frontiers", "Q687572", role="August 1914")])
    on("liege", "brussels", "mons", "nancy", "r-schlieffen", "german-held")
    st.state("r-schlieffen", line=_line(R_SCHLIEFFEN))
    st.state("german-held", area=GERMAN_AUG)
    go("de-right", *R_SCHLIEFFEN[1:], start=offset(LIEGE, east=-8_000, north=6_000), label="through Belgium")
    go("bef", (3.8, 50.2), offset(MONS, east=-6_000, north=-8_000), start=offset(COMPIEGNE, east=0, north=120_000), kind="advance")
    st.put("fr-lorraine", start=offset(NANCY, east=-10_000, north=-8_000), move="attack", via=[(6.55, 48.8)],
           at=offset(NANCY, east=45_000, north=18_000), mlabel="Alsace-Lorraine offensive")
    conj()

    # 3 ── August 1914 – spring 1915
    st.step("eastern-front", "Tannenberg, Galicia and the Gorlice breakthrough", "August 1914 – May 1915", """
        Russia kept a promise to France by sending two armies into East Prussia from 17 August, hurried forward
        without much of their supply. The Russian First Army forced the German Eighth Army to retreat after
        Gumbinnen, but the Germans, under their new commanders Hindenburg and Ludendorff and shifted fast by
        rail, then surrounded and destroyed the Second Army at Tannenberg on 26–30 August; its commander,
        Samsonov, killed himself. Russia did better against Austria-Hungary in Galicia, where the fortress of
        Przemyśl surrendered to it on 22 March 1915 after a long siege, but by spring 1915 it was driven out, and the May offensive at Gorlice and Tarnów let
        the Central Powers invade Russian Poland.""",
        date=when(1914, 8, 17, end=(1915, 5)), camera={"center": [22.0, 52.2], "zoom": 5.3},
        entities=[P(G, "Eighth Army: Hindenburg and Ludendorff"), P(RUS), P(AH),
                  ent("Battle of Tannenberg", "Q153858", role="Second Army destroyed, 26–30 August 1914"),
                  ent("Battle of Galicia", "Q659246", role="Russian advance, from 23 August"),
                  ent("Siege of Przemyśl", "Q698828", role="from September 1914")])
    on("warsaw", "lviv", "przemysl", "tannenberg", "r-ru1", "r-ru2", "r-galicia", "r-gorlice", "east-1915")
    st.state("r-ru1", line=_line(R_RU1))
    st.state("r-ru2", line=_line(R_RU2))
    st.state("r-galicia", line=_line(R_GALICIA))
    st.state("r-gorlice", line=_line(R_GORLICE))
    st.state("tannenberg", state="contested")
    go("ru-1st", GUMBINNEN, start=(22.72, 54.62), label="Gumbinnen: the Germans pull back")
    go("ru-2nd", *R_RU2[1:], start=offset(OSTROLEKA, east=0, north=-10_000), state="destroyed", label="encircled at Tannenberg")
    go("de-8th", (21.4, 54.0), offset(TANNENBERG, east=10_000, north=-12_000), start=(22.3, 54.4), label="by rail", state="engaged")
    go("ru-galicia", *R_GALICIA[1:], start=offset(LUTSK, east=20_000, north=0), label="Galicia, 1914")
    st.put("ah-galicia", at=offset(LVIV, east=-70_000, north=-10_000))
    go("cp-gorlice", *R_GORLICE[1:], start=offset(GORLICE, east=-6_000, north=-4_000), label="May 1915: into Poland")
    for u in ("de-right", "bef", "fr-lorraine"):
        st.hide(u)
    st.note(offset(TANNENBERG, east=-65_000, north=40_000), "Samsonov's army destroyed; he took his own life", "death")

    # 4 ── 5–12 September 1914
    st.step("marne", "The First Battle of the Marne", "5–12 September 1914", """
        The Germans pursued the Allies more than 250 kilometres south and stood 40 kilometres from Paris, but
        they were exhausted and had outrun their supplies. Joffre kept the French army in order and reinforced it
        from his eastern flank, and Gallieni, military governor of Paris, saw that the German right was exposed.
        On 4 September Joffre ordered a counter-offensive. Kluck, who had disobeyed orders, opened a gap between
        the German armies, and the French and the British expeditionary force drove into it, pushing the Germans
        back 40 to 80 kilometres to the Aisne. Neither side had strength left to finish it.""",
        date=when(1914, 9, 5, end=(1914, 9, 12)), camera={"center": [3.4, 49.2], "zoom": 7.4},
        entities=[P(G, "Kluck's army disobeyed orders"), P(FRA, "Joffre and Gallieni"), P(GBR, "expeditionary force in the gap"),
                  ent("First Battle of the Marne", "Q190712", role="the German advance halted")])
    on("marne", "paris", "reims")
    st.state("marne", state="contested")
    st.state("r-schlieffen", line=_line(R_SCHLIEFFEN, R_TO_MARNE))
    st.state("german-held", area=GERMAN_SEPT)
    for u in ("ru-1st", "ru-2nd", "de-8th", "ru-galicia", "ah-galicia", "cp-gorlice"):
        st.hide(u)
    go("de-right", *R_TO_MARNE[1:], start=offset(SAINT_QUENTIN, east=0, north=6_000), state="engaged", label="the high-water mark")
    go("bef", (3.1, 48.85), offset(MARNE, east=-14_000, north=-4_000), start=(2.95, 48.72), state="engaged",
       label="6–8 September: into the gap", kind="advance")
    go("fr-west", (2.5, 48.7), offset(MARNE, east=18_000, north=-26_000), start=offset(PARIS, east=-30_000, north=-5_000), kind="attack",
       label="the counter-offensive")
    st.hide("fr-lorraine")

    # 5 ── 13 September – November 1914
    st.step("race-to-the-sea", "The Race to the Sea", "17 September – 22 November 1914", """
        After the Marne each side tried to turn the other's open flank, and every move north drew a matching move,
        so that the armies stretched the line towards the Channel in what was later called the Race to the Sea.
        The race ended in Flanders, where in the First Battle of Ypres, from 19 October to 22 November, French,
        British and Belgian troops repulsed the German attacks.
        By the end of 1914 a continuous line of trenches ran from the Channel to the Swiss frontier. The Germans,
        who usually chose where to stand, held the better ground and most of France's coalfields; they had
        inflicted 230,000 more casualties than they suffered but had lost the quick victory they needed.""",
        date=when(1914, 9, 17, end=(1914, 11, 22)), camera={"center": [3.6, 49.8], "zoom": 6.4},
        entities=[P(G), P(FRA), P(GBR), ent("Race to the Sea", "Q250747", role="17 September – 19 October 1914"),
                  ent("First Battle of Ypres", "Q853976", role="October–November 1914")])
    on("ypres", "r-race", "front-1914", "german-held")
    st.state("marne", state=None)
    st.state("r-race", line=_line(R_RACE))
    st.state("front-1914", area=_strip(FRONT_1914))
    st.state("german-held", area=GERMAN_OCC_1914)
    st.state("r-schlieffen", active=False)
    go("de-right", (3.3, 49.2), (3.45, 49.45), kind="retreat", label="back to the Aisne")
    st.hide("de-right")
    go("de-north", NOYON, (2.95, 50.3), offset(YPRES, east=18_000, north=-10_000), start=(3.55, 49.4), label="outflanking north")
    go("bef", (3.4, 49.5), (2.95, 50.1), offset(YPRES, east=-4_000, north=-6_000), label="to Flanders")
    st.hide("fr-west")
    st.note(offset(YPRES, east=-35_000, north=25_000), "Ypres, October–November: German attacks repulsed", "clash")

    # 6 ── November 1914 – January 1915
    st.step("ottoman-fronts", "The Ottoman Empire joins in", "November 1914 – January 1915", """
        The Ottoman Empire threatened Russia's Caucasus provinces and Britain's route to India through the Suez
        Canal. In December 1914 Enver Pasha attacked the Russians in the mountains in winter, with 100,000 men, and
        lost 86 per cent of them at Sarikamish. In Mesopotamia the British landed at Fao in 1914 and
        advanced to Basra to secure the oil fields in nearby Persia. The Ottomans and Germans also invaded Persia in December, to cut Russian and
        British access to the oil at Baku, and the Canal was defended in 1915 and 1916.""",
        date=when(1914, 11, end=(1915, 1)), camera={"center": [43.0, 35.5], "zoom": 5.0},
        entities=[P(OTT, "Enver Pasha, supreme commander"), P(RUS, "Caucasus front"), P(GBR, "Mesopotamia and Suez"),
                  ent("Battle of Sarikamish", "Q250652", role="December 1914 – January 1915")])
    on("erzurum", "sarikamish", "basra", "suez", "constantinople", "r-sarikamish", "r-basra")
    st.state("r-sarikamish", line=_line(R_SARIKAMISH))
    st.state("r-basra", line=_sea(R_BASRA))
    off("r-race")
    st.state("sarikamish", state="contested")
    go("tr-3rd", *R_SARIKAMISH[1:], start=offset(ERZURUM, east=-6_000, north=-4_000), state="destroyed", label="Enver's winter attack")
    st.put("ru-caucasus", at=offset(SARIKAMISH, east=10_000, north=6_000))
    go("ind-force", (48.7, 29.95), offset(BASRA, east=-3_000, north=-6_000), start=(49.3, 29.6), kind="sail", label="Basra")
    st.hide("de-north")
    st.hide("bef")
    st.note(offset(SUEZ, east=45_000, north=40_000), "Suez Canal defended, 1915–16", "event")

    # 7 ── February 1915 – January 1916
    st.step("gallipoli", "Gallipoli", "19 February 1915 – 9 January 1916", """
        Britain, France and Russia tried to knock the Ottoman Empire out of the war by taking the Turkish straits
        and exposing Constantinople to bombardment. In March 1915 the Allied fleet failed to force the Dardanelles,
        and on 25 April troops landed on the Gallipoli peninsula: the Australians and New Zealanders on the Aegean
        coast and the British at the tip, at Helles, while the French made a diversionary landing on the Asian
        shore before joining the British at Helles. After eight months and about 250,000 casualties on each side the
        land campaign was abandoned in January 1916. It made Mustafa Kemal's name and has a place in Turkish and
        Anzac memory.""",
        date=when(1915, 2, 19, end=(1916, 1, 9)), camera={"center": [26.4, 40.2], "zoom": 8.2},
        entities=[P(OTT, "defenders of the straits"), P(GBR, "naval and land attack"), P(FRA), ent("Gallipoli campaign", "Q164983", role="Ottoman victory")])
    on("gallipoli-site", "r-dardanelles", "canakkale")
    st.state("r-dardanelles", line=_sea(R_FLEET_DARD))
    off("r-sarikamish", "r-basra")
    st.state("sarikamish", state=None)
    go("allied-fleet", *R_FLEET_DARD[1:], start=offset(MUDROS, east=-8_000, north=3_000), kind="sail", label="18 March 1915: repulsed at the narrows")
    go("anzac", offset(ANZAC, east=-15_000, north=-8_000), ANZAC, start=offset(MUDROS, east=2_000, north=-4_000), kind="landing",
       label="25 April: landing")
    go("helles", offset(HELLES, east=-12_000, north=-6_000), offset(HELLES, east=-1_500, north=500), start=offset(MUDROS, east=2_000, north=4_000), kind="landing",
       label="landing at the tip")
    st.put("tr-gallipoli", at=offset(GALLIPOLI, east=14_000, north=-8_000))
    st.hide("ru-caucasus")
    st.hide("tr-3rd")
    st.hide("ind-force")

    # 8 ── 23 May 1915 – August 1916
    st.step("italian-front", "Italy and the Isonzo", "23 May 1915 – August 1916", """
        Italy, long tied to the Triple Alliance on paper, bargained with both sides, and in the secret Treaty of
        London of April 1915 the Allies promised it Austrian territory. On 23 May it declared war on
        Austria-Hungary. Luigi Cadorna then launched one frontal assault after another on the Isonzo, in high
        mountain country where supply was hard, and made little progress at heavy cost. In spring 1916 the
        Austrians struck from Trentino at Asiago in the Strafexpedition and were thrown back, and in August the
        Italians took Gorizia.""",
        date=when(1915, 5, 23, end=(1916, 8)), camera={"center": [12.6, 46.0], "zoom": 7.2},
        entities=[P(ITA, "entered the war, 23 May 1915"), P(AH, "Alpine and Isonzo front"),
                  ent("Battles of the Isonzo", "Q681517", role="1915–1917")])
    on("udine", "gorizia", "trento", "isonzo-front")
    st.state("isonzo-front", area=_strip(FRONT_ISONZO, 5))
    st.state("gorizia", state="captured", by="allies", label="Gorizia (taken by Italy, August 1916)")
    go("it-army", (13.0, 46.0), offset(ISONZO, east=-6_000, north=-4_000), start=offset(UDINE, east=-60_000, north=0), kind="advance",
       label="the Isonzo battles")
    st.put("ah-italy", at=offset(GORIZIA, east=14_000, north=6_000))
    go("ah-asiago", ASIAGO, start=offset(TRENTO, east=0, north=0), kind="attack", label="1916: Strafexpedition")
    st.hide("allied-fleet")
    st.hide("anzac")
    st.hide("helles")
    st.hide("tr-gallipoli")
    st.state("gallipoli-site", active=False)
    st.state("r-dardanelles", active=False)

    # 9 ── December 1915 – August 1916
    st.step("kut-hejaz", "Kut, the Hejaz and Romani", "December 1915 – August 1916", """
        In Mesopotamia a British Indian division that had advanced up the Tigris fell back from Ctesiphon to
        Kut, 160 kilometres south of Baghdad, and was besieged there from 7 December 1915. It surrendered on 29
        April 1916; around 13,000 soldiers were taken prisoner, and many died on the march into captivity at
        Aleppo and in Anatolia. The historian Christopher Catherwood has called it the worst defeat of the Allies
        in the war.
        In June 1916 Sharif Hussein began the Arab Revolt with the Battle of Mecca and declared the Kingdom of the
        Hejaz. In August a German and Ottoman force that tried to approach the Suez Canal was beaten at Romani, and
        the British advanced across Sinai.""",
        date=when(1915, 12, 7, end=(1916, 8, 5)), camera={"center": [41.0, 28.0], "zoom": 4.4},
        entities=[P(GBR, "Mesopotamia and Egypt"), P(OTT, "besiegers at Kut"), P(("Kingdom of Hejaz", "Q956357"), "declared June 1916"),
                  ent("Siege of Kut", "Q815166", role="7 December 1915 – 29 April 1916"),
                  ent("Arab Revolt", "Q239060", role="from June 1916"), ent("Battle of Mecca (1916)", "Q2089020", role="10 June – 4 July 1916"),
                  ent("Battle of Romani", "Q2722527", role="3–5 August 1916")])
    on("kut", "baghdad", "mecca", "romani", "r-kut", "r-sinai", "basra", "suez")
    st.state("r-kut", line=_line(R_KUT))
    st.state("r-sinai", line=_line(R_SINAI))
    st.state("kut", state="captured", by="central", label="Kut (surrendered, April 1916)")
    st.state("romani", state="contested")
    go("ind-force", *R_KUT[1:], start=offset(BASRA, east=-3_000, north=-6_000), state="captured", by="central", label="Tigris advance; surrender 29 April")
    st.put("tr-iraq", at=offset(KUT, east=8_000, north=6_000), state="engaged")
    st.put("arab-army", at=offset(MECCA, east=-5_000, north=8_000), state="engaged")
    go("egy-force", offset(ROMANI, east=-6_000, north=-4_000), offset(ROMANI, east=-3_000, north=3_000), start=offset(SUEZ, east=0, north=8_000),
       label="Romani")
    go("tr-sinai", offset(ROMANI, east=40_000, north=-6_000), offset(ROMANI, east=8_000, north=6_000), start=offset(RAFAH, east=0, north=10_000),
       state="routed", label="beaten at Romani")
    st.hide("it-army")
    st.hide("ah-italy")
    st.hide("ah-asiago")

    # 10 ── February – December 1916
    st.step("verdun-somme", "Verdun and the Somme", "21 February – 18 December 1916", """
        In February 1916 Germany attacked the French at Verdun, and the battle lasted until December. It cost
        between 700,000 and 975,000 casualties on the two sides, more of them French, and became the symbol of
        French endurance. On 1 July the British and French opened the Somme offensive further west, and on its
        first day the British army suffered 57,500 casualties, 19,200 of them dead, its worst day. By November
        the Somme had cost about 420,000 British, 200,000 French and 500,000 German casualties. The front scarcely
        moved.""",
        date=when(1916, 2, 21, end=(1916, 12, 18)), camera={"center": [3.9, 49.7], "zoom": 7.0},
        entities=[P(G, "attacked at Verdun"), P(FRA, "defended Verdun"), P(GBR, "the Somme offensive"),
                  ent("Battle of Verdun", "Q130847", role="21 February – 18 December 1916"),
                  ent("Battle of the Somme", "Q132568", role="1 July – 18 November 1916")])
    on("verdun", "somme", "front-1914")
    st.state("verdun", state="contested")
    st.state("somme", state="contested")
    st.state("kut", state=None)
    st.state("romani", state=None)
    st.state("r-kut", active=False)
    st.state("r-sinai", active=False)
    st.put("de-verdun", start=offset(VERDUN, east=22_000, north=10_000), move="attack", at=offset(VERDUN, east=6_000, north=2_000),
           state="engaged", mlabel="February: the German attack")
    conj()
    st.put("fr-verdun", at=offset(VERDUN, east=-8_000, north=-3_000), state="engaged")
    st.put("bef-somme", start=offset(SOMME, east=-25_000, north=-2_000), move="attack", at=offset(SOMME, east=-4_000, north=0),
           state="engaged", mlabel="1 July: the Somme")
    conj()
    for u in ("ind-force", "tr-iraq", "arab-army", "egy-force", "tr-sinai"):
        st.hide(u)
    st.note(offset(SOMME, east=-60_000, north=-40_000), "1 July: 19,200 British dead in a day", "death")

    # 11 ── 31 May – 1 June 1916
    st.step("jutland", "Jutland", "31 May – 1 June 1916", """
        The German High Seas Fleet put to sea hoping to lure part of the British Grand Fleet into a trap, using
        Franz Hipper's battlecruisers as bait and submarines laid across the likely approaches. British signal
        intercepts showed that a major fleet operation was likely, and Admiral Jellicoe sailed with the Grand
        Fleet to meet Beatty's battlecruisers.
        Off Denmark's Jutland coast the two fleets fought three engagements amid much manoeuvring. It was the
        biggest naval battle of the war and the only full clash of battleships. The Germans inflicted more damage
        than they took, but the High Seas Fleet was afterwards confined to port.""",
        date=when(1916, 5, 31, end=(1916, 6, 1)), camera={"center": [3.5, 56.4], "zoom": 5.6},
        entities=[P(GBR, "Grand Fleet under Jellicoe"), P(G, "High Seas Fleet under Scheer"),
                  ent("Battle of Jutland", "Q156554", role="the only full battleship clash")])
    on("jutland-site", "r-gf", "r-hsf")
    st.state("r-gf", line=_sea(R_GF))
    st.state("r-hsf", line=_sea(R_HSF))
    st.state("verdun", state=None)
    st.state("somme", state=None)
    go("grand-fleet", *R_GF[1:], start=offset(SCAPA, east=-10_000, north=4_000), kind="sail", label="Jellicoe from the north")
    go("hsf", *R_HSF[1:], start=offset(WILHELMSHAVEN, east=-10_000, north=10_000), kind="sail", label="Scheer from the Jade")
    for u in ("de-verdun", "fr-verdun", "bef-somme"):
        st.hide(u)

    # 12 ── June – December 1916
    st.step("brusilov-romania", "The Brusilov offensive and Romania", "June – December 1916", """
        On 4 June Brusilov's armies attacked the Austro-Hungarians in eastern Galicia, took Lutsk, Brody, Kolomyia
        and Chernivtsi and reached the Carpathian foothills. The offensive eased pressure on Verdun and on the
        Italians, and wrecked the Austro-Hungarian army and the Russian army alike. It also drew Romania into the
        war: on 27 August the Romanians invaded Transylvania, but the new German Ninth Army under Falkenhayn drove
        them back, while Germans, Bulgarians and Turks overran Dobruja and Giurgiu. Bucharest surrendered on 6
        December.""",
        date=when(1916, 6, 4, end=(1916, 12, 6)), camera={"center": [25.8, 47.4], "zoom": 5.2},
        entities=[P(RUS, "Brusilov's Southwestern Front"), P(AH, "badly weakened"), P(ROM, "entered the war, 27 August"), P(G, "Ninth Army"),
                  P(BUL, "overran Dobruja"), ent("Brusilov Offensive", "Q221967", role="June–September 1916")])
    on("lutsk", "chernivtsi", "bucharest", "r-brusilov-n", "r-brusilov-s", "r-romania", "brusilov-gains", "romania-1916")
    st.state("r-brusilov-n", line=_line(R_BRUSILOV_N))
    st.state("r-brusilov-s", line=_line(R_BRUSILOV_S))
    st.state("r-romania", line=_line(R_ROMANIA))
    st.state("brusilov-gains", area=BRUSILOV_GAINS)
    st.state("romania-1916", area=ROMANIA_1916)
    off("r-ru1", "r-ru2", "r-galicia", "r-gorlice")
    st.state("tannenberg", state=None)
    st.state("jutland-site", active=False)
    st.state("r-gf", active=False)
    st.state("r-hsf", active=False)
    go("ru-sw-n", *R_BRUSILOV_N[1:], start=offset(R_BRUSILOV_N[0], east=0, north=0), label="Lutsk and Brody")
    go("ru-sw-s", *R_BRUSILOV_S[1:], start=offset(R_BRUSILOV_S[0], east=0, north=0), label="Chernivtsi and Kolomyia")
    go("ro-army", BRASOV, start=(25.4, 45.3), kind="advance", label="27 August: into Transylvania")
    go("de-9th", (25.3, 45.0), offset(BUCHAREST, east=-20_000, north=15_000), start=offset(BRASOV, east=-10_000, north=6_000), label="the Ninth Army")
    for u in ("grand-fleet", "hsf"):
        st.hide(u)

    # 13 ── January 1917 – March 1918
    st.step("revolution-us", "Revolution in Russia, America in the war", "January 1917 – March 1918", """
        Germany's unrestricted submarine campaign in early 1917 cost American lives and ships, and on 6 April the
        United States declared war as an Associated Power. It had under 300,000 men then, but 667,000 reached France
        by June 1918 and 2 million by the end of November, held back by Pershing until they could fight as their own army. In
        Russia the Tsar abdicated in March 1917, the Bolsheviks took power in November and arranged an armistice in
        December. When German troops marched on across Ukraine, they accepted the Treaty of Brest-Litovsk on 3
        March 1918, which gave up vast lands in the west.""",
        date=when(1917, 1, end=(1918, 3, 3)), camera={"center": [10.0, 50.0], "zoom": 3.0},
        entities=[P(USA, "declared war 6 April 1917"), P(("Russian Republic", "Q139319"), "proclaimed September 1917, overthrown November"),
                  P(("Russian Soviet Federative Socialist Republic", "Q2184"), "Bolshevik government"),
                  ent("Treaty of Brest-Litovsk", "Q122371", role="3 March 1918")])
    on("brest-litovsk", "r-aef", "ceded-1918")
    st.state("r-aef", line=_sea(R_AEF))
    st.state("ceded-1918", area=CEDED_1918)
    off("r-brusilov-n", "r-brusilov-s", "r-romania", "brusilov-gains", "east-1915")
    for u in ("ru-sw-n", "ru-sw-s", "ro-army", "de-9th", "ru-galicia", "ru-1st", "de-8th", "cp-gorlice", "ah-galicia"):
        st.hide(u)
    go("aef-convoy", *R_AEF[1:], start=offset(NEW_YORK, east=10_000, north=0), kind="sail", label="1917–18: troopships to France")
    st.note(offset(PETROGRAD, east=-150_000, north=-60_000), "March 1917: troops refuse to fire; the Tsar abdicates", "event")

    # 14 ── March – December 1917
    st.step("palestine-baghdad", "Baghdad and Jerusalem", "March – December 1917", """
        Reorganised after Kut, British imperial forces took Baghdad on 11 March 1917. Further west the Egyptian
        Expeditionary Force, which had crossed Sinai after Romani, was halted at Gaza in March and April by German
        and Ottoman troops. At the end of October General Allenby won at Beersheba, defeated two Ottoman armies
        within weeks at Mughar Ridge, and took Jerusalem early in December. In March 1918 Falkenhayn, blamed
        for the defeats at Gaza and Jerusalem, gave way to Liman von Sanders as the Ottoman commander in Palestine.""",
        date=when(1917, 3, end=(1917, 12)), camera={"center": [40.5, 32.0], "zoom": 4.9},
        entities=[P(GBR, "Allenby; Mesopotamia"), P(OTT, "Yildirim Army Group"),
                  ent("Capture of Baghdad (1917)", "Q2665637", role="8–11 March 1917"),
                  ent("Battle of Beersheba", "Q2665626", role="31 October 1917")])
    on("jerusalem", "gaza", "beersheba", "baghdad", "r-kut-baghdad", "r-palestine", "kut")
    st.state("r-kut-baghdad", line=_line(R_KUT_BAGHDAD))
    st.state("r-palestine", line=_line(R_PALESTINE))
    st.state("baghdad", state="captured", by="allies", label="Baghdad (taken March 1917)")
    st.state("jerusalem", state="captured", by="allies", label="Jerusalem (taken December 1917)")
    st.state("brest-litovsk", active=False)
    st.state("r-aef", active=False)
    go("mesopotamia-force", (45.0, 32.9), offset(BAGHDAD, east=-8_000, north=-6_000), start=offset(KUT, east=0, north=0), label="March: Baghdad")
    go("egy-force", RAFAH, GAZA, BEERSHEBA, (34.95, 31.55), offset(JERUSALEM, east=-6_000, north=-4_000),
       start=offset(ROMANI, east=-3_000, north=3_000), label="Gaza, Beersheba, Jerusalem")
    st.put("tr-palestine", at=offset(GAZA, east=18_000, north=0), state="engaged")
    st.put("arab-army", at=offset(MECCA, east=-5_000, north=8_000))
    st.hide("aef-convoy")

    # 15 ── 24 October – 19 November 1917
    st.step("caporetto", "Caporetto", "24 October – 19 November 1917", """
        Near Kobarid, Austro-Hungarian forces reinforced by German units broke into the Italian line on the Isonzo,
        using stormtrooper infiltration and poison gas, and routed the Italian Second Army. The rest of the Italian
        army fell back 150 kilometres to the Piave. Its strength dropped from 1,800,000 men to 1,000,000, and
        Prime Minister Boselli's government fell. Six French and five British divisions were sent to Italy but
        held back on the Mincio, behind the Piave; the Italians repelled the last Austro-German push, from 15
        November to 23 December, at Monte Grappa and held the Piave line.""",
        date=when(1917, 10, 24, end=(1917, 11, 19)), camera={"center": [12.9, 46.0], "zoom": 7.4},
        entities=[P(ITA, "the Second Army routed"), P(AH, "with German units"), P(G, "stormtroopers and gas"),
                  ent("Battle of Caporetto", "Q242644", role="the Twelfth Battle of the Isonzo")])
    on("caporetto-site", "udine", "isonzo-front", "piave-front", "italy-lost", "trieste")
    st.state("isonzo-front", active=False)
    st.state("piave-front", area=_strip(FRONT_PIAVE, 5))
    st.state("italy-lost", area=ITALY_LOST)
    st.state("gorizia", state="captured", by="central", label="Gorizia (lost, October 1917)")
    go("de-ah-caporetto", UDINE, PORDENONE, (12.5, 45.85), start=offset(KOBARID, east=-3_000, north=3_000), kind="attack", label="breakthrough and pursuit")
    go("it-army", (13.2, 45.9), (12.8, 45.8), offset(FRONT_PIAVE[3], east=-8_000, north=-6_000), start=offset(GORIZIA, east=-4_000, north=-4_000),
       kind="retreat", label="150 km to the Piave")
    for u in ("mesopotamia-force", "egy-force", "tr-palestine", "arab-army"):
        st.hide(u)
    st.state("r-kut-baghdad", active=False)
    st.state("r-palestine", active=False)

    # 16 ── 21 March – July 1918
    st.step("spring-offensive", "The German spring offensive", "21 March – 18 July 1918", """
        With Russia out of the war and American troops pouring in, the Central Powers knew they could not win a long war,
        and Ludendorff planned a final quick offensive in the west. Operation Michael opened on 21 March 1918 against the British near Saint-Quentin and advanced 60
        kilometres, an unprecedented distance, before it was halted: lacking tanks or motorised artillery, and
        with supplies hauled ever further across shell-torn ground, the Germans could not consolidate their gains. Operation Georgette then aimed at the Channel ports,
        and Blücher and Yorck pressed towards Paris. On 15 July Germany attacked on the Marne to encircle Reims,
        and the counter-attack that answered it started the Allied victory.""",
        date=when(1918, 3, 21, end=(1918, 7, 18)), camera={"center": [3.4, 49.9], "zoom": 7.0},
        entities=[P(G, "Ludendorff's offensives"), P(GBR, "struck first at Saint-Quentin"), P(FRA, "Second Marne"),
                  ent("Operation Michael", "Q152008", role="21 March – 5 April 1918"),
                  ent("Second Battle of the Marne", "Q876417", role="the last German offensive")])
    on("michael-site", "marne-1918-site", "amiens", "saint-quentin", "gains-1918", "front-1918", "calais")
    st.state("front-1914", active=False)
    st.state("front-1918", area=_strip(FRONT_1918))
    st.state("gains-1918", area=GAINS_1918)
    st.state("german-held", active=False)
    st.state("piave-front", active=False)
    st.state("italy-lost", active=False)
    st.state("ceded-1918", active=False)
    go("de-west", (3.2, 49.85), offset(AMIENS, east=30_000, north=0), start=offset(SAINT_QUENTIN, east=18_000, north=2_000), kind="attack",
       label="Michael: a 60 km advance")
    go("de-marne", (3.55, 49.2), offset(MARNE_1918, east=-5_000, north=-3_000), start=offset(SOISSONS, east=15_000, north=4_000), kind="attack",
       label="15 July: Reims")
    go("de-georgette", (2.8, 50.55), offset(CALAIS, east=45_000, north=-35_000), start=offset(LILLE, east=-6_000, north=0), kind="attack",
       label="Georgette: the Channel ports")
    for u in ("de-ah-caporetto", "it-army"):
        st.hide(u)

    # 17 ── 8 August – 8 October 1918
    st.step("hundred-days", "The Hundred Days", "8 August – 8 October 1918", """
        The Allied counter-attack at Amiens on 8 August began what is called the Hundred Days Offensive, and German
        morale collapsed. By September the Germans had fallen back to the Hindenburg Line, and on 24 September the
        supreme command told Berlin that armistice talks were unavoidable. The final assault began with the
        Meuse-Argonne attack of American and French troops on 26 September, followed by the Belgian, French and
        British attacks at Ypres and St Quentin, and on 8 October British and Dominion troops pierced the
        Hindenburg Line at the Second Battle of Cambrai.""",
        date=when(1918, 8, 8, end=(1918, 10, 8)), camera={"center": [3.9, 49.8], "zoom": 6.7},
        entities=[P(GBR, "with Dominion troops"), P(FRA), P(USA, "Meuse-Argonne, from 26 September"), P(G, "falling back"),
                  ent("Hundred Days Offensive", "Q1130507", role="8 August – 11 November 1918"),
                  ent("Battle of Amiens (1918)", "Q911448", role="8 August"),
                  ent("Meuse-Argonne offensive", "Q1926157", role="from 26 September")])
    on("amiens", "cambrai", "meuse-argonne-site", "front-hindenburg", "recovered-1918")
    st.state("front-1918", active=False)
    st.state("gains-1918", active=False)
    st.state("front-hindenburg", area=_strip(FRONT_HINDENBURG))
    st.state("recovered-1918", area=RECOVERED_1918)
    go("allies-west", (2.9, 49.9), offset(CAMBRAI, east=-8_000, north=-14_000), start=offset(AMIENS, east=12_000, north=-2_000), kind="advance",
       label="8 August: Amiens, then the Hindenburg Line")
    go("aef-west", offset(MEUSE_ARGONNE, east=-4_000, north=-30_000), offset(MEUSE_ARGONNE, east=0, north=8_000),
       start=offset(MEUSE_ARGONNE, east=-12_000, north=-45_000), kind="attack", label="26 September: Meuse-Argonne")
    for u in ("de-west", "de-marne", "de-georgette"):
        st.hide(u)

    # 18 ── 15 September – 11 November 1918
    st.step("collapse-armistice", "The collapse of the Central Powers", "15 September – 11 November 1918", """
        The Macedonian front broke first: after the Vardar offensive and the victory at Dobro Pole from 15
        September, French, Serbian and Greek armies reached Skopje, and Bulgaria signed an armistice at
        Salonica late on 29 September, in force the next day. In Palestine Allenby's victory at Megiddo from 19 September opened the way to Damascus, to
        which the Arab forces came too, and the Ottomans signed at Mudros on 30 October. At Vittorio Veneto the
        Italians shattered the Austro-Hungarian army from 24 October, and an armistice followed at Villa Giusti
        on 3 November. In Germany the sailors' revolt at Kiel spread, a republic was proclaimed on 9 November and
        the armistice was signed on 11 November.""",
        date=when(1918, 9, 15, end=(1918, 11, 11)), camera={"center": [20.0, 43.5], "zoom": 4.1},
        entities=[P(BUL, "armistice, 29 September"), P(OTT, "armistice, 30 October"), P(AH, "armistice, 3 November"), P(G, "armistice, 11 November"),
                  P(ITA, "Vittorio Veneto"), ent("Battle of Dobro Pole", "Q506916", role="15 September"), ent("Battle of Megiddo", "Q199371", role="19–25 September"),
                  ent("Battle of Vittorio Veneto", "Q662961", role="24 October – 4 November"),
                  ent("Armistice of Salonika", "Q2540011", role="29 September"), ent("Armistice of Mudros", "Q328499", role="30 October"),
                  ent("Armistice of Villa Giusti", "Q701518", role="3 November"), ent("Armistice of 11 November 1918", "Q253224", role="Compiègne")])
    on("skopje", "megiddo-site", "damascus", "vittorio-site", "compiegne-site", "kiel", "berlin", "dobro-site", "r-salonica", "r-megiddo", "r-arab", "r-italy-final", "udine", "trieste")
    st.state("r-salonica", line=_line(R_SALONICA))
    st.state("r-megiddo", line=_line(R_MEGIDDO))
    st.state("r-arab", line=_line(R_ARAB))
    st.state("r-italy-final", line=_line(R_ITALY_FINAL))
    st.state("front-hindenburg", active=False)
    st.state("recovered-1918", active=False)
    st.state("jerusalem", state=None)
    st.state("damascus", state="captured", by="allies", label="Damascus (October 1918)")
    go("salonica-army", DOBRO_POLE, SKOPJE, start=offset(SALONICA, east=-3_000, north=6_000), kind="attack", label="Vardar offensive")
    go("egy-force", (35.0, 32.4), MEGIDDO, (35.3, 32.7), offset(DAMASCUS, east=-6_000, north=-8_000), start=offset(JERUSALEM, east=-6_000, north=-4_000),
       label="Megiddo and the road to Damascus")
    go("arab-army", (36.0, 31.6), DARAA, offset(DAMASCUS, east=-3_000, north=-12_000), start=offset(MAAN, east=-17_000, north=-17_000),
       label="the Arab Northern Army, by Daraa")
    go("it-final", VITTORIO_VENETO, UDINE, offset(TRIESTE, east=-8_000, north=6_000), start=(12.3, 45.78), kind="advance", label="Vittorio Veneto")
    st.hide("allies-west")
    st.hide("aef-west")
    st.note(COMPIEGNE_ARMISTICE, "11 November: armistice signed", "event", )
    st.note(offset(KIEL, east=-180_000, north=0), "End of October: sailors' revolt at Kiel", "event")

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
        site("sarajevo", SARAJEVO, "Sarajevo, June 1914", "Assassination of Archduke Franz Ferdinand", "Q192050"),
        city("belgrade", BELGRADE, "Belgrade", "allies"),
        city("vienna", VIENNA, "Vienna", "central"),
        city("berlin", BERLIN, "Berlin", "central"),
        city("paris", PARIS, "Paris", "allies"),
        city("london", LONDON, "London", "allies"),
        city("petrograd", PETROGRAD, "Petrograd", "allies"),
        city("liege", LIEGE, "Liège", "allies"),
        city("brussels", BRUSSELS, "Brussels", "allies"),
        city("mons", MONS, "Mons", "allies"),
        city("nancy", NANCY, "Nancy", "allies"),
        city("reims", REIMS, "Reims", "allies"),
        city("ypres", YPRES, "Ypres", "allies"),
        city("amiens", AMIENS, "Amiens", "allies"),
        city("cambrai", CAMBRAI, "Cambrai", "central"),
        city("saint-quentin", SAINT_QUENTIN, "Saint-Quentin", "central"),
        city("calais", CALAIS, "Calais", "allies"),
        city("warsaw", WARSAW, "Warsaw", "allies"),
        city("lviv", LVIV, "Lemberg (Lviv)", "allies"),
        city("przemysl", PRZEMYSL, "Przemyśl", "central"),
        city("lutsk", LUTSK, "Lutsk", "allies"),
        city("chernivtsi", CHERNIVTSI, "Chernivtsi", "allies"),
        city("bucharest", BUCHAREST, "Bucharest", "central"),
        city("brest-litovsk", BREST_LITOVSK, "Brest-Litovsk, 3 March 1918", "central"),
        city("erzurum", ERZURUM, "Erzurum", "central"),
        city("basra", BASRA, "Basra", "allies"),
        city("suez", SUEZ, "Suez", "allies"),
        city("constantinople", CONSTANTINOPLE, "Constantinople", "central"),
        city("canakkale", CANAKKALE, "Çanakkale", "central"),
        city("kut", KUT, "Kut", "allies"),
        city("baghdad", BAGHDAD, "Baghdad", "central"),
        city("mecca", MECCA, "Mecca", "central"),
        city("gaza", GAZA, "Gaza", "central"),
        city("beersheba", BEERSHEBA, "Beersheba", "central"),
        city("jerusalem", JERUSALEM, "Jerusalem", "central"),
        city("damascus", DAMASCUS, "Damascus", "central"),
        city("udine", UDINE, "Udine", "allies"),
        city("gorizia", GORIZIA, "Gorizia", "central"),
        city("trento", TRENTO, "Trento", "central"),
        city("trieste", TRIESTE, "Trieste", "central"),
        city("skopje", SKOPJE, "Skopje", "central"),
        city("kiel", KIEL, "Kiel", "central"),
        site("tannenberg", TANNENBERG, "Tannenberg, August 1914", "Battle of Tannenberg", "Q153858"),
        site("marne", MARNE, "Marne, September 1914", "First Battle of the Marne", "Q190712"),
        site("sarikamish", SARIKAMISH, "Sarikamish", "Battle of Sarikamish", "Q250652"),
        site("gallipoli-site", GALLIPOLI, "Gallipoli peninsula", "Gallipoli campaign", "Q164983"),
        site("romani", ROMANI, "Romani, August 1916", "Battle of Romani", "Q2722527"),
        site("verdun", VERDUN, "Verdun, 1916", "Battle of Verdun", "Q130847"),
        site("somme", SOMME, "The Somme, 1916", "Battle of the Somme", "Q132568"),
        site("jutland-site", JUTLAND, "Jutland, 31 May 1916", "Battle of Jutland", "Q156554"),
        site("caporetto-site", KOBARID, "Caporetto (Kobarid), October 1917", "Battle of Caporetto", "Q242644"),
        site("michael-site", MICHAEL, "Operation Michael, March 1918", "Operation Michael", "Q152008"),
        site("marne-1918-site", MARNE_1918, "Second Marne, July 1918", "Second Battle of the Marne", "Q876417"),
        site("meuse-argonne-site", MEUSE_ARGONNE, "Meuse-Argonne, September 1918", "Meuse-Argonne offensive", "Q1926157"),
        site("megiddo-site", MEGIDDO, "Megiddo, September 1918", "Battle of Megiddo", "Q199371"),
        site("vittorio-site", VITTORIO_VENETO, "Vittorio Veneto, October 1918", "Battle of Vittorio Veneto", "Q662961"),
        site("dobro-site", DOBRO_POLE, "Dobro Pole, 15 September 1918", "Battle of Dobro Pole", "Q506916"),
        site("compiegne-site", COMPIEGNE_ARMISTICE, "Armistice, 11 November 1918", "Armistice of 11 November 1918", "Q253224"),
        region("german-held", "extent", "Ground held by Germany in the west", "central", GERMAN_AUG),
        region("front-1914", "front", "Western Front line, 1914–17", "central", _strip(FRONT_1914)),
        region("front-1918", "front", "Western Front line, July 1918", "central", _strip(FRONT_1918)),
        region("front-hindenburg", "front", "Hindenburg Line, autumn 1918", "central", _strip(FRONT_HINDENBURG)),
        region("gains-1918", "extent", "Ground won by the German offensives", "central", GAINS_1918),
        region("recovered-1918", "extent", "Ground retaken from 8 August", "allies", RECOVERED_1918),
        region("east-1915", "extent", "Poland and Galicia, overrun in 1915", "central", EAST_1915),
        region("brusilov-gains", "extent", "Ground won by Brusilov", "allies", BRUSILOV_GAINS),
        region("romania-1916", "extent", "Romania overrun, 1916", "central", ROMANIA_1916),
        region("ceded-1918", "extent", "Lands given up at Brest-Litovsk (schematic)", "central", CEDED_1918),
        region("isonzo-front", "front", "Isonzo front", "allies", _strip(FRONT_ISONZO, 5)),
        region("piave-front", "front", "Piave line, from November 1917", "allies", _strip(FRONT_PIAVE, 5)),
        region("italy-lost", "extent", "Ground lost at Caporetto", "central", ITALY_LOST),
        march("r-schlieffen", "German right wing, August 1914", "central", _line(R_SCHLIEFFEN)),
        march("r-ru1", "Russian First Army", "allies", _line(R_RU1)),
        march("r-ru2", "Russian Second Army", "allies", _line(R_RU2)),
        march("r-galicia", "Russian advance in Galicia", "allies", _line(R_GALICIA)),
        march("r-gorlice", "Gorlice–Tarnów, May 1915", "central", _line(R_GORLICE)),
        march("r-race", "Race to the Sea", "central", _line(R_RACE)),
        march("r-sarikamish", "Enver's winter attack", "central", _line(R_SARIKAMISH)),
        march("r-basra", "Fao landing and advance to Basra", "allies", _sea(R_BASRA), kind="voyage"),
        march("r-dardanelles", "Allied fleet, March 1915", "allies", _sea(R_FLEET_DARD), kind="voyage"),
        march("r-kut", "Advance on Kut", "allies", _line(R_KUT)),
        march("r-sinai", "Across Sinai", "allies", _line(R_SINAI)),
        march("r-gf", "Grand Fleet", "allies", _sea(R_GF), kind="voyage"),
        march("r-hsf", "High Seas Fleet", "central", _sea(R_HSF), kind="voyage"),
        march("r-brusilov-n", "Brusilov, north", "allies", _line(R_BRUSILOV_N)),
        march("r-brusilov-s", "Brusilov, south", "allies", _line(R_BRUSILOV_S)),
        march("r-romania", "Romania into Transylvania", "allies", _line(R_ROMANIA)),
        march("r-aef", "American troops to France", "allies", _sea(R_AEF), kind="voyage"),
        march("r-kut-baghdad", "Kut to Baghdad, 1917", "allies", _line(R_KUT_BAGHDAD)),
        march("r-palestine", "Gaza to Jerusalem", "allies", _line(R_PALESTINE)),
        march("r-salonica", "Vardar offensive", "allies", _line(R_SALONICA)),
        march("r-megiddo", "Allenby to Damascus", "allies", _line(R_MEGIDDO)),
        march("r-arab", "Arab army northward", "allies", _line(R_ARAB)),
        march("r-italy-final", "Italian advance, October 1918", "allies", _line(R_ITALY_FINAL)),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        slug="world-war-i",
        chronicle={"slug": CHRONICLE},
        kind="war",
        entity={"name": "World War I", "wikidata": "Q361"},
        title="The First World War, 1914–1918",
        date_label="1914–1918",
        year=1914,
        period={"start": {"year": 1914, "month": 6}, "end": {"year": 1918, "month": 11}},
        camera={"center": [15.0, 47.0], "zoom": 3.8},
        intro=(
            "The First World War began in the summer of 1914, when Austria-Hungary's war on Serbia drew in Russia, "
            "Germany, France and Britain, and ended on 11 November 1918 with the armistice with Germany. It was fought "
            "across Europe and the Middle East. In the west a German sweep through Belgium was stopped at the Marne, "
            "and the armies dug in along a front from the Channel to Switzerland that moved little until 1918. In the "
            "east the Germans won great victories and Russia collapsed in revolution; at Gallipoli, in Mesopotamia and "
            "in Palestine the Ottoman Empire was fought; Italy joined the Allies in 1915, Romania in 1916 and the "
            "United States in 1917. This map follows the war in eighteen steps, from front to front. The routes, army "
            "positions and shaded areas are reconstructions."
        ),
        outcome="The Allies won. Germany signed an armistice on 11 November 1918, after Bulgaria, the Ottoman Empire and Austria-Hungary had already given up, and the Habsburg monarchy disintegrated.",
        uncertainty=(
            "Every route, army position and shaded area is a reconstruction drawn through towns the sources name: the "
            "German advance through Belgium, the retreat to the Aisne, the Race to the Sea, the Russian and German "
            "movements in East Prussia, Galicia and at Gorlice, the Tigris, Sinai and Palestine marches, the Arab army's "
            "path to Damascus, and the American crossing, whose ports are not named. The front lines "
            "are bands through named places, not surveyed trenches, and the regions of ground held or lost are schematic. "
            "The Anzac landing point is conjectural. The Kut garrison is given as 8,000 strong, and as 11,000 soldiers "
            "plus cavalry when it reached Kut; around 13,000 were taken prisoner at the surrender."
        ),
        legend=[
            {"swatch": "#1d4ed8", "label": "Allied route, army or ground (reconstructed)", "style": "line"},
            {"swatch": "#b91c1c", "label": "Central Powers route, army or ground (reconstructed)", "style": "line"},
        ],
        sources=[
            {"title": "World War I — Wikipedia", "url": "https://en.wikipedia.org/wiki/World_War_I", "kind": "web"},
            {"title": "Battle of Tannenberg — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Tannenberg", "kind": "web"},
            {"title": "First Battle of the Marne — Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Battle_of_the_Marne", "kind": "web"},
            {"title": "Gallipoli campaign — Wikipedia", "url": "https://en.wikipedia.org/wiki/Gallipoli_campaign", "kind": "web"},
            {"title": "Battle of Jutland — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Jutland", "kind": "web"},
            {"title": "Brusilov offensive — Wikipedia", "url": "https://en.wikipedia.org/wiki/Brusilov_offensive", "kind": "web"},
            {"title": "Battle of Caporetto — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Caporetto", "kind": "web"},
            {"title": "Siege of Kut — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Kut", "kind": "web"},
            {"title": "Battle of Megiddo (1918) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Megiddo_(1918)", "kind": "web"},
            {"title": "Battle of Vittorio Veneto — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Vittorio_Veneto", "kind": "web"},
            {"title": "Siege of Przemyśl — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Przemy%C5%9Bl", "kind": "web"},
            {"title": "Race to the Sea — Wikipedia", "url": "https://en.wikipedia.org/wiki/Race_to_the_Sea", "kind": "web"},
            {"title": "First Battle of Ypres — Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Battle_of_Ypres", "kind": "web"},
            {"title": "Mesopotamian campaign — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mesopotamian_campaign", "kind": "web"},
            {"title": "Armistice of Salonica — Wikipedia", "url": "https://en.wikipedia.org/wiki/Armistice_of_Salonica", "kind": "web"},
        ],
        sides=[
            {"id": "allies", "name": "The Allies", "color": "#1d4ed8",
             "commanders": [{"name": "Joseph Joffre", "role": "French commander-in-chief, 1914"},
                            {"name": "John Jellicoe", "role": "Grand Fleet at Jutland"},
                            {"name": "Aleksei Brusilov", "role": "Russian Southwestern Front"},
                            {"name": "Luigi Cadorna", "role": "Italian commander"},
                            {"name": "Edmund Allenby", "role": "Palestine, 1917–18"},
                            {"name": "John J. Pershing", "role": "American Expeditionary Forces"}]},
            {"id": "central", "name": "The Central Powers", "color": "#b91c1c",
             "commanders": [{"name": "Helmuth von Moltke", "role": "German chief of staff, 1914"},
                            {"name": "Paul von Hindenburg", "role": "Eighth Army; later supreme command"},
                            {"name": "Erich Ludendorff", "role": "Tannenberg; the 1918 offensives"},
                            {"name": "Reinhard Scheer", "role": "High Seas Fleet at Jutland"},
                            {"name": "Enver Pasha", "role": "Ottoman supreme commander"}]},
        ],
        units=[
            {"id": "de-right", "side": "central", "kind": "army", "label": "German right wing"},
            {"id": "de-north", "side": "central", "kind": "army", "label": "German northern armies"},
            {"id": "fr-lorraine", "side": "allies", "kind": "army", "label": "French in Lorraine"},
            {"id": "fr-west", "side": "allies", "kind": "army", "label": "French armies"},
            {"id": "bef", "side": "allies", "kind": "army", "label": "British Expeditionary Force"},
            {"id": "ru-1st", "side": "allies", "kind": "army", "label": "Russian First Army"},
            {"id": "ru-2nd", "side": "allies", "kind": "army", "label": "Russian Second Army"},
            {"id": "de-8th", "side": "central", "kind": "army", "label": "German Eighth Army"},
            {"id": "ru-galicia", "side": "allies", "kind": "army", "label": "Russians in Galicia"},
            {"id": "ah-galicia", "side": "central", "kind": "army", "label": "Austro-Hungarians"},
            {"id": "cp-gorlice", "side": "central", "kind": "army", "label": "Central Powers at Gorlice"},
            {"id": "tr-3rd", "side": "central", "kind": "army", "label": "Ottoman Third Army"},
            {"id": "ru-caucasus", "side": "allies", "kind": "army", "label": "Russian Caucasus army"},
            {"id": "ind-force", "side": "allies", "kind": "army", "label": "British Indian force"},
            {"id": "allied-fleet", "side": "allies", "kind": "fleet", "label": "Allied fleet"},
            {"id": "anzac", "side": "allies", "kind": "army", "label": "Anzac landing"},
            {"id": "helles", "side": "allies", "kind": "army", "label": "British and French at Helles"},
            {"id": "tr-gallipoli", "side": "central", "kind": "army", "label": "Ottoman defenders"},
            {"id": "it-army", "side": "allies", "kind": "army", "label": "Italian army"},
            {"id": "ah-italy", "side": "central", "kind": "army", "label": "Austro-Hungarians on the Isonzo"},
            {"id": "ah-asiago", "side": "central", "kind": "army", "label": "Austrian attack at Asiago"},
            {"id": "tr-iraq", "side": "central", "kind": "army", "label": "Ottoman besiegers"},
            {"id": "arab-army", "side": "allies", "kind": "army", "label": "Arab forces of the Hejaz"},
            {"id": "egy-force", "side": "allies", "kind": "army", "label": "Egyptian Expeditionary Force"},
            {"id": "tr-sinai", "side": "central", "kind": "army", "label": "German-Ottoman force"},
            {"id": "de-verdun", "side": "central", "kind": "army", "label": "German attack at Verdun"},
            {"id": "fr-verdun", "side": "allies", "kind": "army", "label": "French at Verdun"},
            {"id": "bef-somme", "side": "allies", "kind": "army", "label": "British on the Somme"},
            {"id": "grand-fleet", "side": "allies", "kind": "fleet", "label": "British Grand Fleet"},
            {"id": "hsf", "side": "central", "kind": "fleet", "label": "German High Seas Fleet"},
            {"id": "ru-sw-n", "side": "allies", "kind": "army", "label": "Brusilov, Lutsk"},
            {"id": "ru-sw-s", "side": "allies", "kind": "army", "label": "Brusilov, Bukovina"},
            {"id": "ro-army", "side": "allies", "kind": "army", "label": "Romanian army"},
            {"id": "de-9th", "side": "central", "kind": "army", "label": "German Ninth Army"},
            {"id": "aef-convoy", "side": "allies", "kind": "fleet", "label": "American troopships"},
            {"id": "mesopotamia-force", "side": "allies", "kind": "army", "label": "Mesopotamian force"},
            {"id": "tr-palestine", "side": "central", "kind": "army", "label": "Ottoman armies in Palestine"},
            {"id": "de-ah-caporetto", "side": "central", "kind": "army", "label": "Austro-German army"},
            {"id": "de-west", "side": "central", "kind": "army", "label": "German offensive, March"},
            {"id": "de-marne", "side": "central", "kind": "army", "label": "German attack on the Marne"},
            {"id": "de-georgette", "side": "central", "kind": "army", "label": "German attack, Flanders"},
            {"id": "allies-west", "side": "allies", "kind": "army", "label": "British, French and Dominion armies"},
            {"id": "aef-west", "side": "allies", "kind": "army", "label": "American Expeditionary Forces"},
            {"id": "salonica-army", "side": "allies", "kind": "army", "label": "Allied army from Salonica"},
            {"id": "it-final", "side": "allies", "kind": "army", "label": "Italian offensive"},
        ],
        features=features,
    )
