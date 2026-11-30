"""Battle of Leipzig, 16-19 October 1813 - map story builder.

Anchors (places, OSM): Probstheida (origin), Wachau, Liebertwolkwitz, Dolitz, Lossnig, Stotteritz, Holzhausen,
Moeckern, Lindenau, Paunsdorf, Schonefeld, Taucha, Galgenberg peak, Leipzig centre; the Parthe line is OSM.
Pleisse and Weisse Elster lines from places are fragments, so they are hand-drawn and marked conjectural.
Orientation: French hold a ring round Leipzig, facing south and east on 16 Oct (Wachau, Liebertwolkwitz), facing
north at Moeckern and west at Lindenau; on 18 Oct the contracted French line faces outward on every side, with
the Allies converging from south, east and north. The only retreat is west over the Elster bridge.
Sources: Wikipedia Battle of Leipzig (sections Preparations, Battle, Aftermath), via research tool.
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, facing_off, local_frame

ANCHOR = (12.4273, 51.30632)  # Probstheida
P = local_frame(ANCHOR)

PARTHE = [[12.4126, 51.36251], [12.39295, 51.35127], [12.37447, 51.34779], [12.35856, 51.35721], [12.34994, 51.35644]]
PARTHE_E = [[12.49507, 51.38219], [12.48403, 51.39578], [12.47944, 51.39254], [12.45516, 51.39095],
            [12.43658, 51.38156], [12.42538, 51.38327], [12.4126, 51.36251]]
PLEISSE = [P(-3000, -5500), P(-3300, -3300), P(-3900, -1500), P(-4100, -300), P(-3900, 1700), P(-3900, 3300)]
# North of P(-5100, 2600) the line follows the OSM Elstermühlgraben, where the bridge was blown.
ELSTER = [P(-5600, -4800), P(-5700, -1500), P(-5200, 1000), P(-5100, 2600), P(-4745, 3517), P(-4652, 3780),
          P(-4302, 4096), P(-4339, 4436), P(-4678, 4508), P(-5226, 4927)]

LEIPZIG = P(-3654, 3815)
BRIDGE = P(-4450, 3962)  # by Gottschedstraße, site of the bridge-blasting monument


def far(st, *uids):
    for u in uids:
        st.put(u, frame=False)


def near(st, *uids):
    for u in uids:
        st.put(u, frame=True)


def build() -> dict:
    st = Story()

    # ---- 1 dispositions, 16 October dawn ----
    st.step("dispositions", "A ring round Leipzig", "Before the attacks, 16 October", """
        Napoleon has gathered his army around Leipzig, concentrated from Taucha through Stötteritz, where he has
        his command post. Marshals Ney and Marmont hold the north, Poniatowski and Augereau the Pleiße side, and
        MacDonald and Lauriston the commanding village of Liebertwolkwitz. The rivers that join at the city let him
        shift troops from one sector to another faster than the Allies can. The Austrian-led Army of Bohemia comes
        up from the south and Blücher's Army of Silesia from the north; the Allies are stronger in number but have
        not yet all arrived.""")
    st.put("fr-poniatowski", at=P(-2900, -2600), facing=200, width=1200, depth=60, state="ready")
    st.put("fr-centre", at=P(150, -3300), facing=180, width=1200, depth=60, state="ready")
    st.put("fr-right", at=P(2400, -2500), facing=135, width=1400, depth=60, state="ready")
    st.put("fr-guard", at=P(-600, 1100), facing=180, width=700, depth=80, state="ready")
    st.put("fr-murat", at=P(800, -1700), facing=180, width=600, depth=80, state="ready")
    st.put("fr-marmont", at=P(-5000, 6800), facing=10, width=1400, depth=60, state="ready")
    st.put("fr-bertrand", at=P(-6100, 2800), facing=270, width=900, depth=60, state="ready")
    st.put("al-merveldt", at=P(-2900, -4300), facing=20, width=1000, depth=60, state="ready")
    st.put("al-kleist", at=P(-1600, -4900), facing=350, width=900, depth=60, state="ready")
    st.put("al-russian2", at=P(300, -4900), facing=5, width=1200, depth=60, state="ready")
    st.put("al-klenau", at=P(3500, -3900), facing=320, width=1600, depth=60, state="ready")
    st.put("al-cavalry", at=P(1800, -5300), facing=350, width=900, depth=60, state="ready")
    st.put("al-reserve", at=P(1500, -8000), facing=0, width=1200, depth=80, state="ready", frame=False)
    st.put("al-blucher", at=P(-4800, 9200), facing=190, width=1800, depth=60, state="ready")
    st.put("al-gyulay", at=P(-8000, 2500), facing=90, width=900, depth=60, state="ready")
    st.pin("napoleon", "fr-guard")
    st.note(P(-640, 1500), "Stötteritz: Napoleon's command post", "label")

    # ---- 2 south morning ----
    st.step("south-morning", "Attacks along the Pleiße and on the heights", "First attacks, 16 October", """
        The Allied columns advance into the French line. Merveldt's Austrian II Corps goes for Connewitz but finds
        the approaches covered by guns and skirmishers; Merveldt himself is wounded and captured, and his
        Austrians turn on Dölitz, where the fight seesaws. Kleist attacks Markkleeberg, where Austrian, Russian and
        Prussian troops fight Poniatowski's Poles and the French for the village. At Wachau the Russian II Corps,
        supported by a Prussian brigade, attacks unaware that French troops are waiting, and is caught in the flank
        and mauled; the Prussians who fight their way into the village are blasted out by French artillery.
        Klenau's Austrians take Liebertwolkwitz and are thrown out again by a counterattack.""")
    far(st, "fr-marmont", "fr-bertrand", "al-blucher", "al-gyulay")
    st.put("al-merveldt", facing_off(st.pl("fr-poniatowski"), depth=60, gap=8), move="attack", state="engaged")
    st.put("fr-poniatowski", state="engaged")
    st.put("al-kleist", at=P(-2400, -3500), facing=315, move="attack", state="engaged")
    st.put("al-russian2", facing_off(st.pl("fr-centre"), depth=60, gap=8), move="attack", state="engaged")
    st.put("fr-centre", state="engaged")
    st.put("al-klenau", facing_off(st.pl("fr-right"), depth=60, gap=8), move="attack", state="engaged")
    st.put("fr-right", state="engaged")
    st.note(P(-2500, -2100), "Dölitz: manor and mill burn", "event")
    st.note(P(170, -3000), "Wachau changes hands", "clash")

    # ---- 3 grand battery ----
    st.step("grand-battery", "Drouot's grand battery and Murat's charge", "16 October", """
        Napoleon orders Drouot to mass about 150 guns on the Galgenberg, the Gallows Hill, and they batter the
        exposed Russian II Corps and drive the supporting Prussians to cover, opening the hole Napoleon wants. Murat
        is then loosed with roughly 10,000 French, Italian and Saxon cavalry, but in massive columns. Smaller, more
        mobile Russian, Prussian and Austrian cavalry formations harass them back to their own guns, where the
        French Guard Dragoons save them.""")
    st.put("fr-battery", at=P(1450, -2700), facing=160, width=700, depth=40, state="engaged")
    st.fire("fr-battery", st.at("al-russian2"), "grand battery")
    st.put("fr-murat", at=P(500, -3700), facing=185, move="charge", state="engaged")
    st.put("al-cavalry", at=P(900, -4200), facing=0, move="attack", state="engaged")
    st.put("al-russian2", state="wavering")
    st.note(P(1450, -2300), "Galgenberg: c. 150 guns", "label", conjectural=True)

    # ---- 4 allied counter ----
    st.step("allied-counter", "The Allied reserves restore the line", "Later, 16 October", """
        The Young Guard goes in and retakes both Liebertwolkwitz and Wachau, but the Allies answer with the
        Russian Guard and Austrian grenadiers backed by Russian cuirassiers. The elite infantry form squares that
        shoot French cavalry from their saddles, and the counterattack overruns French batteries. On the southern
        front Napoleon gains ground yet cannot break the Allied line, and the Austrian attacks along the Pleiße,
        part of Schwarzenberg's first plan, end in failure.""")
    st.put("al-reserve", at=P(500, -4600), facing=0, frame=True, move="advance", state="engaged")
    st.put("fr-guard", at=P(250, -2700), facing=180, move="attack", state="engaged")
    st.put("fr-murat", at=P(800, -2200), facing=0, move="retreat", state="ready")
    st.put("al-russian2", at=P(-400, -4300), facing=0, move="retreat", state="ready")
    st.put("fr-battery", state="ready")

    # ---- 5 north ----
    st.step("north", "Möckern and Lindenau", "16 October, into the night", """
        In the north Blücher's Army of Silesia, with Langeron's Russians and Yorck's Prussians, attacks Marmont's
        VI Corps at Möckern. Walls, a manor and a high dike turn the village into a fortress and the ground to the
        west is too wooded and swampy for guns. The fighting lasts well into the night; an attack by Prussian
        hussars inflicts serious losses, and the French, sharply repulsed, lose a further 2,000 prisoners. At Lindenau, Gyulay's Austrian III Corps makes a
        first success until Ney sends Bertrand's IV Corps to hold the suburb. The day ends as a draw.""")
    far(st, "fr-poniatowski", "fr-centre", "fr-right", "fr-guard", "fr-murat", "fr-battery",
        "al-merveldt", "al-kleist", "al-russian2", "al-klenau", "al-cavalry", "al-reserve", "napoleon")
    near(st, "fr-marmont", "fr-bertrand", "al-blucher", "al-gyulay")
    st.put("al-blucher", facing_off(st.pl("fr-marmont"), depth=60, gap=8), move="attack", state="engaged")
    st.put("fr-marmont", state="engaged")
    st.put("al-gyulay", facing_off(st.pl("fr-bertrand"), depth=60, gap=8), move="attack", state="engaged")
    st.put("fr-bertrand", state="engaged")
    st.note(P(-5000, 7400), "Möckern: loopholed walls and manor", "clash")
    st.note(P(-6300, 2800), "Lindenau: Bertrand holds the road west", "clash")

    # ---- 6 17 October ----
    st.step("pause", "A pause, and an offer refused", "17 October", """
        The 17th brings only two actions: Sacken's Russians drive Dąbrowski's Poles out of Gohlis, and Allied
        cavalry drive off Arrighi's French cavalry corps with great losses. The French get only about 14,000
        reinforcements; the Allies are joined by some 145,000 men, Bennigsen's Army of Poland and Charles John's
        Army of the North. Napoleon sees that he is being enclosed and sends the captured Merveldt back on parole
        with an offer: he will give up the Oder and Vistula fortresses if allowed to fall back behind the Saale.
        The three monarchs decline. Still hoping for one more great victory, he does not yet withdraw.""")
    near(st, "fr-poniatowski", "fr-centre", "fr-right", "fr-guard", "fr-murat", "al-merveldt", "al-kleist",
         "al-russian2", "al-klenau", "napoleon", "fr-marmont", "fr-bertrand", "al-blucher", "al-gyulay")
    st.hide("fr-battery")
    st.hide("al-cavalry")
    st.hide("al-reserve")
    st.put("al-bennigsen", at=P(6800, -2600), facing=300, width=1400, depth=60, state="ready", move="march", start=P(9000, -4000))
    st.put("al-north", at=P(5400, 9500), facing=220, width=1400, depth=60, state="ready", move="march", start=P(8500, 12000))
    for u in ("fr-poniatowski", "fr-centre", "fr-right", "al-merveldt", "al-kleist", "al-russian2", "al-klenau",
              "fr-marmont", "al-blucher", "fr-bertrand", "al-gyulay"):
        st.put(u, state="ready")
    st.put("fr-centre", at=P(0, -2500), facing=180)
    st.put("fr-right", at=P(2000, -2000), facing=135)
    st.put("fr-poniatowski", at=P(-2800, -2200), facing=200)
    st.put("al-russian2", at=P(100, -4000), facing=0)
    st.put("al-klenau", at=P(3300, -3700), facing=320, move="retreat")
    st.put("al-merveldt", at=P(-2700, -3600), facing=20, move="retreat")
    st.put("al-kleist", at=P(-1500, -4200), facing=350, move="retreat")
    st.put("fr-guard", at=P(-100, -900), facing=180, move="retreat")
    st.put("fr-murat", at=P(700, -1500), facing=180)
    st.note(P(-1200, 800), "Napoleon's armistice offer", "event", conjectural=True)

    # ---- 7 18 October encirclement ----
    st.step("encirclement", "18 October: the ring closes", "Morning, 18 October", """
        The French now hold the villages nearer the city: Connewitz, Dölitz, Lößnig, Probstheida and Stötteritz
        to the south and south-east, and Paunsdorf and Schönefeld on the north-east side, where Ney commands and
        Reynier's VII Corps includes the Saxons; Wachau is left empty. The Allies attack from every side: Blücher
        and Charles John from the north, Barclay, Bennigsen and Hesse-Homburg from the south, Gyulay from the west.
        Barclay's two columns head for Probstheida by Wachau and Liebertwolkwitz. That morning Charles John and
        Blücher agree that the Army of the North will cross the Parthe at Taucha, reinforced by Langeron's corps
        from Blücher's army.""")
    st.put("fr-poniatowski", at=P(-3000, -1100), facing=200, move="retreat")
    st.put("fr-centre", at=P(0, -300), facing=190, move="retreat")
    st.put("fr-right", at=P(1900, 300), facing=110, move="retreat", width=1600)
    st.put("fr-murat", at=P(300, 400), facing=180, move="retreat")
    st.put("fr-guard", at=P(-700, 1300), facing=180, move="march")
    st.put("fr-marmont", at=P(-1300, 5600), facing=20, width=1200, move="march")
    st.put("fr-reynier", at=P(2400, 5200), facing=60, width=1000, depth=60, state="ready")
    st.put("al-merveldt", at=P(-2900, -2300), facing=20, move="advance")
    st.put("al-kleist", at=P(-300, -3000), facing=0, move="advance")
    st.put("al-wittgenstein", at=P(2600, -2500), facing=350, width=1200, depth=60, state="ready", move="advance", start=P(2600, -4800))
    st.put("al-klenau", at=P(4300, -1300), facing=300, move="advance")
    st.put("al-bennigsen", at=P(5200, -300), facing=290, move="advance")
    st.put("al-russian2", at=P(-100, -3800), facing=0, move="advance")
    st.put("al-blucher", at=P(-3200, 8200), facing=185, move="advance", width=1500)
    st.put("al-north", at=P(3800, 8300), facing=220, move="advance")
    st.put("al-langeron", at=P(900, 8000), facing=200, width=1000, depth=60, state="ready", move="advance", start=P(-1500, 10500))
    far(st, "al-gyulay", "fr-bertrand")
    st.note(P(4600, 8170), "Taucha: Army of the North crosses the Parthe", "label")

    # ---- 8 Probstheida ----
    st.step("probstheida", "Probstheida: the bloodiest village", "Day, 18 October", """
        About 60,000 men under Barclay push in two columns at Probstheida, a village behind high garden walls that
        the French have strengthened with guns and reserves. The Prussians go first, because the Russians have
        taken most of the losses so far; their jägers are driven back, and French Guard artillery wins the duel.
        Murat's cuirassiers hit the weakened Prussians, and Russian horsemen drive them off. Raevsky's Russians take
        the gardens in a third assault but are driven back by the newly arrived French Imperial Guard. Schwarzenberg
        asks Alexander to send in the Russian Guard; the emperor orders more assaults instead.""")
    far(st, "al-blucher", "al-north", "al-langeron", "fr-reynier", "fr-marmont")
    st.put("al-kleist", facing_off(st.pl("fr-centre"), depth=60, gap=8), move="attack", state="engaged")
    st.put("fr-centre", state="engaged")
    st.put("al-wittgenstein", at=P(1700, -700), facing=330, width=1200, move="attack", state="engaged")
    st.put("fr-right", state="engaged")
    st.put("fr-murat", at=P(-100, -700), facing=170, move="charge", state="engaged", width=500)
    st.put("al-russian2", at=P(-300, -1300), facing=0, move="attack", state="engaged")
    st.put("al-merveldt", at=P(-2900, -1800), facing=20, state="engaged")
    st.put("fr-poniatowski", state="engaged")
    st.put("al-bennigsen", at=P(3200, 700), facing=290, move="advance", state="engaged")
    st.put("al-klenau", at=P(4000, -600), facing=300, state="ready")
    st.note(P(172, 0), "Probstheida: walls, guns, Guard reserve", "clash")
    st.note(P(-3100, -900), "Austrians take Lößnig; Dölitz contested", "label")

    # ---- 9 north-east ----
    st.step("north-east", "Paunsdorf and Schönefeld; the Saxons defect", "18 October", """
        On the north-east side Langeron's corps crosses the Parthe by pontoon bridges and a flying bridge. A Russian
        and Austrian attack on Paunsdorf is driven back by French counterattacks and canister, until Captain
        Bogue's British Rocket Brigade fires Congreve rockets into the village and the Franco-Saxon defenders fall
        back in disorder. Bogue is shot dead soon after; the French Guard retakes the village, but Ney finally
        judges it untenable and orders a withdrawal. Schönefeld is stormed repeatedly and
        taken by Langeron's Russians, and both villages burn. About 5,400 Saxons of Reynier's VII Corps go over to
        the Coalition, joined by Württemberg cavalry, and the French line at Paunsdorf has to fall back.""")
    far(st, "al-merveldt", "al-kleist", "al-russian2", "al-wittgenstein", "al-klenau", "al-bennigsen",
        "fr-poniatowski", "fr-centre", "fr-right", "fr-murat", "fr-guard", "napoleon")
    near(st, "fr-reynier", "fr-marmont", "al-north", "al-langeron")
    st.put("al-langeron", at=P(-700, 6700), facing=190, move="attack", state="engaged")
    st.put("fr-marmont", state="engaged")
    st.put("al-north", at=P(3100, 6900), facing=215, move="attack", state="engaged", width=1500)
    st.put("fr-reynier", at=P(2400, 5200), facing=60, state="engaged")
    st.put("sx-defectors", at=P(2200, 5300), facing=60, width=600, depth=50, state="ready")
    st.put("sx-defectors", at=P(3000, 6000), facing=230, move="march")
    st.put("fr-reynier", at=P(1700, 5000), facing=60, move="retreat")
    st.note(P(2900, 5190), "Paunsdorf: Congreve rockets", "event")
    st.note(P(-1320, 5990), "Schönefeld burns", "event")

    # ---- 10 night retreat ----
    st.step("night-retreat", "The night withdrawal", "Night, 18-19 October", """
        By the end of the day the French artillery has only 20,000 rounds left, but in the west Bertrand's IV Corps has
        driven Gyulay's Austrians away from Lindenau, clearing the road for a retreat. Napoleon treats the battle as
        lost. He makes Poniatowski a marshal of the Empire, the only foreigner so honoured, and orders a silent
        withdrawal from Connewitz, Probstheida, Stötteritz and Reudnitz through Leipzig and over the single bridge
        across the Elster, with the troops at Lindenau marching for Weißenfels.
        Weak rearguards hold the villages; Reynier's, Poniatowski's and MacDonald's corps are to hold Leipzig for a
        day or more. The Allied outposts, probing in the dark, do not realise the French are leaving.""")
    near(st, "fr-poniatowski", "fr-centre", "fr-right", "fr-murat", "fr-guard", "napoleon", "fr-marmont",
         "al-kleist", "al-wittgenstein", "al-north", "al-langeron", "al-merveldt")
    st.put("fr-poniatowski", at=P(-3700, 2500), facing=270, move="retreat", state="ready", width=900)
    st.put("fr-centre", at=P(-3300, 1500), facing=270, move="retreat", state="ready", width=800)
    st.put("fr-right", at=P(-1900, 2000), facing=270, move="retreat", state="ready", width=900)
    st.put("fr-murat", at=P(-2700, 2900), facing=270, move="retreat", state="ready")
    st.put("fr-guard", at=P(-4300, 3900), facing=270, move="march", state="ready")
    st.put("fr-marmont", at=P(-3000, 4200), facing=270, move="retreat", state="ready", width=900)
    st.put("fr-rearguard", at=LEIPZIG, facing=90, width=700, depth=70, state="ready")
    st.put("sx-defectors", state="ready")
    for u, a in (("al-kleist", P(-300, -1200)), ("al-wittgenstein", P(1500, -200)), ("al-merveldt", P(-2900, -1500)),
                 ("al-north", P(3000, 6500)), ("al-langeron", P(-600, 6500))):
        st.put(u, at=a, state="ready")
    st.hide("al-russian2")
    st.hide("al-klenau")
    st.hide("al-gyulay")
    st.hide("fr-bertrand")
    far(st, "al-bennigsen", "fr-reynier", "al-blucher")
    st.note(P(-3250, 3900), "Grimma Gate: walls loopholed", "label", conjectural=True)

    # ---- 11 19 October assault ----
    st.step("city-assault", "The assault on Leipzig", "Morning, 19 October", """
        The Allies learn of the evacuation only at about seven and, between eight and nine, assault from north,
        south and east. In the city Oudinot's roughly 30,000 men fight a hard rearguard from street to street,
        behind barricades and in houses, as Russians and Prussians break in through the Halle and Grimma gates.
        Charles John, at his officers' urging, sends in his Swedish light infantry, who capture 647 prisoners.
        Civilians shelter indoors while the fighting rages.""")
    near(st, "al-blucher", "al-bennigsen", "fr-reynier")
    st.put("fr-rearguard", state="engaged")
    st.put("al-blucher", at=P(-3300, 5300), facing=190, move="attack", state="engaged", width=1200)
    st.put("al-langeron", at=P(-2300, 4900), facing=210, move="attack", state="engaged", width=900)
    st.put("al-north", at=P(-1600, 4300), facing=230, move="attack", state="engaged", width=900)
    st.put("al-wittgenstein", at=P(-2200, 3000), facing=320, move="attack", state="engaged", width=900)
    st.put("al-kleist", at=P(-2600, 2300), facing=330, move="attack", state="engaged", width=800)
    st.put("al-bennigsen", at=P(-1000, 3600), facing=290, move="attack", state="engaged", width=900)
    st.put("fr-reynier", at=P(-2900, 4700), facing=40, state="engaged", width=700, move="retreat")
    st.put("fr-centre", at=P(-4400, 2400), facing=270, state="ready", move="retreat")
    st.put("fr-right", at=P(-3500, 2700), facing=150, state="engaged", move="retreat")
    st.put("fr-poniatowski", at=P(-4300, 3200), facing=270, state="ready", move="retreat")
    st.put("fr-marmont", at=P(-5600, 3700), facing=270, state="ready", move="retreat")
    st.put("fr-murat", at=P(-5300, 4300), facing=270, state="ready", move="march")
    st.put("fr-guard", at=P(-6300, 3900), facing=270, state="ready", move="march")
    far(st, "al-merveldt")
    st.note(P(-3000, 4100), "Halle and Grimma gates stormed", "clash")

    # ---- 12 bridge ----
    st.step("bridge", "The bridge is blown", "About 1 pm, 19 October", """
        Napoleon's army has only one bridge over the Elster, and the officer charged with destroying it hands the job
        down through a colonel to a corporal who knows nothing of the timetable. He lights the fuses at about one
        o'clock while the bridge is still crowded and Oudinot's rearguard is still in the city. The blast and the
        panic that follows turn the retreat into a rout in which thousands of French troops die and about 30,000
        are captured. Oudinot and MacDonald swim across; the wounded Poniatowski drowns. The remnants that have
        crossed the Elster fall back towards the Rhine at a fast pace; the exhausted Allies cannot pursue them at
        once.""")
    st.state("elster-bridge", state="destroyed")
    st.put("fr-rearguard", at=P(-4300, 3500), facing=270, state="routed", move="rout", width=500)
    st.put("fr-poniatowski", at=P(-4580, 3700), facing=270, state="routed", width=500)
    st.put("fr-right", state="routed")
    st.put("al-blucher", at=P(-3500, 4300), facing=240, move="pursuit", state="engaged")
    st.put("al-langeron", at=P(-3000, 4000), facing=250, move="pursuit")
    st.put("al-wittgenstein", at=P(-3300, 3200), facing=270, move="pursuit")
    st.put("al-north", at=P(-2600, 3700), facing=250, move="pursuit")
    st.put("al-kleist", at=P(-3300, 2600), facing=300, move="pursuit")
    st.put("al-bennigsen", at=P(-2100, 3400), facing=270, move="pursuit")
    st.note(BRIDGE, "Bridge fired early", "death")
    st.note(P(-4680, 3690), "Poniatowski drowns", "death", conjectural=True)

    return st.doc(
        slug="battle-of-leipzig", kind="battle", schema=3,
        entity={"name": "Battle of Leipzig", "wikidata": "Q151005"},
        title="Battle of Leipzig (Battle of the Nations)", date_label="16-19 October 1813", year=1813,
        intro=("In October 1813 Napoleon, weakened by the loss of the Grande Armée in Russia and by a summer of "
               "defeats suffered by his marshals, concentrated about 200,000 men around Leipzig in "
               "Saxony. Converging on him came the Russian, Austrian, Prussian and Swedish armies of the Sixth "
               "Coalition, some 360,000 in all. Over four days the two sides fought the "
               "largest battle of the Napoleonic wars: a drawn first day south and north of the city, a day of "
               "reinforcement and a refused armistice, a third day of Allied attacks from every side while the "
               "French kept the road west open at Lindenau, and a final fight in the streets and at the Elster "
               "bridge. The French lost their grip on Germany."),
        outcome=("Coalition victory: Napoleon's army retreated west over the Rhine, the Confederation of the Rhine "
                 "dissolved, and French control east of the Rhine ended."),
        uncertainty=("Strength and loss figures differ. The French and their allies are given as about 177,000 men "
                     "and 700 guns on 16-17 October and 195,000 and 900 guns on 18-19 October; another count gives "
                     "198,000 French, Poles, Italians and Confederation Germans, and other estimates up to 225,000, "
                     "with 900 guns over the four days. The Coalition is given as 257,000 men and 1,145 guns, then 359,000 and "
                     "1,500 guns; other counts give around 380,000 with 1,500 guns, or "
                     "360,000. Casualties for both sides together are put at 133,000 in one figure and at "
                     "80,000 to 110,000 killed, wounded or missing in another. Coalition losses are given as "
                     "54,000-80,000, or about 54,000 (official Allied tally 53,804). French losses include about "
                     "38,000 killed and wounded; prisoners are given as 30,000-36,000 (15,000 of them wounded), as "
                     "15,000 able-bodied men and 21,000 wounded or sick, or as 15,000. The Saxons who changed sides "
                     "are given as 5,400 and as 5,000-6,000. Poniatowski's promotion to marshal is placed on the "
                     "night of 18 October in one account and on 16 October in another. The Leipzig rearguard is "
                     "described both as Oudinot's 30,000 men and as the corps of Reynier, Poniatowski and MacDonald. "
                     "The retreat is called disastrous and disorganized, yet the remnants that crossed the "
                     "Elster are said to have begun a well-ordered retreat. The lines, the Galgenberg "
                     "battery, the course of the Pleiße and Elster, the site of the bridge and the retreat paths are "
                     "reconstructed; unit blocks are not to scale."),
        sources=[{"title": "Battle of Leipzig - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Leipzig",
                  "kind": "web"}],
        sides=[
            {"id": "a", "name": "French Empire and allies", "color": "#1d4ed8",
             "polity": {"name": "First French Empire", "wikidata": "Q71084"},
             "commanders": [{"name": "Napoleon", "wikidata": "Q517", "role": "emperor"},
                            {"name": "Józef Poniatowski", "wikidata": "Q154382", "role": "VIII Corps; died 19 Oct"},
                            {"name": "Joachim Murat", "wikidata": "Q151173", "role": "cavalry"},
                            {"name": "Michel Ney", "wikidata": "Q40756", "role": "northern front"}],
             "strength": "c. 177,000 and 700 guns (16-17 Oct); c. 195,000 and 900 guns (18-19 Oct)",
             "losses": "60,000-79,000 incl. 30,000-36,000 captured; 325 guns"},
            {"id": "b", "name": "Sixth Coalition", "color": "#b91c1c",
             "polity": {"name": "Russian Empire", "wikidata": "Q34266"},
             "commanders": [{"name": "Karl von Schwarzenberg", "wikidata": "Q163755", "role": "commander-in-chief"},
                            {"name": "Alexander I", "wikidata": "Q15193", "role": "Russian emperor"},
                            {"name": "Gebhard von Blücher", "wikidata": "Q153522", "role": "Army of Silesia"},
                            {"name": "Charles John", "wikidata": "Q52927", "role": "Army of the North"},
                            {"name": "Levin von Bennigsen", "wikidata": "Q57777", "role": "Army of Poland"}],
             "strength": "c. 257,000 and 1,145 guns (16-17 Oct); c. 359,000 and 1,500 guns (18-19 Oct)",
             "losses": "54,000-80,000 (official Allied tally 53,804)"},
        ],
        units=[
            {"id": "fr-poniatowski", "side": "a", "kind": "infantry", "label": "Poniatowski, Augereau"},
            {"id": "fr-centre", "side": "a", "kind": "infantry", "label": "French centre"},
            {"id": "fr-right", "side": "a", "kind": "infantry", "label": "MacDonald, Lauriston", "strength": "c. 18,000"},
            {"id": "fr-guard", "side": "a", "kind": "heavy_infantry", "label": "Young Guard, reserves"},
            {"id": "fr-murat", "side": "a", "kind": "heavy_cavalry", "label": "Murat's cavalry", "strength": "c. 10,000"},
            {"id": "fr-battery", "side": "a", "kind": "artillery", "label": "Drouot's grand battery", "strength": "c. 150 guns"},
            {"id": "fr-marmont", "side": "a", "kind": "infantry", "label": "Marmont, VI Corps"},
            {"id": "fr-bertrand", "side": "a", "kind": "infantry", "label": "Bertrand, IV Corps"},
            {"id": "fr-reynier", "side": "a", "kind": "infantry", "label": "Reynier, VII Corps"},
            {"id": "fr-rearguard", "side": "a", "kind": "infantry", "label": "Leipzig rearguard", "strength": "c. 30,000"},
            {"id": "napoleon", "side": "a", "kind": "commander", "label": "Napoleon"},
            {"id": "al-merveldt", "side": "b", "kind": "infantry", "label": "Merveldt, Austrian II Corps"},
            {"id": "al-kleist", "side": "b", "kind": "infantry", "label": "Kleist's column"},
            {"id": "al-russian2", "side": "b", "kind": "infantry", "label": "Russian II Corps"},
            {"id": "al-klenau", "side": "b", "kind": "infantry", "label": "Klenau, Austrian IV Corps", "strength": "c. 24,500"},
            {"id": "al-cavalry", "side": "b", "kind": "cavalry", "label": "Allied cavalry"},
            {"id": "al-reserve", "side": "b", "kind": "heavy_infantry", "label": "Guards, grenadiers, cuirassiers"},
            {"id": "al-wittgenstein", "side": "b", "kind": "infantry", "label": "Wittgenstein's column"},
            {"id": "al-bennigsen", "side": "b", "kind": "infantry", "label": "Bennigsen, Army of Poland"},
            {"id": "al-blucher", "side": "b", "kind": "infantry", "label": "Blücher's Prussians"},
            {"id": "al-gyulay", "side": "b", "kind": "infantry", "label": "Gyulay, Austrian III Corps"},
            {"id": "al-langeron", "side": "b", "kind": "infantry", "label": "Langeron's Russians"},
            {"id": "al-north", "side": "b", "kind": "infantry", "label": "Army of the North"},
            {"id": "sx-defectors", "side": "b", "kind": "infantry", "label": "Saxon defectors", "strength": "c. 5,400"},
        ],
        terrain=[
            {"id": "pleisse", "kind": "river", "label": "Pleiße", "line": PLEISSE, "conjectural": True},
            {"id": "elster", "kind": "river", "label": "White Elster", "line": ELSTER, "conjectural": True},
            {"id": "parthe", "kind": "river", "label": "Parthe", "line": PARTHE_E[:-1] + PARTHE},
            {"id": "leipzig", "kind": "city", "label": "Leipzig", "at": LEIPZIG},
            {"id": "wachau", "kind": "village", "label": "Wachau", "at": P(172, -3396)},
            {"id": "liebert", "kind": "village", "label": "Liebertwolkwitz", "at": P(2547, -2633)},
            {"id": "probst", "kind": "village", "label": "Probstheida", "at": P(0, 0)},
            {"id": "markkl", "kind": "village", "label": "Markkleeberg", "at": P(-2200, -3170)},
            {"id": "dolitz", "kind": "village", "label": "Dölitz", "at": P(-2517, -2035)},
            {"id": "mockern", "kind": "village", "label": "Möckern", "at": P(-5190, 7210)},
            {"id": "lindenau", "kind": "village", "label": "Lindenau", "at": P(-6540, 2970)},
            {"id": "paunsdorf", "kind": "village", "label": "Paunsdorf", "at": P(2890, 5190)},
            {"id": "schonefeld", "kind": "village", "label": "Schönefeld", "at": P(-1320, 5990)},
            {"id": "galgenberg", "kind": "hill", "label": "Galgenberg", "area": ellipse_ring(P(1432, -2875), 350, 250),
             "conjectural": True},
            {"id": "elster-bridge", "kind": "bridge", "label": "Elster bridge", "at": BRIDGE, "conjectural": True},
        ],
    )


def ellipse_ring(centre, rx, ry):
    from pipeline.map_stories.geo import ellipse
    return ellipse(centre, rx, ry)
