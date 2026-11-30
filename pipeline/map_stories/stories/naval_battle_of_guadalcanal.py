"""Naval Battle of Guadalcanal, 12-15 November 1942 - map story builder.

Anchors: Savo Island (159.8115, -9.1319), Cape Esperance (159.698, -9.250), Kokumbona
(159.914, -9.427), Honiara airport / Henderson Field (160.050, -9.429), Tulagi (160.150, -9.102)
from `places`; the frame origin lies in the middle of Ironbottom Sound.
Orientation: first night, Callaghan's single column (destroyers at both ends, cruisers in the
middle) steams north-westward off the Guadalcanal shore; Abe's scattered groups enter from the
north-west, round the west of Savo, heading south-east. Second night, Lee's column (four destroyers,
Washington, South Dakota last) heads west-north-west toward Savo; Kondo's groups come round both
sides of Savo and from the west. All exact ship positions and tracks are reconstructions (conjectural).
Sources: Wikipedia, Naval Battle of Guadalcanal (sections read via research).
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, ent, local_frame, when

ANCHOR = (159.90, -9.25)
P = local_frame(ANCHOR)

US, JP = "us", "jp"


def build() -> dict:
    st = Story()

    def ship(uid, e, n, facing, w, d, **kw):
        kw.pop("side", None)
        kw.pop("kind", None)
        st.put(uid, at=P(e, n), facing=facing, width=w, depth=d, conjectural=True, **kw)

    # ---------------------------------------------------------------- step 1
    st.step("two-squadrons", "Two squadrons converge on the sound", "Evening, 12 November 1942",
            """Warned by reconnaissance aircraft that a Japanese bombardment force was coming, Turner sent
            the supply ships away and left every usable warship to guard the beachhead. Callaghan, a few days
            senior to Scott, took command of a column of five cruisers and eight destroyers. Abe's two
            battleships, a light cruiser and eleven destroyers were to shell Henderson Field so that Tanaka's
            eleven transports could land troops the next night. The positions of the American column are
            reconstructed from the recorded order of its ships.""",
            date=when(1942, 11, 12), entities=[ent("Daniel J. Callaghan", "Q94519", role="US commander", show=False),
                                               ent("Hiroaki Abe", "Q2734864", role="Japanese commander")])
    ship("us-van", -3000, -800, 290, 150, 1400, label="Van destroyers (4)", state="ready")
    ship("us-cruisers", -370, -1760, 290, 180, 2200, label="Cruisers (5)", state="ready")
    ship("us-rear", 2450, -2790, 290, 150, 1400, label="Rear destroyers (4)", state="ready")
    ship("jp-destroyers", -13500, 10000, 120, 500, 1500, label="Abe's destroyers", state="ready")
    ship("jp-hiei", -15200, 11200, 120, 90, 260, label="Hiei", state="ready")
    ship("jp-kirishima", -16500, 12000, 120, 90, 260, label="Kirishima", state="ready")
    ship("jp-nagara", -17500, 13500, 120, 300, 1200, label="Nagara and escorts", state="ready")
    st.put("jp-transports", at=P(-90000, 110000), facing=140, label="Tanaka's 11 transports", frame=False, conjectural=True, width=900, depth=400)

    # ---------------------------------------------------------------- step 2
    st.step("confused-approach", "Radar sees them; no one acts", "c. 01:25, 13 November",
            """The Japanese squadron slipped into the sound from the north-west, round the west of Savo Island,
            in rain and a dark moon. Several American ships had radar contacts from about 01:24, but poor radio
            discipline and an untried squadron kept the news from Callaghan, who tried to reconcile radar
            ranges with what he could see from the bridge. Abe hesitated too, his guns loaded with
            bombardment shells. Callaghan apparently meant to cross the enemy's T, but gave muddled orders
            and acted late.""",
            date=when(1942, 11, 13), light="night")
    ship("us-van", -4000, 2200, 340, 150, 1400, state="ready", move="advance")
    ship("us-cruisers", -3040, -430, 340, 180, 2200, state="ready", move="advance")
    ship("us-rear", -2010, -3250, 340, 150, 1400, state="ready", move="advance")
    ship("jp-destroyers", -9300, 5700, 120, 500, 1500, move="advance")
    ship("jp-hiei", -10800, 7000, 120, 90, 260, move="advance")
    ship("jp-kirishima", -12000, 7900, 120, 90, 260, move="advance")
    ship("jp-nagara", -13500, 8900, 120, 300, 1200, move="advance")
    st.note(P(-9800, 9800), "Savo Island: the Japanese pass to its west", "label", conjectural=True)

    # ---------------------------------------------------------------- step 3
    st.step("searchlights", "Searchlights and the first salvos", "01:48",
            """At 01:48 the destroyer Akatsuki and the battleship Hiei switched on searchlights and lit up the
            cruiser Atlanta barely 2,700 metres away. Ships on both sides opened fire without orders and the
            formations dissolved. Callaghan, seeing enemies all around, ordered odd-numbered ships to fire to
            starboard and even-numbered ones to port, a signal no earlier plan had prepared. In the point-blank
            melee the Japanese night drills and optical sights told.""",
            date=when(1942, 11, 13), light="night")
    ship("jp-destroyers", -6300, 3800, 130, 500, 1500, state="engaged", move="advance")
    ship("jp-hiei", -5300, 2400, 130, 90, 260, state="engaged", move="advance")
    ship("jp-kirishima", -8700, 5900, 130, 90, 260, state="engaged", move="advance")
    ship("jp-nagara", -9800, 7000, 130, 300, 1200, state="engaged", move="advance")
    st.put("us-van", state="engaged")
    st.put("us-cruisers", state="engaged")
    st.put("us-rear", state="engaged")
    st.note(P(-4400, 1300), "Atlanta lit up at 2,700 m", "clash", conjectural=True)

    # ---------------------------------------------------------------- step 4
    st.step("hiei-san-francisco", "Hiei draws the fire; San Francisco is mauled", "c. 01:50-02:00",
            """Hiei, ablaze with searchlights, ran straight through the American column and drew fire from
            Portland and several destroyers. Laffey passed within about six metres of her and raked her bridge,
            wounding Abe and killing his chief of staff, which crippled his control of the fight. Hiei and
            Kirishima then turned on San Francisco, 2,300 metres off, with Inazuma and Ikazuchi. Callaghan and
            Captain Young were killed and her steering failed, though she hit Hiei at least seventeen times,
            damaging her steering gear room.""",
            date=when(1942, 11, 13), light="night",
            entities=[ent("Daniel J. Callaghan", "Q94519", role="killed on San Francisco's bridge")])
    ship("us-van", -4700, 3300, 330, 150, 1400, state="engaged", move="attack")
    ship("jp-hiei", -4100, 1900, 140, 90, 260, state="engaged", move="charge")
    ship("jp-kirishima", -5400, 3800, 140, 90, 260, state="engaged", move="advance")
    ship("jp-destroyers", -6600, 4300, 130, 500, 1500, state="engaged", move="advance")
    st.note(P(-3100, 400), "San Francisco hit; Callaghan killed", "death", conjectural=True)
    st.note(P(-4200, 2000), "Laffey rakes Hiei's bridge", "clash", conjectural=True)

    # ---------------------------------------------------------------- step 5
    st.step("destroyers-lost", "Four American destroyers go down", "c. 02:00-02:26",
            """Amatsukaze's torpedoes tore Barton in half. Laffey was hit by shells from Hiei and a torpedo
            from Yukikaze and blew up. Cushing, crippled early, was finished by Teruzuki and later abandoned.
            Monssen was hit some 39 times in under two minutes and abandoned. Yudachi, left dead in the water
            by Aaron Ward and Sterett, was lost, and a torpedo from Amatsukaze crippled Juneau. At 02:26 Abe
            and Captain Hoover of Helena, the senior surviving American officer, broke off the fight.""",
            date=when(1942, 11, 13), light="night")
    st.put("us-van", state="wavering")
    st.put("us-rear", state="wavering")
    st.put("us-cruisers", state="wavering")
    ship("jp-destroyers", -5800, 3400, 140, 500, 1500, state="engaged")
    ship("jp-hiei", -3900, 1500, 160, 90, 260, state="burning")
    st.note(P(-2500, -1800), "Barton torn in half by torpedoes", "death", conjectural=True)
    st.note(P(-4600, 1600), "Cushing, Laffey, Monssen lost", "death", conjectural=True)
    st.note(P(-6800, 4800), "Yudachi crippled, abandoned", "event", conjectural=True)

    # ---------------------------------------------------------------- step 6
    st.step("abe-withdraws", "Abe breaks off; aircraft hammer Hiei", "13 November",
            """Abe, wounded and with Hiei's steering damaged, never shelled Henderson Field. At 03:00 Yamamoto
            put off the landing and the transports turned back toward the Shortlands. By dawn Hiei, Yudachi and
            Amatsukaze were crippled near Savo; Hiei was hit again and again by aircraft from Henderson Field,
            Enterprise and Espiritu Santo, and sank northwest of the island late that evening, perhaps scuttled
            by her crew. Atlanta sank at 20:00. Counting Juneau, torpedoed by a submarine as she left, American
            dead in this first action reached 1,439.""",
            date=when(1942, 11, 13), light="dawn")
    st.put("jp-hiei", at=P(-7000, 4200), facing=320, state="burning", move="retreat", conjectural=True)
    ship("jp-kirishima", -9000, 6800, 320, 90, 260, state="ready", move="retreat")
    ship("jp-destroyers", -8000, 5400, 320, 500, 1500, state="ready", move="retreat")
    ship("jp-nagara", -10500, 8200, 320, 300, 1200, state="ready", move="retreat")
    ship("us-cruisers", 5000, -6000, 100, 180, 2200, state="wavering", move="retreat")
    ship("us-van", 3500, -4800, 100, 150, 1400, state="wavering", move="retreat")
    ship("us-rear", 6500, -7000, 100, 150, 1400, state="wavering", move="retreat")
    st.put("jp-transports", at=P(-90000, 110000), frame=False)
    st.put("us-air", at=P(16100, -19800), label="Henderson Field aircraft",
           facing=330, frame=False, conjectural=False)
    st.fire("us-air", "jp-hiei", "Air attacks on Hiei")

    # ---------------------------------------------------------------- step 7
    st.step("air-battle-14-nov", "14 November: the air arm takes its toll", "Day, 14 November",
            """The failed bombardment was repeated by a second Japanese cruiser force under Mikawa, which
            shelled the airfield for 35 minutes without closing it. At daybreak aircraft from Henderson Field,
            Espiritu Santo and Enterprise struck it as it withdrew, sinking the heavy cruiser Kinugasa and
            damaging Maya and others. They then fell on Tanaka's convoy, sinking six transports and crippling a
            seventh; about 450 soldiers died. Four transports pressed on after dark.""",
            date=when(1942, 11, 14))
    st.hide("jp-hiei")
    for u in ("jp-destroyers", "jp-nagara", "jp-kirishima", "us-van", "us-cruisers", "us-rear"):
        st.hide(u)
    # Mikawa's force cruised round Savo during the bombardment, then left at about 02:30. The daybreak
    # strikes caught it far to the west (Kinugasa capsized SW of Rendova, 08°45'S 157°00'E, per her
    # article), well beyond this map, so it is shown leaving the sound with no strike arrow.
    st.put("jp-mikawa", at=P(-17000, 10500), start=P(-9000, 7500), label="Mikawa's cruisers", facing=290,
           width=500, depth=1500, state="ready", move="retreat", conjectural=True)
    st.put("us-air", at=P(16100, -19800), state="engaged", frame=False)
    st.note(P(-14000, 9200), "Leaving the sound; struck far to the west after dawn", "event", conjectural=True)

    # ---------------------------------------------------------------- step 8
    st.step("lee-arrives", "Lee's battleships meet Kondo's force", "22:55, 14 November",
            """Halsey had few undamaged ships, so he sent the new battleships Washington and South Dakota with
            four mismatched destroyers, chosen for their fuel, under Willis Lee. They entered Ironbottom Sound
            on the evening of 14 November and patrolled round Savo in column with the destroyers ahead.
            Kondo came through Indispensable Strait with Kirishima, two heavy cruisers, two light cruisers and
            destroyers, in separate groups. At 22:55 American radar picked up the enemy near Savo, about
            18,000 metres away.""",
            date=when(1942, 11, 14), light="night",
            entities=[ent("Willis Augustus Lee", "Q517781", role="US commander"),
                      ent("Nobutake Kondo", "Q922241", role="Japanese commander")])
    st.hide("jp-mikawa")
    st.hide("us-air")
    st.hide("jp-transports")
    ship("us-tf-dd", -6100, 5500, 300, 150, 1400, label="TF 64 destroyers (4)", state="ready")
    ship("us-washington", -3500, 4000, 300, 100, 250, label="Washington", state="ready")
    ship("us-south-dakota", -1940, 3100, 300, 100, 250, label="South Dakota", state="ready")
    ship("jp-sendai", -6500, 20500, 160, 300, 1200, label="Sendai group", state="ready")
    ship("jp-ayanami", -10500, 9500, 120, 90, 150, label="Ayanami", state="ready")
    ship("jp-nagara", -12500, 8500, 120, 400, 1800, label="Nagara and 4 destroyers",
         state="ready")
    ship("jp-kirishima", -17000, 12000, 120, 90, 260, label="Kirishima", state="ready")
    ship("jp-cruisers", -15600, 11000, 120, 180, 500, label="Atago, Takao", state="ready")

    # ---------------------------------------------------------------- step 9
    st.step("destroyers-sacrificed", "The American destroyers are wiped out", "23:17-23:48",
            """The two battleships opened fire on the Sendai group at 23:17 by radar, then ceased fire when it
            vanished from the screen. Five minutes later the four destroyers met Ayanami and the Nagara group.
            Nagara's gunfire exploded Preston's magazines, while Ayanami's shells and a torpedo took the bow off
            Walke; both sank within ten minutes. Another torpedo blew the bow off Benham, and Gwin was hit in her
            engine room. Lee ordered Benham and Gwin to retire at 23:48.""",
            date=when(1942, 11, 14), light="night")
    ship("us-tf-dd", -6200, 5600, 300, 150, 1400, state="engaged", move="attack")
    ship("us-washington", -4300, 4400, 300, 100, 250, state="engaged", move="advance")
    ship("us-south-dakota", -2700, 3500, 300, 100, 250, state="ready", move="advance")
    ship("jp-sendai", -5500, 11500, 200, 300, 1200, state="ready", move="advance")
    ship("jp-ayanami", -8300, 7600, 120, 90, 150, state="engaged", move="attack")
    ship("jp-nagara", -9600, 7500, 120, 400, 1800, state="engaged", move="advance")
    st.fire("us-washington", "jp-sendai", "Radar fire, 23:17")
    st.note(P(-6800, 6200), "Preston and Walke sunk", "death", conjectural=True)

    # --------------------------------------------------------------- step 10
    st.step("south-dakota", "South Dakota is blind and lit up", "c. 23:35-00:17, 15 November",
            """Washington swung left behind the burning destroyers. South Dakota suffered electrical failures
            that left most guns, her radar and radios dead, and, turning to avoid Benham, was silhouetted by the
            flames. Kondo, told that the American destroyers had been beaten, turned his bombardment force toward
            Guadalcanal. From about midnight Kirishima and other ships lit and fired on South Dakota with guns
            and torpedoes, while the almost helpless ship could barely return fire.""",
            date=when(1942, 11, 15), light="night")
    ship("us-washington", -3500, -1500, 215, 100, 250, state="ready", move="advance")
    ship("us-south-dakota", -3400, 2700, 330, 100, 250, state="wavering", move="advance")
    ship("us-tf-dd", -5600, 4600, 300, 150, 1400, state="wavering")
    ship("jp-kirishima", -8300, 5100, 130, 90, 260, state="engaged", move="attack")
    ship("jp-cruisers", -9500, 6000, 130, 180, 500, state="engaged", move="advance")
    ship("jp-nagara", -8700, 6400, 130, 400, 1800, state="ready", move="advance")
    ship("jp-ayanami", -6000, 5200, 150, 90, 150, state="burning", move="advance")
    st.note(P(-4400, 3700), "South Dakota lit by searchlights", "event", conjectural=True)

    # --------------------------------------------------------------- step 11
    st.step("washington-strikes", "Washington pummels Kirishima", "Midnight-01:04, 15 November",
            """Unseen by the Japanese, Washington closed to about 8,200 metres and, once searchlights
            showed which ship was South Dakota, fired at Kirishima. Between eight and twenty main-battery
            and at least seventeen secondary shells disabled her turrets, flooded her and jammed her rudder so
            that she circled helplessly. Kondo called every ship to converge at 00:25; Kagero's and Oyashio's
            torpedoes missed. Washington then steamed north-west toward the Russell Islands, drawing the
            Japanese away, and Kondo retired about 01:04.""",
            date=when(1942, 11, 15), light="night")
    ship("us-washington", -3500, -1500, 325, 100, 250, state="engaged", move="attack")
    ship("jp-kirishima", -8200, 5200, 80, 90, 260, state="burning", move="rout")
    st.fire("us-washington", "jp-kirishima", "Main and secondary batteries")
    ship("us-south-dakota", -2000, -2300, 150, 100, 250, state="wavering", move="retreat")
    ship("us-tf-dd", -3500, 600, 150, 150, 1400, state="wavering", move="retreat")
    ship("jp-cruisers", -10500, 6800, 300, 180, 500, state="ready", move="retreat")
    ship("jp-nagara", -11000, 7600, 300, 400, 1800, state="ready", move="retreat")
    st.note(P(-8200, 5900), "Kirishima circles, steering jammed", "event", conjectural=True)

    # --------------------------------------------------------------- step 12
    st.step("transports-beach", "The convoy is beached and the offensive ends", "Morning, 15 November",
            """Kondo had broken off believing the way clear for the convoy, apparently disregarding the threat
            of air attack in the morning. The four remaining transports beached themselves at Tassafaronga by
            04:00, and aircraft, field artillery and the destroyer Meade set them afire; only 2,000 to 3,000
            of the embarked troops got ashore. Kirishima and the destroyer Ayanami had gone down in the night.
            Unable to neutralize Henderson Field, Japan could not mount another offensive; on 31 December it
            agreed to evacuate the island, and the last troops left in early February 1943.""",
            date=when(1942, 11, 15))
    st.put("jp-kirishima", state="sunk")
    st.put("jp-ayanami", state="sunk")
    st.put("jp-transports", at=P(-3500, -13700), facing=180, frame=True, state="aground", width=900, depth=400, label="Transports beached", conjectural=True)
    st.hide("jp-nagara")
    st.hide("jp-cruisers")
    st.put("us-air", at=P(16100, -19800), label="Henderson Field aircraft", facing=270,
           state="engaged", frame=False, conjectural=False)
    st.fire("us-air", "jp-transports", "Air and gun attacks")
    st.note(P(-3200, -12600), "4 transports burn on the beach", "event", conjectural=True)

    savo = ellipse(P(-9730, 13060), 2400, 2800)
    return st.doc(
        slug="naval-battle-of-guadalcanal", kind="naval_battle", schema=3,
        entity={"name": "Naval Battle of Guadalcanal", "wikidata": "Q696438"},
        title="Naval Battle of Guadalcanal", date_label="12-15 November 1942", year=1942,
        intro="""In mid-November 1942 the Imperial Japanese Navy tried to run eleven transports carrying 7,000
        troops to Guadalcanal and to wreck Henderson Field first with a battleship bombardment. Over four
        days, with two night actions in Ironbottom Sound, the sea between Savo Island and Guadalcanal, an
        improvised American squadron under Callaghan and then a battleship pair under Lee stood in the way.
        The first night was a chaotic point-blank brawl that cost both sides heavily; on the second,
        Washington's guns wrecked Kirishima, which sank before dawn. Aircraft from Henderson Field, Espiritu
        Santo and Enterprise sank most of the transports, and most of the troops and supplies never reached
        the island.""",
        outcome="American victory: Henderson Field held, the Japanese lost two battleships and most of the convoy.",
        uncertainty="""Ship-by-ship tracks, headings and the exact places of the two night actions are
        reconstructed from timed narrative accounts, not from surveyed plots, and are marked conjectural.
        Ships are grouped into the formations recorded for each force. The American column's course when
        contact began and the position of the transports on 14 November are not precisely recorded and are
        reconstructed. The daybreak strikes on Mikawa's cruisers fell far to the west (Kinugasa sank southwest
        of Rendova), outside Ironbottom Sound; only that force's departure from the sound is reconstructed.
        Two times are given for the crew's abandonment of Cushing, 02:30 and 03:15, and Hiei sank perhaps
        after being scuttled by her remaining crew. Death tolls depend on scope: 1,439 American dead for the first night including
        Juneau against about 1,732 for the whole battle, and a range of 550-800 Japanese dead for the first
        night against about 1,900 overall, not counting the transports.""",
        sources=[{"title": "Naval Battle of Guadalcanal - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Naval_Battle_of_Guadalcanal", "kind": "web"},
                 {"title": "Japanese cruiser Kinugasa - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Japanese_cruiser_Kinugasa", "kind": "web"}],
        sides=[
            {"id": "us", "name": "United States", "color": "#1d4ed8", "polity": {"name": "United States", "wikidata": "Q30"},
             "commanders": [{"name": "William Halsey Jr.", "wikidata": "Q439984", "role": "theatre commander"},
                            {"name": "Daniel J. Callaghan", "wikidata": "Q94519", "role": "first-night commander, killed"},
                            {"name": "Norman Scott", "wikidata": "Q74514", "role": "rear admiral, killed"},
                            {"name": "Willis Augustus Lee", "wikidata": "Q517781", "role": "second-night commander"}],
             "strength": "First night: 2 heavy and 3 light cruisers, 8 destroyers. Second night: 2 battleships, 4 destroyers",
             "losses": "2 light cruisers, 7 destroyers sunk; c. 1,732 killed, 36 aircraft"},
            {"id": "jp", "name": "Empire of Japan", "color": "#b91c1c", "polity": {"name": "Empire of Japan", "wikidata": "Q188712"},
             "commanders": [{"name": "Isoroku Yamamoto", "wikidata": "Q152325", "role": "Combined Fleet"},
                            {"name": "Hiroaki Abe", "wikidata": "Q2734864", "role": "first-night commander, wounded"},
                            {"name": "Nobutake Kondo", "wikidata": "Q922241", "role": "second-night commander"},
                            {"name": "Raizo Tanaka", "wikidata": "Q3929698", "role": "transport convoy"},
                            {"name": "Gunichi Mikawa", "wikidata": "Q435915", "role": "8th Fleet cruisers"}],
             "strength": "2 battleships, 6 heavy and 4 light cruisers, 22 destroyers, 11 transports",
             "losses": "2 battleships, 1 cruiser, 3 destroyers, 11 transports lost; c. 1,900 killed (excluding transports), 64 aircraft"},
        ],
        units=[
            {"id": "us-van", "side": "us", "kind": "warship", "label": "Van destroyers (4)", "strength": "4 destroyers"},
            {"id": "us-cruisers", "side": "us", "kind": "warship", "label": "Cruisers (5)", "strength": "San Francisco, Portland, Helena, Atlanta, Juneau"},
            {"id": "us-rear", "side": "us", "kind": "warship", "label": "Rear destroyers (4)", "strength": "4 destroyers"},
            {"id": "us-tf-dd", "side": "us", "kind": "warship", "label": "TF 64 destroyers (4)", "strength": "Walke, Preston, Benham, Gwin"},
            {"id": "us-washington", "side": "us", "kind": "warship", "label": "Washington", "strength": "9 x 16-in guns"},
            {"id": "us-south-dakota", "side": "us", "kind": "warship", "label": "South Dakota", "strength": "9 x 16-in guns"},
            {"id": "us-air", "side": "us", "kind": "group", "label": "Henderson Field aircraft", "strength": "Marine, Navy and USAAF aircraft"},
            {"id": "jp-destroyers", "side": "jp", "kind": "warship", "label": "Abe's destroyers", "strength": "11 destroyers"},
            {"id": "jp-hiei", "side": "jp", "kind": "warship", "label": "Hiei", "strength": "battleship, 8 x 14-in guns"},
            {"id": "jp-kirishima", "side": "jp", "kind": "warship", "label": "Kirishima", "strength": "battleship, 8 x 14-in guns"},
            {"id": "jp-nagara", "side": "jp", "kind": "warship", "label": "Nagara and escorts", "strength": "light cruiser plus destroyers"},
            {"id": "jp-transports", "side": "jp", "kind": "transport", "label": "Tanaka's 11 transports", "strength": "11 transports"},
            {"id": "jp-mikawa", "side": "jp", "kind": "fleet", "label": "Mikawa's cruisers", "strength": "4 heavy, 2 light cruisers, 6 destroyers"},
            {"id": "jp-sendai", "side": "jp", "kind": "warship", "label": "Sendai group", "strength": "Sendai, Shikinami, Uranami"},
            {"id": "jp-ayanami", "side": "jp", "kind": "warship", "label": "Ayanami", "strength": "1 destroyer"},
            {"id": "jp-cruisers", "side": "jp", "kind": "warship", "label": "Atago, Takao", "strength": "2 heavy cruisers"},
        ],
        terrain=[
            {"id": "savo", "kind": "island", "label": "Savo Island", "area": savo},
            {"id": "cape-esperance", "kind": "label", "label": "Cape Esperance", "at": P(-22200, 0)},
            {"id": "kokumbona", "kind": "village", "label": "Kokumbona", "at": P(1500, -19500)},
            {"id": "tassafaronga", "kind": "label", "label": "Tassafaronga", "at": P(-3930, -13130)},
            {"id": "sound", "kind": "label", "label": "Ironbottom Sound", "at": P(2000, 3000)},
        ],
    )
