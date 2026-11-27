"""Battle of Valmy, 20 September 1792 - map story builder.

Anchors: the Valmy windmill site (OSM 'Moulin de Valmy', 4.76740, 49.07969), the village of Valmy,
the La Lune locality (inn where Brunswick's council met) and Hans, all from `places`.
Orientation (research 'Battle'): Kellermann's army stood on the ridge between Sainte-Menehould (east) and
Valmy, FACING WEST/NORTH-WEST; left on the Chalons road, centre at the windmill, right on Mont Yron.
Brunswick's Prussians came out of the woods from the north-west with their backs to Paris, FACING EAST.
Exact line positions, Mont Yron and the Prussian dispositions are reconstructed (conjectural).
Sources: Wikipedia 'Battle of Valmy' (Background, Battle, Aftermath, Legacy).
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = [4.76740, 49.07969]
P = local_frame(ANCHOR)
VALMY = [4.77398, 49.08497]
LALUNE = [4.75504, 49.06295]
HANS = [4.74672, 49.11017]

RIDGE = [P(250, -1500), P(100, -700), P(0, 0), P(150, 800), P(350, 1500)]
ROAD = [P(-3000, -2150), P(-1500, -1950), P(0, -1700), P(1800, -1500), P(3200, -1350)]
WOODS = [P(-3300, 1500), P(-2400, 1900), P(-1500, 2300), P(-900, 3000), P(-2200, 3500), P(-3400, 2900)]


def build() -> dict:
    st = Story()
    fr, pr = 270, 90
    st.step("march", "Two armies, back to back", "Morning, 19-20 September", """
        Brunswick's coalition army had taken Longwy and Verdun and pushed through the Argonne defiles toward Paris.
        Dumouriez turned back from the Netherlands to strike its rear, and Kellermann marched from Metz to join him
        at Sainte-Menehould on 19 September. The result was odd: the French stood east of the invaders, between them
        and Germany, while the Prussians had Paris at their backs. Brunswick, worried about his supply line, turned back to fight.
        Heavy rain soaked the roads as his columns emerged from the woods to the north-west.""")
    st.put("pr-inf-n", at=P(-2300, 1500), facing=135, width=500, depth=60, state="ready")
    st.put("pr-inf-s", at=P(-2500, 1100), facing=135, width=500, depth=60, state="ready")
    st.put("pr-guns", at=P(-2650, 1700), facing=135, width=250, depth=40, state="ready")
    st.put("pr-cav", at=P(-2800, 1300), facing=135, width=400, depth=40, state="ready")
    st.put("pr-emigres", at=P(-2900, 1900), facing=135, width=300, depth=40, state="ready")
    st.put("pr-brunswick", at=P(-2750, 1600), facing=135, state="ready")
    st.put("fr-left", at=P(-100, -900), facing=fr, width=650, depth=50, state="ready", conjectural=True)
    st.put("fr-centre", at=P(0, 0), facing=fr, width=800, depth=50, state="ready", conjectural=True)
    st.put("fr-right", at=P(150, 900), facing=fr, width=650, depth=50, state="ready", conjectural=True)
    st.put("fr-guns", at=P(-80, -150), facing=fr, width=250, depth=30, state="ready", conjectural=True)
    st.put("fr-cav", at=P(450, -600), facing=fr, width=450, depth=40, state="ready", conjectural=True)
    st.put("fr-reserve", at=P(800, 300), facing=fr, width=600, depth=50, state="ready", conjectural=True)
    st.put("fr-kellermann", at=P(30, 40), facing=fr, state="ready")
    st.pin("fr-kellermann", "fr-centre")
    st.pin("pr-brunswick", "pr-inf-n")
    st.put("fr-dumouriez", at=P(5500, -2500), facing=fr, width=800, depth=60, frame=False, conjectural=True)
    st.put("fr-dillon", at=P(14000, 3000), facing=fr, width=500, depth=50, frame=False, conjectural=True)
    st.side_move("b", "march", [P(-3400, 2400), P(-2600, 1700)], label="Prussians out of the woods")

    st.step("deploy", "Kellermann takes the ridge", "Early morning, 20 September", """
        As Brunswick's march was nearly complete, Kellermann pushed his left wing forward to the slopes between
        Sainte-Menehould and Valmy. He built his line in a broad arc, with the left on the Chalons road, the centre on
        the hill by Valmy's windmill and the right anchored on Mont Yron. The windmill was razed so that enemy gunners could not use it as an
        aiming mark. His veteran artillery took the ridge. The Prussians now faced Kellermann, not Dumouriez's volunteers.""")
    st.put("fr-guns", at=P(-100, -150), facing=fr, width=300, depth=40, move="advance", conjectural=True)
    st.put("pr-inf-n", at=P(-1750, 500), facing=pr, width=700, depth=60, move="advance", conjectural=True)
    st.put("pr-inf-s", at=P(-1800, -400), facing=pr, width=700, depth=60, move="advance", conjectural=True)
    st.put("pr-guns", at=P(-1500, 50), facing=pr, width=350, depth=40, move="advance", conjectural=True)
    st.put("pr-cav", at=P(-1900, -1150), facing=pr, width=500, depth=40, move="advance", conjectural=True)
    st.put("pr-emigres", at=P(-1950, 1250), facing=pr, width=350, depth=40, move="advance", conjectural=True)
    st.put("fr-dumouriez", at=P(5200, -2300), conjectural=True)

    st.step("cannonade", "The cannonade opens", "Morning, c. 7:00-10:00", """
        Fog and rain covered the opening shots, but the French batteries soon proved the better. Kellermann had about
        36,000 men and 40 guns; Brunswick brought roughly 34,000 men and 54 guns. A French battery near the inn of La Lune
        stopped the Prussian horse from advancing. More guns joined the ridge. For hours the two sides fired across open
        ground, with the French gunners, the best trained in Europe, getting the upper hand.""")
    st.put("fr-guns", state="engaged")
    st.put("pr-guns", state="engaged")
    st.put("pr-cav", at=P(-1500, -1200), facing=pr, move="advance", state="wavering", conjectural=True)
    st.fire("fr-guns", st.at("pr-guns"), "French counter-battery")
    st.fire("pr-guns", st.at("fr-guns"), "Prussian guns")
    st.note(LALUNE, "Inn of La Lune", "label")

    st.step("wagons", "Ammunition wagons blow up", "Late morning", """
        Prussian shot struck three French ammunition wagons behind the centre and they exploded, throwing the
        infantry there into confusion. Kellermann brought up fresh artillery to steady them and kept the line from breaking.
        His whole force fought largely alone: Dumouriez's army sat south-east of Sainte-Menehould, Beurononville's
        troops stayed behind Kellermann, and Dillon at Les Islettes held back Hohenlohe, so no coalition reinforcements arrived.""")
    st.put("fr-centre", state="wavering")
    st.note(P(500, 150), "Three wagons explode", "event", conjectural=True)
    st.put("fr-reserve", at=P(250, 150), facing=fr, move="advance", state="ready", conjectural=True)
    st.put("fr-centre", state="ready")

    st.step("advance", "Prussian infantry advance", "Around noon", """
        The Prussian infantry formed columns and began to move up the slope, but crossed only about two hundred yards
        of open ground before they halted again and again under the French guns. The French infantry stepped forward only a
        few hundred feet. Neither side pressed home an assault, and the French line,
        helped by the reserves behind it, held its arc.""")
    st.put("pr-inf-n", at=P(-1300, 500), move="advance", state="engaged", conjectural=True)
    st.put("pr-inf-s", at=P(-1300, -400), move="advance", state="engaged", conjectural=True)
    st.put("fr-centre", state="engaged")
    st.put("fr-right", state="engaged")
    st.put("fr-left", state="engaged")
    st.put("fr-guns", at=P(-60, -150), move="advance")

    st.step("cry", "Vive la Nation", "Early afternoon", """
        As the Prussians faltered under fire, Kellermann raised his hat on his sword and called out
        'Vive la Nation'. The cry ran along the line and the soldiers took up La Marseillaise and Ca ira. Contemporaries
        and later writers made this the heart of the day, though the cannonade, and not a charge, did the real
        work. The sight of an unbroken, singing army shook Prussian confidence.""")
    st.note(P(60, 60), "Kellermann: Vive la Nation", "event")
    st.put("pr-inf-n", at=P(-1650, 500), move="retreat", state="wavering", conjectural=True)
    st.put("pr-inf-s", at=P(-1700, -400), move="retreat", state="wavering", conjectural=True)

    st.step("council", "Brunswick breaks off", "Late afternoon", """
        Brunswick, King Frederick William II and their officers met near the inn of La Lune. Brunswick reportedly told
        them, 'Here we will not strike', judging that the battle could not be carried on. The Prussians drew back and
        made no further attack. Losses were light, about 300 French and 200 Prussians killed or wounded, and the
        French line stood where it had been at dawn.""")
    st.put("pr-brunswick", at=LALUNE, move="march", conjectural=True)
    st.put("pr-guns", state="ready")
    st.put("fr-guns", state="ready")
    st.put("fr-centre", state="ready")
    st.put("fr-left", state="ready")
    st.put("fr-right", state="ready")
    st.put("pr-inf-n", state="ready")
    st.put("pr-inf-s", state="ready")
    st.put("pr-cav", state="ready")
    st.note(LALUNE, "Council: 'Here we will not strike'", "event", conjectural=True)

    st.step("withdraw", "The Prussians pull back", "Evening, 20 September", """
        As night fell the Prussians rounded the French positions at a wide distance and began to fall back east
        toward the Argonne and the frontier, in rain and sickness. The French did not pursue. Kellermann later
        shifted his troops south of the Chalons road, leaving the retreat route clear, and Dumouriez, who took
        command of both armies, opened talks with Brunswick.""")
    st.put("pr-inf-n", at=P(-2300, 800), facing=135, move="retreat", conjectural=True)
    st.put("pr-inf-s", at=P(-2400, -100), facing=135, move="retreat", conjectural=True)
    st.put("pr-guns", at=P(-2200, 300), facing=135, move="retreat", conjectural=True)
    st.put("pr-cav", at=P(-2500, -900), facing=135, move="retreat", conjectural=True)
    st.put("pr-emigres", at=P(-2600, 1300), facing=135, move="retreat", conjectural=True)
    st.put("pr-brunswick", at=P(-2500, 100), facing=135, move="retreat", conjectural=True)

    st.step("after", "A Republic, and a retreat", "21-30 September 1792", """
        The new National Convention, which took over from the Legislative Assembly on the day of the battle,
        abolished the monarchy and proclaimed the Republic within two days. Brunswick, with the army sick and short
        of food, left France on 30 September without being attacked. French troops took Mainz in October and
        won at Jemappes in November. Goethe, present with the Prussians, said a new epoch in world history had begun.""")
    st.put("pr-inf-n", at=P(-3300, 600), move="retreat", conjectural=True)
    st.put("pr-inf-s", at=P(-3400, -200), move="retreat", conjectural=True)
    st.put("pr-guns", at=P(-3200, 200), move="retreat", conjectural=True)
    st.put("pr-cav", at=P(-3500, -800), move="retreat", conjectural=True)
    st.put("pr-emigres", at=P(-3400, 1100), move="retreat", conjectural=True)
    st.put("pr-brunswick", at=P(-3400, 100), move="retreat", conjectural=True)

    return st.doc(
        slug="battle-of-valmy", kind="battle",
        entity={"name": "Battle of Valmy", "wikidata": "Q4411"},
        title="Battle of Valmy", date_label="20 September 1792", year=1792,
        intro="""The Battle of Valmy, fought in the rain of Champagne on 20 September 1792, was the first great success of
            revolutionary France in the War of the First Coalition. The Duke of Brunswick, leading a Prussian and
            allied army toward Paris, found Kellermann's army on a ridge by the village of Valmy and Dumouriez's army
            close behind. What followed was an artillery duel more than a battle: casualties were only a few hundred a side, yet the
            invaders broke off and, ten days later, left France. The French line faced west with the old royal artillery in front,
            the Prussians faced east with Paris at their backs. The result gave the new Convention the confidence to proclaim the Republic.""",
        outcome="French victory: Brunswick broke off the attack, withdrew on 30 September, and the Republic was proclaimed the next day.",
        uncertainty="""The sources give the main features: Kellermann's arc from the Chalons road through the windmill to Mont Yron, the battery near
            La Lune, and the council at La Lune. Exact line positions, unit frontages, the siting of Mont Yron and every Prussian formation
            are reconstructed and marked conjectural. Why Brunswick withdrew is still debated: caution, sickness, Poland, and unproven stories of
            bribery or a plea from Louis XVI are all suggested.""",
        sources=[{"title": "Battle of Valmy - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Valmy", "kind": "web"}],
        sides=[
            {"id": "a", "name": "French Republic armies", "color": "#1d4ed8",
             "polity": {"name": "Kingdom of France (1791-92)", "wikidata": "Q69323"},
             "commanders": [{"name": "Francois Christophe de Kellermann", "wikidata": "Q356933", "role": "Army of the Centre"},
                            {"name": "Charles Francois Dumouriez", "wikidata": "Q378572", "role": "Army of the North"}],
             "strength": "36,000 with Kellermann (c. 54,000 in both armies)", "losses": "c. 300"},
            {"id": "b", "name": "Coalition army", "color": "#4b5563",
             "polity": {"name": "Kingdom of Prussia", "wikidata": "Q27306"},
             "commanders": [{"name": "Duke of Brunswick", "wikidata": "Q58773", "role": "Commander"}],
             "strength": "c. 34,000 engaged", "losses": "c. 200"},
        ],
        units=[
            {"id": "fr-left", "side": "a", "kind": "infantry", "label": "French left (Chalons road)"},
            {"id": "fr-centre", "side": "a", "kind": "infantry", "label": "French centre at windmill"},
            {"id": "fr-right", "side": "a", "kind": "infantry", "label": "French right (Mont Yron)"},
            {"id": "fr-guns", "side": "a", "kind": "artillery", "label": "French artillery", "strength": "c. 40 guns"},
            {"id": "fr-cav", "side": "a", "kind": "cavalry", "label": "French cavalry"},
            {"id": "fr-reserve", "side": "a", "kind": "infantry", "label": "Beurononville's reserve"},
            {"id": "fr-kellermann", "side": "a", "kind": "commander", "label": "Kellermann"},
            {"id": "fr-dumouriez", "side": "a", "kind": "infantry", "label": "Dumouriez's army"},
            {"id": "fr-dillon", "side": "a", "kind": "infantry", "label": "Dillon at Les Islettes"},
            {"id": "pr-inf-n", "side": "b", "kind": "infantry", "label": "Prussian infantry, north"},
            {"id": "pr-inf-s", "side": "b", "kind": "infantry", "label": "Prussian infantry, south"},
            {"id": "pr-guns", "side": "b", "kind": "artillery", "label": "Prussian artillery", "strength": "c. 54 guns"},
            {"id": "pr-cav", "side": "b", "kind": "cavalry", "label": "Prussian cavalry"},
            {"id": "pr-emigres", "side": "b", "kind": "infantry", "label": "Emigres and allies"},
            {"id": "pr-brunswick", "side": "b", "kind": "commander", "label": "Duke of Brunswick"},
        ],
        terrain=[
            {"id": "ridge", "kind": "ridge", "label": "Valmy ridge", "line": RIDGE, "conjectural": True},
            {"id": "road", "kind": "road", "label": "Chalons road", "line": ROAD, "conjectural": True},
            {"id": "woods", "kind": "woods", "label": "Woods of the approach", "area": WOODS, "conjectural": True},
            {"id": "mill", "kind": "building", "label": "Valmy windmill", "at": list(ANCHOR)},
            {"id": "valmy", "kind": "village", "label": "Valmy", "at": VALMY},
            {"id": "lalune", "kind": "building", "label": "Inn of La Lune", "at": LALUNE},
            {"id": "hans", "kind": "village", "label": "Hans", "at": HANS},
        ],
    )
