"""The Hundred Years' War, 1337-1453 - map story builder (schema 3, war).

Whole-war scale: English-held France as one region whose shape changes from
step to step (Gascony, Calais, the Brétigny gains, the Lancastrian conquest of
Normandy and Paris, the collapse of 1449-53), the chevauchées and marches as
growing routes, point armies and fleets, and the two crowns linked with
`show=True` so the player outlines them from OpenHistoricalMap.

Anchors: battle sites from each battle's Wikidata P625 (Agincourt and Crécy
agree with their own map stories); towns from OSM through `places`. Facts from
the Wikipedia articles "Hundred Years' War", "Black Prince's chevauchée of
1356", "Siege of Orléans (1428-1429)", "Battle of Agincourt", "Battle of
Sluys", "Treaty of Brétigny" and "Bertrand du Guesclin", read through
`research`. All routes and the shaded areas are reconstructions
(`conjectural`): the sources name towns, not borders or roads.
"""

from pipeline.map_stories.geo import buffer_ring, hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
CALAIS = (1.85384, 50.95248)
ABBEVILLE = (1.8337, 50.10608)
EU = (1.41757, 50.04917)
BLANCHETAQUE = (1.68333, 50.16667)     # Battle of Blanchetaque P625
CRECY = (1.88778, 50.25639)            # Battle of Crécy P625
AGINCOURT = (2.14139, 50.46333)        # Battle of Agincourt P625
BETHENCOURT = (2.9639, 49.79589)
PERONNE = (2.93235, 49.92908)
ARRAS = (2.77722, 50.29105)
SLUYS = (3.375, 51.35)                 # Battle of Sluys P625
ST_VAAST = (-1.26622, 49.5877)
CHERBOURG = (-1.62496, 49.64253)
CAEN = (-0.36356, 49.18134)
BAYEUX = (-0.70247, 49.27646)
FALAISE = (-0.19991, 48.89647)
HARFLEUR = (0.14, 49.494)              # Siege of Harfleur P625
ROUEN = (1.09397, 49.44046)
VERNEUIL = (0.94, 48.755)              # Battle of Verneuil P625
POISSY = (2.04263, 48.92742)
PARIS = (2.32004, 48.85889)
MEAUX = (2.87735, 48.95827)
CHARTRES = (1.48814, 48.44386)
BRETIGNY = (1.57116, 48.42086)         # Treaty of Brétigny P625
REIMS = (4.03193, 49.25779)
TROYES = (4.07463, 48.29716)
AUXERRE = (3.57058, 47.79613)
ORLEANS = (1.90889, 47.9025)           # Siege of Orléans P625
PATAY = (1.69583, 48.0483)             # Battle of Patay P625
BAUGE = (-0.105, 47.541)               # Battle of Baugé P625
COMPIEGNE = (2.82222, 49.41417)        # Siege of Compiègne P625
FORMIGNY = (-0.89778, 49.33722)        # Battle of Formigny P625
COCHEREL = (1.342, 49.059)             # Battle of Cocherel P625
AURAY = (-2.98139, 47.6686)            # Battle of Auray P625
VANNES = (-2.75991, 47.65868)
PONTVALLAIN = (0.20694, 47.76889)      # Battle of Pontvallain P625
LA_ROCHELLE = (-1.15, 46.1667)         # Battle of La Rochelle P625 (the sea off the port)
LA_ROCHELLE_TOWN = (-1.1516, 46.15973)
POITIERS_TOWN = (0.3402, 46.58026)
POITIERS = (0.40333, 46.52222)         # Battle of Poitiers P625
BORDEAUX = (-0.58004, 44.84123)
BERGERAC = (0.48753, 44.85346)
AGEN = (0.61761, 44.20158)
PAU = (-0.36857, 43.29575)
DAX = (-1.05188, 43.70841)
BAYONNE = (-1.47367, 43.49451)
PERIGUEUX = (0.71604, 45.18402)
ANGOULEME = (0.15619, 45.64845)
LIMOGES = (1.26448, 45.83542)
TOULOUSE = (1.44424, 43.60446)
AVIGNONET = (1.78777, 43.36388)
CASTELNAUDARY = (1.95335, 43.3192)
CARCASSONNE = (2.34911, 43.21304)
NARBONNE = (3.00419, 43.18378)
BOURGES = (2.39913, 47.08117)
VIERZON = (2.06914, 47.22175)
MOULINS = (3.33317, 46.56605)
NAJERA = (-2.7, 42.4275)               # Battle of Nájera P625
CASTILLON = (-0.01889, 44.85167)       # Battle of Castillon P625
SOUTHAMPTON = (-1.40419, 50.90253)
ORWELL = (1.45, 51.85)                 # conjectural: the English fleet's departure, 1340
NEVILLES_CROSS = (-1.59333, 54.7725)   # Battle of Neville's Cross P625

# ── routes: waypoints in marching order ─────────────────────────────────────
R_SLUYS = [ORWELL, (2.4, 51.75), (3.0, 51.5), SLUYS]
R_CRECY = [ST_VAAST, (-1.33, 49.42), (-1.2, 49.22), (-0.75, 49.17), CAEN, (0.2, 49.2), (0.8, 49.3), (1.15, 49.3), (1.6, 49.1), POISSY, (1.95, 49.55),
           (1.75, 49.95), BLANCHETAQUE, CRECY]
R_CALAIS = [CRECY, (1.8, 50.5), (1.7, 50.78), CALAIS]
R_BP_1355 = [BORDEAUX, AGEN, TOULOUSE, AVIGNONET, CASTELNAUDARY, CARCASSONNE, NARBONNE]
R_BP_1356 = [BERGERAC, PERIGUEUX, LIMOGES, (1.9, 46.5), BOURGES, VIERZON, (1.3, 47.0), (0.9, 46.8), POITIERS]
R_BP_BACK = [POITIERS, ANGOULEME, BORDEAUX]
R_REIMS_1359 = [CALAIS, ARRAS, (3.2, 49.8), REIMS, (3.2, 49.0), PARIS, CHARTRES, BRETIGNY]
R_CASTILE = [BORDEAUX, BAYONNE, (-1.7, 43.25), (-2.2, 42.9), NAJERA]
R_GAUNT = [CALAIS, (2.2, 49.9), (3.0, 49.0), (3.3, 48.0), (3.4, 47.0), MOULINS, (3.0, 45.9), (2.0, 45.5), (1.5, 45.4),
           PERIGUEUX, BORDEAUX]
R_AGINCOURT = [HARFLEUR, (0.6, 49.75), EU, (1.8, 49.85), (2.4, 49.8), BETHENCOURT, (2.8, 50.15), (2.3, 50.35), AGINCOURT]
R_ORLEANS_REIMS = [ORLEANS, PATAY, (2.3, 47.85), AUXERRE, TROYES, REIMS]
R_TALBOT_1453 = [BORDEAUX, (-0.3, 44.85), CASTILLON]


