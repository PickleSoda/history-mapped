"""Battle of Iwo Jima, 19 February - 26 March 1945 - map story builder.

Anchors: island outline, Mount Suribachi [141.28778, 24.74903], Iwo Jima airport [141.32412, 24.78519] and Kitano Point from `places`;
the landing beaches run along the south-east coast from the Suribachi neck (LB) to the Quarry end (RB), about 5 km by the OSM outline.
Orientation: the Marines land from the south-east facing inland (bearing ~337) with Suribachi on their left (south-west);
the Japanese defend in depth facing the beaches, the main zone in the north facing south.
Airfield No. 1, the Quarry, Hill 362, Hill 382, Turkey Knob, the Amphitheater and the north-west gorge are conjectural placements.
Sources: Wikipedia "Battle of Iwo Jima" (preparations, first day, Suribachi, northern Iwo Jima, aftermath).
"""
from pipeline.map_stories.geo import dest, ellipse, lerp
from pipeline.map_stories.layout import Story, deploy_line, facing_off, when

LB = [141.2985, 24.7553]
RB = [141.3395, 24.7712]
FACE = 337
SUR = [141.28778, 24.74903]
A2 = [141.32412, 24.78519]
A1 = [141.3055, 24.7660]
H362 = [141.3070, 24.7915]
H382 = [141.3275, 24.7955]
KNOB = [141.3305, 24.7890]
AMPH = [141.3290, 24.7922]
QUARRY = [141.3365, 24.7735]
GORGE = [141.3125, 24.8050]
KITANO = [141.32294, 24.81238]


def bp(t, inland=0):
    return dest(lerp(LB, RB, t), FACE, inland)


