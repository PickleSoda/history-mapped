"""Siege of Leningrad, 1941-1944 — map story builder (schema 3, campaign).
Sources: the Wikipedia article "Siege of Leningrad", read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points (places tool); reconstructed: army moves, the Ladoga ice road line,
the ring and corridor regions (hulls around named places)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, region, site

LENINGRAD = (30.32, 59.93)
PSKOV = (28.334, 57.817)
NOVGOROD = (31.276, 58.521)
LUGA = (29.85, 58.733)
NARVA = (28.192, 59.377)
KINGISEPP = (28.598, 59.374)
GATCHINA = (30.125, 59.568)
MGA = (31.061, 59.757)
SHLISS = (31.034, 59.940)
SINYAVINO = (31.073, 59.908)
TIKHVIN = (33.542, 59.644)
KRASNY_BOR = (30.684, 59.679)
OSINOVETS = (31.081, 60.119)
KOBONA = (31.561, 60.024)     # east end of the ice road (Road of Life article: Kobona to Vaganova)
LAKE_MID = (31.3, 60.085)     # on the ice of Shlisselburg Bay
NOVAYA_LADOGA = (32.315, 60.105)
KOLPINO = (30.597, 59.749)
CHUDOVO = (31.667, 59.12)
KIRISHI = (32.011, 59.45)
SALMI = (31.867, 61.369)
OLONETS = (32.975, 60.979)
VOLKHOV = (32.328, 59.928)
VYBORG = (28.744, 60.709)
KIRJASALO = (30.084, 60.472)
BELOOSTROV = (30.014, 60.144)
LODEYNOYE = (33.546, 60.734)
ORANIENBAUM = (29.779, 59.902)
PETERHOF = (29.910, 59.886)
CATHERINE = (30.396, 59.716)

DE = ("Nazi Germany", "Q7318")
SU = ("Soviet Union", "Q15180")
SPB = ("Saint Petersburg", "Q656")
ANA = ("Army Group North", "Q163084")

# Axis-held band south and east of the city (approx.): coast at Peterhof, Uritsk, south of the
# Pulkovo heights, Pushkin, between Kolpino and Krasny Bor, the left bank of the Neva up to
# Shlisselburg, the Ladoga shore, then back by Mga, Tosno, Gatchina and Ropsha. Leningrad,
# Kolpino and the land corridor to the lake's west shore stay outside it.
_RING_WEST = [[29.80, 59.905], [29.98, 59.88], [30.10, 59.855], [30.18, 59.835], [30.30, 59.765],
              [30.45, 59.735], [30.58, 59.72], [30.70, 59.715], [30.765, 59.758], [30.81, 59.79],
              [30.86, 59.808], [30.945, 59.818]]
_RING_SOUTH = [[31.20, 59.68], [30.95, 59.52], [30.40, 59.49], [30.05, 59.52], [29.82, 59.70]]
RING_1941 = _RING_WEST + [[30.995, 59.93], [31.035, 59.955], [31.20, 59.975], [31.30, 59.985],
                          [31.33, 59.90], [31.28, 59.80]] + _RING_SOUTH
# After Iskra the Germans keep the Sinyavino heights; the shore strip is Soviet.
RING_1943 = _RING_WEST + [[30.99, 59.905], [31.10, 59.922], [31.25, 59.905], [31.33, 59.88],
                          [31.28, 59.80]] + _RING_SOUTH
CORRIDOR = [[30.99, 59.905], [30.995, 59.93], [31.035, 59.955], [31.20, 59.975], [31.30, 59.985],
            [31.33, 59.88], [31.25, 59.905], [31.10, 59.922]]


def build() -> dict:
    st = Story()

    st.step("advance", "Army Group North reaches the Luga", "July–August 1941", """
        After Operation Barbarossa began, Army Group North drove north-east through the Baltic lands. Ostrov and Pskov fell on 10 July and Soviet troops fell back towards Leningrad. When the German attack resumed on 10 August it met strong opposition around Luga, but the 4th Panzer Group reached Novgorod by 16 August, Kingisepp and Narva were taken on 17 August, and the army group reached Chudovo on 20 August, cutting the railway to Moscow. The plan was to isolate the city from every direction, with the Finnish army expected to press along Lake Ladoga's eastern shore. Leningrad's own volunteer opolcheniye divisions were being formed in these weeks.""",
            date=when(1941, 7, end=(1941, 8)), camera={"center": [29.8, 59.0], "zoom": 6.0},
            entities=[ent(*DE, role="attacker", show=True), ent(*SU, role="defender", show=True),
                      ent(*ANA, role="German force"), ent("Wilhelm Ritter von Leeb", "Q70546", role="commanded Army Group North"),
                      ent("Erich Hoepner", "Q57367", role="commanded 4th Panzer Group"),
                      ent("Luga", "Q15322", role="strong Soviet opposition, August")])
    st.state("leningrad", active=True)
    st.state("pskov", active=True, state="captured", by="de")
    st.put("g18", start=list(PSKOV), at=list(KINGISEPP), move="advance", via=[list(NARVA)])
    st.put("gpz", start=list(PSKOV), at=list(NOVGOROD), move="advance", via=[[29.9, 58.2]])
    st.put("lenfront", start=list(LENINGRAD), at=[29.9, 59.1], move="march")
    conj(st)

    st.step("finns", "The Finns come up to the old border", "August–September 1941", """
        From the north the Finnish army crossed the pre-Winter War frontier on the Karelian Isthmus by eliminating Soviet salients at Beloostrov and Kirjasalo, and reached the old line near the Gulf of Finland and Lake Ladoga. East of the lake it advanced through East Karelia and stood on the Svir River on 7 September, about 160 km from Leningrad. Then it stopped. For three years the Finns held their lines, rejected German pleas for air attacks on the city and did not advance south of the Svir.""",
            date=when(1941, 8, end=(1941, 9)), camera={"center": [31.0, 60.2], "zoom": 5.6},
            entities=[ent("Carl Gustaf Emil Mannerheim", "Q152306", role="Finnish commander"),
                      ent("Risto Ryti", "Q209435", role="president of Finland"),
                      ent("Winter War", "Q134949", role="source of the 1940 border"),
                      ent(*SU, role="defender", show=True)])
    st.put("finisthmus", start=list(VYBORG), at=list(KIRJASALO), move="advance", via=[[29.4, 60.55]])
    st.put("finkarelia", start=[31.45, 61.57], at=list(LODEYNOYE), move="advance", via=[list(SALMI), list(OLONETS)])
    st.state("beloostrov", active=True, state="captured", by="fi")
    conj(st)

    st.step("closing", "The ring closes", "30 August–8 September 1941", """
        The last rail link was cut on 30 August when German troops reached the Neva. On 8 September they took Shlisselburg on Lake Ladoga, severing the road and leaving only a corridor of land between the lake and the city outside Axis hands. The siege had begun. The German High Command soon ruled out occupying Leningrad, since that would make Germany responsible for feeding it, and chose to starve and bomb it instead. Hoepner's panzers were due to be moved to Army Group Centre by 15 September.""",
            date=when(1941, 8, 30, end=(1941, 9, 8)), camera={"center": [30.6, 59.7], "zoom": 7.4},
            entities=[ent(*DE, role="besieger", show=True), ent(*SU, role="besieged", show=True),
                      ent(*SPB, role="Leningrad"),
                      ent("Georg von Küchler", "Q57172", role="commanded 18th Army"),
                      ent("Markian Popov", "Q462301", role="Northern Front commander"),
                      ent("Kliment Voroshilov", "Q186185", role="Soviet commander at Leningrad")])
    st.state("shlisselburg", active=True, state="captured", by="de")
    st.hide("finisthmus")
    st.hide("finkarelia")
    st.state("ring", active=True, area=RING_1941)
    st.put("g18", at=list(SHLISS), move="advance", via=[list(GATCHINA), list(MGA)])
    st.hide("gpz")
    st.put("lenfront", start=[29.9, 59.1], at=list(LENINGRAD), move="march", via=[[30.0, 59.5]])
    conj(st)

    st.step("bombing", "Bombs, shells and a starving plan", "September–October 1941", """
        The heaviest air raid of the war on Leningrad came on 19 September, when 276 bombers killed about 1,000 civilians in six raids, hitting hospitals and the largest bazaar. Artillery bombardment, begun in August, grew through 1942 and 1943. Over the whole siege German shelling and bombing killed 5,723 civilians and wounded 20,507. On 7 October a directive signed by Jodl told Army Group North not to accept any surrender. Four Soviet armies held the sectors: 23rd to the north, 42nd west, 55th south, 67th east.""",
            date=when(1941, 9, end=(1941, 10)), camera={"center": [30.3, 59.85], "zoom": 8.4},
            entities=[ent(*SPB, role="bombed city"), ent("Alfred Jodl", "Q57123", role="signed the no-surrender directive"),
                      ent("23rd Army", "Q2499340", role="northern sector"),
                      ent(*DE, role="besieger", show=True), ent(*SU, role="besieged", show=True)])
    st.state("ring", active=True)
    st.note(LENINGRAD, "19 Sept: 276 bombers, ~1,000 killed", "clash")
    st.put("g18", at=list(KRASNY_BOR), move="advance")

    st.step("tikhvin", "Tikhvin taken and lost", "November–December 1941", """
        The Germans tried to close a second ring to the east. They captured Tikhvin on 8 November, cutting the last railway from Moscow to Lake Ladoga, but never advanced north to join the Finns on the Svir. On 9 December a counterattack by the Volkhov Front, under Meretskov, forced the Wehrmacht out of its Tikhvin positions, and by 30 December the Germans were back on the Volkhov River, much where they had started.""",
            date=when(1941, 11, end=(1941, 12)), camera={"center": [32.2, 59.8], "zoom": 7.2},
            entities=[ent("Tikhvin", "Q15336", role="taken 8 Nov, lost 9 Dec"),
                      ent("Kirill Meretskov", "Q48145", role="Volkhov Front commander"),
                      ent(*DE, role="besieger", show=True), ent(*SU, role="defender", show=True)])
    st.state("tikhvin", active=True, state="captured", by="de")
    st.put("gtik", start=list(CHUDOVO), at=list(TIKHVIN), move="advance", via=[list(KIRISHI)])
    st.put("volkhovfront", start=list(VOLKHOV), at=[33.0, 59.7], move="march")
    conj(st)

    st.step("ice-road", "The Road of Life", "20 November 1941–spring 1942", """
        The ice road over Lake Ladoga opened on 20 November. Trucks carried food over the ice, and in the warm months watercraft did the work, with the Ladoga Flotilla guarding the route. Supplies landed at Osinovets and went on by a small suburban railway for 45 km into the city, and the same road took out civilians. From November 1941 to February 1942 the bread ration was 125 grams a day, half or more of it sawdust and other fillers. Deaths peaked in January and February 1942 at about 100,000 a month.""",
            date=when(1941, 11, end=(1942, 3)), camera={"center": [31.6, 60.05], "zoom": 8.0},
            entities=[ent(*SPB, role="Leningrad"), ent(*SU, role="defender", show=True)])
    st.state("road", active=True, line=chain([KOBONA, LAKE_MID, OSINOVETS]))
    st.state("osinovets", active=True)
    st.put("convoy", start=list(KOBONA), at=list(OSINOVETS), move="trade", via=[list(LAKE_MID)])
    st.hide("gtik")
    st.state("tikhvin", active=False)
    conj(st)

    st.step("shostakovich", "A symphony under the guns", "9 August 1942", """
        On 9 August the Leningrad Radio Orchestra played Shostakovich's Seventh Symphony, broadcast through the city by loudspeaker and aimed also at the German lines. Hitler had set that date to celebrate the fall of the city with a banquet at the Astoria Hotel. By Zhukov's account 1,743,129 people, 414,148 of them children, were evacuated between 29 June 1941 and 31 March 1943, to the Volga, the Urals, Siberia and Kazakhstan.""",
            date=when(1942, 8, end=(1942, 8)), camera={"center": [30.8, 60.0], "zoom": 7.8},
            entities=[ent(*SPB, role="Leningrad"), ent("Georgy Zhukov", "Q124617", role="organised the city's defence"),
                      ent(*SU, role="defender", show=True)])
    st.state("road", active=True)
    st.note(LENINGRAD, "9 Aug 1942: Seventh Symphony", "event")
    st.put("convoy", at=list(KOBONA), move="trade", via=[list(LAKE_MID)])
    st.hide("volkhovfront")

    st.step("sinyavino", "The Sinyavino Offensive", "19 August–October 1942", """
        The Soviet 2nd Shock and 8th Armies were to link with the Leningrad Front south of Lake Ladoga, just as the Germans were readying Operation Nordlicht, an assault on the city using troops freed by the fall of Sevastopol. Neither side knew the other's plan. The Leningrad Front opened on 19 August and the Volkhov Front's main attack followed on 27 August, drawing German troops away from Nordlicht. Tiger tanks were first used in the counterattack, with limited success. Part of the 2nd Shock Army was encircled and destroyed, but the German offensive was abandoned too.""",
            date=when(1942, 8, 19, end=(1942, 10)), camera={"center": [31.0, 59.85], "zoom": 8.6},
            entities=[ent("Sinyavino Offensive", "Q478881", role="Soviet attempt to break the ring"),
                      ent("Operation Nordlicht", "Q19766211", role="planned German assault"),
                      ent(*DE, role="besieger", show=True), ent(*SU, role="defender", show=True)])
    st.hide("convoy")
    st.put("volkhovfront", start=[33.0, 59.7], at=[31.3, 59.85], move="attack", via=[[32.2, 59.8]])
    st.put("g18", at=list(SINYAVINO), move="back_water")
    st.note(SINYAVINO, "Sinyavino Heights", "clash")
    conj(st)

    st.step("iskra", "Operation Iskra opens a corridor", "12–18 January 1943", """
        On the morning of 12 January 1943 the Leningrad and Volkhov Fronts launched Operation Iskra, the Spark, against strong German fortifications south of Lake Ladoga. After fierce fighting, on 18 January the 372nd Rifle Division of the Volkhov Front met the 123rd Rifle Brigade of the Leningrad Front. This opened a land corridor about 8 miles wide, enough to give the besieged population some relief, though not to end the blockade.""",
            date=when(1943, 1, end=(1943, 1)), camera={"center": [31.0, 59.9], "zoom": 9.0},
            entities=[ent(*SU, role="attacker", show=True), ent(*DE, role="besieger", show=True)])
    st.state("ring", active=True, area=RING_1943)
    st.state("corridor", active=True, area=CORRIDOR)
    st.state("shlisselburg", active=False)
    st.put("volkhovfront", at=[31.15, 59.92], move="attack")
    st.put("lenfront", start=list(LENINGRAD), at=[30.95, 59.93], move="attack", via=[[30.6, 59.9]])
    st.note([31.15, 59.945], "18 Jan: fronts meet", "event")
    conj(st)

    st.step("krasny-bor", "Krasny Bor and the Blue Division", "February 1943", """
        The 55th Army, buoyed by Stalingrad, attacked the positions of the Spanish Blue Division, formally the 250th Infantry Division, at Krasny Bor, near the Moscow road south-east of the city. The Spaniards held despite very heavy losses against a Soviet force reckoned at seven times their number and supported by tanks. The attack was contained. The battle was part of Operation Polyarnaya Zvezda, which failed to lift the siege by 1 April.""",
            date=when(1943, 2, end=(1943, 2)), camera={"center": [30.7, 59.75], "zoom": 9.4},
            entities=[ent("250th Infantry Division", "Q159901", role="Spanish Blue Division"),
                      ent(*SU, role="attacker", show=True), ent(*DE, role="defender", show=True)])
    st.put("blue", start=list(KRASNY_BOR), at=list(KRASNY_BOR))
    st.put("a55", start=list(KOLPINO), at=[30.665, 59.698], move="attack")
    st.hide("lenfront")
    st.state("kb", active=True)

    st.step("lifting", "The siege is lifted", "14–27 January 1944", """
        The siege ended on 27 January 1944, when the Leningrad–Novgorod offensive, one of several Soviet operations begun on 14 January, drove German forces from the city's southern outskirts. The Leningrad and Volkhov Fronts and the 1st and 2nd Baltic Fronts took part, and the Baltic Fleet supplied about 30 per cent of the aviation for the final strike. Robert Forczyk reckons the Red Army massed over 60 divisions to push away 20 German ones, and still did not encircle any. The siege had lasted 872 days.""",
            date=when(1944, 1, end=(1944, 1)), camera={"center": [30.9, 59.4], "zoom": 7.0},
            entities=[ent(*SU, role="victor", show=True), ent(*DE, role="besieger", show=True),
                      ent(*SPB, role="Leningrad, relieved")])
    st.state("corridor", active=False)
    st.state("ring", active=False)
    st.hide("g18")
    st.hide("blue")
    st.hide("a55")
    st.put("lenfront", start=[30.35, 59.79], at=list(GATCHINA), move="attack", via=[[30.3, 59.6]])
    st.put("volkhovfront", start=[31.6, 58.9], at=list(NOVGOROD), move="attack")
    st.note(LENINGRAD, "27 Jan 1944: siege lifted", "event")
    conj(st)

    st.step("aftermath", "Finland pushed back, palaces in ruins", "Summer 1944", """
        In summer 1944 the Finnish forces were pushed back across the Bay of Vyborg and the Vuoksi River. Behind the lines the damage was plain. On Hitler's orders the Wehrmacht had looted and then wrecked most of the imperial palaces outside the defended perimeter, among them the Catherine Palace and Peterhof, and sent many art collections to Germany. Harrison Salisbury put the dead at 1.3 to 1.5 million, over a million of them from hunger; David Glantz at 1.6 to two million. Piskaryovskoye cemetery holds half a million civilian victims.""",
            date=when(1944, 6, end=(1944, 8)), camera={"center": [29.9, 60.1], "zoom": 7.4},
            entities=[ent(*SPB, role="Leningrad"), ent(*SU, role="victor", show=True),
                      ent("Carl Gustaf Emil Mannerheim", "Q152306", role="Finnish commander")])
    st.state("peterhof", active=True, state="destroyed")
    st.state("catherine", active=True, state="destroyed")
    st.put("finisthmus", start=list(KIRJASALO), at=list(VYBORG), move="retreat", via=[[29.5, 60.55]])
    st.hide("volkhovfront")
    st.put("lenfront", at=list(BELOOSTROV), move="attack", via=[[30.3, 59.9]])

    features = [
        city("leningrad", LENINGRAD, "Leningrad", name="Saint Petersburg", qid="Q656", kind="city"),
        city("pskov", PSKOV, "Pskov", name="Pskov", kind="city"),
        city("shlisselburg", SHLISS, "Shlisselburg", name="Shlisselburg", kind="town"),
        city("osinovets", OSINOVETS, "Osinovets", name="Osinovets", kind="port"),
        city("tikhvin", TIKHVIN, "Tikhvin", name="Tikhvin", qid="Q15336", kind="town"),
        city("beloostrov", BELOOSTROV, "Beloostrov", name="Beloostrov", kind="town"),
        site("kb", KRASNY_BOR, "Krasny Bor, 1943", "Krasny Bor", None),
        site("peterhof", PETERHOF, "Peterhof", "Peterhof Palaces and complex", "Q1258473"),
        site("catherine", CATHERINE, "Catherine Palace", "Catherine Palace", "Q2854543"),
        march("road", "Road of Life over Lake Ladoga (reconstructed)", chain([KOBONA, LAKE_MID, OSINOVETS]), route_kind="road"),
        region("ring", "front", "Axis-held ring around Leningrad (approx.)", RING_1941, side="de"),
        region("corridor", "front", "Corridor opened January 1943 (approx.)", CORRIDOR, side="su"),
    ]
    return st.doc(
        schema=3, slug="siege-of-leningrad", kind="campaign",
        entity={"name": "Siege of Leningrad", "wikidata": "Q151860"},
        title="Siege of Leningrad, 1941–1944", date_label="1941–1944", year=1941,
        period={"start": {"year": 1941, "month": 7}, "end": {"year": 1944, "month": 8}},
        camera={"center": [30.5, 59.8], "zoom": 6.4},
        intro="""From the summer of 1941 Army Group North drove up the Baltic coast towards Leningrad, the Soviet Union's second city, while Finnish troops closed in from the north. On 8 September the last land route was cut at Shlisselburg and the blockade began. The German command chose to bomb the city and starve it rather than enter it. In the first winter the bread ration fell to 125 grams and deaths reached about 100,000 a month. A thin lifeline ran over Lake Ladoga, by boat in summer and across the ice in winter. Operation Iskra opened a narrow corridor in January 1943, and the siege ended after 872 days, on 27 January 1944.""",
        outcome="Soviet victory: the city was never taken, and German forces were pushed 60–100 km away in January 1944. Deaths are estimated at about 1.5 million; authors' figures run from 1.3 to 2 million.",
        uncertainty="The army movements, the ring and the land corridor are approximate reconstructions from the named places reached or held. The Road of Life ran over the ice from Kobona across Shlisselburg Bay; its line here is an approximate reconstruction. The German thrust to Tikhvin and the January 1944 advances are reconstructed in outline only. Death tolls differ by author: Harrison Salisbury gives 1.3 to 1.5 million, David Glantz 1.6 to 2 million. Almost all Finnish historians see the siege as a German operation; the Russian historian Nikolai Baryshnikov argues the Finns took an active part. Some dates and figures are given inconsistently: the 18th Army is said to have reached Narva and Kingisepp on 10 July, but Leeb's forces are also said to have taken them on 17 August; the start of the Sinyavino Offensive is given as both 19 August and 27 August 1942; and the number evacuated is given as 1,400,000 without a named source, while Zhukov gives 1,743,129 evacuated between 29 June 1941 and 31 March 1943. The siege lasted 872 days.",
        legend=[{"swatch": "#b91c1c", "label": "Axis ring (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Corridor, January 1943", "style": "fill"},
                {"swatch": "#0f766e", "label": "Road of Life (reconstructed)", "style": "line"}],
        sources=[{"title": "Siege of Leningrad — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Leningrad", "kind": "web"},
                 {"title": "Road of Life — Wikipedia", "url": "https://en.wikipedia.org/wiki/Road_of_Life", "kind": "web"},
                 {"title": "Sinyavino offensive (1942) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Sinyavino_offensive_(1942)", "kind": "web"},
                 {"title": "Battle of Krasny Bor — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Krasny_Bor", "kind": "web"}],
        sides=[{"id": "de", "name": "Germany and allies", "color": "#b91c1c", "polity": {"name": DE[0], "wikidata": DE[1]}},
               {"id": "fi", "name": "Finland", "color": "#64748b"},
               {"id": "su", "name": "Soviet Union", "color": "#1d4ed8", "polity": {"name": SU[0], "wikidata": SU[1]}}],
        units=[{"id": "g18", "side": "de", "kind": "army", "label": "German 18th Army"},
               {"id": "gpz", "side": "de", "kind": "army", "label": "4th Panzer Group"},
               {"id": "gtik", "side": "de", "kind": "army", "label": "German force at Tikhvin"},
               {"id": "blue", "side": "de", "kind": "army", "label": "Spanish Blue Division"},
               {"id": "finisthmus", "side": "fi", "kind": "army", "label": "Finnish army, Karelian Isthmus"},
               {"id": "finkarelia", "side": "fi", "kind": "army", "label": "Finnish army, East Karelia"},
               {"id": "lenfront", "side": "su", "kind": "army", "label": "Leningrad Front"},
               {"id": "volkhovfront", "side": "su", "kind": "army", "label": "Volkhov Front"},
               {"id": "a55", "side": "su", "kind": "army", "label": "Soviet 55th Army"},
               {"id": "convoy", "side": "su", "kind": "caravan", "label": "Ladoga supply convoy"}],
        features=features,
    )
