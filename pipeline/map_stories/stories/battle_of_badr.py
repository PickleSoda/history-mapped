"""Battle of Badr, 13 March 624 (17 Ramadan 2 AH) — map story builder.

Anchors: infobox P625 (38.76667, 23.73333) is the origin; OSM Wadi Badr line clipped around it.
Orientation (Wikipedia "Battlefield"/"Battle"): Muslims came from the north (Medina road), camped at
the date palms, then took the well nearest the Quraysh (centre of the west margin of the near dune)
and faced south; the Quraysh camped south-east near the Mecca road and faced north. Dunes (al-Udwatud
Dunya, al-Udwatul Quswa) lie east, Jabal al-Asfal west. Exact line positions, dunes, wells and roads
are schematic reconstructions (conjectural); the sources give no coordinates.
"""
from pipeline.map_stories.geo import clip, ellipse
from pipeline.map_stories.layout import Story, facing_off, local_frame

ANCHOR = (38.76667, 23.73333)
P = local_frame(ANCHOR)

WADI = [[38.8819, 23.8174], [38.87599, 23.80796], [38.86304, 23.81325], [38.85631, 23.81784], [38.83701, 23.81471],
        [38.83357, 23.81275], [38.83062, 23.80556], [38.82769, 23.80312], [38.81231, 23.79892], [38.80478, 23.79025],
        [38.79354, 23.76642], [38.79393, 23.75705], [38.78894, 23.75538], [38.79258, 23.74732], [38.79119, 23.74555],
        [38.77596, 23.74419], [38.77008, 23.74814], [38.76011, 23.74512], [38.75376, 23.74694], [38.74936, 23.75188],
        [38.74466, 23.75255], [38.71399, 23.74175], [38.6886, 23.74344], [38.67784, 23.74088], [38.66257, 23.74215],
        [38.65302, 23.74019], [38.64554, 23.73825], [38.63909, 23.73238], [38.61965, 23.72431]]


