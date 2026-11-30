"""Battle of the Yarmuk, 15-20 August 636 - map story builder.

Anchors: ANCHOR is a point on the Hauran plain east of Wadi Raqqad (OSM river) and north of the Yarmuk river (OSM),
inside 10 km of the infobox point (35.955, 32.814). Rashidun stood on the east side facing west (270), Byzantines
on the west side facing east (90), each front about 12-13 km long, north-south, per the Wikipedia reconstruction.
Left/right as the troops saw it: Muslim left (Yazid) south, right (Amr) north on the Jabiya road; Byzantine right
(Gregory) south at the Yarmuk, left (Qanatir, Slavs) north. Tel al-Jumm'a, the Ayn Dhakar bridge, camps and the
Jabiya road are conjectural placements; the bridge sits on the Raqqad vertex nearest Ayn Zakar (Ain Dakar,
Q131197205, P625 35.90639,32.85833). Sources: Yarmuk article and its Battle subsections.
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, deploy_line, local_frame

ANCHOR = (35.92, 32.79)
P = local_frame(ANCHOR)

YARMUK = [[35.9727, 32.68013], [35.96437, 32.69328], [35.95422, 32.69411], [35.95002, 32.69232], [35.94519, 32.69659], [35.94044, 32.69682], [35.94013, 32.69973], [35.9376, 32.69967], [35.93999, 32.70839], [35.93457, 32.72089], [35.93182, 32.71998], [35.92508, 32.72255], [35.92267, 32.72052], [35.91966, 32.7223], [35.91967, 32.71917], [35.91806, 32.71863], [35.91188, 32.72347], [35.90478, 32.71941], [35.90502, 32.72415], [35.89984, 32.71838], [35.88859, 32.718], [35.87448, 32.73368], [35.86669, 32.73417], [35.85793, 32.73129], [35.85366, 32.73234], [35.85291, 32.72881], [35.85659, 32.72637], [35.85476, 32.72478], [35.84468, 32.73188], [35.84101, 32.72829], [35.83522, 32.7268], [35.82553, 32.73413]]
RAQQAD = [[35.89463, 32.87136], [35.89063, 32.8683], [35.88967, 32.86428], [35.88766, 32.86196], [35.8763, 32.8581], [35.8736, 32.85577], [35.86957, 32.85554], [35.86581, 32.85255], [35.86461, 32.84954], [35.85019, 32.84356], [35.85015, 32.84119], [35.84659, 32.83521], [35.84793, 32.83271], [35.84755, 32.82708], [35.84858, 32.82517], [35.84474, 32.81715], [35.84262, 32.81514], [35.84086, 32.81507], [35.8404, 32.81311], [35.83374, 32.8096], [35.83062, 32.80574], [35.83047, 32.80235], [35.82704, 32.80307], [35.82627, 32.80027], [35.82277, 32.79787], [35.82413, 32.79603], [35.82219, 32.79593], [35.82112, 32.79393], [35.8176, 32.79341], [35.81591, 32.79139], [35.8098, 32.78916], [35.8076, 32.78379], [35.80392, 32.78372], [35.80148, 32.78134], [35.79901, 32.78142]]
BRIDGE = (35.88967, 32.86428)

MX, BX = 1200, -1200   # Muslim and Byzantine front lines (east metres)


def build() -> dict:
    st = Story()
    st.step("camps", "Two armies on the Hauran plain", "Summer 636, before 15 August",
        """The Muslims had fallen back to a line of camps in the eastern part of the plain, east of Wadi Raqqad, where the only
        rise, Tel al-Jumm'a, gave them a view of the field. A few days later the Byzantine army moved forward, preceded by
        Jabalah's lightly armed Ghassanids, into strongly fortified camps north of the wadi. In late July Jabalah's Christian
        Arabs probed in force and were thrown back by Khalid's mobile guard; after that there was no fighting for about a month.
        Behind the Byzantines lay the deep ravines; the Yarmuk gorge closed the south, and the Jabiya road ran along the north.""")
    st.put("m-camp", at=P(4200, 0), conjectural=True)
    st.put("b-camp", at=P(-4300, -1500), conjectural=True)
    st.put("b-arab", at=P(-3000, 3500), width=1200, depth=500, facing=90, conjectural=True)
    st.put("m-mobile", at=P(2800, 0), width=1400, depth=300, facing=270)

    st.step("deploy", "The lines form", "Dawn, 15 August",
        """Abu Ubayda, the commander in chief, had handed command to Khalid, who organised the army into 36 infantry regiments and
        four cavalry regiments in a tight defensive formation. The line stretched about 12 km, with wide gaps between divisions,
        to match the 13 km Byzantine front. Yazid held the
        left, Abu Ubayda and Shurahbil the centre, Amr the right on the road side; the mobile guard waited behind the middle.
        Vahan faced them with Gregory on his right, the Armenians and Dairjan in the centre, and Qanatir's Slavs on the left.""")
    st.place(deploy_line(P(MX, -6000), P(MX, 6000), [("m-left", 3, {"strength_n": 7000}), ("m-lcentre", 3, {"strength_n": 8000}),
        ("m-rcentre", 3, {"strength_n": 8000}), ("m-right", 3, {"strength_n": 8000})], depth=60, gap=250))
    st.place(deploy_line(P(BX, 6500), P(BX, -6500), [("b-left", 3, {"strength_n": 8000}), ("b-lcentre", 3, {"strength_n": 8000}),
        ("b-rcentre", 3, {"strength_n": 8000}), ("b-right", 3, {"strength_n": 8000})], depth=60, gap=250))
    st.put("b-cav", at=P(-2600, 4500), width=1800, depth=300, facing=90, conjectural=True)
    st.put("m-cavr", at=P(2400, 4200), width=1200, depth=200, facing=270, conjectural=True)
    st.put("m-mobile", at=P(2700, 0), facing=270)
    st.pin("khalid", "m-mobile")
    st.pin("vahan", "b-rcentre")

    st.step("day1", "Day 1: duels and a probe", "15 August",
        """The day opened with single combats: Byzantine champions rode out and the Arab mubarizun, trained lancers and swordsmen,
        answered them. Muslim chronicles add that George, a Byzantine commander, crossed the lines to join Islam and fell that day
        fighting for it. At midday Vahan, after losing officers in the duels, sent a third of his infantry forward to feel for a
        weak spot. The push lacked heart, and at sunset both sides drew back to their camps with the rest held in reserve.""")
    st.put("b-rcentre", at=P(-500, -1500), width=1800, move="advance", state="engaged")
    st.put("m-lcentre", state="engaged")
    st.note(P(100, -1500), "Champions and mubarizun duel", "clash")

    st.step("day2a", "Day 2: the dawn attack", "16 August, before dawn",
        """Vahan tried to catch the Muslims at morning prayer. Khalid's night outposts gave warning. In the centre the Byzantines
        only pinned their opponents, but on the wings they pushed hard. Qanatir's Slavs drove back Amr's infantry on the north, and
        Gregory's army, advancing in close testudo order, overran Yazid's men on the south. Both Muslim wings fell back toward their
        camps, and for a time Vahan's plan seemed to work.""")
    st.put("b-left", at=P(MX - 2200, 4700), move="attack", state="engaged")
    st.put("m-right", at=P(MX + 1600, 4700), move="retreat", state="wavering")
    st.put("b-right", at=P(MX - 1900, -4300), move="attack", state="engaged")
    st.put("m-left", at=P(MX + 1700, -4300), move="retreat", state="wavering")
    st.put("b-lcentre", state="engaged"); st.put("m-lcentre", state="engaged")
    st.put("b-rcentre", at=P(BX, -1500), state="engaged"); st.put("m-rcentre", state="engaged")
    st.put("b-pavilion", at=P(-3000, -4300), conjectural=True)

    st.step("day2b", "Day 2: Khalid's counterattacks", "16 August, morning to sunset",
        """Khalid struck on the north first. His mobile guard and Amr's cavalry hit the Slavs from two flanks while the infantry came
        back at their front, and the Byzantine left gave up its gains. Camp women, led by Hind, stopped the fleeing on the south with
        tent poles. Then Khalid shifted the mounted reserve south, sent Dirar at Dairjan's front, and attacked Gregory's flank.
        Dairjan fell; at dusk the lines were back where they had stood at dawn.""")
    st.put("m-cavr", at=P(-1100, 6600), move="flank", state="engaged")
    st.put("b-left", at=P(BX, 4700), move="retreat", state="wavering")
    st.put("m-right", at=P(MX, 4700), move="advance", state="engaged")
    st.put("m-mobile", at=P(-1700, -3300), move="flank", via=[P(-200, 4300), P(1500, 0)], state="engaged")
    st.put("m-left", at=P(MX, -4300), move="advance", state="engaged")
    st.put("b-right", at=P(BX, -4300), move="retreat", state="wavering")
    st.note(P(-700, 1700), "Dairjan killed", "death")

    st.step("day3", "Day 3: the Byzantine blow on the north", "17 August",
        """Vahan now aimed at the junction between Amr's wing and the right centre, where his horse had room to move and Qanatir's
        Slavs stood opposite. The Muslim right wing gave ground, and the right centre followed, till both rallied short of the camp.
        Khalid answered as before. His mobile guard fell on the right flank of the Byzantine left centre, the right-centre cavalry
        on its other flank, and the right-wing cavalry on the left wing. By dusk the Byzantines were back at their starting line.""")
    st.put("b-left", at=P(MX - 1500, 4500), move="attack", state="engaged")
    st.put("b-lcentre", at=P(MX - 1900, 1800), move="attack", state="engaged")
    st.put("m-right", at=P(MX + 1700, 4500), move="retreat", state="wavering")
    st.put("m-rcentre", at=P(MX + 1700, 1800), move="retreat", state="wavering")
    st.put("m-mobile", at=P(-600, -200), move="flank", via=[P(1500, 0), P(200, -900)], state="engaged")
    st.put("m-cavr", at=P(-300, 6400), move="flank", state="engaged")
    st.note(P(-1000, 3300), "A bloodbath on the north", "clash")

    st.step("day4a", "Day 4: the Day of Lost Eyes begins", "18 August, morning",
        """Vahan repeated the plan. Qanatir's two Slav armies, helped by the Armenians and Jabalah's Arabs, hit the Muslim right wing
        and right centre again, and again they fell back. Khalid feared a general advance on a broad front. He ordered Abu Ubayda
        and Yazid to attack on the left to keep the Byzantine centre and right busy, and went north with the mobile guard, which he
        split to take the Byzantine left centre in both flanks.""")
    st.put("b-left", at=P(MX - 1200, 4500), move="attack", state="engaged")
    st.put("b-lcentre", at=P(MX - 1900, 1800), state="engaged")
    st.put("b-arab", at=P(-1800, 3300), move="advance", state="engaged", conjectural=True)
    st.put("m-right", at=P(MX + 1700, 4500), move="retreat", state="wavering")
    st.put("m-rcentre", at=P(MX + 1700, 1800), move="retreat", state="wavering")
    st.put("m-lcentre", at=P(MX - 500, -1500), move="attack", state="engaged")
    st.put("m-left", at=P(MX - 500, -4300), move="attack", state="engaged")
    st.put("m-mobile", at=P(-800, 3500), move="flank", via=[P(1500, 0)], state="engaged")
    st.put("m-ikrima", at=P(MX + 100, -2900), width=300, depth=100, facing=270, state="ready", conjectural=True)

    st.step("day4b", "Day 4: arrows and Ikrima's stand", "18 August, afternoon",
        """While Khalid worked on the north, Byzantine horse archers wore down Abu Ubayda's and Yazid's troops with such volleys that
        many Muslims lost an eye; the day is remembered as the Day of Lost Eyes. The left fell back, and only Ikrima's 400 horsemen,
        on Abu Ubayda's left, charged the Byzantine front and covered the retreat. All of them were killed or seriously wounded, and
        Ikrima died of his wounds that evening. Elsewhere the Byzantine left gave ground.""")
    st.put("b-left", at=P(BX, 4500), move="retreat", state="wavering")
    st.put("b-lcentre", at=P(BX + 300, 1800), state="wavering")
    st.put("m-lcentre", at=P(MX + 1000, -1500), move="retreat", state="wavering")
    st.put("m-left", at=P(MX + 1000, -4300), move="retreat", state="wavering")
    st.put("m-ikrima", at=P(MX - 600, -2900), move="charge", state="engaged", conjectural=True)
    st.put("b-rcentre", state="engaged")
    st.note(P(-300, -2900), "Ikrima's 400 horse cover the retreat", "death")

    st.step("day5", "Day 5: the cavalry gathers", "19 August",
        """Vahan asked for a truce to talk, but Khalid saw victory near and refused. His army had fought defensively; now he turned
        it. All cavalry was grouped into one force of about 8,000 with the mobile guard as its core. He planned to cut off every
        escape. Three ravines, Wadi Raqqad west, the Yarmuk south and Wadi al-Allan east, could be a trap if the north were shut by horse. At night
        Dirar rode round the Byzantine north flank with 500 horsemen and seized the Ayn Dhakar bridge, the main crossing of the wadi.""")
    for u in ("m-mobile", "m-cavr", "m-ikrima"):
        st.hide(u)
    st.put("m-cav", at=P(2600, 1500), width=2500, depth=300, facing=270, strength_n=8000, state="ready")
    st.put("m-dirar", at=P(MX + 200, 6200), width=300, depth=60, facing=270, state="ready", conjectural=True)
    st.put("m-dirar", at=list(BRIDGE), move="march", via=[P(0, 7900)], conjectural=True)
    st.put("b-left", at=P(BX, 4500), state="ready"); st.put("b-lcentre", at=P(BX, 1800), state="ready")
    st.put("b-rcentre", at=P(BX, -1500), state="ready"); st.put("b-right", at=P(BX, -4300), state="ready")
    st.put("m-left", at=P(MX, -4300), move="advance", state="ready"); st.put("m-lcentre", at=P(MX, -1500), move="advance", state="ready")
    st.put("m-rcentre", at=P(MX, 1800), move="advance", state="ready"); st.put("m-right", at=P(MX, 4700), move="advance", state="ready")
    st.put("b-arab", at=P(-3000, 3500), move="retreat", state="ready")

    st.step("day6a", "Day 6: the left wing collapses", "20 August, morning",
        """Khalid ordered a general advance. He took the massed cavalry round the Byzantine left, part hitting the left-wing horse and
        part riding at the rear of its infantry, while Amr's infantry pressed the front. Caught from both sides, the left wing broke
        and fell back onto the left centre, throwing it into confusion. Byzantine attacks in the battle were also hampered by dusty wind from the desert and by the sun.""")
    st.put("m-cav", at=P(-3500, 6800), move="flank", via=[P(0, 6500)], state="engaged")
    st.put("m-right", at=P(MX - 1200, 4700), move="attack", state="engaged")
    st.put("m-rcentre", at=P(MX - 500, 1800), move="attack", state="engaged")
    st.put("b-left", at=P(BX - 300, 3600), move="retreat", state="wavering")
    st.put("b-cav", state="engaged")
    st.put("m-lcentre", at=P(MX - 300, -1500), move="attack", state="engaged")
    st.put("m-left", at=P(MX - 300, -4300), move="attack", state="engaged")
    st.put("b-rcentre", state="engaged"); st.put("b-right", state="engaged")

    st.step("day6b", "Day 6: the Byzantine cavalry is routed", "20 August, midday",
        """Vahan saw the ride and ordered his horse to assemble, but too slowly. Khalid wheeled the cavalry back and charged the
        squadrons front and flank while they were still forming. The heavy cavalry broke and fled north, leaving the infantry
        without mounted cover. At the same time the Muslim right centre and Amr's right-wing infantry attacked the Byzantine
        left centre from the front and its flank.""")
    st.put("m-cav", at=P(-2500, 4800), move="charge", state="engaged")
    st.put("b-cav", at=P(-800, 10000), move="rout", state="routed")
    st.put("b-left", at=P(BX - 800, 3400), move="rout", state="routed")
    st.put("b-lcentre", at=P(BX - 600, 1800), state="wavering")
    st.put("m-rcentre", at=P(MX - 1500, 1800), move="attack", state="engaged")

    st.step("day6c", "Day 6: the centre is broken", "20 August, afternoon",
        """With the horse gone, Khalid turned on the Byzantine left centre, which was already engaged by infantry on two sides.
        His cavalry struck its rear and it broke. A general retreat began. The Byzantines fell back west toward the Wadi Raqqad
        and the bridge at Ayn Dhakar. Khalid swung his horse north to shut the northern road, and Dirar's 500 already held the
        bridge. The rest of the line, under the general Muslim attack, fell back the same way.""")
    st.put("m-cav", at=P(-4500, 6000), move="attack", via=[P(-3400, 3000)], state="engaged")
    st.put("b-lcentre", at=P(-3800, 1800), move="rout", state="routed")
    st.put("b-rcentre", at=P(-3500, -1500), move="retreat", state="wavering")
    st.put("b-right", at=P(-3500, -4300), move="retreat", state="wavering")
    st.put("m-left", at=P(-1500, -4300), move="attack", state="engaged")
    st.put("m-lcentre", at=P(-1500, -1500), move="attack", state="engaged")
    st.put("m-rcentre", at=P(-2300, 1800), move="attack", state="engaged")
    st.put("m-right", at=P(-2200, 4700), move="attack", state="engaged")
    st.put("m-dirar", state="engaged")

    st.step("day6d", "Day 6: the ravine", "20 August, evening",
        """Surrounded on all sides, the Byzantines poured toward the wadi. Some fell from the steep slopes into the ravines,
        others tried to escape through the water and were smashed on the rocks below, and others were cut down in flight; many
        still escaped. Theodore Trithyrius fell on the field. Niketas reached Emesa, and Jabalah escaped.
        The Muslims reportedly took no prisoners in the battle itself. Numbers of the dead are very uncertain: early Arab sources give
        70,000-120,000 Byzantine dead, modern estimates more than 30,000.""")
    for u, pos in (("b-lcentre", (-5600, 2400)), ("b-rcentre", (-5200, -300)), ("b-right", (-5000, -3200)), ("b-left", (-5500, 4500))):
        st.put(u, at=P(*pos), move="rout", state="destroyed")
    st.put("m-cav", at=P(-4800, 5400), move="pursuit", state="engaged")
    st.put("m-left", at=P(-3300, -4300), move="pursuit"); st.put("m-lcentre", at=P(-3200, -1500), move="pursuit")
    st.put("m-rcentre", at=P(-3700, 1800), move="pursuit"); st.put("m-right", at=P(-3500, 4700), move="pursuit")
    st.note(P(-6500, 2400), "Byzantines driven into the Raqqad gorge", "death")

    st.step("after", "Aftermath: Syria is lost", "Late August 636 and after",
        """Khalid and the mobile guard went north after the survivors, catching a force near Damascus. Vahan was probably killed in
        that fighting, and Khalid entered Damascus. At Antioch Heraclius, told of the disaster, accepted that Syria could not be
        held; he left by sea for Constantinople carrying the True Cross, and focused on Anatolia and Egypt. Amr ibn al-As, who
        had led the Muslim right at Yarmuk, took Egypt in 639-642.""")
    st.put("m-cav", at=P(-1500, 9500), move="pursuit", state="ready", frame=False)

    terrain = [
        {"id": "yarmuk", "kind": "river", "label": "Yarmuk River", "line": YARMUK},
        {"id": "raqqad", "kind": "river", "label": "Wadi Raqqad (ravine)", "line": RAQQAD},
        {"id": "bridge", "kind": "bridge", "label": "Ayn Dhakar bridge", "at": list(BRIDGE), "conjectural": True},
        {"id": "tel", "kind": "hill", "label": "Tel al-Jumm'a", "area": ellipse(P(2600, 5200), 500, 700), "conjectural": True},
        {"id": "road", "kind": "road", "label": "Jabiya road", "line": [list(P(-6000, 9200)), list(P(0, 10200)), list(P(6000, 11500))], "conjectural": True},
        {"id": "bcamp", "kind": "camp", "label": "Byzantine fortified camp", "area": ellipse(P(-4300, -1500), 700, 500), "conjectural": True},
        {"id": "mcamp", "kind": "camp", "label": "Muslim camp", "area": ellipse(P(4200, 0), 700, 500), "conjectural": True},
    ]
    units = [
        ("m-left", "infantry", "Yazid: left wing", "m", None),
        ("m-lcentre", "infantry", "Abu Ubayda: left centre", "m", None),
        ("m-rcentre", "infantry", "Shurahbil: right centre", "m", None),
        ("m-right", "infantry", "Amr: right wing", "m", None),
        ("m-mobile", "cavalry", "Khalid's mobile guard", "m", None),
        ("m-cavr", "cavalry", "Right-wing cavalry", "m", None),
        ("m-ikrima", "cavalry", "Ikrima's 400 horse", "m", "400"),
        ("m-cav", "cavalry", "Massed cavalry (day 6)", "m", "c. 8,000"),
        ("m-dirar", "cavalry", "Dirar's 500 horse", "m", "500"),
        ("m-camp", "camp", "Muslim camp", "m", None),
        ("khalid", "commander", "Khalid ibn al-Walid", "m", None),
        ("b-left", "infantry", "Qanatir: Slavs", "b", None),
        ("b-lcentre", "infantry", "Dairjan: left centre", "b", None),
        ("b-rcentre", "infantry", "Vahan's Armenians", "b", None),
        ("b-right", "heavy_infantry", "Gregory: right wing", "b", None),
        ("b-cav", "heavy_cavalry", "Byzantine cavalry", "b", None),
        ("b-arab", "light_cavalry", "Jabalah's Ghassanids", "b", None),
        ("b-camp", "camp", "Byzantine camp", "b", None),
        ("b-pavilion", "camp", "Vahan's pavilion", "b", None),
        ("vahan", "commander", "Vahan", "b", None),
    ]
    ulist = []
    for uid, kind, label, side, strength in units:
        d = {"id": uid, "side": side, "kind": kind, "label": label}
        if strength:
            d["strength"] = strength
        ulist.append(d)
    return st.doc(slug="battle-of-the-yarmuk", kind="battle", schema=2,
        entity={"name": "Battle of the Yarmuk", "wikidata": "Q194226"},
        title="Battle of the Yarmuk", date_label="15-20 August 636", year=636,
        intro="""For six days in August 636 the Rashidun Caliphate and the Byzantine Empire fought on the plain of the Hauran, east of
        Wadi Raqqad and north of the Yarmuk river, in what is now the border country of Jordan and Syria. Heraclius had sent a large
        army under the Armenian general Vahan to retake Syria, with Ghassanid and other Arab allies. Khalid ibn al-Walid, who had
        taken command of the Muslim force, answered with a defensive stand and a mobile reserve, then a sweeping cavalry attack on
        the sixth day that drove the Byzantines into the ravines. Armies of this size cannot be firmly counted, and the sources
        disagree widely.""",
        outcome="Decisive Rashidun victory; Byzantine Syria was lost and the conquest of the Levant and Egypt followed.",
        uncertainty="""The original accounts are mostly Arab, and the one early Byzantine source, Theophanes, wrote a century
        later; some accounts have the battle last a day, others six days. Army sizes are uncertain. Most early accounts give
        36,000-40,000 Muslims against 60,000-70,000 Byzantines, but early Arab figures of 100,000-200,000 Byzantines and a Roman
        figure of 140,000 are also given. Modern estimates for the Muslims are given as 15,000-27,000, and also as 15,000-40,000,
        most likely around 36,000. For the Byzantine army some modern estimates are around 40,000 at most, others 15,000-20,000,
        while Warren Treadgold suggests it may have numbered 80,000-100,000 or more. The placing of units, the camps, Tel al-Jumm'a, the Jabiya road and the Ayn
        Dhakar bridge are reconstructions; the fronts follow the stated lengths of about 12 km (Muslim) and 13 km (Byzantine).
        Divisions are drawn at illustrative sizes, not recorded strengths.""",
        sources=[{"title": "Battle of the Yarmuk - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Yarmuk", "kind": "web"}],
        sides=[
            {"id": "m", "name": "Rashidun Caliphate", "color": "#15803d", "polity": {"name": "Rashidun Caliphate", "wikidata": "Q12490507"},
             "commanders": [{"name": "Khalid ibn al-Walid", "wikidata": "Q26918", "role": "overall commander"},
                            {"name": "Abu Ubayda ibn al-Jarrah", "wikidata": "Q747731", "role": "left centre"},
                            {"name": "Amr ibn al-As", "wikidata": "Q314781", "role": "right wing"},
                            {"name": "Yazid ibn Abi Sufyan", "wikidata": "Q2632960", "role": "left wing"},
                            {"name": "Shurahbil ibn Hasana", "wikidata": "Q3299394", "role": "right centre"}],
             "strength": "15,000-27,000 (modern estimates); 24,000-40,000 (early Arab sources)",
             "losses": "9,000 killed; 2,500-17,000 total casualties"},
            {"id": "b", "name": "Byzantine Empire and allies", "color": "#7c3aed", "polity": {"name": "Byzantine Empire", "wikidata": "Q12544"},
             "commanders": [{"name": "Vahan", "wikidata": "Q13054920", "role": "overall field commander"},
                            {"name": "Theodore Trithyrius", "wikidata": "Q862177", "role": "joint leader of the five armies, killed"},
                            {"name": "Jabalah ibn al-Aiham", "wikidata": "Q2083483", "role": "Ghassanid ruler"}],
             "strength": "20,000-40,000 (modern estimates); 100,000-200,000 (early Arab sources); 140,000 (Roman sources)",
             "losses": "30,000+ killed (modern estimates); 70,000-120,000 killed (early Arab sources)"},
        ],
        units=ulist, terrain=terrain)
