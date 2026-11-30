"""Battle of the Granicus, May 334 BC — map story builder.

Anchors: the Granicus is the modern Biga River (Wikipedia "Location"). Hammond put the ford between
Gumuscay and Cesmealti and thought the river then ran further east in its valley; OSM has no channel
between the two villages, so the field is laid on the nearest straight reach of the modern main
river (OSM "Kocabas Cayi", which runs through Biga to the sea), just west of Cesmealti and north of
Gumuscay. Q() walks along that line, so both armies stay on their own banks.
Orientation: the reach runs about 019 (downstream NNE). The Macedonians stand on the west bank facing
about 109; the Persians on the east bank facing about 289. Alexander's right wing is upstream (SSW)
and meets the Persian left wing (Memnon, Arsames); Parmenion's left is downstream.
Orders of battle from Arrian via Wikipedia "Macedonian army"/"Persian army". Positions along the bank,
the ridge of the mercenaries and all frontages are reconstructed (conjectural).
"""
import math

from pipeline.map_stories.geo import dest
from pipeline.map_stories.layout import Story

# OSM Kocabas Cayi (modern Biga River main stream), ordered downstream (south to north).
RIVER = [[27.27046, 40.30699], [27.27232, 40.30808], [27.2767, 40.30988], [27.27798, 40.31085], [27.27892, 40.31341], [27.28005, 40.31495], [27.28028, 40.31887], [27.28054, 40.31967], [27.28122, 40.32046], [27.28374, 40.32138], [27.28508, 40.32217], [27.28628, 40.32685], [27.28854, 40.32914], [27.28926, 40.33156], [27.28921, 40.33228], [27.29, 40.33327], [27.29037, 40.33432], [27.28972, 40.33817], [27.2922, 40.3412], [27.29337, 40.34489]]


def _xy(p, o=RIVER[0]):
    return ((p[0] - o[0]) * 111320 * math.cos(math.radians(o[1])), (p[1] - o[1]) * 110574)


_P = [_xy(p) for p in RIVER]
_S = [0.0]
for _a, _b in zip(_P, _P[1:]):
    _S.append(_S[-1] + math.hypot(_b[0] - _a[0], _b[1] - _a[1]))
S0 = 2800  # the anchor, metres down the line from its southern end


def _at(s):
    s = max(0.0, min(_S[-1], s))
    i = next(i for i in range(len(_S) - 1) if _S[i + 1] >= s)
    t = (s - _S[i]) / ((_S[i + 1] - _S[i]) or 1)
    return [RIVER[i][0] + t * (RIVER[i + 1][0] - RIVER[i][0]), RIVER[i][1] + t * (RIVER[i + 1][1] - RIVER[i][1])]


def brg(p, q):
    a, b = _xy(p), _xy(q)
    return round(math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) % 360)


def Q(a, x=0):
    """a metres downstream along the river from the anchor, x metres across toward the Persian (east) bank."""
    s = S0 + a
    b = brg(_at(s - 300), _at(s + 300))
    p = _at(s)
    if s > _S[-1]:
        p = list(dest(p, b, s - _S[-1]))
    return list(dest(p, b + 90, x))


def pos(a, x):
    return Q(a, x)


M = 109  # Macedonian facing
Pf = 289  # Persian facing


