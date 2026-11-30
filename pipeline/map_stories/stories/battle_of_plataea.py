"""Battle of Plataea, 27/28 August 479 BC — map story builder.

Anchors: ANCHOR (23.33, 38.24) is the field north of Mount Cithaeron; Plataea, Erythrae (Erythres),
Hysiae from `places`; the Asopos is the OSM river line. Greeks face north (Spartans/Tegeans on the east
right wing, Athenians on the west left); Persians face south from the north bank of the Asopos, the
Persian left wing (Persians, Sacae) opposite the Spartans, Boeotians opposite the Athenians.
Positions of the second Greek position, the "island", the Gargaphian spring, the temples of Hera and
Demeter and the final lines are scholarly reconstructions (Burn, Konecny, Lazenby) and so conjectural.
Sources: Herodotus 9 as summarised in the Wikipedia article "Battle of Plataea" and its cited historians.
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, deploy_line, local_frame

ANCHOR = (23.33, 38.24)
P = local_frame(ANCHOR)

ASOPOS = [[23.45078, 38.2644], [23.44697, 38.26627], [23.44157, 38.26482], [23.43353, 38.26891], [23.42702, 38.26809], [23.4252, 38.26564], [23.41915, 38.2683], [23.40222, 38.26507], [23.3834, 38.269], [23.37944, 38.26843], [23.37863, 38.26628], [23.36461, 38.26007], [23.36067, 38.25961], [23.35198, 38.26283], [23.34469, 38.26007], [23.33395, 38.26026], [23.33035, 38.26168], [23.32496, 38.26821], [23.31878, 38.27112], [23.30655, 38.26996], [23.27986, 38.25972], [23.25706, 38.25922], [23.24961, 38.25583], [23.2311, 38.25941], [23.22119, 38.25563], [23.20424, 38.26026], [23.1968, 38.25994], [23.18202, 38.26507], [23.17769, 38.26404], [23.16092, 38.2713], [23.15121, 38.27312], [23.14964, 38.27137], [23.1337, 38.28174]]

CAMP = ellipse(P(-1500, 4300), 1700, 360)
ISLAND = ellipse(P(-5200, 400), 900, 260)
CITH = [P(-9500, -3500), P(-6000, -3900), P(-2500, -3300), P(1500, -3000), P(3500, -3200)]

SP_FINAL = dict(left=P(-2700, -200), right=P(-1300, -200))
SPRING = P(-6300, -1000)
HERA = P(-5100, -1400)
DEMETER = P(-1800, -700)


def build() -> dict:
    st = Story()

    # 1 -------------------------------------------------------------------------------------------
    st.step("arrival", "Two armies face the Asopos", "Late July to mid-August 479 BC", """
        Mardonius pulled out of ravaged Attica and fortified a camp on the north bank of the Asopos in
        Boeotia, on ground that suited his horsemen. The allied Greeks crossed Cithaeron by the passes
        and took up a line on the high foothills from Erythrae toward Hysiae, camped in the order in
        which they would stand in the phalanx: Athenians on the left, Spartans and Tegeans on the right.
        Four kilometres of plain and the river lay between them, and the Greeks refused to come down.
    """)
    st.place(deploy_line(P(-2300, -2300), P(1800, -2300),
             [("g-athens", 3), ("g-megara", 0.7), ("g-centre", 4), ("g-tegeans", 1.2), ("g-spartans", 3)],
             depth=30))
    st.put("g-pausanias", at=offset(P(900, -2300), north=-80))
    st.pin("g-pausanias", "g-spartans")
    st.put("g-baggage", at=P(-800, -3700), width=500, depth=60, facing=0)
    st.place(deploy_line(P(2400, 3100), P(-2600, 3100),
             [("p-persians", 3), ("p-medes", 2), ("p-eastern", 2), ("p-boeotians", 1.7)], depth=40))
    st.put("p-cavalry", at=P(2800, 2200), facing=180, width=900, depth=60)
    st.put("p-theban-cav", at=P(-3800, 2300), facing=180, width=500, depth=40)
    st.put("p-artabazos", at=P(-200, 3900), facing=180, width=900, depth=70)
    st.put("p-camp", at=P(-1500, 4300), facing=180, width=1000, depth=200)
    st.put("p-mardonius", at=P(1500, 3300))
    st.pin("p-mardonius", "p-persians")
    st.put("p-masistius", at=P(2800, 2000))
    st.pin("p-masistius", "p-cavalry")

    # 2 -------------------------------------------------------------------------------------------
    st.step("harassment", "Cavalry probe the Greek line", "Early in the stand-off",
            """
        Mardonius sent his cavalry across the river in hit-and-run attacks. The Greeks held their high
        ground, but the Persians, perhaps on a reconnaissance patrol, had noticed a gap on the western
        flank: the Megarians, posted at the foot of a cliff on ground the horsemen could reach, about a
        kilometre from the western end of the line, with some 250 metres of their 400-metre front
        exposed. Masistius led horsemen in continuous waves against them, and the Megarians sent word
        that they would give way unless relieved.
    """)
    st.put("p-cavalry", at=P(-1100, -1500), facing=0, width=700, depth=60, move="attack", state="engaged")
    st.put("g-megara", state="engaged")
    st.note(P(-1000, -1800), "Cavalry waves on the Megarians", "clash")

    # 3 -------------------------------------------------------------------------------------------
    st.step("masistius", "Masistius falls", "Early in the stand-off",
            """
        Three hundred Athenian hoplites under Olympiodoros, with archers behind them, took the Megarians'
        place. An Athenian arrow struck Masistius' horse and threw him down by the Athenian line. His
        scale armour turned the first blows, until a soldier stabbed him in the eye. The Persians tried to carry the
        body away and were beaten off as more Greek infantry came up, and the horsemen withdrew in
        mourning. The corpse was driven past the Greek lines on a cart, and the heartened army moved
        westward to better-watered ground nearer the river.
    """)
    st.put("g-olympiodoros", at=P(-1000, -2050), facing=0, width=120, depth=30, state="engaged")
    st.put("p-cavalry", at=P(-1000, -1450), state="wavering", move="retreat")
    st.put("g-megara", at=P(-1250, -2650), state="ready", move="retreat")
    st.put("p-masistius", state="killed")
    st.note(P(-1000, -1650), "Masistius killed", "death")

    # 4 -------------------------------------------------------------------------------------------
    st.step("second-position", "The Greeks shift west; eight days of waiting", "After the skirmish: eight days",
            """
        The Greeks moved, still on higher ground, to a more defensible and better-watered position
        nearer the Asopos, about five kilometres west by Andrew Robert Burn's estimate. Mardonius
        answered by bringing his army west up to the river and drawing it up in a line some five
        kilometres long, Persians on his left against the Spartans and Tegeans, Boeotians and other
        Greek allies on the right. For eight days neither army attacked. Herodotus blames bad omens;
        the seers on both sides foretold victory to the defender and defeat to whoever crossed the
        Asopos, and Konecny argues that each side was waiting for the other to attack first.
    """)
    st.hide("g-olympiodoros")
    st.hide("p-masistius")
    st.place(deploy_line(P(-8000, 1000), P(-3800, 1000),
             [("g-athens", 3), ("g-megara", 0.6), ("g-centre", 3.4), ("g-tegeans", 1.2), ("g-spartans", 3)],
             depth=30), move="march", state="ready")
    st.put("g-amompharetus", at=P(-3800, 1120), facing=0, width=100, depth=30)
    st.put("g-baggage", at=P(-4500, -3700), move="march")
    st.place(deploy_line(P(-2800, 2900), P(-7800, 2900),
             [("p-persians", 3), ("p-medes", 2), ("p-eastern", 2), ("p-boeotians", 1.7)], depth=40),
             move="march")
    st.put("p-cavalry", at=P(-2300, 2400), facing=180, width=900, depth=60, state="ready", move="march")
    st.put("p-theban-cav", at=P(-8300, 2700), state="ready", move="march")
    st.put("p-camp", at=P(-1500, 4300))
    st.put("p-artabazos", at=P(-4000, 3800), move="march")

    # 5 -------------------------------------------------------------------------------------------
    st.step("raids", "The cavalry cut supplies and water", "From the eighth day",
            """
        Mardonius posted a lookout on the Cithaeron passes and sent his horse out at night. They fell
        on a Greek supply convoy and halted the supply lines, and for the next two days they kept
        attacking the army. Another raid blocked the Gargaphian spring, the one source of water the
        army could use, since the river was within reach of Persian arrows; the spring probably lay
        behind the Greek line. After twelve days at this position, short of food and with their water cut off, the
        Greeks decided to pull back by night to a stretch of ground in front of Plataea called the
        island.
    """)
    st.put("p-cavalry", at=SPRING, facing=270, width=700, depth=60, move="flank",
           via=[P(-9200, 1300), P(-8800, -900)], state="engaged", conjectural=True)
    st.put("g-baggage", state="engaged")
    st.note(SPRING, "Gargaphian spring blocked", "event", conjectural=True)

    # 6 -------------------------------------------------------------------------------------------
    st.step("night-retreat", "The night retreat goes wrong", "Night, day 13",
            """
        The plan was for the centre to shift to the island and for the Spartans and Tegeans on the
        right to go back to the Cithaeron passes and bring the stranded convoys to the new position.
        The centre contingents moved off late at night and, perhaps because they did not know the
        ground, overshot the island by nearly two kilometres and halted at the temple of Hera.
        Amompharetus, a Spartan commander, refused to retreat, thinking it cowardly, and the Spartans
        and Tegeans had not begun to move by daybreak. The Athenians and Plataeans, their path blocked
        by the scattered centre, sent to Pausanias for new orders.
    """, light="night")
    st.put("g-centre", at=HERA, facing=0, width=1500, depth=40, move="retreat", state="wavering", conjectural=True)
    st.put("g-megara", at=P(-5900, -1650), facing=0, move="retreat", state="wavering", conjectural=True)
    st.put("p-cavalry", at=P(-6000, 2600), facing=180, width=900, depth=60, move="retreat", state="ready",
           via=[P(-8800, -900), P(-9200, 1300)], conjectural=True)
    st.note(HERA, "Centre overshoots to Hera temple", "event", conjectural=True)
    st.note(P(-3800, 1400), "Amompharetus will not go", "event")

    # 7 -------------------------------------------------------------------------------------------
    st.step("dawn", "Dawn: Pausanias marches", "Dawn, 27 or 28 August",
            """
        At first light the Persian horse began to move up, but with Amompharetus' men still in sight on
        the ridge they did not rush, and when they reached the Greek position they found it abandoned.
        Pausanias had marched the Spartans and Tegeans east, three kilometres to the north of modern
        Erythres, as far as the temple of Demeter, and Amompharetus' lochos withdrew from the ridge to
        join them. The Athenians, ordered to the passes, began moving only after dawn. Mardonius
        hurried the Persians south from the river, and the scattered centre started to converge.
    """, light="dawn")
    st.put("g-tegeans", at=P(-2300, -200), width=330, facing=0, depth=30, move="march", state="ready", conjectural=True)
    st.put("g-spartans", at=P(-1650, -200), width=980, facing=0, depth=30, move="march", state="ready", conjectural=True)
    st.put("g-amompharetus", at=P(-1000, -150), width=100, move="march", conjectural=True)
    st.put("g-athens", at=P(-4600, -700), facing=0, width=1300, depth=30, move="march", conjectural=True)
    st.put("g-centre", at=P(-4700, -1200), move="march", state="wavering", conjectural=True)
    st.put("g-megara", at=P(-5700, -1250), move="march", state="wavering", conjectural=True)
    st.put("p-persians", at=P(-1700, 1500), facing=180, width=1500, depth=60, move="march", conjectural=True)
    st.put("p-cavalry", at=P(-3000, 400), facing=180, width=1400, depth=60, move="attack", state="engaged")
    st.put("p-medes", at=P(-3500, 2400), move="march")
    st.put("p-eastern", at=P(-5300, 2400), move="march")
    st.put("p-boeotians", at=P(-4500, 1400), facing=180, width=1700, depth=50, move="march", conjectural=True)
    st.put("p-theban-cav", at=P(-5800, 600), facing=180, width=600, depth=40, move="march", conjectural=True)
    st.hide("p-artabazos")
    st.put("p-artabazos", at=P(-4000, 3600), facing=180, width=900, depth=70, move="march", conjectural=True)

    # 8 -------------------------------------------------------------------------------------------
    st.step("shield-wall", "Arrows against the Spartan line", "Battle day",
            """
        The Greeks set up their shields along their front and fought the Persian cavalry. When the
        Persian foot came up, not in formation but forming a line opposite the phalanx, the horsemen
        drew off to rest their mounts and rearm. The Persians raised a shield wall a short distance
        from the Greeks, and their archers shot from behind it; the lines of the Immortals were probably ten deep.
        According to Herodotus, Pausanias would not advance until the omens were good, and as Greek
        soldiers fell under the arrows the Tegeans began to run at the Persian lines.
    """)
    st.put("g-tegeans", at=P(-2300, -200), width=330, facing=0, depth=30)
    st.put("g-spartans", at=P(-1650, -200), width=980, facing=0, depth=30, state="ready")
    st.put("p-persians", at=P(-1950, 100), facing=180, width=1500, depth=60, move="advance", state="ready", conjectural=True)
    st.put("p-cavalry", at=P(-300, 700), facing=180, width=1000, depth=60, move="retreat", state="ready")
    st.put("g-athens", at=P(-3750, -200), facing=0, width=1300, depth=30, move="march", state="engaged")
    st.put("p-boeotians", at=P(-3700, 250), facing=180, width=1700, depth=50, move="advance", state="engaged", conjectural=True)
    st.put("g-amompharetus", at=P(-1000, -200), width=100)
    st.note(P(-2000, 150), "Persian shield wall", "label", conjectural=True)

    # 9 -------------------------------------------------------------------------------------------
    st.step("charge", "Tegeans and Spartans charge", "Battle day",
            """
        The omens turned favourable and Pausanias ordered the Spartans to charge as well. The Greeks
        thrust their spears at the shield wall, some trying to break the Persians' shields, while the
        Persians put aside their bows and tried to break the Greek spears by grabbing them, but failed.
        The hoplites, perhaps closing up tightly, pushed against the Persians, who were not used to such
        fighting. To the west the Athenians were engaged by the Thebans and Mardonius' Greek allies and
        could not help. Herodotus tells of Theban cavalry attacking the Greek centre and inflicting 600
        casualties; Robert Gaebel thinks the centre was caught running in the open, probably before
        Mardonius fell.
    """)
    st.put("g-tegeans", at=P(-2300, -80), state="engaged", move="charge")
    st.put("g-spartans", at=P(-1650, -80), state="engaged", move="charge")
    st.put("p-persians", at=P(-1950, 80), depth=70, state="engaged")
    st.put("g-centre", at=P(-4900, -550), facing=0, width=1000, depth=40, move="march", state="engaged", conjectural=True)
    st.put("p-theban-cav", at=P(-5200, -150), facing=200, width=600, depth=40, move="attack", state="engaged", conjectural=True)
    st.note(P(-5050, -350), "Theban horse hit the centre", "clash", conjectural=True)
    st.put("p-cavalry", at=P(-600, 200), state="ready")

    # 10 ------------------------------------------------------------------------------------------
    st.step("mardonius", "Mardonius is killed", "Battle day",
            """
        The Spartans outnumbered the Persians guarding Mardonius. A stone thrown by a Spartan named
        Aeimnestus (Plutarch's Arimnestus) killed him, and his guard broke; the rest of the Persian army
        followed. Artabazos, who had opposed attacking, had kept his 40,000 men in a tight formation and
        advanced slowly; as the rout began he led them away toward Phocis without engaging, avoiding the
        camp, and on to the Hellespont. The Athenians were still fighting the Thebans, who finally gave way. The Persian
        cavalry kept the Greeks from pursuing and outflanking the fugitives; Robert Gaebel argues that
        these horsemen were in fact Boeotian, chiefly Theban, cavalry.
    """, light="day")
    st.note(P(-1900, 60), "Mardonius killed", "death")
    st.put("p-persians", at=P(-1950, 900), state="routed", move="rout", width=1400, facing=180)
    st.put("p-mardonius", state="killed")
    st.put("g-spartans", at=P(-1750, 250), state="engaged", move="pursuit")
    st.put("g-tegeans", at=P(-2400, 250), state="engaged", move="pursuit")
    st.put("p-boeotians", at=P(-3700, 900), state="routed", move="rout")
    st.put("g-athens", at=P(-3750, 450), state="engaged", move="pursuit")
    st.put("p-artabazos", at=P(-6500, 6000), facing=270, state="ready", move="retreat", frame=False, conjectural=True)
    st.put("p-medes", at=P(-3000, 2900), state="wavering", move="retreat")
    st.put("p-eastern", at=P(-4800, 2900), state="wavering", move="retreat")
    st.put("p-cavalry", at=P(-1000, 1500), state="ready", move="flank")
    st.put("p-theban-cav", at=P(-4800, 1500), state="ready", move="retreat")

    # 11 ------------------------------------------------------------------------------------------
    st.step("camp", "The Greeks storm the Persian camp", "Battle day, after the rout",
            """
        The Greeks chased the fugitives back across the Asopos to their camp. The Spartans arrived first
        and waited for the Athenians, who knew how to scale walls. The Tegeans were the first to breach
        the wall, and the Persians, unable to form up, took heavy losses. Herodotus says only 3,000 of
        them survived; Andreas Konecny argues that 3,000 may have been the number of prisoners, while
        others in the camp fled and Herodotus did not learn how many. The invasion of Greece was over.
    """)
    st.put("g-spartans", at=P(-1200, 3750), width=900, facing=0, move="pursuit", state="engaged")
    st.put("g-tegeans", at=P(-2300, 3750), width=330, facing=0, move="pursuit", state="engaged")
    st.put("g-athens", at=P(-3600, 3700), width=1200, facing=0, move="pursuit", state="engaged")
    st.hide("p-mardonius")
    st.put("p-camp", state="burning")
    st.put("p-persians", at=P(-1900, 4000), state="destroyed", move="rout", width=1000)
    st.put("p-boeotians", at=P(-3500, 4000), state="routed", move="rout", width=1000)
    st.put("p-medes", at=P(-3000, 4200), state="routed", move="rout", width=800)
    st.put("p-eastern", at=P(-4600, 4200), state="routed", move="rout", width=800)
    st.put("p-theban-cav", at=P(-3500, 6000), state="ready", move="retreat", frame=False)
    st.put("p-cavalry", at=P(-1000, 6000), state="ready", move="retreat", frame=False)
    st.note(P(-1500, 3900), "Camp stormed, Tegeans first", "capture")

    return st.doc(
        slug="battle-of-plataea", kind="battle",
        entity={"name": "Battle of Plataea", "wikidata": "Q204636"},
        title="Battle of Plataea", date_label="27 or 28 August 479 BC", year=-479,
        intro="""The last land battle of the second Persian invasion of Greece was fought in Boeotia in late summer
        479 BC. A Greek allied army under the Spartan regent Pausanias, with Athenians under Aristides,
        faced the Persian army of Mardonius on the plain south of the Asopos river, near the city of
        Plataea. For more than a week the armies watched each other across the river while Persian cavalry
        harassed the Greeks, lost their cavalry commander Masistius in a skirmish, and cut off
        their water and supplies. A night retreat by the Greeks fell into confusion, and Mardonius,
        believing they were fleeing, ordered a general pursuit. The Spartans and Tegeans held against the
        Persian infantry, broke their shield wall, and killed Mardonius; the Persian army collapsed and
        its camp was stormed.""",
        outcome="Decisive Greek victory: Mardonius killed, the Persian camp stormed, and the Persians lose Attica and Boeotia and leave Greece.",
        uncertainty="""The sources do not fix where the Greek lines stood. The second Greek position, the
        island, the Gargaphian spring, the temples of Hera and Demeter and the final lines are
        reconstructions from Herodotus' account as read by Burn, Konecny and others. Army sizes are
        disputed: Herodotus gives 300,000 Persians plus 50,000 Greek allies, and 110,000 for the Greek
        army; modern estimates run c. 75,000-85,000 for the Greeks and 70,000-120,000 for the Persians.
        Pausanias' wing is put at 11,500 Lacedaemonian and Tegean hoplites, on a front of 1.3-1.45 km by
        Konecny's estimate, and also at 50,000 Lacedaemonians and 3,000 Tegeans. Gaebel puts the Greek
        centre at 3,500-4,000; Herodotus lists 6,200, 3,400 and 3,300 there in three groups. The
        distance between the fronts is 50-70 metres by Konecny's estimate and 100-150 metres by another.
        Another account has the cavalry polluting the Asopos rather than blocking the Gargaphian spring.
        The stand-off is given as eleven days, and also as twelve days at the Greeks' second position,
        with the retreat on the thirteenth day after their arrival. Greek losses are reported from
        Herodotus as both 159 and 652; Plutarch gives 1,360 and Diodorus 10,000, and Michael Flower and
        John Marincola argue that Herodotus counted only the final day. The date of 27 or 28 August is
        Paul Rahe's estimate; Theodore Cuyler Young Jr. gives 27 August.""",
        sources=[{"title": "Battle of Plataea - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Plataea", "kind": "web"}],
        sides=[
            {"id": "g", "name": "Greek allies", "color": "#1d4ed8",
             "polity": {"name": "Hellenic League", "wikidata": "Q386893"},
             "commanders": [{"name": "Pausanias", "wikidata": "Q314518", "role": "Spartan regent, supreme commander"},
                            {"name": "Aristides", "wikidata": "Q294942", "role": "Athenian general"}],
             "strength": "c. 75,000-85,000 (modern consensus)",
             "losses": "159 or 652 (Herodotus); 1,360 (Plutarch); 10,000 (Diodorus)"},
            {"id": "p", "name": "Persian army", "color": "#b91c1c",
             "polity": {"name": "Achaemenid Empire", "wikidata": "Q389688"},
             "commanders": [{"name": "Mardonius", "wikidata": "Q155063", "role": "commander, killed"},
                            {"name": "Masistius", "wikidata": "Q6783302", "role": "cavalry commander, killed earlier"},
                            {"name": "Artabazos", "wikidata": "Q347628", "role": "commander of 40,000 who withdrew"}],
             "strength": "c. 70,000-120,000 (modern consensus)",
             "losses": "50,000-90,000 (modern consensus)"},
        ],
        units=[
            {"id": "g-spartans", "side": "g", "kind": "heavy_infantry", "label": "Spartans and perioeci", "strength": "with Tegeans c. 11,500", "strength_n": 8500},
            {"id": "g-tegeans", "side": "g", "kind": "heavy_infantry", "label": "Tegeans", "strength": "with Spartans c. 11,500", "strength_n": 3000},
            {"id": "g-amompharetus", "side": "g", "kind": "heavy_infantry", "label": "Amompharetus' lochos"},
            {"id": "g-centre", "side": "g", "kind": "heavy_infantry", "label": "Corinth, Sicyon and others", "strength": "c. 3,500-4,000 (Gaebel); Herodotus lists 6,200, 3,400 and 3,300 in three groups"},
            {"id": "g-megara", "side": "g", "kind": "heavy_infantry", "label": "Megarians"},
            {"id": "g-athens", "side": "g", "kind": "heavy_infantry", "label": "Athenians and Plataeans", "strength": "c. 11,600 with Megarians"},
            {"id": "g-olympiodoros", "side": "g", "kind": "heavy_infantry", "label": "300 Athenians and archers", "strength": "300"},
            {"id": "g-baggage", "side": "g", "kind": "baggage", "label": "Supply convoy"},
            {"id": "g-pausanias", "side": "g", "kind": "commander", "label": "Pausanias"},
            {"id": "p-persians", "side": "p", "kind": "infantry", "label": "Persians, Mardonius' wing", "strength": "c. 20,000-30,000 (Konecny)"},
            {"id": "p-medes", "side": "p", "kind": "infantry", "label": "Medes", "strength": "c. 12,000-18,000 (Konecny)"},
            {"id": "p-eastern", "side": "p", "kind": "infantry", "label": "Bactrians, Indians, Sacae", "strength": "Bactrians c. 6,000-9,000; Indians and Sacae c. 6,000-9,000 (Konecny)"},
            {"id": "p-boeotians", "side": "p", "kind": "heavy_infantry", "label": "Thebans and Greek allies", "strength": "c. 11,000-13,000 (Konecny)"},
            {"id": "p-cavalry", "side": "p", "kind": "cavalry", "label": "Persian cavalry", "strength": "c. 5,000-7,000 (Konecny)"},
            {"id": "p-theban-cav", "side": "p", "kind": "cavalry", "label": "Theban cavalry", "strength": "up to 1,000 (Gaebel)"},
            {"id": "p-artabazos", "side": "p", "kind": "infantry", "label": "Artabazos' 40,000", "strength": "40,000"},
            {"id": "p-camp", "side": "p", "kind": "camp", "label": "Persian fortified camp"},
            {"id": "p-mardonius", "side": "p", "kind": "commander", "label": "Mardonius"},
            {"id": "p-masistius", "side": "p", "kind": "commander", "label": "Masistius"},
        ],
        terrain=[
            {"id": "asopos", "kind": "river", "label": "Asopos", "line": ASOPOS},
            {"id": "cithaeron", "kind": "ridge", "label": "Mount Cithaeron foothills", "line": CITH, "conjectural": True},
            {"id": "plataea", "kind": "town", "label": "Plataea", "at": [23.27373, 38.22089]},
            {"id": "erythrae", "kind": "village", "label": "Erythrae", "at": [23.32193, 38.21651]},
            {"id": "hysiae", "kind": "village", "label": "Hysiae", "at": [23.34442, 38.21722]},
            {"id": "camp", "kind": "camp", "label": "Persian camp", "area": CAMP, "conjectural": True},
            {"id": "island", "kind": "field", "label": "The 'island'", "area": ISLAND, "conjectural": True},
            {"id": "spring", "kind": "site", "label": "Gargaphian spring", "at": list(SPRING), "conjectural": True},
            {"id": "hera", "kind": "site", "label": "Temple of Hera", "at": list(HERA), "conjectural": True},
            {"id": "demeter", "kind": "site", "label": "Temple of Demeter", "at": list(DEMETER), "conjectural": True},
        ],
    )
