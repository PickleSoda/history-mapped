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
    st.step("march", "Two armies, back to back", "19-20 September", """
        Brunswick's coalition army had taken Longwy and Verdun and pushed through the Argonne defiles toward Paris.
        Dumouriez broke off his advance on the Austrian Netherlands and turned to approach its rear, and Kellermann marched from Metz to join him
        at Sainte-Menehould on 19 September. The result was odd: the French stood east of the invaders, between them
        and Germany, while the Prussians had Paris at their backs. Brunswick, worried about his supply line, turned back to fight.
        His troops trudged through a heavy downpour as he headed through the northern woods, hoping to cut off Dumouriez.""")
    st.put("pr-inf-n", at=P(-2300, 1500), facing=135, width=500, depth=60, state="ready")
    st.put("pr-inf-s", at=P(-2500, 1100), facing=135, width=500, depth=60, state="ready")
    st.put("pr-guns", at=P(-2650, 1700), facing=135, width=250, depth=40, state="ready")
    st.put("pr-cav", at=P(-2800, 1300), facing=135, width=400, depth=40, state="ready")
    st.put("pr-emigres", at=P(-2900, 1900), facing=135, width=300, depth=40, state="ready")
    st.put("pr-brunswick", at=P(-2750, 1600), facing=135, state="ready")
    st.put("fr-left", at=P(-100, -900), facing=fr, width=650, depth=50, state="ready", conjectural=True)
    st.put("fr-centre", at=P(0, 0), facing=fr, width=800, depth=50, state="ready", conjectural=True)
    st.put("fr-right", at=P(1100, 2500), facing=fr, width=900, depth=50, state="ready", conjectural=True)
    st.put("fr-guns", at=P(-80, -150), facing=fr, width=250, depth=30, state="ready", conjectural=True)
    st.put("fr-cav", at=P(450, -600), facing=fr, width=450, depth=40, state="ready", conjectural=True)
    st.put("fr-reserve", at=P(800, 300), facing=fr, width=600, depth=50, state="ready", conjectural=True)
    st.put("fr-kellermann", at=P(30, 40), facing=fr, state="ready")
    st.pin("fr-kellermann", "fr-centre")
    st.pin("pr-brunswick", "pr-inf-n")
    st.put("fr-dumouriez", at=P(10600, -200), facing=fr, width=800, depth=60, frame=False, conjectural=True)
    st.put("fr-dillon", at=P(17140, 3400), facing=fr, width=500, depth=50, frame=False, conjectural=True)
    st.side_move("b", "march", [P(-3400, 2400), P(-2600, 1700)], label="Prussians out of the woods")

    st.step("deploy", "Kellermann takes the ridge", "20 September", """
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

    st.step("cannonade", "The cannonade opens", "Early in the day", """
        Fog and rain covered the opening shots, but the French batteries soon proved the better. Kellermann had about
        36,000 men and 40 guns; Brunswick brought roughly 34,000 men and 54 guns. A French battery near the inn of La Lune
        stopped the Prussian horse from advancing. More guns joined the ridge. For hours the two sides fired across open
        ground, with the French gunners, widely regarded as the best in Europe, getting the upper hand.""")
    st.put("fr-guns", state="engaged")
    st.put("pr-guns", state="engaged")
    st.put("pr-cav", at=P(-1500, -1200), facing=pr, move="advance", state="wavering", conjectural=True)
    st.fire("fr-guns", st.at("pr-guns"), "French counter-battery")
    st.fire("pr-guns", st.at("fr-guns"), "Prussian guns")
    st.note(LALUNE, "Inn of La Lune", "label")

    st.step("wagons", "Ammunition wagons blow up", "During the cannonade", """
        During the prolonged cannonade, Prussian fire blew up three French ammunition wagons. Despite this setback,
        Kellermann steadied his infantry by bringing up artillery. Although other French armies were nearby, Kellermann
        fought largely on his own: Dumouriez's army stayed south-east of Sainte-Menehould, Beurononville's troops
        remained behind Kellermann, and Dillon's forces at Les Islettes stopped Hohenlohe's troops from reinforcing the Prussians.""")
    st.put("fr-centre", state="wavering")
    st.note(P(500, 150), "Three wagons explode", "event", conjectural=True)
    st.put("fr-centre", state="ready")

    st.step("advance", "Prussian infantry advance", "During the cannonade", """
        The Prussian infantry made a cautious effort to advance under fire across the open ground, but covered only
        about two hundred yards, halted again and again by the French artillery. The French infantry advanced only a
        few hundred feet. Neither side pressed home an assault, and the Prussian effort came to nothing.""")
    st.put("pr-inf-n", at=P(-1570, 500), move="advance", state="engaged", conjectural=True)
    st.put("pr-inf-s", at=P(-1620, -400), move="advance", state="engaged", conjectural=True)
    st.put("fr-centre", at=P(-80, 0), move="advance", state="engaged")
    st.put("fr-right", at=P(1020, 2500), move="advance", state="engaged")
    st.put("fr-left", at=P(-180, -900), move="advance", state="engaged")
    st.put("fr-guns", at=P(-140, -150), move="advance")

    st.step("cry", "Vive la Nation", "As the Prussians wavered", """
        As the Prussians wavered under fire, Kellermann raised his hat and called out 'Vive la Nation'. The cry
        was repeated again and again by the whole French army, and the troops sang La Marseillaise and Ca ira. The cry
        had a crushing effect on Prussian morale, and in popular memory the cry and the singing under fire became
        the emblem of the battle.""")
    st.note(P(60, 60), "Kellermann: Vive la Nation", "event")
    st.put("pr-inf-n", state="wavering")
    st.put("pr-inf-s", state="wavering")

    st.step("council", "Brunswick breaks off", "As night approached", """
        To the surprise of nearly everyone, Brunswick broke off the action. As night approached, he, King Frederick
        William II and the Prussian officers met near the inn of La Lune, where Brunswick reportedly said, 'Here we will
        not strike', judging that the battle could not be carried on. The Prussians drew back and made no further
        attack. Casualties had risen no higher than 300 French and 200 Prussians.""")
    st.put("pr-brunswick", at=LALUNE, move="march", conjectural=True)
    st.put("pr-guns", state="ready")
    st.put("fr-guns", state="ready")
    st.put("fr-centre", state="ready")
    st.put("fr-left", state="ready")
    st.put("fr-right", state="ready")
    st.put("pr-inf-n", at=P(-1750, 500), move="retreat", state="ready", conjectural=True)
    st.put("pr-inf-s", at=P(-1800, -400), move="retreat", state="ready", conjectural=True)
    st.put("pr-cav", state="ready")
    st.note(LALUNE, "Council: 'Here we will not strike'", "event", conjectural=True)

    st.step("withdraw", "The Prussians pull back", "After the battle", """
        The Prussians rounded the French positions at a great distance and began a retreat eastward. The French
        pursuit was not seriously pressed. After the battle Kellermann moved his troops south of the Chalons road,
        leaving the Prussians a clear path to retreat, and Dumouriez, who took command of both French armies,
        negotiated with the Prussians while strengthening his forces.""")
    wide = (P(-2500, 1800),)
    st.put("pr-emigres", at=P(-2300, 3200), facing=45, move="retreat", via=wide, conjectural=True)
    st.put("pr-inf-s", at=P(-1800, 3600), facing=45, move="retreat", via=wide, conjectural=True)
    st.put("pr-guns", at=P(-1300, 3900), facing=45, move="retreat", via=wide, conjectural=True)
    st.put("pr-brunswick", at=P(-1000, 4050), facing=45, move="retreat", via=wide, conjectural=True)
    st.put("pr-inf-n", at=P(-700, 4200), facing=45, move="retreat", via=wide, conjectural=True)
    st.put("pr-cav", at=P(-100, 4500), facing=45, move="retreat", via=wide, conjectural=True)
    st.put("fr-left", at=P(-700, -2350), move="march", conjectural=True)
    st.put("fr-centre", at=P(100, -2250), move="march", conjectural=True)
    st.put("fr-right", at=P(1000, -2100), width=650, move="march", conjectural=True)
    st.put("fr-guns", at=P(500, -2250), move="march", conjectural=True)
    st.put("fr-cav", at=P(1600, -2600), move="march", conjectural=True)

    st.step("after", "A Republic, and a retreat", "September-November 1792", """
        The new National Convention, which took over from the Legislative Assembly on the day of the battle,
        abolished the monarchy and proclaimed the Republic within two days. Brunswick, with the army sick and short
        of food, withdrew toward Germany on 30 September without being attacked; he abandoned Verdun on 8 October and
        Longwy on 22 October. French troops took Mainz in October and won at Jemappes in November. Goethe, present
        with the Prussians, later wrote that a new epoch in the history of the world had begun.""")
    st.put("pr-emigres", at=P(1500, 4300), facing=90, move="retreat", conjectural=True)
    st.put("pr-inf-s", at=P(2100, 4500), facing=90, move="retreat", conjectural=True)
    st.put("pr-guns", at=P(2700, 4600), facing=90, move="retreat", conjectural=True)
    st.put("pr-brunswick", at=P(3100, 4700), facing=90, move="retreat", conjectural=True)
    st.put("pr-inf-n", at=P(3500, 4800), facing=90, move="retreat", conjectural=True)
    st.put("pr-cav", at=P(4200, 4900), facing=90, move="retreat", conjectural=True)

    return st.doc(
        slug="battle-of-valmy", kind="battle",
        entity={"name": "Battle of Valmy", "wikidata": "Q4411"},
        title="Battle of Valmy", date_label="20 September 1792", year=1792,
        intro="""The Battle of Valmy, fought in the rain of Champagne on 20 September 1792, was the first great success of
            revolutionary France in the War of the First Coalition. The Duke of Brunswick, leading a Prussian and
            allied army toward Paris, found Kellermann's army on a ridge by the village of Valmy, with Dumouriez's army
            nearby. What followed was an artillery duel more than a battle: casualties were only a few hundred a side, yet the
            invaders broke off and on 30 September withdrew toward Germany. The French stood east of the Prussians, behind
            their lines, and the Prussians fought with Paris at their backs. The result emboldened the new Convention to proclaim the Republic.""",
        outcome="French victory: Brunswick broke off the action and on 30 September withdrew toward Germany; the Republic was proclaimed within two days of the battle.",
        uncertainty="""Kellermann's arc from the Chalons road through the windmill to Mont Yron, the battery near La Lune and the council at
            La Lune are recorded, but exact line positions, unit frontages and the Prussian formations are not, nor is the side on
            which the Prussians rounded the French positions. Why Brunswick withdrew has never been definitively answered. Most
            historians point to a mix of the strong French position, the growing numbers and unexpected elan of the French,
            Brunswick's caution, and Prussian concern over the Russian invasion of Poland. Others have suggested a secret plea from
            Louis XVI or bribery paid with the Bourbon crown jewels; the historian Munro Price found no convincing proof of bribery.
            Dumouriez's force is usually named the Army of the North and Kellermann's the Army of the Centre, though Dumouriez is
            also described as taking command of the Army of the Centre after the rising of 10 August 1792.""",
        sources=[{"title": "Battle of Valmy - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Valmy", "kind": "web"},
                 {"title": "Charles William Ferdinand, Duke of Brunswick - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Charles_William_Ferdinand,_Duke_of_Brunswick", "kind": "web"}],
        sides=[
            {"id": "a", "name": "French armies", "color": "#1d4ed8",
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
