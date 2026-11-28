"""Battle of the Little Bighorn, 25-26 June 1876 - map story builder.

Anchors: Last Stand Hill, Calhoun Hill, Weir Point, Reno Hill, Garryowen, Medicine Tail Coulee (OSM via places);
river line from OSM waterway. Village positions, Reno's line and the timber are reconstructions (conjectural).
Orientation: the village lay on the WEST bank of the Little Bighorn, running north-south; Reno charged from the
south-east, crossing at the mouth of Reno Creek, facing north-west; Custer rode the EAST bluffs northward, the river
and village on his left (west); Last Stand Hill is the northern end; Reno Hill is the south-eastern bluff.
Sources: Wikipedia, Battle of the Little Bighorn (Background, Prelude, Battle, Aftermath, Weapons).
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, ent

RIVER = [[-107.39376, 45.49417], [-107.39, 45.49288], [-107.38687, 45.49656], [-107.38417, 45.49403], [-107.38026, 45.49572],
         [-107.38299, 45.49879], [-107.37889, 45.49978], [-107.37941, 45.50258], [-107.38247, 45.50282], [-107.38406, 45.50877],
         [-107.37913, 45.50961], [-107.37904, 45.51175], [-107.38308, 45.51567], [-107.38872, 45.51622], [-107.38314, 45.51829],
         [-107.39269, 45.52522], [-107.40468, 45.52434], [-107.4043, 45.52833], [-107.40777, 45.52954], [-107.40505, 45.53304],
         [-107.4148, 45.53393], [-107.40829, 45.53598], [-107.41229, 45.54456], [-107.4213, 45.54855], [-107.42996, 45.55847],
         [-107.43396, 45.55589], [-107.43361, 45.56039], [-107.43636, 45.55753], [-107.44104, 45.5582], [-107.43769, 45.56089],
         [-107.43951, 45.56317], [-107.43461, 45.56191], [-107.43757, 45.56472], [-107.44292, 45.56359], [-107.44531, 45.56614],
         [-107.44236, 45.56648], [-107.44685, 45.56958], [-107.45226, 45.56828]]

LAST_STAND = (-107.42712, 45.57027)
CALHOUN = (-107.41744, 45.56393)
WEIR = (-107.39286, 45.53414)
RENO_HILL = (-107.37699, 45.52062)
GARRYOWEN = (-107.4166, 45.52679)
MEDICINE = (-107.38318, 45.54202)
FORD = (-107.4225, 45.5486)
FORD_A = (-107.3829, 45.5045)       # on RIVER c. 250 m below where OSM Reno Creek joins it: Reno's first crossing
CROSSING = (-107.3965, 45.5250)     # on RIVER: Reno's retreat crossing below the bluffs, north-west of Reno Hill
DEEP_RAVINE_HEAD = (-107.42633, 45.56726)   # OSM Deep Ravine, c. 340 m from Last Stand Hill
MEDICINE_TAIL = [[-107.3832, 45.5420], [-107.3950, 45.5438], [-107.4070, 45.5456], [-107.4160, 45.5474], FORD]
VILLAGE_C = (-107.4295, 45.5468)    # village oval follows the west bank; its south end lies a few hundred yards past Reno's line
TIMBER = (-107.4105, 45.5318)


def build() -> dict:
    st = Story()
    C = True

    st.step("approach", "The regiment closes on the village", "Early morning, 25 June",
            """At sunrise the scouts on the Crow's Nest had seen the great pony herd and signs of the camp, and Custer, believing
            his column had been discovered, decided not to wait for the next day. The 7th Cavalry pressed on toward the Little Bighorn.
            The Lakota and Cheyenne called the stream the Greasy Grass. Beyond the river, on the west bank, lay a village that
            the scouts judged the largest anyone had seen. Custer feared it would scatter before he could strike.""")
    st.put("custer", at=(-107.3655, 45.5055), facing=300, width=50, depth=220, shape="column", state="ready",
           label="Custer: C, E, F, I, L", conjectural=C)
    st.put("reno", at=(-107.3600, 45.5030), facing=300, width=40, depth=140, shape="column", state="ready",
           label="Reno: A, G, M", conjectural=C)
    st.put("benteen", at=(-107.3560, 45.5000), facing=300, width=40, depth=140, shape="column", state="ready",
           label="Benteen: D, H, K", conjectural=C)
    st.put("packs", at=(-107.3470, 45.4950), facing=300, width=40, depth=160, shape="column", state="ready",
           label="B Troop, pack train", conjectural=C)
    st.put("camp", at=VILLAGE_C, label="Village on the Greasy Grass", conjectural=C)
    st.pin("custer-cmd", "custer")
    st.pin("reno-cmd", "reno")
    st.pin("benteen-cmd", "benteen")

    st.step("division", "Custer divides the regiment", "Morning, 25 June",
            """Before the approach to the village, which began at noon, Custer split his twelve troops. Reno took A, G and M,
            Benteen took H, D and K and was sent off on a lateral scout, and McDougall's B Troop guarded the slow pack train.
            Custer kept C, E, F, I and L under his own hand. Reno was later ordered to pursue the Indians and bring them to
            battle.""")
    st.put("benteen", at=(-107.3720, 45.4915), facing=235, move="march", conjectural=C)
    st.put("reno", at=(-107.3705, 45.5038), facing=250, move="march", conjectural=C)
    st.put("custer", at=(-107.3760, 45.5090), facing=330, move="march", conjectural=C)
    st.put("packs", at=(-107.3600, 45.5000), facing=300, move="march", conjectural=C)

    st.step("reno-crosses", "Reno crosses and charges", "About 3:10 pm, 25 June",
            """Reno's three troops forded the river at the mouth of Reno Creek and rode north-west across the open bottomland with
            the timber along the river on their right. The trees hid the camp until they were close. His Arikara and Crow
            scouts spread on his left. Reno saw how wide the village was, suspected a trap and halted short of the first
            lodges, those of the Hunkpapa. Custer meanwhile followed the bluffs northward on the east side of the river.""")
    st.put("reno", at=(-107.4120, 45.5290), facing=315, move="charge", via=[FORD_A], width=120, depth=30, shape="line",
           conjectural=C)
    st.put("custer", at=(-107.3905, 45.5325), facing=340, move="march", conjectural=C)
    st.put("benteen", at=(-107.3775, 45.4985), facing=300, move="march", conjectural=C)
    st.put("packs", at=(-107.3700, 45.5060), facing=300, move="march", conjectural=C)
    st.note(FORD_A, "Reno fords at mouth of Reno Creek, c. 3:10 pm", "event", conjectural=C)

    st.step("skirmish", "Reno dismounts and shoots at the camp", "Soon after 3:10 pm",
            """Reno dismounted his men in the doctrine of the day, with every fourth trooper holding horses, so one rifle in four was
            lost. Spread five to ten yards apart, the line fired into the south end of the camp, anchored on the timber at the
            river bend. Warriors streamed out to meet it. After about twenty minutes Reno had taken only one casualty, but the odds
            against him were rising and no help came from Custer.""")
    st.put("reno", at=(-107.4190, 45.5330), facing=320, width=420, depth=25, state="engaged", label="Reno's skirmish line",
           conjectural=C)
    st.put("ind-south", at=(-107.4235, 45.5395), facing=140, width=480, depth=60, shape="line", state="engaged",
           label="Warriors from the south camps", conjectural=C)
    st.put("custer", at=WEIR, facing=330, label="Custer on the bluffs", conjectural=C)

    st.step("flank", "The warriors turn Reno's left", "After about 20 minutes of firing",
            """More than 500 warriors gathered behind a small hill to the left of Reno's line, beside the village, and swept
            against his left and rear. Reno pulled his men back into the timber along the bend. There the Lakota and Cheyenne
            pinned him down and tried to burn him out. Bloody Knife, an Arikara scout, was shot in the head beside him,
            splattering Reno with blood, and the shaken major ordered his men to dismount, then mount again.""")
    st.put("ind-flank", at=(-107.4290, 45.5320), facing=80, width=400, depth=70, shape="line", state="engaged",
           label="500+ warriors on Reno's left", conjectural=C)
    st.put("ind-south", at=(-107.4210, 45.5370), facing=130, move="attack", conjectural=C)
    st.put("reno", at=TIMBER, facing=90, width=150, depth=60, shape="block", state="wavering", move="retreat",
           label="Reno in the timber", conjectural=C)
    st.put("ind-flank", at=(-107.4190, 45.5315), move="attack", conjectural=C)

    st.step("retreat", "Reno's flight to the bluffs", "Afternoon, 25 June",
            """Reno called on those who wanted to escape to follow him and led a disorderly rout for about a mile beside the
            river, leaving wounded men in the timber. Cheyenne riders fell on the column at close quarters. The troopers had to cross the river
            where an eight-foot bank awaited them, and horses piled onto each other. Reno later reported three officers and
            29 men killed in the retreat and ford, with another officer and 13 to 18 missing, many left behind in the timber.""")
    st.put("reno", at=(-107.3815, 45.5235), facing=120, move="rout", via=[(-107.4080, 45.5270), (-107.4062, 45.5232),
                                                                              (-107.3990, 45.5236), CROSSING, (-107.3955, 45.5262)],
           state="routed", width=160, depth=60, label="Reno's broken command", conjectural=C)
    st.put("ind-south", at=(-107.4090, 45.5330), facing=100, move="pursuit", state="engaged", conjectural=C)
    st.put("ind-flank", at=(-107.4085, 45.5295), facing=100, move="pursuit", conjectural=C)

    st.step("reno-hill", "Reno Hill: Benteen joins", "Late afternoon, 25 June",
            """On the bluffs Reno's shaken men were joined by Benteen, who had come up from the south after Custer's trumpeter John
            Martin brought a note that read 'Come on, Big Village, Be quick, Bring packs'. Both men understood that Custer
            was fighting, and distinct volleys were heard from the north around 4:20 pm. Reno would not move until the pack
            train, with its ammunition, reached him. McDougall's B Troop and the packs came up later.""")
    st.put("reno", at=(-107.3810, 45.5208), facing=330, width=140, depth=40, shape="line", state="ready",
           label="Reno's troops", conjectural=C)
    st.put("benteen", at=(-107.3770, 45.5185), facing=330, width=120, depth=40, shape="line", state="ready",
           move="advance", label="Benteen's troops", conjectural=C)
    st.put("packs", at=(-107.3745, 45.5160), facing=330, width=90, depth=60, shape="block", state="ready", move="advance",
           label="B Troop and packs", conjectural=C)
    st.put("ind-south", at=(-107.4040, 45.5270), facing=100, state="ready", conjectural=C)
    st.put("ind-flank", at=(-107.4070, 45.5250), facing=100, state="ready", label="Warriors below the bluffs",
           conjectural=C)

    st.step("ford", "Custer at Medicine Tail Coulee", "Afternoon, 25 June",
            """Custer's own fight is largely conjectural, since no man who went forward with him lived. Some historians have part
            of his force drop down Medicine Tail Coulee toward the river, perhaps to ford it near the Minneconjou crossing and
            strike the village in a hammer and anvil move with Reno. Some accounts say a small group of Indian sharpshooters
            opposed the crossing. In Gall's version, backed by other Indians, Custer never tried to ford it. Shell cases
            found on Nye-Cartwright Ridge suggest to some that one company made a feint while another gave covering fire.""")
    st.put("custer", at=(-107.4120, 45.5472), facing=265, width=90, depth=60, shape="block", state="engaged", move="advance",
           via=[(-107.3940, 45.5380), (-107.4030, 45.5440)], label="Custer: E, F, half of C", conjectural=C)
    st.put("keogh", at=(-107.4030, 45.5535), facing=225, width=110, depth=50, shape="block", state="ready",
           label="Keogh: L, I, half of C", conjectural=C)
    st.put("ind-ford", at=(-107.4255, 45.5485), facing=90, width=140, depth=40, shape="line", state="engaged",
           label="Warriors at the ford", conjectural=C)
    st.put("ind-main", at=(-107.4300, 45.5390), facing=0, width=200, depth=120, shape="block", state="ready",
           label="Warriors leaving Reno", conjectural=C)

    st.step("calhoun", "The fight on Calhoun Hill", "Late afternoon, 25 June",
            """Whether or not they reached the river, the companies moved north along the ridge, and the Indian host, free of
            Reno, poured down the valley and up the slopes. Keogh's battalion fought on Calhoun Hill, where the army later
            found an apparent skirmish line. Benteen saw there only five or six dead horses at equal distances, like
            skirmishers, and judged the whole fight a rout. Some historians trace the battalion's collapse to combined
            charges led by Crazy Horse, White Bull, Hump, Gall and others, though other Native accounts disagree. Men
            streamed toward Custer or were cut down.""")
    st.put("ind-main", at=(-107.4235, 45.5560), facing=60, width=420, depth=100, shape="line", state="engaged",
           move="attack", via=[(-107.4285, 45.5475)], label="Lakota and Cheyenne", conjectural=C)
    st.put("keogh", at=(-107.4180, 45.5632), facing=210, width=150, depth=30, shape="line", state="engaged",
           move="retreat", label="Keogh's line at Calhoun Hill", conjectural=C)
    st.put("custer", at=(-107.4250, 45.5688), facing=200, width=90, depth=60, state="ready", move="march",
           label="Custer's wing", conjectural=C)
    st.put("ind-ford", at=(-107.4275, 45.5600), facing=60, move="advance", state="ready", conjectural=C)

    st.step("last-stand", "Last Stand Hill", "Late afternoon, 25 June",
            """On the knoll at the north end of the ridge the remaining soldiers could not form a ring because fire came
            from the south-east. E Company rushed down toward the river and was destroyed before it got there, leaving some
            50 to 60 men, mostly F Company and the staff, around Custer. Lakota accounts say Crazy Horse led a large body in a
            charge from the north-east that broke the command. Roughly 40 men are said to have made a last volley stand.""")
    st.put("ind-crazy-horse", at=(-107.4195, 45.5755), facing=225, width=260, depth=80, shape="wedge", state="engaged",
           move="charge", start=(-107.4100, 45.5810), label="Crazy Horse's charge", conjectural=C)
    st.put("custer-e", at=(-107.4270, 45.5690), facing=240, width=60, depth=30, shape="block", state="engaged",
           move="charge", start=(-107.4262, 45.5695), label="E Company", conjectural=C)
    st.put("custer", at=LAST_STAND, facing=180, width=90, depth=50, shape="block", state="engaged",
           label="F Company and staff", conjectural=C)
    st.put("keogh", at=(-107.4195, 45.5650), facing=210, state="wavering", width=100, depth=40, conjectural=C)
    st.put("ind-main", at=(-107.4235, 45.5640), facing=45, state="engaged", conjectural=C)

    st.step("annihilation", "The last of Custer's command", "Late afternoon, 25 June",
            """By almost all accounts the five companies were gone within an hour of first engagement. Many troopers may have fled toward a deep
            ravine a few hundred yards off, where at least 28 bodies, including the scout Mitch Bouyer, were later reported.
            Some Native accounts call the end a buffalo run, with riders counting coup on men who had thrown down their arms.
            Custer's body was later found near the top of the hill, with two bullet wounds. Nobody on the army side knew the
            outcome for two days.""")
    st.put("custer", state="destroyed", conjectural=C)
    st.put("custer-e", state="destroyed")
    st.put("keogh", state="destroyed", at=(-107.4195, 45.5650))
    st.put("ind-crazy-horse", at=(-107.4260, 45.5715), facing=225, state="ready", move="advance", conjectural=C)
    st.note(DEEP_RAVINE_HEAD, "Deep Ravine, 300-400 yd off: 28+ bodies", "death", conjectural=C)
    st.note(LAST_STAND, "Custer found here", "death")

    st.step("weir-point", "Weir's advance and the retreat to Reno Hill", "From about 5:00 pm",
            """Around 5:00 pm Captain Weir and Company D moved out to contact Custer, and troops M and K followed; D, M and K
            dismounted at Weir Point a mile away. From there Weir could see some 1,800 lodges and warriors milling over the
            Custer field. Large
            numbers of Indians, finished with Custer, then attacked the three troops, and on Benteen's advice Reno ordered them
            back. All seven companies fell back to Reno Hill before the pack train had moved a quarter mile.""")
    st.put("reno", at=(-107.3925, 45.5336), facing=340, move="advance", width=140, depth=40, shape="line", state="engaged",
           label="D, M, K at Weir Point", conjectural=C)
    st.put("ind-hill", at=(-107.4040, 45.5370), facing=110, width=400, depth=100, shape="block", state="engaged",
           label="Warriors on the bluffs", conjectural=C)
    st.put("benteen", at=(-107.3790, 45.5200), facing=330, state="ready", conjectural=C)

    st.step("siege", "Pinned on the bluff, 25 to 26 June", "Evening, 25 June, and 26 June",
            """The seven companies, with the wounded, came back to Reno Hill and formed an all-round defence. The 14 officers and
            340 troopers dug rifle pits with knives and whatever else they had. The Lakota and Cheyenne took the surrounding
            high ground and kept up the attack until dark, around 9:00 pm, and again for much of the next day, with the
            outcome in doubt. Reno credited Benteen with beating back a severe attack on the line held by H and M.""")
    st.put("reno", at=(-107.3808, 45.5214), facing=0, shape="circle", width=90, depth=90, state="engaged",
           label="Reno Hill perimeter", move="retreat", conjectural=C)
    st.put("benteen", at=(-107.3772, 45.5202), facing=0, shape="circle", width=70, depth=70, state="engaged",
           label="Benteen's troops", conjectural=C)
    st.put("packs", at=(-107.3775, 45.5190), facing=0, state="ready", width=60, depth=40, label="Packs and wounded",
           conjectural=C)
    st.put("ind-hill", at=(-107.3880, 45.5240), facing=90, width=500, depth=120, shape="crescent", state="engaged",
           move="attack", label="Warriors ring the bluff", conjectural=C)

    st.step("relief", "Terry arrives; the village breaks up", "27 June 1876",
            """On 27 June General Terry's column approached from the north and the camp moved off to the south. The Crow scout
            White Man Runs Him told the officers that Custer's force had been wiped out. Soldiers buried the dead where
            they lay, and the steamer Far West took the wounded downriver. Within 48 hours the huge camp had divided into
            smaller bands, since the grass and game could not feed so many.""")
    st.put("ind-hill", at=(-107.4380, 45.5000), facing=200, move="retreat", state="ready", width=300, depth=100,
           label="Camp moves south", conjectural=C)
    st.put("ind-main", at=(-107.4400, 45.5100), facing=200, move="retreat", state="ready", width=300, depth=100,
           conjectural=C)
    st.put("ind-crazy-horse", at=(-107.4380, 45.5200), facing=200, move="retreat", conjectural=C)
    st.put("terry", at=(-107.4050, 45.5680), facing=200, move="march", start=(-107.3850, 45.5900), label="Terry's column",
           conjectural=C)
    st.put("camp", at=(-107.4400, 45.5000), move="retreat", conjectural=C)

    doc = st.doc(
        slug="battle-of-the-little-bighorn", kind="battle", schema=3,
        entity={"name": "Battle of the Little Bighorn", "wikidata": "Q205422"},
        title="Battle of the Little Bighorn", date_label="25-26 June 1876", year=1876,
        intro="""On 25 June 1876 the 7th Cavalry under Lieutenant Colonel George Custer attacked a vast Lakota, Northern Cheyenne and
        Arapaho encampment on the west bank of the Little Bighorn river in Montana. The camp lay along the stream that the
        Plains peoples called the Greasy Grass, and it held many thousands of people. Custer divided his twelve troops into
        four parts. Major Reno charged the south end of the village and was driven into the timber, then back across the
        river to the bluffs, where Captain Benteen joined him. Custer himself rode north along the east bluffs. His
        five companies, about 210 men, were destroyed along the ridge that ends at Last Stand Hill. The siege of Reno Hill lasted
        through much of the next day; on 27 June the camp moved away as General Terry's column approached.""",
        outcome="Lakota, Northern Cheyenne and Arapaho victory: Custer's five companies were annihilated; the camp dispersed within two days.",
        uncertainty="""No soldier who went forward with Custer survived, so his route, whether he reached the ford, and the order of the
        fights on Calhoun Hill and Last Stand Hill rest on Native testimony, archaeology and scouts' accounts that conflict.
        Positions of the village, Reno's line, the timber, the Indian groups and the second battalion are therefore
        reconstructions and are marked conjectural, as are the timings and the Deep Ravine position. Warrior numbers are
        estimated between 1,100 and 2,500. Native losses are disputed too: estimates run from 36 to 300 dead, Red Horse
        gave 136 dead and 160 wounded, and a modern list identifies 31 warriors by name.""",
        sources=[{"title": "Battle of the Little Bighorn - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_the_Little_Bighorn", "kind": "web"}],
        sides=[
            {"id": "us", "name": "United States 7th Cavalry", "color": "#1d4ed8",
             "polity": {"name": "United States", "wikidata": "Q30"},
             "commanders": [{"name": "George Armstrong Custer", "wikidata": "Q188205", "role": "commander, killed"},
                            {"name": "Marcus Reno", "wikidata": "Q2976010", "role": "major, commanded A, G, M"},
                            {"name": "Frederick Benteen", "wikidata": "Q4083874", "role": "captain, commanded D, H, K"},
                            {"name": "Myles Keogh", "wikidata": "Q591982", "role": "captain, killed"}],
             "strength": "c. 700 cavalrymen and scouts", "losses": "268 killed, 49 wounded"},
            {"id": "ind", "name": "Lakota, Northern Cheyenne and Arapaho", "color": "#b45309",
             "polity": {"name": "Lakota people", "wikidata": "Q333049"},
             "commanders": [{"name": "Sitting Bull", "wikidata": "Q43527", "role": "Hunkpapa leader"},
                            {"name": "Crazy Horse", "wikidata": "Q44555", "role": "Oglala war leader"},
                            {"name": "Gall", "wikidata": "Q712811", "role": "Hunkpapa war leader"}],
             "strength": "1,100 to 2,500 warriors", "losses": "31 to 100 killed, up to 160 wounded"},
        ],
        units=[
            {"id": "custer", "side": "us", "kind": "cavalry", "label": "Custer: C, E, F, I, L", "strength": "c. 210 men"},
            {"id": "reno", "side": "us", "kind": "cavalry", "label": "Reno: A, G, M"},
            {"id": "benteen", "side": "us", "kind": "cavalry", "label": "Benteen: D, H, K"},
            {"id": "packs", "side": "us", "kind": "baggage", "label": "B Troop, pack train"},
            {"id": "custer-cmd", "side": "us", "kind": "commander", "label": "Custer"},
            {"id": "reno-cmd", "side": "us", "kind": "commander", "label": "Reno"},
            {"id": "benteen-cmd", "side": "us", "kind": "commander", "label": "Benteen"},
            {"id": "keogh", "side": "us", "kind": "cavalry", "label": "Keogh: L, I, half C"},
            {"id": "custer-e", "side": "us", "kind": "cavalry", "label": "E Company"},
            {"id": "terry", "side": "us", "kind": "army", "label": "Terry's column"},
            {"id": "camp", "side": "ind", "kind": "camp", "label": "Great village"},
            {"id": "ind-south", "side": "ind", "kind": "light_cavalry", "label": "Southern camps' warriors"},
            {"id": "ind-flank", "side": "ind", "kind": "light_cavalry", "label": "Flanking warriors", "strength": "500+"},
            {"id": "ind-ford", "side": "ind", "kind": "light_infantry", "label": "Warriors at the ford"},
            {"id": "ind-main", "side": "ind", "kind": "light_cavalry", "label": "Main host"},
            {"id": "ind-crazy-horse", "side": "ind", "kind": "light_cavalry", "label": "Crazy Horse's charge"},
            {"id": "ind-hill", "side": "ind", "kind": "light_cavalry", "label": "Warriors at Reno Hill"},
        ],
        terrain=[
            {"id": "river", "kind": "river", "label": "Little Bighorn River", "line": RIVER},
            {"id": "village", "kind": "camp", "label": "Indian village", "area": ellipse(VILLAGE_C, 400, 1250, -32), "conjectural": True},
            {"id": "timber", "kind": "woods", "label": "Timber", "area": ellipse(TIMBER, 250, 200, 20), "conjectural": True},
            {"id": "reno-hill", "kind": "hill", "label": "Reno Hill", "area": ellipse(RENO_HILL, 300, 250, 0)},
            {"id": "weir", "kind": "hill", "label": "Weir Point", "area": ellipse(WEIR, 250, 200, 0)},
            {"id": "calhoun", "kind": "hill", "label": "Calhoun Hill", "area": ellipse(CALHOUN, 160, 130, 0)},
            {"id": "last-stand", "kind": "hill", "label": "Last Stand Hill", "area": ellipse(LAST_STAND, 140, 110, 0)},
            {"id": "coulee", "kind": "stream", "label": "Medicine Tail Coulee", "line": MEDICINE_TAIL, "conjectural": True},
            {"id": "garryowen", "kind": "village", "label": "Garryowen", "at": GARRYOWEN},
        ],
    )
    return _lists(doc)


def _lists(x):
    if isinstance(x, (tuple, list)):
        return [_lists(i) for i in x]
    if isinstance(x, dict):
        return {k: _lists(v) for k, v in x.items()}
    return x
