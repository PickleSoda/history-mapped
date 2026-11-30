"""The Seven Years' War, 1756–1763 — map story builder (schema 3, war).

A world war told theatre by theatre: Europe (Saxony, Bohemia, Silesia, the Rhine
and Hanover, the Baltic), North America, India, the seas, the Caribbean and the
Philippines. Each step keeps to one theatre and hides the units of the others.

Anchors: battle sites from each battle's Wikidata P625 (Lobositz, Prague,
Hastenbeck, Rossbach, Leuthen, Krefeld, Domstadtl, Zorndorf, Kunersdorf, Torgau,
Louisbourg, Fort Duquesne, Fort William Henry, the Plains of Abraham, Wandiwash,
Havana, Manila, Minorca, Quiberon Bay); Plassey from the existing battle-of-plassey
story (the Laksha Bagh grove); towns from `places` (OSM). The Battle of Lagos has
no P625 and is placed conjecturally off Lagos. Facts from the Wikipedia articles
"Seven Years' War", "Battle of Minorca", "Battle of Lagos", "Siege of Louisbourg
(1758)", "Battle of Fort Duquesne", "Fort Duquesne", "Siege of Havana" and "Battle
of Manila (1762)", read through `research`. Marches, sea passages and shaded areas
are reconstructions (`conjectural`).
"""

from pipeline.map_stories.geo import buffer_ring, hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
# Central Europe
BERLIN = (13.39513, 52.51739)
DRESDEN = (13.73814, 51.04933)
PIRNA = (13.94028, 50.96222)           # Pirna P625
LOBOSITZ = (14.03333, 50.51278)        # Battle of Lobositz P625
PRAGUE_B = (14.557, 50.076)            # Battle of Prague (Štěrboholy) P625
KOLIN = (15.20116, 50.02889)
LEIPZIG = (12.37473, 51.34063)
ROSSBACH = (11.89444, 51.26944)        # Battle of Rossbach P625
ERFURT = (11.03, 50.98)
BAUTZEN = (14.4276, 51.18091)
GORLITZ = (14.99102, 51.15632)
LEGNICA = (16.16032, 51.20816)
LEUTHEN = (16.75253, 51.15211)         # Battle of Leuthen P625
BRESLAU = (17.03, 51.11)
NEISSE = (17.33, 50.47)
OLMUTZ = (17.25114, 49.59406)
DOMSTADTL = (17.44333, 49.73833)       # Battle of Domstadtl P625
ZORNDORF = (14.65444, 52.67194)        # Battle of Zorndorf P625
HOCHKIRCH = (14.56896, 51.14901)       # OSM; unlabelled by entity
HASTENBECK = (9.41694, 52.08061)       # Battle of Hastenbeck P625
HANNOVER = (9.73855, 52.37448)
ZEVEN = (9.28, 53.29)                  # Klosterzeven (conjectural retreat point)
EMDEN = (7.20583, 53.36705)
KREFELD = (6.5109, 51.3028)            # Battle of Krefeld P625
KUNERSDORF = (14.61278, 52.35306)      # Battle of Kunersdorf P625
MAXEN = (13.80161, 50.92512)
TORGAU = (12.9146, 51.5733)            # Battle of Torgau P625
FREIBERG = (13.34289, 50.91694)
KOLBERG = (15.57655, 54.17607)
SCHWEIDNITZ = (16.48705, 50.84248)
KONIGSBERG = (20.51058, 54.71013)
MEMEL = (21.13505, 55.71275)
TILSIT = (21.87966, 55.08293)
GUMBINNEN = (22.2, 54.58)              # conjectural, schematic edge of the occupied area
HUBERTUSBURG = (12.9398, 51.2774)      # Treaty of Hubertusburg P625
VIENNA = (16.3738, 48.2082)
PARIS = (2.3522, 48.8566)
LONDON = (-0.1276, 51.5072)
# Mediterranean and Atlantic
GIBRALTAR = (-5.34748, 36.12859)
TOULON = (5.93049, 43.12573)
MAHON = (4.26621, 39.88949)
MINORCA_B = (4.35, 39.89)              # Battle of Minorca P625
LAGOS = (-8.67287, 37.1028)
LAGOS_B = (-8.5, 36.97)                # conjectural: the 19 August fight east of Lagos
BREST = (-4.48511, 48.39123)
QUIBERON_B = (-3.0, 47.51667)          # Battle of Quiberon Bay P625
# North America
MONTREAL = (-73.567, 45.5)
QUEBEC = (-71.20841, 46.81374)
PLAINS = (-71.22, 46.80167)            # Battle of the Plains of Abraham P625
ORLEANS = (-70.94525, 46.93521)
BEAUPORT = (-71.19, 46.86)
LOUISBOURG = (-59.97028, 45.92139)     # Siege of Louisbourg P625
HALIFAX = (-63.58595, 44.64862)
DUQUESNE = (-80.01094, 40.44163)       # Fort Duquesne P625
LIGONIER = (-79.23, 40.25)             # conjectural
OSWEGO = (-76.50689, 43.46568)
FRONTENAC = (-76.47785, 44.23338)
WM_HENRY = (-73.71111, 43.42028)       # Siege of Fort William Henry P625
TICONDEROGA = (-73.39, 43.84)
ST_JEAN = (-73.26, 45.31)
# India
CALCUTTA = (88.363, 22.572)
CHANDERNAGAR = (88.37035, 22.86392)
PLASSEY = (88.245007, 23.784142)       # the Laksha Bagh grove, from the Plassey story
KATWA = (88.13, 23.65)
MURSHIDABAD = (88.27213, 24.1746)
MADRAS = (80.2808, 13.08009)
WANDIWASH = (79.62, 12.5)              # Battle of Wandiwash P625
PONDICHERRY = (79.83064, 11.93406)
# Caribbean and Philippines
BARBADOS = (-59.61842, 13.09778)
HAVANA_B = (-82.37472, 23.09639)       # Siege of Havana P625
MANILA_B = (120.9775, 14.58)           # Battle of Manila P625

# ── campaign lines ──────────────────────────────────────────────────────────
SAX = [BERLIN, (13.45, 52.0), (13.6, 51.5), (13.7, 51.25), DRESDEN]
SAX_B = [DRESDEN, PIRNA, (14.05, 50.72), LOBOSITZ]
BOH = [LOBOSITZ, (14.2, 50.3), (14.4, 50.15), PRAGUE_B]
BOH_K = [PRAGUE_B, (14.9, 50.05), KOLIN]
FR_ROSS = [KOLIN, (14.4, 50.7), DRESDEN, LEIPZIG, ROSSBACH]
FR_LEUTH = [ROSSBACH, LEIPZIG, DRESDEN, BAUTZEN, GORLITZ, LEGNICA, LEUTHEN]
FR_1758 = [LEUTHEN, NEISSE, OLMUTZ, NEISSE, BRESLAU, (15.6, 51.9), ZORNDORF, (14.3, 52.0), (14.4, 51.4), HOCHKIRCH]
RUS_1758 = [KONIGSBERG, (19.4, 54.3), (18.7, 53.6), (16.9, 52.9), ZORNDORF]
FERD_1758 = [EMDEN, (7.35, 52.55), (7.6, 51.95), (6.6, 51.66), KREFELD]
HAN_1757 = [(9.6, 52.15), (9.45, 52.7), ZEVEN]
REITWEIN = (14.58, 52.5)                # Prussian Oder crossing, 10-11 August 1759 (approximate)
FR_1759 = [REITWEIN, (14.64, 52.44), KUNERSDORF]   # over the Oder north of Frankfurt, then south
FR_1760 = [KUNERSDORF, (14.2, 51.8), LEGNICA, (14.6, 51.5), TORGAU]

NAM_OSW = [MONTREAL, (-74.7, 45.0), (-75.7, 44.6), FRONTENAC, (-76.45, 43.75), OSWEGO]
NAM_WH = [MONTREAL, ST_JEAN, (-73.35, 44.8), (-73.4, 44.25), TICONDEROGA, (-73.55, 43.6), WM_HENRY]
NAM_LOUIS = [HALIFAX, (-61.8, 44.3), (-60.5, 45.0), (-59.9, 45.7)]
NAM_QUEBEC = [(-59.9, 45.7), (-59.4, 46.4), (-60.2, 47.5), (-62.0, 48.3), (-64.0, 49.15), (-65.7, 49.5), (-68.0, 48.85),
              (-69.3, 48.25), (-70.2, 47.52), (-70.7, 47.05), (-70.85, 46.92)]
