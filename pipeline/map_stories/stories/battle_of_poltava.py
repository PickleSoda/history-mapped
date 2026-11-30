"""Battle of Poltava, 8 July 1709 (Gregorian; 27/28 June by the Old Style and Swedish calendars) - map story builder.

Anchors: ANCHOR = Wikidata P625 / Yakovtsi (34.55278, 49.63139), taken as the Russian fortified camp; Poltava town
(34.5508, 49.5897, OSM) about 4.6 km south, the Swedish siege lines. Redoubt T (six across the corridor, four
running toward the camp), the Yakovetski wood (east) and Budyschenski wood (south-west) per Wikipedia 'Prelude';
exact fort positions, the Vorskla bank and the woods' outlines are conjectural (OSM has no named woods here).
Orientation: Swedes come from the south facing north in the night; the Russian camp lies north; Swedish wings
bypass the redoubts and halt to the west; in the final fight Swedes face north-east, Russians (from the camp)
face south-west. Sources: Wikipedia 'Battle of Poltava' (Prelude, Battle, Aftermath).
"""
from pipeline.map_stories.geo import arc, bearing, ellipse, mid, offset
from pipeline.map_stories.layout import Story, facing_off, local_frame

ANCHOR = (34.55278, 49.63139)
P = local_frame(ANCHOR)


def L(*pts):
    return [list(p) for p in pts]


def box(x0, y0, x1, y1):
    return [list(P(x0, y0)), list(P(x1, y0)), list(P(x1, y1)), list(P(x0, y1))]


