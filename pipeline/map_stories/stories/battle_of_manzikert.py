"""Battle of Manzikert, 26 August 1071 - map story builder.

Anchors: Malazgirt town (OSM, 42.54095 39.14614) as Manzikert; Ahlat (DB point 42.487735 38.754156) for Khliat; Murat Nehri line from places.
Orientation (conjectural, sources give no compass): Byzantines advanced from Manzikert eastwards, facing 90; the
Seljuk crescent stood about 4 km east among the hills facing 270; Alp Arslan's camp further east. Byzantine left
(Bryennios) is north, right (Alyates) south, Doukas' reserve behind (west). Sources: Wikipedia, Battle of Manzikert.
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, ent, local_frame

ANCHOR = (42.54095, 39.14614)
P = local_frame(ANCHOR)
# Khliat = Ahlat (DB point 42.487735 38.754156), NW shore of Lake Van, about 44 km south: beyond a battle map's
# 20 km reach, so it is not drawn; the detachment's arrow just heads south on that bearing (arrival not recorded).
TOWARDS_KHLIAT = [42.4935, 39.05]
MURAT = [[42.5232, 39.22864], [42.527, 39.22248], [42.52404, 39.21836], [42.52877, 39.21716], [42.53036, 39.21503], [42.53002, 39.20629], [42.52623, 39.20325], [42.52016, 39.20164], [42.51773, 39.19257], [42.52479, 39.17938], [42.52409, 39.17606], [42.51849, 39.17423], [42.5181, 39.1712], [42.52413, 39.1613], [42.51498, 39.15615], [42.5083, 39.15498], [42.50118, 39.15733], [42.49229, 39.16758], [42.47722, 39.1663], [42.46911, 39.16284]]


def build() -> dict:
    st = Story()
    # 1 approach
    st.step("march", "The army splits on the march", "June to August 1071", """
        Romanos marched his composite army across Anatolia, resting at Sebasteia and reaching Theodosiopolis in June.
        Believing Alp Arslan was far off, he turned towards Lake Van to retake Manzikert and the fortress of Khliat.
        Near the end he divided his force: Joseph Tarchaniotes took part of the regulars, the Varangians and the
        Pecheneg and Frankish mercenaries towards Khliat, while the emperor went on to Manzikert. What became of
        Tarchaniotes is unclear, but he never rejoined the field army, which was left far smaller than planned.""")
    st.put("byz-army", at=P(-9000, 0), facing=90, width=900, depth=500, shape="block", label="Byzantine main army")
    st.put("tarchaniotes", at=P(-4000, -2500), facing=180, width=500, depth=250, label="Tarchaniotes' detachment (to Khliat)", conjectural=True)
    st.put("tarchaniotes", at=TOWARDS_KHLIAT, move="march", conjectural=True)
    st.put("seljuk-host", at=P(5500, 1500), facing=270, width=1200, depth=500, label="Seljuk host (hidden)", conjectural=True)
    st.step("manzikert", "Manzikert taken, 23 August", "23 August", """
        Romanos reached Manzikert and took it easily. Alp Arslan was already in the area with his allies, cavalry
        from Aleppo and Mosul, and Kurdish fighters sent by the Marwanid emir. His scouts knew exactly where the
        Byzantines were, while the emperor had no idea where the Sultan was. The Seljuks answered the capture with
        attacks by horse archers.""")
    st.put("byz-army", at=P(-400, 0), move="advance", width=1500, depth=600)
    st.hide("tarchaniotes")
    st.put("seljuk-host", at=P(4200, 1000), move="advance")
    st.step("foragers", "Foragers meet the Seljuk army", "24 August", """
        Foraging parties under Nikephoros Bryennios ran into the main Seljuk force and fell back on Manzikert.
        Romanos doubted it was the Sultan's whole army and sent the Armenian general Basilakes with cavalry; they
        were routed and Basilakes was captured. The emperor then drew up his men and sent Bryennios' left wing out,
        and it was nearly surrounded by the fast Turkish horsemen before it withdrew. At night the Seljuks vanished
        into the hills, leaving no target for a counter-attack.""")
    st.put("byz-cav", at=P(300, 600), facing=90, width=500, depth=60, label="Basilakes' cavalry", conjectural=True)
    st.put("seljuk-skirm", at=P(2400, 900), facing=270, width=1200, depth=60, label="Seljuk horse archers", conjectural=True)
    st.put("byz-cav", at=P(2000, 900), move="attack", state="engaged")
    st.put("seljuk-skirm", state="engaged")
    st.note(P(2200, 900), "Basilakes captured", "capture", conjectural=True)
    st.step("desertion", "Desertions and a refused peace", "25 August", """
        Some of the Turkic mercenaries met their Seljuk kinsmen and went over to them. An envoy came with peace
        terms, but Romanos refused: he wanted a decisive victory over the Turks to settle the eastern frontier,
        and he knew a second army would be hard and costly to raise. He tried to recall Tarchaniotes, who was by
        then out of reach. No fighting took place that day.""")
    st.hide("byz-cav")
    st.hide("seljuk-skirm")
    st.put("byz-army", at=P(-400, 0))
    st.step("deploy", "The two lines form up", "26 August, morning", """
        On 26 August the Byzantines formed a proper line of battle. Bryennios held the left wing, Theodore Alyates
        the right and the emperor the centre. Andronikos Doukas, son of Romanos' rival John Doukas, commanded the
        reserve in the rear; the historian Andrew Holt calls giving him so large a command a fateful decision.
        About four kilometres off, the Seljuks waited in a crescent.""")
    st.hide("byz-army")
    st.hide("seljuk-host")
    st.put("byz-left", at=P(300, 1150), facing=90, width=1100, depth=120, label="Left wing (Bryennios)")
    st.put("byz-centre", at=P(300, 0), facing=90, width=1100, depth=140, label="Centre (Romanos)")
    st.put("byz-right", at=P(300, -1150), facing=90, width=1100, depth=120, label="Right wing (Alyates)")
    st.put("byz-reserve", at=P(-700, 0), facing=90, width=1600, depth=120, label="Reserve (Doukas)")
    st.put("varangians", at=P(100, -250), facing=90, width=250, depth=60, label="Varangian Guard", conjectural=True)
    st.put("seljuk-centre", at=P(4100, 0), facing=270, width=1400, depth=100, shape="crescent", label="Seljuk centre", conjectural=True)
    st.put("seljuk-left", at=P(3700, 1900), facing=250, width=1500, depth=100, label="Seljuk wing (north)", conjectural=True)
    st.put("seljuk-right", at=P(3700, -1900), facing=290, width=1500, depth=100, label="Seljuk wing (south)", conjectural=True)
    st.put("seljuk-camp", at=P(6700, 150), label="Alp Arslan's camp", conjectural=True)
    st.put("romanos", at=P(300, 0)); st.pin("romanos", "byz-centre")
    st.put("alp-arslan", at=P(4100, 0)); st.pin("alp-arslan", "seljuk-centre")
    st.step("advance", "Into the arrows", "26 August, through the day", """
        The Byzantines marched towards the Seljuk crescent and horse archers shot at them as they closed. The
        crescent's middle kept drawing back while its wings moved round the Byzantine flanks. The Byzantines pressed
        on despite the arrows, and the fighting went on all day without either side gaining a decisive advantage.
        The wings took the worst of the arrows.""")
    for u, x in (("byz-left", 1800), ("byz-centre", 1800), ("byz-right", 1800)):
        st.put(u, at=P(x, st.at(u)[1] if False else {"byz-left": 1150, "byz-centre": 0, "byz-right": -1150}[u]), move="advance")
    st.put("byz-reserve", at=P(800, 0), move="advance")
    st.put("varangians", at=P(1600, -250), move="advance")
    st.put("seljuk-centre", at=P(5200, 0), move="back_water" if False else "retreat")
    st.put("seljuk-left", at=P(2800, 2100), facing=200, move="flank")
    st.put("seljuk-right", at=P(2800, -2100), facing=340, move="flank")
    st.step("camp", "Alp Arslan's camp is taken", "26 August, afternoon", """
        By the end of the afternoon the Byzantines had pushed through to Alp Arslan's camp and captured it. On the
        wings, where individual units tried to force the Seljuks into a pitched battle, the line almost broke up:
        the Seljuk cavalry simply disengaged when challenged, the characteristic tactic of steppe warriors. With the
        Seljuks avoiding battle, the army had no victory to show for a day of marching.""")
    st.put("byz-centre", at=P(6500, 100), move="advance", state="engaged")
    st.put("varangians", at=P(6300, -100), move="advance")
    st.put("seljuk-camp", state="captured", by="byz")
    st.put("byz-left", at=P(3300, 1400), move="advance", state="engaged")
    st.put("byz-right", at=P(3300, -1400), move="advance", state="engaged")
    st.put("seljuk-centre", at=P(7500, 1200), move="retreat", conjectural=True)
    st.put("seljuk-left", state="engaged"); st.put("seljuk-right", state="engaged")
    st.step("withdraw", "A withdrawal order goes wrong", "26 August, dusk", """
        With nothing gained, Romanos ordered a withdrawal as night fell. The right wing misunderstood the order.
        Andronikos Doukas, who was meant to cover the withdrawal, deliberately ignored it, announced that the
        emperor had been cut down and marched straight back to the Byzantine camp outside Manzikert, leaving the
        emperor's force uncovered. The army was now thoroughly confused, and the Seljuks saw their chance.""")
    st.put("byz-reserve", at=P(-1200, -300), move="retreat", facing=270, label="Reserve leaves the field")
    st.put("byz-centre", at=P(5200, 100), move="retreat", facing=270)
    st.put("varangians", at=P(5000, -100), move="retreat", facing=270)
    st.put("byz-right", at=P(2200, -1100), move="retreat", facing=270, state="wavering")
    st.put("byz-left", at=P(2400, 1100), move="retreat", facing=270)
    st.step("rout", "The wings collapse", "26 August, evening", """
        The Seljuks turned and attacked. The right wing, believing it had been betrayed by the Armenians or the
        Turkish auxiliaries, broke almost at once. Accounts disagree about who fled first: some authors say the
        Armenians ran first while the Turkish auxiliaries stayed loyal to the end; others that the Armenian foot
        stood firm and did not abandon the emperor. The left wing under Bryennios held out a little longer, then
        gave way as well.""")
    st.put("seljuk-centre", at=P(6200, 100), facing=270, move="attack", state="engaged", conjectural=True)
    st.put("seljuk-left", at=P(2200, 1500), facing=250, move="attack")
    st.put("seljuk-right", at=P(2000, -1600), facing=290, move="attack")
    st.put("byz-right", at=P(800, -1500), move="rout", state="routed")
    st.put("byz-left", at=P(900, 1500), move="retreat", state="wavering")
    st.step("encircled", "The emperor is surrounded", "26 August, night", """
        What was left of the centre, including Romanos and the Varangian Guard, was ringed by the Seljuks. The
        Armenian infantry and the emperor's own household troops took the heaviest losses. Romanos was wounded
        and captured. Survivors fled in the dark and were chased through the night but not beyond it, and by dawn
        the professional core of the Byzantine army was destroyed, while many levies under Doukas had already gone.""")
    st.put("seljuk-centre", at=P(4900, 0), move="attack", state="engaged")
    st.put("seljuk-left", at=P(4600, 900), facing=230, move="flank")
    st.put("seljuk-right", at=P(4600, -900), facing=310, move="flank")
    st.put("byz-centre", at=P(4800, 100), state="engaged", width=500, depth=250)
    st.put("varangians", state="engaged")
    st.put("byz-left", at=P(-400, 1600), move="rout", state="routed")
    st.put("byz-right", state="routed")
    st.note(P(4800, 100), "Romanos wounded and captured", "capture")
    st.step("captivity", "The emperor before the Sultan", "The week after the battle", """
        Romanos was brought before Alp Arslan, who at first could not believe the filthy, bloodied prisoner was the
        Roman emperor. After a symbolic humiliation he was treated kindly. During a week of captivity the two
        agreed terms: Antioch, Edessa, Hierapolis and Manzikert were to be given up, with a ransom of 1.5 million
        gold pieces and 360,000 a year after, plus a marriage alliance. Romanos left with an escort. At home the
        Doukas faction deposed him and defeated him in battle; he was blinded and died soon afterwards.""")
    st.put("seljuk-centre", at=P(5000, 0)); st.put("byz-centre", state="captured", by="sel")
    st.put("byz-centre", state="captured", by="sel")
    return st.doc(slug="battle-of-manzikert", kind="battle", schema=3,
        entity={"name": "Battle of Manzikert", "wikidata": "Q200032"},
        title="Battle of Manzikert", date_label="26 August 1071", year=1071,
        intro=("In 1071 the Byzantine emperor Romanos IV Diogenes led a large, mixed army into Armenia to recover fortresses lost to "
               "the Seljuks. He met the Seljuk sultan Alp Arslan near Manzikert, the modern town of Malazgirt in eastern Turkey. The "
               "Byzantine force had been split in half by a detachment sent towards Khliat, and some of its Turkic mercenaries deserted "
               "to the Seljuks. Over several days the Seljuk horse archers harried the Byzantines and avoided a pitched fight, and on "
               "26 August they caught them in a confused withdrawal. The emperor was captured and the professional core of the army destroyed."),
        outcome="Seljuk victory: Romanos IV was captured and the Byzantine field army broken, opening Anatolia to Turkic settlement.",
        uncertainty=("The Byzantine army numbered around 40,000 before it split, but Matthew of Edessa and Muslim sources give over "
                     "200,000; later writers greatly exaggerated troops and casualties. The fate of Tarchaniotes' detachment is "
                     "unknown: Islamic sources say Alp Arslan smashed it, Attaleiates that Tarchaniotes fled, and another account that it "
                     "met a second Turkish army and fell back towards Mesopotamia. The right wing is said to have broken almost at once, "
                     "but also to have first withstood the Seljuk assault under Alyates. Some authors say the Armenians fled first while "
                     "the Turkish auxiliaries stayed loyal; others that the Armenian infantry stood firm. The fleeing Byzantines are said "
                     "to have been pursued through the night, and also that the Seljuks did not pursue them. The professional core is "
                     "said to have been destroyed, yet modern scholars estimate Byzantine losses as relatively low, with many units "
                     "surviving intact. Doukas is said to have led some 30,000 men off the field, more than the whole army at "
                     "Manzikert is credited with. No author is named for the estimates of 35,000-50,000 Seljuks or of "
                     "2,000-8,000 Byzantines killed and 4,000 captured. Alp Arslan is described as already near Manzikert, but "
                     "also as setting out towards Ahlat from Silvan only on hearing that it had fallen. He is said to have "
                     "treated the captive emperor kindly, but some Muslim sources say harshly. The direction of the "
                     "advance and the positions of the lines, the Seljuk crescent and both camps are reconstructed."),
        sources=[{"title": "Battle of Manzikert - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Manzikert", "kind": "web"},
                 {"title": "Romanos IV Diogenes - Wikipedia", "url": "https://en.wikipedia.org/wiki/Romanos_IV_Diogenes", "kind": "web"},
                 {"title": "Andronikos Doukas (cousin of Michael VII) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Andronikos_Doukas_(cousin_of_Michael_VII)", "kind": "web"},
                 {"title": "Theodore Alyates - Wikipedia", "url": "https://en.wikipedia.org/wiki/Theodore_Alyates", "kind": "web"},
                 {"title": "Alp Arslan - Wikipedia", "url": "https://en.wikipedia.org/wiki/Alp_Arslan", "kind": "web"}],
        sides=[{"id": "byz", "name": "Byzantine Empire", "color": "#7c3aed", "polity": {"name": "Byzantine Empire", "wikidata": "Q12544"},
                "commanders": [{"name": "Romanos IV Diogenes", "wikidata": "Q41834", "role": "emperor"},
                               {"name": "Nikephoros Bryennios the Elder", "wikidata": "Q1246496", "role": "left wing"},
                               {"name": "Theodore Alyates", "wikidata": "Q7781674", "role": "right wing"},
                               {"name": "Andronikos Doukas", "wikidata": "Q513495", "role": "reserve"}],
                "strength": "c. 40,000 before the army split; fewer than half at Manzikert", "losses": "est. 2,000-8,000 killed; 4,000 captured; many deserted"},
               {"id": "sel", "name": "Seljuk Empire", "color": "#15803d", "polity": {"name": "Seljuk Empire", "wikidata": "Q3708094"},
                "commanders": [{"name": "Alp Arslan", "wikidata": "Q200193", "role": "sultan"}],
                "strength": "est. 35,000-50,000", "losses": "Unknown"}],
        units=[{"id": "byz-army", "side": "byz", "kind": "army", "label": "Byzantine main army"},
               {"id": "tarchaniotes", "side": "byz", "kind": "army", "label": "Tarchaniotes' detachment"},
               {"id": "byz-cav", "side": "byz", "kind": "cavalry", "label": "Basilakes' cavalry"},
               {"id": "byz-left", "side": "byz", "kind": "heavy_cavalry", "label": "Left wing (Bryennios)"},
               {"id": "byz-centre", "side": "byz", "kind": "heavy_infantry", "label": "Centre (Romanos)"},
               {"id": "byz-right", "side": "byz", "kind": "heavy_infantry", "label": "Right wing (Alyates)"},
               {"id": "byz-reserve", "side": "byz", "kind": "infantry", "label": "Reserve (Doukas)"},
               {"id": "varangians", "side": "byz", "kind": "heavy_infantry", "label": "Varangian Guard"},
               {"id": "romanos", "side": "byz", "kind": "commander", "label": "Romanos IV"},
               {"id": "seljuk-host", "side": "sel", "kind": "army", "label": "Seljuk host (hidden)"},
               {"id": "seljuk-skirm", "side": "sel", "kind": "horse_archers", "label": "Seljuk horse archers"},
               {"id": "seljuk-centre", "side": "sel", "kind": "horse_archers", "label": "Seljuk centre"},
               {"id": "seljuk-left", "side": "sel", "kind": "horse_archers", "label": "Seljuk wing (north)"},
               {"id": "seljuk-right", "side": "sel", "kind": "horse_archers", "label": "Seljuk wing (south)"},
               {"id": "seljuk-camp", "side": "sel", "kind": "camp", "label": "Alp Arslan's camp"},
               {"id": "alp-arslan", "side": "sel", "kind": "commander", "label": "Alp Arslan"}],
        terrain=[{"id": "murat", "kind": "river", "label": "Murat river", "line": MURAT},
                 {"id": "manzikert", "kind": "town", "label": "Manzikert", "at": list(ANCHOR)},
                 {"id": "hills", "kind": "hill", "label": "Hills east of Manzikert", "area": ellipse(P(5000, 800), 2500, 1800), "conjectural": True},
                 {"id": "byz-camp", "kind": "camp", "label": "Byzantine camp", "area": ellipse(P(-900, -200), 500, 350), "conjectural": True}])
