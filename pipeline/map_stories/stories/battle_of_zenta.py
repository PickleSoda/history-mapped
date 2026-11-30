"""Battle of Zenta, 11 September 1697 - map story builder.

Anchor: Wikidata P625 of the battle (20.098, 45.926), 0.8 km SE of Senta town (OSM).
Orientation (reconstruction, conjectural): the Ottoman entrenched bridgehead camp stood on the
west (Senta) bank, its back to the Tisza and facing west; the sultan, guns and baggage were on the
east (Temesvar) bank. The Imperial army came round from the west/north-west through marsh, facing
east, in a crescent: Starhemberg on the left (north) toward the bridge, Heister on the right
(south), Vaudemont's infantry in the centre. No OSM Tisza line was found; the river line is digitised
from the basemap render through the OSM Senta bridge (20.0933, 45.9347). The 1697 bridge position is conjectural.
Sources: Wikipedia, Battle of Zenta (Prelude, Battle: Opening manoeuvres, Ambush, Aftermath).
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, local_frame, facing_off

ANCHOR = (20.098, 45.926)
P = local_frame(ANCHOR)

RIVER = [P(-420, 2600), P(-394, 2165), P(-394, 1580), P(-342, 962), P(-186, 475), P(-10, -46), P(185, -566), P(380, -1086),
         P(594, -1671), P(740, -2100)]
BRIDGE = P(-155, 380)
TRENCH = [P(250, -800), P(-300, -850), P(-750, -450), P(-800, 250), P(-650, 750), P(-330, 900)]
MARSH = [P(-2600, 600), P(-2000, 1400), P(-1200, 1700), P(-800, 1400), P(-1200, 800), P(-1900, 200), P(-2400, 0)]
FORD_ROAD = [P(-3000, -2800), P(-2000, -1900), P(-900, -1200), P(-450, -600)]


def build() -> dict:
    st = Story()

    st.step("march-north", "The sultan marches up the Tisza", "Early September 1697",
        """After crossing the Danube and razing the empty castle of Titel, Mustafa II led his host north along the right bank of the Tisza,
        the last big river barrier before Transylvania. He ignored the advice to strike at Habsburg Petrovaradin instead. On the morning of
        11 September the army reached the village of Zenta, where it was to cross the river by a bridge.""",
        light="day")
    st.put("o-army", at=P(100, -3200), facing=0, label="Ottoman army")
    st.put("i-army", at=P(-4200, -4500), facing=45, label="Imperial army", frame=False)
    st.put("i-army", at=P(-3500, -3800), facing=45, move="march", frame=False)
    st.put("o-army", at=P(-300, -1500), facing=0, move="march")
    st.note(P(-600, -1900), "Ottoman column reaches Zenta", "label")

    st.step("eugene-follows", "Eugene shadows the Ottomans", "To 11 September",
        """Prince Eugene, named commander-in-chief in July, had gathered about fifty thousand men at Petrovaradin and then followed the
        Ottomans, who had no idea where he was. On 11 September, as they began to cross the Tisza, Jovan Popovic Tekelija, whose Serbian
        militia was watching them, reported it to Eugene; a captured pasha was made to confirm it.""",
        light="day")
    st.put("i-serbs", at=P(-2800, -1800), facing=60, width=500, depth=60, shape="block", state="ready")
    st.put("i-army", at=P(-3000, -3300), facing=45, move="march")
    st.note(P(-2800, -1500), "Serb horse scout the crossing", "label", conjectural=True)

    st.step("decision", "A courier, and Eugene's choice", "11 September",
        """A courier from Vienna brought the emperor's order to act with extreme caution and not risk a general engagement. Not wanting to
        let the Ottomans slip across the river under cover of night, Eugene carried on with his plan to attack. Tekelija led the army over
        swamp and bog to the rear of the Ottoman camp, after a forced march of about ten hours.""",
        light="day")
    st.put("i-eugene", at=P(-3000, -1600), facing=70, conjectural=True)
    st.put("i-army", at=P(-2400, -300), facing=80, move="march", conjectural=True, label="Imperial army")
    st.put("i-serbs", at=P(-2200, 300), facing=80, move="march", conjectural=True)

    st.step("camp-on-the-bank", "The Ottomans split by the river", "About two hours before sunset",
        """The sultan, his baggage and the artillery were already on the eastern bank, the Temesvar side. Most of the infantry, with the grand
        vizier Elmas Mehmed Pasha, was still on the western side, sheltering behind a ditch and trench line around the camp, with the crowded
        bridge at their backs. The Ottoman cavalry, commanded by Imre Thokoly, had already crossed. The arrival of the Imperial army on their rear,
        far sooner than anyone expected, stunned the camp.""",
        light="day")
    st.hide("i-army")
    st.put("o-trench", at=P(-600, -50), facing=270, width=1000, depth=90, shape="block", state="ready", conjectural=True)
    st.put("o-vizier", at=P(-600, 0), facing=270)
    st.pin("o-vizier", "o-trench")
    st.put("o-guns", at=P(900, -300), facing=270, width=400, depth=40, shape="line", state="ready", conjectural=True)
    st.put("o-cav", at=P(1100, 600), facing=270, width=700, depth=100, shape="block", state="ready", conjectural=True)
    st.put("o-sultan", at=P(1500, 100), facing=270, conjectural=True)
    st.put("o-bridge", at=BRIDGE, facing=90, width=140, depth=30, shape="block", state="ready", conjectural=True)
    st.put("o-army", at=P(-600, 0), frame=False)
    st.hide("o-army")
    st.put("i-left", at=P(-2300, 1100), facing=90, width=900, depth=90, shape="block", state="ready", conjectural=True)
    st.put("i-centre", at=P(-2400, 0), facing=90, width=1300, depth=120, shape="block", state="ready", conjectural=True)
    st.put("i-right", at=P(-2300, -1100), facing=90, width=900, depth=90, shape="block", state="ready", conjectural=True)
    st.put("i-guns", at=P(-2200, 100), facing=90, width=500, depth=40, shape="line", state="ready", conjectural=True)
    st.put("i-serbs", at=P(-2500, 1800), facing=90, width=450, depth=50, shape="block", state="ready", move="march", conjectural=True)
    st.put("i-eugene", at=P(-2600, 0), facing=90)
    st.pin("i-eugene", "i-centre")
    st.note(P(-2400, 1550), "Marsh crossed in the final approach", "label", conjectural=True)

    st.step("crescent", "The crescent forms", "As the light began to fall",
        """With cavalry on both flanks and the infantry between them, the Imperial army shook out into a crescent and came on against
        the Ottoman defences from behind. Charles Thomas of Vaudemont led the attack on the front of the camp, Guido Starhemberg commanded
        the left wing, and Sigbert Heister the right. The vigour of the assault threw the Ottomans into terror and confusion.""",
        light="day")
    st.put("i-left", at=P(-1500, 1100), facing=100, width=900, move="advance", conjectural=True)
    st.put("i-centre", at=P(-1500, 0), facing=90, move="advance")
    st.put("i-right", at=P(-1500, -1100), facing=80, width=900, move="advance")
    st.put("i-guns", at=P(-1400, 200), facing=90, move="advance")
    st.put("i-serbs", at=P(-1700, 1700), facing=100, move="advance")
    st.put("o-trench", facing=270, state="engaged")
    st.note(P(-1050, 100), "Assault on the camp from the rear", "event")

    st.step("assault", "Vaudemont storms the trenches", "Early evening",
        """The Imperial centre closed with the camp and fought through the ditch at close quarters. The trench line surrounding the camp
        was broken in front of the centre.""",
        light="dusk")
    st.put("i-centre", facing_off(st.pl("o-trench"), depth=120, gap=3), move="attack", state="engaged")
    st.put("o-trench", state="engaged")
    st.put("i-guns", at=P(-1100, 150), move="advance")
    st.note(P(-780, 50), "Ditch and trench broken", "clash")

    st.step("starhemberg", "Starhemberg reaches the bridge", "Dusk",
        """On the left wing Starhemberg's troops penetrated between the Ottoman left and the bridge, trapping the Ottomans there against
        the river. His dragoons dismounted, went forward to the moat round the camp and soon broke through the Ottoman line of defence.""",
        light="dusk")
    st.put("i-left", at=P(-540, 700), facing=165, width=350, move="flank", state="engaged", conjectural=True)
    st.put("i-right", at=P(-650, -750), facing=45, move="attack", state="engaged", conjectural=True)
    st.put("o-cav", state="ready")
    st.put("o-trench", at=P(-480, -100), facing=270, width=900, state="wavering")
    st.note(P(-700, 900), "Dragoons dismount at the moat", "clash", conjectural=True)

    st.step("bridge", "Panic on the bridge", "Dusk",
        """The Ottoman troops behind the entrenchments fell back in confusion to the bridge, which was overcrowded and heavily bombarded,
        and it soon collapsed. Thousands fell into the Tisza, and the Austrian artillery devastated the survivors as they tried to escape.
        Mutinous janissaries killed the grand vizier on the field.""",
        light="dusk")
    st.put("o-trench", at=P(-360, 300), facing=90, width=360, depth=150, move="rout", state="routed")
    st.put("o-bridge", state="destroyed")
    st.put("o-vizier", state="killed")
    st.put("i-centre", at=P(-600, -80), state="engaged", move="pursuit")
    st.put("i-left", at=P(-520, 740), facing=165, state="engaged", move="attack")
    st.put("i-right", at=P(-250, -550), facing=45, state="engaged", move="attack")
    st.put("i-guns", state="engaged")
    st.fire("i-guns", BRIDGE, "bombarding the bridge")
    st.note(P(-100, 440), "Bridge collapses under the press", "death")

    st.step("sultan-flees", "The sultan rides away", "Night",
        """From the eastern bank Mustafa II watched helplessly. After ordering the rest of the troops to hold the bridge he gave up the
        field and rode for Temesvar with a cavalry escort and the Sheikh-ul-Islam Feyzullah Efendi, taking only what the horses could
        carry. The Ottoman army was scattered. Some modern historians put the Ottoman killed, wounded and drowned as high as 30,000, while
        some Ottoman chronicles give losses of 7,000 to 8,000.""",
        light="night")
    st.put("o-sultan", at=P(3600, -350), facing=105, move="retreat", conjectural=True)
    st.put("o-cav", at=P(3200, -100), facing=105, move="retreat", state="wavering", conjectural=True)
    st.put("i-left", at=P(-560, 760), state="ready")
    st.put("i-centre", state="ready")
    st.put("i-right", at=P(-200, -620), state="ready")
    st.put("i-guns", state="ready")
    st.put("o-trench", state="destroyed")
    st.note(P(2500, 250), "Escape toward Temesvar", "event")

    st.step("spoils", "The camp and the seal", "After the battle",
        """Crossing to the far bank, the Imperial troops found that the sultan had abandoned 87 cannon, some 9,000 baggage carts, 6,000
        camels and 15,000 oxen. They also took the treasury chest, said to hold three million piastres, and the state seal of the sultan,
        the first time an enemy had ever seized it. The Holy League reported only 429 killed and 1,598 wounded; the great difference in
        losses was partly due to the Imperial army's tactical superiority and to its cannon, which the Austrians, unlike the Ottomans, had
        greatly improved. Eugene
        brought the trophies to the emperor in person.""",
        light="day")
    st.put("o-guns", state="captured", by="i")
    st.put("o-baggage", at=P(1300, 100), facing=270, width=500, depth=80, shape="block", state="captured", by="i", conjectural=True)
    st.put("i-centre", at=P(1000, 150), facing=90, move="advance")
    st.note(P(1300, 350), "Treasury and state seal captured", "capture")

    st.step("aftermath", "Karlowitz and the road to peace", "October 1697 - January 1699",
        """Eugene used his freedom of action to raid Ottoman Bosnia with six thousand cavalry: Sarajevo was captured on 22 October and,
        after the Ottomans killed the messengers sent to ask them to surrender, plundered and burned to the ground. The defeat was one of the worst the Ottomans suffered and it pushed both sides to
        negotiate at Sremski Karlovci. By the Treaty of Karlowitz, signed on 26 January 1699, the Habsburgs gained Hungary except the Banat of
        Temesvar, with Transylvania, Croatia and most of Slavonia. The Sava became the Ottoman northern limit.""",
        light="day")

    return st.doc(slug="battle-of-zenta", kind="battle", schema=3,
        entity={"name": "Battle of Zenta", "wikidata": "Q517486"},
        title="Battle of Zenta", date_label="11 September 1697", year=1697,
        intro="""On 11 September 1697 an Imperial army under Prince Eugene of Savoy caught the Ottoman army of Sultan Mustafa II as it was
        crossing the Tisza near Zenta, in Hungary and now Senta in Serbia. The sultan had marched north from Belgrade to retake Hungary and was
        moving his army over the river by a bridge. Eugene, with a numerically inferior force, made a ten-hour forced march round through
        the marshes to strike the entrenched camp from behind two hours before sunset. By nightfall the battle was won: the bridge collapsed,
        the grand vizier was killed, and the sultan fled.""",
        outcome="""A decisive Holy League victory. The Ottoman army was scattered and its treasury, guns and state seal captured; Holy League
        reports gave its own losses as 429 killed and 1,598 wounded. The defeat led to the Treaty of Karlowitz in 1699.""",
        uncertainty="""The date and the sequence of the attack are well recorded, but the exact positions of the bridge, the camp trench and
        each formation are reconstructed, as are the places of the Ottoman guns and cavalry on the east bank. Accounts of Eugene's approach
        differ: one has him march south from Petrovaradin, cross the Tisza and head upriver along the east bank, yet his attack fell on the rear of the Ottoman camp on the
        bank opposite the Temesvar side; another places his forces at Szenttamas and Becej when Tekelija brought word that the Ottomans were
        preparing to cross the Tisza and leave Backa. The figures differ too. Holy League losses are given as 429 killed and 1,598 wounded,
        and as only 429 casualties, both from Holy League reports; another account gives some 2,000 dead and wounded. Ottoman losses run
        from 7,000 to 8,000 in some Ottoman chronicles to as high as 30,000 killed, wounded or drowned according to some modern historians;
        other accounts give approximately 25,000 Turks killed, or 30,000 Ottoman soldiers dead. The sultan is said to have left 87 cannon on
        the far bank; another account lists 100 pieces of heavy artillery among the Ottoman losses.""",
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
             "strength": "c. 50,000 (34,000 foot, 16,000 horse, 60 guns)", "losses": "429 killed, 1,598 wounded (Holy League reports)"},
            {"id": "o", "name": "Ottoman Empire", "color": "#b91c1c",
             "polity": {"name": "Ottoman Empire", "wikidata": "Q12560"},
             "commanders": [
                 {"name": "Mustafa II", "wikidata": "Q199659", "role": "Sultan"},
                 {"name": "Elmas Mehmed Pasha", "wikidata": "Q3820141", "role": "Grand vizier, killed"},
                 {"name": "Imre Thokoly", "wikidata": "Q357151", "role": "Kuruc cavalry"}],
             "strength": "50,000-100,000, about 200 guns", "losses": "7,000-8,000 (some Ottoman chronicles) to as high as 30,000 killed, wounded or drowned (some modern historians)"}],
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
