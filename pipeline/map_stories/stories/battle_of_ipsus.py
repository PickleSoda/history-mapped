"""Battle of Ipsus, 301 BC — map story builder.

Anchor: Wikidata P625 for Ipsus (30.99, 38.95), 1,214 m, an open plain in Phrygia; the exact site is unknown, so
every position is conjectural. Orientation (mainstream reconstruction): Antigonids in the south facing north, with
Demetrius' cavalry on their right (east); allies in the north facing south, Antiochus on their left (east) opposite
Demetrius. Sources: Plutarch (Demetrius), Diodorus XX-XXI fragments, as summarised on Wikipedia 'Battle of Ipsus'.
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, deploy_line, local_frame, wing

ANCHOR = (30.99, 38.95)
P = local_frame(ANCHOR)


def build() -> dict:
    st = Story()
    C = {"conjectural": True}

    st.step("armies-gather", "Two armies converge on Phrygia", "Summer 301 BC", """
        After a winter of failed pursuit, the coalition finally had its forces together. Lysimachus had wintered near Heraclea,
        Seleucus had brought his eastern army, with its great elephant herd, into Cappadocia, and Demetrius had crossed from Greece
        to join his father. Antigonus, anxious not to be cut off from Syria, moved to meet them. The sources do not give the
        manoeuvres of 301, so the approach shown here is only a schematic one toward an open plain near the village of Ipsus.""")
    st.put("ant-army", at=P(-3000, -2400), facing=45, width=500, depth=200, state="ready", frame=True, **C)
    st.put("all-army", at=P(2600, 2600), facing=225, width=500, depth=200, state="ready", frame=True, **C)
    st.put("seleucus-host", at=P(3300, 1900), facing=250, width=400, depth=200, state="ready", frame=True, **C)

    st.step("deployment", "The lines are drawn up", "Morning", """
        Both sides used the usual Macedonian order: phalanx in the middle, light troops in front and on the flanks, cavalry on
        both wings. Antigonus stood behind his phalanx with his guard, while Demetrius led the best Antigonid horse on the right.
        His 75 elephants stood forward of the line with their guards. The allied order is less clear: Antiochus held the left
        wing opposite Demetrius, and a large share of the allied elephants may have been kept back.""")
    st.hide("ant-army"); st.hide("all-army"); st.hide("seleucus-host")
    st.place(deploy_line(P(-1300, -700), P(1300, -700), [("ant-phalanx", 5), ("ant-light", 2)], depth=30))
    st.place(wing(P(1300, -700), 0, [("ant-dem-horse", 1200)], side="right", depth=60))
    st.place(wing(P(-1300, -700), 0, [("ant-left-horse", 800)], side="left", depth=60))
    st.put("ant-elephants", at=P(0, -450), facing=0, width=400, depth=40, **C)
    st.put("antigonus", at=P(0, -900), facing=0, **C)
    st.place(deploy_line(P(1300, 700), P(-1300, 700), [("all-light", 2), ("all-phalanx", 5)], depth=30))
    st.place(wing(P(1300, 700), 180, [("all-left-horse", 900)], side="left", depth=60))
    st.place(wing(P(-1300, 700), 180, [("all-right-horse", 1200)], side="right", depth=60))
    st.put("all-elephants", at=P(-100, 450), facing=180, width=700, depth=50, **C)
    st.put("elephant-reserve", at=P(300, 1500), facing=180, width=1800, depth=70, **C)
    st.put("horse-archers", at=P(1200, 1250), facing=180, width=700, depth=50, **C)

    st.step("elephants", "The elephants meet", "Opening clash", """
        The fight opened with the two elephant lines driving into each other. Diodorus says the beasts of the two kings
        seemed matched in courage and strength, which hints that the allies fronted a number similar to the Antigonid 75 while
        holding the rest in reserve. The screens of light infantry skirmished in the gaps, and the phalanxes were still
        marching up behind them.""")
    st.put("ant-elephants", at=P(0, -150), move="advance", state="engaged")
    st.put("all-elephants", at=P(0, 100), move="advance", state="engaged")

    st.step("demetrius-charge", "Demetrius charges", "Early in the battle", """
        Demetrius led his cavalry round the fighting elephants and fell on Antiochus and the allied horse on the left. Plutarch
        says he fought brilliantly and put them to flight. It was the standard Successor plan, a decisive blow with the right-wing
        cavalry, and for a time it seemed to be working.""")
    st.put("ant-dem-horse", at=P(2250, 500), move="charge", facing=10, state="engaged")
    st.put("all-left-horse", at=P(2250, 700), state="engaged")
    st.put("ant-phalanx", at=P(-100, -600), move="advance", state="engaged")
    st.put("all-phalanx", at=P(-100, 600), move="advance", state="engaged")
    st.note(P(2300, 650), "Allied left wing broken", "clash")

    st.step("pursuit", "The pursuit runs too far", "Soon after", """
        The allied horse broke and Demetrius pressed after them, carrying his squadrons far from the field. By the usual plan he
        should have wheeled back against the rear of the allied phalanx or returned to guard his own phalanx's flank, but the
        pursuit took him out of the picture. The Antigonid right was now bare of cavalry, with the main armies still locked
        in the centre.""")
    st.put("all-left-horse", at=P(3300, 2000), move="rout", state="routed")
    st.put("ant-dem-horse", at=P(3000, 1500), move="pursuit", state="engaged")

    st.step("elephant-wall", "The elephant wall", "Mid-battle", """
        When Demetrius turned back, the allied elephants had been thrown across his path. Plutarch gives no more than that, but
        later accounts count around 300 beasts, and horses will not face the smell and noise of elephants. Seleucus is the likely
        author of the move, since he alone had real experience of handling them. Cut off, Demetrius could not rejoin the battle.""")
    st.put("elephant-reserve", at=P(2200, 1050), move="march", facing=100, width=1700, depth=70, state="ready", **C)
    st.put("ant-dem-horse", at=P(2900, 1450), facing=180, state="wavering")
    st.note(P(2500, 1100), "Elephants bar Demetrius' return", "event", conjectural=True)

    st.step("seleucus-flank", "Seleucus rides round the exposed flank", "Midday", """
        With the Antigonid right unguarded, Seleucus sent cavalry, probably including his horse-archers, to circle the phalanx
        without closing. Plutarch says he kept the men in fear of a charge and gave them time to come over to him. Missiles from
        the saddle could be shot into packed ranks that had no horse to answer them.""")
    st.put("horse-archers", at=P(1900, -450), move="flank", via=[P(1900, 600)], facing=270, state="engaged", **C)
    st.put("ant-phalanx", state="wavering")

    st.step("phalanx-breaks", "The Antigonid phalanx gives way", "Afternoon", """
        The two phalanxes fought a hard, confused fight in the centre. Under the arrows and the threat of the cavalry, the
        morale of the Antigonid heavy infantry collapsed. Some are said to have gone over to the allies, others simply
        fled. Antigonus, behind the centre, kept trying to rally his men, still hoping to see Demetrius return.""")
    st.put("ant-phalanx", at=P(-100, -750), move="retreat", state="routed")
    st.put("ant-light", state="routed")
    st.put("ant-elephants", state="routed")
    st.put("all-phalanx", at=P(-100, -450), move="advance", state="engaged")

    st.step("antigonus-dies", "Antigonus falls", "Late afternoon", """
        Allied infantry closed round Antigonus, who was about eighty years old, and a volley of javelins from skirmishers
        killed him. With their king dead, the Antigonid line dissolved, and the battle was effectively over.""")
    st.put("antigonus", state="killed")
    st.put("ant-left-horse", at=P(-2400, -1200), move="retreat", facing=180, state="routed")
    st.note(P(0, -900), "Antigonus killed by javelins", "death")

    st.step("flight", "Demetrius escapes", "After the battle", """
        Demetrius gathered about 5,000 foot and 4,000 horse, according to Plutarch all that remained of the army, and
        reached Ephesos. He sailed on to Greece but found Athens closed to him and many of his garrisons expelled. The
        victors then divided the realm of Antigonus among themselves.""")
    st.put("ant-dem-horse", at=P(-3500, -3000), move="retreat", facing=225, state="ready", **C)

    return st.doc(
        slug="battle-of-ipsus", kind="battle", schema=3,
        entity={"name": "Battle of Ipsus", "wikidata": "Q319124"},
        title="Battle of Ipsus", date_label="301 BC", year=-301,
        intro=("In 301 BC the successors of Alexander the Great fought for the last time over the whole of his empire. Antigonus "
               "the One-Eyed, who held most of Asia, and his son Demetrius faced a coalition of Lysimachus of Thrace and "
               "Seleucus, the lord of Babylonia and the eastern provinces, with help sent by Cassander of Macedon. They met "
               "on a wide plain in Phrygia, near the village of Ipsus. Antigonus counted on his cavalry, while the allies "
               "relied on a great herd of Indian elephants that Seleucus had brought west. The replay follows the "
               "reconstruction of the battle from Plutarch and Diodorus. Every position is approximate, since neither "
               "the site nor the deployment is firmly known."),
        outcome="The coalition won; Antigonus was killed and his empire broken up, ending hopes of reuniting Alexander's realm.",
        uncertainty=("The exact battlefield, the deployments, the size of each force and the timing of the phases are not "
                     "recorded. All positions are reconstructions, and the army numbers come from Plutarch. Which wing "
                     "held which cavalry, how many elephants were kept in reserve and how the elephant wall was formed "
                     "are all debated. The two armies' sides of the field are chosen by convention."),
        sources=[{"title": "Battle of Ipsus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Ipsus", "kind": "web"}],
        sides=[
            {"id": "ant", "name": "Antigonid army", "color": "#b91c1c", "polity": {"name": "Antigonid dynasty", "wikidata": "Q237325"},
             "commanders": [{"name": "Antigonus I Monophthalmus", "wikidata": "Q200401", "role": "king"},
                            {"name": "Demetrius I", "wikidata": "Q59734", "role": "cavalry on the right"},
                            {"name": "Pyrrhus of Epirus", "wikidata": "Q172353", "role": "officer"}],
             "strength": "70,000 foot, 10,000 horse, 75 elephants (Plutarch)",
             "losses": "all but 5,000 foot and 4,000 horse (Plutarch)"},
            {"id": "all", "name": "Allied coalition", "color": "#1d4ed8", "polity": {"name": "Seleucid Empire", "wikidata": "Q93180"},
             "commanders": [{"name": "Seleucus I Nicator", "wikidata": "Q184176", "role": "king"},
                            {"name": "Lysimachus", "wikidata": "Q32133", "role": "king of Thrace"},
                            {"name": "Antiochus I Soter", "wikidata": "Q211488", "role": "cavalry on the left"}],
             "strength": "64,000 foot, c. 10,500-15,000 horse, 400-500 elephants, 120 chariots",
             "losses": "unknown"},
        ],
        units=[
            {"id": "ant-army", "side": "ant", "kind": "army", "label": "Antigonid army"},
            {"id": "all-army", "side": "all", "kind": "army", "label": "Lysimachus' army"},
            {"id": "seleucus-host", "side": "all", "kind": "army", "label": "Seleucus' eastern army"},
            {"id": "ant-phalanx", "side": "ant", "kind": "heavy_infantry", "label": "Antigonid phalanx", "strength": "c. 40,000", "strength_n": 40000},
            {"id": "ant-light", "side": "ant", "kind": "light_infantry", "label": "Antigonid light troops", "strength": "c. 30,000", "strength_n": 30000},
            {"id": "ant-dem-horse", "side": "ant", "kind": "heavy_cavalry", "label": "Demetrius' cavalry", "strength": "several thousand"},
            {"id": "ant-left-horse", "side": "ant", "kind": "cavalry", "label": "Antigonid left horse"},
            {"id": "ant-elephants", "side": "ant", "kind": "elephants", "label": "Antigonid elephants", "strength": "75", "strength_n": 75},
            {"id": "antigonus", "side": "ant", "kind": "commander", "label": "Antigonus"},
            {"id": "all-phalanx", "side": "all", "kind": "heavy_infantry", "label": "Allied phalanx", "strength": "c. 30,000-40,000"},
            {"id": "all-light", "side": "all", "kind": "light_infantry", "label": "Allied light troops"},
            {"id": "all-left-horse", "side": "all", "kind": "cavalry", "label": "Antiochus' horse"},
            {"id": "all-right-horse", "side": "all", "kind": "cavalry", "label": "Allied right horse"},
            {"id": "all-elephants", "side": "all", "kind": "elephants", "label": "Allied front elephants"},
            {"id": "elephant-reserve", "side": "all", "kind": "elephants", "label": "Reserve elephants", "strength": "c. 300"},
            {"id": "horse-archers", "side": "all", "kind": "horse_archers", "label": "Seleucus' horse-archers"},
        ],
        terrain=[
            {"id": "plain", "kind": "field", "label": "Open plain", "area": ellipse(P(0, 0), 3600, 2400), "conjectural": True},
            {"id": "ipsus", "kind": "village", "label": "Ipsus (site uncertain)", "at": P(0, 0), "conjectural": True},
            {"id": "hills-n", "kind": "hill", "label": "Northern hills", "area": ellipse(P(-500, 3300), 2500, 500), "conjectural": True},
            {"id": "hills-s", "kind": "hill", "label": "Southern hills", "area": ellipse(P(500, -3300), 2500, 500), "conjectural": True},
            {"id": "road", "kind": "road", "label": "Road from Synnada", "line": [P(-4000, -2500), P(-1500, -1500), P(0, -200), P(1500, 800), P(4000, 2000)], "conjectural": True},
        ],
    )
