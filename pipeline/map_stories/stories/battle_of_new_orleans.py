"""Battle of New Orleans, 8 January 1815 — map story builder.

Anchors: Rodriguez Canal (places: -89.99272, 29.94390) is the centre of Line Jackson; the battle P625 (-89.99083, 29.9425)
lies a few hundred metres away. Line Jackson runs roughly NNE-SSW (bearing ~32 deg), river end to the SSW, swamp
to the NNE, per the OSM canal remnant. Americans face ESE (122 deg); British attack facing WNW (302 deg) from the
Villere plantation, which lies about 4-5 km downriver to the SE (position conjectural; places cannot find it).
The Mississippi is drawn by the base map and is not hand-drawn; Morgan sits on the right bank downstream of the battery
opposite the line, Thornton lands further downstream (all conjectural, checked against the map). Orientation: British right = swamp side (Gibbs), British left = river side (Keane, Rennie).
Sources: Wikipedia, Battle of New Orleans (Prelude, Commencement, Battle, Aftermath sections).
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, ent, local_frame, when

ANCHOR = (-89.99272, 29.94390)
P = local_frame(ANCHOR)


def Lp(s, d):
    """s metres along Line Jackson toward the swamp (NNE), d metres ahead of it toward the British (ESE)."""
    return P(0.53 * s + 0.848 * d, 0.85 * s - 0.53 * d)


AM, BR = 122, 302
RODRIGUEZ_CANAL = [[-89.9917, 29.94528], [-89.99375, 29.94253]]
VILLERE = P(4300, -1900)
LINE_JACKSON = [Lp(-480, 0), Lp(-200, 0), Lp(0, 0), Lp(250, 0), Lp(480, 0)]
RIVER_ROAD = [Lp(-560, -90), P(-100, -230), P(1200, -700), P(2600, -1250), VILLERE]
SWAMP = ellipse(Lp(900, 250), 1100, 520, rotate=32)
CANE = ellipse(Lp(100, 700), 700, 300, rotate=32)


def build() -> dict:
    st = Story()

    # 1 -------------------------------------------------------------
    st.step("villere-landing", "The landing at Villere's canal", "23 December 1814",
        """Passing over the Rigolets and the Chef Menteur road, Keane's advance guard was rowed through Bayou Bienvenue and
        Bayou Mazant and landed by the Villere canal, a mile from the river and about seven miles below the city. The fleet's
        boats could carry no more than 2,000 men at a time. On the morning of 23 December Keane reached the river with about
        1,800 men and camped to wait for reinforcements instead of marching up the undefended river road. Major Gabriel
        Villere escaped from his house and warned Jackson, who had about 3,300 men.""",
        date=when(1814, 12, 23), light="day")
    st.put("br-main", at=VILLERE, facing=BR, width=420, depth=160, label="Keane's advance guard", conjectural=True)
    st.put("us-army", at=Lp(300, -900), facing=AM, width=300, depth=120, label="Jackson's army, c. 3,300", conjectural=True)
    st.pin("br-keane-cmd", "br-main")
    st.pin("us-jackson", "us-army")

    # 2 -------------------------------------------------------------
    st.step("night-raid", "Jackson's night attack", "Evening, 23 December",
        """Jackson led 2,131 men in a three-pronged attack from the north on the resting British camp. Fire from USS Carolina
        and two gunboats signalled the start, and the marines, the 7th and 44th US Infantry and the Louisiana battalions of
        Plauche and Daquin pushed in. British reinforcements from the 21st and 93rd Foot came up and engaged them, and the 21st
        drove back Coffee's mounted riflemen. Jackson drew off to the Rodriguez Canal. The Americans lost 24 killed, 115 wounded
        and 74 missing; the British reported 46, 167 and 64.""",
        date=when(1814, 12, 23))
    st.put("us-army", at=P(4050, -1300), move="attack", state="engaged", facing=157, width=380, depth=140, label="Jackson's raiders, 2,131")
    st.put("br-main", state="engaged", label="British camp")
    st.put("us-ship", at=P(3300, -2200), facing=60, width=70, depth=20, label="USS Carolina", conjectural=True)
    st.note(P(3800, -1700), "Night clash by the camp", "clash")

    # 3 -------------------------------------------------------------
    st.step("line-built", "The Rodriguez Canal becomes a rampart", "24-27 December",
        """Historian Robert Quimby calls the raid a British tactical victory, but it ended their hope of an easy conquest and
        gave the Americans time. Jackson fell back to the Rodriguez Canal, about four miles below the city, and it was turned
        into a heavily fortified earthwork running from the river to the swamp. Pakenham reached the field on Christmas Day.
        On the 27th a battery hidden behind the levee set the Carolina on fire with heated shot, and she blew up. The
        Louisiana, 300 yards away, caught a breeze and sailed upstream out of range.""",
        date=when(1814, 12, 24, end=(1814, 12, 27)))
    st.put("us-army", at=Lp(0, -60), move="retreat", state="ready", facing=AM, width=800, depth=40, label="Americans dig in", conjectural=True)
    st.put("br-main", at=P(2500, -1150), move="advance", state="ready", facing=BR, width=420, depth=160, label="British advance", conjectural=True)
    st.put("us-ship", state="burning", label="Carolina destroyed")
    st.put("us-louisiana", at=Lp(-520, -200), facing=AM, width=60, depth=20, label="USS Louisiana", conjectural=True)
    st.note(P(3300, -2200), "Carolina blown up, 27 Dec", "death")

    # 4 -------------------------------------------------------------
    st.step("recon", "The reconnaissance in force", "28 December",
        """Pakenham sent two columns forward to test the American line, one along the river and one near the swamp. On the swamp
        side the British sent the militia back in panic and came within a few hundred yards of breaching the line, but on the
        river side the Louisiana and the line's guns raked them from the flank, and Pakenham withdrew both columns. The British
        lost 16 killed, 38 wounded and 2 missing, the Americans 7 killed and 8 wounded. That evening Cochrane overruled
        Pakenham's wish to switch to the Chef Menteur Pass.""",
        date=when(1814, 12, 28))
    st.put("br-river", at=Lp(-300, 520), facing=BR, width=240, depth=60, label="British river column", conjectural=True)
    st.put("br-swamp", at=Lp(300, 520), facing=BR, width=260, depth=60, label="British swamp column", conjectural=True)
    st.hide("us-ship")
    st.hide("br-main")
    st.hide("br-keane-cmd")
    st.put("us-army", at=Lp(0, 0), facing=AM, width=800, depth=40, label="Line Jackson", state="engaged")
    st.put("br-river", move="advance", state="engaged", at=Lp(-300, 330))
    st.put("br-swamp", move="advance", state="engaged", at=Lp(300, 330))
    st.put("us-louisiana", state="engaged")
    st.fire("us-louisiana", Lp(-300, 330), "Enfilading fire")

    # 5 -------------------------------------------------------------
    st.step("artillery-duel", "The artillery duel of New Year's Day", "1 January 1815",
        """With the main army up, the British opened fire from seven batteries, and the exchange went on for three hours.
        Macarty House, Jackson's headquarters, was destroyed while he and his officers were at breakfast, but they escaped
        unhurt. The British silenced an American 32-, a 24- and a 12-pounder, but their own batteries suffered worse, and
        Pakenham called off the attack at 3 pm when the ammunition ran out. That night the guns were dragged to positions
        400 yards behind the British pickets. British losses were 32 killed, 44 wounded and 2 missing, American 11 killed and
        23 wounded. Jackson had 3,961 men.""",
        date=when(1815, 1, 1))
    st.hide("br-river")
    st.hide("br-swamp")
    st.put("br-guns", at=Lp(0, 700), facing=BR, width=500, depth=40, label="British batteries", state="engaged", conjectural=True)
    st.put("us-army", state="engaged", label="Americans")
    st.fire("br-guns", Lp(-50, -230), "Bombardment")

    # 6 -------------------------------------------------------------
    st.step("night-prep", "The night before the assault", "Night of 7-8 January 1815",
        """Pakenham waited for all of about 8,000 men. His plan was a two-pronged assault: Thornton would cross the river in
        boats brought up by a canal and take the American guns on the right bank, while Gibbs and Keane attacked the line.
        Gibbs, on the British right, was to make the main attack, and the 44th Foot, at the head of his column, carried the
        fascines and ladders. The sides of the canal caved in, and only enough boats got through for 560 men. On the right
        bank 200 exhausted Kentucky militiamen reached Morgan at 4 am, and he split his men between two positions a mile apart.""",
        date=when(1815, 1, 7))
    st.hide("br-guns")
    st.put("br-gibbs", at=Lp(250, 1150), facing=BR, width=180, depth=70, label="Gibbs", conjectural=True)
    st.put("br-44", at=Lp(250, 1050), facing=BR, width=70, depth=24, label="44th", conjectural=True)
    st.put("br-keane", at=Lp(-250, 1150), facing=BR, width=180, depth=70, label="Keane", conjectural=True)
    st.put("br-rennie", at=Lp(-440, 1050), facing=BR, width=90, depth=40, label="Rennie", conjectural=True)
    st.put("br-lambert", at=Lp(0, 1700), facing=BR, width=240, depth=60, label="Lambert", frame=False, conjectural=True)
    st.put("br-thornton", at=P(1600, -1500), facing=200, width=120, depth=40, label="Thornton", conjectural=True)
    st.put("us-morgan", at=P(500, -2050), facing=110, width=300, depth=40, label="Morgan", conjectural=True)
    st.put("us-left", at=Lp(350, 0), facing=AM, width=300, depth=30, label="Coffee", state="ready", conjectural=True)
    st.put("us-centre", at=Lp(-30, 0), facing=AM, width=330, depth=30, label="US infantry", conjectural=True)
    st.put("us-right", at=Lp(-350, 0), facing=AM, width=240, depth=30, label="US right", conjectural=True)
    st.put("us-army", at=Lp(0, -3000), facing=AM, width=10, depth=10, label="", frame=False)
    st.hide("us-army")
    st.pin("us-jackson", "us-centre")
    st.pin("br-pakenham", "br-gibbs")

    # 7 -------------------------------------------------------------
    st.step("fog-advance", "The advance in the fog", "Dawn, 8 January",
        """The British moved out in darkness and heavy fog. The 44th was meant to bring the fascines and ladders, but its colonel
        halted it at the advance battery instead of the redoubt behind. About 300 of its 427 men ran back for the ladders, in
        disorder, as the other regiments came up behind them. Thornton's boats, held up by the collapsed canal, set off just
        before daybreak, eight hours late by his own dispatch and twelve by a 2008 assessment. The frontal attack was not
        postponed.""",
        date=when(1815, 1, 8), light="dawn")
    st.put("br-44", at=Lp(250, 740), move="advance", state="wavering", label="44th")
    st.put("br-gibbs", at=Lp(250, 860), move="advance")
    st.put("br-keane", at=Lp(-250, 700), move="advance")
    st.put("br-rennie", at=Lp(-440, 600), move="advance")
    st.put("br-lambert", at=Lp(0, 1250), move="advance", frame=True)
    st.put("br-thornton", at=P(2100, -2750), move="landing", label="Thornton")
    st.note(Lp(450, 760), "Fascines and ladders not collected", "event")

    # 8 -------------------------------------------------------------
    st.step("grapeshot", "The fog lifts on Line Jackson", "Morning, 8 January",
        """As the fog rose the British columns stood in full view of the American guns. The disordered 44th gave way and Gibbs's
        column, without ladders, was cut up by grapeshot and musketry. The 95th Rifles lay hidden in the ditch below the parapet
        with nobody to follow them. A few men reached the top on the right and were killed or taken. Most senior officers fell,
        and Gibbs was mortally wounded leading the main column.""",
        date=when(1815, 1, 8))
    st.put("br-44", at=Lp(250, 200), move="attack", state="routed")
    st.put("br-gibbs", at=Lp(250, 120), move="attack", state="engaged", label="Gibbs")
    st.put("us-left", state="engaged")
    st.put("us-centre", state="engaged")
    st.note(Lp(250, 60), "Columns cut down by grapeshot", "clash")
    st.put("br-thornton", frame=False)
    st.put("us-morgan", frame=False)

    # 9 -------------------------------------------------------------
    st.step("river-side", "Rennie at the river and the 93rd's march", "Morning, 8 January",
        """On the river flank Colonel Rennie's men overran an American advance redoubt, but could neither hold it nor storm the
        main line behind it. The 7th US Infantry came up and fired into the redoubt, and within about half an hour Rennie and
        nearly all his men were dead. The 93rd Highlanders were pulled off Keane's column to cross the field toward the main
        force on the right. Keane fell wounded as they crossed, and the Highlanders were left in the open under grapeshot.""",
        date=when(1815, 1, 8))
    st.put("br-rennie", at=Lp(-420, 60), move="attack", state="engaged")
    st.put("us-right", at=Lp(-350, 25), move="advance", state="engaged", label="7th US Infantry")
    st.put("br-keane", at=Lp(-80, 200), move="flank", state="wavering", label="Keane, 93rd")
    st.put("br-gibbs", state="wavering")
    st.note(Lp(-420, 60), "Rennie overruns the advance redoubt", "event")

    # 10 -------------------------------------------------------------
    st.step("third-assault", "The final assaults and Pakenham's death", "Morning, 8 January",
        """Both main assaults had failed and Pakenham, with Gibbs, was struck down by grapeshot while on horseback. Major
        Wilkinson of the 21st rallied men for a third attempt, reached the top of the parapet and was shot there. Lieutenant
        Colonel Jones's light companies went at the American left but were beaten off by Coffee's men, Jones falling mortally
        wounded. General Lambert, in reserve, took command, ordered the army to retire and used the reserve to cover the retreat.""",
        date=when(1815, 1, 8))
    st.put("br-jones", at=Lp(520, 260), facing=BR, width=100, depth=30, label="Jones", conjectural=True)
    st.put("br-jones", at=Lp(470, 70), move="attack", state="engaged")
    st.put("br-gibbs", at=Lp(250, 90), move="attack", state="engaged", label="Gibbs, 21st")
    st.put("br-lambert", at=Lp(0, 650), move="advance", state="ready")
    st.put("br-rennie", state="destroyed")
    st.note(Lp(150, 100), "Pakenham mortally wounded", "death")

    # 11 -------------------------------------------------------------
    st.step("right-bank", "Thornton takes the right bank", "Morning, 8 January",
        """Across the river the one British success came late. Thornton's 85th, with sailors and Marines, had been carried a thousand
        yards below the intended landing by the current. Morgan's 700 militia, split between two positions a mile apart, were
        routed. At about 10 am a rocket told Lambert the bank had fallen, but Thornton was badly wounded and Colonel Dickson
        judged that at least 2,000 men would be needed to hold it. It had no effect on the result on the left bank.""",
        date=when(1815, 1, 8))
    st.put("br-thornton", at=P(550, -2100), move="attack", state="engaged", label="Thornton", frame=True)
    st.put("us-morgan", at=P(-800, -1600), move="rout", state="routed", frame=True)
    st.note(P(700, -2350), "Only British success of the day", "event")

    # 12 -------------------------------------------------------------
    st.step("withdrawal", "The British withdraw", "9-27 January 1815",
        """By the British casualty returns the British lost 2,037 killed, wounded and missing, the Americans 71. Thornton's force
        had already been pulled back from the right bank, and Jackson's men reoccupied their positions there on the 9th. Three
        days after the battle Lambert held a council of war and chose to withdraw. The army left the Villere camp by 19 January
        and the last troops re-embarked on 27 January. The fleet's attack on Fort St. Philip, begun on the 9th, was given up
        after ten days.""",
        date=when(1815, 1, 9, end=(1815, 1, 27)))
    st.put("br-thornton", at=P(1700, -1300), move="retreat", state="ready", label="Thornton")
    st.put("br-lambert", at=VILLERE, move="retreat", label="Lambert", frame=False)
    st.hide("br-44")
    st.hide("br-jones")
    st.hide("br-gibbs")
    st.hide("br-keane")
    st.hide("br-rennie")
    st.put("us-morgan", at=P(500, -2050), move="advance", state="ready", label="Morgan")
    st.put("us-left", state="ready")
    st.put("us-centre", state="ready")
    st.put("us-right", state="ready")

    return st.doc(
        slug="battle-of-new-orleans", kind="battle", schema=3,
        entity={"name": "Battle of New Orleans", "wikidata": "Q41894"},
        title="Battle of New Orleans", date_label="8 January 1815", year=1814,
        intro="""The climax of Britain's Gulf campaign in the War of 1812 was fought on the east bank of the Mississippi, a few miles
        below New Orleans, after the Treaty of Ghent had been signed but before the United States had ratified it. A British force
        of about 8,000 under Edward Pakenham had come by sea to take the city. Andrew Jackson, with around 5,700 regulars,
        militia, Choctaw and Barataria privateers, stood behind the Rodriguez Canal, which had been turned into a heavily
        fortified earthwork between the river and a swamp. In about half an hour of fighting on the morning of 8 January the
        British frontal columns were cut down by grapeshot and musket fire, and Pakenham and Gibbs were killed. A late success
        on the far bank changed nothing.""",
        outcome="American victory: by the British casualty returns the British lost 2,037 to the Americans' 71, and they withdrew from Louisiana in January 1815.",
        uncertainty="""Line Jackson's exact trace, the British camp at Villere, the British start lines, the right-bank positions and the
        placement of Morgan's and Thornton's forces are reconstructed and marked conjectural; the source does not say where
        Morgan's two positions stood, so they are drawn between Thornton's landing and the American battery opposite the line.
        Unit sizes of the columns are not given in the sources used, so block widths are schematic. The source puts the advance
        battery 800 yards (730 m) from Line Jackson but gives its distance ahead of the advance redoubt as either 880 or 500
        yards. Casualty figures are disputed: the 2,037 British losses come from the British casualty reports cited by Remini
        and Davis, while Colonel Hayne's dispatch of 13 January estimated 700 British dead, 1,400 wounded and 501 prisoners.
        Thornton's delay was eight hours by his own dispatch and twelve by a 2008 assessment. Times of the morning phases are
        approximate, and the line's river end is an estimate.""",
        sources=[{"title": "Battle of New Orleans — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_New_Orleans", "kind": "web"}],
        sides=[
            {"id": "us", "name": "United States", "color": "#1d4ed8", "polity": {"name": "United States", "wikidata": "Q30"},
             "commanders": [{"name": "Andrew Jackson", "wikidata": "Q11817", "role": "commanding general"},
                            {"name": "Daniel Patterson", "wikidata": "Q5218402", "role": "naval commander"},
                            {"name": "Jean Lafitte", "wikidata": "Q454672", "role": "privateer ally"}],
             "strength": "c. 5,700", "losses": "71 (13 dead, 39 wounded, 19 missing)"},
            {"id": "gb", "name": "United Kingdom", "color": "#b91c1c", "polity": {"name": "United Kingdom of Great Britain and Ireland", "wikidata": "Q174193"},
             "commanders": [{"name": "Edward Pakenham", "wikidata": "Q1293005", "role": "commander, killed"},
                            {"name": "John Keane", "wikidata": "Q335686", "role": "brigade commander, wounded"},
                            {"name": "John Lambert", "wikidata": "Q1700775", "role": "reserve, took command"}],
             "strength": "c. 8,000", "losses": "2,037 (291 dead, 1,262 wounded, 484 missing)"},
        ],
        units=[
            {"id": "us-army", "side": "us", "kind": "infantry", "label": "Jackson's army", "strength": "c. 3,300 on 23 Dec"},
            {"id": "us-left", "side": "us", "kind": "infantry", "label": "Tennesseans (Coffee)"},
            {"id": "us-centre", "side": "us", "kind": "infantry", "label": "Infantry and militia"},
            {"id": "us-right", "side": "us", "kind": "infantry", "label": "US right, by the river"},
            {"id": "us-morgan", "side": "us", "kind": "infantry", "label": "Morgan's militia", "strength": "c. 700"},
            {"id": "us-ship", "side": "us", "kind": "warship", "label": "USS Carolina"},
            {"id": "us-louisiana", "side": "us", "kind": "warship", "label": "USS Louisiana"},
            {"id": "us-jackson", "side": "us", "kind": "commander", "label": "Jackson"},
            {"id": "br-main", "side": "gb", "kind": "infantry", "label": "Keane's advance guard", "strength": "c. 1,800 on 23 Dec"},
            {"id": "br-river", "side": "gb", "kind": "infantry", "label": "River column"},
            {"id": "br-swamp", "side": "gb", "kind": "infantry", "label": "Swamp column"},
            {"id": "br-guns", "side": "gb", "kind": "artillery", "label": "British batteries"},
            {"id": "br-gibbs", "side": "gb", "kind": "infantry", "label": "Gibbs's column"},
            {"id": "br-44", "side": "gb", "kind": "infantry", "label": "44th Foot", "strength": "427"},
            {"id": "br-keane", "side": "gb", "kind": "infantry", "label": "Keane's column"},
            {"id": "br-rennie", "side": "gb", "kind": "light_infantry", "label": "Rennie's detachment"},
            {"id": "br-jones", "side": "gb", "kind": "light_infantry", "label": "Jones's light companies"},
            {"id": "br-lambert", "side": "gb", "kind": "infantry", "label": "Lambert's reserve"},
            {"id": "br-thornton", "side": "gb", "kind": "infantry", "label": "Thornton's right-bank force", "strength": "c. 560"},
            {"id": "br-keane-cmd", "side": "gb", "kind": "commander", "label": "Keane"},
            {"id": "br-pakenham", "side": "gb", "kind": "commander", "label": "Pakenham"},
        ],
        terrain=[
            {"id": "rodriguez-canal", "kind": "stream", "label": "Rodriguez Canal", "line": RODRIGUEZ_CANAL},
            {"id": "line-jackson", "kind": "wall", "label": "Line Jackson", "line": LINE_JACKSON, "conjectural": True},
            {"id": "river-road", "kind": "road", "label": "River road and levee", "line": RIVER_ROAD, "conjectural": True},
            {"id": "swamp", "kind": "marsh", "label": "Swamp", "area": SWAMP, "conjectural": True},
            {"id": "cane", "kind": "field", "label": "Cane fields", "area": CANE, "conjectural": True},
            {"id": "villere", "kind": "farm", "label": "Villere plantation", "at": VILLERE, "conjectural": True},
            {"id": "macarty", "kind": "building", "label": "Macarty House", "at": Lp(-60, -230), "conjectural": True},
            {"id": "redoubt", "kind": "site", "label": "British advance battery", "at": Lp(100, 730), "conjectural": True},
        ],
    )
