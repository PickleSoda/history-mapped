"""Battle of Raphia, 22 June 217 BC — map story builder.

Anchors: battle point P625 (Q630781) at the Raphia/Rafah locality; OSM Rafah ruins 1.5 km W.
Orientation (Polybius via Wikipedia): Ptolemy's army stood south, facing north, Ptolemy on his own left
(west) wing; Antiochus's army stood north, facing south, Antiochus on his own right (west) wing, so the
two kings faced each other on the west and the cavalry of Echecrates and Antipater met on the east.
Both: phalanxes centre, light troops and mercenaries beside them, elephants in front of the wings,
cavalry outermost. Camps 5 stadia (about 1 km) apart. Exact camp, wing and elephant split positions
are conjectural; the plain, dunes and coast road are schematic.
"""
from pipeline.map_stories.geo import arc, ellipse, offset
from pipeline.map_stories.layout import Story, deploy_line, facing_off, local_frame, wing

ANCHOR = (34.25194, 31.28861)
_P0 = local_frame(ANCHOR)


def P(e, n):
    # east-west compressed to 0.62 so both flanks sit inside the frame
    return _P0(e * 0.62, n)


RAPHIA = (34.23634, 31.28771)


def build() -> dict:
    st = Story()

    # ---- Step 1
    st.step("camps", "Two camps on the Raphia plain", "Early June 217 BC", """
        Ptolemy IV marched out of Egypt with his newly trained army and met Antiochus III on the coastal plain
        by Raphia, the last town before the Sinai. Antiochus first pitched his camp about two kilometres from
        the Ptolemaic one and then moved it to roughly one kilometre. Both kings had come to settle who held
        Coele-Syria after three years of the Fourth Syrian War.""")
    st.put("p-camp", at=P(500, -2400), facing=0, width=900, depth=500, conjectural=True)
    st.put("s-camp", at=P(500, 1500), facing=180, width=900, depth=500, conjectural=True)
    st.put("p-army", at=P(0, -3300), facing=0, width=1400, depth=250, conjectural=True)
    st.put("s-army", at=P(0, 2700), facing=180, width=1400, depth=250, conjectural=True)
    st.note(P(500, -450), "Camps about 1 km apart", "label", conjectural=True)

    # ---- Step 2
    st.step("skirmishes", "Five days of skirmishing", "Days before 22 June", """
        For several days the armies fought small actions around the edges of their camps, probing each
        other's foragers and outposts. In one episode Theodotus the Aetolian, a former Ptolemaic officer now in
        Antiochus's service, slipped into the Ptolemaic camp by night hoping to kill the king in his tent. Ptolemy
        was elsewhere and the attempt failed, but it showed how thin the margin between the camps was.""")
    st.put("raid", at=P(1000, 1100), facing=0, width=80, depth=40, state="ready", conjectural=True)
    st.put("raid", move="attack", at=P(1100, -2100), via=[P(1000, -1300)], conjectural=True)

    # ---- Step 3
    st.step("deployment", "The armies draw up", "Morning, 22 June", """
        After five days both kings accepted a full battle. Each put his phalanxes in the centre, with light troops
        and mercenaries beside them, the elephants in front of the wings and the cavalry on the outer flanks.
        Ptolemy took the left of his line and Antiochus the right of his, so the two kings stood opposite each
        other on the western side nearer the sea, while their cavalry on the east faced off as well.""")
    st.hide("raid")
    st.place(deploy_line(P(-2300, -750), P(2300, -750), [
        ("p-cav-left", 6000), ("p-merc-left", 6000), ("p-agema", 5000), ("p-phalanx", 20000),
        ("p-egyptians", 16000), ("p-merc-right", 6000), ("p-cav-right", 4000)], depth=60), conjectural=True)
    st.place(deploy_line(P(2300, 750), P(-2300, 750), [
        ("s-cav-left", 6000), ("s-medes-arabs", 10000), ("s-phalanx", 16000), ("s-argyraspides", 10000),
        ("s-light-right", 5000), ("s-cav-right", 4000)], depth=60), conjectural=True)
    st.put("p-ele-left", at=P(-1900, -420), facing=0, width=400, depth=80, conjectural=True)
    st.put("p-ele-right", at=P(1900, -420), facing=0, width=350, depth=80, conjectural=True)
    st.put("s-ele-right", at=P(-1900, 420), facing=180, width=500, depth=80, conjectural=True)
    st.put("s-ele-left", at=P(1900, 420), facing=180, width=450, depth=80, conjectural=True)
    st.put("p-king", at=P(-1700, -950), facing=0, conjectural=True)
    st.put("s-king", at=P(-1800, 950), facing=180, conjectural=True)
    st.pin("p-king", "p-merc-left")
    st.pin("s-king", "s-cav-right")
    st.hide("p-army"); st.hide("s-army")
    st.note(P(-2500, 0), "The two kings face each other", "label", conjectural=True)

    # ---- Step 4
    st.step("elephants", "The elephants charge", "Opening of the battle", """
        The elephants on the wings moved forward first. Ptolemy's smaller African animals would not stand against
        the larger Indian elephants of Antiochus. They turned and ran back through the infantry drawn up behind
        them, spreading disorder among the Ptolemaic troops on that wing. Only a few of the beasts had fought
        before the line began to break up where it mattered most for the king.""")
    st.put("s-ele-right", at=P(-1900, -100), move="charge", state="engaged", conjectural=True)
    st.put("p-ele-left", at=P(-1900, -330), state="engaged")
    st.put("p-ele-left", at=P(-1900, -900), move="rout", via=[P(-1800, -600)], state="routed", mlabel="African elephants flee")
    st.put("p-merc-left", state="wavering")
    st.put("p-cav-left", state="wavering")
    st.note(P(-2000, -450), "Panicked elephants hit own lines", "clash", conjectural=True)

    # ---- Step 5
    st.step("antiochus-right", "Antiochus breaks the Ptolemaic left", "Early phase", """
        Antiochus himself led the cavalry of his right wing around the flank of the Ptolemaic elephants and
        fell on the horsemen opposite. With the elephants already tangled in their own infantry, the Ptolemaic
        left cavalry and the troops beside it gave way and were driven off the field. Ptolemy's wing wheeled back
        to shield itself from the panicking beasts, and for the moment the Seleucid right had won.""")
    st.put("s-cav-right", at=P(-2250, -300), move="charge", state="engaged", via=[P(-2300, 300)])
    st.put("p-cav-left", at=P(-2400, -1500), move="rout", state="routed")
    st.put("p-merc-left", at=P(-1700, -1000), move="retreat", state="wavering")
    st.put("p-ele-left", state="routed")
    st.note(P(-2500, -300), "Antiochus's charge", "clash", conjectural=True)

    # ---- Step 6
    st.step("ptolemy-right", "Echecrates wins on the east", "Same time", """
        On the far side of the field the roles were reversed. The Ptolemaic cavalry on the right, with the
        mercenary horse under Echecrates, beat Antipater's Seleucid left wing and pushed it back. The elephants
        there played little part. This success was real, but it lay at the far edge of a front whose west end
        was already collapsing, so the outcome depended on what the two infantry masses did in the middle.""")
    st.put("p-cav-right", at=P(2250, 700), move="pursuit", state="engaged")
    st.put("s-cav-left", at=P(2300, 1500), move="rout", state="routed")
    st.put("s-ele-left", at=P(1900, 300), move="retreat", state="wavering", conjectural=True)
    st.put("p-ele-right", state="wavering")

    # ---- Step 7
    st.step("phalanxes", "The phalanxes clash", "Midday", """
        In the centre the two great infantry bodies came together. Antiochus had his picked Silver Shields, but
        Ptolemy's Macedonian phalanx was stiffened by the newly drilled Egyptian phalanx, a native force never
        before used in such numbers. Ptolemy rode to the centre from his broken wing and urged the men forward.
        Polybius says they advanced with alacrity and spirit, and the fight became a long, confused push.""")
    def sh(u, dx, dy):
        return offset(st.pl(u)["at"], dx, dy)
    for u in ("p-agema", "p-phalanx", "p-egyptians", "p-merc-right"):
        st.put(u, at=sh(u, 0, 330), move="advance", state="engaged")
    for u in ("s-argyraspides", "s-phalanx", "s-medes-arabs", "s-light-right"):
        st.put(u, at=sh(u, 0, -330), move="advance", state="engaged")
    st.put("p-ele-right", at=sh("p-ele-right", 0, 330), move="advance")
    st.put("p-king", at=P(-1000, -850), move="march", via=[P(-1500, -900)], conjectural=True)

    # ---- Step 8
    st.step("pursuit", "Antiochus chases the wrong enemy", "Afternoon", """
        Antiochus, certain that he was winning, pursued the fleeing Ptolemaic horsemen far across the plain
        with his cavalry. While he was away the infantry struggle was decided. The Ptolemaic phalanx, with its
        Egyptian and Macedonian ranks working together, pushed the Seleucid phalanx back step by step and the
        line began to give way behind the king's back.""")
    st.put("s-cav-right", at=P(-2300, -1900), move="pursuit", conjectural=True)
    for u in ("s-phalanx", "s-argyraspides"):
        st.put(u, at=sh(u, 0, 600), move="retreat", state="wavering")
    for u in ("p-phalanx", "p-agema", "p-egyptians"):
        st.put(u, at=sh(u, 0, 550), move="advance", state="engaged")
    st.note(P(0, 150), "Centre pushes the Seleucid phalanx back", "clash", conjectural=True)

    # ---- Step 9
    st.step("rout", "The Seleucid line breaks", "Late afternoon", """
        When Antiochus finally turned back, the Seleucid infantry had already been beaten. The phalanx was
        in retreat and, with the troops around it, could no longer be rallied. The king rode back toward his
        own lines but could not stop the flight. Ptolemaic infantry advanced across the plain and the battle was
        over, decided in the centre while the king's own wing had won its fight and then wandered off.""")
    st.put("s-cav-right", at=P(-2000, 1500), move="march", via=[P(-2300, -200)], state="ready", conjectural=True)
    for u in ("s-phalanx", "s-argyraspides", "s-medes-arabs", "s-light-right"):
        st.put(u, at=sh(u, 0, 1000), move="rout", state="routed")
    st.put("s-ele-left", at=P(1900, 1500), move="rout", state="routed")
    st.put("s-cav-left", at=P(2300, 2500), move="rout", state="routed")
    st.put("s-ele-right", at=P(-1900, 1300), move="rout", state="routed")
    st.put("p-ele-right", at=P(2500, 200), move="advance", state="ready")
    for u in ("p-phalanx", "p-agema", "p-egyptians", "p-merc-right"):
        st.put(u, at=sh(u, 0, 800), move="pursuit", state="ready")
    st.put("p-cav-right", at=P(2300, 1800), move="pursuit", state="ready")

    # ---- Step 10
    st.step("retreat", "Into Raphia and on to Gaza", "Evening and next days", """
        Antiochus had meant to rally at a camp outside Raphia, but most of his men had already sought refuge in
        the town, so he had to go in with them. From there he marched to Gaza and asked Ptolemy for the usual
        truce to bury the dead, which was granted. Polybius counts almost 10,000 Seleucid infantry, about 300
        horse and 5 elephants dead, with 4,000 men taken prisoner.""")
    for u in ("s-medes-arabs", "s-light-right", "p-ele-left", "p-ele-right", "s-ele-right"):
        st.hide(u)
    for k, u in enumerate(("s-phalanx", "s-argyraspides")):
        st.put(u, at=P(-2000 + 700 * k, 300), width=380, depth=120, move="retreat", state="routed", conjectural=True)
    st.put("s-king", at=P(-1500, 700), move="retreat", via=[P(-1700, 1500)], conjectural=True)
    st.put("s-cav-right", at=P(-1100, 900), move="retreat", conjectural=True)
    st.hide("s-ele-left"); st.hide("s-cav-left")
    st.side_move("s", "retreat", [P(-1500, 500), P(-200, 2200), P(1400, 3800)], "To Gaza", conjectural=True)
    for u in ("p-phalanx", "p-agema", "p-egyptians", "p-merc-right"):
        st.put(u, at=sh(u, 0, 500), move="advance", state="ready")
    st.note(P(-2000, 80), "Survivors crowd into Raphia", "event", conjectural=True)

    # ---- Step 11
    st.step("aftermath", "Egypt keeps Coele-Syria", "217 BC and after", """
        Polybius puts Ptolemaic losses at 1,500 foot, 700 horse and 16 elephants. The victory secured
        Coele-Syria for Egypt for a generation, until Antiochus won it back at Panium in 200 BC. The native
        Egyptians who had fought in the phalanx gained confidence, and Upper Egypt later seceded under
        its own pharaohs. A priestly decree of November 217 gave Ptolemy full pharaonic honours in Greek as well
        as Egyptian.""")
    for u in ("s-phalanx", "s-argyraspides", "s-medes-arabs", "s-light-right", "s-cav-right", "s-ele-right", "s-king"):
        st.hide(u)
    for u, x in (("p-phalanx", -700), ("p-egyptians", 700), ("p-agema", -1700), ("p-merc-right", 1700)):
        st.put(u, at=P(x, 250), facing=0, move="march", width=900 if u in ("p-phalanx", "p-egyptians") else 450, depth=150, state="ready", conjectural=True)
    st.put("p-king", at=P(-700, -150), state="ready", conjectural=True)
    st.note(P(0, 900), "Ptolemy IV holds the field", "label")

    return st.doc(
        slug="battle-of-raphia", kind="battle", entity={"name": "Battle of Raphia", "wikidata": "Q630781"},
        title="Battle of Raphia", date_label="22 June 217 BC", year=-217,
        intro="""On 22 June 217 BC the armies of Ptolemy IV of Egypt and Antiochus III of the Seleucid Empire met
        on the coastal plain by Raphia, the last town of Syria before the Sinai road to Egypt. It was one of the
        biggest battles between Hellenistic kingdoms: Polybius gives Ptolemy about 70,000 foot, 5,000 horse and
        73 elephants against 62,000 foot, 6,000 horse and 102 elephants for Antiochus. Each king arrayed his
        phalanxes in the centre with elephants in front of the wings. Antiochus won on his own wing but,
        pursuing too far, was absent when the infantry decided the day.""",
        outcome="Ptolemaic victory: Antiochus lost the field and retreated to Gaza, leaving Coele-Syria with Egypt until 200 BC.",
        uncertainty="""Numbers are Polybius's, as relayed by modern summaries. Where the sources do not place
        things, such as the exact camps, the split of elephants between wings, unit order within the line and
        the positions of the kings during the fight, the map follows the usual reconstruction and marks
        them conjectural. Ancient accounts also say little about the terrain; the dunes and coast road are
        schematic.""",
        sources=[{"title": "Battle of Raphia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Raphia", "kind": "web"}],
        sides=[
            {"id": "p", "name": "Ptolemaic Egypt", "color": "#b45309", "polity": {"name": "Ptolemaic Kingdom", "wikidata": "Q2320005"},
             "commanders": [{"name": "Ptolemy IV Philopator", "wikidata": "Q39595", "role": "king, left wing"}],
             "strength": "c. 75,000", "losses": "c. 2,200"},
            {"id": "s", "name": "Seleucid Empire", "color": "#1d4ed8", "polity": {"name": "Seleucid Empire", "wikidata": "Q93180"},
             "commanders": [{"name": "Antiochus III the Great", "wikidata": "Q3365", "role": "king, right wing"}],
             "strength": "c. 68,000", "losses": "c. 14,300"},
        ],
        units=[
            {"id": "p-camp", "side": "p", "kind": "camp", "label": "Ptolemaic camp"},
            {"id": "s-camp", "side": "s", "kind": "camp", "label": "Seleucid camp"},
            {"id": "p-army", "side": "p", "kind": "army", "label": "Ptolemaic army marches up"},
            {"id": "s-army", "side": "s", "kind": "army", "label": "Seleucid army"},
            {"id": "raid", "side": "s", "kind": "group", "label": "Theodotus's raiders"},
            {"id": "p-cav-left", "side": "p", "kind": "cavalry", "label": "Cav.", "strength": "c. 3,000"},
            {"id": "p-merc-left", "side": "p", "kind": "light_infantry", "label": "Merc."},
            {"id": "p-agema", "side": "p", "kind": "heavy_infantry", "label": "Agema", "strength": "5,000"},
            {"id": "p-phalanx", "side": "p", "kind": "pikemen", "label": "Macedonians", "strength": "25,000"},
            {"id": "p-egyptians", "side": "p", "kind": "pikemen", "label": "Egyptians", "strength": "20,000"},
            {"id": "p-merc-right", "side": "p", "kind": "light_infantry", "label": "Merc."},
            {"id": "p-cav-right", "side": "p", "kind": "cavalry", "label": "Cav.", "strength": "c. 2,000"},
            {"id": "p-ele-left", "side": "p", "kind": "elephants", "label": "Eleph."},
            {"id": "p-ele-right", "side": "p", "kind": "elephants", "label": "Eleph."},
            {"id": "p-king", "side": "p", "kind": "commander", "label": "Ptolemy IV"},
            {"id": "s-cav-left", "side": "s", "kind": "cavalry", "label": "Cav.", "strength": "4,000"},
            {"id": "s-medes-arabs", "side": "s", "kind": "light_infantry", "label": "Medes", "strength": "c. 15,000"},
            {"id": "s-phalanx", "side": "s", "kind": "pikemen", "label": "Phalanx", "strength": "20,000"},
            {"id": "s-argyraspides", "side": "s", "kind": "heavy_infantry", "label": "Argyr.", "strength": "10,000"},
            {"id": "s-light-right", "side": "s", "kind": "light_infantry", "label": "Lt."},
            {"id": "s-cav-right", "side": "s", "kind": "cavalry", "label": "Guard horse", "strength": "c. 2,000"},
            {"id": "s-ele-right", "side": "s", "kind": "elephants", "label": "Eleph."},
            {"id": "s-ele-left", "side": "s", "kind": "elephants", "label": "Eleph."},
            {"id": "s-king", "side": "s", "kind": "commander", "label": "Antiochus III"},
        ],
        terrain=[
            {"id": "raphia", "kind": "town", "label": "Raphia", "at": list(RAPHIA)},
            {"id": "plain", "kind": "field", "label": "Raphia plain", "area": ellipse(P(0, 0), 4300, 2500), "conjectural": True},
            {"id": "dunes", "kind": "ridge", "label": "Coastal dunes (schematic)", "line": [list(P(-4800, -2200)), list(P(-4500, 0)), list(P(-4800, 2200))], "conjectural": True},
            {"id": "coast-road", "kind": "road", "label": "Coast road to Gaza (schematic)", "line": [list(P(-4000, -3500)), list(P(-2000, -400)), list(P(1500, 3500))], "conjectural": True},
            {"id": "p-camp-area", "kind": "camp", "label": "Ptolemaic camp", "area": ellipse(P(500, -2400), 600, 350), "conjectural": True},
            {"id": "s-camp-area", "kind": "camp", "label": "Seleucid camp", "area": ellipse(P(500, 1500), 600, 350), "conjectural": True},
        ],
    )
