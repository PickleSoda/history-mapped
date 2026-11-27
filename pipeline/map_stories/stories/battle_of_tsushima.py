"""Battle of Tsushima, 27-28 May 1905 - map story builder.

Anchors: infobox P625 (130.15, 34.45) for the day-one action (east of Tsushima Island, Okinoshima
~23 km south-south-west of it); Masampo, Sasebo, Pusan, Ulleungdo, Liancourt Rocks from `places`.
Day two (surrender) is framed on Liancourt Rocks ("Takeshima" in the article), conjectural.
Orientation: Russians in line ahead steering NNE (about 23 deg) for Vladivostok, Second Division behind First.
Japanese come from the north-east on the opposite heading (about 235), turn in succession and end on the
Russian east side, finally crossing ahead of the head of the Russian column. Exact tracks are reconstructed.
Sources: Wikipedia "Battle of Tsushima" (Prelude, Battle sections, infobox).
"""
from pipeline.map_stories.geo import bearing, dest, offset
from pipeline.map_stories.layout import Story, behind, facing_off, local_frame

ANCHOR = (130.15, 34.45)
P = local_frame(ANCHOR)
LIAN = (131.8647, 37.2424)
Q = local_frame(LIAN)
MAS = (128.5674, 35.197)
SASEBO = (129.71529, 33.18)
PUSAN = (129.07524, 35.17995)
OKI = (130.10446, 34.24402)
ULL = (130.85861, 37.50111)
TSUSHIMA = [[129.16685, 34.10403], [129.21431, 34.08397], [129.28205, 34.13034], [129.31577, 34.26297], [129.39328, 34.29687], [129.35622, 34.29849], [129.3995, 34.41317], [129.35173, 34.38635], [129.4737, 34.55572], [129.43323, 34.61732], [129.47953, 34.61735], [129.49779, 34.66891], [129.44968, 34.70664], [129.39689, 34.63937], [129.31975, 34.64707], [129.2859, 34.56258], [129.34479, 34.53177], [129.27382, 34.46862], [129.28176, 34.44835], [129.30451, 34.46418], [129.31206, 34.44995], [129.29485, 34.43286], [129.28559, 34.44364], [129.27836, 34.44431], [129.27329, 34.44054], [129.27662, 34.37318], [129.22718, 34.36186], [129.28793, 34.33918], [129.28107, 34.38343], [129.31216, 34.38992], [129.29845, 34.37047], [129.30779, 34.33675], [129.32032, 34.37026], [129.35558, 34.37475], [129.35258, 34.27999], [129.26678, 34.32827], [129.28948, 34.30438], [129.29081, 34.27572], [129.256, 34.31153], [129.22222, 34.29032], [129.22779, 34.32433], [129.20437, 34.33127], [129.16685, 34.10403]]

RUS_FACE = 23
JAP_FACE = 235


def col(uid, at, face, length=1800, width=90, **kw):
    d = dict(at=at, facing=face, width=width, depth=length, shape="block")
    d.update(kw)
    return d


