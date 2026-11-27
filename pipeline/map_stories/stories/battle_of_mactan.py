"""Battle of Mactan, 27 April 1521 — map story builder.
Anchors: Mactan Shrine (124.01514, 10.31097, OSM) as the traditional landing/battle site on Mactan's north-east shore; Cebu City
(123.90182, 10.29349) for Humabon's port, about 12 km west. Beach drawn east-west with the sea to the north (conjectural; the exact
beach is unknown). Orientation: the Spaniards land from the north and face south (180); the Mactan warriors face north (0), in three
bodies as Pigafetta describes (front plus both flanks). Reef, houses and ship positions are conjectural reconstructions.
Sources: Wikipedia Battle of Mactan (Pigafetta's account is the only eyewitness record).
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (124.01514, 10.31097)
P = local_frame(ANCHOR)
CEBU = (123.90182, 10.29349)
PC = local_frame(CEBU)
MACTAN = [[123.92292, 10.29502], [123.9377, 10.28959], [123.92424, 10.28018], [123.94036, 10.26182], [123.93245, 10.25143], [123.94692, 10.24229], [123.96694, 10.25793], [123.96587, 10.26217], [123.97184, 10.25392], [123.98226, 10.25678], [123.99246, 10.27132], [123.9888, 10.27741], [124.00765, 10.28716], [124.04568, 10.33332], [124.01233, 10.31122], [123.99576, 10.31952], [123.98576, 10.33399], [123.94316, 10.31105], [123.93938, 10.30282], [123.93703, 10.30538], [123.93611, 10.30452], [123.93574, 10.30489], [123.93527, 10.30445], [123.93893, 10.29599], [123.93417, 10.29255], [123.92292, 10.29502]]


CAM = {"center": list(offset(ANCHOR, 0, 150)), "zoom": 15.2}


def build() -> dict:
    st = Story()
    # step 1: Cebu
    st.step("cebu", "Humabon's offer", "Late April 1521", """Magellan's three ships lie at Cebu, where Rajah Humabon and his queen have taken baptism and a pact of friendship is sworn. Humabon had ordered neighbouring chiefs to feed the ships and accept the new faith. Most obeyed, but Lapulapu of nearby Mactan refused, and Humabon and Zula suggested that Magellan help bring him to heel. Magellan saw a chance to strengthen his standing with the most powerful ruler of the Visayas, and agreed to go.""")
    st.put("fleet", at=PC(-300, 400), facing=90, state="ready")
    st.put("humabon", at=PC(600, 100), facing=270)
    st.put("allies", at=PC(900, 500), facing=90, state="ready")
    st.put("lapulapu", at=P(0, -900), facing=0, frame=False, conjectural=True)
    # step 2: crossing
    st.step("crossing", "Crossing the channel", "Night of 26-27 April", """Magellan chooses a small landing party rather than the whole fleet: sixty men in armour, with the crossbowmen and musketeers, carried in boats towards Mactan about twelve kilometres east. Allied Cebuan boats follow. Pigafetta says Magellan told Humabon and his people to watch from a distance and see how Europeans fought. The ships themselves stay behind, since the shallows off Mactan will not take them close inshore.""")
    st.put("boats", at=P(-6000, 3000), facing=90, conjectural=True)
    st.put("boats", at=P(-300, 700), move="sail", facing=135, conjectural=True)
    st.put("allies", at=P(500, 1500), move="sail", facing=135, state="ready", frame=False, conjectural=True)
    st.put("humabon", at=P(450, 650), move="sail", facing=225, conjectural=True)
    st.put("fleet", at=PC(-300, 400), frame=False)
    # step 3: reef
    st.step("reef", "Stopped by the reef", "Dawn, 27 April", """At first light the boats find a reef or shallow flat off the beach that keeps them a long way from shore. Magellan leaves the crossbowmen and musketeers in the boats and wades in with forty-nine men, the water reaching their thighs, while the guns cannot reach the target. Waiting for him on land are Lapulapu's warriors, who Pigafetta numbers at around 1,500, though other estimates run higher. They have drawn up in three bodies, one ahead and one on each flank.""", camera=CAM)
    st.put("boats", at=P(0, 520), facing=180, state="ready", conjectural=True)
    st.put("spanish", at=P(0, 330), facing=180, width=34, depth=7, state="ready", conjectural=True)
    st.put("magellan", at=P(0, 330), facing=180)
    st.pin("magellan", "spanish")
    st.put("mactan-left", at=P(-190, -180), facing=20, width=130, depth=26, state="ready", conjectural=True)
    st.put("mactan-centre", at=P(0, -230), facing=0, width=130, depth=26, state="ready", conjectural=True)
    st.put("mactan-right", at=P(190, -180), facing=340, width=130, depth=26, state="ready", conjectural=True)
    st.put("lapulapu", at=P(0, -340), facing=0, frame=True, conjectural=True)
    # step 4: landing
    st.step("landing", "Wading ashore", "Early morning", """The Spaniards struggle through the surf and onto the sand, already in range of a storm of missiles. The Mactan warriors throw bamboo and rattan spears, shoot arrows, hurl fire-hardened sticks and stones, and begin to close on the front and both flanks. Steel helmets and armour turn most of the shots, so few men fall, but the continuous barrage wears at their nerve. The boats fire from a very long range, and their shots fall short or are easily avoided.""", camera=CAM)
    st.put("spanish", at=P(0, 60), move="advance", state="engaged", conjectural=True)
    st.put("mactan-left", at=P(-140, 0), move="attack", facing=45, state="engaged", conjectural=True)
    st.put("mactan-centre", at=P(0, -40), move="attack", facing=0, state="engaged", conjectural=True)
    st.put("mactan-right", at=P(140, 0), move="attack", facing=315, state="engaged", conjectural=True)
    st.put("boats", state="engaged")
    st.fire("boats", P(0, 0), "futile fire from afar")
    st.note(P(0, 480), "Boats held back by reef", "label", conjectural=True)
    # step 5: houses
    st.step("houses", "Burning the houses", "Mid-morning", """Hoping to ease the pressure on his men, Magellan sends a few of them to set fire to the nearby houses. It backfires: the flames enrage the Mactans rather than frightening them. The boats keep up fire for about half an hour until their ammunition is spent, and from that distance Magellan cannot signal them to stop and save powder. The fight on the beach has now lasted a long while with the Spaniards still holding together in a tight group.""", camera=CAM)
    st.note(P(60, -100), "Houses set alight", "event", conjectural=True)
    st.put("mactan-centre", state="engaged", at=P(0, -20), move="advance", conjectural=True)
    # step 6: arrow
    st.step("arrow", "The poisoned arrow", "Around two hours into the fight", """Mactan warriors aim low at the unarmoured legs. Pigafetta reports that Magellan took a poisoned arrow in the right leg and ordered a slow retreat. Many of his men ignored him and fought on, and only a handful stayed near him. Seeing the defence weaken, the Mactans charged in close combat with spears, swords and kampilan, and many went specifically for the captain-general.""", camera=CAM)
    st.put("mactan-left", at=P(-100, 30), move="charge", facing=90, state="engaged", conjectural=True)
    st.put("mactan-right", at=P(100, 30), move="charge", facing=270, state="engaged", conjectural=True)
    st.put("spanish", at=P(0, 80), move="retreat", state="wavering", conjectural=True)
    st.note(P(0, 110), "Magellan wounded in the leg", "event", conjectural=True)
    # step 7: death
    st.step("death", "Magellan falls", "Late morning", """Wounded in the arm by a spear and then cut on the left leg by a sword, Magellan collapses face down in the shallows. Those beside him are overpowered, and men who come to help him are cut down. Pigafetta, who fought alongside him and was himself wounded, wrote that the Mactans surged over their commander and killed him. Native Christian allies who had joined the fight were struck down too.""", camera=CAM)
    st.put("spanish", at=P(0, 120), state="routed", move="retreat", conjectural=True)
    st.put("magellan", state="killed")
    st.note(P(0, 150), "Magellan killed", "death", conjectural=True)
    st.put("mactan-centre", at=P(0, 100), move="pursuit", facing=0, state="engaged", conjectural=True)
    # step 8: escape
    st.step("escape", "Survivors reach the boats", "Late morning", """Pigafetta and a few others reach the boats and are carried off. Humabon and Zula, as ordered, had stood well off and watched without taking part. The Spanish dead are put at about a dozen against some fifteen Mactan dead, though counts differ. Lapulapu's men recover Magellan's body; the Europeans never get it back.""", camera=CAM)
    st.put("boats", at=P(0, 650), move="retreat", facing=0, state="ready", conjectural=True)
    st.put("spanish", at=P(0, 500), move="retreat", state="routed", conjectural=True)
    st.put("mactan-centre", at=P(0, 20), state="ready", facing=0, conjectural=True)
    st.put("mactan-left", at=P(-140, 20), state="ready", conjectural=True)
    st.put("mactan-right", at=P(140, 20), state="ready", conjectural=True)
    # step 9: aftermath
    st.step("aftermath", "Betrayal at Cebu", "Following days", """Humabon offers goods for the return of the dead, but Lapulapu refuses. Survivors who come ashore at Cebu are poisoned at a feast Humabon gives, and the ships hurry out. Juan Sebastian Elcano takes command, and the expedition sails on to complete the first voyage around the world in 1522. The Spanish would not return to the islands in force until Legazpi in 1565.""")
    st.put("boats", at=PC(-300, 400), move="sail", state="ready", frame=False, conjectural=True)
    st.put("humabon", at=PC(600, 100), move="sail", conjectural=True)
    st.put("fleet", at=PC(2500, -1500), move="sail", facing=90, conjectural=True)
    return st.doc(slug="battle-of-mactan", kind="battle", entity={"name": "Battle of Mactan", "wikidata": "Q2091449"},
        title="Battle of Mactan", date_label="27 April 1521", year=1521,
        intro="""On the morning of 27 April 1521, Ferdinand Magellan, the Portuguese captain-general of a Spanish expedition seeking the Spice Islands, led a small landing party onto the beach of Mactan island to force the chief Lapulapu to submit to his ally Rajah Humabon of Cebu and to the Spanish crown. Sixty Europeans, with Cebuan allies watching from boats, faced a far larger native force that attacked from front and both flanks, as Pigafetta, the expedition's chronicler and only eyewitness, describes it. Heavily armoured but badly outnumbered, and unable to get fire support through the reef, the Spaniards were overwhelmed and Magellan was killed. The expedition went on without him to circle the globe.""",
        outcome="Mactan victory: Magellan and about a dozen of his men were killed, and the Spaniards withdrew to Cebu.",
        uncertainty="Pigafetta's journal is the only eyewitness source and he was himself in the fight, so all numbers are approximate: his 1,500 Mactan warriors is one estimate (up to 3,000 elsewhere). The exact beach on Mactan, the line of the reef, the three-body deployment's precise geometry and the position of the houses and boats are conjectural, reconstructed from the traditional site near the Mactan Shrine; the sea is placed to the north.",
        sources=[{"title": "Battle of Mactan, Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Mactan", "kind": "web"}],
        sides=[{"id": "a", "name": "Spanish expedition and Cebu", "color": "#b91c1c", "polity": {"name": "Spanish Empire", "wikidata": "Q80702"},
                "commanders": [{"name": "Ferdinand Magellan", "wikidata": "Q1496", "role": "captain-general, killed"}, {"name": "Rajah Humabon", "wikidata": "Q7285632", "role": "ally of Cebu, watched from afar"}],
                "strength": "60 Europeans (49 ashore) plus Cebuan allies", "losses": "about 12 dead"},
               {"id": "b", "name": "Mactan", "color": "#15803d", "polity": {"name": "Kedatuan of Mactan"},
                "commanders": [{"name": "Lapulapu", "wikidata": "Q216275", "role": "chieftain of Mactan"}],
                "strength": "1,500 (Pigafetta) to 3,000", "losses": "about 15 dead"}],
        units=[{"id": "fleet", "side": "a", "kind": "fleet", "label": "Magellan's ships at Cebu", "strength": "3 ships"},
               {"id": "humabon", "side": "a", "kind": "commander", "label": "Rajah Humabon"},
               {"id": "allies", "side": "a", "kind": "fleet", "label": "Cebuan allied boats"},
               {"id": "boats", "side": "a", "kind": "ship", "label": "Boats with guns", "strength": "11 men"},
               {"id": "spanish", "side": "a", "kind": "heavy_infantry", "label": "Magellan's landing party", "strength": "49", "strength_n": 49},
               {"id": "magellan", "side": "a", "kind": "commander", "label": "Ferdinand Magellan"},
               {"id": "mactan-left", "side": "b", "kind": "light_infantry", "label": "Mactan left body", "strength_n": 500},
               {"id": "mactan-centre", "side": "b", "kind": "light_infantry", "label": "Mactan centre body", "strength_n": 500},
               {"id": "mactan-right", "side": "b", "kind": "light_infantry", "label": "Mactan right body", "strength_n": 500},
               {"id": "lapulapu", "side": "b", "kind": "commander", "label": "Lapulapu"}],
        terrain=[{"id": "mactan", "kind": "island", "label": "Mactan island", "area": MACTAN},
                 {"id": "reef", "kind": "field", "label": "reef flat", "area": [P(-420, 380), P(420, 380), P(420, 440), P(-420, 440)], "conjectural": True},
                 {"id": "shrine", "kind": "site", "label": "Mactan Shrine", "at": P(0, 0)},
                 {"id": "houses", "kind": "village", "label": "Mactan houses", "at": P(60, -120), "conjectural": True},
                 {"id": "cebu", "kind": "port", "label": "Cebu", "at": list(CEBU)},
                 {"id": "beach", "kind": "label", "label": "beach (conjectural)", "at": P(-120, 0), "conjectural": True},
                 {"id": "channel", "kind": "label", "label": "Mactan Channel", "at": P(-3000, 2200)}])