NAM_1760 = [OSWEGO, (-75.5, 44.5), (-74.5, 45.0), MONTREAL]
# conjectural: by boat up the St Lawrence past the city to the Anse-au-Foulon, then up the cliff
QUEBEC_RIVER = [(-71.1, 46.835), (-71.19, 46.811), (-71.215, 46.797), (-71.24, 46.782)]

MED_BYNG = [GIBRALTAR, (-4.7, 36.1), (-2.5, 36.3), (0.5, 38.3), (1.2, 38.3), (2.9, 38.9), (4.0, 39.5), (4.35, 39.55)]
MED_FR = [TOULON, (5.7, 42.9), (5.5, 41.8), (4.9, 40.6), (4.55, 40.0), (4.5, 39.8)]
LA_CLUE = [TOULON, (4.0, 41.5), (1.7, 39.6), (0.9, 39.0), (-0.5, 37.6), (-2.5, 36.3), (-4.5, 35.95), (-5.6, 35.96), (-6.3, 36.05),
           (-7.4, 36.5), LAGOS_B]
BOSCAWEN = [GIBRALTAR, (-5.8, 35.95), (-7.0, 36.3), LAGOS_B]
CONFLANS = [BREST, (-4.9, 48.1), (-4.9, 47.7), (-3.6, 47.2), QUIBERON_B]
HAWKE = [(-5.2, 48.2), (-5.0, 47.5), (-3.9, 47.1), (-3.1, 47.2)]

IND_COOTE = [MADRAS, (80.0, 12.8), WANDIWASH, (79.7, 12.2), PONDICHERRY]
IND_PLASSEY = [CALCUTTA, CHANDERNAGAR, (88.3, 23.3), KATWA, PLASSEY]
IND_SIRAJ = [MURSHIDABAD, (88.26, 24.0), PLASSEY]

MARTINIQUE = (-61.07, 14.6)            # Fort Royal
# Barbados, Martinique, south of Puerto Rico, the Mona Passage, off north-west Saint-Domingue, north of Cuba
HAVANA_FLEET = [BARBADOS, MARTINIQUE, (-63.0, 15.2), (-67.0, 17.3), (-67.65, 18.4), (-68.5, 19.4), (-70.5, 20.2),
                (-73.0, 20.3), (-75.0, 21.2), (-77.5, 22.5), (-80.5, 23.3), (-82.2, 23.3), HAVANA_B]
# east of Ceylon, between Great Nicobar and Sumatra, down the Malacca Strait, through the Singapore Strait
MANILA_FLEET = [MADRAS, (80.9, 10.4), (82.3, 7.8), (88.0, 5.6), (94.0, 6.5), (96.5, 6.1), (98.6, 5.0), (100.2, 3.6),
                (102.0, 2.0), (103.2, 1.25), (103.85, 1.18), (104.4, 1.3), (106.5, 5.0), (112.0, 10.0), (118.0, 14.0),
                (120.6, 14.45), MANILA_B]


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


# ── regions (schematic hulls around places the sources name) ────────────────
SAXONY_OCC = _hull(DRESDEN, PIRNA, LEIPZIG, (12.91891, 50.83235), TORGAU, km=20)
EAST_PRUSSIA = _hull(KONIGSBERG, MEMEL, TILSIT, GUMBINNEN, (20.0, 54.1), km=25)
BENGAL_CO = _hull(CALCUTTA, CHANDERNAGAR, PLASSEY, MURSHIDABAD, km=25)
NF_FRENCH = merge_rings(_hull(MONTREAL, QUEBEC, km=45), buffer_ring(LOUISBOURG, 30), buffer_ring(DUQUESNE, 30),
                        _hull(FRONTENAC, TICONDEROGA, OSWEGO, km=30))
NF_BRITISH = merge_rings(_hull(MONTREAL, QUEBEC, km=45), buffer_ring(LOUISBOURG, 30), buffer_ring(DUQUESNE, 30),
                         _hull(FRONTENAC, TICONDEROGA, OSWEGO, km=30))

POL = {
    "gb": ("Kingdom of Great Britain", "Q161885"),
    "prussia": ("Kingdom of Prussia", "Q27306"),
    "france": ("Kingdom of France", "Q70972"),
    "austria": ("Habsburg monarchy", "Q153136"),
    "russia": ("Russian Empire", "Q34266"),
    "spain": ("Kingdom of Spain", "Q3399982"),
    "newfrance": ("New France", "Q170604"),
    "bengal": ("Bengal Subah", "Q4083684"),
    "portugal": ("Kingdom of Portugal", "Q45670"),
    "hanover": ("Electorate of Hanover", "Q706018"),
    "eic": ("East India Company", "Q83164"),
}


def polities(*keys: str, roles: dict | None = None) -> list[dict]:
    roles = roles or {}
    return [ent(*POL[k], role=roles.get(k), show=True) for k in keys]


CHRONICLE = "seven-years-war-1756-1763-c-1755-1764-ce"
CHRONICLE_ENTRIES = {
    "diplomatic-revolution": 3,
    "minorca": 5,
    "saxony": 8,
    "north-america-1756": 21,
    "bohemia": 17,
    "rossbach-leuthen": 24,
    "europe-1758": 32,
    "louisbourg": 30,
    "quebec": 45,
    "naval-1759": 43,
    "kunersdorf-torgau": 42,
    "carnatic": 48,
    "prussia-1761": 62,
    "havana": 66,
    "manila": 69,
    "peace": 72,
}


