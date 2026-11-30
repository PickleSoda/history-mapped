"""The Battle of Midway, 3-7 June 1942 - map story builder (schema 3, campaign).

Facts from the Wikipedia articles "Battle of Midway", "Battle of Dutch Harbor"
and "Aleutian Islands campaign", read through `research`. Anchors: Midway Atoll,
Pearl Harbor, Hashira Island, Dutch Harbor (battle P625), Kiska, Attu and the
Mikuma wreck from their Wikidata P625; the Kakuta carriers from "180 mi
southwest of Dutch Harbor"; the Japanese carriers from the P625 of each ship's
article (the places they sank), the Yorktown likewise; the American carriers
from "about 155 nmi" from the Japanese at launch and "100 nmi northeast of
Midway" on the night of 5 June. Everything else is conjectural.

Antimeridian: Kiska, Attu, Hashira Island, the Mikuma wreck and the 3 June
Occupation Force lie west of 180 degrees. They are shown as points only; no line,
move or hull connects them with the Midway side. The Japanese carrier force
therefore appears only once it is east of 180 degrees, and every line is
asserted to stay between -180 and -150.
"""

from pipeline.map_stories.geo import hull_region, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
MIDWAY = [-177.35, 28.2075]            # Midway Atoll P625
PEARL = [-157.95361, 21.36194]         # Pearl Harbor P625
DUTCH = [-166.54222, 53.8875]          # Battle of Dutch Harbor P625
KAKUTA = [-169.6, 51.9]                # 180 mi SW of Dutch Harbor (conjectural point)
KISKA = [177.46, 51.96417]             # Kiska P625 (west of 180)
ATTU = [172.90944, 52.9025]            # Attu P625 (west of 180)
OCCUPATION = [174.0, 25.0]             # ~500 nmi WSW of Midway, 3 June (conjectural, west of 180)
MIKUMA_WRECK = [173.5, 29.33333]       # Mikuma P625 (west of 180)
AKAGI = [-178.66667, 30.5]             # Akagi P625
KAGA = [-179.28389, 30.38417]          # Kaga P625
SORYU = [-179.21667, 30.63333]         # Soryu P625
HIRYU = [-179.38472, 31.45139]         # Hiryu P625
YORKTOWN = [-176.56778, 30.59972]      # Yorktown P625
KIDO_0430 = [-179.7, 31.0]             # Kido Butai at launch (conjectural, NW of Midway)
TF16_LUCK = [-175.4, 31.6]             # US carriers waiting NE of Midway (conjectural)
TF17_LUCK = [-175.2, 31.2]
TF16_LAUNCH = [-176.6, 31.8]           # ~155 nmi from the Japanese at 07:00, enemy bearing ~240 (conjectural)
TF17_LAUNCH = [-175.6, 30.6]
TF16_NIGHT = [-176.0, 29.4]            # 100 nmi NE of Midway (source), conjectural point
CRUISERS_5JUN = [-179.0, 28.5]         # Mogami group west of Midway (conjectural)
I168 = [-176.8, 30.9]                  # conjectural

US_SIDE = ("United States", "Q30")
JP_SIDE = ("Empire of Japan", "Q188712")


def polities(us: str | None = None, jp: str | None = None) -> list[dict]:
    return [ent(*US_SIDE, role=us, show=True), ent(*JP_SIDE, role=jp, show=True)]


def _sea(*pts) -> list:
    line = route(*pts, sea=True)
    return line


def _air(*pts) -> list:
    return route(*pts)


