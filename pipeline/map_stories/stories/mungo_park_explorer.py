"""Mungo Park's two Niger expeditions, 1795-1806 - map story builder (schema 3, exploration).
Sources: Wikipedia, Mungo Park (explorer), read through brief and research.
Anchors: Segou, Bamako, Timbuktu, Djenne, Goree, Bussa, Portsmouth from P625 or the places tool.
Reconstructed (conjectural): Pisania, Kamalia, Sansanding, Silla, Ludamar, Antigua, all route lines, Kaarta extent."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

PORTSMOUTH = (-1.0906, 50.8000)
GAMBIA_MOUTH = (-16.58, 13.45)
PISANIA = (-14.95, 13.55)
KAARTA_C = (-9.4, 15.2)
LUDAMAR = (-8.5, 15.7)
SEGOU = (-6.268, 13.4415)
SILLA = (-4.85, 13.7)
BAMAKO = (-7.985, 12.613)
KAMALIA = (-10.0, 12.3)
SANSANDING = (-6.07, 13.2)
GOREE = (-17.398, 14.666)
DJENNE = (-4.55, 13.9)
TIMBUKTU = (-2.999, 16.773)
BUSSA = (4.475, 10.231)
ANTIGUA = (-61.85, 17.12)
FOULSHIELS = (-2.91, 55.5627)

OUT1 = [PISANIA, (-12.5, 14.0), (-10.5, 14.6), KAARTA_C, LUDAMAR]
ESC1 = [LUDAMAR, (-7.5, 14.6), SEGOU, SILLA]
BACK1 = [SILLA, SEGOU, BAMAKO, KAMALIA, (-12.5, 13.3), PISANIA]
ATL1 = [GAMBIA_MOUTH, (-30.0, 15.5), (-48.0, 17.0), ANTIGUA, (-40.0, 30.0), (-20.0, 42.0), (-8.0, 49.0), PORTSMOUTH]
SEA2 = [PORTSMOUTH, (-9.0, 43.0), (-15.0, 28.0), GOREE]
LAND2 = [GOREE, GAMBIA_MOUTH, PISANIA, (-12.0, 13.5), (-9.5, 12.8), BAMAKO]
RIV2 = [BAMAKO, (-7.0, 13.0), SANSANDING]
DOWN = [SANSANDING, (-5.0, 13.9), (-4.6, 14.4), TIMBUKTU, (-0.04, 16.27), (2.1, 13.5), (4.78, 10.78), BUSSA]

BR = "br"


def build() -> dict:
    st = Story()
    E_PARK = ent("Mungo Park", "Q219086", role="explorer")
    E_BANKS = ent("Joseph Banks", "Q153408", role="backer in the African Association")
    E_KAARTA = ent("Kaarta", "Q924833", role="kingdom crossed in 1796", show=True)

    st.step("sail1", "Out to the Gambia", "May-June 1795", """Park, a young Scottish surgeon, offered his services to the African Association in September 1794 and was chosen with the support of Sir Joseph Banks. The Association wanted a successor to Daniel Houghton, who had set out for the Niger in 1790 and died in the Sahara. On 22 May 1795 Park left Portsmouth on a brig bound for the Gambia to trade for beeswax and ivory, and on 21 June he entered the river, ascending about 300 km to the British trading station of Pisania.""",
            date=when(1795, 5, end=(1795, 6)), camera={"center": [-12.0, 32.0], "zoom": 3.0},
            entities=[E_PARK, E_BANKS, ent("Daniel Houghton", "Q1161172", role="predecessor lost in the Sahara")])
    st.state("portsmouth", active=True)
    st.state("pisania", active=True)
    st.state("route1", active=True, line=chain(sea_chain([PORTSMOUTH, (-9.0, 43.0), (-15.0, 28.0), GAMBIA_MOUTH]), [GAMBIA_MOUTH, PISANIA]))
    st.put("park1", start=list(PORTSMOUTH), at=list(PISANIA), move="sail", via=[(-9.0, 43.0), (-15.0, 28.0), GAMBIA_MOUTH])
    conj(st)

    st.step("depart", "Into the interior", "December 1795", """On 2 December 1795 Park left Pisania with two local guides and struck east into unmapped country. He chose a route across the upper Senegal basin and through the dry land of Kaarta, a Bambara kingdom. The journey was hard from the start. The article does not trace his path village by village, so the line drawn here is only the general direction, from the Gambia toward Kaarta and then the Moorish country of Ludamar on its northern edge.""",
            date=when(1795, 12), camera={"center": [-10.5, 14.5], "zoom": 5.0},
            entities=[E_PARK, E_KAARTA])
    st.state("kaarta", active=True)
    st.state("route1", line=chain(sea_chain([PORTSMOUTH, (-9.0, 43.0), (-15.0, 28.0), GAMBIA_MOUTH]), [GAMBIA_MOUTH, PISANIA], OUT1[:-1]))
    st.put("park1", at=list(KAARTA_C), move="explore", via=OUT1[1:-2])
    conj(st)

    st.step("ludamar", "Captive in Ludamar", "March-July 1796", """At Ludamar Park was imprisoned by a Moorish chief for four months. Local people he met repeatedly took him for a Moor rather than a European. On 1 July 1796 he escaped alone, with only his horse and a pocket compass, and turned east. The placing of Ludamar here is approximate, on the northern fringe of Kaarta; the sources give no precise site for his captivity.""",
            date=when(1796, 3, end=(1796, 7)), camera={"center": [-9.0, 15.0], "zoom": 5.5},
            entities=[E_PARK, ent("Moors", "Q169260", role="captors in Ludamar")])
    st.state("route1", line=chain(sea_chain([PORTSMOUTH, (-9.0, 43.0), (-15.0, 28.0), GAMBIA_MOUTH]), [GAMBIA_MOUTH, PISANIA], OUT1))
    st.state("ludamar", active=True)
    st.put("park1", at=list(LUDAMAR), move="explore")
    conj(st)

    st.step("niger", "The Niger at Segou", "July 1796", """Park reached the long-sought Niger at Segou on 21 July 1796, the first European to do so, and saw that it flowed eastward. He followed it downstream some 130 km to Silla before supplies and strength forced him to turn back. The sighting settled a question that Europeans had argued over since antiquity, though where the river ended remained unknown.""",
            date=when(1796, 7), camera={"center": [-6.5, 13.8], "zoom": 6.0},
            entities=[E_PARK, ent("Ségou", "Q333476", role="where he first saw the Niger")])
    st.state("segou", active=True)
    st.state("silla", active=True)
    st.state("route1", line=chain(sea_chain([PORTSMOUTH, (-9.0, 43.0), (-15.0, 28.0), GAMBIA_MOUTH]), [GAMBIA_MOUTH, PISANIA], OUT1, ESC1))
    st.put("park1", at=list(SILLA), move="explore", via=ESC1[1:-1])
    conj(st)

    st.step("return1", "Back along the river", "July 1796-June 1797", """From 29 July Park went home by a more southerly line, keeping close to the Niger as far as Bamako and so tracing about 500 km of its course. At Kamalia he fell ill and owed his life to a man who sheltered him for seven months. He reached Pisania again on 10 June 1797. The Kamalia point is a reconstruction; Pisania and Kamalia are not found in the place databases.""",
            date=when(1796, 7, end=(1797, 6)), camera={"center": [-9.5, 13.3], "zoom": 5.0},
            entities=[E_PARK, ent("Bamako", "Q3703", role="furthest point upriver on the return")])
    st.state("bamako", active=True)
    st.state("kamalia", active=True)
    st.state("route1", line=chain(sea_chain([PORTSMOUTH, (-9.0, 43.0), (-15.0, 28.0), GAMBIA_MOUTH]), [GAMBIA_MOUTH, PISANIA], OUT1, ESC1, BACK1))
    st.put("park1", at=list(PISANIA), move="explore", via=BACK1[1:-1])
    conj(st)

    st.step("home1", "Home by way of the Americas", "June-December 1797", """Unable to book passage straight to England, Park boarded a slave ship bound for Charleston. Having learned Mandinka on the road, he served as doctor to the captives, many of whom died on the crossing. The ship was forced into Antigua, from which he reached Britain on 22 December 1797. He had been given up for dead. His account, Travels in the Interior Districts of Africa, appeared in 1799 and became a best-seller.""",
            date=when(1797, 6, end=(1797, 12)), camera={"center": [-35.0, 30.0], "zoom": 2.6},
            entities=[E_PARK, ent("Mandinka people", "Q819186", role="language he had learned"),
                      ent("Charleston", "Q47716", role="the ship's intended port")])
    st.state("route1", line=chain(sea_chain([PORTSMOUTH, (-9.0, 43.0), (-15.0, 28.0), GAMBIA_MOUTH]), [GAMBIA_MOUTH, PISANIA], OUT1, ESC1, BACK1, sea_chain(ATL1)))
    st.state("antigua", active=True)
    st.hide("park1")
    st.put("ship1", start=list(GAMBIA_MOUTH), at=list(PORTSMOUTH), move="sail", via=ATL1[1:-1])
    conj(st)

    st.step("between", "Between journeys", "1799-1804", """Park settled at Foulshiels, married Allison Anderson in August 1799, and in 1801 began practising medicine at Peebles. A plan to go to New South Wales came to nothing. In autumn 1803 the government invited him to lead a new expedition to the Niger, but its start was delayed and he spent the wait improving his Arabic. He believed the Niger and the Congo were one river and wrote that his hopes of returning by the Congo were not altogether fanciful.""",
            date=when(1799, 8, end=(1804, 9)), camera={"center": [-3.0, 54.5], "zoom": 5.0},
            entities=[E_PARK, ent("Walter Scott", "Q79025", role="neighbour and friend")])
    st.hide("ship1")
    st.state("foulshiels", active=True)

    st.step("sail2", "A government expedition", "January-April 1805", """On 31 January 1805 Park sailed from Portsmouth as a captain, head of a government expedition. His brother-in-law Alexander Anderson was second-in-command and George Scott was draughtsman, with four or five artificers. At Goree, then in British hands, Lieutenant Martyn, thirty-five soldiers and two seamen joined them. The party then went on to the Gambia. The late start would cost the expedition dearly.""",
            date=when(1805, 1, end=(1805, 4)), camera={"center": [-12.0, 32.0], "zoom": 3.0},
            entities=[E_PARK, ent("Gorée", "Q244347", role="where soldiers joined")])
    st.state("portsmouth", active=True)
    st.state("goree", active=True)
    st.state("route2", active=True, line=chain(sea_chain(SEA2)))
    st.put("party2", start=list(PORTSMOUTH), at=list(GOREE), move="sail", via=SEA2[1:-1])
    conj(st)

    st.step("rains", "Fever in the rains", "May-August 1805", """The party marched inland from the Gambia in the wet season and reached the Niger only in mid-August. By then only eleven Europeans were left alive: the rest had died of fever or dysentery. Park had also sailed late for the season, so the delay in London and Portsmouth now had a heavy price. The route drawn here is only the general line from the Gambia to Bamako, not a traced track, and the interval between the Gambia and the Niger is known only in outline.""",
            date=when(1805, 5, end=(1805, 8)), camera={"center": [-11.0, 13.5], "zoom": 5.0},
            entities=[E_PARK, ent("Bamako", "Q3703", role="reached the Niger nearby")])
    st.state("route2", line=chain(sea_chain(SEA2), LAND2))
    st.put("party2", at=list(BAMAKO), move="explore", via=LAND2[1:-1])
    conj(st)

    st.step("sansanding", "Building the Joliba", "August-November 1805", """From Bamako the party went by canoe to Segou, where the ruler Mansong Diarra gave permission to continue. At Sansanding Park and one soldier able to work joined two canoes into a boat about 12 metres long, which he named His Majesty's schooner Joliba. Alexander Anderson died on 28 October. On 19 November Park set off downstream with Martyn, three European soldiers, a guide, Amadi Fatouma, and three slaves. He gave Isaaco letters for Britain.""",
            date=when(1805, 8, end=(1805, 11)), camera={"center": [-6.5, 13.4], "zoom": 6.0},
            entities=[E_PARK, ent("Ségou", "Q333476", role="seat of Mansong Diarra")])
    st.state("sansanding", active=True)
    st.state("segou", active=True)
    st.state("route2", line=chain(sea_chain(SEA2), LAND2, RIV2))
    st.put("party2", at=list(SANSANDING), move="explore", via=RIV2[1:-1])
    conj(st)

    st.step("down", "Down the unknown river", "November 1805-1806", """Park stayed in midstream and fired on any canoe that came near. This avoided tolls but made enemies, and Muslim traders along the river who saw him as a scout for European commerce sent warnings ahead. The Joliba passed Djenne and Timbuktu and ran some 1,600 km, repelling attacks as she went. The details come from the later report of the guide Amadi Fatouma, and the river line here is reconstructed.""",
            date=when(1805, 11, end=(1806, 1)), camera={"center": [-1.0, 14.0], "zoom": 4.2},
            entities=[E_PARK, ent("Timbuktu", "Q9427", role="passed on the river"),
                      ent("Djenné", "Q213507", role="passed on the river")])
    st.state("timbuktu", active=True)
    st.state("djenne", active=True)
    st.state("route2", line=chain(sea_chain(SEA2), LAND2, RIV2, DOWN[:-1]))
    st.hide("party2")
    st.put("joliba", start=list(SANSANDING), at=[4.78, 10.78], move="sail", via=DOWN[1:-2])
    conj(st)

    st.step("bussa", "The Bussa rapids", "1806", """At Yauri Amadi Fatouma went ashore and was put in irons by a local king after a dispute over gifts. Below Yauri, at the narrows near Bussa, the Joliba stuck fast on a rock while hostile people attacked from the bank. Park, Martyn and the two remaining soldiers jumped into the river and drowned. A slave survived and gave the account. The year 1806 is all the sources fix; Park's journal was never recovered.""",
            date=when(1806), camera={"center": [4.5, 10.5], "zoom": 6.0},
            entities=[E_PARK, ent("Hausa Kingdoms", "Q1591030", role="lands of the lower river")])
    st.state("bussa", active=True, state="destroyed")
    st.state("route2", line=chain(sea_chain(SEA2), LAND2, RIV2, DOWN))
    st.put("joliba", at=list(BUSSA), move="sail", state="sunk")
    st.note(BUSSA, "Park drowned, 1806", "death")

    st.step("after", "The mystery stays open", "1806", """Isaaco was later sent to Sansanding, where Amadi Fatouma told his story; Clapperton and Richard Lander later confirmed its substance. Park's widow received the agreed 4,000 pounds. Many in Britain came to think the Niger joined the Congo, and the true course was shown only in 1830, when the Lander brothers followed it from source to ocean. Park's work fed European interest in Africa through the nineteenth century.""",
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
        city("sansanding", SANSANDING, "Sansanding", name="Sansanding", kind="town", conjectural=True),
        city("djenne", DJENNE, "Djenne", name="Djenné", qid="Q213507", kind="city"),
        city("timbuktu", TIMBUKTU, "Timbuktu", name="Timbuktu", qid="Q9427", kind="city"),
        city("bussa", BUSSA, "Bussa rapids", name="Bussa", kind="site"),
        region("kaarta", "extent", "Kaarta (approximate)", hull((-11.0, 14.6), (-8.0, 14.6), (-8.0, 15.9), (-11.0, 15.9), km=20), side=BR),
        march("route1", "First journey, 1795-97", sea_chain([PORTSMOUTH, GAMBIA_MOUTH]), route_kind="voyage"),
        march("route2", "Second expedition, 1805-06", sea_chain(SEA2), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="mungo-park-explorer", kind="exploration",
        entity={"name": "Mungo Park", "wikidata": "Q219086"},
        title="Mungo Park on the Niger, 1795-1806", date_label="1795-1806", year=1795,
        period={"start": {"year": 1795, "month": 5}, "end": {"year": 1806}},
        camera={"center": [-8.0, 15.0], "zoom": 4.2},
        intro="""In 1795 a young Scottish surgeon, Mungo Park, sailed for the Gambia on behalf of the African Association, which wanted to know where the Niger flowed. He crossed Kaarta, survived captivity among the Moors of Ludamar, and became the first European to see the Niger at Segou, flowing east. After a harrowing return he reached home in 1797 and wrote a best-selling book. In 1805 he came back with a government expedition. Fever killed most of his party before they reached the river. Park and the few survivors set off downstream in a canoe-schooner, the Joliba, and were lost at the Bussa rapids in 1806.""",
        outcome="Park proved the Niger flowed east, but the question of its mouth stayed open until the Lander brothers settled it in 1830.",
        uncertainty="All route lines are reconstructions: the sources give start, end and a few waypoints. Pisania, Kamalia, Sansanding, Silla and Ludamar are not in the place data and are placed approximately, as is Antigua. The Kaarta area is a rough box. The downriver leg and the death at Bussa rest on the later report of Amadi Fatouma, and the sources give only the year 1806 for Park's death.",
        legend=[{"swatch": "#1d4ed8", "label": "Route (reconstructed)", "style": "line"}],
        sources=[{"title": "Mungo Park (explorer) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mungo_Park_(explorer)", "kind": "web"}],
        sides=[{"id": BR, "name": "Park's expeditions", "color": "#1d4ed8"}],
        units=[{"id": "park1", "side": BR, "kind": "expedition", "label": "Park, first journey"},
               {"id": "ship1", "side": BR, "kind": "ship", "label": "Slave ship to Antigua"},
               {"id": "party2", "side": BR, "kind": "expedition", "label": "Second expedition"},
               {"id": "joliba", "side": BR, "kind": "ship", "label": "The Joliba"}],
        features=features,
    )
