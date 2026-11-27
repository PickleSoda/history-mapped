"""Battle of Crecy, 26 August 1346 - map story builder.

Anchors: Crecy-en-Ponthieu (osm admin point) is the right end of the English line, Wadicourt (osm hamlet)
the left end; La Maye river from places --geometry. Sources: Wikipedia "Battle of Crecy" (Prelude, Initial
deployments, Archery duel, Cavalry charges, Casualties, Aftermath).
Orientation: the English stood on a sloping hillside facing south-east (bearing ~130), left flank at
Wadicourt, right at Crecy and the Maye; three battles (Prince right, Arundel left, King in reserve), men-at-arms
dismounted, archers on the flanks and in front. The French came up from Abbeville (south-west) and from
the south-east/south, facing north-west (~310), uphill. Exact line, depths, copses and pits are conjectural.
"""
from pipeline.map_stories.geo import lerp, offset
from pipeline.map_stories.layout import Story, deploy_line, local_frame

ANCHOR = (1.88407, 50.25215)  # Crecy-en-Ponthieu
P = local_frame(ANCHOR)

LA_MAYE = [[1.92871, 50.23593], [1.91749, 50.23879], [1.91313, 50.24161], [1.90071, 50.24632], [1.89485, 50.25062],
           [1.88849, 50.24985], [1.87935, 50.25062], [1.87598, 50.25223], [1.87623, 50.25429], [1.8735, 50.25595],
           [1.84497, 50.262]]
WADICOURT = [1.90514, 50.26810]
ESTREES = [1.92762, 50.25338]
FONTAINE = [1.92521, 50.23565]
ABBEVILLE = [1.77247, 50.14741]
NOYELLES = [1.72284, 50.18624]

U = (0.766, -0.643)  # unit vector pointing from the English line toward the French (bearing 130)


def fr(e, n):
    return P(e, n)


