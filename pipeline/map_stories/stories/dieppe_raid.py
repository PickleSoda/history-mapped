"""Dieppe Raid (Operation Jubilee), 19 August 1942 — map story builder.

Anchors: Dieppe P625 [1.0833, 49.9333] and places: Dieppe 1.0791/49.9246, Puys 1.1166/49.9366, Pourville 1.0305/49.9162,
Berneval-le-Grand 1.1888/49.9573, Varengeville 1.0022/49.9046; rivers Scie and Arques from OSM geometry. Beach, battery, bridge,
radar and cliff positions are placed from the mainstream reconstruction and marked conjectural.
Orientation: the sea lies north; every landing faces south (180), the German defenders face north (0). The Scie reaches the sea at
Pourville; the Saskatchewans landed WEST of it and had to cross the bridge eastward. Red/White Beaches lie in front of Dieppe town,
Blue (Puys) 2.4 km east, Yellow (Berneval) about 9 km east, Green (Pourville) 4 km west, Orange (Vasterival, Hess battery near Blancmesnil-Sainte-Marguerite) 7-8 km west.
Source: Wikipedia, Dieppe Raid (Initial landings, beach sections, Red and White Beaches, Casualties).
"""
from pipeline.map_stories.geo import arc, mid, offset
from pipeline.map_stories.layout import Story, ent

SCIE = [[1.11477, 49.78664], [1.10669, 49.79672], [1.10621, 49.80191], [1.10264, 49.80461], [1.09831, 49.81154], [1.09907, 49.81419], [1.09694, 49.81646], [1.09468, 49.81632], [1.09115, 49.81868], [1.09221, 49.82175], [1.08476, 49.82725], [1.08384, 49.83152], [1.08025, 49.83464], [1.08133, 49.8364], [1.07825, 49.8379], [1.07838, 49.84213], [1.07109, 49.8519], [1.07274, 49.85491], [1.06854, 49.86079], [1.06986, 49.86944], [1.06455, 49.87425], [1.06159, 49.88525], [1.05485, 49.89324], [1.05485, 49.89616], [1.05711, 49.89814], [1.0535, 49.90054], [1.05354, 49.90256], [1.05083, 49.90364], [1.04994, 49.90592], [1.04341, 49.90804], [1.04188, 49.91339], [1.03788, 49.9142], [1.03173, 49.91803]]
ARQUES = [[1.13076, 49.89001], [1.12939, 49.89076], [1.13051, 49.89169], [1.13061, 49.89242], [1.12947, 49.89327], [1.12899, 49.89428], [1.12809, 49.89442], [1.12618, 49.89391], [1.12415, 49.89531], [1.12472, 49.89638], [1.12335, 49.8967], [1.12183, 49.89631], [1.12117, 49.89653], [1.12147, 49.89702], [1.12367, 49.89803], [1.12609, 49.89813], [1.12648, 49.89839], [1.1266, 49.89903], [1.1256, 49.89975], [1.12457, 49.90181], [1.12154, 49.9032], [1.11924, 49.90339], [1.1176, 49.903], [1.11749, 49.90466], [1.11467, 49.9058], [1.11166, 49.90632], [1.10897, 49.90613], [1.1071, 49.90702], [1.10437, 49.91077], [1.09507, 49.91487], [1.09689, 49.91687], [1.09497, 49.91913], [1.09038, 49.92257], [1.08912, 49.9227], [1.0882, 49.92242]]

DIEPPE = [1.0791, 49.9246]
PUYS = [1.1166, 49.9366]
POURVILLE = [1.0305, 49.9162]
BERNEVAL = [1.1888, 49.9573]
VARENGEVILLE = [1.0022, 49.9046]

# conjectural beach / site positions (lon, lat)
RED = [1.0845, 49.9292]
WHITE = [1.0715, 49.9285]
BLUE = [1.1166, 49.9392]
GREEN_E = [1.0295, 49.9190]
GREEN_W = [1.0235, 49.9188]
BRIDGE = [1.0326, 49.9172]
ORANGE = [0.9728, 49.9192]
HESS = [0.9740, 49.9118]
YELLOW1 = [1.1830, 49.9690]
YELLOW2 = [1.1735, 49.9685]
GOEBBELS = [1.1810, 49.9625]
HIND = [1.0450, 49.9170]
RADAR = [1.0410, 49.9182]

