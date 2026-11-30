"""Battle of Raphia, 22 June 217 BC — map story builder.

Anchors: the battle's P625 (Q630781) is Rafah's own city point, so the field is placed conjecturally
about 1.6 km S and 0.8 km W of it, with the Raphia town marker (OSM ruins) behind the Seleucid camp:
the routed Seleucids took refuge in the town and Antiochus then marched on to Gaza (NE).
Orientation (Wikipedia, Battle section): Ptolemy on his own left wing, Antiochus on his own right, so the
two kings faced each other; which compass side that was is conjectural. Both: phalanxes centre, light
troops and mercenaries beside them, elephants in front of these, cavalry outermost. Camps 5 stadia
(about 1 km) apart. Camp, wing and elephant split positions are conjectural.
"""
from pipeline.map_stories.geo import arc, ellipse, offset
from pipeline.map_stories.layout import Story, deploy_line, facing_off, local_frame, wing

ANCHOR = (34.24353, 31.27419)  # conjectural field centre, ~1.6 km S / 0.8 km W of Rafah's P625
_P0 = local_frame(ANCHOR)
NS = 0.5  # north-south scale: lines ~750 m apart so the camps can stand ~1 km apart behind them


def P(e, n):
    # east-west compressed to 0.62 so both flanks sit inside the frame
    return _P0(e * 0.62, n * NS)


RAPHIA = (34.23634, 31.28771)