def build() -> dict:
    st = Story()
    R = P(300, 0)
    L = P(1450, 1500)

    def seg(a, b):
        return lerp(R, L, a), lerp(R, L, b)

    # ---- Step 1: the approach
    st.step("approach", "Blanchetaque and the choice of ground", "24-26 August 1346", """
        After slipping across the tidal ford of Blanchetaque on 24 August, Edward III had broken free of the
        French pursuit and found a land that had not been stripped of food. News came that the Flemings had
        gone home and the fleet was nowhere off Crotoy, so he chose to fight with what he had. He picked the
        ground at Crecy-en-Ponthieu, which he knew through his mother's inheritance. Philip VI, who had
        crossed the Somme at Abbeville, set off after him again.""", light="day")
    st.put("eng-army", at=offset(P(0, 0), east=-9300, north=-7600), facing=40, frame=False)
    st.put("eng-army", at=P(500, 700), move="march", frame=True, facing=130)
    st.put("fr-army", at=offset(P(0, 0), east=-8000, north=-11650), facing=40, frame=False)

    # ---- Step 2: English deploy
    st.step("english-deploy", "Edward's army takes the hill", "Dawn, 26 August", """
        The English were in position from dawn, rested and fed. Three battles stood on the slope above the
        Maye, facing south-east: the Prince of Wales with the earls of Northampton and Warwick on the right
        towards Crecy, the Earl of Arundel on the left towards Wadicourt, and the King's reserve behind them.
        Men-at-arms fought on foot, with spearmen at their backs and archers on the flanks and out in front,
        some hidden in copses or lying in the wheat. Pits were dug before the line and a few bombards set up.
        The baggage was circled behind as a horse park and a rallying point.""", light="dawn")
    st.hide("eng-army"); st.hide("fr-army")
    a, b = seg(0.0, 0.45)
    st.place(deploy_line(b, a, [("prince-archers-l", 1000), ("prince-men", 900), ("prince-archers-r", 1000)], depth=30), state="ready")
    a, b = seg(0.55, 1.0)
    st.place(deploy_line(b, a, [("arundel-archers-l", 600), ("arundel-men", 800), ("arundel-archers-r", 600)], depth=30), state="ready")
    kp = lerp(R, L, 0.5)
    st.put("king-men", at=offset(kp, east=-300, north=250), facing=130, width=420, depth=40, state="ready")
    st.put("king-archers", at=offset(kp, east=-520, north=560), facing=130, width=380, depth=40, state="ready")
    st.put("bombards", at=offset(lerp(R, L, 0.38), east=270, north=-230), facing=130, width=60, depth=30, state="ready")
    st.put("baggage", at=offset(kp, east=-1100, north=900), facing=130, width=250, depth=120, state="ready")
    st.put("edward", at=offset(kp, east=-350, north=290))
    st.put("black-prince", at=offset(lerp(R, L, 0.22), east=-40, north=40))
    st.pin("edward", "king-men"); st.pin("black-prince", "prince-men")
    st.note(offset(lerp(R, L, 0.38), east=500, north=-420), "Pits dug before the line", "label", conjectural=True)

    # ---- Step 3: French columns arrive
    st.step("french-arrive", "The French column comes up from Abbeville", "Around noon", """
        Around midday French scouts marching north from Abbeville sighted the English. The Genoese
        crossbowmen under Antonio Doria and Carlo Grimaldi led the column, followed by Alencon's battle of
        mounted men-at-arms with the blind King John of Bohemia, then the battle of the Duke of Lorraine and
        the Count of Blois, and last Philip's own rearguard. As word spread that the English meant to fight,
        the knights pressed forward, jostling for the front and leaving their infantry and wagons behind.
        The Constable, who might have restored order, had been captured at Caen.""", light="day")
    st.put("genoese", at=P(3000, -1200), facing=310, width=140, depth=500, shape="column", state="ready")
    st.put("alencon", at=P(3350, -1500), facing=310, width=140, depth=500, shape="column", state="ready")
    st.put("bohemia", at=P(3350, -1500), facing=310)
    st.put("lorraine-blois", at=P(3700, -1800), facing=310, width=140, depth=500, shape="column", state="ready")
    st.put("philip", at=P(4100, -2150), facing=310, width=160, depth=500, shape="column", state="ready")
    st.put("levies", at=P(4500, -2500), facing=310, width=160, depth=500, shape="column", state="ready", conjectural=True)
    st.pin("bohemia", "alencon")
    st.side_move("fr", "march", [P(3600, -3200), P(3100, -1500)], label="From Abbeville")

    # ---- Step 4: French deploy, advance, rain
    st.step("french-advance", "The oriflamme is raised", "Late afternoon", """
        A council of French leaders, sure of victory, advised waiting until the next day, but the
        column kept coming and the army moved forward late in the afternoon, the sacred oriflamme unfurled to
        signal that no prisoners would be taken. As they advanced a sudden rainstorm broke. The English
        archers unstrung their bows to keep the cords dry. The Genoese, without their pavises or reserve
        bolts, which were still with the baggage, halted a few hundred metres from the English front.""", light="day")
    st.put("genoese", at=P(1820, -20), facing=310, width=700, depth=60, shape="block", move="advance", state="ready")
    st.put("alencon", at=P(2150, -280), facing=310, width=520, depth=110, shape="block", move="advance", state="ready")
    st.put("lorraine-blois", at=P(2400, -480), facing=310, width=560, depth=110, shape="block", move="advance", state="ready")
    st.put("philip", at=P(2750, -770), facing=310, width=560, depth=120, shape="block", move="advance", state="ready")
    st.put("levies", at=P(3100, -1050), facing=310, width=600, depth=100, shape="block", move="advance", state="ready", conjectural=True)

    # ---- Step 5: the archery duel
    st.step("archery-duel", "The Genoese and the longbows", "Evening", """
        The Genoese opened the fight and were outranged by archers who shot more than three times as fast.
        In the mud they struggled to span their crossbows, and without pavises they had no cover. Accounts
        differ on whether they got off two volleys or none; they were soon in flight. English bombards added
        to the noise and confusion, though how much harm they did is disputed. The longbowmen kept shooting
        into the massed troops now pressing up behind the broken crossbowmen.""", light="dusk")
    st.put("genoese", at=P(1550, -260), facing=310, state="engaged", move="advance")
    st.put("prince-archers-r", state="engaged"); st.put("prince-archers-l", state="engaged")
    st.put("arundel-archers-r", state="engaged")
    st.fire("prince-archers-r", st.pl("genoese")["at"], "Longbow volleys")
    st.fire("bombards", st.pl("genoese")["at"], "Bombards")

    # ---- Step 6: Alencon charge
    st.step("alencon-charge", "Alencon's charge breaks up in the mud", "Early evening", """
        The Genoese fell back through Alencon's battle, and the knights, angered by their retreat, cut at
        them as they passed. The leading division was thrown into disorder. Alencon then ordered a
        charge that had to force a way through the fleeing mercenaries, climb a wet slope and cross the
        pits. Archers held fire until about eighty metres, then killed or maimed the unarmoured horses in
        numbers. Fallen animals tripped the ranks behind. What reached the dismounted men-at-arms had
        lost its weight, and Alencon was among the dead.""", light="dusk")
    st.put("genoese", at=P(1400, -520), facing=130, state="routed", move="rout")
    st.put("alencon", at=P(1000, 40), facing=310, move="charge", state="engaged", width=500, depth=100)
    st.put("prince-men", state="engaged"); st.put("prince-archers-r", state="engaged")
    st.put("alencon", state="wavering")
    st.note(P(1150, -150), "Alencon killed", "death")
    st.note(P(1500, -420), "Genoese flee, hacked at by own side", "clash")

    # ---- Step 7: melee on the Prince's battle
    st.step("prince-melee", "The Prince's battle holds", "Evening", """
        Fresh French squadrons formed at the foot of the hill and charged again, over ground now heaped
        with dead men and horses. They reached the English line but in such disorder they could not break
        it. A long melee followed in which the Prince of Wales was reported beaten to his knees and his
        standard-bearer is said to have stood on the banner to keep it from capture. Edward sent a
        detachment from the reserve to help, and the French were thrown back.""", light="dusk")
    st.put("lorraine-blois", at=P(850, 120), facing=310, move="charge", state="engaged", width=520)
    st.put("alencon", at=P(1200, -250), facing=310, move="retreat", state="wavering")
    st.put("prince-men", state="engaged")
    st.put("king-men", at=offset(lerp(R, L, 0.4), east=-60, north=60), move="advance", state="engaged", width=300)
    st.note(P(550, 250), "Prince beaten to his knees", "clash")

    # ---- Step 8: charges repeated, Blois, Bohemia
    st.step("repeated-charges", "Charge after charge into the dusk", "Dusk", """
        How many times the French charged is disputed, but the pattern held: fierce fighting, then
        retreat. At one point the Count of Blois dismounted his men and advanced on foot, and his body was
        found on the field. Blind John of Bohemia tied his bridle to those of his attendants and rode
        into the fight; all were dragged down and killed. Entire English battles sometimes stepped forward
        to clear broken charges, then returned to their places in good order. Dusk and then dark added to
        French disorder.""", light="dusk")
    st.put("lorraine-blois", at=P(700, 200), facing=310, move="attack", state="engaged", width=440)
    st.put("bohemia", at=P(1100, 600), facing=310, move="charge", state="engaged")
    st.put("alencon", at=P(1900, -500), facing=310, state="wavering")
    st.put("arundel-men", state="engaged"); st.put("arundel-archers-l", state="engaged")
    st.hide("genoese")
    st.put("philip", at=P(1650, -300), facing=310, move="advance", state="engaged", width=520)
    st.note(P(1000, 700), "Bohemia and his followers killed", "death")
    st.note(P(600, 280), "Blois dismounts; killed", "death")

    # ---- Step 9: night
    st.step("night", "Philip leaves the field", "Nearly midnight", """
        Philip was in the thick of it, had two horses killed under him and took an arrow in the jaw. The
        bearer of the oriflamme was a target for the archers; he fell but lived, and the banner was
        abandoned and captured. Finally the king left the field, though the sources do not agree on why. It
        was close to midnight and the fighting died away as the French army melted into the dark. The
        English lay down where they had fought.""", light="night")
    st.put("philip", at=P(2200, -800), facing=130, move="retreat", state="routed")
    st.put("lorraine-blois", at=P(1700, -400), facing=130, move="rout", state="routed")
    st.put("bohemia", state="killed"); st.put("alencon", at=P(2300, -900), facing=130, move="retreat", state="routed")
    st.put("levies", at=P(3300, -1500), facing=130, move="retreat", state="routed", conjectural=True)
    st.put("prince-men", state="ready"); st.put("king-men", state="ready"); st.put("arundel-men", state="ready")
    st.put("prince-archers-r", state="ready"); st.put("prince-archers-l", state="ready")
    st.put("arundel-archers-r", state="ready"); st.put("arundel-archers-l", state="ready")
    st.put("king-archers", state="ready")
    st.put("bombards", state="ready")
    st.note(P(2150, -700), "Oriflamme captured; Philip departs", "capture")

    # ---- Step 10: next morning
    st.step("morning", "The next morning: the second fight", "27 August", """
        Next morning substantial French forces were still arriving, unaware of the result. The English
        men-at-arms, now mounted, charged them, routed them and pursued them for miles. The dead on this
        second day alone were put at several thousand, including the Duke of Lorraine. Edward's own estimate
        was 4,000. Wounded and stunned Frenchmen were pulled from the heaps of dead and horses and taken
        prisoner.""", light="day")
    st.put("rear-levies", at=P(4200, -2800), facing=310, width=500, depth=120, shape="block", state="ready", conjectural=True, move="advance", start=P(5200, -3500))
    st.put("king-men", at=P(2200, -400), facing=130, move="pursuit", state="engaged", width=500, shape="block")
    st.put("prince-men", at=P(1800, -300), facing=130, move="pursuit", state="engaged", width=500)
    st.note(P(3600, -1800), "Lorraine killed in the pursuit", "death", conjectural=True)

    # ---- Step 11: aftermath
    st.step("aftermath", "The field counted", "After 27 August", """
        English heralds counted 1,542 noble French men-at-arms among the dead and over 2,200 coats of arms were
        taken from the field. The dead included a king, nine princes, ten counts, a duke, an archbishop and
        a bishop. English losses are given as about forty in a roll-call, though some modern historians suggest
        nearer 300. Edward went on to besiege Calais, which fell after eleven months and stayed English for
        two centuries.""", light="day")
    st.hide("lorraine-blois")
    st.put("king-men", state="ready")
    st.put("prince-men", state="ready")

    sides = [
        {"id": "en", "name": "England", "color": "#b91c1c", "polity": {"name": "Kingdom of England", "wikidata": "Q179876"},
         "commanders": [{"name": "Edward III", "wikidata": "Q129247", "role": "King, reserve battle"},
                        {"name": "Edward the Black Prince", "wikidata": "Q184854", "role": "Vanguard battle"},
                        {"name": "Earl of Northampton", "wikidata": "Q3120286", "role": "Constable"},
                        {"name": "Earl of Warwick", "wikidata": "Q923162", "role": "Marshal"},
                        {"name": "Earl of Arundel", "wikidata": "Q3934800", "role": "Left battle"}],
         "strength": "7,000-15,000", "losses": "100-300 killed"},
        {"id": "fr", "name": "France and allies", "color": "#1d4ed8", "polity": {"name": "Kingdom of France", "wikidata": "Q70972"},
         "commanders": [{"name": "Philip VI", "wikidata": "Q170586", "role": "King, rearguard"},
                        {"name": "Count of Alencon", "wikidata": "Q1384129", "role": "Mounted vanguard"},
                        {"name": "Duke of Lorraine", "wikidata": "Q571559", "role": "Battle"},
                        {"name": "Count of Blois", "wikidata": "Q330697", "role": "Battle"},
                        {"name": "John of Bohemia", "wikidata": "Q155167", "role": "With Alencon"},
                        {"name": "Antonio Doria", "wikidata": "Q2857258", "role": "Crossbowmen"}],
         "strength": "20,000-30,000", "losses": "1,542-4,000 men-at-arms killed, infantry heavy"},
    ]
    en = lambda uid, kind, label, s=None: {"id": uid, "side": "en", "kind": kind, "label": label, **({"strength": s} if s else {})}
    frn = lambda uid, kind, label, s=None: {"id": uid, "side": "fr", "kind": kind, "label": label, **({"strength": s} if s else {})}
    units = [
        en("eng-army", "army", "English army"),
        frn("fr-army", "army", "French army"),
        en("prince-archers-r", "archers", "Prince's archers (right)"),
        en("prince-men", "heavy_infantry", "Prince's battle, on foot", "800 men-at-arms, 1,000 foot"),
        en("prince-archers-l", "archers", "Prince's archers (left)", "c. 2,000 archers in all"),
        en("arundel-archers-r", "archers", "Arundel's archers (right)"),
        en("arundel-men", "heavy_infantry", "Arundel's battle, on foot", "800 men-at-arms"),
        en("arundel-archers-l", "archers", "Arundel's archers (left)", "1,200 archers"),
        en("king-men", "heavy_infantry", "King's reserve battle", "700 men-at-arms"),
        en("king-archers", "archers", "King's archers", "2,000 archers"),
        en("bombards", "artillery", "Bombards"),
        en("baggage", "baggage", "Baggage park"),
        en("edward", "commander", "Edward III"),
        en("black-prince", "commander", "Prince of Wales"),
        frn("genoese", "crossbowmen", "Genoese crossbowmen", "2,000-6,000"),
        frn("alencon", "heavy_cavalry", "Alencon's mounted battle"),
        frn("bohemia", "commander", "John of Bohemia"),
        frn("lorraine-blois", "heavy_cavalry", "Lorraine and Blois battle"),
        frn("philip", "heavy_cavalry", "Philip VI's rearguard"),
        frn("levies", "infantry", "French infantry levies"),
        frn("rear-levies", "heavy_cavalry", "Late French arrivals"),
    ]
    terrain = [
        {"id": "maye", "kind": "river", "label": "La Maye", "line": LA_MAYE},
        {"id": "crecy", "kind": "village", "label": "Crecy-en-Ponthieu", "at": list(ANCHOR)},
        {"id": "wadicourt", "kind": "village", "label": "Wadicourt", "at": WADICOURT},
        {"id": "estrees", "kind": "village", "label": "Estrees-les-Crecy", "at": ESTREES},
        {"id": "fontaine", "kind": "village", "label": "Fontaine-sur-Maye", "at": FONTAINE},
        {"id": "ridge", "kind": "ridge", "label": "English hillside", "conjectural": True, "line": [list(P(150, -60)), list(P(800, 700)), list(P(1550, 1650))]},
        {"id": "pits", "kind": "fortification", "label": "Pits", "conjectural": True,
         "area": [list(P(430, -280)), list(P(1300, 850)), list(P(1400, 800)), list(P(540, -350))]},
    ]
    return st.doc(slug="battle-of-crecy", kind="battle", schema=3,
        entity={"name": "Battle of Crecy", "wikidata": "Q27759"},
        title="Battle of Crecy", date_label="26 August 1346", year=1346,
        intro=("In late August 1346, after weeks of marching through Normandy and Picardy, Edward III of England turned "
               "at bay on a hillside near Crecy-en-Ponthieu and waited for Philip VI of France. Edward placed three battles of dismounted "
               "men-at-arms between longbowmen above the Maye valley, with pits dug in front, and invited the French to attack uphill. "
               "The French, larger in number and disorderly after a long march, advanced late in the day, lost their Genoese crossbowmen "
               "to the English archers and spent the evening throwing wave after wave of mounted men-at-arms against the slope. "
               "Few reached the English line in good order and none broke it."),
        outcome="English victory: the French lost the flower of their nobility, and Edward went on to take Calais.",
        uncertainty=("Positions of the English battles, the pits, copses and the French lines are reconstructed from the descriptions of the "
                     "sources rather than surveyed, and are marked conjectural. How many times the French charged, whether the Genoese shot "
                     "at all, why Philip left, and the English dead (about forty, or perhaps 300) are disputed. French strength is given as "
                     "a wide range."),
        sources=[{"title": "Battle of Crecy - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Cr%C3%A9cy", "kind": "web"}],
        sides=sides, units=units, terrain=terrain)
