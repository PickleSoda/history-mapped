"""Battle of Pelusium, 525 BC (May) — map story builder.
Anchors: Pelusium ruins 32.5403,31.0428 (places, OSM); Tell el-Farama is Pelusium's Arabic name, the same site (Wikidata's
32.6,31.05 is a coarse point for it); Rafah as the Gaza-Sinai road waypoint.
Orientation: Persians come from the east along the coast road and face west; the Egyptians stand east of Pelusium on the
eastern edge of the Delta and face east, so the clash is "before Pelusium" with the garrison behind them. The sources give no line positions, sizes or numbers: all deployments are conjectural,
as are the Pelusiac Nile branch, the marsh and the road. Sources: Herodotus 3 (via Wikipedia), Ctesias, Polyaenus, Briant.
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, deploy_line, facing_off, local_frame, screen, wing

ANCHOR = (32.54029, 31.0428)
P = local_frame(ANCHOR)
# The army came from Gaza (Rafah 34.236, 31.288 marks the Sinai road), some 160 km east: beyond a battle
# map's reach, so the road enters the frame 18 km out and a note points the rest of the way.
ROAD_IN = P(18000, 1700)

BRANCH = [P(-3500, -6000), P(-2800, -3000), P(-2200, -800), P(-2400, 1200), P(-3000, 3200)]
# The approach steps show Pelusium and the road where it enters the map, about 30 km across.
APPROACH = {"center": P(9500, 900), "zoom": 11.8}
ROAD = [ROAD_IN, P(12000, 1500), P(6000, 800), P(2000, 300), P(0, 0)]


def build() -> dict:
    st = Story()
    st.step("gaza", "Gaza falls, the road opens", "525 BC",
        """Cambyses' army has taken Gaza after a long siege, and the Gaza region serves as the headquarters of the expedition.
        Beyond it lies the desert road across northern Sinai, which an Arab king has agreed to open to the Persians.
        Herodotus adds that the king also gave them troops. At the end of the road lies Pelusium, on the eastern edge of the Delta.""",
        camera=APPROACH)
    st.put("p-army", at=ROAD_IN, facing=270, state="ready", frame=True, conjectural=True)
    st.note(P(17000, 2600), "Road from Gaza", "label", conjectural=True)
    st.step("desert", "Across the Sinai road", "Spring 525 BC",
        """The Persians cross the desert under a treaty with the Arabs who held the land between Gaza and the Egyptian
        frontier, which gave the army enough water to reach the Nile. The Egyptians know the invasion is coming, and
        Pharaoh Amasis has died about six months earlier, leaving his son Psamtik III to meet it.""",
        camera=APPROACH)
    st.put("p-army", at=P(9000, 900), move="march", via=[P(15000, 1500)], frame=True, conjectural=True)
    st.put("p-arab", at=P(10500, 700), facing=270, width=400, depth=60, state="ready", frame=False, conjectural=True)
    st.step("egypt", "Psamtik gathers the Egyptians", "Spring 525 BC",
        """Psamtik III gathers the army and holds Pelusium, the fortress that guards the Delta's eastern door. Karian and
        Ionian mercenaries stand with the native troops. His hopes of Greek help failed: the Cypriot towns and Polycrates of
        Samos went over to the Persians, Herodotus says Polycrates sent them forty triremes, and the adviser Phanes of
        Halicarnassus had already joined Cambyses.""")
    st.place(deploy_line(P(700, 1100), P(700, -1100), [("e-karian", 3), ("e-egypt", 5), ("e-guard", 3)], depth=40), state="ready")
    st.put("e-pelusium", at=P(-150, 0), facing=90, width=250, depth=120, shape="block", state="ready", conjectural=True)
    st.put("e-psamtik", at=P(300, 0), facing=90, conjectural=True)
    st.pin("e-psamtik", "e-egypt")
    st.step("arrival", "The Persians deploy", "Spring 525 BC",
        """Cambyses brings his army out of the desert onto the plain east of the town. No account records how large either
        army was or how it was drawn up; infantry in the centre with Arab allies and cavalry on the wings is a reconstruction.
        For the campaign Cambyses had built a navy with men and equipment from Phoenicia and Asia Minor.""")
    st.hide("p-army")
    st.place(deploy_line(P(2400, -1400), P(2400, 1400), [("p-arab", 3), ("p-inf", 6), ("p-cav", 3)], depth=45, gap=60), state="ready", conjectural=True, move="march")
    st.put("p-cambyses", at=P(3000, 0), facing=270, conjectural=True)
    st.pin("p-cambyses", "p-inf")
    st.step("contact", "Contact on the plain", "Spring 525 BC",
        """The armies close. Herodotus gives hardly any information about the fighting, and the struggle was short. Apart from
        a late tale about sacred animals, nothing is recorded of how the lines met.""")
    for uid, w in (("p-arab", "e-karian"), ("p-inf", "e-egypt"), ("p-cav", "e-guard")):
        st.put(uid, at=offset(st.pl(uid)["at"], east=-1600), move="attack", state="engaged", conjectural=True)
        st.put(w, state="engaged")
    st.note(P(750, 250), "Fighting before Pelusium", "clash", conjectural=True)
    st.step("cats", "The tale of the sacred animals", "Spring 525 BC",
        """Polyaenus, writing some seven centuries later, says Cambyses had cats and other sacred animals carried before his
        men, so that the Egyptians would not shoot, and Pelusium was stormed. He tells it as a legend and is the first to
        mention it; Herodotus says nothing of it.""")
    st.note(P(1300, 600), "Polyaenus' cats: late legend, not Herodotus", "event", conjectural=True)
    st.step("rout", "The Egyptian line breaks", "Spring 525 BC",
        """According to Ctesias, 50,000 Egyptians fell, while the whole Persian loss was 7,000; the worth of his history has been
        disputed in ancient and modern times. Psamtik's troops fled, and the retreat turned into a rout. The fugitives streamed
        southwest to Memphis, the old capital, and took shelter there.""")
    for uid in ("e-karian", "e-egypt", "e-guard"):
        st.put(uid, at=offset(st.pl(uid)["at"], east=-2500, north=-1300), move="rout", state="routed", facing=250, conjectural=True)
    st.put("e-pelusium", state="wavering")
    st.put("e-psamtik", facing=250)
    for uid in ("p-arab", "p-inf", "p-cav"):
        st.put(uid, at=offset(st.pl(uid)["at"], east=-1500, north=-800), move="pursuit", state="ready", conjectural=True)
    st.note(P(-2300, -1900), "Rout toward Memphis", "label", conjectural=True)
    st.step("pelusium", "Pelusium yields", "Spring 525 BC",
        """Pelusium itself probably surrendered immediately after the battle, as Cambyses moved straight on to Memphis.
        Herodotus later saw the fields still strewn with bones and observed that Egyptian skulls were harder than Persian ones.""")
    st.put("e-pelusium", state="captured", by="p")
    st.note(P(-150, 300), "Pelusium surrenders", "capture", conjectural=True)
    st.step("memphis", "On to Memphis", "Summer 525 BC",
        """Cambyses follows the beaten army toward Memphis. Herodotus says the defenders killed a Persian herald sent by ship,
        with every man aboard. Two hundred Mytileneans are said to have been killed during the siege, and ten Egyptians died
        for each of them. Psamtik III was taken after the city fell and spared for a time. Egypt then became a satrapy, and
        Cambyses counted as pharaoh of the Twenty-seventh Dynasty.""")
    st.put("p-inf", at=P(-9000, -6000), move="march", frame=False, conjectural=True)
    st.put("p-cav", at=P(-8500, -5500), move="march", frame=False, conjectural=True)

    return st.doc(slug="battle-of-pelusium", kind="battle", schema=3,
        entity={"name": "Battle of Pelusium", "wikidata": "Q544239"},
        title="Battle of Pelusium", date_label="525 BC", year=-525,
        intro="""In 525 BC Cambyses II of Persia invaded Egypt, the last prominent power in the Near East. The decisive meeting
        with Pharaoh Psamtik III took place at Pelusium, the fortress on the eastern edge of the Nile Delta. Greek writers
        explain the war with tales of an insulting marriage and the defection of the adviser Phanes. The surviving accounts say
        very little about the fighting itself, and the positions of the armies are reconstructions.""",
        outcome="Persian victory; the Egyptian army fled to Memphis and Egypt passed to Cambyses II.",
        uncertainty="""No source places the lines, gives the size of either army or describes the fighting in detail. Positions, the course
        of the Pelusiac branch, the marsh and the road are reconstructions. Ctesias gives 50,000 Egyptians fallen and a Persian loss of
        7,000; the worth of his history has been disputed in ancient and modern times. Herodotus has Polycrates of Samos send forty
        triremes to Cambyses; Herman Wallinga argues they were sent to fight against the Persians, Hans van Wees that they were to help
        them, and the ships turned back to attack Polycrates. Polyaenus, some 700 years later, has Pelusium stormed with sacred animals
        carried before the attackers; otherwise Pelusium probably surrendered after the battle. What part the Persian navy played is not known, and
        the battle is dated only to the spring of 525 BC.""",
        sources=[{"title": "Battle of Pelusium: Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Pelusium", "kind": "web"}],
        sides=[
            {"id": "p", "name": "Achaemenid Empire", "color": "#7c3aed", "polity": {"name": "Achaemenid Empire", "wikidata": "Q389688"},
             "commanders": [{"name": "Cambyses II", "wikidata": "Q182483", "role": "King of Persia"}],
             "strength": "not recorded", "losses": "7,000 (Ctesias)"},
            {"id": "e", "name": "Egypt", "color": "#b45309", "polity": {"name": "Twenty-sixth Dynasty of Egypt", "wikidata": "Q662410"},
             "commanders": [{"name": "Psamtik III", "wikidata": "Q316278", "role": "Pharaoh"}],
             "strength": "not recorded", "losses": "50,000 (Ctesias)"}],
        units=[
            {"id": "p-army", "side": "p", "kind": "army", "label": "Persian army"},
            {"id": "p-inf", "side": "p", "kind": "infantry", "label": "Persian infantry"},
            {"id": "p-cav", "side": "p", "kind": "cavalry", "label": "Persian cavalry"},
            {"id": "p-arab", "side": "p", "kind": "light_infantry", "label": "Arab allies"},
            {"id": "p-cambyses", "side": "p", "kind": "commander", "label": "Cambyses II"},
            {"id": "e-egypt", "side": "e", "kind": "heavy_infantry", "label": "Egyptian infantry"},
            {"id": "e-karian", "side": "e", "kind": "infantry", "label": "Karian and Ionian mercenaries"},
            {"id": "e-guard", "side": "e", "kind": "infantry", "label": "Egyptian right wing"},
            {"id": "e-pelusium", "side": "e", "kind": "infantry", "label": "Pelusium garrison"},
            {"id": "e-psamtik", "side": "e", "kind": "commander", "label": "Psamtik III"}],
        terrain=[
            {"id": "pelusium", "kind": "town", "label": "Pelusium (Tell el-Farama)", "at": list(ANCHOR)},
            {"id": "branch", "kind": "river", "label": "Pelusiac branch (approx.)", "line": BRANCH, "conjectural": True},
            {"id": "road", "kind": "road", "label": "Desert road from Gaza", "line": ROAD, "conjectural": True},
            # Pelusium lay "between the seaboard and the marshes": the marsh goes on the landward side.
            {"id": "marsh", "kind": "marsh", "label": "Delta marsh", "area": ellipse(P(-1000, -4300), 1800, 1000), "conjectural": True}])