CHRONICLE = "hundred-years-war-hussites-and-late-medieval-europe-c-1350-1456-ce"
CHRONICLE_ENTRIES = {
    "black-prince": 5, "bretigny": 13, "breton-castile": 20, "war-resumes": 23, "gaunt": 27,
    "truces": 47, "agincourt": 70, "troyes": 81, "orleans": 92, "reims-coronation": 96,
    "burgundy-turns": 105, "normandy-lost": 115, "bordeaux": 117, "castillon": 118,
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


def _hull(*pts, km: float = 25) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── regions: the English-held part of France, as schematic hulls ─────────────
GASCONY = _hull(BAYONNE, DAX, BORDEAUX, BERGERAC, AGEN, PAU, km=22)
CALAIS_PALE = _hull(CALAIS, (1.85, 50.85), (2.1, 50.88), (2.0, 50.78), km=9)
PONTHIEU = _hull(ABBEVILLE, (1.95, 50.6), (2.1, 50.85), km=14)
AQUITAINE_1360 = merge_rings(
    GASCONY,
    _hull(LA_ROCHELLE_TOWN, POITIERS_TOWN, LIMOGES, PERIGUEUX, BERGERAC, BORDEAUX, ANGOULEME, km=22),
    _hull(AGEN, (1.7, 44.5), PERIGUEUX, km=22),
    CALAIS_PALE,
    PONTHIEU,
)
AQUITAINE_1372 = merge_rings(GASCONY, _hull(BORDEAUX, PERIGUEUX, BERGERAC, ANGOULEME, km=18), CALAIS_PALE)
STRIP_1380 = merge_rings(_hull(BORDEAUX, BAYONNE, DAX, km=22), CALAIS_PALE)
NORMANDY = merge_rings(
    _hull(CAEN, BAYEUX, FALAISE, ROUEN, VERNEUIL, (0.2, 49.2), km=25),
    _hull(CHERBOURG, BAYEUX, (-1.3, 49.2), km=15),
    buffer_ring(HARFLEUR, 12),
)
PARIS_BASIN = _hull(ROUEN, POISSY, PARIS, MEAUX, CHARTRES, VERNEUIL, km=25)
HARFLEUR_1415 = buffer_ring(HARFLEUR, 12)
PEAK_1420 = merge_rings(NORMANDY, PARIS_BASIN, GASCONY, CALAIS_PALE)
AFTER_ARRAS = merge_rings(NORMANDY, GASCONY, CALAIS_PALE)
AFTER_FORMIGNY = merge_rings(GASCONY, CALAIS_PALE)

ENGLAND = ("Kingdom of England", "Q179876")
FRANCE = ("Kingdom of France", "Q70972")
BRITTANY = ("Duchy of Brittany", "Q71747")
BURGUNDY = ("Duchy of Burgundy", "Q4712")


def polities(england_role: str | None = None, france_role: str | None = None) -> list[dict]:
    return [ent(*ENGLAND, role=england_role, show=True), ent(*FRANCE, role=france_role, show=True)]


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    # 1 ── 1337-1340
    st.step("homage-ends", "Gascony confiscated, a crown claimed", "May 1337 - early 1340", """
        The war grew out of a feudal quarrel. Edward III of England held Gascony, the last scrap of the old
        Aquitaine, as a vassal of the French crown, and in May 1337 Philip VI's council declared the duchy
        forfeit because Edward had broken his obligations as a vassal and sheltered Philip's "mortal enemy"
        Robert d'Artois. Edward answered by challenging
        Philip's right to the throne itself, which he claimed through his mother Isabella, daughter of
        Philip IV. In January 1340 the great Flemish towns of Ghent, Ypres and Bruges proclaimed him king of
        France, and he took the title and the arms. Flanders mattered because its cloth towns depended on English
        wool, and English governments raised large sums by taxing it.""",
        date=when(1337, 5, end=(1340, 1)), camera={"center": [1.0, 47.6], "zoom": 4.4},
        entities=polities("claims the French crown, 1340", "confiscates Gascony, 1337")
        + [ent("Edward III of England", "Q129247", role="claimant through his mother"),
           ent("Philip VI of France", "Q170586", role="first Valois king"),
           ent("House of Valois", "Q182135", role="the French dynasty"),
           ent("House of Plantagenet", "Q106151", role="the English dynasty")])
    st.state("english-france", active=True, area=GASCONY)
    for fid in ("bordeaux", "calais", "paris"):
        st.state(fid, active=True)
    st.note(offset(BORDEAUX, east=-120_000, north=45_000), "Gascony taken into the French king's hands, May 1337", "event")

    # 2 ── June 1340 - 1345
    st.step("sluys", "Sluys and the Breton succession", "June 1340 - 1345", """
        On 22 June 1340 Edward sailed for the Flemish coast and lay off the Zwin estuary next day, where the
        French fleet had drawn up in a defensive formation off Sluis. The English pretended to withdraw,
        then, when the wind turned in the late afternoon, attacked with wind and sun behind them and all but
        destroyed the French on 24 June. The victory gave England command of the Channel and kept France
        from invading. Edward's
        money soon ran out, but in 1341 the death of the Duke of Brittany set his half-brother John of
        Montfort against Charles of Blois, and the two kings took sides. Vannes changed hands several times,
        and the English-backed Montfort did not win the duchy until 1364.""",
        date=when(1340, 6, end=(1345,)), camera={"center": [0.5, 49.6], "zoom": 5.0},
        entities=polities() + [ent("Battle of Sluys", "Q871366", role="French fleet destroyed, 24 June 1340"),
                               ent("Duchy of Brittany", "Q71747", role="succession war from 1341", show=True)])
    st.state("sluys", active=True, state="contested")
    st.state("vannes", active=True, state="contested")
    st.state("sluys-fleet", active=True, line=_sea(R_SLUYS))
    st.put("english-fleet", start=ORWELL, move="sail", via=R_SLUYS[1:-1], at=offset(SLUYS, east=-9_000, north=-6_000), mlabel="22-23 June 1340")
    conj()
    st.note(offset(VANNES, east=40_000, north=25_000), "Vannes changes hands several times", "event")

    # 3 ── July-August 1346
    st.step("crecy", "Across Normandy to Crécy", "July - 26 August 1346", """
        In July 1346 Edward landed on the Cotentin at St Vaast and took Caen in a single day. Philip raised a
        great army, and Edward marched north, pillaging, until he found the Seine crossings broken. He went
        south, dangerously close to Paris, until at Poissy his carpenters mended a half-wrecked bridge.
        He then turned for Flanders and crossed the Somme by the tidal ford at Blanchetaque, leaving Philip
        stranded behind him. Unable to shake off the French, he made a stand, and at Crécy on 26 August his
        longbowmen broke an assault that Philip had let loose before his army was ready. The defeat was a
        disaster for France.""",
        date=when(1346, 7, end=(1346, 8, 26)), camera={"center": [0.8, 49.7], "zoom": 6.0},
        entities=polities() + [ent("Battle of Crécy", "Q27759", role="English victory, 26 August 1346"),
                               ent("Battle of Caen (1346)", "Q2076444", role="taken in one day"),
                               ent("Battle of Blanchetaque", "Q611827", role="Somme ford crossed, 24 August")])
    st.hide("english-fleet")
    st.state("sluys-fleet", active=False)
    st.state("sluys", state=None)
    st.state("vannes", active=False)
    st.state("edward-1346", active=True, line=_line(R_CRECY))
    st.state("crecy", active=True, state="contested")
    st.put("edward", at=offset(ST_VAAST, east=-2_000, north=-3_000))
    st.put("edward", move="march", via=R_CRECY[1:-1], at=offset(CRECY, east=-4_000, north=2_000), mlabel="St Vaast to the Somme", state="engaged")
    conj()
    st.put("philip-vi", at=offset(PARIS, east=0, north=8_000))
    st.put("philip-vi", move="advance", via=[(2.1, 49.6), (1.9, 50.0)], at=offset(CRECY, east=6_000, north=-4_000), state="routed")
    conj()
    st.note(offset(POISSY, east=-70_000, north=10_000), "Seine bridges broken; Poissy bridge mended", "event")

    # 4 ── September 1346 - August 1347
    st.step("calais", "Calais and Neville's Cross", "September 1346 - August 1347", """
        Philip appealed to his Scottish allies, and David II invaded northern England, but he was beaten and
        taken prisoner at Neville's Cross on 17 October 1346, which greatly reduced the threat from
        Scotland. In France Edward moved north unopposed to the Channel and laid siege to Calais, which fell
        after eleven months, in August 1347. The town became an important strategic asset: a place where
        English troops could be kept safely in northern France. It stayed in English hands long after the
        rest of the conquests were lost, until 1558. The Black Death reached Paris in 1348, and a truce and
        the plague held the fighting in check for years.""",
        date=when(1346, 9, end=(1347, 8, 3)), camera={"center": [0.6, 52.7], "zoom": 5.4},
        entities=polities("holds Calais from 1347") + [ent("Siege of Calais", "Q676340", role="4 September 1346 - 3 August 1347"),
                                                       ent("Battle of Neville's Cross", "Q2204399", role="David II of Scotland captured")])
    st.state("crecy", state=None)
    st.state("edward-1346", line=_line(R_CRECY, R_CALAIS))
    st.state("calais", state="captured", held_by="england", label="Calais (English from 1347)")
    st.state("english-france", area=merge_rings(GASCONY, CALAIS_PALE))
    st.hide("philip-vi")
    st.put("edward", move="march", via=R_CALAIS[1:-1], at=offset(CALAIS, east=-8_000, north=-6_000), mlabel="siege of Calais", state="ready")
    st.note(NEVILLES_CROSS, "Neville's Cross: David II taken, 17 Oct 1346", "event")

    # 5 ── autumn 1355 - 19 September 1356
    st.step("black-prince", "The Black Prince's raids and Poitiers", "Autumn 1355 - 19 September 1356", """
        In 1355 Edward's son, the Black Prince, rode out of Gascony and plundered Avignonet, Castelnaudary,
        Carcassonne and Narbonne, a round trip of some 1,086 kilometres. In August 1356 he set out again from
        Bergerac with about 6,000 men, hoping to meet two other English forces on the Loire, and ravaged
        Auvergne, Limousin and Berry but could not take Bourges. By September he faced King John II's much
        larger army alone. At Poitiers on 19 September the French attacked in four waves and each was beaten
        off; a mounted flank attack under the captal de Buch trapped the last, and John and one of his sons
        were taken, with 2,000 to 3,000 men-at-arms. About 2,500 French men-at-arms were killed; the dead
        among the common soldiers were 3,300 by English accounts and 700 by French ones.""",
        date=when(1355, 10, end=(1356, 9, 19)), camera={"center": [1.5, 45.6], "zoom": 5.4},
        entities=polities() + [ent("Edward the Black Prince", "Q184854", role="Anglo-Gascon commander"),
                               ent("Black Prince's chevauchée of 1356", "Q2963045", role="4 August - 2 October 1356"),
                               ent("Battle of Poitiers", "Q201692", role="King John II captured"),
                               ent("John II of France", "Q169992", role="captured at Poitiers")])
    st.hide("edward")
    st.state("edward-1346", active=False)
    st.state("calais", state="held", held_by="england", label="Calais")
    st.state("bp-1355", active=True, line=_line(R_BP_1355))
    st.state("bp-1356", active=True, line=_line(R_BP_1356))
    st.state("poitiers", active=True, state="contested")
    st.put("black-prince", at=offset(BERGERAC, east=-3_000, north=2_000))
    st.put("black-prince", move="march", via=R_BP_1356[1:-1], at=offset(POITIERS, east=3_000, north=-3_000), mlabel="1356: towards Bourges, then Poitiers", state="engaged")
    conj()
    st.put("john-ii", start=offset(PARIS, east=-30_000, north=-30_000), move="advance", via=[(1.5, 47.3), (0.8, 47.0)], at=offset(POITIERS, east=-6_000, north=6_000), state="routed")
    conj()

    # 6 ── 1359-1360
    st.step("bretigny", "Reims, Black Monday and Brétigny", "1359 - October 1360", """
        With John a prisoner, Edward invaded for the third and last time hoping for the crown. The regent,
        the Dauphin, refused to fight in the field. Edward chose Reims for his coronation, but the townsmen
        had strengthened their walls and held out through five weeks of siege. He moved on Paris, withdrew
        after skirmishes in the suburbs, and went on towards Chartres. At Easter 1360 a freak hailstorm on
        the camp killed over 1,000 of his men, and he agreed to talk. The Treaty of Brétigny, drawn up on
        8 May and ratified at Calais in October, gave him a larger Aquitaine and dropped his claim to the
        crown; he gave up Normandy, Touraine, Anjou and Maine. John's ransom was three million crowns.""",
        date=when(1359, end=(1360, 10, 24)), camera={"center": [2.2, 47.4], "zoom": 5.0},
        entities=polities("peak of the Edwardian gains", "John II a prisoner in England")
        + [ent("Treaty of Brétigny", "Q1334924", role="8 May 1360"), ent("Edward III of England", "Q129247", role="third invasion; renounced the crown"),
           ent("John II of France", "Q169992", role="ransom of three million crowns")])
    st.hide("black-prince")
    st.hide("john-ii")
    st.state("poitiers", state=None)
    st.state("bp-1355", active=False)
    st.state("bp-1356", active=False)
    st.state("edward-1359", active=True, line=_line(R_REIMS_1359))
    st.state("bretigny", active=True, state="contested")
    st.state("reims", active=True, state="held")
    st.state("english-france", area=AQUITAINE_1360)
    st.put("edward", start=offset(CALAIS, east=-8_000, north=-6_000), move="march", via=R_REIMS_1359[1:-1], at=offset(BRETIGNY, east=-6_000, north=4_000), mlabel="Reims, Paris, Chartres")
    conj()
    st.note(offset(REIMS, east=40_000, north=25_000), "Reims holds for five weeks: no coronation", "event")

    # 7 ── 1364-1367
    st.step("breton-castile", "Cocherel, Auray and Nájera", "1364 - 1367", """
        John II died in London in 1364 and Charles V succeeded him. Days before the coronation, on 16 May,
        his forces crushed the Navarrese, who had tried to exploit the king's captivity, at Cocherel, and
        later that year the Breton war ended with John of Montfort in the duchy. In 1366 Castile's civil war
        drew in both crowns: Charles lent Henry of Trastámara 12,000 men under Bertrand du Guesclin, while
        the Black Prince, now ruling Aquitaine, led an Anglo-Gascon army over the Pyrenees and restored
        Peter at Nájera. Castile never paid. To cover his debts the prince put a hearth tax on Aquitaine,
        and the Gascon lords began to appeal to Paris.""",
        date=when(1364, 5, end=(1367, 4)), camera={"center": [-1.0, 45.4], "zoom": 5.0},
        entities=polities() + [ent("Charles V of France", "Q167782", role="king from 1364"),
                               ent("Bertrand du Guesclin", "Q314905", role="led the force for Trastámara"),
                               ent("Battle of Cocherel", "Q2602904", role="16 May 1364"),
                               ent("Battle of Auray", "Q1062615", role="29 September 1364"),
                               ent("Battle of Nájera", "Q1631158", role="3 April 1367"),
                               ent("Duchy of Brittany", "Q71747", role="Montfort wins the duchy", show=True)])
    st.hide("edward")
    st.state("reims", state=None)
    st.state("bretigny", state=None)
    st.state("edward-1359", active=False)
    st.state("cocherel", active=True)
    st.state("auray", active=True)
    st.state("najera", active=True, state="contested")
    st.state("castile-march", active=True, line=_line(R_CASTILE))
    st.put("black-prince", start=offset(BORDEAUX, east=4_000, north=3_000), move="march", via=R_CASTILE[1:-1], at=offset(NAJERA, east=-5_000, north=3_000), mlabel="1367: over the Pyrenees")
    conj()

    # 8 ── 1369-1372
    st.step("war-resumes", "The war resumes: Du Guesclin's recovery", "1369 - June 1372", """
        When the Gascon lords appealed, the Black Prince answered that he would come to Paris with sixty
        thousand men, and war broke out again. Charles V declared the English fiefs forfeit, and by the end
        of 1369 Aquitaine was in revolt. Du Guesclin, recalled from Castile and made Constable on 2 October
        1370, defeated the remnant of Robert Knolles' army at Pontvallain that December and then
        reconquered Poitou and Saintonge, and the sick Black Prince went home in January 1371. In June 1372
        a Castilian fleet, allied to France, burned or captured the whole English fleet off La Rochelle
        and took its commander, the Earl of Pembroke. Du Guesclin's strategy was to avoid pitched battle and strike weak columns.""",
        date=when(1369, end=(1372, 6, 23)), camera={"center": [0.0, 46.4], "zoom": 5.4},
        entities=polities("loses Aquitaine piecemeal", "Charles V's reconquest")
        + [ent("Bertrand du Guesclin", "Q314905", role="Constable of France, 2 October 1370"),
           ent("Battle of Pontvallain", "Q2889660", role="4 December 1370"),
           ent("Battle of La Rochelle", "Q518005", role="Castilian-French naval victory, 1372"),
           ent("Edward the Black Prince", "Q184854", role="returned to England, January 1371")])
    st.hide("black-prince")
    st.state("cocherel", state=None)
    st.state("auray", state=None)
    st.state("najera", state=None)
    st.state("castile-march", active=False)
    st.state("pontvallain", active=True)
    st.state("la-rochelle", active=True, state="contested")
    st.state("english-france", area=AQUITAINE_1372)
    st.put("du-guesclin", at=offset(PONTVALLAIN, east=-8_000, north=-5_000))
    st.put("du-guesclin", move="advance", via=[(-0.4, 46.6)], at=offset(LA_ROCHELLE_TOWN, east=20_000, north=18_000), mlabel="Poitou and Saintonge")
    conj()
    st.note(offset(LA_ROCHELLE, east=-90_000, north=15_000), "1372: English fleet lost, Pembroke taken", "capture")

    # 9 ── August-December 1373
    st.step("gaunt", "John of Gaunt's march across France", "August - December 1373", """
        In August 1373 John of Gaunt left Calais with about 9,000 men and 30,000 horses, together with the
        Duke of Brittany, on a raid that carried him through the heart of France. Charles V forbade his
        commanders to give battle: instead they shadowed the column and fell on detachments that went out
        to forage. In October the English were pinned against the Allier by four French forces and escaped
        over the bridge at Moulins, losing all their baggage and loot. The crossing of the Limousin plateau
        in worsening weather killed men and horses in numbers, and many soldiers threw away their armour.
        The survivors reached Bordeaux in December, starving, with less than half of their horses. The
        march was a feat of endurance and a military failure.""",
        date=when(1373, 8, end=(1373, 12)), camera={"center": [2.0, 47.0], "zoom": 5.0},
        entities=polities() + [ent("Charles V of France", "Q167782", role="refused pitched battle")])
    st.hide("du-guesclin")
    st.state("pontvallain", state=None)
    st.state("la-rochelle", state=None)
    st.state("gaunt-march", active=True, line=_line(R_GAUNT))
    st.put("gaunt", at=offset(CALAIS, east=-6_000, north=-8_000))
    st.put("gaunt", move="march", via=R_GAUNT[1:-1], at=offset(BORDEAUX, east=5_000, north=6_000), mlabel="Calais to Bordeaux, five months")
    conj()
    st.put("french-shadow", at=offset(MOULINS, east=-15_000, north=15_000))
    st.put("french-shadow", move="march", via=[(3.0, 46.2), (2.2, 45.7)], at=offset(LIMOGES, east=25_000, north=8_000), mlabel="shadows, never fights")
    conj()
    st.note(offset(MOULINS, east=-30_000, north=-30_000), "Allier crossing at Moulins: baggage lost", "event")

    # 10 ── 1380-1414
    st.step("truces", "Truces, madness and civil war", "1380 - 1414", """
        By 1378 Du Guesclin and Charles V had won back most of what Brétigny had given away, leaving the
        English few cities. Both died in 1380 and the throne passed to Charles VI, aged eleven. Taxes
        brought revolts, and in 1386 a huge invasion fleet gathered at Sluis never sailed. England too
        tired of the cost, and on 18 June 1389 the Truce of Leulinghem began a long lull. In 1392 Charles
        VI went mad, and the Duke of Burgundy and the Duke of Orléans fought for the regency; Orléans was
        murdered and by 1410 Armagnacs and Burgundians were each seeking English help. In England Richard II
        was deposed in 1399 and Henry IV faced Owain Glyndŵr in Wales.""",
        date=when(1380, end=(1414,)), camera={"center": [1.5, 48.6], "zoom": 4.6},
        entities=polities("a few holdings and a long truce", "civil war between Armagnacs and Burgundians")
        + [ent("Charles V of France", "Q167782", role="died 1380"), ent("Duchy of Burgundy", "Q4712", role="rival of the Orléans party")])
    st.hide("gaunt")
    st.hide("french-shadow")
    st.state("gaunt-march", active=False)
    st.state("english-france", area=STRIP_1380)

    # 11 ── August-October 1415
    st.step("agincourt", "Harfleur and Agincourt", "August - 25 October 1415", """
        Henry V, whose claims the French had rejected and, the English felt, mocked, landed near the Seine
        in August 1415 and besieged Harfleur, which held out longer than expected and surrendered on 22
        September. With the season
        nearly gone he led some 9,000 of his survivors north-east towards Calais, a march that was also a
        defiance. The French held the Somme and forced him south to the fords at Béthencourt and Voyennes,
        and he covered some 420 kilometres in two and a half weeks, hungry and sick. At Agincourt on 25
        October his archers and dismounted men-at-arms beat a much larger French army, which cost
        France roughly 6,000 dead, many of them great nobles.""",
        date=when(1415, 8, end=(1415, 10, 25)), camera={"center": [1.5, 49.9], "zoom": 6.3},
        entities=polities("Henry V invades", "Armagnac nobility destroyed")
        + [ent("Battle of Agincourt", "Q188495", role="English victory, 25 October 1415"),
           ent("Siege of Harfleur", "Q815148", role="22 September 1415"),
           ent("Henry V of England", "Q131581", role="leads the army")])
    st.state("agincourt", active=True, state="contested")
    st.state("harfleur", active=True, state="captured", held_by="england", label="Harfleur (taken 22 Sept 1415)")
    st.state("henry-march", active=True, line=_line(R_AGINCOURT))
    st.state("english-france", area=merge_rings(STRIP_1380, HARFLEUR_1415))
    st.put("henry-v", at=offset(HARFLEUR, east=-10_000, north=-6_000))
    st.put("henry-v", move="march", via=R_AGINCOURT[1:-1], at=offset(AGINCOURT, east=-3_000, north=-2_000), mlabel="8 Oct: march for Calais", state="engaged")
    conj()
    st.put("french-1415", at=offset(ROUEN, east=0, north=6_000))
    st.put("french-1415", move="advance", via=[(1.9, 49.9), (2.5, 50.1)], at=offset(AGINCOURT, east=5_000, north=5_000), state="routed")
    conj()
    st.note(offset(AGINCOURT, east=40_000, north=25_000), "About 6,000 French dead; 40% of the nobility", "death")

    # 12 ── 1417-1422
    st.step("troyes", "Normandy conquered; the Treaty of Troyes", "1417 - 1422", """
        Henry took Caen in 1417 and, after a siege from July 1418, Rouen on 19 January 1419, making
        Normandy English for the first time in two centuries. He made a formal alliance with Burgundy, which had
        taken Paris in 1418; its duke, John the Fearless, was murdered in 1419. By the Treaty of Troyes of May
        1420 Henry married Catherine, Charles VI's daughter, and was made heir to the French throne,
        the Dauphin being declared illegitimate. In March 1421 the Duke of Clarence was killed at Baugé by
        a Franco-Scottish force. Henry took Meaux after seven months, but died of illness on 31 August 1422,
        followed by Charles VI in October, leaving an infant, Henry VI.""",
        date=when(1417, end=(1422, 10, 21)), camera={"center": [1.8, 48.6], "zoom": 5.5},
        entities=polities("Normandy and Paris held", "the Dauphin's rump kingdom south of the Loire")
        + [ent("Treaty of Troyes", "Q1134125", role="21 May 1420"), ent("Siege of Rouen", "Q815203", role="fell 19 January 1419"),
           ent("Battle of Baugé", "Q1785755", role="Clarence killed, March 1421"),
           ent("Henry V of England", "Q131581", role="heir to France; died 1422"), ent("Henry VI of England", "Q160337", role="infant king of both realms"),
           ent("Duchy of Burgundy", "Q4712", role="English ally", show=True)])
    st.hide("henry-v")
    st.hide("french-1415")
    st.state("agincourt", state=None)
    st.state("henry-march", active=False)
    st.state("harfleur", state="held", held_by="england", label="Harfleur")
    st.state("rouen", active=True, state="captured", held_by="england", label="Rouen (taken 1419)")
    st.state("paris", state="captured", held_by="england", label="Paris (English-Burgundian from 1418-20)")
    st.state("troyes", active=True, state="held", held_by="england", label="Troyes (treaty, 1420)")
    st.state("bauge", active=True, state="contested")
    st.state("english-france", area=PEAK_1420)
    st.put("henry-v", start=offset(CAEN, east=-20_000, north=-5_000), move="march", via=[(0.2, 49.2), ROUEN, (2.6, 48.6)], at=offset(TROYES, east=-12_000, north=8_000), mlabel="1417-20: Caen, Rouen, Troyes")
    conj()

    # 13 ── 1424 - May 1429
    st.step("orleans", "Verneuil and the siege of Orléans", "August 1424 - May 1429", """
        The Duke of Bedford ruled English France for the infant Henry VI. At Verneuil on 17 August 1424 his
        archers fought to deadly effect and virtually wiped out the Dauphin's field army and its Scots. In
        October 1428 the English and Burgundians laid siege to Orléans, key to the Loire; contemporaries
        thought its fall would complete Henry V's dream of conquering France. Food ran short, and the
        city looked likely to be forced to surrender. In April 1429 Joan of Arc, who said that visions had told her to drive out the English,
        persuaded the Dauphin to let her go to its relief and entered the city on 29 April. Within days the
        French stormed the English redoubts and the siege collapsed on 8 May.""",
        date=when(1424, 8, end=(1429, 5, 8)), camera={"center": [1.5, 48.2], "zoom": 5.5},
        entities=polities("at its Lancastrian height", "the Dauphin besieged south of the Loire")
        + [ent("Battle of Verneuil", "Q425617", role="English victory, 17 August 1424"),
           ent("Siege of Orléans", "Q392213", role="October 1428 - May 1429"),
           ent("John of Lancaster, Duke of Bedford", "Q348441", role="regent of English France"),
           ent("Joan of Arc", "Q7226", role="relieves Orléans, 1429")])
    st.hide("henry-v")
    st.state("bauge", state=None)
    st.state("verneuil", active=True)
    st.state("orleans", active=True, state="contested")
    st.put("bedford", at=offset(VERNEUIL, east=-8_000, north=6_000), state="ready")
    st.put("english-besiegers", at=offset(ORLEANS, east=2_000, north=3_000), state="engaged")
    st.put("joan", at=offset(ORLEANS, east=-35_000, north=-25_000), mlabel="entering Orléans, 29 April 1429")
    st.put("joan", move="advance", via=[(1.6, 47.75), (1.95, 47.83), (2.03, 47.88)], at=offset(ORLEANS, east=2_000, north=-1_000), state="ready")
    conj()

    # 14 ── June-September 1429
    st.step("reims-coronation", "Patay and the road to Reims", "June - September 1429", """
        Inspired by Joan, the French took several English strongholds along the Loire. The English fell back
        pursued by a French army, and near Patay the French cavalry broke through a unit of longbowmen
        sent to block the road and rode down the retreating army. The English lost 2,200 men, and their
        commander, John Talbot, was captured. The way to Reims was open: Troyes, with a small English and
        Burgundian garrison, surrendered when Joan made ready to storm it, Reims opened its gates on 16 July
        1429, and the Dauphin was crowned Charles VII there. The momentum did not last: an attempt on Paris was beaten off on 8 September
        and Charles withdrew behind the Loire. Henry VI was crowned king of England on 5 November.""",
        date=when(1429, 6, end=(1429, 9, 8)), camera={"center": [2.8, 48.5], "zoom": 5.5},
        entities=polities() + [ent("Battle of Patay", "Q648535", role="18 June 1429"), ent("Charles VII of France", "Q133372", role="crowned at Reims, July 1429"),
                               ent("John Talbot, 1st Earl of Shrewsbury", "Q561173", role="captured at Patay"),
                               ent("Joan of Arc", "Q7226", role="at the coronation")])
    st.hide("bedford")
    st.hide("english-besiegers")
    st.state("orleans", state="held", held_by="france", label="Orléans (relieved)")
    st.state("patay", active=True, state="contested")
    st.state("reims", active=True, state="held", held_by="france", label="Reims (coronation, July 1429)")
    st.state("troyes", state="captured", held_by="france", label="Troyes (surrenders, July 1429)")
    st.state("joan-march", active=True, line=_line(R_ORLEANS_REIMS))
    st.put("english-loire", start=offset(ORLEANS, east=-5_000, north=10_000), move="retreat", via=[(1.8, 47.95)], at=offset(PATAY, east=-5_000, north=-3_000), state="routed")
    st.put("joan", move="march", via=R_ORLEANS_REIMS[1:-1], at=offset(REIMS, east=-8_000, north=-5_000), mlabel="to Reims for the coronation")
    conj()
    st.note(offset(PARIS, east=-40_000, north=30_000), "Attempt on Paris repulsed, 8 September", "clash")

    # 15 ── May 1430 - September 1435
    st.step("burgundy-turns", "Joan taken; Burgundy changes sides", "May 1430 - September 1435", """
        Joan was captured by the Burgundians at the siege of Compiègne on 23 May 1430 and sold to the English,
        who tried her at Rouen under Bishop Pierre Cauchon; she was burned on 30 May 1431. The English
        crowned Henry VI king of France at Notre-Dame on 16 December 1431, but their fortunes now turned.
        Their council could not agree whether to defend Normandy, Calais or to make peace, and at the
        congress of Arras in 1435 their demands seem to have been unrealistic. A few days after it closed, Philip the
        Good, Duke of Burgundy, made peace with Charles VII, returning Paris to him. Bedford had died on
        14 September 1435, and the Duke of York replaced him.""",
        date=when(1430, 5, end=(1435, 9)), camera={"center": [2.5, 49.0], "zoom": 5.5},
        entities=polities("Paris lost", "regains Paris through Arras")
        + [ent("Siege of Compiègne", "Q668577", role="Joan captured, 23 May 1430"), ent("Congress of Arras", "Q2092225", role="September 1435"),
           ent("Philip the Good", "Q239337", role="deserts to Charles VII"), ent("Duchy of Burgundy", "Q4712", role="changes sides"),
           ent("Joan of Arc", "Q7226", role="burned at Rouen, 1431")])
    st.hide("english-loire")
    st.state("patay", state=None)
    st.state("joan-march", active=False)
    st.state("compiegne", active=True, state="held", held_by="france", label="Compiègne (Joan taken, 1430)")
    st.state("troyes", active=False)
    st.state("paris", state="captured", held_by="france", label="Paris (French again, 1436)")
    st.state("english-france", area=AFTER_ARRAS)
    st.put("joan", start=offset(REIMS, east=-8_000, north=-5_000), move="march", via=[(3.0, 49.2)], at=offset(COMPIEGNE, east=-6_000, north=-4_000), state="captured", by="england", mlabel="captured, 23 May 1430")
    conj()
    st.note(offset(ROUEN, east=-55_000, north=25_000), "Joan burned at Rouen, 30 May 1431", "death")

    # 16 ── 1449-1450
    st.step("normandy-lost", "Normandy lost: Formigny", "1449 - 1450", """
        Truces gave Charles VII time to build a professional army and an artillery reputed the best in the world, and
        a castle that once needed a long siege could now fall in days. By 1449 the French had retaken
        Rouen. On 15 April 1450 an English army sent to relieve Caen was caught at Formigny by the Count of
        Clermont's French army and was close to winning when Arthur de Richemont's force fell on its flank
        and rear and routed it. Normandy was lost, and
        Charles VII turned his efforts to Gascony, the last province still in English hands.""",
        date=when(1449, end=(1450, 4, 15)), camera={"center": [0.0, 48.9], "zoom": 5.7},
        entities=polities("Normandy lost", "reconquers Normandy") + [ent("Battle of Formigny", "Q1140646", role="French victory, 15 April 1450"),
                                                                  ent("Charles VII of France", "Q133372", role="reorganised army and artillery")])
    st.hide("joan")
    st.state("compiegne", state=None)
    st.state("verneuil", state=None)
    st.state("rouen", state="captured", held_by="france", label="Rouen (French again, 1449)")
    st.state("harfleur", active=False)
    st.state("formigny", active=True, state="contested")
    st.state("english-france", area=AFTER_FORMIGNY)
    st.put("english-relief", start=offset(CHERBOURG, east=0, north=-8_000), move="march", via=[(-1.3, 49.5)], at=offset(FORMIGNY, east=-3_000, north=2_000), state="routed", mlabel="relief of Caen")
    conj()
    st.put("french-clermont", at=offset(CAEN, east=-20_000, north=-10_000))
    st.put("french-clermont", move="advance", via=[(-0.6, 49.25)], at=offset(FORMIGNY, east=6_000, north=-2_000), state="engaged")
    conj()

    # 17 ── 1451-1452
    st.step("bordeaux", "Bordeaux falls twice", "June 1451 - October 1452", """
        With Normandy secured, Charles turned to Gascony, the last English province. Bordeaux, its capital,
        surrendered to the French on 30 June 1451. Largely because of the Gascons' English sympathies, this
        was reversed on 23 October 1452, when John Talbot, the old commander of Patay and Orléans, returned
        with an army and retook the city. The French then marched on the province again.""",
        date=when(1451, 6, end=(1452, 10, 23)), camera={"center": [0.8, 47.6], "zoom": 4.9},
        entities=polities("Gascony lost, then briefly regained", "takes Bordeaux, 30 June 1451")
        + [ent("John Talbot, 1st Earl of Shrewsbury", "Q561173", role="retakes Bordeaux, 23 October 1452"), ent("Charles VII of France", "Q133372", role="conquers Gascony")])
    st.hide("english-relief")
    st.hide("french-clermont")
    st.state("formigny", state=None)
    st.state("bordeaux", state="captured", held_by="france", label="Bordeaux (French 1451; Talbot, 1452)")
    st.state("english-france", area=CALAIS_PALE)
    st.put("french-1451", at=offset(BORDEAUX, east=40_000, north=5_000))
    st.put("french-1451", move="advance", via=[(-0.3, 44.86)], at=offset(BORDEAUX, east=6_000, north=2_000), state="engaged", mlabel="Bordeaux surrenders, 30 June 1451")
    conj()
    st.put("talbot", at=offset(BORDEAUX, east=-5_000, north=-3_000), mlabel="Talbot retakes Bordeaux, 23 Oct 1452")

    # 18 ── 1453
    st.step("castillon", "Castillon and the end", "October 1452 - October 1453", """
        Talbot was persuaded to attack the French at Castillon, near Bordeaux, on 17 July 1453. The French
        seemed to retreat to their camp, which Charles VII's ordnance officer Jean Bureau had laid out
        with care, and when the guns opened fire the English suffered terrible losses; Talbot and his son
        were killed. Bordeaux surrendered for the last time on 19 October. England and France remained
        formally at war for another twenty years, but no more fighting took place. Of all the English
        conquests only Calais remained, until 1558.""",
        date=when(1452, 10, end=(1453, 10, 19)), camera={"center": [-0.3, 45.4], "zoom": 6.2},
        entities=polities("keeps only the Pale of Calais", "victorious")
        + [ent("Battle of Castillon", "Q932613", role="French victory, 17 July 1453"), ent("John Talbot, 1st Earl of Shrewsbury", "Q561173", role="killed at Castillon"),
           ent("Charles VII of France", "Q133372", role="victor")])
    st.hide("french-1451")
    st.state("castillon", active=True, state="contested")
    st.state("castillon-route", active=True, line=_line(R_TALBOT_1453))
    st.state("bordeaux", state="captured", held_by="france", label="Bordeaux (French, 19 Oct 1453)")
    st.state("english-france", area=STRIP_1380)
    st.put("talbot", move="march", via=R_TALBOT_1453[1:-1], at=offset(CASTILLON, east=-4_000, north=-2_000), state="destroyed", mlabel="17 July 1453")
    conj()
    st.put("french-camp", at=offset(CASTILLON, east=3_000, north=1_000), state="ready")
    st.note(offset(CALAIS, east=-70_000, north=-30_000), "Calais stays English until 1558", "event")

    # ── features ────────────────────────────────────────────────────────────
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
        city("bordeaux", BORDEAUX, "Bordeaux", "england"),
        city("calais", CALAIS, "Calais", "france"),
        city("paris", PARIS, "Paris", "france"),
        city("rouen", ROUEN, "Rouen", "france"),
        city("reims", REIMS, "Reims", "france"),
        city("troyes", TROYES, "Troyes", "france"),
        city("harfleur", HARFLEUR, "Harfleur", "france"),
        city("compiegne", COMPIEGNE, "Compiègne", "france"),
        city("vannes", VANNES, "Vannes", "france"),
        site("sluys", SLUYS, "Sluys, 1340", "Battle of Sluys", "Q871366"),
        site("crecy", CRECY, "Crécy, 1346", "Battle of Crécy", "Q27759"),
        site("poitiers", POITIERS, "Poitiers, 1356", "Battle of Poitiers", "Q201692"),
        site("bretigny", BRETIGNY, "Brétigny, 1360", "Treaty of Brétigny", "Q1334924"),
        site("cocherel", COCHEREL, "Cocherel, 1364", "Battle of Cocherel", "Q2602904"),
        site("auray", AURAY, "Auray, 1364", "Battle of Auray", "Q1062615"),
        site("najera", NAJERA, "Nájera, 1367", "Battle of Nájera", "Q1631158"),
        site("pontvallain", PONTVALLAIN, "Pontvallain, 1370", "Battle of Pontvallain", "Q2889660"),
        site("la-rochelle", LA_ROCHELLE, "La Rochelle, 1372", "Battle of La Rochelle", "Q518005"),
        site("agincourt", AGINCOURT, "Agincourt, 1415", "Battle of Agincourt", "Q188495"),
        site("bauge", BAUGE, "Baugé, 1421", "Battle of Baugé", "Q1785755"),
        site("verneuil", VERNEUIL, "Verneuil, 1424", "Battle of Verneuil", "Q425617"),
        site("orleans", ORLEANS, "Orléans, 1428-29", "Siege of Orléans", "Q392213"),
        site("patay", PATAY, "Patay, 1429", "Battle of Patay", "Q648535"),
        site("formigny", FORMIGNY, "Formigny, 1450", "Battle of Formigny", "Q1140646"),
        site("castillon", CASTILLON, "Castillon, 1453", "Battle of Castillon", "Q932613"),
        region("english-france", "extent", "English-held France", "england", GASCONY),
        march("sluys-fleet", "English fleet to the Zwin, 1340", "england", _sea(R_SLUYS), kind="voyage"),
        march("edward-1346", "Edward III's march, 1346", "england", _line(R_CRECY)),
        march("bp-1355", "Black Prince's raid, 1355", "england", _line(R_BP_1355)),
        march("bp-1356", "Black Prince's raid, 1356", "england", _line(R_BP_1356)),
        march("edward-1359", "Edward III's last invasion, 1359-60", "england", _line(R_REIMS_1359)),
        march("castile-march", "Black Prince into Castile, 1367", "england", _line(R_CASTILE)),
        march("gaunt-march", "John of Gaunt's chevauchée, 1373", "england", _line(R_GAUNT)),
        march("henry-march", "Henry V's march, 1415", "england", _line(R_AGINCOURT)),
        march("joan-march", "Patay and the coronation march, 1429", "france", _line(R_ORLEANS_REIMS)),
        march("castillon-route", "Talbot to Castillon, 1453", "england", _line(R_TALBOT_1453)),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        slug="hundred-years-war",
        chronicle={"slug": CHRONICLE},
        kind="war",
        entity={"name": "Hundred Years' War", "wikidata": "Q12551"},
        title="The Hundred Years' War, 1337–1453",
        date_label="1337-1453",
        year=1337,
        period={"start": {"year": 1337}, "end": {"year": 1453}},
        camera={"center": [1.0, 47.5], "zoom": 4.6},
        intro=(
            "The Hundred Years' War was a series of wars between the English Plantagenet kings and the French Valois "
            "kings, fought mostly on French soil from 1337 to 1453, with long truces between the campaigns. It began as a "
            "quarrel over Gascony and over Edward III's claim to the French crown. In its Edwardian phase the English "
            "longbow won at Crécy and Poitiers, and the Treaty of Brétigny gave England a large Aquitaine. Under Charles V "
            "and Du Guesclin the French avoided pitched battle and won most of it back. After a long lull, Henry V "
            "revived the war, won at Agincourt, conquered Normandy and was named heir to France at Troyes. Joan of Arc, "
            "the coronation at Reims, Burgundy's change of sides and the new French artillery then undid it all, ending at "
            "Formigny and Castillon. The story follows the war in eighteen steps, with English-held France shaded as it grew "
            "and shrank. The routes and shaded areas are reconstructions."
        ),
        outcome="France won. England lost every continental possession except Calais, which it held until 1558, and the Valois kings emerged with a stronger state, a standing army and an artillery reputed the best in the world.",
        uncertainty=(
            "Every route is a reconstruction: the chroniclers name only a few towns, so the lines for Edward's 1346 march, "
            "the two Black Prince raids, the 1359 invasion, Gaunt's 1373 march across France, Henry's 1415 march and Joan's "
            "road to Reims run through the places they name and are schematic between them. The shaded English-held "
            "area is a set of hulls drawn around towns, not a border; the extent of the Brétigny gains, of the 1372 "
            "remnant and of the Lancastrian conquest of 1420 had ragged and changing edges, and many towns inside them held "
            "for the other side. Some figures are disputed. French losses at Poitiers are given as 5,800 killed in one "
            "account, and elsewhere as about 2,500 men-at-arms killed, with 3,300 common soldiers dead by English accounts "
            "or 700 by French ones. For La Rochelle in 1372 the Spanish naval historian Cesáreo Fernández Duro claims 400 "
            "English knights and 8,000 soldiers taken prisoner, while English chronicles speak of about 1,500 casualties, "
            "800 dead and 160 to 400 prisoners. At Agincourt most primary sources have the English outnumbered several "
            "times; Anne Curry, working from administrative records, put the French at 12,000 and the English at 9,000, "
            "while Juliet Barker, Jonathan Sumption and Clifford Rogers criticised her reliance on those records. Charles "
            "VII's coronation is dated 16 July 1429 in one account; in another Reims opened its gates on 16 July and the "
            "consecration took place the next morning. The site of La Rochelle is the sea off the port."
        ),
        legend=[
            {"swatch": "#b91c1c", "label": "English-held France (schematic)", "style": "fill"},
            {"swatch": "#b91c1c", "label": "English march or voyage (reconstructed)", "style": "line"},
            {"swatch": "#1d4ed8", "label": "French march (reconstructed)", "style": "line"},
        ],
        sources=[
            {"title": "Hundred Years' War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Hundred_Years%27_War", "kind": "web"},
            {"title": "Black Prince's chevauchee of 1356 - Wikipedia", "url": "https://en.wikipedia.org/wiki/Black_Prince%27s_chevauch%C3%A9e_of_1356", "kind": "web"},
            {"title": "Battle of Agincourt - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Agincourt", "kind": "web"},
            {"title": "Siege of Orleans (1428-1429) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Orl%C3%A9ans_(1428%E2%80%931429)", "kind": "web"},
            {"title": "Bertrand du Guesclin - Wikipedia", "url": "https://en.wikipedia.org/wiki/Bertrand_du_Guesclin", "kind": "web"},
            {"title": "Battle of Sluys - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Sluys", "kind": "web"},
            {"title": "Battle of Poitiers - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Poitiers", "kind": "web"},
            {"title": "Battle of La Rochelle - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_La_Rochelle", "kind": "web"},
            {"title": "Joan of Arc - Wikipedia", "url": "https://en.wikipedia.org/wiki/Joan_of_Arc", "kind": "web"},
        ],
        sides=[
            {"id": "england", "name": "England and its allies", "color": "#b91c1c", "polity": {"name": "Kingdom of England", "wikidata": "Q179876"},
             "commanders": [{"name": "Edward III of England", "wikidata": "Q129247", "role": "king 1327-1377"},
                            {"name": "Edward the Black Prince", "wikidata": "Q184854", "role": "Anglo-Gascon commander"},
                            {"name": "Henry V of England", "wikidata": "Q131581", "role": "king 1413-1422"},
                            {"name": "John of Lancaster, Duke of Bedford", "wikidata": "Q348441", "role": "regent of English France"},
                            {"name": "John Talbot, 1st Earl of Shrewsbury", "wikidata": "Q561173", "role": "killed at Castillon"}]},
            {"id": "france", "name": "France and its allies", "color": "#1d4ed8", "polity": {"name": "Kingdom of France", "wikidata": "Q70972"},
             "commanders": [{"name": "Philip VI of France", "wikidata": "Q170586", "role": "king 1328-1350"},
                            {"name": "John II of France", "wikidata": "Q169992", "role": "captured at Poitiers"},
                            {"name": "Charles V of France", "wikidata": "Q167782", "role": "king 1364-1380"},
                            {"name": "Bertrand du Guesclin", "wikidata": "Q314905", "role": "Constable of France"},
                            {"name": "Joan of Arc", "wikidata": "Q7226", "role": "relieved Orléans"},
                            {"name": "Charles VII of France", "wikidata": "Q133372", "role": "king 1422-1461"}]},
        ],
        units=[
            {"id": "english-fleet", "side": "england", "kind": "fleet", "label": "English fleet, 1340"},
            {"id": "edward", "side": "england", "kind": "army", "label": "Edward III's army"},
            {"id": "black-prince", "side": "england", "kind": "army", "label": "The Black Prince's army"},
            {"id": "gaunt", "side": "england", "kind": "army", "label": "John of Gaunt's army"},
            {"id": "henry-v", "side": "england", "kind": "army", "label": "Henry V's army"},
            {"id": "bedford", "side": "england", "kind": "army", "label": "Bedford's army"},
            {"id": "english-besiegers", "side": "england", "kind": "army", "label": "English siege army at Orléans"},
            {"id": "english-loire", "side": "england", "kind": "army", "label": "English army on the Loire"},
            {"id": "english-relief", "side": "england", "kind": "army", "label": "English relief army"},
            {"id": "talbot", "side": "england", "kind": "army", "label": "Talbot's army"},
            {"id": "philip-vi", "side": "france", "kind": "army", "label": "Philip VI's army"},
            {"id": "john-ii", "side": "france", "kind": "army", "label": "John II's army"},
            {"id": "du-guesclin", "side": "france", "kind": "army", "label": "Du Guesclin's army"},
            {"id": "french-shadow", "side": "france", "kind": "army", "label": "French shadowing forces"},
            {"id": "french-1415", "side": "france", "kind": "army", "label": "French army at Agincourt"},
            {"id": "joan", "side": "france", "kind": "army", "label": "Joan of Arc and the royal army"},
            {"id": "french-clermont", "side": "france", "kind": "army", "label": "Clermont's army"},
            {"id": "french-1451", "side": "france", "kind": "army", "label": "Charles VII's army in Gascony"},
            {"id": "french-camp", "side": "france", "kind": "camp", "label": "French camp at Castillon"},
        ],
        features=features,
    )
