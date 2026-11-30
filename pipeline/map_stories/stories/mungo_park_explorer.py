"""Mungo Park's two Niger expeditions, 1795-1806 - map story builder (schema 3, exploration).
Sources: Wikipedia, Mungo Park (explorer), read through brief and research.
Anchors: Segou, Bamako, Timbuktu, Djenne, Goree, Bussa, Portsmouth from P625 or the places tool.
Sansanding, Yauri and the Niger waypoints from the places tool (OSM).
Reconstructed (conjectural): Pisania, Kamalia, Silla, Ludamar, Antigua, all route lines, Kaarta extent."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

PORTSMOUTH = (-1.0906, 50.8000)
GAMBIA_MOUTH = (-16.58, 13.45)
PISANIA = (-14.95, 13.55)
KAARTA_C = (-9.4, 15.2)
LUDAMAR = (-8.5, 15.7)
SEGOU = (-6.268, 13.4415)
SILLA = (-5.40, 13.95)  # conjectural: on the river some 130 km below Segou
BAMAKO = (-7.985, 12.613)
KAMALIA = (-10.0, 12.3)
SANSANDING = (-6.005, 13.724)  # OSM place=town, a little below Segou
GOREE = (-17.398, 14.666)
DJENNE = (-4.55, 13.9)
TIMBUKTU = (-2.999, 16.773)
YAURI = (4.743, 10.833)
BUSSA = (4.475, 10.231)
ANTIGUA = (-61.85, 17.12)
FOULSHIELS = (-2.91, 55.5627)
UK_APPROACH = (-6.6, 49.95)  # landing port in Britain not given

# Niger river waypoints (OSM towns on the river): Koulikoro, Nyamina, Markala
KOULIKORO, NYAMINA, MARKALA = (-7.556, 12.865), (-6.982, 13.319), (-6.069, 13.686)
# Portsmouth round the Isle of Wight, Ushant, Cape Finisterre, the Canaries, Cap Blanc and Cap Vert
SEA_OUT = [PORTSMOUTH, (-1.05, 50.72), (-1.5, 50.45), (-6.0, 49.3), (-10.0, 43.5), (-15.0, 28.0), (-18.0, 21.0), (-17.65, 14.62)]
SEA1 = SEA_OUT + [(-16.9, 13.5), GAMBIA_MOUTH]
OUT1 = [PISANIA, (-12.5, 14.0), (-10.5, 14.6), KAARTA_C, LUDAMAR]
ESC1 = [LUDAMAR, (-7.5, 14.6), SEGOU, MARKALA, SANSANDING, SILLA]
BACK1 = [SILLA, SANSANDING, MARKALA, SEGOU, NYAMINA, KOULIKORO, BAMAKO, KAMALIA, (-12.5, 13.3), PISANIA]
ATL1 = [GAMBIA_MOUTH, (-16.9, 13.5), (-30.0, 15.5), (-48.0, 17.0), ANTIGUA, (-40.0, 30.0), (-20.0, 42.0), UK_APPROACH]
SEA2 = SEA_OUT + [(-17.40, 14.62), GOREE]
LAND2 = [GOREE, (-17.40, 14.62), (-16.9, 13.5), GAMBIA_MOUTH, PISANIA, (-12.0, 13.5), (-9.5, 12.8), BAMAKO]
RIV2 = [BAMAKO, KOULIKORO, NYAMINA, SEGOU, MARKALA, SANSANDING]
# downriver via Diafarabe, Lake Debo, Niafunke, Dire, Kabara, Bourem, Gao, Ansongo, Tillaberi, Niamey, Say, Gaya
DOWN = [SANSANDING, SILLA, (-5.018, 14.139), (-4.191, 15.336), (-3.99, 15.931), (-3.397, 16.268), (-2.985, 16.707),
        (-0.347, 16.958), (-0.041, 16.279), (0.507, 15.664), (1.455, 14.209), (2.11, 13.525), (2.363, 13.102),
        (3.46, 11.885), YAURI, BUSSA]

BR = "br"


def build() -> dict:
    st = Story()
    E_PARK = ent("Mungo Park", "Q219086", role="explorer")
    E_BANKS = ent("Joseph Banks", "Q153408", role="backer in the African Association")
    E_KAARTA = ent("Kaarta", "Q924833", role="Bambara kingdom on his route", show=True)

    st.step("sail1", "Out to the Gambia", "May-June 1795", """Park, a young Scottish surgeon, offered his services to the African Association in September 1794 and was chosen with the support of Sir Joseph Banks. The Association wanted a successor to Daniel Houghton, who had been sent in 1790 to find the course of the Niger and had died on the journey. On 22 May 1795 Park left Portsmouth on a brig bound for the Gambia to trade for beeswax and ivory, and on 21 June he entered the river, ascending about 300 km to the British trading station of Pisania.""",
            date=when(1795, 5, end=(1795, 6)), camera={"center": [-12.0, 32.0], "zoom": 3.0},
            entities=[E_PARK, E_BANKS, ent("Daniel Houghton", "Q1161172", role="predecessor who died on the journey")])
    st.state("portsmouth", active=True)
    st.state("pisania", active=True)
    st.state("route1", active=True, line=chain(sea_chain(SEA1), [GAMBIA_MOUTH, PISANIA]))
    st.put("park1", start=list(PORTSMOUTH), at=list(PISANIA), move="sail", via=SEA1[1:])
    conj(st)

    st.step("depart", "Into the interior", "December 1795", """On 2 December 1795 Park left Pisania with two local guides and set out for the unknown interior. He chose a route across the upper Senegal basin and through the semi-desert country of Kaarta, a Bambara kingdom. The journey was full of difficulties.""",
            date=when(1795, 12), camera={"center": [-10.5, 14.5], "zoom": 5.0},
            entities=[E_PARK, E_KAARTA])
    st.state("kaarta", active=True)
    st.state("route1", line=chain(sea_chain(SEA1), [GAMBIA_MOUTH, PISANIA], OUT1[:-1]))
    st.put("park1", at=list(KAARTA_C), move="explore", via=OUT1[1:-2])
    conj(st)

    st.step("ludamar", "Captive in Ludamar", "1796, to 1 July", """At Ludamar Park was imprisoned by a Moorish chief for four months. On 1 July 1796 he escaped alone, with nothing but his horse and a pocket compass, and turned east.""",
            date=when(1796, end=(1796, 7)), camera={"center": [-9.0, 15.0], "zoom": 5.5},
            entities=[E_PARK, ent("Moors", "Q169260", role="captors in Ludamar")])
    st.state("route1", line=chain(sea_chain(SEA1), [GAMBIA_MOUTH, PISANIA], OUT1))
    st.state("ludamar", active=True)
    st.put("park1", at=list(LUDAMAR), move="explore")
    conj(st)

    st.step("niger", "The Niger at Segou", "July 1796", """Park reached the long-sought Niger at Segou on 21 July 1796, the first European to do so, and saw that it flowed eastward. He followed it downstream some 130 km to Silla, where, lacking the resources to go further, he had to turn back. Along the river many local people took him for a Moor rather than a European. The river's course, presumably known to those who lived on it, had been a mystery to outsiders since classical writers such as Pliny linked it to the Nile, and where it ended remained unknown.""",
            date=when(1796, 7), camera={"center": [-6.5, 13.8], "zoom": 6.0},
            entities=[E_PARK, ent("Ségou", "Q333476", role="where he first saw the Niger")])
    st.state("segou", active=True)
    st.state("silla", active=True)
    st.state("route1", line=chain(sea_chain(SEA1), [GAMBIA_MOUTH, PISANIA], OUT1, ESC1))
    st.put("park1", at=list(SILLA), move="explore", via=ESC1[1:-1])
    conj(st)

    st.step("return1", "Back along the river", "July 1796-June 1797", """From 29 July Park went home by a more southerly line, keeping close to the Niger as far as Bamako and so tracing about 500 km of its course. At Kamalia he fell ill and owed his life to a man who sheltered him for seven months. He reached Pisania again on 10 June 1797.""",
            date=when(1796, 7, end=(1797, 6)), camera={"center": [-9.5, 13.3], "zoom": 5.0},
            entities=[E_PARK, ent("Bamako", "Q3703", role="furthest point upriver on the return")])
    st.state("bamako", active=True)
    st.state("kamalia", active=True)
    st.state("route1", line=chain(sea_chain(SEA1), [GAMBIA_MOUTH, PISANIA], OUT1, ESC1, BACK1))
    st.put("park1", at=list(PISANIA), move="explore", via=BACK1[1:-1])
    conj(st)

    st.step("home1", "Home by way of the Americas", "June-December 1797", """Unable to book passage straight to England, Park boarded a slave ship bound for Charleston. Having learned Mandinka on the road, he served as doctor to the captives, many of whom died on the crossing. The ship was forced into Antigua, from which he reached Britain on 22 December 1797. He had been given up for dead. His account, Travels in the Interior Districts of Africa, appeared in 1799 and became a best-seller.""",
            date=when(1797, 6, end=(1797, 12)), camera={"center": [-35.0, 30.0], "zoom": 2.6},
            entities=[E_PARK, ent("Mandinka people", "Q819186", role="language he had learned"),
                      ent("Charleston", "Q47716", role="the ship's intended port")])
    st.state("route1", line=chain(sea_chain(SEA1), [GAMBIA_MOUTH, PISANIA], OUT1, ESC1, BACK1, sea_chain(ATL1)))
    st.state("antigua", active=True)
    st.hide("park1")
    st.put("ship1", start=list(GAMBIA_MOUTH), at=list(UK_APPROACH), move="sail", via=ATL1[1:-1])
    conj(st)

    st.step("between", "Between journeys", "1799-1804", """Park settled at Foulshiels, married Allison Anderson in August 1799, and in 1801 began practising medicine at Peebles. A plan to go to New South Wales came to nothing. In autumn 1803 the government invited him to lead a new expedition to the Niger, but its start was delayed, and he spent part of the wait perfecting his Arabic. He believed the Niger and the Congo were one river and wrote that his hopes of returning by the Congo were not altogether fanciful.""",
            date=when(1799, 8, end=(1804, 9)), camera={"center": [-3.0, 54.5], "zoom": 5.0},
            entities=[E_PARK, ent("Walter Scott", "Q79025", role="neighbour and friend")])
    st.hide("ship1")
    st.state("foulshiels", active=True)

    st.step("sail2", "A government expedition", "January 1805", """On 31 January 1805 Park sailed from Portsmouth as a captain, head of a government expedition. His brother-in-law Alexander Anderson was second-in-command and George Scott was draughtsman, with four or five artificers. At Goree, then in British hands, Lieutenant Martyn, thirty-five soldiers and two seamen joined them. The party then went on to the Gambia. The late start would cost the expedition dearly.""",
            date=when(1805, 1), camera={"center": [-12.0, 32.0], "zoom": 3.0},
            entities=[E_PARK, ent("Gorée", "Q244347", role="where soldiers joined")])
    st.state("portsmouth", active=True)
    st.state("goree", active=True)
    st.state("route2", active=True, line=chain(sea_chain(SEA2)))
    st.put("party2", start=list(PORTSMOUTH), at=list(GOREE), move="sail", via=SEA2[1:-1])
    conj(st)

    st.step("rains", "Fever in the rains", "1805, to mid-August", """After a late start, the party marched inland from the Gambia into the rainy season and reached the Niger only in mid-August. By then only eleven Europeans were left alive: the rest had died of fever or dysentery.""",
            date=when(1805, 2, end=(1805, 8)), camera={"center": [-11.0, 13.5], "zoom": 5.0},
            entities=[E_PARK, ent("Bamako", "Q3703", role="reached the Niger nearby")])
    st.state("route2", line=chain(sea_chain(SEA2), LAND2))
    st.put("party2", at=list(BAMAKO), move="explore", via=LAND2[1:-1])
    conj(st)

    st.step("sansanding", "Building the Joliba", "August-November 1805", """From Bamako the party went by canoe to Segou, and the local ruler, Mansong Diarra, gave permission to go on. At Sansanding, a little below Segou, Park and the one soldier still able to work joined two canoes into a boat about 12 metres long, which he named His Majesty's schooner Joliba, after the local name for the Niger. Alexander Anderson died there on 28 October. On 19 November Park set off downstream with Martyn, three European soldiers, the guide Amadi Fatouma and three slaves. He gave Isaaco, the Mandingo guide who had come with him so far, letters to carry back to the Gambia for Britain.""",
            date=when(1805, 8, end=(1805, 11)), camera={"center": [-6.5, 13.4], "zoom": 6.0},
            entities=[E_PARK, ent("Ségou", "Q333476", role="reached by canoe from Bamako")])
    st.state("sansanding", active=True)
    st.state("segou", active=True)
    st.state("route2", line=chain(sea_chain(SEA2), LAND2, RIV2))
    st.put("party2", at=list(SANSANDING), move="explore", via=RIV2[1:-1])
    conj(st)

    st.step("down", "Down the unknown river", "November 1805-1806", """Muslim traders along the river, who took Park for a scout of European trade routes and a threat to their trade, had lobbied Mansong Diarra to have him killed and, when he did not, lobbied peoples further downriver. Park kept to the middle of the river and attacked anyone who came near. He also avoided paying tolls, and angry local rulers sent messengers ahead to warn the next people downriver. The Joliba passed Djenne and Timbuktu and ran some 1,600 km to Yauri, repelling attacks as she went. The account of the voyage comes from the later report of the guide Amadi Fatouma.""",
            date=when(1805, 11, end=(1806, 1)), camera={"center": [-1.0, 14.0], "zoom": 4.2},
            entities=[E_PARK, ent("Timbuktu", "Q9427", role="passed on the river"),
                      ent("Djenné", "Q213507", role="passed on the river")])
    st.state("timbuktu", active=True)
    st.state("djenne", active=True)
    st.state("route2", line=chain(sea_chain(SEA2), LAND2, RIV2, DOWN[:-1]))
    st.hide("party2")
    st.put("joliba", start=list(SANSANDING), at=list(YAURI), move="sail", via=DOWN[1:-2])
    conj(st)

    st.step("bussa", "The Bussa rapids", "1806", """At Yauri Amadi Fatouma went ashore and was put in irons by a local king after a dispute over gifts. Below Yauri, at the narrows near Bussa, the Joliba stuck fast on a rock while hostile people attacked from the bank. Park, Martyn and the two remaining soldiers jumped into the river and drowned. One of the slaves was the sole survivor; Amadi, released after three months in irons, had the story of the final scene from him. Park died in 1806, and his journal was never recovered.""",
            date=when(1806), camera={"center": [4.5, 10.5], "zoom": 6.0},
            entities=[E_PARK, ent("Hausa Kingdoms", "Q1591030", role="lands of the lower river")])
    st.state("bussa", active=True)
    st.state("route2", line=chain(sea_chain(SEA2), LAND2, RIV2, DOWN))
    st.put("joliba", at=list(BUSSA), move="sail", state="sunk")
    st.note(BUSSA, "Park drowned, 1806", "death")

    st.step("after", "The mystery stays open", "After 1806", """The British government later engaged Isaaco to go to the Niger and learn Park's fate. At Sansanding he found Amadi Fatouma, whose story Hugh Clapperton and Richard Lander later confirmed in substance. Park's widow received the 4,000 pounds agreed with the African Association. Park's theory that the Niger and the Congo were one river became the general opinion, and the river's course was shown only in 1830, when the Lander brothers followed it down to the sea. After Park's death European public and political interest in Africa grew.""",
            date=when(1806), camera={"center": [-3.0, 12.5], "zoom": 3.6},
            entities=[E_PARK, ent("Richard Lemon Lander", "Q1359583", role="solved the course in 1830"),
                      ent("Hugh Clapperton", "Q453644", role="confirmed the account")])

    features = [
        city("portsmouth", PORTSMOUTH, "Portsmouth", name="Portsmouth", qid="Q72259", kind="port"),
        city("pisania", PISANIA, "Pisania", name="Pisania", kind="town", conjectural=True),
        city("ludamar", LUDAMAR, "Ludamar", name="Ludamar", kind="site", conjectural=True),
        city("segou", SEGOU, "Segou", name="Ségou", qid="Q333476", kind="city"),
        city("silla", SILLA, "Silla", name="Silla", kind="town", conjectural=True),
        city("bamako", BAMAKO, "Bamako", name="Bamako", qid="Q3703", kind="city"),
        city("kamalia", KAMALIA, "Kamalia", name="Kamalia", kind="town", conjectural=True),
        city("antigua", ANTIGUA, "Antigua", name="Antigua", kind="port", conjectural=True),
        city("foulshiels", FOULSHIELS, "Foulshiels", name="Foulshiels", kind="village"),
        city("goree", GOREE, "Goree", name="Gorée", qid="Q244347", kind="port"),
        city("sansanding", SANSANDING, "Sansanding", name="Sansanding", kind="town"),
        city("djenne", DJENNE, "Djenne", name="Djenné", qid="Q213507", kind="city"),
        city("timbuktu", TIMBUKTU, "Timbuktu", name="Timbuktu", qid="Q9427", kind="city"),
        city("bussa", BUSSA, "Bussa rapids", name="Bussa", kind="site"),
        region("kaarta", "extent", "Kaarta (approximate)", hull((-11.0, 14.6), (-8.0, 14.6), (-8.0, 15.9), (-11.0, 15.9), km=20), side=BR),
        march("route1", "First journey, 1795-97", sea_chain(SEA1), route_kind="voyage"),
        march("route2", "Second expedition, 1805-06", sea_chain(SEA2), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="mungo-park-explorer", kind="exploration",
        entity={"name": "Mungo Park", "wikidata": "Q219086"},
        title="Mungo Park on the Niger, 1795-1806", date_label="1795-1806", year=1795,
        period={"start": {"year": 1795, "month": 5}, "end": {"year": 1806}},
        camera={"center": [-8.0, 15.0], "zoom": 4.2},
        intro="""In 1795 a young Scottish surgeon, Mungo Park, sailed for the Gambia on behalf of the African Association, which wanted to know where the Niger flowed. He crossed Kaarta, survived four months' captivity under a Moorish chief at Ludamar, and became the first European to see the Niger at Segou, flowing east. After a harrowing return he reached home in 1797 and wrote a best-selling book. In 1805 he came back with a government expedition. Fever and dysentery killed most of his party before they reached the river. Park and the few survivors set off downstream in a canoe-schooner, the Joliba, and were lost at the Bussa rapids in 1806.""",
        outcome="Park proved the Niger flowed east, but the question of its mouth stayed open until the Lander brothers settled it in 1830.",
        uncertainty="The exact routes are not recorded; only their starts, ends and a few waypoints are known. The sites of Pisania, Kamalia, Silla and Ludamar, and of the port in Antigua, are approximate, and the extent of Kaarta is a rough outline. Park's port of arrival in Britain in December 1797 is not given. His arrival at the Niger at Segou is dated 21 July 1796, after his escape on 1 July; other accounts give June 1796, or 1797 for his passage through Segou, and one calls him the first European to see the river's middle course since antiquity, perhaps ever. Houghton is said to have died in the Sahara, or in the Kingdom of Diarra, where he was either murdered by Moors or left to die of starvation and thirst. Isaaco is said to have found Amadi Fatouma at Sansanding, but in the account of the recovery of Park's sword belt the two meet at Segou. The downriver voyage and the death at Bussa rest on Amadi Fatouma's later report, and only the year of Park's death, 1806, is known. The Lander brothers are said to have followed the Niger from source to ocean, or, more narrowly, its lower course from Bussa to the sea.",
        legend=[{"swatch": "#1d4ed8", "label": "Route (reconstructed)", "style": "line"}],
        sources=[{"title": "Mungo Park (explorer) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mungo_Park_(explorer)", "kind": "web"},
                 {"title": "Niger River - Wikipedia", "url": "https://en.wikipedia.org/wiki/Niger_River", "kind": "web"},
                 {"title": "Daniel Houghton - Wikipedia", "url": "https://en.wikipedia.org/wiki/Daniel_Houghton", "kind": "web"},
                 {"title": "Richard Lander - Wikipedia", "url": "https://en.wikipedia.org/wiki/Richard_Lander", "kind": "web"},
                 {"title": "Ségou - Wikipedia", "url": "https://en.wikipedia.org/wiki/S%C3%A9gou", "kind": "web"}],
        sides=[{"id": BR, "name": "Park's expeditions", "color": "#1d4ed8"}],
        units=[{"id": "park1", "side": BR, "kind": "expedition", "label": "Park, first journey"},
               {"id": "ship1", "side": BR, "kind": "ship", "label": "Park's passage home"},
               {"id": "party2", "side": BR, "kind": "expedition", "label": "Second expedition"},
               {"id": "joliba", "side": BR, "kind": "ship", "label": "The Joliba"}],
        features=features,
    )
