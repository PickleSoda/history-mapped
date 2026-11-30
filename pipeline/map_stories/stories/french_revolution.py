"""The French Revolution, 1789–1799 — map story builder (schema 3, event).

Seventeen steps from the Estates-General at Versailles (May 1789) to the coup of
18 Brumaire (9 November 1799): Paris and Versailles, the Great Fear, the October
Days, the flight to Varennes, the war and Valmy, the Republic, the revolts of the
Vendée and the federalist cities, the Terror, Fleurus, the Directory, Bonaparte in
Italy and Egypt, and Brumaire.

Anchors: battle and event sites from each article's Wikidata P625 (Valmy and the
Nile from the existing battle stories, Jemappes, Fleurus, Lodi, Arcole, Rivoli,
the Pyramids, the Bastille, the Tuileries, the Tennis Court); towns from OSM via
`places`. Facts from the Wikipedia articles "French Revolution", "Flight to
Varennes", "Great Fear", "Women's March on Versailles", "Storming of the
Bastille", "War in the Vendée", "Battle of Valmy", "Battle of Jemappes",
"Siege of Toulon (1793)", "Federalist revolts", "Reign of Terror", "Battle of
Fleurus (1794)", "Treaty of Campo Formio", "French invasion of Egypt and
Syria", "Battle of the Nile" and "Coup of 18 Brumaire", read through `research`.
Reconstructed (conjectural): every march and sea route, the hulls that stand for
the Great Fear, the Vendée militaire, the federalist cities, and the positions
of armies between the named places.
"""

from pipeline.map_stories.geo import buffer_ring, hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
PARIS = (2.34839, 48.8535)
VERSAILLES = (2.12669, 48.80354)
TENNIS_COURT = (2.12389, 48.801)       # Tennis Court Oath P625
BASTILLE = (2.36917, 48.85306)         # Storming of the Bastille P625
TUILERIES = (2.33111, 48.86222)        # Tuileries Palace P625
PLACE_REVOLUTION = (2.3211, 48.8655)   # Execution of Louis XVI P625
MEAUX = (2.87735, 48.95827)
FROMENTIERES = (3.70863, 48.89182)     # named stop on the flight
CHAINTRIX = (4.09685, 48.89354)        # named stop on the flight
CHALONS = (4.36289, 48.95662)
EPERNAY = (3.95287, 49.04256)
STE_MENEHOULD = (4.89676, 49.09042)
CLERMONT_ARGONNE = (5.07115, 49.10683)
VARENNES = (5.03617, 49.2269)
MONTMEDY = (5.36725, 49.51942)
LONGWY = (5.76791, 49.51456)
VERDUN = (5.38673, 49.15893)
METZ = (6.17636, 49.1197)
VALMY = (4.7674, 49.07969)             # battle-of-valmy story anchor
JEMAPPES = (3.8886, 50.4559)           # P625
BRUSSELS = (4.35249, 50.84674)
NEERWINDEN = (5.03687, 50.76575)
FLEURUS = (4.53333, 50.48333)          # P625
LYON = (4.83201, 45.75781)
MARSEILLE = (5.37779, 43.2964)
TOULON = (5.93049, 43.12573)
BORDEAUX = (-0.58004, 44.84123)
CAEN = (-0.36356, 49.18134)
BESANCON = (6.02436, 47.23802)
GRENOBLE = (5.73578, 45.18756)
AVIGNON = (4.806, 43.949)              # Provence end of the Rhône panic (conjectural hull anchor)
AIX = (5.447, 43.53)
RUFFEC = (0.19946, 46.02871)
POITIERS = (0.3402, 46.58026)
BOURGES = (2.39913, 47.08117)
CLERMONT_FERRAND = (3.08194, 45.77746)
PYRENEES_FOOT = (0.2, 43.3)            # conjectural: foothills the western panic reached
NANTES = (-1.55414, 47.21864)
CHOLET = (-0.88014, 47.06173)
SAUMUR = (-0.07852, 47.25962)
ANGERS = (-0.55156, 47.47399)
THOUARS = (-0.21537, 46.97902)
FONTENAY = (-0.8064, 46.46608)
MONTAIGU = (-1.31217, 46.97618)
ST_FLORENT = (-1.01081, 47.34559)
LAVAL = (-0.7734, 48.07067)
GRANVILLE = (-1.59592, 48.83763)
SAVENAY = (-1.94212, 47.35923)
LE_MANS = (0.19582, 48.00841)
BASEL = (7.58783, 47.55811)
MONTENOTTE = (8.35, 44.4)              # approximate: the 1796 opening battles above Savona
LODI = (9.50889, 45.31917)
MILAN = (9.18963, 45.46419)
ARCOLE = (11.2775, 45.35722)
RIVOLI = (10.8167, 45.5667)
CAMPO_FORMIO = (13.16667, 46.01667)
VALLETTA = (14.51366, 35.899)
ALEXANDRIA = (29.89517, 31.19918)
PYRAMIDS = (31.2, 30.08333)
CAIRO = (31.23573, 30.04439)
NILE_BAY = (30.10609, 31.35806)        # battle-of-the-nile story anchor
ACRE = (35.07564, 32.92817)
PROVENCE_COAST = (6.74, 43.4)          # conjectural landfall of 1799

# ── lines in marching or sailing order ──────────────────────────────────────
PARIS_VERSAILLES = [PARIS, (2.30, 48.84), (2.25, 48.825), (2.19, 48.815), VERSAILLES]
FLIGHT = [TUILERIES, (2.62, 48.93), MEAUX, (3.12, 48.95), (3.54, 48.87), FROMENTIERES, CHAINTRIX, CHALONS, (4.65, 49.02),
          STE_MENEHOULD, CLERMONT_ARGONNE, VARENNES]
FLIGHT_PLANNED = [VARENNES, (5.15, 49.37), MONTMEDY]
RETURN = [VARENNES, STE_MENEHOULD, CHALONS, EPERNAY, (3.4, 49.0), MEAUX, TUILERIES]
# north through the Argonne woods, round to the west of Sainte-Menehould (the French ended east of them)
PRUSSIANS = [LONGWY, VERDUN, (5.1, 49.3), (4.87, 49.33), (4.74, 49.2), (4.72, 49.06)]
VENDEE_RAID = [CHOLET, ST_FLORENT, (-0.95, 47.9), LAVAL, (-1.2, 48.5), GRANVILLE]
VENDEE_BACK = [GRANVILLE, (-1.0, 48.55), (-0.5, 48.3), LE_MANS, (-0.6, 47.75), (-1.3, 47.45), SAVENAY]
ITALY = [MONTENOTTE, (8.9, 44.9), LODI, MILAN, (10.3, 45.35), ARCOLE, RIVOLI, (12.0, 45.8), CAMPO_FORMIO]
# Toulon → Malta → Alexandria: south of Corsica and Sardinia, then through the Sicilian channel
MED_OUT = [(5.97, 43.07), (6.0, 42.6), (7.4, 41.2), (7.9, 39.6), (8.3, 38.4), (10.5, 38.0), (11.8, 37.45), (13.0, 36.5), VALLETTA,
           (18.5, 35.2), (24.0, 34.4), (27.5, 33.4), (29.5, 31.55)]
