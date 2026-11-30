"""Battle of Actium, 2 September 31 BC — map story builder.

Anchors: strait between Actium (S shore, castle 20.761,38.9455; Punta 20.768,38.953 is the tip of the Actium
headland, wd Q216551) and Preveza (N shore, 20.7516,38.9572) from `places`; Nikopoli (20.7337,39.0265) marks the later victory city north of the field.
Orientation: Antony's fleet comes out of the Ambracian Gulf (east) and forms facing WEST; his right wing
(Antony, Poplicola) is north, left (Sosius) south, Cleopatra's squadron behind (east). Octavian's fleet waits to the
west facing EAST: Agrippa's left wing north, Arruntius centre, Lurius right wing south. Statilius Taurus's army
watches from the north shore; Antony's camp and army (Canidius) are on the Actium headland to the south.
Fleet lines, distances and the camp sites are reconstructions (ancient sources do not give coordinates).
Sources: Wikipedia "Battle of Actium" (Order of battle, Combat, Aftermath), via research tool.
"""
from pipeline.map_stories.geo import local
from pipeline.map_stories.layout import Story, column, local_frame

ANCHOR = (20.7655, 38.949)
P = local_frame(ANCHOR)


def PT(lonlat):
    e, n = local(lonlat, ANCHOR)
    return P(e, n)


A_EAST = 270  # Antony's fleet faces west
O_EAST = 90  # Octavian's fleet faces east


