"""Battle of Tours (Poitiers), October 732 - map story builder.

Anchors: Moussais-la-Bataille (0.488, 46.737), the traditional site, via `places`; Naintre, Cenon-sur-Vienne and
Vouneuil-sur-Vienne from `places`. The exact field is unknown (Wikidata P625 sits near Tours); all positions are
a conjectural reconstruction. The Clain and Vienne were not returned by `places --geometry`, so they are hand-drawn
and marked conjectural. Orientation: the Franks stood on high, wooded ground in a dense block and faced south;
the Umayyads came up from the south (Poitiers direction) heading north to Tours and charged uphill, facing north.
Sources: Wikipedia, Battle of Tours (Preparations and maneuver, Engagement, Strategic analysis).
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, deploy_line, facing_off, local_frame, wing, when

ANCHOR = (0.48793, 46.73671)
# The field is set 1.5 km east of Moussais (84 m; Clain valley floor c. 55-64 m) so that the drawn Clain, which
# approximates the basemap river, runs west of the hill and the Frankish block instead of through them.
P = local_frame(offset(ANCHOR, east=1500))

CLAIN = [P(-4100, -3500), P(-3300, -1800), P(-2400, -600), P(-1200, 1500), P(900, 3300), P(3100, 4300)]
VIENNE = [P(3700, -2800), P(3500, 0), P(3600, 2000), P(3400, 4000), P(3700, 6200)]
HILL = ellipse(P(0, 650), 1300, 700)
WOODS = ellipse(P(-100, 40), 1200, 280)


def build() -> dict:
    st = Story()

    st.step("raid", "The raiders push toward the Loire", "Summer-autumn 732", """
        After beating Duke Odo on the Garonne, the Umayyad army of al-Andalus moved north through Aquitaine. Its
        advance force had outrun the supply wagons and a large part of the army, and it split into raiding parties
        while the main body followed more slowly. The prize may have been the rich abbey of Saint Martin at Tours, the
        holiest shrine of the West. The campaign had probably been held back until the harvest was in, so that the
        army could live off the land.""")
    st.put("umayyad-main", at=P(-1800, -4200), facing=20, width=700, depth=120)
    st.put("umayyad-raiders", at=P(-2800, -3000), facing=15, width=600, depth=90, frame=False)
    st.put("abd-al-rahman", at=P(-1800, -4300), frame=False)
    st.pin("abd-al-rahman", "umayyad-main")

    st.step("frankish-march", "Charles marches by stealth", "Autumn 732", """
        Odo, beaten and short of men, appealed to the Franks, and Charles Martel agreed only after Odo accepted
        Frankish overlordship. Charles gathered Austrasian Franks and auxiliaries from beyond the Rhine, including
        Thuringians, Alemanni and Bavarians, and marched south while avoiding the old Roman roads. His aim was to
        arrive unseen, so that he and not the enemy would choose the ground.""")
    st.put("franks-main", at=P(300, 5200), facing=180, width=500, depth=80)
    st.put("franks-allies", at=P(-500, 5400), facing=180, width=300, depth=60, frame=False)
    st.put("martel", at=P(300, 5100), frame=False)
    st.pin("martel", "franks-main")
    st.side_move("franks", "march", [P(300, 9000), P(300, 5200)], label="Charles avoids the roads")

    st.step("surprise", "The Umayyads find a wall in front of them", "Early October 732", """
        The invaders were caught off guard to find a large army sitting squarely across their road to Tours. Charles
        chose not to attack. He drew his men up on high ground with trees before them, in a deep, close formation that
        Arab sources describe as a great square, so that any cavalry charge would have to climb and thread through
        timber. The forest also hid how many Franks there really were.""")
    st.put("franks-allies", at=P(-560, 600), facing=180, width=560, depth=170, frame=True, move="advance", conjectural=True)
    st.put("franks-main", at=P(100, 600), facing=180, width=760, depth=170, frame=True, move="advance", conjectural=True)
    st.put("franks-levies", at=P(650, 600), facing=180, width=300, depth=120, frame=True, conjectural=True)
    st.pin("martel", "franks-main")
    st.put("umayyad-main", at=P(0, -1500), facing=0, width=1200, depth=150, frame=True, move="advance", conjectural=True)
    st.put("umayyad-raiders", at=P(-1200, -1700), facing=0, width=500, depth=100, frame=True, move="advance", conjectural=True)
    st.pin("abd-al-rahman", "umayyad-main")

    st.step("waiting", "A week of skirmishing", "The week before 10 October 732", """
        For about a week neither side wished to attack. The Umayyads waited for the rest of their strength to come
        up and hoped to draw the Franks down into open ground; they could not judge Frankish numbers. Charles, whose
        men were dressed for the cold and whose levies were gathering food and harassing the enemy, waited on the
        high ground for them to charge uphill.""")
    st.put("umayyad-raiders", at=P(-900, -1400), facing=0, move="march", conjectural=True)
    st.put("franks-levies", at=P(900, 450), facing=160, width=260, depth=60, state="ready", move="feint", conjectural=True)
    st.note(P(900, -200), "Skirmishes between the lines", "label", conjectural=True)

    st.step("first-charge", "Abd al-Rahman orders the charge", "Seventh day, 10 October 732", """
        Abd al-Rahman would not wait longer, with winter coming and Tours still unreached. On the seventh day he put his
        faith in his cavalry and sent it against the hill. The horsemen had to ride uphill and through the trees,
        which blunted the shock they were used to delivering. The Frankish infantry held its ground in a tight mass.""")
    st.put("umayyad-cav-1", start=P(-250, -950), at=P(-250, -400), facing=0, width=700, depth=100, state="engaged", move="charge", conjectural=True)
    st.put("franks-main", state="engaged")
    st.put("franks-allies", state="engaged")
    st.put("umayyad-main", at=P(0, -1100), facing=0, width=1000, depth=150, move="advance", conjectural=True)
    st.note(P(-100, 300), "Uphill through the trees", "clash", conjectural=True)

    st.step("repeated-charges", "Charge after charge", "Through the day", """
        The charges came again and again all day. Arab accounts say the horsemen broke into the Frankish square several
        times, and according to Creasy both western and Muslim histories agree the fight was hard. Yet the Franks did
        not break. Charles's veterans, many of them campaigning with him for years, achieved what has been considered
        impossible at the time: infantry withstanding a heavy cavalry charge.""")
    st.put("umayyad-cav-1", at=P(-300, -80), facing=0, state="engaged", move="charge", conjectural=True)
    st.put("umayyad-cav-2", start=P(350, -1000), at=P(350, -420), facing=0, width=700, depth=100, state="engaged", move="charge", conjectural=True)
    st.put("umayyad-cav-3", start=P(-700, -1000), at=P(-700, -500), facing=0, width=500, depth=90, state="engaged", move="charge", conjectural=True)
    st.put("franks-levies", state="engaged")
    st.note(P(0, 250), "Horsemen break in, Franks hold", "clash", conjectural=True)

    st.step("al-ghafiqi-falls", "The Umayyad commander is killed", "10 October 732", """
        Abd al-Rahman al-Ghafiqi was killed in the fighting; the Chronicle of 754 says the Austrasians struck him in
        the chest when they found him. His army had taken losses before the battle and was burdened with plunder, and
        his death left it without a leader: the surviving generals quarrelled and could not agree on who should
        command them the next day. Accounts differ on how he fell.""")
    st.put("abd-al-rahman", at=P(-150, -250), state="killed", conjectural=True)
    st.put("umayyad-cav-1", state="wavering")
    st.put("umayyad-cav-2", state="wavering")
    st.put("umayyad-cav-3", state="wavering")
    st.note(P(-150, -250), "Abd al-Rahman killed", "death", conjectural=True)

    st.step("withdrawal", "The invaders withdraw", "After the battle", """
        Night ended the fighting. According to the Chronicle of 754, at dawn the Franks saw the Umayyad tents still
        standing and sent officers to scout them, who found them empty: the army had slipped away in the night in tight
        formation. It gave up the attempt on Tours and retreated south, back over the Pyrenees. Charles Oman wrote that
        there was no pursuit, as Charles would not let his men leave the line.""")
    st.put("umayyad-main", at=P(0, -3500), facing=180, state="ready", move="retreat", frame=False)
    st.put("umayyad-raiders", at=P(-900, -3400), facing=180, move="retreat", frame=False)
    st.put("umayyad-cav-1", at=P(-300, -2400), facing=180, state="routed", move="retreat", conjectural=True)
    st.put("umayyad-cav-2", at=P(350, -2300), facing=180, state="routed", move="retreat", conjectural=True)
    st.put("umayyad-cav-3", at=P(-700, -2500), facing=180, state="routed", move="retreat", conjectural=True)
    st.put("franks-main", state="ready")
    st.put("franks-allies", state="ready")
    st.put("franks-levies", state="ready")

    st.step("aftermath", "After Tours", "732-739", """
        After the battle Charles headed back north to Francia, leaving Odo to rule Aquitaine, but in the following
        years he kept pressing south. Odo died around 735 and the Aquitanian nobles proclaimed his son Hunald duke;
        Charles recognised him when the Umayyads entered Provence, and Hunald in turn acknowledged Charles as his
        overlord. In 735 a new governor, Uqba ibn al-Hajjaj, invaded, took Arles and Avignon and held part of Provence
        and Septimania for four years; Charles campaigned in Septimania in 736 and 739. Raids went on, but no serious
        Muslim expedition crossed the Pyrenees again, and the battle helped lay the foundations of the Carolingian
        Empire.""")
    st.put("franks-main", at=P(300, 1800), facing=0, move="march")
    st.put("franks-allies", at=P(-400, 1800), facing=0, move="march", frame=False)
    st.put("franks-levies", at=P(800, 1700), facing=0, move="march", frame=False)

    units = [
        {"id": "franks-allies", "side": "franks", "kind": "infantry", "label": "Auxiliaries"},
        {"id": "franks-main", "side": "franks", "kind": "heavy_infantry", "label": "Austrasian infantry", "strength": "veteran core"},
        {"id": "franks-levies", "side": "franks", "kind": "light_infantry", "label": "Frankish levies"},
        {"id": "martel", "side": "franks", "kind": "commander", "label": "Charles Martel"},
        {"id": "umayyad-main", "side": "umayyad", "kind": "army", "label": "Umayyad main body"},
        {"id": "umayyad-raiders", "side": "umayyad", "kind": "light_cavalry", "label": "Raiding parties"},
        {"id": "umayyad-cav-1", "side": "umayyad", "kind": "heavy_cavalry", "label": "Cavalry, first charge"},
        {"id": "umayyad-cav-2", "side": "umayyad", "kind": "cavalry", "label": "Cavalry, right"},
        {"id": "umayyad-cav-3", "side": "umayyad", "kind": "light_cavalry", "label": "Cavalry, left"},
        {"id": "abd-al-rahman", "side": "umayyad", "kind": "commander", "label": "Abd al-Rahman"},
    ]
    terrain = [
        {"id": "hill", "kind": "hill", "label": "Wooded high ground", "area": HILL, "conjectural": True},
        {"id": "woods", "kind": "woods", "label": "Trees before the Franks", "area": WOODS, "conjectural": True},
        {"id": "clain", "kind": "river", "label": "Clain", "line": CLAIN, "conjectural": True},
        {"id": "vienne", "kind": "river", "label": "Vienne", "line": VIENNE, "conjectural": True},
        {"id": "moussais", "kind": "village", "label": "Moussais-la-Bataille", "at": list(ANCHOR)},
        {"id": "naintre", "kind": "village", "label": "Naintre", "at": [0.48237, 46.76389]},
        {"id": "cenon", "kind": "village", "label": "Cenon-sur-Vienne", "at": [0.53575, 46.77430]},
    ]
    return st.doc(
        slug="battle-of-tours", kind="battle", entity={"name": "Battle of Tours", "wikidata": "Q173077"},
        title="Battle of Tours", date_label="10 October 732", year=732,
        intro="""In October 732 a Frankish army under Charles Martel met an Umayyad army from al-Andalus somewhere between
            Tours and Poitiers, in northern Aquitaine near the border of the Frankish realm. The Umayyads, led by the governor Abd al-Rahman al-Ghafiqi, had crushed
            Duke Odo of Aquitaine and then pushed north, perhaps drawn by the wealth of the abbey of Saint Martin at Tours.
            Charles, called in by Odo, marched by stealth, took high ground among trees and made his veteran infantry stand
            in a dense block. After a week of skirmishing the Umayyads charged uphill. The Franks held, Abd al-Rahman was
            killed, and the invaders withdrew south. The exact site, the numbers and the true weight of the victory are all
            debated.""",
        outcome="Frankish victory: Abd al-Rahman was killed and the Umayyad army withdrew south over the Pyrenees.",
        uncertainty="""The site is unknown: most historians assume the armies met where the Clain and the Vienne join,
            between Tours and Poitiers; another account has them gather somewhere between the two rivers north of Poitiers.
            Unit positions, the hill and the woods are conjectural. The year is sometimes given as 733. Army sizes are
            unknown: Gore puts the Franks at 15,000-20,000 and the Umayyads at about 20,000-25,000; Hanson puts each army
            at 20,000-30,000; Davis gives about 30,000 Franks and 80,000 Umayyads; Schoenfeld calls more than 50,000 Umayyads logistically impossible. Most sources make the Umayyads
            the larger force, and many historians thought the Franks outnumbered at least two to one, but the Chronicle of
            754 says the Austrasians were the more numerous. How Abd al-Rahman died is told differently: the Chronicle of
            754 says the Austrasians struck him in the chest when they found him; another account has part of his army
            break off to save its plunder when the camp was attacked, leaving him exposed as he tried to rally his men; and
            Odo's forces are said to have broken into the Umayyad camp and set it on fire. The Chronicle of 754 has the
            Umayyads slip away in the night after one day's fighting, while Thalheimer, writing in 1874, has the combat
            renewed the next morning. Odo may have abdicated in 735 and died in a monastery, perhaps as late as 740.""",
        sources=[{"title": "Battle of Tours - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Tours", "kind": "web"}],
        sides=[
            {"id": "franks", "name": "Franks and Aquitaine", "color": "#1d4ed8",
             "polity": {"name": "Francia", "wikidata": "Q146246"},
             "commanders": [{"name": "Charles Martel", "wikidata": "Q3301", "role": "Mayor of the Palace"},
                            {"name": "Odo the Great", "wikidata": "Q269536", "role": "Duke of Aquitaine"}],
             "strength": "15,000-20,000 (Gore) to c. 30,000 (Davis)", "losses": "Unknown"},
            {"id": "umayyad", "name": "Umayyad army", "color": "#15803d",
             "polity": {"name": "Umayyad Caliphate", "wikidata": "Q8575586"},
             "commanders": [{"name": "Abd al-Rahman al-Ghafiqi", "wikidata": "Q220228", "role": "Governor of al-Andalus"}],
             "strength": "20,000-25,000 (Gore) to 80,000 (Davis)", "losses": "Abd al-Rahman killed"},
        ],
        units=units, terrain=terrain)