def build() -> dict:
    st = Story()
    live: set[str] = set()

    def focus(*uids: str) -> None:
        """Take every placed unit that is not in this step's theatre off the map."""
        for u in sorted(live - set(uids)):
            st.hide(u)
            live.discard(u)

    def put(uid: str, conj: bool = False, **kw) -> None:  # noqa: ANN003
        live.add(uid)
        st.put(uid, **kw)
        if conj and "move" in kw:
            st.s["moves"][-1]["conjectural"] = True

    # 1 ── 1756, the Diplomatic Revolution
    st.step("diplomatic-revolution", "The Diplomatic Revolution", "January–May 1756", """
        The Treaty of Aix-la-Chapelle of 1748 satisfied nobody. Maria Theresa wanted Silesia back from
        Frederick II of Prussia and prepared for war; in April 1756 Austria and Russia agreed in secret
        to restore Silesia and Glatz to the Habsburgs and to give East Prussia to Russia. Britain, which
        had fought beside Austria and feared for Hanover, turned to Prussia, while France, long the
        enemy of the Habsburgs, drew close to Vienna. Fighting over the Ohio Country had been going on
        since 1754, and Britain declared war on France on 17 May 1756.""",
        date=when(1756, 1, end=(1756, 5, 17)), camera={"center": [10.0, 49.5], "zoom": 4.3},
        entities=polities("gb", "prussia", "france", "austria", "russia",
                          roles={"gb": "allied with Prussia; declared war 17 May", "prussia": "Frederick II, holder of Silesia",
                                 "austria": "bent on recovering Silesia", "france": "turned from Prussia to Austria",
                                 "russia": "secret pact with Austria, April 1756"})
        + [ent("Diplomatic Revolution", "Q7934777", role="the reversal of alliances"),
           ent("Frederick II of Prussia", "Q33550", role="king of Prussia"),
           ent("Maria Theresa", "Q131706", role="ruler of the Habsburg lands")])
    for fid in ("london", "paris", "vienna", "berlin"):
        st.state(fid, active=True)
    focus()

    # 2 ── 1756, Minorca
    st.step("minorca", "Minorca and the Mediterranean", "April–June 1756", """
        The war opened at sea. A large French force gathered at Toulon and attacked Minorca, held by
        Britain since 1708. Admiral John Byng sailed from Gibraltar to relieve the garrison holding out in
        St Philip's Castle at Port Mahon, and the fleets met off the island on 20 May. The battle was a
        French strategic victory: Byng drew off to Gibraltar, and the island fell on 28 June. Byng was
        court-martialled for failing to do his utmost and, despite pleas for clemency, shot on 14 March
        1757.""",
        date=when(1756, 4, end=(1756, 6, 28)), camera={"center": [0.3, 40.3], "zoom": 5.1},
        entities=polities("gb", "france", roles={"gb": "lost Minorca", "france": "took the island"})
        + [ent("Battle of Minorca", "Q1196554", role="20 May 1756"), ent("John Byng", "Q130261", role="admiral, executed 1757")])
    focus("byng", "fr-toulon")
    for fid in ("gibraltar", "toulon", "mahon"):
        st.state(fid, active=True)
    st.state("minorca-battle", active=True, state="contested")
    st.state("byng-route", active=True, line=_sea(MED_BYNG))
    st.state("toulon-route", active=True, line=_sea(MED_FR))
    put("byng", start=GIBRALTAR, move="sail", via=MED_BYNG[1:-1], at=offset(MINORCA_B, east=-3_000, north=-38_000), conj=True,
        mlabel="from Gibraltar")
    put("fr-toulon", start=TOULON, move="sail", via=MED_FR[1:-1], at=offset(MINORCA_B, east=18_000, north=-8_000), conj=True,
        mlabel="from Toulon")
    st.state("mahon", state="captured", by="coalition")

    # 3 ── 1756, Saxony
    st.step("saxony", "Frederick strikes Saxony", "August–October 1756", """
        Expecting an Austro-French attack on Silesia, Frederick struck first. On 29 August he crossed into
        Saxony, a state allied to Austria, with three columns, and took Dresden almost unopposed. The
        Saxon army withdrew to the fortress at Pirna. On 1 October he met an Austrian army under Browne at
        Lobositz, blundered and left the field, yet the Prussians held it and he called it a victory. The
        Saxons at Pirna surrendered that month and were forced into the Prussian army. The seizure of
        neutral-seeming Saxony outraged Europe and hardened the coalition against him.""",
        date=when(1756, 8, end=(1756, 10)), camera={"center": [13.8, 51.5], "zoom": 6.2},
        entities=polities("prussia", "austria", roles={"prussia": "invaded Saxony, 29 August", "austria": "Browne's army at Lobositz"})
        + [ent("Battle of Lobositz", "Q694478", role="1 October 1756"), ent("Dresden", "Q1731", role="occupied"),
           ent("Frederick II of Prussia", "Q33550", role="led the central column")])
    focus("frederick", "browne", "saxons")
    st.state("dresden", active=True)
    st.state("pirna", active=True)
    st.state("lobositz", active=True, state="contested")
    st.state("saxon-route", active=True, line=_line(SAX, SAX_B))
    st.state("saxony-occupied", active=True)
    put("frederick", start=(13.1, 52.4), move="march", via=SAX[1:] + SAX_B[1:-1], conj=True,
        at=offset(LOBOSITZ, east=-4_000, north=8_000), mlabel="three columns into Saxony")
    put("browne", at=offset(LOBOSITZ, east=6_000, north=-6_000), state="ready")
    put("saxons", at=offset(PIRNA, east=2_000, north=-2_000), state="captured", by="alliance")
    st.note(offset(PIRNA, east=14_000, north=6_000), "Saxon army surrenders at Pirna", "capture")

    # 4 ── 1756–57, North America
    st.step("north-america-1756", "Oswego and Fort William Henry", "August 1756 – August 1757", """
        In North America the French held the initiative. Under the Marquis de Montcalm they took Fort
        Oswego on Lake Ontario in August 1756, and in August 1757 besieged Fort William Henry at the
        southern end of Lake George. Its garrison surrendered, but the French-allied warriors broke the terms of capitulation
        and attacked the column marching out, killing many and taking captives. French naval deployments
        in 1757 also saved Louisbourg, the fortress that guarded the sea road to Quebec. In these years
        the Six Nations stood with the British, and the Algonquin, Abenaki and Huron with the French.""",
        date=when(1756, 8, end=(1757, 8, 9)), camera={"center": [-74.6, 44.4], "zoom": 6.0},
        entities=polities("france", "gb", "newfrance", roles={"newfrance": "Canada under Montcalm", "gb": "lost Oswego and Fort William Henry"})
        + [ent("Siege of Fort William Henry", "Q2080325", role="3-9 August 1757"),
           ent("Louis-Joseph de Montcalm", "Q453589", role="French commander in Canada")])
    focus("montcalm")
    for fid in ("montreal", "oswego", "wm-henry", "new-france-french"):
        st.state(fid, active=True)
    st.state("oswego", state="captured", by="coalition")
    st.state("wm-henry", state="captured", by="coalition")
    st.state("oswego-route", active=True, line=_line(NAM_OSW))
    st.state("wm-route", active=True, line=_line(NAM_WH))
    put("montcalm", at=offset(MONTREAL, east=0, north=-2_000))
    put("montcalm", move="march", via=NAM_WH[1:-1], at=offset(WM_HENRY, east=5_000, north=-3_000), mlabel="to Lake George", conj=True)
    st.note(offset(OSWEGO, east=0, north=-25_000), "Oswego taken in 1756", "capture")

    # 5 ── 1757, Plassey
    st.step("plassey", "Plassey and Bengal", "1757", """
        The war reached India through Bengal. Siraj ud-Daulah, Nawab of Bengal and a French ally, had
        taken Calcutta from the British; Robert Clive recaptured it and, in the same year, seized the French
        settlement of Chandernagar. He then marched up the Hooghly, also called the Bhagirathi, with about
        3,000 men and on 23 June faced the Nawab's far larger host at Plassey. A conspiracy of the Nawab's
        own commanders decided the day, and Siraj ud-Daulah was ousted. Mir Jafar, his commander-in-chief,
        became Nawab, and the Company gained great wealth and influence over him.""",
        date=when(1757, end=(1757, 6, 23)), camera={"center": [88.4, 23.4], "zoom": 7.0},
        entities=polities("bengal", "eic", "france", roles={"bengal": "Siraj ud-Daulah, ousted", "eic": "Clive's army"})
        + [ent("Battle of Plassey", "Q203233", role="23 June 1757"), ent("Robert Clive", "Q162296", role="British commander"),
           ent("Siraj ud-Daulah", "Q1998495", role="Nawab of Bengal"), ent("Calcutta", "Q1348", role="recaptured by Clive")])
    focus("clive", "siraj")
    for fid in ("calcutta", "chandernagar", "murshidabad"):
        st.state(fid, active=True)
    st.state("calcutta", state="captured", by="alliance")
    st.state("chandernagar", state="captured", by="alliance")
    st.state("plassey", active=True, state="contested")
    st.state("plassey-route", active=True, line=_line(IND_PLASSEY))
    st.state("bengal-company", active=True)
    put("clive", start=CALCUTTA, move="march", via=IND_PLASSEY[1:-1], at=offset(PLASSEY, east=-4_000, north=-1_500), conj=True,
        mlabel="up the Hooghly")
    put("siraj", start=MURSHIDABAD, move="march", via=IND_SIRAJ[1:-1], at=offset(PLASSEY, east=5_000, north=3_000), conj=True,
        mlabel="the Nawab's host")

    # 6 ── 1757, Bohemia
    st.step("bohemia", "Prague and Kolín", "April–June 1757", """
        On 18 April 1757 Frederick marched into Bohemia to seek a decisive battle. He won the bloody
        Battle of Prague on 6 May and shut the Austrians inside the city, but Leopold von Daun gathered
        about 30,000 men and moved to relieve it. Frederick, too weak to besiege and screen at once, had
        to attack Daun's prepared position at Kolín, and met the first sharp defeat of his career. His losses
        forced him to lift the siege and withdraw from Bohemia altogether.""",
        date=when(1757, 4, end=(1757, 6)), camera={"center": [14.5, 50.6], "zoom": 6.8},
        entities=polities("prussia", "austria", roles={"prussia": "invaded Bohemia", "austria": "Daun's relief army"})
        + [ent("Battle of Prague", "Q223622", role="6 May 1757"), ent("Prague", "Q1085", role="besieged"),
           ent("Leopold Joseph von Daun", "Q93365", role="Austrian commander at Kolín")])
    focus("frederick", "daun")
    st.state("prague", active=True)
    st.state("prague-battle", active=True, state="contested")
    st.state("kolin", active=True, state="contested")
    st.state("bohemia-route", active=True, line=_line(SAX_B, BOH, BOH_K))
    put("frederick", start=LOBOSITZ, move="march", via=BOH[1:] + BOH_K[1:-1], at=offset(KOLIN, east=-12_000, north=2_000), conj=True,
        mlabel="Prague, then Kolín")
    put("daun", start=(16.2, 49.8), move="advance", via=[(15.7, 49.9)], at=offset(KOLIN, east=6_000, north=-4_000), conj=True,
        mlabel="to relieve Prague")
    st.note(offset(KOLIN, east=0, north=-22_000), "Frederick's first defeat; Bohemia abandoned", "event")

    # 7 ── 1757, Rossbach, Hastenbeck and Leuthen
    st.step("rossbach-leuthen", "Hastenbeck, Rossbach and Leuthen", "July–December 1757", """
        The summer brought disaster. A French army beat the Hanoverian army under the Duke of Cumberland at
        Hastenbeck on 26 July and forced it to surrender at Klosterzeven; Russia took Memel and
        Sweden invaded Pomerania. Then Frederick turned the war around. On 5 November at Rossbach he
        broke a French and Imperial army under Soubise at far smaller cost to his own, and
        on 5 December at Leuthen he routed a much larger Austrian army, which he always called his
        greatest victory. Austria still refused to treat.""",
        date=when(1757, 7, end=(1757, 12, 5)), camera={"center": [13.0, 51.9], "zoom": 5.8},
        entities=polities("prussia", "france", "austria", "hanover",
                          roles={"prussia": "Rossbach and Leuthen", "hanover": "overrun after Hastenbeck"})
        + [ent("Battle of Hastenbeck", "Q677959", role="26 July 1757"), ent("Battle of Rossbach", "Q573972", role="5 November 1757"),
           ent("Battle of Leuthen", "Q313435", role="5 December 1757"), ent("Charles, Prince of Soubise", "Q658916", role="Franco-Imperial commander")])
    focus("frederick", "hanover-army", "french-west", "soubise")
    for fid in ("hastenbeck", "rossbach", "leuthen"):
        st.state(fid, active=True, state="contested")
    st.state("bohemia-route", active=False)
    st.state("bohemia-route", active=False)
    st.state("leuthen-route", active=True, line=_line(FR_ROSS, FR_LEUTH))
    put("french-west", start=(8.6, 51.8), move="advance", via=[(9.0, 51.9)], at=offset(HASTENBECK, east=-8_000, north=-3_000), conj=True)
    put("hanover-army", at=offset(HASTENBECK, east=6_000, north=2_000), state="ready")
    put("hanover-army", move="retreat", via=HAN_1757[1:-1], at=offset(ZEVEN, east=0, north=-6_000), conj=True, mlabel="to Klosterzeven")
    put("soubise", start=ERFURT, move="advance", via=[(11.4, 51.1)], at=offset(ROSSBACH, east=-6_000, north=-3_000), conj=True, state="routed")
    put("frederick", move="march", via=FR_ROSS[1:] + FR_LEUTH[1:-1], at=offset(LEUTHEN, east=-6_000, north=0), conj=True,
        mlabel="Rossbach, then to Silesia")
    st.note(offset(ROSSBACH, east=0, north=-30_000), "Soubise's army scatters at Rossbach", "clash")

    # 8 ── 1758, Europe
    st.step("europe-1758", "Olmütz, Krefeld, Zorndorf and Hochkirch", "January–October 1758", """
        In 1758 Frederick tried Moravia and laid siege to Olmütz, but an Austrian victory at Domstadtl on
        30 June destroyed his supply convoy, and he gave up his last great invasion of Austria. Russian
        troops had overrun East Prussia in January; on 25 August he fought Fermor's army at Zorndorf.
        The Russians withdrew and Frederick claimed victory, but the American historian Daniel Marston
        calls the battle a draw, with both sides too exhausted to fight on. In the west Ferdinand of Brunswick drove the French from
        Hanover and beat them at Krefeld. On 14 October Daun's Austrians surprised Frederick at Hochkirch and took
        much of his artillery, but made little of it.""",
        date=when(1758, 1, end=(1758, 10, 14)), camera={"center": [13.8, 52.1], "zoom": 5.3},
        entities=polities("prussia", "austria", "russia", "france", "hanover",
                          roles={"russia": "held East Prussia from January", "hanover": "Ferdinand of Brunswick's army"})
        + [ent("Battle of Domstadtl", "Q331725", role="30 June 1758"), ent("Battle of Zorndorf", "Q663405", role="25 August 1758"),
           ent("Battle of Krefeld", "Q663450", role="23 June 1758"), ent("Duke Ferdinand of Brunswick-Wolfenbüttel", "Q215480", role="allied commander in the west")])
    focus("frederick", "daun", "russians", "ferdinand")
    for fid in ("olmutz", "domstadtl", "zorndorf", "krefeld", "hochkirch"):
        st.state(fid, active=True)
    st.state("domstadtl", state="contested")
    st.state("zorndorf", state="contested")
    st.state("krefeld", state="contested")
    st.state("east-prussia-russian", active=True)
    st.state("leuthen-route", active=False)
    st.state("frederick-1758", active=True, line=_line(FR_1758))
    st.state("russian-1758", active=True, line=_line(RUS_1758))
    st.state("ferdinand-1758", active=True, line=_line(FERD_1758))
    put("frederick", move="march", via=FR_1758[1:-1], at=offset(HOCHKIRCH, east=-6_000, north=-2_000), conj=True,
        mlabel="Olmütz, Zorndorf, Hochkirch")
    put("russians", start=KONIGSBERG, move="march", via=RUS_1758[1:-1], at=offset(ZORNDORF, east=14_000, north=-3_000), conj=True,
        mlabel="Fermor from East Prussia")
    put("daun", start=(15.0, 50.3), move="advance", via=[(14.8, 50.7)], at=offset(HOCHKIRCH, east=8_000, north=-5_000), conj=True)
    put("ferdinand", start=EMDEN, move="march", via=FERD_1758[1:-1], at=offset(KREFELD, east=0, north=-6_000), conj=True,
        mlabel="Emden to the Rhine")

    # 9 ── 1758, Louisbourg and Fort Duquesne
    st.step("louisbourg", "Louisbourg and the Ohio", "June–November 1758", """
        Pitt put the war overseas first. In late May a fleet under Boscawen left Halifax carrying an army
        under Amherst, and on 8 June Wolfe's division forced a landing near Louisbourg, the gate of the
        St Lawrence. The fortress fell on 26 July, and the French ships in its harbour were burned or
        taken. Fort Frontenac also fell to the British. On the Ohio a British probe was beaten off near Fort
        Duquesne on 14 September, but the French could not hold the fort against the main army and burned
        it on 24 November. The successes were dampened by an embarrassing defeat at Carillon (Ticonderoga), where 4,000 French
        troops repulsed 16,000 British.""",
        date=when(1758, 6, end=(1758, 11, 24)), camera={"center": [-69.5, 43.2], "zoom": 4.8},
        entities=polities("gb", "newfrance", roles={"gb": "Pitt's offensive", "newfrance": "lost Louisbourg and Fort Duquesne"})
        + [ent("Siege of Louisbourg", "Q3050672", role="8 June - 26 July 1758"), ent("Battle of Fort Duquesne", "Q2391801", role="the assault of 14 September"),
           ent("Jeffery Amherst", "Q335063", role="commanded the landing army"), ent("Edward Boscawen", "Q695276", role="commanded the fleet"),
           ent("James Wolfe", "Q379812", role="led the first landing")])
    focus("boscawen-1758", "forbes")
    for fid in ("louisbourg", "duquesne", "halifax", "frontenac", "ticonderoga"):
        st.state(fid, active=True)
    st.state("louisbourg", state="captured", by="alliance")
    st.state("duquesne", state="destroyed")
    st.state("louisbourg-route", active=True, line=_sea(NAM_LOUIS))
    st.state("oswego-route", active=False)
    st.state("wm-route", active=False)
    st.state("new-france-french", active=True, area=NF_FRENCH)
    put("boscawen-1758", start=HALIFAX, move="sail", via=NAM_LOUIS[1:-1], at=offset(LOUISBOURG, east=-4_000, north=-9_000), conj=True,
        mlabel="Halifax to Gabarus Bay")
    put("forbes", start=(-78.0, 40.2), move="advance", via=[LIGONIER], at=offset(DUQUESNE, east=7_000, north=-2_000), conj=True,
        mlabel="the main British army")
    st.note(offset(FRONTENAC, east=0, north=18_000), "Fort Frontenac falls", "capture")
    st.note(offset(TICONDEROGA, east=18_000, north=-8_000), "Carillon: 16,000 British repulsed", "clash")

    # 10 ── 1759–60, Quebec and Montreal
    st.step("quebec", "Quebec and Montreal", "June 1759 – September 1760", """
        In 1759 every British campaign against New France succeeded. Niagara and Carillon fell in July. From
        June Wolfe's army camped on the Île d'Orléans below Quebec and besieged it for three months, and on
        13 September he led 5,000 men up a goat path onto the Plains of Abraham. Montcalm attacked at
        once and was broken by the British volleys; both generals were mortally wounded. Lévis won
        at Sainte-Foy in 1760 but could not retake the city, and after a two-month campaign by overwhelming
        forces Montreal surrendered on 8 September 1760.""",
        date=when(1759, 6, end=(1760, 9, 8)), camera={"center": [-66.8, 47.0], "zoom": 5.3},
        entities=polities("gb", "newfrance", roles={"gb": "took Canada", "newfrance": "fell with Montreal, 1760"})
        + [ent("Battle of the Plains of Abraham", "Q311726", role="13 September 1759"), ent("James Wolfe", "Q379812", role="killed on the field"),
           ent("Louis-Joseph de Montcalm", "Q453589", role="died of his wounds"), ent("Quebec", "Q2145", role="taken 1759"),
           ent("Montreal", "Q340", role="surrendered 8 September 1760")])
    focus("saunders", "wolfe", "montcalm", "amherst-1760")
    for fid in ("quebec", "plains", "montreal"):
        st.state(fid, active=True)
    st.state("plains", state="contested")
    st.state("louisbourg-route", line=_sea(NAM_LOUIS, NAM_QUEBEC))
    st.state("quebec", state="captured", by="alliance")
    st.state("montreal", state="captured", by="alliance")
    st.state("new-france-french", active=False)
    st.state("new-france-british", active=True)
    put("saunders", start=NAM_QUEBEC[0], move="sail", via=NAM_QUEBEC[1:-1], at=offset(ORLEANS, east=2_000, north=-3_500), conj=True,
        mlabel="Louisbourg to the St Lawrence")
    put("wolfe", start=ORLEANS, move="landing", via=QUEBEC_RIVER, at=offset(PLAINS, east=-1_500, north=-500), conj=True,
        state="engaged", mlabel="up the goat path")
    put("montcalm", start=BEAUPORT, move="attack", at=offset(PLAINS, east=1_500, north=500), conj=True, state="routed")
    put("amherst-1760", start=OSWEGO, move="advance", via=NAM_1760[1:-1], at=offset(MONTREAL, east=-8_000, north=-3_000), conj=True,
        mlabel="Amherst from Lake Ontario, 1760")
    st.note(offset(PLAINS, east=-25_000, north=12_000), "Wolfe and Montcalm both die", "death")

    # 11 ── 1759, the naval war
    st.step("naval-1759", "Lagos and Quiberon Bay", "August–November 1759", """
        France meant to invade Britain in 1759, gathering troops near the Loire and joining its Brest
        and Toulon fleets. On 17 August La Clue's Mediterranean fleet slipped through the Strait of
        Gibraltar, but Boscawen, refitting at Gibraltar, came out after it. In the dark half the French ships
        failed to follow La Clue's change of course and went on to Cádiz. Boscawen caught the rest on 18 August and took one; two
        escaped in the night, and on 19 August off Lagos he captured two more and destroyed the last two.
        On 20 November Hawke caught Conflans' 21 ships of the line near Quiberon Bay in a gale, and sank,
        captured or drove aground much of the French fleet. The invasion was never launched.""",
        date=when(1759, 8, end=(1759, 11, 21)), camera={"center": [-1.8, 42.4], "zoom": 4.4},
        entities=polities("gb", "france", roles={"gb": "mastery of the seas", "france": "invasion plans ended"})
        + [ent("Battle of Lagos", "Q464226", role="18-19 August 1759"), ent("Battle of Quiberon Bay", "Q450318", role="20-21 November 1759"),
           ent("Edward Boscawen", "Q695276", role="victor at Lagos"), ent("Edward Hawke", "Q333560", role="victor at Quiberon Bay")])
    focus("la-clue", "boscawen", "conflans", "hawke")
    for fid in ("toulon", "gibraltar", "lagos-port", "brest", "quiberon"):
        st.state(fid, active=True)
    st.state("lagos-battle", active=True, state="contested")
    st.state("quiberon", state="contested")
    st.state("byng-route", active=False)
    st.state("toulon-route", active=False)
    st.state("laclue-route", active=True, line=_sea(LA_CLUE))
    st.state("conflans-route", active=True, line=_sea(CONFLANS))
    put("la-clue", start=TOULON, move="sail", via=LA_CLUE[1:-1], at=offset(LAGOS_B, east=3_000, north=-3_000), conj=True, state="destroyed",
        mlabel="through the Strait")
    put("boscawen", start=GIBRALTAR, move="pursuit", via=BOSCAWEN[1:-1], at=offset(LAGOS_B, east=-5_000, north=3_000), conj=True)
    put("hawke", start=(-5.2, 48.2), move="blockade", via=HAWKE[1:-1], at=offset(QUIBERON_B, east=3_000, north=-14_000), conj=True)
    put("conflans", start=BREST, move="sail", via=CONFLANS[1:-1], at=offset(QUIBERON_B, east=-2_000, north=-2_000), conj=True,
        state="aground", mlabel="from Brest")

    # 12 ── 1759–60, Kunersdorf to Torgau
    st.step("kunersdorf-torgau", "Kunersdorf, Berlin and Torgau", "August 1759 – November 1760", """
        Prussia suffered its worst blows in 1759. At Kunersdorf on 12 August, Frederick lost half his army
        to the Russians and Austrians, his worst defeat, and thoughts of abdication crossed his mind; the Russians withdrew
        for want of supplies. Daun forced a whole Prussian corps of 13,000 to surrender at Maxen. In 1760
        Frederick won at Liegnitz, though outnumbered three to one; in October Russians and Austrians briefly
        occupied Berlin. On 3 November he beat Daun at Torgau at heavy cost. In the west Ferdinand's allies
        beat the French at Minden and Warburg.""",
        date=when(1759, 8, end=(1760, 11, 3)), camera={"center": [14.3, 51.9], "zoom": 6.0},
        entities=polities("prussia", "russia", "austria", roles={"prussia": "survived Kunersdorf", "russia": "Saltykov at Kunersdorf",
                                                                 "austria": "Maxen, Landeshut, Torgau"})
        + [ent("Battle of Kunersdorf", "Q170400", role="12 August 1759"), ent("Battle of Torgau", "Q688802", role="3 November 1760"),
           ent("Pyotr Saltykov", "Q663376", role="Russian commander"), ent("Berlin", "Q64", role="briefly occupied, October 1760"),
           ent("Battle of Minden", "Q683044", role="1 August 1759, in the west")])
    focus("frederick", "russians", "daun")
    for fid in ("kunersdorf", "torgau", "maxen", "legnica"):
        st.state(fid, active=True)
    st.state("kunersdorf", state="contested")
    st.state("torgau", state="contested")
    st.state("frederick-1758", active=False)
    st.state("russian-1758", active=False)
    st.state("ferdinand-1758", active=False)
    st.state("frederick-1759", active=True, line=_line(FR_1759, FR_1760))
    put("frederick", start=REITWEIN, move="march", via=FR_1759[1:] + FR_1760[1:-1], conj=True,
        at=offset(TORGAU, east=-4_000, north=-3_000), mlabel="Kunersdorf, Liegnitz, Torgau")
    put("russians", start=(17.5, 52.3), move="advance", via=[(16.2, 52.3)], at=offset(KUNERSDORF, east=5_000, north=0), conj=True)
    put("daun", start=(14.2, 51.0), move="march", via=[MAXEN, (13.2, 51.2)], at=offset(TORGAU, east=3_000, north=-5_000), conj=True,
        mlabel="Maxen, then Torgau")
    st.state("berlin", state="captured", by="coalition")
    st.note(offset(BERLIN, east=0, north=-24_000), "Berlin held briefly, October 1760", "event")

    # 13 ── 1760–61, India
    st.step("carnatic", "Wandiwash and Pondicherry", "January 1760 – 1761", """
        In the south the French and British companies fought on. The French had taken Cuddalore, but
        their siege of Madras failed. On 22 January 1760 Eyre Coote decisively beat the Comte de Lally at
        Wandiwash and overran the Northern Circars, and Pondicherry, the French capital in India, fell to the
        British in 1761, with the smaller posts of Karikal and Mahé. French power in India was effectively
        ended, though the Treaty of Paris later returned the trading ports on condition that their fortifications be razed.""",
        date=when(1760, 1, end=(1761,)), camera={"center": [79.95, 12.45], "zoom": 7.4},
        entities=polities("gb", "france", "eic", roles={"eic": "Coote's army", "france": "Lally's army"})
        + [ent("Battle of Wandiwash", "Q658845", role="22 January 1760"),
           ent("Thomas Arthur de Lally", "Q1374634", role="French commander in India")])
    focus("coote", "lally")
    for fid in ("madras", "wandiwash", "pondicherry"):
        st.state(fid, active=True)
    st.state("wandiwash", state="contested")
    st.state("plassey-route", active=False)
    st.state("carnatic-route", active=True, line=_line(IND_COOTE))
    put("coote", start=MADRAS, move="march", via=IND_COOTE[1:-1], at=offset(PONDICHERRY, east=-6_000, north=6_000), conj=True,
        mlabel="Madras to Pondicherry")
    put("lally", start=PONDICHERRY, move="advance", via=[(79.7, 12.2)], at=offset(WANDIWASH, east=3_000, north=-3_000), conj=True, state="routed",
        mlabel="Lally's army")
    st.state("pondicherry", state="captured", by="alliance")

    # 14 ── 1761–62, Prussia on the brink
    st.step("prussia-1761", "Kolberg, Schweidnitz and Russia's about-face", "1761 – October 1762", """
        Prussia began 1761 with just 100,000 available troops, many of them new recruits. At year's end the Russians stormed Kolberg,
        Prussia's last Baltic port, and the Austrians took Schweidnitz. Britain threatened to cut its subsidies,
        and Frederick's army had shrunk to some 60,000. Then on 5 January 1762 Empress Elizabeth died.
        Peter III ended the Russian occupation of East Prussia and Pomerania and lent Frederick a corps.
        Frederick recovered Schweidnitz and most of Silesia, and his brother Henry won at Freiberg on 29 October 1762.""",
        date=when(1761, end=(1762, 10, 29)), camera={"center": [16.2, 52.6], "zoom": 5.6},
        entities=polities("prussia", "russia", "austria", roles={"russia": "Peter III reversed course, 1762",
                                                                 "austria": "took Schweidnitz, lost Silesia again"})
        )
    focus("frederick", "austrians")
    for fid in ("kolberg", "schweidnitz", "freiberg", "konigsberg"):
        st.state(fid, active=True)
    st.state("kolberg", state="captured", by="coalition")
    st.state("schweidnitz", state="captured", by="coalition")
    st.state("berlin", state=None)                  # the October 1760 occupation was brief
    st.state("frederick-1759", active=False)
    st.state("east-prussia-russian", active=False)
    st.state("saxony-occupied", active=True)
    put("russians", start=(18.0, 54.0), move="advance", via=[(16.8, 54.1)], at=offset(KOLBERG, east=3_000, north=-3_000), conj=True,
        mlabel="Kolberg stormed")
    put("frederick", move="march", via=[(14.5, 51.5), (15.8, 51.2)], at=offset(SCHWEIDNITZ, east=-8_000, north=6_000), conj=True,
        mlabel="Bunzelwitz camp, then Silesia")
    put("austrians", at=offset(SCHWEIDNITZ, east=4_000, north=-3_000))
    st.note(offset(KONIGSBERG, east=0, north=-24_000), "Russians leave East Prussia, 1762", "event")

    # 15 ── 1762, Havana
    st.step("havana", "Spain enters: Havana", "January–August 1762", """
        Spain, allied with France by the Family Compact, joined the war in January 1762; Britain had
        declared war on it on the 4th. Spain invaded Portugal but was stopped on the heights before Abrantes
        and driven back. A British expeditionary force sailed on 5 March, reached Barbados on 20 April
        and was reinforced at Martinique and off Saint-Domingue; it eventually numbered 42 warships and
        31,000 troops and sailors. It arrived off Havana on 6 June, took the hill above Morro Castle and
        bombarded the fortress; after Morro fell, the city surrendered on 13 August as fever thinned the
        besiegers.""",
        date=when(1762, 1, end=(1762, 8, 13)), camera={"center": [-71.0, 18.3], "zoom": 4.6},
        entities=polities("gb", "spain", "portugal", roles={"spain": "joined France, January 1762", "portugal": "invaded by Spain"})
        + [ent("Siege of Havana", "Q562277", role="6 June - 13 August 1762"), ent("Charles III of Spain", "Q36234", role="entered the war")])
    focus("havana-fleet")
    for fid in ("barbados", "havana"):
        st.state(fid, active=True)
    st.state("havana", state="captured", by="alliance")
    st.state("havana-route", active=True, line=_sea(HAVANA_FLEET))
    st.state("carnatic-route", active=False)
    put("havana-fleet", start=BARBADOS, move="sail", via=HAVANA_FLEET[1:-1], at=offset(HAVANA_B, east=-6_000, north=-3_000), conj=True,
        mlabel="42 warships, 31,000 men")
    st.note(offset(HAVANA_B, east=-4_000, north=40_000), "Morro Castle falls; Havana surrenders", "capture")

    # 16 ── 1762, Manila
    st.step("manila", "Manila", "July–October 1762", """
        A second blow fell on the Spanish empire in the Pacific. A British invasion fleet sailed
        from India on 21 July and 1 August under Commodore Tiddeman and Vice-Admiral Cornish, carrying 6,839
        regulars, sailors and marines under Brigadier-General Draper. Twelve ships anchored in Manila
        Bay on 23 September, the landing came south of the city, and Fort Polverina fell on 25 September. Manila's
        defences proved unfinished, and the city was taken by 6 October, beginning an occupation that lasted eighteen months.""",
        date=when(1762, 7, end=(1762, 10, 6)), camera={"center": [101.0, 9.0], "zoom": 3.8},
        entities=polities("gb", "spain", roles={"gb": "occupied Manila", "spain": "lost Manila"})
        + [ent("Battle of Manila", "Q2617813", role="24 September - 6 October 1762"), ent("Manila", "Q1461", role="captured")])
    focus("manila-fleet")
    st.state("manila", active=True, state="captured", by="alliance")
    st.state("madras", active=True)
    st.state("manila-route", active=True, line=_sea(MANILA_FLEET))
    st.state("havana-route", active=False)
    put("manila-fleet", start=MADRAS, move="sail", via=MANILA_FLEET[1:-1], at=offset(MANILA_B, east=-4_000, north=-3_000), conj=True,
        mlabel="from India, July-August")

    # 17 ── 1762–63, the peaces
    st.step("peace", "Hubertusburg and Paris", "November 1762 – February 1763", """
        With Prussia and Austria nearly out of money and Britain's subsidies to Frederick stopped, the
        powers made peace. France evacuated Prussia's Rhineland, and Russia had
        withdrawn. On 10 February 1763 the Treaty of Paris ended the war between Britain, France, Spain and
        Portugal: France ceded Canada and all its lands east of the Mississippi to Britain and Louisiana to Spain, Spain
        gave Florida to Britain, and Havana and Manila were returned. Five days later at Hubertusburg Austria
        gave Prussia back Glatz in return for Prussia leaving Saxony, confirming Frederick's hold on Silesia.""",
        date=when(1762, 11, end=(1763, 2, 15)), camera={"center": [-32.0, 42.0], "zoom": 3.0},
        entities=polities("gb", "france", "spain", "prussia", "austria", "newfrance",
                          roles={"gb": "gained Canada and Florida", "france": "lost New France", "prussia": "kept Silesia",
                                 "austria": "gave up Silesia", "spain": "gained Louisiana"})
        + [ent("Treaty of Paris (1763)", "Q156211", role="10 February 1763"), ent("Peace of Hubertusburg", "Q698686", role="15 February 1763")])
    focus()
    st.state("hubertusburg", active=True)
    st.state("new-france-british", active=True)
    st.state("manila-route", active=False)
    st.state("manila", state=None)
    st.state("saxony-occupied", active=False)
    st.state("havana", state=None)
    # restored by the peace or retaken before it: Minorca and the French ports in India returned, Kolberg given
    # back by Peter III, Schweidnitz recaptured by Frederick
    for fid in ("mahon", "pondicherry", "chandernagar", "kolberg", "schweidnitz"):
        st.state(fid, state=None)

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str | None, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "active": False, **extra}
        if side:
            f["side"] = side
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str | None, qid: str | None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "site", "label": label, "at": list(at), "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("london", LONDON, "London", "alliance"),
        city("paris", PARIS, "Paris", "coalition"),
        city("vienna", VIENNA, "Vienna", "coalition"),
        city("berlin", BERLIN, "Berlin", "alliance", "Berlin", "Q64"),
        city("dresden", DRESDEN, "Dresden", "alliance", "Dresden", "Q1731"),
        city("pirna", PIRNA, "Pirna", "alliance"),
        city("prague", (14.42125, 50.08747), "Prague", "coalition", "Prague", "Q1085"),
        city("olmutz", OLMUTZ, "Olmütz", "coalition"),
        city("kolberg", KOLBERG, "Kolberg", "alliance"),
        city("schweidnitz", SCHWEIDNITZ, "Schweidnitz", "alliance"),
        city("konigsberg", KONIGSBERG, "Königsberg", "alliance"),
        city("gibraltar", GIBRALTAR, "Gibraltar", "alliance"),
        city("toulon", TOULON, "Toulon", "coalition"),
        city("mahon", MAHON, "Mahón (Fort St Philip)", "alliance"),
        city("lagos-port", LAGOS, "Lagos", None),
        city("brest", BREST, "Brest", "coalition"),
        city("montreal", MONTREAL, "Montreal", "coalition", "Montreal", "Q340"),
        city("quebec", QUEBEC, "Quebec", "coalition", "Quebec", "Q2145"),
        city("halifax", HALIFAX, "Halifax", "alliance"),
        city("louisbourg", LOUISBOURG, "Louisbourg", "coalition"),
        city("oswego", OSWEGO, "Fort Oswego", "alliance"),
        city("frontenac", FRONTENAC, "Fort Frontenac", "coalition"),
        city("ticonderoga", TICONDEROGA, "Carillon (Ticonderoga)", "coalition"),
        city("duquesne", DUQUESNE, "Fort Duquesne", "coalition", "Fort Duquesne", "Q209679"),
        city("calcutta", CALCUTTA, "Calcutta", "coalition", "Calcutta", "Q1348"),
        city("chandernagar", CHANDERNAGAR, "Chandernagar", "coalition"),
        city("murshidabad", MURSHIDABAD, "Murshidabad", "coalition"),
        city("madras", MADRAS, "Madras", "alliance"),
        city("pondicherry", PONDICHERRY, "Pondicherry", "coalition"),
        city("barbados", BARBADOS, "Barbados", "alliance"),
        city("manila", MANILA_B, "Manila", "coalition", "Manila", "Q1461"),
        city("havana", (-82.3598, 23.1368), "Havana", "coalition", "Havana", "Q1563"),
        site("lobositz", LOBOSITZ, "Lobositz, 1756", "Battle of Lobositz", "Q694478"),
        site("prague-battle", PRAGUE_B, "Prague, 1757", "Battle of Prague", "Q223622"),
        site("kolin", KOLIN, "Kolín, 1757", None, None, conjectural=True),
        site("hastenbeck", HASTENBECK, "Hastenbeck, 1757", "Battle of Hastenbeck", "Q677959"),
        site("rossbach", ROSSBACH, "Rossbach, 1757", "Battle of Rossbach", "Q573972"),
        site("leuthen", LEUTHEN, "Leuthen, 1757", "Battle of Leuthen", "Q313435"),
        site("domstadtl", DOMSTADTL, "Domstadtl, 1758", "Battle of Domstadtl", "Q331725"),
        site("zorndorf", ZORNDORF, "Zorndorf, 1758", "Battle of Zorndorf", "Q663405"),
        site("krefeld", KREFELD, "Krefeld, 1758", "Battle of Krefeld", "Q663450"),
        site("hochkirch", HOCHKIRCH, "Hochkirch, 1758", None, None, conjectural=True),
        site("kunersdorf", KUNERSDORF, "Kunersdorf, 1759", "Battle of Kunersdorf", "Q170400"),
        site("maxen", MAXEN, "Maxen, 1759", None, None, conjectural=True),
        site("legnica", LEGNICA, "Liegnitz, 1760", None, None, conjectural=True),
        site("torgau", TORGAU, "Torgau, 1760", "Battle of Torgau", "Q688802"),
        site("freiberg", FREIBERG, "Freiberg, 1762", None, None, conjectural=True),
        site("hubertusburg", HUBERTUSBURG, "Hubertusburg, 1763", "Peace of Hubertusburg", "Q698686"),
        site("minorca-battle", MINORCA_B, "Minorca, 1756", "Battle of Minorca", "Q1196554", conjectural=True),
        site("lagos-battle", LAGOS_B, "Lagos, 1759 (approximate)", "Battle of Lagos", "Q464226", conjectural=True),
        site("quiberon", QUIBERON_B, "Quiberon Bay, 1759", "Battle of Quiberon Bay", "Q450318"),
        site("wm-henry", WM_HENRY, "Fort William Henry, 1757", "Siege of Fort William Henry", "Q2080325"),
        site("plains", PLAINS, "Plains of Abraham, 1759", "Battle of the Plains of Abraham", "Q311726"),
        site("plassey", PLASSEY, "Plassey, 1757", "Battle of Plassey", "Q203233"),
        site("wandiwash", WANDIWASH, "Wandiwash, 1760", "Battle of Wandiwash", "Q658845"),
        region("saxony-occupied", "extent", "Saxony under Prussian occupation", "alliance", SAXONY_OCC),
        region("east-prussia-russian", "extent", "East Prussia under Russian occupation", "coalition", EAST_PRUSSIA),
        region("bengal-company", "influence", "Company power in Bengal", "alliance", BENGAL_CO),
        region("new-france-french", "extent", "French Canada and its posts", "coalition", NF_FRENCH),
        region("new-france-british", "extent", "Lands taken by Britain, 1758-1763", "alliance", NF_BRITISH),
        march("byng-route", "Byng to Minorca, 1756", "alliance", _sea(MED_BYNG), kind="voyage"),
        march("toulon-route", "The French fleet to Minorca", "coalition", _sea(MED_FR), kind="voyage"),
        march("saxon-route", "Frederick into Saxony, 1756", "alliance", _line(SAX)),
        march("oswego-route", "Montcalm to Oswego, 1756", "coalition", _line(NAM_OSW)),
        march("wm-route", "Montcalm to Fort William Henry, 1757", "coalition", _line(NAM_WH)),
        march("plassey-route", "Clive to Plassey, 1757", "alliance", _line(IND_PLASSEY)),
        march("bohemia-route", "Frederick into Bohemia, 1757", "alliance", _line(SAX_B)),
        march("leuthen-route", "Frederick to Rossbach and Leuthen, 1757", "alliance", _line(FR_ROSS)),
        march("frederick-1758", "Frederick's marches, 1758", "alliance", _line(FR_1758)),
        march("russian-1758", "Fermor's advance, 1758", "coalition", _line(RUS_1758)),
        march("ferdinand-1758", "Ferdinand's advance, 1758", "alliance", _line(FERD_1758)),
        march("louisbourg-route", "The British fleet, 1758-59", "alliance", _sea(NAM_LOUIS), kind="voyage"),
        march("laclue-route", "La Clue's flight, 1759", "coalition", _sea(LA_CLUE), kind="voyage"),
        march("conflans-route", "Conflans to Quiberon, 1759", "coalition", _sea(CONFLANS), kind="voyage"),
        march("frederick-1759", "Frederick, 1759-60", "alliance", _line(FR_1759)),
        march("carnatic-route", "Coote in the Carnatic, 1760", "alliance", _line(IND_COOTE)),
        march("havana-route", "The expedition to Havana, 1762", "alliance", _sea(HAVANA_FLEET), kind="voyage"),
        march("manila-route", "The expedition to Manila, 1762", "alliance", _sea(MANILA_FLEET), kind="voyage"),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        slug="seven-years-war",
        kind="war",
        entity={"name": "Seven Years' War", "wikidata": "Q33143"},
        chronicle={"slug": CHRONICLE},
        title="The Seven Years' War, 1756–1763",
        date_label="1756–1763",
        year=1756,
        period={"start": {"year": 1756}, "end": {"year": 1763}},
        camera={"center": [10.0, 49.5], "zoom": 4.3},
        intro=(
            "The Seven Years' War, fought from 1756 to 1763, was a global conflict. It grew out of a reversal "
            "of alliances: Britain joined Prussia, while France and Austria, long-time rivals, joined forces with Russia "
            "against Frederick II, who held Silesia. In Europe Frederick fought off Austrians, Russians, French and Swedes "
            "from Saxony to the Baltic, winning at Rossbach and Leuthen and nearly losing everything at Kunersdorf. Overseas "
            "Britain, under Pitt, used its navy to take Louisbourg and Quebec and to defeat French fleets at Lagos and "
            "Quiberon Bay, while Clive and Coote broke French power in India. Spain joined France in 1762 and lost Havana and Manila. "
            "The story follows the war theatre by theatre in seventeen steps. The marches, sea passages and shaded areas are reconstructions."
        ),
        outcome="The Anglo-Prussian side won. Britain gained Canada, the French lands east of the Mississippi and Florida, France chose "
                "to recover its sugar islands, and Prussia kept Silesia.",
        uncertainty=(
            "Every march and sea passage is a reconstruction through named places, from Frederick's columns in Saxony to the "
            "voyages to Havana and Manila. The Manila expedition is recorded only as sailing from India; Madras as its port is "
            "assumed. Accounts place the action of 19 August east of Lagos, but also have La Clue lead his last ships to a small "
            "river west of the town; the point is placed east of Lagos. The Minorca point sits off the coast. The shaded areas "
            "(Saxony, East Prussia, Bengal, New France) are hulls around named places, not borders. Losses at Rossbach are given "
            "as about 548 Prussians and about 10,000 French and Imperial troops killed, or as 169 Prussians killed and 379 "
            "wounded against 8,000–10,000 French and Imperial troops killed, wounded and captured; the Austrian demographer "
            "Gaston Bodart counted 169–170 Prussian dead and 430 wounded. Hawke's fleet at Quiberon Bay is given as 23 ships of "
            "the line and as 24. The Manila force is given as 6,839 regulars, sailors and marines, and also as 10,300. Units' "
            "positions, dates given only as a year (Pondicherry) and the Hochkirch, Kolín, Maxen and "
            "Liegnitz points are approximate."
        ),
        legend=[
            {"swatch": "#1d4ed8", "label": "Britain, Prussia and allies", "style": "fill"},
            {"swatch": "#b91c1c", "label": "France, Austria, Russia, Spain", "style": "fill"},
            {"swatch": "#475569", "label": "March or voyage (reconstructed)", "style": "line"},
        ],
        sources=[
            {"title": "Seven Years' War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Seven_Years%27_War", "kind": "web"},
            {"title": "Battle of Minorca (1756) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Minorca_(1756)", "kind": "web"},
            {"title": "Battle of Lagos — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Lagos", "kind": "web"},
            {"title": "Siege of Louisbourg (1758) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Louisbourg_(1758)", "kind": "web"},
            {"title": "Fort Duquesne — Wikipedia", "url": "https://en.wikipedia.org/wiki/Fort_Duquesne", "kind": "web"},
            {"title": "Siege of Havana — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Havana", "kind": "web"},
            {"title": "Battle of Manila (1762) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Manila_(1762)", "kind": "web"},
            {"title": "Battle of Fort Duquesne — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Fort_Duquesne", "kind": "web"},
            {"title": "Battle of Fort Oswego — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Fort_Oswego", "kind": "web"},
            {"title": "Battle of Plassey — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Plassey", "kind": "web"},
            {"title": "Battle of Rossbach — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Rossbach", "kind": "web"},
            {"title": "Battle of Kunersdorf — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Kunersdorf", "kind": "web"},
            {"title": "Battle of Torgau — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Torgau", "kind": "web"},
            {"title": "Battle of Quiberon Bay — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Quiberon_Bay", "kind": "web"},
            {"title": "James Wolfe — Wikipedia", "url": "https://en.wikipedia.org/wiki/James_Wolfe", "kind": "web"},
            {"title": "Battle of Wandiwash — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Wandiwash", "kind": "web"},
            {"title": "Montreal campaign — Wikipedia", "url": "https://en.wikipedia.org/wiki/Montreal_campaign", "kind": "web"},
            {"title": "Treaty of Paris (1763) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Treaty_of_Paris_(1763)", "kind": "web"},
        ],
        sides=[
            {"id": "alliance", "name": "Britain, Prussia and allies", "color": "#1d4ed8", "polity": {"name": "Kingdom of Great Britain", "wikidata": "Q161885"},
             "commanders": [{"name": "Frederick II of Prussia", "wikidata": "Q33550", "role": "king of Prussia"},
                            {"name": "William Pitt", "wikidata": "Q208663", "role": "British minister"},
                            {"name": "James Wolfe", "wikidata": "Q379812", "role": "Louisbourg and Quebec"},
                            {"name": "Robert Clive", "wikidata": "Q162296", "role": "Plassey"},
                            {"name": "Edward Hawke", "wikidata": "Q333560", "role": "Quiberon Bay"},
                            {"name": "Duke Ferdinand of Brunswick-Wolfenbüttel", "wikidata": "Q215480", "role": "allied army in the west"}]},
            {"id": "coalition", "name": "France, Austria, Russia, Spain and allies", "color": "#b91c1c", "polity": {"name": "Kingdom of France", "wikidata": "Q70972"},
             "commanders": [{"name": "Maria Theresa", "wikidata": "Q131706", "role": "ruler of Austria"},
                            {"name": "Leopold Joseph von Daun", "wikidata": "Q93365", "role": "Austrian marshal"},
                            {"name": "Louis-Joseph de Montcalm", "wikidata": "Q453589", "role": "New France"},
                            {"name": "Charles, Prince of Soubise", "wikidata": "Q658916", "role": "Rossbach"},
                            {"name": "Pyotr Saltykov", "wikidata": "Q663376", "role": "Russian commander"},
                            {"name": "Charles III of Spain", "wikidata": "Q36234", "role": "entered the war 1762"}]},
        ],
        units=[
            {"id": "byng", "side": "alliance", "kind": "fleet", "label": "Byng's squadron"},
            {"id": "fr-toulon", "side": "coalition", "kind": "fleet", "label": "French fleet from Toulon"},
            {"id": "frederick", "side": "alliance", "kind": "army", "label": "Frederick's army"},
            {"id": "browne", "side": "coalition", "kind": "army", "label": "Browne's Austrians"},
            {"id": "saxons", "side": "coalition", "kind": "army", "label": "The Saxon army"},
            {"id": "montcalm", "side": "coalition", "kind": "army", "label": "Montcalm's army"},
            {"id": "clive", "side": "alliance", "kind": "army", "label": "Clive's army"},
            {"id": "siraj", "side": "coalition", "kind": "army", "label": "Siraj ud-Daulah's host"},
            {"id": "daun", "side": "coalition", "kind": "army", "label": "Daun's Austrians"},
            {"id": "french-west", "side": "coalition", "kind": "army", "label": "French army in Westphalia"},
            {"id": "hanover-army", "side": "alliance", "kind": "army", "label": "Hanoverian army (Cumberland)"},
            {"id": "soubise", "side": "coalition", "kind": "army", "label": "Soubise's French and Imperial army"},
            {"id": "russians", "side": "coalition", "kind": "army", "label": "The Russian army"},
            {"id": "ferdinand", "side": "alliance", "kind": "army", "label": "Ferdinand of Brunswick's army"},
            {"id": "boscawen-1758", "side": "alliance", "kind": "fleet", "label": "Boscawen's fleet and Amherst's army"},
            {"id": "saunders", "side": "alliance", "kind": "fleet", "label": "Saunders' fleet with Wolfe's army"},
            {"id": "forbes", "side": "alliance", "kind": "army", "label": "British army before Fort Duquesne"},
            {"id": "wolfe", "side": "alliance", "kind": "army", "label": "Wolfe's army"},
            {"id": "amherst-1760", "side": "alliance", "kind": "army", "label": "British army to Montreal"},
            {"id": "la-clue", "side": "coalition", "kind": "fleet", "label": "La Clue's fleet"},
            {"id": "boscawen", "side": "alliance", "kind": "fleet", "label": "Boscawen's fleet"},
            {"id": "conflans", "side": "coalition", "kind": "fleet", "label": "Conflans' fleet"},
            {"id": "hawke", "side": "alliance", "kind": "fleet", "label": "Hawke's fleet"},
            {"id": "coote", "side": "alliance", "kind": "army", "label": "Coote's army"},
            {"id": "lally", "side": "coalition", "kind": "army", "label": "Lally's army"},
            {"id": "austrians", "side": "coalition", "kind": "army", "label": "Austrians at Schweidnitz"},
            {"id": "havana-fleet", "side": "alliance", "kind": "fleet", "label": "Havana expedition"},
            {"id": "manila-fleet", "side": "alliance", "kind": "fleet", "label": "Manila expedition"},
        ],
        features=features,
    )