EGYPT_MARCH = [ALEXANDRIA, (30.5, 30.7), (31.05, 30.25), PYRAMIDS]
HOME_1799 = [(29.5, 31.55), (27.5, 33.4), (24.0, 34.4), (18.5, 35.2), (14.6, 36.4), (13.0, 36.6), (11.8, 37.45), (10.5, 38.0),
             (8.3, 38.4), (7.9, 39.6), (7.4, 41.2), (6.6, 42.6), PROVENCE_COAST]
TO_PARIS_1799 = [PROVENCE_COAST, (5.0, 44.5), LYON, (4.9, 46.5), (4.2, 47.6), (3.3, 48.3), PARIS]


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


def _hull(*pts, km: float = 35) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── regions (schematic hulls around places the sources name) ────────────────
FEAR_EAST = _hull(BESANCON, LYON, GRENOBLE, AVIGNON, AIX, km=35)
FEAR_WEST = _hull(RUFFEC, POITIERS, BOURGES, CLERMONT_FERRAND, PYRENEES_FOOT, km=35)
VENDEE_MILITAIRE = _hull(CHOLET, THOUARS, FONTENAY, MONTAIGU, (-1.45, 47.12), ST_FLORENT, km=14)
FEDERALIST = merge_rings(buffer_ring(LYON, 25), buffer_ring(MARSEILLE, 15), buffer_ring(TOULON, 14),
                         buffer_ring(BORDEAUX, 25), buffer_ring(CAEN, 15))
LOWLANDS_1792 = _hull(JEMAPPES, BRUSSELS, NEERWINDEN, km=35)

KINGDOM = ("Kingdom of France", "Q70972")
REPUBLIC = ("French First Republic", "Q58296")