def build() -> dict:
    st = Story()

    # Step 1: Persian line
    st.step("persians-on-the-bank", "The Persians hold the east bank", "May 334 BC",
        """After their council at Zeleia the satraps led their army down to the Granicus and drew it up on the far, eastern bank. Their cavalry stood in a long line along the top of the bank, with Memnon and Arsames on the left, Arsites and Spithridates beside them, then the centre, and Median, Rheomithres' and Bactrian horse on the right. The Greek mercenaries under Omares waited well behind on rising ground. Arrian gives them 20,000 cavalry and almost 20,000 infantry, all Greek mercenaries. Hammond accepts his figures; Devine and Nawotka think Diodorus' 10,000 cavalry more plausible.""")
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
        """Coming on past Lampsacus, Colonae and Hermotus with an army that fielded 18,100 men in the battle, Alexander learned from his scouts that the Persians were waiting at the river and formed his army for battle as he came on. Parmenion, according to Arrian, urged him to camp on the west bank and cross unopposed at dawn, since a crossing in the face of the enemy would break up the line. Alexander refused and ordered the attack at once. Scholars suspect that this dialogue between cautious Parmenion and bold Alexander is a literary device.""")
    column = list(dest(Q(-600, -160), 270, 2800))  # coming in from the west (Lampsacus, Colonae)
    st.put("m-column", at=column, facing=M, width=300, depth=300, state="ready", conjectural=True)
    st.put("m-alexander", at=column)
    st.pin("m-alexander", "m-column")
    st.side_move("m", "march", [list(dest(column, 270, 5000)), column], label="From Lampsacus")

    # Step 3: Macedonian deployment
    st.step("macedonian-deployment", "The Macedonian line forms", "Afternoon",
        """Alexander took the right wing himself, with seven squadrons of Companion cavalry, archers and Agrianian javelin-men under Philotas. Next came Amyntas son of Arrhabaeus with the scouts, the Paeonians and Socrates' squadron, then the hypaspists and the six battalions of the Foot Companions. Parmenion commanded the left: the Foot Companion battalions of Philip and Meleager, and the Thracian, allied Greek and Thessalian horse. The Persians, seeing Alexander opposite their left, moved more cavalry across to strengthen it.""")
    st.hide("m-column")
    st.put("m-companions", at=Q(-1700, -160), facing=M, width=700, depth=45)
    st.put("m-agrianians", at=Q(-1700, -120), facing=M, width=700, depth=10, shape="line")
    st.put("m-vanguard", at=Q(-1000, -160), facing=M, width=400, depth=40)
    st.put("m-hypaspists", at=Q(-600, -230), facing=M, width=300, depth=14)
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
    st.step("amyntas-attacks", "Amyntas goes in first", "Afternoon",
        """The first blow came from Amyntas with Socrates' squadron, now led by Ptolemy son of Philip, the Paeonians, the scouts and a body of foot. They entered the stream toward the Persian left and met volleys of javelins from the high bank. Severely outnumbered, and attacking an enemy who held the higher ground at the top of the bank, they were at a disadvantage.""")
    st.put("m-vanguard", at=Q(-1850, 30), facing=M, state="engaged", move="attack")
    st.put("p-left", state="engaged")
    st.put("p-paphlagon", state="engaged")
    st.note(Q(-1700, 40), "Javelins from the bank", "clash")

    # Step 5: repulse
    st.step("amyntas-repulsed", "The vanguard falls back", "Afternoon",
        """Amyntas' men took losses and pulled back toward Alexander. A. M. Devine thinks the failure was a deliberate lure: Persian horse that followed the retreat into the river would break their own formation and expose themselves to the second blow. Peter Green argued in 1974 that the first crossing was a real defeat, after which Alexander crossed elsewhere by night and fought at dawn, and that the setback was later covered up; in the preface to a 2013 reprint he wrote that he no longer found his theory convincing.""")
    st.put("m-vanguard", at=Q(-1550, -300), state="wavering", move="retreat")
    st.put("p-left", at=Q(-1850, 20), move="advance", state="engaged")
    st.put("p-paphlagon", at=Q(-1300, 40), move="advance")

    # Step 6: Alexander's charge
    st.step("alexander-charges", "Alexander leads the Companions", "Afternoon",
        """As Amyntas' men fell back, Alexander attacked with the remaining Companion cavalry of the right wing. Historians read Arrian's description differently: Fuller and Bosworth have him move diagonally downstream toward the Persian centre; Badian has him go more or less straight at the cavalry massed on the Persian left, widening his front in the riverbed to match theirs; Hammond has him edge upstream so that his men crossed in line. In Arrian's account light infantry fought interspersed with the horse.""")
    st.put("m-companions", at=Q(-1800, 0), facing=M, move="charge", state="engaged", width=800)
    st.put("m-agrianians", at=Q(-1800, 30), move="charge", state="engaged", width=800)
    st.put("m-alexander", at=Q(-1850, 20))
    st.put("m-vanguard", at=Q(-1300, -100), state="ready", move="advance")
    st.put("p-memnon", at=Q(-1850, 40))
    st.put("p-hyrcanian", at=Q(-1500, 70), move="advance", state="engaged")

    # Step 7: melee
    st.step("fight-on-the-bank", "The fight on the bank", "Afternoon",
        """On the far bank a hard cavalry melee began around Alexander. The Macedonian lance, the xyston, proved more effective in the melee than the Persian javelin. Alexander broke his lance and was given another by Demaratus of Corinth, then killed Mithridates, Darius' son-in-law, with a thrust to the face. Rhosaces struck his helmet with a sword, but the helmet held and Alexander killed him with a thrust to the chest. As Spithridates was about to strike him from behind, Cleitus the Black cut off his sword arm. By then the other Macedonian cavalry had won a foothold on the bank and joined him.""")
    st.put("m-companions", at=Q(-1800, 120), state="engaged")
    st.put("m-agrianians", at=Q(-1800, 150))
    st.put("m-vanguard", at=Q(-1250, 90), state="engaged", move="attack")
    st.put("p-left", at=Q(-1900, 170), state="wavering")
    st.put("p-hyrcanian", at=Q(-1500, 100), state="engaged")
    st.note(Q(-1800, 40), "Alexander kills Mithridates", "death")
    st.note(Q(-1950, 100), "Cleitus saves the king", "event")

    # Step 8: phalanx crosses, centre
    st.step("centre-breaks", "The centre gives way", "Afternoon",
        """The Macedonian cavalry, with the light infantry among them, forced the Persian horse back, beginning on the Persian left where Alexander was fighting; then the Persian centre broke. In Plutarch's version the Foot Companions crossed while the cavalry fight went on and engaged the Persian infantry, which he places in the front line beside the cavalry.""")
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
    st.step("persian-flight", "The Persian horse flees", "Afternoon",
        """Once the centre broke, the Persian cavalry on both wings fled. Alexander did not pursue far. Many Persian leaders fell: besides Mithridates, Rhosaces and Spithridates, Arrian names Niphates, Petenes, Mithrobuzanes, Arbupales, Pharnaces and Omares. Arsites escaped into Phrygia. The Greek mercenary infantry had mostly not moved.""")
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
    st.step("mercenaries-destroyed", "The mercenaries are surrounded", "Afternoon",
        """Alexander turned on the Greek mercenaries, who had mostly stayed at their first position and were surprised by the turn of events. The Foot Companions attacked them from the front and the cavalry from every other side. They were soon beaten and only a few escaped; Arrian gives 2,000 taken prisoner. In Plutarch's version they fell back to higher ground and asked for terms, which Alexander refused, and they fought hard enough to cause most of the Macedonian losses.""")
    st.put("m-phalanx-r", at=Q(-250, 420), facing=M, move="attack", state="engaged")
    st.put("m-phalanx-l", at=Q(160, 420), facing=M, move="attack", state="engaged")
    st.put("m-hypaspists", at=Q(-600, 420), facing=M, move="attack", state="engaged")
    st.put("m-companions", at=Q(-700, 750), facing=brg(Q(-700, 750), Q(0, 500)), move="flank", state="engaged", width=500)
    st.put("m-thessalians", at=Q(800, 700), facing=brg(Q(800, 700), Q(0, 500)), move="flank", state="engaged", width=450)
    st.put("m-thracians", at=Q(500, 800), facing=brg(Q(500, 800), Q(0, 500)), move="flank", state="engaged")
    st.put("p-mercenaries", state="engaged")
    st.note(Q(0, 520), "Mercenaries cut down", "clash")

    # Step 11: aftermath
    st.step("aftermath", "The road into Asia Minor", "After the battle",
        """Arrian gives the Macedonian dead as 25 Companions in the first attack, 60 other cavalry and 30 infantry, 115 in all; Plutarch gives 34, and Justin 9 infantry and 120 cavalry. Arrian has 1,000 Persian cavalry killed and 2,000 Greek mercenaries captured. A. M. Devine accepts those figures and thinks 2,000 to 3,000 mercenaries may have been killed, which gives a total Persian loss of 5,000 to 6,000; he judges the far larger figures of Plutarch and Diodorus impossible. Dascylium was abandoned to Parmenion and Sardis surrendered to Alexander, who gained about half of Asia Minor.""")
    st.put("p-mercenaries", state="destroyed")
    for u in ("m-hypaspists", "m-phalanx-r", "m-phalanx-l"):
        st.put(u, state="ready")
    for u in ("m-companions", "m-thessalians", "m-thracians"):
        st.put(u, state="ready")

    return st.doc(slug="battle-of-the-granicus", kind="battle",
        entity={"name": "Battle of the Granicus", "wikidata": "Q192938"},
        title="Battle of the Granicus", date_label="May 334 BC", year=-334,
        intro="""In May 334 BC, after crossing the Hellespont in the spring, Alexander the Great met the army of the Persian satraps of Asia Minor at the Granicus, today the Biga River, in north-western Anatolia. The Persians had chosen to hold the east bank with their cavalry in front and Greek mercenary infantry in the rear. Rejecting, in Arrian's account, Parmenion's advice to wait for dawn, Alexander attacked the same afternoon. After a failed first crossing by Amyntas, he led the Companion cavalry against the Persian left, broke the cavalry and then destroyed the mercenaries. The victory opened Asia Minor to him at the cost of very few men.""",
        outcome="Macedonian victory; Persian cavalry broke and the Greek mercenaries were cut down, opening western Asia Minor.",
        uncertainty="""The exact ford is disputed. It was traditionally placed above the confluence of the river that runs through Gümüşçay with the Biga, or further downstream. N. G. L. Hammond places it between Gümüşçay and Çeşmealtı, because the only candidate for the long ridge where the mercenaries stood lies there, and thinks the river may then have run further east in its valley. The stretch of river where the armies stand is itself a reconstruction near Çeşmealtı, not Hammond's exact site. Every frontage, the depth of the lines and the position of the mercenary ridge are reconstructed. Persian numbers vary widely: Arrian gives 20,000 cavalry and almost 20,000 infantry, Diodorus 10,000 cavalry and 100,000 infantry, Justin 600,000 in all; Hammond accepts Arrian's figures, while A. M. Devine suggests 14,000 to 15,000 men. Alexander's approach to the bank, and whether the first crossing was a ruse or a failure, is argued by modern historians. Diodorus has Alexander cross unopposed at dawn the next day; other historians dismiss his account in favour of Arrian's and Plutarch's.""",
        sources=[{"title": "Battle of the Granicus - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Granicus", "kind": "web"}],
        sides=[
            {"id": "m", "name": "Macedon and the League of Corinth", "color": "#b91c1c",
             "polity": {"name": "Macedon", "wikidata": "Q83958"},
             "commanders": [{"name": "Alexander the Great", "wikidata": "Q8409", "role": "King, right wing"},
                            {"name": "Parmenion", "wikidata": "Q296233", "role": "Left wing"}],
             "strength": "c. 18,100 (12,000 heavy foot, 1,000 light foot, 5,100 horse)", "losses": "115 killed (Arrian)"},
            {"id": "p", "name": "Achaemenid satraps", "color": "#1d4ed8",
             "polity": {"name": "Achaemenid Empire", "wikidata": "Q389688"},
             "commanders": [{"name": "Arsites", "wikidata": "Q632801", "role": "Probable overall command"},
                            {"name": "Memnon of Rhodes", "wikidata": "Q319378", "role": "Left wing cavalry"},
                            {"name": "Spithridates", "wikidata": "Q930886", "role": "Hyrcanian cavalry, killed"}],
             "strength": "14,000 to 15,000 (Devine); 20,000 horse and almost 20,000 foot (Arrian)", "losses": "5,000 to 6,000 killed or captured (Devine)"},
        ],
        units=[
            {"id": "m-companions", "side": "m", "kind": "heavy_cavalry", "label": "Companions", "strength": "7 of 8 squadrons (1,800 in all)"},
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
            {"id": "granicus", "kind": "river", "label": "Granicus (Biga River, modern course)", "line": RIVER},
            {"id": "bank", "kind": "ridge", "label": "East bank", "conjectural": True,
             "line": [Q(-2600, 30), Q(-1000, 30), Q(0, 30), Q(1000, 30), Q(2000, 30)]},
            {"id": "merc-ridge", "kind": "ridge", "label": "Ridge of the mercenaries", "conjectural": True,
             "line": [Q(-900, 520), Q(0, 560), Q(900, 520)]},
            {"id": "ford", "kind": "site", "label": "Ford (conjectural)", "at": Q(-1000, 0), "conjectural": True},
            {"id": "gumuscay", "kind": "village", "label": "Gumuscay", "at": [27.2805, 40.28306]},
            {"id": "cesmealti", "kind": "village", "label": "Cesmealti", "at": [27.30966, 40.31522]},
        ])
