"""Attack on Pearl Harbor, 7 December 1941 — map story builder.
Anchors (places): Ford Island -157.96065,21.36315 (origin); Naval Station Pearl Harbor (Navy Yard);
Hickam Field; Pearl Harbor entrance channel; Wheeler Army Airfield; MCAS Kaneohe Bay; Barbers Point; Kahuku Point.
Orientation: Japanese carriers launch from the north and the strike flies south onto Oahu; the American battleships
lie moored along the south-east shore of Ford Island ("Battleship Row", positions conjectural), bows roughly north.
Sources: Wikipedia lead, Submarines, First/Second wave composition, American casualties, Possible third wave.
Berth positions, flight routes and carrier position are reconstructed (conjectural).
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (-157.96065, 21.36315)
P = local_frame(ANCHOR)

FORD = ellipse(P(0, 0), 700, 1300, rotate=-20)
HARBOR_ENTRANCE = P(-854, -4203)
HICKAM = P(807, -3940)
NAVY_YARD = P(1730, -1540)
WHEELER = P(-7660, 11800)
KANEOHE = P(19800, 9100)
KIDO = P(-3000, 60000)
OPANA = [-158.01, 21.68556]  # Opana Radar Site, Wikidata P625

SRC = [{"title": "Attack on Pearl Harbor — Wikipedia", "url": "https://en.wikipedia.org/wiki/Attack_on_Pearl_Harbor", "kind": "web"},
       {"title": "USS Nevada (BB-36) — Wikipedia", "url": "https://en.wikipedia.org/wiki/USS_Nevada_(BB-36)", "kind": "web"},
       {"title": "USS Helena (CL-50) — Wikipedia", "url": "https://en.wikipedia.org/wiki/USS_Helena_(CL-50)", "kind": "web"},
       {"title": "Battleship Row — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battleship_Row", "kind": "web"}]


def build() -> dict:
    st = Story()

    st.step("midgets", "Midget submarines off the entrance", "01:00–06:37",
        """Five fleet submarines that had left Kure on 25 November came to within 10 nautical miles of the harbor mouth and, at about one in the morning of 7 December, launched their midget submarines. At 03:42 the minesweeper Condor saw a periscope southwest of the entrance buoy and alerted the destroyer Ward. Ward sank another midget at 06:37, the first American shots of the Pacific war, but warnings from ships off the harbor entrance were still being processed or awaiting confirmation when the air attack began. Meanwhile the carrier force steamed to a position north of Oahu, from which it launched its aircraft.""")
    st.put("j-carriers", at=KIDO, facing=180, width=2000, depth=800, state="ready", frame=False, conjectural=True)
    st.put("j-subs", at=P(-2600, -11000), facing=0, width=500, depth=200, state="hidden", frame=True)
    st.put("j-midgets", at=P(-1500, -7200), facing=20, width=120, depth=60, state="ready", frame=True)
    st.put("u-ward", at=P(-1300, -4600), facing=200, width=60, depth=40, state="ready")
    st.put("u-row", at=P(650, -150), facing=345, width=90, depth=800, conjectural=True)
    st.put("u-nevada", at=P(600, 650), facing=345, width=60, depth=190, conjectural=True)
    st.put("u-california", at=P(560, -950), facing=345, width=60, depth=190, conjectural=True)
    st.put("u-utah", at=P(-650, 450), facing=345, width=60, depth=180, conjectural=True)
    st.put("u-yard", at=NAVY_YARD, facing=0, width=200, depth=120, conjectural=True)
    st.put("u-ford-air", at=P(-50, 300), facing=0, width=500, depth=200, conjectural=True)
    st.put("u-hickam", at=HICKAM, facing=0, width=600, depth=300, conjectural=True)
    st.put("u-wheeler", at=WHEELER, facing=0, width=600, depth=250, frame=False, conjectural=True)
    st.put("u-kaneohe", at=KANEOHE, facing=0, width=600, depth=250, frame=False, conjectural=True)
    st.hide("u-wheeler")
    st.hide("u-kaneohe")
    st.put("j-midgets", move="advance", at=P(-900, -4400), conjectural=True)
    st.note(P(-1300, -5000), "Ward sinks a midget, 06:37", "clash")

    st.step("approach", "The first wave comes in", "Before 07:48",
        """The first wave of 183 aircraft, led by Commander Mitsuo Fuchida, took off from six carriers north of Oahu; six failed to leave the decks. It held 49 high-level bombers with armor-piercing bombs, 40 torpedo bombers, 51 dive bombers and 43 Zero fighters. Army radar at the north end of the island picked the formation up, but a newly posted officer took it for six B-17s due from California. On the way the wave shot down several small American civilian aircraft, and at least one of them radioed a somewhat incoherent warning.""")
    st.put("j-carriers", state="ready", move="advance", at=P(-3000, 55000), conjectural=True)
    st.put("j-w1-zero", at=P(-4000, 17000), facing=180, width=900, depth=200, state="ready", frame=True, conjectural=True)
    st.put("j-w1-level", at=P(-4200, 15500), facing=180, width=800, depth=250, state="ready", frame=True, conjectural=True)
    st.put("j-w1-torp", at=P(-3600, 14500), facing=180, width=700, depth=250, state="ready", frame=True, conjectural=True)
    st.put("j-w1-dive", at=P(-3000, 16500), facing=180, width=800, depth=250, state="ready", frame=True, conjectural=True)
    st.put("j-fuchida", at=P(-4200, 15500), frame=True, conjectural=True)
    st.pin("j-fuchida", "j-w1-level")
    for u, d in (("j-w1-zero", 6500), ("j-w1-level", 7000), ("j-w1-torp", 6500), ("j-w1-dive", 6200)):
        pass
    st.put("u-opana", at=OPANA, facing=0, width=300, depth=150, state="ready", frame=False)
    st.note(P(-4000, 19000), "Radar contact taken for friendly B-17s", "event", conjectural=True)

    st.step("opening", "07:48: the airfields go first", "07:48",
        """The attack opened at 07:48 with Kaneohe, and the dive bombers and fighters then fell on the air bases, Hickam Field, the largest, and Wheeler Field, the main Army fighter base. American aircraft were parked wingtip to wingtip in the open as a guard against sabotage. Almost none could take off. Eight Army pilots eventually got airborne during the raid, and six were credited with kills.""")
    st.put("j-w1-dive", at=P(-6800, 11200), facing=180, move="attack", state="engaged", conjectural=True)
    st.put("j-w1-zero", at=P(19500, 9500), facing=180, move="attack", state="engaged", conjectural=True, frame=False)
    st.put("u-wheeler", state="engaged", frame=True)
    st.put("u-kaneohe", state="engaged", frame=True)
    st.put("u-hickam", state="engaged")
    st.hide("u-opana")
    st.note(WHEELER, "Wheeler Field struck", "clash")
    st.note(KANEOHE, "Kaneohe struck first, 07:48", "clash")

    st.step("torpedoes", "Torpedoes into Battleship Row", "c. 07:55",
        """Slow torpedo bombers led the assault on the harbor itself, using the first minutes of surprise to hit the battleships moored off Ford Island. Of 40 torpedoes dropped, 13 struck battleships and four struck other ships. West Virginia took seven, with the last tearing away her rudder, and Oklahoma four, the last two above her armor belt, so she capsized. California took two torpedoes and two bombs, and the target ship Utah was holed twice. The light cruiser Helena was torpedoed, and the shock capsized the minelayer Oglala moored by her.""")
    st.hide("u-wheeler")
    st.hide("u-kaneohe")
    st.put("j-w1-zero", at=P(-300, -600), facing=180, move="attack", state="engaged", frame=True, conjectural=True)
    st.put("j-w1-level", at=P(-1500, 4500), facing=180, move="advance", state="ready", conjectural=True)
    st.put("j-w1-torp", at=P(1200, -1700), facing=315, move="attack", state="engaged", conjectural=True)
    st.put("u-row", state="engaged")
    st.put("u-california", state="engaged")
    st.put("u-utah", state="engaged")
    st.put("u-yard", state="engaged")
    st.put("j-w1-dive", at=P(-300, 800), facing=180, move="attack", state="engaged", conjectural=True)
    st.note(P(150, -250), "Oklahoma capsizes", "death", conjectural=True)

    st.step("bombs", "Armor-piercing bombs and Arizona", "Soon after",
        """The level bombers followed with 800 kg armor-piercing bombs. About eight of the 49 hit their battleship targets; at least two of those broke up on impact, another detonated before penetrating an unarmored deck, and one was a dud. One bomb modified from a naval shell reached the forward magazine of Arizona. The explosion killed nearly half of all Americans lost in the raid. Maryland was hit by two such shells without grave damage. Men woke to alarms and ran to stations while ammunition lockers stayed locked and few guns were manned.""")
    st.put("j-w1-level", at=P(500, -300), facing=0, move="attack", state="engaged", conjectural=True)
    st.put("u-row", state="burning")
    st.note(P(700, 250), "Arizona magazine explodes", "death", conjectural=True)

    st.step("harbor", "Fire, flooding and a ship under way", "From 08:40",
        """Nevada, already torpedoed and burning, got under way at 08:40 and tried to leave the harbor. Japanese bombers went for her as she moved and hit her again, starting further fires, and she was deliberately beached so that she would not block the harbor entrance if she sank there. In the dry dock at the yard the destroyers Cassin and Downes were gutted when bombs reached their fuel; burning oil rose as the dock was flooded, and Cassin rolled against Downes. Shaw was badly damaged when two bombs penetrated her forward magazine. The repair ship Vestal and the cruiser Raleigh were also hit.""")
    st.put("u-nevada", at=P(-350, -3300), facing=200, move="retreat", state="burning", conjectural=True)
    st.put("u-yard", state="burning")
    st.note(P(-500, -3500), "Nevada beached", "event", conjectural=True)
    st.note(NAVY_YARD, "Cassin and Downes burned out", "death")

    st.step("second-wave", "The second wave", "After the first wave",
        """The second wave of 171 aircraft, under Lieutenant-Commander Shigekazu Shimazaki, held 54 high-level bombers, 81 dive bombers and 36 fighters; four failed to launch. It split into three groups that arrived almost together from several directions, one against Kaneohe and the rest at Pearl Harbor proper. Half the level bombers went for Kaneohe, Ford Island and Barbers Point and half for Hickam; the dive bombers hunted for carriers and cruisers. American anti-aircraft fire was by now far stronger, and two-thirds of Japan's losses came in this wave.""")
    st.put("j-w2-level", at=P(2000, 7000), facing=180, width=800, depth=250, state="ready", frame=True, conjectural=True)
    st.put("j-w2-dive", at=P(-6000, 2000), facing=90, width=800, depth=250, state="ready", frame=True, conjectural=True)
    st.put("j-w2-zero", at=P(-5000, -3000), facing=90, width=800, depth=200, state="ready", frame=True, conjectural=True)
    st.put("j-w2-level", at=HICKAM, move="attack", state="engaged", conjectural=True)
    st.put("j-w2-dive", at=P(-250, -1100), move="attack", state="engaged", conjectural=True)
    st.put("j-w2-zero", at=P(300, -2400), move="attack", state="engaged", conjectural=True)
    st.put("u-hickam", state="burning")
    st.put("u-ford-air", state="burning")
    st.put("u-kaneohe", state="engaged", frame=False)

    st.step("midget-end", "Monaghan and the last midgets", "08:43",
        """A midget submarine inside the harbor, on the north side of Ford Island, missed the tender Curtiss with its first torpedo and the destroyer Monaghan with its second before Monaghan sank it at 08:43. Another, Ha-19, grounded twice, and its officer, Ensign Kazuo Sakamaki, swam ashore and was taken prisoner the next day, the first Japanese captured. A fourth was damaged by depth charges and abandoned; it was found outside the harbor only in 1960.""")
    st.put("j-midgets", at=P(-200, 1600), facing=0, state="sunk", move="advance", conjectural=True)
    st.put("u-monaghan", at=P(100, 2000), facing=180, width=60, depth=40, state="engaged", conjectural=True)
    st.note(P(-200, 1700), "Midget sunk by Monaghan, 08:43", "clash", conjectural=True)

    st.step("withdraw", "Ninety minutes, then Nagumo turns away", "End of the attack",
        """About ninety minutes after it began, the attack was over. Nagumo recovered his aircraft and withdrew. By some accounts several junior officers, Fuchida and Genda among them, urged a third strike to sink more of the remaining warships and damage the maintenance shops, dry docks and oil tanks, though Genda denied asking for one and some historians doubt Fuchida's later account. The five other carrier captains reported they could do it, but Nagumo weighed the stronger anti-aircraft fire, the unknown whereabouts of the three American carriers, the risk of American land-based bombers, and night landings. So the oil and the repair shops were spared.""")
    st.put("j-w1-level", at=P(-3000, 30000), facing=0, move="retreat", state="ready", frame=False, conjectural=True)
    st.put("j-w2-level", at=P(-3000, 32000), facing=0, move="retreat", state="ready", frame=False, conjectural=True)
    st.put("j-carriers", at=P(-3000, 62000), facing=0, move="retreat", state="ready", frame=False, conjectural=True)
    for u in ("j-w1-zero", "j-w1-torp", "j-w1-dive", "j-w2-dive", "j-w2-zero"):
        st.hide(u)
    st.note(P(1200, -800), "Yard and oil tanks left untouched", "label", conjectural=True)

    st.step("toll", "The harbor after the raid", "Evening",
        """Of the eight battleships present, all were damaged and four were sunk: Arizona, Oklahoma, California and West Virginia. Utah, the target ship, was lost too. All but Arizona and Utah were later refloated, and six battleships returned to service. In all 2,403 Americans were killed and 1,178 wounded. Of 402 American aircraft on Hawaii 188 were destroyed. Japan lost 29 aircraft and five midget submarines, and one submariner, Kazuo Sakamaki, was captured. The three American carriers had been at sea. Japan declared war later that day, but the declaration was not delivered until the next day, 8 December, when the United States declared war on Japan.""")
    st.put("u-row", state="destroyed")
    st.put("u-california", state="sunk")
    st.put("u-utah", state="sunk")
    st.put("u-nevada", state="aground")

    units = [
        {"id": "j-carriers", "side": "j", "kind": "fleet", "label": "Kido Butai: six carriers", "strength": "6 carriers, 2 battleships, 2 heavy cruisers"},
        {"id": "j-subs", "side": "j", "kind": "fleet", "label": "Submarines with midgets", "strength": "5 carrier I-boats, 5 midgets"},
        {"id": "j-midgets", "side": "j", "kind": "ship", "label": "Midget submarines", "strength": "5 midget submarines", "strength_n": 5},
        {"id": "j-w1-zero", "side": "j", "kind": "group", "label": "Zeros, first wave", "strength": "43", "strength_n": 43},
        {"id": "j-w1-level", "side": "j", "kind": "group", "label": "Level bombers", "strength": "49", "strength_n": 49},
        {"id": "j-w1-torp", "side": "j", "kind": "group", "label": "Torpedo bombers", "strength": "40", "strength_n": 40},
        {"id": "j-w1-dive", "side": "j", "kind": "group", "label": "Dive bombers, first wave", "strength": "51", "strength_n": 51},
        {"id": "j-fuchida", "side": "j", "kind": "commander", "label": "Fuchida"},
        {"id": "j-w2-level", "side": "j", "kind": "group", "label": "Level bombers, 2nd wave", "strength": "54", "strength_n": 54},
        {"id": "j-w2-dive", "side": "j", "kind": "group", "label": "Dive bombers, 2nd wave", "strength": "81", "strength_n": 81},
        {"id": "j-w2-zero", "side": "j", "kind": "group", "label": "Zeros, 2nd wave", "strength": "36", "strength_n": 36},
        {"id": "u-ward", "side": "u", "kind": "warship", "label": "USS Ward"},
        {"id": "u-monaghan", "side": "u", "kind": "warship", "label": "USS Monaghan"},
        {"id": "u-row", "side": "u", "kind": "fleet", "label": "Battleship Row", "strength": "Arizona, West Virginia, Oklahoma, Tennessee, Maryland"},
        {"id": "u-nevada", "side": "u", "kind": "warship", "label": "USS Nevada"},
        {"id": "u-california", "side": "u", "kind": "warship", "label": "USS California"},
        {"id": "u-utah", "side": "u", "kind": "ship", "label": "Target ship Utah"},
        {"id": "u-yard", "side": "u", "kind": "fleet", "label": "Dry dock; Helena, Oglala", "strength": "Pennsylvania, Cassin and Downes in dry dock; Helena with Oglala"},
        {"id": "u-ford-air", "side": "u", "kind": "group", "label": "Ford Island air station"},
        {"id": "u-hickam", "side": "u", "kind": "group", "label": "Hickam Field"},
        {"id": "u-wheeler", "side": "u", "kind": "group", "label": "Wheeler Field"},
        {"id": "u-kaneohe", "side": "u", "kind": "group", "label": "Kaneohe air station"},
        {"id": "u-opana", "side": "u", "kind": "group", "label": "Army radar, Opana Point"},
    ]
    terrain = [
        {"id": "ford", "kind": "island", "label": "Ford Island", "area": FORD, "conjectural": True},
        {"id": "row", "kind": "label", "label": "Battleship Row", "at": P(780, -150), "conjectural": True},
        {"id": "entrance", "kind": "label", "label": "Harbor entrance channel", "at": HARBOR_ENTRANCE},
        {"id": "navy-yard", "kind": "site", "label": "Navy Yard", "at": NAVY_YARD},
        {"id": "hickam", "kind": "site", "label": "Hickam Field", "at": P(807, -4100)},
    ]
    return st.doc(slug="attack-on-pearl-harbor", kind="naval_battle", schema=3,
        entity={"name": "Attack on Pearl Harbor", "wikidata": "Q52418"},
        title="Attack on Pearl Harbor", date_label="7 December 1941", year=1941,
        intro="""On the morning of 7 December 1941 the United States and Japan were not at war, and the US Pacific Fleet lay at its moorings in Pearl Harbor on Oahu. Admiral Isoroku Yamamoto had planned a pre-emptive strike to keep that fleet from interfering with Japan's planned advance into Southeast Asia, and Vice Admiral Chuichi Nagumo's six carriers launched it in two waves, 353 aircraft in all, together with five midget submarines. In about ninety minutes four battleships were sunk and every other one damaged, but the carriers, the oil tanks and the repair yards survived. The map follows the raid from the midget submarines off the harbor mouth to the withdrawal.""",
        outcome="Japanese victory: four battleships sunk and 2,403 Americans killed, but carriers and shore facilities were spared; the US entered the war.",
        uncertainty="""Berth positions of individual ships, the flight routes of each group, the timing of the second wave and the position of the carrier force are reconstructed and marked conjectural. Whether Fuchida and Genda urged Nagumo to launch a third strike is disputed: Fuchida gave a firsthand account of it several times after the war, Genda denied requesting one, and some historians doubt many of Fuchida's later claims. Several figures and times are given differently. Japanese personnel losses are given as 130; as 129 killed and one sailor captured; and as 55 airmen and nine submariners killed and one, Kazuo Sakamaki, captured. Oklahoma is said in one account of the damage to have been hit by four torpedoes and in a list of ships lost or damaged by five. 353 Japanese aircraft are said to have reached Oahu, while another count has 350 of the 414 available taking part. American strength is given as 390 aircraft, while 188 of the 402 American aircraft in Hawaii are said to have been destroyed. The air attack began at 07:48 with Kaneohe; an account of the cruiser Helena has the attack beginning at 07:55 and the torpedo that hit her dropped three minutes in. Nevada is said to have been grounded at 9:10 a.m. after more hits from 250 lb bombs; an account of the ship has her struck by five bombs at about 09:50, from dive bombers carrying 250 kg bombs, and then grounded off Waipio Point.""",
        sources=SRC,
        sides=[
            {"id": "j", "name": "Empire of Japan", "color": "#b91c1c", "polity": {"name": "Empire of Japan", "wikidata": "Q188712"},
             "commanders": [{"name": "Isoroku Yamamoto", "wikidata": "Q152325", "role": "Combined Fleet"},
                            {"name": "Chūichi Nagumo", "wikidata": "Q295839", "role": "Carrier striking force"},
                            {"name": "Mitsuo Fuchida", "wikidata": "Q116351", "role": "First wave leader"}],
             "strength": "6 carriers, 414 aircraft (353 in the raid), 5 midget submarines", "losses": "29 aircraft, 5 midget submarines, 1 captured; dead given as 129, or as 55 airmen and 9 submariners"},
            {"id": "u", "name": "United States", "color": "#1d4ed8", "polity": {"name": "United States", "wikidata": "Q30"},
             "commanders": [{"name": "Husband E. Kimmel", "wikidata": "Q353110", "role": "Pacific Fleet"},
                            {"name": "Walter Short", "wikidata": "Q954591", "role": "Army, Hawaii"}],
             "strength": "8 battleships, 390 aircraft", "losses": "2,403 killed, 4 battleships sunk, 188 aircraft destroyed"},
        ],
        units=units, terrain=terrain)
