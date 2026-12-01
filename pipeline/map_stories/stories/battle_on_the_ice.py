"""Battle on the Ice, 5 April 1242 - map story builder.

Anchors: ANCHOR is the Wikidata P625 point (27.5, 58.2333) on Lake Peipus; Samolva village, Gdov, Pskov,
Izborsk and Tartu from `places`. Raven's Rock/Uzmen has no located point, so the Novgorod line is a
conjectural placement on the ice off the eastern shore, facing west; the Livonian army comes from the
west (Dorpat side) facing east. Pursuit runs north-west toward the Subol (north-western) shore (Novgorod First Chronicle).
All field positions and block sizes are conjectural; the sources give no layout.

SUPPORT:
prelude: Battle on the Ice > Background
rus-position: Battle on the Ice > Accounts in primary sources; Background
crusader-advance: Battle on the Ice > Accounts in primary sources
archers: Battle on the Ice > Accounts in primary sources
wedge: Battle on the Ice > Accounts in primary sources; Scholarly reconstructions of the battle
holding: Battle on the Ice > Scholarly reconstructions of the battle
wings: Battle on the Ice > Scholarly reconstructions of the battle
rout: Battle on the Ice > Scholarly reconstructions of the battle; Accounts in primary sources
pursuit: Battle on the Ice > Accounts in primary sources
aftermath: Battle on the Ice > Accounts in primary sources; lead
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (27.5, 58.23333)  # P625; the replay is framed on open ice a few km north of it
P = local_frame((27.50, 58.345))
SAMOLVA = (27.62517, 58.29151)
GDOV = (27.81536, 58.74307)
PSKOV = (28.33435, 57.81739)
IZBORSK = (27.86168, 57.71039)
TARTU = (26.729, 58.37795)


def build() -> dict:
    st = Story()
    st.step("prelude", "Alexander waits on Lake Peipus", "Spring 1242",
        """After retaking Votia and Pskov in 1241, Alexander carried the war into Estonian-German territory. In spring 1242 the crusaders defeated a detachment of his army about 20 kilometres south of Dorpat, and Alexander then took up a position at Lake Peipus. The Brothers of the Livonian Order, joined by the bishop's men, decided to attack him. His brother Andrey Yaroslavich, who had joined his Suzdalian forces with Alexander's in 1241, was with him. The battle lines are reconstructed.""",
        light="day")
    st.put("alexander-druzhina", at=P(1750, 0), facing=270, width=260, depth=30, label="Alexander's druzhina", conjectural=True)
    st.put("andrey-druzhina", at=P(1750, 330), facing=270, width=200, depth=30, label="Andrey's Vladimir men", conjectural=True)
    st.put("novgorod-militia", at=P(1500, 0), facing=270, width=420, depth=40, label="Novgorod militia", conjectural=True)
    st.put("rus-archers", at=P(1400, 0), facing=270, width=380, depth=10, label="Rus archers", conjectural=True)
    st.put("knights", at=P(-2300, 0), facing=90, width=120, depth=70, shape="wedge", label="Order and Dorpat knights", conjectural=True)
    st.put("estonians", at=P(-2480, 0), facing=90, width=300, depth=40, label="Estonian infantry", strength_n=1000, conjectural=True)
    st.put("dorpat-men", at=P(-2420, -260), facing=90, width=160, depth=30, label="Bishop's men of Dorpat", conjectural=True)
    st.pin("alexander", "alexander-druzhina")
    st.pin("hermann", "dorpat-men")

    st.step("rus-position", "The Rus line by the Raven's Rock", "Before the clash",
        """The Novgorod First Chronicle says Alexander and the men of Novgorod drew up their forces by the lake, at Uzmen, by the Raven's Rock. The Livonian Rhymed Chronicle notes that the Rus had many archers; their place at the front of the line is reconstructed from its account of the first assault. Nicolle counts about 5,000 Novgorodian fighters in all, including the two princes' retinues and the Novgorod militia. The line's position on the ice off the eastern shore is reconstructed.""")
    st.put("rus-archers", at=P(1330, 0), conjectural=True)
    st.put("novgorod-militia", at=P(1500, 0), conjectural=True)

    st.step("crusader-advance", "The Livonian wedge rides out", "5 April 1242",
        """The Livonians moved east across the ice. The Novgorod chronicle describes the Germans and Estonians riding at the Rus and driving into their army like a wedge. The Rhymed Chronicle admits that the bishop's men who joined the Brothers brought too few people, and that the Brothers' army was also too small. Nicolle puts the crusader strength at about 2,600, of which 1,000 were Estonian infantry.""")
    st.put("knights", at=P(-300, 0), move="advance", conjectural=True)
    st.put("estonians", at=P(-480, 0), move="advance", conjectural=True)
    st.put("dorpat-men", at=P(-420, -260), move="advance", conjectural=True)

    st.step("archers", "Through the archers", "Opening contact",
        """The Rhymed Chronicle says the battle began with a bold assault, and that the Brothers' banners soon flew in the midst of the archers, with swords heard splitting helmets. It adds that many from both sides fell dead on the grass.""")
    st.put("knights", at=P(1050, 0), move="charge", state="engaged", conjectural=True)
    st.put("rus-archers", at=P(1130, 0), state="engaged", conjectural=True)
    st.put("estonians", at=P(850, 0), move="advance", conjectural=True)
    st.put("dorpat-men", at=P(900, -260), move="advance", conjectural=True)
    st.note(P(1130, 120), "Banners among the archers", "clash", conjectural=True)

    st.step("wedge", "The wedge meets the militia", "Close fighting",
        """In the scholarly reconstruction, the knights and crusaders reached the Rus line but were held up by the infantry of the Novgorod militia, and the momentum of their attack slowed. The fighting was fierce, on the frozen surface of the lake. The Order's men were fewer than the Rus, and the Rhymed Chronicle claims there were easily sixty Rus for every German knight.""")
    st.put("knights", at=P(1330, 0), move="attack", state="engaged", conjectural=True)
    st.put("novgorod-militia", at=P(1500, 0), state="engaged", conjectural=True)
    st.put("estonians", at=P(1180, 0), move="advance", state="engaged", conjectural=True)
    st.put("dorpat-men", at=P(1200, -260), move="advance", state="engaged", conjectural=True)

    st.step("holding", "More than two hours of close fighting", "About two hours later",
        """In the same reconstruction, the close-quarters fighting went on for a little more than two hours. By then the Teutonic and crusader troops were exhausted from the constant struggle on the slippery surface of the frozen lake, and the wings of Alexander's army had not yet entered the battle.""")
    st.put("alexander-druzhina", at=P(1750, 0), conjectural=True)
    st.note(P(1350, 200), "Fighting on slippery ice", "label", conjectural=True)

    st.step("wings", "The Rus wings close in", "After the close fighting",
        """In the scholarly reconstruction, after the long fight Alexander ordered the left and right wings of his army, including cavalry, to enter the battle. The Livonian Rhymed Chronicle says the Brothers' army was completely surrounded, for the Rus had so many troops, and that the Brothers fought well enough but were cut down.""")
    st.put("alexander-druzhina", at=P(1500, -700), facing=315, move="flank", state="engaged", conjectural=True)
    st.put("andrey-druzhina", at=P(1500, 700), facing=225, move="flank", state="engaged", conjectural=True)
    st.put("estonians", state="wavering", conjectural=True)

    st.step("rout", "The crusaders break", "The retreat",
        """The crusaders gave way and fell back across the ice in disorder, and the arrival of fresh cavalry turned the retreat into panic. The Rhymed Chronicle reports twenty Brothers dead and six captured. It adds that some of the Dorpat men escaped, and that the need to flee saved them.""")
    st.put("knights", at=P(900, 0), move="retreat", state="routed", conjectural=True)
    st.put("estonians", at=P(700, 0), move="rout", state="routed", conjectural=True)
    st.put("dorpat-men", at=P(500, -400), move="retreat", state="routed", conjectural=True)
    st.put("alexander-druzhina", at=P(1100, -500), move="pursuit", state="engaged", conjectural=True)
    st.put("andrey-druzhina", at=P(1100, 500), move="pursuit", state="engaged", conjectural=True)

    st.step("pursuit", "Chase across the lake", "The pursuit",
        """The Novgorod First Chronicle says the Rus fought the enemy during the pursuit on the ice, seven versts short of the Subol shore, the north-western shore of the lake. Countless Estonians fell, along with 400 Germans, and the Rus took fifty prisoners to Novgorod. The chronicle gives these figures for the dead; the Rhymed Chronicle's own figure for the Order is much lower.""")
    st.put("knights", at=P(-1800, 800), move="rout", conjectural=True)
    st.put("estonians", at=P(-1600, 950), move="rout", conjectural=True)
    st.put("dorpat-men", at=P(-1500, 300), move="rout", conjectural=True)
    st.put("alexander-druzhina", at=P(-900, 300), move="pursuit", conjectural=True)
    st.put("andrey-druzhina", at=P(-900, 1150), move="pursuit", conjectural=True)
    st.note(P(-2500, 1300), "Pursuit ends about 7 versts from the Subol shore", "label", conjectural=True)

    st.step("aftermath", "Peace and prisoners", "After the battle",
        """Peace was agreed, prisoners were exchanged and the Livonian troops withdrew. The Laurentian chronicle credits Andrey, sent by his father Grand Prince Yaroslav, with helping Alexander defeat the Germans at the lake beyond Pskov, and says Andrey went home with honour. Russian historiography has traditionally seen the battle as significant for the balance of power between Western Catholicism and Eastern Orthodoxy, but whether it was a crusade, and so a significant defeat for the Catholic side, is disputed. Anti Selart holds that the crusades were not an attempt to conquer Rus, though they were still an attack on Novgorod's territory.""")
    st.note(P(1400, -200), "Livonians withdraw; peace made", "event", conjectural=True)

    return st.doc(slug="battle-on-the-ice", kind="battle", entity={"name": "Battle on the Ice", "wikidata": "Q14689"},
        title="Battle on the Ice", date_label="5 April 1242", year=1242,
        intro="""On 5 April 1242 the army of Novgorod and Vladimir-Suzdal under Prince Alexander Yaroslavich, later called Nevsky, met the forces of the Livonian Order and the bishopric of Dorpat on the frozen Lake Peipus. The Livonians were led by Bishop Hermann of Dorpat. The origins of the conflict are unclear and disputed: an influential tradition links it to three earlier clashes, the alleged Battle of the Neva in July 1240, the Izborsk and Pskov campaign of September 1240 and the Votia campaign of winter 1240-1241. In 1241 Alexander retook Votia and Pskov and carried the war into Estonian-German territory. The Livonian Rhymed Chronicle, the Novgorod First Chronicle and the Laurentian chronicle tell the story differently; the Novgorod chronicle has the pursuit on the ice, and the claim that the battle itself was fought on the ice first appears in the later Life of Alexander Nevsky. The Rus won, and peace followed.""",
        outcome="Novgorod-Vladimir victory; peace was agreed, prisoners were exchanged and the Livonian troops withdrew.",
        uncertainty="""Strengths vary widely among scholars: from 200 to 400 up to as many as 1,800 on the Livonian side, and from 400 to 800 up to as many as 6,000 or 7,000 on the Rus side. Nicolle (1996) gives about 2,600 crusaders and about 5,000 Rus. Casualty figures differ by source: the Rhymed Chronicle has 20 Brothers killed and 6 captured; the Novgorod First Chronicle has 400 Germans killed, 50 taken, and countless Estonians dead. Every position on the ice, the block sizes and the wing manoeuvre are reconstructed. The accounts also differ on the ground: the Rhymed Chronicle has many from both sides falling dead on the grass, the Novgorod First Chronicle puts the pursuit on the ice, and the Life of Alexander Nevsky, whose earliest redaction Donald Ostrowski dates to the mid-15th century, is the first to claim that the battle itself took place on the ice.""",
        sources=[{"title": "Battle on the Ice - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_on_the_Ice", "kind": "web"}],
        sides=[
            {"id": "rus", "name": "Novgorod and Vladimir-Suzdal", "color": "#b91c1c",
             "polity": {"name": "Novgorod Republic", "wikidata": "Q151536"},
             "commanders": [{"name": "Alexander Nevsky", "wikidata": "Q174044", "role": "Prince of Novgorod"},
                            {"name": "Andrey Yaroslavich", "wikidata": "Q472739", "role": "Vladimir-Suzdal contingent"}],
             "strength": "Nicolle: about 5,000", "losses": "No exact figures"},
            {"id": "liv", "name": "Livonian Order and Dorpat", "color": "#1d4ed8",
             "polity": {"name": "Livonian Order", "wikidata": "Q29140"},
             "commanders": [{"name": "Hermann of Dorpat", "wikidata": "Q387129", "role": "Bishop of Dorpat"}],
             "strength": "Nicolle: about 2,600", "losses": "Rhymed Chronicle: 20 knights killed, 6 captured; Novgorod First Chronicle: 400 Germans killed, 50 captured, countless Estonians killed"},
        ],
        units=[
            {"id": "alexander-druzhina", "side": "rus", "kind": "heavy_cavalry", "label": "Alexander's druzhina"},
            {"id": "andrey-druzhina", "side": "rus", "kind": "heavy_cavalry", "label": "Andrey's Vladimir men"},
            {"id": "novgorod-militia", "side": "rus", "kind": "infantry", "label": "Novgorod militia"},
            {"id": "rus-archers", "side": "rus", "kind": "archers", "label": "Rus archers"},
            {"id": "alexander", "side": "rus", "kind": "commander", "label": "Alexander Nevsky"},
            {"id": "knights", "side": "liv", "kind": "heavy_cavalry", "label": "Order and Dorpat knights"},
            {"id": "estonians", "side": "liv", "kind": "infantry", "label": "Estonian infantry", "strength": "1,000"},
            {"id": "dorpat-men", "side": "liv", "kind": "heavy_cavalry", "label": "Bishop's men of Dorpat"},
            {"id": "hermann", "side": "liv", "kind": "commander", "label": "Hermann of Dorpat"},
        ],
        terrain=[
            {"id": "samolva", "kind": "village", "label": "Samolva", "at": list(SAMOLVA)},
            {"id": "subol", "kind": "label", "label": "Towards the Subol (north-western) shore", "at": list(P(-5000, 3500)), "conjectural": True},
            {"id": "ice", "kind": "label", "label": "Frozen Lake Peipus", "at": list(P(0, -1100)), "conjectural": True},
            {"id": "approach", "kind": "label", "label": "Livonian approach from Dorpat", "at": list(P(-3300, -500)), "conjectural": True},
            {"id": "raven", "kind": "label", "label": "Raven's Rock (reconstructed)", "at": list(P(7000, 300)), "conjectural": True},
        ])
