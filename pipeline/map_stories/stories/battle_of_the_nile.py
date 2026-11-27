"""Battle of the Nile (Aboukir Bay), 1-3 August 1798 - map story builder.

Anchors: Aboukir island (OSM "Nelson Island", 30.106E 31.358N) with the French fort; Abu Qir town (OSM).
Per the research: Guerrier, head of the French line, lay 2,400 yd SE of the island; the 13 ships ran SE along the
edge of the shoals, 2,850 yd long (gaps ~160 yd, spread here as even spacing), Orient 7th; four frigates sat ~350 yd
inshore (west) of the line. French guns were readied only on the seaward (starboard, NE) side. British came from the
north-west, Goliath and Zealous crossed the head of the line inside, the rest anchored seaward (NE) of it.
Ship positions inside the bay are reconstructed from the narrative (conjectural); shoals are an approximate outline.
Orientation: the French faced the sea to the north-east; Britain attacked down the line from north-west to south-east.
"""
from pipeline.map_stories.geo import dest, ellipse
from pipeline.map_stories.layout import Story, local_frame

ISL = (30.10609, 31.35806)
P = local_frame(ISL)
G = P(1560, -1560)  # Guerrier, 2,400 yd SE of the island
LINE_BRG = 150
GAP = 218  # 2,610 m over 12 gaps


def F(i, side=None, d=0):
    """Point on the French line at index i (Guerrier 0 ... Timoleon 12); side 'sea' = NE, 'land' = SW."""
    p = dest(G, LINE_BRG, GAP * i)
    if side == "sea":
        return dest(p, 60, d)
    if side == "land":
        return dest(p, 240, d)
    return p