def build() -> dict:
    st = Story()

    # ---- 1 blockade
    st.step("blockade", "Antony bottled up in the gulf", "Summer 31 BC", """
        Antony's fleet lies inside the Gulf of Ambracia, its camp on the Actium headland to the south of the narrow mouth.
        Octavian's navy under Agrippa has crossed the Adriatic, and Octavian, with Agrippa's help, has occupied Patrae
        and Corinth and cut Antony's southward communications with Egypt. His fleet now holds the open sea west of the
        straits while Statilius Taurus's army sits on the northern shore. Disease and desertion have thinned Antony's
        rowing crews, and his army ashore is trapped as firmly as the ships.""",
        light="day")
    st.put("a-fleet", at=P(3500, -700), facing=250, width=1800, depth=500, shape="block", frame=False, conjectural=True)
    st.put("a-camp", at=P(300, -1500), facing=0, width=500, depth=300, conjectural=True)
    st.put("a-army", at=P(500, -1900), facing=0, width=700, depth=250, conjectural=True)
    st.put("o-army", at=P(-700, 2100), facing=180, width=700, depth=250, conjectural=True)
    st.put("o-fleet", at=P(-4300, 100), facing=O_EAST, width=3000, depth=300, shape="line", conjectural=True)
    st.put("a-antony", at=P(3300, -700))
    st.put("a-cleo", at=P(3900, -900))

    # ---- 2 decision
    st.step("decision", "Planning the breakout", "Summer 31 BC, before the battle", """
        Antony cannot man the whole armada, so he burns the ships he can no longer crew. The galleys he keeps are
        mostly quinqueremes and quadriremes, heavier and wider than Octavian's and carrying
        marines, archers and ballistae. His officer Quintus Dellius defects to Octavian, bringing Antony's battle
        plans. According to Dio, Octavian learns that Antony and Cleopatra mean to break past the blockade and escape;
        he at first wants to let their flagships through, but Agrippa persuades him to fight.""")
    st.put("a-fleet", at=P(2200, -400), facing=250, width=1600, depth=400, state="ready", frame=True)
    st.put("a-cleo", at=P(2600, -500))
    st.note(P(900, 250), "Gulf mouth: the narrow straits", "label")
    st.note(P(-300, -400), "Actium: temple and headland", "label")

    # ---- 3 emerging
    st.step("emerging", "The fleet emerges through the straits", "Morning, 2 September 31 BC", """
        On the morning of 2 September Antony leads his galleys out through the straits towards the open sea, their
        towers full of armed men. He has ordered the ships to carry their sails, for a better chance to pursue or to
        flee. Cleopatra, aboard her flagship the Antonias, commands 60 ships at the rear, at the mouth of the gulf.
        Octavian's fleet, in three divisions under Agrippa, Arruntius and Lurius, waits beyond the straits.""")
    st.put("a-fleet", at=P(-300, -300), facing=A_EAST, width=500, depth=1200, move="advance", state="ready")
    st.put("a-cleo", at=P(800, -300), facing=A_EAST, move="advance")
    st.put("a-antony", at=P(-300, -300), move="advance")
    st.put("o-left", at=P(-4300, -1025), facing=O_EAST, width=1000, depth=200, conjectural=True)
    st.put("o-centre", at=P(-4300, -2215), facing=O_EAST, width=1000, depth=200, conjectural=True)
    st.put("o-right", at=P(-4300, -3490), facing=O_EAST, width=1000, depth=200, conjectural=True)
    st.hide("o-fleet")
    st.put("o-agrippa", at=P(-4300, -1025))
    st.pin("o-agrippa", "o-left")

    # ---- 4 deployment
    st.step("lines", "The lines form off the mouth", "Late morning", """
        Antony deploys his ships in a long line facing west, a short way beyond the shore. Antony and Lucius Gellius
        Poplicola hold the right wing to the north, Marcus Octavius and Marcus Insteius the centre, and Gaius Sosius
        the left to the south. Cleopatra's squadron stays behind them. Octavian's three divisions wait out at sea,
        beyond the range of the big ships' catapults.""")
    st.put("a-right", at=P(-1250, -1195), facing=A_EAST, width=1100, depth=140, conjectural=True)
    st.put("a-centre", at=P(-1250, -2300), facing=A_EAST, width=1300, depth=140, conjectural=True)
    st.put("a-left", at=P(-1250, -3405), facing=A_EAST, width=1100, depth=140, conjectural=True)
    st.hide("a-fleet")
    st.put("a-antony", at=P(-1250, -1195))
    st.pin("a-antony", "a-right")
    st.put("a-cleo", at=P(-400, -2215), facing=A_EAST, width=500, depth=150, move="advance")
    st.put("o-left", at=P(-3200, -1025), move="advance")
    st.put("o-centre", at=P(-3200, -2215), move="advance")
    st.put("o-right", at=P(-3200, -3490), move="advance")
    st.note(P(-2200, -4170), "Out of catapult range", "label", conjectural=True)

    # ---- 5 standoff
    st.step("standoff", "Octavian will not come in", "Around noon", """
        Antony hopes to use his biggest ships to drive back Agrippa's wing at the northern end of the line, but
        Octavian's whole fleet, aware of the plan, stays out of range. By about noon the fleets are in formation and
        Octavian still refuses to be drawn out, so Antony is forced to extend his line away from the protection of
        the shore and attack.""")
    st.put("a-right", at=P(-1900, -1195), move="advance")
    st.put("a-centre", at=P(-1900, -2300), move="advance")
    st.put("a-left", at=P(-1900, -3405), move="advance")
    st.put("o-left", at=P(-3900, -1025), move="back_water")
    st.put("o-centre", at=P(-3900, -2215), move="back_water")
    st.put("o-right", at=P(-3900, -3490), move="back_water")
    st.put("a-cleo", at=P(-700, -2215), move="advance")

    # ---- 6 wings engage
    st.step("wings", "The wings clash", "Early afternoon", """
        Shortly after midday Antony engages, and Sosius launches the first attack from his left wing. Pelling notes that two former consuls
        commanded Antony's wings, a sign that the main action was expected there. Octavian's smaller, handier
        Liburnian vessels get in close, shoot arrows and ballista-launched stones at the marines on the fighting
        decks, and pull back again.""")
    st.put("a-right", at=P(-2300, -1195), facing=A_EAST, state="engaged", move="attack")
    st.put("o-left", at=P(-3000, -1025), facing=O_EAST, state="engaged", move="attack")
    st.put("a-centre", at=P(-2000, -2300))
    st.put("o-centre", at=P(-3500, -2215), move="advance")
    st.put("a-left", at=P(-2200, -3405), state="engaged", move="attack")
    st.put("o-right", at=P(-3300, -3490), state="engaged", move="attack")
    st.note(P(-2750, -3750), "Sosius opens the attack", "event", conjectural=True)

    # ---- 7 grappling
    st.step("grapple", "Oars, missiles and grappling hooks", "Afternoon", """
        The battle rages all afternoon without a decisive result. Antony's bows, armoured with bronze plates and
        square-cut timbers, make ramming difficult, so the only way to disable one of his galleys is to smash its oars:
        immobile and cut off from its fleet, it can be swamped by boarders. Agrippa's grappling device, the harpax,
        makes boarding the tall ships a little easier. From their high decks Antony's troops rain missiles onto the
        smaller, lower ships, but his heavy galleys are hard to manoeuvre and many are short of rowers.""")
    st.put("a-centre", at=P(-2250, -2300), state="engaged", move="attack")
    st.put("o-centre", at=P(-3150, -2215), state="engaged", move="attack")
    st.put("a-right", state="engaged")
    st.put("a-left", state="engaged")
    st.note(P(-2750, -1705), "Oars smashed; ships isolated", "clash")
    st.fire("o-centre", P(-2350, -2300), "arrows and stones")

    # ---- 8 Cleopatra breaks
    st.step("cleopatra", "Cleopatra's squadron sails for the open sea", "Afternoon", """
        Cleopatra's squadron, in the rear, retreats to the open sea without engaging. A favourable breeze springs
        up, and under the sails Antony ordered carried her ships move swiftly through the area of the main fighting,
        heading for the Peloponnese, and are soon out of sight. Partisan Roman writers later accused her of cowardly
        desertion, but keeping the sails aboard may have been meant to break the blockade and save as much of the
        fleet as possible. Lange argues that Antony would have had victory within reach but for her retreat.""")
    st.put("a-cleo", at=P(-2800, -4900), facing=200, move="sail", via=[P(-1500, -2470), P(-2500, -2640)], conjectural=True)
    st.note(P(-2800, -4700), "Cleopatra's ships run for the open sea", "event", conjectural=True)

    # ---- 9 Antony follows
    st.step("antony-flees", "Antony slips away", "Afternoon", """
        Antony has not seen the signal; believing it is mere panic and all is lost, he follows the fleeing squadron.
        The flight spreads fast: everywhere sails are unfurled, and towers and other heavy fighting gear go overboard.
        Antony moves with his flag to a smaller vessel and, with a few ships as escort, breaks through Octavian's
        lines. He later boards Cleopatra's ship, known by its purple sails, and the two head for Tainaron.""")
    st.put("a-antony", at=P(-3700, -4900), facing=200, move="sail", via=[P(-2100, -1365), P(-2800, -2640), P(-3300, -3400)], conjectural=True)

    # ---- 10 night
    st.step("night", "Fire and surrender after dark", "Evening and night", """
        Some of Antony's ships fight on, and only long after nightfall, with many of them blazing from the firebrands
        thrown onto them, is the work done. The ships left behind are captured or sunk. Octavian works to save the
        crews of the burning vessels and spends the whole night on board.""", light="night")
    st.put("a-right", state="burning")
    st.put("a-centre", state="burning")
    st.put("a-left", state="sunk")
    st.put("o-left", state="ready")
    st.put("o-centre", state="ready")
    st.put("o-right", state="ready")
    st.note(P(-2300, -2045), "Ships blaze long after dark", "death")

    # ---- 11 aftermath
    st.step("aftermath", "The army has no one left to fight for", "3 September 31 BC and after", """
        Antony's army, equal in size to Octavian's, holds the Actium camp but has lost its general and its fleet.
        Under cover of darkness some 19 legions and 12,000 cavalry flee before Antony can engage Octavian in a land
        battle. The next day Antony's camp is occupied, and troops retreating towards Macedonia are followed and
        forced to surrender, ending the war in Greece. Antony and Cleopatra escape to Egypt with 60 ships, and
        Octavian follows to Alexandria the next summer.""", light="day")
    st.put("a-army", state="wavering")
    st.put("o-army", at=P(-300, 800), facing=180, move="advance")
    st.put("a-right", state="destroyed")
    st.put("a-centre", state="destroyed")
    st.hide("a-left")
    st.put("o-left", at=P(-1900, -1300), facing=O_EAST)
    st.put("o-centre", at=P(-1900, -2300))
    st.put("o-right", at=P(-1900, -3400))
    st.put("o-agrippa", at=P(-1900, -1300))
    st.note(PT((20.761, 38.9455)), "Antony's camp occupied", "capture")

    return st.doc(
        slug="battle-of-actium", kind="naval_battle",
        entity={"name": "Battle of Actium", "wikidata": "Q160387"},
        title="Battle of Actium", date_label="2 September 31 BC", year=-31,
        intro=("On 2 September 31 BC the fleet of Mark Antony and Cleopatra came out of the narrow mouth of the Gulf of "
               "Ambracia on the Ionian coast of Greece and fought the navy of Octavian under his admiral Marcus Agrippa. "
               "It was the climax of more than a decade of rivalry between Octavian and Antony. Antony's heavy galleys, "
               "towers full of armed men, were short of rowers after desertion and an outbreak of malaria, while "
               "Octavian's smaller ships, with better-trained crews, could get in close, strike and pull back. The fight "
               "went on through the afternoon without a decisive result until Cleopatra's squadron sailed for the open sea "
               "and Antony followed, leaving the rest of his fleet and his army behind. It decided the war and opened "
               "Octavian's road to sole power at Rome."),
        outcome=("Octavian won: the Antonian ships left behind were captured or sunk, Antony's land army deserted or "
                 "surrendered, and Octavian became master of Rome."),
        uncertainty=("The lines, distances and camp positions are reconstructions. Fleet sizes vary: Antony is given about "
                     "500 ships on reaching Actium, 250 larger galleys in the battle, or an estimated 140; Octavian 400 "
                     "galleys, or an estimated 260. The casualty figures (over 5,000 killed and 250 ships sunk or captured "
                     "on Antony's side, about 2,500 killed on Octavian's) come without a named authority. By one account "
                     "Cleopatra's squadron retreated to the open sea without engaging after an afternoon of indecisive "
                     "fighting; by another it withdrew early in the battle. Two accounts credit a last-ditch effort by her "
                     "fleet with sparing or rescuing Antony and his remaining forces. The fighting ended long after nightfall by one account, on "
                     "the morning of 3 September by another. J. M. Carter proposes a different battle: Antony, close to the "
                     "shore in a quasi-horseshoe formation, spread Octavian's ships to the north and south and escaped "
                     "through the hole this left in the middle, an account this story does not follow."),
        sources=[{"title": "Battle of Actium - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Actium", "kind": "web"}],
        sides=[
            {"id": "a", "name": "Antony and Cleopatra", "color": "#b91c1c",
             "polity": {"name": "Ptolemaic Kingdom", "wikidata": "Q2320005"},
             "commanders": [
                 {"name": "Mark Antony", "wikidata": "Q51673", "role": "Commander, right wing"},
                 {"name": "Gaius Sosius", "wikidata": "Q705416", "role": "Left wing"},
                 {"name": "Lucius Gellius Poplicola", "wikidata": "Q1283545", "role": "Right wing"},
                 {"name": "Cleopatra", "wikidata": "Q635", "role": "Queen of Egypt, rear squadron"}],
             "strength": "250 to 500 larger galleys (an estimated 140 in one account); 20,000 to 70,000 infantry and 2,000 archers aboard",
             "losses": "Over 5,000 killed; 250 ships sunk or captured"},
            {"id": "o", "name": "Octavian", "color": "#1d4ed8",
             "polity": {"name": "Octavian's forces"},
             "commanders": [
                 {"name": "Marcus Vipsanius Agrippa", "wikidata": "Q48174", "role": "Admiral, left wing"},
                 {"name": "Lucius Arruntius", "wikidata": "Q727792", "role": "Centre"},
                 {"name": "Marcus Lurius", "wikidata": "Q1558039", "role": "Right wing"},
                 {"name": "Octavian", "wikidata": "Q1405", "role": "Consul, overall commander"}],
             "strength": "250 to 400 galleys (an estimated 260 in one account); 16,000 infantry and 3,000 archers aboard",
             "losses": "About 2,500 killed"},
        ],
        units=[
            {"id": "a-fleet", "side": "a", "kind": "fleet", "label": "Antony's fleet in the gulf"},
            {"id": "a-right", "side": "a", "kind": "warship", "label": "Right wing: Antony, Poplicola"},
            {"id": "a-centre", "side": "a", "kind": "warship", "label": "Centre: Octavius, Insteius"},
            {"id": "a-left", "side": "a", "kind": "warship", "label": "Left wing: Sosius"},
            {"id": "a-cleo", "side": "a", "kind": "fleet", "label": "Cleopatra's squadron"},
            {"id": "a-antony", "side": "a", "kind": "commander", "label": "Mark Antony"},
            {"id": "a-camp", "side": "a", "kind": "camp", "label": "Antony's camp"},
            {"id": "a-army", "side": "a", "kind": "army", "label": "Antony's land army (Canidius)"},
            {"id": "o-fleet", "side": "o", "kind": "fleet", "label": "Octavian's fleet"},
            {"id": "o-left", "side": "o", "kind": "warship", "label": "Left wing: Agrippa"},
            {"id": "o-centre", "side": "o", "kind": "warship", "label": "Centre: Arruntius"},
            {"id": "o-right", "side": "o", "kind": "warship", "label": "Right wing: Lurius"},
            {"id": "o-agrippa", "side": "o", "kind": "commander", "label": "Agrippa"},
            {"id": "o-army", "side": "o", "kind": "army", "label": "Octavian's army (Statilius Taurus)"},
        ],
        terrain=[
            {"id": "actium", "kind": "site", "label": "Actium", "at": PT((20.76108, 38.94548))},
            {"id": "preveza", "kind": "town", "label": "Preveza", "at": PT((20.75162, 38.95717))},
            {"id": "punta", "kind": "label", "label": "Punta (Actium side of the mouth)", "at": PT((20.768, 38.953))},
            {"id": "lefkada", "kind": "label", "label": "Lefkada island, south", "at": PT((20.7097, 38.8353))},
            {"id": "nikopolis", "kind": "site", "label": "Site of Nikopolis (founded after the war)", "at": PT((20.73367, 39.02646))},
            {"id": "octavian-camp", "kind": "camp", "label": "Octavian's camp, on a hill north of Nicopolis", "conjectural": True,
             "area": [[a, b] for a, b in [PT((20.728, 39.037)), PT((20.740, 39.037)), PT((20.740, 39.031)), PT((20.728, 39.031))]]},
            {"id": "antony-camp", "kind": "camp", "label": "Antony's camp, Actium headland", "conjectural": True,
             "area": [[a, b] for a, b in [P(0, -1200), P(800, -1200), P(800, -1800), P(0, -1800)]]},
        ],
    )