CHRONICLE = "the-french-revolution-1789-1799-c-1789-1799-ce"
CHRONICLE_ENTRIES = {
    "estates-general": 2,
    "bastille": 10,
    "great-fear": 13,
    "october-days": 14,
    "varennes": 32,
    "war-and-tuileries": 45,
    "valmy": 47,
    "vendee": 51,
    "federalist-revolts": 55,
    "terror": 75,
    "thermidor-directory": 86,
    "brumaire": 96,
}


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    france_old = [ent(*KINGDOM, role="Kingdom of France", show=True)]
    france_new = [ent(*REPUBLIC, role="the Republic", show=True)]

    # 1 ── May–June 1789
    st.step("estates-general", "The Estates-General at Versailles", "May–June 1789", """
        A financial crisis led Louis XVI to summon the Estates-General, which met in May 1789 for the first time
        since 1614. Of the deputies, 303 spoke for the clergy, three quarters of them parish priests, many of them
        poor, 322 for the nobility and 610 for the Third Estate, about two-thirds of them men with legal qualifications. The Third
        Estate refused to sit as a separate order. In June it broke away and declared itself a National
        Assembly, and on 20 June, shut out of its hall, its deputies swore on a nearby tennis court not to
        part until France had a constitution. The old kingdom's order of privilege was already breaking.""",
        date=when(1789, 5, 5, end=(1789, 6, 27)), camera={"center": [2.25, 48.84], "zoom": 9.6},
        entities=france_old + [ent("Versailles", "Q621", role="where the Estates met"), ent("Tennis Court Oath", "Q60022", role="20 June 1789"),
                               ent("National Constituent Assembly", "Q876424", role="formed in June 1789"),
                               ent("Louis XVI", "Q7732", role="king")])
    for fid in ("paris", "versailles", "tennis-court"):
        st.state(fid, active=True)
    st.put("louis", at=offset(VERSAILLES, east=700, north=300))
    st.note(offset(TENNIS_COURT, east=-4_000, north=-3_000), "20 June: the oath of the Tennis Court", "event")

    # 2 ── July 1789
    st.step("bastille", "Paris takes the Bastille", "11–17 July 1789", """
        On 11 July the king dismissed his minister Necker, and on the 12th the Assembly went into non-stop session,
        fearing troops would be used to close it. Crowds filled the streets of Paris, and soldiers of the Gardes Françaises refused to disperse
        them. On 14 July many joined the attack on the Bastille, a royal fortress full of arms; its governor,
        de Launay, surrendered after several hours of fighting, and was killed himself. The fortress held only seven prisoners, but it stood for royal power. Louis appointed
        Lafayette to command the National Guard, and on 17 July came to Paris and accepted the tricolour
        cockade.""",
        date=when(1789, 7, 11, end=(1789, 7, 17)), camera={"center": [2.3, 48.85], "zoom": 10.4},
        entities=france_old + [ent("Storming of the Bastille", "Q6539", role="14 July 1789"),
                               ent("Marquis de Lafayette", "Q186652", role="commander of the National Guard"),
                               ent("Paris", "Q90", role="the capital in revolt")])
    st.state("tennis-court", active=False)
    st.state("bastille", active=True, state="captured", held_by="france")
    st.put("louis", start=offset(VERSAILLES, east=700, north=300), move="march", via=[(2.24, 48.825)], at=offset(PARIS, east=-1_200, north=800),
           mlabel="17 July: the king visits Paris")
    conj()
    st.note(offset(BASTILLE, east=1_500, north=-1_500), "14 July: the Bastille falls; seven prisoners freed", "capture")

    # 3 ── July–August 1789
    st.step("great-fear", "The Great Fear", "22 July – 6 August 1789", """
        While Paris was in arms, the countryside rose. After a spring of grain shortage, rumours of armed
        brigands and of aristocrats plotting to starve the people sent villagers to arms, ringing church
        bells. One panic started in Franche-Comté and ran south down the Rhône to Provence and east towards
        the Alps; another began almost at once at Ruffec, south of Poitiers, and spread towards the Pyrenees,
        Berry and the Auvergne. Peasants burned the documents that bound them to their lords and sometimes the
        manor houses with them. To calm the country the Assembly abolished the feudal regime in the August
        Decrees on 4 August.""",
        date=when(1789, 7, 22, end=(1789, 8, 6)), camera={"center": [2.6, 46.6], "zoom": 5.4},
        entities=france_old + [ent("Great Fear", "Q370029", role="the rural panic"), ent("Versailles", "Q621", role="the August Decrees")])
    for fid in ("paris", "versailles", "bastille"):
        st.state(fid, active=(fid == "paris"))
    st.state("fear-east", active=True)
    st.state("fear-west", active=True)
    st.hide("louis")
    st.note(offset(RUFFEC, east=-80_000, north=-30_000), "Ruffec: a second panic begins", "event")
    st.note(offset(BESANCON, east=20_000, north=10_000), "Franche-Comté: panic runs down the Rhône", "event")

    # 4 ── 5–6 October 1789
    st.step("october-days", "The march on Versailles", "5–6 October 1789", """
        On the morning of 5 October the market women of Paris rioted over the price of bread; with their allies
        they grew into a crowd of thousands, ransacked the city armoury and marched on Versailles. They besieged
        the palace and in a violent confrontation forced the king to accept their demands. The next day the
        crowd made Louis XVI and his family return with them to Paris, and in the following weeks most of
        the Assembly followed. The king was now living among the people of the capital, and the court
        had lost its independence.""",
        date=when(1789, 10, 5, end=(1789, 10, 6)), camera={"center": [2.25, 48.84], "zoom": 10.0},
        entities=france_old + [ent("Women's March on Versailles", "Q1151917", role="5–6 October 1789"),
                               ent("Louis XVI", "Q7732", role="brought to Paris"), ent("Versailles", "Q621", role="palace besieged")])
    st.state("fear-east", active=False)
    st.state("fear-west", active=False)
    st.state("versailles", active=True)
    st.state("paris", active=True)
    st.state("october-march", active=True, line=_line(PARIS_VERSAILLES))
    st.put("crowd", start=PARIS, move="march", via=PARIS_VERSAILLES[1:-1], at=offset(VERSAILLES, east=-1_500, north=800), mlabel="the women of Paris, 5 October")
    conj()
    st.put("louis", at=offset(VERSAILLES, east=700, north=300))
    st.note(offset(VERSAILLES, east=8_000, north=-7_000), "6 October: the royal family forced to Paris", "event")

    # 5 ── June 1791
    st.step("varennes", "The flight to Varennes", "20–21 June 1791", """
        Held in the Tuileries, Louis XVI resolved to reach Montmédy, where General Bouillé had gathered some
        10,000 loyal regulars. The royal family left the Tuileries at about midnight in one heavy coach, in
        disguise: the governess played a Russian baroness, the family her household. Delays and a broken harness slowed them; the king chatted with
        peasants at Fromentières and the queen gave silver to an official at Chaintrix, and townspeople
        cheered at Châlons. At Sainte-Menehould the postmaster Drouet recognised the king, and they were
        stopped at Varennes, 50 km short of Montmédy. They were brought back under guard to the capital.""",
        date=when(1791, 6), camera={"center": [3.6, 49.0], "zoom": 6.9},
        entities=france_old + [ent("Flight to Varennes", "Q1192894", role="20–21 June 1791"), ent("Louis XVI", "Q7732", role="stopped at Varennes"),
                               ent("Marie Antoinette", "Q47365", role="queen"), ent("Varennes-en-Argonne", "Q59220", role="where the king was arrested"),
                               ent("Montmédy", "Q229792", role="the intended refuge"), ent("Sainte-Menehould", "Q213307", role="the king recognised")])
    for fid in ("versailles",):
        st.state(fid, active=False)
    st.state("paris", active=True)
    for fid in ("varennes", "montmedy", "sainte-menehould", "chalons"):
        st.state(fid, active=True)
    st.state("october-march", active=False)
    st.state("flight-route", active=True, line=_line(FLIGHT))
    st.state("flight-planned", active=True)
    st.state("return-route", active=True)
    st.hide("crowd")
    st.put("louis", start=offset(TUILERIES, east=0, north=-200), move="march", via=FLIGHT[1:-1], at=offset(VARENNES, east=-2_500, north=-1_500),
           state="captured", by="france", mlabel="night of 20 June")
    conj()
    st.put("bouille", at=offset(MONTMEDY, east=-4_000, north=-3_000))
    st.note(offset(VARENNES, east=-35_000, north=30_000), "Seven cavalry detachments withdrawn or turned back", "event")

    # 6 ── April–August 1792
    st.step("war-and-tuileries", "War, and the fall of the king", "April–10 August 1792", """
        After Varennes republicans grew bolder, and in the Legislative Assembly the Brissotins pressed for
        war on Austria and Prussia, while conservatives headed by Marie Antoinette also favoured war, as a way
        to regain control of the army and restore royal authority. War
        began on 20 April 1792 and opened with disasters. When the Brunswick Manifesto, threatening
        vengeance on Paris, reached the city on 1 August, anger boiled over. On 10 August Paris guardsmen and
        provincial fédérés stormed the Tuileries, killing many of the Swiss Guards. Louis took refuge with
        the Assembly, which voted to suspend the monarchy that morning.""",
        date=when(1792, 4, 20, end=(1792, 8, 10)), camera={"center": [3.2, 48.9], "zoom": 7.0},
        entities=france_old + [ent("Insurrection of 10 August", "Q1154330", role="the Tuileries stormed"),
                               ent("Louis XVI", "Q7732", role="suspended 10 August"),
                               ent("Tuileries Palace", "Q234364", role="the royal residence")])
    for fid in ("varennes", "montmedy", "sainte-menehould", "chalons"):
        st.state(fid, active=False)
    st.state("flight-route", active=False)
    st.state("flight-planned", active=False)
    st.state("return-route", active=False)
    st.state("paris", active=True)
    st.state("tuileries", active=True, state="captured", held_by="france")
    st.hide("louis")
    st.hide("bouille")
    st.note(offset(TUILERIES, east=15_000, north=15_000), "1 Aug: Brunswick Manifesto reaches Paris", "event")

    # 7 ── August–September 1792
    st.step("valmy", "The Prussians are stopped at Valmy", "23 August – 22 September 1792", """
        A Prussian army under the Duke of Brunswick crossed the frontier, took Longwy on 23 August and Verdun
        on 2 September, and moved on Paris through the Argonne. In Paris the news set off the September
        Massacres, in which between 1,100 and 1,600 prisoners were killed. Dumouriez turned back from the
        Netherlands and Kellermann came from Metz, joining him at Sainte-Menehould on 19 September. On the
        20th the French batteries got the better of a long artillery duel at Valmy, the Prussian infantry's
        advance under fire came to nothing, and Brunswick broke off the action. Two
        days later the Convention declared the First Republic.""",
        date=when(1792, 8, 23, end=(1792, 9, 22)), camera={"center": [5.0, 49.2], "zoom": 7.6},
        entities=france_old + [ent(*REPUBLIC, role="proclaimed 22 September 1792"), ent("Battle of Valmy", "Q4411", role="20 September 1792"), ent("Kingdom of Prussia", "Q27306", role="Brunswick's army"),
                               ent("Charles François Dumouriez", "Q378572", role="turned back from the Netherlands"),
                               ent("François Christophe de Kellermann", "Q356933", role="came from Metz")])
    st.state("tuileries", active=False)
    st.state("paris", active=False)
    for fid in ("longwy", "verdun", "valmy", "sainte-menehould"):
        st.state(fid, active=True)
    st.state("prussian-advance", active=True, line=_line(PRUSSIANS))
    st.put("prussians", start=offset(LONGWY, east=12_000, north=6_000), move="march", via=PRUSSIANS[1:-1], at=offset(VALMY, east=-4_500, north=-2_500),
           mlabel="Brunswick: Longwy, Verdun, the Argonne")
    conj()
    st.put("dumouriez", start=(4.4, 50.0), move="march", via=[(4.7, 49.5)], at=offset(STE_MENEHOULD, east=3_000, north=-3_000), mlabel="turned back from the north")
    conj()
    st.put("kellermann", start=offset(METZ, east=-4_000, north=0), move="march", via=[(5.4, 48.9)], at=offset(VALMY, east=2_500, north=1_000), mlabel="from Metz")
    conj()
    st.note(offset(VERDUN, east=-30_000, north=-50_000), "22 Sept: the Convention proclaims the Republic", "event")

    # 8 ── November 1792 – March 1793
    st.step("republic-and-regicide", "Jemappes, and the king's death", "6 November 1792 – 18 March 1793", """
        The Republic's armies went on the offensive. On 6 November Dumouriez's volunteers
        beat a smaller Austrian army at Jemappes and overran the Austrian Netherlands within a month. In Paris
        the Convention tried the former king; on 17 January 1793 it sentenced him to death, 361 deputies
        voting for death, 288 against and 72 for death with delaying conditions, and he was guillotined on
        21 January on what is now the Place de la Concorde. Conservatives across Europe called for the
        destruction of revolutionary France, and in February France declared war on Britain and the Dutch Republic. On 18
        March Dumouriez was beaten at Neerwinden and later went over to the Austrians.""",
        date=when(1792, 11, 6, end=(1793, 3, 18)), camera={"center": [3.4, 49.8], "zoom": 6.2},
        entities=france_new + [ent("Battle of Jemappes", "Q855271", role="6 November 1792"), ent("Execution of Louis XVI", "Q3062714", role="21 January 1793"),
                               ent("Charles François Dumouriez", "Q378572", role="victor, then defector"),
                               ent("Kingdom of Great Britain", "Q161885", role="at war from February 1793")])
    for fid in ("longwy", "verdun", "valmy", "sainte-menehould"):
        st.state(fid, active=False)
    st.state("prussian-advance", active=False)
    st.state("paris", active=True)
    st.state("jemappes", active=True)
    st.state("neerwinden", active=True, state="contested")
    st.state("lowlands-1792", active=True)
    st.hide("prussians")
    st.hide("kellermann")
    st.put("dumouriez", move="march", via=[(4.3, 49.7), JEMAPPES, BRUSSELS], at=offset(NEERWINDEN, east=-6_000, north=-5_000), state="wavering",
           mlabel="Jemappes, Brussels, Neerwinden")
    conj()
    st.note(offset(PARIS, east=-12_000, north=-15_000), "21 Jan 1793: Louis XVI guillotined", "death")

    # 9 ── March–December 1793
    st.step("vendee", "The Vendée rises", "March–December 1793", """
        The Convention's levy of men in February set off riots across France. South of the Loire, in the
        four departments called the Vendée militaire, with Cholet at its heart, rioting became an
        insurrection led by priests and local nobles, and a Catholic and Royal Army overran Thouars,
        Fontenay-le-Comte, Saumur and Angers before it was halted at Nantes. In October the Republicans,
        reinforced from Mainz, beat it at Cholet on 17 October. Some 25,000 rebels and many civilians crossed
        the Loire for Granville, hoping for a British fleet that never came, and in December were destroyed
        at Le Mans and at Savenay, where the last, decisive battle was fought on 23 December.""",
        date=when(1793, 3, 3, end=(1793, 12, 23)), camera={"center": [-1.2, 47.6], "zoom": 7.0},
        entities=france_new + [ent("War in the Vendée", "Q8628", role="1793–1796"), ent("Cholet", "Q185066", role="heart of the revolt"),
                               ent("Nantes", "Q12191", role="the rebels halted here")])
    st.state("lowlands-1792", active=False)
    st.state("neerwinden", active=False)
    st.state("jemappes", active=False)
    st.state("paris", active=False)
    st.hide("dumouriez")
    st.state("vendee-militaire", active=True)
    for fid in ("nantes", "cholet", "granville"):
        st.state(fid, active=True)
    st.state("savenay", active=True, state="contested")
    st.state("vendee-raid", active=True, line=_line(VENDEE_RAID, VENDEE_BACK))
    st.put("vendean", start=offset(CHOLET, east=3_000, north=-3_000), move="march", via=VENDEE_RAID[1:] + VENDEE_BACK[1:-1],
           at=offset(SAVENAY, east=2_500, north=-1_500), state="destroyed", mlabel="October: over the Loire to Granville; December: Le Mans, Savenay")
    conj()
    st.note(offset(NANTES, east=-40_000, north=-10_000), "Rebels halted at Nantes, summer 1793", "clash")

    # 10 ── June–December 1793
    st.step("federalist-revolts", "Lyon, Marseille, Toulon, Bordeaux and Caen", "June–December 1793", """
        After the Girondin deputies were arrested on 2 June, provincial cities that resented rule from Paris
        rose in the Federalist revolts: Bordeaux, Caen, Lyon, Marseille and Toulon. They were not coordinated.
        Republican troops besieged Lyon from 9 August to 9 October. At Toulon, where royalists had supplanted
        the federalists, the port was delivered to an Anglo-Spanish fleet that arrived on 28 August with 13,000
        British, Spanish, Neapolitan and Sardinian troops. In the siege that followed a young officer, Napoleon
        Bonaparte, commanded the Republican artillery, whose batteries made the defenders' position untenable;
        on 19 December the troops entered the town and executed up to 800 royalist prisoners. By mid-October Lyon, Marseille and Bordeaux had been retaken.""",
        date=when(1793, 6, 2, end=(1793, 12, 19)), camera={"center": [2.2, 45.5], "zoom": 5.5},
        entities=france_new + [ent("Federalist revolts", "Q2055515", role="summer 1793"), ent("Siege of Lyon", "Q1136002", role="9 August – 9 October"),
                               ent("Siege of Toulon", "Q815228", role="29 August – 19 December"), ent("Napoleon", "Q517", role="commanded the artillery at Toulon"),
                               ent("Lyon", "Q456", role="besieged and retaken"), ent("Marseille", "Q23482", role="retaken 25 August"),
                               ent("Toulon", "Q44160", role="held by the allies")])
    for fid in ("nantes", "cholet", "granville", "savenay"):
        st.state(fid, active=False)
    st.state("vendee-militaire", active=False)
    st.state("vendee-raid", active=False)
    st.hide("vendean")
    st.state("federalist-cities", active=True)
    for fid in ("lyon", "marseille", "toulon", "bordeaux", "caen"):
        st.state(fid, active=True, state="contested")
    st.put("lyon-siege", at=offset(LYON, east=-5_000, north=3_000))
    st.put("toulon-siege", at=offset(TOULON, east=-9_000, north=6_000))
    st.put("allied-fleet", start=(6.3, 42.3), move="sail", via=[(6.1, 42.8)], at=offset(TOULON, east=1_500, north=-5_500), mlabel="28 August: Anglo-Spanish fleet")
    conj()
    st.note(offset(LYON, east=40_000, north=10_000), "Lyon besieged 9 Aug – 9 Oct", "clash")

    # 11 ── September 1793 – July 1794
    st.step("terror", "The Terror", "September 1793 – July 1794", """
        Under the Committee of Public Safety, formed on 6 April and led by the Montagnards from 10 June, the
        Convention suspended the 1793 constitution and fought both the war and its enemies at home. Historians
        disagree on when the Terror began; Will Durant dated it from the Law of Suspects of 17 September. From June
        1793 to July 1794 official sentences came to 16,594 deaths, 2,639 of them in Paris, and an estimated ten
        to twenty thousand more people were executed without trial or died in prison awaiting trial. A second
        levée en masse, voted on 17 August, raised the armies. On 27 July 1794 Robespierre fell, and was guillotined the next day.""",
        date=when(1793, 9, 5, end=(1794, 7, 28)), camera={"center": [2.2, 47.0], "zoom": 5.4},
        entities=france_new + [ent("Reign of Terror", "Q193547", role="1793–1794"), ent("Committee of Public Safety", "Q724922", role="the executive"),
                               ent("Maximilien Robespierre", "Q44197", role="fell 27 July 1794"), ent("Paris", "Q90", role="2,639 sentences")])
    st.state("federalist-cities", active=False)
    for fid in ("lyon", "marseille", "toulon", "bordeaux", "caen"):
        st.state(fid, active=False)
    st.state("lyon", active=True, state="captured", held_by="france", label="Lyon (retaken 9 Oct 1793)")
    st.state("marseille", active=True, state="captured", held_by="france", label="Marseille (retaken 25 Aug 1793)")
    st.state("toulon", active=True, state="captured", held_by="france", label="Toulon (retaken 19 Dec 1793)")
    st.state("paris", active=True)
    st.hide("lyon-siege")
    st.hide("toulon-siege")
    st.hide("allied-fleet")
    st.note(offset(PARIS, east=15_000, north=-20_000), "Paris: 2,639 official death sentences", "death")

    # 12 ── 26 June 1794
    st.step("fleurus", "Fleurus", "26 June 1794", """
        While the Terror raged in Paris, the republican armies were turning the war. On 26 June 1794, at
        Fleurus in the Low Countries, Jourdan's army concentrated its forces and beat the Austro-Dutch army of
        the Prince of Coburg, the most significant battle of that theatre. The defeat cost the Allies the Austrian
        Netherlands for good and led to the dissolution of the Dutch Republic, and the victory set the
        French army on a course of success for the rest of the War of the First Coalition.""",
        date=when(1794, 6, 26), camera={"center": [4.4, 50.3], "zoom": 7.6},
        entities=france_new + [ent("Battle of Fleurus", "Q678227", role="26 June 1794"), ent("Jean-Baptiste Jourdan", "Q250003", role="French commander"),
                               ent("Habsburg monarchy", "Q153136", role="Coburg's army")])
    for fid in ("lyon", "marseille", "toulon", "paris"):
        st.state(fid, active=False)
    st.state("fleurus", active=True, state="contested")
    st.put("coburg", at=offset(FLEURUS, east=6_000, north=5_000), state="wavering")
    st.put("jourdan", start=offset(FLEURUS, east=-10_000, north=-14_000), move="march", via=[(4.44, 50.40)], at=offset(FLEURUS, east=-5_000, north=-3_000), state="engaged")
    conj()

    # 13 ── July 1794 – October 1795
    st.step("thermidor-directory", "Thermidor and the Directory", "July 1794 – October 1795", """
        After Robespierre's fall the Convention turned on the Jacobins, though men who had served the Terror,
        Barras and Fouché among them, kept their places. In January 1795 French forces helped set up the
        Batavian Republic, between February and May treaties with the Vendée leaders, among them La Jaunaye,
        ended the first Vendée war, and in April the Peace
        of Basel ended the war with Prussia. A starving winter brought another rising in Paris. The
        Constitution of the Year III, approved on 23 September, set up two councils and five directors. On
        5 October troops led by Napoleon put down a royalist rising, and the Directory took office.""",
        date=when(1794, 7, 27, end=(1795, 10, 26)), camera={"center": [3.5, 48.0], "zoom": 5.5},
        entities=france_new + [ent("Thermidorian Reaction", "Q474757", role="after Robespierre"), ent("French Directory", "Q219817", role="from 26 October 1795"),
                               ent("Napoleon", "Q517", role="put down the royalist rising, 5 October")])
    st.state("fleurus", active=False)
    st.hide("coburg")
    st.hide("jourdan")
    for fid in ("paris", "basel"):
        st.state(fid, active=True)
    st.note(offset(PARIS, east=15_000, north=-15_000), "5 Oct 1795: royalist rising put down", "clash")
    st.note(offset(BASEL, east=-25_000, north=-30_000), "April 1795: Peace of Basel with Prussia", "event")

    # 14 ── April 1796 – October 1797
    st.step("italy", "Bonaparte in Italy", "April 1796 – October 1797", """
        On 10 April 1796 the Army of Italy under Napoleon Bonaparte went on the offensive against Austria and
        its Italian ally Sardinia. His lightning Montenotte campaign knocked Sardinia out
        of the war, with peace on 15 May, and he turned on the Austrians, who were beaten at Lodi on 10 May, at Arcole in
        mid-November and at Rivoli in January 1797. The Peace of Leoben followed on 18 April. At Campo Formio
        he signed the treaty that ended the War of the First Coalition. Troops from his army, under
        Augereau, also served the Directory's coup of 4 September 1797.""",
        date=when(1796, 4, 10, end=(1797, 10, 17)), camera={"center": [10.4, 45.3], "zoom": 6.4},
        entities=france_new + [ent("Napoleon", "Q517", role="commander of the Army of Italy"), ent("Battle of Lodi", "Q900945", role="10 May 1796"),
                               ent("Battle of Arcole", "Q776609", role="15–17 November 1796"), ent("Battle of Rivoli", "Q1069936", role="14 January 1797"),
                               ent("Treaty of Campo Formio", "Q206752", role="17 October 1797"), ent("Habsburg monarchy", "Q153136", role="the enemy")])
    st.state("basel", active=False)
    st.state("paris", active=False)
    for fid in ("milan", "lodi", "arcole", "rivoli", "campo-formio"):
        st.state(fid, active=True)
    st.state("italy-route", active=True, line=_line(ITALY))
    st.put("bonaparte-italy", start=offset(MONTENOTTE, east=-3_000, north=0), move="march", via=ITALY[1:-1], at=offset(CAMPO_FORMIO, east=-6_000, north=-2_000),
           mlabel="Montenotte to Campo Formio")
    conj()

    # 15 ── May–August 1798
    st.step("egypt", "To Egypt: the Pyramids and the Nile", "May–August 1798", """
        In May 1798 the Directory sent Bonaparte and about 36,000 men from Toulon to take Egypt and strike at
        British trade. Rear-Admiral Nelson chased them for more than two months and missed them; Bonaparte
        took Malta on the way and landed at Alexandria. He beat the Mamluks at the Battle of the
        Pyramids on 21 July and entered Cairo. The French fleet lay at anchor in Aboukir Bay; between 1 and
        3 August Nelson destroyed it, cutting the army off from home. The Ottoman Empire, whose province
        Egypt was, was now an enemy.""",
        date=when(1798, 5, end=(1798, 8, 3)), camera={"center": [19.0, 36.5], "zoom": 3.9},
        entities=france_new + [ent("French invasion of Egypt and Syria", "Q253684", role="1798–1801"), ent("Battle of the Pyramids", "Q332543", role="21 July 1798"),
                               ent("Battle of the Nile", "Q243979", role="1–3 August 1798"), ent("Napoleon", "Q517", role="commander"),
                               ent("Ottoman Empire", "Q12560", role="Egypt's sovereign")])
    for fid in ("milan", "lodi", "arcole", "rivoli", "campo-formio"):
        st.state(fid, active=False)
    st.state("italy-route", active=False)
    st.hide("bonaparte-italy")
    for fid in ("toulon", "valletta", "alexandria", "cairo", "pyramids", "nile"):
        st.state(fid, active=True)
    st.state("toulon", state=None, label="Toulon")
    st.state("egypt-sea", active=True, line=_sea(MED_OUT))
    st.state("egypt-march", active=True)
    st.put("egypt-fleet", start=(5.97, 43.07), move="sail", via=MED_OUT[1:], at=offset(NILE_BAY, east=2_000, north=3_000), state="destroyed",
           mlabel="Toulon, Malta, Alexandria, Aboukir")
    conj()
    st.put("egypt-army", start=offset(ALEXANDRIA, east=-6_000, north=3_000), move="march", via=EGYPT_MARCH[1:-1], at=offset(PYRAMIDS, east=-8_000, north=4_000),
           mlabel="Alexandria to the Pyramids")
    conj()
    st.put("nelson", start=(28.0, 32.6), move="sail", via=[(29.2, 31.9)], at=offset(NILE_BAY, east=-4_000, north=6_000), mlabel="Nelson")
    conj()
    st.note(offset(VALLETTA, east=30_000, north=-30_000), "Malta taken on the way", "event")

    # 16 ── August–October 1799
    st.step("return-1799", "Bonaparte leaves Egypt", "August–October 1799", """
        Napoleon's invasion of Egypt confirmed European fears of French expansion, and in November 1798 the
        War of the Second Coalition began. In Syria his army was repelled at Acre by Anglo-Ottoman forces
        supported by the Royal Navy. In Paris the Directory, unable to call new elections, leaned on the army;
        the elections of 1798 brought a revival of the Jacobins, and the directors were widely held
        corrupt. In August 1799 Napoleon left Egypt for France on the frigate Muiron, leaving Kléber in
        command, and on 16 October he reached Paris.""",
        date=when(1799, 8, end=(1799, 10)), camera={"center": [18.0, 38.5], "zoom": 3.8},
        entities=france_new + [ent("French Directory", "Q219817", role="unstable, reliant on the army"), ent("Napoleon", "Q517", role="left Egypt, August 1799")])
    for fid in ("toulon", "valletta", "pyramids", "nile"):
        st.state(fid, active=False)
    st.state("egypt-sea", line=_sea(MED_OUT))
    st.state("egypt-march", active=False)
    st.hide("egypt-fleet")
    st.hide("egypt-army")
    st.hide("nelson")
    st.state("acre", active=True, state="held", held_by="coalition")
    st.state("home-sea", active=True, line=_sea(HOME_1799))
    st.state("to-paris", active=True, line=_line(TO_PARIS_1799))
    st.put("bonaparte-1799", start=offset(ALEXANDRIA, east=0, north=18_000), move="sail", via=HOME_1799[1:], at=offset(PROVENCE_COAST, east=0, north=-4_000),
           mlabel="August 1799: home from Egypt")
    conj()
    st.note(offset(ACRE, east=-30_000, north=-40_000), "Acre: the French assaults repelled", "clash")

    # 17 ── 9 November 1799
    st.step("brumaire", "The coup of 18 Brumaire", "9–10 November 1799", """
        The architect of the Directory's end was the director Sieyès, who removed Barras with the help
        of Talleyrand and Napoleon's brother Lucien, president of the Council of 500. On 9 November, 18
        Brumaire in the Republican calendar, a bloodless coup replaced the five directors with a Consulate of
        three, Napoleon, Sieyès and Roger Ducos. Most historians end the Revolution here; ten years earlier
        the Estates-General had met, and the constitution, the republic and the Terror had all been tried
        before a general took the state.""",
        date=when(1799, 11, 9, end=(1799, 11, 10)), camera={"center": [3.0, 47.0], "zoom": 5.3},
        entities=france_new + [ent("Coup of 18 Brumaire", "Q620965", role="9 November 1799"), ent("French Directory", "Q219817", role="replaced by the Consulate"),
                               ent("Napoleon", "Q517", role="First Consul")])
    for fid in ("acre",):
        st.state(fid, active=False)
    st.state("egypt-sea", active=False)
    st.state("home-sea", active=False)
    st.state("paris", active=True)
    st.state("to-paris", active=False)
    st.hide("bonaparte-1799")
    st.put("bonaparte-paris", at=offset(PARIS, east=-2_500, north=-1_500), state="ready")
    st.note(offset(PARIS, east=15_000, north=18_000), "9 Nov: the Directory replaced by the Consulate", "event")

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "side": side, "active": False, **extra}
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
        city("paris", PARIS, "Paris", "france", "Paris", "Q90"),
        city("versailles", VERSAILLES, "Versailles", "counter", "Versailles", "Q621"),
        site("tennis-court", TENNIS_COURT, "Tennis Court, 20 June 1789", "Tennis Court Oath", "Q60022"),
        site("bastille", BASTILLE, "Bastille, 14 July 1789", "Storming of the Bastille", "Q6539"),
        site("tuileries", TUILERIES, "Tuileries, 10 August 1792", "Insurrection of 10 August", "Q1154330"),
        city("varennes", VARENNES, "Varennes (the king stopped)", "france", "Varennes-en-Argonne", "Q59220"),
        city("montmedy", MONTMEDY, "Montmédy (the intended refuge)", "counter", "Montmédy", "Q229792"),
        city("sainte-menehould", STE_MENEHOULD, "Sainte-Menehould", "france", "Sainte-Menehould", "Q213307"),
        city("chalons", CHALONS, "Châlons", "france"),
        city("longwy", LONGWY, "Longwy (fell 23 Aug 1792)", "coalition"),
        city("verdun", VERDUN, "Verdun (fell 2 Sept 1792)", "coalition"),
        site("valmy", VALMY, "Valmy, 20 Sept 1792", "Battle of Valmy", "Q4411"),
        site("jemappes", JEMAPPES, "Jemappes, 6 Nov 1792", "Battle of Jemappes", "Q855271"),
        site("neerwinden", NEERWINDEN, "Neerwinden, 18 Mar 1793", None, None),
        city("nantes", NANTES, "Nantes", "france", "Nantes", "Q12191"),
        city("cholet", CHOLET, "Cholet (Vendée's centre)", "counter", "Cholet", "Q185066"),
        city("granville", GRANVILLE, "Granville", "france"),
        site("savenay", SAVENAY, "Savenay, 23 Dec 1793", None, None),
        city("lyon", LYON, "Lyon", "france", "Lyon", "Q456"),
        city("marseille", MARSEILLE, "Marseille", "france", "Marseille", "Q23482"),
        city("toulon", TOULON, "Toulon", "coalition", "Toulon", "Q44160"),
        city("bordeaux", BORDEAUX, "Bordeaux", "france"),
        city("caen", CAEN, "Caen", "france"),
        site("fleurus", FLEURUS, "Fleurus, 26 June 1794", "Battle of Fleurus", "Q678227"),
        city("basel", BASEL, "Basel (peace with Prussia, 1795)", "france"),
        city("milan", MILAN, "Milan", "france"),
        site("lodi", LODI, "Lodi, 10 May 1796", "Battle of Lodi", "Q900945"),
        site("arcole", ARCOLE, "Arcole, Nov 1796", "Battle of Arcole", "Q776609"),
        site("rivoli", RIVOLI, "Rivoli, Jan 1797", "Battle of Rivoli", "Q1069936"),
        city("campo-formio", CAMPO_FORMIO, "Campo Formio, Oct 1797", "france", "Treaty of Campo Formio", "Q206752"),
        city("valletta", VALLETTA, "Malta", "france"),
        city("alexandria", ALEXANDRIA, "Alexandria", "france"),
        city("cairo", CAIRO, "Cairo", "france"),
        site("pyramids", PYRAMIDS, "Pyramids, 21 July 1798", "Battle of the Pyramids", "Q332543"),
        site("nile", NILE_BAY, "Aboukir Bay, 1–3 Aug 1798", "Battle of the Nile", "Q243979"),
        city("acre", ACRE, "Acre (repelled the French, 1799)", "coalition"),
        region("fear-east", "spread", "The Great Fear: Franche-Comté and the Rhône", "france", FEAR_EAST),
        region("fear-west", "spread", "The Great Fear: Ruffec and the west", "france", FEAR_WEST),
        region("lowlands-1792", "extent", "Austrian Netherlands overrun, Nov 1792", "france", LOWLANDS_1792),
        region("vendee-militaire", "front", "The Vendée militaire", "counter", VENDEE_MILITAIRE),
        region("federalist-cities", "front", "Federalist revolt, summer 1793", "france", FEDERALIST),
        march("october-march", "March on Versailles, 5–6 October 1789", "france", _line(PARIS_VERSAILLES), kind="road"),
        march("flight-route", "The royal flight, 20–21 June 1791", "counter", _line(FLIGHT), kind="road"),
        march("flight-planned", "Intended road to Montmédy", "counter", _line(FLIGHT_PLANNED), kind="road"),
        march("return-route", "Return to Paris, June 1791", "france", _line(RETURN), kind="road"),
        march("prussian-advance", "Brunswick's advance, 1792", "coalition", _line(PRUSSIANS)),
        march("vendee-raid", "The Vendée's march to Granville and back, 1793", "counter", _line(VENDEE_RAID, VENDEE_BACK)),
        march("italy-route", "Bonaparte in Italy, 1796–97", "france", _line(ITALY)),
        march("egypt-sea", "Toulon to Alexandria, 1798", "france", _sea(MED_OUT), kind="voyage"),
        march("egypt-march", "Alexandria to the Pyramids, 1798", "france", _line(EGYPT_MARCH)),
        march("home-sea", "Return from Egypt, 1799", "france", _sea(HOME_1799), kind="voyage"),
        march("to-paris", "To Paris, October 1799", "france", _line(TO_PARIS_1799), kind="road"),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        chronicle={"slug": CHRONICLE},
        slug="french-revolution",
        kind="event",
        entity={"name": "French Revolution", "wikidata": "Q6534"},
        title="The French Revolution, 1789–1799",
        date_label="1789–1799",
        year=1789,
        period={"start": {"year": 1789, "month": 5}, "end": {"year": 1799, "month": 11}},
        camera={"center": [2.5, 47.0], "zoom": 5.0},
        intro=(
            "The French Revolution began with the Estates-General at Versailles in the spring of 1789 and ended, by the "
            "usual reckoning, with the coup of 18 Brumaire in November 1799. In ten years France lost its old kingdom, "
            "tried a constitutional monarchy, killed its king and became a republic, fought most of Europe, and handed "
            "power to a general. This map follows the Revolution in seventeen steps across the country and its borders: "
            "Versailles and Paris, the Great Fear in the villages, the march of the market women, the royal flight to "
            "Varennes, the war and the stand at Valmy, the risings of the Vendée and the federalist cities, the Terror, "
            "Fleurus, the Directory, and Bonaparte in Italy and Egypt. The shaded areas and most routes are reconstructions."
        ),
        outcome="On 9 November 1799 the Directory was replaced by a Consulate of three, Napoleon Bonaparte, Sieyès and Roger Ducos, and most historians end the Revolution there.",
        uncertainty=(
            "Figures and dates differ between accounts. The Bastille dead are given as 83 attackers, as 94 deaths, or as 98 "
            "attackers and one defender, counting those who died of wounds. Louis XVI's sentence is given as 361 votes for death, "
            "288 against and 72 for death with delaying conditions, and as a majority of one vote. The Republic is dated 22 "
            "September 1792, or one day after Valmy. The siege of Lyon began on 9 August 1793, or on 7 August; Toulon was "
            "delivered to the allies when their fleet arrived on 28 August, or surrendered to them on 18 August. The Vendéans' "
            "decisive defeat of 23 December 1793 is placed at Savenay or at Le Mans, and La Jaunaye is dated 15 February 1795 "
            "or December 1794. Beyond the 16,594 official death sentences, an estimated ten to twenty thousand were executed "
            "without trial or died awaiting trial; another account says 40,000 may have, from September 1793 to July 1794. The "
            "Terror's start is also put at 10 March or 5 September 1793, the September Massacres of 1792 or July 1789. The "
            "Directory took office on 26 October or in November 1795. The landing in Egypt is dated 28 June or 1 July 1798. "
            "Every march route, sea voyage and landfall is a reconstruction joining named places; the shaded areas are hulls "
            "around named towns, not borders; the Neerwinden and Montenotte sites are approximate."
        ),
        legend=[
            {"swatch": "#1d4ed8", "label": "Revolution and Republic (reconstructed routes)", "style": "line"},
            {"swatch": "#b45309", "label": "Crown and counter-revolution", "style": "line"},
            {"swatch": "#b91c1c", "label": "Coalition powers", "style": "line"},
        ],
        sources=[
            {"title": "French Revolution — Wikipedia", "url": "https://en.wikipedia.org/wiki/French_Revolution", "kind": "web"},
            {"title": "Flight to Varennes — Wikipedia", "url": "https://en.wikipedia.org/wiki/Flight_to_Varennes", "kind": "web"},
            {"title": "Great Fear — Wikipedia", "url": "https://en.wikipedia.org/wiki/Great_Fear", "kind": "web"},
            {"title": "War in the Vendée — Wikipedia", "url": "https://en.wikipedia.org/wiki/War_in_the_Vend%C3%A9e", "kind": "web"},
            {"title": "Reign of Terror — Wikipedia", "url": "https://en.wikipedia.org/wiki/Reign_of_Terror", "kind": "web"},
            {"title": "French invasion of Egypt and Syria — Wikipedia", "url": "https://en.wikipedia.org/wiki/French_invasion_of_Egypt_and_Syria", "kind": "web"},
            {"title": "Coup of 18 Brumaire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Coup_of_18_Brumaire", "kind": "web"},
            {"title": "Storming of the Bastille — Wikipedia", "url": "https://en.wikipedia.org/wiki/Storming_of_the_Bastille", "kind": "web"},
            {"title": "Battle of Valmy — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Valmy", "kind": "web"},
            {"title": "Federalist revolts — Wikipedia", "url": "https://en.wikipedia.org/wiki/Federalist_revolts", "kind": "web"},
            {"title": "Siege of Lyon — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Lyon", "kind": "web"},
            {"title": "Siege of Toulon (1793) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Toulon_(1793)", "kind": "web"},
            {"title": "Battle of Fleurus (1794) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Fleurus_(1794)", "kind": "web"},
            {"title": "Treaty of Campo Formio — Wikipedia", "url": "https://en.wikipedia.org/wiki/Treaty_of_Campo_Formio", "kind": "web"},
            {"title": "Napoleon — Wikipedia", "url": "https://en.wikipedia.org/wiki/Napoleon", "kind": "web"},
        ],
        sides=[
            {"id": "france", "name": "The Revolution and the Republic", "color": "#1d4ed8", "polity": {"name": "French First Republic", "wikidata": "Q58296"},
             "commanders": [{"name": "Maximilien Robespierre", "wikidata": "Q44197", "role": "Committee of Public Safety"},
                            {"name": "Napoleon", "wikidata": "Q517", "role": "Italy, Egypt, Brumaire"},
                            {"name": "Jean-Baptiste Jourdan", "wikidata": "Q250003", "role": "victor at Fleurus"}]},
            {"id": "counter", "name": "The crown and the counter-revolution", "color": "#b45309", "polity": {"name": "Kingdom of France", "wikidata": "Q70972"},
             "commanders": [{"name": "Louis XVI", "wikidata": "Q7732", "role": "king, executed 1793"}]},
            {"id": "coalition", "name": "The coalition powers", "color": "#b91c1c", "polity": {"name": "Habsburg monarchy", "wikidata": "Q153136"},
             "commanders": []},
        ],
        units=[
            {"id": "louis", "side": "counter", "kind": "group", "label": "Louis XVI and the royal family"},
            {"id": "crowd", "side": "france", "kind": "group", "label": "The women of Paris"},
            {"id": "bouille", "side": "counter", "kind": "army", "label": "Bouillé's troops at Montmédy"},
            {"id": "prussians", "side": "coalition", "kind": "army", "label": "Brunswick's Prussians"},
            {"id": "dumouriez", "side": "france", "kind": "army", "label": "Dumouriez's army"},
            {"id": "kellermann", "side": "france", "kind": "army", "label": "Kellermann's army"},
            {"id": "vendean", "side": "counter", "kind": "army", "label": "Catholic and Royal Army"},
            {"id": "lyon-siege", "side": "france", "kind": "army", "label": "Republican army before Lyon"},
            {"id": "toulon-siege", "side": "france", "kind": "army", "label": "Republican army before Toulon"},
            {"id": "allied-fleet", "side": "coalition", "kind": "fleet", "label": "Anglo-Spanish fleet"},
            {"id": "jourdan", "side": "france", "kind": "army", "label": "Jourdan's army"},
            {"id": "coburg", "side": "coalition", "kind": "army", "label": "Coburg's army"},
            {"id": "bonaparte-italy", "side": "france", "kind": "army", "label": "Army of Italy"},
            {"id": "egypt-fleet", "side": "france", "kind": "fleet", "label": "French fleet from Toulon"},
            {"id": "egypt-army", "side": "france", "kind": "army", "label": "Army of the Orient"},
            {"id": "nelson", "side": "coalition", "kind": "fleet", "label": "Nelson's fleet"},
            {"id": "bonaparte-1799", "side": "france", "kind": "expedition", "label": "Bonaparte sails home"},
            {"id": "bonaparte-paris", "side": "france", "kind": "group", "label": "Bonaparte in Paris"},
        ],
        features=features,
    )
