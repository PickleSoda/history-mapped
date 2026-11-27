"""Battle of Antietam, 17 September 1862 - map story builder.

Anchors: Dunker Church (OSM building, -77.74680, 39.47537) is the origin; Sharpsburg, Burnside Bridge,
Pry House, Piper Farm, Bloody Lane, East Woods, West Woods and Boteler's Ford from `places`; Antietam Creek
line from OSM. Cornfield, North Woods, Hagerstown Pike, Sunken Road line, middle bridge and Snavely's Ford
are placed from the narrative and the usual reconstruction (conjectural).
Orientation: Union east of the creek; Confederate line west of it along the Sharpsburg ridge, Jackson on the
left (north, facing north/east), Longstreet right (south, facing east). Hooker attacks south down the pike
(facing 180); Burnside attacks west across the bridge (facing 270). Sunken Road defenders face north-east.
Sources: Wikipedia "Battle of Antietam" (sections Disposition, Battle, Aftermath).
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, facing_off, local_frame

ANCHOR = (-77.7468, 39.47537)
P = local_frame(ANCHOR)

CREEK = [[-77.72014, 39.4813], [-77.71576, 39.47806], [-77.7254, 39.47632], [-77.72276, 39.47187],
         [-77.73319, 39.45306], [-77.72787, 39.44861], [-77.731, 39.44732], [-77.728, 39.44168],
         [-77.74135, 39.43782], [-77.73062, 39.43722], [-77.73509, 39.42614], [-77.73162, 39.42198],
         [-77.73547, 39.41659], [-77.74749, 39.4169]]
PIKE = [P(-130, -1900), P(0, 0), P(-60, 1000), P(-180, 2500)]
LANE = [P(250, -330), P(620, -480), P(1000, -700)]


def build() -> dict:
    st = Story()

    # ---- 1 evening 16 Sep
    st.step("eve", "The armies face each other", "16 September, evening", """
        Lee has drawn his army up behind Antietam Creek on the low ridge east of Sharpsburg, with the Potomac at
        his back and only Boteler's Ford for retreat. Jackson holds the left around the West Woods and the
        turnpike, Longstreet's wing the ridge to the south, and D. H. Hill's men lie in a worn farm lane. McClellan,
        who has delayed a day, masses more than twice as many men east of the creek. That evening Hooker's I Corps
        crosses at the upper end and skirmishes with Hood near the East Woods, telling Lee where the blow will fall.""")
    st.put("c-jackson", at=P(-100, 800), facing=0, width=700, depth=45, state="ready", strength_n=7700)
    st.put("c-hood", at=P(-300, 250), facing=0, width=350, depth=40, state="ready", strength_n=2300)
    st.put("c-lee-arty", at=P(60, 60), facing=0, width=200, depth=25, state="ready")
    st.put("c-stuart", at=P(-750, 700), facing=0, width=180, depth=20, state="ready", conjectural=True)
    st.put("c-dh-hill", at=P(620, -480), facing=20, width=450, depth=25, state="ready", strength_n=2500)
    st.put("c-jones", at=P(300, -2000), facing=90, width=500, depth=40, state="ready", strength_n=3000, conjectural=True)
    st.put("c-walker", at=P(800, -2250), facing=90, width=400, depth=40, state="ready", conjectural=True)
    st.put("c-toombs", at=P(1000, -2780), facing=90, width=180, depth=20, state="ready", strength_n=400)
    st.put("u-i-corps", at=P(250, 2050), facing=180, width=700, depth=50, state="ready", strength_n=8600)
    st.put("u-arty-north", at=P(500, 2450), facing=180, width=300, depth=20, state="ready")
    st.put("u-xii", at=P(1500, 2700), facing=180, width=500, depth=60, state="ready", strength_n=7200, frame=False)
    st.put("u-sedgwick", at=P(2600, 1700), facing=270, width=400, depth=60, state="ready", strength_n=5400, frame=False)
    st.put("u-french", at=P(2500, 600), facing=270, width=400, depth=60, state="ready", strength_n=5700, frame=False)
    st.put("u-richardson", at=P(2700, -300), facing=270, width=350, depth=60, state="ready", strength_n=4000, frame=False)
    st.put("u-reserve", at=P(2700, -900), facing=270, width=600, depth=70, state="ready", frame=False, conjectural=True)
    st.put("u-crook", at=P(1850, -2400), facing=270, width=250, depth=40, state="ready", frame=False)
    st.put("u-sturgis", at=P(1900, -2850), facing=270, width=300, depth=40, state="ready", frame=False)
    st.put("u-rodman", at=P(2400, -3300), facing=270, width=300, depth=40, state="ready", frame=False)

    # ---- 2 dawn
    st.step("dawn", "Hooker strikes down the turnpike", "c. 5:30", """
        At first light Hooker's I Corps, about 8,600 strong, moves south astride the Hagerstown Turnpike toward the
        plateau of the Dunker Church. Jackson's 7,700 men stand from the West Woods across the pike to the southern
        edge of Miller's Cornfield. Jeb Stuart's horse artillery and Stephen Lee's guns by the church open on the
        advancing lines while Union batteries behind the North Woods and long-range Parrott rifles across the creek
        answer, so the duel is already deadly before the infantry close.""")
    for u in ("c-toombs", "c-jones", "u-crook", "u-sturgis", "u-rodman"):
        st.put(u, frame=False)
    st.put("u-i-corps", at=P(130, 1450), facing=180, move="advance", state="engaged")
    st.put("c-jackson", state="engaged")
    st.fire("u-arty-north", P(100, 1000), "shell")
    st.fire("c-lee-arty", P(130, 1300), "artillery")
    st.fire("c-stuart", P(130, 1300))

    # ---- 3 cornfield
    st.step("cornfield", "The Cornfield changes hands", "c. 6:00-7:30", """
        Hooker's divisions enter the corn and meet volleys at close range. Union batteries fire canister over the
        heads of their own men; the Louisiana Tigers charge and lose 323 of 500 men. Gibbon's Iron Brigade fights
        along the turnpike and breaks Starke's brigade, and Jackson's line nearly gives way. About 7:00 Hood's
        2,300 men counterattack from the West Woods with help from D. H. Hill's brigades and Early, and drive the
        I Corps back through the field, which changes hands many times.""")
    st.put("c-hood", at=P(0, 1050), facing=0, move="attack", state="engaged")
    st.put("u-i-corps", at=P(120, 1620), facing=180, move="retreat", state="wavering")
    st.note(P(100, 1180), "The Cornfield: 15 changes of hands", "clash")

    # ---- 4 XII corps
    st.step("xii", "Mansfield's XII Corps and Greene", "c. 7:30-9:00", """
        Mansfield's 7,200 men, half of them raw recruits, march into the East Woods in a dense column and are
        shelled; Mansfield is mortally wounded. Hooker is shot through the foot and Meade takes the I Corps. Yet
        George Greene's division breaks through McRae's brigade, throws Hood back into the West Woods and reaches
        the Dunker Church, driving Stephen Lee's guns off. Roughly 2,500 men of I Corps are casualties by now.""")
    st.put("u-xii", at=P(220, 1480), facing=180, move="advance", state="engaged", frame=True)
    st.put("u-greene", at=P(180, 250), start=P(450, 900), facing=225, move="charge", state="engaged", width=350, depth=45)
    st.put("c-hood", at=P(-350, 350), facing=90, move="retreat", state="wavering")
    st.put("c-lee-arty", at=P(-300, -600), facing=0, move="retreat", state="wavering")
    st.put("u-i-corps", at=P(150, 1750), state="wavering")

    # ---- 5 sedgwick
    st.step("west-woods", "Sedgwick's division is flanked", "c. 9:00-9:30", """
        Sumner leads Sedgwick's 5,400 men across the creek and into the West Woods in three close lines, only
        50 to 70 yards apart. French's division has lost touch and gone elsewhere. Confederate guns open, then
        Early's brigade, Walker's division and McLaws's division strike from three sides. In less than half an hour
        the Union lines are rolled up and driven out with over 2,200 casualties, Sedgwick among them wounded.""")
    st.put("u-sedgwick", at=P(-250, 480), facing=270, move="advance", state="engaged", width=350, depth=130, frame=True)
    st.put("c-walker", at=P(-50, -150), facing=315, move="attack", state="engaged", width=350)
    st.put("c-mclaws", at=P(-700, 80), start=P(-1700, -400), facing=45, move="attack", state="engaged", width=350, depth=40, conjectural=True)
    st.put("c-jackson", at=P(-300, 1000), facing=90, move="flank", state="engaged", width=400)
    st.put("u-greene", state="engaged")

    # ---- 6 sunken road
    st.step("sunken", "French and Richardson meet the Sunken Road", "c. 9:30-12:00", """
        Sumner's other divisions reach the centre. D. H. Hill's 2,500 men, less than half of French's number, lie
        in a farm lane worn into a natural trench. French's brigades go in one after another and are cut down; the
        Irish Brigade loses 540. Lee sends in his last reserve, Anderson's 3,400 men, while Richardson's 4,000
        arrive on French's left. Sedgwick's survivors fall back and Union batteries edge forward.""")
    st.put("u-sedgwick", at=P(900, 1000), facing=90, move="retreat", state="routed")
    st.put("c-mclaws", state="ready", at=P(-500, 50), facing=0)
    st.put("c-walker", at=P(-250, 100), facing=0, state="ready")
    st.put("u-french", at=P(1250, 150), facing=225, move="attack", state="engaged", width=500, frame=True)
    st.put("c-dh-hill", state="engaged")
    st.put("c-anderson", at=P(100, -900), start=P(-1200, -1100), facing=20, width=400, depth=35, move="march", state="engaged", strength_n=3400)
    st.put("u-richardson", at=P(1500, -250), facing=215, move="attack", state="engaged", width=420, frame=True)
    st.note(P(650, -520), "Bloody Lane: c. 5,600 casualties by 1:00", "clash")

    # ---- 7 collapse
    st.step("collapse", "The lane is turned", "c. 12:00-13:00", """
        Caldwell's brigade pushes round the Confederate right and Barlow's two New York regiments enfilade the lane.
        In the confusion an order meant for one regiment is taken by the whole Alabama brigade as a retreat, and
        the centre dissolves toward Sharpsburg. Longstreet masses artillery and Hill's small counterattack halts
        Richardson, who is mortally wounded. A gap now lies open, but McClellan and Sumner hold back the
        fresh VI Corps and the V Corps, and the chance to cut Lee in two is lost.""")
    st.put("c-dh-hill", at=P(150, -1300), facing=200, move="retreat", state="routed")
    st.put("c-anderson", at=P(-100, -1500), facing=200, move="retreat", state="wavering")
    st.put("u-richardson", at=P(600, -400), facing=215, move="pursuit", state="engaged")
    st.put("u-french", at=P(900, 100), state="engaged")
    st.put("u-reserve", at=P(1900, -1000), facing=270, move="march", state="ready", frame=True)

    # ---- 8 bridge
    st.step("bridge", "Burnside's Bridge", "10:00-13:00", """
        In the south Burnside's IX Corps, 12,500 men and 50 guns, has orders only at 10:00. Toombs holds the
        stone bridge on a steep west-bank bluff with about 400 men and two batteries. Crook's brigade strikes
        the creek too far upstream, and the 11th Connecticut loses a third of its men at the bridge. The second
        attempt fails at noon. Ferrero's brigade finally storms across at 12:30, while Rodman's division works
        down toward Snavely's Ford to turn the flank.""")
    for u in ("u-i-corps", "u-xii", "u-greene", "u-sedgwick", "u-french", "u-richardson", "u-reserve", "c-hood",
              "c-jackson", "c-lee-arty", "c-stuart", "c-mclaws", "c-walker", "c-dh-hill", "c-anderson"):
        st.put(u, frame=False)
    st.put("u-crook", at=P(1550, -2350), facing=270, move="attack", state="engaged", frame=True)
    st.put("u-sturgis", at=P(1700, -2800), facing=270, move="attack", state="engaged", frame=True)
    st.put("c-toombs", state="engaged", frame=True)
    st.put("u-rodman", at=P(1500, -4800), facing=270, move="flank", state="ready", frame=True, conjectural=True)

    # ---- 9 bridge taken
    st.step("crossed", "The bridge falls, and the pause", "c. 13:00-15:00", """
        With ammunition low and Rodman's men splashing across on his flank, Toombs withdraws about 1:00 after
        costing the Federals more than 500 casualties for under 160 of his own. Burnside then loses two hours
        because the ammunition has not been brought forward and the bridge is a bottleneck. Lee uses the time to
        mass guns and to wait for A. P. Hill's Light Division, which has marched 17 miles from Harpers Ferry
        and reaches Boteler's Ford about 2:00.""")
    st.put("c-toombs", at=P(750, -2750), facing=90, move="retreat", state="wavering", width=150)
    st.put("u-sturgis", at=P(1150, -2800), facing=270, move="advance", state="ready")
    st.put("u-crook", at=P(1000, -2550), facing=270, move="advance", state="ready")
    st.put("u-rodman", at=P(1100, -3650), facing=270, move="advance", state="ready")
    st.put("c-aphill", at=P(-2600, -5000), facing=45, state="ready", width=300, depth=40, strength_n=3000, frame=True)

    # ---- 10 hill
    st.step("hill", "A. P. Hill's counterattack", "c. 15:00-17:00", """
        At 3:00 Burnside advances with over 8,000 men toward Sharpsburg. Jones's thin division is thrown back
        past Cemetery Hill to within 200 yards of the town, and the streets fill with fugitives. At 3:30 Hill's
        division arrives, and Gregg's brigade hits Rodman's exposed left in the cornfield of the Otto farm. The
        16th Connecticut, three weeks in service, breaks. The IX Corps retires to the west bank of the creek
        and stays there.""")
    st.put("c-jones", at=P(0, -1750), facing=90, move="retreat", state="wavering", width=400, frame=True)
    st.put("u-crook", at=P(500, -2150), facing=290, move="advance", state="engaged")
    st.put("u-rodman", at=P(300, -2750), facing=315, move="advance", state="engaged")
    st.put("c-aphill", at=P(-250, -3150), facing=60, move="attack", state="engaged", width=550)
    st.note(P(-100, -3300), "Hill arrives c. 3:30 pm", "event")

    # ---- 11 night
    st.step("after", "The bloodiest day", "17-19 September", """
        The day ends with about 12,400 Union and 10,300 Confederate casualties; it remains the bloodiest single
        day of American arms. Burnside's men spend the evening guarding the bridge they paid for. McClellan,
        believing Lee stronger than he was, does not renew the attack on the 18th, and that night Lee withdraws
        across Boteler's Ford into Virginia. The Union claims the field, and Lincoln uses the result as a
        platform for the Emancipation Proclamation.""")
    st.put("u-rodman", at=P(1350, -3450), facing=270, move="retreat", state="wavering")
    st.put("u-crook", at=P(1050, -2650), facing=270, state="ready")
    st.put("c-aphill", state="ready")
    st.side_move("c", "retreat", [P(-300, -1600), P(-1700, -3600), P(-2650, -5000)], "Lee withdraws, night of 18th")

    return st.doc(
        slug="battle-of-antietam", kind="battle", schema=2,
        entity={"name": "Battle of Antietam", "wikidata": "Q719252"},
        title="Battle of Antietam", date_label="17 September 1862", year=1862,
        intro="""On 17 September 1862 George McClellan's Army of the Potomac, about 53,600 engaged, attacked Robert E.
            Lee's Army of Northern Virginia, about 30,600 engaged, along Antietam Creek beside Sharpsburg, Maryland.
            Lee had invaded the North and then divided his army; McClellan, who had read his orders, still delayed a day
            and then fought three separate battles: Hooker and the Cornfield in the morning, the Sunken Road at midday,
            and Burnside's Bridge in the afternoon. Lee used interior lines to shift troops to each threat, and the
            arrival of A. P. Hill from Harpers Ferry saved his right. It was the costliest single day of the war.""",
        outcome="Tactical stalemate; strategic Union victory as Lee retreated into Virginia.",
        uncertainty="""Unit positions are reconstructed from the narrative and the known landmarks. The Cornfield, North
            Woods, the turnpike line, the Sunken Road line, the middle bridge and Snavely's Ford are approximate, as are the
            placements of Walker, McLaws, Jones, Anderson and the reserve corps, and brigade-level detail is merged
            into divisions. Strengths are the engaged figures in the sources and a few divisional figures. Timings are
            approximate and the order of the afternoon moves is debated.""",
        sources=[{"title": "Battle of Antietam - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Antietam", "kind": "web"}],
        sides=[
            {"id": "u", "name": "Union", "color": "#1d4ed8", "polity": {"name": "Union (American Civil War)", "wikidata": "Q214102"},
             "commanders": [{"name": "George B. McClellan", "wikidata": "Q310192", "role": "Army of the Potomac"}],
             "strength": "53,632 engaged; 275 guns", "losses": "12,410 (2,108 killed)"},
            {"id": "c", "name": "Confederate", "color": "#b91c1c", "polity": {"name": "Confederate States of America", "wikidata": "Q81931"},
             "commanders": [{"name": "Robert E. Lee", "wikidata": "Q165557", "role": "Army of Northern Virginia"}],
             "strength": "30,646 engaged; 194 guns", "losses": "10,316 (1,546 killed)"},
        ],
        units=[
            {"id": "c-jackson", "side": "c", "kind": "infantry", "label": "Jackson: Lawton, Jones", "strength": "7,700"},
            {"id": "c-hood", "side": "c", "kind": "infantry", "label": "Hood's division", "strength": "2,300"},
            {"id": "c-lee-arty", "side": "c", "kind": "artillery", "label": "S. D. Lee's batteries"},
            {"id": "c-stuart", "side": "c", "kind": "artillery", "label": "Stuart's horse artillery"},
            {"id": "c-dh-hill", "side": "c", "kind": "infantry", "label": "D. H. Hill, Sunken Road", "strength": "2,500"},
            {"id": "c-anderson", "side": "c", "kind": "infantry", "label": "R. H. Anderson", "strength": "3,400"},
            {"id": "c-walker", "side": "c", "kind": "infantry", "label": "Walker's division"},
            {"id": "c-mclaws", "side": "c", "kind": "infantry", "label": "McLaws's division"},
            {"id": "c-jones", "side": "c", "kind": "infantry", "label": "D. R. Jones, Cemetery Hill", "strength": "c. 3,000"},
            {"id": "c-toombs", "side": "c", "kind": "infantry", "label": "Toombs at the bridge", "strength": "c. 400"},
            {"id": "c-aphill", "side": "c", "kind": "infantry", "label": "A. P. Hill's Light Div.", "strength": "c. 3,000"},
            {"id": "u-i-corps", "side": "u", "kind": "infantry", "label": "Hooker's I Corps", "strength": "c. 8,600"},
            {"id": "u-arty-north", "side": "u", "kind": "artillery", "label": "Union guns, North Woods ridge"},
            {"id": "u-xii", "side": "u", "kind": "infantry", "label": "Mansfield's XII Corps", "strength": "7,200"},
            {"id": "u-greene", "side": "u", "kind": "infantry", "label": "Greene's division"},
            {"id": "u-sedgwick", "side": "u", "kind": "infantry", "label": "Sedgwick's division", "strength": "5,400"},
            {"id": "u-french", "side": "u", "kind": "infantry", "label": "French's division", "strength": "5,700"},
            {"id": "u-richardson", "side": "u", "kind": "infantry", "label": "Richardson's division", "strength": "4,000"},
            {"id": "u-reserve", "side": "u", "kind": "infantry", "label": "V and VI Corps (reserve)", "strength": "c. 22,000"},
            {"id": "u-crook", "side": "u", "kind": "infantry", "label": "Crook, Kanawha Division"},
            {"id": "u-sturgis", "side": "u", "kind": "infantry", "label": "Sturgis's division"},
            {"id": "u-rodman", "side": "u", "kind": "infantry", "label": "Rodman's division"},
        ],
        terrain=[
            {"id": "creek", "kind": "river", "label": "Antietam Creek", "line": CREEK},
            {"id": "pike", "kind": "road", "label": "Hagerstown Pike", "line": PIKE, "conjectural": True},
            {"id": "lane", "kind": "road", "label": "Sunken Road", "line": LANE, "conjectural": True},
            {"id": "cornfield", "kind": "field", "label": "Miller's Cornfield", "area": ellipse(P(120, 1150), 190, 120), "conjectural": True},
            {"id": "east-woods", "kind": "woods", "label": "East Woods", "area": ellipse(P(450, 850), 160, 260)},
            {"id": "west-woods", "kind": "woods", "label": "West Woods", "area": ellipse(P(-380, 350), 230, 550)},
            {"id": "north-woods", "kind": "woods", "label": "North Woods", "area": ellipse(P(250, 1950), 300, 150), "conjectural": True},
            {"id": "sharpsburg", "kind": "town", "label": "Sharpsburg", "at": P(-170, -1910)},
            {"id": "dunker", "kind": "building", "label": "Dunker Church", "at": P(0, 0)},
            {"id": "bridge", "kind": "bridge", "label": "Burnside Bridge", "at": P(1290, -2760)},
            {"id": "pry", "kind": "building", "label": "Pry House (McClellan)", "at": P(2816, 68)},
            {"id": "ford", "kind": "label", "label": "Boteler's Ford", "at": P(-2700, -5080)},
            {"id": "snavely", "kind": "label", "label": "Snavely's Ford (approx.)", "at": P(1000, -4900), "conjectural": True},
        ],
    )
