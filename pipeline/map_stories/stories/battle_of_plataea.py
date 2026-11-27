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
ISLAND = ellipse(P(-4500, 700), 900, 260)
CITH = [P(-9500, -3500), P(-6000, -3900), P(-2500, -3300), P(1500, -3000), P(3500, -3200)]

SP_FINAL = dict(left=P(-2700, -200), right=P(-1300, -200))
SPRING = P(-5700, -900)
HERA = P(-5800, -1900)
DEMETER = P(-1800, -700)


def build() -> dict:
    st = Story()

    # 1 -------------------------------------------------------------------------------------------
    st.step("arrival", "Two armies face the Asopos", "Mid-August 479 BC (approx.)", """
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
        Mardonius sent his cavalry across the river in hit-and-run waves. The Greeks held their high
        ground and stayed in formation, but a scouting party had found the weak spot: the Megarians,
        posted on open ground at the foot of a rise about a kilometre inside the western end, with only
        some 250 metres of their 400-metre front exposed. Masistius led horsemen in continuous waves
        against them, and the Megarians sent word that they would give way unless relieved.
    """)
    st.put("p-cavalry", at=P(-1100, -1500), facing=0, width=700, depth=60, move="attack", state="engaged")
    st.put("g-megara", state="engaged")
    st.note(P(-1000, -1800), "Cavalry waves on the Megarians", "clash")

    # 3 -------------------------------------------------------------------------------------------
    st.step("masistius", "Masistius falls", "Early in the stand-off",
            """
        Three hundred Athenian hoplites under Olympiodoros, with archers behind them, took the Megarians'
        place. An arrow struck Masistius' horse and threw him among the Athenians. His scale armour
        shrugged off the first blows, until a spear went through his eye. The Persians tried to carry the
        body away and were beaten off as more Greek infantry came up, and the horsemen withdrew in
        mourning. The corpse was driven past the Greek lines on a cart, and the heartened army moved
        westward to better-watered ground nearer the river.
    """)
    st.put("g-olympiodoros", at=P(-1000, -2050), facing=0, width=120, depth=30, state="engaged")
    st.put("p-cavalry", at=P(-1000, -1450), state="wavering", move="retreat")
    st.put("g-megara", at=P(-1250, -2650), state="ready", move="retreat")
    st.note(P(-1000, -1650), "Masistius killed", "death")

    # 4 -------------------------------------------------------------------------------------------
    st.step("second-position", "The Greeks shift west; eight days of waiting", "After the skirmish, before day 9",
            """
        The Greeks marched about five kilometres west and set up on a firmer rise nearer the Asopos and
        the Gargaphian spring. Mardonius answered by drawing his army up along the north bank in a line
        some five kilometres long, Persians on his left against the Spartans and Tegeans, Boeotians and
        other Greek allies on the right. Both sides' seers promised victory only to whoever stayed on
        his own side of the river, so for eight days neither army crossed.
    """)
    st.hide("g-olympiodoros")
    st.place(deploy_line(P(-8000, 0), P(-3800, 0),
             [("g-athens", 3), ("g-megara", 0.6), ("g-centre", 3.4), ("g-tegeans", 1.2), ("g-spartans", 3)],
             depth=30), move="march", state="ready")
    st.put("g-amompharetus", at=P(-3800, 120), facing=0, width=100, depth=30)
    st.put("g-baggage", at=P(-4500, -3700), move="march")
    st.place(deploy_line(P(-2800, 2900), P(-7800, 2900),
             [("p-persians", 3), ("p-medes", 2), ("p-eastern", 2), ("p-boeotians", 1.7)], depth=40),
             move="march")
    st.put("p-cavalry", at=P(-2300, 2400), facing=180, width=900, depth=60, state="ready", move="march")
    st.put("p-theban-cav", at=P(-8300, 2700), state="ready", move="march")
    st.put("p-camp", at=P(-1500, 4300))
    st.put("p-artabazos", at=P(-4000, 3800), move="march")

    # 5 -------------------------------------------------------------------------------------------
    st.step("raids", "The cavalry cut supplies and water", "Days 9-12",
            """
        Mardonius posted watchers on the Cithaeron passes and sent his horse out at night. They fell on
        a Greek supply convoy and shut the passes, and for two days they harried the army from the
        flanks. Then a larger raid swung round behind the Greek line and fouled the Gargaphian spring,
        the one source of water the army could use, since the river was within reach of Persian
        arrows. By the twelfth day the Greeks had little food and no clean water, and decided to pull
        back by night to a stretch of ground called the island.
    """)
    st.put("p-cavalry", at=SPRING, facing=270, width=700, depth=60, move="flank",
           via=[P(-9200, 1300), P(-8800, -900)], state="engaged", conjectural=True)
    st.put("g-baggage", state="engaged")
    st.note(SPRING, "Gargaphian spring fouled", "event", conjectural=True)

    # 6 -------------------------------------------------------------------------------------------
    st.step("night-retreat", "The night retreat goes wrong", "Night, day 13",
            """
        The plan was for the centre to shift to the island and for the Spartans, Tegeans and Athenians
        to come back toward the passes to meet the stranded convoys. The centre contingents moved off
        late and, not knowing the ground, overshot the island by nearly two kilometres and halted near the
        temple of Hera. Amompharetus, a Spartan commander, refused to leave his post, calling the order
        shameful, and the Spartan right stayed put. The Athenians were blocked behind the scattered
        centre and waited for fresh word from Pausanias.
    """, light="night")
    st.put("g-centre", at=HERA, facing=0, width=1500, depth=40, move="retreat", state="wavering", conjectural=True)
    st.put("g-megara", at=P(-6700, -2000), facing=0, move="retreat", state="wavering", conjectural=True)
    st.note(HERA, "Centre overshoots to Hera temple", "event", conjectural=True)
    st.note(P(-3800, 400), "Amompharetus will not go", "event")

    # 7 -------------------------------------------------------------------------------------------
    st.step("dawn", "Dawn: Pausanias marches", "Dawn, day 14 (27/28 August)",
            """
        At first light the Persian horse found the Greek camp half empty, but with Amompharetus' men still
        on the ridge they did not charge at once. Pausanias finally marched the Spartans and Tegeans east
        toward the Demeter temple, Amompharetus' lochos following, and halted about three kilometres north
        of Erythrae. The Athenians, ordered to the passes, began moving only after sunrise. Mardonius
        hurried the Persians south from the river, and the scattered centre started to converge.
    """, light="dawn")
    st.put("g-tegeans", at=P(-2300, -200), width=330, facing=0, depth=30, move="march", state="ready", conjectural=True)
    st.put("g-spartans", at=P(-1650, -200), width=980, facing=0, depth=30, move="march", state="ready", conjectural=True)
    st.put("g-amompharetus", at=P(-1000, -150), width=100, move="march", conjectural=True)
    st.put("g-athens", at=P(-4600, -700), facing=0, width=1300, depth=30, move="march", conjectural=True)
    st.put("g-centre", at=P(-6000, -1100), move="march", state="wavering", conjectural=True)
    st.put("g-megara", at=P(-6900, -1200), move="march", state="wavering", conjectural=True)
    st.put("p-persians", at=P(-1700, 1500), facing=180, width=1500, depth=60, move="march", conjectural=True)
    st.put("p-cavalry", at=P(-3000, 400), facing=180, width=1400, depth=60, move="attack", state="engaged")
    st.put("p-medes", at=P(-3500, 2400), move="march")
    st.put("p-eastern", at=P(-5300, 2400), move="march")
    st.put("p-boeotians", at=P(-4500, 1400), facing=180, width=1700, depth=50, move="march", conjectural=True)
    st.put("p-theban-cav", at=P(-5800, 600), facing=180, width=600, depth=40, move="march", conjectural=True)
    st.hide("p-artabazos")
    st.put("p-artabazos", at=P(-4000, 3600), facing=180, width=900, depth=70, move="march", conjectural=True)

    # 8 -------------------------------------------------------------------------------------------
    st.step("shield-wall", "Arrows against the Spartan line", "Morning, day 14",
            """
        The Greeks planted their shields and took the cavalry attacks on them. When the Persian foot came
        up, the horsemen drew off to rest their mounts and refill their quivers. Persian shield-bearers
        set a wall of wicker and hide a hundred metres or so from the Greeks and shot over it, the men
        behind them ten files deep. Pausanias would not advance without good sacrifices, and arrows fell
        into the Spartan ranks until the Tegeans, unable to endure it, ran at the wall on their own.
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
    st.step("charge", "Tegeans and Spartans charge", "Midday, day 14",
            """
        The omens turned favourable and Pausanias ordered the Spartans forward behind the Tegeans. The
        Greeks thrust at the wall, some seizing and breaking shields, while the Persians tried to snatch
        the spears away and fought hand to hand with axes and short blades they were not equipped for.
        Packed shield to shield, the hoplites shoved the Persians back. To the west the Athenians were
        pinned by the Thebans and Mardonius' Greek allies and could not help. Rushing Greek centre
        contingents were caught in the open by the Theban cavalry.
    """)
    st.put("g-tegeans", at=P(-2300, -80), state="engaged", move="charge")
    st.put("g-spartans", at=P(-1650, -80), state="engaged", move="charge")
    st.put("p-persians", at=P(-1950, 80), depth=70, state="engaged")
    st.put("g-centre", at=P(-5400, -500), facing=0, width=1500, depth=40, move="march", state="engaged", conjectural=True)
    st.put("p-theban-cav", at=P(-5700, -100), facing=200, width=600, depth=40, move="attack", state="engaged", conjectural=True)
    st.note(P(-5500, -250), "Theban horse hit the centre", "clash", conjectural=True)
    st.put("p-cavalry", at=P(-600, 200), state="ready")

    # 10 ------------------------------------------------------------------------------------------
    st.step("mardonius", "Mardonius is killed", "Afternoon, day 14",
            """
        Mardonius fought among his guard, but the Spartans outnumbered the men around him. A stone thrown
        by a Spartan named Arimnestos killed him, and the guard broke. The rest of the Persian line
        followed. Artabazos, who had disliked the plan to attack, led his 40,000 men away in good order
        toward Phocis and the Hellespont, without ever engaging. The Athenians were still fighting the
        Thebans, who finally gave way. The Boeotian cavalry covered the retreat and stopped the Greeks
        from outflanking the fugitives.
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
    st.step("camp", "The Greeks storm the Persian camp", "Late afternoon, day 14",
            """
        The Greeks chased the fugitives back across the Asopos to the stockade. The Spartans arrived first
        and could not take the walls, so they waited for the Athenians, who knew how to assault fortified
        positions. The Tegeans were first over the wall, and the Persians, unable to form up inside the
        crowded camp, were cut down. Herodotus left only 3,000 of them alive; one modern view is that
        this was the number of prisoners, while many others escaped unseen. The invasion of Greece was
        over.
    """)
    st.put("g-spartans", at=P(-1200, 3300), width=900, facing=0, move="pursuit", state="engaged")
    st.put("g-tegeans", at=P(-2300, 3300), width=330, facing=0, move="pursuit", state="engaged")
    st.put("g-athens", at=P(-3600, 3300), width=1200, facing=0, move="pursuit", state="engaged")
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
        intro="""The last land battle of the Persian invasion of Greece was fought in Boeotia in late summer
        479 BC. A Greek allied army under the Spartan regent Pausanias, with Athenians under Aristides,
        faced the Persian army of Mardonius on the plain south of the Asopos river, near the city of
        Plataea. For almost two weeks the armies watched each other across the river while Persian cavalry
        harassed the Greeks, lost their cavalry commander Masistius in a skirmish, and cut off
        their water and supplies. A night retreat by the Greeks fell into confusion, and Mardonius,
        believing they were fleeing, ordered a general pursuit. The Spartans and Tegeans held against the
        Persian infantry, broke their shield wall, and killed Mardonius; the Persian army collapsed and
        its camp was stormed.""",
        outcome="Decisive Greek victory: Mardonius killed, the Persian camp stormed, and the Persians lose Attica and Boeotia and leave Greece.",
        uncertainty="""The sources do not fix where the Greek lines stood. The second Greek position, the
        island, the Gargaphian spring, the temples of Hera and Demeter and the final lines are
        reconstructions from Herodotus' account as read by Burn, Konecny and others, and are marked
        conjectural. Army sizes are disputed: Herodotus gives huge totals, modern estimates for the Greeks
        run c. 75,000-85,000 including light troops and for the Persians 70,000-120,000. Block widths
        follow the modern frontage estimates (11,500 Lacedaemonians and Tegeans on 1.3-1.45 km), but the
        positions of the Persian contingents other than the Persians themselves, the Boeotians and the
        cavalry are schematic. The date is 27 or 28 August.""",
        sources=[{"title": "Battle of Plataea - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Plataea", "kind": "web"}],
        sides=[
            {"id": "g", "name": "Greek allies", "color": "#1d4ed8",
             "polity": {"name": "Hellenic League under Sparta", "wikidata": "Q5690"},
             "commanders": [{"name": "Pausanias", "wikidata": "Q314518", "role": "Spartan regent, supreme commander"},
                            {"name": "Aristides", "wikidata": "Q294942", "role": "Athenian general"}],
             "strength": "c. 75,000-85,000 (modern consensus)",
             "losses": "159 (Herodotus), 1,360 (Plutarch)"},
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
            {"id": "g-centre", "side": "g", "kind": "heavy_infantry", "label": "Corinth, Sicyon and others", "strength": "c. 3,500-4,000 in the centre"},
            {"id": "g-megara", "side": "g", "kind": "heavy_infantry", "label": "Megarians"},
            {"id": "g-athens", "side": "g", "kind": "heavy_infantry", "label": "Athenians and Plataeans", "strength": "c. 11,600 with Megarians"},
            {"id": "g-olympiodoros", "side": "g", "kind": "heavy_infantry", "label": "300 Athenians and archers", "strength": "300"},
            {"id": "g-baggage", "side": "g", "kind": "baggage", "label": "Supply convoy"},
            {"id": "g-pausanias", "side": "g", "kind": "commander", "label": "Pausanias"},
            {"id": "p-persians", "side": "p", "kind": "infantry", "label": "Persians, Mardonius' wing", "strength": "c. 20,000-30,000"},
            {"id": "p-medes", "side": "p", "kind": "infantry", "label": "Medes", "strength": "c. 12,000-18,000"},
            {"id": "p-eastern", "side": "p", "kind": "infantry", "label": "Bactrians, Indians, Sacae", "strength": "c. 12,000-18,000"},
            {"id": "p-boeotians", "side": "p", "kind": "heavy_infantry", "label": "Thebans and Greek allies", "strength": "c. 11,000-13,000"},
            {"id": "p-cavalry", "side": "p", "kind": "cavalry", "label": "Persian cavalry", "strength": "c. 5,000-7,000"},
            {"id": "p-theban-cav", "side": "p", "kind": "cavalry", "label": "Theban cavalry", "strength": "up to 1,000"},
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
