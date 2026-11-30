"""Battle of Narva, 30 November 1700 (N.S.) — map story builder.

Anchors: Narva town centre (places, OSM), Hermann Castle and Ivangorod (OSM) . The Russian camp is a semicircular
entrenchment on the west (left) bank, about 6.4 km long between two rows of ramparts, with the
Goldenhof hill in its centre, Weide's division on the left (south), Trubetskoy in the middle,
Golovin and the Guards on the right (north), and the Kamperholm bridge at the northern end.
Swedes came from the west (Lagena) and faced EAST: Vellingk's 11 battalions south of the hill,
Rehnskiold's 10 battalions (with Stenbock's column and Charles) north of it. Exact line
geometry is a reconstruction. Sources: Wikipedia "Battle of Narva (1700)" (Prelude, Preparations,
Action, Capitulation, Results, High command).
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (28.19193, 59.37675)  # Narva town
P = local_frame(ANCHOR)

BRIDGE = P(-1000, 3800)
WALL_OUT = [P(-600, -2600), P(-1500, -1900), P(-2500, -800), P(-2550, 800), P(-2200, 2300), P(-1500, 3300), BRIDGE]
WALL_IN = [P(-500, -2400), P(-1100, -1700), P(-1900, -700), P(-1950, 800), P(-1700, 2200), P(-1100, 3200)]


def build() -> dict:
    st = Story()

    # ---- 1 approach
    st.step("approach", "The relief force marches on Narva", "Afternoon, 29 Nov (O.S. 18 Nov)",
            """Charles XII has shipped part of his army across the Baltic and now closes on Narva from the west. By the afternoon
            of 18 November (old style) he reaches the village of Lagena, about seven miles out, and reviews his men. To learn
            whether the town still holds, he has a recognition signal fired from his guns, and the fortress answers.
            Sheremetev's cavalry has already fallen back on the main Russian army, and the siege camp is warned of the Swedish
            approach. Only about 10,500 Swedes are present, facing a besieging host three to four times larger.""", camera={"center": P(-9000, 1200), "zoom": 10.6})
    st.put("sw-right", at=P(-11600, 500), facing=90, width=500, depth=90, state="ready",
           label="Vellingk, 11 battalions")
    st.put("sw-left", at=P(-11600, 1500), facing=90, width=400, depth=90, state="ready",
           label="Rehnskiold's left wing")
    st.put("sw-stenbock", at=P(-11600, 2200), facing=90, width=180, depth=90, state="ready",
           label="Stenbock's column")
    st.put("sw-guns", at=P(-12100, 1300), facing=90, width=300, depth=150, state="ready", frame=False,
           label="Swedish artillery (37 guns)")
    st.put("sw-charles", at=P(-11500, 2000))
    st.pin("sw-charles", "sw-stenbock")
    st.note(P(-11400, 1500), "Lagena, about 7 miles from Narva", "label", conjectural=True)

    # ---- 2 Russian camp
    st.step("camp", "The Russian siege lines", "Night, 29–30 Nov",
            """The Russians have invested the town on the west bank in a long entrenchment curving from the river in the south
            to the river in the north, sandwiched between two rows of ramparts. The space between them is uneven, about
            1,200 m wide on the right, 250 m in the centre and only 60 to 100 m on the left, and full of soldiers' barracks
            that make it hard to manoeuvre.
            Goldenhof hill at the middle bristles with stakes. Peter has already left, taking the nominal commander with him,
            and the foreign officer de Croy took over only on the eve. De Croy orders half the army to stay on alert through
            the night.""")
    st.put("ru-weide", at=P(-1400, -1800), facing=250, width=1400, depth=160, state="ready",
           label="Weide's division (left)")
    st.put("ru-trubetskoy", at=P(-2100, -400), facing=270, width=1500, depth=160, state="ready",
           label="Trubetskoy's division", conjectural=True)
    st.put("ru-golovin", at=P(-2250, 1400), facing=275, width=1700, depth=160, state="ready",
           label="Golovin's division (right)", conjectural=True)
    st.put("ru-guards", at=P(-1450, 3050), facing=290, width=500, depth=120, state="ready",
           label="Preobrazhensky, Semyonovsky", conjectural=True)
    st.put("ru-guns", at=P(-2350, 250), facing=270, width=250, depth=100, state="ready",
           label="Russian artillery", conjectural=True)
    st.put("ru-horse", at=P(-2600, -2500), facing=270, width=600, depth=120, state="ready",
           label="Sheremetev's cavalry", conjectural=True)
    st.put("ru-croy", at=P(-1900, 300), conjectural=True)
    st.pin("ru-croy", "ru-guns")
    st.put("ru-peter", at=P(6500, -1500), frame=False, conjectural=True)
    st.put("narva-garrison", at=P(150, 120), facing=270, width=250, depth=120, state="ready",
           label="Narva garrison", strength_n=1800, conjectural=True)

    # ---- 3 arrival
    st.step("arrival", "The Swedes appear before the camp", "c. 10:00, 30 Nov",
            """The Swedes close to the camp by about ten in the morning and spend hours preparing. Charles and his generals
            study the Russian position while the soldiers ready the fascines they will throw into the ditches. De Croy
            fears this small force is only a vanguard. Sheremetev urges leading the army out to fight in the open, but the
            other generals do not back him, and de Croy leaves the army stretched along the lines. The Swedish plan is to
            split the infantry north and south of the central hill, while about 4,300 Swedish cavalry cover its flanks and
            watch for any Russian attempt to break out.""")
    st.put("sw-right", at=P(-5100, -700), move="march", via=(), frame=True, width=1000, depth=80)
    st.put("sw-left", at=P(-5100, 900), move="march", frame=True, width=800, depth=80)
    st.put("sw-stenbock", at=P(-5100, 1900), move="march", frame=True, width=300, depth=70)
    st.put("sw-guns", at=P(-5400, 450), move="march", frame=True)
    st.note(P(-4200, 200), "Swedes look over the ramparts", "event")

    # ---- 4 snowstorm
    st.step("storm", "A snowstorm turns against the Russians", "c. 14:00",
            """At about two in the afternoon the weather turns colder and the wind shifts, and a snowstorm blows straight into
            the Russian faces. Some Swedish officers ask Charles to wait it out, but he sees his chance and orders the
            advance under its cover. Two dense assault groups, led by grenadiers with fascines, move forward. Russian orders
            forbid opening fire before the enemy is within twenty or thirty paces, and the Swedes close quickly on the
            lines.""")
    st.put("sw-right", at=P(-3300, -700), move="advance", facing=90)
    st.put("sw-left", at=P(-3300, 900), move="advance")
    st.put("sw-stenbock", at=P(-3300, 1900), move="advance")
    st.put("sw-guns", at=P(-3650, 450), move="advance")
    st.note(P(-2900, 2500), "Snow driven into Russian eyes", "event")

    # ---- 5 assault
    st.step("assault", "Volley, fascines and steel", "Soon after 14:00",
            """The Swedes fire a volley and then throw their fascines into the ditches. The Russians
            reply with heavy fire at first and bring down many Swedes, but within about fifteen minutes the ditches are bridged
            and the attackers pour over the ramparts with cold steel. North and south of Goldenhof hill the Swedes are
            inside the lines, and a terrible massacre begins.""")
    st.put("sw-right", at=P(-2520, -800), move="attack", width=900, depth=70, state="engaged")
    st.put("sw-left", at=P(-2620, 950), move="attack", width=700, depth=70, state="engaged")
    st.put("sw-stenbock", at=P(-2530, 1900), move="attack", width=300, depth=70, state="engaged")
    st.put("ru-trubetskoy", state="engaged")
    st.put("ru-golovin", state="engaged")
    st.note(P(-2450, -100), "One volley, then fascines", "clash")

    # ---- 6 rolling up
    st.step("rollup", "Rolling up the line north and south", "Afternoon",
            """Once inside, the Swedes carry out the plan: the right wing under Vellingk turns south and the left under
            Rehnskiold and Charles turns north, each rolling up the entrenchment along its length. The inexperienced Russian
            regiments, many of them newly raised, are shattered one by one. Panic spreads, soldiers begin killing foreign
            officers, and de Croy and his staff hurry to surrender, giving themselves up to Stenbock.""")
    st.put("sw-right", at=P(-1900, -1300), move="attack", facing=140, width=900)
    st.put("sw-left", at=P(-2100, 1700), move="attack", facing=20, width=700)
    st.put("sw-stenbock", at=P(-1750, 2400), move="attack", facing=40, width=300)
    st.put("ru-trubetskoy", state="routed", at=P(-1700, -300), facing=270)
    st.put("ru-golovin", state="wavering", at=P(-1600, 1900), move="retreat", facing=300)
    st.put("ru-croy", state="captured", by="se")
    st.note(P(-2200, 500), "De Croy gives himself up", "capture")

    # ---- 7 bridge
    st.step("bridge", "Panic at the Kamperholm bridge", "Afternoon",
            """Masses of fleeing Russians stream toward the one bridge over the Narva river, the Kamperholm bridge at the
            northern end of the line. At a crucial moment it collapses under the retreating troops. Many of those who flee
            the field drown in the Narva, and an unknown number of deserters later freeze to death.""")
    st.put("ru-trubetskoy", at=P(-700, 2700), move="rout", width=900)
    st.put("ru-golovin", at=P(-800, 3500), move="rout", state="routed", width=900)
    st.put("ru-weide", state="engaged")
    st.note(BRIDGE, "Bridge collapses", "death")

    # ---- 8 guards
    st.step("guards", "The Guards hold a square", "Afternoon",
            """On the Russian right only the Preobrazhensky and Semyonovsky regiments keep their order. They form a square, throw up barricades
            of wagons and are joined by fugitives, among them most of the senior commanders including Golovin and
            Trubetskoy. Charles leads the attacks on this knot, urging his men on, and has his horse killed under him,
            but the assaults are thrown back, and the exhausted Swedes cannot finish them off.""")
    st.put("ru-guards", at=P(-1300, 3000), facing=250, width=450, depth=250, shape="square", state="engaged", conjectural=False)
    st.put("sw-stenbock", at=P(-1750, 2900), move="attack", facing=40, width=300, state="engaged")
    st.put("sw-left", at=P(-1900, 2300), facing=45, move="attack", state="engaged")
    st.put("ru-golovin", at=P(-700, 3300), state="routed", width=600)
    st.note(P(-1200, 2900), "Charles's horse killed under him", "event")

    # ---- 9 weide
    st.step("weide", "Weide's division fights on in the south", "Afternoon",
            """On the Russian left, in the south, Weide's division, whose commander was badly wounded at the very start,
            does not panic. Most of it keeps its order and even makes a successful counterattack, but it cannot reconnect
            with the rest of the army. The exhausted Swedes cannot finish off either this division or the Guards in the
            north, and both hold their ground.""")
    st.put("ru-weide", at=P(-1250, -1800), state="engaged", facing=250)
    st.put("sw-right", at=P(-1700, -1450), facing=140, state="engaged", move="attack")
    st.note(P(-1100, -1700), "Weide's counterattack", "clash")

    # ---- 10 capitulation
    st.step("capitulation", "The Russian command capitulates", "After the fighting",
            """With the generals demoralised, the Russian high command agrees to terms. The right wing, with the Guards, is
            allowed to march out with weapons and colours, while Weide's division, capitulating later, must give them up. All
            the artillery and baggage fall to the Swedes. Both armies repair the bridge so the surrendered troops can cross to
            the east bank. The senior commanders stay with the Swedes as hostages for the terms, but Charles later breaks
            the agreement and keeps them as prisoners; the Swedes justify this by saying the army treasury was not handed
            over.""")
    st.put("ru-guards", state="ready", at=P(-1050, 3350), move="march", shape="block", facing=30)
    st.put("ru-weide", state="captured", by="se", at=P(-1400, -1800))
    st.put("ru-guns", state="captured", by="se")
    st.put("sw-right", state="ready", facing=90)
    st.put("sw-left", state="ready", facing=45)
    st.put("sw-stenbock", state="ready")
    st.note(P(-1500, 700), "Artillery and baggage taken", "capture")

    # ---- 11 aftermath
    st.step("aftermath", "Sheremetev escapes; the army is broken", "After the battle",
            """Sheremetev, who held no rank in the regular army, takes his cavalry south along the left bank of the river,
            crosses at Syrensk and so avoids capture. For the Swedes the cost is about 667 killed and 1,247 wounded. Russian
            losses are given as about 8,000 to 9,000 dead, wounded or drowned, with some 20,000 surrendered and 700
            captured. Weapons are taken in large numbers. Charles does not push on into Russia but turns south to drive
            Augustus the Strong from Livonia and Poland–Lithuania.""")
    st.put("ru-horse", at=P(-3200, -5500), move="march", conjectural=True)
    st.note(P(-3200, -5300), "Sheremetev slips away south (route conjectural)", "event", conjectural=True)

    return st.doc(
        slug="battle-of-narva", kind="battle", schema=2,
        entity={"name": "Battle of Narva (1700)", "wikidata": "Q155726"},
        title="Battle of Narva (1700)", date_label="30 November 1700", year=1700,
        intro="""In the late autumn of 1700 a Swedish relief force of about 10,500 men under the eighteen-year-old Charles XII
        marched to the Estonian town of Narva, which a Russian army three to four times its size was besieging. The Russians
        had ringed the town with a long entrenchment, and their tsar Peter had left the camp only a day earlier, leaving
        command to a foreign officer who had never led Russian troops. In a driving snowstorm Charles stormed the camp in
        two columns, broke into the lines within about fifteen minutes and rolled them up from the middle. Panic, a collapsed bridge and the loss of the commanders turned a strong position into a disaster for Russia.""",
        outcome="Swedish victory: the Russian army surrendered its guns and many generals, and Russia lost the field.",
        uncertainty="""The camp's length (about 6.4 km) and the widths between the ramparts are recorded, but the exact
        Russian battle order is not: Russian documents do not survive and the Swedish accounts conflict. Trubetskoy's
        division is known to have held the centre, Weide's the left and the Guards the right; the other positions, the line
        of ramparts, the Goldenhof hill, the Kamperholm bridge site, the Swedish approach march and Sheremetev's route are
        reconstructed from the general description. The Russian army is put at 33,384 to 37,000 men, and elsewhere at about
        34,000 to 40,000. The Narva garrison is given as 1,800 men, and elsewhere as 2,000. Russian losses are given as
        8,000 to 9,000 killed, wounded or drowned; other accounts put the Russian dead at about 9,000 or about 10,000.
        Captured Russian artillery is given as 177 pieces, including 145 cannon, and elsewhere as 173 pieces, including 64
        siege cannon. De Croy is described as having met Peter in Novgorod only in September 1700 and never before commanding
        any unit of the Russian army; another account has him serving the tsar from 1697 and commanding his forces in
        Livonia. Dates differ between old style, Swedish calendar and new style.""",
        sources=[{"title": "Battle of Narva (1700) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Narva_(1700)", "kind": "web"}],
        sides=[
            {"id": "se", "name": "Swedish Empire", "color": "#1d4ed8", "polity": {"name": "Swedish Empire", "wikidata": "Q215443"},
             "commanders": [{"name": "Charles XII", "wikidata": "Q52934", "role": "King and commander"},
                            {"name": "Carl Gustav Rehnskiold", "wikidata": "Q434380", "role": "Left wing"},
                            {"name": "Otto Vellingk", "wikidata": "Q3735504", "role": "Right wing"}],
             "strength": "10,500 relief force, 1,800 garrison", "losses": "667 killed, 1,247 wounded"},
            {"id": "ru", "name": "Tsardom of Russia", "color": "#b91c1c", "polity": {"name": "Tsardom of Russia", "wikidata": "Q186096"},
             "commanders": [{"name": "Charles Eugene de Croy", "wikidata": "Q696637", "role": "Commander-in-chief"},
                            {"name": "Avtonom Golovin", "wikidata": "Q3740297", "role": "Division commander"},
                            {"name": "Ivan Trubetskoy", "wikidata": "Q3740644", "role": "Division commander"},
                            {"name": "Adam Veyde", "wikidata": "Q3740597", "role": "Division commander"},
                            {"name": "Boris Sheremetev", "wikidata": "Q312536", "role": "Cavalry"}],
             "strength": "33,384 to 37,000 men, 195 guns", "losses": "8,000 to 9,000 killed, wounded or drowned; about 20,000 surrendered"},
        ],
        units=[
            {"id": "sw-right", "side": "se", "kind": "infantry", "label": "Vellingk, 11 battalions", "strength": "11 battalions"},
            {"id": "sw-left", "side": "se", "kind": "infantry", "label": "Rehnskiold's left wing", "strength": "10 battalions with Stenbock's column"},
            {"id": "sw-stenbock", "side": "se", "kind": "infantry", "label": "Stenbock's column", "strength": "2 battalions"},
            {"id": "sw-guns", "side": "se", "kind": "artillery", "label": "Swedish artillery (37 guns)", "strength": "37 guns"},
            {"id": "sw-charles", "side": "se", "kind": "commander", "label": "Charles XII"},
            {"id": "narva-garrison", "side": "se", "kind": "infantry", "label": "Narva garrison", "strength": "1,800"},
            {"id": "ru-weide", "side": "ru", "kind": "infantry", "label": "Weide's division (left)"},
            {"id": "ru-trubetskoy", "side": "ru", "kind": "infantry", "label": "Trubetskoy's division"},
            {"id": "ru-golovin", "side": "ru", "kind": "infantry", "label": "Golovin's division (right)"},
            {"id": "ru-guards", "side": "ru", "kind": "heavy_infantry", "label": "Preobrazhensky, Semyonovsky"},
            {"id": "ru-guns", "side": "ru", "kind": "artillery", "label": "Russian artillery"},
            {"id": "ru-horse", "side": "ru", "kind": "cavalry", "label": "Sheremetev's cavalry"},
            {"id": "ru-croy", "side": "ru", "kind": "commander", "label": "De Croy"},
            {"id": "ru-peter", "side": "ru", "kind": "commander", "label": "Peter (gone the day before)"},
        ],
        terrain=[
            {"id": "narva", "kind": "town", "label": "Narva", "at": P(0, 0)},
            {"id": "hermann", "kind": "building", "label": "Hermann Castle", "at": offset(P(0, 0), 800, -120)},
            {"id": "ivangorod", "kind": "town", "label": "Ivangorod", "at": offset(P(0, 0), 1900, -250)},
            {"id": "goldenhof", "kind": "hill", "label": "Goldenhof hill", "area": ellipse(P(-2350, 250), 250, 250), "conjectural": True},
            {"id": "wall-out", "kind": "wall", "label": "Outer rampart", "line": WALL_OUT, "conjectural": True},
            {"id": "wall-in", "kind": "wall", "label": "Inner rampart", "line": WALL_IN, "conjectural": True},
            {"id": "kamperholm", "kind": "bridge", "label": "Kamperholm bridge", "at": BRIDGE, "conjectural": True},
        ],
    )
