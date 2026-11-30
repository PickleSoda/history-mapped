"""Battle of Carchemish, c. 605 BCE (May-June by the usual reckoning) - map story builder.

Anchors: city at the P625 point (38.015, 36.8297) on the WEST bank of the Euphrates; river line from OSM
(places --geometry river), about 1.1 km east of the city. Sources (Wikipedia, Nebuchadnezzar Chronicle,
Jeremiah) give no numbers, no deployment, no phases: every formation position is conjectural.
Orientation: Egyptians/Assyrians stood on the west bank facing east toward the river and the enemy;
Babylonians and Medes gathered on the east bank facing west, then "crossed the river" (Chronicle).
The Egyptians broke and fled south toward Hamath, where they were overtaken.
"""
from pipeline.map_stories.geo import arc, bearing, distance, ellipse, mid, offset, rel
from pipeline.map_stories.layout import Story, behind, crescent, deploy_line, facing_off, local_frame, screen, wing

ANCHOR = (38.015, 36.8297)
P = local_frame(ANCHOR)

_E1 = [[38.06122, 36.69998], [38.04426, 36.71515], [38.04383, 36.71804], [38.04969, 36.72413], [38.05035, 36.72855], [38.04675, 36.73199], [38.03518, 36.73677], [38.0334, 36.73937], [38.0399, 36.74951], [38.04014, 36.75675], [38.03507, 36.75988], [38.02699, 36.76159], [38.02502, 36.76431], [38.02681, 36.76766], [38.03563, 36.77031], [38.03827, 36.77484], [38.02873, 36.78672], [38.0383, 36.80224], [38.03978, 36.81007], [38.02812, 36.82652]]
_E3 = [[38.02464, 36.86019], [38.01396, 36.85664], [38.01407, 36.84384], [38.01654, 36.83324], [38.02812, 36.82652]]
EUPHRATES = _E1 + list(reversed(_E3))[1:]


