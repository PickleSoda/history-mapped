"""Battle of Adrianople, 9 August 378 — map story builder.

Anchors: ANCHOR is the Gothic wagon circle, placed at Muratcali (village from places, ~1.4 km E of the
Wikidata P625 point); this is one of three modern theses for the site (the others lie west of the Tonzos
and near Demirhanli), so every battlefield position is conjectural. Adrianople (Edirne) lies ~14 km SSW.
Orientation: the Romans marched north-north-east from Adrianople and faced north/up the hill; the Goths
stood on a hill behind a wagon circle facing south. Gothic cavalry returned from the north-east/east and
struck the Roman left and rear. Source: Wikipedia, Battle of Adrianople (Ammianus via modern summaries).
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, deploy_line, facing_off, local_frame, wing, ent

ANCHOR = (26.61632, 41.80459)
P = local_frame(ANCHOR)
ADRIANOPLE = (26.55872, 41.67593)

TUNCA = [[26.54481, 41.78509], [26.54144, 41.78655], [26.53895, 41.78593], [26.53838, 41.78407], [26.53882, 41.78206],
         [26.53537, 41.77943], [26.53677, 41.77836], [26.53961, 41.78025], [26.541, 41.77754], [26.53925, 41.77455],
         [26.53592, 41.77506], [26.53329, 41.77569], [26.53494, 41.77163], [26.53055, 41.76893], [26.52872, 41.7666]]


def hill(c, rx, ry):
    from pipeline.map_stories.geo import ellipse
    return ellipse(c, rx, ry)


def build() -> dict:
    st = Story()
    adr = P(-5200, -14700)
    st.step("camps", "Valens at Adrianople, the Goths to the north", "6-8 August 378", """
        Valens has gathered his field army at Adrianople and fortified a camp with ditches and ramparts. On 6
        August scouts report about ten thousand Goths advancing on the city from a position twenty-five kilometres
        to the north. Richomeres arrives with a letter from Gratian asking him to wait for the western
        reinforcements, and his officers advise the same, but Valens wants a victory of his own. On 8 August
        Fritigern offers peace in exchange for land, and Valens refuses.""",entities=[ent("Valens", "Q172471", role="Eastern emperor"), ent("Fritigern", "Q159712", role="Thervingi leader")])
    st.put("r-camp", at=adr, label="Roman camp, Adrianople", state="ready")
    st.put("g-wagons", at=P(0, 0), start=P(-1500, 9500), move="march", shape="circle", width=420, depth=420, facing=180, label="Gothic wagon circle", conjectural=True)
    st.put("g-foot", at=P(0, -260), start=P(-1500, 9200), move="march", facing=180, width=900, depth=60, label="Gothic infantry", strength_n=9000, conjectural=True)

    st.step("march", "The march in the heat", "Morning to noon, 9 August", """
        On the morning of 9 August Valens leaves Adrianople, with the imperial treasury and administration left
        under guard in the city, and marches about eight miles over difficult ground, arriving around noon. His men
        arrive tired and thirsty. The Gothic camp sits on top of a hill, with the wagon circle protecting families
        and goods. Fritigern's aim is to stall, because Alatheus, Saphrax and the
        Gothic horse are away foraging.""", frame=True)
    st.put("r-camp", frame=False)
    st.put("r-column", at=P(-1400, -2900), start=adr, move="march", via=[P(-3300, -9000)], label="Roman field army on the march", strength_n=15000, facing=20, conjectural=True)

    st.step("stall", "Smoke and negotiation", "Early afternoon", """
        The Goths set fire to the fields to delay the Romans and harass them with smoke. Envoys cross between the
        lines to arrange an exchange of hostages. The talks exasperate the Roman soldiers, while they buy Fritigern
        time for his cavalry. Valens draws up his heavy infantry, archers and cavalry facing the hill; beyond a
        left wing, which units stood where cannot be established.""")
    st.hide("r-column")
    st.put("r-left", at=P(-700, -1300), facing=0, width=500, depth=40, label="Roman left wing", strength_n=3000, conjectural=True)
    pl = deploy_line(P(-450, -1300), P(450, -1300), [("r-centre", 3), ("r-right", 2)], depth=40)
    st.place(pl, facing=0, conjectural=True)
    st.put("r-cav-left", at=P(-1200, -1250), facing=0, width=300, depth=40, label="Roman cavalry", conjectural=True)
    st.put("r-cav-right", at=P(1100, -1250), facing=0, width=300, depth=40, label="Roman cavalry", conjectural=True)
    st.put("r-valens", at=P(0, -1700), label="Valens", conjectural=True)

    st.step("scholae", "The scholae charge without orders", "Mid-afternoon", """
        Before the talks conclude, some Roman units open the fight without orders, believing they will win easily
        and perhaps eager for revenge after two years of devastation in the Balkans. The imperial scholae,
        shield-bearing horsemen and archers under the Iberian prince Bacurius, attack. Lacking support, they are
        easily pushed back by the Gothic defenders. The battle has begun without an order from Valens.""")
    st.put("r-scholae", at=P(-100, -1450), facing=0, width=200, depth=30, label="Scholae (Bacurius)", conjectural=True)
    st.put("r-scholae", facing_off(st.pl("g-foot"), depth=30), move="charge", state="engaged")
    st.put("g-foot", state="engaged")

    st.step("left", "The Roman left reaches the wagons", "Mid-afternoon", """
        The Roman left wing presses forward until it reaches the circle of wagons, which the Goths defend with
        their families and possessions inside. It gets there too late: the Gothic cavalry is about to return.""")
    st.put("r-scholae", at=P(-100, -1150), move="retreat", state="wavering")
    st.put("r-left",facing_off(st.pl("g-wagons"), depth=40, gap=-60), move="attack", state="engaged", width=300)
    st.put("g-wagons", state="engaged")
    st.put("r-centre", at=P(-150, -750), move="advance")
    st.put("r-right", at=P(350, -950), move="advance")

    st.step("cavalry", "The Gothic horse returns", "Late afternoon", """
        Alatheus and Saphrax come back from foraging with their cavalry, Alans among them, and fall on the Romans,
        "descending like a thunderbolt". The horsemen surround the Roman troops, already in disarray after the
        failed first assault. Modern writers differ on how many horsemen there were: Charles Oman believed the
        cavalry made up most of the Gothic force, while T. S. Burns and other recent historians argue that the
        infantry was the vast majority.""")
    st.put("g-cav", at=P(2600, 1000), facing=225, width=500, depth=60, label="Gothic cavalry (Alatheus, Saphrax)", conjectural=True, frame=True)
    st.put("g-cav", at=P(-300, -1000), facing=230, move="charge", state="engaged")
    st.put("r-left", state="wavering")

    st.step("crush", "Pressed against the hill", "Late afternoon", """
        The Romans fall back to the foot of the hill, where they cannot manoeuvre, encumbered by their heavy
        armour and long shields. Casualties, exhaustion and psychological pressure turn the retreat into a rout,
        and most of the Roman cavalry flees.""")
    st.put("r-left", at=P(-600, -950), move="retreat")
    st.put("g-wagons", state="ready")
    st.put("r-cav-right", move="retreat", at=P(2200, -2800), state="routed")
    st.put("r-cav-left", move="retreat", at=P(-2500, -2500), state="routed")
    st.put("r-centre", state="wavering", at=P(-100, -950), move="retreat")
    st.put("r-right", state="wavering", at=P(450, -1200), move="retreat")
    st.put("r-scholae", state="routed")

    st.step("rout", "Slaughter until nightfall", "Evening", """
        The Roman army dissolves. The Gothic cavalry keeps up its attack and the killing goes on until nightfall.
        Heather estimates the Roman losses at 10,000 to 15,000, Williams and Friel at 20,000, roughly two thirds of
        the force. Sebastianus and many other officers fall. A third of the army escapes, some of it toward the
        walls of Adrianople.""")
    st.put("g-cav", at=P(-600, -1900), move="pursuit")
    st.put("r-centre", state="destroyed")
    st.put("r-right", state="destroyed")
    st.put("r-left", state="destroyed")

    st.step("valens", "The emperor disappears", "During the rout", """
        Abandoned by his guards, Valens is never seen again and his body is not found. One story told after the
        battle says he escaped with a bodyguard and some eunuchs to a peasant's cottage; the Goths, unaware who
        was inside, set it alight and he burned to death. He may instead have died unrecognised on the field.
        Either way, the emperor of the East is dead.""")
    st.put("r-valens", at=P(-600, -2400), move="retreat", state="killed", label="Valens (fate uncertain)")
    st.note(P(-600, -2400), "Valens lost; fate unknown", "death", conjectural=True)

    st.step("after", "The Goths before Adrianople", "Immediately after the battle, and later", """
        The victorious Goths march straight on Adrianople and try to take it, but fail; many Roman soldiers who
        had not been let into the city fight them below the walls. The defeat destroys the core of the eastern
        army and nearly all the armouries in the Danubian provinces. Theodosius I, Valens's successor, later
        accepts the Goths once more as allies, but they are never expelled or assimilated and remain a distinct
        people within the empire's frontiers.""")
    st.put("g-foot", at=P(-4500, -13800), move="march", state="engaged", facing=210)
    st.put("g-cav", state="ready", at=P(-3900, -13500), facing=210, move="march")

    return st.doc(
        slug="battle-of-adrianople", kind="battle", entity={"name": "Battle of Adrianople", "wikidata": "Q192473"},
        title="Battle of Adrianople", date_label="9 August 378", year=378,
        intro="""In August 378 the eastern emperor Valens led his field army out of Adrianople against a Gothic host that had been in revolt in Thrace for two years. The Goths had crossed the Danube in 376 as refugees from the Huns and had been mistreated by Roman officials. Valens ignored advice to wait for his western colleague Gratian and rejected Fritigern's offer of peace. After an eight-mile march his tired and thirsty army reached the Gothic wagon circle on a hill, was drawn into the fight by a premature attack and was enveloped when the Gothic cavalry returned from foraging. Valens died, and about two thirds of his army went with him.""",
        outcome="Decisive Gothic and Alan victory; Valens killed and the core of the eastern army destroyed.",
        uncertainty="The exact site is uncertain. Modern historians have proposed three: north of the city and east of the Tonzos near Muratcali, north of the city but west of the Tonzos, and east of the city near Demirhanli. This account follows the Muratcali thesis, so every position is conjectural. Strengths are modern estimates: about 15,000 Romans according to Heather, 12,000-15,000 Goths according to Delbrück and others. Heather puts the Roman losses at 10,000-15,000, Williams and Friel at 20,000. The Roman order of battle, the placing of its cavalry, the route of the Gothic cavalry and the manner of Valens's death are reconstructed or disputed.",
        sources=[{"title": "Battle of Adrianople - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Adrianople", "kind": "web"}],
        sides=[
            {"id": "r", "name": "Eastern Roman Empire", "color": "#b91c1c", "polity": {"name": "Eastern Roman Empire", "wikidata": "Q12544"},
             "commanders": [{"name": "Valens", "wikidata": "Q172471", "role": "emperor, killed"}], "strength": "c. 15,000 (Heather)", "losses": "10,000-15,000 (Heather) or 20,000 (Williams & Friel)"},
            {"id": "g", "name": "Goths and Alans", "color": "#1d4ed8", "polity": {"name": "Goths", "wikidata": "Q42193"},
             "commanders": [{"name": "Fritigern", "wikidata": "Q159712", "role": "Thervingi leader"}], "strength": "12,000-15,000 (Delbrück)", "losses": "Unknown"},
        ],
        units=[
            {"id": "r-camp", "side": "r", "kind": "camp", "label": "Roman camp, Adrianople"},
            {"id": "r-column", "side": "r", "kind": "army", "label": "Roman army on the march", "strength": "c. 15,000"},
            {"id": "r-left", "side": "r", "kind": "heavy_infantry", "label": "Roman left wing"},
            {"id": "r-centre", "side": "r", "kind": "heavy_infantry", "label": "Roman centre"},
            {"id": "r-right", "side": "r", "kind": "heavy_infantry", "label": "Roman right wing"},
            {"id": "r-cav-left", "side": "r", "kind": "cavalry", "label": "Roman cavalry, left"},
            {"id": "r-cav-right", "side": "r", "kind": "cavalry", "label": "Roman cavalry, right"},
            {"id": "r-scholae", "side": "r", "kind": "cavalry", "label": "Scholae (Bacurius)"},
            {"id": "r-valens", "side": "r", "kind": "commander", "label": "Valens"},
            {"id": "g-wagons", "side": "g", "kind": "camp", "label": "Gothic wagon circle"},
            {"id": "g-foot", "side": "g", "kind": "infantry", "label": "Gothic infantry"},
            {"id": "g-cav", "side": "g", "kind": "cavalry", "label": "Gothic cavalry and Alans"},
        ],
        terrain=[
            {"id": "tunca", "kind": "river", "label": "Tunca", "line": TUNCA},
            {"id": "hill", "kind": "hill", "label": "Gothic hill", "area": hill(P(0, 150), 900, 500), "conjectural": True},
            {"id": "muratcali", "kind": "village", "label": "Muratcali", "at": list(ANCHOR)},
            {"id": "adrianople", "kind": "town", "label": "Adrianople", "at": list(ADRIANOPLE)},
            {"id": "road", "kind": "road", "label": "Road from Adrianople", "line": [list(ADRIANOPLE), list(P(-3300, -9000)), list(P(-1500, -3400)), list(P(-300, -1400))], "conjectural": True},
            {"id": "fields", "kind": "field", "label": "Burnt fields", "area": hill(P(-200, -900), 900, 350), "conjectural": True},
        ],
    )
