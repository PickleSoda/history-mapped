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
# Boats and ships off Cebu in the Mactan Channel (conjectural), and a water route north up the channel (between the Mactan-Mandaue
# and Marcelo Fernan bridges), round Mactan's northern tip and across the bay to the shrine beach: no straight line across the island.
ANCHORAGE = (123.9165, 10.2965)
CHANNEL_OUT = [(123.928, 10.303), (123.940, 10.3115), (123.9535, 10.3205), (123.9655, 10.3275), (123.984, 10.3375), (123.993, 10.3378)]
CHANNEL_BACK = list(reversed(CHANNEL_OUT))


CAM = {"center": list(offset(ANCHOR, 0, 150)), "zoom": 15.2}


def build() -> dict:
    st = Story()
    # step 1: Cebu
    st.step("cebu", "Humabon's offer", "April 1521", """Magellan's three ships lie at Cebu, where Rajah Humabon and his queen have taken baptism and a pact of friendship is sworn. Humabon had ordered neighbouring chiefs to feed the ships and accept the new faith. Most obeyed, but Lapulapu of nearby Mactan refused, and Humabon and Zula, Mactan's other chief, suggested that Magellan help bring him to heel. Magellan saw a chance to strengthen his friendship with Humabon, the ruler of the Visayan region, and agreed to go.""")
    st.put("fleet", at=list(ANCHORAGE), facing=90, state="ready", conjectural=True)
    st.put("humabon", at=PC(600, 100), facing=270)
    st.put("allies", at=PC(1700, 900), facing=90, state="ready")
    st.put("lapulapu", at=P(0, -900), facing=0, frame=False, conjectural=True)
    # step 2: crossing
    st.step("crossing", "Crossing the channel", "Night of 26-27 April", """Around midnight Magellan sets out from Cebu with a small force of about sixty Europeans, among them crossbowmen and musketeers, for Mactan, a few kilometres east of Cebu. Humabon's warriors follow in twenty to thirty war boats (karakoa). Magellan, perhaps hoping to impress them with European armour and weapons, tells them to stay in their boats, and Humabon and Zula watch from a distance. The force reaches Mactan three hours before dawn.""")
    st.put("boats", at=list(ANCHORAGE), facing=90, conjectural=True)
    st.put("boats", at=P(-300, 700), move="sail", via=CHANNEL_OUT, facing=135, conjectural=True)
    st.put("allies", at=P(500, 1500), move="sail", via=CHANNEL_OUT, facing=135, state="ready", frame=False, conjectural=True)
    st.put("humabon", at=P(-450, 750), move="sail", via=CHANNEL_OUT, facing=135, conjectural=True)
    st.put("fleet", at=list(ANCHORAGE), frame=False)
    # step 3: reef
    st.step("reef", "Stopped by the reef", "Dawn, 27 April", """Rocks and coral reefs keep the boats more than two crossbow flights from the beach. Magellan repeats his offer not to attack if Lapulapu swears fealty to Humabon, obeys the Spanish king and pays tribute; Lapulapu again refuses, and at his taunting request the fight waits until morning. When morning comes, Magellan wades in with forty-nine men, the water reaching their thighs; eleven stay behind to guard the boats, from which the musketeers and crossbowmen are to give covering fire. On land Lapulapu's warriors, more than 1,500 by Pigafetta's count, have formed in three divisions.""", camera=CAM)
    st.put("boats", at=P(0, 520), facing=180, state="ready", conjectural=True)
    st.put("spanish", at=P(0, 330), facing=180, width=34, depth=7, state="ready", conjectural=True)
    st.put("magellan", at=P(0, 330), facing=180)
    st.pin("magellan", "spanish")
    st.put("mactan-left", at=P(-190, -180), facing=20, width=130, depth=26, state="ready", conjectural=True)
    st.put("mactan-centre", at=P(0, -230), facing=0, width=130, depth=26, state="ready", conjectural=True)
    st.put("mactan-right", at=P(190, -180), facing=340, width=130, depth=26, state="ready", conjectural=True)
    st.put("lapulapu", at=P(0, -340), facing=0, frame=True, conjectural=True)
    # step 4: landing
    st.step("landing", "Wading ashore", "Early morning", """The Spaniards wade ashore and are at once met by a heavy barrage. The Mactan warriors throw iron-tipped "bamboo" spears (probably rattan), shoot arrows and hurl fire-hardened sticks and stones, attacking from the front and both flanks. Heavy armour protects the Spaniards from most of it, so only a handful fall, but the barrage is heavily demoralising. The boats fire from an extreme distance, and their shots fall short or are easily avoided.""", camera=CAM)
    st.put("spanish", at=P(0, 60), move="advance", state="engaged", conjectural=True)
    st.put("mactan-left", at=P(-140, 0), move="attack", facing=45, state="engaged", conjectural=True)
    st.put("mactan-centre", at=P(0, -40), move="attack", facing=0, state="engaged", conjectural=True)
    st.put("mactan-right", at=P(140, 0), move="attack", facing=315, state="engaged", conjectural=True)
    st.put("boats", state="engaged")
    st.fire("boats", P(0, 0), "futile fire from afar")
    st.note(P(0, 480), "Boats held back by reef", "label", conjectural=True)
    # step 5: houses
    st.step("houses", "Burning the houses", "Morning", """Hoping to ease the attack, Magellan sends a few men to set fire to the nearby houses. It backfires: the flames enrage the Mactans rather than frightening them. The boats keep up their fire for about half an hour until their ammunition is spent; at that distance Magellan cannot order them to stop and save it.""", camera=CAM)
    st.note(P(60, -100), "Houses set alight", "event", conjectural=True)
    st.put("mactan-centre", state="engaged", at=P(0, -20), move="advance", conjectural=True)
    # step 6: arrow
    st.step("arrow", "The poisoned arrow", "Later in the fight", """Mactan warriors hurl their spears and arrows at the Spaniards' unarmoured legs. Pigafetta reports that Magellan took a poisoned arrow in the right leg and ordered a retreat, which his men ignored, fighting on; another account has most of them falling back, with only a few staying to protect him. The Mactans charge in for close-quarters combat with spears and swords, among them the large kampilan, and many go specifically for Magellan.""", camera=CAM)
    st.put("mactan-left", at=P(-100, 30), move="charge", facing=90, state="engaged", conjectural=True)
    st.put("mactan-right", at=P(100, 30), move="charge", facing=270, state="engaged", conjectural=True)
    st.put("spanish", at=P(0, 80), move="retreat", state="wavering", conjectural=True)
    st.note(P(0, 110), "Magellan wounded in the leg", "event", conjectural=True)
    # step 7: death
    st.step("death", "Magellan falls", "After more than an hour", """With neither side backing down, the fight lasts more than an hour. Wounded in the arm by a spear and then cut on the left leg by a large sword, Magellan falls face down. Those beside him are overpowered and killed, and men who try to help him are cut down. Pigafetta, who fought alongside him and was himself wounded, wrote that the Mactans surged over their commander and killed him. Native Christian allies who had joined the fight were struck down too.""", camera=CAM)
    st.put("spanish", at=P(0, 120), state="routed", move="retreat", conjectural=True)
    st.put("magellan", state="killed")
    st.note(P(0, 150), "Magellan killed", "death", conjectural=True)
    st.put("mactan-centre", at=P(0, 100), move="pursuit", facing=0, state="engaged", conjectural=True)
    # step 8: escape
    st.step("escape", "Survivors reach the boats", "Morning", """Pigafetta and a few others escape to the waiting boats. Humabon and Zula, at Magellan's bidding, had stood off and watched without taking part. The Spanish dead are put at about a dozen against some fifteen Mactan dead. Lapulapu's men recover Magellan's body; the Europeans never get it back.""", camera=CAM)
    st.put("boats", at=P(0, 650), move="retreat", facing=0, state="ready", conjectural=True)
    st.put("spanish", at=P(0, 500), move="retreat", state="routed", conjectural=True)
    st.put("mactan-centre", at=P(0, 20), state="ready", facing=0, conjectural=True)
    st.put("mactan-left", at=P(-140, 20), state="ready", conjectural=True)
    st.put("mactan-right", at=P(140, 20), state="ready", conjectural=True)
    # step 9: aftermath
    st.step("aftermath", "Betrayal at Cebu", "After the battle", """Humabon offers goods for the return of the dead, but Lapulapu refuses. Survivors who return to Cebu are poisoned at a feast Humabon gives; among those killed are Duarte Barbosa and João Serrão, then the expedition's leaders. The ships hurry out, and in 1522 the Victoria, under Juan Sebastián Elcano, completes the first voyage around the world. Later Spanish expeditions to the islands had little success until Legazpi's in 1565.""")
    st.put("boats", at=list(ANCHORAGE), move="sail", via=CHANNEL_BACK, state="ready", frame=False, conjectural=True)
    st.put("humabon", at=PC(600, 100), move="sail", via=CHANNEL_BACK, conjectural=True)
    st.put("fleet", at=PC(1200, -1050), move="sail", facing=200, conjectural=True)
    return st.doc(slug="battle-of-mactan", kind="battle", entity={"name": "Battle of Mactan", "wikidata": "Q2091449"},
        title="Battle of Mactan", date_label="27 April 1521", year=1521,
        intro="""On the morning of 27 April 1521, Ferdinand Magellan, the Portuguese commander of a Spanish expedition seeking the Spice Islands, led a small landing party onto the beach of Mactan island to force the chief Lapulapu to submit to his ally Rajah Humabon of Cebu and to the Spanish crown. Sixty Europeans, with Cebuan allies watching from boats, faced a far larger native force that attacked from front and both flanks, as Antonio Pigafetta, the expedition's chronicler, who fought in the battle, describes it. Heavily armoured but badly outnumbered, and unable to get fire support through the reef, the Spaniards were overwhelmed and Magellan was killed. The expedition went on without him to circle the globe.""",
        outcome="Mactan victory: Magellan was killed, the Spanish side lost about a dozen dead, and the survivors withdrew to Cebu.",
        uncertainty="Antonio Pigafetta, who fought in the battle, left the only source for much of what is known of it, though Ginés de Mafra also wrote of the events leading to Magellan's death; all numbers are approximate, and Pigafetta's figure of some 1,500 Mactan warriors is one estimate, with others up to 3,000. Accounts differ on several points. Pigafetta's own words have the boats kept off the beach by rocks, with eleven men left to guard them, while other accounts have Magellan's ships anchoring two crossbow flights out and firing from there; the ships are placed at Cebu, and only the boats cross. After the poisoned arrow, Pigafetta has Magellan's men ignoring his order to retreat, while another account has most of them obeying it. One account has Magellan dying after a poison arrow to the neck; in Pigafetta's the arrow strikes his right leg, and spear and sword wounds kill him. On the command after his death, one account has Juan Sebastián Elcano succeeding him and ordering the departure from Cebu, while others name Duarte Barbosa and João Serrão (Juan Serrano) as his first successors, both killed at Humabon's feast. The site is uncertain: the battle is reenacted at the Mactan Shrine, but an oral tradition, backed by recent archaeological evidence, puts it on Poro Island to the north-east instead. The exact beach, the reef line, the divisions' positions, the houses and the boats' route up the channel are conjectural, with the sea to the north.",
        sources=[{"title": "Battle of Mactan, Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Mactan", "kind": "web"}],
        sides=[{"id": "a", "name": "Spanish expedition and Cebu", "color": "#b91c1c", "polity": {"name": "Spanish Empire", "wikidata": "Q80702"},
                "commanders": [{"name": "Ferdinand Magellan", "wikidata": "Q1496", "role": "commander of the expedition, killed"}, {"name": "Rajah Humabon", "wikidata": "Q7285632", "role": "Rajah of Cebu, Magellan's ally; watched from afar"}],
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
               {"id": "mactan-left", "side": "b", "kind": "light_infantry", "label": "Mactan left body"},
               {"id": "mactan-centre", "side": "b", "kind": "light_infantry", "label": "Mactan centre body"},
               {"id": "mactan-right", "side": "b", "kind": "light_infantry", "label": "Mactan right body"},
               {"id": "lapulapu", "side": "b", "kind": "commander", "label": "Lapulapu"}],
        terrain=[{"id": "mactan", "kind": "island", "label": "Mactan island", "area": MACTAN},
                 {"id": "reef", "kind": "field", "label": "reef flat", "area": [P(-420, 380), P(420, 380), P(420, 440), P(-420, 440)], "conjectural": True},
                 {"id": "shrine", "kind": "site", "label": "Mactan Shrine", "at": P(0, 0)},
                 {"id": "houses", "kind": "village", "label": "Mactan houses", "at": P(60, -120), "conjectural": True},
                 {"id": "cebu", "kind": "port", "label": "Cebu", "at": list(CEBU)},
                 {"id": "beach", "kind": "label", "label": "beach (conjectural)", "at": P(-120, 0), "conjectural": True},
                 {"id": "channel", "kind": "label", "label": "Mactan Channel", "at": [123.93944, 10.3125]}])