def _hull(*pts, km: float = 40) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── lines (all east of 180 degrees) ─────────────────────────────────────────
# out of Pearl Harbor round west Oahu and north of Kauai (explicit sea waypoints)
HAWAII_EXIT = [(-157.98, 21.22), (-158.25, 21.24), (-158.42, 21.5), (-158.8, 22.2)]
TF_APPROACH = _sea(PEARL, *HAWAII_EXIT, (-163.5, 24.5), (-170.0, 27.3), TF16_LUCK)
KAKUTA_STRIKE = _air(KAKUTA, (-168.0, 52.9), DUTCH)
JP_MIDWAY_STRIKE = _air(KIDO_0430, (-178.6, 29.7), MIDWAY)
MIDWAY_COUNTER = _air(MIDWAY, (-177.9, 29.7), (-179.2, 30.7))
US_TORPEDO = _air(TF16_LAUNCH, (-177.9, 31.25), (-179.2, 30.7))
HORNET_LOST = _air(TF16_LAUNCH, (-178.16, 31.69), (-179.72, 31.57))   # heading 265 instead of 240: north of the target
US_DIVE_ENT = _air(TF16_LAUNCH, (-178.4, 30.2), (-179.75, 29.95), (-179.3, 30.4))   # arrive from the southwest
US_DIVE_YORK = _air(TF17_LAUNCH, (-177.5, 31.4), (-178.7, 30.8))
HIRYU_STRIKES = _air(HIRYU, (-177.6, 31.1), TF17_LAUNCH)
US_STRIKE_HIRYU = _air(TF16_LAUNCH, (-178.0, 31.6), HIRYU)
TF_RETURN = _sea(TF16_NIGHT, (-171.0, 26.5), (-165.0, 24.0), (-159.8, 22.75), *reversed(HAWAII_EXIT), PEARL)
for _l in (TF_APPROACH, KAKUTA_STRIKE, JP_MIDWAY_STRIKE, MIDWAY_COUNTER, US_TORPEDO, HORNET_LOST, US_DIVE_ENT,
           US_DIVE_YORK, HIRYU_STRIKES, US_STRIKE_HIRYU, TF_RETURN):
    assert all(-180 < p[0] < -150 for p in _l), "line leaves the east side of the antimeridian"

BATTLE_AREA = _hull(MIDWAY, AKAGI, KAGA, SORYU, HIRYU, TF16_LAUNCH, TF17_LUCK, km=28)
assert all(-180 < p[0] < -150 for p in BATTLE_AREA)
ALEUTIAN_AREA = _hull(DUTCH, KAKUTA, km=60)


