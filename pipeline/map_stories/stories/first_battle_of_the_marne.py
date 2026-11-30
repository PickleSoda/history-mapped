"""The First Battle of the Marne and the opening of the Race to the Sea, August-November 1914 (schema 3, campaign).

Anchors: battle and town points from Wikidata P625 where the battle articles
carry one (Mons, Le Cateau, Guise/St Quentin, the First Battle of the Aisne,
the Marne battle's own point) and from OpenStreetMap through `places` for towns.
Facts from the English Wikipedia articles "First Battle of the Marne" (sections
on the combatants, the Great Retreat, the eve of battle, Kluck, Bulow and
Hausen, the gap, Hentsch's tour, the Aisne and the Race to the Sea),
"Race to the Sea" and "First Battle of the Aisne", read through `research`.
The army positions, the marching routes and the front lines are schematic
reconstructions (`conjectural`): the sources give distances and rivers, not
a daily order of battle.
"""

from pipeline.map_stories.geo import hull_region, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
PARIS = (2.34839, 48.8535)
MEAUX = (2.87735, 48.95827)
NANTEUIL = (2.80893, 49.14119)         # Nanteuil-le-Haudouin, where the taxis went
CHATEAU_THIERRY = (3.40271, 49.04574)
MONTMIRAIL = (3.5382, 48.87088)
SEZANNE = (3.72234, 48.72409)
VITRY = (4.58515, 48.72617)
VERDUN = (5.38673, 49.15893)
REIMS = (4.03193, 49.25779)
SOISSONS = (3.32761, 49.38376)
COMPIEGNE = (2.82632, 49.41795)
NOYON = (3.00003, 49.58056)
LAON = (3.62069, 49.56466)
MONS = (3.95011, 50.47889)             # Battle of Mons P625
LE_CATEAU = (3.54444, 50.1042)         # Battle of Le Cateau P625
GUISE = (3.62833, 49.90083)            # Battle of St Quentin (Guise) P625
BRUSSELS = (4.35249, 50.84674)
LILLE = (3.06353, 50.63657)
ARRAS = (2.77722, 50.29105)
YPRES = (2.8846, 50.85219)
DUNKIRK = (2.37725, 51.03477)
MAUBEUGE = (3.97431, 50.27857)
ANTWERP = (4.39971, 51.22111)
LUXEMBOURG = (6.12968, 49.61128)       # Moltke's headquarters
LA_FERTE = (3.12968, 48.95023)         # La Ferté-sous-Jouarre, on the Marne about 55 km east of Paris
COULOMMIERS = (3.08438, 48.81213)
EPERNAY = (3.95287, 49.04256)
CHALONS = (4.36289, 48.95662)
NANCY = (6.18341, 48.69372)
AISNE_SITE = (3.66667, 49.43333)       # First Battle of the Aisne P625
MARNE_SITE = (3.38333, 49.01667)       # First Battle of the Marne P625
OURCQ = (3.0, 49.06)                   # the Ourcq valley north of Meaux (schematic)
ST_GOND = (3.85, 48.78)                # Marshes of Saint-Gond, near Sézanne (schematic)
ALBERT = (2.65, 50.0)                  # Albert (approximate; the Battle of Albert, 25-29 Sept)
YSER = (2.75, 51.1)                    # the Belgian coast end of the line (schematic)
LORRAINE = (6.7, 48.75)                # the Alsace-Lorraine front (schematic)
LA_BASSEE = (2.80466, 50.53163)        # La Bassée (OSM), west of German-held Lille
ARMENTIERES = (2.88217, 50.68673)      # Armentières (OSM)

# ── fronts: west-to-east polylines, schematic ───────────────────────────────
F_EVE = [(2.4, 49.05), MEAUX, (3.3, 48.75), (3.72, 48.65), (4.3, 48.72), VITRY, (5.0, 48.95), VERDUN]
F_OURCQ = [(2.7, 49.2), OURCQ, CHATEAU_THIERRY, (3.65, 48.95), ST_GOND, (4.4, 48.85), (4.6, 48.92), VERDUN]
F_AISNE_12 = [(2.9, 49.45), SOISSONS, (3.7, 49.42), (4.05, 49.35), (4.7, 49.3), (5.38, 49.28)]
F_AISNE_28 = [NOYON, (3.15, 49.5), SOISSONS, (3.7, 49.43), (4.05, 49.35), (4.7, 49.3), (5.38, 49.28)]
F_RACE = [NOYON, (2.85, 49.6), ALBERT, ARRAS, LA_BASSEE, ARMENTIERES, YPRES, YSER]

# ── routes ───────────────────────────────────────────────────────────────────
KLUCK_ADV = [BRUSSELS, (4.15, 50.65), MONS, (3.75, 50.2), (3.7, 49.95), (3.4, 49.75), (3.2, 49.6), COMPIEGNE, (2.95, 49.25),
             (3.0, 49.1), LA_FERTE]