def build() -> dict:
    st = Story()

    # ---- Step 1
    st.step("camps", "Two camps by Raphia", "June 217 BC", """
        Ptolemy IV led his newly retrained Egyptian army into the Levant and met Antiochus III near the small
        Syrian town of Raphia. Antiochus first pitched his camp about two kilometres from the Ptolemaic one and
        then moved it to about one kilometre. The Fourth Syrian War had begun in 219 BC, and this battle would
        decide who held Coele-Syria.""")
    st.put("p-camp", at=P(500, -1000), facing=0, width=900, depth=180, conjectural=True)
    st.put("s-camp", at=P(500, 1000), facing=180, width=900, depth=180, conjectural=True)
    st.put("p-army", at=P(0, -3300), facing=0, width=1400, depth=250, conjectural=True)
    st.put("s-army", at=P(0, 2500), facing=180, width=1400, depth=250, conjectural=True)
    st.note(P(500, 0), "Camps about 1 km apart", "label", conjectural=True)

    # ---- Step 2
    st.step("skirmishes", "Five days of skirmishing", "Days before 22 June", """
        For several days there were small skirmishes around the edges of each army. In one episode
        Theodotus the Aetolian, a former Ptolemaic officer now in Antiochus's service, slipped into the Ptolemaic
        camp by night and reached what he took to be the king's tent, meaning to kill him. Ptolemy was not there
        and the attempt failed.""")
    st.put("raid", at=P(1000, 900), facing=0, width=80, depth=40, state="ready", conjectural=True)
    st.put("raid", move="attack", at=P(900, -1000), via=[P(950, 0)], conjectural=True)

    # ---- Step 3
    st.step("deployment", "The armies draw up", "22 June", """
        After five days of skirmishing both kings drew up their armies for battle. Each put his phalanxes in the
        centre, with light troops and mercenaries beside them, the elephants in front of these and the cavalry on
        the outer wings. Ptolemy took his place on the left of his line and Antiochus on the right of his, so the
        two kings stood opposite each other.""")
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
        The elephants on the wings of both armies moved forward first. Ptolemy's smaller African animals would not
        stand against the larger Indian elephants of Antiochus. They turned in panic and ran back through their own
        infantry drawn up behind them, throwing the Ptolemaic ranks into disorder.""")
    st.hide("p-camp"); st.hide("s-camp")
    st.put("s-ele-right", at=P(-1900, -100), move="charge", state="engaged", conjectural=True)
    st.put("p-ele-left", at=P(-1900, -330), state="engaged")
    st.put("p-ele-left", at=P(-2000, -1300), move="rout", via=[P(-1800, -600)], state="routed", mlabel="African elephants flee")
    st.put("s-ele-left", at=P(1900, -100), move="charge", state="engaged", conjectural=True)
    st.put("p-ele-right", at=P(2100, -1300), move="rout", via=[P(1900, -650)], state="routed", conjectural=True)
    st.put("p-merc-left", state="wavering")
    st.put("p-cav-left", state="wavering")
    st.note(P(-2000, -450), "Panicked elephants hit own lines", "clash", conjectural=True)

    # ---- Step 5
    st.step("antiochus-right", "Antiochus breaks the Ptolemaic left", "Early phase", """
        With the Ptolemaic elephants already in flight, Antiochus himself led the cavalry of his right wing past
        their flank and charged the horsemen opposite. He routed them and broke the Ptolemaic left wing; for the
        moment the Seleucid right had won.""")
    st.put("s-cav-right", at=P(-2250, -300), move="charge", state="engaged", via=[P(-2300, 300)])
    st.put("p-cav-left", at=P(-2400, -1500), move="rout", state="routed")
    st.put("p-merc-left", at=P(-1700, -1000), move="retreat", state="wavering")
    st.put("p-ele-left", state="routed")
    st.note(P(-2500, -300), "Antiochus's charge", "clash", conjectural=True)

    # ---- Step 6
    st.step("ptolemy-right", "Ptolemy's cavalry wins on the right", "Same time", """
        On the other side of the field the roles were reversed. Ptolemy's right wing was falling back and
        wheeling to protect itself from the panicked elephants, but on the far right the Ptolemaic cavalry
        routed the Seleucid horsemen opposite them. The decision would come in the centre.""")
    st.put("p-cav-right", at=P(2250, 700), move="pursuit", state="engaged")
    st.put("s-cav-left", at=P(2300, 1500), move="rout", state="routed")
    st.put("p-merc-right", at=P(1790, -1000), move="retreat", state="wavering", conjectural=True)

    # ---- Step 7
    st.step("phalanxes", "The phalanxes clash", "Main phase", """
        In the centre the two phalanxes engaged. Antiochus had his Silver Shields, but Ptolemy's Macedonians were
        bolstered by the newly trained Egyptian phalanx; for the first time native Egyptians made up a large part
        of the Ptolemaic phalanx. Ptolemy rode from his broken left wing to the centre and urged his phalanx to
        attack, Polybius says "with alacrity and spirit", and the two lines fell into a stiff and chaotic fight.""")
    def sh(u, dx, dy):
        # dy in plan units, scaled like P() so advances keep their proportions
        return offset(st.pl(u)["at"], dx, dy * NS)
    for u in ("p-agema", "p-phalanx", "p-egyptians"):
        st.put(u, at=sh(u, 0, 330), move="advance", state="engaged")
    for u in ("s-argyraspides", "s-phalanx", "s-medes-arabs", "s-light-right"):
        st.put(u, at=sh(u, 0, -330), move="advance", state="engaged")
    st.put("p-king", at=P(-300, -850), move="march", via=[P(-1500, -900)], conjectural=True)

    # ---- Step 8
    st.step("pursuit", "Antiochus rides off in pursuit", "Later in the battle", """
        Antiochus, believing he had won the day, pursued the fleeing Ptolemaic horsemen with his cavalry. While
        he was away the infantry struggle was decided: the Ptolemaic phalanxes, Egyptian and Macedonian together,
        drove the Seleucid phalanxes back.""")
    st.put("s-cav-right", at=P(-2300, -1900), move="pursuit", conjectural=True)
    for u in ("s-phalanx", "s-argyraspides"):
        st.put(u, at=sh(u, 0, 600), move="retreat", state="wavering")
    for u in ("p-phalanx", "p-agema", "p-egyptians"):
        st.put(u, at=sh(u, 0, 550), move="advance", state="engaged")
    st.note(P(0, 150), "Centre pushes the Seleucid phalanx back", "clash", conjectural=True)

    # ---- Step 9
    st.step("rout", "The Seleucid line breaks", "End of the battle", """
        Antiochus soon saw that he had misjudged the day and tried to ride back, but by the time he returned his
        troops were routed and could no longer be regrouped. The rest of the Seleucid army had turned and fled
        while the king was still chasing the Ptolemaic left, and the battle was over.""")
    st.put("s-cav-right", at=P(-2500, 1300), move="march", via=[P(-2400, -200)], state="ready", conjectural=True)
    for u in ("s-phalanx", "s-argyraspides", "s-medes-arabs", "s-light-right"):
        st.put(u, at=sh(u, 0, 1000), move="rout", state="routed")
    st.put("s-ele-left", at=P(2000, 1250), move="rout", state="routed")
    st.put("s-cav-left", at=P(2300, 2500), move="rout", state="routed")
    st.put("s-ele-right", at=P(-1900, 1300), move="rout", state="routed")
    for u in ("p-phalanx", "p-agema", "p-egyptians", "p-merc-right"):
        st.put(u, at=sh(u, 0, 800), move="pursuit", state="ready")
    st.put("p-cav-right", at=P(2300, 1800), move="pursuit", state="ready")

    # ---- Step 10
    st.step("retreat", "Into Raphia and on to Gaza", "After the battle", """
        Antiochus had meant to rally at a camp outside Raphia, but most of his men had already sought refuge in
        the town, so he had to go in with them. From there he marched to Gaza and asked Ptolemy for the usual
        truce to bury the dead, which was granted. Polybius counts almost 10,000 Seleucid infantry, about 300
        horse and 5 elephants dead, with 4,000 men taken prisoner.""")
    for u in ("s-medes-arabs", "s-light-right", "p-ele-left", "p-ele-right", "s-ele-right"):
        st.hide(u)
    for k, u in enumerate(("s-phalanx", "s-argyraspides")):
        st.put(u, at=P(-1500 + 600 * k, 2750), width=380, depth=120, move="retreat", state="routed", conjectural=True)
    st.put("s-king", at=P(-800, 2700), move="retreat", via=[P(-1500, 2100)], conjectural=True)
    st.put("s-cav-right", at=P(-400, 2500), move="retreat", conjectural=True)
    st.hide("s-ele-left"); st.hide("s-cav-left")
    st.side_move("s", "retreat", [P(-900, 3100), P(200, 4300), P(1300, 5600)], "To Gaza", conjectural=True)
    for u in ("p-phalanx", "p-agema", "p-egyptians", "p-merc-right"):
        st.put(u, at=sh(u, 0, 500), move="advance", state="ready")
    st.note(P(-1700, 3150), "Survivors crowd into Raphia", "event", conjectural=True)

    # ---- Step 11
    st.step("aftermath", "Egypt keeps Coele-Syria", "217 BC and after", """
        Polybius puts Ptolemaic losses at 1,500 foot, 700 horse and 16 elephants. The victory secured
        Coele-Syria for Egypt, but only for a time: Antiochus won it back at the Battle of Panium. Polybius
        counted the confidence the native Egyptians gained in the phalanx among the causes of the later
        secession of Upper Egypt under its own pharaohs. A priestly decree issued at Memphis in November 217 gave
        Ptolemy full pharaonic honours in the Greek as well as the Egyptian text.""")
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
        near the small Syrian town of Raphia, modern Rafah. It was one of the largest battles of the Hellenistic
        kingdoms: Polybius gives Ptolemy about 70,000 foot, 5,000 horse and
        73 elephants against 62,000 foot, 6,000 horse and 102 elephants for Antiochus. Each king arrayed his
        phalanxes in the centre with elephants in front of the wings. Antiochus won on his own wing but,
        pursuing too far, was absent when the infantry decided the day.""",
        outcome="Ptolemaic victory: Antiochus lost the field and retreated to Gaza, leaving Coele-Syria with Egypt until he retook it at Panium.",
        uncertainty="""The army totals and losses are Polybius's. The order of battle has 20,000 Egyptians in the
        Ptolemaic phalanx, while Sosibius is said to have enrolled at least 30,000 native Egyptians as
        phalangites; totals of over 100,000 and of over 150,000 soldiers in the battle are also given, and one
        figure puts Ptolemy's army at 55,000 against 68,000 for Antiochus. The exact
        place of the field and of the camps, the split of the elephants between the wings, the order of units
        within each line and the kings' movements during the fight are reconstructions. The Battle of Panium,
        at which Antiochus retook Coele-Syria, is dated 200 BC, though one account of his reign places it in
        198 BC.""",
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
            {"id": "raid", "side": "s", "kind": "group", "label": "Theodotus"},
            {"id": "p-cav-left", "side": "p", "kind": "cavalry", "label": "Cav."},
            {"id": "p-merc-left", "side": "p", "kind": "light_infantry", "label": "Merc."},
            {"id": "p-agema", "side": "p", "kind": "heavy_infantry", "label": "Agema", "strength": "3,000"},
            {"id": "p-phalanx", "side": "p", "kind": "pikemen", "label": "Macedonians", "strength": "25,000"},
            {"id": "p-egyptians", "side": "p", "kind": "pikemen", "label": "Egyptians", "strength": "20,000"},
            {"id": "p-merc-right", "side": "p", "kind": "light_infantry", "label": "Merc."},
            {"id": "p-cav-right", "side": "p", "kind": "cavalry", "label": "Cav."},
            {"id": "p-ele-left", "side": "p", "kind": "elephants", "label": "Eleph."},
            {"id": "p-ele-right", "side": "p", "kind": "elephants", "label": "Eleph."},
            {"id": "p-king", "side": "p", "kind": "commander", "label": "Ptolemy IV"},
            {"id": "s-cav-left", "side": "s", "kind": "cavalry", "label": "Cav."},
            {"id": "s-medes-arabs", "side": "s", "kind": "light_infantry", "label": "Medes, Arabs"},
            {"id": "s-phalanx", "side": "s", "kind": "pikemen", "label": "Phalanx", "strength": "20,000"},
            {"id": "s-argyraspides", "side": "s", "kind": "heavy_infantry", "label": "Argyr.", "strength": "10,000"},
            {"id": "s-light-right", "side": "s", "kind": "light_infantry", "label": "Lt."},
            {"id": "s-cav-right", "side": "s", "kind": "cavalry", "label": "Cav."},
            {"id": "s-ele-right", "side": "s", "kind": "elephants", "label": "Eleph."},
            {"id": "s-ele-left", "side": "s", "kind": "elephants", "label": "Eleph."},
            {"id": "s-king", "side": "s", "kind": "commander", "label": "Antiochus III"},
        ],
        terrain=[
            {"id": "raphia", "kind": "town", "label": "Raphia", "at": list(RAPHIA)},
            {"id": "plain", "kind": "field", "label": "Battlefield", "area": ellipse(P(0, 0), 3000, 1500), "conjectural": True},
        ],
    )
