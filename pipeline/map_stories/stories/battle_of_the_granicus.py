"""Battle of the Granicus, May 334 BC — map story builder.

Anchors: Granicus = modern Biga Cayi (OSM river geometry from `places`); ANCHOR is a point on that river
between Gumuscay and Cesmealti, the stretch where Hammond put the ford (Wikipedia "Location").
Orientation: along the field the river runs about 036 (downstream NNE). The Macedonians stand on the
west (NW) bank facing 126 (ESE); the Persians on the east (SE) bank facing 306. Alexander's right wing
is upstream (SW) and meets the Persian left wing (Memnon, Arsames); Parmenion's left is downstream.
Orders of battle from Arrian via Wikipedia "Macedonian army"/"Persian army". Positions along the bank,
the ridge of the mercenaries and all frontages are reconstructed (conjectural).
"""
from pipeline.map_stories.geo import dest
from pipeline.map_stories.layout import Story

ANCHOR = (27.2924, 40.2623)
DOWN = 36
ACROSS = 126


def Q(a, x=0):
    """a metres downstream along the river, x metres toward the Persian (east) bank."""
    return list(dest(dest(ANCHOR, DOWN, a), ACROSS, x))


def pos(a, x):
    return Q(a, x)


RIVER = [[27.32751, 40.21397], [27.32936, 40.21491], [27.3302, 40.21607], [27.32901, 40.21845], [27.32796, 40.22407], [27.32592, 40.2278], [27.32365, 40.22944], [27.32464, 40.23228], [27.32647, 40.23669], [27.32612, 40.24167], [27.32272, 40.24393], [27.31957, 40.24723], [27.31397, 40.2473], [27.31253, 40.25053], [27.30944, 40.2521], [27.3037, 40.25272], [27.30025, 40.25588], [27.29236, 40.26226], [27.28852, 40.26733], [27.28788, 40.27085], [27.28893, 40.2731]]

M = 126  # Macedonian facing
Pf = 306  # Persian facing


