"""Battle of the Hydaspes, May 326 BC — map story builder.

Anchors: the river line is the modern Jhelum from OSM (places, 'River Jhelum'); the ancient course is not
fixed, so camps, the crossing island and the battlefield are reconstructed (conjectural). Alexander's camp
stands on the west/north-west bank near modern Jhelum, Porus faces it from the east/south-east bank.
Alexander crosses ~27 km upstream (N, on the braided reach) and marches down the east bank round the bend
at 32.97-32.99 N (waypoints E1/E2), so he arrives from the north-east facing
south-west (bearing 225); Porus turns to face north-east (bearing 45). Porus's left is therefore the
north-west (river) end, where Alexander's Companions strike; the Dahae and Coenus work on the south-east end.

SUPPORT:
camps: Battle of the Hydaspes > Pre-battle manoeuvres; Battle of the Hydaspes > Background
feints: Battle of the Hydaspes > Pre-battle manoeuvres
night-march: Battle of the Hydaspes > Pre-battle manoeuvres
landing: Battle of the Hydaspes > Pre-battle manoeuvres
young-porus: Battle of the Hydaspes > Pre-battle manoeuvres
porus-turns: Battle of the Hydaspes > Pre-battle manoeuvres
deployment: Battle of the Hydaspes > Battle
wings: Battle of the Hydaspes > Battle
cavalry-routed: Battle of the Hydaspes > Battle
elephants: Battle of the Hydaspes > Battle
collapse: Battle of the Hydaspes > Battle
surrender: Battle of the Hydaspes > Battle; Battle of the Hydaspes > Aftermath and legacy; Battle of the Hydaspes > lead
"""
from pipeline.map_stories.geo import dest, ellipse, offset
from pipeline.map_stories.layout import Story, behind, facing_off, local_frame

CR = (73.6767, 32.86395)      # river point opposite the two camps (conjectural camp site)
RP = (73.7396, 32.9154)       # river point beside the battlefield
X = (73.758, 33.045)          # crossing island between the two channels, ~27 km upstream of CR along the river (conjectural)
B = offset(RP, 1800, -1400)   # battlefield centre, east bank (conjectural)
P = local_frame(B)

CAMPA = offset(CR, -900, 700)
CAMPP = offset(CR, 900, -700)
XW = offset(X, -1600, 300)    # west of the western channel
LAND = offset(X, 1800, -300)  # east of the eastern channel
E1 = (73.800, 32.955)         # east-bank waypoints round the bend at 32.97-32.99 N
E2 = (73.803, 32.990)
WIDE = {"center": [73.73, 32.953], "zoom": 10.7}  # camp-to-crossing steps span ~21 km north-south

RIVER = [
         [73.62308, 32.82533], [73.6767, 32.86395], [73.69136, 32.89054], [73.73963, 32.91538], [73.7477, 32.94267],
         [73.7533, 32.94828], [73.76837, 32.95], [73.78004, 32.95647], [73.78153, 32.97322], [73.79105, 32.98257],
         [73.791, 32.98975], [73.78562, 32.99499], [73.77703, 33.02655], [73.7595, 33.06128], [73.73716, 33.07379]]
RIVER_W = [  # western channel of the braided reach (OSM)
         [73.78153, 32.97322], [73.77698, 32.98139], [73.76166, 32.98954], [73.76241, 33.0162], [73.75458, 33.02189],
         [73.74573, 33.03747], [73.74924, 33.05114], [73.73371, 33.06704], [73.72112, 33.07034]]


def d(brg, m, base=B):
    return dest(base, brg, m)


