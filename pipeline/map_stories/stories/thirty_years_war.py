"""The Thirty Years' War, 1618-1648 - map story builder (schema 3, war).

Whole-war scale: dated steps, campaign routes that grow step by step, point
`army` units, schematic region areas for the campaigning zones, and the main
polities linked with `show=True` so the player draws their own OpenHistoricalMap
outlines for each step's year.

Anchors: battle sites from each battle's Wikidata P625 (White Mountain, Lutter,
Dessau Bridge, Magdeburg, Breitenfeld 1631 and 1642, Luetzen, Noerdlingen, Rocroi,
Wittstock, Rain, Stralsund, Stadtlohn, Höchst, Wimpfen, Jankau, Zusmarshausen,
Alte Veste, Westphalia); towns from OSM via `places`. Facts from the Wikipedia
articles "Thirty Years' War" (sections on the Bohemian Revolt, the Palatinate,
the Danish intervention, Sweden's invasion, the French phase, the Peace of
Westphalia and the human cost) and the leads of the battle articles, read
through `research`. Routes and regions are reconstructions (`conjectural`);
the Usedom landing point, the road lines and every army position between
battles are schematic.
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
PRAGUE = (14.42125, 50.08747)
WHITE_MOUNTAIN = (14.31944, 50.07833)      # P625
VIENNA = (16.3725, 48.20835)
BRNO = (16.61134, 49.19224)
PILSEN = (13.37752, 49.74774)
CHEB = (12.37035, 50.07936)
LINZ = (14.2862, 48.30591)
MUNICH = (11.57538, 48.13711)
HEIDELBERG = (8.69472, 49.40936)
FRANKENTHAL = (8.35414, 49.53535)
MAINZ = (8.27363, 49.99952)
WIMPFEN = (9.17222, 49.1972)               # P625
HOCHST = (8.54667, 50.09889)               # P625
HAGUENAU = (7.83182, 48.83874)
FLEURUS = (4.5497, 50.48294)
BERGEN_OP_ZOOM = (4.28715, 51.49448)
BRUSSELS = (4.35249, 50.84674)
STADTLOHN = (6.94669, 52.0198)             # P625
HAMBURG = (10.00132, 53.55017)
VERDEN = (9.23598, 52.94052)
LUTTER = (10.2386, 51.9669)                # P625
DESSAU_BRIDGE = (12.23667, 51.88361)       # P625
MAGDEBURG = (11.64008, 52.13148)           # P625 of the sack 11.617, 52.133
DOMITZ = (11.26093, 53.13849)
WISMAR = (11.46479, 53.89098)
LUBECK = (10.68474, 53.86644)
STRALSUND = (13.08208, 54.30963)
PEENEMUNDE = (13.77305, 54.13559)          # traditional landing, Usedom (conjectural)
WOLGAST = (13.77578, 54.05365)
STETTIN = (14.55096, 53.43018)
KOLBERG = (15.57655, 54.17607)
KUSTRIN = (14.65363, 52.58987)
FRANKFURT_ODER = (14.54945, 52.34123)
BERLIN = (13.39513, 52.51739)
STOCKHOLM = (18.07109, 59.32512)
WITTENBERG = (12.64303, 51.86641)
BREITENFELD = (12.33333, 51.4)             # P625
LEIPZIG = (12.37473, 51.34063)
ERFURT = (11.02874, 50.9778)
WURZBURG = (9.94348, 49.77804)
NUREMBERG = (11.0773, 49.45387)
ALTE_VESTE = (10.96528, 49.45278)          # P625
DONAUWORTH = (10.78073, 48.71804)
RAIN = (10.9125, 48.6775)                  # P625
INGOLSTADT = (11.42504, 48.76302)
AUGSBURG = (10.89795, 48.36903)
LUTZEN = (12.15667, 51.26778)              # P625
NORDLINGEN = (10.48583, 48.80556)          # P625
MILAN = (9.18963, 45.46419)
HEILBRONN = (9.21866, 49.14229)
WITTSTOCK = (12.4855, 53.1636)             # P625
RHEINFELDEN = (7.79229, 47.55439)
BREISACH = (7.58949, 48.02687)
COLMAR = (7.35796, 48.07775)
REGENSBURG = (12.09749, 49.01953)
CHEMNITZ = (12.92, 50.83)                  # approximate, waypoint only
BREITENFELD_1642 = offset(BREITENFELD, east=4_000, north=-1_500)  # P625 (12.3748, 51.3403) is Leipzig's centre; fought at Breitenfeld
ROCROI = (4.52778, 49.91944)               # P625
TUTTLINGEN = (8.81866, 47.98443)
FREIBURG = (7.85, 47.99)                   # approximate
JUTLAND = (9.6, 56.0)                      # conjectural: Swedish invasion area
FEHMARN = (11.13425, 54.46852)
JANKAU = (14.7294, 49.6503)                # P625
ZUSMARSHAUSEN = (10.5967, 48.4002)         # P625
ULM = (9.99, 48.4)
MUNSTER = (7.62806, 51.96222)              # Westphalia P625
STUTTGART = (9.18001, 48.77845)
BREMEN = (8.80716, 53.07582)
DRESDEN = (13.73814, 51.04933)

# ── campaign lines: waypoints in marching order ─────────────────────────────
THURN_VIENNA = [PRAGUE, (15.5, 49.4), BRNO, (16.5, 48.6), VIENNA]
LEAGUE_1620 = [MUNICH, (13.0, 48.3), LINZ, (14.1, 49.0), (13.7, 49.4), PILSEN, (14.0, 49.95), WHITE_MOUNTAIN]
CORDOBA_1619 = [BRUSSELS, (5.9, 50.0), (7.0, 49.8), MAINZ, FRANKENTHAL]
MANSFELD_1622 = [HOCHST, (8.4, 49.3), HAGUENAU, (6.5, 49.4), (5.3, 49.9), FLEURUS, (4.3, 51.0), BERGEN_OP_ZOOM]
TILLY_PALATINATE = [WIMPFEN, HOCHST, (8.0, 51.0), STADTLOHN]
CHRISTIAN_1626 = [(9.0, 53.2), VERDEN, (9.0, 52.4), (9.4, 52.1), LUTTER]
ARNIM_BALTIC = [MAGDEBURG, (11.4, 52.8), DOMITZ, (11.9, 53.65), (12.3, 54.1), STRALSUND]
GUSTAVUS_SEA = [STOCKHOLM, (18.6, 58.4), (17.6, 57.3), (16.8, 55.8), (15.2, 54.7), (14.3, 54.5), (13.9, 54.25), PEENEMUNDE]
GUSTAVUS_POM = [PEENEMUNDE, WOLGAST, (14.0, 53.8), STETTIN]
GUSTAVUS_BRANDENBURG = [STETTIN, (14.6, 53.0), KUSTRIN, FRANKFURT_ODER, BERLIN]
GUSTAVUS_SAXONY = [BERLIN, WITTENBERG, (12.45, 51.6), BREITENFELD]
GUSTAVUS_SOUTH = [BREITENFELD, ERFURT, WURZBURG, (10.4, 49.2), DONAUWORTH, RAIN, (10.9, 49.0), NUREMBERG]
WALLENSTEIN_1632 = [PILSEN, (12.0, 49.8), (11.4, 49.6), ALTE_VESTE]
TO_LUTZEN_SWEDES = [NUREMBERG, (11.0, 50.0), ERFURT, (11.8, 51.0), LUTZEN]
TO_LUTZEN_IMPERIAL = [ALTE_VESTE, (11.6, 50.2), (12.0, 50.8), LUTZEN]
INFANTE_1634 = [MILAN, (10.3, 46.2), (10.9, 47.4), (10.7, 47.9), AUGSBURG, DONAUWORTH]
BANER_1636 = [STETTIN, (13.2, 53.6), WITTSTOCK]
BANER_1639 = [WITTSTOCK, (13.0, 52.0), CHEMNITZ, (14.0, 50.5)]
BERNARD_1638 = [RHEINFELDEN, (7.65, 47.75), BREISACH]
TORSTENSSON_1642 = [(14.5, 51.6), (13.4, 51.6), BREITENFELD_1642]
CONDE_FLANDERS = [BRUSSELS, (4.5, 50.4), ROCROI]
TORSTENSSON_1644 = [JUTLAND, (9.9, 54.5), HAMBURG, (12.0, 52.0), (13.5, 50.9), JANKAU]
WRANGEL_1646 = [(9.5, 50.8), WURZBURG, (10.4, 49.2), ZUSMARSHAUSEN]
KONIGSMARCK_1648 = [CHEB, PILSEN, PRAGUE]


CHRONICLE = "thirty-years-war-campaigns-commanders-and-consequences-c-1608-1652-ce"
CHRONICLE_ENTRIES = {"white-mountain": 12, "palatinate": 15, "danes": 20, "baltic-edict": 31, "landing": 37, "magdeburg": 43, "breitenfeld": 45, "lech-nuremberg": 48, "lutzen": 55, "nordlingen": 56, "french-entry": 59, "rhine-saxony": 66, "rocroi": 77, "torstensson": 80, "last-campaigns": 86}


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
BOHEMIA_REVOLT = _hull(PRAGUE, PILSEN, CHEB, BRNO, (15.5, 50.2), km=30)
PALATINATE = _hull(HEIDELBERG, FRANKENTHAL, MAINZ, WIMPFEN, (8.2, 49.2), km=25)
NORTH_1628 = merge_rings(_hull(WISMAR, LUBECK, DOMITZ, (12.0, 53.5), km=25),
                         _hull(STRALSUND, (13.4, 53.9), STETTIN, km=22),
                         _hull(STETTIN, (15.0, 53.9), KOLBERG, km=18))
POMERANIA_1630 = _hull(STRALSUND, WOLGAST, STETTIN, (13.5, 53.9), km=20)
SWEDEN_SOUTH = _hull(WURZBURG, NUREMBERG, DONAUWORTH, RAIN, AUGSBURG, (10.0, 49.0), km=30)
SWEDISH_GAINS = merge_rings(_hull(STRALSUND, WOLGAST, STETTIN, (13.5, 53.9), km=20),
                            _hull(BREMEN, VERDEN, (9.0, 53.4), km=15))
FRENCH_ALSACE = _hull(COLMAR, HAGUENAU, (7.5, 48.4), km=15)
DEVAST_NORTH = _hull(WISMAR, DOMITZ, STRALSUND, STETTIN, km=25)
DEVAST_WURTTEMBERG = _hull(WIMPFEN, TUTTLINGEN, NORDLINGEN, STUTTGART, km=20)

EMPIRE = ("Holy Roman Empire", "Q12548")


def polities(*extra: tuple[str, str]) -> list[dict]:
    return [ent(*EMPIRE, show=True)] + [ent(n, q, show=True) for n, q in extra]


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    # 1 -- May 1618 - June 1619
    st.step("defenestration", "The Defenestration of Prague", "May 1618 - June 1619", """
        In May 1618 Protestant nobles led by Count Thurn confronted two of Ferdinand's Catholic
        governors in Prague Castle and threw them, with their secretary, out of a window. All three
        survived the fall. Thurn then set up a Protestant-dominated government, and the unrest spread
        to Silesia and to Upper and Lower Austria. For the Habsburgs the stakes were high: Bohemia
        carried an electoral vote and was among the richest lands of the Empire, yet the dynasty was
        short of money and dependent on Bavaria and Spain. By mid-June 1619 an army under Thurn stood
        outside Vienna.""",
        date=when(1618, 5, 23, end=(1619, 6)), camera={"center": [14.0, 49.6], "zoom": 5.6},
        entities=polities(("Kingdom of Bohemia", "Q42585")) + [
            ent("Defenestrations of Prague", "Q374696", role="23 May 1618"),
            ent("Heinrich Matthias von Thurn", "Q708618", role="led the Bohemian revolt"),
            ent("Ferdinand II, Holy Roman Emperor", "Q150599", role="king of Bohemia; the rebels' target")])
    for fid in ("prague", "vienna"):
        st.state(fid, active=True)
    st.state("bohemian-revolt", active=True)
    st.state("thurn-march", active=True, line=_line(THURN_VIENNA))
    st.put("bohemian-army", start=offset(PRAGUE, east=-4_000, north=2_000), move="march", via=THURN_VIENNA[1:-1],
           at=offset(VIENNA, east=4_000, north=9_000), mlabel="Thurn before Vienna, June 1619")
    conj()
    st.note(offset(PRAGUE, east=-45_000, north=30_000), "23 May 1618: the Third Defenestration", "event")

    # 2 -- August 1619 - November 1620
    st.step("white-mountain", "The Winter King and White Mountain", "August 1619 - November 1620", """
        In August 1619 the Bohemian Estates deposed Ferdinand and offered the crown to Frederick V of
        the Palatinate; days later Ferdinand was elected Emperor. Frederick entered Prague in October
        but lost support month by month. Saxony backed the Emperor, the Protestant Union declared its
        neutrality, and Maximilian of Bavaria paid for a combined Imperial and Catholic League army
        under Tilly and Bucquoy, which cleared Upper and Lower Austria, took western Bohemia and
        marched on Prague. On 8 November 1620 it routed the Bohemian army at White Mountain, and
        Frederick fled.""",
        date=when(1619, 8, end=(1620, 11, 9)), camera={"center": [14.0, 49.5], "zoom": 6.0},
        entities=polities(("Kingdom of Bohemia", "Q42585")) + [
            ent("Battle of White Mountain", "Q4373", role="Catholic victory, 8 November 1620"),
            ent("Frederick V of the Palatinate", "Q57195", role="the Winter King"),
            ent("Johann Tserclaes, Count of Tilly", "Q155534", role="Catholic League commander"),
            ent("Maximilian I, Elector of Bavaria", "Q57206", role="funded the League army"),
            ent("Catholic League", "Q731814", role="Bavarian-led alliance")])
    st.state("thurn-march", active=False)
    st.state("white-mountain", active=True, state="contested")
    st.state("league-1620", active=True, line=_line(LEAGUE_1620))
    st.state("prague", state="captured", held_by="habsburg", label="Prague (taken 9 November 1620)")
    st.put("bohemian-army", start=offset(VIENNA, east=4_000, north=9_000), move="retreat", via=[(16.5, 48.6), BRNO, (15.5, 49.4)],
           at=offset(WHITE_MOUNTAIN, east=3_500, north=3_000), state="routed", mlabel="back to Prague")
    conj()
    st.put("league-1620", start=offset(MUNICH, east=5_000, north=5_000), move="march", via=LEAGUE_1620[1:-1],
           at=offset(WHITE_MOUNTAIN, east=-3_500, north=-3_000), state="engaged", mlabel="Tilly and Bucquoy")
    conj()
    st.note(offset(WHITE_MOUNTAIN, east=-60_000, north=-40_000), "Austria cleared, western Bohemia occupied", "event")

    # 3 -- October 1619 - August 1623
    st.step("palatinate", "The Palatinate overrun", "October 1619 - August 1623", """
        Ferdinand gave Frederick's electoral vote and the Upper Palatinate to Maximilian, while a
        Spanish army occupied the Lower Palatinate to guard the Spanish Road.
        Frederick's allies, mercenaries under Mansfeld and Christian of Brunswick and the Margrave of
        Baden, were beaten separately at Wimpfen in May 1622 and at Höchst in June. Mansfeld and
        Christian withdrew towards the Netherlands. Only Frankenthal, held by an English garrison,
        resisted until March 1623, and in August Tilly crushed Christian at Stadtlohn. The Palatinate
        was lost and the war had acquired Spanish and Dutch participants.""",
        date=when(1619, 10, end=(1623, 8)), camera={"center": [7.8, 50.3], "zoom": 5.7},
        entities=polities(("Electoral Palatinate", "Q22880")) + [
            ent("Battle of Wimpfen", "Q661764", role="Tilly beats Baden, May 1622"),
            ent("Battle of Höchst", "Q661686", role="Christian of Brunswick beaten, June 1622"),
            ent("Battle of Stadtlohn", "Q708574", role="Christian beaten, August 1623"),
            ent("Ernst von Mansfeld", "Q441405", role="mercenary commander for Frederick"),
            ent("Christian of Brunswick", "Q77229", role="Protestant commander"),
            ent("Heidelberg", "Q2966", role="Palatine capital")])
    st.state("white-mountain", state=None)
    st.state("league-1620", active=False)
    st.state("bohemian-revolt", active=False)
    st.state("prague", active=False)
    st.state("vienna", active=False)
    for fid in ("heidelberg", "wimpfen", "hochst", "stadtlohn", "palatinate-region"):
        st.state(fid, active=True)
    st.state("heidelberg", state="captured", held_by="habsburg", label="Heidelberg (Imperial and Spanish, 1622)")
    st.state("cordoba-1619", active=True, line=_line(CORDOBA_1619))
    st.state("mansfeld-1622", active=True, line=_line(MANSFELD_1622))
    st.hide("league-1620")
    st.hide("bohemian-army")
    st.put("cordoba", start=offset(BRUSSELS, east=-4_000, north=-3_000), move="march", via=CORDOBA_1619[1:-1],
           at=offset(HEIDELBERG, east=-6_000, north=6_000), mlabel="Spanish army")
    conj()
    st.put("mansfeld", start=offset(HOCHST, east=2_000, north=2_000), move="retreat", via=MANSFELD_1622[1:-1],
           at=offset(BERGEN_OP_ZOOM, east=0, north=-6_000), mlabel="to the Netherlands, 1622")
    conj()
    st.put("tilly", start=offset(WIMPFEN, east=2_000, north=3_000), move="march", via=TILLY_PALATINATE[1:-1],
           at=offset(STADTLOHN, east=-3_000, north=2_000), mlabel="Wimpfen, Höchst, Stadtlohn")
    conj()

    # 4 -- 1625 - August 1626
    st.step("danes", "Christian IV comes in", "1625 - August 1626", """
        Christian IV of Denmark, Duke of Holstein and a prince of the Lower Saxon Circle, was chosen
        its war leader in May 1625, and in December the Dutch and English agreed to finance his
        intervention. Ferdinand had contracted Albrecht von Wallenstein, already paid in estates
        confiscated from the Bohemian rebels, to conquer the north on a similar basis, and in 1625
        Wallenstein raised a large army. Christian's
        plan was a three-pronged advance: he would come down the Weser while Mansfeld struck
        Wallenstein at Magdeburg. Mansfeld was beaten at Dessau Bridge in April 1626, and in August
        Tilly crushed the Danes at Lutter. Few of the promised subsidies arrived, and Mansfeld's army
        broke up after his death in November.""",
        date=when(1625, 5, end=(1626, 11)), camera={"center": [10.9, 52.4], "zoom": 6.0},
        entities=polities(("Denmark-Norway", "Q62651")) + [
            ent("Christian IV of Denmark", "Q153586", role="war leader of the Lower Saxon Circle"),
            ent("Albrecht von Wallenstein", "Q153545", role="raised the Emperor's own army"),
            ent("Battle of Dessau Bridge", "Q677121", role="Mansfeld beaten, April 1626"),
            ent("Battle of Lutter am Barenberge", "Q629302", role="Danes beaten, August 1626"),
            ent("Ernst von Mansfeld", "Q441405", role="beaten at Dessau Bridge")])
    for fid in ("dessau", "lutter", "stadtlohn", "hochst", "wimpfen", "palatinate-region", "heidelberg"):
        st.state(fid, active=False)
    st.state("cordoba-1619", active=False)
    st.state("mansfeld-1622", active=False)
    st.state("dessau", active=True, state="contested")
    st.state("lutter", active=True, state="contested")
    st.state("christian-1626", active=True, line=_line(CHRISTIAN_1626))
    st.hide("cordoba")
    st.put("mansfeld", start=offset(BERGEN_OP_ZOOM, east=0, north=-6_000), move="march", via=[(6.5, 51.8), (9.0, 52.3)],
           at=offset(DESSAU_BRIDGE, east=-9_000, north=-3_000), state="routed", mlabel="to Dessau Bridge, 1626")
    conj()
    st.put("wallenstein", at=offset(DESSAU_BRIDGE, east=7_000, north=3_000), mlabel="Wallenstein at Dessau")
    st.put("christian-iv", start=offset(HAMBURG, east=-10_000, north=-8_000), move="march", via=CHRISTIAN_1626[1:-1],
           at=offset(LUTTER, east=4_000, north=3_000), state="routed", mlabel="down the Weser")
    conj()
    st.put("tilly", start=offset(STADTLOHN, east=-3_000, north=2_000), move="march", via=[(8.5, 52.0), (9.4, 52.0)],
           at=offset(LUTTER, east=-5_000, north=-3_000), state="engaged")
    conj()

    # 5 -- 1627 - June 1629
    st.step("baltic-edict", "Wallenstein on the Baltic, and the Edict", "1627 - June 1629", """
        By the end of 1627 Wallenstein held Mecklenburg and Pomerania as well as Jutland, and meant to
        build a fleet on the Baltic. In 1628 Ferdinand made him Duke of Mecklenburg, which alarmed
        every German prince. His deputy Arnim besieged Stralsund from May but gave up on 4 August
        after Scots sent by Gustavus Adolphus arrived under Alexander Leslie. Peace came at Lübeck in
        June 1629: Christian kept Schleswig and Holstein but gave up Bremen and Verden. In March 1629
        the Emperor had issued the Edict of Restitution, which would have redrawn nearly every
        boundary in north and central Germany.""",
        date=when(1627, 1, end=(1629, 6)), camera={"center": [11.6, 53.2], "zoom": 5.9},
        entities=polities(("Denmark-Norway", "Q62651")) + [
            ent("Siege of Stralsund", "Q2612839", role="abandoned 4 August 1628"),
            ent("Edict of Restitution", "Q703097", role="6 March 1629"),
            ent("Albrecht von Wallenstein", "Q153545", role="Duke of Mecklenburg from 1628"),
            ent("Christian IV of Denmark", "Q153586", role="made peace at Lübeck, June 1629"),
            ent("Gustavus Adolphus", "Q52938", role="sent Scots to Stralsund")])
    for fid in ("dessau", "lutter"):
        st.state(fid, active=False)
    st.state("christian-1626", active=False)
    for fid in ("stralsund", "lubeck", "north-1628"):
        st.state(fid, active=True)
    st.state("wallenstein-baltic", active=True, line=_line(ARNIM_BALTIC))
    st.state("stralsund", state="held", held_by="anti", label="Stralsund (held out, 1628)")
    st.hide("mansfeld")
    st.hide("christian-iv")
    st.hide("tilly")
    st.put("wallenstein", move="march", via=[(11.4, 52.8), DOMITZ], at=[11.7, 53.7], mlabel="Duke of Mecklenburg, 1628")
    conj()
    st.put("arnim", start=offset(DOMITZ, east=2_000, north=3_000), move="march", via=ARNIM_BALTIC[2:-1],
           at=offset(STRALSUND, east=-10_000, north=-5_000), mlabel="siege of Stralsund, 1628")
    conj()
    st.put("stralsund-garrison", at=offset(STRALSUND, east=1_500, north=1_000))
    st.note((11.2, 51.45), "March 1629: Edict of Restitution", "event")

    # 6 -- June - July 1630
    st.step("landing", "Gustavus Adolphus lands in Pomerania", "June - July 1630", """
        Sweden's King Gustavus Adolphus, freed by the Truce of Altmark in September 1629 from his war
        with Poland-Lithuania and encouraged by Cardinal Richelieu, crossed the Baltic in the summer
        of 1630 and landed in Pomerania, near Peenemünde on the island of Usedom, at the mouths of the
        Oder. He then used Stralsund as his bridgehead and marched up the Oder towards Stettin, and
        forced the Duke of Pomerania into an alliance. The Swedes found little German support: Saxony
        and Brandenburg both held back, and by the end of 1630 their only new ally was the
        Administrator of Magdeburg.""",
        date=when(1630, 6, end=(1630, 7)), camera={"center": [14.5, 55.6], "zoom": 4.9},
        entities=polities(("Swedish Empire", "Q215443")) + [
            ent("Gustavus Adolphus", "Q52938", role="landed in Pomerania, 1630"),
            ent("Cardinal Richelieu", "Q26702", role="helped end the Polish war"),
            ent("Axel Oxenstierna", "Q155127", role="Swedish chancellor")])
    for fid in ("north-1628", "lubeck", "wallenstein-baltic"):
        st.state(fid, active=False)
    st.state("pomerania-1630", active=True)
    st.state("gustavus-sea", active=True, line=_sea(GUSTAVUS_SEA))
    st.state("stralsund", state="held", held_by="anti", label="Stralsund (Swedish bridgehead)")
    st.state("stettin", active=True)
    st.hide("wallenstein")
    st.hide("arnim")
    st.put("gustavus", start=offset(STOCKHOLM, east=-6_000, north=-6_000), move="sail", via=GUSTAVUS_SEA[1:-1],
           at=offset(PEENEMUNDE, east=-3_000, north=3_000), mlabel="landing near Peenemünde")
    conj()
    st.note(offset(PEENEMUNDE, east=26_000, north=18_000), "1630: the Swedes land near Peenemünde, on Usedom", "event")

    # 7 -- July 1630 - May 1631
    st.step("magdeburg", "Brandenburg, Bärwalde and Magdeburg", "July 1630 - May 1631", """
        Gustavus took Stettin and pushed up the Oder, storming Küstrin and Frankfurt an der Oder and
        training his guns on Berlin to force the Elector of Brandenburg to side with him. Under the
        Treaty of Bärwalde in 1631 France agreed to pay the Swedes 400,000 thalers a year, enough for
        36,000 men. Meanwhile Tilly besieged Magdeburg, and on 20 May 1631 his army stormed it. The
        city burned; about 20,000 people died, the worst massacre of the war, and the Protestant
        princes drew the lesson that Imperial victory could mean this.""",
        date=when(1630, 7, end=(1631, 5, 24)), camera={"center": [12.9, 52.7], "zoom": 6.0},
        entities=polities(("Swedish Empire", "Q215443")) + [
            ent("Sack of Magdeburg", "Q698045", role="20-24 May 1631"),
            ent("Johann Tserclaes, Count of Tilly", "Q155534", role="stormed Magdeburg"),
            ent("Gustavus Adolphus", "Q52938", role="advanced up the Oder"),
            ent("Brandenburg-Prussia", "Q157367", role="coerced to the Swedish side"),
            ent("Magdeburg", "Q1733", role="burned and sacked")])
    st.state("gustavus-sea", active=False)
    st.state("gustavus-march", active=True, line=_line(GUSTAVUS_POM, GUSTAVUS_BRANDENBURG))
    st.state("magdeburg", active=True, state="burning", label="Magdeburg (sacked 20 May 1631)")
    st.state("berlin", active=True)
    st.put("gustavus", move="march", via=GUSTAVUS_POM[1:] + GUSTAVUS_BRANDENBURG[1:-1],
           at=offset(BERLIN, east=14_000, north=-4_000), mlabel="Stettin, Küstrin, Berlin")
    conj()
    st.put("tilly", start=offset(LUTTER, east=2_000, north=3_000), move="march", via=[(10.9, 52.0)],
           at=offset(MAGDEBURG, east=-7_000, north=-4_000), mlabel="siege and sack", state="engaged")
    conj()
    st.hide("stralsund-garrison")
    st.note(offset(MAGDEBURG, east=40_000, north=22_000), "About 20,000 dead in the sack", "death")

    # 8 -- September 1631
    st.step("breitenfeld", "Breitenfeld", "17 September 1631", """
        After Magdeburg the Elector of Saxony joined Gustavus, and Tilly's army, based at Leipzig,
        faced the combined Swedish and Saxon force outside Breitenfeld. Tilly's horsemen routed the
        Saxons and then tried to envelop the Swedes, but the Swedish army regrouped and counter-attacked
        until Tilly's army broke, with heavy losses. It was the Protestant side's first great victory,
        and it opened the road to southern Germany. Saxony, Hesse-Kassel and Brandenburg now made
        common cause with the Swedes, backed by French money.""",
        date=when(1631, 9, 17), camera={"center": [12.4, 51.9], "zoom": 6.5},
        entities=polities(("Swedish Empire", "Q215443"), ("Electorate of Saxony", "Q156199")) + [
            ent("Battle of Breitenfeld", "Q205379", role="Swedish-Saxon victory"),
            ent("Gustavus Adolphus", "Q52938", role="victor"),
            ent("Johann Tserclaes, Count of Tilly", "Q155534", role="beaten"),
            ent("Leipzig", "Q2079", role="Tilly's base")])
    st.state("magdeburg", state="destroyed", label="Magdeburg (destroyed, May 1631)")
    st.state("berlin", active=False)
    st.state("stettin", active=False)
    st.state("stralsund", active=False)
    st.state("pomerania-1630", active=False)
    st.state("breitenfeld", active=True, state="contested")
    st.state("leipzig", active=True)
    st.state("gustavus-march", line=_line(GUSTAVUS_POM, GUSTAVUS_BRANDENBURG, GUSTAVUS_SAXONY))
    st.put("tilly", move="march", via=[(11.9, 51.8), (12.2, 51.38)], at=offset(BREITENFELD, east=2_000, north=-3_000), state="routed", mlabel="from Magdeburg")
    conj()
    st.put("gustavus", move="march", via=GUSTAVUS_SAXONY[1:-1], at=offset(BREITENFELD, east=-1_000, north=4_000), state="engaged")
    conj()

    # 9 -- October 1631 - September 1632
    st.step("lech-nuremberg", "Rain and the Alte Veste", "October 1631 - September 1632", """
        Gustavus turned south into the German heartland. On 15 April 1632 he forced the Lech at Rain
        against Tilly, who died of his wounds, and Maximilian of Bavaria ordered a retreat. But the
        Swedish army was now far from its Baltic bases. Wallenstein, recalled by the Emperor, joined
        Maximilian and set up at Fürth, across the Swedish supply lines, so that Gustavus found himself
        bottled up in Nuremberg. In the largest battle of the war, the Swedes attacked the Imperial
        camp near the Alte Veste and were bloodily repulsed, arguably the greatest blunder of Gustavus'
        German campaign.""",
        date=when(1631, 10, end=(1632, 9)), camera={"center": [11.4, 49.9], "zoom": 6.1},
        entities=polities(("Swedish Empire", "Q215443"), ("Electorate of Bavaria", "Q256961")) + [
            ent("Battle of Rain", "Q703436", role="Lech crossed, April 1632"),
            ent("Battle of the Alte Veste", "Q2002331", role="Swedish assault repulsed, 1632"),
            ent("Albrecht von Wallenstein", "Q153545", role="Imperial generalissimo"),
            ent("Maximilian I, Elector of Bavaria", "Q57206", role="retreated from the Lech"),
            ent("Nuremberg", "Q2090", role="Swedish base")])
    st.state("breitenfeld", state=None)
    st.state("leipzig", active=False)
    for fid in ("rain", "alte-veste", "nuremberg", "sweden-south"):
        st.state(fid, active=True)
    st.state("gustavus-march", line=_line(GUSTAVUS_POM, GUSTAVUS_BRANDENBURG, GUSTAVUS_SAXONY, GUSTAVUS_SOUTH))
    st.state("wallenstein-1632", active=True, line=_line(WALLENSTEIN_1632))
    st.put("gustavus", move="march", via=GUSTAVUS_SOUTH[1:-1], at=offset(NUREMBERG, east=-5_000, north=2_000), state="ready",
           mlabel="Rain, then Nuremberg")
    conj()
    st.put("tilly", start=offset(BREITENFELD, east=2_000, north=-3_000), move="march", via=[(11.0, 50.8), (11.2, 49.6)],
           at=offset(RAIN, east=-4_000, north=-3_000), state="routed", mlabel="Tilly mortally wounded at Rain")
    conj()
    st.put("wallenstein", start=offset(PILSEN, east=3_000, north=3_000), move="march", via=WALLENSTEIN_1632[1:-1],
           at=offset(ALTE_VESTE, east=5_000, north=-3_000), mlabel="Wallenstein at Fürth", state="ready")
    conj()

    # 10 -- November 1632 - February 1634
    st.step("lutzen", "Lützen and the loss of the king", "November 1632 - February 1634", """
        Both armies marched north into Saxony, and on 16 November 1632 they clashed at Lützen. Swedish
        infantry were thrown back by Pappenheim's horse, and Gustavus was killed as they fell back, but
        his officers re-formed and carried the Imperial centre before nightfall. Wallenstein left the
        field, abandoning his wounded and many guns. Most judge it a Swedish victory, though a costly one.
        Chancellor Oxenstierna took over the Swedish cause, the Heilbronn League was formed in April
        1633, and in February 1634, suspected of treating with the enemy, Wallenstein was murdered at Cheb.""",
        date=when(1632, 11, 16, end=(1634, 2, 25)), camera={"center": [11.8, 50.6], "zoom": 5.9},
        entities=polities(("Swedish Empire", "Q215443"), ("Electorate of Saxony", "Q156199")) + [
            ent("Battle of Lützen", "Q167259", role="16 November 1632"),
            ent("Gustavus Adolphus", "Q52938", role="killed"),
            ent("Albrecht von Wallenstein", "Q153545", role="killed at Cheb, 25 February 1634"),
            ent("Axel Oxenstierna", "Q155127", role="took over the Swedish cause"),
            ent("Heilbronn League", "Q523454", role="April 1633")])
    st.state("rain", active=False)
    st.state("alte-veste", active=False)
    st.state("wallenstein-1632", line=_line(WALLENSTEIN_1632, TO_LUTZEN_IMPERIAL))
    st.state("gustavus-march", line=_line(GUSTAVUS_POM, GUSTAVUS_BRANDENBURG, GUSTAVUS_SAXONY, GUSTAVUS_SOUTH, TO_LUTZEN_SWEDES))
    st.state("lutzen", active=True, state="contested")
    st.state("heilbronn", active=True)
    st.state("magdeburg", active=False)
    st.hide("tilly")
    st.put("gustavus", move="march", via=TO_LUTZEN_SWEDES[1:-1], at=offset(LUTZEN, east=-4_000, north=-3_000), state="engaged",
           mlabel="Gustavus falls at Lützen")
    conj()
    st.put("wallenstein", move="march", via=TO_LUTZEN_IMPERIAL[1:-1], at=offset(LUTZEN, east=4_000, north=3_000), state="engaged")
    conj()
    st.note(CHEB, "Wallenstein murdered here, 25 February 1634", "death")

    # 11 -- September 1634
    st.step("nordlingen", "Nördlingen: the Swedes driven out", "5-6 September 1634", """
        With Wallenstein gone, the Emperor relied on Spain, and the war shifted to the Rhineland and
        Bavaria. The Cardinal-Infante Ferdinand brought a Spanish army north from Italy over the Alps,
        while 15,000 Imperial troops besieged the Swedish-held town of Nördlingen; the two armies
        linked up on 2 September 1634. Horn and Bernard of Saxe-Weimar marched to its relief,
        underestimating the odds. After limited fighting on 5 September, their assaults on the 6th all
        failed, and their retreat became a rout. Horn was captured, and Sweden lost southern Germany,
        while the Cardinal-Infante went on to the Spanish Netherlands as its new governor.""",
        date=when(1634, 9, 2, end=(1634, 9, 6)), camera={"center": [10.6, 47.9], "zoom": 5.8},
        entities=polities(("Swedish Empire", "Q215443"), ("Electorate of Bavaria", "Q256961")) + [
            ent("Battle of Nördlingen", "Q312212", role="Imperial-Spanish victory"),
            ent("Cardinal-Infante Ferdinand", "Q559041", role="brought a Spanish army from Italy"),
            ent("Bernard of Saxe-Weimar", "Q61118", role="Swedish-German commander"),
            ent("Ferdinand III, Holy Roman Emperor", "Q150575", role="King of Hungary; Imperial commander")])
    st.state("lutzen", state=None)
    st.state("heilbronn", active=False)
    st.state("nordlingen", active=True, state="contested")
    st.state("infante-1634", active=True, line=_line(INFANTE_1634))
    st.state("sweden-south", active=False)
    st.state("gustavus-march", active=False)
    st.state("wallenstein-1632", active=False)
    st.state("nuremberg", active=False)
    st.hide("gustavus")
    st.hide("wallenstein")
    st.put("infante", start=offset(MILAN, east=3_000, north=4_000), move="march", via=INFANTE_1634[1:],
           at=offset(NORDLINGEN, east=6_000, north=-4_000), state="engaged", mlabel="from Italy, over the Alps")
    conj()
    st.put("horn-bernard", at=offset(NORDLINGEN, east=-8_000, north=5_000), state="routed", mlabel="Horn and Bernard routed")

    # 12 -- May 1635 - October 1636
    st.step("french-entry", "France enters the war", "May 1635 - October 1636", """
        Nördlingen did not end the war but widened it. Richelieu paid Sweden, hired Bernard of
        Saxe-Weimar and in May 1635 began the Franco-Spanish War. A few days later the Peace of Prague
        had Ferdinand II withdraw the Edict of Restitution and brought most German states to his side,
        so the conflict stopped being a civil war inside the Empire. France invaded the Spanish
        Netherlands and failed, and in 1636 a Spanish thrust frightened Paris. In October the Swedes
        under Banér and Leslie crushed the Imperial-Saxon army at Wittstock, restoring their hold on
        the north-east.""",
        date=when(1635, 5, end=(1636, 10)), camera={"center": [9.0, 51.5], "zoom": 4.9},
        entities=polities(("Kingdom of France", "Q70972"), ("Swedish Empire", "Q215443")) + [
            ent("Peace of Prague", "Q1455240", role="30 May 1635"),
            ent("Battle of Wittstock", "Q428972", role="Swedish victory, 4 October 1636"),
            ent("Cardinal Richelieu", "Q26702", role="brought France in"),
            ent("Catholic League", "Q731814", role="dissolved by the peace")])
    st.state("nordlingen", state=None)
    st.state("infante-1634", active=False)
    st.state("wittstock", active=True, state="contested")
    st.state("baner-march", active=True, line=_line(BANER_1636))
    st.hide("infante")
    st.hide("horn-bernard")
    st.put("baner", start=offset(STETTIN, east=-4_000, north=-3_000), move="march", via=BANER_1636[1:-1],
           at=offset(WITTSTOCK, east=-3_000, north=-4_000), state="engaged", mlabel="Banér to Wittstock")
    conj()
    st.put("imperial-saxon", at=offset(WITTSTOCK, east=4_000, north=3_000), state="routed")
    st.note(offset(BRUSSELS, east=-50_000, north=-30_000), "May 1635: French invasion of the Spanish Netherlands fails", "event")

    # 13 -- March 1638 - December 1642
    st.step("rhine-saxony", "The Rhine, Bohemia and Saxony", "March 1638 - December 1642", """
        Bernard of Saxe-Weimar, in French pay, destroyed an Imperial army at Rheinfelden in March 1638
        and took Breisach in December, cutting the Spanish Road. The Swedes under Banér beat the Saxons
        at Chemnitz in April 1639 and invaded Bohemia in May. After Bernard's death in July 1639 his
        troops joined Banér, and in January 1641 they made a surprise strike on the Imperial Diet at
        Regensburg. Torstensson, who succeeded Banér, defeated the Imperial army of Archduke Leopold
        Wilhelm at the second Breitenfeld in 1642 and took Leipzig in December.""",
        date=when(1638, 3, end=(1642, 12)), camera={"center": [10.5, 50.0], "zoom": 5.2},
        entities=polities(("Kingdom of France", "Q70972"), ("Swedish Empire", "Q215443")) + [
            ent("Battle of Breitenfeld (1642)", "Q1754785", role="Swedish victory, 1642"),
            ent("Bernard of Saxe-Weimar", "Q61118", role="took Breisach, December 1638"),
            ent("Lennart Torstensson", "Q316816", role="Swedish commander from 1641"),
            ent("Archduke Leopold Wilhelm of Austria", "Q437295", role="Imperial commander, beaten at Breitenfeld"),
            ent("Leipzig", "Q2079", role="taken December 1642")])
    st.state("wittstock", state=None)
    st.state("baner-march", line=_line(BANER_1636, BANER_1639))
    for fid in ("breisach", "breitenfeld-1642", "leipzig"):
        st.state(fid, active=True)
    st.state("breisach", state="captured", held_by="anti", label="Breisach (taken by Bernard, December 1638)")
    st.state("leipzig", state="captured", held_by="anti", label="Leipzig (Swedish, December 1642)")
    st.state("bernard-march", active=True, line=_line(BERNARD_1638))
    st.hide("imperial-saxon")
    st.put("bernard", start=offset(RHEINFELDEN, east=-4_000, north=3_000), move="march", via=BERNARD_1638[1:-1],
           at=offset(BREISACH, east=-6_000, north=-3_000), mlabel="Rheinfelden, then Breisach")
    conj()
    st.put("baner", move="march", via=BANER_1639[1:-1], at=offset(PRAGUE, east=-20_000, north=-35_000), mlabel="1639: into Bohemia", state="ready")
    conj()
    st.put("torstensson", start=TORSTENSSON_1642[0], move="march", via=TORSTENSSON_1642[1:-1],
           at=offset(BREITENFELD_1642, east=-3_000, north=-3_000), state="engaged", mlabel="Breitenfeld, 1642")
    conj()
    st.put("leopold-1642", at=offset(BREITENFELD_1642, east=5_000, north=4_000), state="routed")
    st.note(REGENSBURG, "January 1641: Swedes strike the Diet at Regensburg", "event")

    # 14 -- 19 May 1643
    st.step("rocroi", "Rocroi", "19 May 1643", """
        The deaths of Richelieu in December 1642 and of Louis XIII in May 1643 left France with a boy
        king, but Cardinal Mazarin kept the policy. In 1643 the Spanish Army of Flanders marched into
        northern France and met the Duke of Enghien, the future Prince of Condé, at Rocroi on 19 May,
        where it was decisively beaten. The defeat ended any hope of reopening the Spanish Road and
        Madrid at last accepted Dutch independence. Condé could not exploit it: after 25 years of war
        armies spent more time foraging than fighting, and the French army in Germany was shattered
        at Tuttlingen that November.""",
        date=when(1643, 5, 19), camera={"center": [5.0, 49.9], "zoom": 6.3},
        entities=polities(("Kingdom of France", "Q70972")) + [
            ent("Battle of Rocroi", "Q728480", role="French victory"),
            ent("Louis, Grand Condé", "Q310837", role="French commander"),
            ent("Spanish Empire", "Q80702", role="Army of Flanders beaten"),
            ent("Dutch Republic", "Q170072", role="independence accepted")])
    for fid in ("breisach", "breitenfeld-1642", "leipzig", "bernard-march", "baner-march"):
        st.state(fid, active=False)
    st.state("rocroi", active=True, state="contested")
    st.state("flanders-1643", active=True, line=_line(CONDE_FLANDERS))
    for uid in ("bernard", "baner", "torstensson", "leopold-1642"):
        st.hide(uid)
    st.put("flanders-army", start=offset(BRUSSELS, east=-3_000, north=-4_000), move="march", via=CONDE_FLANDERS[1:-1],
           at=offset(ROCROI, east=-3_000, north=5_000), state="routed", mlabel="Army of Flanders")
    conj()
    st.put("conde", at=offset(ROCROI, east=3_000, north=-5_000), state="engaged")
    st.note(offset(TUTTLINGEN, east=0, north=20_000), "November 1643: French army broken at Tuttlingen", "clash")

    # 15 -- December 1643 - March 1645
    st.step("torstensson", "Torstensson and Jankau", "December 1643 - March 1645", """
        When Denmark blockaded Hamburg and raised Baltic tolls, Sweden attacked it in December 1643 with
        Dutch naval help. Torstensson invaded Jutland and Gustav Horn Scania, and an Imperial army under
        Gallas that came to the Danes' aid failed to hold him when Torstensson marched back into
        Germany in May 1644. The Danes sued for peace after Fehmarn in October. In August the French
        and Bavarians fought a three-day, bloody battle at Freiburg. On 6 March 1645 Torstensson
        destroyed Hatzfeldt's army at Jankau in Bohemia; peace talks had restarted the previous
        November.""",
        date=when(1643, 12, end=(1645, 3, 6)), camera={"center": [11.5, 52.8], "zoom": 5.0},
        entities=polities(("Swedish Empire", "Q215443"), ("Denmark-Norway", "Q62651")) + [
            ent("Battle of Jankau", "Q1415925", role="Swedish victory, 6 March 1645"),
            ent("Lennart Torstensson", "Q316816", role="invaded Jutland, then Bohemia"),
            ent("Melchior von Hatzfeldt", "Q78305", role="beaten at Jankau"),
            ent("Matthias Gallas", "Q553849", role="led the Imperial army sent against the Swedes")])
    for fid in ("rocroi", "flanders-1643"):
        st.state(fid, active=False)
    st.state("jankau", active=True, state="contested")
    st.state("torstensson-march", active=True, line=_line(TORSTENSSON_1644))
    st.hide("flanders-army")
    st.hide("conde")
    st.put("torstensson", start=offset(JUTLAND, east=-3_000, north=-3_000), move="march", via=TORSTENSSON_1644[1:-1],
           at=offset(JANKAU, east=-4_000, north=3_000), state="engaged", mlabel="from Jutland to Bohemia")
    conj()
    st.put("hatzfeldt", at=offset(JANKAU, east=5_000, north=-3_000), state="destroyed")
    st.note(FEHMARN, "October 1644: the Danes beaten off Fehmarn", "clash")
    st.note(FREIBURG, "August 1644: three days' battle at Freiburg", "clash")

    # 16 -- Summer 1646 - July 1648
    st.step("last-campaigns", "Bavaria and Prague", "Summer 1646 - July 1648", """
        In the summer of 1646 Turenne and Wrangel invaded Bavaria, each with his own army. Maximilian,
        who had done much to start the war, was desperate for peace; in March 1647 he and others signed
        the Truce of Ulm, though his general Johann von Werth ignored it. On 17 May 1648 the Franco-Swedish
        army caught the Imperial-Bavarian army at Zusmarshausen, and the Imperial commander Holzappel was
        killed. In July a second Swedish force under Königsmarck seized Prague Castle and the Malá Strana,
        looting the Codex Gigas, but did not take the Old Town.""",
        date=when(1646, 6, end=(1648, 7)), camera={"center": [11.8, 49.4], "zoom": 5.7},
        entities=polities(("Kingdom of France", "Q70972"), ("Swedish Empire", "Q215443")) + [
            ent("Battle of Zusmarshausen", "Q519818", role="17 May 1648"),
            ent("Henri de la Tour d'Auvergne, Vicomte de Turenne", "Q303216", role="French commander"),
            ent("Carl Gustaf Wrangel", "Q439909", role="Swedish commander"),
            ent("Maximilian I, Elector of Bavaria", "Q57206", role="sought peace")])
    st.state("jankau", state=None)
    st.state("torstensson-march", active=False)
    st.state("zusmarshausen", active=True, state="contested")
    st.state("wrangel-1646", active=True, line=_line(WRANGEL_1646))
    st.state("konigsmarck-1648", active=True, line=_line(KONIGSMARCK_1648))
    st.state("prague", active=True, state="contested", label="Prague (Malá Strana taken, July 1648)")
    st.hide("torstensson")
    st.hide("hatzfeldt")
    st.put("wrangel-turenne", start=offset((9.5, 50.8), east=-3_000, north=3_000), move="march", via=WRANGEL_1646[1:-1],
           at=offset(ZUSMARSHAUSEN, east=-5_000, north=5_000), state="engaged", mlabel="Wrangel and Turenne")
    conj()
    st.put("bavarian-army", at=offset(ZUSMARSHAUSEN, east=5_000, north=-4_000), state="routed")
    st.put("konigsmarck", start=offset(CHEB, east=-3_000, north=-2_000), move="march", via=KONIGSMARCK_1648[1:-1],
           at=offset(PRAGUE, east=-5_000, north=-1_000), mlabel="Königsmarck to Prague")
    conj()
    st.note(ULM, "March 1647: Truce of Ulm", "event")

    # 17 -- January - October 1648
    st.step("westphalia", "The Peace of Westphalia", "January - October 1648", """
        Talks had begun in Münster and Osnabrück in 1642. Spain and the Dutch Republic signed first, on
        30 January 1648, and on 24 October, with the Swedes at the gates of Prague, Ferdinand III signed
        treaties with France and Sweden. France received Alsace places including the Décapole, Sweden
        a large indemnity, Swedish Pomerania and Bremen-Verden, and Brandenburg Farther Pomerania.
        Calvinism was recognised, 1624 was fixed as the year to decide each state's religion, and the
        Palatinate was divided. The war had cost Germany roughly 40 per cent of its people; Mecklenburg,
        Pomerania and Württemberg lost nearly half.""",
        date=when(1648, 1, 30, end=(1648, 10, 24)), camera={"center": [9.5, 50.8], "zoom": 4.9},
        entities=polities(("Swedish Empire", "Q215443"), ("Kingdom of France", "Q70972")) + [
            ent("Peace of Westphalia", "Q150995", role="24 October 1648"),
            ent("Ferdinand III, Holy Roman Emperor", "Q150575", role="signed the treaties"),
            ent("Brandenburg-Prussia", "Q157367", role="gained Farther Pomerania"),
            ent("Dutch Republic", "Q170072", role="independence confirmed")])
    for fid in ("zusmarshausen", "wrangel-1646", "konigsmarck-1648", "prague", "pomerania-1630", "stettin", "stralsund", "berlin",
                "magdeburg", "nuremberg", "gustavus-march", "wallenstein-1632"):
        st.state(fid, active=False)
    for fid in ("westphalia", "swedish-gains", "french-alsace", "devast-north", "devast-wurttemberg", "munster-osnabruck"):
        st.state(fid, active=True)
    for uid in ("wrangel-turenne", "bavarian-army", "konigsmarck"):
        st.hide(uid)
    st.note(offset(STRALSUND, east=60_000, north=30_000), "Mecklenburg and Pomerania: population down nearly half", "event")

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "side": side, "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def region(fid: str, kind: str, label: str, side: str | None, area: list, **extra) -> dict:
        f = {"id": fid, "kind": "region", "region_kind": kind, "label": label, "area": area,
             "active": False, "conjectural": True, **extra}
        if side:
            f["side"] = side
        return f

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("prague", PRAGUE, "Prague", "anti", "Prague", "Q1085"),
        city("vienna", VIENNA, "Vienna", "habsburg", "Vienna", "Q1741"),
        city("heidelberg", HEIDELBERG, "Heidelberg", "anti", "Heidelberg", "Q2966"),
        city("stralsund", STRALSUND, "Stralsund", "anti"),
        city("lubeck", LUBECK, "Lübeck (peace, 1629)", "habsburg"),
        city("stettin", STETTIN, "Stettin", "anti"),
        city("berlin", BERLIN, "Berlin", "anti"),
        city("magdeburg", MAGDEBURG, "Magdeburg", "anti", "Magdeburg", "Q1733"),
        city("leipzig", LEIPZIG, "Leipzig", "habsburg", "Leipzig", "Q2079"),
        city("nuremberg", NUREMBERG, "Nuremberg", "anti", "Nuremberg", "Q2090"),
        city("heilbronn", HEILBRONN, "Heilbronn (League, 1633)", "anti"),
        city("breisach", BREISACH, "Breisach", "habsburg"),
        city("munster-osnabruck", MUNSTER, "Münster (and Osnabrück)", "habsburg"),
        site("white-mountain", WHITE_MOUNTAIN, "White Mountain, 1620", "Battle of White Mountain", "Q4373"),
        site("wimpfen", WIMPFEN, "Wimpfen, 1622", "Battle of Wimpfen", "Q661764"),
        site("hochst", HOCHST, "Höchst, 1622", "Battle of Höchst", "Q661686"),
        site("stadtlohn", STADTLOHN, "Stadtlohn, 1623", "Battle of Stadtlohn", "Q708574"),
        site("dessau", DESSAU_BRIDGE, "Dessau Bridge, 1626", "Battle of Dessau Bridge", "Q677121"),
        site("lutter", LUTTER, "Lutter, 1626", "Battle of Lutter am Barenberge", "Q629302"),
        site("breitenfeld", BREITENFELD, "Breitenfeld, 1631", "Battle of Breitenfeld", "Q205379"),
        site("rain", RAIN, "Rain, 1632", "Battle of Rain", "Q703436"),
        site("alte-veste", ALTE_VESTE, "Alte Veste, 1632", "Battle of the Alte Veste", "Q2002331"),
        site("lutzen", LUTZEN, "Lützen, 1632", "Battle of Lützen", "Q167259"),
        site("nordlingen", NORDLINGEN, "Nördlingen, 1634", "Battle of Nördlingen", "Q312212"),
        site("wittstock", WITTSTOCK, "Wittstock, 1636", "Battle of Wittstock", "Q428972"),
        site("breitenfeld-1642", BREITENFELD_1642, "Breitenfeld, 1642", "Battle of Breitenfeld (1642)", "Q1754785"),
        site("rocroi", ROCROI, "Rocroi, 1643", "Battle of Rocroi", "Q728480"),
        site("jankau", JANKAU, "Jankau, 1645", "Battle of Jankau", "Q1415925"),
        site("zusmarshausen", ZUSMARSHAUSEN, "Zusmarshausen, 1648", "Battle of Zusmarshausen", "Q519818"),
        site("westphalia", MUNSTER, "Westphalia, 1648", "Peace of Westphalia", "Q150995"),
        region("bohemian-revolt", "front", "Bohemian revolt, 1618-19 (schematic)", "anti", BOHEMIA_REVOLT),
        region("palatinate-region", "front", "The Palatinate campaign (schematic)", "habsburg", PALATINATE),
        region("north-1628", "extent", "Wallenstein's north, 1627-28 (schematic)", "habsburg", NORTH_1628),
        region("pomerania-1630", "extent", "Swedish bridgehead in Pomerania (schematic)", "anti", POMERANIA_1630),
        region("sweden-south", "influence", "South Germany under Swedish arms (schematic)", "anti", SWEDEN_SOUTH),
        region("swedish-gains", "extent", "Swedish gains, 1648 (schematic)", "anti", SWEDISH_GAINS),
        region("french-alsace", "extent", "French gains in Alsace, 1648 (schematic)", "anti", FRENCH_ALSACE),
        region("devast-north", "affected", "Mecklenburg and Pomerania: heaviest losses (schematic)", None, DEVAST_NORTH),
        region("devast-wurttemberg", "affected", "Württemberg: heaviest losses (schematic)", None, DEVAST_WURTTEMBERG),
        march("thurn-march", "Thurn to Vienna, 1619", "anti", _line(THURN_VIENNA)),
        march("league-1620", "Imperial-League advance, 1620", "habsburg", _line(LEAGUE_1620)),
        march("cordoba-1619", "Spanish army into the Palatinate", "habsburg", _line(CORDOBA_1619)),
        march("mansfeld-1622", "Mansfeld to the Netherlands, 1622", "anti", _line(MANSFELD_1622)),
        march("christian-1626", "Christian IV down the Weser, 1626", "anti", _line(CHRISTIAN_1626)),
        march("wallenstein-baltic", "Imperial advance to Stralsund, 1627-28", "habsburg", _line(ARNIM_BALTIC)),
        march("gustavus-sea", "Gustavus Adolphus' crossing, 1630", "anti", _sea(GUSTAVUS_SEA), kind="voyage"),
        march("gustavus-march", "Gustavus' march, 1630-32", "anti", _line(GUSTAVUS_POM)),
        march("wallenstein-1632", "Wallenstein, 1632", "habsburg", _line(WALLENSTEIN_1632)),
        march("infante-1634", "The Cardinal-Infante from Italy, 1634", "habsburg", _line(INFANTE_1634)),
        march("baner-march", "Banér, 1636-39", "anti", _line(BANER_1636)),
        march("bernard-march", "Bernard of Saxe-Weimar, 1638", "anti", _line(BERNARD_1638)),
        march("flanders-1643", "Army of Flanders to Rocroi, 1643", "habsburg", _line(CONDE_FLANDERS)),
        march("torstensson-march", "Torstensson, 1644-45", "anti", _line(TORSTENSSON_1644)),
        march("wrangel-1646", "Wrangel and Turenne, 1646-48", "anti", _line(WRANGEL_1646)),
        march("konigsmarck-1648", "Königsmarck to Prague, 1648", "anti", _line(KONIGSMARCK_1648)),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        chronicle={"slug": CHRONICLE},
        slug="thirty-years-war",
        kind="war",
        entity={"name": "Thirty Years' War", "wikidata": "Q2487"},
        title="The Thirty Years' War, 1618–1648",
        date_label="1618-1648",
        year=1618,
        period={"start": {"year": 1618}, "end": {"year": 1648}},
        camera={"center": [10.5, 51.0], "zoom": 4.7},
        intro=(
            "The Thirty Years' War, fought mainly in the Holy Roman Empire between 1618 and 1648, grew out of a "
            "religious and constitutional quarrel after the Reformation. It began when Protestant nobles threw two "
            "Catholic officials from a window in Prague, and the Bohemian crown passed briefly to Frederick V of the "
            "Palatinate. Imperial and Bavarian armies crushed him at White Mountain and overran the Palatinate. "
            "Denmark, then Sweden under Gustavus Adolphus, then France intervened in turn, the Danes with promised "
            "Dutch and English subsidies and the Swedes with French money, while Spain fought the Dutch and supplied "
            "the Habsburgs. Armies lived off the land and carried plague, so towns and countryside were stripped; the "
            "German lands of the Empire probably lost about two-fifths of their people. "
            "This map follows the war in seventeen steps, from the Bohemian revolt to the Peace of Westphalia. The "
            "routes and shaded areas are reconstructions."
        ),
        outcome="The Peace of Westphalia of 24 October 1648 confirmed the autonomy of the Empire's states, gave Sweden lands and an indemnity and France lands in Lorraine and Alsace, recognised Dutch independence and left Germany devastated.",
        uncertainty=(
            "Every march line, from Thurn's road to Vienna to Königsmarck's to Prague, is a reconstruction through "
            "named towns; army positions between battles are schematic, units are single markers for forces often "
            "in several columns, and the shaded areas are hulls around named towns, not borders. Accounts differ on "
            "several points. The Swedish landing near Peenemünde is dated June 1630 in narratives of the war and 4 "
            "July in a detailed account of the campaign, and the force is given as nearly 18,000 troops, as 13,000 "
            "men landing in Germany, and in a life of Gustavus Adolphus as just 4,000. The Spanish occupation of the "
            "Lower Palatinate is put in October 1619 under Córdoba in one account and from August 1620 under Spinola "
            "in another. The Cardinal-Infante's army is given as 18,000 raised in Italy, or as 11,700 recruited there "
            "and brought up to 18,000 infantry and 4,000 cavalry by forces joined at Rheinfelden. The Alte Veste "
            "assault is dated 3 September 1632 in accounts of the battle and late August in a narrative of the war; "
            "the second Breitenfeld is dated 2 November 1642 in accounts of the battle and October 1642 in that narrative. "
            "Total civilian and military dead are given as 4.5 to 8 million, and the German population decline as "
            "about 40 per cent, with large regional variation. Whether Lützen was a Swedish victory is still disputed."
        ),
        legend=[
            {"swatch": "#1d4ed8", "label": "Anti-Habsburg march (reconstructed)", "style": "line"},
            {"swatch": "#b91c1c", "label": "Habsburg march (reconstructed)", "style": "line"},
            {"swatch": "#7c3aed", "label": "Campaign area (schematic)", "style": "fill"},
        ],
        sources=[
            {"title": "Thirty Years' War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Thirty_Years'_War", "kind": "web"},
            {"title": "Peace of Westphalia - Wikipedia", "url": "https://en.wikipedia.org/wiki/Peace_of_Westphalia", "kind": "web"},
            {"title": "Battle of Breitenfeld (1631) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Breitenfeld_(1631)", "kind": "web"},
            {"title": "Battle of Lützen (1632) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_L%C3%BCtzen_(1632)", "kind": "web"},
            {"title": "Battle of Nördlingen (1634) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_N%C3%B6rdlingen_(1634)", "kind": "web"},
            {"title": "Sack of Magdeburg - Wikipedia", "url": "https://en.wikipedia.org/wiki/Sack_of_Magdeburg", "kind": "web"},
            {"title": "Swedish intervention in the Thirty Years' War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Swedish_intervention_in_the_Thirty_Years%27_War", "kind": "web"},
            {"title": "Frederick V of the Palatinate - Wikipedia", "url": "https://en.wikipedia.org/wiki/Frederick_V_of_the_Palatinate", "kind": "web"},
            {"title": "Battle of Rain - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Rain", "kind": "web"},
            {"title": "Battle of the Alte Veste - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Alte_Veste", "kind": "web"},
            {"title": "Battle of Breitenfeld (1642) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Breitenfeld_(1642)", "kind": "web"},
            {"title": "Battle of Jankau - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Jankau", "kind": "web"},
            {"title": "Battle of Zusmarshausen - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Zusmarshausen", "kind": "web"},
        ],
        sides=[
            {"id": "habsburg", "name": "Habsburgs, Spain and the Catholic League", "color": "#b91c1c",
             "polity": {"name": "Holy Roman Empire", "wikidata": "Q12548"},
             "commanders": [{"name": "Ferdinand II, Holy Roman Emperor", "wikidata": "Q150599", "role": "Emperor 1619-37"},
                            {"name": "Albrecht von Wallenstein", "wikidata": "Q153545", "role": "Imperial generalissimo; murdered 1634"},
                            {"name": "Johann Tserclaes, Count of Tilly", "wikidata": "Q155534", "role": "Catholic League commander; died 1632"},
                            {"name": "Maximilian I, Elector of Bavaria", "wikidata": "Q57206", "role": "head of the Catholic League"},
                            {"name": "Ferdinand III, Holy Roman Emperor", "wikidata": "Q150575", "role": "Emperor 1637-57"}]},
            {"id": "anti", "name": "Bohemians, Danes, Swedes, France and their German allies", "color": "#1d4ed8",
             "polity": {"name": "Swedish Empire", "wikidata": "Q215443"},
             "commanders": [{"name": "Gustavus Adolphus", "wikidata": "Q52938", "role": "king of Sweden; killed at Lützen, 1632"},
                            {"name": "Christian IV of Denmark", "wikidata": "Q153586", "role": "intervened 1625"},
                            {"name": "Axel Oxenstierna", "wikidata": "Q155127", "role": "Swedish chancellor"},
                            {"name": "Lennart Torstensson", "wikidata": "Q316816", "role": "Swedish field marshal"},
                            {"name": "Louis, Grand Condé", "wikidata": "Q310837", "role": "French victor at Rocroi"},
                            {"name": "Henri de la Tour d'Auvergne, Vicomte de Turenne", "wikidata": "Q303216", "role": "French marshal"}]},
        ],
        units=[
            {"id": "bohemian-army", "side": "anti", "kind": "army", "label": "Bohemian rebel army"},
            {"id": "mansfeld", "side": "anti", "kind": "army", "label": "Mansfeld's mercenaries"},
            {"id": "christian-iv", "side": "anti", "kind": "army", "label": "Christian IV's Danes"},
            {"id": "stralsund-garrison", "side": "anti", "kind": "army", "label": "Stralsund garrison (Leslie's Scots)"},
            {"id": "gustavus", "side": "anti", "kind": "army", "label": "Gustavus Adolphus' army"},
            {"id": "horn-bernard", "side": "anti", "kind": "army", "label": "Horn and Bernard's army"},
            {"id": "baner", "side": "anti", "kind": "army", "label": "Banér's Swedes"},
            {"id": "bernard", "side": "anti", "kind": "army", "label": "Bernard of Saxe-Weimar's army"},
            {"id": "torstensson", "side": "anti", "kind": "army", "label": "Torstensson's Swedes"},
            {"id": "conde", "side": "anti", "kind": "army", "label": "French army under Condé"},
            {"id": "wrangel-turenne", "side": "anti", "kind": "army", "label": "Wrangel and Turenne"},
            {"id": "konigsmarck", "side": "anti", "kind": "army", "label": "Königsmarck's Swedes"},
            {"id": "league-1620", "side": "habsburg", "kind": "army", "label": "Imperial and League army"},
            {"id": "cordoba", "side": "habsburg", "kind": "army", "label": "Spanish army in the Palatinate"},
            {"id": "tilly", "side": "habsburg", "kind": "army", "label": "Tilly's League army"},
            {"id": "wallenstein", "side": "habsburg", "kind": "army", "label": "Wallenstein's army"},
            {"id": "arnim", "side": "habsburg", "kind": "army", "label": "Arnim's besiegers of Stralsund"},
            {"id": "infante", "side": "habsburg", "kind": "army", "label": "Cardinal-Infante's Spanish army"},
            {"id": "imperial-saxon", "side": "habsburg", "kind": "army", "label": "Imperial-Saxon army"},
            {"id": "leopold-1642", "side": "habsburg", "kind": "army", "label": "Leopold Wilhelm's Imperial army"},
            {"id": "flanders-army", "side": "habsburg", "kind": "army", "label": "Spanish Army of Flanders"},
            {"id": "hatzfeldt", "side": "habsburg", "kind": "army", "label": "Hatzfeldt's Imperial army"},
            {"id": "bavarian-army", "side": "habsburg", "kind": "army", "label": "Imperial-Bavarian army"},
        ],
        features=features,
    )
