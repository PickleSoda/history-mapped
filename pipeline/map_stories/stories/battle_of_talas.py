"""Battle of Talas, July 751 - map story builder.

Anchors: Taraz city (71.352, 42.878, OSM) and the Talas river course (OSM, near Taraz). The
field is believed to lie near Taraz (Wikipedia, Location); the exact ground is unconfirmed, so
all positions are conjectural reconstructions. Orientation: the Chinese account has the Tang
fall back to Taraz after the first clash and later retreat east across the Tian Shan, so the
field (FIELD) is set about 7 km west of the river anchor: Abbasids hold the west side facing
east; Tang and Karluks face west with Taraz and their camp behind them (east). The flight,
ambush and pursuit run onto the hills east of the river. The Chinese account (Tongdian, Old Book of
Tang as summarised on Wikipedia) gives the sequence; Arab sources differ on Karluk loyalty.
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (71.41126, 42.88584)
FIELD = tuple(offset(ANCHOR, -7000, 0))
P = local_frame(FIELD)
TARAZ = (71.35199, 42.87784)

RIVER = [[71.54223, 42.80852], [71.53367, 42.82447], [71.41126, 42.88584],
         [71.4793, 42.97462], [71.51933, 42.99298]]


def pt(e, n):
    return P(e, n)


def build() -> dict:
    st = Story()
    C = True

    st.step("approach", "Two armies converge", "Spring-summer 751", """
        A quarrel over Tashkent drew the Tang protectorate and the Abbasid commander at Samarkand into the
        same valley. Gao Xianzhi, returning over the Pamirs, learned that an Arab army meant to threaten the
        Four Garrisons of Anxi, and turned back with Tang troops and a large Karluk contingent. Reinforcements
        from Abu Muslim reached Ziyad ibn Salih in May. The Chinese account places the meeting on the south
        bank of the Talas near Taraz; the exact ground is unknown.""")
    st.put("b-tang-inf", at=pt(5200, -600), facing=270, width=700, depth=40, conjectural=C)
    st.put("b-karluk", at=pt(5200, 900), facing=270, width=900, depth=40, conjectural=C)
    st.put("a-main", at=pt(-5200, 200), facing=90, width=900, depth=60, conjectural=C)
    st.side_move("b", "march", [pt(10500, -300), pt(5200, -100)], "Gao Xianzhi turns back")
    st.side_move("a", "march", [pt(-9000, 100), pt(-5200, 200)], "Ziyad's army from Samarkand")

    st.step("vanguard", "The Arab vanguard digs in", "July 751", """
        The Arab advance guard under Sa'd ibn Hamid sighted the Tang army first. Rather than fight in the open
        it dug trenches and formed a dense block of shield and spear, and held it while the Tang pressed.
        This bought time for the main body under Ziyad to come up.""")
    st.put("a-vanguard", at=pt(-1500, 100), facing=90, width=500, depth=60, state="engaged", conjectural=C)
    st.put("b-tang-inf", at=pt(1100, -300), facing=270, width=600, depth=40, move="advance", conjectural=C)
    st.put("b-karluk", at=pt(1300, 900), facing=270, width=800, depth=40, move="advance", conjectural=C)
    st.put("b-crossbow", at=pt(900, -300), facing=270, width=500, depth=15, conjectural=C)
    st.put("a-main", at=pt(-3500, 200), move="advance", conjectural=C)

    st.step("taraz", "Ziyad arrives; the Tang fall back", "July 751", """
        When Ziyad's main army reached the field, the Tang forces could no longer press the vanguard and
        withdrew toward Taraz. By the Chinese account the main fighting lasted five
        days.""")
    st.put("a-main", at=pt(-1500, 350), facing=90, width=900, depth=60, move="advance", conjectural=C)
    st.put("a-vanguard", at=pt(-1500, -300), facing=90, width=400, depth=60, conjectural=C)
    st.put("a-archers", at=pt(-1200, 100), facing=90, width=500, depth=15, conjectural=C)
    st.put("b-tang-inf", at=pt(1700, -300), move="retreat", state="ready", conjectural=C)
    st.put("b-crossbow", at=pt(1450, -300), move="retreat", conjectural=C)
    st.put("b-karluk", at=pt(1800, 900), move="retreat", conjectural=C)

    st.step("ranged", "Three days of arrows", "Days 1-3", """
        For the first three days the pattern repeated. The Tang attacked first from the front, and their
        archers and crossbowmen did heavy damage to the Arab archers, with better accuracy and the greater
        range of their crossbows.""")
    st.put("b-tang-inf", at=pt(700, -300), move="advance", state="engaged", conjectural=C)
    st.put("b-crossbow", at=pt(450, -300), move="advance", state="engaged", conjectural=C)
    st.put("a-main", state="engaged")
    st.put("a-archers", state="engaged")
    st.fire("b-crossbow", pt(-1000, -100), "Crossbow volleys")
    st.note(pt(-200, -500), "Tang crossbows outrange Arab archers", "clash", conjectural=C)

    st.step("stalemate", "Stalemate, days 4-5", "Days 4-5", """
        Neither side could break the other. Both formed shield walls of infantry with archers shooting
        from behind, and now and then cavalry charged in an effort to burst through. Gao's armoured
        horse and the Arab riders probed the lines without result. The Chinese account counts five days
        of this fighting before the decisive moment.""")
    st.put("b-cav", at=pt(1500, -1100), facing=270, width=400, depth=40, conjectural=C)
    st.put("a-cav", at=pt(-1700, -1000), facing=90, width=400, depth=40, conjectural=C)
    st.put("b-cav", at=pt(-100, -900), move="charge", state="engaged", conjectural=C)
    st.put("a-cav", at=pt(-500, -850), move="charge", state="engaged", conjectural=C)
    st.note(pt(-300, -900), "Cavalry charges fail to break through", "clash", conjectural=C)

    st.step("defection", "The Karluks change sides", "Day 5", """
        On the fifth day the Karluks, about two thirds of Gao's army by the Chinese count, turned on their
        employers. The 13th-century historian al-Dhahabi instead makes them Abbasid allies from the start,
        and the historian Filippo Donvito suggests they were biding their time to be rid of their Chinese
        overlords. In the Chinese account the Karluks now attacked the Tang army from the rear.""")
    st.put("b-karluk", at=pt(2100, 0), facing=270, width=800, depth=40, move="flank", state="engaged",
           via=[pt(1500, 1200)], conjectural=C)
    st.note(pt(1500, 1300), "Karluks swing around the Tang rear", "event", conjectural=C)

    st.step("encirclement", "Struck front and rear", "Day 5", """
        With the Karluks hitting the rear while the main Abbasid forces attacked from the front, the Tang
        army was caught between two forces. Gao's troops held out until nightfall.""")
    st.put("a-main", at=pt(-300, 350), move="attack", conjectural=C)
    st.put("a-vanguard", at=pt(-300, -300), move="attack", state="engaged", conjectural=C)
    st.put("b-tang-inf", at=pt(1100, -200), state="engaged", conjectural=C)
    st.put("b-crossbow", at=pt(900, -200), state="wavering", conjectural=C)
    st.put("b-cav", at=pt(500, -700), state="wavering", conjectural=C)
    st.put("b-karluk", at=pt(1900, -100), move="attack", conjectural=C)
    st.note(pt(1500, -200), "Tang hold until nightfall", "clash", conjectural=C)

    st.step("camp", "Night: retreat to camp", "Night, day 5", """
        At nightfall Gao got back to his camp with some of his Tang regulars. He wanted to fight again the
        next day, but his lieutenant Li Siye persuaded him that this would lead to their complete
        destruction. The camp location is a reconstruction.""")
    st.put("b-camp", at=pt(3600, -200), facing=270, conjectural=C)
    st.put("b-tang-inf", at=pt(3300, -300), move="retreat", state="wavering", conjectural=C)
    st.put("b-crossbow", at=pt(3100, -300), move="retreat", state="wavering", conjectural=C)
    st.put("b-cav", at=pt(3500, -800), move="retreat", conjectural=C)
    st.put("a-main", at=pt(1200, 300), move="pursuit", state="ready", conjectural=C)
    st.put("a-vanguard", at=pt(1200, -300), move="pursuit", state="ready", conjectural=C)
    st.put("b-karluk", at=pt(1700, 500), state="ready", conjectural=C)

    st.step("flight", "Retreat toward the mountains", "Next morning", """
        The next morning the Tang forces began to retreat eastward across the Tian Shan, and the Arab
        army pursued them. One account has Li Siye serving as the rearguard.""")
    st.put("b-tang-inf", at=pt(14800, 200), move="march", conjectural=C)
    st.put("b-crossbow", at=pt(14400, 200), move="march", conjectural=C)
    st.put("b-cav", at=pt(13900, 100), move="march", conjectural=C)
    st.put("a-main", at=pt(11500, 300), move="pursuit", conjectural=C)
    st.put("a-vanguard", at=pt(11500, -300), move="pursuit", conjectural=C)

    st.step("ambush", "Ferghana strikes the column", "During the retreat", """
        While the column was crossing the mountains, its former Ferghanese allies attacked it
        suddenly. Li Siye led the remaining armoured cavalry to cut a way through the encirclement. Gao
        and many officers escaped this way, but most of the rank and file were captured. In the Chinese
        account, fewer than 2,000 of an estimated 10,000 or 20,000 Tang troops made it back to Tang
        territory in Central Asia.""")
    st.put("b-ferghana", at=pt(17200, 600), facing=270, width=500, depth=40, conjectural=C)
    st.put("b-tang-inf", at=pt(16400, 100), move="march", state="engaged", conjectural=C)
    st.put("b-crossbow", at=pt(16100, 100), move="march", state="captured", by="a", conjectural=C)
    st.put("b-cav", at=pt(18000, -200), move="charge", state="engaged", facing=90, conjectural=C)
    st.note(pt(17000, 300), "Li Siye cuts a path out", "clash", conjectural=C)

    st.step("pursuit", "Pursuit and its cost", "After the ambush", """
        The Arab army pressed the pursuit. Li Siye, reproached by Duan Xiushi, turned and inflicted
        heavy losses on the pursuers, but the Tang position in Transoxiana was gone. The Tongdian puts
        Tang dead at 30,000 and the Old Book of Tang at 20,000; al-Maqdisi and Ibn al-Athir give 45,000
        to 50,000 killed and 20,000 to 25,000 captured.""")
    st.put("a-main", at=pt(14200, 300), move="pursuit", state="engaged", conjectural=C)
    st.put("a-vanguard", at=pt(14200, -300), move="pursuit", state="engaged", conjectural=C)
    st.put("b-cav", at=pt(15900, -200), move="attack", facing=270,
           state="engaged", conjectural=C)
    st.put("b-ferghana", state="ready", conjectural=C)

    return st.doc(
        slug="battle-of-talas", kind="battle",
        entity={"name": "Battle of Talas", "wikidata": "Q492415"},
        title="Battle of Talas", date_label="July 751", year=751,
        intro=("In July 751 an Abbasid army under Ziyad ibn Salih met the Tang army of Gao Xianzhi near the "
               "Talas river, in the region of present-day Taraz on the Kazakh-Kyrgyz border. The clash grew out "
               "of a dispute over Tashkent and the contest for the Silk Road in Transoxiana. Gao had Tang "
               "troops and a large Karluk contingent; Ziyad had been reinforced by Abu Muslim in May. After "
               "several days of inconclusive archery and shield-wall fighting, the Karluks turned on the Tang "
               "rear, and the Tang army broke. Its survivors fled east through the mountains and were harried "
               "by their former Ferghanese allies on the way."),
        outcome=("Abbasid victory: Tang influence in Transoxiana ended, and the westward Tang expansion "
                 "stopped."),
        uncertainty=("The exact field is unconfirmed; it is believed to lie near Taraz, and all deployments are "
                     "reconstructions. Another account has Gao reach the town of Atlakh, in the modern "
                     "Talas region of Kyrgyzstan, near the city of Talas. Numbers vary widely: Chinese sources "
                     "give the Abbasids 200,000 and Gao 10,000 Tang infantry with 20,000 Karluk mercenaries "
                     "(other Chinese figures run 10,000-20,000 Tang soldiers and 20,000-30,000 Karluks); Arab "
                     "sources give the Chinese 100,000; modern estimates are about 30,000 a side. Sources "
                     "disagree on whether the Karluks defected or were Abbasid allies, and Arab sources claim "
                     "Gao was killed, though he lived until 756. Another account tells the escape differently: "
                     "Li Siye, as rearguard, kept the path open while allied Ferghanese troops crowded it, "
                     "battering their soldiers and livestock with a staff and killing many. The battle's weight is also "
                     "debated: one view sees it as deciding that Islamic rather than Chinese civilization would "
                     "prevail in Transoxiana, another as a border skirmish after which borders barely changed "
                     "and relations soon returned to normal."),
        sources=[{"title": "Battle of Talas - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Talas",
                  "kind": "web"}],
        sides=[
            {"id": "a", "name": "Abbasid Caliphate and allies", "color": "#111827",
             "polity": {"name": "Abbasid Caliphate", "wikidata": "Q12536"},
             "commanders": [{"name": "Ziyad ibn Salih", "role": "field commander"},
                            {"name": "Abu Muslim", "wikidata": "Q335210", "role": "sent reinforcements"}],
             "strength": "c. 30,000 (modern estimate); 200,000 in Chinese sources", "losses": "Unknown"},
            {"id": "b", "name": "Tang dynasty and allies", "color": "#b91c1c",
             "polity": {"name": "Tang dynasty", "wikidata": "Q9683"},
             "commanders": [{"name": "Gao Xianzhi", "wikidata": "Q708541", "role": "commander"},
                            {"name": "Li Siye", "wikidata": "Q6129800", "role": "lieutenant"},
                            {"name": "Duan Xiushi", "wikidata": "Q5310279", "role": "officer"}],
             "strength": "c. 30,000: 10,000 Tang infantry and 20,000 Karluks (Chinese sources); 100,000 in Arab sources",
             "losses": "20,000-30,000 killed (Chinese sources); 45,000-50,000 killed and 20,000-25,000 captured (Arab sources)"},
        ],
        units=[
            {"id": "a-vanguard", "side": "a", "kind": "heavy_infantry", "label": "Sa'd's entrenched vanguard"},
            {"id": "a-main", "side": "a", "kind": "infantry", "label": "Ziyad's main army"},
            {"id": "a-archers", "side": "a", "kind": "archers", "label": "Arab archers"},
            {"id": "a-cav", "side": "a", "kind": "cavalry", "label": "Arab cavalry"},
            {"id": "b-tang-inf", "side": "b", "kind": "infantry", "label": "Tang infantry", "strength": "c. 10,000"},
            {"id": "b-crossbow", "side": "b", "kind": "crossbowmen", "label": "Tang crossbowmen"},
            {"id": "b-cav", "side": "b", "kind": "heavy_cavalry", "label": "Tang armoured cavalry"},
            {"id": "b-karluk", "side": "b", "kind": "light_cavalry", "label": "Karluk contingent", "strength": "c. 20,000"},
            {"id": "b-ferghana", "side": "b", "kind": "cavalry", "label": "Ferghanese ambushers"},
            {"id": "b-camp", "side": "b", "kind": "camp", "label": "Tang camp"},
        ],
        terrain=[
            {"id": "talas", "kind": "river", "label": "Talas river", "line": RIVER},
            {"id": "taraz", "kind": "city", "label": "Taraz", "at": list(TARAZ)},
            {"id": "tianshan", "kind": "ridge", "label": "Tian Shan foothills", "conjectural": True,
             "line": [list(offset(ANCHOR, 12500, -6000)), list(offset(ANCHOR, 12800, 0)),
                      list(offset(ANCHOR, 12500, 6000))]},
            {"id": "road", "kind": "road", "label": "Road east", "conjectural": True,
             "line": [list(offset(ANCHOR, -5000, -300)), list(offset(ANCHOR, 2000, -300)),
                      list(offset(ANCHOR, 8000, 100)),
                      list(offset(ANCHOR, 12500, 200))]},
        ],
    )