def build() -> dict:
    st = Story()
    st.step("approach", "Necho marches to the Euphrates", "605 BCE", """
        Carchemish, on the west bank of the Euphrates, had become the last refuge of the Assyrian remnant after
        the fall of Harran. Necho II, who had already failed at Harran, brought an Egyptian army north to defend the
        city and protect the Assyrians from further Babylonian expansion. The sources give no numbers, so the
        encampment around the city is a schematic reconstruction.""")
    st.put("eg-camp", at=P(-650, 100), facing=90, width=260, depth=160, state="ready")
    st.put("as-garrison", at=P(-120, 40), facing=90, width=240, depth=120, state="ready")
    st.put("eg-army", at=P(-1900, -1700), facing=45, width=500, depth=180, state="ready", frame=False)
    st.put("necho", at=P(-650, 100), state="ready")
    st.put("eg-army", at=P(-480, -420), facing=60, width=600, depth=200, move="march", conjectural=True)

    st.step("babylon-arrives", "Nebuchadnezzar reaches the far bank", "605 BCE", """
        The Babylonian host, with its Median allies, came up to the river under the crown prince Nebuchadnezzar. His
        father Nabopolassar stayed in Babylon, so the command was the son's. The Chronicle has him cross the river to
        reach the Egyptians, so the army must have gathered on the east bank, the side away from the city, with the
        Euphrates between it and the Egyptians. Its exact camp and strength are not recorded.""")
    st.put("bb-army", at=P(2600, 300), facing=270, width=700, depth=250, state="ready", conjectural=True, frame=False)
    st.put("nebuchadnezzar", at=P(2900, 300), state="ready")
    st.put("bb-army", at=P(2200, 200), move="march", frame=True)

    st.step("deployment", "The lines form on both banks", "Day of battle", """
        Neither the Chronicle nor Jeremiah describes a battle order. Placing the Egyptians on the plain between the city
        and the river, facing the water, with the Assyrian garrison in the city and the Babylonians and Medes on the
        opposite shore, is a reconstruction. The three-part division and the cavalry and Medes on the wings are conventional,
        not attested.""")
    st.hide("eg-army"); st.hide("bb-army"); st.hide("eg-camp")
    st.place(deploy_line(P(-120, 650), P(560, -750), [("eg-left", 4), ("eg-centre", 5), ("eg-right", 4)], depth=40, gap=15), state="ready", conjectural=True)
    st.put("as-garrison", at=P(-250, 40), width=200, depth=100)
    st.place(deploy_line(P(2200, -850), P(2200, 850), [("bb-left", 4), ("bb-centre", 5), ("bb-right", 4)], depth=40, gap=15), state="ready", conjectural=True)
    st.put("bb-median", at=P(2500, 700), facing=270, width=350, depth=60, state="ready", conjectural=True)
    st.put("bb-horse", at=P(2500, -700), facing=270, width=350, depth=40, state="ready", conjectural=True)
    st.pin("necho", "eg-centre"); st.pin("nebuchadnezzar", "bb-centre")

    st.step("crossing", "The Babylonians cross the river", "Day of battle", """
        The Nebuchadnezzar Chronicle says plainly that the prince crossed the river to attack the Egyptian army
        lying at Carchemish. The Babylonians therefore took the initiative and crossed the water, rather than waiting
        to be attacked. Where they forded or bridged is unknown; a passage along the whole Egyptian front is a
        guess.""")
    st.put("bb-left", at=P(1330, -620), move="advance", conjectural=True)
    st.put("bb-centre", at=P(720, -30), move="advance", conjectural=True)
    st.put("bb-right", at=P(220, 330), move="advance", conjectural=True)
    st.put("bb-median", at=P(90, 760), move="advance")
    st.put("bb-horse", at=P(1600, -1080), move="advance")

    st.step("clash", "The armies meet on the west bank", "Day of battle", """
        Once across, the Babylonians closed with the Egyptian line and the Chronicle says only that the two sides
        fought. Every detail of the fighting is unrecorded: there are no Egyptian texts or images of the battle at
        all. A general collision along the whole front is conjecture.""")
    for u in ("bb-left", "bb-centre", "bb-right"):
        foe = {"bb-left": "eg-right", "bb-centre": "eg-centre", "bb-right": "eg-left"}[u]
        st.put(u, facing_off(st.pl(foe), depth=40, gap=4), move="attack", state="engaged")
    for u in ("eg-left", "eg-centre", "eg-right"):
        st.put(u, state="engaged")
    st.put("bb-median", at=P(-150, 820), facing=200, width=260, move="advance", state="engaged")
    st.put("bb-horse", at=P(650, -950), facing=330, width=300, move="advance", state="engaged")
    st.note(P(220, 0), "Fighting on the plain", "clash", conjectural=True)

    st.step("break", "The Egyptian army gives way", "Day of battle", """
        The Chronicle reports that the Egyptian army withdrew before Nebuchadnezzar and that he defeated it
        decisively; part of it escaped from the defeat so quickly that, in its phrase, no weapon reached them. Both
        the Chronicle and Jeremiah record the defeat. Whether the line shattered at the river's edge or held for
        hours is not known.""")
    for u in ("eg-left", "eg-centre", "eg-right"):
        st.put(u, at=offset(st.pl(u)["at"], east=-500, north=-250), state="routed", move="rout", facing=270)
    st.put("as-garrison", state="wavering")
    for u in ("bb-left", "bb-centre", "bb-right", "bb-median", "bb-horse"):
        st.put(u, state="ready")

    st.step("city", "Carchemish falls", "After the battle", """
        With the field cleared, Nebuchadnezzar took Carchemish, the Assyrian capital in exile and the trade city
        that controlled the crossing. The Assyrian remnant disappears from history here. The city and its ford now
        belonged to Babylon, and Necho's base of operations, the northern limit of Egypt's gains in Syria, was gone.""")
    st.put("as-garrison", state="destroyed")
    st.put("bb-centre", at=P(-100, 0), move="advance", facing=270, width=380)
    st.put("bb-left", at=P(-100, -520), move="advance", facing=270, width=380)
    st.put("bb-right", at=P(-100, 520), move="advance", facing=270, width=380)
    st.note(P(0, 120), "City taken", "capture")

    st.step("pursuit", "The pursuit toward Hamath", "After the battle", """
        Survivors fled south. The Chronicle states that the Babylonian troops overtook the rest of the Egyptian
        army in the district of Hamath and defeated it, so that not a single man escaped to his own country, and
        that Nebuchadnezzar then took the whole Hamath region. That claim of total destruction is disputed. Hamath
        lay far to the south.""")
    st.put("eg-centre", at=P(-1500, -2800), move="rout", conjectural=True)
    st.put("eg-left", at=P(-1200, -2500), move="rout", conjectural=True)
    st.put("eg-right", at=P(-1800, -2600), move="rout", conjectural=True)
    st.put("bb-horse", at=P(-500, -1500), move="pursuit", facing=200, conjectural=True)
    st.note(P(-1400, -3000), "Towards Hamath", "event", conjectural=True)

    return st.doc(slug="battle-of-carchemish", kind="battle", schema=3,
        entity={"name": "Battle of Carchemish", "wikidata": "Q633560"},
        title="Battle of Carchemish", date_label="c. 605 BCE", year=-605,
        intro="""In or about 605 BCE an Egyptian army under Necho II, standing beside the dwindling Assyrian remnant,
            met a Babylonian and Median force led by the crown prince Nebuchadnezzar II at Carchemish, the city that
            guarded a crossing of the Euphrates. The Babylonians crossed the river, beat the Egyptians and took the
            city, then chased the survivors south toward Hamath. The battle ended Egyptian power in the Levant and
            opened Syria and Palestine to Babylon. It is poorly documented: the only accounts are Babylonian and
            Jewish, with none from Egypt, and nothing survives about numbers or tactics, so the positions and
            movements are a schematic reconstruction built around the few firm facts.""",
        outcome="Babylonian victory: Carchemish taken, Egyptian power in the Levant ended.",
        uncertainty="""No source gives strengths, deployment or phases. All unit positions, sizes, the crossing point
            and the unit breakdown are conjectural; only the Egyptian position at Carchemish, the Babylonian river
            crossing, the Egyptian defeat and the pursuit to Hamath come from the Nebuchadnezzar Chronicle and
            Jeremiah. The battle is dated around 605 BCE, a few weeks before Nabopolassar died; news of his death
            reached Nebuchadnezzar's camp on 8 Abu (late July). Accounts differ on the Chronicle's claim that not a
            single Egyptian escaped: some describe Necho's forces as completely annihilated, others judge it unlikely
            that his whole army was destroyed. They also differ on whether an Assyrian state survived to the battle:
            Carchemish is described as the capital of the Assyrian remnant, but the defeat at Harran is also held to
            have ended Assyria as a state, with only remnants of its army fighting on beside the Egyptians until
            Carchemish. Harran fell in 609 BCE in one account, in late 610 or early 609 BCE in another. After Harran,
            one account has Necho return to Egypt with his army and later bring an army north to defend Carchemish;
            another has him leave a sizable force behind, with the Egyptian army based at Carchemish.""",
        sources=[{"title": "Battle of Carchemish - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Carchemish", "kind": "web"}],
        sides=[
            {"id": "a", "name": "Egypt and Assyrian remnant", "color": "#b45309",
             "polity": {"name": "Twenty-sixth Dynasty of Egypt", "wikidata": "Q662410"},
             "commanders": [{"name": "Necho II", "wikidata": "Q125102", "role": "King of Egypt"}],
             "strength": "unknown", "losses": "heavy"},
            {"id": "b", "name": "Babylon and Medes", "color": "#1d4ed8",
             "polity": {"name": "Neo-Babylonian Empire", "wikidata": "Q624887"},
             "commanders": [{"name": "Nebuchadnezzar II", "wikidata": "Q12591", "role": "Crown prince, field commander"}],
             "strength": "unknown", "losses": "minimal"},
        ],
        units=[
            {"id": "eg-army", "side": "a", "kind": "army", "label": "Egyptian army"},
            {"id": "eg-camp", "side": "a", "kind": "camp", "label": "Egyptian camp"},
            {"id": "eg-left", "side": "a", "kind": "infantry", "label": "Egyptian left"},
            {"id": "eg-centre", "side": "a", "kind": "infantry", "label": "Egyptian centre"},
            {"id": "eg-right", "side": "a", "kind": "infantry", "label": "Egyptian right"},
            {"id": "as-garrison", "side": "a", "kind": "infantry", "label": "Assyrian remnant"},
            {"id": "necho", "side": "a", "kind": "commander", "label": "Necho II"},
            {"id": "bb-army", "side": "b", "kind": "army", "label": "Babylonian army"},
            {"id": "bb-left", "side": "b", "kind": "infantry", "label": "Babylonian left"},
            {"id": "bb-centre", "side": "b", "kind": "infantry", "label": "Babylonian centre"},
            {"id": "bb-right", "side": "b", "kind": "infantry", "label": "Babylonian right"},
            {"id": "bb-median", "side": "b", "kind": "infantry", "label": "Median allies"},
            {"id": "bb-horse", "side": "b", "kind": "cavalry", "label": "Babylonian horse"},
            {"id": "nebuchadnezzar", "side": "b", "kind": "commander", "label": "Nebuchadnezzar II"},
        ],
        terrain=[
            {"id": "euphrates", "kind": "river", "label": "Euphrates", "line": EUPHRATES},
            {"id": "carchemish", "kind": "city", "label": "Carchemish", "at": P(0, 0)},
            {"id": "tell", "kind": "fortification", "label": "Citadel mound", "area": ellipse(P(-60, 0), 220, 180), "conjectural": True},
            {"id": "station", "kind": "building", "label": "Karkamis (modern)", "at": P(-1340, 150)},
            {"id": "west-plain", "kind": "field", "label": "West-bank plain", "area": ellipse(P(300, -300), 400, 900, rotate=-50), "conjectural": True},
            {"id": "hamath-road", "kind": "road", "label": "Road south to Hamath",
             "line": [P(-100, -200), P(-700, -1200), P(-1400, -2500), P(-1800, -3200)], "conjectural": True},
        ])
