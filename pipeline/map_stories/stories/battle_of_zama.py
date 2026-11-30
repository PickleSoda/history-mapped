"""Battle of Zama, 19 October 202 BC (date per Wikidata) — map story builder.

Anchors: the article places the field on the Draa el Metnan, a flat area south of Sicca (El Kef, P625 8.7, 36.16667).
Its distance is not given, so the field centre is a nominal 8 km due south of El Kef (the Wikidata/DB point,
9.449, 36.299, lies ~67 km east-north-east of El Kef and is not used). Terrain and the north-south axis are conjectural.
Orientation: Romans in the north facing south; Carthaginians in the south facing north. Roman right (Masinissa,
Numidians) = west; Roman left (Laelius) = east; Hannibal's Numidian cavalry on his left = west, facing Masinissa;
African cavalry on his right = east, facing Laelius. Carthaginian third line stood about 200 m behind the second.
Sources: Wikipedia, Battle of Zama (Polybius and Livy via the article).
"""
from pipeline.map_stories.geo import arc, ellipse, offset
from pipeline.map_stories.layout import Story, local_frame, screen, facing_off

SICCA = (8.7, 36.16667)
ANCHOR = tuple(offset(SICCA, east=0, north=-8000))
P = local_frame(ANCHOR)

PLAIN = ellipse(P(0, 0), 2900, 1400)
CAMP_R = ellipse(P(-200, 1700), 500, 250)
CAMP_C = ellipse(P(200, -1550), 500, 250)


