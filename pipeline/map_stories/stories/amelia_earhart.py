"""Amelia Earhart's flights, 1928-1937 - map story builder (schema 3, exploration).
Sources: Wikipedia "Amelia Earhart" and "Fred Noonan", read through `brief` and `research`.
Anchors: city points from Wikidata P625 where the brief lists them; other fields and landing places are standard
modern coordinates. Reconstructed: every flight line (the real tracks are not given; the June 1937 turning points
are unnamed waypoints, since the sources name only Miami, San Juan, the Red Sea, Karachi, Darwin and Lae), and
the Pacific leg, the Electra's end point near Howland and the search area north and west of the island."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, site, region, hull

BOSTON = (-71.058, 42.360)
HALIFAX = (-63.57, 44.65)
TREPASSEY = (-53.37, 46.74)
BURRY = (-4.25, 51.68)
HARBOUR = (-53.22, 47.70)
CULMORE = (-7.28, 55.05)
HONOLULU = (-157.857, 21.305)
OAKLAND = (-122.25, 37.80)
BURBANK = (-118.328, 34.180)
MIAMI = (-80.194, 25.774)
SANJUAN = (-66.1, 18.4)
CARIPITO = (-63.1, 10.1)
PARAMARIBO = (-55.2, 5.85)
FORTALEZA = (-38.5, -3.72)
NATAL = (-35.2, -5.8)
SAINTLOUIS = (-16.5, 16.03)
DAKAR = (-17.45, 14.7)
GAO = (-0.05, 16.27)
NDJAMENA = (15.05, 12.1)
ELFASHER = (25.35, 13.63)
KHARTOUM = (32.53, 15.6)
MASSAWA = (39.45, 15.6)
ASSAB = (42.7, 13.0)
KARACHI = (67.01, 24.86)
CALCUTTA = (88.36, 22.57)
AKYAB = (92.9, 20.15)
RANGOON = (96.15, 16.8)
BANGKOK = (100.5, 13.75)
SINGAPORE = (103.85, 1.29)
BANDUNG = (107.6, -6.9)
SURABAYA = (112.75, -7.25)
KUPANG = (123.6, -10.17)
DARWIN = (130.85, -12.46)
LAE = (146.99, -6.73)
HOWLAND = (-176.62, 0.81)
NEAR = (-176.9, 1.35)  # notional end point on the 337-degree line NNW of Howland; real position unknown
LUKE = (-157.95, 21.35)
LOSANGELES = (-118.24, 34.05)
MEXICO = (-99.13, 19.43)
NEWARK = (-74.17, 40.69)

F28 = [BOSTON, HALIFAX, TREPASSEY]
F28B = [TREPASSEY, (-35.0, 50.0), (-15.0, 51.0), (-7.3, 51.1), BURRY]
F32 = [HARBOUR, (-35.0, 51.0), (-18.0, 53.5), CULMORE]
F35 = [HONOLULU, (-140.0, 30.0), OAKLAND]
F35B = [LOSANGELES, MEXICO, NEWARK]
F37A = [OAKLAND, LUKE]
F37B = [MIAMI, SANJUAN, CARIPITO, PARAMARIBO, FORTALEZA, NATAL]
F37C = [NATAL, (-25.0, 5.0), SAINTLOUIS, DAKAR, GAO, NDJAMENA, ELFASHER, KHARTOUM, MASSAWA, ASSAB, KARACHI]
F37D = [KARACHI, CALCUTTA, AKYAB, RANGOON, BANGKOK, SINGAPORE, BANDUNG, SURABAYA, KUPANG, DARWIN, LAE]
F37E = [LAE, (160.0, -3.0), (179.5, 0.0), (-178.0, 0.6), NEAR]
AREA = hull((-179.0, 3.2), (-176.3, 3.2), (-176.3, 0.5), (-179.0, 0.5), km=20)

S = "e"


def build() -> dict:
    st = Story()
    E = ent("Amelia Earhart", "Q3355", role="aviator")
    st.step("friendship", "Friendship leaves for Newfoundland", "3 June 1928", """In June 1928 Earhart went as a passenger, not as pilot, on the seaplane Friendship, with pilot Wilmer Stultz and mechanic Louis Gordon. After three failed attempts to lift off from the water at East Boston, they shed fuel cans and backup pilot Lou Gower, and on the fourth try the plane left the harbour. It stopped in Halifax and reached Trepassey in Newfoundland on 5 June. Gales, fog and engine trouble kept the crew there for nearly two weeks.""",
            date=when(1928, 6, end=(1928, 6)), camera={"center": [-60.0, 45.0], "zoom": 4.6}, entities=[E])
    st.state("r1928", active=True, line=chain(F28))
    st.state("boston", active=True)
    st.state("trepassey", active=True)
    st.put("plane", start=list(BOSTON), at=list(TREPASSEY), move="explore", via=[HALIFAX])
    conj(st)

    st.step("atlantic28", "First woman across the Atlantic by air", "17-18 June 1928", """On 17 June the crew took off from Trepassey in clearing weather, against the pilot's reluctance. Fog forced Stultz to fly on instruments, which Earhart could not do, so she kept the log. The radio failed early. They circled the liner SS America near Ireland but lost it in the mist. After almost 21 hours, short of fuel, they came down in the Burry estuary in Carmarthenshire, Wales, and tied up to a buoy off Burry Port. They had meant to go on to Southampton.""",
            date=when(1928, 6, end=(1928, 6)), camera={"center": [-30.0, 50.0], "zoom": 3.6}, entities=[E])
    st.state("r1928", line=chain(F28, F28B))
    st.state("burry", active=True)
    st.put("plane", start=list(TREPASSEY), at=list(BURRY), move="explore", via=F28B[1:-1])
    conj(st)

    st.step("solo32", "Solo from Newfoundland to Northern Ireland", "20 May 1932", """Five years after Lindbergh, Earhart set out alone from Harbour Grace in a single-engine Lockheed Vega, aiming for Paris. Bernt Balchen advised her and acted as a decoy for the press. Over about 15 hours she met strong northerly winds, ice and mechanical problems, and put down in a pasture near Culmore, north of Derry in Northern Ireland. Asked by a farm hand if she had flown far, she said she had come from America. She was the first woman to fly the Atlantic solo and nonstop, and won the Distinguished Flying Cross.""",
            date=when(1932, 5, end=(1932, 5)), camera={"center": [-30.0, 51.0], "zoom": 3.6}, entities=[E])
    st.state("r1932", active=True, line=chain(F32))
    st.state("harbour", active=True)
    st.state("culmore", active=True)
    st.hide("plane")
    st.put("plane", start=list(HARBOUR), at=list(CULMORE), move="explore", via=F32[1:-1])
    conj(st)

    st.step("pacific35", "Honolulu to Oakland, alone", "11 January 1935", """On 11 January 1935 Earhart became the first pilot to fly solo from Honolulu to Oakland, in a Lockheed Vega. Others had tried to cross this stretch of the Pacific, including entrants in the 1927 Dole Air Race, which flew the other way and cost three lives. Her own flight was mostly routine, with no mechanical breakdowns, and in the last hours she relaxed and listened to the broadcast of the Metropolitan Opera from New York.""",
            date=when(1935, 1, end=(1935, 1)), camera={"center": [-140.0, 30.0], "zoom": 3.8}, entities=[E])
    st.state("r1935", active=True, line=chain(F35))
    st.state("honolulu", active=True)
    st.state("oakland", active=True)
    st.hide("plane")
    st.put("plane", start=list(HONOLULU), at=list(OAKLAND), move="explore", via=F35[1:-1])
    conj(st)

    st.step("mexico35", "Mexico City and on to Newark", "April-May 1935", """In April 1935 she flew her Vega solo from Los Angeles to Mexico City. On 8 May she set off nonstop from Mexico City for New York; the flight was uneventful, but the crowds that met her at Newark in New Jersey worried her, since she had to taxi without running into them. Between 1930 and 1935 she set seven women's speed and distance records. By 1935 she saw that her Vega was too limited for long ocean flights, and she began to think of a flight round the world as near the equator as she could.""",
            date=when(1935, 4, end=(1935, 5)), camera={"center": [-95.0, 31.0], "zoom": 3.8}, entities=[E])
    st.state("r1935b", active=True, line=chain(F35B))
    st.state("mexico", active=True)
    st.state("newark", active=True)
    st.hide("plane")
    st.put("plane", start=list(LOSANGELES), at=list(NEWARK), move="explore", via=[MEXICO])
    conj(st)

    st.step("electra36", "The Electra at Burbank", "1936", """Early in 1936 Earhart began planning a flight round the world close to the equator, about 29,000 miles. Purdue University's aeronautical research fund gave 50,000 dollars toward a Lockheed Electra 10E, which Lockheed built at Burbank in July 1936 with extra fuel tanks. She called it her flying laboratory. Harry Manning, a ship captain and radio operator, was first chosen as navigator, but after a night test left him 20 miles off, Paul Mantz and her husband George Putnam wanted a better one. Days before the March 1937 start, Fred Noonan, who had set up most of Pan Am's China Clipper routes across the Pacific, was added for the hard Hawaii to Howland leg.""",
            date=when(1936, 7, end=(1936, 12)), camera={"center": [-118.3, 34.2], "zoom": 5.5},
            entities=[E, ent("Fred Noonan", "Q4808437", role="navigator"), ent("George P. Putnam", "Q5543134", role="husband and manager")])
    st.state("burbank", active=True)
    st.hide("plane")

    st.step("luke37", "The first attempt ends at Pearl Harbor", "17-20 March 1937", """The westbound attempt began on 17 March 1937 with a leg from Oakland to Honolulu, carrying Earhart, Noonan, Manning and Paul Mantz as technical adviser. Propeller trouble sent the plane to Luke Field at Pearl Harbor for servicing. Three days later, on the takeoff run for Howland Island, the Electra ground-looped, its landing gear collapsed and both propellers hit the ground. The cause is unknown: some witnesses said they saw a tire blow, while Mantz and others cited an error by Earhart. The badly damaged plane was shipped to Lockheed in Burbank for repair.""",
            date=when(1937, 3, end=(1937, 3)), camera={"center": [-140.0, 30.0], "zoom": 3.8}, entities=[E, ent("Fred Noonan", "Q4808437")])
    st.state("r1937a", active=True, line=chain(F37A))
    st.state("luke", active=True)
    st.hide("plane")
    st.put("plane", start=list(OAKLAND), at=list(LUKE), move="explore", via=[(-140.0, 30.0)])
    conj(st)

    st.step("south37", "Eastward from Miami through South America", "1 June 1937", """While the Electra was being repaired, Earhart and Putnam found more money and prepared a second attempt, this time from west to east, partly because wind and weather along the route had changed. Putnam pressed for important navigation, radio and safety equipment to come out to lighten the plane. Manning, the only skilled radio operator, had left, so the crew was Earhart and Noonan alone. After an unpublicized flight from Oakland to Miami she announced the plan, and on 1 June 1937 they left Miami. On the way south to San Juan Noonan tracked their progress, and her notes, at first rather dismissive of him, began to admire his estimates. Numerous stops in South America followed.""",
            date=when(1937, 6, end=(1937, 6)), camera={"center": [-58.0, 10.0], "zoom": 2.6}, entities=[E, ent("Fred Noonan", "Q4808437")])
    st.state("r1937b", active=True, line=chain(F37B))
    for f in ("miami", "sanjuan"):
        st.state(f, active=True)
    st.hide("plane")
    st.put("plane", start=list(MIAMI), at=list(NATAL), move="explore", via=F37B[1:-1])
    conj(st)

    st.step("africa37", "Across the Atlantic to Africa", "June 1937", """From South America the Electra crossed the Atlantic to Africa, where the pair again made numerous stops before they reached the Red Sea. The flight on from the Red Sea to Karachi is listed among Earhart's aviation firsts. Noonan was not shut away at a navigator's station: he spent much of the time in the cockpit beside her, climbing back over the fuel tanks only when he needed room to spread out a chart, and because of the engine noise they spoke mostly in writing. Earhart called the pace of the trip leisurely, and she meant to court publicity along the way for a book about the flight.""",
            date=when(1937, 6, end=(1937, 6)), camera={"center": [10.0, 5.0], "zoom": 1.9},
            entities=[E, ent("Fred Noonan", "Q4808437")])
    st.state("r1937c", active=True, line=chain(F37C))
    st.state("karachi", active=True)
    st.put("plane", start=list(NATAL), at=list(KARACHI), move="explore", via=F37C[1:-1])
    conj(st)

    st.step("asia37", "India, Southeast Asia and Australia to Lae", "June 1937", """From Karachi the flight went on across the Indian subcontinent and Southeast Asia, again with numerous stops. On the leg to Darwin in northern Australia the direction finder failed because of a blown fuse, which was replaced. Earhart and Noonan reached Lae in New Guinea on 29 June 1937. About 22,000 miles were behind them; the remaining 7,000 miles would all be over the Pacific. At Lae a test of the direction finder failed too: Earhart could not find the sharp minimum in the signal that shows which way the transmitter lies.""",
            date=when(1937, 6, end=(1937, 6)), camera={"center": [105.0, 5.0], "zoom": 3.2},
            entities=[E, ent("Fred Noonan", "Q4808437")])
    st.state("r1937d", active=True, line=chain(F37D))
    for f in ("darwin", "lae"):
        st.state(f, active=True)
    st.put("plane", start=list(KARACHI), at=list(LAE), move="explore", via=F37D[1:-1])
    conj(st)

    st.step("takeoff37", "Lae to Howland Island", "2 July 1937", """At 10:00 local time on 2 July the heavily loaded Electra left Lae with about 1,100 gallons of fuel, bound for Howland Island, a flat sliver of land 2,000 metres long and 500 wide, 4,113 kilometres away. The Coast Guard cutter Itasca waited there to give radio help, a homing signal and a column of boiler smoke. Around 3 pm Lae time Earhart reported 10,000 feet, but said thick cloud would take them lower; around 5 pm she gave 7,000 feet and 150 knots. As she neared Howland, Itasca heard her clearly, but she could not hear the ship's voice replies.""",
            date=when(1937, 7, end=(1937, 7)), camera={"center": [168.0, -3.0], "zoom": 3.6}, entities=[E, ent("Fred Noonan", "Q4808437")])
    st.state("r1937e", active=True, line=chain(F37E[:3]))
    st.state("howland", active=True)
    st.put("plane", start=list(LAE), at=list(F37E[2]), move="explore", via=F37E[1:2])
    conj(st)

    st.step("lost37", "Near Howland, contact is lost", "2 July 1937", """In the morning the signals grew strong, but the two sides could not connect. At 6:14 she said she was within 200 miles and asked for a bearing; at 6:45 she gave 100 miles. Between 7:30 and 7:40 the log noted fuel for about half an hour. At 7:58 she said she could not hear Itasca. Her last voice message said they were flying along a line of position on 157 to 337 degrees, which Noonan would have drawn through Howland. Possible causes of failure include the direction finder, a half-hour difference between the two time systems and Earhart's limited training on the set.""",
            date=when(1937, 7, end=(1937, 7)), camera={"center": [-177.4, 1.6], "zoom": 5.0}, entities=[E, ent("Fred Noonan", "Q4808437")])
    st.state("r1937e", line=chain(F37E))
    st.state("area", active=True, state="disrupted")
    st.put("plane", at=list(NEAR), move="explore", via=[(-178.0, 0.6)])
    conj(st)

    st.step("search37", "The search and the end of the record", "July 1937-January 1939", """Itasca began searching north and west of Howland about an hour after the last message. The Navy joined within days, and the official search ended on 19 July 1937. Costing about 4 million dollars, it was the costliest and most intensive search in US history up to that time, and found nothing. Many later reports of calls from her were judged to be hoaxes. Putnam then paid for a private search of nearby islands. The government concluded the plane ran out of fuel and crashed into the ocean. Earhart was declared dead on 5 January 1939.""",
            date=when(1937, 7, end=(1939, 1)), camera={"center": [-177.4, 1.6], "zoom": 5.0}, entities=[E])
    st.state("area", state="disrupted")
    st.hide("plane")

    features = [
        city("boston", BOSTON, "Boston", name="Boston", qid="Q100", kind="port"),
        city("trepassey", TREPASSEY, "Trepassey", name="Trepassey", kind="port"),
        site("burry", BURRY, "Burry Port, Wales", "Burry Port", None),
        city("harbour", HARBOUR, "Harbour Grace", name="Harbour Grace", kind="port"),
        site("culmore", CULMORE, "Culmore, near Derry", "Culmore", None),
        city("honolulu", HONOLULU, "Honolulu", name="Honolulu", qid="Q18094", kind="port"),
        city("oakland", OAKLAND, "Oakland", name="Oakland", qid="Q17042", kind="city"),
        city("mexico", MEXICO, "Mexico City", name="Mexico City", kind="city"),
        city("newark", NEWARK, "Newark", name="Newark", kind="city"),
        city("burbank", BURBANK, "Burbank", name="Burbank", qid="Q39561", kind="city"),
        site("luke", LUKE, "Luke Field, Pearl Harbor", "Luke Field", None),
        city("miami", MIAMI, "Miami", name="Miami", qid="Q8652", kind="city"),
        city("sanjuan", SANJUAN, "San Juan", name="San Juan", kind="port"),
        city("karachi", KARACHI, "Karachi", name="Karachi", qid="Q8660", kind="port"),
        city("darwin", DARWIN, "Darwin", name="Darwin", kind="port"),
        city("lae", LAE, "Lae", name="Lae", kind="port"),
        site("howland", HOWLAND, "Howland Island", "Howland Island", None),
        march("r1928", "Friendship, 1928", chain(F28), route_kind="voyage"),
        march("r1932", "Solo Atlantic flight, 1932", chain(F32), route_kind="voyage"),
        march("r1935", "Honolulu to Oakland, 1935", chain(F35), route_kind="voyage"),
        march("r1935b", "Los Angeles to Newark, 1935", chain(F35B), route_kind="voyage"),
        march("r1937a", "Oakland to Luke Field, March 1937", chain(F37A), route_kind="voyage"),
        march("r1937b", "Miami through South America, 1937", chain(F37B), route_kind="voyage"),
        march("r1937c", "Across Africa to Karachi, 1937", chain(F37C), route_kind="voyage"),
        march("r1937d", "Karachi to Lae, 1937", chain(F37D), route_kind="voyage"),
        march("r1937e", "Lae toward Howland, 2 July 1937", chain(F37E), route_kind="voyage"),
        region("area", "affected", "Search area near Howland (approximate)", AREA, side=S),
    ]
    return st.doc(
        schema=3, slug="amelia-earhart", kind="exploration",
        entity={"name": "Amelia Earhart", "wikidata": "Q3355"},
        title="Amelia Earhart's Great Flights, 1928-1937", date_label="1928-1937", year=1928,
        period={"start": {"year": 1928, "month": 6}, "end": {"year": 1939, "month": 1}},
        camera={"center": [-60.0, 30.0], "zoom": 2.2},
        intro="""Amelia Earhart became one of the best-known aviators of her time through a few long flights. In June 1928 she crossed the Atlantic as a passenger in the seaplane Friendship, the first woman to do so by air. In May 1932 she flew it alone and nonstop from Newfoundland to Northern Ireland, and in 1935 she added a solo flight from Honolulu to Oakland and one from Mexico City to Newark. Her last project was a flight round the world near the equator in a Lockheed Electra with navigator Fred Noonan. After a takeoff crash at Pearl Harbor ended a first attempt in March 1937, they flew east from Miami through South America, Africa, the Indian subcontinent and Southeast Asia to Lae, New Guinea. On 2 July 1937 they vanished over the Pacific while searching for Howland Island.""",
        outcome="Earhart and Noonan were never found; the costliest and most intensive search in US history up to that time ended on 19 July 1937, and she was declared dead in January 1939.",
        uncertainty="The real flight tracks are not given; every line on the map is a reconstruction. Of the June 1937 flight the sources name only Miami, San Juan, the Red Sea, Karachi, Darwin and Lae, and otherwise speak of numerous stops in South America, Africa, the Indian subcontinent and Southeast Asia, so the line's other turning points are unnamed and approximate. The last leg from Lae, the Electra's end point near Howland and the search area are reconstructions; the 157-337 degree line of position is the one she reported, but her position along it is unknown. The sources give no dates for the June 1937 stops beyond the departure from Miami on 1 June and arrival at Lae on 29 June, so those steps are given by month. The Fred Noonan article has the March 1937 flight and the May 1937 restart leave from Burbank; the map follows the Earhart article, which names Oakland. The cause of the March 1937 crash and of the loss over the Pacific is disputed.",
        legend=[{"swatch": "#1d4ed8", "label": "Flight (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Search area (approximate)", "style": "fill"}],
        sources=[{"title": "Amelia Earhart - Wikipedia", "url": "https://en.wikipedia.org/wiki/Amelia_Earhart", "kind": "web"},
                 {"title": "Fred Noonan - Wikipedia", "url": "https://en.wikipedia.org/wiki/Fred_Noonan", "kind": "web"}],
        sides=[{"id": S, "name": "Earhart's flights", "color": "#1d4ed8"}],
        units=[{"id": "plane", "side": S, "kind": "expedition", "label": "Earhart's aircraft"}],
        features=features,
    )
