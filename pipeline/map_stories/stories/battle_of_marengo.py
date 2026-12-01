"""Battle of Marengo, 14 June 1800 - map story builder.

Anchors: Marengo (osm suburb 8.66930, 44.89611); Spinetta Marengo, Castelceriolo, Cascina Grossa, San Giuliano Vecchio,
Stortigliona, Litta Parodi from `places`. Alessandria city at 8.61546, 44.91299. The Bormida and Fontanone have no OSM
line in range: both are hand-drawn and conjectural, the Fontanone between Marengo and the Bormida as the article says.
Orientation: the Austrians crossed the Bormida from the west and faced east (bearing 90); the French stood east of the
Fontanone and faced west (270). The French right is north (Lannes, Monnier, Guard toward Castel Ceriolo); Kellermann on
the south (left). The Austrian right (O'Reilly) is south, the left (Ott) north. Bonaparte's headquarters lay further east,
Desaix came from the south and the final fight took place east of Marengo on the road toward San Giuliano.

SUPPORT:
intro: Battle of Marengo > lead; Battle of Marengo > Background
deploy: Battle of Marengo > Prelude > Battlefield; Battle of Marengo > Prelude > Forces
attack: Battle of Marengo > Battle > Austrian attack
fontanone: Battle of Marengo > Battle > Austrian attack; Battle of Marengo > Battle > Stalemate in the centre around Marengo
right: Battle of Marengo > Battle > Stalemate in the centre around Marengo
breakout: Battle of Marengo > Battle > Austrian breakout across the Fontanone
retreat: Battle of Marengo > Battle > Austrian breakout across the Fontanone
pursuit: Battle of Marengo > Battle > Austrian breakout across the Fontanone
desaix: Battle of Marengo > Battle > French counter-attack
counter: Battle of Marengo > Battle > French counter-attack
charge: Battle of Marengo > Battle > French counter-attack
night: Battle of Marengo > Battle > French counter-attack; Battle of Marengo > Aftermath
"""

from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (8.66930, 44.89611)  # Marengo
P = local_frame(ANCHOR)

BORMIDA = [list(P(-3300, -3600)), list(P(-2900, -1800)), list(P(-2600, -300)), list(P(-2800, 1200)), list(P(-3500, 2600))]
FONTANONE = [list(P(-250, 2300)), list(P(-450, 1200)), list(P(-560, 300)), list(P(-650, -350)),
             list(P(-950, -1050)), list(P(-1500, -1700)), list(P(-2300, -2000))]
NEW_ROAD = [list(P(-2650, -150)), list(P(-300, -450)), list(P(1080, -1100)), list(P(4000, -1300)), list(P(7250, -790))]
VINES = [list(p) for p in [P(1300, -200), P(2500, 100), P(3300, -500), P(3100, -1700), P(1800, -1900), P(1000, -1000)]]
CASTEL = P(1680, 2250)