def build() -> dict:
    st = Story()
    fr = [("guerrier", 0), ("conquerant", 1), ("spartiate", 2), ("aquilon", 3), ("peuple-souverain", 4),
          ("franklin", 5), ("orient", 6), ("tonnant", 7), ("heureux-mercure", 8.5), ("guillaume-tell", 10.5),
          ("timoleon", 12)]

    # ---- 1. sighting, 14:00
    st.step("anchorage", "The French line at anchor", "14:00, 1 August",
            """Brueys has anchored thirteen ships of the line in a shallow bay, in a gently bowed line that runs
            south-east from Aboukir island. He trusts the shoals to cover his landward side, so only the guns facing
            the sea are cleared, and about a third of his sailors are ashore hunting water and food. At two in the
            afternoon lookouts on both sides sight each other. Nelson's fleet is still some nine nautical miles out,
            Swiftsure and Alexander trailing to the west and Culloden towing a prize.""",
            light="day")
    for uid, i in fr:
        st.put(uid, at=F(i), facing=330)
    st.put("frigates", at=F(3, "land", 350), facing=330)
    st.put("escape-frigates", at=F(9, "land", 350), facing=330)
    brit = ["goliath", "zealous", "orion", "audacious", "theseus", "vanguard", "minotaur", "defence",
            "bellerophon", "majestic"]
    b0 = P(-6200, 8300)
    for k, uid in enumerate(brit):
        st.put(uid, at=dest(b0, 330, 500 * k), facing=140, frame=False)
    st.put("culloden", at=dest(b0, 330, 6200), facing=140, frame=False)
    st.put("leander", at=dest(b0, 330, 1800), facing=140, frame=False)
    st.put("swiftsure", at=dest(b0, 260, 5600), facing=140, frame=False)
    st.put("alexander", at=dest(b0, 250, 5800), facing=140, frame=False)

    # ---- 2. approach
    st.step("approach", "Nelson presses in", "16:00-18:00",
            """Brueys briefly orders his line to sail, then sees the British slow down and cancels it, expecting
            a fight only next day. Nelson is in fact shortening sail only to rig springs on his anchor cables. Sailing
            on again, Hood's Zealous takes soundings from the front, with only poor charts for the bay. Goliath,
            Zealous and Theseus form the van. The French brig Alerte tries to lure the leaders over the shoals and
            gets no takers.""",
            light="dusk")
    b1 = P(500, 3900)
    for k, uid in enumerate(["goliath", "zealous", "theseus", "orion", "audacious", "vanguard", "minotaur",
                             "defence", "bellerophon", "majestic"]):
        st.put(uid, at=dest(b1, 330, 800 * k), facing=150, move="sail", frame=False)
    st.put("culloden", at=dest(b1, 330, 9000), facing=150, move="sail", frame=False)
    st.put("leander", at=dest(b1, 330, 9800), facing=150, move="sail", frame=False)
    st.put("swiftsure", at=dest(b1, 320, 11000), facing=150, move="sail", frame=False)
    st.put("alexander", at=dest(b1, 320, 11800), facing=150, move="sail", frame=False)

    # ---- 3. Goliath crosses the head
    st.step("goliath", "Goliath cuts across the head", "18:20-18:30",
            """At 18:20 the French van opens fire. Captain Foley of Goliath sees water between Guerrier and the
            shoals and, on his own initiative, steers through it. His double-shotted broadside rakes Guerrier's
            unprepared landward side, but his anchor is slow to drop and he overshoots, stopping by Conquerant's
            bow. Zealous follows into the space Foley had meant to use and dismasts Guerrier's foremast within five
            minutes.""",
            light="dusk")
    gwp = (F(0, "land", 250), F(0.6, "land", 200))
    st.put("goliath", at=F(1.1, "land", 150), facing=150, move="attack", via=gwp, state="engaged", frame=True)
    st.put("zealous", at=F(0, "land", 160), facing=150, move="attack", via=(F(-0.5, "sea", 150),), state="engaged",
           frame=True)
    b2 = P(900, 2300)
    for k, uid in enumerate(["theseus", "orion", "audacious", "vanguard", "minotaur", "defence", "bellerophon",
                             "majestic"]):
        st.put(uid, at=dest(b2, 330, 450 * k), facing=150, move="sail", frame=False)
    st.put("culloden", at=dest(b2, 330, 3300), facing=150, move="sail", frame=False)
    st.put("leander", at=dest(b2, 330, 3800), facing=150, move="sail", frame=False)
    st.put("swiftsure", at=dest(b2, 320, 5200), facing=150, move="sail", frame=False)
    st.put("alexander", at=dest(b2, 320, 5600), facing=150, move="sail", frame=False)
    st.put("guerrier", state="engaged")
    st.put("conquerant", state="engaged")
    st.note(F(0.3, "sea", 400), "Gap between Guerrier and shoal", "label", conjectural=True)

    # ---- 4. Orion, Audacious, Theseus
    st.step("inside", "Four ships take the inside", "18:30-18:50",
            """Orion circles the head and passes between the French line and the inshore frigates, wrecking
            Serieuse with a single broadside after the frigate fires first. Audacious anchors between Guerrier and
            Conquerant, raking both. Theseus, disguised as a larger ship, follows Foley's track to anchor alongside
            Spartiate on the landward side. The French captains, still conferring aboard Orient when firing began,
            are rushing back in their boats.""",
            light="dusk")
    st.put("audacious", at=F(0.5, "land", 110), facing=150, move="attack", via=(F(-0.3, "land", 300),),
           state="engaged")
    st.put("theseus", at=F(2, "land", 150), facing=150, move="attack", via=(F(0.2, "land", 330),), state="engaged")
    st.put("orion", at=F(4.5, "land", 190), facing=150, move="attack", via=(F(-0.4, "land", 450),), state="engaged")
    st.put("frigates", state="wavering")
    st.put("spartiate", state="engaged")
    for u_ in ("audacious", "theseus", "orion"):
        st.put(u_, frame=True)
    b3 = P(1000, 1200)
    for k, uid in enumerate(["vanguard", "minotaur", "defence", "bellerophon", "majestic"]):
        st.put(uid, at=dest(b3, 330, 300 * k), facing=150, move="sail", frame=False)
    st.put("culloden", at=dest(b3, 330, 2300), facing=150, move="sail", frame=False)
    st.put("leander", at=dest(b3, 330, 2800), facing=150, move="sail", frame=False)
    st.put("swiftsure", at=dest(b3, 320, 4200), facing=150, move="sail", frame=False)
    st.put("alexander", at=dest(b3, 320, 4600), facing=150, move="sail", frame=False)

    # ---- 5. outer line
    st.step("outer", "Vanguard and the centre", "18:40-19:30",
            """Vanguard, Minotaur and Defence keep line of battle and anchor on the seaward side at 18:40, taking
            on Spartiate, Aquilon and Peuple Souverain. Bellerophon and Majestic sail on to the untouched French
            centre and each miss their stations. Bellerophon ends under Orient's main battery, Majestic fouls
            Tonnant. Culloden, last in line, runs hard onto the shoal off the island and cannot be freed.""",
            light="dusk")
    st.put("vanguard", at=F(2, "sea", 170), facing=150, move="attack", state="engaged", frame=True)
    st.put("minotaur", at=F(3, "sea", 170), facing=150, move="attack", state="engaged", frame=True)
    st.put("defence", at=F(4, "sea", 170), facing=150, move="attack", state="engaged", frame=True)
    st.put("bellerophon", at=F(6, "sea", 150), facing=150, move="attack", state="engaged", frame=True)
    st.put("majestic", at=F(7.4, "sea", 150), facing=150, move="attack", state="engaged", frame=True)
    st.put("culloden", at=P(250, -850), facing=150, move="sail", state="aground", frame=True)
    st.put("leander", at=P(-300, -700), facing=150, move="sail", frame=True)
    for u in ("aquilon", "peuple-souverain", "franklin", "orient", "tonnant", "heureux-mercure"):
        st.put(u, state="engaged")

    # ---- 6. night, vanguard falls
    st.step("night", "The French van is beaten", "19:00-21:30",
            """By nightfall the French van is breaking. Guerrier, dismasted, holds out until a boarding party
            reaches her at 21:00. Conquerant falls earlier, and Spartiate strikes at 21:00. Nelson is wounded in the
            forehead at about 20:30 and goes below, later returning. Aquilon surrenders after Minotaur's fire.
            Peuple Souverain cuts her cable and drifts south. Bellerophon, shattered by Orient, cuts her own cable at
            20:20 and drifts out of the fight.""",
            light="night")
    for u in ("guerrier", "conquerant", "spartiate", "aquilon"):
        st.put(u, state="captured", by="gb")
    st.put("peuple-souverain", at=F(5.4, "land", 200), facing=330, move="back_water", state="wavering")
    st.put("bellerophon", at=F(6.8, "sea", 900), facing=150, move="retreat", state="wavering")
    st.put("goliath", state="ready")
    st.put("zealous", state="ready")
    st.put("audacious", state="ready")
    st.put("theseus", state="ready")
    st.put("frigates", state="sunk")
    st.note(F(2.5, "sea", 500), "Nelson wounded, c. 20:30", "event")

    # ---- 7. reinforcements
    st.step("centre", "The fight shifts to the centre", "20:00-21:00",
            """Swiftsure and Alexander, the last ships to arrive, steer by the gun flashes. Swiftsure nearly fires
            on the drifting Bellerophon before hearing her hail, and anchors between Orient and Franklin. Alexander
            comes up beside Tonnant. Leander, giving up on Culloden, enters the gap left by Peuple Souverain and
            rakes Franklin and Orient. Blanquet is badly wounded in Franklin, and Brueys has been killed on Orient.""",
            light="night")
    st.put("swiftsure", at=F(5.6, "sea", 160), facing=150, move="attack", state="engaged", frame=True)
    st.put("alexander", at=F(7.1, "sea", 180), facing=150, move="attack", state="engaged", frame=True)
    st.put("leander", at=F(4.9, "sea", 110), facing=150, move="attack", state="engaged")
    st.put("orient", state="engaged")
    st.put("franklin", state="engaged")
    st.put("minotaur", at=F(5.2, "sea", 170), facing=150, move="attack", state="engaged")

    # ---- 8. Orient explodes
    st.step("orient", "L'Orient explodes", "21:00-22:00",
            """At nine a fire is seen on the flagship's lower decks. Hallowell orders Swiftsure's guns turned
            into the blaze, and the flames climb the rigging. Nearby British ships stop firing, close their ports
            and edge away, wetting their sails. Tonnant, Heureux and Mercure cut their cables and drift south. At
            about ten the fire reaches the magazines and the 120-gun ship blows up, the concussion ripping the seams
            of the ships beside her.""",
            light="night")
    st.put("orient", state="burning")
    st.put("tonnant", at=F(8.0, "land", 150), facing=330, move="back_water", state="wavering")
    st.put("heureux-mercure", at=F(9.4, "land", 400), facing=330, move="back_water", state="wavering")
    st.put("swiftsure", at=F(5.6, "sea", 330), move="back_water")
    st.put("alexander", at=F(7.1, "sea", 340), move="back_water")
    st.put("orion", at=F(5.2, "land", 300), move="back_water")
    st.note(F(6, "sea", 50), "L'Orient blows up c. 22:00", "death")

    # ---- 9. morning
    st.step("morning", "Dawn: the southern French fight on", "04:00-06:00, 2 August",
            """After a lull, firing resumes at about four as the sun rises. The French southern division of
            Guillaume Tell, Tonnant, Genereux and Timoleon engages the battered Alexander and Majestic, soon helped
            by Goliath and Theseus. The frigate Artemise, firing on Theseus, is abandoned and blown up by her captain.
            At six the surviving French ships of the line pull away eastward from the shore.""",
            light="dawn")
    st.put("orient", state="destroyed")
    st.put("tonnant", at=F(8.4, "land", 300), state="engaged")
    st.put("guillaume-tell", state="engaged")
    st.put("timoleon", state="engaged")
    st.put("alexander", at=F(8.6, "sea", 240), move="attack", state="engaged")
    st.put("majestic", at=F(8.0, "sea", 250), state="engaged")
    st.put("goliath", at=F(7.6, "sea", 600), move="sail", state="engaged")
    st.put("theseus", at=F(8.8, "sea", 700), move="sail", state="engaged")

    # ---- 10. escape
    st.step("escape", "Villeneuve breaks out", "06:00-11:00, 2 August",
            """Heureux and Mercure have drifted onto the shoal in confusion, and Alexander, Goliath, Theseus and
            Leander force both to surrender within minutes. Their sacrifice and that of the frigate Justice buys time.
            By 11:00 Villeneuve brings Guillaume Tell and Genereux out to the mouth of the bay with the frigates
            Justice and Diane, pursued but not caught by Zealous. Tonnant is dismasted and driven ashore. Timoleon,
            too far south, grounds.""",
            light="day")
    st.put("heureux-mercure", at=F(9.4, "land", 700), state="captured", by="gb", move="rout")
    st.put("tonnant", at=F(8.0, "land", 800), state="aground", move="rout")
    st.put("timoleon", at=F(12.2, "land", 450), state="aground", move="rout")
    st.put("guillaume-tell", at=dest(F(10.5), 30, 3300), facing=20, move="retreat", state="ready")
    st.put("escape-frigates", at=dest(F(10.5), 35, 3000), facing=20, move="retreat")
    st.put("zealous", at=dest(F(10.5), 30, 1400), facing=20, move="pursuit", state="ready")
    st.put("alexander", at=F(8.8, "sea", 260), state="engaged")

    # ---- 11. 3 August
    st.step("aftermath", "Prizes taken, Timoleon burned", "3 August",
            """The rest of 2 August goes to repairs and consolidating prizes. Culloden is finally towed free at
            02:00 but has lost her rudder and is leaking. On the morning of the third Nelson sends Theseus and
            Leander against the grounded French ships. Tonnant, crowded with 1,600 survivors from other vessels,
            surrenders. Timoleon is set afire by her crew, who take to boats, and explodes after noon. Eleven French
            ships of the line are lost; only Guillaume Tell and Genereux get away.""",
            light="day")
    st.put("tonnant", state="captured", by="gb")
    st.put("timoleon", state="burning")
    st.put("theseus", at=F(9.5, "land", 300), move="attack", state="engaged")
    st.put("leander", at=F(10.5, "land", 300), move="attack", state="engaged")
    st.put("culloden", at=P(250, -850), state="ready")
    st.put("guillaume-tell", frame=False)
    st.put("escape-frigates", frame=False)
    st.put("zealous", at=F(0, "sea", 300), move="back_water")
    st.note(F(12, "land", 450), "Timoleon blows up after noon", "death")

    def u(uid, side, label, kind="ship", **x):
        return {"id": uid, "side": side, "kind": kind, "label": label, **x}

    units = [
        u("guerrier", "fr", "Guerrier"), u("conquerant", "fr", "Conquerant"), u("spartiate", "fr", "Spartiate"),
        u("aquilon", "fr", "Aquilon"), u("peuple-souverain", "fr", "Peuple Souverain"),
        u("franklin", "fr", "Franklin (Blanquet)"), u("orient", "fr", "L'Orient (Brueys)", strength="120 guns"),
        u("tonnant", "fr", "Tonnant"), u("heureux-mercure", "fr", "Heureux and Mercure"),
        u("guillaume-tell", "fr", "Guillaume Tell and Genereux"), u("timoleon", "fr", "Timoleon"),
        u("frigates", "fr", "Inshore frigates", kind="ship"),
        u("escape-frigates", "fr", "Justice and Diane", kind="ship"),
        u("goliath", "gb", "Goliath (Foley)"), u("zealous", "gb", "Zealous (Hood)"),
        u("orion", "gb", "Orion (Saumarez)"), u("audacious", "gb", "Audacious"), u("theseus", "gb", "Theseus"),
        u("vanguard", "gb", "Vanguard (Nelson)"), u("minotaur", "gb", "Minotaur"), u("defence", "gb", "Defence"),
        u("bellerophon", "gb", "Bellerophon"), u("majestic", "gb", "Majestic"), u("culloden", "gb", "Culloden"),
        u("leander", "gb", "Leander (50 guns)"), u("swiftsure", "gb", "Swiftsure"), u("alexander", "gb", "Alexander"),
    ]
    terrain = [
        {"id": "aboukir-island", "kind": "island", "label": "Aboukir island", "area": ellipse(ISL, 260, 200)},
        {"id": "fort", "kind": "fortification", "label": "French fort", "area": ellipse(ISL, 80, 70),
         "conjectural": True},
        {"id": "shoals", "kind": "mask", "label": "Shoals", "conjectural": True,
         "area": ellipse(P(-1100, -1900), 1500, 1400, rotate=40)},
        {"id": "abu-qir", "kind": "town", "label": "Abu Qir", "at": [30.0642, 31.3203]},
        {"id": "bay-label", "kind": "label", "label": "Aboukir Bay", "at": P(2800, 1200)},
    ]
    sides = [
        {"id": "gb", "name": "Royal Navy", "color": "#b91c1c",
         "polity": {"name": "Kingdom of Great Britain", "wikidata": "Q161885"},
         "commanders": [{"name": "Horatio Nelson", "wikidata": "Q83235", "role": "rear-admiral"}],
         "strength": "14 ships, 13 of the line", "losses": "218 killed, 677 wounded"},
        {"id": "fr", "name": "French Mediterranean fleet", "color": "#1d4ed8",
         "polity": {"name": "French First Republic", "wikidata": "Q58296"},
         "commanders": [{"name": "Francois-Paul Brueys d'Aigalliers", "wikidata": "Q714627",
                         "role": "vice-admiral, killed"}],
         "strength": "13 ships of the line, 4 frigates", "losses": "11 ships of the line lost; thousands killed or captured"},
    ]
    return st.doc(
        slug="battle-of-the-nile", kind="naval_battle", schema=3,
        entity={"name": "Battle of the Nile", "wikidata": "Q243979"},
        title="Battle of the Nile", date_label="1-3 August 1798", year=1798,
        intro="""In the summer of 1798 Napoleon Bonaparte landed an army in Egypt, and Rear-Admiral Horatio Nelson was
        sent to hunt down the French fleet that had carried it. After weeks of searching he found Vice-Admiral
        Brueys with thirteen ships of the line moored in a long line inside Aboukir Bay, east of Alexandria. Nelson
        attacked at once, in the evening. His captains used a gap between the head of the line and the shoals, so that
        the French van was caught between two fire lines on a side where its guns were not ready. By dawn Brueys was
        dead, his flagship had blown up, and only two French ships of the line escaped.""",
        outcome="British victory: nine French ships of the line captured, two destroyed, two escaped; Britain gained "
                "command of the Mediterranean and Bonaparte's army was cut off in Egypt.",
        uncertainty="""The sources fix the line's head, its length and order, but not each ship's exact anchorage or
        drift, so the positions of ships after the first broadsides are reconstructed from the narrative and marked as
        approximate. The shoals are an approximate outline, as is the position of Culloden's grounding. Exact times
        of surrenders vary between accounts, and casualty totals for France are ranges, not counts.""",
        sources=[{"title": "Battle of the Nile - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Nile",
                  "kind": "web"}],
        sides=sides, units=units, terrain=terrain,
    )
