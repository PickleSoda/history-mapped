"""Battle of Berlin, April-May 1945 - map story builder (schema 3, campaign).
Sources: the Wikipedia articles Battle of Berlin (Q154182) and Battle of the Seelow Heights (Q7879625, casualty
attributions), read through `brief` and `research`.
Anchors: Seelow, Frankfurt (Oder), Cottbus, Halbe, Potsdam, Spandau, Schwedt, Szczecin, Torgau, Magdeburg
from their OSM/Wikidata points (`places`); the Reichstag and Berlin from P625; Seelow Heights from its battle P625.
Reconstructed: every advance route, the encirclement ring, the Halbe pocket, the shrinking city-centre area,
and unit positions between the dated events."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# -- places (lon, lat) --
BERLIN = (13.383, 52.517)          # P625 Q64
REICHSTAG = (13.3761, 52.5186)     # building point / battle P625
SEELOW = (14.3959, 52.5347)        # Battle of the Seelow Heights P625
FRANKFURT = (14.549, 52.341)       # places
COTTBUS = (14.336, 51.757)         # places
FORST = (14.645, 51.744)           # places
HALBE = (13.694, 52.110)           # places
TORGAU = (12.993, 51.538)          # places
POTSDAM = (13.059, 52.401)         # places
SPANDAU = (13.198, 52.536)         # places
SCHWEDT = (14.284, 53.059)         # places
STETTIN = (14.551, 53.430)         # places
WERNEUCHEN = (13.741, 52.646)      # places
JUTERBOG = (13.075, 51.996)        # places
SCHWIELOW = (12.967, 52.333)       # places
MAGDEBURG = (11.640, 52.131)       # places
BAUTZEN = (14.428, 51.181)         # places
KUSTRIN = (14.628, 52.616)         # places
MOLTKE = (13.366, 52.523)          # approximate, conjectural
TIERGARTEN = (13.350, 52.514)      # approximate, conjectural

# -- route segments (reconstructed axes) --
ZHUKOV1 = [(14.75, 52.55), KUSTRIN, SEELOW, (14.14, 52.51)]
ZHUKOV2 = [(14.14, 52.51), WERNEUCHEN, (13.55, 52.55)]
ZHUKOV3 = [(13.55, 52.55), (13.45, 52.68), (13.10, 52.63), (12.95, 52.50)]
KONEV1 = [(14.80, 51.60), FORST, (14.25, 51.68)]          # passes south of Cottbus, held until about 22 April
KONEV2 = [(14.25, 51.68), (13.75, 51.85), JUTERBOG]
KONEV3 = [JUTERBOG, (13.10, 52.20), POTSDAM]
ROKO1 = [(14.55, 53.20), (14.42, 53.22), (14.20, 53.20)]  # crossing between Stettin and Schwedt, ~15 km deep
WENCK1 = [(12.72, 52.17), (12.85, 52.25), SCHWIELOW]      # the XX Corps thrust of about 24 km
NINTH1 = [(14.45, 52.22), (14.05, 52.15), HALBE]
NINTH2 = [HALBE, (13.35, 52.10), (13.05, 52.22)]
BREAK1 = [(13.40, 52.50), TIERGARTEN, SPANDAU]

SOV = ("Soviet Union", "Q15180")
GER = ("Nazi Germany", "Q7318")
POL = ("Provisional Government of the Republic of Poland", "Q3773922")
BERLIN_E = ("Berlin", "Q64")
SEELOW_E = ("Battle of the Seelow Heights", "Q7879625")


def build() -> dict:
    st = Story()

    st.step("oder", "Halted on the Oder", "February - early April 1945", """
        The Vistula-Oder offensive of January and February carried the Red Army across Poland to the Oder, and
        there it halted on a line about sixty kilometres east of Berlin. The German counter-stroke, Operation
        Solstice, failed by 24 February. In the south Budapest had fallen on 13 February and Vienna followed on 13
        April. On 20 March Heinrici replaced Himmler at the head of Army Group Vistula, and Hitler, against his
        advisers' wishes, chose to stay in the capital. Stalin wanted Berlin before the Western Allies could reach
        it, and Eisenhower had no plan to storm it.""",
            date=when(1945, 2, end=(1945, 4)), camera={"center": [14.0, 52.4], "zoom": 6.2},
            entities=[ent(*SOV, role="attacker", show=True), ent(*GER, role="defender", show=True),
                      ent("Vistula–Oder Offensive", "Q159065", role="preceding offensive"),
                      ent("Joseph Stalin", "Q855", role="Soviet supreme commander")])
    st.state("berlin", active=True)
    st.state("frankfurt", active=True)
    st.put("g1bf", at=[14.80, 52.50])
    st.put("g9a", at=[14.35, 52.40])

    st.step("defence", "The Seelow Heights are fortified", "March - 15 April 1945", """
        Heinrici expected the blow over the Oder and along the main east-west Autobahn, and he left only a light
        screen on the river bank. He had engineers release reservoir water to turn the saturated flood plain into
        a swamp, and fortified the Seelow Heights, 17 km behind the river, with three belts of ditches, guns and
        bunkers. After Konigsberg fell on 9 April, Rokossovsky's 2nd Belorussian Front slid north of Zhukov, and
        Konev moved the 1st Ukrainian Front from Silesia to the Neisse. Three fronts held about 2.5 million men.""",
            date=when(1945, 3, end=(1945, 4)),
            entities=[ent("Gotthard Heinrici", "Q57205", role="commander, Army Group Vistula"),
                      ent("Army Group Vistula", "Q313401", role="German army group"),
                      ent("9th Army (Wehrmacht)", "Q275151", role="held the Seelow Heights"),
                      ent(*GER, show=True), ent(*SOV, show=True)])
    st.state("seelow", active=True)
    st.put("g2bf", at=[14.55, 53.20])
    st.put("g1uf", at=[14.95, 51.55])
    st.put("g3pz", at=[14.45, 53.30])
    st.put("g1bf", at=[14.80, 52.50])

    st.step("seelow", "Zhukov attacks Seelow Heights", "16-19 April 1945", """
        The offensive opened on 16 April. Zhukov's 1st Belorussian Front, with almost a million men, assaulted
        the Seelow Heights, the last big line before the capital, held by about 100,000 men of the German 9th
        Army. The fighting lasted four days. Hastings and Beevor put the Soviet dead at about
        30,000 and Hastings the German dead at 12,000, while Isaev counts 5,000-6,000 Soviet killed and missing.
        On 19 April the last line broke, and only shattered formations lay between the Soviets and Berlin.""",
            date=when(1945, 4, 16, end=(1945, 4, 19)), camera={"center": [14.2, 52.55], "zoom": 7.4},
            entities=[ent(*SEELOW_E, role="main battle", show=False),
                      ent("1st Belorussian Front", "Q2088142", role="Zhukov's front"),
                      ent("Georgy Zhukov", "Q124617", role="front commander"),
                      ent(*SOV, show=True), ent(*GER, show=True)])
    st.state("zroute", active=True, line=chain(ZHUKOV1))
    st.state("seelow", active=True, state="contested")
    st.hide("g1uf")
    st.put("g1bf", at=list(ZHUKOV1[-1]), move="attack", via=ZHUKOV1[1:-1])
    conj(st)
    st.put("g9a", at=[14.15, 52.45], move="retreat")
    st.note(SEELOW, "Seelow Heights breached, 19 April", "clash")

    st.step("neisse", "Konev crosses the Neisse", "16-22 April 1945", """
        South of Zhukov, Konev's 1st Ukrainian Front attacked across the Neisse on the same day. It took Forst on
        18 April and fanned out into open country, and by 20 April it had pushed through the northern wing of Army
        Group Centre and passed north of Juterbog, well over halfway to the American line on the Elbe at
        Magdeburg. By 22 April the Germans had lost Cottbus. Field Marshal Schorner's army group struck back from
        the south in the Battle of Bautzen against the Polish 2nd Army and Soviet troops; it was successful at
        first and slowed the units it hit, but by 25 April it had mostly been thwarted.""",
            date=when(1945, 4, 16, end=(1945, 4, 22)), camera={"center": [13.9, 52.0], "zoom": 6.4},
            entities=[ent("1st Ukrainian Front", "Q277985", role="Konev's front"),
                      ent("Ivan Konev", "Q185024", role="front commander"),
                      ent("Army Group Centre", "Q158260", role="German defenders"),
                      ent("Ferdinand Schörner", "Q57176", role="commander, Army Group Centre"),
                      ent(*SOV, show=True), ent(*GER, show=True)])
    st.state("kroute", active=True, line=chain(KONEV1, KONEV2))
    st.state("cottbus", active=True, state="captured", by="s")
    st.put("g1uf", start=[14.95, 51.55], at=list(JUTERBOG), move="attack", via=[FORST, (14.25, 51.68), (13.75, 51.85)],
           state="ready")
    conj(st)
    st.put("gcentre", at=list(BAUTZEN))

    st.step("northern", "Rokossovsky attacks from the north", "20-22 April 1945", """
        On 20 April the 2nd Belorussian Front attacked between Stettin and Schwedt against Manteuffel's 3rd Panzer
        Army on the northern flank of Army Group Vistula. By 22 April it held a bridgehead 15 km deep on the
        west bank of the Oder and was heavily engaged. Hitler's plans of 21 April still counted on a southward
        attack by the 3rd Panzer Army and on Steiner's Army Detachment north of Berlin, but Steiner said he
        lacked the divisions, and Heinrici warned that the 9th Army must retreat at once or be enveloped.""",
            date=when(1945, 4, 20, end=(1945, 4, 22)), camera={"center": [14.2, 52.9], "zoom": 6.6},
            entities=[ent("2nd Belorussian Front", "Q210633", role="attacked in the north"),
                      ent("Konstantin Rokossovsky", "Q40482", role="front commander"),
                      ent("3rd Panzer Army", "Q223458", role="defended the north"),
                      ent("Hasso von Manteuffel", "Q57211", role="commander, 3rd Panzer Army"),
                      ent(*SOV, show=True), ent(*GER, show=True)])
    st.state("rroute", active=True, line=chain(ROKO1))
    st.state("schwedt", active=True)
    st.hide("gcentre")
    st.put("g2bf", start=[14.55, 53.20], at=list(ROKO1[-1]), move="attack", via=ROKO1[1:-1])
    conj(st)
    st.put("g3pz", at=[14.12, 53.26], state="engaged")

    st.step("shelling", "Hitler's birthday: shells fall on Berlin", "20-22 April 1945", """
        On 20 April, Hitler's 56th birthday, Soviet artillery began shelling the centre and kept up fire until
        the city surrendered. A Soviet tank spearhead reached the Havel and another at one point broke into the
        inner defensive ring. On 22 April, at his afternoon conference, Hitler learned that the counter-attack
        plans of the day before could not be carried out. He raged that the war was lost, blamed his generals and
        said he would stay in Berlin to the end and then kill himself. Within hours, on Jodl's suggestion, Wenck's
        12th Army was ordered to turn from the Americans toward the capital.""",
            date=when(1945, 4, 20, end=(1945, 4, 22)), camera={"center": [13.7, 52.5], "zoom": 7.6},
            entities=[ent(*BERLIN_E, role="besieged capital", show=True),
                      ent("Adolf Hitler", "Q352", role="in the Fuhrerbunker"),
                      ent(*SOV, show=True), ent(*GER, show=True)])
    st.state("zroute", line=chain(ZHUKOV1, ZHUKOV2))
    st.hide("g3pz")
    st.put("g1bf", at=list(ZHUKOV2[-1]), move="advance", via=ZHUKOV2[1:-1])
    conj(st)
    st.put("g9a", at=[14.35, 52.15], move="retreat")
    st.put("g12a", at=[12.15, 52.15])
    st.note(BERLIN, "Shelling from 20 April", "event")

    st.step("ring", "The ring closes round Berlin", "23-25 April 1945", """
        On 23 April the two Soviet fronts cut the last link between the 9th Army and the city, and that day
        Hitler named General Weidling to command the Berlin Defence Area. By 24 April leading elements of the
        1st Belorussian and 1st Ukrainian Fronts had completed the encirclement, and on 25 April they were
        probing the S-Bahn ring. Near Torgau on the Elbe the 1st Ukrainian Front met the US First Army, and
        these moves broke the German forces south of Berlin into three parts.""",
            date=when(1945, 4, 23, end=(1945, 4, 25)), camera={"center": [13.3, 52.4], "zoom": 7.2},
            entities=[ent("Helmuth Weidling", "Q57271", role="commander, Berlin Defence Area"),
                      ent("Berlin", "Q64", role="encircled", show=True),
                      ent(*SOV, show=True), ent(*GER, show=True)])
    st.state("zroute", line=chain(ZHUKOV1, ZHUKOV2, ZHUKOV3))
    st.state("kroute", line=chain(KONEV1, KONEV2, KONEV3))
    st.state("ringarea", active=True, state="contested",
             area=hull((13.55, 52.65), (13.0, 52.60), (13.06, 52.30), (13.65, 52.35), km=6))
    st.state("torgau", active=True)
    st.put("g1bf", at=list(ZHUKOV3[-1]), move="advance", via=ZHUKOV3[1:-1])
    conj(st)
    st.put("g1uf", at=list(POTSDAM), move="advance", via=[(13.10, 52.20)])
    conj(st)
    st.put("gber", at=list(BERLIN))

    st.step("halbe", "The Halbe pocket and Wenck's thrust", "24 April - 1 May 1945", """
        The 9th Army was trapped in a pocket around Halbe. Hitler wanted it to break west and join Wenck's 12th
        Army, which was to push toward Berlin. At dawn on 28 April the officer-school divisions of Wenck's XX
        Corps drove some 24 km but were stopped at the tip of Lake Schwielow, still 32 km from the capital, and
        Wenck reported that no attack on Berlin was possible. About 25,000 men of the 9th Army, with several
        thousand civilians, broke out and reached the 12th Army, while nearly 30,000 Germans were buried after
        the fighting.""",
            date=when(1945, 4, 24, end=(1945, 5, 1)), camera={"center": [13.3, 52.2], "zoom": 7.5},
            entities=[ent("9th Army (Wehrmacht)", "Q275151", role="trapped at Halbe"),
                      ent(*SOV, show=True), ent(*GER, show=True)])
    st.state("pocket", active=True, state="contested",
             area=hull(HALBE, (14.00, 52.15), (13.85, 52.00), km=8))
    st.state("halbe", active=True)
    st.hide("g2bf")
    st.state("wroute", active=True, line=chain(WENCK1))
    st.state("nroute", active=True, line=chain(NINTH1, NINTH2))
    st.put("g12a", at=list(SCHWIELOW), move="attack", via=WENCK1[:-1])
    conj(st)
    st.put("g9a", at=list(NINTH2[-1]), move="attack", via=[(14.05, 52.15), HALBE, (13.35, 52.10)])
    conj(st)

    st.step("streets", "Street fighting in the city", "26-28 April 1945", """
        By 25 April it was clear that the garrison could only delay the end, since the decisive stages had been
        lost outside the city. Inside the defenders were depleted Army and Waffen-SS divisions plus
        Volkssturm and Hitler Youth, about 45,000 troops with 40,000 Volkssturm in the defence area. They fought
        block by block as Soviet columns converged. On 26 April Chuikov's 8th Guards Army and the 1st Guards
        Tank Army attacked Tempelhof Airport against stiff resistance, and by 27 April the Muncheberg and Nordland
        divisions had been forced back toward the centre around Hermannplatz.""",
            date=when(1945, 4, 26, end=(1945, 4, 28)), camera={"center": [13.4, 52.5], "zoom": 10.0},
            entities=[ent("Volkssturm", "Q157912", role="militia defenders"),
                      ent("Vasily Chuikov", "Q157594", role="commander, 8th Guards Army"),
                      ent(*BERLIN_E, role="battleground", show=True),
                      ent(*SOV, show=True), ent(*GER, show=True)])
    st.state("ringarea", active=False)
    for u in ("g9a", "g12a"):
        st.hide(u)
    st.state("centre", active=True, state="contested",
             area=hull((13.28, 52.48), (13.47, 52.46), (13.48, 52.54), (13.30, 52.56), km=2))
    st.put("g1bf", at=[13.41, 52.47])  # the southern assault on Tempelhof

    st.step("reichstag", "The Reichstag and the Fuhrerbunker", "29-30 April 1945", """
        In the early hours of 29 April the 3rd Shock Army crossed the Moltke Bridge. At 4 am Hitler signed his
        will and shortly afterwards married Eva Braun. On 30 April, at 6 am, the Soviets attacked the Reichstag.
        The entrenched garrison, backed by guns on the Zoo flak tower, held them until evening, when room-to-room
        fighting began. Early that day Weidling had told Hitler the ammunition would probably run out that
        night, and in the afternoon Hitler and Braun killed themselves. The famous flag photograph was a
        re-enactment taken the day after the building was taken.""",
            date=when(1945, 4, 29, end=(1945, 4, 30)), camera={"center": [13.375, 52.515], "zoom": 12.0},
            entities=[ent("Adolf Hitler", "Q352", role="died 30 April"),
                      ent(*BERLIN_E, show=True), ent(*SOV, show=True), ent(*GER, show=True)])
    st.state("reichstag", active=True, state="contested")
    st.hide("g1uf")
    st.state("centre", area=hull((13.33, 52.50), (13.42, 52.50), (13.40, 52.53), (13.33, 52.53), km=1.2))
    st.put("g1bf", start=[13.36, 52.535], at=list(MOLTKE), move="attack")
    conj(st)
    st.note(MOLTKE, "Moltke Bridge crossed, 29 April", "clash")

    st.step("surrender", "Breakout and surrender", "1-2 May 1945", """
        On 1 May Krebs told Chuikov that Hitler was dead and offered talks on a city-wide surrender. On the
        night of 1/2 May most of the remaining defenders tried to break out in three directions. Only those who
        went west through the Tiergarten and over the Charlottenbrucke into Spandau got through the Soviet
        lines, and just a handful of them reached the Western Allies; most were killed or captured by the outer
        Soviet ring west of the city. Weidling surrendered with his staff at 6 am on 2 May and then ordered
        the garrison to lay down arms. The Reichstag was entirely in Soviet hands the same day.""",
            date=when(1945, 5, 1, end=(1945, 5, 2)), camera={"center": [13.3, 52.52], "zoom": 11.0},
            entities=[ent("Helmuth Weidling", "Q57271", role="surrendered 2 May"),
                      ent(*BERLIN_E, show=True), ent(*SOV, show=True)])
    st.state("breakout", active=True, line=chain(BREAK1))
    st.state("reichstag", state="captured", by="s")
    st.state("centre", active=False)
    st.put("gber", at=list(SPANDAU), move="retreat", via=[BREAK1[1]])
    conj(st)
    st.put("g1bf", at=list(REICHSTAG), move="attack")

    st.step("after", "After the fall", "2-8 May 1945", """
        Fighting went on in a few isolated buildings where SS men refused to give up, until the Soviets reduced
        them to rubble. Wenck's 12th Army, which had given the 9th Army's survivors transport, fell back to the
        Elbe; by 6 May many Germans had crossed and surrendered to the US Ninth Army, and Wenck crossed on 7 May.
        Krivosheev's archival figures give 81,116 Soviet dead for the operation, and some 125,000 civilians are
        estimated to have died. Berlin passed into the Soviet zone of occupation, and the war in Europe ended on
        8 May (9 May in the Soviet Union).""",
            date=when(1945, 5, 2, end=(1945, 5, 8)), camera={"center": [12.75, 52.5], "zoom": 7.6},
            entities=[ent(*SOV, show=True), ent(*BERLIN_E, role="occupied", show=True)])
    st.state("breakout", active=False)
    st.hide("gber")
    st.put("g12a", at=[12.06, 52.56], move="retreat", state="ready")
    conj(st)

    features = [
        city("berlin", BERLIN, "Berlin", name="Berlin", qid="Q64"),
        city("frankfurt", FRANKFURT, "Frankfurt (Oder)", kind="town"),
        city("cottbus", COTTBUS, "Cottbus", kind="town"),
        city("torgau", TORGAU, "Torgau, 25 April", kind="town"),
        city("halbe", HALBE, "Halbe", kind="village"),
        city("schwedt", SCHWEDT, "Schwedt", kind="town"),
        site("seelow", SEELOW, "Seelow Heights", "Battle of the Seelow Heights", "Q7879625"),
        site("reichstag", REICHSTAG, "Reichstag", "Reichstag", None),
        region("ringarea", "front", "Encirclement ring (approx.)", hull((13.55, 52.65), (13.0, 52.60), (13.06, 52.30), (13.65, 52.35), km=6), side="s"),
        region("pocket", "front", "Halbe pocket (approx.)", hull(HALBE, (14.00, 52.15), (13.85, 52.00), km=8), side="g"),
        region("centre", "extent", "German-held city centre", hull((13.28, 52.48), (13.47, 52.46), (13.48, 52.54), (13.30, 52.56), km=2), side="g"),
        march("zroute", "1st Belorussian Front axis", chain(ZHUKOV1, ZHUKOV2, ZHUKOV3), side="s"),
        march("kroute", "1st Ukrainian Front axis", chain(KONEV1, KONEV2, KONEV3), side="s"),
        march("rroute", "2nd Belorussian Front axis", chain(ROKO1), side="s"),
        march("wroute", "12th Army thrust", chain(WENCK1), side="g"),
        march("nroute", "9th Army breakout", chain(NINTH1, NINTH2), side="g"),
        march("breakout", "Garrison breakout, 1-2 May", chain(BREAK1), side="g"),
    ]
    return st.doc(
        schema=3, slug="battle-of-berlin", kind="campaign",
        entity={"name": "Battle of Berlin", "wikidata": "Q154182"},
        title="The Battle of Berlin, April-May 1945", date_label="April-May 1945", year=1945,
        period={"start": {"year": 1945, "month": 2}, "end": {"year": 1945, "month": 5, "day": 8}},
        camera={"center": [13.9, 52.4], "zoom": 6.4},
        intro=("In the spring of 1945 the Red Army stood on the Oder, about sixty kilometres from the German capital. "
               "On 16 April two Soviet fronts attacked, Zhukov at the Seelow Heights and Konev across the Neisse, and "
               "on 20 April Rokossovsky struck on the lower Oder to the north. Within eight days the city was encircled, the German 9th Army was "
               "trapped at Halbe, and relief attempts by Wenck's 12th Army stalled short of Berlin. Hitler stayed in "
               "the bunker and killed himself on 30 April, and General Weidling surrendered the garrison on 2 May. "
               "This story follows the armies from the Oder line through the Seelow Heights, the encirclement and the Halbe pocket to the Reichstag and the surrender."),
        outcome="Soviet victory: Berlin fell on 2 May 1945 and passed into the Soviet occupation zone; the war in Europe ended days later.",
        uncertainty=("Unit routes (1st Belorussian, 1st Ukrainian and 2nd Belorussian Fronts, the 9th Army breakout, Wenck's thrust "
                     "and the garrison breakout) are reconstructions from accounts of the fighting, as are the encirclement ring, the Halbe pocket "
                     "and the shrinking city-centre area. The Moltke Bridge point is approximate. Strengths and casualties vary between "
                     "accounts: Soviet strength is given both as 2.3 million troops and as 2.5 million men for the three fronts, "
                     "against 766,750 Germans. At the Seelow Heights Hastings and Beevor put Soviet dead at about 30,000 and Isaev "
                     "at 5,000-6,000 killed and missing, and German strength there is given as 100,000 to 112,143. For the whole "
                     "operation Krivosheev gives 81,116 Soviet dead from archival data and Erickson 304,877 Soviet killed, wounded "
                     "and missing; German research puts German dead at 92,000-100,000."),
        legend=[{"swatch": "#b91c1c", "label": "Soviet advance (reconstructed)", "style": "line"},
                {"swatch": "#4b5563", "label": "German counter-moves", "style": "line"},
                {"swatch": "#b91c1c", "label": "Encirclement ring", "style": "fill"}],
        sources=[{"title": "Battle of Berlin - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Berlin", "kind": "web"},
                 {"title": "Battle of the Seelow Heights - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Seelow_Heights", "kind": "web"}],
        sides=[{"id": "s", "name": "Soviet Union and Polish forces", "color": "#b91c1c", "polity": {"name": SOV[0], "wikidata": SOV[1]}},
               {"id": "g", "name": "Nazi Germany", "color": "#4b5563", "polity": {"name": GER[0], "wikidata": GER[1]}}],
        units=[{"id": "g1bf", "side": "s", "kind": "army", "label": "1st Belorussian Front (Zhukov)"},
               {"id": "g1uf", "side": "s", "kind": "army", "label": "1st Ukrainian Front (Konev)"},
               {"id": "g2bf", "side": "s", "kind": "army", "label": "2nd Belorussian Front (Rokossovsky)"},
               {"id": "g9a", "side": "g", "kind": "army", "label": "German 9th Army"},
               {"id": "g3pz", "side": "g", "kind": "army", "label": "3rd Panzer Army"},
               {"id": "g12a", "side": "g", "kind": "army", "label": "12th Army (Wenck)"},
               {"id": "gcentre", "side": "g", "kind": "army", "label": "Army Group Centre (Schorner)"},
               {"id": "gber", "side": "g", "kind": "army", "label": "Berlin garrison (Weidling)"}],
        features=features,
    )
