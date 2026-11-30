"""Siege of Jerusalem, April-September 70 CE - map story builder.

Anchor: Temple Mount (OSM, 35.2357, 31.7779). Tower of David (Herod's palace complex) 700 m W, 200 m S of it; Antonia at the
Temple Mount's NW corner; Mount Scopus 1.9 km NE (Roman camps of XII, XV, V); Mount of Olives 0.6 km E (X Fretensis); Kidron Valley
on the east, Hinnom Valley west and south (Wikipedia, Jerusalem's defenses). Wall lines, valley lines and the exact legion
positions are mainstream reconstructions, marked conjectural.
Orientation: Romans press from the NORTH and NE (the only sides without ravines), facing south; the rebels hold the Third, Second
and First Walls facing north, with the Temple Mount and Antonia on the east and the Upper City (Herod's palace) on the west.
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, ent, facing_off, local_frame

ANCHOR = (35.2357, 31.7779)
P = local_frame(ANCHOR)

# Kidron: OSM Nahal Kidron line (places --geometry stream). Hinnom: through OSM points Sultan's Pool (-893,-679), Hinnom
# Valley (-530,-1059) and Hakeldama (-267,-1055) to the Kidron confluence, west and south of Mount Zion (Dormition -643,-659).
# Temple Mount: OSM outline. Antonia at its NW corner; First Wall ends at Wilson's Arch (-130,-92).
KIDRON = [P(305, 739), P(389, 431), P(371, 334), P(293, 200), P(272, -271), P(142, -453), P(84, -734), P(-59, -1047)]
HINNOM = [P(-1300, -20), P(-920, -200), P(-893, -679), P(-860, -900), P(-530, -1059), P(-267, -1040), P(-59, -1047)]
WALL3 = [P(-720, -150), P(-850, 500), P(-300, 560), P(250, 520), P(135, 285)]
WALL2 = [P(-640, -130), P(-620, 150), P(-420, 240), P(-200, 265)]
WALL1 = [P(-700, -190), P(-450, -110), P(-130, -92)]
TEMPLE = [P(-189, 237), P(-102, -248), P(176, -202), P(129, 267)]


def build() -> dict:
    st = Story()
    C = True
    # ---- 1
    st.step("converge", "Four legions converge on Jerusalem", "Early Nisan 70 (March/April)", """
        Titus leaves his base at Caesarea Maritima with Legio XII Fulminata and Legio XV Apollinaris, and rests at Gophna about 21 km north of the city.
        Legio V Macedonica comes up from the west by way of Emmaus, and Legio X Fretensis from the east through Jericho. Titus camps in the
        Valley of Thorns near Gibeah, about 4.8 km from Jerusalem. Inside, the three rebel leaders still hold separate districts: Eleazar ben Simon the Temple's
        inner court, John of Gischala most of the Temple Mount, and Simon bar Giora, with the largest force, the Upper City.""")
    st.put("r-xii", at=P(300, 4300), facing=180, width=240, depth=40, conjectural=C, frame=False)
    st.put("r-xv", at=P(-50, 4550), facing=180, width=240, depth=40, conjectural=C, frame=False)
    st.put("r-aux", at=P(500, 4500), facing=180, width=300, depth=40, conjectural=C, frame=False)
    st.put("r-titus", at=P(120, 4150), conjectural=C, frame=False)
    st.pin("r-titus", "r-xii")
    st.put("r-v", at=P(-2300, 700), facing=90, width=240, depth=40, conjectural=C, frame=False)
    st.put("r-x", at=P(2800, -300), facing=270, width=240, depth=40, conjectural=C, frame=False)
    st.put("r-cav", at=P(250, 4050), facing=180, width=190, depth=20, strength_n=600, conjectural=C, frame=False)
    st.put("j-simon", at=P(-480, -250), facing=0, width=520, depth=60, conjectural=C)
    st.put("j-john", at=P(-60, 105), facing=0, width=200, depth=40, conjectural=C)
    st.put("j-eleazar", at=P(60, -35), facing=0, width=120, depth=70, conjectural=C)
    st.note(P(0, 120), "Rival factions hold the Temple", "label")
    # ---- 2
    st.step("scopus", "Reconnaissance, Scopus and the Olives", "Nisan 70 (April)", """
        Titus rides out with about 600 cavalry to look at the northern defences and, cut off from the main body, narrowly escapes an ambush.
        He then camps Legio XII, XV and V on Mount Scopus to the northeast, while Legio X Fretensis camps apart on the Mount of Olives. While X is still
        building its camp, many soldiers unarmed, a combined force from the rival factions crosses the Kidron Valley and surprises it. The attack
        is beaten off only when Titus intervenes in person. John and Simon then reconcile, though each keeps his own command.""")
    st.put("r-cav", at=P(-250, 1050), facing=180, move="advance", conjectural=C, frame=True)
    st.put("r-xii", at=P(700, 1550), facing=225, move="march", conjectural=C, frame=True)
    st.put("r-xv", at=P(1050, 1700), facing=225, move="march", conjectural=C, frame=True)
    st.put("r-v", at=P(1380, 1520), facing=225, move="march", conjectural=C, frame=True)
    st.put("r-aux", at=P(900, 1950), facing=225, move="march", conjectural=C, frame=True)
    st.put("r-x", at=P(640, 240), facing=270, move="march", conjectural=C, frame=True, state="engaged")
    st.put("j-sortie", facing_off(st.pl("r-x"), depth=30, gap=6, width=200), move="attack", start=P(150, 60), state="engaged", conjectural=C)
    st.note(P(500, 140), "Sortie surprises X Fretensis", "clash")
    # ---- 3
    st.step("passover", "Passover: John seizes the sanctuary", "14 Nisan (April), Passover", """
        The Romans use a lull in Jewish attacks to move their siege forces up to the walls. The same night John of Gischala's men enter the Temple's
        inner gates among festival worshippers with hidden weapons and overpower the Zealots in the courts. Some Zealots flee underground
        beneath the Temple Mount and others join John, with Eleazar keeping a command role under him. Cassius Dio, writing more than a century later,
        says Titus had offered terms before the siege began and was refused.""")
    st.hide("j-sortie")
    st.put("r-x", state="ready")
    st.put("r-xii", at=P(-260, 780), facing=180, move="advance", conjectural=C)
    st.put("r-xv", at=P(120, 780), facing=180, move="advance", conjectural=C)
    st.put("r-v", at=P(-640, 800), facing=180, move="advance", conjectural=C)
    st.put("r-aux", at=P(450, 840), facing=180, move="advance", conjectural=C)
    st.put("r-cav", at=P(-60, 940), facing=180, move="advance", conjectural=C)
    st.hide("j-eleazar")
    st.put("j-john", at=P(0, 10), width=260, depth=90, label="John of Gischala (and Eleazar's men)", move="attack", conjectural=C)
    st.note(P(0, 130), "John takes the inner court by night", "event")
    # ---- 4
    st.step("third-wall", "The Third Wall is breached", "After 14 Nisan: fifteen days of siegeworks", """
        The Romans open their assault on the Third Wall, the newest and northernmost line. Simon bar Giora's men fight on two fronts, against John in the
        Temple precinct and against the Romans, until the factions apparently reach a truce. Once the siegeworks are complete, the Jewish forces launch an
        offensive that gains ground at first but is driven back by Roman cavalry. During or soon after this fight the Idumaean commander John ben Sosas is
        killed by an arrow, and Titus has a Jewish captive crucified in sight of the walls, a tactic he will use repeatedly. After repeated attempts by the
        defenders to burn the engines, a battering ram breaches the Third Wall fifteen days into the siegeworks.""")
    st.put("j-simon", at=P(-350, 475), facing=0, width=420, depth=30, move="march", conjectural=C, state="engaged")
    st.put("r-ram", at=P(-350, 595), facing=180, width=200, depth=30, conjectural=C, state="engaged")
    st.note(P(-300, 570), "Third Wall breached", "clash")
    # ---- 5
    st.step("second-wall", "The Second Wall: breach, repulse, retake", "Within five days of the Third Wall", """
        Within five days the Romans break through the middle section of the Second Wall. The breach is too narrow, and the troops who push in are caught in
        lanes beyond it, where defenders who know the ground inflict heavy losses and drive them out. Four days later the Romans return, widen the breach
        and take the area. They level the northern quarter and halt for several days, during which desertions to the Roman lines grow.""")
    st.put("r-ram", at=P(-470, 285), move="advance", conjectural=C)
    st.put("j-simon", at=P(-470, 160), width=300, move="march", conjectural=C)
    st.note(P(-520, 220), "Narrow breach: Romans trapped in lanes", "clash")
    # ---- 6
    st.step("antonia-ramps", "Ramps against Antonia; John's mine", "12 Iyar (April/May) onward", """
        The legions raise four ramps against the Antonia Fortress, finishing them seventeen days after starting on 12 Iyar. John of Gischala tunnels beneath
        the works, shores the mine with timber and fires it, and the ramps collapse into the cavity. Two days later Simon's men destroy Roman engines
        in the western sector. The Romans rebuild and, by Josephus's account, complete a circumvallation of 39 stadia (7.2 km) with thirteen forts in three days,
        cutting off supplies and escape. Inside, famine worsens, rebels attack people trying to flee, and Simon executes suspected advocates of surrender.""")
    st.put("r-ram", at=P(-190, 360), facing=180, move="advance", conjectural=C)
    st.put("j-john", at=P(-165, 280), facing=0, width=160, depth=30, label="John of Gischala's men", move="march", conjectural=C)
    st.put("r-ram2", at=P(-640, -100), facing=210, width=160, depth=30, conjectural=C, state="engaged")
    st.put("j-simon", at=P(-665, -150), facing=30, width=260, depth=40, move="march", conjectural=C, state="engaged")
    st.note(P(-290, 330), "John's mine collapses the ramps", "event")
    st.note(P(-1100, -100), "Circumvallation, 39 stadia (Josephus)", "label")
    # ---- 7
    st.step("antonia-falls", "Antonia falls", "1 Tammuz - 17 Tammuz (June/July)", """
        The Romans storm the outworks on 1 Tammuz, and that night the wall gives way at the very point John had mined. The fortress falls soon afterwards.
        Fighting carries into the Temple complex, where the Romans gain ground before being pushed back after about ten hours. A centurion named Iulianus
        drives the defenders back alone until he slips and is killed. Titus orders the Antonia's foundations dug out to open a route. On 17 Tammuz,
        Josephus says, the daily sacrifice lapses for lack of priests or lambs.""")
    st.put("r-xii", at=P(-60, 275), facing=180, move="attack", conjectural=C)
    st.put("r-ram", at=P(-175, 345), facing=180, move="advance", conjectural=C)
    st.put("j-john", at=P(-40, 190), facing=0, width=240, depth=40, move="march", conjectural=C, state="engaged")
    st.put("r-ram2", state="ready")
    st.put("j-simon", at=P(-600, -200), state="ready", conjectural=C)
    st.note(P(-280, 260), "Outworks stormed 1 Tammuz; Antonia falls", "capture")
    # ---- 8
    st.step("temple-ramps", "Ramps against the Temple; porticoes burn", "24 Tammuz - 8 Av (July/August)", """
        Titus again offers terms through Josephus, including permission for John to resume the sacrifices with Jews of his choosing, and John refuses.
        Some priests and nobles who surrender are sent to Gophna and later walked round the walls to encourage defections. The Romans build four ramps
        against the Temple's defences. The defenders burn the northwest portico linking the Temple to Antonia, and the Romans burn the adjoining one on
        24 Tammuz. By 8 Av two legions have finished their ramps. Rams fail on the masonry, so the gates are set alight.""")
    st.put("r-ram", at=P(-40, 275), move="advance", conjectural=C, state="engaged")
    st.put("r-xv", at=P(60, 335), facing=180, move="advance", conjectural=C)
    st.put("j-john", at=P(-30, 200), facing=0, state="engaged", conjectural=C)
    st.put("r-xii", at=P(-200, 345), state="ready")
    st.note(P(-175, 215), "NW portico fired by defenders; Romans burn next, 24 Tammuz", "event")
    # ---- 9
    st.step("temple-burns", "The Second Temple is destroyed", "10 Av (July/August)", """
        On 10 Av, by Josephus's account, a soldier throws a burning piece of wood through a window on the Temple's north side. Josephus says Titus ordered
        the fire put out and was disobeyed. Most modern scholars reject his version, and several see the destruction as deliberate, while Doron Lopez
        sees it as a common, perhaps inadvertent, consequence of capturing a city. Roman soldiers kill those they meet. Josephus puts at 6,000 those, many of them poor women and children, burned in a colonnade of the
        outer court. The soldiers raise standards in the court and hail Titus as imperator.""")
    st.put("r-xv", at=P(0, 80), facing=180, move="attack", conjectural=C, state="engaged")
    st.put("j-john", at=P(0, -10), facing=0, width=240, depth=60, move="retreat", state="wavering", conjectural=C)
    st.note(P(0, -10), "Temple burns, 10 Av", "event")
    st.note(P(110, 90), "c. 6,000 killed in colonnade (Josephus)", "death")
    # ---- 10
    st.step("lower-city", "Parley, then the Lower City burns", "After 10 Av (July/August)", """
        Some rebels seek a parley with Titus on a bridge overlooking the ruins, possibly at what is now Wilson's Arch. Titus rebukes them and offers a last
        chance to surrender, but they ask for safe passage to the desert with their families and he breaks off talks. The next day he authorises the burning and sacking of the rest.
        The archives, the Acra, the council chamber and the Ophel burn, and the fire spreads through the Lower City to Helena of Adiabene's palace and the Pool of Siloam. The
        rebels fall back to Herod's Palace, massacre those inside and loot it, then withdraw into tunnels.""")
    st.put("r-xv", at=P(-100, -380), facing=180, move="advance", conjectural=C, state="ready")
    st.put("r-xii", at=P(60, -230), facing=180, move="advance", conjectural=C)
    st.put("j-john", at=P(-420, -250), facing=270, width=200, depth=40, move="retreat", state="ready", label="Rebels fall back", conjectural=C)
    st.put("j-simon", at=P(-680, -250), facing=90, width=300, depth=50, move="retreat", state="ready", conjectural=C)
    st.put("r-ram", state="ready")
    st.note(P(-130, -80), "Parley, perhaps at Wilson's Arch", "label")
    st.note(P(-60, -560), "Lower City burns", "event")
    # ---- 11
    st.step("upper-city", "The Upper City: ramps and final assault", "20 Av - 7 Elul (August/September)", """
        The Upper City is the last district to fall. On 20 Av the Romans begin ramps to the northwest and northeast. Five Idumaean leaders secretly offer to
        surrender and are executed by Simon bar Giora, who also imprisons the remaining leaders, though many Idumaeans still defect. Within eighteen days the
        siegeworks are complete, and on 7 Elul the Romans launch their final assault. Once the wall is breached, resistance collapses quickly. The defenders abandon the towers of Herod's citadel.""")
    st.put("r-v", at=P(-560, -50), facing=200, move="advance", conjectural=C, state="engaged")
    st.put("r-x", at=P(-330, -55), facing=190, move="advance", conjectural=C, state="engaged")
    st.put("r-ram2", at=P(-640, -105), facing=210, conjectural=C, state="engaged")
    st.put("j-simon", at=P(-600, -205), facing=20, width=300, depth=50, move="march", conjectural=C, state="engaged")
    st.put("j-john", at=P(-420, -250), state="ready")
    st.note(P(-610, -150), "Upper City wall breached, 7 Elul", "clash")
    # ---- 12
    st.step("aftermath", "Standards over the towers; the city burns", "7-8 Elul (c. 8 September)", """
        The last counterattack is repelled and the rebel leaders flee into the underground tunnels. Roman soldiers raise their standards over the captured
        towers and cut down civilians in the streets and houses, with the killing ending only at nightfall. Some families are found already dead of starvation. By
        morning Jerusalem is in flames. The Romans systematically demolish most of the city. Modern scholars regard Josephus's toll of 1.1 million dead as greatly exaggerated.""")
    st.put("r-v", at=P(-660, -240), facing=90, move="advance", conjectural=C)
    st.put("j-simon", at=P(-450, -300), facing=90, width=120, depth=30, move="retreat", state="hidden", conjectural=C)
    st.put("j-john", at=P(-300, -320), width=120, depth=30, state="hidden", conjectural=C)
    st.put("r-x", state="ready")
    st.put("r-ram2", state="ready")
    st.note(P(-690, -150), "Roman standards raised on the towers", "capture")
    st.note(P(-300, -280), "Leaders flee into tunnels", "label")

    def u(i, s, k, label, **kw):
        return {"id": i, "side": s, "kind": k, "label": label, **kw}

    return st.doc(
        slug="siege-of-jerusalem-70-ce", kind="siege",
        entity={"name": "Siege of Jerusalem (70 CE)", "wikidata": "Q844886"},
        title="Siege of Jerusalem (70 CE)", date_label="13 April - 8 September 70 CE", year=70,
        intro=("In spring 70 CE Titus, son of the emperor Vespasian, led four legions and auxiliary forces, at least 48,200 soldiers in all, against Jerusalem, "
               "the Jewish capital and main stronghold of the First Jewish Revolt. The city was crowded with refugees and Passover pilgrims, and inside it three rival leaders, "
               "John of Gischala, Simon bar Giora and Eleazar ben Simon, had weakened the defences and destroyed food stores by fighting each other. "
               "They united once the Romans attacked the walls. Attacking from the north and northeast, the only sides without ravines, the Romans took the Third and "
               "Second Walls, then Antonia, destroyed the Second Temple in the month of Av, and stormed the Upper City in early September. Most of Jerusalem was then demolished."),
        outcome="Roman victory: the Temple destroyed, most of the city razed and much of its population killed, enslaved or displaced; the revolt's effective end.",
        uncertainty=("Positions of legions and engines are reconstructed, and the wall and valley lines are schematic. Accounts of the factions' districts "
                     "differ over the Lower City: one has Simon bar Giora holding the Upper and Lower cities; another gives John of Gischala the southeastern hill, "
                     "where the Lower City lay, as well as most of the Temple Mount, and Simon the remainder; a third has Simon holding the whole Upper City and "
                     "some of the Lower City, and John parts of the Lower City and the Temple's outer court. Modern scholars regard Josephus's "
                     "1.1 million dead as greatly exaggerated; Tacitus gives 600,000 besieged, Seth Schwartz puts Roman Palestine's whole population near one million, "
                     "and Guy Rogers estimates 20,000-30,000 deaths. Menahem Stern accepts Josephus's 23,400 armed men as realistic. Scholars dispute responsibility "
                     "for the Temple's destruction: Josephus says Titus tried to save it, which Grabbe calls unbelievable (Goodman finds the fire itself plausible); Sulpicius Severus and the Babylonian Talmud "
                     "blame Titus; Mendels, Rives and Mason see a deliberate act; Lopez a common consequence of capturing a city. Shawn Kelley calls the event a genocide, "
                     "while Gil Gambash suggests urbicide."),
        sources=[{"title": "Siege of Jerusalem (70 CE) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Jerusalem_(70_CE)", "kind": "web"}],
        sides=[
            {"id": "a", "name": "Roman Empire", "color": "#b91c1c", "polity": {"name": "Roman Empire", "wikidata": "Q2277"},
             "commanders": [{"name": "Titus", "wikidata": "Q1421", "role": "commander"},
                            {"name": "Tiberius Julius Alexander", "wikidata": "Q361357", "role": "second-in-command"}],
             "strength": "at least 48,200", "losses": "unknown"},
            {"id": "b", "name": "Jewish rebels", "color": "#1d4ed8", "polity": {"name": "Jewish rebels"},
             "commanders": [{"name": "Simon bar Giora", "wikidata": "Q459257", "role": "Upper City"},
                            {"name": "John of Gischala", "wikidata": "Q943070", "role": "Temple Mount"},
                            {"name": "Eleazar ben Simon", "wikidata": "Q2723579", "role": "Temple, inner court"}],
             "strength": "c. 23,400 armed men (Josephus; Stern accepts)", "losses": "disputed: tens of thousands (Rogers) to 1.1 million (Josephus)"},
        ],
        units=[
            u("r-v", "a", "heavy_infantry", "Legio V Macedonica"), u("r-x", "a", "heavy_infantry", "Legio X Fretensis"),
            u("r-xii", "a", "heavy_infantry", "Legio XII Fulminata"), u("r-xv", "a", "heavy_infantry", "Legio XV Apollinaris"),
            u("r-aux", "a", "infantry", "Auxiliaries and allies"), u("r-cav", "a", "cavalry", "Titus's cavalry", strength="c. 600"),
            u("r-titus", "a", "commander", "Titus"), u("r-ram", "a", "siege_engine", "Rams and ramps"),
            u("r-ram2", "a", "siege_engine", "Ramps vs Upper City"),
            u("j-simon", "b", "infantry", "Simon bar Giora's men"), u("j-john", "b", "infantry", "John of Gischala's men"),
            u("j-eleazar", "b", "infantry", "Eleazar's Zealots"), u("j-sortie", "b", "infantry", "Combined sortie"),
        ],
        terrain=[
            {"id": "kidron", "kind": "stream", "label": "Kidron Valley", "line": KIDRON, "conjectural": True},
            {"id": "hinnom", "kind": "stream", "label": "Hinnom Valley", "line": HINNOM, "conjectural": True},
            {"id": "wall3", "kind": "wall", "label": "Third Wall", "line": WALL3, "conjectural": True},
            {"id": "wall2", "kind": "wall", "label": "Second Wall", "line": WALL2, "conjectural": True},
            {"id": "wall1", "kind": "wall", "label": "First Wall", "line": WALL1, "conjectural": True},
            {"id": "temple", "kind": "fortification", "label": "Temple Mount", "area": TEMPLE},
            {"id": "antonia", "kind": "building", "label": "Antonia Fortress", "at": P(-170, 260)},
            {"id": "herod", "kind": "building", "label": "Herod's Palace and towers", "at": P(-700, -206)},
            {"id": "scopus", "kind": "hill", "label": "Mount Scopus", "area": ellipse(P(1000, 1500), 450, 350)},
            {"id": "olives", "kind": "hill", "label": "Mount of Olives", "area": ellipse(P(700, 150), 200, 450)},
            {"id": "siloam", "kind": "site", "label": "Pool of Siloam", "at": P(-60, -830)},
        ],
    )
