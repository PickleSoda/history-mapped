"""Battle of Tsushima, 27-28 May 1905 - map story builder.

Anchors: infobox P625 (130.15, 34.45) for the day-one action (east of Tsushima Island, Okinoshima
~23 km south-south-west of it); Masampo, Sasebo, Pusan, Ulleungdo, Liancourt Rocks from `places`.
Day two (surrender) is framed on Liancourt Rocks ("Takeshima" in the article), conjectural.
Orientation: Russians in line ahead steering NNE (about 23 deg) for Vladivostok, Second Division behind First.
Japanese come from the north-east on the opposite heading, cross the Russian front, turn in succession on the
Russian west side (Timeline 13:39-14:00), then turn NE and E across the head of the column (14:25-14:45).
Early-morning positions use the 07:00 fix (20 nm NW of Ukushima). Exact tracks are reconstructed.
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
# Early-morning frame: the 07:00 report puts the Russians 20 nm NW of Ukushima (Uku Island, 129.111, 33.274).
C = local_frame((128.85, 33.47))
# Sortie waypoints out of Masan Bay and Jinhae Bay, past the north of Tsushima, to Mikasa's noon position.
BAY = ((128.585, 35.155), (128.62, 35.08), (128.68, 35.03), (128.755, 34.995))
N_TSU = (129.55, 34.82)
NOON = (130.0167, 34.45)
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
    st.put("r-div1", col("r-div1", C(-3500, -9500), RUS_FACE, 1800, 90, frame=True))
    st.put("r-div2", behind(st.pl("r-div1"), 700, depth=1800))
    st.put("r-div3", behind(st.pl("r-div2"), 700, depth=1800))
    st.put("r-cruisers", col("r-cruisers", C(-7500, -11000), RUS_FACE, 1500, 120))
    st.put("r-aux", col("r-aux", C(-8200, -13500), RUS_FACE, 1500, 130))
    st.put("r-orel", col("r-orel", C(-11500, -11000), RUS_FACE, 160, 30))
    st.put("j-scout", col("j-scout", C(-15500, -9500), 60, 180, 40))
    st.fire("j-scout", dest(C(-15500, -9500), bearing(C(-15500, -9500), MAS), 9000), "wireless to Masampo")
    for i, uid in enumerate(("j-div1", "j-div2", "j-cruisers", "j-dd", "j-tb")):
        st.put(uid, at=list(offset(MAS, 400 * i, -1200 * i)), facing=160, width=900, depth=300, shape="block", frame=False, conjectural=True)
    st.pin("r-rozh", "r-div1")
    st.pin("j-togo", "j-div1")
    st.put("j-togo", frame=False)
    st.note(C(-14000, -10000), "Orel's lights seen, 02:45", "event")

    # 2 sortie
    st.step("sortie", "Tōgō puts to sea", "06:34, 27 May",
        """Before leaving, Tōgō telegraphs Tokyo that the fleet will attack at once, noting fine weather but high waves. Over forty vessels follow Mikasa out of Masampo. Scouting cruisers keep the Russian column under shadow and report its course by wireless every few minutes. Although fog limits sight to about eight kilometres, Tōgō later wrote that the enemy was as clear to his staff, thirty to forty miles away, as if under their eyes.""")
    st.put("r-div1", move="advance", at=C(-1500, 500))
    st.put("r-div2", behind(st.pl("r-div1"), 700, depth=1800), move="advance")
    st.put("r-div3", behind(st.pl("r-div2"), 700, depth=1800), move="advance")
    st.put("r-cruisers", at=C(-5500, -1000), move="advance")
    st.put("r-aux", at=C(-6200, -3500), move="advance")
    st.put("r-orel", at=C(-9500, -1000), move="advance")
    st.put("j-scout", at=C(-13500, 500), move="advance")
    st.put("j-div1", at=[128.80, 34.955], facing=135, move="advance", via=BAY, frame=False, width=90, depth=2000)
    st.put("j-div2", at=[128.825, 34.94], facing=135, move="advance", via=BAY, frame=False, width=90, depth=1800)
    st.put("j-cruisers", at=[128.85, 34.925], facing=135, move="advance", via=BAY, frame=False, width=400, depth=1500)
    st.put("j-dd", at=[128.78, 34.935], facing=135, move="advance", via=BAY, frame=False, width=500, depth=700)
    st.put("j-tb", at=[128.81, 34.91], facing=135, move="advance", via=BAY, frame=False, width=600, depth=700)

    # 3 sighting
    st.step("sighting", "The fleets sight each other", "13:40-13:55",
        """At 13:40 the two fleets come into view. The Russians are steaming north-north-east in two columns, Knyaz Suvorov and the three other Borodino-class battleships on the right and Oslyabya leading the older ships on the left; at 13:35 the Borodinos turned north to cover the left column. The Japanese battle line approaches from the north-east on the opposite heading, making for the western side of the Russian left column. At about 13:55 Tōgō hoists the Z flag, the message that the empire's fate rests on this battle and every man must do his full duty.""")
    st.put("r-div2", at=P(-3800, -4000), facing=RUS_FACE, move="advance")
    st.put("r-div3", behind(st.pl("r-div2"), 700, depth=1800), move="advance")
    st.put("r-div1", at=P(-1500, -3800), facing=0, move="advance")
    st.put("r-cruisers", at=P(-5200, -4300), move="advance")
    st.put("r-aux", at=P(-6000, -7000), move="advance")
    st.put("r-orel", at=P(-8500, -5000), move="advance")
    st.hide("j-scout")
    for uid, pt, face in (("j-div1", P(5500, 5500), 235), ("j-div2", P(7300, 7000), 235), ("j-cruisers", P(-8500, -6000), RUS_FACE), ("j-dd", P(2500, 9500), 225), ("j-tb", P(9500, 9500), 225)):
        st.put(uid, at=pt, facing=face, move="advance", via=(N_TSU, NOON), frame=True)
    st.note(P(3000, 3500), "Z flag hoisted c. 13:55", "label")

    # 4 turn
    st.step("turn", "The turn in succession", "c. 14:00-14:08",
        """Tōgō leads across the Russian front to its western side and at 14:00 orders his ships to reverse course in succession, each following Mikasa round so that the line takes the same north-north-easterly course as the Russians. As Shikishima, second in line, begins her turn, Oslyabya opens fire. Rozhestvensky can charge in line abreast or fight a formal pitched battle, and he chooses the second. At 14:08 Mikasa is hit at roughly 7,000 metres and the Japanese reply from 6,400.""")
    st.put("j-div1", at=P(-6300, 1800), facing=RUS_FACE, move="advance", via=(P(-7500, 1500), P(-7000, 700)))
    st.put("j-div2", at=P(-3000, 3800), facing=255, move="advance")
    st.put("j-cruisers", at=P(-8500, -4000), facing=RUS_FACE, move="advance")
    st.put("j-dd", at=P(3500, 6500), move="advance")
    st.put("j-tb", at=P(9500, 6500), move="advance")
    st.put("r-div1", at=P(-1700, -2300), facing=RUS_FACE, move="advance", state="engaged")
    st.put("r-div2", behind(st.pl("r-div1"), 700, depth=1800), move="advance")
    st.put("r-div3", behind(st.pl("r-div2"), 700, depth=1800), move="advance")
    st.put("r-cruisers", at=P(-4800, -3300), move="advance")
    st.put("r-aux", at=P(-5600, -6000), move="advance")
    st.put("r-orel", at=P(-8000, -4000), move="advance")
    st.note(P(-7500, 1500), "Turn point (conjectural)", "label", conjectural=True)

    # 5 opening exchange
    st.step("opening", "Gunnery on parallel courses", "14:08-14:45",
        """Both lines now steam north-north-east side by side, the Japanese at 15 knots and the Russians at 11. Russian shooting proves better than expected, and Mikasa takes fifteen hits in five minutes. Japanese fire is faster and more accurate, and within thirty minutes most Russian battleships are crippled. A Russian staff officer in Knyaz Suvorov said that the hits seemed impossible to count, with plates torn open and steel set alight. At 14:25 the faster Japanese line turns north-east and then east, across the Russian line of advance.""")
    st.put("j-div1", at=P(-5200, 1500), facing=RUS_FACE, move="advance", state="engaged", width=90, depth=2000)
    st.put("j-div2", behind(st.pl("j-div1"), 500, depth=1800), move="advance", state="engaged")
    st.put("j-cruisers", at=P(-8000, -3000), facing=RUS_FACE, move="advance", width=300, depth=1600)
    st.put("r-div1", state="engaged", at=P(-1400, -1500), move="advance")
    st.put("r-div2", behind(st.pl("r-div1"), 700, depth=1800), move="advance", state="engaged")
    st.put("r-div3", behind(st.pl("r-div2"), 700, depth=1800), move="advance")
    st.fire("j-div1", st.at("r-div1"), "fire at 6,400 m")
    st.fire("r-div1", st.at("j-div1"), "fire from 7,000 m")
    st.note(P(-4200, 2200), "Mikasa hit 15 times in 5 min", "clash")

    # 6 T
    st.step("tcross", "Crossing the T", "14:45-15:10",
        """By 14:45 the Japanese line has worked ahead of the Russian column and crossed its head, so that Tōgō's ships fire full broadsides while the Russians answer only with forward guns. At 15:10, ninety minutes into the battle, Oslyabya, of Rozhestvensky's second division, goes down, the first warship sunk in the battle and the first modern armoured warship sunk by gunfire alone. Rozhestvensky is knocked out of action by a shell fragment that strikes his skull.""")
    st.put("j-div1", at=P(1200, 2600), facing=100, move="advance", state="engaged", width=90, depth=2000)
    st.put("j-div2", behind(st.pl("j-div1"), 500, depth=1800), move="advance")
    st.put("j-cruisers", at=P(-6000, -2500), facing=40, move="advance")
    st.put("r-div1", at=P(-900, -800), facing=40, move="advance", state="burning")
    st.put("r-div2", behind(st.pl("r-div1"), 700, depth=1800), move="advance", state="wavering")
    st.put("r-div3", behind(st.pl("r-div2"), 700, depth=1800), move="advance")
    st.put("r-cruisers", at=P(-4500, -3800), state="wavering")
    st.fire("j-div1", st.at("r-div1"), "broadsides")
    st.note(P(-2800, -3000), "Oslyabya sinks, 15:10", "death", conjectural=True)

    # 7 dusk
    st.step("dusk", "Command passes to Nebogatov", "c. 17:30-19:30",
        """Four Russian battleships are lost by sunset: Knyaz Suvorov, Oslyabya, Imperator Aleksandr III and Borodino. The Japanese suffer only light damage. At 17:30 the destroyer Buyniy takes off the wounded Rozhestvensky and his staff from the burning Suvorov. At 18:03 Tōgō's battleships catch the Russian main body again as it heads north. Imperator Aleksandr III sinks at 19:03. A direct hit by the battleship Fuji on Borodino's magazines makes her explode, trapping all but one of her crew; a huge explosion is seen in her stern at 19:04, and she sinks at 19:30. In the evening Rear Admiral Nebogatov, whose Third Squadron ships have survived because the Japanese concentrated on the Second, takes over command.""")
    st.put("r-div1", state="sunk")
    st.put("r-div2", state="wavering")
    st.put("r-oryol", col("r-oryol", P(-800, -1500), RUS_FACE, 200, 40, state="wavering"))
    st.put("r-div3", at=P(1200, 2800), move="advance", state="wavering", width=90, depth=1800)
    st.put("r-cruisers", at=P(-3200, 600), move="advance", state="wavering")
    st.put("r-aux", at=P(-3500, -2800), move="advance", state="wavering")
    st.put("r-orel", at=P(-5000, -2500), move="advance")
    st.put("j-div1", at=P(7000, 1000), facing=RUS_FACE, move="advance", state="ready")
    st.put("j-div2", behind(st.pl("j-div1"), 500, depth=1800), move="advance", state="ready")
    st.put("j-cruisers", at=P(-6000, -1500), facing=60, move="advance", state="engaged")
    st.put("j-dd", at=P(1500, 9500), facing=200, move="advance")
    st.put("j-tb", at=P(10500, 5000), facing=270, move="advance")
    st.note(P(-1200, -3300), "Suvorov burning; Rozhestvensky taken off 17:30", "event")
    st.note(P(-300, -900), "Borodino blows up, 19:04", "death", conjectural=True)

    # 8 night
    st.step("night", "Destroyers and torpedo boats", "20:00-23:00",
        """After dark, 21 destroyers and 45 torpedo boats strike from the north, east and west and push the Russians west. Attacks continue for three hours, and collisions occur. The Russians scatter into small groups, then give away their positions by switching on searchlights to spot the attackers. The old battleship Navarin runs onto floating mines and is torpedoed four times; only three of her 622 men survive. Sissoi Veliky is crippled by a torpedo, and the old armoured cruisers Admiral Nakhimov and Vladimir Monomakh are badly damaged.""")
    st.hide("r-div2")
    st.hide("r-rozh")
    st.put("r-oryol", at=P(-3000, 0), facing=290, state="ready", move="advance")
    st.put("r-div3", at=P(-1500, 3200), facing=280, state="ready", move="advance")
    st.put("r-navarin", col("r-navarin", P(-6200, 800), RUS_FACE, 120, 30, state="sunk"))
    st.put("r-cripples", col("r-cripples", P(-3500, 3500), 270, 600, 100, state="wavering"))
    st.put("r-cruisers", at=P(-6800, 2500), facing=280, state="ready", move="advance")
    st.put("r-aux", at=P(-6500, -2200), facing=270, state="ready", move="advance")
    st.put("r-orel", at=P(-8000, -1500), facing=270, state="ready", move="advance")
    st.put("j-div1", at=P(6000, 12000), facing=0, move="advance")
    st.put("j-div2", at=P(7000, 10000), facing=0, move="advance")
    st.hide("j-cruisers")
    st.put("j-dd", at=P(1000, 8500), facing=180, move="attack", state="engaged")
    st.put("j-tb", at=P(6000, 3500), facing=270, move="attack", state="engaged")
    st.put("j-tbw", col("j-tbw", P(-9000, 6000), 100, 700, 600, state="engaged"))
    st.put("j-tbw", at=P(-5000, 4000), move="attack")
    st.note(P(-6200, 1200), "Navarin mined and torpedoed", "death", conjectural=True)

    # 9 surrender
    st.step("surrender", "Nebogatov's squadron surrenders", "05:23-10:53, 28 May",
        camera={"center": [131.86, 37.15], "zoom": 9.6}, narrative="""At 05:23 the remnant of the Russian fleet is sighted heading north-east. Tōgō's battleships surround Nebogatov's squadron south of the island called Takeshima and open fire at 12,000 metres, and the cruiser Izumrud turns south-east and flees. Outranged and slower, Nebogatov orders his four remaining battleships to surrender and hoists XGE, the international surrender signal, which the Japanese have to hunt for in their code books. Only when the Russian engines stop does Tōgō cease fire.""")
    for uid in ("r-div1", "r-div2", "r-rozh", "r-div3", "r-oryol", "r-cruisers", "r-aux", "r-orel", "r-cripples", "r-navarin", "j-div1", "j-div2", "j-cruisers", "j-dd", "j-tb", "j-tbw", "j-scout"):
        st.hide(uid)
    st.put("r-neb", col("r-neb", Q(0, -12000), 40, 1800, 90, state="engaged", conjectural=True,
                        frame=True))
    st.put("r-izumrud", col("r-izumrud", Q(1200, -10500), 40, 130, 25, conjectural=True))
    st.put("j-bb", col("j-bb", Q(-3500, -1000), 162, 2000, 90, state="engaged", conjectural=True))
    st.put("j-bb2", col("j-bb2", Q(9000, -4500), 225, 1800, 90, state="engaged", conjectural=True))
    st.put("j-light", col("j-light", Q(1000, -3000), 180, 1200, 300, conjectural=True))
    st.pin("r-nebo", "r-neb")
    st.pin("j-togo", "j-bb")
    st.put("r-izumrud", at=Q(9000, -20000), move="retreat", facing=135)
    st.note(Q(0, -9000), "XGE hoisted; fire ceases when engines stop", "event")

    # 10 captures
    st.step("capture", "Rozhestvensky's capture and the stragglers", "afternoon, 28 May",
        camera={"center": [131.71, 37.0], "zoom": 9.6}, narrative="""Rozhestvensky's staff has moved to the destroyer Byedoviy, which with Grozniy is heading for Vladivostok. Japanese destroyers Sazanami and Kagerō, repaired at Ulsan, meet them at 15:25. Byedoviy stops and raises a white flag, with the wounded admiral aboard. Grozniy escapes in the dusk and becomes one of only three Russian warships to reach Vladivostok. On the morning of 30 May the cruiser Akashi, with Sazanami and Kagerō, brings Byedoviy into Sasebo in tow, the wounded admiral aboard.""")
    for uid in ("r-neb", "j-bb", "j-bb2", "j-light", "r-izumrud", "j-togo", "r-nebo"):
        st.hide(uid)
    st.put("r-byed", col("r-byed", Q(-15000, -26000), 20, 100, 25, conjectural=True, frame=True))
    st.put("r-groz", col("r-groz", Q(-14200, -25000), 20, 100, 25, conjectural=True))
    st.put("j-saza", col("j-saza", Q(-18500, -29500), 35, 100, 25, conjectural=True))
    st.put("j-kage", col("j-kage", Q(-14000, -30500), 20, 100, 25, conjectural=True))
    st.put("r-groz", at=Q(-11500, -17000), move="retreat", frame=True)
    st.put("r-byed", state="captured", by="j", at=Q(-15200, -26500), facing=20)
    st.pin("r-rozh", "r-byed")
    st.put("r-rozh", state="captured", by="j")
    st.put("j-saza", facing_off(st.pl("r-byed"), 20, gap=250, width=100, state="engaged"))
    st.put("j-kage", at=Q(-10500, -22500), move="pursuit", state="engaged")
    st.note(Q(-15000, -26500), "Byedoviy surrenders, 15:25", "capture", conjectural=True)

    return st.doc(slug="battle-of-tsushima", kind="campaign",
        entity={"name": "Battle of Tsushima", "wikidata": "Q208127"},
        title="Battle of Tsushima", date_label="27-28 May 1905", year=1905,
        intro="""In May 1905 Russia's Second and Third Pacific Squadrons, sent from the Baltic, neared the end of a voyage of some 18,000 nautical miles. They hoped to reach Vladivostok and establish naval control of the Far East to relieve the Russian army in Manchuria. Admiral Rozhestvensky chose the shortest route, through the Tsushima Strait between Korea and Kyushu. Admiral Tōgō Heihachirō's Combined Fleet waited with faster ships, better gunnery and wireless reports from scouting cruisers. In an afternoon action on 27 May, a night torpedo assault and a surrender at sea next morning, almost the whole Russian force was sunk, captured, interned or disarmed. The phases run from the Japanese turn and the crossing of the T to the surrender south of Takeshima.""",
        outcome="Decisive Japanese victory: the loss of almost every heavy Russian warship forced Russia to sue for peace, and the Treaty of Portsmouth was signed in September 1905.",
        uncertainty="""Most positions survive only as times and bearings. Ship tracks, the turn point, the night positions and every day-two position are reconstructed and marked conjectural; the early-morning Russian positions follow a 07:00 report placing the fleet 20 nautical miles north-west of Ukushima, and the Japanese approach passes Mikasa's noon position, 34°27′N 130°1′E. The surrender is set south of Takeshima, the Japanese name of the Liancourt Rocks. Ships are grouped into divisions; order and spacing are schematic. Shinano Maru's report went out at 04:55 in one account, and at 04:45, relayed through the cruiser Itsukushima, in a minute-by-minute chronology. One account has Tōgō telegraphing Tokyo at 06:34 before departing; the chronology has the fleet leaving Jinhae Bay at 06:05 and the "fine weather but high waves" message sent at 10:00. Mikasa is hit at 14:08 at about 7,000 metres in one account, while the chronology has Oslyabya opening fire at 14:03, the Russian main batteries at 14:07 and Mikasa's first hit at 14:12. On 28 May the Japanese open fire at 12,000 metres in one account, while the chronology has Nisshin firing at 9,000 metres and Mikasa at 6,900. The voyage is given as 18,000 nautical miles (33,000 km) and as 29,000 km (18,000 miles). Russian losses also vary: 5,045 dead and 6,016 captured in one tally; 216 officers and 4,614 men killed and 278 officers and 5,629 men taken prisoner in another; and 4,380 killed and 5,917 captured, with 1,862 interned, in a third.""",
        sources=[{"title": "Battle of Tsushima - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Tsushima", "kind": "web"}],
        sides=[
            {"id": "j", "name": "Japan", "color": "#b91c1c", "polity": {"name": "Empire of Japan", "wikidata": "Q188712"},
             "commanders": [{"name": "Tōgō Heihachirō", "wikidata": "Q296785", "role": "Combined Fleet commander"},
                            {"name": "Kamimura Hikonojō", "wikidata": "Q725369", "role": "Second Fleet"}],
             "strength": "4 battleships, 29 cruisers, 4 gunboats, 21 destroyers, 45 torpedo boats, 22 auxiliaries",
             "losses": "117 dead, 583 wounded, 3 torpedo boats sunk"},
            {"id": "r", "name": "Russia", "color": "#1d4ed8", "polity": {"name": "Russian Empire", "wikidata": "Q34266"},
             "commanders": [{"name": "Zinovy Rozhestvensky", "wikidata": "Q453702", "role": "Second Pacific Squadron"},
                            {"name": "Nikolai Nebogatov", "wikidata": "Q967806", "role": "Third Squadron; took command"}],
             "strength": "8 battleships, 3 coastal battleships, 9 cruisers, 9 destroyers, 9 auxiliaries",
             "losses": "5,045 dead, 803 wounded, 6,016 captured; 6 battleships, 1 coastal battleship and 14 other ships sunk; 2 battleships and 2 coastal battleships captured"},
        ],
        units=[
            {"id": "j-div1", "side": "j", "kind": "warship", "label": "Tōgō: 1st Division battleships", "strength": "4 battleships"},
            {"id": "j-div2", "side": "j", "kind": "warship", "label": "Japanese 2nd Division"},
            {"id": "j-cruisers", "side": "j", "kind": "warship", "label": "Japanese cruisers"},
            {"id": "j-dd", "side": "j", "kind": "warship", "label": "Destroyers", "strength": "21 destroyers"},
            {"id": "j-tb", "side": "j", "kind": "warship", "label": "Torpedo boats (east)", "strength": "45 torpedo boats in all"},
            {"id": "j-tbw", "side": "j", "kind": "warship", "label": "Torpedo boats (west)"},
            {"id": "j-scout", "side": "j", "kind": "warship", "label": "Shinano Maru, scout"},
            {"id": "j-togo", "side": "j", "kind": "commander", "label": "Tōgō in Mikasa"},
            {"id": "j-bb", "side": "j", "kind": "warship", "label": "Battleships (north)"},
            {"id": "j-bb2", "side": "j", "kind": "warship", "label": "Other divisions (east)"},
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