ALL = ["fleet", "cdo3", "young", "cdo4", "ssr", "camerons", "rr-puys", "essex", "rhli", "tanks", "fmr", "rm", "german-convoy", "dieppe-garrison", "puys-defenders", "pourville-defenders", "hess-battery", "goebbels-battery", "hindenburg"]


def focus(st, keep):
    """Frame only the units the step is about."""
    for uid in ALL:
        try:
            st.pl(uid)
        except Exception:
            continue
        st.put(uid, frame=uid in keep)


def build() -> dict:
    st = Story()

    # 1 -- approach
    st.step("approach", "The armada crosses the Channel", "Night of 18-19 August",
            """Some 237 ships and landing craft, eight destroyers among them, carried about 10,500 men from the south coast of England
            towards the French coast. The plan was to hit both flanks first, with commandos and Canadian battalions silencing the
            batteries at Varengeville, Pourville, Puys and Berneval, and then to send more Canadian battalions and Churchill tanks
            straight at the beaches of Dieppe itself. Heavy ships were refused, so naval gunfire would come only from small Hunt-class
            destroyers. The sea lies to the north of the town, and all the attackers approach from that side.""")
    st.put("fleet", start=[1.0, 50.02], at=[1.07, 49.948], facing=180, label="Raiding fleet", move="sail", state="ready")
    st.side_move("allied", "sail", [[0.95, 50.05], [1.0, 50.02]], label="From the south coast of England", conjectural=True)
    st.put("dieppe-garrison", at=[1.0791, 49.9265], facing=0, width=700, depth=50, state="ready", conjectural=True)
    st.put("puys-defenders", at=[1.1150, 49.9372], facing=0, width=250, depth=30, state="ready", conjectural=True)
    st.put("pourville-defenders", at=[1.0318, 49.9168], facing=0, width=200, depth=30, state="ready", conjectural=True)

    # 2 -- convoy clash
    st.step("convoy", "A chance meeting at sea", "03:48",
            """Shortly before four in the morning, the craft heading for Puys and Berneval blundered into a small German coastal convoy
            and its escorts. A sharp exchange of fire scattered No. 3 Commando's landing craft, disabled the escorting steam gunboat and
            left the sector alerted. The destroyers Brocklesby and Slazak saw the firing but took it for shore batteries and did not
            intervene. The loss of surprise on the eastern flank would soon count against the Canadians at Puys.""")
    st.put("cdo3", at=[1.150, 50.005], facing=100, width=200, depth=40, state="ready", frame=True)
    st.put("german-convoy", start=[1.17, 49.985], at=[1.135, 49.962], move="advance", facing=270, width=150, depth=30, state="engaged", conjectural=True)
    st.put("cdo3", state="engaged")
    st.note([1.152, 49.9905], "Convoy engaged, 03:48; craft dispersed", "clash")
    st.put("rr-puys", at=[1.105, 49.985], facing=170, width=250, depth=40, state="ready", conjectural=True)

    # 3 -- Orange
    focus(st, ["cdo3","german-convoy","rr-puys"])

    st.step("orange-landing", "Orange Beach: No. 4 Commando lands", "04:50",
            """On the western flank Lord Lovat's No. 4 Commando, with 50 U.S. Rangers attached, landed at 04:50 below the cliffs near
            Varengeville. The target was the Hess battery of six 150 mm guns at Blancmesnil-Sainte-Marguerite. Landing in force on
            the right flank of the raid, the commandos climbed the steep slope towards the guns. Orange Beach and
            Green Beach were struck at nearly the same moment.""")
    st.put("cdo4", at=[0.9722, 49.9240], facing=180, width=180, depth=30, state="ready", frame=True, conjectural=True)
    st.put("cdo4", at=ORANGE, move="landing", facing=180, conjectural=True)
    st.put("hess-battery", at=HESS, facing=0, width=120, depth=40, state="ready", conjectural=True)

    # 4 -- Orange success
    focus(st, ["cdo4","hess-battery"])

    st.step("orange-success", "Orange Beach: the battery falls", "Morning, withdrawal 07:30",
            """No. 4 Commando attacked up the slope and neutralised the six-gun Hess battery, the one clear success of the entire
            operation. At 07:30, as planned, the commando withdrew to its boats, and most of the unit returned to England. The
            action was later treated as a model for amphibious commando assaults within larger landings. Lord Lovat received the DSO and
            Captain Patrick Porteous the Victoria Cross.""")
    st.put("cdo4", at=[0.9742, 49.9138], move="attack", facing=180, state="engaged", width=160, depth=40, conjectural=True)
    st.put("hess-battery", state="destroyed")
    st.note(HESS, "Hess battery neutralised", "capture", conjectural=True)
    st.put("hess-battery", state="destroyed")

    # 5 -- Yellow
    focus(st, ["cdo4","hess-battery"])

    st.step("yellow", "Yellow Beach: a handful reach the battery", "Dawn",
            """Scattered by the encounter with the convoy, only a few of No. 3 Commando's craft reached the shore at Berneval. Those that
            landed on Yellow I were beaten back and, unable to retreat or join the main force, had to surrender. Just 18 men under Major
            Peter Young got ashore on Yellow II. They worked up through Berneval and sniped at the Goebbels battery, three 170 mm and
            four 105 mm guns, so effectively that its gunners fired wildly, and no sinking of a ship off Dieppe is traced to it. Forced to
            withdraw by superior numbers, they left aboard ML 346.""")
    st.put("german-convoy", state="hidden")
    st.put("rr-puys", at=[1.115, 49.975], facing=170, move="advance", conjectural=True)
    st.put("cdo3", at=YELLOW1, facing=180, width=120, depth=30, move="landing", state="wavering", label="No. 3 Cdo, Yellow I", conjectural=True)
    st.put("young", at=[1.1735, 49.9755], facing=180, width=40, depth=15, state="ready", frame=True, conjectural=True)
    st.put("goebbels-battery", at=GOEBBELS, facing=0, width=150, depth=40, state="ready", conjectural=True)
    st.put("young", at=[1.1818, 49.9603], facing=0, state="engaged", move="attack", via=[YELLOW2, [1.1855, 49.9580]])
    st.put("goebbels-battery", state="engaged")
    st.note(GOEBBELS, "Young's 18 men snipe at the guns", "clash", conjectural=True)

    # 6 -- Green landing
    focus(st, ["cdo3","young","goebbels-battery"])

    st.step("green-landing", "Green Beach: the Saskatchewans land in the wrong place", "04:52",
            """The South Saskatchewan Regiment came ashore at Pourville unseen at 04:52 and left the craft before the Germans opened
            fire. But some craft had drifted, and most of the battalion landed west of the River Scie, not east of it. Its objective was
            the high ground east of the village, with the Hindenburg battery, so the men now had to pass through Pourville and over
            the one bridge. The Queen's Own Cameron Highlanders of Canada landed beside them. Their cost would be paid at that bridge.""")
    st.put("ssr", at=[1.0265, 49.9235], facing=180, width=220, depth=30, state="ready", frame=True, conjectural=True)
    st.put("ssr", at=GREEN_W, move="landing", conjectural=True)
    st.put("camerons", at=[1.0260, 49.9240], facing=180, width=200, depth=30, state="ready", conjectural=True)
    st.put("camerons", at=GREEN_E, move="landing", conjectural=True)
    st.put("pourville-defenders", at=[1.0328, 49.9175], facing=0, width=160, depth=30, conjectural=True)

    # 7 -- Green bridge
    focus(st, ["ssr","camerons","pourville-defenders"])

    st.step("green-bridge", "Green Beach: the bridge at Pourville", "Early morning",
            """The Germans had set machine guns and anti-tank guns on the bridge before the Saskatchewans could reach it. The dead and
            wounded lay across the span. Lieutenant Colonel Charles Merritt repeatedly crossed in the open to show it could be done
            and the assault went on; he later won the Victoria Cross. Even so, neither battalion reached the heights. The Camerons got
            further inland than any other force that day, then German reinforcements drove them back. Meanwhile RAF radar specialist
            Jack Nissenthall could not break into the radar station east of the village, but crawled to its rear and cut its
            telephone wires.""")
    st.put("ssr", at=[1.0310, 49.9175], move="advance", state="engaged", facing=90, width=150, depth=30)
    st.put("pourville-defenders", state="engaged")
    st.put("camerons", at=[1.0415, 49.9058], move="attack", facing=180, width=160, depth=30, state="engaged", frame=True, conjectural=True)
    st.put("hindenburg", at=HIND, facing=0, width=80, depth=30, state="ready", conjectural=True)
    st.note(BRIDGE, "Merritt crosses the bridge again and again", "event", conjectural=True)
    st.note(RADAR, "Radar station: wires cut", "event", conjectural=True)

    # 8 -- Blue
    focus(st, ["ssr","camerons","pourville-defenders","hindenburg"])

    st.step("blue", "Blue Beach: the Royal Regiment pinned at Puys", "After the first landings",
            """The Royal Regiment of Canada, with three platoons of the Black Watch and an artillery detachment, was due to storm Puys.
            It landed 20 minutes late, after the smoke had lifted, with surprise and darkness gone and the garrison at its posts. Men
            reaching the shingle were stopped at the seawall, and a bunker swept the line of the wall. Of 556 men in the regiment,
            about 200 were killed and 264 taken prisoner. The regiment never got off the beach to the guns it had been sent to
            silence.""")
    st.put("rr-puys", at=[1.1166, 49.9395], facing=180, width=200, depth=25, move="landing", state="engaged", frame=True)
    st.put("puys-defenders", state="engaged")
    st.note([1.1170, 49.9385], "Pinned at the seawall", "clash")

    # 9 -- Red and White
    focus(st, ["rr-puys","puys-defenders"])

    st.step("red-white", "Red and White Beaches: the frontal assault", "Morning",
            """About half an hour after the first landings, the Essex Scottish and the Royal Hamilton Light Infantry went in at Dieppe's
            main beaches without their armour, because the Churchill tanks of the 14th Army Tank Regiment arrived late. Machine guns in
            emplacements dug into the overlooking cliffs pinned the infantry at the seawall. Of 29 tanks that tried to land, two sank, 12 bogged in the
            shingle and 15 crossed the wall, only to meet tank obstacles that kept them out of the town. They fought on the beach
            as cover for the retreating infantry, and no tank returned to England.""")
    st.put("essex", start=[1.0850, 49.9420], at=RED, facing=180, width=260, depth=25, move="landing", state="engaged", frame=True, conjectural=True)
    st.put("rhli", start=[1.0720, 49.9420], at=WHITE, facing=180, width=260, depth=25, move="landing", state="engaged", conjectural=True)
    st.put("dieppe-garrison", state="engaged")
    st.put("tanks", start=[1.0780, 49.9420], at=[1.0780, 49.9300], facing=180, width=180, depth=25, move="landing", state="engaged", conjectural=True)
    st.put("fleet", at=[1.08, 49.950], facing=180, move="advance")

    # 10 -- reserves
    focus(st, ["essex","rhli","tanks","dieppe-garrison","fleet"])

    st.step("reserves", "The reserves are thrown in", "From 07:00",
            """Lacking a view of the beaches through the smoke, Major General Roberts committed his reserves. At 07:00 the Fusiliers
            Mont-Royal under Lieutenant Colonel Ménard went in on 26 landing craft and were shot to pieces; a few men reached the town
            and were pinned under the cliffs. Roberts then sent the Royal Marines, who had to change into landing craft from their
            gunboats and were mauled on the way in. Lieutenant Colonel Phillipps stood on his stern to wave the rest back before he was
            killed. Those who landed were killed or captured.""")
    st.put("fmr", at=[1.080, 49.9440], facing=180, width=220, depth=25, state="ready", frame=True, conjectural=True)
    st.put("fmr", at=[1.0805, 49.9288], move="landing", state="engaged")
    st.put("rm", at=[1.078, 49.940], facing=180, width=200, depth=25, state="ready", conjectural=True)
    st.put("rm", at=[1.0795, 49.9275], move="landing", state="engaged")
    st.note(mid([1.0805, 49.9285], [1.0795, 49.9275]), "Phillipps signals the rest to turn back", "death", conjectural=True)

    # 11 -- withdrawal
    focus(st, ["fmr","rm","essex","rhli","tanks","dieppe-garrison"])

    st.step("withdrawal", "Withdrawal from the main beaches", "09:40 - 14:00",
            """Under heavy fire, the evacuation from the main landing beaches began at 09:40 and was finished by 14:00. At Pourville
            only 341 men of the two Canadian battalions could embark; the rest were left to surrender. Of the nearly
            5,000 Canadians, 3,367 were killed, wounded or captured, a casualty rate of 68 per cent, and more than 900 of them died.
            The 1,000 British commandos lost 247 men. The Germans had 591 casualties.""")
    st.put("essex", state="destroyed")
    st.put("rhli", state="destroyed")
    st.put("tanks", state="destroyed")
    st.put("rr-puys", state="destroyed")
    st.put("fmr", state="destroyed")
    st.put("rm", state="destroyed")
    st.put("ssr", at=[1.0272, 49.9190], move="retreat", state="wavering", facing=0, width=100, depth=25, frame=True)
    st.put("camerons", at=[1.0290, 49.9192], move="retreat", state="wavering", facing=0, width=100, depth=25, conjectural=True)
    st.put("fleet", at=[1.06, 49.990], move="sail", facing=0, frame=False)
    st.put("pourville-defenders", state="ready")
    st.put("cdo4", state="hidden")
    st.note([1.0793, 49.9300], "Evacuation 09:40 to 14:00", "event")

    focus(st, ["essex","rhli","tanks","fmr","rm","ssr","camerons","dieppe-garrison"])

    sides = [
        {"id": "allied", "name": "Allied raiding force", "color": "#1d4ed8",
         "polity": {"name": "Canada", "wikidata": "Q16"},
         "contingents": [{"id": "uk", "name": "United Kingdom", "wikidata": "Q145"}],
         "commanders": [
             {"name": "Louis Mountbatten", "wikidata": "Q157068", "role": "Chief of Combined Operations"},
             {"name": "John Roberts", "wikidata": "Q73992", "role": "commander, 2nd Canadian Division"},
             {"name": "Lord Lovat", "wikidata": "Q336357", "role": "No. 4 Commando"},
             {"name": "Trafford Leigh-Mallory", "wikidata": "Q503384", "role": "air commander"},
             {"name": "John Hughes-Hallett", "wikidata": "Q6240275", "role": "naval force commander"}],
         "strength": "c. 10,500 men, 237 ships and landing craft", "losses": "3,367 of nearly 5,000 Canadians killed, wounded or captured; 247 British commandos lost"},
        {"id": "german", "name": "German defenders", "color": "#52525b",
         "polity": {"name": "Nazi Germany", "wikidata": "Q7318"},
         "commanders": [
             {"name": "Gerd von Rundstedt", "wikidata": "Q70527", "role": "Supreme Commander West"},
             {"name": "Konrad Haase", "wikidata": "Q3198745", "role": "302nd Static Division"}],
         "strength": "Garrison of c. 1,500 from the 302nd Static Division (some 6,000 in the area by another count), plus Luftwaffe and Kriegsmarine", "losses": "591 casualties"},
    ]
    units = [
        {"id": "fleet", "side": "allied", "kind": "expedition", "label": "Raiding fleet and destroyers", "strength": "237 ships and craft"},
        {"id": "cdo3", "side": "allied", "kind": "light_infantry", "label": "No. 3 Commando"},
        {"id": "young", "side": "allied", "kind": "light_infantry", "label": "Major Young's party", "strength": "18 men", "strength_n": 18},
        {"id": "cdo4", "side": "allied", "kind": "light_infantry", "label": "No. 4 Commando", "strength": "with 50 U.S. Rangers"},
        {"id": "ssr", "side": "allied", "kind": "infantry", "label": "South Saskatchewan Regt"},
        {"id": "camerons", "side": "allied", "kind": "infantry", "label": "Cameron Highlanders of Canada"},
        {"id": "rr-puys", "side": "allied", "kind": "infantry", "label": "Royal Regiment of Canada", "strength": "556 men", "strength_n": 556},
        {"id": "essex", "side": "allied", "kind": "infantry", "label": "Essex Scottish"},
        {"id": "rhli", "side": "allied", "kind": "infantry", "label": "Royal Hamilton Light Inf."},
        {"id": "tanks", "side": "allied", "kind": "heavy_cavalry", "label": "14th Army Tank Regt", "strength": "29 Churchills sent in", "strength_n": 29},
        {"id": "fmr", "side": "allied", "kind": "infantry", "label": "Fusiliers Mont-Royal"},
        {"id": "rm", "side": "allied", "kind": "light_infantry", "label": "Royal Marines"},
        {"id": "german-convoy", "side": "german", "kind": "group", "label": "German coastal convoy"},
        {"id": "dieppe-garrison", "side": "german", "kind": "infantry", "label": "Dieppe garrison"},
        {"id": "puys-defenders", "side": "german", "kind": "infantry", "label": "Puys defenders"},
        {"id": "pourville-defenders", "side": "german", "kind": "infantry", "label": "Pourville defenders"},
        {"id": "hess-battery", "side": "german", "kind": "artillery", "label": "Hess battery", "strength": "six 150 mm guns"},
        {"id": "goebbels-battery", "side": "german", "kind": "artillery", "label": "Goebbels battery", "strength": "three 170 mm, four 105 mm guns"},
        {"id": "hindenburg", "side": "german", "kind": "artillery", "label": "Hindenburg battery"},
    ]
    terrain = [
        {"id": "scie", "kind": "river", "label": "River Scie", "line": SCIE},
        {"id": "arques", "kind": "river", "label": "River Arques", "line": ARQUES},
        {"id": "dieppe", "kind": "city", "label": "Dieppe", "at": list(DIEPPE)},
        {"id": "puys", "kind": "village", "label": "Puys", "at": list(PUYS)},
        {"id": "pourville", "kind": "village", "label": "Pourville", "at": list(POURVILLE)},
        {"id": "berneval", "kind": "village", "label": "Berneval", "at": list(BERNEVAL)},
        {"id": "varengeville", "kind": "village", "label": "Varengeville", "at": list(VARENGEVILLE)},
        {"id": "bridge", "kind": "bridge", "label": "Pourville bridge", "at": list(BRIDGE), "conjectural": True},
        {"id": "seawall", "kind": "wall", "label": "Dieppe seawall",
         "line": [[1.0660, 49.9283], [1.0780, 49.9288], [1.0900, 49.9297]], "conjectural": True},
        {"id": "pourville-heights", "kind": "hill", "label": "Heights east of Pourville",
         "area": [[1.0400, 49.9140], [1.0520, 49.9145], [1.0570, 49.9175], [1.0490, 49.9198], [1.0410, 49.9192]], "conjectural": True},
    ]
    return st.doc(
        slug="dieppe-raid", kind="battle", entity={"name": "Dieppe Raid", "wikidata": "Q270517"},
        title="Dieppe Raid", date_label="19 August 1942", year=1942,
        intro="""On 19 August 1942 a force of about 10,500 men, among them nearly 5,000 Canadians of the 2nd Canadian Division, with British commandos, a few U.S. Rangers
        and small Free French, Polish and Czechoslovak contingents, struck the German-held Channel port of Dieppe in Operation Jubilee. The plan
        was to hold the port for a short time, destroy its defences and installations, gather intelligence and test amphibious methods. Flank
        landings at Varengeville, Pourville, Puys and Berneval were to silence batteries while the main body landed on the seafront in front of
        the town, with tanks. Only the Varengeville landing succeeded. The frontal attack, made without prior heavy bombing or battleship
        fire, was pinned at the seawall by defenders of the 302nd Static Division, and the survivors were evacuated by 14:00 at heavy cost.""",
        outcome="German victory: the main landings failed with heavy Canadian losses, though No. 4 Commando neutralised the Hess battery.",
        uncertainty="""Positions of beaches, batteries, the bridge, radar station and the heights are approximate, following the
        mainstream reconstruction and modern maps rather than survey. Unit frontages are schematic. The timing of the main assault
        is inconsistent: it is dated to between 03:30 and 03:40, yet also to 30 minutes after the initial landings, which began at 04:50;
        the main assault is reconstructed as starting about half an hour after 04:50.
        The Essex Scottish and the Royal Hamilton Light Infantry made the main frontal assault on Red and White Beaches; putting the
        Essex Scottish on Red and the Royal Hamilton Light Infantry on White is the conventional assignment, a reconstruction.
        Casualty figures differ, none with a named source: one tally gives 907 Canadians killed, 2,460 wounded and 1,946 captured and
        311 Germans killed, another 3,367 Canadians killed, wounded or taken prisoner, 1,874 prisoners and 322 German dead. German
        strength is given both as a 1,500-strong garrison from the 302nd Static Infantry Division and as some 6,000 men serving in the
        302nd Division, which held the Dieppe area.""",
        sources=[{"title": "Dieppe Raid — Wikipedia", "url": "https://en.wikipedia.org/wiki/Dieppe_Raid", "kind": "web"}],
        sides=sides, units=units, terrain=terrain, schema=3,
    )
