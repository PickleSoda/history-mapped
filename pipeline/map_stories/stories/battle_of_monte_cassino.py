"""Battle of Monte Cassino, 17 January - 18 May 1944 - map story builder.

Anchors: abbey peak (13.81333, 41.48995, OSM peak 493 m); Cassino town 1.4 km E; Albaneta 1.0 km NW;
Monte Castellone 3.8 km NW; Monte Trocchio 5.1 km SE; Sant'Angelo in Theodice 5.2 km S; Piumarola 4.5 km SW;
Caira 4.2 km N (start of the Cavendish Road); Colle Belvedere 6.9 km N; Monte Maio 15.6 km S (Aurunci);
Piedimonte San Germano 5.2 km W, Aquino 9.0 km W, Pontecorvo 12.6 km W (Hitler Line, conjectural).
Fiume Rapido and Gari lines from OSM.
Orientation: the Germans hold the west bank of the Rapido-Gari and the heights (Monastery Hill, Pt 593) and face
east/north; the Allies attack westward across the river from the east and south-east, and southward/south-east
along the mountain ridges from the north (Snakeshead Ridge, Castle Hill, Hangman's Hill); in May the XIII Corps
and the French push west up the Liri valley beyond Cassino, and the Poles attack from the north-west.
Sources: Wikipedia, Battle of Monte Cassino (sections on all four battles). Hill positions (Pt 593, Hangman's,
Castle Hill) are mainstream-map reconstructions: conjectural.
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, facing_off, local_frame

ANCHOR = (13.81333, 41.48995)
P = local_frame(ANCHOR)

FIUME_RAPIDO = [[13.87158, 41.54417], [13.86969, 41.54291], [13.86728, 41.54254], [13.86609, 41.54166], [13.85999, 41.54181], [13.85596, 41.5409], [13.85307, 41.53845], [13.85009, 41.53652], [13.84822, 41.53612], [13.84685, 41.53647], [13.84636, 41.5369], [13.84498, 41.5371], [13.8401, 41.53642], [13.8365, 41.53567], [13.83482, 41.53496], [13.83327, 41.53397], [13.83162, 41.53252], [13.83117, 41.53104], [13.83128, 41.52836], [13.83096, 41.52654], [13.83312, 41.51989], [13.83429, 41.51761], [13.83768, 41.51492], [13.83884, 41.5134], [13.8405, 41.50856], [13.83855, 41.5007], [13.8396, 41.49526], [13.84052, 41.49243], [13.84053, 41.48545], [13.83881, 41.483], [13.83843, 41.47903], [13.83916, 41.47563], [13.83878, 41.47354], [13.83837, 41.47275], [13.8376, 41.47231]]
GARI = [[13.8308, 41.48305], [13.83253, 41.48039], [13.82942, 41.47721], [13.83659, 41.4745], [13.84418, 41.46413], [13.83945, 41.46108], [13.84066, 41.45803], [13.83753, 41.45782], [13.84015, 41.45311], [13.83322, 41.44592], [13.8368, 41.44196], [13.83437, 41.43867], [13.83934, 41.43604], [13.83166, 41.42912], [13.8352, 41.42791], [13.8348, 41.42545], [13.83808, 41.42785], [13.84063, 41.42316], [13.84955, 41.42342], [13.85107, 41.42043], [13.84843, 41.41743], [13.85197, 41.41679], [13.8548, 41.42107], [13.85731, 41.41652], [13.86169, 41.41622], [13.86291, 41.40964]]


def build() -> dict:
    st = Story()

    # ---- Step 1: the Gustav Line
    st.step("gustav-line", "The Gustav Line", "Mid-January 1944", """
        The Allied Fifth Army reached the Gustav Line on 15 January 1944 after six weeks of costly fighting and
        sixteen thousand casualties. The German line rested on the Rapido, Gari, Liri and Garigliano valleys and the
        peaks behind them, with Monastery Hill above Cassino town as its keystone. Clark did not expect an early
        breakthrough but wanted the attack to draw German reserves south before the Anzio landing of 22 January.
        The US 36th Division waited east of the Gari; the French Corps prepared a hook through the mountains
        toward Monte Cairo.""")
    st.put("g-15pz", at=P(1200, -4950), facing=90, width=1400, depth=140, shape="block")
    st.put("g-cassino", at=P(1000, 100), facing=90, width=700, depth=160, shape="block")
    st.put("a-us36", at=P(3300, -4950), facing=270, width=1000, depth=100, shape="block")
    st.put("a-fec", at=P(3600, 6600), facing=290, width=900, depth=100, shape="block", conjectural=True)

    # ---- Step 2: First battle, Rapido crossing
    st.step("rapido-crossing", "First battle: the Rapido crossing", "20-22 January", """
        On the night of 20 January the US 36th Division tried to force the swollen Gari on either side of
        Sant'Angelo. Uncleared mines, poor rehearsal and no way to get armour across left the regiments that crossed
        alone against the dug-in 15th Panzergrenadier Division. The 143rd's first crossing south of the village was
        thrown back by mid-morning of 21 January. Both regiments tried again; the 141st pushed on a kilometre but was
        cut down when daylight came, and by the evening of the 22nd it had virtually ceased to exist, with only 40
        men back. The division lost 2,100 men in 48 hours. Farther south the British X Corps had crossed the
        Garigliano on 17 January, while on the right the French kept up their hook through the mountains.""")
    st.put("a-us36", facing_off(st.pl("g-15pz"), depth=100, width=900), move="attack", state="engaged")
    st.put("g-15pz", state="engaged")
    st.put("a-fec", at=P(1200, 7000), facing=270, move="advance")
    st.note(P(2400, -5900), "36th Div: 2,100 lost in 48 hours", "clash")

    # ---- Step 3: Second battle begins
    st.step("indian-division", "Second battle: the mountain approach", "February 1944", """
        The New Zealand Corps took over the sector. Freyberg's plan repeated the pincer: the 4th Indian Division
        would climb the ridges north of Cassino toward the monastery, while the New Zealanders attacked from the
        south-east along the railway to the station across the Rapido. Corps headquarters had underrated how hard it
        was to get the Indians into place and keep them supplied on the ridges. Freyberg himself gave the offensive
        only an even chance of success.""")
    st.hide("a-us36")
    st.hide("a-fec")
    st.put("g-15pz", state="ready")
    st.put("g-593", at=P(-450, 750), facing=140, width=280, depth=90, shape="block", conjectural=True)
    st.put("a-4ind", at=P(-250, 1900), facing=150, width=500, depth=100, shape="block", conjectural=True)
    st.put("a-nz", at=P(3300, -1400), facing=280, width=500, depth=80, shape="block")

    # ---- Step 4: Abbey bombed
    st.step("abbey-bombed", "The abbey is bombed", "15 February 1944", """
        Allied officers believed the abbey was a German observation post, although there was no solid evidence and
        some on the spot doubted it. Tuker of the 4th Indian Division argued that walls ten feet thick could only be
        broken by heavy bombs. On the morning of 15 February heavy and medium bombers dropped 1,150 to 1,400
        tonnes of bombs on the abbey (the counts differ). The only people known to have died in the monastery were
        some 230 Italian civilians who had sought shelter there. Only a tenth of the bombs from high altitude are
        thought to have hit the abbey. Afterwards paratroopers of the 1st Parachute Division moved into the ruins
        and made them a fortress.""")
    st.state("abbey", state="destroyed")
    st.put("g-1para", at=P(-80, 40), facing=60, width=260, depth=160, shape="block")
    st.note(P(-150, 300), "Abbey bombed: 1,150-1,400 t of bombs", "event")

    # ---- Step 5: Second battle assaults
    st.step("feb-assaults", "Second battle: the failed assaults", "15-18 February 1944", """
        Two night attacks by the Royal Sussex on Point 593, by a company and then by the battalion, failed with half
        or more of the attackers lost each time; over the two nights 12 of 15 officers were lost. On the night of 17
        February the Rajputana Rifles and Gurkhas attacked Point 593, Point 444 and the
        monastery slopes across ravines, with no progress and heavy losses. Meanwhile two companies of the 28th
        (Maori) Battalion forced the Rapido and took the railway station, holding it behind a smoke screen until two
        German tanks counter-attacked on 18 February. With no armour or anti-tank guns, they fell back. It had been a
        close thing: the Germans had not expected to throw them out.""")
    st.put("a-4ind", facing_off(st.pl("g-593"), depth=90, width=300), move="attack", state="engaged")
    st.put("g-593", state="engaged")
    st.hide("a-nz")
    st.put("a-maori", at=P(3000, -900), facing=270, width=250, depth=60, shape="block")
    st.put("a-maori", at=P(1750, -1250), move="attack", state="wavering")
    st.note(P(1700, -1500), "Maori hold the station, then withdraw", "event")

    # ---- Step 6: Third battle, bombing
    st.step("third-bombing", "Third battle: bombing of Cassino town", "15 March 1944", """
        This time the attack came from the north, down the Rapido valley into the town. After 21 days of waiting
        for fair weather, it opened at 08:30 with 750 tonnes of bombs from nearly 500 aircraft (another count in the
        source gives 1,250 tonnes), then the guns of 746 pieces laid a creeping barrage ahead of the New Zealanders.
        Only a small part of the bombs fell near the target, but with the shelling about half of the roughly 300
        paratroopers in the town were killed. The defenders recovered faster than expected, bomb craters held up the
        tanks, and rain that evening turned the rubble to mud. The New Zealanders still took Castle Hill and Point
        165 at the north end.""")
    st.hide("a-maori")
    st.put("g-cassino", at=P(1150, 150), facing=0, state="engaged")
    st.put("a-nz", at=P(1250, 1700), facing=180, width=500, depth=80, shape="block")
    st.put("a-nz", facing_off(st.pl("g-cassino"), depth=80, width=500), move="attack", state="engaged")
    st.put("a-castle", at=P(950, 600), facing=300, width=140, depth=70, shape="block", conjectural=True)
    st.note(P(1300, 600), "Bombing 08:30-12:00, then barrage", "event")

    # ---- Step 7: Hangman's Hill, Castle Hill, Cavendish tanks
    st.step("hangmans-hill", "Hangman's Hill and the tank thrust", "16-19 March 1944", """
        A company of the 1/9th Gurkhas took a track that avoided Point 236 and captured Point 435, Hangman's Hill,
        250 yards from the monastery, while the Rajputana assault on Point 236 failed. By the evening of 17 March the
        New Zealanders and armour had pushed through the bottleneck and captured the railway station. On 19 March
        tanks of the 20th Armoured Regiment drove along a prepared logging road from Caira toward Albaneta Farm and
        the abbey, but a fierce German counter-attack by the 1st Parachute Division from the monastery onto Castle
        Hill disrupted the plan and the tanks, without infantry, were knocked out by mid-afternoon.""")
    st.put("a-gurkha", at=P(1100, 1100), facing=250, width=130, depth=60, shape="block", conjectural=True)
    st.put("a-gurkha", at=P(260, -80), move="advance", state="engaged")
    st.put("a-nz", at=P(1500, -1150), facing=270, move="advance", state="ready", via=[P(1750, 300)])
    st.put("a-armour", at=P(300, 3950), facing=225, width=100, depth=60, shape="block", conjectural=True)
    st.put("a-armour", at=P(-780, 520), move="advance", state="destroyed", conjectural=True,
           via=[P(-300, 3500), P(-700, 2500), P(-850, 1400)])
    st.put("g-1para", facing_off(st.pl("a-castle"), depth=140, width=300), move="attack", state="engaged")
    st.put("a-castle", state="engaged")

    # ---- Step 8: end of third battle
    st.step("third-ends", "Third battle called off", "20-26 March 1944", """
        Elements of the 78th Division were committed on 20 March to hold the town and reinforce Castle Hill, but the attack on
        Point 445, meant to cut the German reinforcement route, narrowly failed, and the fighting in the town was
        measured house by house. On 23 March Freyberg, convinced that the New Zealand and Indian divisions were
        exhausted, called the attack off. The Gurkhas on Hangman's Hill and a New Zealand detachment on Point 202
        were extracted, and by 26 March the 78th Division and the 1st Guards Brigade replaced the Indians and New
        Zealanders. German battalions in the line were down to 40 to 120 men, but the 1st Parachute Division had held.""")
    st.put("a-gurkha", at=P(1200, 700), move="retreat", state="ready")
    st.hide("a-armour")
    st.hide("a-4ind")
    st.put("a-78", at=P(-250, 1900), facing=150, width=500, depth=100, shape="block", conjectural=True)
    st.put("a-nz", at=P(2900, -1150), move="retreat")
    st.put("g-1para", at=P(-80, 40), facing=60, width=260, depth=160, move="retreat", state="ready")
    st.put("a-castle", state="ready")

    # ---- Step 9: Diadem opens
    st.step("diadem-opens", "Operation Diadem: the night of 11 May", "11-12 May 1944", """
        Over two months most of the Eighth Army was shifted across Italy in small units, moving by night near the
        front; dummy tanks filled the lines it left, and fake radio traffic hinted at a landing north of Rome. As
        late as the second day of the battle Kesselring thought six Allied divisions faced his four on the Cassino
        front, when in fact there were thirteen. At 23:00 on 11 May 1,060 guns of the Eighth Army and 600 of the
        Fifth opened fire. The British 4th and 8th Indian Divisions forced the Gari, and the engineers had a bridge
        up by morning so Canadian tanks could cross. In the hills the Polish II Corps took Point 593 but lost it to
        a counter-attack, and lost 281 officers and 3,503 other ranks in three days of attacks.""")
    st.hide("a-castle")
    st.hide("a-gurkha")
    st.hide("a-nz")
    st.hide("g-15pz")
    st.put("g-cassino", state="ready")
    st.put("g-593", label="4th Parachute Regt", state="ready", strength_n=800)
    st.put("a-pol", at=P(-1000, 2300), facing=150, width=800, depth=100, shape="block", conjectural=True)
    st.put("a-pol", facing_off(st.pl("g-593"), depth=100, width=700), move="attack", state="engaged")
    st.put("g-593", state="engaged")
    st.hide("a-78")
    st.put("g-valley", at=P(600, -4900), facing=90, width=2000, depth=120, shape="block", conjectural=True)
    st.put("a-xiii", at=P(3400, -4800), facing=270, width=1800, depth=100, shape="block", conjectural=True)
    st.put("a-xiii", facing_off(st.pl("g-valley"), depth=100, width=1800), move="attack", state="engaged")
    st.put("g-valley", state="engaged")
    st.note(P(2600, -6100), "Gari bridged by morning; armour crosses", "event")

    # ---- Step 10: French, Goumiers, Liri
    st.step("liri-outflanked", "The French break through the Aurunci", "13-15 May 1944", """
        By 13 May the German right wing was giving way. The French Expeditionary Corps took Monte Maio and gave flank
        support to the Eighth Army in the Liri valley, where Kesselring had thrown in every reserve to gain time to
        reach the Hitler Line, 13 km behind. On 14 May Moroccan Goumiers crossed the mountains on ground the Germans
        thought impassable, outflanking the defence; Clark later praised their night work. On 15 May the 78th Division,
        with an armoured brigade, came through the 4th Division's bridgehead to turn north and isolate Cassino from
        the Liri valley.""")
    st.put("a-fec", at=P(400, -17800), facing=330, width=1500, depth=100, shape="block", conjectural=True)
    st.put("a-fec", at=P(-600, -15400), move="advance")
    st.note(P(1400, -15200), "French hold Monte Maio by 13 May", "capture")
    st.put("a-goum", at=P(-2600, -16200), facing=280, width=600, depth=80, shape="block", conjectural=True)
    st.put("a-goum", at=P(-11000, -12500), move="flank", via=[P(-6500, -15000)], conjectural=True)
    st.put("a-xiii", at=P(-3000, -4900), move="advance")
    st.put("g-valley", at=P(-5000, -4200), move="retreat")
    st.put("g-hitler", at=P(-8700, -1100), facing=150, width=6000, depth=100, shape="block", frame=False,
           conjectural=True)
    st.put("a-78", at=P(800, -3600), facing=300, width=500, depth=80, shape="block", conjectural=True)
    st.put("a-78", at=P(-1800, -2400), move="attack")

    # ---- Step 11: Second Polish attack
    st.step("polish-second", "The second Polish assault", "17 May 1944", """
        On 17 May General Anders sent the Polish II Corps in again. Under constant artillery and mortar fire from
        well-prepared positions and with little cover, the fighting was fierce and at times hand-to-hand. With the
        Allied advance in the Liri valley threatening their line of supply, the Germans decided to leave the Cassino
        heights for the Hitler Line. The 78th Division swung north behind the town.""")
    st.put("a-pol", at=P(-420, 1000), move="attack", state="engaged")
    st.put("g-593", state="wavering")
    st.put("a-78", at=P(-2000, -1200), move="attack")

    # ---- Step 12: Link-up and flag
    st.step("flag-raised", "The ruins are taken", "18 May 1944", """
        In the early hours of 18 May the 78th Division and the Polish II Corps met in the Liri valley two miles west of
        Cassino town. On the heights the Polish survivors were so battered that it took time to find men able to climb
        the last few hundred yards. A patrol of the 12th Podolian Cavalry Regiment reached the ruins at about 10:20
        and raised a Polish flag, the first over the monastery, followed soon by a British one. The only Germans left
        were about thirty wounded who could not move.""")
    st.put("a-pol-cav", at=P(-460, 520), facing=135, width=60, depth=40, shape="block", conjectural=True)
    st.put("a-pol-cav", at=P(-60, 20), move="advance")
    st.put("a-pol", at=P(-420, 1000), state="ready")
    st.hide("g-593")
    st.hide("g-cassino")
    st.put("g-1para", at=P(-3200, 800), move="retreat", state="ready")
    st.put("a-78", at=P(-1800, -800), move="attack", state="ready")
    st.note(P(-1800, -1300), "78th Div and Poles link up, 18 May", "event")

    return st.doc(
        slug="battle-of-monte-cassino", kind="battle",
        entity={"name": "Battle of Monte Cassino", "wikidata": "Q335288"},
        title="Battle of Monte Cassino",
        date_label="17 January - 18 May 1944", year=1944,
        intro="""Between mid-January and mid-May 1944 the Allies made four attempts to break the Gustav Line
            at Cassino, where the abbey of Monte Cassino looks down on the Rapido and Liri valleys and the road to
            Rome. The first battle (January to early February) saw crossings of the Garigliano and Gari, the
            near-destruction of the US 141st Infantry Regiment and a long American fight in the mountains north of
            Cassino. The second (February) brought the bombing of the abbey, then failed attacks by Indian, British
            and Maori troops. The third (March) began with heavy bombing of the town and stalled in rain and rubble.
            The fourth, Operation Diadem in May, struck along a 32-kilometre front, and the Poles raised their flag
            over the ruins on 18 May. The map shows the chief positions, simplified.""",
        outcome="""Allied victory on 18 May 1944: the Germans left the Cassino heights for the Hitler Line, at a very
            heavy cost to both sides.""",
        uncertainty="""Hill positions (Point 593, Hangman's Hill, Castle Hill), the route of the Cavendish Road, the
            line of the Hitler Line and the placement of the French, Goumier, XIII Corps and German Liri-valley units
            are reconstructed (marked conjectural). Unit frontages are schematic. The source gives no exact positions
            for the 1st Parachute Division's counter-attack on 19 March. Its bomb figures disagree: 1,400 tonnes on
            the abbey in its summary but 1,150 in its account of the raid, and 750 tonnes on the town on 15 March in
            its battle account but 1,250 in its casualty section. Casualty totals depend on the count: Axelrod gives
            about 55,000 Allied and 20,000 German casualties; Parker, counting Anzio and the capture of Rome, over
            105,000 Allied and at least 80,000 Axis.""",
        sources=[{"title": "Battle of Monte Cassino - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_Monte_Cassino", "kind": "web"}],
        sides=[
            {"id": "a", "name": "Allies", "color": "#1d4ed8",
             "polity": {"name": "United Kingdom", "wikidata": "Q145"},
             "commanders": [{"name": "Harold Alexander", "wikidata": "Q39168", "role": "Allied armies in Italy"},
                            {"name": "Oliver Leese", "wikidata": "Q533801", "role": "Eighth Army"},
                            {"name": "Mark W. Clark", "wikidata": "Q34339", "role": "Fifth Army"}],
             "strength": "c. 240,000 men",
             "losses": "55,000-105,000 casualties, depending on how the campaign is counted"},
            {"id": "g", "name": "Germany", "color": "#6b7280",
             "polity": {"name": "Nazi Germany", "wikidata": "Q7318"},
             "commanders": [{"name": "Albert Kesselring", "wikidata": "Q57134", "role": "Commander in Italy"},
                            {"name": "Heinrich von Vietinghoff", "wikidata": "Q57980", "role": "Tenth Army"},
                            {"name": "Fridolin von Senger und Etterlin", "wikidata": "Q61442",
                             "role": "XIV Panzer Corps"}],
             "strength": "c. 140,000 men",
             "losses": "roughly 20,000-80,000 casualties, depending on the count"},
        ],
        units=[
            {"id": "a-us36", "side": "a", "kind": "infantry", "label": "US 36th Division"},
            {"id": "a-fec", "side": "a", "kind": "infantry", "label": "French Expeditionary Corps"},
            {"id": "a-goum", "side": "a", "kind": "light_infantry", "label": "Moroccan Goumiers", "strength": "c. 7,800"},
            {"id": "a-4ind", "side": "a", "kind": "infantry", "label": "4th Indian Division"},
            {"id": "a-nz", "side": "a", "kind": "infantry", "label": "2nd New Zealand Division"},
            {"id": "a-maori", "side": "a", "kind": "infantry", "label": "28th (Maori) Battalion"},
            {"id": "a-castle", "side": "a", "kind": "infantry", "label": "Castle Hill garrison"},
            {"id": "a-gurkha", "side": "a", "kind": "light_infantry", "label": "1/9th Gurkha Rifles"},
            {"id": "a-armour", "side": "a", "kind": "group", "label": "20th Armoured Regt (tanks)"},
            {"id": "a-78", "side": "a", "kind": "infantry", "label": "British 78th Division"},
            {"id": "a-xiii", "side": "a", "kind": "infantry", "label": "British XIII Corps"},
            {"id": "a-pol", "side": "a", "kind": "infantry", "label": "Polish II Corps"},
            {"id": "a-pol-cav", "side": "a", "kind": "group", "label": "12th Podolian Cavalry patrol"},
            {"id": "g-15pz", "side": "g", "kind": "infantry", "label": "15th Panzergrenadier Div"},
            {"id": "g-cassino", "side": "g", "kind": "infantry", "label": "Cassino garrison"},
            {"id": "g-1para", "side": "g", "kind": "infantry", "label": "1st Parachute Division"},
            {"id": "g-593", "side": "g", "kind": "infantry", "label": "Garrison, Point 593"},
            {"id": "g-valley", "side": "g", "kind": "infantry", "label": "Liri valley defenders"},
            {"id": "g-hitler", "side": "g", "kind": "infantry", "label": "Hitler Line"},
        ],
        terrain=[
            {"id": "rapido", "kind": "river", "label": "Rapido", "line": FIUME_RAPIDO},
            {"id": "gari", "kind": "river", "label": "Gari", "line": GARI},
            {"id": "monastery-hill", "kind": "hill", "label": "Monastery Hill",
             "area": ellipse(P(-250, 250), 800, 500, rotate=-30)},
            {"id": "castellone", "kind": "hill", "label": "Monte Castellone",
             "area": ellipse(P(-1400, 3400), 700, 500)},
            {"id": "trocchio", "kind": "hill", "label": "Monte Trocchio",
             "area": ellipse(P(4400, -2800), 600, 400)},
            {"id": "cassino", "kind": "town", "label": "Cassino", "at": P(1400, 260)},
            {"id": "abbey", "kind": "building", "label": "Abbey", "at": P(0, 0)},
            {"id": "albaneta", "kind": "farm", "label": "Albaneta Farm", "at": P(-800, 450)},
            {"id": "angelo", "kind": "village", "label": "Sant'Angelo", "at": P(1560, -4940)},
            {"id": "piumarola", "kind": "village", "label": "Piumarola", "at": P(-3815, -2470)},
            {"id": "route6", "kind": "road", "label": "Route 6", "conjectural": True,
             "line": [P(1400, 200), P(700, -750), P(-500, -1100), P(-2000, -1300), P(-3800, -1450)]},
            {"id": "cavendish", "kind": "road", "label": "Cavendish Road", "conjectural": True,
             "line": [P(435, 4150), P(-300, 3500), P(-700, 2500), P(-850, 1400), P(-800, 450)]},
        ],
    )