def build() -> dict:
    st = Story()

    def conj() -> None:
        if st.s["moves"]:
            st.s["moves"][-1]["conjectural"] = True

    # 1 ── late May – 2 June
    st.step("plan", "Operation MI", "Late May 1942", """
        Six months after Pearl Harbor and a month after the Coral Sea, Admiral Yamamoto meant to seize Midway and
        so force the American carriers into a fight he expected to win. His plan was intricate: Nagumo's carriers
        would strike first, battleships and cruisers would follow hundreds of miles behind, and a northern force
        would attack the Aleutians. He thought only two American carriers were left, believing Yorktown lost. In fact
        she had been patched up at Pearl Harbor in 72 hours. Japan itself came short: Shokaku was in dock and Zuikaku
        had lost almost half her air group, so Nagumo sailed with four of the six carriers he might have had.""",
        date=when(1942, 5, end=(1942, 6, 2)), camera={"center": [178.0, 31.0], "zoom": 2.1},
        entities=polities("three carriers at Pearl Harbor", "the Combined Fleet")
        + [ent("Isoroku Yamamoto", "Q152325", role="Combined Fleet commander"), ent("Chuichi Nagumo", "Q295839", role="led the carrier force"),
           ent("Battle of the Coral Sea", "Q207165", role="May 1942: Shokaku damaged, Yorktown hurt"),
           ent("Midway Atoll", "Q47863", role="the objective")])
    for fid in ("pearl-harbor", "midway"):
        st.state(fid, active=True)
    # The Combined Fleet sailed from Hashirajima (132.4 E), over 4,000 km west: too far for one campaign
    # map, so its fleets first appear at sea and Japan's shaded extent stands for home waters.
    st.put("tf16", at=offset(PEARL, east=6_000, north=-3_000))
    st.put("tf17", at=offset(PEARL, east=-6_000, north=-5_000))
    st.put("midway-air", at=MIDWAY)

    # 2 ── late May – 3 June
    st.step("codebreakers", "The codebreakers and the ambush", "Late May – 2 June 1942", """
        American cryptanalysts had partly broken the Japanese naval code and had been reading of an operation at
        "AF". Commander Rochefort's Station HYPO confirmed that AF was Midway when a false radio report that the
        island's water plant had failed was soon repeated in a Japanese message, and it gave the date as 4 or 5 June.
        Nimitz sent Fletcher's Yorktown group and Spruance's Enterprise and Hornet, with the ailing Halsey replaced,
        to wait northeast of Midway before the enemy came. Midway itself was packed with 122 aircraft, among them
        31 flying boats for scouting.""",
        date=when(1942, 5, end=(1942, 6, 2)), camera={"center": [-168.0, 26.0], "zoom": 4.4},
        entities=polities() + [ent("Station HYPO", "Q7604244", role="broke the date and place"), ent("Joseph Rochefort", "Q187113", role="led the codebreakers"),
                               ent("Chester Nimitz", "Q217645", role="Pacific Fleet commander"), ent("Frank Jack Fletcher", "Q314868", role="commanded at sea"),
                               ent("Raymond Spruance", "Q316471", role="replaced the sick Halsey"),
                               ent("USS Hornet", "Q838125", role="with Enterprise in Task Force 16")])
    st.state("us-approach", active=True, line=TF_APPROACH)
    st.put("tf16", move="sail", via=TF_APPROACH[1:-1], at=TF16_LUCK, mlabel="to the waiting station")
    conj()
    st.put("tf17", move="sail", via=TF_APPROACH[1:-1], at=TF17_LUCK)
    conj()
    st.note(offset(MIDWAY, east=60_000, north=-90_000), "Midway told to broadcast: water plant broken", "event")

    # 3 ── 3 June
    st.step("aleutians", "3 June: Dutch Harbor and the first sighting", "3 June 1942", """
        The first blows fell far apart. Two small carriers under Rear Admiral Kakuta launched a morning raid on
        Dutch Harbor, in Alaska, hitting the radio station and oil tanks, as the first step in occupying the western
        Aleutians; Japanese troops took Kiska and Attu that June. Many historians read the northern thrust as a
        decoy, but the original plan meant it to run alongside the Midway attack. Around nine in the morning a
        patrol flying boat spotted the Japanese Occupation Force some 500 nautical miles west-southwest of Midway,
        and that afternoon nine B-17s bombed its transports without a hit.""",
        date=when(1942, 6, 3), camera={"center": [-180.0, 38.0], "zoom": 3.0},
        entities=polities() + [ent("Battle of Dutch Harbor", "Q543075", role="3-4 June 1942"), ent("Aleutian Islands campaign", "Q249708", role="3 June 1942 - 15 August 1943"),
                               ent("Kakuji Kakuta", "Q717390", role="commanded the two carriers")])
    st.state("us-approach", active=False)
    st.state("aleutian-area", active=True)
    st.state("kakuta-strike", active=True, line=KAKUTA_STRIKE)
    st.state("dutch-harbor", active=True, state="contested")
    st.state("kiska", active=True, label="Kiska (occupied June 1942)")
    st.state("attu", active=True, label="Attu (occupied June 1942)")
    st.put("kakuta", at=KAKUTA, mlabel="strike launched before dawn")
    st.put("occupation", at=OCCUPATION)
    st.put("tf16", at=TF16_LUCK)
    st.note(offset(OCCUPATION, east=0, north=-300_000), "Occupation Force sighted 500 nmi WSW of Midway", "event")

    # 4 ── 4 June, 04:30 - 07:00
    st.step("midway-strike", "4 June: the strike on Midway", "4 June 1942, 04:30-07:00", """
        At 04:30 Nagumo sent 108 aircraft against Midway and seven scouts to search for the American fleet. An American flying
        boat reported two Japanese carriers at 05:34 and radar picked up the incoming raid at 05:53. Marine fighters rose to meet it
        and were cut down, and from 06:34 the Japanese bombed the base, but the airfield stayed usable and most of its
        defences survived. The raid's leader told Nagumo a second one was needed. Another 140 aircraft aboard the
        carriers were never launched.""",
        date=when(1942, 6, 4), camera={"center": [-178.0, 30.2], "zoom": 6.2},
        entities=polities("Midway garrison and carrier air groups", "Kido Butai strikes the atoll") + [ent("Midway Atoll", "Q47863", role="bombed 06:34 onward")])
    st.state("kakuta-strike", active=False)
    st.state("aleutian-area", active=False)
    st.state("jp-midway-strike", active=True, line=JP_MIDWAY_STRIKE)
    st.state("midway", state="contested")
    st.state("battle-area", active=True)
    st.hide("kakuta")
    st.hide("occupation")
    st.put("kido-butai", at=KIDO_0430, mlabel="108-aircraft strike")
    conj()
    st.put("midway-air", state="engaged")
    st.note(offset(MIDWAY, east=0, north=-35_000), "Marine fighters lose heavily, 06:20", "clash")

    # 5 ── 4 June morning
    st.step("nagumo-dilemma", "Midway's bombers and Nagumo's dilemma", "4 June 1942, about 07:00-09:00", """
        Midway's own bombers, Avengers, Marine dive bombers and army B-26s, found the Japanese carriers before
        the main attack, but fighters broke up each wave and none hit. One B-26 narrowly missed Akagi's bridge. At 07:15
        Nagumo ordered his reserve rearmed with bombs for a second strike on the island; a scout's report of
        American ships then made him reverse the order, and Yamaguchi urged an immediate strike with the aircraft at
        hand. With his raid returning and low on fuel, Nagumo chose to land them first and rearm.""",
        date=when(1942, 6, 4), camera={"center": [-178.0, 30.0], "zoom": 6.2},
        entities=polities() + [ent("Tamon Yamaguchi", "Q697785", role="urged an immediate strike"), ent("Chuichi Nagumo", "Q295839", role="reversed the rearming order")])
    st.state("jp-midway-strike", active=False)
    st.state("midway-counter", active=True, line=MIDWAY_COUNTER)
    st.put("kido-butai", move="advance", via=[(-179.6, 30.9)], at=[-179.5, 30.9], state="engaged")
    conj()
    st.note(offset(KAGA, east=40_000, north=-45_000), "Rearm for Midway, then for ships: time lost", "event")

    # 6 ── 4 June, 07:00 - 10:10
    st.step("us-launch", "The American carriers launch", "4 June 1942, 07:00-10:10", """
        Spruance judged the range extreme but launched at 07:00, sending his squadrons off piecemeal rather than
        wait to gather them; Fletcher followed from Yorktown an hour later. Hornet's dive bombers took a wrong heading
        and never found the enemy, the flight later known as the Flight to Nowhere. Hornet's Torpedo
        Squadron 8 found the carriers on its own and was shot down, one man surviving; Enterprise's torpedo squadron lost 9 of its 14 Devastators
        and Yorktown's 10 of 12. No torpedo hit, but the attacks kept the carriers off balance and drew the Japanese
        fighters out of position.""",
        date=when(1942, 6, 4), camera={"center": [-178.0, 30.0], "zoom": 6.2},
        entities=polities() + [ent("USS Hornet", "Q838125", role="Torpedo Squadron 8 and the lost air group"), ent("Raymond Spruance", "Q316471", role="ordered the launch"),
                               ent("Frank Jack Fletcher", "Q314868", role="overall commander in Yorktown")])
    st.state("midway-counter", active=False)
    st.state("us-torpedo", active=True, line=US_TORPEDO)
    st.state("hornet-nowhere", active=True, line=HORNET_LOST)
    st.put("tf16", move="advance", at=TF16_LAUNCH, mlabel="closing to launch range")
    conj()
    st.put("tf17", move="advance", at=TF17_LAUNCH)
    conj()
    st.put("midway-air", state="ready")
    st.note(offset(HORNET_LOST[-1], east=40_000, north=45_000), "Hornet's dive bombers miss the enemy", "event")

    # 7 ── 4 June, 10:22
    st.step("three-carriers", "Akagi, Kaga and Soryu", "4 June 1942, from 10:22", """
        While most of the Japanese fighters were drawn off by Yorktown's torpedo planes, dive bombers from Enterprise
        and Yorktown arrived almost together, Enterprise's having found the enemy by luck when McClusky followed a
        destroyer's wake. Kaga took several hits, one on her
        bridge. A single bomb on Akagi burst among armed and fuelled aircraft in the hangar, and Yorktown's
        squadron hit Soryu at least three times. Within six minutes Kaga and Soryu were ablaze from stem to stern;
        Akagi burned more slowly but could not be saved. None was holed below the waterline; Nagumo moved to a cruiser at 10:46. All three were later abandoned and scuttled.""",
        date=when(1942, 6, 4), camera={"center": [-178.4, 30.2], "zoom": 6.6},
        entities=polities() + [ent("Akagi", "Q320967", role="one bomb in the hangar"), ent("Kaga", "Q726146", role="captain killed"),
                               ent("Japanese aircraft carrier Sōryū", "Q749453", role="hit by Yorktown's bombers")])
    st.state("us-torpedo", active=False)
    st.state("hornet-nowhere", active=False)
    st.state("us-dive-ent", active=True, line=US_DIVE_ENT)
    st.state("us-dive-york", active=True, line=US_DIVE_YORK)
    for fid in ("akagi", "kaga", "soryu"):
        st.state(fid, active=True, state="burning")
    st.put("kido-butai", at=[-179.2, 30.2], state="burning", mlabel="three carriers aflame")
    st.note(offset(KAGA, east=-5_000, north=-70_000), "Dive bombers arrive together, 10:22", "clash")

    # 8 ── 4 June, midday
    st.step("hiryu-strikes", "Hiryu strikes back", "4 June 1942, midday to afternoon", """
        Hiryu, untouched, struck back at once. Her first wave of dive bombers followed the retreating American
        aircraft, found Yorktown and hit her with three bombs, forcing Fletcher to shift to the cruiser Astoria.
        Within an hour crews had patched the deck and restored power, and the second wave, ten torpedo aircraft,
        took her for a fresh carrier and crippled her with two torpedoes. She lost power and listed 23 degrees.
        Japanese pilots reported two American carriers sunk, and the morale of the fleet rose.""",
        date=when(1942, 6, 4), camera={"center": [-177.8, 30.3], "zoom": 6.0},
        entities=polities() + [ent("Hiryū", "Q570007", role="the last Japanese carrier in action"), ent("USS Yorktown", "Q311245", role="hit by bombs, then torpedoes")])
    st.state("us-dive-ent", active=False)
    st.state("us-dive-york", active=False)
    st.state("hiryu-strikes", active=True, line=HIRYU_STRIKES)
    st.state("hiryu-site", active=True, state="contested")
    st.hide("kido-butai")
    st.put("hiryu", at=HIRYU)
    conj()
    st.put("tf17", state="wounded", mlabel="Yorktown crippled")
    st.note(offset(TF17_LAUNCH, east=20_000, north=-35_000), "Two waves hit Yorktown", "clash")

    # 9 ── 4 June, late afternoon
    st.step("hiryu-found", "Hiryu is found", "4 June 1942, late afternoon", """
        Late in the afternoon a scout from Yorktown located Hiryu. Enterprise launched 24 dive bombers, including
        Yorktown's own aircraft, and despite more than a dozen Zeros overhead four bombs, perhaps five, struck her, one
        on the bow, and she was left blazing and unable to fly. Hornet's strike, sent late because of a
        communications mistake, struck at the escorts and hit nothing. Most of Hiryu's crew were taken off, and
        her admiral Yamaguchi and her captain chose to stay with the ship.""",
        date=when(1942, 6, 4), camera={"center": [-177.8, 30.3], "zoom": 6.0},
        entities=polities() + [ent("Hiryū", "Q570007", role="crippled by four bombs, possibly five"), ent("Tamon Yamaguchi", "Q697785", role="stayed aboard")])
    st.state("hiryu-strikes", active=False)
    st.state("us-strike-hiryu", active=True, line=US_STRIKE_HIRYU)
    st.state("hiryu-site", state="burning")
    st.put("hiryu", state="burning")
    st.put("tf16", move="advance", at=TF16_LAUNCH, state="ready")
    st.note(offset(HIRYU, east=45_000, north=25_000), "Four bombs, perhaps five, hit Hiryu", "clash")

    # 10 ── night 4-5 June
    st.step("night-retreat", "Night: the Japanese turn back", "Night of 4-5 June 1942", """
        Fletcher, forced off his carrier, passed command to Spruance, who chose not to chase through the dark for
        an enemy whose battleships he could not locate. A submarine's vague report of four large ships made
        him hold about 100 nautical miles northeast of Midway. Those ships were Yamamoto's bombardment cruisers, ordered back at
        02:55 on the 5th; two of them, Mogami and Mikuma, collided while avoiding the submarine. Hiryu, torpedoed by a Japanese
        destroyer to scuttle her, stayed afloat; she was seen again early on the 5th and then sank, with Yamaguchi on
        board. The other three carriers were also scuttled.""",
        date=when(1942, 6, 4, end=(1942, 6, 5)), camera={"center": [-178.0, 29.8], "zoom": 6.0},
        entities=polities() + [ent("Hiryū", "Q570007", role="sank early on 5 June"), ent("Akagi", "Q320967", role="scuttled"), ent("Kaga", "Q726146", role="sunk by a Japanese destroyer"),
                               ent("Japanese aircraft carrier Sōryū", "Q749453", role="scuttled"), ent("Raymond Spruance", "Q316471", role="took command from Fletcher"),
                               ent("Japanese cruiser Mikuma", "Q1536875", role="collided with Mogami")])
    st.state("us-strike-hiryu", active=False)
    for fid in ("akagi", "kaga", "soryu", "hiryu-site"):
        st.state(fid, active=True, state="destroyed")
    st.put("hiryu", state="sunk")
    st.put("tf16", move="retreat", at=TF16_NIGHT, mlabel="100 nmi NE of Midway")
    conj()
    st.put("tf17", move="retreat", at=[-174.9, 30.3], state="ready")
    conj()
    st.put("yorktown", at=[-176.2, 30.4], state="wounded")
    st.put("jp-cruisers", at=CRUISERS_5JUN, mlabel="ordered to retire 02:55")
    st.note(offset(CRUISERS_5JUN, east=-5_000, north=-45_000), "Mogami and Mikuma collide", "event")

    # 11 ── 5-7 June
    st.step("mikuma-yorktown", "Mikuma and Yorktown", "5-7 June 1942", """
        The damaged Mogami and Mikuma limped west at 12 knots and were bombed over the next two days: Mikuma
        sank, Mogami survived, and Captain Fleming of the Marines died on his bomb run. Aboard the derelict Yorktown,
        salvage went well and a tug took her under tow, but in the late afternoon of 6 June the submarine I-168 slipped through
        the screen and put two torpedoes into her and a third into the destroyer Hammann, which broke in two. Yorktown
        rolled over and sank at 07:01 on 7 June. Japan occupied Attu and Kiska that month.""",
        date=when(1942, 6, 5, end=(1942, 6, 7)), camera={"center": [-180.0, 29.6], "zoom": 5.0},
        entities=polities() + [ent("Japanese cruiser Mikuma", "Q1536875", role="sunk by dive bombers"), ent("Japanese submarine I-168", "Q2342404", role="sank Yorktown and Hammann"),
                               ent("USS Yorktown", "Q311245", role="capsized 7 June")])
    st.hide("jp-cruisers")
    st.state("mikuma", active=True, state="destroyed")
    st.state("yorktown-site", active=True, state="destroyed")
    st.put("yorktown", move="sail", at=YORKTOWN, state="sunk", mlabel="under tow, torpedoed, sank 7 June")
    conj()
    st.put("i-168", at=I168)
    st.note(offset(MIKUMA_WRECK, east=0, north=-150_000), "Mikuma sunk by dive bombers", "death")

    # 12 ── 8-14 June
    st.step("aftermath", "The balance changes", "8-14 June 1942", """
        Spruance did not pursue the retreating fleet near Wake Island; his destroyers were critically low on fuel and his
        air groups had lost most of their torpedo bombers. Fletcher took command again from Saratoga and the carriers returned to Pearl Harbor
        after 10 June. The Japanese fleet reached Hashirajima on 14 June and the wounded were quarantined to hide
        the defeat. Japan lost four carriers, a cruiser and 3,057 men; the United States lost Yorktown, a
        destroyer and 307 men. Within months the Americans were landing on Guadalcanal.""",
        date=when(1942, 6, 8, end=(1942, 6, 14)), camera={"center": [-167.0, 26.0], "zoom": 4.2},
        entities=polities("victory; Yorktown and Hammann lost", "four fleet carriers lost") + [ent("Chester Nimitz", "Q217645", role="the result"),
                               ent("Midway Atoll", "Q47863", role="held")])
    st.state("battle-area", active=False)
    st.state("mikuma", active=False)
    st.state("yorktown-site", active=False)
    st.state("midway", state="held")
    st.state("tf-return", active=True, line=TF_RETURN)
    st.hide("i-168")
    st.hide("yorktown")
    st.hide("hiryu")
    st.put("tf16", move="sail", via=TF_RETURN[1:-1], at=offset(PEARL, east=-4_000, north=-16_000), mlabel="back to Pearl Harbor")
    st.put("tf17", move="sail", via=[p for p in TF_RETURN[1:-1] if p[0] > -174.9], at=offset(PEARL, east=10_000, north=-20_000))
    st.note(offset(TF16_NIGHT, east=0, north=60_000), "American carriers leave the area, late 10 June", "event")

    # ── features ────────────────────────────────────────────────────────────
    def port(fid: str, at, label: str, side: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "port", "label": label, "at": list(at), "side": side, "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str | None, qid: str | None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "site", "label": label, "at": list(at), "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def region(fid: str, label: str, side: str | None, area: list, **extra) -> dict:
        f = {"id": fid, "kind": "region", "region_kind": "front", "label": label, "area": area, "active": False,
             "conjectural": True, **extra}
        if side:
            f["side"] = side
        return f

    def lane(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        port("pearl-harbor", PEARL, "Pearl Harbor", "us", "Pearl Harbor", "Q127091"),
        site("midway", MIDWAY, "Midway Atoll", "Midway Atoll", "Q47863", side="us"),
        site("dutch-harbor", DUTCH, "Dutch Harbor", "Battle of Dutch Harbor", "Q543075", side="us"),
        site("kiska", KISKA, "Kiska", None, None, side="japan"),
        site("attu", ATTU, "Attu", None, None, side="japan"),
        site("akagi", AKAGI, "Akagi", "Akagi", "Q320967", side="japan", conjectural=True),
        site("kaga", KAGA, "Kaga", "Kaga", "Q726146", side="japan", conjectural=True),
        site("soryu", SORYU, "Soryu", "Japanese aircraft carrier Sōryū", "Q749453", side="japan", conjectural=True),
        site("hiryu-site", HIRYU, "Hiryu", "Hiryū", "Q570007", side="japan", conjectural=True),
        site("mikuma", MIKUMA_WRECK, "Mikuma", "Japanese cruiser Mikuma", "Q1536875", side="japan", conjectural=True),
        site("yorktown-site", YORKTOWN, "Yorktown sank", "USS Yorktown", "Q311245", side="us", conjectural=True),
        region("battle-area", "The waters of the battle, 4-7 June", "us", BATTLE_AREA),
        region("aleutian-area", "Waters off Dutch Harbor, 3 June", "japan", ALEUTIAN_AREA),
        lane("us-approach", "American carriers to the waiting station", "us", TF_APPROACH, kind="voyage"),
        lane("kakuta-strike", "Kakuta's strike on Dutch Harbor", "japan", KAKUTA_STRIKE),
        lane("jp-midway-strike", "Japanese strike on Midway", "japan", JP_MIDWAY_STRIKE),
        lane("midway-counter", "Midway-based bombers", "us", MIDWAY_COUNTER),
        lane("us-torpedo", "American torpedo squadrons", "us", US_TORPEDO),
        lane("hornet-nowhere", "Hornet's lost air group", "us", HORNET_LOST),
        lane("us-dive-ent", "Enterprise dive bombers", "us", US_DIVE_ENT),
        lane("us-dive-york", "Yorktown dive bombers", "us", US_DIVE_YORK),
        lane("hiryu-strikes", "Hiryu's two waves", "japan", HIRYU_STRIKES),
        lane("us-strike-hiryu", "Strike on Hiryu", "us", US_STRIKE_HIRYU),
        lane("tf-return", "American carriers return to Pearl Harbor", "us", TF_RETURN, kind="voyage"),
    ]

    return st.doc(
        schema=3,
        slug="battle-of-midway",
        kind="campaign",
        entity={"name": "Battle of Midway", "wikidata": "Q173034"},
        title="The Battle of Midway, 4–7 June 1942",
        date_label="4-7 June 1942",
        year=1942,
        period={"start": {"year": 1942, "month": 5}, "end": {"year": 1942, "month": 6, "day": 14}},
        camera={"center": [-178.0, 30.0], "zoom": 5.5},
        intro=(
            "In June 1942, six months after Pearl Harbor, the Japanese Combined Fleet under Admiral Yamamoto set out to "
            "capture Midway Atoll and destroy the American carriers that would come to its defence. His plan scattered "
            "his ships into groups too far apart to support one another, and sent a related attack to the Aleutians. "
            "Unknown to him, American codebreakers had read the plan, and Nimitz had his three carriers waiting northeast "
            "of the island. On 4 June Nagumo's carriers raided Midway, and while they were rearming and refuelling, "
            "aircraft from Midway and from all three American carriers attacked piecemeal and hit none of them, until dive "
            "bombers from Enterprise and Yorktown arrived almost together and set Akagi, Kaga and Soryu ablaze; all "
            "three were later scuttled. Hiryu struck back and crippled Yorktown, then was destroyed in her turn."
        ),
        outcome="A decisive American victory. Japan lost four fleet carriers, a heavy cruiser and 3,057 men; the United States lost Yorktown, a destroyer and 307 men. The strategic initiative in the Pacific passed to the Allies.",
        uncertainty=(
            "Positions at sea are approximate. The fleets manoeuvred constantly: the Japanese carriers are marked where "
            "they sank, and the American carriers from the stated range of about 155 nautical miles at the 07:00 launch, "
            "with the enemy on the 240-degree heading of the contact report, and from Spruance's position 100 nautical "
            "miles northeast of Midway early on 5 June. The strike routes, Hornet's lost course and the voyages to and "
            "from Pearl Harbor are schematic. Historians differ over the Aleutian operation: many have read it as a "
            "diversion meant to draw the Pacific Fleet away from Midway, others hold that it was meant to protect "
            "Japan's northern flank, and the original Japanese plan had it launched together with the Midway attack. "
            "Counts of Midway's air strength differ: 122 aircraft on the atoll by 4 June in one tally, 127 land-based "
            "aircraft in another."
        ),
        legend=[
            {"swatch": "#b91c1c", "label": "Japanese forces and strikes (reconstructed)", "style": "line"},
            {"swatch": "#1d4ed8", "label": "American forces and strikes (reconstructed)", "style": "line"},
        ],
        sources=[
            {"title": "Battle of Midway - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Midway", "kind": "web"},
            {"title": "Battle of Dutch Harbor - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Dutch_Harbor", "kind": "web"},
            {"title": "Aleutian Islands campaign - Wikipedia", "url": "https://en.wikipedia.org/wiki/Aleutian_Islands_campaign", "kind": "web"},
        ],
        sides=[
            {"id": "us", "name": "United States Pacific Fleet", "color": "#1d4ed8", "polity": {"name": "United States", "wikidata": "Q30"},
             "commanders": [{"name": "Chester Nimitz", "wikidata": "Q217645", "role": "Commander in Chief, Pacific"},
                            {"name": "Frank Jack Fletcher", "wikidata": "Q314868", "role": "tactical commander at sea"},
                            {"name": "Raymond Spruance", "wikidata": "Q316471", "role": "Task Force 16"}]},
            {"id": "japan", "name": "Imperial Japanese Navy", "color": "#b91c1c", "polity": {"name": "Empire of Japan", "wikidata": "Q188712"},
             "commanders": [{"name": "Isoroku Yamamoto", "wikidata": "Q152325", "role": "Combined Fleet"},
                            {"name": "Chuichi Nagumo", "wikidata": "Q295839", "role": "carrier striking force"},
                            {"name": "Nobutake Kondo", "wikidata": "Q922241", "role": "Midway Invasion Force"},
                            {"name": "Tamon Yamaguchi", "wikidata": "Q697785", "role": "Carrier Division 2; died with Hiryu"}]},
        ],
        units=[
            {"id": "tf16", "side": "us", "kind": "fleet", "label": "Task Force 16 (Enterprise, Hornet)"},
            {"id": "tf17", "side": "us", "kind": "fleet", "label": "Task Force 17 (Yorktown)"},
            {"id": "midway-air", "side": "us", "kind": "group", "label": "Midway air groups and garrison"},
            {"id": "yorktown", "side": "us", "kind": "ship", "label": "Yorktown, abandoned"},
            {"id": "i-168", "side": "japan", "kind": "ship", "label": "Submarine I-168"},
            {"id": "kido-butai", "side": "japan", "kind": "fleet", "label": "Kido Butai (Nagumo)"},
            {"id": "kakuta", "side": "japan", "kind": "fleet", "label": "Kakuta's carriers"},
            {"id": "occupation", "side": "japan", "kind": "fleet", "label": "Occupation Force"},
            {"id": "hiryu", "side": "japan", "kind": "fleet", "label": "Hiryu and escorts"},
            {"id": "jp-cruisers", "side": "japan", "kind": "fleet", "label": "Mogami group"},
        ],
        features=features,
    )