def build() -> dict:
    st = Story()

    def u(uid, x, y, facing, w, d, **kw):
        st.put(uid, at=P(x, y), facing=facing, width=w, depth=d, **kw)

    # ---- 1 deployment
    st.step("deploy", "The armies on the plain east of Alessandria", "Early morning, 14 June",
        """The Austrian army lay behind the Bormida, with Alessandria at its back, and had to pass through a narrow
        bridgehead to reach the plain. The French stood to the east around Marengo, with the small Fontanone stream
        between the village and the river. Victor's corps held Marengo and the stream, with Gardanne's division
        deployed in front of the stream, Kellermann's cavalry on its left and Lannes' corps further to the
        north-east. Monnier's division and the Consular Guard formed the reserve, further back. Bonaparte, whose
        headquarters were at Torre Garofoli further east, was about five kilometres from Marengo.""")
    u("a-oreilly", -3200, -1700, 90, 500, 60, state="ready", strength_n=3300)
    u("a-frimont", -3050, 450, 90, 300, 40, strength_n=1200)
    u("a-hadik", -2900, -800, 90, 450, 60)
    u("a-kaim", -3100, 0, 90, 500, 60)
    u("a-grenadiers", -3300, -400, 90, 400, 60)
    u("a-ott", -3450, 1800, 90, 800, 80, strength_n=7500)
    u("a-nimptsch", -3300, 900, 90, 400, 40, strength_n=2300)
    u("a-pilatti", -3000, -1200, 90, 350, 40)
    u("a-melas", -3100, -150, 90, 30, 30)
    st.pin("a-melas", "a-kaim")
    u("f-gardanne", -850, -150, 270, 600, 50)
    u("f-chambarlhac", 200, -150, 270, 500, 50)
    u("f-watrin", 1500, 1200, 270, 800, 50)
    u("f-kellermann", -100, -1000, 270, 400, 40)
    u("f-monnier", 4500, 800, 270, 600, 50)
    u("f-guard", 4700, 200, 270, 300, 40)
    u("f-napoleon", 5200, -300, 270, 30, 30)
    st.note(P(0, 120), "Marengo", "label")
    st.note(CASTEL, "Castel Ceriolo", "label")

    # ---- 2 attack
    st.step("attack", "The Austrian attack across the bridgehead", "About 6:00-9:00",
        """The Austrian movement began about 6 am, the first shots fell around 8 am, and the attack was not fully
        developed until 9 am because the whole army had to file through the bridgehead. Frimont's advance guard and
        O'Reilly's division pushed the French outposts back and formed the right wing, driving the French from Pedrabona
        farm and then heading south against them at La Stortiglione farm. Melas' centre advanced on Marengo and was
        halted before the Fontanone by Gardanne's infantry. Ott's column
        waited for the road to clear, then turned north toward Castel Ceriolo. Melas also sent Nimptsch's hussars back
        across the Bormida, after a false report of French troops approaching from the south.""")
    u("a-oreilly", -1900, -800, 90, 500, 60, move="advance")
    u("a-frimont", -1500, 650, 90, 300, 40, move="advance")
    u("a-hadik", -1150, -100, 90, 450, 60, move="advance")
    u("a-kaim", -1900, 150, 90, 500, 60, move="advance")
    u("a-grenadiers", -2000, -400, 90, 400, 60, move="advance")
    u("a-ott", -2100, 2100, 60, 800, 80, move="advance")
    u("a-nimptsch", -3400, -2300, 270, 400, 40, move="retreat")
    st.note(P(-2300, -2300), "Nimptsch's hussars sent back, take no part", "event")

    # ---- 3 fontanone
    st.step("fontanone", "Stalemate at the Fontanone", "About 8:00-11:00",
        """Forced into a funnel by the bad ground and the Fontanone, Hadik's division came under fire from two sides.
        His attack failed and he was killed. Gardanne's exhausted men fell back and Victor committed Chambarlhac,
        while Kaim's division was
        thrown back by 11 am. Kellermann's cavalry covered the French left and defeated Pilatti's attempt to cross the
        steep-sided stream at its southern end. Marengo itself held, though both French flanks stood open.""")
    u("a-hadik", -1500, -150, 90, 450, 60, state="wavering", move="retreat")
    u("f-gardanne", 250, -350, 270, 600, 50, state="wavering", move="retreat")
    u("f-chambarlhac", -300, -50, 270, 500, 50, state="engaged", move="advance")
    u("a-kaim", -850, 350, 90, 500, 60, state="engaged", move="attack")
    u("a-pilatti", -1000, -1150, 90, 350, 40, state="engaged", move="attack")
    u("f-kellermann", -450, -1150, 270, 400, 40, state="engaged", move="advance")
    st.note(P(-1450, -300), "Hadik killed", "death")

    # ---- 4 right
    st.step("right", "Bonaparte arrives; the fight shifts north", "About 10:00-12:30",
        """Bonaparte took until about 10 am to see that this was no feint and was on the field by 11. Lannes' corps
        formed on the French right and Watrin drove at Bellegarde's troops at La Barbotta, crossing the Fontanone
        briefly before Austrian reserve guns drove him back. Ott's column took Castel Ceriolo around 11:30 and pressed
        the French right. As they came up, Monnier's division and the Guard were committed to extend that flank rather
        than to hold Marengo, where Victor's men were short of ammunition.""")
    u("f-napoleon", 1500, 300, 270, 30, 30, move="advance")
    u("f-watrin", 100, 1200, 270, 800, 50, state="engaged", move="advance")
    u("a-frimont", -1000, 1000, 90, 300, 40, state="engaged", move="advance")
    u("a-ott", 1300, 2300, 70, 800, 80, state="engaged", move="attack")
    u("f-monnier", 1900, 1700, 250, 600, 50, state="engaged", move="advance")
    u("f-guard", 2300, 1300, 250, 300, 40, move="advance")
    st.note(CASTEL, "Ott takes Castel Ceriolo", "clash")

    # ---- 5 breakout
    st.step("breakout", "The Austrians cross the Fontanone", "About 12:30-14:30",
        """A small bridge was thrown over the Fontanone under cover of reserve guns. Lattermann's grenadiers crossed and
        attacked the two demi-brigades under Olivier Rivaud holding Marengo. Rivaud retook the village once, but
        O'Reilly had taken Stortiglione by 2 pm and Pilatti's cavalry crossed, only to be charged and defeated again
        by Kellermann. Victor could no longer hold on and fell back south-east to the vineyards, Lannes conforming. The Marengo farm garrison was
        left behind and Melas led two squadrons to take it, about 2:30.""")
    u("a-grenadiers", -150, -100, 90, 400, 60, state="engaged", move="attack")
    u("a-kaim", -450, 400, 90, 500, 60, state="engaged", move="attack")
    u("a-oreilly", -1800, -450, 90, 500, 60, state="engaged", move="attack")
    u("f-chambarlhac", 600, -300, 270, 500, 50, state="wavering", move="retreat")
    u("f-gardanne", 900, -600, 270, 600, 50, state="wavering", move="retreat")
    u("f-watrin", 700, 900, 270, 800, 50, state="wavering", move="retreat")
    u("f-kellermann", 400, -1000, 270, 400, 40, state="engaged", move="retreat")
    u("a-pilatti", -400, -1050, 90, 350, 40, state="engaged", move="attack")
    st.pin("a-melas", "a-grenadiers")
    st.note(P(0, 0), "Marengo falls to the Austrians", "capture")

    # ---- 6 retreat
    st.step("retreat", "The French fall back toward San Giuliano", "About 14:00-16:00",
        """On the northern flank Ott, helped by Frimont, defeated Monnier and drove two thirds of his division
        north-east. Bonaparte sent the main Guard battalion and its guns to flank Schellenberg's column; after about
        a quarter of an hour of firing, around 4 pm, Frimont's cavalry surprised and destroyed it. The French fell
        back some three kilometres to regroup near San Giuliano, while Austrian guns shelled the infantry among
        the vines.""")
    u("f-monnier", 3300, 3000, 60, 600, 50, state="wavering", move="retreat")
    u("a-ott", 1500, 2300, 80, 800, 80, state="ready", move="advance")
    u("a-frimont", 2000, 1550, 70, 300, 40, state="engaged", move="charge")
    u("f-guard", 2600, 1500, 250, 300, 40, state="destroyed", move="advance")
    u("f-chambarlhac", 3300, -500, 270, 500, 50, state="wavering", move="retreat")
    u("f-gardanne", 3500, -900, 270, 600, 50, state="wavering", move="retreat")
    u("f-watrin", 3400, 500, 270, 800, 50, state="wavering", move="retreat")
    u("f-kellermann", 3000, -1500, 270, 400, 40, state="ready", move="retreat")
    u("f-napoleon", 4500, -300, 270, 30, 30, move="retreat")
    u("a-grenadiers", 700, -300, 90, 400, 60, state="ready", move="advance")
    u("a-kaim", 900, 250, 90, 500, 60, state="ready", move="advance")
    u("a-pilatti", 1200, -1150, 90, 350, 40, state="ready", move="advance")
    st.note(P(2600, 1700), "Guard battalion destroyed", "death")

    # ---- 7 pursuit
    st.step("pursuit", "The Austrian pursuit column forms", "About 16:00-17:00",
        """The battle looked won. Melas, slightly wounded at 71, handed command to his chief of staff Zach and to Kaim.
        The centre formed a massive pursuit column around Spinetta, with Saint-Julien's advance guard in front, and
        marched east along the New Road. Delays on both flanks left the Austrian line shaped like a crescent with a
        thin middle. O'Reilly lost time hunting down a French detachment under Dampierre and drifted south-east, while
        Ott on the left hesitated because Jean Rivaud's small French cavalry brigade hovered to the north.""")
    st.put("a-column", at=P(1100, -1050), facing=90, width=300, depth=120, move=None)
    u("a-oreilly", 1500, -3200, 120, 500, 60, move="march")
    u("a-ott", 1700, 2500, 80, 800, 80, state="ready")
    st.pin("a-melas", "a-grenadiers")
    u("a-kaim", 500, 150, 90, 500, 60, move="advance")
    st.note(P(1080, -1100), "Spinetta", "label")
    st.note(P(1800, -3300), "O'Reilly pursues Dampierre's detachment", "event")

    # ---- 8 desaix
    st.step("desaix", "Desaix reaches the field", "Shortly before 17:00",
        """Desaix, whom Bonaparte had detached southward, had hurried back and reached a small road junction north of
        Cascina Grossa, about three kilometres west of San Giuliano. He reported to Bonaparte in person shortly
        before 5 pm; Boudet's division of 6,000 men with 9 guns followed close behind. The story goes that he judged the
        battle lost but with time left to win another. The French brought up the fresh troops in front of San Giuliano.""")
    st.put("f-boudet", at=P(3500, -8500), facing=0, width=500, depth=100, strength_n=6000, frame=False)
    st.put("f-boudet", at=P(4100, -1500), facing=270, width=700, depth=60, move="march", conjectural=True, frame=True)
    st.put("f-desaix", at=P(4100, -1500))
    st.pin("f-desaix", "f-boudet")
    u("f-marmont", 3900, -700, 270, 200, 30)
    u("f-napoleon", 4800, -500, 270, 30, 30)
    u("f-chambarlhac", 4300, -300, 270, 500, 50, state="ready", move="retreat")
    u("f-gardanne", 4400, -1000, 270, 600, 50, state="ready", move="retreat")
    u("f-watrin", 4000, 700, 270, 800, 50, state="ready")
    u("f-kellermann", 4000, -250, 270, 400, 40, strength_n=400, move="retreat")
    u("a-column", 1900, -1050, 90, 300, 120, move="advance")
    st.note(P(4100, -1650), "Desaix at the road junction", "event")

    # ---- 9 counter
    st.step("counter", "Boudet meets the column", "Evening, after 5 pm",
        """Boudet and the 9th Light Infantry struck the head of Saint-Julien's column as it came out of the vine belt,
        then withdrew steadily for half an hour back to Desaix's line. Marmont massed the remaining French guns,
        while the Austrians set three batteries north of the road with a dragoon regiment. Boudet's division, advancing
        in line of brigades, beat Saint-Julien's leading brigade. Zach then brought up Lattermann's grenadier
        brigade in line and renewed the attack.""")
    u("a-column", 2800, -1200, 90, 300, 120, state="engaged", move="advance")
    u("f-boudet", 3400, -1300, 270, 700, 60, state="engaged", move="advance")
    u("a-batteries", 2700, -600, 90, 200, 30)
    u("a-dragoons", 2400, -300, 90, 300, 40)
    u("f-marmont", 3700, -800, 270, 200, 30, state="engaged")
    st.fire("f-marmont", st.at("a-column"), "grapeshot")
    u("a-grenadiers", 2300, -1500, 90, 400, 60, state="engaged", move="advance")

    # ---- 10 charge
    st.step("charge", "Kellermann's charge and the Austrian collapse", "Evening, after 5 pm",
        """Marmont's guns fired grapeshot at close range and, further back, an Austrian ammunition limber exploded. In
        the confusion Kellermann's heavy cavalry, about 400 men, charged Lattermann's formation on its left flank and
        broke it. Desaix was shot from his horse at the decisive
        moment. Zach and at least 2,000 of his men were captured. Murat and Kellermann then routed the Liechtenstein
        Dragoons, whose flight carried Pilatti's troopers with them. The tired Austrian infantry then fled
        westward, with the French infantry line advancing behind them.""")
    st.put("f-desaix", state="killed")
    u("f-kellermann", 2450, -1150, 210, 400, 40, state="engaged", move="charge")
    u("a-grenadiers", 2300, -1500, 90, 400, 60, state="destroyed")
    u("a-dragoons", 1900, -300, 270, 300, 40, state="routed", move="rout")
    u("a-pilatti", 700, -1100, 270, 350, 40, state="routed", move="rout")
    u("a-column", 2000, -1100, 270, 300, 120, state="wavering", move="retreat")
    u("a-batteries", 2500, -600, 90, 200, 30, state="wavering")
    u("f-boudet", 3000, -1200, 270, 700, 60, state="engaged", move="advance")
    st.note(P(2400, -1600), "Zach and 2,000+ captured", "capture")

    # ---- 11 night
    st.step("night", "Night at Marengo", "Nightfall, 14 June",
        """The French infantry advanced west. Weidenfeld's second grenadier brigade and some cavalry slowed Boudet long
        enough for O'Reilly's cavalry to return, and with Frimont they made a last stand around Marengo village at
        nightfall, which let the Austrian centre get behind the Bormida. Ott, on the left, found his way through Castel
        Ceriolo barred by French troops moving north-west but fought through to the bridgehead. The Austrians fell back
        into Alessandria; the French kept the field.""")
    u("f-boudet", 100, -150, 270, 700, 60, state="engaged", move="advance")
    u("f-chambarlhac", 1100, -300, 270, 500, 50, move="advance")
    u("f-gardanne", 1200, -900, 270, 600, 50, move="advance")
    u("f-watrin", 1100, 700, 270, 800, 50, move="advance")
    u("f-kellermann", 900, -1300, 270, 400, 40, state="ready", move="pursuit")
    u("f-monnier", 2500, 1800, 270, 600, 50, state="ready", move="advance")
    u("a-frimont", -250, 100, 90, 300, 40, state="engaged", move="retreat")
    u("a-oreilly", -700, -400, 90, 500, 60, state="engaged", move="advance")
    u("a-column", -3100, -300, 270, 300, 120, state="routed", move="retreat")
    u("a-batteries", -3250, -800, 270, 200, 30, state="routed", move="retreat")
    u("a-dragoons", -3400, 0, 270, 300, 40, state="routed", move="retreat")
    u("a-pilatti", -3300, -1150, 270, 350, 40, state="routed", move="retreat")
    u("a-kaim", -3100, 400, 270, 500, 60, state="wavering", move="retreat")
    u("a-ott", -3350, 1400, 270, 800, 80, state="engaged", move="retreat")
    st.note(P(-3400, 800), "Austrians fall back to Alessandria", "event")

    return st.doc(
        slug="battle-of-marengo", kind="battle", entity={"name": "Battle of Marengo", "wikidata": "Q273011"},
        title="Battle of Marengo", date_label="14 June 1800", year=1800,
        intro="""On 14 June 1800 the Austrian army of Michael von Melas came out of Alessandria across the Bormida and
        attacked the French Army of the Reserve under First Consul Napoleon Bonaparte on the plain of Marengo, in
        Piedmont. Bonaparte had crossed the Alps in the spring and had put himself between the Austrians and their
        communications, but he did not at first realise that Melas meant to break out rather than retreat. The
        Austrians were stronger in men and guns and for most of the day drove the French back, taking Marengo and
        the line of the Fontanone. Late in the afternoon Desaix arrived with a fresh division, and a counter-attack
        broke the Austrian pursuit column. The French kept the field and the Austrians withdrew into Alessandria.""",
        outcome="French victory: the Austrian army fell back into Alessandria at nightfall.",
        uncertainty="""The times of day are approximate. Desaix reported to Bonaparte in person shortly before 5 pm,
        but his arrival is also put at about 5:30 pm. The courses of the Bormida and the Fontanone are
        conjectural, as are the exact placements of the units, the route of Desaix's division and Bonaparte's position
        on the field. Austrian losses are given as 6,000 killed or wounded and 8,000 captured, and also as 6,500 dead or
        wounded and almost 8,000 taken prisoner; the overall Austrian loss is also put at about 14,000 killed, wounded
        or captured, while modern sources give 9,402 in all (963 killed, 5,518 wounded and 2,921 captured). French
        losses are put between 5,600 and 7,000, with at least 1,100 killed, 3,600 wounded and 900 captured; another
        figure is on the order of 4,700 killed and wounded and 900 missing or captured. Desaix's remark that the battle
        was lost but another could be won is reported as a story.""",
        sources=[{"title": "Battle of Marengo - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Marengo",
                  "kind": "web"}],
        sides=[
            {"id": "f", "name": "French", "color": "#1d4ed8",
             "polity": {"name": "French First Republic", "wikidata": "Q58296"},
             "commanders": [{"name": "Napoleon Bonaparte", "wikidata": "Q517", "role": "First Consul"}],
             "strength": "22,000 men and 15 guns at first; about 6,000 more with Desaix",
             "losses": "5,600 to 7,000"},
            {"id": "a", "name": "Austrians", "color": "#b91c1c",
             "polity": {"name": "Habsburg monarchy", "wikidata": "Q153136"},
             "commanders": [{"name": "Michael von Melas", "wikidata": "Q112009", "role": "army commander"}],
             "strength": "30,000 men and 100 guns",
             "losses": "6,000 killed or wounded and 8,000 captured; 9,402 in all in modern sources"}],
        units=[
            {"id": "a-oreilly", "side": "a", "kind": "infantry", "label": "O'Reilly's division", "strength": "3,300"},
            {"id": "a-frimont", "side": "a", "kind": "light_cavalry", "label": "Frimont's advance guard", "strength": "1,200"},
            {"id": "a-hadik", "side": "a", "kind": "infantry", "label": "Hadik's division"},
            {"id": "a-kaim", "side": "a", "kind": "infantry", "label": "Kaim's division"},
            {"id": "a-grenadiers", "side": "a", "kind": "heavy_infantry", "label": "Austrian grenadiers"},
            {"id": "a-ott", "side": "a", "kind": "infantry", "label": "Ott's column", "strength": "7,500"},
            {"id": "a-nimptsch", "side": "a", "kind": "light_cavalry", "label": "Nimptsch's hussars", "strength": "2,300"},
            {"id": "a-pilatti", "side": "a", "kind": "light_cavalry", "label": "Pilatti's dragoons"},
            {"id": "a-column", "side": "a", "kind": "infantry", "label": "Pursuit column (Zach)"},
            {"id": "a-batteries", "side": "a", "kind": "artillery", "label": "Austrian batteries"},
            {"id": "a-dragoons", "side": "a", "kind": "heavy_cavalry", "label": "Liechtenstein Dragoons"},
            {"id": "a-melas", "side": "a", "kind": "commander", "label": "Melas"},
            {"id": "f-gardanne", "side": "f", "kind": "infantry", "label": "Gardanne's division"},
            {"id": "f-chambarlhac", "side": "f", "kind": "infantry", "label": "Chambarlhac's division"},
            {"id": "f-watrin", "side": "f", "kind": "infantry", "label": "Lannes: Watrin's division"},
            {"id": "f-kellermann", "side": "f", "kind": "heavy_cavalry", "label": "Kellermann's cavalry", "strength": "c. 400 in the charge"},
            {"id": "f-monnier", "side": "f", "kind": "infantry", "label": "Monnier's division"},
            {"id": "f-guard", "side": "f", "kind": "heavy_infantry", "label": "Consular Guard"},
            {"id": "f-boudet", "side": "f", "kind": "infantry", "label": "Desaix: Boudet's division", "strength": "6,000"},
            {"id": "f-marmont", "side": "f", "kind": "artillery", "label": "Marmont's guns"},
            {"id": "f-napoleon", "side": "f", "kind": "commander", "label": "Bonaparte"},
            {"id": "f-desaix", "side": "f", "kind": "commander", "label": "Desaix"}],
        terrain=[
            {"id": "bormida", "kind": "river", "label": "Bormida", "line": BORMIDA, "conjectural": True},
            {"id": "fontanone", "kind": "stream", "label": "Fontanone", "line": FONTANONE, "conjectural": True},
            {"id": "new-road", "kind": "road", "label": "New Road", "line": NEW_ROAD, "conjectural": True},
            {"id": "vines", "kind": "woods", "label": "Vine belt", "area": VINES, "conjectural": True},
            {"id": "marengo", "kind": "village", "label": "Marengo", "at": list(P(0, 0))},
            {"id": "castel", "kind": "village", "label": "Castel Ceriolo", "at": list(CASTEL)},
            {"id": "spinetta", "kind": "village", "label": "Spinetta", "at": list(P(1080, -1100))},
            {"id": "grossa", "kind": "farm", "label": "Cascina Grossa", "at": list(P(4020, -1900))},
            {"id": "giuliano", "kind": "village", "label": "San Giuliano", "at": list(P(7250, -790))},
            {"id": "stortiglione", "kind": "farm", "label": "Stortiglione", "at": list(P(-1840, -450))},
            {"id": "alessandria", "kind": "city", "label": "Alessandria", "at": list(P(-4250, 1400))}],
    )
