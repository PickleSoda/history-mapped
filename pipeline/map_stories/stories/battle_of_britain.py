"""Battle of Britain, 1940 — map story builder (schema 3, campaign).
Sources: the Wikipedia article on the Battle of Britain, read through `brief` and `research`.
Anchors: airfields and towns from OSM/Wikidata points via `places`; Portsmouth P625 (brief).
Reconstructed: German bases and raid tracks (Luftflotten areas as the article describes them), the radar-chain
and sector-airfield areas, raid routes. Aircraft formations are drawn as groups, not counted."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

LONDON = (-0.128, 51.507)
DOVER = (1.313, 51.125)
PORTSMOUTH = (-1.091, 50.800)
BIGGIN = (0.029, 51.332)
MANSTON = (1.370, 51.346)
HAWKINGE = (1.164, 51.115)
KENLEY = (-0.100, 51.303)
CROYDON = (-0.118, 51.356)
HORNCHURCH = (0.218, 51.554)
NORTHWEALD = (0.168, 51.717)
DRIFFIELD = (-0.439, 54.005)
BIRMINGHAM = (-1.903, 52.480)
BRISTOL = (-2.597, 51.454)
LIVERPOOL = (-2.992, 53.407)
HULL = (-0.340, 53.744)
CALAIS = (1.854, 50.952)
CHERBOURG = (-1.625, 49.643)
STAVANGER = (5.73, 58.97)      # conjectural base area for Luftflotte 5 (Norway)
AALBORG = (9.92, 57.05)        # conjectural base area (Denmark)
VENTNOR = (-1.203, 50.595)
BAWDSEY = (1.419, 52.009)
EASTCHURCH = (0.856, 51.395)
GRAVENEY = (0.93, 51.34)       # conjectural: near Faversham, Kent

UK = ("United Kingdom", "Q145")
GER = ("Nazi Germany", "Q7318")
RAF = ("Royal Air Force", "Q165862")
LW = ("Luftwaffe", "Q2564009")
FC = ("RAF Fighter Command", "Q657723")
KES = ("Albert Kesselring", "Q57134")
SPE = ("Hugo Sperrle", "Q58651")
DOW = ("Hugh Dowding", "Q263128")
PARK = ("Keith Park", "Q963245")
GOE = ("Hermann Göring", "Q47906")

L2_TO_KENT = [CALAIS, (1.6, 51.2), DOVER]
L2_TO_LONDON = [CALAIS, (1.4, 51.2), (0.7, 51.35), (0.3, 51.45), LONDON]
L3_TO_SOUTH = [CHERBOURG, (-1.4, 50.2), PORTSMOUTH]
L5_TO_NE = [STAVANGER, (3.0, 56.5), (1.0, 55.2), DRIFFIELD]


def build() -> dict:
    st = Story()
    base_ent = [ent(*UK, role="defender", show=True), ent(*GER, role="attacker", show=True)]

    st.step("nuisance", "Nuisance raids and the Channel convoys", "June – July 1940",
            """With France beaten, the Luftwaffe reorganised and set up bases along the coast. From the night of 5/6 June it began small raids, called Störangriffe, often by only a few aircraft, partly to train crews and test the defences. The first large-scale attack came on the night of 18/19 June, when small raids scattered between Yorkshire and Kent involved 100 bombers in all. On 1 July the first daylight raids fell on Hull and on Wick. From 4 July the Kanalkampf began: running fights over the coastal convoys in the Channel, where RAF fighters were stretched thin and the German escorts often held the height.""",
            date=when(1940, 6, end=(1940, 7)),
            camera={"center": [0.0, 51.3], "zoom": 5.4},
            entities=base_ent + [ent("Kanalkampf", "Q16821007", role="Channel convoy battles"),
                                 ent(*LW, role="German air force")])
    st.state("raids-l2", active=True, line=chain(L2_TO_KENT))
    st.state("channel", active=True, state="contested", area=hull(DOVER, (1.179, 51.079), (1.0, 50.6), (-1.0, 50.5), PORTSMOUTH, km=30))
    for fid in ("dover", "london", "portsmouth", "calais", "cherbourg"):
        st.state(fid, active=True)
    st.state("hull", active=True)
    st.put("l2", start=list(CALAIS), at=list(DOVER), move="attack", via=L2_TO_KENT[1:-1])
    conj(st)
    st.put("rafg", at=list(MANSTON))

    st.step("convoy", "Convoys driven from the Channel", "25 July – 8 August 1940",
            """The Channel convoys became a running loss. On 25 July a coal convoy and its destroyer escort suffered so badly from Stuka dive bombers that the Admiralty chose to send ships by night. On 8 August a convoy of twenty ships was attacked repeatedly: four were sunk, six badly damaged and only four reached their destination. The RAF lost 19 fighters that day and shot down 31 German aircraft. The Navy then cancelled all further convoys through the Channel, and the cargo went by rail.""",
            date=when(1940, 7, 25, end=(1940, 8, 8)),
            camera={"center": [0.5, 50.9], "zoom": 6.2},
            entities=base_ent + [ent("Kanalkampf", "Q16821007", role="Channel convoy battles"),
                                 ent("Royal Navy", "Q172771", role="convoy escorts")])
    st.state("channel", state="contested")
    st.put("l2", at=list(offset(DOVER, east=-20_000, north=-30_000)), move="attack")
    st.note(offset(DOVER, east=-60_000, north=-70_000), "8 Aug: convoy loses four ships sunk", "event")

    st.step("eagle", "Eagle Day and the radar chain", "12 – 13 August 1940",
            """On 12 August the specialist unit Erprobungsgruppe 210 attacked four radar stations. Three went off the air briefly but were working again within six hours, and the Germans did not follow up or strike the telephone lines and power supplies behind them. Poor weather had delayed Adlertag, Eagle Day, to 13 August. It opened with attacks on coastal fields used as forward landing grounds and satellite airfields including Manston and Hawkinge. As the week went on, the raids moved inland and onto the radar chain again.""",
            date=when(1940, 8, 12, end=(1940, 8, 13)),
            camera={"center": [0.6, 51.2], "zoom": 6.4},
            entities=base_ent + [ent("Adlertag", "Q2057725", role="Eagle Day, 13 August"),
                                 ent(*FC, role="defending command"),
                                 ent(*DOW, role="head of Fighter Command"),
                                 ent(*KES, role="commanded Luftflotte 2")])
    st.state("radar", active=True, state="contested", area=hull(VENTNOR, DOVER, BAWDSEY, (0.9, 51.9), km=15))
    st.state("manston", active=True, state="contested")
    st.state("hawkinge", active=True, state="contested")
    st.state("channel", active=False)
    st.put("l2", at=list(HAWKINGE), move="attack", via=[DOVER])
    conj(st)
    st.put("l3", at=list(CHERBOURG))

    st.step("greatest", "The Greatest Day: the north attacked", "15 August 1940",
            """On 15 August the Luftwaffe flew the largest number of sorties of the whole campaign. Luftflotte 5 attacked the north of England from Denmark and Norway, believing Fighter Command to be concentrated in the south. The raiders met unexpectedly strong resistance. The Bf 109 could not reach from Norway, so the bombers were poorly escorted. Of 115 bombers and 35 fighters sent, 75 aircraft were destroyed and many more damaged beyond repair. Luftflotte 5 did not appear in strength again. Croydon was also bombed in error that afternoon instead of Kenley.""",
            date=when(1940, 8, 15),
            camera={"center": [2.0, 54.5], "zoom": 4.6},
            entities=base_ent + [ent(*LW, role="Luftflotte 5 attacks the north")])
    st.state("raid-n", active=True, line=chain(L5_TO_NE))
    st.state("driffield", active=True, state="contested")
    st.state("stavanger", active=True)
    st.put("l5", start=list(STAVANGER), at=list(DRIFFIELD), move="attack", via=L5_TO_NE[1:-1])
    conj(st)
    st.state("croydon", active=True, state="contested")
    st.put("l2", at=list(CROYDON), move="attack", via=[(0.9, 51.2)])

    st.step("hardest", "The Hardest Day and a change of method", "18 August 1940",
            """The Hardest Day, 18 August, brought the greatest casualties to both sides. Afterwards exhaustion and weather quietened operations for most of a week while the Luftwaffe took stock. Göring withdrew the Ju 87 Stuka, which fighters had shown to be too vulnerable, and scaled back the Bf 110. He ordered more bomber escorts at the expense of free-hunting sweeps, moved the bulk of Luftflotte 3's Bf 109s to Kesselring's command in the Pas-de-Calais, and stopped the attacks on the radar chain, not realising how much the defence depended on it. Left with few fighters, Luftflotte 3 turned to night bombing.""",
            date=when(1940, 8, 18),
            camera={"center": [0.3, 51.1], "zoom": 5.8},
            entities=base_ent + [ent(*GOE, role="Reichsmarschall"),
                                 ent(*SPE, role="commanded Luftflotte 3"),
                                 ent("Air Fleet 3", "Q699837", role="Luftflotte 3, turned to night raids")])
    st.state("radar", state="recovered")
    st.state("raid-n", active=False)
    st.state("driffield", active=False)
    st.state("stavanger", active=False)
    st.hide("l5")
    st.put("l2", at=list(offset(BIGGIN, east=0, north=-10_000)), move="attack")

    st.step("cities", "Night raids on ports and factories", "19 – 24 August 1940",
            """On 19 August Göring ordered attacks on aircraft factories, and heavy night bombing fell on ports and industrial cities. Raids hit Aberdeen, Bristol and South Wales, and the Filton aircraft works near Bristol lost output when Ju 88s dropped over 16 tons of bombs. On 23/24 August more than 200 bombers raided the Fort Dunlop tyre factory in Birmingham. On 24 August the largest raid so far killed 100 people in Portsmouth, and that night bombs fell on London's East End, perhaps by accident. The RAF sent 81 bombers against Berlin the next night.""",
            date=when(1940, 8, 19, end=(1940, 8, 24)),
            camera={"center": [-1.5, 52.0], "zoom": 5.2},
            entities=base_ent + [ent("Air Fleet 3", "Q699837", role="night raids on cities"),
                                 ent("Portsmouth", "Q72259", role="raid killed 100 on 24 August")])
    st.state("night-raids", active=True, state="disrupted", area=hull(BRISTOL, BIRMINGHAM, LONDON, PORTSMOUTH, km=45))
    for fid in ("bristol", "birmingham"):
        st.state(fid, active=True, state="disrupted")
    st.state("portsmouth", state="burning")
    st.put("l3", at=list(BRISTOL), move="attack", via=[(-2.0, 50.7), (-2.3, 51.1)])
    conj(st)

    st.step("airfields", "The fight over the sector stations", "24 August – 6 September 1940",
            """From 24 August the battle was chiefly Kesselring's Luftflotte 2 against Park's 11 Group. Of 33 heavy attacks in two weeks, 24 fell on airfields. Biggin Hill and Hornchurch were hit four times each, Debden and North Weald twice, and Croydon, Gravesend, Rochford, Hawkinge and Manston in strength. Eastchurch was bombed at least seven times in the belief that it served Fighter Command. How much harm the raids did is disputed: by Dowding's account only one sector station, Biggin Hill, was shut down, for two hours, while Wood and Dempster saw these weeks as a real danger. Fleet Air Arm volunteers and fresh Czechoslovak and Polish squadrons helped replace losses.""",
            date=when(1940, 8, 24, end=(1940, 9, 6)),
            camera={"center": [0.3, 51.4], "zoom": 7.0},
            entities=base_ent + [ent(*PARK, role="commanded 11 Group"),
                                 ent(*KES, role="Luftflotte 2"),
                                 ent(*FC, role="defending command")])
    st.state("night-raids", active=False)
    for fid in ("bristol", "birmingham"):
        st.state(fid, active=False)
    for fid in ("biggin", "hornchurch", "northweald", "croydon", "eastchurch"):
        st.state(fid, active=True, state="contested")
    st.state("sectors", active=True, state="contested", area=hull(BIGGIN, HORNCHURCH, NORTHWEALD, MANSTON, CROYDON, km=12))
    st.put("l2", at=list(HORNCHURCH), move="attack", via=L2_TO_LONDON[1:-2])
    conj(st)
    st.put("rafg", at=list(BIGGIN), move="march")

    st.step("london", "Seventh of September: London", "7 September 1940",
            """Raids on Berlin had led Hitler to lift his ban on bombing London on 30 August, and he presented the coming attacks as reprisals. On 7 September nearly 400 bombers and more than 600 fighters struck the docks of the East End by day and night. The RAF had expected airfield attacks and 11 Group rose in greater numbers than the Luftwaffe had expected. Leigh-Mallory's 12 Group flew its first official Big Wing, which took twenty minutes to form up and missed its intended target. The press in Germany reported a cloud of smoke from central London to the Thames mouth. The Blitz had begun, and the pause in airfield attacks let Fighter Command recover.""",
            date=when(1940, 9, 7),
            camera={"center": [0.4, 51.5], "zoom": 7.4},
            entities=base_ent + [ent("The Blitz", "Q6900329", role="bombing of British cities", show=False),
                                 ent(*LW, role="attacking London"),
                                 ent("Trafford Leigh-Mallory", "Q503384", role="12 Group, first official Big Wing")])
    st.state("sectors", state="recovered")
    st.hide("l3")
    st.state("docks", active=True, state="burning", area=hull(LONDON, (0.05, 51.50), (0.3, 51.48), (0.1, 51.45), km=6))
    st.state("london", state="burning")
    st.put("l2", at=list(LONDON), move="attack", via=L2_TO_LONDON[1:-1])
    conj(st)

    st.step("bbd", "Battle of Britain Day", "15 September 1940",
            """The greater distance to London was the Luftwaffe's most damaging problem: the Bf 109 escorts arrived with only about ten minutes of flying time before they had to turn for home, leaving the bombers undefended. On 15 September Park's 11 Group sent up every aircraft it had and threw back two huge waves of German attacks. Sixty German and twenty-six RAF aircraft were shot down. The day is remembered as the climax of the battle and is commemorated as Battle of Britain Day. Two days later Hitler postponed preparations for the invasion, Operation Sea Lion.""",
            date=when(1940, 9, 15),
            camera={"center": [0.8, 51.4], "zoom": 7.0},
            entities=base_ent + [ent("Operation Sea Lion", "Q153341", role="invasion postponed 17 September"),
                                 ent(*PARK, role="11 Group")])
    st.state("docks", state="burning")
    st.put("l2", at=list(offset(LONDON, east=40_000, north=-10_000)), move="retreat")
    st.put("rafg", at=list(KENLEY), move="march")

    st.step("night", "Night bombing and fighter-bomber raids", "mid-September – October 1940",
            """The last massive daylight attacks came on 15 September; a raid of 70 bombers on 18 September also suffered badly, and day raids were gradually phased out. Night raids, mostly on London, became the main weight of the campaign, and the night fighters lacked airborne radar to find the bombers in the dark. By day, small groups of Bf 109s carrying one bomb flew raids under large fighter screens, forcing the RAF to adopt standing high patrols. On 27 September a Ju 88 shot down in Kent led to the Battle of Graveney Marsh. On 13 October Hitler postponed Sealion until spring 1941. Bombing peaked in October and November.""",
            date=when(1940, 9, 18, end=(1940, 10, 31)),
            camera={"center": [0.0, 51.8], "zoom": 5.6},
            entities=base_ent + [ent("The Blitz", "Q6900329", role="night bombing", show=False),
                                 ent("Operation Sea Lion", "Q153341", role="postponed 13 October")])
    st.state("night-raids", active=True, state="disrupted", area=hull(LONDON, (0.5, 51.45), (-0.5, 51.6), km=30))
    st.state("graveney", active=True, state="contested")
    st.state("london", state="burning")
    st.put("l3", start=list(CHERBOURG), at=list(LONDON), move="attack", via=[(-1.4, 50.2), (-1.5, 51.2)])
    conj(st)
    st.put("l2", at=list(CALAIS), move="retreat", via=[(1.0, 51.3)])
    conj(st)

    features = [
        city("london", LONDON, "London", name="London", kind="city"),
        city("dover", DOVER, "Dover", name="Dover", kind="port"),
        city("portsmouth", PORTSMOUTH, "Portsmouth", name="Portsmouth", qid="Q72259", kind="port"),
        city("calais", CALAIS, "Calais (German base area)", name="Calais", kind="port"),
        city("cherbourg", CHERBOURG, "Cherbourg (German base area)", name="Cherbourg", kind="port"),
        city("stavanger", STAVANGER, "Norway (Luftflotte 5 base area)", name="Stavanger", kind="port"),
        city("bristol", BRISTOL, "Bristol", name="Bristol", kind="city"),
        city("birmingham", BIRMINGHAM, "Birmingham", name="Birmingham", kind="city"),
        city("hull", HULL, "Hull", name="Hull", kind="port"),
        site("manston", MANSTON, "RAF Manston", "RAF Manston", None),
        site("hawkinge", HAWKINGE, "RAF Hawkinge", "RAF Hawkinge", None),
        site("biggin", BIGGIN, "RAF Biggin Hill", "RAF Biggin Hill", None),
        site("hornchurch", HORNCHURCH, "RAF Hornchurch", "RAF Hornchurch", None),
        site("northweald", NORTHWEALD, "RAF North Weald", "RAF North Weald", None),
        site("kenley", KENLEY, "RAF Kenley", "RAF Kenley", None),
        site("croydon", CROYDON, "Croydon airfield", "Croydon Airport", None),
        site("eastchurch", EASTCHURCH, "RAF Eastchurch", "RAF Eastchurch", None),
        site("driffield", DRIFFIELD, "RAF Great Driffield", "RAF Great Driffield", None),
        site("graveney", GRAVENEY, "Graveney Marsh (approx.)", "Battle of Graveney Marsh", None, conjectural=True),
        march("raids-l2", "Luftflotte 2 raid tracks (reconstructed)", chain(L2_TO_KENT), route_kind="campaign"),
        march("raid-n", "Luftflotte 5 raid, 15 August (reconstructed)", chain(L5_TO_NE), route_kind="campaign"),
        region("channel", "front", "Channel convoy waters", hull(DOVER, (1.0, 50.6), (-1.0, 50.5), PORTSMOUTH, km=30), side="de", conjectural=True),
        region("radar", "front", "Radar chain, south and east coast", hull(VENTNOR, DOVER, BAWDSEY, km=15), side="uk", conjectural=True),
        region("night-raids", "affected", "Cities bombed at night", hull(BRISTOL, BIRMINGHAM, LONDON, PORTSMOUTH, km=45), side="de", conjectural=True),
        region("sectors", "front", "11 Group airfields under attack", hull(BIGGIN, HORNCHURCH, NORTHWEALD, MANSTON, CROYDON, km=12), side="uk", conjectural=True),
        region("docks", "affected", "London docks and East End", hull(LONDON, (0.05, 51.50), (0.3, 51.48), km=6), side="de", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="battle-of-britain", kind="campaign",
        entity={"name": "Battle of Britain", "wikidata": "Q154720"},
        title="Battle of Britain, 1940", date_label="June – October 1940", year=1940,
        period={"start": {"year": 1940, "month": 6}, "end": {"year": 1940, "month": 10}},
        camera={"center": [0.0, 52.0], "zoom": 5.0},
        intro="""After the fall of France in 1940 Britain faced the threat of invasion by sea. The German leadership's main aim was to force a negotiated peace, with invasion as a last resort, and an invasion required command of the air over southern England. The Luftwaffe's three air fleets, facing Britain from Norway to northern France, set about it in stages: nuisance raids and attacks on Channel convoys, a drive against radar stations and airfields in August, and from 7 September the bombing of London. RAF Fighter Command under Dowding, with Park's 11 Group in the south-east, fought over home ground with radar and ground control. The British count 10 July to 31 October as the battle's span.""",
        outcome="British victory: the RAF was not destroyed, Operation Sea Lion was postponed, and the Luftwaffe turned to the night Blitz.",
        uncertainty="""Phase dates are not firm; the sources note that operations merged almost insensibly. Raid tracks, German base areas (Luftflotte 5 in Norway and Denmark), the radar-chain area, the sector-airfield area, the Channel convoy waters and the bombed-city areas are reconstructed and conjectural. Aircraft formations are schematic, not order of battle. How close the airfield attacks of 24 August – 6 September came to breaking Fighter Command is disputed: Bungay, Dye and Overy judge the damage limited, while Wood and Dempster and the official historian Denis Richards saw a critical loss of pilots and aircraft. The 24 August bombing of London's East End is debated: some historians see an accident, others see three separate drops. The Graveney Marsh point is approximate.""",
        legend=[{"swatch": "#1d4ed8", "label": "Britain: RAF and defended areas", "style": "fill"},
                {"swatch": "#475569", "label": "German raids and bombed areas", "style": "fill"},
                {"swatch": "#475569", "label": "Raid track (reconstructed)", "style": "line"}],
        sources=[{"title": "Battle of Britain — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Britain", "kind": "web"}],
        sides=[{"id": "uk", "name": "Britain", "color": "#1d4ed8", "polity": {"name": UK[0], "wikidata": UK[1]}},
               {"id": "de", "name": "Germany", "color": "#475569", "polity": {"name": GER[0], "wikidata": GER[1]}}],
        units=[{"id": "l2", "side": "de", "kind": "group", "label": "Luftflotte 2 (Kesselring)"},
               {"id": "l3", "side": "de", "kind": "group", "label": "Luftflotte 3 (Sperrle)"},
               {"id": "l5", "side": "de", "kind": "group", "label": "Luftflotte 5 (Norway)"},
               {"id": "rafg", "side": "uk", "kind": "group", "label": "RAF 11 Group fighters"}],
        features=features,
    )
