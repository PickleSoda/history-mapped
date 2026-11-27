"""Battle of Mohi (Muhi), 10-11 April 1241 - map story builder.

Anchors: Muhi village [20.92890, 47.97959] (places, OSM); the Hungarian wagon camp stood by Muhi on the
south/west bank of the Sajo. The Sajo line near the field is only partly in OSM (3 points far NW), so the
river course, bridge, northern ford and Subutai's southern crossing are conjectural reconstructions
(bridge c. 7 km north of the camp, per mainstream accounts; Wikipedia text gives the bridge as 200 m+).
Orientation: Hungarians south of the river, facing north; Mongols north of it, facing south.
Sources: Wikipedia 'Battle of Mohi' (Initial actions, Fight at the Sajo bridge, Morning, Afternoon, Aftermath).
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, ent, local_frame

ANCHOR = (20.92890, 47.97959)  # Muhi
P = local_frame(ANCHOR)

SAJO = [P(-9000, 8200), P(-6000, 7800), P(-4500, 7500), P(-2000, 7000), P(0, 6900), P(2000, 6700),
        P(3500, 6800), P(6000, 7200), P(9000, 7000)]
BRIDGE = P(0, 6900)
FORD = P(-4500, 7500)
SUBUTAI_X = P(3500, 6800)
CAMP = P(0, 0)


def build() -> dict:
    st = Story()

    st.step("camp", "The wagon camp at Muhi", "Evening, 10 April 1241", """
        After a week of forced marches with Mongol riders harassing its column, the Hungarian host reached the
        flooded Sajo and halted at Muhi. The woods on the far bank hid the main Mongol army, so the king and his
        lords did not know it was there. Bela IV ordered the wagons drawn into a fortified camp, a tried answer
        to steppe horse archers. A Ruthenian runaway from the Mongols warned that they meant to take the bridge
        in a night attack, but few in the camp believed that a full assault was coming.""", light="dusk")
    st.put("hu-camp", at=CAMP, facing=0, width=700, depth=500, shape="block")
    st.put("hu-host", at=P(0, -250), facing=0, width=500, depth=250, conjectural=True)
    st.put("hu-king", at=P(60, 0), facing=0, width=40, depth=30)
    st.put("hu-coloman", at=P(-450, 350), facing=0, width=250, depth=60, conjectural=True)
    st.put("hu-templars", at=P(450, 350), facing=0, width=150, depth=50, conjectural=True)
    st.put("hu-bridgeguard", at=P(0, 6700), facing=0, width=60, depth=30, state="hidden", conjectural=True)
    st.put("mo-vanguard", at=P(0, 9500), facing=180, width=300, depth=80, frame=False, conjectural=True)
    st.put("mo-batu", at=P(1000, 10000), facing=180, width=900, depth=100, frame=False, conjectural=True)
    st.put("mo-sejban", at=P(-5200, 9500), facing=180, width=300, depth=80, frame=False, conjectural=True)
    st.put("mo-subutai", at=P(3500, 10500), facing=180, width=700, depth=100, frame=False, conjectural=True)
    st.put("mo-stones", at=P(500, 9800), facing=180, width=80, depth=40, frame=False, conjectural=True)
    st.hide("hu-bridgeguard")

    st.step("vanguard", "The Mongol vanguard reaches the bridge", "Midnight", """
        Batu sent a vanguard to seize the long bridge over the Sajo while the night hid the move. The riders
        covered the last seven kilometres in darkness and began to cross around midnight. The Hungarians had
        left the bridge unguarded, and their camp lay some kilometres to the south. The Mongols hoped to bring
        their three contingents together before the real fight.""", light="night")
    st.put("mo-vanguard", at=P(0, 7150), facing=180, width=250, depth=120, move="advance", conjectural=True)

    st.step("sally", "Coloman and Ugrin strike at the bridge", "c. midnight to 02:00", """
        Warned by the runaway, the king's brother Coloman, Archbishop Ugrin Csak and the Templar master Rembald
        de Voczon rode out to defend the bridge. They caught the Mongols in the act of crossing. Crossbowmen did
        heavy damage on the narrow causeway, and the charging knights pushed the survivors back into the river.
        The vanguard was killed almost to a man. The Hungarians left a guard at the bridge and went back to camp
        at about 02:00, convinced that they had beaten a raiding party.""", light="night")
    st.put("hu-coloman", at=P(-30, 6550), facing=0, width=250, depth=60, move="charge", state="engaged", conjectural=True)
    st.put("hu-templars", at=P(40, 6450), facing=0, width=150, depth=50, move="charge", state="engaged", conjectural=True)
    st.put("mo-vanguard", state="routed")
    st.note(BRIDGE, "Crossbows hit the Mongols on the bridge", "clash")

    st.step("night-end", "The Mongol army splits", "Before dawn", """
        Batu now knew the bridge was held by crossbowmen and that the Hungarians were close. He sent Sejban north
        with a smaller force to find a ford and take the guards from behind. Subutai went south to throw up an
        emergency bridge while the Hungarians were busy at the main crossing. Before leaving, Subutai gave Batu a
        plan: use seven stone throwers to clear the crossbowmen from the bridgehead. The Hungarian sallying force
        was back in camp, celebrating.""", light="night")
    st.put("hu-coloman", at=P(-400, 350), facing=0, width=250, depth=60, move="retreat", state="ready", conjectural=True)
    st.put("hu-templars", at=P(420, 350), facing=0, width=150, depth=50, move="retreat", state="ready", conjectural=True)
    st.put("hu-bridgeguard", at=P(0, 6700), facing=0, width=80, depth=40, state="ready", conjectural=True)
    st.put("mo-vanguard", state="destroyed")
    st.put("mo-sejban", at=P(-5000, 8400), facing=180, width=300, depth=80, frame=True, move="march", conjectural=True)
    st.put("mo-subutai", at=P(3500, 8800), facing=180, width=700, depth=100, frame=True, move="march", conjectural=True)
    st.put("mo-batu", at=P(600, 8600), facing=180, width=900, depth=100, frame=True, move="advance", conjectural=True)
    st.put("mo-stones", at=P(200, 8100), facing=180, width=80, depth=40, frame=True, move="advance", conjectural=True)

    st.step("dawn-bridge", "Stone throwers clear the bridge", "Dawn", """
        At first light Batu's stone throwers pounded the Hungarian guard on the south end of the bridge. As the
        crossbowmen reeled, Sejban's detachment splashed over the northern ford and came at them from the flank.
        The guard gave way and fled for the camp, waking the men who had stayed asleep. The Mongols began to pour
        across in numbers while the main Hungarian army was still in its tents.""", light="dawn")
    st.put("mo-stones", at=P(0, 7300), move="fire", state="engaged", conjectural=True)
    st.put("hu-bridgeguard", state="engaged")
    st.put("mo-sejban", at=P(-4300, 7000), facing=135, move="flank", state="engaged", conjectural=True)
    st.put("mo-batu", at=P(0, 7500), move="advance", state="engaged", conjectural=True)
    st.put("hu-bridgeguard", at=P(0, 5800), facing=0, move="retreat", state="wavering")
    st.note(FORD, "Sejban crosses at the ford", "event", conjectural=True)

    st.step("second-sally", "Batu fights his way across", "Early morning", """
        Coloman, Ugrin and the Templar master rode out again and found the Mongol host swelling beyond any raid.
        After hard fighting they went back to camp to rouse the king, only to find that no order to arm had been
        given. Ugrin rebuked Bela openly. The delay let Batu complete his crossing. When the whole Hungarian
        army did come out, it outnumbered his bridgehead force with the river at its back, and Batu lost thirty
        of his bodyguards and the lieutenant Bakatu in a hard-fought assault on a strong point.""", light="dawn")
    st.put("hu-coloman", at=P(-100, 5100), facing=0, width=250, depth=60, move="charge", state="engaged", conjectural=True)
    st.put("hu-templars", at=P(250, 5100), facing=0, width=150, depth=50, move="charge", state="engaged", conjectural=True)
    st.put("hu-host", at=P(0, 4200), facing=0, width=700, depth=250, move="advance", state="engaged", conjectural=True)
    st.put("mo-batu", at=P(0, 5800), facing=180, move="attack", state="engaged", conjectural=True)
    st.put("mo-sejban", at=P(-1200, 5700), facing=180, move="attack", state="engaged", conjectural=True)
    st.put("hu-bridgeguard", state="routed")
    st.note(P(0, 5450), "Batu loses Bakatu and thirty baatars", "death", conjectural=True)

    st.step("subutai-rear", "Subutai strikes the Hungarian rear", "Mid-morning", """
        Subutai, delayed by his bridge-building, crossed downstream and fell on the Hungarians from the east. The
        Hungarians broke off and fell back to the wagon camp before he could close the ring. The cost had been
        high for the Mongols, and Batu, shaken by his losses, proposed to withdraw and blamed Subutai for the
        casualties. Subutai answered that he would go on to Pest whatever Batu decided. Batu was talked round and
        the assault resumed.""", light="day")
    st.put("mo-subutai", at=P(1500, 5000), facing=270, move="flank", state="engaged", conjectural=True)
    st.put("hu-host", at=P(0, 1000), facing=0, width=600, depth=250, move="retreat", conjectural=True)
    st.put("hu-coloman", at=P(-350, 650), facing=0, move="retreat", state="wavering")
    st.put("hu-templars", at=P(350, 650), facing=0, move="retreat", state="wavering")
    st.put("mo-batu", at=P(0, 3600), move="advance", conjectural=True)
    st.put("mo-sejban", at=P(-1500, 3300), move="advance", conjectural=True)

    st.step("encircle", "The camp is surrounded", "Midday", """
        The Mongols ringed the wagons. The stone throwers battered the barricade, and fire arrows set the tents
        alight. Penned in a space too small for the numbers inside, the Hungarians panicked and many were
        crushed by their own side. The nobles had little loyalty to the king and, had they not been surrounded,
        might have slipped away. Coloman rallied a force and charged out, but the sortie was thrown back.""", light="day")
    st.put("mo-batu", at=P(0, 650), facing=180, width=700, depth=100, move="advance", state="engaged", conjectural=True)
    st.put("mo-sejban", at=P(-800, 500), facing=135, width=300, depth=80, move="advance", state="engaged", conjectural=True)
    st.put("mo-subutai", at=P(1000, 500), facing=225, width=400, depth=100, move="advance", state="engaged", conjectural=True)
    st.put("mo-stones", at=P(0, 900), facing=180, move="advance", conjectural=True)
    st.put("hu-camp", state="burning")
    st.put("hu-coloman", at=P(0, 420), facing=0, move="charge", state="engaged")
    st.fire("mo-stones", st.at("hu-camp"), "Stone throwers and fire arrows")

    st.step("breakout", "The deliberate gap and the slaughter", "Afternoon", """
        The Mongols left a gap in the ring, and the demoralised Hungarians poured through it in flight. Mongol
        horsemen cut them down along the line of retreat. Archbishop Ugrin died with another archbishop, three
        bishops and many officials. Coloman and Bela escaped, though Coloman's wounds soon killed him. Thomas of
        Split, who questioned eyewitnesses, wrote that the road was strewn with so many bodies that the ground
        was red with blood.""", light="day")
    st.put("hu-camp", state="destroyed")
    st.put("hu-host", at=P(-1500, -1500), facing=225, width=500, depth=250, move="rout", state="routed", conjectural=True)
    st.put("hu-coloman", at=P(-600, -900), facing=225, move="rout", state="routed", conjectural=True)
    st.put("hu-templars", state="destroyed")
    st.put("hu-king", at=P(-1800, -1800), facing=225, move="rout", conjectural=True)
    st.put("mo-subutai", at=P(-300, -800), facing=225, move="pursuit", conjectural=True)
    st.put("mo-sejban", at=P(-900, -600), facing=225, move="pursuit", conjectural=True)
    st.put("mo-batu", at=P(0, 100), facing=180, state="ready")
    st.note(P(-900, -500), "Escape route left open on purpose", "event", conjectural=True)

    st.step("after", "Hungary lies open", "After the battle", """
        The royal army was gone: contemporary reports put Hungarian dead near 10,000, and the Mongols had also
        paid more than they usually did, perhaps several hundred to several thousand men. Pest was taken and
        burnt, and the Mongols spread over the plains in a hunt for the king, who fled through Austria, where Duke
        Frederick held him for ransom, and on to Trogir on the Adriatic. Between 15 and 25 percent of the
        kingdom's people were lost. In the Mongol camp Batu's anger at Subutai faded into a banquet
        at which he had to credit Subutai with the victory.""", light="day")
    st.put("mo-subutai", at=P(-4000, -4000), facing=225, move="pursuit", conjectural=True)
    st.put("mo-sejban", at=P(-3000, -3500), facing=225, move="pursuit", conjectural=True)
    st.put("hu-king", at=P(-5000, -5000), facing=225, move="rout", conjectural=True)
    st.put("hu-host", state="destroyed")
    st.put("hu-coloman", state="destroyed")

    return st.doc(
        slug="battle-of-mohi", kind="battle", entity={"name": "Battle of Mohi", "wikidata": "Q705874"},
        title="Battle of Mohi", date_label="10-11 April 1241", year=1241,
        intro=("In April 1241 the Mongol army that had ridden through Rus and Poland stood on the Sajo in north-eastern "
               "Hungary, facing the royal host of Bela IV, camped behind a laager of wagons at the village of Muhi. "
               "The Mongols intended to ambush the Hungarians as they crossed the flooded river, but a night skirmish at "
               "the bridge turned into an assault across the river. Batu's stone throwers cleared the bridge, Subutai "
               "crossed downstream, and the Hungarians were driven into their camp, bombarded, and slaughtered as they "
               "fled through a gap that the Mongols had left on purpose."),
        outcome="Mongol victory: the royal Hungarian army was destroyed and the kingdom was overrun.",
        uncertainty=("Strengths are uncertain; contemporary sources give 15,000 to 30,000 Mongols and Hungarian dead near "
                     "10,000. The Sajo course, the bridge, the northern ford and Subutai's crossing are reconstructed, "
                     "as are the sizes and positions of all blocks and the exact timings. The Mongol plan is debated: "
                     "a river ambush as at the Kalka seems more likely than an assault on the camp."),
        sources=[{"title": "Battle of Mohi - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Mohi", "kind": "web"}],
        sides=[
            {"id": "mongol", "name": "Mongol Empire", "color": "#b91c1c",
             "polity": {"name": "Mongol Empire", "wikidata": "Q12557"},
             "commanders": [{"name": "Batu Khan", "wikidata": "Q175138", "role": "commander"},
                            {"name": "Subutai", "wikidata": "Q162217", "role": "strategist"},
                            {"name": "Shiban", "wikidata": "Q935963", "role": "commander"}],
             "strength": "c. 15,000-30,000 (contemporary sources)", "losses": "a few hundred to several thousand"},
            {"id": "hungary", "name": "Kingdom of Hungary and allies", "color": "#1d4ed8",
             "polity": {"name": "Kingdom of Hungary", "wikidata": "Q171150"},
             "commanders": [{"name": "Bela IV of Hungary", "wikidata": "Q152370", "role": "king"},
                            {"name": "Coloman of Slavonia", "wikidata": "Q317236", "role": "king's brother"},
                            {"name": "Ugrin Csak", "wikidata": "Q875052", "role": "archbishop of Kalocsa"}],
             "strength": "unknown; perhaps c. 10,000-25,000", "losses": "c. 10,000 (contemporary source)"},
        ],
        units=[
            {"id": "hu-camp", "side": "hungary", "kind": "camp", "label": "Wagon laager at Muhi"},
            {"id": "hu-host", "side": "hungary", "kind": "heavy_cavalry", "label": "Royal host"},
            {"id": "hu-king", "side": "hungary", "kind": "commander", "label": "Bela IV"},
            {"id": "hu-coloman", "side": "hungary", "kind": "heavy_cavalry", "label": "Coloman and Ugrin"},
            {"id": "hu-templars", "side": "hungary", "kind": "heavy_cavalry", "label": "Templars"},
            {"id": "hu-bridgeguard", "side": "hungary", "kind": "crossbowmen", "label": "Bridge guard"},
            {"id": "mo-vanguard", "side": "mongol", "kind": "light_cavalry", "label": "Mongol vanguard"},
            {"id": "mo-batu", "side": "mongol", "kind": "horse_archers", "label": "Batu's main force"},
            {"id": "mo-sejban", "side": "mongol", "kind": "horse_archers", "label": "Sejban (northern ford)"},
            {"id": "mo-subutai", "side": "mongol", "kind": "horse_archers", "label": "Subutai (south crossing)"},
            {"id": "mo-stones", "side": "mongol", "kind": "siege_engine", "label": "Stone throwers"},
        ],
        terrain=[
            {"id": "sajo", "kind": "river", "label": "Sajo", "line": SAJO, "conjectural": True},
            {"id": "bridge", "kind": "bridge", "label": "Sajo bridge", "at": BRIDGE, "conjectural": True},
            {"id": "ford", "kind": "label", "label": "Northern ford", "at": FORD, "conjectural": True},
            {"id": "muhi", "kind": "village", "label": "Muhi", "at": list(ANCHOR)},
            {"id": "woods", "kind": "woods", "label": "Woods on the far bank",
             "area": ellipse(P(0, 8800), 3500, 700), "conjectural": True},
            {"id": "laager", "kind": "fortification", "label": "Wagon fort",
             "area": ellipse(CAMP, 380, 280), "conjectural": True},
        ],
    )