def build() -> dict:
    st = Story()

    # 1 contact
    st.step("contact", "A hospital ship's lights in the fog", "02:45-05:05, 27 May",
        """The Russian Second and Third Pacific Squadrons creep north-east towards the strait in radio silence and thick fog, keeping clear of the shipping lanes. At 02:45 the auxiliary cruiser Shinano Maru sights three lights, the lit hospital ship Orel, which the rules of war required to stay lit. At 04:30 she closes, finds no guns, and then makes out ten more shapes in the mist. At 04:55 she wires the Combined Fleet at Masampo that the enemy is in grid 203. Tōgō has the message at 05:05.""")
    st.put("r-div1", col("r-div1", P(-3500, -9500), RUS_FACE, 1800, 90, frame=True))
    st.put("r-div2", behind(st.pl("r-div1"), 700, depth=1800))
    st.put("r-div3", behind(st.pl("r-div2"), 700, depth=1800))
    st.put("r-cruisers", col("r-cruisers", P(-7500, -11000), RUS_FACE, 1500, 120))
    st.put("r-aux", col("r-aux", P(-8200, -13500), RUS_FACE, 1500, 130))
    st.put("r-orel", col("r-orel", P(-11500, -11000), RUS_FACE, 160, 30))
    st.put("j-scout", col("j-scout", P(-15500, -9500), 60, 180, 40))
    st.fire("j-scout", dest(P(-15500, -9500), bearing(P(-15500, -9500), MAS), 9000), "wireless to Masampo")
    for i, uid in enumerate(("j-div1", "j-div2", "j-cruisers", "j-dd", "j-tb")):
        st.put(uid, at=list(offset(MAS, 0, 1500 * i)), facing=90, width=900, depth=300, shape="block", frame=False, conjectural=True)
    st.pin("r-rozh", "r-div1")
    st.pin("j-togo", "j-div1")
    st.put("j-togo", frame=False)
    st.note(P(-14000, -10000), "Orel's lights seen, 02:45", "event")

    # 2 sortie
    st.step("sortie", "Tōgō puts to sea", "06:34, 27 May",
        """Before leaving, Tōgō telegraphs Tokyo that the fleet will attack at once, noting fine weather but high waves. Over forty vessels follow Mikasa out of Masampo. Scouting cruisers keep the Russian column under shadow and report its course by wireless every few minutes. Although fog limits sight to about eight kilometres, Tōgō later wrote that the enemy was as clear to his staff, thirty to forty miles away, as if under their eyes.""")
    st.put("r-div1", move="advance", at=P(-1500, -5500))
    st.put("r-div2", behind(st.pl("r-div1"), 700, depth=1800), move="advance")
    st.put("r-div3", behind(st.pl("r-div2"), 700, depth=1800), move="advance")
    st.put("r-cruisers", at=P(-5500, -7000), move="advance")
    st.put("r-aux", at=P(-6200, -9500), move="advance")
    st.put("r-orel", at=P(-9500, -7000), move="advance")
    st.put("j-scout", at=P(-13500, -5500), move="advance")
    st.put("j-div1", at=P(10000, 14000), facing=235, move="advance", frame=False, width=90, depth=2000)
    st.put("j-div2", at=P(12500, 16000), facing=235, move="advance", frame=False, width=90, depth=1800)
    st.put("j-cruisers", at=P(13500, 10500), facing=235, move="advance", frame=False, width=400, depth=1500)
    st.put("j-dd", at=P(6000, 17000), facing=225, move="advance", frame=False, width=500, depth=700)
    st.put("j-tb", at=P(14000, 18500), facing=225, move="advance", frame=False, width=600, depth=700)

    # 3 sighting
    st.step("sighting", "The fleets sight each other", "13:40-13:55",
        """At 13:40 the two fleets come into view. The Russians stand north-north-east in one long line led by the four newest Borodino-class battleships, with the older ships of the other two divisions behind and the cruisers and auxiliaries off the flank. The Japanese battle line approaches from the north-east on the opposite heading. At about 13:55 Tōgō hoists the Z flag, the message that the empire's fate rests on this battle and every man must do his full duty.""")
    st.put("r-div1", at=P(-2000, -3000), move="advance")
    st.put("r-div2", behind(st.pl("r-div1"), 700, depth=1800), move="advance")
    st.put("r-div3", behind(st.pl("r-div2"), 700, depth=1800), move="advance")
    st.put("r-cruisers", at=P(-5200, -4300), move="advance")
    st.put("r-aux", at=P(-6000, -7000), move="advance")
    st.put("r-orel", at=P(-8500, -5000), move="advance")
    st.put("j-scout", at=P(-6500, 1500), move="advance")
    for uid, pt in (("j-div1", P(5500, 5500)), ("j-div2", P(7300, 7000)), ("j-cruisers", P(8500, 3000)), ("j-dd", P(2500, 9500)), ("j-tb", P(9500, 9500))):
        st.put(uid, at=pt, move="advance", frame=True)
    st.note(P(3000, 3500), "Z flag hoisted c. 13:55", "label")

    # 4 turn
    st.step("turn", "The turn in succession", "c. 14:00-14:08",
        """Tōgō leads across the Russian front and then orders his ships to reverse course, each turning at the same spot in succession. The manoeuvre is risky, for the pivot point is within range of the whole Russian line. Rozhestvensky can charge in line abreast or fight a formal pitched battle, and he chooses the second. At 14:08 Mikasa is hit at roughly 7,000 metres and the Japanese reply from 6,400.""")
    st.put("j-div1", at=P(2500, -600), facing=330, move="advance", via=(P(4200, 1800), P(3000, 0)))
    st.put("j-div2", at=P(5200, 3600), facing=235, move="advance")
    st.put("j-cruisers", at=P(8000, -1000), facing=205, move="advance")
    st.put("j-dd", at=P(3500, 6500), move="advance")
    st.put("j-tb", at=P(9500, 6500), move="advance")
    st.put("r-div1", at=P(-1700, -2300), move="advance", state="engaged")
    st.put("r-div2", behind(st.pl("r-div1"), 700, depth=1800), move="advance")
    st.put("r-div3", behind(st.pl("r-div2"), 700, depth=1800), move="advance")
    st.put("r-cruisers", at=P(-4800, -3300), move="advance")
    st.put("r-aux", at=P(-5600, -6000), move="advance")
    st.put("r-orel", at=P(-8000, -4000), move="advance")
    st.note(P(3800, 900), "Turn point (conjectural)", "label", conjectural=True)

    # 5 opening exchange
    st.step("opening", "Gunnery on parallel courses", "14:08-14:45",
        """Both lines now steam north-north-east side by side, the Japanese at 15 knots and the Russians at 11. Russian shooting proves better than expected, and Mikasa takes fifteen hits in five minutes. Japanese fire is faster and more accurate, and within thirty minutes most Russian battleships are crippled. A Russian staff officer in Knyaz Suvorov compared the storm of shells to something that could not be counted, with plates torn open and steel set alight.""")
    st.put("j-div1", at=P(4000, -3000), facing=RUS_FACE, move="advance", state="engaged", width=90, depth=2000)
    st.put("j-div2", behind(st.pl("j-div1"), 500, depth=1800), move="advance", state="engaged")
    st.put("j-cruisers", at=P(8000, -5500), facing=RUS_FACE, move="advance", width=300, depth=1600)
    st.put("r-div1", state="engaged", at=P(-1900, -2500))
    st.put("r-div2", state="engaged")
    st.fire("j-div1", st.at("r-div1"), "fire at 6,400 m")
    st.fire("r-div1", st.at("j-div1"), "fire from 7,000 m")
    st.note(P(1000, -2700), "Mikasa hit 15 times in 5 min", "clash")

    # 6 T
    st.step("tcross", "Crossing the T", "14:45-c. 15:40",
        """By 14:45 the Japanese line has worked ahead of the Russian column and crossed its head, so that Tōgō's ships fire full broadsides while the Russians answer only with forward guns. About ninety minutes into the fight Oslyabya, of Rozhestvensky's second division, goes down, the first modern armoured warship sunk by gunfire alone. A hit from the battleship Fuji detonates the magazines of Borodino. Rozhestvensky is knocked out by a splinter in the skull.""")
    st.put("j-div1", at=P(800, 700), facing=290, move="advance", state="engaged", width=90, depth=2000)
    st.put("j-div2", behind(st.pl("j-div1"), 500, depth=1800), move="advance")
    st.put("j-cruisers", at=P(4500, -2200), facing=300, move="advance")
    st.put("r-div1", at=P(-800, -3000), move="advance", state="burning")
    st.put("r-div2", behind(st.pl("r-div1"), 700, depth=1800), move="advance", state="wavering")
    st.put("r-div3", behind(st.pl("r-div2"), 700, depth=1800), move="advance")
    st.put("r-cruisers", at=P(-4500, -3800), state="wavering")
    st.fire("j-div1", st.at("r-div1"), "broadsides")
    st.note(P(-2800, -4200), "Oslyabya sinks", "death", conjectural=True)
    st.note(P(-600, -3600), "Borodino blows up", "death", conjectural=True)

    # 7 dusk
    st.step("dusk", "Command passes to Nebogatov", "c. 17:30-19:30",
        """Four Russian battleships are lost by sunset: Knyaz Suvorov, Oslyabya, Imperator Aleksandr III and Borodino. The Japanese suffer only light damage. At 17:30 the destroyer Buyniy takes off the wounded Rozhestvensky and his staff from the burning Suvorov. Rear Admiral Nebogatov takes over and leads the survivors north towards Vladivostok, with Oryol and the older ships of his Third Squadron, harried by Japanese cruisers and the fleet astern.""")
    st.put("r-div1", state="sunk")
    st.put("r-div2", state="sunk")
    st.put("r-oryol", col("r-oryol", P(-800, -1500), RUS_FACE, 200, 40, state="wavering"))
    st.put("r-div3", at=P(1200, 2800), move="advance", state="wavering", width=90, depth=1800)
    st.put("r-cruisers", at=P(-3200, 600), move="advance", state="wavering")
    st.put("r-aux", at=P(-3500, -2800), move="advance", state="wavering")
    st.put("r-orel", at=P(-5000, -2500), move="advance")
    st.put("j-div1", at=P(7000, 1000), facing=RUS_FACE, move="advance", state="ready")
    st.put("j-div2", behind(st.pl("j-div1"), 500, depth=1800), move="advance", state="ready")
    st.put("j-cruisers", at=P(3500, 2500), facing=RUS_FACE, move="advance", state="engaged")
    st.put("j-dd", at=P(1500, 9500), facing=200, move="advance")
    st.put("j-tb", at=P(10500, 5000), facing=270, move="advance")
    st.note(P(-1200, -3300), "Suvorov burning; Rozhestvensky taken off 17:30", "event")

    # 8 night
    st.step("night", "Destroyers and torpedo boats", "20:00-23:00",
        """After dark, 21 destroyers and 45 torpedo boats strike from the north, east and west and push the Russians west. Attacks continue for three hours, and collisions occur. The Russians scatter into small groups, then give away their positions when their searchlights light up the attackers. The old battleship Navarin runs onto floating mines and is torpedoed four times; only three of her 622 men survive. Sissoi Veliky is crippled, and the armoured cruisers Nakhimov and Vladimir Monomakh are badly hit.""")
    st.put("r-oryol", at=P(1500, 2800), state="ready", move="advance")
    st.put("r-div3", at=P(2300, 4200), state="ready", move="advance")
    st.put("r-navarin", col("r-navarin", P(-6200, 800), RUS_FACE, 120, 30, state="sunk"))
    st.put("r-cripples", col("r-cripples", P(-3500, 3500), 270, 600, 100, state="wavering"))
    st.put("r-cruisers", at=P(-1200, 6000), state="ready", move="advance")
    st.put("r-aux", at=P(-4800, 1500), state="ready", move="advance")
    st.put("r-orel", at=P(-7500, 3500), state="ready", move="advance")
    st.put("j-div1", at=P(10000, 6000), facing=RUS_FACE, move="advance")
    st.put("j-div2", at=P(11000, 3800), facing=RUS_FACE, move="advance")
    st.put("j-cruisers", at=P(5000, 5500), facing=RUS_FACE, move="advance", state="ready")
    st.put("j-dd", at=P(1000, 8500), facing=180, move="attack", state="engaged")
    st.put("j-tb", at=P(6000, 3500), facing=270, move="attack", state="engaged")
    st.put("j-tbw", col("j-tbw", P(-9000, 6000), 100, 700, 600, state="engaged"))
    st.put("j-tbw", at=P(-5000, 4000), move="attack")
    st.note(P(-6200, 1200), "Navarin mined and torpedoed", "death", conjectural=True)

    # 9 surrender
    st.step("surrender", "Nebogatov's squadron surrenders", "05:23-c. 10:30, 28 May",
        camera={"center": [131.86, 37.15], "zoom": 9.6}, narrative="""At 05:23 the remnant of the Russian fleet is sighted heading north-east. Tōgō's battleships surround Nebogatov's squadron south of the island called Takeshima and open fire at 12,000 metres. Outranged and slower, Nebogatov orders his four remaining battleships to surrender, and hoists the XGE signal, which the Japanese cannot at first read. Only when engines stop does Tōgō cease fire. Izumrud slips away to the south-east.""")
    for uid in ("r-div1", "r-div2", "r-rozh", "r-div3", "r-oryol", "r-cruisers", "r-aux", "r-orel", "r-cripples", "r-navarin", "j-div1", "j-div2", "j-cruisers", "j-dd", "j-tb", "j-tbw", "j-scout"):
        st.hide(uid)
    st.put("r-neb", col("r-neb", Q(0, -12000), 40, 1800, 90, state="engaged", conjectural=True,
                        frame=True))
    st.put("r-izumrud", col("r-izumrud", Q(1200, -10500), 40, 130, 25, conjectural=True))
    st.put("j-bb", col("j-bb", Q(-9500, -3500), 132, 2000, 90, state="engaged", conjectural=True))
    st.put("j-bb2", col("j-bb2", Q(9000, -4500), 225, 1800, 90, state="engaged", conjectural=True))
    st.put("j-light", col("j-light", Q(1000, -3000), 180, 1200, 300, conjectural=True))
    st.pin("r-nebo", "r-neb")
    st.pin("j-togo", "j-bb")
    st.put("r-izumrud", at=Q(9000, -20000), move="retreat", facing=135)
    st.note(Q(0, -9000), "XGE hoisted; fire ceases when engines stop", "event")

    # 10 captures
    st.step("capture", "Rozhestvensky's capture and the stragglers", "afternoon, 28 May",
        camera={"center": [131.71, 37.0], "zoom": 9.6}, narrative="""Rozhestvensky's staff has moved to the destroyer Byedoviy, which with Grozniy is heading for Vladivostok. Japanese destroyers Sazanami and Kagerō, repaired at Ulsan, meet them at 15:25. Byedoviy stops and raises a white flag, with the wounded admiral aboard. Grozniy escapes in the dusk and becomes one of only three Russian warships to reach Vladivostok. The captured admiral reaches Sasebo on 30 May under tow by the cruiser Akashi.""")
    for uid in ("r-neb", "j-bb", "j-bb2", "j-light", "r-izumrud"):
        st.hide(uid)
    st.put("r-byed", col("r-byed", Q(-15000, -26000), 20, 100, 25, conjectural=True, frame=True))
    st.put("r-groz", col("r-groz", Q(-14200, -25000), 20, 100, 25, conjectural=True))
    st.put("j-saza", col("j-saza", Q(-18500, -29500), 35, 100, 25, conjectural=True))
    st.put("j-kage", col("j-kage", Q(-14000, -30500), 20, 100, 25, conjectural=True))
    st.put("r-groz", at=Q(-11500, -17000), move="retreat", frame=True)
    st.put("r-byed", state="captured", by="j", at=Q(-15200, -26500), facing=20)
    st.put("j-saza", facing_off(st.pl("r-byed"), 20, gap=250, width=100, state="engaged"))
    st.put("j-kage", at=Q(-10500, -22500), move="pursuit", state="engaged")
    st.note(Q(-15000, -26500), "Byedoviy surrenders, 15:25", "capture", conjectural=True)

    return st.doc(slug="battle-of-tsushima", kind="naval_battle",
        entity={"name": "Battle of Tsushima", "wikidata": "Q208127"},
        title="Battle of Tsushima", date_label="27-28 May 1905", year=1905,
        intro="""In May 1905 Russia's Baltic fleet, renamed the Second and Third Pacific Squadrons, reached the end of a voyage of some 18,000 nautical miles. Its aim was to reach Vladivostok and challenge Japan's grip on the sea around Manchuria. Admiral Rozhestvensky chose the shortest route, through the Tsushima Strait between Korea and Kyushu. Admiral Tōgō Heihachirō's Combined Fleet waited with faster ships, better gunnery and wireless reports from scouting cruisers. In an afternoon action on 27 May, a night torpedo assault and a surrender at sea next morning, almost the whole Russian force was sunk, captured or disarmed. This replay follows each phase, with the Japanese turn, the crossing of the T and the surrender south of Takeshima.""",
        outcome="Decisive Japanese victory: the Russian fleet was destroyed or captured, and Russia sued for peace at Portsmouth in September 1905.",
        uncertainty="""The sources give clock times and relative positions rather than coordinates. Ship tracks, the turn point, the side of the Russian column on which the Japanese fought, and every day-two position are reconstructed from the mainstream account and marked conjectural. The article places the surrender south of Takeshima; the map uses Liancourt Rocks as an anchor, though the name has been applied to Ulleungdo in some period accounts. Individual ships are grouped into divisions, and the grouping, order and spacing of the lines are schematic. Positions of the destroyers during the capture of Byedoviy are reconstructed.""",
        sources=[{"title": "Battle of Tsushima - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Tsushima", "kind": "web"}],
        sides=[
            {"id": "j", "name": "Japan", "color": "#b91c1c", "polity": {"name": "Imperial Japanese Navy", "wikidata": "Q219712"},
             "commanders": [{"name": "Tōgō Heihachirō", "wikidata": "Q296785", "role": "Combined Fleet commander"},
                            {"name": "Kamimura Hikonojō", "wikidata": "Q725369", "role": "Second Division"}],
             "strength": "4 battleships, 29 cruisers, 4 gunboats, 21 destroyers, 45 torpedo boats, 22 auxiliaries",
             "losses": "117 dead, 583 wounded, 3 torpedo boats sunk"},
            {"id": "r", "name": "Russia", "color": "#1d4ed8", "polity": {"name": "Imperial Russian Navy", "wikidata": "Q583941"},
             "commanders": [{"name": "Zinovy Rozhestvensky", "wikidata": "Q453702", "role": "Second Pacific Squadron"},
                            {"name": "Nikolai Nebogatov", "wikidata": "Q967806", "role": "Third Squadron; took command"}],
             "strength": "8 battleships, 3 coastal battleships, 9 cruisers, 9 destroyers, 9 auxiliaries",
             "losses": "5,045 dead, 803 wounded, 6,016 captured; 6 battleships sunk, 2 captured"},
        ],
        units=[
            {"id": "j-div1", "side": "j", "kind": "warship", "label": "Tōgō: 1st Division battleships", "strength": "4 battleships"},
            {"id": "j-div2", "side": "j", "kind": "warship", "label": "Kamimura's cruiser division"},
            {"id": "j-cruisers", "side": "j", "kind": "warship", "label": "Japanese cruisers"},
            {"id": "j-dd", "side": "j", "kind": "warship", "label": "Destroyers", "strength": "21 destroyers"},
            {"id": "j-tb", "side": "j", "kind": "warship", "label": "Torpedo boats (east)", "strength": "45 torpedo boats in all"},
            {"id": "j-tbw", "side": "j", "kind": "warship", "label": "Torpedo boats (west)"},
            {"id": "j-scout", "side": "j", "kind": "warship", "label": "Shinano Maru, scout"},
            {"id": "j-togo", "side": "j", "kind": "commander", "label": "Tōgō in Mikasa"},
            {"id": "j-bb", "side": "j", "kind": "warship", "label": "Battleships (north-west)"},
            {"id": "j-bb2", "side": "j", "kind": "warship", "label": "Battleships (east)"},
            {"id": "j-light", "side": "j", "kind": "warship", "label": "Cruisers and escorts"},
            {"id": "j-saza", "side": "j", "kind": "warship", "label": "Sazanami"},
            {"id": "j-kage", "side": "j", "kind": "warship", "label": "Kagerō"},
            {"id": "r-div1", "side": "r", "kind": "warship", "label": "1st Div.: Borodino class", "strength": "4 new battleships"},
            {"id": "r-div2", "side": "r", "kind": "warship", "label": "2nd Division (Oslyabya)"},
            {"id": "r-div3", "side": "r", "kind": "warship", "label": "3rd Sqn, Nebogatov"},
            {"id": "r-oryol", "side": "r", "kind": "warship", "label": "Oryol"},
            {"id": "r-cruisers", "side": "r", "kind": "warship", "label": "Russian cruisers", "strength": "9 cruisers"},
            {"id": "r-aux", "side": "r", "kind": "transport", "label": "Auxiliaries and transports"},
            {"id": "r-orel", "side": "r", "kind": "ship", "label": "Hospital ship Orel"},
            {"id": "r-navarin", "side": "r", "kind": "warship", "label": "Navarin"},
            {"id": "r-cripples", "side": "r", "kind": "warship", "label": "Sissoi Veliky, Nakhimov, Monomakh"},
            {"id": "r-neb", "side": "r", "kind": "warship", "label": "Nebogatov's squadron", "strength": "4 battleships"},
            {"id": "r-izumrud", "side": "r", "kind": "warship", "label": "Izumrud"},
            {"id": "r-byed", "side": "r", "kind": "warship", "label": "Byedoviy"},
            {"id": "r-groz", "side": "r", "kind": "warship", "label": "Grozniy"},
            {"id": "r-rozh", "side": "r", "kind": "commander", "label": "Rozhestvensky"},
            {"id": "r-nebo", "side": "r", "kind": "commander", "label": "Nebogatov"},
        ],
        terrain=[
            {"id": "okinoshima", "kind": "label", "label": "Okinoshima", "at": list(OKI)},
            {"id": "liancourt", "kind": "label", "label": "Liancourt Rocks (Takeshima)", "at": list(LIAN)},
            {"id": "ulleungdo", "kind": "island", "label": "Ulleungdo", "area": [list(offset(ULL, e, n)) for e, n in ((-9000, 0), (0, 7000), (9000, 0), (0, -7000))]},
            {"id": "course", "kind": "route", "route_kind": "voyage", "label": "Russian course to Vladivostok", "line": [list(P(-12000, -16000)), list(P(0, 0)), list(P(3000, 8000))], "conjectural": True},
        ])