def build() -> dict:
    st = Story()

    # Step 1
    st.step("roman-lines", "Scipio draws up his legions", None,
        """Scipio brings his army out of its camp onto the open plain. The legionary heavy infantry stands in the
        centre in three ranks: hastati in front, principes behind them and triarii last. Unlike the usual
        chessboard pattern, each maniple of principes sits directly behind a maniple of hastati, which leaves
        broad lanes through the line. The velites, the light infantry, fill those lanes. Masinissa's Numidian horse
        takes the right, Laelius's Roman and allied horse the left.""")
    st.put("r-hastati", at=P(0, 520), facing=180, width=1800, depth=50, state="ready")
    st.put("r-principes", at=P(0, 630), facing=180, width=1800, depth=50)
    st.put("r-triarii", at=P(0, 740), facing=180, width=1800, depth=50)
    st.put("r-velites", screen(st.pl("r-hastati"), gap=40, depth=10))
    st.put("r-masinissa", at=P(-1400, 520), facing=180, width=800, depth=70)
    st.put("r-laelius", at=P(1300, 520), facing=180, width=500, depth=60)
    st.put("r-numid-inf", at=P(-1400, 650), facing=180, width=700, depth=60, conjectural=True)
    st.put("r-scipio", at=P(0, 800), facing=180)
    st.pin("r-scipio", "r-triarii")

    # Step 2
    st.step("carthage-lines", "Hannibal's three lines", None,
        """Hannibal, who has had no time to weld his three armies together, keeps them apart. In front stand eighty
        elephants, spaced about 30 metres apart, with a screen of slingers, archers and javelin-men behind them.
        Next come the veterans of Mago's army, then Carthaginians and other Africans, either dispirited survivors
        of earlier campaigns or raw recruits, and about 200 metres further back the men brought home from Italy.
        His Numidian cavalry faces Masinissa on the left and African horse faces Laelius on the right.""")
    st.put("c-elephants", at=P(0, -330), facing=0, width=1800, depth=20, state="ready")
    st.put("c-skirm", at=P(0, -390), facing=0, width=1800, depth=12)
    st.put("c-line1", at=P(0, -480), facing=0, width=1800, depth=50)
    st.put("c-line2", at=P(0, -590), facing=0, width=1800, depth=50)
    st.put("c-line3", at=P(0, -820), facing=0, width=2100, depth=60)
    st.put("c-cav-num", at=P(-1400, -480), facing=0, width=800, depth=70)
    st.put("c-cav-afr", at=P(1300, -480), facing=0, width=700, depth=60)
    st.put("c-hannibal", at=P(0, -900), facing=0)
    st.pin("c-hannibal", "c-line3")

    # Step 3
    st.step("skirmish", "Javelins on the Numidian flank", None,
        """The armies advance. On the Roman right the two bodies of Numidian horse send out detachments that hurl
        javelins and then pull back; Lazenby calls the skirmishing desultory. Hannibal then gives the order that
        sets the battle moving. The elephants charge the Roman infantry, and his first two lines move forward
        in support.""")
    st.put("c-cav-num", facing=0, at=P(-1400, -380), move="advance", state="engaged")
    st.put("r-masinissa", facing_off(st.pl("c-cav-num"), depth=70, gap=10, facing=180), state="engaged")
    st.put("c-elephants", at=P(0, -150), move="advance")
    st.put("c-skirm", at=P(0, -210), move="advance")
    st.put("c-line1", at=P(0, -300), move="advance")
    st.put("c-line2", at=P(0, -410), move="advance")

    # Step 4
    st.step("elephants", "The elephants are met", None,
        """The velites run forward into the gap, throw javelins at the animals and fall back into the lanes. The
        Roman horns blare, and perhaps weapons beat on shields. Some elephants shy at the noise. Most of the rest
        stampede into the lanes, where javelins strike their flanks and those that emerge behind the army are
        hunted down. Some charge into the hastati and cause heavy casualties before they are driven off.""")
    st.put("r-velites", at=P(0, 330), move="advance", state="engaged")
    st.put("c-elephants", at=P(0, 330), move="charge", state="engaged", width=1700)
    st.put("r-hastati", state="engaged")
    st.note(P(0, 690), "Elephants lost in the lanes", "event")

    # Step 5
    st.step("cavalry-flight", "Both wings of cavalry drive off the enemy", None,
        """Terrified elephants on the Carthaginian left stampede through their own Numidian horse. Masinissa
        seizes the moment and charges, and the broken squadrons flee with his men on their heels. On the other
        wing elephants that balked at the infantry turn on Laelius's horse and are wounded by javelins, then
        they crash into the Carthaginian cavalry. Laelius charges as well. Both Roman horse wings gallop away in
        pursuit, leaving the infantry to fight on alone.""")
    st.put("c-elephants", state="routed")
    st.put("c-cav-num", at=P(-2300, -900), move="rout", state="routed", frame=False)
    st.put("r-masinissa", at=P(-2250, -780), move="pursuit", facing=225, state="engaged", frame=False)
    st.put("c-cav-afr", at=P(2200, -1000), move="rout", state="routed", frame=False)
    st.put("r-laelius", at=P(2150, -880), move="pursuit", facing=135, state="engaged", frame=False)
    st.put("r-numid-inf", at=P(-1400, 650), state="ready")

    # Step 6
    st.step("first-clash", "Hastati against the first line", None,
        """With the wings empty, all three Roman lines and the first two Carthaginian lines advance, while
        Hannibal's veterans stay where they are. The two front lines crash together in hard hand-to-hand fighting.
        Roman weapons and organisation tell, and despite further losses among the hastati the Carthaginian first
        line breaks. The second line will not let the fugitives through, and they have to slip round its flanks.
        Many rally there and lengthen the second line's ends.""")
    st.hide("c-elephants")
    st.hide("r-velites")
    st.hide("c-skirm")
    st.put("c-line1", at=P(0, 100), move="advance", state="engaged", facing=0)
    st.put("r-hastati", facing_off(st.pl("c-line1"), depth=50, gap=4, facing=180), state="engaged", move="attack")
    st.put("c-line2", at=P(0, -80), move="advance", state="ready")
    st.put("r-principes", at=P(0, 380), move="advance")
    st.put("r-triarii", at=P(0, 500), move="advance")
    st.put("c-line3", at=P(0, -820))

    # Step 7
    st.step("second-line", "The second line pushes the Romans back", None,
        """The hastati, already bloodied, now meet the Carthaginian and African spearmen of the second line, who
        fight fiercely and drive them back in disorder. The Romans have to commit the principes. They steady the
        line and at last break the second line, whose men flee, pursued impetuously by the hastati. Hannibal does
        not send his third line forward, and the ground between is slippery with corpses.""")
    st.hide("c-line1")
    st.put("c-line2", at=P(0, -20), state="engaged", move="advance")
    st.put("r-hastati", at=P(0, 130), state="wavering")
    st.put("r-principes", facing_off(st.pl("c-line2"), depth=50, gap=4, facing=180), state="engaged", move="attack")
    st.note(P(0, 40), "Ground choked with the dead", "label")

    # Step 8
    st.step("recall", "Scipio recalls his men", None,
        """Scipio sees a potential trap. Bugles recall the pursuing hastati, who are disciplined enough to break
        off the chase, and the Romans re-form. Hannibal's rested veterans form a longer
        line that overlaps the Roman formation at both ends, so the hastati form up in the centre while the
        principes and triarii move out to each side to make a single line of the same length. There is a long
        pause, in which the Carthaginians rally survivors of their first two lines to lengthen their own line.""")
    st.put("c-line2", state="routed", at=P(0, -250), move="retreat")
    st.put("r-hastati", at=P(0, 280), facing=180, width=700, state="ready", move="back_water")
    st.put("r-principes", at=P(-750, 280), facing=180, width=800, state="ready", move="flank")
    st.put("r-triarii", at=P(750, 280), facing=180, width=800, state="ready", move="flank")
    st.pin("r-scipio", "r-hastati")
    st.put("c-line3", at=P(0, -80), width=2300, state="ready", move="advance")

    # Step 9
    st.step("last-clash", "The last fresh Carthaginian line", None,
        """The two heavy lines, now roughly equal in men, charge each other, in Polybius's words "with the greatest
        fire and fury". Hannibal's soldiers are fresh and veterans of many years. Many of the Romans are tired, but
        their two victories that day would have lifted their spirits. Their line is thinner, so they can no longer feed
        fresh men into the fight. Lazenby calls it "a grim business"; for some time neither side gains the
        advantage.""")
    st.hide("c-line2")
    st.put("c-line3", at=P(0, 20), facing=0, state="engaged", move="attack")
    st.put("r-hastati", facing_off(st.pl("c-line3"), depth=40, gap=4, facing=180, width=700), state="engaged")
    st.put("r-principes", at=P(-750, 70), facing=180, state="engaged")
    st.put("r-triarii", at=P(750, 70), facing=180, state="engaged")
    st.note(P(0, 120), "Even, grinding fight", "clash")

    # Step 10
    st.step("cavalry-return", "The cavalry come back", None,
        """Masinissa and Laelius ride back from their pursuit, apparently at about the same moment. With the
        Carthaginian infantry fiercely engaged to their front, nothing can prevent the horse from falling on their
        rear. Both wings crash into the rear of the line. Philip Sabin writes that they arrived "in the nick of
        time".""")
    st.put("r-masinissa", at=P(-650, -50), facing=0, state="engaged", move="charge", frame=True)
    st.put("r-laelius", at=P(700, -45), facing=0, state="engaged", move="charge", frame=True)
    st.hide("c-cav-num")
    st.hide("c-cav-afr")

    # Step 11
    st.step("rout", "The Carthaginian line collapses", None,
        """Attacked from front and rear, the line collapses and there is a great massacre. Polybius counts 20,000
        Carthaginians killed and as many taken prisoner, which accounts for the whole army. Hannibal is one of the few who escape, and
        he makes for the main Carthaginian base at Hadrumetum.""")
    st.put("c-line3", state="destroyed", at=P(0, 20))
    st.put("c-hannibal", at=P(1500, -1300), move="retreat", facing=105, state="ready")
    st.put("r-hastati", state="ready")
    st.put("r-principes", state="ready")
    st.put("r-triarii", state="ready")
    st.note(P(0, -120), "A great slaughter and thousands captured", "death")

    return st.doc(
        slug="battle-of-zama", kind="battle",
        entity={"name": "Battle of Zama", "wikidata": "Q200056"},
        title="Battle of Zama", date_label="19 October 202 BC", year=-202,
        intro="""In 202 BC, on open ground in what is now Tunisia, Scipio and Hannibal fought the battle that made
        Carthage capitulate in the Second Punic War. Scipio had carried the war to Africa and repeatedly beaten the
        Carthaginians and their Numidian allies. Carthage recalled Hannibal from Italy. Hannibal lacked both time
        and cavalry that could match the Numidians who had come over to Scipio under Masinissa. His army was a
        patchwork of the survivors of three different forces. He marched inland from his base at Hadrumetum for five
        days and camped about three kilometres from the Roman army, which all but guaranteed a battle. The field is
        generally, but not universally, placed on a flat area south of Sicca, modern El Kef. The Carthaginians had
        more men and 80 war elephants, but the Romans were stronger in cavalry. The day was decided when the Roman
        cavalry, back from chasing off Hannibal's horsemen, fell on the rear of his last infantry line.""",
        outcome="Decisive Roman victory; Carthage capitulated and in spring 201 BC accepted a peace dictated by Rome, ending the Second Punic War.",
        uncertainty="""The exact site is disputed. It is generally placed on the Draa el Metnan, a flat area south of
        Sicca (El Kef); Livy puts Scipio's camp, near which the battle was fought, at Naraggara (Sakiet Sidi Youssef)
        on the Tunisia-Algeria border. The position of the field, the north-south line of the armies, the camps, the
        depths of the formations and the distances between the lines, apart from the 200 metres in front of
        Hannibal's third line, are reconstructions. Roman strength is given as about 40,000 (Nigel Bagnall) or as
        29,000 or 30,000 (most modern historians). Most give the Carthaginians 40,000, following Polybius; Appian's
        50,000 is discounted by many. Hannibal's third line is variously estimated at 12,000, 15,000-20,000 or
        20,000; the second line's strength is not known. The ancient sources do not say what the 6,000 Numidian
        infantry did. Most modern accounts put the elephants in front of the Carthaginian light infantry; José Lago
        has the light infantry in front of and between them until they charged. Bagnall suggests the second line's
        withdrawal was more deliberate than the ancient sources portray, and Taylor believes Hannibal hoped the
        Romans would rush forward into a prepared envelopment.""",
        sources=[{"title": "Battle of Zama — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Zama", "kind": "web"},
                 {"title": "Zama (Tunisia) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Zama_(Tunisia)", "kind": "web"}],
        sides=[
            {"id": "r", "name": "Rome", "color": "#b91c1c",
             "polity": {"name": "Roman Republic", "wikidata": "Q17167"},
             "commanders": [{"name": "Scipio Africanus", "wikidata": "Q2253", "role": "Roman commander"}],
             "strength": "c. 29,000-30,000 (most modern historians) or 40,000 (Nigel Bagnall); 6,100 cavalry", "losses": "1,500 killed (Polybius); many wounded"},
            {"id": "c", "name": "Carthage", "color": "#1d4ed8",
             "polity": {"name": "Ancient Carthage", "wikidata": "Q2429397"},
             "commanders": [{"name": "Hannibal", "wikidata": "Q36456", "role": "Carthaginian commander"}],
             "strength": "c. 40,000 (most modern historians, after Polybius) or 50,000 (Appian); 4,000 cavalry, 80 elephants",
             "losses": "20,000 killed, 20,000 captured (Polybius)"},
        ],
        units=[
            {"id": "r-hastati", "side": "r", "kind": "heavy_infantry", "label": "Hastati"},
            {"id": "r-principes", "side": "r", "kind": "heavy_infantry", "label": "Principes"},
            {"id": "r-triarii", "side": "r", "kind": "heavy_infantry", "label": "Triarii"},
            {"id": "r-velites", "side": "r", "kind": "light_infantry", "label": "Velites"},
            {"id": "r-masinissa", "side": "r", "kind": "light_cavalry", "label": "Masinissa's Numidians", "strength": "c. 4,000"},
            {"id": "r-laelius", "side": "r", "kind": "cavalry", "label": "Laelius's cavalry", "strength": "c. 1,500"},
            {"id": "r-numid-inf", "side": "r", "kind": "light_infantry", "label": "Numidian foot", "strength": "c. 6,000"},
            {"id": "r-scipio", "side": "r", "kind": "commander", "label": "Scipio"},
            {"id": "c-skirm", "side": "c", "kind": "light_infantry", "label": "Slingers, archers, javelins"},
            {"id": "c-elephants", "side": "c", "kind": "elephants", "label": "War elephants", "strength": "80"},
            {"id": "c-line1", "side": "c", "kind": "heavy_infantry", "label": "First line (Mago's army)"},
            {"id": "c-line2", "side": "c", "kind": "heavy_infantry", "label": "Second line (Carthaginians and Africans)"},
            {"id": "c-line3", "side": "c", "kind": "heavy_infantry", "label": "Third line (Italy veterans)"},
            {"id": "c-cav-num", "side": "c", "kind": "light_cavalry", "label": "Numidian cavalry"},
            {"id": "c-cav-afr", "side": "c", "kind": "cavalry", "label": "African cavalry"},
            {"id": "c-hannibal", "side": "c", "kind": "commander", "label": "Hannibal"},
        ],
        terrain=[
            {"id": "plain", "kind": "field", "label": "Plain (Draa el Metnan?)", "area": PLAIN, "conjectural": True},
            {"id": "camp-r", "kind": "camp", "label": "Roman camp", "area": CAMP_R, "conjectural": True},
            {"id": "camp-c", "kind": "camp", "label": "Carthaginian camp", "area": CAMP_C, "conjectural": True},
            {"id": "sicca", "kind": "town", "label": "Sicca (El Kef)", "at": list(SICCA)},
        ],
    )
