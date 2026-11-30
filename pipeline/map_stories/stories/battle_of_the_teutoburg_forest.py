"""Battle of the Teutoburg Forest, 8-11 September 9 AD — map story builder.

Anchors: Kalkriese pass at the Wikidata P625 point (8.12583, 52.4075); Kalkrieser Berg
(8.1125, 52.3978) and the Wiehengebirge outline from `places --geometry ridge`.
Orientation: the Romans march WEST (facing 270) along an east-west sandy strip; the hill, the
Germanic turf wall and the woods lie on their LEFT (south); the Great Bog on their right (north).
The Germans stand behind the wall facing north toward the road. Wall course, bog outline, the
road line and all march positions east of the pass are reconstructions (conjectural).
Sources: Wikipedia (Battle, Lead-up, Site sections); Velleius Paterculus, Cassius Dio via those.
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, local_frame, ent

ANCHOR = (8.12583, 52.4075)
P = local_frame(ANCHOR)

WIEHEN = [[8.27806, 52.33569], [8.25512, 52.34306], [8.23677, 52.35143], [8.22381, 52.3533], [8.20622, 52.3595],
          [8.19434, 52.36866], [8.17941, 52.3723], [8.16343, 52.37147], [8.15289, 52.37451], [8.15984, 52.38399],
          [8.15526, 52.39254], [8.13999, 52.40066], [8.1284, 52.4046], [8.11214, 52.40526], [8.09803, 52.40225],
          [8.0803, 52.39673], [8.07179, 52.39185]]
ROAD = [P(6000, 0), P(3000, 0), P(1200, 0), P(0, 0), P(-1200, 0), P(-2200, 0)]
WALL = [P(1500, -60), P(1100, -40), P(700, -70), P(300, -45), P(-100, -75), P(-500, -50), P(-900, -80), P(-1200, -55)]
BOG = ellipse(P(-200, 900), 3200, 800)
FOREST = ellipse(P(500, -965), 3800, 900)
KALKRIESE = P(-1990, -210)


def build() -> dict:
    st = Story()

    st.step("muster", "Payday and a plan", "7 September",
            """On the morning of 7 September the army of Publius Quinctilius Varus, on its way from its summer
            camp west of the Weser to winter quarters near the Rhine, mustered to move out, and the year's
            third pay was handed out. Word went round that plunder would be allowed on the coming expedition.
            Arminius, trusted by Varus, had urged a short cut through Angrivarian land to put down a revolt
            that he had himself invented. That evening he left the camp, saying he would gather his Cherusci
            and rejoin in two or three days. He rode north to raise the Angrivarii and Bructeri. A few
            Cherusci stayed with the Romans, nominally as guides but in truth as spies.""")
    st.put("rom-leg", at=P(9500, 600), facing=270, width=60, depth=1800, shape="column", state="ready",
           strength_n=15000, conjectural=True)
    st.put("rom-aux", at=P(11000, 600), facing=270, width=50, depth=900, shape="column", strength_n=4500,
           conjectural=True)
    st.put("rom-baggage", at=P(8000, 600), facing=270, width=60, depth=1300, shape="column", conjectural=True)
    st.put("varus", at=P(10400, 640), facing=270, conjectural=True)
    st.put("arminius", at=P(9200, 700), facing=270, conjectural=True)
    st.put("ger-angri", at=P(-900, -200), facing=0, width=900, depth=100, strength_n=5000, frame=False,
           conjectural=True)
    st.put("ger-bructeri", at=P(1500, 3500), facing=180, width=500, depth=80, strength_n=8000, frame=False,
           conjectural=True)
    st.put("ger-cherusci", at=P(3000, 3200), facing=180, width=500, depth=80, strength_n=8000, frame=False,
           conjectural=True)
    st.note(P(10000, 1100), "Muster and pay parade", "label")

    st.step("arminius-leaves", "Arminius slips away", "Evening, 7 September",
            """It was the last meeting between Arminius and Varus. The loss of Arminius cut the Roman army by a
            quarter and deeply curtailed its scouting.
            Arminius hurried north to gather the Angrivarii and Bructeri.""")
    st.put("arminius", at=P(8000, 3200), facing=0, move="march")
    st.put("ger-bructeri", at=P(6500, 2200), facing=180, frame=True, move="march")
    st.put("ger-cherusci", at=P(7500, 2400), facing=180, frame=True, move="march")
    st.put("rom-leg", at=P(7500, 600), move="march", conjectural=True)
    st.put("rom-aux", at=P(9100, 600), move="march", conjectural=True)
    st.put("rom-baggage", at=P(5400, 600), move="march", conjectural=True)
    st.put("varus", at=P(8300, 640), move="march")

    st.step("bructeri-raid", "The column is struck along its length", "Late morning, 8 September",
            """On the morning of 8 September the army broke camp and wound on through thick forest, which
            slowed it and strung it out ever further. By the time of the attack the line of march stretched
            for 15 to 20 kilometres. Bructeri warriors attacked it along its length, raining javelins on it, and then quickly withdrew. The brief
            skirmish was aimed at tiring the troops and doing as much damage as possible to their
            supplies.""")
    st.put("ger-bructeri", at=P(5200, 1000), facing=180, state="engaged", width=900, move="attack")
    st.put("ger-cherusci", at=P(3500, 2100), facing=180, conjectural=True, move="march")
    st.put("rom-leg", at=P(5800, 600), state="engaged", move="march", conjectural=True)
    st.put("rom-baggage", at=P(3200, 600), state="engaged", move="march", conjectural=True)
    st.put("rom-aux", at=P(7500, 600), move="march", conjectural=True)
    st.put("varus", at=P(6600, 640), move="march")
    st.put("arminius", at=P(6500, 1800), facing=270, conjectural=True, move="march")
    st.note(P(5200, 1500), "Javelins from the tree line", "clash")

    st.step("rain-camp", "Rain and a camp in the forest", "After the raid",
            """A torrential downpour began, and with the army unable to advance, Varus ordered it to make camp.
            A sturdy camp was put up and Varus called a war council. Casualty reports showed only light
            losses, but the baggage trains and scout cavalry had proved particularly vulnerable. Arminius's
            route had drawn the army off the well-guarded path it had come in on and toward terrain
            favourable to him.""")
    st.put("camp", at=P(3300, 600), shape="circle", width=400, depth=300, conjectural=True)
    st.put("rom-leg", at=P(3800, 700), width=300, depth=300, shape="block", state="ready", conjectural=True, move="march")
    st.put("rom-aux", at=P(4800, 700), width=250, depth=150, shape="block", conjectural=True, move="march")
    st.put("rom-baggage", at=P(2800, 650), width=250, depth=200, shape="block", state="ready")
    st.put("ger-bructeri", at=P(5200, 2000), state="ready", move="retreat")
    st.put("ger-cherusci", state="ready")

    st.step("night-march", "Night march toward the pass", "Night after the halt",
            """To escape, the army set out on a night march toward the foot of Kalkriese Hill.
            It was marching into another trap that Arminius had set there. The Angrivarii lay in ambush at
            Kalkriese, behind a wall of turf and sand that had been built beforehand along the roadside, on
            the forest side.""")
    st.put("rom-leg", at=P(1800, 20), facing=270, width=40, depth=1400, shape="column", move="march",
           state="ready")
    st.put("rom-aux", at=P(3200, 20), width=40, depth=800, shape="column", move="march")
    st.put("rom-baggage", at=P(4500, 20), width=40, depth=1000, shape="column", move="march")
    st.put("varus", at=P(1500, 30), move="march")
    st.hide("camp")
    st.put("ger-angri", at=P(100, -110), facing=0, width=1600, depth=90, frame=True, conjectural=False, move="march")
    st.put("ger-bructeri", at=P(1800, -250), facing=0, width=700, depth=80, frame=True, conjectural=True, move="march")
    st.put("ger-cherusci", at=P(-1000, -250), facing=0, width=700, depth=80, frame=True, conjectural=True, move="march")
    st.put("arminius", at=P(300, -300), facing=0, conjectural=True, move="march")

    st.step("pass", "The gap at Kalkriese", "At Kalkriese Hill",
            """At the foot of Kalkriese Hill the sandy, open strip the Romans marched on narrowed to a gap of
            only about 100 metres between the woods and the swampland at the edge of the Great Bog. A trench
            blocked the road, and a long zigzag wall of peat turves and packed sand ran along the roadside on
            the forest side, letting the Germanic warriors attack the Romans from cover. McNally argues that
            Arminius had learned the Romans could be defeated only where their tactical flexibility and
            discipline could not be brought to bear.""")
    st.put("rom-leg", at=P(1000, 20), width=60, depth=1000, shape="column", state="engaged", conjectural=False)
    st.put("ger-angri", at=P(100, -110), state="engaged")
    st.put("varus", at=P(500, 30), conjectural=False, move="march")
    st.note(P(100, 160), "Gap of about 100 m", "label")

    st.step("assault", "The Roman attempt on the wall", "At the wall",
            """The Romans made a desperate attempt to storm the wall, and failed. Concentrations of battle
            debris in front of the wall and a dearth behind it show that they could not break through.""")
    st.put("rom-leg", at=P(150, 20), width=90, depth=500, shape="block", state="engaged", move="attack")
    st.put("rom-aux", at=P(900, 20), width=70, depth=500, shape="block", state="engaged", move="march")
    st.put("rom-baggage", at=P(1900, 20), width=60, depth=800, shape="column", state="engaged", move="march")
    st.put("ger-bructeri", state="engaged")
    st.put("ger-cherusci", state="engaged")
    st.note(P(-100, -250), "Ditch and turf wall", "clash")

    st.step("vala", "Vala rides off", "After the failed assault",
            """Numonius Vala, the highest-ranking officer after Varus, abandoned the troops and rode off with
            the cavalry. According to Velleius Paterculus, his flight was in vain: Germanic horsemen overtook
            him and killed him soon after. The Roman forces began to disintegrate.""")
    st.put("rom-cav", at=P(2000, 10), facing=270, width=60, depth=250, shape="column", state="ready",
           conjectural=True)
    st.put("rom-cav", at=P(-2200, 200), move="flank", state="routed")
    st.put("ger-cav", start=P(-1200, -150), at=P(-2100, 150), facing=270, width=80, depth=200, conjectural=True, state="engaged",
           move="pursuit")
    st.put("rom-cav", state="destroyed")
    st.put("rom-leg", state="wavering")
    st.note(P(-2200, 350), "Vala caught and killed", "death")

    st.step("collapse", "The Romans are overrun", "Final stage",
            """The Germanic warriors then stormed the field and cut down the disintegrating Roman forces. Varus
            took his own life, and many officers were said to have fallen on their swords. Velleius reports
            that the prefect Ceionius surrendered and later took his own life, while the prefect Eggius died
            leading his men. Estimates of the Roman dead run from 15,000 or 16,000 to 20,000. Tacitus wrote
            that many officers were sacrificed in Germanic religious rites. Others were ransomed, and some
            common soldiers appear to have been enslaved.""")
    st.put("ger-angri", at=P(150, -30), facing=0, width=900, depth=120, state="engaged", move="charge")
    st.put("ger-bructeri", at=P(900, 40), state="engaged", move="charge")
    st.put("ger-cherusci", at=P(-400, 40), state="engaged", move="charge")
    st.put("rom-leg", state="destroyed")
    st.put("rom-aux", state="destroyed")
    st.put("rom-baggage", state="captured", by="german")
    st.put("varus", state="killed")
    st.note(P(450, 120), "Varus takes his own life", "death")

    st.step("aftermath", "Three legions lost", "After the battle",
            """Three legions, the XVII, XVIII and XIX, ceased to exist and their numbers were never used again.
            According to Suetonius, Augustus was so shaken that he cried out for Varus to give him back his
            legions. Arminius sent Varus's head to Maroboduus of the Marcomanni with an offer of alliance, but
            the king refused and sent it on to Rome for burial. Tiberius took effective control, three legions
            were sent to the Rhine to replace the lost ones, and Rome later struck back, but the Rhine became
            the border between the empire and the rest of Germania.""")
    st.put("ger-angri", state="ready")
    st.put("ger-bructeri", state="ready")
    st.put("ger-cherusci", state="ready")
    st.put("arminius", at=P(100, -200), facing=0)
    st.note(P(100, 400), "Coins and sling bolts found 1987", "event")

    units = [
        {"id": "rom-leg", "side": "roman", "kind": "heavy_infantry", "label": "XVII, XVIII, XIX legions", "strength": "c. 15,000"},
        {"id": "rom-aux", "side": "roman", "kind": "light_infantry", "label": "Roman auxiliaries", "strength": "c. 4,500"},
        {"id": "rom-baggage", "side": "roman", "kind": "baggage", "label": "Baggage train"},
        {"id": "rom-cav", "side": "roman", "kind": "cavalry", "label": "Cavalry under Vala"},
        {"id": "varus", "side": "roman", "kind": "commander", "label": "Varus"},
        {"id": "camp", "side": "roman", "kind": "camp", "label": "Roman camp"},
        {"id": "ger-angri", "side": "german", "kind": "infantry", "label": "Angrivarii at the wall", "strength": "c. 5,000"},
        {"id": "ger-bructeri", "side": "german", "kind": "infantry", "label": "Bructeri", "strength": "c. 8,000"},
        {"id": "ger-cherusci", "side": "german", "kind": "infantry", "label": "Cherusci", "strength": "c. 8,000"},
        {"id": "ger-cav", "side": "german", "kind": "cavalry", "label": "Germanic horsemen"},
        {"id": "arminius", "side": "german", "kind": "commander", "label": "Arminius"},
    ]
    return st.doc(
        slug="battle-of-the-teutoburg-forest", kind="battle",
        entity={"name": "Battle of the Teutoburg Forest", "wikidata": "Q87779"},
        title="Battle of the Teutoburg Forest", date_label="8-11 September 9 AD", year=9,
        intro="""In September of 9 AD a Roman force under the governor Publius Quinctilius Varus was ambushed and
        destroyed in the forests of north-western Germany by a coalition of Germanic tribes led by Arminius, a
        Cherusci noble who had served Rome and held citizenship. Varus was leading three legions and their
        auxiliaries from summer quarters near the Weser back toward the Rhine, by a route Arminius had
        suggested. After a brief raid on the strung-out column, a downpour and a night march, the army was caught on a narrow strip
        at Kalkriese between the hill and the bog, before a wall that the Germans had built. The disaster
        brought Augustus's expansion to an abrupt end and dissuaded Rome from pursuing the conquest of
        Germania.""",
        outcome="A decisive Germanic victory: three Roman legions destroyed, and the Rhine became the border between the Roman Empire and the rest of Germania.",
        uncertainty="""The battle is placed only possibly near Kalkriese; on the strength of the finds there,
        including coins countermarked VAR, Kalkriese is taken to be the scene of an event of the battle. Apart from the muster on 7 September and
        the raid on 8 September, the phases of the fight are not dated within the span of 8 to 11 September.
        The route taken, the places of the muster and of the camp, the timing of the night march, the
        line of Vala's flight and the order of events along the 15 to 20 km column are reconstructions, and the road line, wall course, bog outline and positions
        east of the pass are conjectural. Roman strength: estimates generally range from 20,000 to 30,000;
        the three legions and nine auxiliary units would have had about 15,000 and 4,500 men at full
        strength, before winter attrition; McNally reckons some 17,000 combatants at the start of the
        campaign, probably fewer by the time of the battle. Roman dead are put at 15,000 to 20,000 in one unattributed estimate and 16,000 to 20,000
        in another. Germanic strength: Murdoch suggests 25,000; Wells gives a range of 17,000 to 100,000 but
        suggests about 18,000 at the final stage; Delbrück 20,000 to 30,000. The tribal contingents
        (Angrivarii 5,000, Bructeri and Cherusci 8,000 each) are unattributed figures. Of the ancient
        writers, Velleius Paterculus was a contemporary and Cassius Dio wrote in the Severan era.""",
        sources=[{"title": "Battle of the Teutoburg Forest - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_the_Teutoburg_Forest", "kind": "web"}],
        sides=[
            {"id": "roman", "name": "Roman Empire", "color": "#b91c1c", "polity": {"name": "Roman Empire", "wikidata": "Q2277"},
             "commanders": [{"name": "Publius Quinctilius Varus", "wikidata": "Q214765", "role": "governor of Germania"}],
             "strength": "est. 20,000-30,000 (McNally: c. 17,000 combatants at the campaign's start)",
             "losses": "est. 15,000 or 16,000 to 20,000 killed"},
            {"id": "german", "name": "Germanic coalition", "color": "#15803d", "polity": {"name": "Germanic peoples", "wikidata": "Q22633"},
             "commanders": [{"name": "Arminius", "wikidata": "Q68880", "role": "Cherusci leader"}],
             "strength": "est. 18,000-30,000", "losses": "unknown"},
        ],
        units=units,
        terrain=[
            {"id": "wiehen", "kind": "ridge", "label": "Kalkriese Hill and Wiehen Hills", "line": WIEHEN},
            {"id": "bog", "kind": "marsh", "label": "Great Bog", "area": BOG, "conjectural": True},
            {"id": "forest", "kind": "woods", "label": "Forested hillside", "area": FOREST, "conjectural": True},
            {"id": "road", "kind": "road", "label": "Sandy road", "line": ROAD, "conjectural": True},
            {"id": "wall", "kind": "wall", "label": "Germanic turf wall", "line": WALL, "conjectural": True},
            {"id": "kalkriese", "kind": "village", "label": "Kalkriese", "at": KALKRIESE},
        ],
    )
