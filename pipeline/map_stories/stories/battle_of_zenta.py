"""Battle of Zenta, 11 September 1697 - map story builder.

Anchor: Wikidata P625 of the battle (20.098, 45.926), 0.8 km SE of Senta town (OSM).
Orientation (reconstruction, conjectural): the Ottoman entrenched bridgehead camp stood on the
west (Senta) bank, its back to the Tisza and facing west; the sultan, guns and baggage were on the
east (Temesvar) bank. The Imperial army came round from the west/north-west through marsh, facing
east, in a crescent: Starhemberg on the left (north) toward the bridge, Heister on the right
(south), Vaudemont's infantry in the centre. The river line and bridge position are hand-drawn
(places found no OSM Tisza line); the bridge sits near the modern Senta bridge only roughly.
Sources: Wikipedia, Battle of Zenta (Prelude, Battle: Opening manoeuvres, Ambush, Aftermath).
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, local_frame, facing_off

ANCHOR = (20.098, 45.926)
P = local_frame(ANCHOR)

RIVER = [P(560, -3000), P(520, -1800), P(470, -700), P(450, 200), P(470, 900), P(520, 1900), P(600, 3000)]
BRIDGE = P(460, 500)
TRENCH = [P(-480, -900), P(-430, -300), P(-420, 400), P(-350, 900), P(150, 1050), P(420, 1000)]
MARSH = [P(-2600, 600), P(-2000, 1400), P(-1200, 1700), P(-800, 1400), P(-1200, 800), P(-1900, 200), P(-2400, 0)]
FORD_ROAD = [P(-3000, -2800), P(-2000, -1900), P(-900, -1200), P(-450, -600)]


def build() -> dict:
    st = Story()

    st.step("march-north", "The sultan marches up the Tisza", "Early September 1697",
        """After crossing the Danube and razing the empty castle of Titel, Mustafa II led his host north along the right bank of the Tisza,
        the last big river barrier before Transylvania. He ignored the advice to strike at Habsburg Petrovaradin instead. By the morning of
        11 September the vanguard stood at the village of Zenta, where a bridge was to carry the army over to the far bank.""",
        light="day")
    st.put("o-army", at=P(100, -3200), facing=0, label="Ottoman army")
    st.put("i-army", at=P(-4200, -4500), facing=45, label="Imperial army", frame=False)
    st.put("i-army", at=P(-3500, -3800), facing=45, move="march", frame=False)
    st.put("o-army", at=P(-300, -1500), facing=0, move="march")
    st.note(P(-600, -1900), "Ottoman column reaches Zenta", "label")

    st.step("eugene-follows", "Eugene shadows the Ottomans", "Morning to afternoon, 11 September",
        """Prince Eugene, named commander-in-chief in July, had gathered about fifty thousand men at Petrovaradin and then marched them south,
        crossed the Tisza and moved upriver on the opposite side to the sultan. The Ottomans had no idea where he was. Serbian militia under Jovan
        Popovic Tekelija watched them and reported that the crossing had begun; a captured pasha confirmed it.""",
        light="day")
    st.put("i-serbs", at=P(-2800, -1800), facing=60, width=500, depth=60, shape="block", state="ready")
    st.put("i-army", at=P(-3000, -3300), facing=45, move="march")
    st.note(P(-2800, -1500), "Serb horse scout the crossing", "label", conjectural=True)

    st.step("decision", "A courier, and Eugene's choice", "Afternoon",
        """A courier from Vienna brought the emperor's order to act with extreme caution and avoid a general battle. Eugene knew that if he
        waited, the Ottomans would be across the river by nightfall and out of reach. He chose to attack. Tekelija led the army over swamp and
        bog to the rear of the Ottoman camp, after a forced march of about ten hours.""",
        light="day")
    st.put("i-eugene", at=P(-3000, -1600), facing=70, conjectural=True)
    st.put("i-army", at=P(-2400, -300), facing=80, move="march", conjectural=True, label="Imperial army")
    st.put("i-serbs", at=P(-2200, 300), facing=80, move="march", conjectural=True)

    st.step("camp-on-the-bank", "The Ottomans split by the river", "About two hours before sunset",
        """The sultan, his baggage and the heavy guns had already gone over to the eastern bank. Most of the infantry, with the grand vizier
        Elmas Mehmed Pasha, was still on the western side, sheltering behind a ditch and trench line around the camp, with the crowded bridge at
        their backs. Imre Thokoly's Kuruc cavalry and other horse stayed near the sultan. The arrival of the Imperial army on their rear,
        far sooner than anyone expected, stunned the camp.""",
        light="day")
    st.hide("i-army")
    st.put("o-trench", at=P(-250, 0), facing=270, width=1500, depth=90, shape="block", state="ready", conjectural=True)
    st.put("o-vizier", at=P(-100, 150), facing=270)
    st.pin("o-vizier", "o-trench")
    st.put("o-guns", at=P(900, -300), facing=270, width=400, depth=40, shape="line", state="ready", conjectural=True)
    st.put("o-cav", at=P(1100, 600), facing=270, width=700, depth=100, shape="block", state="ready", conjectural=True)
    st.put("o-sultan", at=P(1500, 100), facing=270, conjectural=True)
    st.put("o-bridge", at=BRIDGE, facing=90, width=140, depth=30, shape="block", state="ready", conjectural=True)
    st.put("o-army", at=P(-250, 0), frame=False)
    st.hide("o-army")
    st.put("i-left", at=P(-2300, 1100), facing=90, width=900, depth=90, shape="block", state="ready", conjectural=True)
    st.put("i-centre", at=P(-2400, 0), facing=90, width=1300, depth=120, shape="block", state="ready", conjectural=True)
    st.put("i-right", at=P(-2300, -1100), facing=90, width=900, depth=90, shape="block", state="ready", conjectural=True)
    st.put("i-guns", at=P(-2200, 100), facing=90, width=500, depth=40, shape="line", state="ready", conjectural=True)
    st.put("i-serbs", at=P(-2500, 1800), facing=90, width=450, depth=50, shape="block", state="ready", move="march", conjectural=True)
    st.put("i-eugene", at=P(-2600, 0), facing=90)
    st.pin("i-eugene", "i-centre")
    st.note(P(-2400, 1550), "Marsh crossed in the final approach", "label", conjectural=True)

    st.step("crescent", "The crescent forms", "Late afternoon",
        """With cavalry on both flanks and the infantry between them, the Imperial army shook out into a crescent and came on against
        the Ottoman defences from behind. Charles Thomas of Vaudemont led the attack on the front of the camp, Guido Starhemberg commanded
        the left wing, and Sigbert Heister the right. The Ottoman infantry, caught half over a river with their back to it, had no time to
        form any other front.""",
        light="day")
    st.put("i-left", at=P(-1500, 1100), facing=100, width=900, move="advance", conjectural=True)
    st.put("i-centre", at=P(-1500, 0), facing=90, move="advance")
    st.put("i-right", at=P(-1500, -1100), facing=80, width=900, move="advance")
    st.put("i-guns", at=P(-1400, 200), facing=90, move="advance")
    st.put("i-serbs", at=P(-1700, 1700), facing=100, move="advance")
    st.put("o-trench", facing=270, state="engaged")
    st.note(P(-900, 100), "Ottoman camp wakes to the attack", "event")

    st.step("assault", "Vaudemont storms the trenches", "Early evening",
        """The Imperial centre closed with the camp and fought through the ditch in hand-to-hand combat. Eugene's guns, which were
        better served than those of the Ottomans, tore into the defenders at close range. The trench line was broken in front of the centre.
        The Ottomans had never expected to fight in the open with the river at their back.""",
        light="dusk")
    st.put("i-centre", facing_off(st.pl("o-trench"), depth=120, gap=3), move="attack", state="engaged")
    st.put("o-trench", state="engaged")
    st.put("i-guns", at=P(-800, 200), move="fire", state="engaged")
    st.fire("i-guns", st.at("o-trench"), "close-range fire")
    st.note(P(-420, 50), "Ditch and trench broken", "clash")

    st.step("starhemberg", "Starhemberg reaches the bridge", "Dusk",
        """On the left wing Starhemberg's dragoons dismounted at the moat and, with the cavalry pushing on around the camp's flank,
        got between the Ottoman left and the bridge. The garrison was pressed back onto the river with the only way across blocked, and the
        wing on the right pushed along the southern side of the camp.""",
        light="dusk")
    st.put("i-left", at=P(-250, 1050), facing=110, move="flank", state="engaged", conjectural=True)
    st.put("i-right", at=P(-300, -900), facing=70, move="flank", state="engaged", conjectural=True)
    st.put("o-cav", state="ready")
    st.put("o-trench", at=P(-120, 0), facing=270, width=1300, state="wavering")
    st.note(P(150, 800), "Dragoons dismount and cut off the bridge", "clash", conjectural=True)

    st.step("bridge", "Panic on the bridge", "Dusk",
        """Behind the broken trenches the Ottoman troops fled in confusion toward the single bridge. It was overcrowded and under fire from
        the Imperial guns, and it collapsed. Thousands of men fell into the Tisza and drowned, and the artillery kept firing into those trying
        to escape along the bank. Mutinous janissaries killed the grand vizier on the field.""",
        light="dusk")
    st.put("o-trench", at=P(300, 450), facing=90, width=500, depth=200, move="rout", state="routed")
    st.put("o-bridge", state="destroyed")
    st.put("o-vizier", state="killed")
    st.put("i-centre", at=P(-150, 100), state="engaged", move="pursuit")
    st.put("i-left", at=P(250, 800), facing=100, state="engaged", move="attack")
    st.put("i-right", at=P(150, -700), facing=80, state="engaged", move="attack")
    st.note(P(470, 520), "Bridge collapses under the press", "death")

    st.step("sultan-flees", "The sultan rides away", "Night",
        """From the eastern bank, Mustafa II watched his army die. After ordering the rest of the troops to hold the bridge he gave up the
        field and rode for Temesvar with a small cavalry escort and the Sheikh-ul-Islam Feyzullah Efendi, taking only what the horses could
        carry. The Ottoman army broke up. Some modern estimates put the dead, wounded and drowned as high as 30,000, while some Ottoman
        chronicles speak of 7,000 to 8,000.""",
        light="night")
    st.put("o-sultan", at=P(2600, 2400), facing=45, move="retreat", conjectural=True)
    st.put("o-cav", at=P(2300, 2000), facing=45, move="retreat", state="wavering", conjectural=True)
    st.put("o-guns", state="captured", by="i")
    st.put("i-left", at=P(450, 900), state="ready")
    st.put("i-centre", state="ready")
    st.put("i-right", at=P(300, -500), state="ready")
    st.put("o-trench", state="destroyed")
    st.note(P(1800, 1400), "Escape toward Temesvar", "event")

    st.step("spoils", "The camp and the seal", "12 September and after",
        """Crossing to the far bank, the Imperial troops found that the sultan had abandoned 87 cannon, some 9,000 baggage carts, 6,000
        camels and 15,000 oxen. They also took the treasury chest, said to hold three million piastres, and the state seal of the sultan,
        the first time an enemy had ever seized it. The Holy League reported only 429 killed and 1,598 wounded. Eugene brought the trophies to
        the emperor in person.""",
        light="day")
    st.put("o-baggage", at=P(1300, 100), facing=270, width=500, depth=80, shape="block", state="captured", by="i", conjectural=True)
    st.put("i-centre", at=P(1000, 150), facing=90, move="advance")
    st.note(P(1300, 350), "Treasury and state seal captured", "capture")

    st.step("aftermath", "Karlowitz and the road to peace", "October 1697 - January 1699",
        """Eugene used his freedom of action to raid Ottoman Bosnia: on 22 October Sarajevo was taken after its people killed the messengers
        sent to ask for surrender, then looted and burned. The defeat was one of the worst the Ottomans suffered and it pushed both sides to
        negotiate at Sremski Karlovci. By the Treaty of Karlowitz, signed on 26 January 1699, the Habsburgs gained Hungary except the Banat of
        Temesvar, with Transylvania, Croatia and most of Slavonia. The Sava became the Ottoman northern limit.""",
        light="day")

    return st.doc(slug="battle-of-zenta", kind="battle", schema=3,
        entity={"name": "Battle of Zenta", "wikidata": "Q517486"},
        title="Battle of Zenta", date_label="11 September 1697", year=1697,
        intro="""On 11 September 1697 an Imperial army under Prince Eugene of Savoy caught the Ottoman army of Sultan Mustafa II as it was
        crossing the Tisza near Zenta, in Hungary and now Senta in Serbia. The sultan had marched north from Belgrade to retake Hungary and was
        shifting across the river by a single bridge. Eugene, outnumbered by the Ottomans on most counts but well supplied with guns, made a ten-hour
        forced march round through the marshes to strike the entrenched camp from behind two hours before sunset. The fight lasted into
        the night: the bridge collapsed, the grand vizier died, and the sultan fled.""",
        outcome="""A crushing Holy League victory. The Ottoman army was scattered and its treasury, guns and state seal captured; the Imperials
        lost 429 killed and 1,598 wounded. The defeat led to the Treaty of Karlowitz in 1699.""",
        uncertainty="""The sources give the date, the sequence and the losses, but the exact placing of units on the field is reconstructed.
        The Tisza line, the bridge and the camp trench are hand-drawn from the narrative and the battle's coordinates, because no river
        geometry was found for that stretch. The side from which Eugene approached, the width of each formation and the positions of the Ottoman
        guns and cavalry on the east bank are conjectural. Casualty figures vary widely: modern estimates of Ottoman losses reach
        30,000, while some Ottoman chronicles give 7,000 to 8,000.""",
        sources=[{"title": "Battle of Zenta - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Zenta", "kind": "web"}],
        sides=[
            {"id": "i", "name": "Holy League (Habsburg army)", "color": "#1d4ed8",
             "polity": {"name": "Habsburg monarchy", "wikidata": "Q153136"},
             "commanders": [
                 {"name": "Prince Eugene of Savoy", "wikidata": "Q152428", "role": "Commander-in-chief"},
                 {"name": "Guido Starhemberg", "wikidata": "Q695284", "role": "Left wing"},
                 {"name": "Sigbert Heister", "wikidata": "Q113226", "role": "Right wing"},
                 {"name": "Charles Thomas of Vaudemont", "wikidata": "Q473543", "role": "Centre"},
                 {"name": "Jovan Popovic Tekelija", "wikidata": "Q16082543", "role": "Serbian Militia"}],
             "strength": "c. 50,000 (34,000 foot, 16,000 horse, 60 guns)", "losses": "429 killed, 1,598 wounded"},
            {"id": "o", "name": "Ottoman Empire", "color": "#b91c1c",
             "polity": {"name": "Ottoman Empire", "wikidata": "Q12560"},
             "commanders": [
                 {"name": "Mustafa II", "wikidata": "Q199659", "role": "Sultan"},
                 {"name": "Elmas Mehmed Pasha", "wikidata": "Q3820141", "role": "Grand vizier, killed"},
                 {"name": "Imre Thokoly", "wikidata": "Q357151", "role": "Kuruc cavalry"}],
             "strength": "50,000-100,000, about 200 guns", "losses": "7,000-30,000 by differing estimates"}],
        units=[
            {"id": "i-army", "side": "i", "kind": "army", "label": "Imperial army", "strength": "c. 50,000"},
            {"id": "i-eugene", "side": "i", "kind": "commander", "label": "Prince Eugene"},
            {"id": "i-left", "side": "i", "kind": "cavalry", "label": "Left: Starhemberg", "strength": "cavalry and dragoons"},
            {"id": "i-centre", "side": "i", "kind": "infantry", "label": "Centre: Vaudemont", "strength": "infantry"},
            {"id": "i-right", "side": "i", "kind": "cavalry", "label": "Right: Heister", "strength": "cavalry"},
            {"id": "i-guns", "side": "i", "kind": "artillery", "label": "Imperial guns", "strength": "60 guns"},
            {"id": "i-serbs", "side": "i", "kind": "light_cavalry", "label": "Serbian Militia", "strength": "c. 10,000 in all"},
            {"id": "o-army", "side": "o", "kind": "army", "label": "Ottoman army", "strength": "50,000-100,000"},
            {"id": "o-trench", "side": "o", "kind": "infantry", "label": "Infantry in the camp"},
            {"id": "o-vizier", "side": "o", "kind": "commander", "label": "Grand vizier"},
            {"id": "o-guns", "side": "o", "kind": "artillery", "label": "Ottoman guns", "strength": "87 lost"},
            {"id": "o-cav", "side": "o", "kind": "cavalry", "label": "Kuruc and horse"},
            {"id": "o-sultan", "side": "o", "kind": "commander", "label": "Sultan Mustafa II"},
            {"id": "o-bridge", "side": "o", "kind": "baggage", "label": "Bridge, crowded"},
            {"id": "o-baggage", "side": "o", "kind": "baggage", "label": "Baggage and treasure"}],
        terrain=[
            {"id": "tisza", "kind": "river", "label": "Tisza", "line": RIVER, "conjectural": True},
            {"id": "trench", "kind": "wall", "label": "Ottoman trench line", "line": TRENCH, "conjectural": True},
            {"id": "marsh", "kind": "marsh", "label": "Marshes", "area": MARSH, "conjectural": True},
            {"id": "approach", "kind": "road", "label": "Approach road", "line": FORD_ROAD, "conjectural": True},
            {"id": "senta", "kind": "village", "label": "Zenta (Senta)", "at": P(-570, 570)},
            {"id": "bridge", "kind": "bridge", "label": "Tisza bridge", "at": BRIDGE, "conjectural": True}])