def build() -> dict:
    st = Story()

    st.step("siege", "The siege and the fortified camp", "May to June 1709", """
        Charles XII's army, weakened by a savage winter, besieged Poltava from early May. Peter the Great marched to
        relieve it and dug a fortified camp on the Vorskla about four kilometres north of the town. Between the camp
        and the Swedes, the Yakovetski and Budyschenski woods narrowed the approach into a corridor. Peter closed it
        with six redoubts across the gap and ordered four more, so that the ten formed a T and could fire into the
        flank of an advancing attacker. Two were still being built on the morning of the battle; the other eight
        were manned by some 4,000 men, with Menshikov's 10,000 horse behind.
        """)
    st.put("ru-camp", at=P(0, 0), facing=180, label="Russian camp", frame=True)
    st.put("ru-redoubts", at=P(50, -1700), facing=180, width=1100, depth=30, state="ready", conjectural=True)
    st.put("ru-menshikov", at=P(50, -1150), facing=180, width=900, depth=60, conjectural=True)
    st.put("sw-siege", at=P(-143, -4631), facing=0, width=500, depth=50, conjectural=True)
    st.put("sw-baggage", at=P(-4100, -5700), frame=False, conjectural=True)
    st.put("ru-garrison", at=P(-30, -4300), facing=180, width=300, depth=40, frame=True, conjectural=True)

    st.step("night", "The Swedes form in the dark", "Night, c. 2:30 to 4:00", """
        Wounded in the foot, Charles handed command to Field Marshal Rehnskiold. Four infantry columns and six cavalry
        columns were to assemble some 600 metres south of the redoubts and strike before dawn. The infantry stood
        ready by 2:30, but the horse lost their way and came late. Russian working parties at the two nearest redoubts
        were seen, a scouting party under Schlippenbach was spotted and a pistol shot raised the alarm. Surprise was
        gone and the guns too few to batter forts, yet Rehnskiold decided to go in, nearly 4:00 and already growing
        light.
        """, light="night")
    st.put("sw-lewen", at=P(550, -3100), facing=0, width=500, depth=40, state="ready", conjectural=True)
    st.put("sw-roos", at=P(50, -3100), facing=0, width=400, depth=40, state="ready", conjectural=True)
    st.put("sw-ham", at=P(-900, -3150), facing=0, width=400, depth=50, state="ready", conjectural=True)
    st.put("sw-creutz", at=P(1050, -3150), facing=0, width=500, depth=50, state="ready", conjectural=True)
    st.put("sw-charles", at=P(-150, -3350), facing=0, conjectural=True)
    st.pin("sw-charles", "sw-roos")
    st.put("sw-baggage", frame=False)

    st.step("redoubts", "Roos storms the first redoubts", "c. 4:00 to 4:30", """
        The Swedes advanced at about four. Roos's column overran the first two redoubts and killed every defender,
        but by half past four its attempts on the third had stalled. The orders had been unclear on whether to
        bypass the redoubts or take them in turn, and the Swedish infantry began to split.
        """, light="dawn")
    st.put("sw-roos", at=P(50, -2620), facing=0, width=400, depth=40, move="attack", state="engaged")
    st.put("ru-redoubts", state="engaged")
    st.note(P(50, -2420), "First two redoubts taken, garrisons killed", "clash")

    st.step("bypass", "The wings pass the redoubts", "c. 4:30 to 5:00", """
        On the right, Lewenhaupt's ten battalions bypassed the first four redoubts entirely and advanced to the back
        line, where with the help of cavalry they took some redoubts and passed others. Two of Roos's rear
        battalions joined them. On the left, Hamilton's cavalry and an infantry regiment passed the redoubts and
        charged the Russian cavalry, forcing it back. By five both Swedish wings were past the back line of
        redoubts and Menshikov's cavalry was in retreat.
        """)
    st.put("sw-lewen", at=P(450, -1300), facing=0, move="advance", state="engaged")
    st.put("sw-ham", at=P(-650, -1250), facing=20, move="charge", state="engaged")
    st.put("sw-creutz", at=P(850, -1350), facing=0, move="advance")
    st.put("sw-charles", at=P(-700, -2000), facing=0, move="advance")
    st.put("ru-menshikov", at=P(250, -250), facing=180, move="retreat", state="wavering")
    st.put("ru-cossacks", at=P(-700, 800), facing=180, width=600, depth=60, conjectural=True)
    st.put("ru-garrison", state="ready")

    st.step("halt", "The Swedes halt and wait", "From c. 5:00", """
        Rehnskiold now ordered the cavalry to stop chasing and called Lewenhaupt, already heading for the camp, back
        to the west. The two wings waited for Roos for two hours. Meanwhile the Russians gathered: Menshikov's
        cavalry and Skoropadsky's Cossacks to the north, with thirteen infantry battalions drawn up north of the
        camp and ten south of it, awaiting a Swedish advance. Historians disagree over the order to halt the
        pursuit: von Konow counts it among Rehnskiold's two major mistakes, while others have approved it, since
        Rehnskiold would not risk losing contact with his cavalry at the decisive point.
        """)
    st.put("sw-lewen", at=P(-950, -900), facing=62, move="retreat", state="ready")
    st.put("sw-ham", at=P(-1350, -950), facing=62, move="retreat", state="ready")
    st.put("sw-creutz", at=P(-1300, -1250), facing=62, move="retreat", state="ready")
    st.put("ru-inf", at=P(-100, -150), facing=180, width=1100, depth=40, state="ready", conjectural=True)
    st.put("ru-menshikov", at=P(250, 150), facing=180, state="ready")

    st.step("roos", "Roos is cut off and surrenders", "c. 6:00 to 9:30", """
        Six battalions, a third of the Swedish infantry, were stuck at the third redoubt. After repeated failed
        assaults Roos led his remaining 1,500 men (of 2,600) into the Yakovetski wood at six. The Russians retook the
        first two redoubts, and around seven ten regiments attacked from two sides. Pushed back toward Poltava, he
        could not reach the Swedish siege works and took refuge in an abandoned fort. He surrendered at 9:30, while
        the main body, unaware, still waited for him.
        """, light="day")
    st.put("ru-redoubts", state="ready")
    st.put("sw-roos", at=P(500, -3300), facing=180, move="retreat", via=(P(1250, -2350),), state="captured", by="ru", width=250)
    st.note(P(500, -3150), "Roos surrenders, c. 9:30", "capture")
    st.note(P(1500, -1650), "Yakovetski wood", "label")

    st.step("russian-advance", "Peter leads the army out", "c. 9:00", """
        With the Swedes still waiting, Peter marched 42 battalions, some 22,000 men, out of the camp, supported by
        55 three-pounders and 32 guns on the camp's ramparts. Ten dragoon regiments under Bauer formed on the Russian
        right and six under Menshikov on the left. Facing them just west of the camp stood about 4,000 Swedish
        infantry in ten battalions with four small guns, and Creutz's cavalry behind. Charles and other Swedish
        officers reported the weather already very hot and humid, the sun hidden by smoke from the Russian guns.
        """)
    st.put("ru-inf", at=P(-250, -450), facing=242, width=1500, depth=40, move="advance", conjectural=True)
    st.put("ru-bauer", at=P(-720, 430), facing=242, width=500, depth=50, conjectural=True)
    st.put("ru-menshikov", at=P(220, -1330), facing=242, width=500, depth=50, move="march", conjectural=True)
    st.put("ru-cossacks", at=P(-900, 1100), facing=200)
    st.put("sw-line", at=P(-1100, -900), facing=62, width=700, depth=30, conjectural=True)
    st.put("sw-lewen", state="hidden")
    st.put("sw-ham", at=P(-1750, -1400), facing=62, width=450, depth=50, state="ready", conjectural=True)
    st.hide("sw-lewen")
    st.put("sw-creutz", at=P(-1500, -1130), facing=62, width=500, depth=50, move="march", conjectural=True)

    st.step("advance", "The Swedish line goes forward", "9:45", """
        At about 9:45 Rehnskiold ordered the line forward. The Russian guns opened at 500 metres and the Russian
        infantry fired from all four ranks at about 50 metres. The Swedes closed to roughly 30 metres, fired one
        volley and attacked with musket and pike. The Russian first line gave way toward its second, and for a
        moment a breakthrough seemed near. It needed Creutz's horse, which could not reform in time.
        """)
    st.put("sw-line", facing_off(st.pl("ru-inf"), depth=30, gap=6, width=700), move="advance", state="engaged")
    st.put("ru-inf", state="engaged")
    st.fire("ru-inf", st.pl("sw-line")["at"], "guns at 500 m")

    st.step("collapse", "The left gives way and the gap opens", "After 9:45", """
        The Russian line was longer than the Swedish one. On the Swedish left the infantry lagged behind the right,
        then threw down their weapons and ran. As the right still pressed on, a gap opened that the Russians filled,
        and the fight turned into a Cannae-like envelopment. Creutz tried to charge on the right but the Russian
        battalions formed hollow squares, while Menshikov's horse rode round the Swedes and struck them from behind.
        """)
    st.put("sw-line", state="routed")
    st.put("sw-creutz", at=P(-120, -880), facing=62, move="charge", state="engaged")
    st.put("ru-menshikov", at=P(-1650, -1500), facing=350, move="flank", state="engaged")
    st.put("ru-bauer", at=P(-1200, 200), facing=242, move="advance")

    st.step("rout", "Rout and retreat into the wood", "Late morning to noon", """
        Nothing organised remained of the Swedish assault. Small groups slipped south through the Budyschenski wood,
        and many more were ridden down or captured. Charles, his litter smashed, gathered what he could, among them
        Creutz's remnants, and withdrew to the wood. The Russians halted at its edge and their guns fell silent. Only
        Cossacks and Kalmyks ranged the open ground beyond.
        """)
    st.put("sw-line", at=P(-1800, -1850), facing=200, move="rout", state="destroyed")
    st.put("sw-creutz", at=P(-1900, -2250), facing=200, move="retreat", state="wavering")
    st.put("sw-charles", at=P(-1950, -2350), facing=200, move="retreat", via=(P(-1000, -1300),))
    st.put("ru-menshikov", at=P(-1150, -1750), facing=220, move="pursuit", state="ready")
    st.put("sw-ham", at=P(-2300, -1600), facing=200, move="rout", state="routed")
    st.put("ru-inf", at=P(-1250, -800), facing=242, move="advance", state="ready")
    st.put("ru-kalmyk", at=P(-1900, -3900), facing=200, width=500, depth=50, conjectural=True)
    st.note(P(-1900, -2000), "Budyschenski wood", "label")

    st.step("exit", "Charles escapes; the army surrenders", "Noon to 11 July", """
        Charles came out of the wood around noon on horseback, shielded by a square of a couple of thousand men, and
        reached the baggage at Pushkaryovka after one o'clock. He left that evening around seven, abandoning the
        siege. Lewenhaupt took the survivors toward the Dnieper but, chased by Russian cavalry and 3,000 Kalmyks,
        surrendered at Perevolochna on 11 July. Charles and Mazepa escaped to Bendery with about 1,500 men (about
        1,000 in another account).
        """)
    st.put("sw-charles", at=P(-3700, -5200), facing=200, move="retreat", frame=False)
    st.put("sw-baggage", frame=False)
    st.put("ru-kalmyk", at=P(-2700, -4900), facing=200, move="pursuit", frame=False)
    st.put("sw-siege", state="routed")

    return st.doc(
        slug="battle-of-poltava", kind="battle", schema=2,
        entity={"name": "Battle of Poltava", "wikidata": "Q152486"},
        title="Battle of Poltava", date_label="8 July 1709 (27 June Old Style)", year=1709,
        intro=("In the spring of 1709 Charles XII's Swedish army, thinned by a brutal winter and cut off from "
               "reinforcement, besieged the fortress of Poltava in Ukraine. Peter the Great came to its relief with "
               "an army of 75,000 to 80,000 men and fortified a camp on the Vorskla four kilometres to the north, "
               "closing the corridor between two woods with a T-shaped system of ten redoubts. A bullet wound kept "
               "Charles on a litter, so Field Marshal Rehnskiold led the dawn assault. Roos and six battalions, a third "
               "of the infantry, were cut off at the redoubts and lost, and the rest, after waiting for them, were beaten in an "
               "open-field fight against a much larger army."),
        outcome=("Decisive Russian victory; the rest of the Swedish army surrendered at Perevolochna on 11 July and "
                 "Charles escaped to the Ottoman Empire."),
        uncertainty=("The positions of the ten redoubts, the woods and the Vorskla bank, and the exact order of the "
                     "Swedish columns, are reconstructions; only the general layout is recorded. The four redoubts "
                     "the Swedish right bypassed first are taken as the stem of the T, pointing toward the Swedes, "
                     "with the six across the corridor as the back line. Dates differ by calendar (27 June Old Style, "
                     "28 June Swedish, 8 July Gregorian). Strengths are uncertain. By spring Charles was left with "
                     "20,000 men and 34 guns, against a relief army of 80,000, or of 75,000 to 80,000. For the "
                     "battle itself one account gives some 23,000 Swedes, many wounded or tied to the siege, against "
                     "some 45,000 Russians; another about 16,000 Swedes and 40,000 Russians; and unattributed "
                     "figures 31,392 on the Swedish side, 16,500 of them in the battle, and 42,660 on the Russian "
                     "side in the battle. Losses, also unattributed, are given as "
                     "9,700 to 12,211 on the Swedish side and 4,635 to 5,953 on the Russian, or as 6,900 Swedes "
                     "killed or wounded and 2,800 captured, against Russian losses of 1,345 men with 3,290 wounded. Charles "
                     "and Mazepa escaped with about 1,500 men in one account and about 1,000 in another. Unit sizes "
                     "and the final-line geometry are conjectural."),
        sources=[{"title": "Battle of Poltava - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Poltava", "kind": "web"}],
        sides=[
            {"id": "sw", "name": "Swedish Empire and Mazepa's Cossacks", "color": "#2563eb",
             "polity": {"name": "Swedish Empire", "wikidata": "Q215443"},
             "commanders": [{"name": "Charles XII", "wikidata": "Q52934", "role": "king, wounded"},
                            {"name": "Carl Gustav Rehnskiold", "wikidata": "Q434380", "role": "field marshal"},
                            {"name": "Adam Ludwig Lewenhaupt", "wikidata": "Q350346", "role": "general"},
                            {"name": "Carl Gustaf Roos", "wikidata": "Q142798", "role": "general"},
                            {"name": "Carl Gustaf Creutz", "wikidata": "Q481580", "role": "cavalry general"}],
             "strength": "16,500 in battle", "losses": "9,700 to 12,211"},
            {"id": "ru", "name": "Tsardom of Russia and allies", "color": "#15803d",
             "polity": {"name": "Tsardom of Russia", "wikidata": "Q186096"},
             "commanders": [{"name": "Peter the Great", "wikidata": "Q8479", "role": "tsar"},
                            {"name": "Alexander Menshikov", "wikidata": "Q156026", "role": "cavalry commander"},
                            {"name": "Ivan Skoropadsky", "wikidata": "Q1349123", "role": "Cossack hetman"}],
             "strength": "42,660 in battle", "losses": "4,635 to 5,953"},
        ],
        units=[
            {"id": "ru-camp", "side": "ru", "kind": "camp", "label": "Russian camp"},
            {"id": "ru-redoubts", "side": "ru", "kind": "infantry", "label": "Redoubt garrisons", "strength": "c. 4,000", "strength_n": 4000},
            {"id": "ru-menshikov", "side": "ru", "kind": "cavalry", "label": "Menshikov's cavalry", "strength": "c. 10,000", "strength_n": 10000},
            {"id": "ru-inf", "side": "ru", "kind": "infantry", "label": "Russian infantry, 42 bns", "strength": "c. 22,000", "strength_n": 22000},
            {"id": "ru-bauer", "side": "ru", "kind": "cavalry", "label": "Bauer's dragoons"},
            {"id": "ru-cossacks", "side": "ru", "kind": "light_cavalry", "label": "Skoropadsky's Cossacks"},
            {"id": "ru-kalmyk", "side": "ru", "kind": "light_cavalry", "label": "Kalmyk auxiliaries", "strength": "c. 3,000", "strength_n": 3000},
            {"id": "ru-garrison", "side": "ru", "kind": "infantry", "label": "Poltava garrison"},
            {"id": "sw-roos", "side": "sw", "kind": "infantry", "label": "Roos's column", "strength": "2,600", "strength_n": 2600},
            {"id": "sw-lewen", "side": "sw", "kind": "infantry", "label": "Lewenhaupt, 10 bns"},
            {"id": "sw-ham", "side": "sw", "kind": "cavalry", "label": "Hamilton's cavalry"},
            {"id": "sw-creutz", "side": "sw", "kind": "cavalry", "label": "Creutz's cavalry"},
            {"id": "sw-line", "side": "sw", "kind": "infantry", "label": "Swedish line, 10 bns", "strength": "c. 4,000", "strength_n": 4000},
            {"id": "sw-charles", "side": "sw", "kind": "commander", "label": "Charles XII"},
            {"id": "sw-siege", "side": "sw", "kind": "infantry", "label": "Siege lines"},
            {"id": "sw-baggage", "side": "sw", "kind": "baggage", "label": "Baggage, Pushkaryovka"},
        ],
        terrain=[
            {"id": "poltava", "kind": "town", "label": "Poltava", "at": list(P(-143, -4631))},
            {"id": "vorskla", "kind": "river", "label": "Vorskla (approx.)", "conjectural": True,
             "line": L(P(2700, -5500), P(2900, -3500), P(2750, -1500), P(3000, 500), P(3400, 2000))},
            {"id": "yakovetski", "kind": "woods", "label": "Yakovetski wood", "conjectural": True,
             "area": ellipse(P(1700, -1800), 700, 900)},
            {"id": "budyschenski", "kind": "woods", "label": "Budyschenski wood", "conjectural": True,
             "area": ellipse(P(-2000, -2500), 800, 900, 20)},
            {"id": "redoubt-cross", "kind": "fortification", "label": "Six redoubts", "conjectural": True,
             "area": box(-500, -1740, 600, -1660)},
            {"id": "redoubt-stem", "kind": "fortification", "label": "Four redoubts", "conjectural": True,
             "area": box(10, -2500, 90, -1740)},
            {"id": "camp-area", "kind": "camp", "label": "Russian camp", "conjectural": True,
             "area": ellipse(P(0, 0), 450, 350)},
        ],
    )
