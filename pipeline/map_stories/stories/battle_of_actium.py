"""Battle of Actium, 2 September 31 BC — map story builder.

Anchors: strait between Actium (S shore, castle 20.761,38.9455) and Preveza/Punta (N shore, 20.768,38.953)
from `places`; Nikopoli (20.7337,39.0265) marks the later victory city north of the field.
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
        Octavian's navy under Agrippa has crossed the Adriatic, taken Patrae and Corinth and cut the sea road to Egypt,
        and now holds the open sea west of the straits while Statilius Taurus's army sits on the northern shore. Disease
        and desertion have thinned Antony's rowing crews, and the Roman army ashore is blockaded as firmly as the ships.""",
        light="day")
    st.put("a-fleet", at=P(3500, -700), facing=250, width=1800, depth=500, shape="block", frame=False, conjectural=True)
    st.put("a-camp", at=P(300, -1500), facing=0, width=500, depth=300, conjectural=True)
    st.put("a-army", at=P(500, -1900), facing=0, width=700, depth=250, conjectural=True)
    st.put("o-army", at=P(-700, 2100), facing=180, width=700, depth=250, conjectural=True)
    st.put("o-fleet", at=P(-4300, 100), facing=O_EAST, width=3000, depth=300, shape="line", conjectural=True)
    st.put("a-antony", at=P(3300, -700))
    st.put("a-cleo", at=P(3900, -900))

    # ---- 2 decision
    st.step("decision", "Breakout, not a fight to the finish", "Late August 31 BC", """
        Antony cannot feed or man the whole armada, so he burns the surplus ships and crowds marines, archers and
        siege engines onto about 140 of the heavier galleys. The sources disagree on his intent: a clean escape to
        Egypt with the treasure, or a fighting victory. The defection of his officer Quintus Dellius to Octavian
        carries his plans across the lines, and Octavian's staff prepare to meet whatever emerges.""")
    st.put("a-fleet", at=P(2200, -400), facing=250, width=1600, depth=400, state="ready", frame=True)
    st.put("a-cleo", at=P(2600, -500))
    st.note(P(900, 250), "Gulf mouth: the narrow straits", "label")
    st.note(P(-300, -400), "Actium: temple and headland", "label")

    # ---- 3 emerging
    st.step("emerging", "The fleet emerges through the straits", "Morning, 2 September 31 BC", """
        Early on 2 September Antony's galleys row out of the gulf in column, with towers manned and sails stowed for
        battle, though some ships keep their sails aboard. Antony himself leads, with Cleopatra's squadron and the
        treasure ships behind. Octavian's fleet, in three divisions under Agrippa, Arruntius and Lurius, waits well
        out in the open water beyond the entrance, refusing to be drawn into the narrow channel.""")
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
        the left to the south. Cleopatra's squadron stays in the rear, tight behind the centre. Octavian's three
        divisions halt a little way out, close enough to see but outside the range of the big ships' catapults.""")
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
        Antony hopes his heavy right wing can hammer Agrippa's northern division back against open water, but Octavian,
        forewarned by Dellius, backs his whole fleet away to sea rather than fight beside the shore. Antony's line is
        dragged farther from the protection of the coast. By about noon the fleets face each other in formation and
        Octavian still declines to close, so Antony must advance to attack or give up the plan.""")
    st.put("a-right", at=P(-1900, -1195), move="advance")
    st.put("a-centre", at=P(-1900, -2300), move="advance")
    st.put("a-left", at=P(-1900, -3405), move="advance")
    st.put("o-left", at=P(-3900, -1025), move="back_water")
    st.put("o-centre", at=P(-3900, -2215), move="back_water")
    st.put("o-right", at=P(-3900, -3490), move="back_water")
    st.put("a-cleo", at=P(-700, -2215), move="advance")

    # ---- 6 wings engage
    st.step("wings", "The wings clash", "Early afternoon", """
        The fight opens on the wings, where the two former consuls commanded for Antony. Octavian's smaller, handier
        liburnian-type ships dart in, shoot at the crowded decks with arrows and ballista bolts, and slip away before
        the big galleys can ram or board. Agrippa pulls his northern squadron out to the left to outflank Antony's
        right, forcing Antony to stretch his own wing and open gaps in his line.""")
    st.put("a-right", at=P(-2300, -1025), facing=A_EAST, state="engaged", move="attack")
    st.put("o-left", at=P(-3000, -855), facing=O_EAST, state="engaged", move="attack")
    st.put("a-centre", at=P(-2000, -2300))
    st.put("o-centre", at=P(-3500, -2215), move="advance")
    st.put("a-left", at=P(-2200, -3405), state="engaged", move="attack")
    st.put("o-right", at=P(-3300, -3490), state="engaged", move="attack")
    st.note(P(-2650, -940), "Agrippa stretches north", "event", conjectural=True)

    # ---- 7 grappling
    st.step("grapple", "Rams, bolts and grappling hooks", "Afternoon", """
        The struggle becomes a thousand small fights. Antony's armoured bows and tall sides make rams almost useless
        against him, so Octavian's captains aim at his oars, immobilise single galleys and gather around them. Agrippa's
        grapnel, the harpax, helps pull isolated ships alongside for boarding. Antony's marines and archers rain missiles
        on the lower hulls, and without enough rowers his heavy ships cannot come back to rescue their own.""")
    st.put("a-centre", at=P(-2250, -2300), state="engaged", move="attack")
    st.put("o-centre", at=P(-3150, -2215), state="engaged", move="attack")
    st.put("a-right", state="engaged")
    st.put("a-left", state="engaged")
    st.note(P(-2750, -1705), "Oars smashed; ships isolated", "clash")
    st.fire("o-centre", P(-2350, -2300), "bolts")

    # ---- 8 Cleopatra breaks
    st.step("cleopatra", "Cleopatra's squadron sails for the open sea", "Mid-afternoon", """
        In the rear Cleopatra's squadron hoists sail. A breeze rising from the right quarter fills the canvas,
        and the Egyptian ships stand through the fighting, apparently through a gap in the line, and run for open
        water to the south without engaging. Whether this was a prearranged flight with the treasure or a panic is
        debated, but its effect on the battle is not: Antony's reserve and his ablest escape route go with it.""")
    st.put("a-cleo", at=P(-2800, -4900), facing=200, move="sail", via=[P(-1500, -2470), P(-2500, -2640)], conjectural=True)
    st.note(P(-2800, -4700), "Cleopatra's ships run for the open sea", "event", conjectural=True)

    # ---- 9 Antony follows
    st.step("antony-flees", "Antony slips away", "Late afternoon", """
        Antony takes the flight for panic, or follows it by design. He drops from his great flagship into a smaller,
        faster vessel and, with a handful of escorts, breaks through Octavian's line after the Egyptian squadron.
        Many of his captains never see the signal. His right wing and centre fight on without a commander,
        towers and heavy fighting gear are thrown overboard, and the ships that stay are gradually hemmed in.""")
    st.put("a-antony", at=P(-3300, -5000), facing=200, move="sail", via=[P(-2100, -1365), P(-2800, -2640)], conjectural=True)

    # ---- 10 night
    st.step("night", "Fire and surrender after dark", "Evening and night", """
        Left leaderless, Antony's remaining ships clump together. Octavian's men throw firebrands, and many galleys
        burn well into the night; others yield or are rammed and sunk. Sources count over 5,000 Antonian dead, 250 ships
        sunk or taken and about 2,500 men lost on Octavian's side. Antony's ships that still can run for the shore.""", light="night")
    st.put("a-right", at=P(-2600, -855), state="burning", move="rout")
    st.put("a-centre", state="burning")
    st.put("a-left", state="sunk")
    st.put("o-left", state="ready")
    st.put("o-centre", state="ready")
    st.put("o-right", state="ready")
    st.note(P(-2300, -2045), "Ships blaze long after dark", "death")

    # ---- 11 aftermath
    st.step("aftermath", "The army has no one left to fight for", "3 September 31 BC and after", """
        Antony's army, equal in size to Octavian's, holds the Actium camp but has lost its general and its fleet.
        Under cover of darkness nineteen legions and twelve thousand cavalry slip away. Pursued into Macedonia
        and offered terms, they submit within days, and Antony's camp is taken, ending the campaign in Greece.
        Antony and Cleopatra reach Egypt, and Octavian follows to Alexandria the next summer.""", light="day")
    st.put("a-army", state="wavering")
    st.put("o-army", at=P(-300, 800), facing=180, move="advance")
    st.put("a-right", state="destroyed")
    st.put("a-centre", state="destroyed")
    st.hide("a-left")
    st.put("o-left", at=P(-1900, -1300), facing=A_EAST)
    st.put("o-centre", at=P(-1900, -2300))
    st.put("o-right", at=P(-1900, -3400))
    st.put("o-agrippa", at=P(-1900, -1300))
    st.note(PT((20.761, 38.9455)), "Camp occupied; the war is over", "capture")

    return st.doc(
        slug="battle-of-actium", kind="naval_battle",
        entity={"name": "Battle of Actium", "wikidata": "Q160387"},
        title="Battle of Actium", date_label="2 September 31 BC", year=-31,
        intro=("On 2 September 31 BC the fleet of Mark Antony and Cleopatra came out of the narrow mouth of the Gulf of "
               "Ambracia on the Ionian coast of Greece and fought the navy of Octavian under his admiral Marcus Agrippa. "
               "The two sides were the last great rivals of the Roman civil wars. Antony's heavy galleys, towers full of "
               "marines and archers, were poorly rowed after months of fever and desertion, while Octavian's lighter, "
               "better-trained ships could dart in and out. The fight went on through the afternoon without a clear result "
               "until Cleopatra's squadron sailed for the open sea and Antony followed, leaving his fleet and army to be "
               "taken. It decided the war and cleared Octavian's road to sole power at Rome."),
        outcome="Octavian won: Antony's fleet was destroyed or captured, his army surrendered, and Octavian became master of Rome.",
        uncertainty=("Ancient sources give no coordinates, so the lines, distances and camp positions are reconstructions "
                     "(marked conjectural). Fleet sizes vary widely (Antony 140 to 500 ships, Octavian 260 to 400). Scholars "
                     "disagree whether Antony meant to break out with the treasure or to win, whether Cleopatra's departure "
                     "was planned, and how the escape route lay; J. M. Carter proposes a horseshoe near the shore with a "
                     "deliberate gap, which this story does not follow."),
        sources=[{"title": "Battle of Actium - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Actium", "kind": "web"}],
        sides=[
            {"id": "a", "name": "Antony and Cleopatra", "color": "#b91c1c",
             "polity": {"name": "Ptolemaic Kingdom", "wikidata": "Q2320005"},
             "commanders": [
                 {"name": "Mark Antony", "wikidata": "Q51673", "role": "Triumvir, commander of the right wing"},
                 {"name": "Gaius Sosius", "wikidata": "Q705416", "role": "Left wing"},
                 {"name": "Lucius Gellius Poplicola", "wikidata": "Q1283545", "role": "Right wing"},
                 {"name": "Cleopatra", "wikidata": "Q635", "role": "Queen of Egypt, rear squadron"}],
             "strength": "c. 140 to 500 ships; 20,000 to 70,000 troops aboard",
             "losses": "Over 5,000 killed; 250 ships sunk or captured"},
            {"id": "o", "name": "Octavian", "color": "#1d4ed8",
             "polity": {"name": "Octavian's forces"},
             "commanders": [
                 {"name": "Marcus Vipsanius Agrippa", "wikidata": "Q48174", "role": "Admiral, left wing"},
                 {"name": "Lucius Arruntius", "wikidata": "Q727792", "role": "Centre"},
                 {"name": "Marcus Lurius", "wikidata": "Q1558039", "role": "Right wing"},
                 {"name": "Octavian", "wikidata": "Q1405", "role": "Triumvir"}],
             "strength": "c. 260 to 400 ships; 16,000 infantry aboard",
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
            {"id": "punta", "kind": "label", "label": "Punta (north shore of the mouth)", "at": PT((20.768, 38.953))},
            {"id": "lefkada", "kind": "label", "label": "Lefkada island, south", "at": PT((20.7097, 38.8353))},
            {"id": "nikopolis", "kind": "site", "label": "Site of Nikopolis (founded after the war)", "at": PT((20.73367, 39.02646))},
            {"id": "octavian-camp", "kind": "camp", "label": "Octavian's camp, north shore", "conjectural": True,
             "area": [[a, b] for a, b in [P(-1300, 2400), P(-300, 2400), P(-300, 1800), P(-1300, 1800)]]},
            {"id": "antony-camp", "kind": "camp", "label": "Antony's camp, Actium headland", "conjectural": True,
             "area": [[a, b] for a, b in [P(0, -1200), P(800, -1200), P(800, -1800), P(0, -1800)]]},
        ],
    )