def build() -> dict:
    st = Story()
    wadi = clip(WADI, ANCHOR, 3500)

    # ---- 1 Muslims arrive from the north
    st.step("march", "The Muslims march down from the north", "Early March 624",
            """Muhammad leads about 313 men out of Medina, intending to intercept a Meccan caravan, with only two horses
            and seventy camels shared in turns. The Muhajirun and the Ansar march as two bodies behind their standard-bearers
            Ali and Sa'd ibn Mu'adh, with Zubayr commanding the right flank, Miqdad the left and Qays ibn Abi Sa'sa'a the
            rear. They reach the valley of Badr from the north, along the road from the Levant that the caravan was
            expected to use, and halt among the date palms at its upper end.""")
    st.put("m-muhammad", at=P(-120, 1330), label="Muhammad")
    st.put("m-muhajirun", at=P(-100, 1180), facing=180, width=70, depth=14, label="Muhajirun",
           strength_n=82, conjectural=True)
    st.put("m-aws", at=P(-10, 1180), facing=180, width=50, depth=14, label="Aws",
           strength_n=61, conjectural=True)
    st.put("m-khazraj", at=P(100, 1180), facing=180, width=110, depth=14, label="Khazraj",
           strength_n=170, conjectural=True)
    st.put("m-zubayr", at=P(-190, 1200), facing=180, width=12, depth=5, label="Zubayr's horse",
           strength_n=1, conjectural=True)
    st.put("m-miqdad", at=P(210, 1200), facing=180, width=12, depth=5, label="Miqdad's horse",
           strength_n=1, conjectural=True)
    st.put("m-camels", at=P(0, 1420), label="Camels", conjectural=True)
    st.pin("m-muhammad", "m-muhajirun")
    st.side_move("m", "march", [P(-250, 3200), P(-180, 2200), P(-100, 1400)], "Road from the north")

    # ---- 2 Quraysh advance from the south
    st.step("quraysh-advance", "The Quraysh come up from Mecca", "Days before 13 March",
            """The Meccan army, about 1,300 strong at the outset with 100 horses, had hurried north to save the caravan. At
            al-Juhfah word came that the goods were safe, and Banu Zuhrah, some 300 men, turned for home. Amr ibn Hisham
            would not return: he wanted a feast at Badr to show the tribes who ruled the road. Banu Hashim were pressed
            to stay. The remaining army, roughly a thousand men, approaches along the Mecca road from the south-east.""")
    st.put("q-centre", at=P(1100, -2250), facing=330, width=150, depth=25, label="Quraysh centre",
           strength_n=300, frame=False, conjectural=True)
    st.put("q-left", at=P(950, -2300), facing=330, width=130, depth=25, label="Quraysh left",
           strength_n=300, frame=False, conjectural=True)
    st.put("q-right", at=P(1250, -2200), facing=330, width=130, depth=25, label="Quraysh right",
           strength_n=300, frame=False, conjectural=True)
    st.put("q-horse", at=P(1050, -2100), facing=330, width=90, depth=18, label="100 horses",
           strength_n=100, frame=False, conjectural=True)
    st.put("q-amr", at=P(1100, -2120), label="Amr ibn Hisham", frame=False, conjectural=True)
    st.side_move("q", "march", [P(2600, -4500), P(1800, -3000), P(1100, -2250)], "Road from Mecca")
    st.note(P(1000, -2000), "Banu Zuhrah (c. 300) turn back at al-Juhfah", "event", conjectural=True)

    # ---- 3 Council
    st.step("council", "A council of war among the palms", "11-12 March",
            """With the Quraysh near, Muhammad scouts for their camp with Abu Bakr and sends Ali, Zubayr and Sa'd ibn Abi Waqqas
            ahead; they seize two Meccan water-carriers at the wells, and learn that the main army, not the caravan, lies
            ahead. At the council Abu Bakr, Umar and Miqdad pledge support, but the Muhajirun are only a third of the men.
            Muhammad wants the Ansar, who had not sworn to fight beyond Medina, and Sa'd ibn Mu'adh answers for them
            that they will follow him wherever he leads.""")
    st.note(P(-100, 1300), "Council of war: the Ansar commit", "event", conjectural=True)
    st.put("m-sa", at=P(80, 1290), label="Sa'd ibn Mu'adh", conjectural=True)

    # ---- 4 the wells
    st.step("wells", "Hubab's plan: seize the nearest well", "Night of 12 March",
            """Marching on, Muhammad first stops at the first well he reaches. Al-Hubab ibn al-Mundhir asks whether this is a
            divine order or his own opinion; on hearing it is the latter he proposes camping at the well closest to the
            Quraysh and filling in the others. Muhammad agrees and the move is made at midnight, leaving the enemy
            without water. Muhammad orders that no one attack without his word, and spends the night praying near a tree.""")
    st.put("m-muhajirun", at=P(-80, 250), facing=180, width=70, depth=14, move="advance")
    st.put("m-aws", at=P(10, 250), facing=180, width=50, depth=14, move="advance")
    st.put("m-khazraj", at=P(120, 250), facing=180, width=110, depth=14, move="advance")
    st.put("m-zubayr", at=P(-170, 265), move="advance")
    st.put("m-miqdad", at=P(230, 265), move="advance")
    st.put("m-camels", at=P(30, 420), move="advance")
    st.put("m-sa", at=P(10, 330), move="advance")
    st.put("m-muhammad", at=P(-100, 380))
    st.note(P(60, 100), "The Badr well, held by the Muslims", "label", conjectural=True)

    # ---- 5 Quraysh arrival
    st.step("quraysh-arrive", "The Quraysh enter the valley at midnight", "Night, 12-13 March",
            """Rain on the evening of 11 March has softened the slope on which the Meccans must advance. Some Meccans who go
            to the Muslim well are shot, except Hakim ibn Hizam. Near midnight the Quraysh break camp and enter the valley
            from the south-east. Umayr ibn Wahb scouts the Muslims, reports about 300 men resolved to die, and finds no
            reinforcement or ambush. Dissent runs through the Meccan leadership until Amr ibn Hisham appeals to honour
            and vengeance.""", light="night")
    st.put("q-left", at=P(-170, -250), facing=0, width=130, depth=25, frame=True, move="march")
    st.put("q-centre", at=P(0, -250), facing=0, width=150, depth=25, frame=True, move="march")
    st.put("q-right", at=P(170, -250), facing=0, width=130, depth=25, frame=True, move="march")
    st.put("q-horse", at=P(-300, -280), facing=0, width=90, depth=18, frame=True, move="march")
    st.put("q-amr", at=P(0, -350), frame=True)
    st.hide("m-camels")
    st.hide("m-sa")
    st.pin("q-amr", "q-centre")
    st.note(P(-20, 120), "Rain softens the ground", "event", conjectural=True)

    # ---- 6 Dawn deployment
    st.step("dawn", "Dawn on 13 March: two lines face each other", "Dawn, 13 March 624",
            """By first light the Muslims stand south of the palms, behind the well they control, facing south, with the dunes
            on their left and Jabal al-Asfal on their right. The Quraysh are drawn up to the south, uphill of the muddy
            ground, with their horse on the flank and their camp behind. Roughly 313 face about a thousand. Neither side
            moves, since Muhammad has forbidden any attack without his word.""", light="dawn")
    st.put("q-camp", at=P(450, -650), label="Quraysh camp", frame=False, conjectural=True)
    st.put("m-muhammad", at=P(-110, 420), label="Muhammad")

    # ---- 7 First duel
    st.step("aswad", "Al-Aswad and Hamza at the well", "Morning",
            """The fighting opens with a boast. Al-Aswad ibn Abd al-Asad, of Abu Jahl's clan Banu Makhzum, swears to drink from
            the Muslim well or destroy it or die. Hamza ibn Abd al-Muttalib steps out to meet him; Hamza cuts his leg,
            then strikes again and kills him close to the water.""")
    st.put("q-aswad", at=P(40, -80), facing=0, width=6, depth=6, label="al-Aswad",
           strength_n=1, conjectural=True)
    st.put("m-hamza", at=P(50, 20), facing=180, width=6, depth=6, label="Hamza",
           strength_n=1, conjectural=True)
    st.put("q-aswad", at=P(40, 15), move="advance", state="engaged")
    st.put("m-hamza", at=P(50, 30), move="advance", state="engaged")
    st.note(P(45, 25), "Hamza kills al-Aswad", "death", conjectural=True)

    # ---- 8 Three champions
    st.step("champions", "The champions' duels", "Morning",
            """Utba ibn Rabi'a, his brother Shayba and his son al-Walid come out in armour. They refuse three Ansar volunteers,
            wishing to fight their own tribesmen, so Hamza, Ubayda ibn al-Harith and Ali answer. Ali quickly kills
            al-Walid and Hamza kills Shayba; Ubayda is badly wounded by Utba, and Hamza and Ali finish Utba and carry
            Ubayda back, though he dies later. Further single combats mostly go to the Muslims.""")
    st.put("q-aswad", state="destroyed")
    st.hide("m-hamza")
    st.put("q-champions", at=P(0, -170), facing=0, width=24, depth=8, label="Utba, Shayba, al-Walid",
           strength_n=3, conjectural=True)
    st.put("m-champions", at=P(0, 80), facing=180, width=24, depth=8, label="Hamza, Ali, Ubayda",
           strength_n=3, conjectural=True)
    st.put("q-champions", at=P(0, 0), move="advance")
    st.put("m-champions", facing_off(st.pl("q-champions"), depth=8, gap=4), move="advance")
    st.put("q-champions", state="engaged")
    st.put("m-champions", state="engaged")
    st.note(P(30, -10), "Ubayda wounded; Utba, Shayba, al-Walid slain", "death", conjectural=True)

    # ---- 9 Charge
    st.step("charge", "Arrows, then the Meccan charge", "Mid-morning",
            """Volleys of arrows pass between the lines, after which the Meccans take the offensive and charge up the slope on the
            soaked ground. Muhammad prays with his hands raised, his cloak slipping until Abu Bakr replaces it, while
            the Muslim line holds position under his order and meets the rush with its ranks intact.""")
    st.put("q-champions", state="destroyed")
    st.put("m-champions", state="ready", at=P(-60, 230))
    st.fire("q-centre", P(0, 230), "Arrows")
    st.fire("m-aws", P(0, -150), "Arrows")
    st.put("q-left", at=P(-170, 80), move="charge")
    st.put("q-centre", at=P(0, 120), move="charge")
    st.put("q-right", at=P(170, 80), move="charge")
    st.put("q-horse", at=P(-300, 60), move="charge")
    st.put("q-amr", at=P(0, 20))

    # ---- 10 Counter-attack
    st.step("counter", "Muhammad gives the order to counter-attack", "Late morning",
            """Muhammad throws a handful of pebbles toward the enemy and calls out against their faces. The Muslims answer with a
            cry for the victorious to strike, and spring forward. The two lines grapple around the well, but the
            Meccans, short of heart and short of water, give way almost at once.""")
    st.hide("q-aswad")
    st.hide("q-champions")
    st.hide("m-champions")
    st.put("q-left", state="engaged")
    st.put("q-centre", state="engaged")
    st.put("q-right", state="engaged")
    st.put("m-muhajirun", facing_off(st.pl("q-left"), depth=14, gap=3, slide=-40), move="attack", state="engaged")
    st.put("m-aws", facing_off(st.pl("q-centre"), depth=14, gap=3), move="attack", state="engaged")
    st.put("m-khazraj", facing_off(st.pl("q-right"), depth=14, gap=3), move="attack", state="engaged")
    st.put("m-zubayr", at=P(-300, 90), move="charge", state="engaged")
    st.put("m-miqdad", at=P(260, 90), move="charge", state="engaged")
    st.note(P(0, 70), "Muhammad throws the pebbles; counter-attack", "clash", conjectural=True)

    # ---- 11 Rout
    st.step("rout", "The Meccans break and flee", "Midday-early afternoon",
            """The Quraysh line breaks and the army runs back toward the Mecca road. Amr ibn Hisham, Umayya ibn Khalaf and other
            leaders are killed and some seventy men are taken prisoner. Nadr ibn al-Harith and Uqba ibn Abi Mu'ayt also
            die, whether in the fighting or by execution as captives, as the sources differ. The whole fight lasts only a
            few hours and is over by the early afternoon.""")
    st.put("q-left", at=P(-300, -900), move="rout", state="routed")
    st.put("q-centre", at=P(100, -1000), move="rout", state="routed")
    st.put("q-right", at=P(450, -950), move="rout", state="routed")
    st.put("q-horse", at=P(-100, -1100), move="rout", state="routed")
    st.put("q-amr", at=P(0, -20), state="killed")
    st.put("m-muhajirun", at=P(-250, -300), move="pursuit", state="ready")
    st.put("m-aws", at=P(-50, -280), move="pursuit", state="ready")
    st.put("m-khazraj", at=P(150, -320), move="pursuit", state="ready")
    st.put("m-zubayr", at=P(-350, -400), move="pursuit", state="ready")
    st.put("m-miqdad", at=P(300, -420), move="pursuit", state="ready")
    st.put("q-prisoners", at=P(-50, -450), label="c. 70 prisoners", state="captured", by="m",
           strength_n=70, conjectural=True)
    st.put("q-camp", state="captured", by="m", frame=False)
    st.note(P(0, -30), "Amr ibn Hisham killed", "death", conjectural=True)

    # ---- 12 Aftermath
    st.step("aftermath", "The dead are buried and the prisoners taken", "14-16 March 624",
            """The Muslim dead number fourteen, six Muhajirun and eight Ansar. About seventy Meccans were killed, and their bodies
            were thrown into a well on the Mecca road. Three days after the battle Muhammad starts back for Medina with the
            captives, whom Abu Bakr's counsel saves from execution: most are ransomed, and literate ones may pay by
            teaching ten people to read and write. Badr makes Muhammad a leader to be reckoned with across Arabia.""")
    st.put("m-muhajirun", at=P(-60, 60), move="march", facing=0)
    st.put("m-aws", at=P(30, 80), move="march", facing=0)
    st.put("m-khazraj", at=P(120, 100), move="march", facing=0)
    st.put("m-zubayr", at=P(-160, 90), facing=0)
    st.put("m-miqdad", at=P(220, 110), facing=0)
    st.put("q-prisoners", at=P(30, 40), state="captured", by="m")
    st.note(P(0, -700), "Meccan dead thrown in a well", "death", conjectural=True)
    st.note(P(-150, 1200), "Return to Medina", "event", conjectural=True)

    return st.doc(
        slug="battle-of-badr", kind="battle",
        entity={"name": "Battle of Badr", "wikidata": "Q486124"},
        title="Battle of Badr", date_label="13 March 624 (17 Ramadan 2 AH)", year=624,
        intro="""In March 624, about 313 men from Medina under Muhammad met a Meccan force of roughly a thousand in the valley of
        Badr, in the Hejaz south-west of Medina. The Muslims had gone out to seize a caravan led by Abu Sufyan; the caravan
        slipped past, but the Quraysh, urged on by Amr ibn Hisham, came up to defend their honour. Muhammad placed his men at
        the well nearest the enemy and denied the Meccans the others. After duels between champions, a Meccan charge
        failed and a Muslim counter-attack broke the Quraysh within a few hours. About seventy Meccans were killed and as many
        captured, against fourteen Muslim dead. It was the first big victory of the new community of Medina.""",
        outcome="Muslim victory: about 70 Meccans killed and 70 captured against 14 Muslim dead; Muhammad's standing in Arabia rises.",
        uncertainty="""The sources describe the valley but give no coordinates for the lines, the wells, the dunes or the roads. All
        placements, the line facing and spacing, the camp, the wells and the dunes are schematic and marked conjectural; only the
        Wadi Badr course comes from OpenStreetMap. Numbers of the Quraysh vary (600 to 1,000 in the infobox, 1,300 at the start
        of the march before Banu Zuhrah left); the split of the Meccan force into three infantry bodies is an assumption.
        The accounts are late Muslim traditions with a religious frame, and the fate of Nadr and Uqba is disputed.""",
        sources=[{"title": "Battle of Badr — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Badr", "kind": "web"}],
        sides=[
            {"id": "m", "name": "Muslims of Medina", "color": "#15803d",
             "polity": {"name": "First Islamic state", "wikidata": "Q76821846"},
             "commanders": [{"name": "Muhammad", "wikidata": "Q9458", "role": "Leader"},
                            {"name": "Ali ibn Abi Talib", "wikidata": "Q39619", "role": "Standard-bearer of the Muhajirun"},
                            {"name": "Hamza ibn Abd al-Muttalib", "wikidata": "Q770033", "role": "Champion"},
                            {"name": "Sa'd ibn Mu'adh", "wikidata": "Q2002479", "role": "Standard-bearer of the Ansar"}],
             "strength": "313 men, 2 horses, 70 camels", "losses": "14 killed"},
            {"id": "q", "name": "Quraysh of Mecca", "color": "#b91c1c",
             "polity": {"name": "Quraysh", "wikidata": "Q485732"},
             "commanders": [{"name": "Amr ibn Hisham", "wikidata": "Q334995", "role": "Leader, killed"},
                            {"name": "Utba ibn Rabi'a", "wikidata": "Q3457432", "role": "Champion, killed"},
                            {"name": "Shaybah ibn Rabi'ah", "wikidata": "Q6807847", "role": "Champion, killed"}],
             "strength": "600 to 1,000 men, 100 horses, 170 camels", "losses": "c. 70 killed, c. 70 captured"},
        ],
        units=[
            {"id": "m-muhammad", "side": "m", "kind": "commander", "label": "Muhammad"},
            {"id": "m-muhajirun", "side": "m", "kind": "infantry", "label": "Muhajirun", "strength": "82"},
            {"id": "m-aws", "side": "m", "kind": "infantry", "label": "Aws", "strength": "61"},
            {"id": "m-khazraj", "side": "m", "kind": "infantry", "label": "Khazraj", "strength": "170"},
            {"id": "m-zubayr", "side": "m", "kind": "cavalry", "label": "Zubayr", "strength": "1"},
            {"id": "m-miqdad", "side": "m", "kind": "cavalry", "label": "Miqdad", "strength": "1"},
            {"id": "m-camels", "side": "m", "kind": "baggage", "label": "70 camels"},
            {"id": "m-sa", "side": "m", "kind": "commander", "label": "Sa'd ibn Mu'adh"},
            {"id": "m-hamza", "side": "m", "kind": "infantry", "label": "Hamza"},
            {"id": "m-champions", "side": "m", "kind": "infantry", "label": "Hamza, Ali, Ubayda"},
            {"id": "q-centre", "side": "q", "kind": "infantry", "label": "Quraysh centre"},
            {"id": "q-left", "side": "q", "kind": "infantry", "label": "Quraysh left"},
            {"id": "q-right", "side": "q", "kind": "infantry", "label": "Quraysh right"},
            {"id": "q-horse", "side": "q", "kind": "cavalry", "label": "100 horses", "strength": "100"},
            {"id": "q-amr", "side": "q", "kind": "commander", "label": "Amr ibn Hisham"},
            {"id": "q-aswad", "side": "q", "kind": "infantry", "label": "al-Aswad"},
            {"id": "q-champions", "side": "q", "kind": "infantry", "label": "Utba, Shayba, al-Walid"},
            {"id": "q-camp", "side": "q", "kind": "camp", "label": "Quraysh camp"},
            {"id": "q-prisoners", "side": "q", "kind": "group", "label": "c. 70 prisoners"},
        ],
        terrain=[
            {"id": "wadi", "kind": "river", "label": "Wadi Badr", "line": wadi},
            {"id": "dune-near", "kind": "hill", "label": "al-Udwatud Dunya (dune)", "area": ellipse(P(650, 300), 220, 380),
             "conjectural": True},
            {"id": "dune-far", "kind": "hill", "label": "al-Udwatul Quswa (dune)", "area": ellipse(P(650, -450), 240, 350),
             "conjectural": True},
            {"id": "jabal", "kind": "hill", "label": "Jabal al-Asfal", "area": ellipse(P(-950, 0), 350, 800), "conjectural": True},
            {"id": "palms", "kind": "woods", "label": "Date palms", "area": ellipse(P(-100, 1300), 180, 120), "conjectural": True},
            {"id": "road-medina", "kind": "road", "label": "Road to Medina", "line": [P(1800, -60), P(900, -40), P(300, 40)],
             "conjectural": True},
            {"id": "road-mecca", "kind": "road", "label": "Road to Mecca", "line": [P(1200, -2300), P(900, -1400), P(450, -700)],
             "conjectural": True},
            {"id": "well", "kind": "site", "label": "Well of Badr", "at": P(60, 100), "conjectural": True},
        ],
    )
