"""Battle of Talas, July 751 - map story builder.

Anchors: Taraz city (71.352, 42.878, OSM) and the Talas river course (OSM, near Taraz). The
field is believed to lie near Taraz (Wikipedia, Location); the exact ground is unconfirmed, so
all positions are conjectural reconstructions. Orientation: Abbasids hold the west side,
facing east, with Taraz behind them; Tang and Karluks face west from the east, camp behind
(east), and retreat east toward the Tian Shan. The Chinese account (Tongdian, Old Book of
Tang as summarised on Wikipedia) gives the sequence; Arab sources differ on Karluk loyalty.
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (71.41126, 42.88584)
P = local_frame(ANCHOR)
TARAZ = (71.35199, 42.87784)

RIVER = [[71.56892, 42.77864], [71.54223, 42.80852], [71.53367, 42.82447], [71.41126, 42.88584],
         [71.4793, 42.97462], [71.51933, 42.99298]]


def pt(e, n):
    return P(e, n)


def build() -> dict:
    st = Story()
    C = True

    st.step("approach", "Two armies converge", "Spring-summer 751", """
        A quarrel over Tashkent drew the Tang protectorate and the Abbasid governor of Samarkand into the
        same valley. Gao Xianzhi, returning over the Pamirs, learned that an Arab army meant to threaten the
        Four Garrisons of Anxi, and turned back with Tang troops and a large Karluk contingent. Reinforcements
        from Abu Muslim reached Ziyad ibn Salih in May. The Chinese account places the meeting on the south
        bank of the Talas near Taraz; the exact ground is unknown.""")
    st.put("b-tang-inf", at=pt(5200, -600), facing=270, width=700, depth=40, conjectural=C)
    st.put("b-karluk", at=pt(5200, 900), facing=270, width=900, depth=40, conjectural=C)
    st.put("a-main", at=pt(-5200, 200), facing=90, width=900, depth=60, conjectural=C)
    st.side_move("b", "march", [pt(9000, -300), pt(5200, -100)], "Gao Xianzhi turns back")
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
        withdrew toward Taraz. Both sides then settled into positions on either side of the open ground
        between the city and the river, the Arabs to the west and the Tang to the east.""")
    st.put("a-main", at=pt(-1500, 350), facing=90, width=900, depth=60, move="advance", conjectural=C)
    st.put("a-vanguard", at=pt(-1500, -300), facing=90, width=400, depth=60, conjectural=C)
    st.put("a-archers", at=pt(-1200, 100), facing=90, width=500, depth=15, conjectural=C)
    st.put("b-tang-inf", at=pt(1700, -300), move="retreat", state="ready", conjectural=C)
    st.put("b-crossbow", at=pt(1450, -300), move="retreat", conjectural=C)
    st.put("b-karluk", at=pt(1800, 900), move="retreat", conjectural=C)

    st.step("ranged", "Three days of arrows", "Days 1-3", """
        For the first three days the pattern repeated. The Tang attacked from the front, and their
        crossbowmen and archers outshot the Arab bowmen with better accuracy and range. The Arab infantry
        stood behind their shield wall and took the punishment without breaking.""")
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
        employers. Some Arab sources instead make them Abbasid allies from the start, and one modern view
        sees them waiting for a chance to shake off Chinese overlordship. Either way the Tang right
        was now an enemy force standing behind the army.""")
    st.put("b-karluk", at=pt(2100, 0), facing=90, width=800, depth=40, move="flank", state="engaged",
           via=[pt(1500, 1200)], conjectural=C)
    st.note(pt(1500, 1300), "Karluks swing around the Tang rear", "event", conjectural=C)

    st.step("encirclement", "Struck front and rear", "Day 5, afternoon", """
        With the Karluks hitting the rear while the Abbasids advanced from the front, the Tang army was
        caught between two forces. Its infantry and crossbowmen fought on in a shrinking pocket. Gao's
        troops held out until nightfall rather than dissolving, which allowed part of the Tang regulars
        to escape.""")
    st.put("a-main", at=pt(-300, 350), move="attack", conjectural=C)
    st.put("a-vanguard", at=pt(-300, -300), move="attack", state="engaged", conjectural=C)
    st.put("b-tang-inf", at=pt(1100, -200), state="engaged", conjectural=C)
    st.put("b-crossbow", at=pt(900, -200), state="wavering", conjectural=C)
    st.put("b-cav", at=pt(500, -700), state="wavering", conjectural=C)
    st.put("b-karluk", at=pt(1900, -100), move="attack", conjectural=C)
    st.note(pt(1500, -200), "Tang pocket holds until dusk", "clash", conjectural=C)

    st.step("camp", "Night: retreat to camp", "Night, day 5", """
        Gao wanted to fight again the next day, but his lieutenant Li Siye persuaded him that another
        day would mean complete destruction. The survivors broke contact in the dark and fell back on their
        camp with what they could save of the Tang regulars. The camp location is a reconstruction.""")
    st.put("b-camp", at=pt(3600, -200), facing=270, conjectural=C)
    st.put("b-tang-inf", at=pt(3300, -300), move="retreat", state="wavering", conjectural=C)
    st.put("b-crossbow", at=pt(3100, -300), move="retreat", state="wavering", conjectural=C)
    st.put("b-cav", at=pt(3500, -800), move="retreat", conjectural=C)
    st.put("a-main", at=pt(1200, 300), move="pursuit", state="ready", conjectural=C)
    st.put("a-vanguard", at=pt(1200, -300), move="pursuit", state="ready", conjectural=C)
    st.put("b-karluk", at=pt(1700, 500), state="ready", conjectural=C)

    st.step("flight", "Retreat toward the mountains", "Next morning", """
        At dawn the Tang remnant set out eastward toward the Tian Shan, abandoning the field. Gao and
        his officers rode with the armoured cavalry in the van. The Arab army followed, and the road
        into the hills would be harder than the battle had been.""")
    st.put("b-tang-inf", at=pt(7800, 200), move="march", conjectural=C)
    st.put("b-crossbow", at=pt(7400, 200), move="march", conjectural=C)
    st.put("b-cav", at=pt(8300, 100), move="march", conjectural=C)
    st.put("a-main", at=pt(4500, 300), move="pursuit", conjectural=C)
    st.put("a-vanguard", at=pt(4500, -300), move="pursuit", conjectural=C)

    st.step("ambush", "Ferghana strikes the column", "During the retreat", """
        As the column wound toward the mountain passes, its former Ferghanese allies attacked it
        suddenly. Li Siye led the remaining armoured cavalry to cut a way through the encirclement. Gao
        and many officers escaped this way, but most of the rank and file were captured. Chinese
        sources say fewer than 2,000 of 10,000 to 20,000 Tang troops came home.""")
    st.put("b-ferghana", at=pt(11000, 600), facing=270, width=500, depth=40, conjectural=C)
    st.put("b-tang-inf", at=pt(10200, 100), move="march", state="engaged", conjectural=C)
    st.put("b-crossbow", at=pt(9900, 100), move="march", state="captured", by="a", conjectural=C)
    st.put("b-cav", at=pt(11800, -200), move="charge", state="engaged", facing=90, conjectural=C)
    st.note(pt(10800, 300), "Li Siye cuts a path out", "clash", conjectural=C)

    st.step("pursuit", "Pursuit and its cost", "After the ambush", """
        The Arab army pressed the pursuit. Li Siye, reproached by Duan Xiushi, turned and inflicted
        heavy losses on the pursuers, but the Tang position in Transoxiana was gone. Chinese sources put
        Tang dead at 20,000 to 30,000, Arab sources at 45,000 to 50,000 killed and 20,000 to 25,000
        captured. Those figures are not reconciled.""")
    st.put("a-main", at=pt(8000, 300), move="pursuit", state="engaged", conjectural=C)
    st.put("a-vanguard", at=pt(8000, -300), move="pursuit", state="engaged", conjectural=C)
    st.put("b-cav", at=pt(9700, -200), move="attack", facing=270,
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
        uncertainty=("The exact field is unconfirmed and all placements are conjectural reconstructions near "
                     "Taraz. Numbers vary widely: Chinese sources give 200,000 Abbasids, Arab sources 100,000 "
                     "Chinese, modern estimates about 30,000 each. Sources disagree on whether the Karluks "
                     "defected or were Abbasid allies, and Arab sources claim Gao was killed, though he lived "
                     "until 756. Block sizes are schematic."),
        sources=[{"title": "Battle of Talas - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Talas",
                  "kind": "web"}],
        sides=[
            {"id": "a", "name": "Abbasid Caliphate and allies", "color": "#111827",
             "polity": {"name": "Abbasid Caliphate", "wikidata": "Q12536"},
             "commanders": [{"name": "Ziyad ibn Salih", "role": "field commander"},
                            {"name": "Abu Muslim", "wikidata": "Q335210", "role": "sent reinforcements"}],
             "strength": "c. 30,000 (modern estimate)", "losses": "Unknown"},
            {"id": "b", "name": "Tang dynasty and allies", "color": "#b91c1c",
             "polity": {"name": "Tang dynasty", "wikidata": "Q9683"},
             "commanders": [{"name": "Gao Xianzhi", "wikidata": "Q708541", "role": "commander"},
                            {"name": "Li Siye", "wikidata": "Q6129800", "role": "lieutenant"},
                            {"name": "Duan Xiushi", "wikidata": "Q5310279", "role": "officer"}],
             "strength": "c. 30,000 (10,000 Tang, 20,000 Karluks)",
             "losses": "20,000-30,000 killed (Chinese); 45,000-50,000 killed (Arab)"},
        ],
        units=[
            {"id": "a-vanguard", "side": "a", "kind": "heavy_infantry", "label": "Sa'd's entrenched vanguard"},
            {"id": "a-main", "side": "a", "kind": "infantry", "label": "Ziyad's main army", "strength": "c. 20,000"},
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
             "line": [list(offset(ANCHOR, 2000, -300)), list(offset(ANCHOR, 8000, 100)),
                      list(offset(ANCHOR, 12500, 200))]},
        ],
    )
