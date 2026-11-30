"""Battle of Megiddo, 21st day of month 1 of Shemu, year 23 of Thutmose III (traditionally 16 April 1457 BC).

Anchors: Tel Megiddo (OSM archaeological site, 35.18419,32.58543); Nahal Iron stream (the Wadi Ara / Aruna
route, OSM); Nahal Kishon (OSM); Taanach and Yokneam villages (OSM). Sources: Wikipedia, drawing on Tjaneni's
Karnak Annals.
Orientation: the Egyptians came out of the Aruna ravine from the south-west and formed up facing north-east,
the left (southern) wing towards Taanach, the right (northern) wing north-west of the city; the Canaanite
coalition stood between them and the walls of Megiddo, facing south-west. Exact line positions are
reconstructed (conjectural); the Annals place only the wings relative to Taanach and the Qina brook.
"""
from pipeline.map_stories.geo import arc, ellipse, offset
from pipeline.map_stories.layout import Story, local_frame, ent

ANCHOR = (35.18419, 32.58543)
P = local_frame(ANCHOR)

NAHAL_IRON = [[35.14774, 32.53283], [35.13901, 32.52531], [35.13353, 32.52305], [35.12927, 32.52189], [35.1277, 32.51918],
              [35.12282, 32.51732], [35.1216, 32.5145], [35.11744, 32.51148], [35.11358, 32.50967], [35.10676, 32.50688],
              [35.10286, 32.5051], [35.09573, 32.50521], [35.08945, 32.50451], [35.0842, 32.50185]]
NAHAL_KISHON = [[35.28972, 32.48366], [35.28068, 32.49986], [35.27883, 32.52696], [35.26178, 32.5359], [35.25512, 32.54803],
                [35.25876, 32.55978], [35.26101, 32.57493], [35.25796, 32.58711], [35.24281, 32.60159], [35.23543, 32.61089],
                [35.2265, 32.62663], [35.21227, 32.63486], [35.19425, 32.63805], [35.17596, 32.64118], [35.1631, 32.6467],
                [35.14571, 32.66262], [35.11879, 32.68291], [35.10413, 32.70197]]
ARUNA_EXIT = P(-1900, -2700)  # northern exit of Wadi Ara, guarded by Megiddo; near Lajjun (Q3775368, P(-601, -1184))
TAANACH = P(3460, -7270)  # Ti'inik / Tel Ta'anach (Q7799960)
YOKNEAM = P(-7100, 8700)  # Tel Yokneam (Q4026101)
YEHEM = P(-11420, -15200)  # Khirbet Yemmeh lies south of Jatt (Q2911762, P(-13890, -17120)), c. 23 km out; drawn 19 km out on that bearing to stay inside the battle-map spread
WALL = P(0, 0)


