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
    st.step("march", "The Muslims march down from the north", "Days before 13 March",
            """Muhammad leads about 313 men out of Medina, intending to intercept a Meccan caravan, with only two horses
            and seventy camels shared in turns. The Muhajirun and the Ansar march as two bodies behind their standard-bearers
            Ali and Sa'd ibn Mu'adh, with Zubayr commanding the right flank, Miqdad the left and Qays ibn Abi Sa'sa'a the
            rear. They approach Badr from the north, since they had set out after the caravan coming down from the
            Levant toward Mecca.""")
    st.put("m-muhammad", at=P(-120, 2750), label="Muhammad")
    st.put("m-muhajirun", at=P(-100, 2600), facing=180, width=70, depth=14, label="Muhajirun",
           strength_n=82, conjectural=True)
    st.put("m-aws", at=P(-10, 2600), facing=180, width=50, depth=14, label="Aws",
           strength_n=61, conjectural=True)
    st.put("m-khazraj", at=P(100, 2600), facing=180, width=110, depth=14, label="Khazraj",
           strength_n=170, conjectural=True)
    st.put("m-zubayr", at=P(-190, 2620), facing=180, width=12, depth=5, label="Zubayr's horse",
           strength_n=1, conjectural=True)
    st.put("m-miqdad", at=P(210, 2620), facing=180, width=12, depth=5, label="Miqdad's horse",
           strength_n=1, conjectural=True)
    st.put("m-camels", at=P(0, 2840), label="Camels", conjectural=True)
    st.pin("m-muhammad", "m-muhajirun")
    st.side_move("m", "march", [P(-250, 4600), P(-180, 3600), P(-100, 2820)], "Road from the north")

    # ---- 2 Quraysh advance from the south
    st.step("quraysh-advance", "The Quraysh come up from Mecca", "Days before 13 March",
            """The Meccan army, about 1,300 strong at the outset with 100 horses, had hurried north to save the caravan. At
            al-Juhfah word came that the goods were safe, and Banu Zuhrah, some 300 men, turned for home. Amr ibn Hisham
            would not return: he wanted to hold a feast at Badr to show the Muslims and the surrounding tribes that the
            Quraysh were superior. Muhammad's own clan, Banu Hashim, also tried to leave but were threatened by Amr into
            staying. The remaining army, roughly a thousand men, approaches along the Mecca road from the south-east.""")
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
    st.note(P(1000, -2000), "c. 1,000 Quraysh, after Banu Zuhrah (c. 300) turned back", "event", conjectural=True)

    # ---- 3 Council
    st.step("council", "A council of war on the march", "By 11 March",
            """Finding that a large Meccan army is drawing near, Muhammad holds a council of war. Abu
            Bakr, Umar and Miqdad pledge support, but all three are Muhajirun, only about a third of the Muslim men of
            Medina. Muhammad wants to hear from the Ansar, who had not pledged to fight beyond their own territory, and
            Sa'd ibn Mu'adh answers for them that they will obey him in whatever he commands; the march goes on. By 11
            March both armies are about a day's march from Badr. Muhammad and Abu Bakr locate the Meccan camp, and that
            evening Ali, Zubayr and Sa'd ibn Abi Waqqas seize two Meccan water-carriers at the wells of Badr, who say they
            belong to the main Qurayshi army, not the caravan.""")
    st.note(P(-100, 2720), "Council of war on the march: the Ansar commit", "event", conjectural=True)
    st.put("m-sa", at=P(80, 2710), label="Sa'd ibn Mu'adh", conjectural=True)

    # ---- 4 the wells
    st.step("wells", "Hubab's plan: seize the nearest well", "12 March and the night after",
            """The next day the army marches on and reaches Badr before the Meccans, camping among the date palms in the
            north of the valley. Muhammad first chooses to stop at the first well he reaches. Al-Hubab ibn al-Mundhir asks
            whether this is a divine order or his own opinion; on hearing it is the latter he proposes occupying the well
            closest to the Quraysh and blocking or destroying the others. Muhammad agrees and the move is made at
            midnight, denying the Meccans water. Muhammad orders that no one attack without his word, and spends the
            night praying near a tree.""")
    st.put("m-muhajirun", at=P(-80, 250), facing=180, width=70, depth=14, move="advance")
    st.put("m-aws", at=P(10, 250), facing=180, width=50, depth=14, move="advance")
    st.put("m-khazraj", at=P(120, 250), facing=180, width=110, depth=14, move="advance")
    st.put("m-zubayr", at=P(-170, 265), move="advance")
    st.put("m-miqdad", at=P(230, 265), move="advance")
    st.put("m-camels", at=P(30, 420), move="advance")
    st.put("m-sa", at=P(10, 330), move="advance")
    st.note(P(250, 110), "The Badr well, held by the Muslims", "label", conjectural=True)

    # ---- 5 Quraysh arrival
    st.step("quraysh-arrive", "The Quraysh enter the valley at midnight", "Night, 12-13 March",
            """Rain on the night of 11 March has softened the slope the Meccans must climb. Some Meccans who go to the
            Muslim well to draw water are shot, except Hakim ibn Hizam. At midnight the Quraysh break camp and enter the
            valley from the south-east. Umayr ibn Wahb scouts the Muslims, reports about 300 men ready to fight to the last
            man, and finds no reinforcement or ambush. Dissent runs through the Meccan leadership until, according to Arab
            traditions, Amr ibn Hisham quashes it by appealing to honour and demanding blood vengeance.""", light="night")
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
            on their left and Jabal al-Asfal on their right. The Quraysh are drawn up to the south, below the muddy slope
            they must climb, with their camp behind them. Roughly 313 face about a thousand. The Muslims hold their
            ground, since Muhammad has forbidden any attack without his word.""", light="dawn")
    st.put("q-camp", at=P(450, -650), label="Quraysh camp", frame=False, conjectural=True)
    st.put("m-muhammad", at=P(-110, 420), label="Muhammad")

    # ---- 7 First duel
    st.step("aswad", "Al-Aswad and Hamza at the well", "Morning",
            """The fighting opens with a boast. Al-Aswad ibn Abd al-Asad, of Amr ibn Hisham's clan, the Banu Makhzum, swears to drink from
            the Muslim well or destroy it or die. Hamza ibn Abd al-Muttalib steps out to meet him; Hamza cuts his leg,
            then strikes again and kills him close to the water.""")
    st.put("q-aswad", at=P(230, -60), facing=0, width=6, depth=6, label="al-Aswad",
           strength_n=1, conjectural=True)
    st.put("m-hamza", at=P(235, 200), facing=180, width=6, depth=6, label="Hamza",
           strength_n=1, conjectural=True)
    st.put("q-aswad", at=P(228, 82), move="advance", state="engaged")
    st.put("m-hamza", at=P(232, 96), move="advance", state="engaged")
    st.note(P(230, 89), "Hamza kills al-Aswad", "death", conjectural=True)

    # ---- 8 Three champions
    st.step("champions", "The champions' duels", "Morning",
            """Utba ibn Rabi'a, his brother Shayba and his son al-Walid come out in armour. They refuse three Ansar volunteers,
            wishing to fight their own tribesmen, so Hamza, Ubayda ibn al-Harith and Ali go out against them. All three
            Meccan champions are killed, but Ubayda is gravely wounded; Ali and Hamza carry him back to the Muslim lines,
            and he dies later.""")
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
            """Arrows fly from both sides, more single combats follow, most of them won by the Muslims, and then the Meccans
            take the offensive and charge up the slope on the soaked ground. Muhammad prays with his hands stretched toward
            the qibla until his cloak falls from his shoulders and Abu Bakr puts it back, while the Muslims wait for his
            word, under his strict order that no one begin an attack without it.""")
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
            """Muhammad gives the order, throwing a handful of pebbles at the Meccans, probably a traditional Arabian gesture,
            and shouting "Defaced be those faces!" The Muslims answer "O thou whom God hath made victorious, slay!" and
            rush the Qurayshi lines. The Meccans, understrength and unenthusiastic about fighting, promptly break and
            run.""")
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
    st.put("m-miqdad", at=P(250, 65), move="charge", state="engaged")
    st.note(P(0, 70), "Muhammad throws the pebbles; counter-attack", "clash", conjectural=True)

    # ---- 11 Rout
    st.step("rout", "The Meccans break and flee", "Midday-early afternoon",
            """The Quraysh line breaks and the army flees. Amr ibn Hisham, Umayya ibn Khalaf and other leaders are killed and
            some seventy men are taken prisoner. Nadr ibn al-Harith and Uqba ibn Abi Mu'ayt also die: some sources say
            they fell in the fighting and were buried in a pit, while Safiur Rahman al-Mubarakpuri writes that they were
            taken prisoner and executed by Ali. The whole fight lasts only a few hours and is over by the early
            afternoon.""")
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
    st.note(P(0, -30), "Amr ibn Hisham killed", "death", conjectural=True)

    # ---- 12 Aftermath
    st.step("aftermath", "The dead and the prisoners", "Days after the battle",
            """The Muslim dead number fourteen, six Muhajirun and eight Ansar. About seventy Meccans were killed, and their bodies
            were thrown into a well at the end of the road to Mecca. Three days after the battle Muhammad starts back for
            Medina with the captives. Umar wants them executed, but Muhammad accepts Abu Bakr's advice to ransom them: most
            are released for ransom, and literate ones may pay by teaching ten people to read and write. Badr turns
            Muhammad from a Meccan outcast into the leader of a new community and city-state at Medina.""")
    st.put("m-muhajirun", at=P(-60, 60), move="march", facing=0)
    st.put("m-aws", at=P(30, 80), move="march", facing=0)
    st.put("m-khazraj", at=P(120, 100), move="march", facing=0)
    st.put("m-zubayr", at=P(-160, 90), facing=0)
    st.put("m-miqdad", at=P(220, 110), facing=0)
    st.put("q-prisoners", at=P(30, 40), state="captured", by="m")
    st.note(P(450, -720), "Meccan dead thrown in a well", "death", conjectural=True)
    st.note(P(-150, 1200), "Return to Medina", "event", conjectural=True)

    return st.doc(
        slug="battle-of-badr", kind="battle",
        entity={"name": "Battle of Badr", "wikidata": "Q486124"},
        title="Battle of Badr", date_label="13 March 624 (17 Ramadan 2 AH)", year=624,
        intro="""In March 624, about 313 men from Medina under Muhammad met a Meccan force of roughly a thousand in the valley of
        Badr, in the Hejaz region of present-day Saudi Arabia. The Muslims had gone out to seize a caravan led by Abu Sufyan; the caravan
        slipped past, but the Quraysh, urged on by Amr ibn Hisham, marched on to Badr to show that they were superior.
        Muhammad placed his men at
        the well nearest the enemy and denied the Meccans the others. After duels between champions, a Meccan charge
        failed and a Muslim counter-attack broke the Quraysh within a few hours. About seventy Meccans were killed and as many
        captured, against fourteen Muslim dead. It was the first large-scale battle between the Muslims and the Quraysh,
        and the victory strengthened Muhammad's position.""",
        outcome="Muslim victory: about 70 Meccans killed and 70 captured against 14 Muslim dead; Muhammad's standing in Arabia rises.",
        uncertainty="""No exact positions are recorded for the lines, wells, dunes, roads or the council; all
        placements, the three Meccan bodies and their horse are schematic, as are the morning hours. The Muslims came
        from the north, or in one account from the east. Muslim strength is 313 to 317 (313 generally
        accepted); Meccan strength as about
        1,300 or about 1,000 at the muster, and near Badr as nearly 1,000, 600 to 1,000 or 900 to 1,000. Traditional Muslim sources, followed by Ramadan, say Abu Sufyan's spies warned him; Watt argues that, as
        the Meccan army took a week to reach Badr, he must have sent for help before the Muslim preparations began. The
        duels are told differently: Ali kills al-Walid and Hamza Shayba, with Hamza and Ali finishing Utba after Ubayda
        is wounded; or Hamza kills Utba, and Ubayda, wounded by Shayba, kills him; or, in a hadith from Ali in Sunan Abi
        Dawud, Hamza faces Utba and Ali Shayba while Ubayda and al-Walid wound each other. Ubayda died later of a
        disease, or of his wound at al-Safra. Some say Nadr and Uqba fell in the fighting; al-Mubarakpuri, that they were
        executed as captives. All knowledge of the battle comes from Islamic accounts compiled after it,
        some from the 8th century, and some historians consider its historicity debatable for lack of other
        evidence. Islamic tradition credits the victory to divine intervention, other accounts to Muhammad's
        strategy.""",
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
            {"id": "dune-near", "kind": "hill", "label": "al-Udwatud Dunya (dune)", "area": ellipse(P(490, 110), 230, 210),
             "conjectural": True},
            {"id": "dune-far", "kind": "hill", "label": "al-Udwatul Quswa (dune)", "area": ellipse(P(580, -430), 220, 260),
             "conjectural": True},
            {"id": "jabal", "kind": "hill", "label": "Jabal al-Asfal", "area": ellipse(P(-950, 0), 350, 800), "conjectural": True},
            {"id": "palms", "kind": "woods", "label": "Date palms", "area": ellipse(P(-100, 1300), 180, 120), "conjectural": True},
            {"id": "road-medina", "kind": "road", "label": "Road to Medina", "line": [P(1800, -160), P(900, -140), P(320, -125)],
             "conjectural": True},
            {"id": "road-mecca", "kind": "road", "label": "Road to Mecca", "line": [P(1200, -2300), P(900, -1400), P(450, -700)],
             "conjectural": True},
            {"id": "well", "kind": "site", "label": "Well of Badr", "at": P(250, 110), "conjectural": True},
        ],
    )