def build() -> dict:
    st = Story()

    # Step 1: Persian line
    st.step("persians-on-the-bank", "The Persians hold the east bank", "Late May 334 BC",
        """After their council at Zeleia the satraps led their army down to the Granicus and drew it up on the far, eastern bank. Their cavalry stood in a long line along the top of the bank, with Memnon and Arsames on the left, Arsites and Spithridates beside them, then the centre, and Median, Rheomithres' and Bactrian horse on the right. The Greek mercenaries under Omares waited well behind on rising ground. Arrian's figures for the Persians are probably inflated; modern estimates are far lower.""")
    st.put("p-left", at=Q(-1800, 70), facing=Pf, width=600, depth=40, state="ready")
    st.put("p-paphlagon", at=Q(-1300, 70), facing=Pf, width=400, depth=40)
    st.put("p-hyrcanian", at=Q(-900, 70), facing=Pf, width=400, depth=40)
    st.put("p-centre", at=Q(-200, 70), facing=Pf, width=1000, depth=40)
    st.put("p-median", at=Q(450, 70), facing=Pf, width=300, depth=40)
    st.put("p-rheomithres", at=Q(800, 70), facing=Pf, width=400, depth=40)
    st.put("p-bactrian", at=Q(1200, 70), facing=Pf, width=400, depth=40)
    st.put("p-mercenaries", at=Q(0, 500), facing=Pf, width=800, depth=40, conjectural=True)
    st.put("p-memnon", at=Q(-1800, 70))
    st.pin("p-memnon", "p-left")
    st.put("p-spithridates", at=Q(-900, 70))
    st.pin("p-spithridates", "p-hyrcanian")

    # Step 2: Macedonian approach
    st.step("alexander-arrives", "Alexander reaches the river", "Afternoon",
        """Marching from Lampsacus with about 18,000 men, Alexander learned from his scouts that the Persians were waiting at the river and formed his army for battle as he came on. Parmenion, according to Arrian, urged him to camp on the west bank and cross unopposed at dawn, since a crossing in the face of the enemy would break up the line. Alexander refused and ordered the attack at once. Scholars suspect that this dialogue between cautious Parmenion and bold Alexander is a literary device.""")
    st.put("m-column", at=Q(-3200, -1900), facing=M, width=300, depth=300, state="ready", conjectural=True)
    st.put("m-alexander", at=Q(-3200, -1900))
    st.pin("m-alexander", "m-column")
    st.side_move("m", "march", [Q(-5500, -4800), Q(-3200, -1900)], label="From Lampsacus")

    # Step 3: Macedonian deployment
    st.step("macedonian-deployment", "The Macedonian line forms", "Afternoon",
        """Alexander took the right wing himself, with seven squadrons of Companion cavalry, archers and Agrianian javelin-men under Philotas. Next came Amyntas son of Arrhabaeus with the scouts, the Paeonians and Socrates' squadron, then the hypaspists and the six battalions of the Foot Companions. Parmenion commanded the left: Thracian, allied Greek and Thessalian horse. The Persians, seeing Alexander opposite their left, moved more cavalry across to strengthen it.""")
    st.hide("m-column")
    st.put("m-companions", at=Q(-1700, -160), facing=M, width=700, depth=45)
    st.put("m-agrianians", at=Q(-1700, -120), facing=M, width=700, depth=10, shape="line")
    st.put("m-vanguard", at=Q(-1000, -160), facing=M, width=400, depth=40)
    st.put("m-hypaspists", at=Q(-600, -160), facing=M, width=300, depth=14)
    st.put("m-phalanx-r", at=Q(-250, -160), facing=M, width=400, depth=14)
    st.put("m-phalanx-l", at=Q(160, -160), facing=M, width=400, depth=14)
    st.put("m-thracians", at=Q(520, -160), facing=M, width=300, depth=40)
    st.put("m-allied-horse", at=Q(850, -160), facing=M, width=300, depth=40)
    st.put("m-thessalians", at=Q(1250, -160), facing=M, width=450, depth=40)
    st.put("m-alexander", at=Q(-1850, -240), move="advance")
    st.put("m-parmenion", at=Q(500, -280))
    st.put("p-centre", at=Q(-300, 70), width=800, move="march", conjectural=True)
    st.put("p-left", width=700)

    # Step 4: Amyntas
    st.step("amyntas-attacks", "Amyntas goes in first", "Early afternoon",
        """The first blow came from Amyntas with Socrates' squadron, now led by Ptolemy son of Philip, the Paeonians, the scouts and a body of foot. They entered the stream toward the Persian left and met volleys of javelins from the high bank. Outnumbered and fighting uphill against horsemen who stood above them, they could not get ashore.""")
    st.put("m-vanguard", at=Q(-1850, 30), facing=M, state="engaged", move="attack")
    st.put("p-left", state="engaged")
    st.put("p-paphlagon", state="engaged")
    st.note(Q(-1700, 40), "Javelins from the bank", "clash")

    # Step 5: repulse
    st.step("amyntas-repulsed", "The vanguard falls back", "Early afternoon",
        """Amyntas' men took losses and pulled back toward Alexander. Some modern writers, among them Devine, think the failure was a deliberate lure: Persian horse that followed the retreat into the river would break their own formation and expose themselves to the second blow. Peter Green offers a different reading in which the first crossing was a real defeat later covered up, but Arrian's account is the one followed here.""")
    st.put("m-vanguard", at=Q(-1550, -300), state="wavering", move="retreat")
    st.put("p-left", at=Q(-1850, 20), move="advance", state="engaged")
    st.put("p-paphlagon", at=Q(-1300, 40), move="advance")

    # Step 6: Alexander's charge
    st.step("alexander-charges", "Alexander leads the Companions", "Early afternoon",
        """Alexander now led the Companions into the river, calling on them to follow, and struck the Persian left. Scholars disagree about his approach: Fuller and Bosworth have him moving obliquely downstream toward the centre, Badian straight at the massed left, Hammond slanting upstream to keep his line even. All agree that he crossed with the cavalry on a front matching the Persian one, with light infantry interspersed among the horse.""")
    st.put("m-companions", at=Q(-1800, 0), facing=M, move="charge", state="engaged", width=800)
    st.put("m-agrianians", at=Q(-1800, 30), move="charge", state="engaged", width=800)
    st.put("m-alexander", at=Q(-1850, 20))
    st.put("m-vanguard", at=Q(-1300, -100), state="ready", move="advance")
    st.put("p-memnon", at=Q(-1850, 40))
    st.put("p-hyrcanian", at=Q(-1500, 70), move="advance", state="engaged")

    # Step 7: melee
    st.step("fight-on-the-bank", "The fight on the bank", "Mid afternoon",
        """On the far bank a hard cavalry melee began around Alexander. The Macedonian cornel lance outreached the Persian javelin and sword. Alexander broke his spear and took another from Demaratus of Corinth, then killed Mithridates, Darius' son-in-law, with a thrust to the face. Rhosaces cut at his helmet and Spithridates raised a sword behind him, until Cleitus the Black cut off the arm. Meanwhile more Macedonian horse reached the bank.""")
    st.put("m-companions", at=Q(-1800, 120), state="engaged")
    st.put("m-agrianians", at=Q(-1800, 150))
    st.put("m-vanguard", at=Q(-1250, 90), state="engaged", move="attack")
    st.put("p-left", at=Q(-1900, 170), state="wavering")
    st.put("p-hyrcanian", at=Q(-1500, 100), state="engaged")
    st.note(Q(-1800, 40), "Alexander kills Mithridates", "death")
    st.note(Q(-1950, 100), "Cleitus saves the king", "event")

    # Step 8: phalanx crosses, centre
    st.step("centre-breaks", "The centre gives way", "Mid afternoon",
        """With the Persian left pushed back, the rest of the Macedonian line crossed. Hypaspists, the Foot Companions and Parmenion's horse waded the stream and came up the bank against the Persian centre, where Plutarch has the infantry engaging. The Persian cavalry, already unsettled, was pressed from the flank by Alexander's men and broke in the centre.""")
    st.put("m-hypaspists", at=Q(-600, 90), move="advance", state="engaged")
    st.put("m-phalanx-r", at=Q(-250, 90), move="advance", state="engaged")
    st.put("m-phalanx-l", at=Q(160, 90), move="advance", state="engaged")
    st.put("m-thracians", at=Q(520, 90), move="advance", state="engaged")
    st.put("m-allied-horse", at=Q(850, 90), move="advance", state="engaged")
    st.put("m-thessalians", at=Q(1250, 90), move="advance", state="engaged")
    st.put("p-centre", at=Q(-300, 140), state="wavering", width=800)
    st.put("p-median", state="wavering")
    st.put("p-rheomithres", state="wavering")
    st.put("p-bactrian", state="wavering")

    # Step 9: flight
    st.step("persian-flight", "The Persian horse flees", "Late afternoon",
        """Once the centre broke, the horsemen on both wings turned and fled eastward. Alexander did not pursue far. Among the Persian leaders, Spithridates, Niphates, Petenes, Mithrobuzanes, Arbupales and Pharnaces are listed as killed. The cavalry on both wings fled. The way was open to the mercenary infantry, which had not moved.""")
    st.put("p-left", at=Q(-2400, 1100), move="rout", state="routed")
    st.put("p-paphlagon", at=Q(-1900, 1200), move="rout", state="routed")
    st.put("p-hyrcanian", at=Q(-1500, 1100), move="rout", state="routed")
    st.put("p-centre", at=Q(-500, 1250), move="rout", state="routed")
    st.put("p-median", at=Q(500, 1250), move="rout", state="routed")
    st.put("p-rheomithres", at=Q(900, 1250), move="rout", state="routed")
    st.put("p-bactrian", at=Q(1500, 1250), move="rout", state="routed")
    st.put("m-companions", at=Q(-1900, 380), move="pursuit", state="ready")
    st.put("m-agrianians", at=Q(-1900, 330), move="pursuit", state="ready")
    st.put("m-vanguard", at=Q(-1250, 350), move="pursuit", state="ready")
    st.put("m-hypaspists", at=Q(-600, 260), state="ready")
    st.put("m-phalanx-r", at=Q(-250, 260), state="ready")
    st.put("m-phalanx-l", at=Q(160, 260), state="ready")
    st.put("m-thracians", at=Q(520, 260), state="ready")
    st.put("m-allied-horse", at=Q(850, 260), state="ready")
    st.put("m-thessalians", at=Q(1250, 260), state="ready")

    # Step 10: mercenaries
    st.step("mercenaries-destroyed", "The mercenaries are surrounded", "Late afternoon",
        """Alexander turned on the Greek mercenaries, who had stayed where they were, stunned by the sudden collapse. The Foot Companions attacked them from the front while the cavalry rode round and hit them from every side. Arrian says nearly all died, only a few escaping; about two thousand were taken prisoner.""")
    st.put("m-phalanx-r", at=Q(-250, 420), facing=M, move="attack", state="engaged")
    st.put("m-phalanx-l", at=Q(160, 420), facing=M, move="attack", state="engaged")
    st.put("m-hypaspists", at=Q(-600, 420), facing=M, move="attack", state="engaged")
    st.put("m-companions", at=Q(-700, 750), facing=270, move="flank", state="engaged", width=500)
    st.put("m-thessalians", at=Q(800, 700), facing=270, move="flank", state="engaged", width=450)
    st.put("m-thracians", at=Q(500, 800), facing=270, move="flank", state="engaged")
    st.put("p-mercenaries", state="engaged")
    st.note(Q(0, 520), "Mercenaries cut down", "clash")

    # Step 11: aftermath
    st.step("aftermath", "The road into Asia Minor", "Evening",
        """Macedonian losses are given as only 115 dead, 85 of them cavalry. Persian dead are put at five to six thousand, among them about a thousand horsemen and two to three thousand mercenaries. Alexander gained about half of Asia Minor, and the road toward the coast lay open.""")
    st.put("p-mercenaries", state="destroyed")
    for u in ("m-hypaspists", "m-phalanx-r", "m-phalanx-l"):
        st.put(u, state="ready")
    for u in ("m-companions", "m-thessalians", "m-thracians"):
        st.put(u, state="ready")

    return st.doc(slug="battle-of-the-granicus", kind="battle",
        entity={"name": "Battle of the Granicus", "wikidata": "Q192938"},
        title="Battle of the Granicus", date_label="May 334 BC", year=-334,
        intro="""In May 334 BC, a few weeks after crossing the Hellespont, Alexander the Great met the satraps of western Asia Minor at the Granicus, today the Biga River, in north-western Anatolia. The Persians had chosen to hold the east bank with their cavalry in front and Greek mercenary infantry in the rear. Against Parmenion's advice, Alexander attacked the same afternoon. After a failed first crossing by Amyntas, he led the Companion cavalry against the Persian left, broke the cavalry and then destroyed the mercenaries. The victory opened Asia Minor to him at the cost of very few men.""",
        outcome="Decisive Macedonian victory; Persian cavalry broke and the Greek mercenaries were cut down, opening western Asia Minor.",
        uncertainty="""The exact ford is disputed; Hammond's site between Gumuscay and Cesmealti is used. The river may have run differently then. Every frontage, the depth of the lines and the position of the mercenary ridge are reconstructed. Persian numbers vary widely between sources: Arrian says about 20,000 cavalry and as many infantry, Diodorus 10,000 horse, and modern estimates go as low as 14,000 to 15,000 men. Alexander's approach to the bank, and whether the first crossing was a feint, a failure or a later-hidden defeat, is argued by modern historians.""",
        sources=[{"title": "Battle of the Granicus - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Granicus", "kind": "web"}],
        sides=[
            {"id": "m", "name": "Macedon and the League of Corinth", "color": "#b91c1c",
             "polity": {"name": "Macedon", "wikidata": "Q83958"},
             "commanders": [{"name": "Alexander the Great", "wikidata": "Q8409", "role": "King, right wing"},
                            {"name": "Parmenion", "wikidata": "Q296233", "role": "Left wing"}],
             "strength": "c. 18,100 (12,000 heavy foot, 1,000 light foot, 5,100 horse)", "losses": "c. 115"},
            {"id": "p", "name": "Achaemenid satraps", "color": "#1d4ed8",
             "polity": {"name": "Achaemenid Empire", "wikidata": "Q389688"},
             "commanders": [{"name": "Arsites", "wikidata": "Q632801", "role": "Probable overall command"},
                            {"name": "Memnon of Rhodes", "wikidata": "Q319378", "role": "Left wing cavalry"},
                            {"name": "Spithridates", "wikidata": "Q930886", "role": "Hyrcanian cavalry, killed"}],
             "strength": "14,000 to 40,000 (disputed)", "losses": "5,000 to 6,000"},
        ],
        units=[
            {"id": "m-companions", "side": "m", "kind": "heavy_cavalry", "label": "Companions", "strength": "c. 1,600"},
            {"id": "m-agrianians", "side": "m", "kind": "light_infantry", "label": "Agrianians"},
            {"id": "m-vanguard", "side": "m", "kind": "light_cavalry", "label": "Amyntas' horse"},
            {"id": "m-hypaspists", "side": "m", "kind": "heavy_infantry", "label": "Hypaspists", "strength": "c. 3,000"},
            {"id": "m-phalanx-r", "side": "m", "kind": "pikemen", "label": "Phalanx right"},
            {"id": "m-phalanx-l", "side": "m", "kind": "pikemen", "label": "Phalanx left"},
            {"id": "m-thracians", "side": "m", "kind": "light_cavalry", "label": "Thracians"},
            {"id": "m-allied-horse", "side": "m", "kind": "cavalry", "label": "Allied horse", "strength": "c. 600"},
            {"id": "m-thessalians", "side": "m", "kind": "heavy_cavalry", "label": "Thessalians", "strength": "c. 1,800"},
            {"id": "m-alexander", "side": "m", "kind": "commander", "label": "Alexander"},
            {"id": "m-parmenion", "side": "m", "kind": "commander", "label": "Parmenion"},
            {"id": "m-column", "side": "m", "kind": "army", "label": "Macedonian army"},
            {"id": "p-left", "side": "p", "kind": "cavalry", "label": "Memnon, Arsames"},
            {"id": "p-paphlagon", "side": "p", "kind": "cavalry", "label": "Paphlagonians"},
            {"id": "p-hyrcanian", "side": "p", "kind": "cavalry", "label": "Hyrcanians"},
            {"id": "p-centre", "side": "p", "kind": "cavalry", "label": "Persian centre"},
            {"id": "p-median", "side": "p", "kind": "cavalry", "label": "Medes", "strength": "c. 1,000"},
            {"id": "p-rheomithres", "side": "p", "kind": "cavalry", "label": "Rheomithres", "strength": "c. 2,000"},
            {"id": "p-bactrian", "side": "p", "kind": "cavalry", "label": "Bactrians", "strength": "c. 2,000"},
            {"id": "p-mercenaries", "side": "p", "kind": "infantry", "label": "Greek mercenaries", "strength": "c. 4,000 to 20,000"},
            {"id": "p-memnon", "side": "p", "kind": "commander", "label": "Memnon"},
            {"id": "p-spithridates", "side": "p", "kind": "commander", "label": "Spithridates"},
        ],
        terrain=[
            {"id": "granicus", "kind": "river", "label": "Granicus (Biga Cayi)", "line": RIVER},
            {"id": "bank", "kind": "ridge", "label": "East bank", "conjectural": True,
             "line": [Q(-2600, 30), Q(-1000, 30), Q(0, 30), Q(1000, 30), Q(2000, 30)]},
            {"id": "merc-ridge", "kind": "ridge", "label": "Ridge of the mercenaries", "conjectural": True,
             "line": [Q(-900, 520), Q(0, 560), Q(900, 520)]},
            {"id": "ford", "kind": "site", "label": "Likely ford (Hammond)", "at": Q(-1000, 0), "conjectural": True},
            {"id": "gumuscay", "kind": "village", "label": "Gumuscay", "at": [27.2805, 40.28306]},
        ])