def build() -> dict:
    st = Story()
    # 1. Council at Yehem
    st.step("yehem", "Three roads from Yehem", "Spring, year 23",
            """The army has marched north from Gaza and halted at Yehem below the Carmel hills. Scouts report three ways to Megiddo: a northern road by Yokneam, a southern road by Taanach, and the short road through the narrow Aruna ravine, which Thutmose said was only wide enough for single file. The generals urge a safe road. Thutmose reportedly reasons that the enemy expects exactly that, and chooses Aruna. The rebel coalition, gathered in and around Megiddo, has posted detachments on the two longer roads.""")
    st.put("egypt-army", at=YEHEM, facing=45, width=300, depth=300, frame=True, conjectural=True)
    st.put("pharaoh", at=P(-11320, -15100), facing=45, frame=True, conjectural=True)
    st.put("canaan-main", at=P(-900, -500), facing=225, width=1400, depth=120, conjectural=True)
    st.put("det-yokneam", at=YOKNEAM, facing=180, width=300, depth=100, conjectural=True, frame=False)
    st.put("det-taanach", at=TAANACH, facing=270, width=300, depth=100, conjectural=True)
    st.put("kadesh-king", at=P(-400, -200), conjectural=True)
    # 2. Aruna
    st.step("aruna", "Through the Aruna ravine", "Before the battle",
            """Thutmose leads in person. His light infantry and mounted bowmen go first to clear any rebel pickets, and the main force of chariots follows. The column is strung out along the narrow ravine, and an enemy waiting at its end could have cut it down piecemeal. But the king of Kadesh has virtually ignored this route and left large infantry detachments guarding the other two roads.""")
    st.put("egypt-army", at=P(-7000, -8000), facing=45, width=120, depth=3500, shape="column", move="march",
           via=[P(-9500, -9700)], frame=True, conjectural=False)
    st.put("pharaoh", at=P(-8500, -9000), facing=45, move="march", frame=True, conjectural=False)
    st.put("det-taanach", frame=False)
    st.note(P(-5500, -6700), "Aruna ravine", "label", conjectural=True)
    # 3. Emerging
    st.step("emerge", "Egypt reaches the plain", "Evening before battle",
            """Thutmose leads a quick assault, scatters the rebels and enters the valley unopposed, and the army emerges on the plain below Megiddo. It has cut between the rear of the Canaanite forces and the city, and the main rebel forces are far away to the north-west and south-east. At the end of the day Thutmose sets up camp.""")
    st.put("egypt-army", at=P(-1600, -2400), facing=40, width=1500, depth=400, shape="block", move="march", state="ready",
           via=[P(-3400, -5800), P(-3000, -4300)])
    st.put("pharaoh", at=P(-1400, -2200), move="march", via=[P(-3400, -5800), P(-2800, -4100)])
    st.put("canaan-main", at=P(-600, -300), facing=215)
    st.put("det-yokneam", state="ready")
    # 4. Deployment
    st.step("deploy", "The crescent forms at night", "Night",
            """During the night Thutmose arrays his forces close to the enemy in a concave line of three wings, with the king in the centre. The rebels stand on high ground next to the fortress.""")
    st.put("egypt-army", state="hidden")
    st.put("egypt-left", at=P(1900, -1400), facing=320, width=1000, depth=60, conjectural=True)
    st.put("egypt-centre", at=P(-300, -1700), facing=15, width=1100, depth=60, conjectural=True)
    st.put("egypt-right", at=P(-2300, -800), facing=60, width=1000, depth=60, conjectural=True)
    st.put("egypt-chariots-l", at=P(2500, -900), facing=315, width=500, depth=40, conjectural=True)
    st.put("egypt-chariots-c", at=P(-300, -2000), facing=15, width=500, depth=40, conjectural=True)
    st.put("pharaoh", at=P(-300, -1850), facing=15, conjectural=True, move="march")
    st.put("canaan-left", at=P(1400, -150), facing=215, width=900, depth=50, conjectural=True)
    st.put("canaan-centre", at=P(-150, -300), facing=200, width=700, depth=50, conjectural=True)
    st.put("canaan-right", at=P(-1300, -300), facing=215, width=700, depth=50, conjectural=True)
    st.put("canaan-chariots", at=P(-100, 250), facing=200, width=600, depth=40, conjectural=True)
    st.put("canaan-main", state="hidden")
    st.put("kadesh-king", at=P(-100, 100), conjectural=True)
    # 5. Charge
    st.step("charge", "The pharaoh attacks", "Next morning",
            """The next morning the Egyptians attack, with the pharaoh leading from the centre. The concave front threatens both rebel flanks at once. Whether the surprised king of Kadesh has managed to prepare fully for battle cannot be established. Position and numbers, the greater manoeuvrability of the Egyptian left wing and an early, bold attack together break the enemy's will.""")
    st.put("egypt-chariots-c", at=P(-250, -950), move="charge", state="engaged", facing=10)
    st.put("egypt-centre", at=P(-250, -700), move="advance", state="engaged")
    st.put("egypt-left", at=P(1700, -700), move="advance", state="engaged")
    st.put("egypt-chariots-l", at=P(2200, -400), move="flank", state="engaged")
    st.put("egypt-right", at=P(-2000, -400), move="advance", state="engaged")
    st.put("pharaoh", at=P(-250, -1000), move="advance")
    st.put("canaan-centre", state="engaged")
    st.put("canaan-left", state="engaged")
    st.put("canaan-right", state="engaged")
    st.put("canaan-chariots", state="engaged")
    st.note(P(-250, -550), "Contact: first recorded body count", "clash", conjectural=True)
    # 6. Rout
    st.step("rout", "The coalition breaks", "Morning",
            """The rebel line collapses at once. Those near the city flee into it and close the gates behind them. Megiddo is credited with the first recorded body count.""")
    st.put("canaan-left", at=P(900, 700), facing=0, move="rout", state="routed")
    st.put("canaan-centre", at=P(-100, 450), facing=0, move="rout", state="routed")
    st.put("canaan-right", at=P(-900, 500), facing=0, move="rout", state="routed")
    st.put("canaan-chariots", at=P(-50, 300), move="rout", state="routed")
    st.put("kadesh-king", at=P(0, 80), move="retreat")
    st.put("egypt-centre", at=P(-200, -200), move="pursuit")
    st.put("egypt-chariots-c", at=P(-200, -450), move="pursuit")
    st.put("egypt-left", at=P(1400, -150), move="pursuit")
    st.put("egypt-right", at=P(-1600, -150), move="pursuit")
    st.put("egypt-chariots-l", state="ready")
    st.put("pharaoh", at=P(-200, -500), move="advance")
    st.note(P(100, 50), "Gates shut behind the fugitives", "event")
    # 7. Plunder
    st.step("plunder", "The camp is plundered", "After the rout",
            """The Egyptian soldiers halt to strip the abandoned rebel camp. They take 924 chariots and 200 suits of armour. While they are busy, the scattered rebels, among them the kings of Kadesh and Megiddo, are pulled up over the walls on clothing tied together. The chance of a quick capture of the city is lost.""")
    st.put("canaan-camp", at=P(-1400, 700), facing=0, width=500, depth=200, conjectural=True)
    st.put("egypt-centre", state="ready")
    st.put("egypt-left", at=P(900, -300), state="ready")
    st.put("egypt-right", at=P(-1500, 400), move="march", state="ready")
    st.put("canaan-left", at=P(300, 200), move="retreat", state="wavering")
    st.put("canaan-centre", at=P(-50, 120), move="retreat", state="wavering")
    st.put("canaan-right", at=P(-700, 150), move="retreat", state="wavering")
    st.put("canaan-chariots", state="destroyed")
    st.put("det-yokneam", state="ready")
    st.note(P(-1400, 700), "924 chariots, 200 armours taken", "capture", conjectural=True)
    # 8. Siege
    st.step("siege", "The siege of Megiddo", "Following months",
            """Thutmose has a ditch and a wooden palisade built around the city. The siege lasts about seven months. The king of Kadesh slips out, but Megiddo's ruler and his people are eventually forced to surrender. The Annals say the city and its citizens were spared.""")
    st.put("egypt-ring", at=P(0, -100), facing=0, width=1500, depth=60, shape="circle", conjectural=True)
    for u in ("egypt-left", "egypt-right", "egypt-centre", "egypt-chariots-l", "egypt-chariots-c"):
        st.put(u, state="hidden")
    st.put("pharaoh", at=P(-600, -800))
    st.put("canaan-camp", state="hidden")
    st.put("canaan-left", state="hidden")
    st.put("canaan-centre", state="hidden")
    st.put("canaan-right", state="hidden")
    st.put("kadesh-king", state="hidden")
    st.note(P(500, 400), "Kadesh's king escapes", "event", conjectural=True)
    st.note(P(-700, -450), "Ditch and palisade", "label", conjectural=True)
    # 9. Aftermath
    st.step("aftermath", "Spoils and settlement", "After the surrender",
            """The Annals list what was carried off: 340 prisoners, 2,041 mares, 191 foals, 6 stallions, 924 chariots, 502 bows, 1,929 cattle and 22,500 sheep, plus the royal chariot and tent poles of the king of Megiddo. Each defeated king had to send a son to the Egyptian court, to be given an Egyptian education. The victory was only the beginning: several further campaigns, almost annual, were needed before the Levant was pacified, and Egypt's realm expanded.""")
    st.put("egypt-ring", state="hidden")
    st.put("egypt-army", at=P(-1500, -1500), facing=225, width=800, depth=300, state="ready", frame=True)
    st.put("pharaoh", at=P(-1400, -1400), move="march")
    st.note(P(0, 0), "Megiddo spared; Egyptian rule restored", "event")

    sources = [{"title": "Battle of Megiddo (15th century BC), Wikipedia",
                "url": "https://en.wikipedia.org/wiki/Battle_of_Megiddo_(15th_century_BC)", "kind": "web"}]
    return st.doc(
        slug="battle-of-megiddo", kind="battle", schema=3,
        entity={"name": "Battle of Megiddo", "wikidata": "Q733364"},
        title="Battle of Megiddo", date_label="16 April or 9 May 1457 BC (debated)", year=-1457,
        intro="""Megiddo is the earliest battle for which a reasonably detailed account survives. Pharaoh Thutmose III, newly in sole rule of Egypt, marched to put down a coalition of Canaanite and Syrian rulers led by the king of Kadesh, who had gathered at Megiddo on the edge of the Jezreel Valley, a key point on the road between Egypt and Mesopotamia. Against his generals' advice he chose the narrow Aruna ravine, came out unopposed on the plain and attacked the coalition next morning in a concave formation. The rebels broke and fled into the city, where a siege of some seven months followed and Egyptian authority in the Levant was restored. All details come from Egyptian records, chiefly the Karnak Annals.""",
        outcome="Egyptian victory; Megiddo fell after a siege of some seven months and Egypt regained control of Canaan.",
        uncertainty="""Everything comes from Egyptian records, chiefly the Karnak Annals drawn from the scribe Tjaneni's journal, and the king's self-praise in them is normal in Egyptian texts. The Annals' date, year 23, first month of Shemu, day 21, has been equated with 16 April 1457 BC, and with 9 May 1457 BC on an accession in 1479 BC; other publications place the battle in 1482 or 1479 BC. Thutmose said the Aruna pass allowed only single file; it is not as narrow as he claimed. Strengths: the Egyptian account gives Thutmose 10,000 to 20,000 men, and the coalition is estimated at 10,000 to 15,000; each side is also estimated at about 1,000 chariots and 10,000 infantry; Donald Redford puts both armies at around 10,000; the Egyptian army was most likely the larger; the totals of c. 10,800 and c. 10,700 are unsourced. Losses of 4,000 Egyptian dead and 1,000 wounded, and 8,300 coalition dead and 3,400 captured, are unsourced; the Karnak list names 340 prisoners. The siege lasted seven months in one account, seven or eight in another. The coalition gathered at Megiddo, yet its main forces are also placed far to the north-west and south-east as the Egyptians left the pass. The Egyptian accounts mention the brook of Qina, identified with the Lajjun stream; Harold Hayden Nelson puts the whole battle in the valley around Lajjun, while Na'aman and Zertal proposed other places for Qina. Unit positions, the camp, Yehem's exact spot and the detachments' routes are reconstructed.""",
        sources=sources,
        sides=[
            {"id": "a", "name": "Egypt", "color": "#b45309", "polity": {"name": "Egyptian Empire", "wikidata": "Q180568"},
             "commanders": [{"name": "Thutmose III", "wikidata": "Q157899", "role": "Pharaoh"}],
             "strength": "unknown; modern estimates c. 10,800", "losses": "uncertain; figures of 4,000 killed and 1,000 wounded are given"},
            {"id": "b", "name": "Canaanite coalition", "color": "#1d4ed8", "polity": {"name": "Canaan", "wikidata": "Q163329"},
             "commanders": [{"name": "King of Kadesh", "role": "Coalition leader"}, {"name": "Prince of Megiddo", "role": "Local ruler"}],
             "strength": "unknown; modern estimates c. 10,700", "losses": "uncertain; figures of 8,300 killed and 3,400 captured are given, against 340 prisoners in the Karnak list"},
        ],
        units=[
            {"id": "egypt-army", "side": "a", "kind": "army", "label": "Egyptian army"},
            {"id": "pharaoh", "side": "a", "kind": "commander", "label": "Thutmose III"},
            {"id": "egypt-left", "side": "a", "kind": "infantry", "label": "Egyptian left wing"},
            {"id": "egypt-centre", "side": "a", "kind": "infantry", "label": "Egyptian centre"},
            {"id": "egypt-right", "side": "a", "kind": "infantry", "label": "Egyptian right wing"},
            {"id": "egypt-chariots-l", "side": "a", "kind": "chariots", "label": "Left chariots"},
            {"id": "egypt-chariots-c", "side": "a", "kind": "chariots", "label": "Royal chariots"},
            {"id": "egypt-ring", "side": "a", "kind": "army", "label": "Siege lines"},
            {"id": "canaan-main", "side": "b", "kind": "army", "label": "Coalition army"},
            {"id": "canaan-left", "side": "b", "kind": "infantry", "label": "Coalition left"},
            {"id": "canaan-centre", "side": "b", "kind": "infantry", "label": "Coalition centre"},
            {"id": "canaan-right", "side": "b", "kind": "infantry", "label": "Coalition right"},
            {"id": "canaan-chariots", "side": "b", "kind": "chariots", "label": "Coalition chariots"},
            {"id": "canaan-camp", "side": "b", "kind": "camp", "label": "Coalition camp"},
            {"id": "kadesh-king", "side": "b", "kind": "commander", "label": "King of Kadesh"},
            {"id": "det-yokneam", "side": "b", "kind": "infantry", "label": "Northern road guard"},
            {"id": "det-taanach", "side": "b", "kind": "infantry", "label": "Taanach road guard"},
        ],
        terrain=[
            {"id": "megiddo", "kind": "city", "label": "Megiddo", "at": WALL},
            {"id": "tell", "kind": "hill", "label": "Tell of Megiddo", "area": ellipse(WALL, 350, 250)},
            {"id": "nahal-iron", "kind": "stream", "label": "Wadi Ara (Aruna route)", "line": NAHAL_IRON},
            {"id": "kishon", "kind": "river", "label": "Kishon", "line": NAHAL_KISHON},
            {"id": "taanach", "kind": "village", "label": "Taanach", "at": TAANACH},
            {"id": "yokneam", "kind": "village", "label": "Yokneam", "at": YOKNEAM},
            {"id": "aruna-exit", "kind": "pass", "label": "Aruna exit", "at": ARUNA_EXIT},
            {"id": "jezreel", "kind": "label", "label": "Jezreel Valley", "at": P(3000, 4500)},
        ],
    )