KLUCK_BACK = [LA_FERTE, (3.05, 49.05), OURCQ]
BEF_RETREAT = [MONS, LE_CATEAU, (3.1, 49.75), NOYON, COMPIEGNE, (2.7, 49.05), (2.75, 48.8), COULOMMIERS]
BEF_FWD = [COULOMMIERS, (3.1, 48.9), LA_FERTE, (3.25, 49.0)]
HENTSCH = [LUXEMBOURG, (5.4, 49.4), (4.9, 49.0), CHALONS, EPERNAY, (3.7, 49.15), OURCQ]


def _line(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts)


def _hull(*pts, km: float = 12) -> list:
    return hull_region(list(pts), km, max_points=32)


GAP = _hull(CHATEAU_THIERRY, MONTMIRAIL, (3.8, 48.9), (3.7, 49.1), km=10)
GOND = _hull((3.8, 48.78), (3.95, 48.8), (3.9, 48.72), km=7)

FRANCE = ("French Third Republic", "Q70802")
GERMANY = ("German Empire", "Q43287")
BRITAIN = ("United Kingdom of Great Britain and Ireland", "Q174193")


def build() -> dict:
    st = Story()

    def conj() -> None:
        st.s["moves"][-1]["conjectural"] = True

    def mv(uid, at, via=(), kind="march", label=None, start=None, **pl) -> None:  # noqa: ANN001
        st.put(uid, at=at, move=kind, via=list(via), mlabel=label, start=start, **pl)
        conj()

    def polities(*extra) -> list[dict]:
        return [ent(*GERMANY, show=True), ent(*FRANCE, show=True), *extra]

    # 1 ── August: the sweep
    st.step("invasion", "The German sweep through Belgium", "3 – 22 August 1914", """
        Germany declared war on France on 3 August. Its plan, the Schlieffen Plan as Moltke had revised it, was a great
        counter-clockwise wheel through Belgium and northern France to take Paris and destroy the French army east of the
        city within about six weeks, before turning on Russia. The three armies on the right wing would be most involved
        at the Marne: Kluck's First, 320,000 men at the start of the war, Bulow's Second, 260,000, and Hausen's Third,
        180,000. Britain entered the war over the violation of Belgian neutrality
        and sent its Expeditionary Force across the Channel. Joffre meanwhile held to Plan XVII and threw the French First
        and Second Armies at Alsace-Lorraine, where they failed.""",
        date=when(1914, 8, 3, end=(1914, 8, 22)), camera={"center": [4.6, 49.9], "zoom": 6.0},
        entities=polities(ent("Battle of the Frontiers", "Q687572", role="August 1914 opening battles"),
                          ent("Helmuth von Moltke the Younger", "Q57130", role="German chief of staff"),
                          ent("Joseph Joffre", "Q207958", role="French commander-in-chief"),
                          ent("Alexander von Kluck", "Q60252", role="First Army"),
                          ent("Karl von Bülow", "Q61030", role="Second Army"),
                          ent("Max von Hausen", "Q67160", role="Third Army")))
    for fid in ("paris", "brussels", "luxembourg", "antwerp"):
        st.state(fid, active=True)
    st.put("g1", at=offset(BRUSSELS, east=-15_000, north=-12_000))
    st.put("g2", at=offset(BRUSSELS, east=30_000, north=-45_000))
    st.put("g3", at=offset(BRUSSELS, east=55_000, north=-85_000))
    st.put("f5", at=offset(MAUBEUGE, east=35_000, north=-45_000))
    st.put("f-east", at=list(LORRAINE))
    st.note(offset(LORRAINE, east=-5_000, north=40_000), "French offensives in Alsace-Lorraine fail", "clash")

    # 2 ── 23 August – 1 September
    st.step("great-retreat", "Mons, Le Cateau and the Great Retreat", "23 August – 1 September 1914", """
        The British made their stand at Mons on 23 August and again at Le Cateau on 26 August. On the 29th and 30th the
        French Fifth Army turned on its pursuers at Guise, a French victory, before resuming its retreat. The Allies
        retreated some 300 km in the heat of the summer, mostly walking, and the Germans pursued them south-east; Kluck's
        First Army had marched 500 km in a month. Joffre kept his armies in order, created a Sixth Army under Maunoury at
        Paris, with Gallieni as the city's military governor, and a Ninth under Foch, and began moving men by rail from
        the east. Moltke, seeing few prisoners, grew uneasy. Demands from other fronts, and perhaps over-confidence,
        led him to draw off two corps for the Eastern Front and two to besiege Antwerp and Maubeuge.""",
        date=when(1914, 8, 23, end=(1914, 9, 1)),
        entities=polities(ent(*BRITAIN, role="Expeditionary Force, 130,000 men", show=True),
                          ent("Battle of Mons", "Q1417205", role="23 August"),
                          ent("Battle of Le Cateau", "Q2003949", role="26 August"),
                          ent("Battle of St. Quentin", "Q1539453", role="Guise, 29-30 August"),
                          ent("Joseph Gallieni", "Q17577", role="military governor of Paris"),
                          ent("Michel-Joseph Maunoury", "Q81042", role="commands the new Sixth Army"),
                          ent("Ferdinand Foch", "Q192615", role="commands the new Ninth Army")))
    for fid in ("mons", "le-cateau", "guise", "brussels"):
        st.state(fid, active=True)
    st.state("german-advance", active=True, line=_line(KLUCK_ADV[:7]))
    st.state("bef-retreat", active=True, line=_line(BEF_RETREAT))
    mv("g1", offset(COMPIEGNE, east=8_000, north=6_000), via=KLUCK_ADV[2:8], label="Kluck's pursuit")
    mv("g2", offset(LAON, east=22_000, north=-5_000), via=[(4.2, 50.1), GUISE], label="Bülow follows")
    mv("g3", offset(REIMS, east=18_000, north=14_000), via=[(4.7, 49.8)])
    mv("bef", offset(COULOMMIERS, east=-6_000, north=-10_000), via=BEF_RETREAT[:-1], label="the BEF falls back", start=MONS)
    mv("f5", offset(SEZANNE, east=-4_000, north=-10_000), via=[GUISE, LAON, (3.9, 49.2), (3.9, 48.95)], label="Fifth Army retreats")
    st.put("f6", at=offset(PARIS, east=0, north=12_000))
    st.put("f9", at=offset(SEZANNE, east=14_000, north=-12_000))
    st.put("f43", at=offset(VERDUN, east=-32_000, north=-35_000))
    st.put("g45", at=offset(VERDUN, east=-32_000, north=0))
    st.hide("f-east")
    st.note(offset(LE_CATEAU, east=18_000, north=-8_000), "Guise: the French turn on their pursuers", "clash")

    # 3 ── 2–4 September
    st.step("kluck-turns", "Kluck turns south-east", "2 – 4 September 1914", """
        By 2 September Moltke saw he could not wrap the right wing round Paris. His Grand Directive ordered that Paris be
        bypassed and the French trapped between the capital and Verdun, with Bulow's Second Army leading and Kluck's First
        following in echelon. Kluck, bold where Bulow was cautious, read the order broadly, turned south-east, and on 3
        September crossed the Marne some 60 km east of Paris, chasing the French Fifth Army. He did not know of Gallieni's
        new army, and he discounted the British. The French government left Paris on 2 September. On the 3rd Joffre
        replaced Lanrezac at the Fifth Army with Franchet d'Espèrey.""",
        date=when(1914, 9, 2, end=(1914, 9, 4)), camera={"center": [3.4, 49.2], "zoom": 7.2},
        entities=polities(ent(*BRITAIN, role="Expeditionary Force", show=True),
                          ent("Alexander von Kluck", "Q60252", role="crosses the Marne, 3 September"),
                          ent("Louis Franchet d'Espèrey", "Q360859", role="takes over the Fifth Army, 3 September")))
    st.state("german-advance", line=_line(KLUCK_ADV))
    st.state("paris", state=None)
    mv("g1", offset(LA_FERTE, east=8_000, north=4_000), via=[(2.95, 49.25), (3.0, 49.1)], label="across the Marne, 3 Sept")
    mv("g2", offset(EPERNAY, east=-8_000, north=-4_000), via=[(3.7, 49.35)], label="Second Army leads")
    mv("g3", offset(CHALONS, east=0, north=8_000), via=[(4.35, 49.3)])
    st.put("f6", at=offset(PARIS, east=5_000, north=12_000))
    st.note(offset(PARIS, east=-35_000, north=-12_000), "2 Sept: the French government leaves Paris", "event")

    # 4 ── 4–5 September
    st.step("joffre-decides", "Joffre orders the counter-attack", "4 – 5 September 1914", """
        Gallieni saw the German right flank was open and sent Maunoury's Sixth Army east from Paris to find it. Franchet
        d'Espèrey proposed to Wilson that the Fifth Army strike from the south, the British from the west and the Sixth
        Army at the Ourcq. On the night of 4 September Joffre ordered the retreat to stop, with the offensive to begin on
        the 6th. French, the British commander, wavered, and Joffre went to his headquarters on the 5th and appealed to
        the honour of England; the BEF agreed. That day part of the Sixth Army, 150,000 strong in all, ran into Gronau's
        IV Reserve Corps of 24,000 men near the Ourcq; Gronau attacked and held it off for 24 hours before retreating.""",
        date=when(1914, 9, 4, end=(1914, 9, 5)), camera={"center": [3.8, 49.0], "zoom": 7.2},
        entities=polities(ent(*BRITAIN, role="Expeditionary Force", show=True),
                          ent("Joseph Joffre", "Q207958", role="orders the counter-offensive"),
                          ent("Joseph Gallieni", "Q17577", role="sends the Sixth Army east"),
                          ent("Michel-Joseph Maunoury", "Q81042", role="Sixth Army"),
                          ent("John French, 1st Earl of Ypres", "Q335059", role="BEF commander")))
    st.state("front", active=True, line=_line(F_EVE))
    st.state("german-advance", active=False)
    st.state("meaux", active=True)
    mv("f6", offset(NANTEUIL, east=-10_000, north=-8_000), via=[(2.55, 49.05)], label="to find the German flank")
    st.put("gronau", at=offset(OURCQ, east=-12_000, north=2_000), state="engaged")
    st.note(offset(NANTEUIL, east=10_000, north=12_000), "5 Sept: Gronau's 24,000 men hold off part of the Sixth Army", "clash")

    # 5 ── 6–9 September
    st.step("ourcq", "The Ourcq and the taxis of the Marne", "6 – 9 September 1914", """
        Warned by Gronau, Kluck turned his army about to face west, marching some 130 km in two days to meet the Sixth Army
        at the Ourcq, and threw back its attacks on the 6th and 7th. The Sixth Army needed help. On the night of 7-8
        September Gallieni shuttled soldiers to the front by rail, by truck and in about 600 Paris taxis, which carried
        them to Nanteuil-le-Haudouin with their meters running; some 6,000 men arrived. Their arrival has been called critical in preventing a
        possible German breakthrough, and the lift to French morale was undeniable, but Gallieni thought the taxis' importance
        somewhat exaggerated and Herwig called them militarily insignificant. Kluck told Moltke that an enveloping attack
        under von Quast would decide the day, and on the 9th Quast broke through the Sixth Army, with Paris only 50 km
        away.""",
        date=when(1914, 9, 6, end=(1914, 9, 9)), camera={"center": [3.7, 49.0], "zoom": 7.3},
        entities=polities(ent("Alexander von Kluck", "Q60252", role="turns his army to meet the Sixth"),
                          ent("Michel-Joseph Maunoury", "Q81042", role="Sixth Army")))
    st.state("front", line=_line(F_OURCQ))
    st.state("nanteuil", active=True)
    st.state("marne-site", active=True, state="contested")
    st.hide("gronau")
    mv("g1", offset(OURCQ, east=10_000, north=4_000), via=KLUCK_BACK[1:-1], label="130 km in two days")
    st.put("f9", at=offset(ST_GOND, east=4_000, north=-2_000))
    st.put("g2", at=offset(MONTMIRAIL, east=20_000, north=-2_000))     # south of the Marne on 6 Sept
    mv("f6", offset(OURCQ, east=-14_000, north=6_000), via=[(2.7, 49.15)], state="engaged")
    mv("taxis", offset(NANTEUIL, east=-4_000, north=0), via=[(2.5, 49.0)], label="about 600 taxis", start=PARIS)
    st.note(offset(PARIS, east=22_000, north=-14_000), "7-8 Sept: 6,000 men to the front by rail, truck and taxi", "event")

    # 6 ── 6–9 September
    st.step("the-gap", "The gap between the German armies", "6 – 9 September 1914", """
        Kluck's westward turn tore a gap of some 50 km between his left and Bulow's right, and French aircraft spotted it.
        The Allies sent the BEF north-west toward Kluck and the Fifth Army north-east toward Bulow, into the opening. The
        Fifth Army attacked on 6 September in the Battle of the Two Morins and crossed the Petit Morin by the 8th; Bulow
        drew back his right wing. The British, ten to one in the gap, moved cautiously, 40 km in three days, which
        angered Franchet d'Espèrey. They took the Marne bridges and held a bridgehead 8 km deep. By the 9th the Fifth Army
        was over the Marne, and the German Second Army fell back again.""",
        date=when(1914, 9, 6, end=(1914, 9, 9)), camera={"center": [3.8, 49.0], "zoom": 7.6},
        entities=polities(ent(*BRITAIN, role="advance into the gap", show=True),
                          ent("Louis Franchet d'Espèrey", "Q360859", role="Fifth Army"),
                          ent("Karl von Bülow", "Q61030", role="Second Army: right wing withdrawn")))
    st.state("gap", active=True)
    st.state("bef-retreat", active=False)
    st.state("bef-advance", active=True, line=_line(BEF_FWD))
    mv("bef", offset(LA_FERTE, east=8_000, north=4_000), via=BEF_FWD[1:-1], label="12 km behind on day one")
    mv("f5", offset(MONTMIRAIL, east=8_000, north=4_000), via=[(3.6, 48.75)], label="Two Morins, 6-8 Sept")
    mv("g2", offset(MONTMIRAIL, east=22_000, north=12_000), label="right wing back 15 km", kind="retreat", state="wavering")

    # 7 ── 8–9 September
    st.step("st-gond", "Foch and Hausen at the marshes", "8 – 9 September 1914", """
        On Bulow's left, Hausen's Third Army, 82,000 strong, attacked Foch's Ninth Army in the marshes of Saint-Gond near
        Sézanne on 8 September, at night and without a preparatory bombardment, taking batteries with the bayonet. Bulow,
        his right wing falling back, had ordered his left to attack with Hausen's help. Hausen drove Foch back about
        13 km, but his attack bogged down, his men exhausted after about 11,000 casualties. East of it the Fourth and
        Third French Armies under Langle de Cary and Sarrail held the line toward Verdun; Sarrail was ordered only to pin
        down the German Fifth Army near Verdun.""",
        date=when(1914, 9, 8, end=(1914, 9, 9)), camera={"center": [3.6, 49.0], "zoom": 7.6},
        entities=polities(ent("Max von Hausen", "Q67160", role="Third Army"), ent("Ferdinand Foch", "Q192615", role="Ninth Army"),
                          ent("Fernand de Langle de Cary", "Q1224806", role="Fourth Army"), ent("Maurice Sarrail", "Q176522", role="Third Army")))
    st.state("gond", active=True)
    st.state("sezanne", active=True)
    mv("g3", offset(ST_GOND, east=6_000, north=5_000), via=[(4.2, 49.0)], label="night attack, 8 Sept", state="engaged")
    mv("f9", offset(ST_GOND, east=-4_000, north=-13_000), label="pushed back 13 km", state="engaged")

    # 8 ── 8–9 September
    st.step("hentsch", "Hentsch's staff tour", "8 – 9 September 1914", """
        Moltke stayed in Luxembourg and sent orders by messenger. On 8 September he sent Lieutenant Colonel Hentsch, with
        verbal authority, it appears, to order a retreat if needed, to the armies. Hentsch found the Fifth, Fourth and
        Third in good order, but at 6:45 that evening Bulow told him his army was cinders and his right at the point of
        collapse. They agreed that Kluck must disengage, or the Second Army would retreat beyond the Marne. Hentsch reached
        Kluck's headquarters at 11:30 on the 9th and told Kuhl that a general retreat was needed. Kuhl, with Paris within
        reach, acceded and informed Kluck, who, with Bulow retreating, had no choice but to follow.""",
        date=when(1914, 9, 8, end=(1914, 9, 9)), camera={"center": [4.3, 49.2], "zoom": 7.6},
        entities=polities(ent("Helmuth von Moltke the Younger", "Q57130", role="at Luxembourg, out of touch"),
                          ent("Karl von Bülow", "Q61030", role="calls his army cinders"),
                          ent("Alexander von Kluck", "Q60252", role="ordered to break off")))
    st.state("hentsch-tour", active=True, line=_line(HENTSCH))
    mv("hentsch", offset(OURCQ, east=10_000, north=8_000), via=HENTSCH[1:-1], label="by car from Luxembourg", start=LUXEMBOURG)
    st.note(offset(EPERNAY, east=-5_000, north=5_000), "6:45 pm, 8 Sept: Bülow tells Hentsch his army is 'cinders'", "event")

    # 9 ── 9–12 September
    st.step("retreat", "The German retreat to the Aisne", "9 – 12 September 1914", """
        From 9 September Bulow and then Kluck withdrew, and on the 11th Moltke himself ordered the Third, Fourth and Fifth
        Armies back too, to the Aisne, to regroup for another offensive. Joffre ordered a general pursuit on the 10th, but
        the exhausted Allies, against rearguards, made about 19 km a day and took mostly stragglers and wounded. The Germans
        stopped after some 65 km on the heights north of the Aisne and began to dig in. Casualty estimates differ: one
        set gives 250,000 French, 12,733 British (Ian Sumner's figure) and 298,000 German casualties, while Holger
        Herwig estimated 67,700 for the five German armies from Verdun to Paris, assumed 85,000 French and gave 1,701
        British. The plan to beat France in weeks had failed.""",
        date=when(1914, 9, 9, end=(1914, 9, 12)), camera={"center": [3.7, 49.2], "zoom": 7.6},
        entities=polities(ent(*BRITAIN, role="pursues, 19 km a day", show=True), ent("First Battle of the Marne", "Q190712", role="5-12 September")))
    st.state("front", line=_line(F_AISNE_12))
    st.state("gap", active=False)
    st.state("gond", active=False)
    st.state("hentsch-tour", active=False)
    st.hide("taxis")
    st.hide("hentsch")
    mv("g1", offset(SOISSONS, east=-12_000, north=8_000), via=[(3.1, 49.25)], label="retreat", kind="retreat")
    mv("g2", offset(SOISSONS, east=38_000, north=2_000), via=[(3.7, 49.2)], kind="retreat")
    mv("g3", offset(REIMS, east=12_000, north=14_000), via=[(4.2, 49.1)], kind="retreat", state="ready")
    mv("g45", offset(REIMS, east=65_000, north=10_000), kind="retreat")
    mv("f6", offset(COMPIEGNE, east=4_000, north=-18_000), via=[(2.85, 49.2)], label="pursuit", kind="pursuit", state="ready")
    mv("bef", offset(SOISSONS, east=-6_000, north=-16_000), via=[(3.2, 49.05)], kind="pursuit")
    mv("f5", offset(REIMS, east=-12_000, north=-14_000), via=[(3.7, 49.0)], kind="pursuit")
    mv("f9", offset(REIMS, east=18_000, north=-22_000), via=[(4.2, 48.9)], kind="pursuit", state="ready")

    # 10 ── 13–28 September
    st.step("aisne", "The First Battle of the Aisne", "13 – 28 September 1914", """
        The Germans ended their retirement on 14 September on high ground on the north bank of the Aisne and dug in. The
        Allied frontal attacks of the Ninth, Fifth and Sixth Armies on 15 and 16 September were repulsed. Joffre then began
        moving the French Second Army, brought by rail from Lorraine, to the left of the Sixth, so as to turn the German
        right. On the 17th the Sixth Army attacked from Soissons toward Noyon but was stopped near Carlepont and Noyon on
        the 18th. By 28 September the front had settled, and on the night of 1-2 October the British began to withdraw to
        the north.""",
        date=when(1914, 9, 13, end=(1914, 9, 28)), camera={"center": [3.5, 49.45], "zoom": 8.0},
        entities=polities(ent(*BRITAIN, role="crosses the Aisne, 13 September, and entrenches", show=True),
                          ent("First Battle of the Aisne", "Q2337526", role="13-28 September")))
    st.state("front", line=_line(F_AISNE_28))
    st.state("aisne", active=True, state="contested")
    st.state("german-advance", active=False)
    mv("f2", offset(NOYON, east=-18_000, north=-30_000), via=[(5.0, 48.7), (3.8, 48.4)], label="Second Army by rail", start=LORRAINE)
    mv("f6", offset(NOYON, east=-4_000, north=-12_000), via=[], label="17 Sept: Soissons toward Noyon", kind="attack", state="engaged")
    st.hide("f43")
    st.put("bef", at=offset(AISNE_SITE, east=-20_000, north=-5_000))
    st.put("f5", at=offset(AISNE_SITE, east=5_000, north=-12_000))
    st.note(offset(NOYON, east=-30_000, north=-8_000), "18 Sept: French attack stopped at Carlepont and Noyon", "clash")

    # 11 ── 17 September – 22 November
    st.step("race-to-the-sea", "The Race to the Sea", "17 September – 22 November 1914", """
        With the Aisne stalled, each side tried to turn the other's northern flank. The French Second Army moved north of
        the Sixth; Falkenhayn, who replaced Moltke on 14 September, ordered the German Sixth Army to the northern flank on
        the 17th. Each found an enemy there, not an open flank, at Picardy, Albert and Arras. In October the BEF moved
        from the Aisne to Flanders; the German Sixth Army took Lille first, and Franco-British attacks toward it followed
        at La Bassée, Messines and Armentières. A new German Fourth Army was assembled from the III Reserve Corps, the
        siege artillery used against Antwerp and four new reserve corps. The race ended on the Belgian North Sea coast around 19 October, when Belgian troops back from
        Antwerp occupied the last open ground from Diksmuide to the sea. Both sides then attacked again in the costly,
        indecisive battles of the Yser and First Ypres, and the front settled into lines of trenches that held nearly
        stable for four years.""",
        date=when(1914, 9, 17, end=(1914, 11, 22)), camera={"center": [3.0, 50.4], "zoom": 6.9},
        entities=polities(ent(*BRITAIN, role="moves to Flanders in October", show=True),
                          ent("Race to the Sea", "Q250747", role="17 September - 19 October 1914")))
    st.state("front", line=_line(F_RACE))
    st.state("aisne", state=None)
    st.state("lille", active=True)
    st.state("arras", active=True)
    st.state("ypres", active=True)
    st.state("dunkirk", active=True)
    mv("f2", offset(ALBERT, east=-8_000, north=-10_000), via=[(3.0, 49.5)], label="Second Army north of the Sixth", kind="march")
    mv("g6", offset(ARRAS, east=14_000, north=-4_000), via=[(6.0, 49.5), (4.8, 49.6), (3.9, 49.9)], label="Sixth Army to the flank", start=LORRAINE)
    mv("bef", offset(LILLE, east=-24_000, north=-8_000), via=[(2.9, 49.8)], label="BEF to Flanders, October")
    mv("g4", offset(YPRES, east=18_000, north=-6_000), via=[(3.5, 51.0)], label="new Fourth Army", start=offset(ANTWERP, east=0, north=0))
    st.hide("f6")
    st.hide("f9")
    st.note(offset(YSER, east=12_000, north=-8_000), "c. 19 Oct: the race reaches the North Sea", "event")

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str | None = None, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "active": False, **extra}
        if side:
            f["side"] = side
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def march(fid: str, label: str, side: str | None, line: list, **extra) -> dict:
        f = {"id": fid, "kind": "route", "route_kind": "campaign", "label": label, "line": line,
             "active": False, "conjectural": True, **extra}
        if side:
            f["side"] = side
        return f

    features = [
        city("paris", PARIS, "Paris", "entente", "Paris", "Q90"),
        city("brussels", BRUSSELS, "Brussels"),
        city("luxembourg", LUXEMBOURG, "Luxembourg (Moltke's headquarters)", "germany"),
        city("antwerp", ANTWERP, "Antwerp"),
        city("meaux", MEAUX, "Meaux"),
        city("nanteuil", NANTEUIL, "Nanteuil-le-Haudouin", "entente"),
        city("sezanne", SEZANNE, "Sézanne"),
        city("lille", LILLE, "Lille"),
        city("arras", ARRAS, "Arras"),
        city("ypres", YPRES, "Ypres"),
        city("dunkirk", DUNKIRK, "Dunkirk"),
        site("mons", MONS, "Mons, 23 Aug", "Battle of Mons", "Q1417205"),
        site("le-cateau", LE_CATEAU, "Le Cateau, 26 Aug", "Battle of Le Cateau", "Q2003949"),
        site("guise", GUISE, "Guise, 29-30 Aug", "Battle of St. Quentin", "Q1539453"),
        site("marne-site", MARNE_SITE, "The Marne battle (approximate centre)", "First Battle of the Marne", "Q190712", conjectural=True),
        site("aisne", AISNE_SITE, "The Aisne, 13-28 Sept", "First Battle of the Aisne", "Q2337526"),
        {"id": "gap", "kind": "region", "region_kind": "front", "label": "The gap between First and Second Armies",
         "area": GAP, "active": False, "conjectural": True},
        {"id": "gond", "kind": "region", "region_kind": "affected", "label": "Marshes of Saint-Gond",
         "area": GOND, "active": False, "conjectural": True},
        march("front", "The front (schematic)", None, _line(F_EVE)),
        march("german-advance", "Kluck's advance, August-September", "germany", _line(KLUCK_ADV)),
        march("bef-retreat", "The BEF's retreat", "entente", _line(BEF_RETREAT)),
        march("bef-advance", "The BEF into the gap", "entente", _line(BEF_FWD)),
        march("hentsch-tour", "Hentsch's staff tour, 8-9 Sept", "germany", _line(HENTSCH)),
    ]

    return st.doc(
        schema=3,
        slug="first-battle-of-the-marne",
        kind="campaign",
        entity={"name": "First Battle of the Marne", "wikidata": "Q190712"},
        title="The First Battle of the Marne, 1914",
        date_label="August - November 1914",
        year=1914,
        period={"start": {"year": 1914, "month": 8, "day": 3}, "end": {"year": 1914, "month": 11, "day": 22}},
        camera={"center": [3.6, 49.6], "zoom": 6.6},
        intro=(
            "In August 1914 the German right wing swept through Belgium and northern France on the Schlieffen Plan, a "
            "campaign meant to take Paris and destroy the French army within weeks. The French and British fell back some "
            "300 km, but kept their order, and Joffre shifted troops by rail from the east. In the first days of September "
            "Kluck, reading his orders broadly, turned his First Army south-east across the Marne east of Paris and exposed "
            "his flank. Joffre, Gallieni and Franchet d'Espèrey seized "
            "the chance. From 5 to 12 September the French Sixth Army struck at the Ourcq, the Fifth Army and the British "
            "advanced into a 50 km gap between the German First and Second Armies, and Hausen and Foch fought in the Saint-Gond "
            "marshes. On 9 September the Germans began a retreat to the Aisne. The story follows in eleven steps, "
            "from the invasion to the Race to the Sea. Army positions, routes and fronts are schematic."
        ),
        outcome="Entente victory. The German armies fell back about 65 km to the Aisne, the plan to defeat France quickly failed, and the Race to the Sea ended in four years of trench warfare.",
        uncertainty=(
            "Distances, dates and rivers are recorded but no daily order of battle, so every army position, the marching "
            "routes of the First Army and the BEF, Hentsch's tour, the successive front lines and the shaded gap and marsh "
            "areas are schematic reconstructions. August positions of the German armies and of the French Fifth Army are "
            "placed only roughly, and the marker for the Marne battle is an approximate centre. On the eve of battle "
            "980,000 French and 100,000 British soldiers with 3,000 guns faced 750,000 Germans with 3,300 guns; German "
            "strength is also given as 750,000-900,000. Casualty figures differ widely. "
            "Estimates of 250,000 French, 12,733 British (Ian Sumner, 2010) and 298,000 "
            "German casualties are given for 5-12 September, and c. 500,000 killed or wounded for all armies on the Marne "
            "front in September. Holger Herwig in 2009 estimated 67,700 casualties for the five German armies from Verdun to "
            "Paris, assumed 85,000 French and gave 1,701 British, and questioned whether the battle can be isolated. The "
            "German retreat is put at 65 km and elsewhere at up to 90 km. The effect of the Paris taxis is "
            "disputed: the arrival of 6,000 men by rail, truck and taxi has been called critical, but Gallieni thought the "
            "taxis' importance somewhat exaggerated, Strachan called them 'fewer than legend' and Herwig militarily "
            "insignificant. Moltke's instructions to Hentsch were verbal, and only apparently included the authority to "
            "order a retreat."
        ),
        legend=[
            {"swatch": "#1d4ed8", "label": "Entente (France, Britain)", "style": "fill"},
            {"swatch": "#52525b", "label": "German Empire", "style": "fill"},
            {"swatch": "#d97706", "label": "Front or route (schematic)", "style": "line"},
        ],
        sources=[
            {"title": "First Battle of the Marne - Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Battle_of_the_Marne", "kind": "web"},
            {"title": "First Battle of the Aisne - Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Battle_of_the_Aisne", "kind": "web"},
            {"title": "Race to the Sea - Wikipedia", "url": "https://en.wikipedia.org/wiki/Race_to_the_Sea", "kind": "web"},
        ],
        sides=[
            {"id": "entente", "name": "France and Britain", "color": "#1d4ed8", "polity": {"name": "French Third Republic", "wikidata": "Q70802"},
             "commanders": [{"name": "Joseph Joffre", "wikidata": "Q207958", "role": "French commander-in-chief"},
                            {"name": "Joseph Gallieni", "wikidata": "Q17577", "role": "military governor of Paris"},
                            {"name": "Michel-Joseph Maunoury", "wikidata": "Q81042", "role": "Sixth Army"},
                            {"name": "Louis Franchet d'Espèrey", "wikidata": "Q360859", "role": "Fifth Army"},
                            {"name": "Ferdinand Foch", "wikidata": "Q192615", "role": "Ninth Army"},
                            {"name": "John French, 1st Earl of Ypres", "wikidata": "Q335059", "role": "BEF"}]},
            {"id": "germany", "name": "German Empire", "color": "#52525b", "polity": {"name": "German Empire", "wikidata": "Q43287"},
             "commanders": [{"name": "Helmuth von Moltke the Younger", "wikidata": "Q57130", "role": "chief of the General Staff"},
                            {"name": "Alexander von Kluck", "wikidata": "Q60252", "role": "First Army"},
                            {"name": "Karl von Bülow", "wikidata": "Q61030", "role": "Second Army"},
                            {"name": "Max von Hausen", "wikidata": "Q67160", "role": "Third Army"}]},
        ],
        units=[
            {"id": "g1", "side": "germany", "kind": "army", "label": "German First Army (Kluck)"},
            {"id": "g2", "side": "germany", "kind": "army", "label": "German Second Army (Bülow)"},
            {"id": "g3", "side": "germany", "kind": "army", "label": "German Third Army (Hausen)"},
            {"id": "g45", "side": "germany", "kind": "army", "label": "German Fourth and Fifth Armies"},
            {"id": "g6", "side": "germany", "kind": "army", "label": "German Sixth Army"},
            {"id": "g4", "side": "germany", "kind": "army", "label": "New German Fourth Army"},
            {"id": "gronau", "side": "germany", "kind": "group", "label": "Gronau's IV Reserve Corps"},
            {"id": "hentsch", "side": "germany", "kind": "commander", "label": "Lt Col Hentsch"},
            {"id": "f6", "side": "entente", "kind": "army", "label": "French Sixth Army (Maunoury)"},
            {"id": "f5", "side": "entente", "kind": "army", "label": "French Fifth Army"},
            {"id": "f9", "side": "entente", "kind": "army", "label": "French Ninth Army (Foch)"},
            {"id": "f43", "side": "entente", "kind": "army", "label": "French Fourth and Third Armies"},
            {"id": "f-east", "side": "entente", "kind": "army", "label": "French First and Second Armies"},
            {"id": "bef", "side": "entente", "kind": "army", "label": "British Expeditionary Force"},
            {"id": "taxis", "side": "entente", "kind": "group", "label": "Paris taxis, about 600 cabs"},
            {"id": "f2", "side": "entente", "kind": "army", "label": "French Second Army"},
        ],
        features=features,
    )