def build() -> dict:
    st = Story()

    # 1 -------------------------------------------------------------
    st.step("camps", "Two armies on the river", "Spring 326 BC", """
        Alexander has reached the Hydaspes with his army and pitched camp on the near bank. Porus, the Paurava king,
        has drawn up on the far bank to stop any crossing. The river is deep and fast, swollen by the monsoon, and Alexander
        knows that forcing a crossing under the eyes of the Indians would probably destroy the attacking force. He looks
        for another way over. Alexander is helped by Taxiles, the ruler of Taxila, who had allied with him against his
        neighbour Porus.""")
    st.put("m-main", at=CAMPA, facing=135, label="Macedonian army")
    st.put("p-main", at=CAMPP, facing=315, label="Porus's army")

    # 2 -------------------------------------------------------------
    st.step("feints", "Feints along the bank", "Nights of waiting", """
        Each night Alexander moves his mounted troops up and down the river, and Porus shadows them on the far bank.
        Craterus makes repeated feints at crossing, and a look-alike of the king is said to hold court in a mock royal
        tent. On every visit to the upstream crossing place Alexander makes a detour inland to hide it. Alexander
        chooses a strong column of 6,000 foot and 5,000 horse, according to Arrian, though it was probably larger.
        Craterus is left at the camp with most of the army, and Meleager, Attalus and Gorgias are to cross elsewhere.""")
    st.put("m-main", label="Craterus's force")
    st.put("m-feint", at=offset(CAMPA, -300, 250), facing=45, width=240, depth=30, label="Mounted troops on the bank")
    st.put("m-feint", at=offset(RP, -800, 600), move="march", facing=45)
    st.put("p-main", at=offset(RP, 900, -700), move="march", facing=315)
    st.put("m-strike-horse", at=offset(CAMPA, -350, 450), facing=45, width=260, depth=30, label="Strike force: horse",
           conjectural=True)
    st.put("m-strike-foot", at=offset(CAMPA, -650, 250), facing=45, width=300, depth=30, label="Strike force: foot",
           conjectural=True)
    st.put("m-others", at=offset(RP, -900, 700), facing=45, width=150, depth=20, label="Meleager, Attalus, Gorgias",
           conjectural=True)
    st.pin("a-alexander", "m-strike-horse")

    # 3 -------------------------------------------------------------
    st.step("night-march", "Alexander slips away upstream", "The night of the crossing", camera=WIDE, narrative="""
        Porus has decided that the manoeuvres are a bluff and relaxed. Alexander quietly leads his column upstream. A storm
        breaks that night and drowns the sounds of the crossing. The river is crossed with skin floats filled with hay and
        with vessels cut into pieces, the smaller ones in half and the thirty-oared galleys into three.""")
    st.put("m-feint", state="hidden")
    st.put("p-main", at=CAMPP, move="march", facing=315)
    inland = offset(CAMPA, -1500, 1500)
    st.put("m-strike-horse", at=XW, move="march", via=[inland, offset(XW, -700, -600)], facing=90, conjectural=True)
    st.put("m-strike-foot", at=offset(XW, -300, -450), move="march", via=[inland], facing=90, conjectural=True)
    st.note(offset(XW, -900, -1200), "Storm covers the noise", "event", conjectural=True)

    # 4 -------------------------------------------------------------
    st.step("landing", "The crossing and the island", "Night of the crossing", camera=WIDE, narrative="""
        The upstream crossing lay where a wooded, uninhabited island split the river. Alexander first landed on the island
        by mistake, then found a way across to the far bank while his troops waded over. The crossing
        itself was made in secrecy, so that Porus would not learn of it before the troops were over.""")
    st.put("m-strike-horse", at=LAND, move="landing", via=[offset(X, 0, 0)], facing=180, state="ready", conjectural=True)
    st.put("m-strike-foot", at=offset(LAND, 200, 350), move="landing", via=[offset(X, 100, 100)], facing=180,
           conjectural=True)
    st.put("p-young", at=offset(CAMPP, 0, 0), facing=45, width=300, depth=40, label="Young Porus: horse, chariots",
           conjectural=True)

    # 5 -------------------------------------------------------------
    st.step("young-porus", "Young Porus is swept aside", "Soon after the landing", camera=WIDE, narrative="""
        Porus saw what Alexander was doing and sent his son, also called Porus, with a small force of cavalry and chariots to
        throw the crossing back. Alexander advanced with all his horsemen and foot archers, leaving the phalanx to follow.
        His horse archers showered the Indians with arrows, his heavy cavalry charged without forming line, and the chariots
        stuck in the mud of the river shore. The young Porus's force was routed, and he died.""")
    st.put("p-young", at=offset(LAND, 400, -1600), move="attack", via=[B, E1, E2], facing=10, state="engaged",
           conjectural=True)
    st.put("m-strike-horse", at=offset(LAND, 300, -1000), move="attack", facing=190, state="engaged", conjectural=True)
    st.put("m-strike-foot", at=offset(LAND, -200, 450), facing=180)
    st.note(offset(LAND, 700, -1300), "Chariots stuck in mud", "event", conjectural=True)

    # 6 -------------------------------------------------------------
    st.step("porus-turns", "Porus turns to meet him", "After the landing", camera=WIDE, narrative="""
        When the news reaches the elder Porus, he understands that Alexander is already across. He hurries to face him with
        the best part of his army and leaves a small detachment behind to harass Craterus should he try to cross. The two
        forces now move toward each other. Alexander's phalanx comes up behind his cavalry.""")
    st.put("p-young", state="routed", move="rout", at=offset(LAND, 1500, -3000))
    st.put("p-main", at=d(45, 200, B), move="march", facing=45, label="Porus's main army", conjectural=True)
    st.put("p-detach", at=offset(CAMPP, 600, -500), facing=315, width=140, depth=20, label="Detachment at the river",
           conjectural=True, frame=False)
    st.put("m-others", frame=False)
    st.put("m-strike-horse", at=d(45, 2300), move="advance", via=[E2, E1], facing=225, state="ready", conjectural=True)
    st.put("m-strike-foot", at=d(45, 2700), move="advance", via=[E2, E1], facing=225, conjectural=True)

    # 7 -------------------------------------------------------------
    st.step("deployment", "The armies deploy", "Battle day", """
        Porus draws up cavalry on both flanks, with chariots in front, and an infantry centre fronted by elephants posted at
        intervals to keep the Macedonian horse away. He himself rides the tallest elephant, without a howdah, in mail
        armour. Alexander sees that the strength lies in the centre. He decides to strike the wings with his cavalry first
        and to hold the phalanx back until the Indian horse is beaten. The Macedonian heavy infantry is outnumbered five to one by
        the Indian infantry, but the Indians, lacking armour and outreached by the long sarissas, are at a disadvantage
        in close combat.""")
    for u in ("p-main", "p-young", "m-strike-horse", "m-strike-foot"):
        st.put(u, state="hidden")
    for u in ("m-main", "m-others", "p-detach"):
        st.put(u, frame=False)
    AC = d(45, 900)
    st.put("p-left-cav", at=d(315, 850), facing=45, width=600, depth=50, label="Indian left: cavalry", conjectural=True)
    st.put("p-right-cav", at=d(135, 850), facing=45, width=600, depth=50, label="Indian right: cavalry", conjectural=True)
    st.put("p-infantry", at=B, facing=45, width=1000, depth=70, label="Indian infantry", conjectural=True)
    st.put("p-elephants", at=d(45, 70), facing=45, width=1000, depth=30, label="War elephants", conjectural=True)
    st.put("p-chariots", at=d(45, 70, d(315, 850)), facing=45, width=500, depth=25, label="Chariots", conjectural=True)
    st.put("p-chariots-r", at=d(45, 70, d(135, 850)), facing=45, width=500, depth=25, label="Chariots", conjectural=True)
    st.put("m-dahae", at=d(135, 500, AC), facing=225, width=260, depth=30, label="Dahae horse archers", conjectural=True)
    st.put("m-coenus", at=d(135, 950, AC), facing=225, width=300, depth=35, label="Coenus's horse", conjectural=True)
    st.put("m-companions", at=d(315, 600, AC), facing=225, width=350, depth=40, label="Companions with Alexander",
           conjectural=True)
    st.put("m-light", at=AC, facing=225, width=350, depth=15, label="Archers and javelin men", conjectural=True)
    st.put("m-phalanx", at=d(45, 500, AC), facing=225, width=700, depth=40, label="Phalanx", conjectural=True)
    st.pin("a-alexander", "m-companions")
    st.put("p-porus", at=d(45, 70), facing=45, label="Porus on elephant")
    st.pin("p-porus", "p-elephants")

    # 8 -------------------------------------------------------------
    st.step("wings", "Cavalry strikes the wings", "Opening of the battle", """
        Alexander opens by sending the Dahae horse archers against the Indian right-wing cavalry, while he leads the Companions
        against the Indian left, which is outnumbered. The rest of the Indian horse gallops across from the right to help
        its hard-pressed comrades, but Coenus's squadrons follow them and strike from behind. The Indian cavalry tries to
        form a double front to meet both attacks, and the confused manoeuvre throws it into disorder.""")
    st.put("m-companions", facing_off(st.pl("p-chariots"), depth=40, gap=6, width=350), move="attack", state="engaged")
    st.put("p-left-cav", state="engaged")
    st.put("m-dahae", facing_off(st.pl("p-right-cav"), depth=30, gap=60, width=260), move="attack")
    st.put("p-right-cav", at=d(225, 120, d(315, 850)), move="march", via=[d(225, 350)], state="engaged", conjectural=True)
    st.put("m-coenus", at=d(225, 230, d(315, 850)), facing=45, width=300, depth=35, move="flank",
           via=[d(135, 1500), d(225, 500)], state="engaged", conjectural=True)
    st.note(d(315, 1250), "Companions attack the left", "clash", conjectural=True)

    # 9 -------------------------------------------------------------
    st.step("cavalry-routed", "The Indian horse breaks", "Early in the fighting", """
        Caught between Alexander's squadrons in front and Coenus behind, the Indian cavalry is routed. The horsemen flee for
        shelter to the line of elephants. The Macedonian phalanx, held back until now, begins to move forward
        against the Indian centre, where Porus's line is strongest.""")
    st.put("p-left-cav", at=d(225, 90, d(315, 430)), move="rout", state="routed")
    st.put("p-right-cav", at=d(225, 170, d(315, 600)), move="rout", state="routed")
    st.put("m-companions", state="ready")
    st.put("m-coenus", state="ready")
    st.put("m-dahae", state="ready")
    st.put("m-phalanx", at=d(45, 250, AC), move="advance", facing=225, conjectural=True)

    # 10 ------------------------------------------------------------
    st.step("elephants", "The elephants meet the phalanx", "Middle of the battle", """
        The elephants advance against the Macedonian cavalry, and the phalanx moves up to confront them. They inflict heavy losses, impaling men
        on their tusks, throwing them up and trampling the dense ranks. The Macedonians resist: light troops throw javelins at
        the mahouts and the animals' eyes, and heavy infantry try to hamstring the elephants with two-sided axes and kopis.
        Meanwhile, the Indian horsemen make another attempt, and Alexander's squadrons, massed together, drive them back.""")
    st.put("p-elephants", at=d(45, 300), move="attack", state="engaged")
    st.put("p-chariots", state="hidden")
    st.put("p-chariots-r", state="hidden")
    st.put("m-light", facing_off(st.pl("p-elephants"), depth=15, gap=4, width=500), move="attack", state="engaged")
    st.put("m-phalanx", behind(st.pl("m-light"), 4, width=800, depth=40), move="advance", state="engaged")
    st.put("p-left-cav", at=d(315, 850), move="attack", state="engaged", conjectural=True)
    st.put("m-companions", facing_off(st.pl("p-left-cav"), depth=40, gap=6, width=350), state="engaged", move="attack")
    st.put("m-coenus", at=d(315, 1250), move="march", facing=45, state="ready", conjectural=True)

    # 11 ------------------------------------------------------------
    st.step("collapse", "Hammer and anvil", "Late in the battle", """
        The elephants are finally driven back. Many of their drivers have been struck down by Macedonian missiles before they could
        despatch their panicked mounts with poisoned rods, and the maddened animals trample many of Porus's own infantry and
        cavalry. The Macedonian infantry locks shields and advances on the confused mass, while their cavalry charge it from
        behind. The whole Indian army collapses. Craterus's force, which has by now crossed the river, arrives in time to pursue.""")
    st.put("p-elephants", at=d(225, 100), move="retreat", state="wavering")
    st.put("p-infantry", state="wavering")
    st.put("m-phalanx", at=d(45, 40), move="advance", facing=225, state="engaged")
    st.put("m-light", at=d(45, 10), facing=225, state="engaged")
    st.put("m-companions", at=d(225, 420), move="charge", via=[d(315, 1200)], facing=45, state="engaged")
    st.put("m-coenus", at=d(225, 300, d(135, 400)), move="charge", via=[d(225, 500, d(315, 1100))], facing=45,
           state="engaged")
    st.put("p-left-cav", state="routed")
    st.put("m-main", at=d(225, 2000), move="march", via=[CR], facing=45,
           label="Craterus's force arrives", conjectural=True, frame=True)

    # 12 ------------------------------------------------------------
    st.step("surrender", "Porus yields", "After the rout", """
        As the Indian army is routed, Alexander, who is said to have watched Porus's courage with growing admiration,
        wants to save so able a king.
        He sends Taxiles to call on him to surrender. Porus hurls a spear at Taxiles, who flees on his horse. Others are sent
        in vain until Meroes, a friend of Porus, persuades him to listen to Alexander's message. Thirsty and exhausted, Porus dismounts, drinks, and is brought
        to Alexander, who rides out to meet him. Alexander kept him as ruler of his territory.""")
    for u in ("p-elephants", "p-infantry", "p-left-cav", "p-right-cav"):
        st.put(u, state="routed")
    st.put("m-main", at=d(225, 900), move="pursuit", facing=45, state="engaged")
    st.pin("p-porus", "p-elephants")
    st.put("p-porus", at=d(225, 200), facing=225)
    st.put("a-alexander", at=d(225, 100, d(315, 200)), facing=135)
    st.note(d(225, 330), "Porus's surrender", "event", conjectural=True)

    return st.doc(
        slug="battle-of-the-hydaspes", kind="battle", schema=3,
        entity={"name": "Battle of the Hydaspes", "wikidata": "Q213074"},
        title="Battle of the Hydaspes", date_label="May 326 BC", year=-326,
        intro="""In May 326 BC Alexander the Great met the Paurava king Porus beside the Hydaspes, now the Jhelum, in the
        Punjab of today's Pakistan. Porus had drawn up on the far bank to stop a crossing. Alexander kept him on the move with
        night marches and feints, then slipped a strong column over the monsoon-swollen river upstream, in a storm, and fell on the
        flank of the Indian army. Elephants hurt the Macedonian infantry badly, but the Indian cavalry was beaten first and the
        beasts, driven back, broke their own ranks. Porus was captured, and Alexander restored him as ruler of his lands.""",
        outcome="Macedonian victory. Porus was captured and made Alexander's satrap, effectively reinstated as ruler, and most of the Punjab, from the Hydaspes to the Hyphasis, passed under Macedonian rule.",
        uncertainty="""The path of the Jhelum has shifted since antiquity, so the camps, the crossing island, the field and
        the troop positions are reconstructed on the modern river; the crossing lay about 27 km (17 miles) upstream of
        Alexander's camp. Alexander founded Nikaia at the site of his victory and Boukephala either on the opposite bank or,
        in another account, on the battleground; their sites were disputed even in antiquity (Getzel Cohen). Some
        historians put Boukephala at Jhelum, across the river from which the field is reconstructed; the prevailing view,
        from Aurel Stein in 1932, puts it under Jalalpur Sharif. The mahouts were struck down by missiles, or in another
        account killed with sarissas. Michael Witzel conjectures that Porus was a king of the Pūrus, a Vedic tribe; Ishwari
        Prasad and a few other scholars argue that he was a Shurasena. Arrian puts Alexander's crossing column at 6,000
        foot and 5,000 horse, though it was probably larger; by another estimate 40,000 infantry and 5,000 cavalry crossed
        in time to engage. Macedonian losses are 80 foot, ten horse archers, twenty Companions and 200 other horsemen in
        Arrian, while J.F.C. Fuller thought Diodorus's figure of about 1,000 killed more likely. Indian losses are 23,000 in
        Arrian, which may include prisoners, and 12,000 killed and over 9,000 captured in Diodorus.""",
        sources=[{"title": "Battle of the Hydaspes — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Hydaspes", "kind": "web"},
                 {"title": "Porus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Porus", "kind": "web"},
                 {"title": "Boukephala and Nikaia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Boukephala_and_Nikaia", "kind": "web"}],
        sides=[
            {"id": "m", "name": "Macedonian Empire", "color": "#b91c1c",
             "polity": {"name": "Macedonian Empire", "wikidata": "Q13405524"},
             "commanders": [{"name": "Alexander the Great", "wikidata": "Q8409", "role": "king and commander"},
                            {"name": "Craterus", "wikidata": "Q297390", "role": "left at the camp with most of the army"},
                            {"name": "Coenus", "wikidata": "Q561955", "role": "cavalry commander"},
                            {"name": "Taxiles", "wikidata": "Q724136", "role": "Indian ally of Alexander"}],
             "strength": "c. 45,000-47,000 by estimates; 6,000 foot and 5,000 horse in the crossing column (Arrian)",
             "losses": "80 foot, 10 horse archers, 20 Companions, 200 other horsemen (Arrian); about 1,000 (Diodorus)"},
            {"id": "p", "name": "Pauravas", "color": "#1d4ed8",
             "polity": {"name": "Pauravas", "wikidata": "Q3110559"},
             "commanders": [{"name": "Porus", "wikidata": "Q28935", "role": "king"}],
             "strength": "estimates range from 22,000 to 54,000 men",
             "losses": "23,000 (Arrian, perhaps including prisoners); 12,000 killed and over 9,000 captured (Diodorus); two sons of Porus and his ally Spitakes killed"},
        ],
        units=[
            {"id": "m-main", "side": "m", "kind": "army", "label": "Macedonian army"},
            {"id": "m-feint", "side": "m", "kind": "cavalry", "label": "Mounted troops on the bank"},
            {"id": "m-strike-horse", "side": "m", "kind": "cavalry", "label": "Strike force: horse", "strength": "5,000 horse (Arrian)"},
            {"id": "m-strike-foot", "side": "m", "kind": "infantry", "label": "Strike force: foot", "strength": "6,000 foot (Arrian)"},
            {"id": "m-others", "side": "m", "kind": "group", "label": "Meleager, Attalus, Gorgias"},
            {"id": "a-alexander", "side": "m", "kind": "commander", "label": "Alexander"},
            {"id": "m-dahae", "side": "m", "kind": "horse_archers", "label": "Dahae horse archers"},
            {"id": "m-coenus", "side": "m", "kind": "cavalry", "label": "Coenus's horse"},
            {"id": "m-companions", "side": "m", "kind": "heavy_cavalry", "label": "Companions with Alexander"},
            {"id": "m-light", "side": "m", "kind": "light_infantry", "label": "Archers and javelin men"},
            {"id": "m-phalanx", "side": "m", "kind": "pikemen", "label": "Phalanx"},
            {"id": "p-main", "side": "p", "kind": "army", "label": "Porus's army"},
            {"id": "p-young", "side": "p", "kind": "cavalry", "label": "Young Porus: horse, chariots"},
            {"id": "p-detach", "side": "p", "kind": "group", "label": "Detachment at the river"},
            {"id": "p-left-cav", "side": "p", "kind": "cavalry", "label": "Indian left: cavalry"},
            {"id": "p-right-cav", "side": "p", "kind": "cavalry", "label": "Indian right: cavalry"},
            {"id": "p-infantry", "side": "p", "kind": "infantry", "label": "Indian infantry"},
            {"id": "p-elephants", "side": "p", "kind": "elephants", "label": "War elephants"},
            {"id": "p-chariots", "side": "p", "kind": "chariots", "label": "Chariots"},
            {"id": "p-chariots-r", "side": "p", "kind": "chariots", "label": "Chariots"},
            {"id": "p-porus", "side": "p", "kind": "commander", "label": "Porus on elephant"},
        ],
        terrain=[
            {"id": "river", "kind": "river", "label": "Hydaspes (Jhelum)", "line": RIVER},
            {"id": "river-w", "kind": "river", "label": "Hydaspes (Jhelum)", "line": RIVER_W},
            {"id": "island", "kind": "woods", "label": "Wooded island", "area": ellipse(X, 170, 450, rotate=20),
             "conjectural": True},
            {"id": "mud", "kind": "marsh", "label": "Muddy shore", "area": ellipse(offset(LAND, -100, -1500), 500, 250, rotate=70),
             "conjectural": True},
            {"id": "camp-a", "kind": "camp", "label": "Alexander's camp", "area": ellipse(CAMPA, 350, 250),
             "conjectural": True},
            {"id": "camp-p", "kind": "camp", "label": "Porus's camp", "area": ellipse(CAMPP, 350, 250),
             "conjectural": True},
            {"id": "jhelum", "kind": "label", "label": "Site of modern Jhelum", "at": [73.72586, 32.92922]},
        ],
    )
