"""Battle of Rocroi, 19 May 1643 - map story builder.

Anchors: Rocroi town (OSM, via places) at ANCHOR. Axis of the field: French line SW of the town facing NE
(bearing 40), the Spanish line between the French and Rocroi facing SW (bearing 220). Per the sources the French
came through a defile between woods and marsh and took a ridge overlooking Rocroi on 18 May; the Spanish formed up
between them and the town. French right (Gassion, Enghien) faced the Spanish left; French left (La Ferte) the
Spanish right. Exact line positions, woods, marsh, ridge and road are reconstructed (conjectural) from the
mainstream account. Sources: Wikipedia, Battle of Rocroi (lead, Prelude, Battle, Aftermath).
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, facing_off, local_frame

ANCHOR = (4.52045, 49.92503)
P0 = local_frame(ANCHOR)
S, C = 0.6428, 0.7660  # sin/cos of axis bearing 40


def X(a, c):
    """a metres along the axis toward the Spanish/Rocroi (0 at Rocroi), c metres to the French right (SE)."""
    return P0(a * S + c * C, a * C - c * S)


F, E = 40, 220


def build() -> dict:
    st = Story()

    def U(uid, a, c, w, d, f, **k):
        st.put(uid, at=X(a, c), facing=f, width=w, depth=d, **k)

    # 1 approach
    st.step("approach", "Siege of Rocroi and the French approach", "17-18 May 1643", """
        Francisco de Melo's Army of Flanders had come through the Ardennes and laid siege to the fortress of Rocroi.
        The young Duke of Enghien, sent from Amiens with about 23,000 men, advanced along the Meuse. On 17 May he
        learned that Louis XIII was dead and kept it from his army. Hearing that 6,000 Spanish reinforcements were on
        their way, he hurried to Rocroi on 18 May and, against the advice of his older officers, resolved to attack
        before they arrived. He pushed his army through the one approach, a defile between woods and marsh that the
        Spanish had failed to block.""")
    st.put("sp-siege", at=X(-480, 350))
    st.put("fr-army", at=X(-4500, 400), frame=False)
    st.side_move("fr", "march", [X(-4500, 400), X(-3200, 300), X(-2200, 150), X(-1700, 0)], "French march in", conjectural=True)
    st.note(X(-1900, -200), "Defile left unblocked", "label", conjectural=True)

    # 2 deployment
    st.step("deployment", "Both armies deploy", "Afternoon, 18 May", """
        The French took a ridge overlooking Rocroi. De Melo, judging his army the stronger, left the siege and drew
        up between the French and the town. Both formed in much the same way: infantry in the centre, cavalry on
        each wing, guns in front. The Spanish centre held its veterans in the old tercio squares with mercenary
        infantry behind; the French centre stood in two lines. Some gunfire passed that afternoon, but the real
        fight was left to morning.""")
    st.hide("fr-army")
    U("fr-right", -1450, 850, 800, 60, F, state="ready")
    U("fr-left", -1450, -850, 800, 60, F, state="ready")
    U("fr-inf1", -1450, 0, 900, 30, F)
    U("fr-inf2", -1600, 0, 900, 30, F)
    U("fr-guns", -1380, 650, 250, 10, F)
    U("fr-reserve", -1750, -500, 300, 40, F, conjectural=True)
    U("sp-left", -650, 850, 800, 60, E, state="ready")
    U("sp-right", -650, -850, 800, 60, E, state="ready")
    U("sp-tercios", -650, 0, 500, 60, E)
    U("sp-merc", -540, 0, 900, 40, E, conjectural=True)
    U("sp-guns", -720, 0, 300, 10, E, conjectural=True)
    st.hide("sp-siege")
    st.pin("fr-enghien", "fr-right")
    st.pin("fr-laferte", "fr-left")
    st.pin("sp-melo", "sp-merc")
    st.pin("sp-fontaines", "sp-tercios")

    # 3 right-wing charge
    st.step("right-charge", "The French right strikes", "Early morning, 19 May", """
        The battle opened early in the morning on the open farmland before Rocroi with a French cavalry attack on the
        Spanish left. On the French right Jean de Gassion's cavalry drove back the Spanish horse facing them, and
        Enghien followed up with a swift charge into the exposed Spanish left flank.""", light="dawn")
    st.put("fr-right", **facing_off(st.pl("sp-left"), depth=60), move="charge", state="engaged")
    st.put("sp-left", state="engaged")
    st.note(X(-650, 850), "Spanish left struck", "clash")

    # 4 Spanish left breaks
    st.step("spanish-left-routs", "The Spanish left is routed", "Early morning", """
        The Spanish cavalry on that wing broke and fled. With the flank open, Enghien turned his attention to the
        elite Spanish infantry in the centre, which had by now engaged the French foot and was getting the better of
        it.""")
    st.put("sp-left", at=X(-100, 1700), facing=E, move="rout", state="routed")
    st.put("fr-right", at=X(-450, 1000), facing=F, move="pursuit", state="ready", conjectural=True)

    # 5 centre and left
    st.step("centre-and-left", "The French centre and left in trouble", "Morning", """
        In the centre the tercios pressed the French foot and were getting the better of it. On the French left the
        cavalry, against Enghien's orders, charged the Spanish right and were thrown back. The Spanish
        horse there then counter-attacked with great success until French reserves halted them. At this point the
        French left and centre were in distress, and the battle hung in the balance: each army winning on its
        right and bloodied on its left.""")
    st.put("sp-tercios", **facing_off(st.pl("fr-inf1"), depth=60), move="advance", state="engaged", conjectural=True)
    st.put("fr-inf1", at=X(-1500, 0), state="wavering", move="retreat")
    st.put("fr-inf2", at=X(-1620, 0), move="retreat")
    st.put("fr-left", **facing_off(st.pl("sp-right"), depth=60), move="charge", state="engaged", conjectural=True)
    st.put("sp-right", state="engaged")
    st.note(X(-650, -850), "Left wing attacks against orders", "clash")

    st.step("counterattack", "Spanish counter-attack on the French left", "Morning", """
        Repulsed, the French left fell back and the Spanish right pressed on after it. The French reserves
        moved up and halted the Spanish horse, but Enghien's left and centre were bending under the pressure.""")
    st.put("fr-left", at=X(-1500, -1250), facing=F, move="retreat", state="wavering", conjectural=True)
    st.put("sp-right", at=X(-1150, -950), facing=E, move="advance", state="engaged", conjectural=True)
    st.put("fr-reserve", at=X(-1450, -950), facing=F, width=300, depth=40, move="advance", state="engaged")

    # 7 sweep
    st.step("enghien-sweep", "Enghien's sweeping manoeuvre", "Late morning", """
        Rather than pull back his hard-pressed left and centre, Enghien exploited his momentum on the right: he
        ordered a cavalry encirclement, and in a sweeping strike his horsemen got behind the Spanish lines.""")
    st.put("fr-right", at=X(-460, 0), facing=E, move="flank", via=[X(-300, 1700), X(0, 900)], state="ready", conjectural=True)

    # 8 rear
    st.step("rear-attack", "The attack from behind", "Late morning", """
        The French horse smashed into the rear of the Spanish infantry in the centre, then crashed into the back
        of the Spanish right-wing cavalry that was fighting the French reserve. It scattered, leaving the infantry
        isolated, and the Spanish gun crews fled the field. The Spanish infantry was now enveloped on all sides.""")
    st.put("sp-merc", state="engaged", conjectural=True)
    st.put("sp-guns", state="captured", by="fr")
    st.put("fr-right", at=X(-1000, -900), facing=E, move="attack", state="engaged", conjectural=True)
    st.put("sp-right", at=X(-1200, -1600), facing=E, move="rout", state="routed", conjectural=True)
    st.put("fr-reserve", state="ready")
    st.put("fr-left", state="ready")

    # 9 tercios hold
    st.step("tercios-stand", "The tercios stand alone", "Midday", """
        Surrounded on every side the Spanish infantry held its formations and beat off two French cavalry attacks.
        Enghien massed his own guns beside the captured Spanish pieces and hammered the squares. Broken, the Germans
        and Walloons left the field; the Spanish veterans stayed, and so did their commander, the elderly
        Paul-Bernard de Fontaines, who suffered from gout and directed them from a sedan chair.""")
    st.put("fr-right", at=X(-1360, 330), facing=310, width=240, depth=60, move="charge", state="engaged", conjectural=True)
    st.put("sp-tercios", state="engaged")
    st.put("sp-merc", at=X(200, -1100), facing=340, move="rout", via=[X(-450, -550)], state="routed", conjectural=True)
    st.put("fr-guns", at=X(-1150, 130), facing=E, width=220, depth=12, move="advance", conjectural=True)
    st.put("sp-guns", at=X(-1150, -130), facing=E, width=220, depth=10, state="captured", by="fr", conjectural=True)
    st.fire("fr-guns", st.at("sp-tercios"), "Massed guns")

    # 10 surrender
    st.step("surrender", "Terms offered, then a last assault", "Midday-afternoon", """
        With their commander Fontaines dead and the guns still firing, the Spanish took more cavalry attacks without
        breaking. Impressed, Enghien offered terms like those given to a fortress garrison, and they were accepted.
        As he rode forward to take the surrender some Spanish apparently thought a charge had begun and fired on him.
        The French, enraged, attacked again without quarter.""")
    st.put("sp-fontaines", state="killed")
    st.put("fr-left", at=X(-1400, -700), facing=130, width=400, depth=60, move="charge", state="engaged", conjectural=True)
    st.note(X(-1380, 0), "Fontaines killed", "death")

    # 11 aftermath
    st.step("aftermath", "The tercios destroyed", "Afternoon, 19 May", """
        The Spanish army was virtually destroyed, most of its losses falling on the infantry. Of the 7,000 Spanish
        infantry only 390 officers and 1,386 enlisted men escaped back to the Spanish Netherlands; French losses were
        about 4,000. Some Spanish sources say only three of the five Spanish infantry battalions were destroyed, and
        that the other two were allowed to leave the field with flags and weapons. The cavalry and gunners got away,
        but all the cannon were lost. The French lifted the siege of Rocroi, though they could not carry the war into
        Flanders.""")
    st.put("sp-tercios", state="destroyed")
    st.put("fr-left", state="ready")
    st.put("fr-right", state="ready")
    st.put("fr-inf1", state="ready")
    st.put("fr-inf2", state="ready")
    st.note(X(-1380, 0), "Tercios broken", "event")

    rocroi_ring = ellipse(X(0, 0), 450, 380, 0)
    return st.doc(slug="battle-of-rocroi", kind="battle", entity={"name": "Battle of Rocroi", "wikidata": "Q728480"},
        title="Battle of Rocroi", date_label="19 May 1643", year=1643,
        intro="""On 19 May 1643, five days after Louis XIV inherited the French throne, the 21-year-old Duke of Enghien
        met the Spanish Army of Flanders under Francisco de Melo outside the fortress of Rocroi in the Ardennes. The
        Spanish had been besieging the town; the French, about 23,000 strong, marched up through a defile the enemy
        had failed to block and formed on a ridge above it. On the morning of the battle cavalry on both sides won on
        their right and lost on their left, until Enghien swept his victorious wing round behind the Spanish army and
        struck its centre and right from the rear. The old tercios, the pike-and-shot squares that had dominated
        European warfare for over a century, held out until a surrender went wrong, then went down.""",
        outcome="French victory: the Spanish infantry was nearly destroyed, the siege lifted, and Enghien's name made.",
        uncertainty="""Exact line positions, the field axis, the woods, the marsh, the ridge and the approach road are
        reconstructed (conjectural) from the general account; no exact positions are recorded. The path of
        Enghien's sweep, the advance of the tercios, the movements of the mercenary foot, de Melo's position and the
        wing allocation of units are approximate, and the times of day after the early-morning opening are estimates. Figures vary.
        The Army of Flanders advanced into northern France with 27,000 men; the Spanish army at Rocroi is put at
        23,000-26,000, and elsewhere at 18,000. Some 8,000 highly trained Spanish infantry stood at the front of the
        Spanish centre, while the losses are counted against 7,000 Spanish infantry, of whom 390 officers and 1,386
        enlisted men escaped; Guthrie lists 3,400 killed, 2,000 captured and 1,600 escaped for the five Spanish
        infantry battalions alone. Melo reported 6,000 casualties and 4,000 captured in his report to Madrid two
        days after the battle. Estimates of the Spanish army's dead range from 4,000 to 8,000; another account gives
        8,000 killed and 7,000 taken prisoner. Whether two of the five battalions left the field with their flags
        is told only by some Spanish sources.""",
        sources=[{"title": "Battle of Rocroi - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Rocroi", "kind": "web"}],
        sides=[
            {"id": "fr", "name": "France", "color": "#1d4ed8", "polity": {"name": "Kingdom of France", "wikidata": "Q70972"},
             "commanders": [{"name": "Duke of Enghien (Le Grand Conde)", "wikidata": "Q310837", "role": "commander"},
                            {"name": "Jean de Gassion", "wikidata": "Q2345939", "role": "right wing"},
                            {"name": "Duke of La Ferte-Senneterre", "wikidata": "Q3132291", "role": "second in command, left wing"}],
             "strength": "c. 23,000 (16,000 foot, 7,000 horse, 12 guns)", "losses": "c. 4,000"},
            {"id": "sp", "name": "Spain", "color": "#b91c1c", "polity": {"name": "Spanish Empire", "wikidata": "Q80702"},
             "commanders": [{"name": "Francisco de Melo", "wikidata": "Q252902", "role": "commander"},
                            {"name": "Duke of Alburquerque", "wikidata": "Q2540320", "role": "cavalry"},
                            {"name": "Paul-Bernard de Fontaines", "wikidata": "Q2588058", "role": "infantry; killed"}],
             "strength": "23,000-26,000 (15,000-19,000 foot, 8,000 horse, 18 guns)", "losses": "7,300-15,000, all guns"},
        ],
        units=[
            {"id": "fr-right", "side": "fr", "kind": "heavy_cavalry", "label": "French right wing cavalry"},
            {"id": "fr-left", "side": "fr", "kind": "heavy_cavalry", "label": "French left wing cavalry"},
            {"id": "fr-inf1", "side": "fr", "kind": "infantry", "label": "French first line foot", "strength": "of 16,000 foot"},
            {"id": "fr-inf2", "side": "fr", "kind": "infantry", "label": "French second line foot"},
            {"id": "fr-guns", "side": "fr", "kind": "artillery", "label": "French guns (12)", "strength": "12 guns"},
            {"id": "fr-reserve", "side": "fr", "kind": "cavalry", "label": "French reserve"},
            {"id": "fr-army", "side": "fr", "kind": "army", "label": "French army on the march"},
            {"id": "fr-enghien", "side": "fr", "kind": "commander", "label": "Enghien"},
            {"id": "fr-laferte", "side": "fr", "kind": "commander", "label": "La Ferte"},
            {"id": "sp-left", "side": "sp", "kind": "heavy_cavalry", "label": "Spanish left cavalry"},
            {"id": "sp-right", "side": "sp", "kind": "heavy_cavalry", "label": "Spanish right cavalry"},
            {"id": "sp-tercios", "side": "sp", "kind": "pikemen", "label": "Spanish tercios"},
            {"id": "sp-merc", "side": "sp", "kind": "infantry", "label": "German and Walloon foot"},
            {"id": "sp-guns", "side": "sp", "kind": "artillery", "label": "Spanish guns (18)", "strength": "18 guns"},
            {"id": "sp-siege", "side": "sp", "kind": "camp", "label": "Siege lines at Rocroi"},
            {"id": "sp-melo", "side": "sp", "kind": "commander", "label": "de Melo"},
            {"id": "sp-fontaines", "side": "sp", "kind": "commander", "label": "Fontaines"},
        ],
        terrain=[
            {"id": "rocroi", "kind": "town", "label": "Rocroi", "at": list(ANCHOR)},
            {"id": "rocroi-works", "kind": "fortification", "label": "Rocroi fortress", "area": rocroi_ring},
            {"id": "ridge", "kind": "ridge", "label": "French ridge", "conjectural": True,
             "line": [X(-1530, -1700), X(-1530, 0), X(-1530, 1700)]},
            {"id": "woods", "kind": "woods", "label": "Woods of the defile", "conjectural": True,
             "area": ellipse(X(-2300, -1500), 900, 600, 20)},
            {"id": "marsh", "kind": "marsh", "label": "Marsh", "conjectural": True,
             "area": ellipse(X(-2400, 1500), 800, 500, 0)},
            {"id": "road", "kind": "road", "label": "Approach through the defile", "conjectural": True,
             "line": [X(-4500, 400), X(-3200, 300), X(-2200, 150), X(-1000, 0), X(-50, 0)]},
        ])
