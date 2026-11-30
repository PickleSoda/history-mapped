"""Battle of Mohi (Muhi), 10-11 April 1241 - map story builder.

Anchors: Muhi village [20.92890, 47.97959] (places, OSM); the Hungarian wagon camp stood by Muhi, southwest
of the Sajo (Wikipedia lead). The Sajo line is the modern OSM course (places --geometry river, simplified,
one small meander loop dropped): it comes down from the north-west, bends round Muhi c. 1 km to the north
and east, and turns east c. 2 km south-east of it. The bridge (on the stretch east of Muhi), the northern
ford (upstream, NNW of the bridge) and Subutai's southern crossing (downstream, SSE) are conjectural; the
article gives the bridge as 200 m+ and says only that Sejban went north and Subutai south.
Orientation: Hungarians on the west/south-west bank, facing east; Mongols on the east/north-east bank.
Sources: Wikipedia 'Battle of Mohi' (Initial actions, Fight at the Sajo bridge, Morning, Afternoon, Aftermath).
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, ent, local_frame

ANCHOR = (20.92890, 47.97959)  # Muhi
P = local_frame(ANCHOR)

SAJO = [[20.89352, 48.03459], [20.90266, 48.02695], [20.91035, 48.02653], [20.91686, 48.02234], [20.91387, 48.01803],
        [20.92177, 48.01491], [20.92605, 48.00851], [20.9236, 48.00562], [20.928, 48.00103], [20.92689, 47.99813],
        [20.92368, 47.99639], [20.92607, 47.99446], [20.92972, 47.99524], [20.93701, 47.99567], [20.93624, 47.99285],
        [20.93302, 47.99104], [20.92939, 47.99144], [20.92975, 47.9879], [20.93538, 47.98598], [20.94089, 47.98546],
        [20.94582, 47.98505], [20.94412, 47.98179], [20.94336, 47.97673], [20.94982, 47.97555], [20.9438, 47.97012],
        [20.94908, 47.96768], [20.94992, 47.96294], [20.95998, 47.96497], [20.97103, 47.95989], [20.97136, 47.95447],
        [20.97852, 47.9595], [20.98079, 47.9631], [20.99625, 47.96831], [21.00929, 47.96959]]
BRIDGE = [20.94379, 47.97959]      # on the Sajo c. 1.1 km east of Muhi
FORD = [20.93883, 47.98565]        # upstream, c. 0.8 km NNW of the bridge
SUBUTAI_X = [20.95495, 47.96396]   # downstream, c. 2 km SSE of the bridge
CAMP = P(0, 0)


def build() -> dict:
    st = Story()

    st.step("camp", "The wagon camp at Muhi", "10 April 1241", """
        After a week of forced marches with Mongol riders harassing its column, the Hungarian host reached the
        flooded Sajo and halted at Muhi. The woods on the far bank hid the main Mongol army, so the king and his
        lords did not know it was there. Bela IV ordered the wagons drawn into a fortified camp, a tried answer
        to steppe horse archers. A Ruthenian slave who had escaped from the Mongols warned that they intended a
        night attack over the bridge, but the Hungarians still did not believe that a full-scale attack was
        coming.""", light="dusk")
    st.put("hu-camp", at=CAMP, facing=0, width=700, depth=500, shape="block")
    st.put("hu-host", at=P(0, -150), facing=60, width=400, depth=180, conjectural=True)
    st.put("hu-king", at=P(60, 0), facing=60, width=40, depth=30)
    st.put("hu-coloman", at=P(-230, 190), facing=60, width=250, depth=60, conjectural=True)
    st.put("hu-templars", at=P(200, 120), facing=60, width=150, depth=50, conjectural=True)
    st.put("hu-bridgeguard", at=P(1000, 0), facing=90, width=60, depth=30, state="hidden", conjectural=True)
    st.put("mo-vanguard", at=P(2800, 300), facing=270, width=300, depth=80, frame=False, conjectural=True)
    st.put("mo-batu", at=P(3500, 700), facing=270, width=900, depth=100, frame=False, conjectural=True)
    st.put("mo-sejban", at=P(3200, 1500), facing=270, width=300, depth=80, frame=False, conjectural=True)
    st.put("mo-subutai", at=P(3400, -600), facing=270, width=700, depth=100, frame=False, conjectural=True)
    st.put("mo-stones", at=P(3300, 300), facing=270, width=80, depth=40, frame=False, conjectural=True)
    st.hide("hu-bridgeguard")

    st.step("vanguard", "The Mongol vanguard reaches the bridge", "Midnight", """
        Batu sent a vanguard to seize the long bridge over the Sajo while the night hid the move. The riders
        covered the last seven kilometres in darkness and began to cross around midnight. The Hungarians had
        left the bridge unguarded. The Mongols hoped to bring their three contingents together before the real
        fight.""", light="night")
    st.put("mo-vanguard", at=P(1230, 0), facing=270, width=250, depth=120, move="advance", conjectural=True)

    st.step("sally", "Coloman and Ugrin strike at the bridge", "c. midnight to 02:00", """
        Warned by the runaway, the king's brother Coloman, Archbishop Ugrin Csak and the Templar master Rembald
        de Voczon rode out to defend the bridge. They caught the Mongols in the act of crossing. Crossbowmen did
        heavy damage on the bridge, which was at least 200 metres long, and the Hungarians charged, cut down many
        and pushed the rest back over the bridge to drown in the river. The vanguard was killed almost to a man.
        The Hungarians left a guard at the bridge and went back to camp at about 02:00, unaware that the main
        Mongol army was nearby.""", light="night")
    st.put("hu-coloman", at=P(880, 90), facing=90, width=250, depth=60, move="charge", state="engaged", conjectural=True)
    st.put("hu-templars", at=P(900, -130), facing=90, width=150, depth=50, move="charge", state="engaged", conjectural=True)
    st.put("mo-vanguard", state="routed")
    st.note(BRIDGE, "Crossbows hit the Mongols on the bridge", "clash")

    st.step("night-end", "The Mongol army splits", "Before dawn", """
        After the skirmish Sejban was sent north with a smaller force to cross the river at a ford and attack
        the bridge guard from the rear. Subutai went south to throw up an emergency bridge while the Hungarians
        were busy at the main crossing, and left Batu a plan: use giant stone throwers to clear the crossbowmen
        from the bridge. The Hungarian sallying force was back in camp, celebrating.""", light="night")
    st.put("hu-coloman", at=P(-230, 190), facing=60, width=250, depth=60, move="retreat", state="ready", conjectural=True)
    st.put("hu-templars", at=P(200, 120), facing=60, width=150, depth=50, move="retreat", state="ready", conjectural=True)
    st.put("hu-bridgeguard", at=P(1000, 0), facing=90, width=80, depth=40, state="ready", conjectural=True)
    st.put("mo-vanguard", state="destroyed")
    st.put("mo-sejban", at=P(780, 1050), facing=200, width=250, depth=80, frame=True, move="march", conjectural=True)
    st.put("mo-subutai", at=P(1950, -1300), facing=180, width=500, depth=100, frame=True, move="march", conjectural=True)
    st.put("mo-batu", at=P(1900, 100), facing=270, width=600, depth=100, frame=True, move="advance", conjectural=True)
    st.put("mo-stones", at=P(1500, 0), facing=270, width=80, depth=40, frame=True, move="advance", conjectural=True)

    st.step("dawn-bridge", "Stone throwers clear the bridge", "Dawn", """
        At dawn Batu attacked the Hungarian guard on the bridge with the help of seven stone throwers. Sejban's
        detachment, which had begun crossing at the northern ford as day broke, came up behind them. The guard
        fell back to the camp, and the fleeing men woke the others there. Behind them the Mongols began to cross
        in numbers.""", light="dawn")
    st.put("mo-stones", at=P(1400, 80), move="fire", state="engaged", conjectural=True)
    st.put("hu-bridgeguard", state="engaged")
    st.put("mo-sejban", at=P(820, 230), facing=135, move="flank", via=(FORD,), state="engaged", conjectural=True)
    st.put("mo-batu", at=P(1650, 0), move="advance", state="engaged", conjectural=True)
    st.put("hu-bridgeguard", at=P(450, -30), facing=90, move="retreat", state="wavering")
    st.note(FORD, "Sejban crosses at the ford", "event", conjectural=True)

    st.step("second-sally", "Batu fights his way across", "Early morning", """
        Coloman, Ugrin and the Templar master rode out again and found the Mongol host swelling beyond any raid.
        After hard fighting they went back to camp to rouse the king, only to find that no order to arm had been
        given. Ugrin rebuked Bela openly. The delay let Batu complete his crossing. When the Hungarian army
        finally came out, it outnumbered Batu's detachment, which could not move quickly with the Sajo at its
        back, and Batu lost thirty of his bodyguards and the lieutenant Bakatu when he personally led an assault
        on a strong point.""", light="dawn")
    st.put("hu-coloman", at=P(640, 150), facing=90, width=250, depth=60, move="charge", state="engaged", conjectural=True)
    st.put("hu-templars", at=P(640, -150), facing=90, width=150, depth=50, move="charge", state="engaged", conjectural=True)
    st.put("hu-host", at=P(380, 0), facing=90, width=650, depth=200, move="advance", state="engaged", conjectural=True)
    st.put("mo-batu", at=P(850, 0), facing=270, width=500, move="attack", state="engaged", conjectural=True)
    st.put("mo-sejban", at=P(760, 380), facing=225, move="attack", state="engaged", conjectural=True)
    st.put("hu-bridgeguard", at=P(-250, -180), state="routed")
    st.note(P(760, -60), "Batu loses Bakatu and thirty baatars", "death", conjectural=True)

    st.step("subutai-rear", "Subutai strikes the Hungarian rear", "Mid-morning", """
        Subutai, delayed by his bridge-building, crossed downstream and fell on the Hungarians' rear. The
        Hungarians broke off and fell back to the wagon camp before he could close the ring. Because of his
        losses and the size of the surviving Hungarian force, Batu proposed to withdraw and blamed Subutai for
        the heavy casualties his wing had taken. Subutai answered that he would not retreat until he reached
        Pest, whatever Batu decided. Batu was talked round and the assault resumed.""", light="day")
    st.put("mo-subutai", at=P(450, -750), facing=20, move="flank", via=(SUBUTAI_X, P(1500, -2050)), state="engaged",
           conjectural=True)
    st.put("hu-host", at=P(60, -40), facing=60, width=500, depth=200, move="retreat", conjectural=True)
    st.put("hu-coloman", at=P(260, 140), facing=60, move="retreat", state="wavering")
    st.put("hu-templars", at=P(280, -170), facing=60, move="retreat", state="wavering")
    st.put("mo-batu", at=P(650, 0), move="advance", conjectural=True)
    st.put("mo-sejban", at=P(550, 420), move="advance", conjectural=True)

    st.step("encircle", "The camp is surrounded", "Afternoon", """
        The Mongols ringed the wagons, bombarded the camp, pounded its fortifications with their siege engines
        and set fire to the tents. Confined in the camp after their sallies had failed, and terrified by the
        flaming arrows, the Hungarians panicked, and many were trampled to death in the crush. The nobles had little loyalty to the king and, had they not been surrounded,
        might have slipped away. Coloman rallied a force and charged out, but the sortie was thrown back.""", light="day")
    st.put("mo-batu", at=P(560, 0), facing=270, width=500, depth=100, move="advance", state="engaged", conjectural=True)
    st.put("mo-sejban", at=P(-50, 500), facing=180, width=400, depth=80, move="advance", state="engaged", conjectural=True)
    st.put("mo-subutai", at=P(100, -480), facing=0, width=450, depth=100, move="advance", state="engaged", conjectural=True)
    st.put("mo-stones", at=P(850, 150), facing=250, move="advance", via=(BRIDGE,), conjectural=True)
    st.put("hu-camp", state="burning")
    st.put("hu-coloman", at=P(430, 60), facing=90, move="charge", state="engaged")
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
    st.put("hu-templars", state="routed")
    st.put("hu-king", at=P(-1800, -1800), facing=225, move="rout", conjectural=True)
    st.put("mo-subutai", at=P(-300, -800), facing=225, move="pursuit", conjectural=True)
    st.put("mo-sejban", at=P(-900, -600), facing=225, move="pursuit", conjectural=True)
    st.put("mo-batu", at=P(0, 100), facing=180, state="ready")
    st.note(P(-900, -500), "Escape route left open on purpose", "event", conjectural=True)

    st.step("after", "Hungary lies open", "After the battle", """
        The royal army was gone: a contemporary German account, the Epternacher Notiz, put the Hungarian loss
        at 10,000 men. Mongol losses were unusually high for them; modern historians estimate them at several
        hundred to several thousand. Pest was taken and burnt, the Mongols occupied the Great Hungarian Plain,
        and a force under Kadan hunted the king, who fled to Austria, where Duke Frederick arrested him and
        extorted a ransom, and then on to Trogir on the Adriatic. Around 15 to 25 percent of Hungary's
        population was lost in the invasion, though some historians have put the toll at a quarter to a half.
        Among the Mongols, Batu blamed Subutai for the losses, which led to a heated
        banquet at which Batu was forced to back down and credit the victories to Subutai.""", light="day")
    st.put("mo-subutai", at=P(-4000, -4000), facing=225, move="pursuit", conjectural=True)
    st.put("mo-sejban", at=P(-3000, -3500), facing=225, move="pursuit", conjectural=True)
    st.put("hu-king", at=P(-5000, -5000), facing=225, move="rout", conjectural=True)
    st.put("hu-host", state="destroyed")

    return st.doc(
        slug="battle-of-mohi", kind="battle", entity={"name": "Battle of Mohi", "wikidata": "Q705874"},
        title="Battle of Mohi", date_label="10-11 April 1241", year=1241,
        intro=("In April 1241 the main Mongol army under Batu and Subutai, which had entered Hungary through the "
               "Verecke Pass, stood on the Sajo, facing the royal host of Bela IV, camped behind a laager of wagons at "
               "Muhi. The Mongols probably meant to ambush the Hungarians as they crossed the flooded river, but a "
               "night skirmish at the bridge turned into an assault across the river. Batu's stone throwers cleared the bridge, Subutai "
               "crossed downstream, and the Hungarians were driven into their camp, bombarded, and slaughtered as they "
               "fled through a gap that the Mongols had left on purpose."),
        outcome="Mongol victory: the royal Hungarian army was destroyed and the kingdom was overrun.",
        uncertainty=("Strengths are uncertain. Contemporary sources give about 15,000 to 30,000 Mongols; Rashid al-Din "
                     "put the Mongol force for the whole Central European invasion at 40,000 horsemen, only part of it "
                     "at Muhi. The Epternacher Notiz gives 10,000 Hungarian dead, suggesting an army of about that size; "
                     "other estimates are 25,000, 50,000 and 80,000, and by another account Bela could muster fewer than 60,000. Juvaini's 400,000 Hungarians is clearly exaggerated, "
                     "and one Hungarian chronicler's 500,000 invading Mongols is unlikely. The Mongol plan is debated: a river ambush as at "
                     "the Kalka seems more likely than an assault on the camp, but this is not certain. Accounts differ "
                     "on who kept the Mongols to the attack: the Yuan Shi credits Subutai, while John of Plano Carpini, "
                     "seemingly relaying a version meant to glorify Batu, credits Batu. The Sajo's course in 1241, the "
                     "site of the bridge, the northern ford and Subutai's crossing, the positions and sizes of the "
                     "forces and the exact timings are reconstructed."),
        sources=[{"title": "Battle of Mohi - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Mohi", "kind": "web"}],
        sides=[
            {"id": "mongol", "name": "Mongol Empire", "color": "#b91c1c",
             "polity": {"name": "Mongol Empire", "wikidata": "Q12557"},
             "commanders": [{"name": "Batu Khan", "wikidata": "Q175138", "role": "commander"},
                            {"name": "Subutai", "wikidata": "Q162217", "role": "strategist"},
                            {"name": "Shiban", "wikidata": "Q935963", "role": "commander"}],
             "strength": "c. 15,000-30,000 (contemporary sources)",
             "losses": "several hundred to several thousand (modern estimates)"},
            {"id": "hungary", "name": "Kingdom of Hungary and allies", "color": "#1d4ed8",
             "polity": {"name": "Kingdom of Hungary", "wikidata": "Q171150"},
             "commanders": [{"name": "Bela IV of Hungary", "wikidata": "Q152370", "role": "king"},
                            {"name": "Coloman of Slavonia", "wikidata": "Q317236", "role": "king's brother"},
                            {"name": "Ugrin Csak", "wikidata": "Q875052", "role": "archbishop of Kalocsa"}],
             "strength": "unknown; c. 10,000 if the Epternacher Notiz's dead were the whole army; other estimates 25,000, 50,000 or 80,000",
             "losses": "c. 10,000 (contemporary source)"},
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
             "area": ellipse(P(3000, 400), 1100, 1000), "conjectural": True},
            {"id": "laager", "kind": "fortification", "label": "Wagon fort",
             "area": ellipse(CAMP, 380, 280), "conjectural": True},
        ],
    )