def build() -> dict:
    st = Story()
    SIDEOFF = 157

    # 1 -------------------------------------------------------------
    st.step("defence-in-depth", "An island built to be a trap", "Before the landing",
            """Lieutenant General Kuribayashi expected to lose Iwo Jima, so he set out to make the Americans pay for every metre. He
            gave up contesting the sand and built depth: bunkers, hidden guns and tunnels, 18 km of a planned 27 km finished. Mount
            Suribachi in the south became a semi-independent sector because its tunnel to the rest of the island was never completed.
            The main zone lay in the north, where the rocky ground of the Motoyama plateau favoured the defence. Superiors on Honshu forced him to add
            some beach defences, against his wishes.""", date=when(1945, 1, 1, end=(1945, 2, 15)), camera={"center": [141.317, 24.780], "zoom": 12.2})
    st.put("ja-suribachi", at=[141.2888, 24.7502], facing=20, width=650, depth=500, state="ready")
    st.put("ja-shore", at=bp(0.5, 700), facing=SIDEOFF, width=3800, depth=100, state="ready", conjectural=True)
    st.put("ja-quarry", at=QUARRY, facing=SIDEOFF, width=500, depth=220, state="ready", conjectural=True)
    st.put("ja-hill362", at=H362, facing=180, width=900, depth=500, state="ready", conjectural=True)
    st.put("ja-plateau", at=[141.3268, 24.7930], facing=180, width=1400, depth=650, state="ready", conjectural=True)
    st.put("ja-tanks", at=[141.3395, 24.7880], facing=180, width=500, depth=250, state="ready", conjectural=True)
    st.put("ja-main", at=[141.3170, 24.8020], facing=180, width=1500, depth=600, state="ready", conjectural=True)
    st.put("ja-kuribayashi", at=[141.3170, 24.8020], state="ready")
    st.pin("ja-kuribayashi", "ja-main")
    st.put("ja-nishi", at=[141.3395, 24.7880], state="ready")
    st.pin("ja-nishi", "ja-tanks")
    st.note(SUR, "Suribachi: its own sector", "label")
    st.note([141.3170, 24.8085], "Main defensive zone, north", "label")

    # 2 -------------------------------------------------------------
    st.step("bombardment", "Three days of shellfire", "16-18 February 1945",
            """The island had been bombed since June 1944, but the final naval bombardment was held to three days. Rear Admiral Blandy
            refused Schmidt's requests for ten and then nine days, and rain and cloud hampered the shooting on the first and third
            days. On the second day Japanese batteries hit the heavy cruiser Pensacola and the destroyer Leutze, which showed
            how well prepared they were. Schmidt summed it up as about 13 hours of fire support in 34 hours of daylight. Task Force 58
            arrived on the night of 18 February.""", date=when(1945, 2, 16, end=(1945, 2, 18)), camera={"center": [141.325, 24.762], "zoom": 12.0})
    st.put("us-fleet", at=dest(bp(0.5), SIDEOFF, 5200), facing=FACE, width=1800, depth=900, state="ready")
    st.put("us-gunships", at=dest(bp(0.5), SIDEOFF, 2300), facing=FACE, width=3200, depth=60, state="ready")
    st.fire("us-gunships", bp(0.5, 700))
    st.fire("us-gunships", [141.2890, 24.7500])
    st.place(deploy_line(dest(bp(0), SIDEOFF, 1300), dest(bp(1), SIDEOFF, 1300),
                         [("us-left", 2), ("us-centre", 5.5), ("us-right", 2.5)], depth=50, gap=40), state="ready")
    st.note(dest(bp(0.5), SIDEOFF, 3600), "Pensacola and Leutze hit, 17 Feb", "event")

    # 3 -------------------------------------------------------------
    st.step("landing", "H-hour on the black sand", "08:59, 19 February 1945",
            """D-Day dawned clear. At 08:59, a minute early, the first wave of Marines touched down on the south-east beaches. The
            landing force was Major General Schmidt's V Amphibious Corps. The 28th Marines landed on the left, nearest Suribachi, and
            the 25th Marines on the right, next to the Quarry. Planners had called the beaches excellent and the advance easy, and
            the Japanese held their fire. Loose volcanic ash soon clogged the beach as more men and vehicles came ashore.""",
            date=when(1945, 2, 19), camera={"center": [141.318, 24.762], "zoom": 13.0})
    st.place(deploy_line(bp(0, 130), bp(1, 130),
                         [("us-left", 2), ("us-centre", 5.5), ("us-right", 2.5)], depth=110, gap=30), move="landing")
    st.put("us-gunships", move="advance", at=dest(bp(0.5), SIDEOFF, 1500))
    st.put("us-schmidt", at=bp(0.5, 100), state="ready")
    st.pin("us-schmidt", "us-centre")

    # 4 -------------------------------------------------------------
    st.step("beach-fire", "The beach erupts", "Shortly after 10:00",
            """After letting the beach fill for just over an hour, the defenders opened up with machine guns, mortars and heavy
            artillery on the crowded sand. The guns inside Suribachi fired through steel doors that shut again at once, so
            counter-fire rarely found them. Beyond the beach rose slopes of soft ash 4.6 m high that gave no footing and no foxholes,
            and amtracs could not climb them. Bulldozing Seabees finally cut roads off the beach. Correspondent Robert Sherrod
            called it a nightmare in hell.""", date=when(1945, 2, 19), camera={"center": [141.318, 24.762], "zoom": 13.0})
    st.put("ja-shore", state="engaged")
    st.put("ja-suribachi", state="engaged")
    st.put("us-left", state="engaged")
    st.put("us-centre", state="engaged")
    st.put("us-right", state="engaged")
    st.fire("ja-shore", bp(0.5, 130), "Mortars and guns")
    st.fire("ja-suribachi", bp(0.1, 130))
    st.note(bp(0.5, -260), "Congested beach, ash slopes", "clash")

    # 5 -------------------------------------------------------------
    st.step("first-night", "Cutting the island, attacking the Quarry", "Midday to night, 19 February",
            """Despite the fire, parts of the landing force made real gains. On the left Colonel Liversedge's 28th Marines crossed the
            island at its narrowest, about 800 m, and sealed off Suribachi. In the centre some Marines reached the southern tip of
            Airfield No. 1 by 11:30 and beat back a charge of over 100 Japanese. On the right the 25th Marines met the fortified
            Quarry; their 3rd Battalion landed about 900 men and by nightfall had only 150 fit to fight. By evening 30,000 Marines
            were ashore.""", date=when(1945, 2, 19), camera={"center": [141.318, 24.765], "zoom": 12.8})
    st.put("us-left", at=[141.2927, 24.7596], facing=FACE, width=800, depth=80, move="advance", conjectural=True)
    st.put("us-centre", at=dest(A1, 150, 250), facing=FACE, width=1400, depth=110, move="advance")
    st.put("us-right", **facing_off(st.pl("ja-quarry"), depth=110, gap=6, width=600), move="attack")
    st.note(QUARRY, "3rd Bn, 25th: 900 landed, 150 fit", "death", conjectural=True)
    st.note(A1, "Airfield No. 1 toehold, 11:30", "event", conjectural=True)

    # 6 -------------------------------------------------------------
    st.step("suribachi", "Closing on Mount Suribachi", "20-22 February 1945",
            """With the mountain cut off above ground, the 28th Marines turned south against it. The garrison stayed mostly in its
            tunnels and sniped, fired and struck out in small groups. Kuribayashi had forbidden the mass night charges seen on
            Saipan, so the banzai attack the Marines expected in those first nights did not come. On 21 February a kamikaze raid, the only one of the battle, sank the
            escort carrier Bismarck Sea and badly damaged Saratoga; kamikaze attacks killed 318 American sailors in all.""",
            date=when(1945, 2, 20, end=(1945, 2, 22)), camera={"center": [141.294, 24.754], "zoom": 13.6})
    st.put("us-left", at=[141.2912, 24.7552], facing=205, width=700, depth=100, move="attack", state="engaged", conjectural=True)
    st.put("ja-suribachi", state="engaged")
    st.put("us-centre", state="ready")
    st.put("us-right", state="engaged")
    st.put("ja-shore", state="ready")
    st.put("us-fleet", at=dest(bp(0.5), SIDEOFF, 4200), move="advance")
    st.fire("us-gunships", [141.2884, 24.7495])
    st.note(dest(bp(0.3), SIDEOFF, 3200), "21 Feb: Bismarck Sea sunk", "event")

    # 7 -------------------------------------------------------------
    st.step("flag", "The flag on the summit", "23 February 1945",
            """On the morning of 23 February two small patrols scouted the north face and returned. Then a reinforced platoon of E
            Company, 2nd Battalion, 28th Marines under First Lieutenant Schrier climbed up, met only sniper fire and raised the
            battalion flag on a length of Japanese pipe. In the early afternoon a larger flag was carried up to replace it, and Joe
            Rosenthal photographed that second raising. The image became one of the best known of the war. Most defenders stayed underground, so the popular
            story of a fight all the way up the slope was mostly myth.""", date=when(1945, 2, 23), camera={"center": [141.292, 24.752], "zoom": 13.8})
    st.put("us-flag", at=SUR, facing=0, width=40, depth=30, state="ready", move="march", start=[141.2912, 24.7556])
    st.put("us-left", state="ready")
    st.put("ja-suribachi", state="engaged")
    st.put("us-flag", state="engaged")
    st.note(SUR, "Two flags raised, 23 Feb", "event")

    # 8 -------------------------------------------------------------
    st.step("meatgrinder", "Into the meatgrinder", "Late February - early March 1945",
            """After Suribachi the Marines turned north. Kuribayashi still had the equivalent of eight infantry battalions, a tank
            regiment, two artillery and three heavy mortar battalions, plus some 5,000 gunners and naval infantry. The Motoyama
            plateau, with Hill 382, Turkey Knob and the Amphitheater between them, became the meatgrinder. Penetrations were
            raked from the flanks, and tanks were lost to interlocking fire and buried mines. Marines turned to flamethrowers and
            grenades, eight flame-throwing Sherman tanks proved highly effective against hardened positions, and cleared bunkers
            were often reoccupied through the tunnels.""", date=when(1945, 2, 24, end=(1945, 3, 5)), camera={"center": [141.320, 24.787], "zoom": 12.9})
    st.put("us-left", at=[141.2995, 24.7815], facing=0, width=1100, depth=110, move="advance", state="ready")
    st.put("us-centre", at=[141.3190, 24.7810], facing=0, width=1500, depth=110, move="advance", state="engaged")
    st.put("us-right", at=[141.3345, 24.7835], facing=0, width=900, depth=110, move="advance", state="engaged")
    st.put("us-flame", at=[141.3275, 24.7822], facing=0, width=160, depth=40, state="engaged")
    st.put("ja-plateau", state="engaged")
    st.put("ja-tanks", state="engaged")
    st.put("ja-hill362", state="engaged")
    st.hide("ja-quarry")
    st.hide("ja-shore")
    st.hide("us-fleet")
    st.hide("us-gunships")
    st.hide("us-schmidt")
    st.hide("us-flag")
    st.hide("ja-suribachi")
    st.note(H382, "Hill 382", "label", conjectural=True)
    st.note(KNOB, "Turkey Knob", "label", conjectural=True)
    st.note(AMPH, "The Amphitheater", "label", conjectural=True)

    # 9 -------------------------------------------------------------
    st.step("hill-362", "Night attack on Hill 362", "Early March 1945",
            """The Japanese had learned that American assaults usually opened with a heavy barrage, so they sat out barrages in
            caves, then came out to fire once the infantry advanced. General Erskine therefore ordered the 9th Marines of the 3rd
            Marine Division to attack Hill 362 in the dark without any preparatory fire. It was a resounding success, and many
            defenders were killed while still asleep. Elsewhere the fighting for the airfield and the plateau went on at the same
            slow price.""", date=when(1945, 3, 1, end=(1945, 3, 7)), camera={"center": [141.318, 24.789], "zoom": 12.9})
    st.put("us-9th", at=[141.3050, 24.7790], facing=0, width=700, depth=100, state="ready")
    st.put("us-9th", **facing_off(st.pl("ja-hill362"), depth=100, gap=6, width=700), move="attack", state="engaged")
    st.put("ja-hill362", state="engaged")
    st.put("us-left", at=[141.2965, 24.7815], width=700, state="ready")

    # 10 ------------------------------------------------------------
    st.step("banzai", "The charge of 8 March", "Night of 8 March 1945",
            """With Hill 362 lost, the local Japanese commander ignored Kuribayashi's ban on mass charges. On the evening of 8 March
            Captain Samaji Inouye led about 1,000 men against the American lines, hoping to retake Suribachi. They inflicted 347
            casualties, 90 of them deaths, and the Marines counted 784 Japanese dead the next day. The same day elements of the 3rd
            Marine Division reached the north coast and split Kuribayashi's defences in two.""", date=when(1945, 3, 8, end=(1945, 3, 9)), camera={"center": [141.318, 24.795], "zoom": 12.9})
    st.put("ja-hill362", state="destroyed")
    st.put("us-9th", at=H362, facing=0, width=700, depth=100, state="engaged")
    st.put("ja-inouye", at=[141.3095, 24.7985], facing=180, width=300, depth=100, state="ready", strength_n=1000, conjectural=True)
    st.put("ja-inouye", at=[141.3070, 24.7945], move="charge", state="engaged", conjectural=True)
    st.put("us-3rd", at=[141.3345, 24.8040], facing=0, width=700, depth=100, state="ready", conjectural=True)
    st.put("ja-plateau", state="wavering")
    st.note([141.3345, 24.8085], "3rd Division reaches north coast", "event", conjectural=True)

    # 11 ------------------------------------------------------------
    st.step("last-stronghold", "The gorge and the silent charge", "16-26 March 1945",
            """The island was declared secure at 18:00 on 16 March, 25 days after the landings, yet Kuribayashi's main stronghold in a
            640 m gorge at the north-west end still held. Marines blew up its command post with four tons of explosives on 21 March
            and sealed the last caves at the northern tip on 24 March. Late on 25 March about 300 Japanese struck in silence near
            Airfield No. 2 and fought pilots, Seabees and Marines for up to 90 minutes, killing 53 and wounding 120. Kuribayashi may
            have led them. The island was declared secure at 09:00 on 26 March.""", date=when(1945, 3, 16, end=(1945, 3, 26)), camera={"center": [141.318, 24.797], "zoom": 12.9})
    for u in ("ja-hill362", "ja-inouye", "ja-nishi"):
        st.hide(u)
    st.put("ja-main", at=GORGE, facing=180, width=700, depth=350, state="engaged", move="retreat", conjectural=True)
    st.put("us-left", at=[141.3045, 24.7985], facing=0, width=800, depth=100, move="advance", state="engaged")
    st.put("us-3rd", at=[141.3190, 24.8095], facing=270, width=600, depth=100, move="advance", state="engaged", conjectural=True)
    st.hide("ja-plateau")
    st.hide("ja-tanks")
    st.put("us-centre", at=dest(A2, 180, 330), facing=0, width=1000, depth=100, move="advance", state="engaged")
    st.put("ja-final", at=[141.3215, 24.7935], facing=180, width=250, depth=90, state="ready", strength_n=300, conjectural=True)
    st.put("ja-final", **facing_off(st.pl("us-centre"), depth=90, gap=6, width=250), move="attack", state="engaged", conjectural=True)
    st.hide("us-flame")
    st.note(KITANO, "Northern tip: last caves sealed, 24 Mar", "event")

    # 12 ------------------------------------------------------------
    st.step("mopping-up", "The holdouts", "26 March 1945 onward",
            """Over 3,000 Japanese soldiers remained alive in caves, and the Army's 147th Infantry Regiment spent three months
            digging them out with flamethrowers, grenades and satchel charges, killing some 1,602 and capturing 867 for fifteen
            dead and 144 wounded. Japanese killed or missing in the main battle numbered 17,845 to 18,375, with 216 taken
            prisoner. The US Navy Department Library puts American casualties at more than 26,000, including 6,800 dead. Two of Lieutenant Ohno's men outlasted the war and surrendered only on 6
            January 1949.""", date=when(1945, 3, 27, end=(1949, 1, 6)), camera={"center": [141.318, 24.795], "zoom": 12.9})
    for u in ("ja-final", "ja-main", "ja-kuribayashi", "us-3rd", "us-9th", "us-centre", "us-right"):
        st.hide(u)
    st.put("us-147th", at=[141.3165, 24.7930], facing=0, width=500, depth=80, state="ready", conjectural=True)
    st.put("ja-holdouts", at=[141.3135, 24.8000], state="engaged", conjectural=True)
    st.put("us-147th", state="engaged")
    st.note([141.3135, 24.8040], "Last two holdouts yield, 6 Jan 1949", "event", conjectural=True)

    return st.doc(
        slug="battle-of-iwo-jima", kind="battle", entity={"name": "Battle of Iwo Jima", "wikidata": "Q180182"},
        title="Battle of Iwo Jima", date_label="19 February - 26 March 1945", year=1945,
        intro="""Iwo Jima is a small volcanic island in the Volcano Islands south of Japan. In
        early 1945 the United States wanted its airfields: Japanese fighters there could intercept B-29 bombers bound for Japan,
        and in American hands the island could base P-51 Mustangs to escort them. American intelligence expected it to fall in a
        week, and some planners thought months of bombing had killed most of the garrison. The Marines who landed on 19 February
        instead met Lieutenant General Kuribayashi's defence in depth, with hidden guns, bunkers and tunnels. Kuribayashi knew he
        could not win and meant to inflict heavy casualties. By the US Navy Department Library's count the 36-day battle cost the
        Americans more than 26,000 casualties, and it produced the flag-raising on Mount Suribachi, one of the best known photographs of the war.""",
        outcome="American victory. The island was declared secure on 26 March 1945; the US Navy Department Library counts more than 26,000 American casualties, including 6,800 dead.",
        uncertainty="""Positions of the beach defences, the Quarry, Airfield No. 1, Hills 362 and 382, Turkey Knob, the Amphitheater and
        the north-west gorge are reconstructed from the general course of the fighting and marked conjectural, as are the exact
        frontages and the approach of the 3rd Division and Inouye's force. Beach assignments of individual regiments, other
        than the 28th on the left and the 25th on the right, are left generic. The idea that Kuribayashi led the last attack is
        speculation based on conflicting veterans' accounts.""",
        sources=[{"title": "Battle of Iwo Jima - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Iwo_Jima", "kind": "web"}],
        sides=[
            {"id": "us", "name": "United States", "color": "#1d4ed8", "polity": {"name": "United States", "wikidata": "Q30"},
             "commanders": [{"name": "Raymond A. Spruance", "wikidata": "Q316471", "role": "Overall commander"},
                            {"name": "Holland Smith", "wikidata": "Q528235", "role": "Expeditionary Troops"},
                            {"name": "Harry Schmidt", "wikidata": "Q5672232", "role": "V Amphibious Corps"},
                            {"name": "Graves B. Erskine", "wikidata": "Q5597890", "role": "3rd Marine Division"}],
             "strength": "110,000 all branches, 500+ ships", "losses": "6,821 dead, 19,217 wounded in the main battle"},
            {"id": "ja", "name": "Empire of Japan", "color": "#b91c1c", "polity": {"name": "Empire of Japan", "wikidata": "Q188712"},
             "commanders": [{"name": "Tadamichi Kuribayashi", "wikidata": "Q297013", "role": "Garrison commander"},
                            {"name": "Takeichi Nishi", "wikidata": "Q531122", "role": "Tank regiment"}],
             "strength": "20,933 (13,586 Army, 7,347 Navy)", "losses": "17,845-18,375 killed or missing, 216 prisoners in the main battle"},
        ],
        units=[
            {"id": "us-fleet", "side": "us", "kind": "fleet", "label": "Task Force 58 and fleet", "strength": "500+ ships"},
            {"id": "us-gunships", "side": "us", "kind": "warship", "label": "Gunfire support ships"},
            {"id": "us-left", "side": "us", "kind": "infantry", "label": "28th Marines (left)"},
            {"id": "us-centre", "side": "us", "kind": "infantry", "label": "Centre regiments"},
            {"id": "us-right", "side": "us", "kind": "infantry", "label": "25th Marines (right)"},
            {"id": "us-flame", "side": "us", "kind": "heavy_infantry", "label": "Flame tanks", "strength": "8 tanks"},
            {"id": "us-flag", "side": "us", "kind": "infantry", "label": "E Co patrol, 2/28"},
            {"id": "us-9th", "side": "us", "kind": "infantry", "label": "9th Marines"},
            {"id": "us-3rd", "side": "us", "kind": "infantry", "label": "3rd Division elements"},
            {"id": "us-147th", "side": "us", "kind": "infantry", "label": "147th Infantry (Army)"},
            {"id": "us-schmidt", "side": "us", "kind": "commander", "label": "Schmidt"},
            {"id": "ja-suribachi", "side": "ja", "kind": "infantry", "label": "Suribachi garrison"},
            {"id": "ja-shore", "side": "ja", "kind": "infantry", "label": "Beach defences"},
            {"id": "ja-quarry", "side": "ja", "kind": "infantry", "label": "The Quarry position"},
            {"id": "ja-hill362", "side": "ja", "kind": "infantry", "label": "Hill 362 defenders"},
            {"id": "ja-plateau", "side": "ja", "kind": "infantry", "label": "Plateau defenders"},
            {"id": "ja-tanks", "side": "ja", "kind": "heavy_cavalry", "label": "Nishi's tanks"},
            {"id": "ja-main", "side": "ja", "kind": "infantry", "label": "Northern force"},
            {"id": "ja-inouye", "side": "ja", "kind": "infantry", "label": "Inouye's charge", "strength": "c. 1,000"},
            {"id": "ja-final", "side": "ja", "kind": "infantry", "label": "Final night attack", "strength": "c. 300"},
            {"id": "ja-holdouts", "side": "ja", "kind": "group", "label": "Cave holdouts"},
            {"id": "ja-kuribayashi", "side": "ja", "kind": "commander", "label": "Kuribayashi"},
            {"id": "ja-nishi", "side": "ja", "kind": "commander", "label": "Nishi"},
        ],
        terrain=[
            {"id": "suribachi-hill", "kind": "hill", "label": "Mount Suribachi", "area": ellipse(SUR, 450, 400)},
            {"id": "airfield-1", "kind": "field", "label": "Airfield No. 1", "area": ellipse(A1, 500, 300, 20), "conjectural": True},
            {"id": "airfield-2", "kind": "field", "label": "Airfield No. 2", "area": ellipse(A2, 600, 300, 20)},
            {"id": "motoyama", "kind": "hill", "label": "Motoyama plateau", "area": ellipse([141.3260, 24.7930], 900, 450), "conjectural": True},
            {"id": "hill-362", "kind": "hill", "label": "Hill 362", "area": ellipse(H362, 350, 250), "conjectural": True},
            {"id": "quarry", "kind": "site", "label": "The Quarry", "at": QUARRY, "conjectural": True},
            {"id": "gorge", "kind": "fortification", "label": "North-west gorge stronghold", "area": ellipse(GORGE, 350, 180, 30), "conjectural": True},
            {"id": "beaches", "kind": "label", "label": "Landing beaches", "at": bp(0.5, -150)},
        ],
    )
