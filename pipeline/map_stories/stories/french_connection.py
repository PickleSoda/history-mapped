"""The French Connection, 1937-1982 — map story builder (schema 3, trade_route).
Sources: the Wikipedia article "French Connection" (history sections), read through `brief` and `research`.
Anchors: Marseille, Beirut, Palermo, Paris, New York, Miami, Atlanta from their P625 (brief); Istanbul,
Afyonkarahisar, Ajaccio, Saigon are approximate city points. Reconstructed: every sea lane and the Turkish
poppy area; the sources name ports, not courses."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

MARSEILLE = (5.376, 43.297)
BEIRUT = (35.513, 33.887)
ISTANBUL = (28.98, 41.01)
AFYON = (30.54, 38.76)
AJACCIO = (8.74, 41.92)
PALERMO = (13.361, 38.116)
PARIS = (2.352, 48.857)
NYC = (-74.006, 40.713)
MIAMI = (-80.194, 25.774)
ATLANTA = (-84.39, 33.754)
SAIGON = (106.70, 10.78)

TURKEY_LEG = [ISTANBUL, (26.4, 40.05), (25.0, 37.2), (23.0, 36.2), (17.0, 37.5), (12.0, 37.0), (9.5, 38.0), (7.5, 40.5), (5.8, 42.4), MARSEILLE]
BEIRUT_LEG = [BEIRUT, (33.0, 34.3), (27.0, 34.0), (22.0, 34.2), (17.0, 36.0), (12.0, 37.0), (9.5, 38.0), (7.5, 40.5), (5.8, 42.4), MARSEILLE]
ATL_LEG = [MARSEILLE, (5.0, 38.5), (0.0, 37.0), (-5.6, 36.0), (-9.0, 37.0), (-30.0, 40.0), (-60.0, 40.5), (-68.0, 39.8), (-73.5, 40.3), NYC]
MIAMI_LEG = [MARSEILLE, (5.0, 38.5), (0.0, 37.0), (-5.6, 36.0), (-9.0, 37.0), (-40.0, 30.0), (-70.0, 28.0), (-79.0, 27.5), (-79.9, 25.8)]
FR = ("France", "Q142")
US = ("United States", "Q30")
TR = ("Turkey", "Q43")
MARS = ("Marseille", "Q23482")
NY = ("New York City", "Q60")


def build() -> dict:
    st = Story()

    st.step("labs", "Heroin labs found at Marseille", "1937", """In 1937 French police found illegal heroin laboratories near Marseille. They were run by the Corsican gang leader Paul Carbone, and the discovery named the city as a refining centre. Corsican underworld figures had already made and sold heroin for years, chiefly for the United States. Marseille suited the trade: it was one of the busiest ports of the western Mediterranean, ships came in from poppy-growing lands, and its heroin was reckoned to be of high quality. The network later took the name the French Connection.""",
            date=when(1937), camera={"center": [6.5, 42.5], "zoom": 5.2},
            entities=[ent(*FR, role="home of the laboratories", show=False), ent(*MARS, role="refining port"),
                      ent("Paul Carbone", "Q457565", role="Corsican gang leader"), ent("Corsica", "Q14112", role="home of the gangs")])
    for f in ("marseille", "ajaccio"):
        st.state(f, active=True)
    st.state("labs", active=True)

    st.step("guerini", "Carbone's death and the Guérini clan", "December 1943", """Paul Carbone died on 16 December 1943. His partner François Spirito is named beside him as a head of the operation. The Guérini clan then became the ruling dynasty of the Corsican Unione Corse and organised the smuggling of opium from Turkey and other Middle Eastern countries. After the Second World War the Corsican gang was protected by the CIA and the French SDECE, in return for helping keep French Communists from taking the Old Port of Marseille.""",
            date=when(1943, 12, end=(1947, 1)), camera={"center": [6.5, 42.5], "zoom": 5.2},
            entities=[ent(*FR, show=False), ent(*MARS, role="Old Port, contested"), ent("Paul Carbone", "Q457565", role="died 1943"),
                      ent("François Spirito", "Q1451196", role="associate of Carbone"), ent("Central Intelligence Agency", "Q37230", role="protected the gang after the war")])
    st.state("marseille", active=True)

    st.step("supply", "Opium from Turkey and the Near East", "Late 1940s", """Raw material for American heroin came from Indochina, then Turkey. Turkish farmers held licences to grow poppies for legal drug firms, but many sold their surplus to the underworld. Morphine base was carried to Marseille from the Near East and the Far East, by ships calling at the port, and refined in the Corsican laboratories. The courses drawn here, from Istanbul and Beirut, are reconstructions: the sources name the ports and not the sea lanes. The poppy area is shown only roughly.""",
            date=when(1945, end=(1950,)),
            camera={"center": [20.0, 38.0], "zoom": 3.9},
            entities=[ent(*TR, role="source of the opium", show=True), ent("Beirut", "Q3820", role="morphine base port"), ent(*MARS, role="refining port"),
                      ent("Near East", "Q48214", role="supply region")])
    for f in ("istanbul", "beirut", "saigon"):
        st.state(f, active=True)
    st.state("poppy", active=True, area=hull(AFYON, (35.0, 39.0), (29.5, 37.8), (30.5, 40.0), km=60))
    st.state("r-turkey", active=True, line=sea_chain(TURKEY_LEG))
    st.state("r-beirut", active=True, line=sea_chain(BEIRUT_LEG))
    st.put("base", start=list(AFYON), at=list(ISTANBUL), move="trade", via=[(30.0, 39.8)])
    conj(st)
    st.note(SAIGON, "Indochina: the earlier source", "label")

    st.step("seizures", "Seizures reach New York", "February 1947 - January 1949", """The first notable post-war seizure came in New York on 5 February 1947: seven pounds of heroin, taken from a Corsican sailor leaving a ship from France. On 17 March 1947 officers found 28 pounds on the French liner St. Tropez, and on 7 January 1949 more than 50 pounds of opium and heroin on the French ship Batista. The finds showed the French underworld growing in skill and volume, and they fixed the Marseille to New York crossing as the trade's main artery.""",
            date=when(1947, 2, end=(1949, 1)), camera={"center": [-35.0, 40.0], "zoom": 2.6},
            entities=[ent(*NY, role="port of arrival", show=False), ent(*US, role="destination", show=True), ent(*FR, show=False)])
    st.state("newyork", active=True)
    st.state("r-atl", active=True, line=sea_chain(ATL_LEG))
    st.hide("base")
    st.put("liner", start=list(MARSEILLE), at=list(NYC), move="sail", via=ATL_LEG[1:-1])
    conj(st)

    st.step("palermo", "Mafia meeting in Palermo", "October 1957", """In October 1957 members of the Sicilian Mafia and the American Mafia met at the Grand Hotel et des Palmes in Palermo to talk over the international heroin trade, the French Connection among it. The meeting links the Corsican supply chain to American crime families, who handled the drug on the New York side. What was agreed there is not recorded in the sources used here, so the story shows the meeting only as a place and a date.""",
            date=when(1957, 10), camera={"center": [6.0, 40.0], "zoom": 4.2},
            entities=[ent("Sicilian Mafia", "Q1458155", role="met American Mafia members"), ent("Palermo", "Q2656", role="meeting place")])
    st.state("palermo", active=True)
    st.hide("liner")

    st.step("rosal", "A Guatemalan ambassador carries the base", "June 1960", """In June 1960 an informant told an American drug agent in Lebanon that Mauricio Rosal, Guatemala's ambassador to Belgium, the Netherlands and Luxembourg, was smuggling morphine base from Beirut to Marseille. Rosal used diplomatic cover to bring in about 440 pounds in one year. Agents had been seizing about 200 pounds in a typical year, while Corsican traffickers were moving that much every other week. The Federal Bureau of Narcotics estimated that 2,600 to 5,000 pounds a year entered the United States from France.""",
            date=when(1960, 6), camera={"center": [20.0, 38.5], "zoom": 3.9},
            entities=[ent("Lebanon", "Q822", role="transit country", show=True), ent("Guatemala", "Q774", role="the ambassador's country"), ent("Beirut", "Q3820", role="departure of the base")])
    st.put("base", start=list(BEIRUT), at=list(MARSEILLE), move="trade", via=BEIRUT_LEG[1:-1])
    conj(st)

    st.step("jehan", "The 1962 deal and its unarrested kingpin", "1962", """In 1962 a deal of 64 pounds of pure heroin went wrong in New York. The former New York detective Sonny Grosso names the Corsican Jean Jehan as the kingpin of the ring through the 1950s and into the 1960s, and as the man behind that deal. Jehan was never arrested, and warrants against him stayed open. William Friedkin, who directed the 1971 film, was told Jehan had been in the French Resistance and later died at home in Corsica. These claims come from Grosso and Friedkin alone.""",
            date=when(1962), camera={"center": [-30.0, 42.0], "zoom": 2.6},
            entities=[ent(*NY, role="where the deal went wrong"), ent("Corsica", "Q14112", role="Jehan's home")])
    st.hide("base")
    st.put("liner", start=list(MARSEILLE), at=list(NYC), move="sail", via=ATL_LEG[1:-1])
    conj(st)

    st.step("ssfrance", "A car on the liner France", "26 April 1968", """On 26 April 1968 customs agents in New York made a record seizure of 246 pounds of heroin, packed inside a Citroën DS that had crossed on the ocean liner SS France. The arrested smuggler Jacques Bousquet said the car had carried 1,606 pounds in all over many Atlantic crossings. The same year American officials negotiated with Turkey, and Ankara agreed to limit opium production beginning with the 1968 crop. The pressure now fell on the supply end.""",
            date=when(1968, 4), camera={"center": [-30.0, 42.0], "zoom": 2.6},
            entities=[ent(*NY, role="seizure", show=False), ent(*TR, role="agreed to limit opium", show=True), ent(*US, show=True)])
    st.put("liner", start=list(MARSEILLE), at=list(NYC), move="sail", via=ATL_LEG[1:-1])
    conj(st)

    st.step("gangwar", "A gang war in Marseille", "1969", """At the end of the 1960s Antoine Guérini killed Robert Blemant, and a gang war broke out in Marseille over casino revenue. Marcel Francisci, Blemant's associate, carried the war on over the next years. The Guérini clan was in the end wiped out in the fighting inside the French underworld. By 1969 French traffickers were supplying the United States with 80 percent of its heroin, so the feud broke out when the trade was at its height.""",
            date=when(1969), camera={"center": [6.5, 42.5], "zoom": 5.2},
            entities=[ent(*MARS, role="scene of the gang war", show=False), ent("Marcel Francisci", "Q457554", role="carried on the war"), ent(*FR, show=True)])
    st.hide("liner")
    st.state("war", active=True, state="contested", area=hull(MARSEILLE, (5.9, 43.1), (5.0, 43.5), km=30))

    st.step("ban", "Turkey bans the poppy", "29 June 1971", """After five years of concessions and international cooperation, the Turkish government agreed in 1971 to a complete ban on growing poppies for opium, effective 29 June 1971. This cut off the nearest source of supply to the Corsican laboratories. The ban followed the partial limits begun with the 1968 crop. Meanwhile the Bureau of Narcotics accused Marcel Francisci in 1971 of trafficking heroin between Marseille and New York.""",
            date=when(1971, 6), camera={"center": [25.0, 39.0], "zoom": 4.4},
            entities=[ent(*TR, role="banned opium poppies", show=True), ent("Marcel Francisci", "Q457554", role="accused in 1971")])
    st.state("poppy", state="disrupted")
    st.state("war", active=False)

    st.step("paris", "Paris airport and the Marseille arrests", "January 1972", """On 4 January 1972 agents of the American Bureau of Narcotics and Dangerous Drugs and French authorities seized 110 pounds of heroin at a Paris airport. It began one of the major roundups of the period. The traffickers Jean-Baptiste Croce and Joseph Mari were then arrested in Marseille. French drug arrests rose from 57 in 1970 to 3,016 in 1972. A further French seizure in 1973 netted 210 pounds of heroin, worth 38 million dollars.""",
            date=when(1972, 1), camera={"center": [4.0, 46.0], "zoom": 5.0},
            entities=[ent("Paris", "Q90", role="airport seizure"), ent(*MARS, role="arrests of Croce and Mari", show=False), ent(*FR, show=True)])
    st.state("paris", active=True)

    st.step("sergeant", "A sergeant, a shrimp boat and Miami", "February 1972", """In February 1972 French traffickers offered a United States Army sergeant 96,000 dollars to carry 240 pounds of heroin home. He told his superior, who told the narcotics bureau, and the case ended in arrests of five men in New York and two in Paris with 264 pounds. On 29 February French authorities seized the shrimp boat Caprice des Temps as it left Marseille for Miami, with 915 pounds aboard. The Miami course is a reconstruction.""",
            date=when(1972, 2), camera={"center": [-35.0, 36.0], "zoom": 2.4},
            entities=[ent(*US, role="destination", show=True), ent("Miami", "Q8652", role="intended landfall"), ent(*NY, role="arrests")])
    st.state("miami", active=True)
    st.state("r-miami", active=True, line=sea_chain(MIAMI_LEG))
    st.put("boat", start=list(MARSEILLE), at=list(MIAMI), move="sail", via=MIAMI_LEG[1:])
    conj(st)

    st.step("labsend", "Six laboratories dismantled", "February 1972 - April 1973", """In the 14 months after February 1972, French narcotics police working with American agents seized and dismantled six major illicit heroin laboratories in the suburbs of Marseille. With the Turkish supply cut, the refining end of the chain fell too. The same inquiry broke up the New York crew of the Lucchese mobster Vincent Papa, whose men had been stealing seized French Connection heroin from the police property room and replacing it with flour and corn starch. Papa was later murdered in a federal prison in Atlanta.""",
            date=when(1972, 2, end=(1973, 4)), camera={"center": [-45.0, 38.0], "zoom": 2.4},
            entities=[ent(*MARS, role="laboratories", show=False), ent(*NY, role="police evidence room"), ent("Atlanta", "Q23556", role="Papa's death")])
    st.hide("boat")
    st.state("atlanta", active=True)
    st.state("labs", state="destroyed")
    st.state("poppy", active=False)

    st.step("francisci", "The last of the old chiefs", "16 January 1982", """On 16 January 1982 Marcel Francisci was shot dead as he entered his car in the car park of his Paris home. The Bureau of Narcotics had accused him in 1971 of moving heroin between Marseille and New York. His death came ten years after the roundups of 1972 and has no part in what the sources tie to the dismantling itself, but it marks the close of the generation that had run the Corsican network. The trade did not end with the French Connection, and other routes took over supply.""",
            date=when(1982, 1), camera={"center": [4.0, 46.0], "zoom": 5.0},
            entities=[ent("Marcel Francisci", "Q457554", role="shot in Paris"), ent("Paris", "Q90", role="scene")])
    st.state("paris", state="new")

    features = [
        city("marseille", MARSEILLE, "Marseille", name="Marseille", qid="Q23482", kind="port"),
        city("ajaccio", AJACCIO, "Corsica (Ajaccio)", kind="city"),
        city("istanbul", ISTANBUL, "Istanbul", kind="port"),
        city("beirut", BEIRUT, "Beirut", name="Beirut", qid="Q3820", kind="port"),
        city("saigon", SAIGON, "Saigon", kind="port"),
        city("palermo", PALERMO, "Palermo", name="Palermo", qid="Q2656", kind="city"),
        city("paris", PARIS, "Paris", name="Paris", qid="Q90", kind="city"),
        city("newyork", NYC, "New York", name="New York City", qid="Q60", kind="port"),
        city("miami", MIAMI, "Miami", name="Miami", qid="Q8652", kind="port"),
        city("atlanta", ATLANTA, "Atlanta", name="Atlanta", qid="Q23556", kind="city"),
        march("r-turkey", "Istanbul to Marseille (reconstructed)", sea_chain(TURKEY_LEG), side="c", route_kind="trade"),
        march("r-beirut", "Beirut to Marseille (reconstructed)", sea_chain(BEIRUT_LEG), side="c", route_kind="trade"),
        march("r-atl", "Marseille to New York (reconstructed)", sea_chain(ATL_LEG), side="c", route_kind="trade"),
        march("r-miami", "Marseille to Miami (reconstructed)", sea_chain(MIAMI_LEG), side="c", route_kind="trade"),
        region("poppy", "extent", "Turkish poppy lands (rough)", hull(AFYON, (35.0, 39.0), (29.5, 37.8), (30.5, 40.0), km=60), side="c"),
        region("labs", "influence", "Marseille laboratory area", hull(MARSEILLE, (5.9, 43.1), (5.0, 43.5), km=30), side="c"),
        region("war", "front", "Marseille gang war", hull(MARSEILLE, (5.9, 43.1), (5.0, 43.5), km=30), side="c"),
    ]
    return st.doc(
        schema=3, slug="french-connection", kind="trade_route",
        entity={"name": "French Connection", "wikidata": "Q1083386"},
        title="The French Connection, 1937-1982", date_label="1937-1982", year=1937,
        period={"start": {"year": 1937}, "end": {"year": 1982, "month": 1}},
        camera={"center": [10.0, 40.0], "zoom": 3.0},
        intro="""The French Connection was the smuggling chain that took heroin from Indochina and then Turkey to Marseille, where Corsican gangs refined it, and on to the United States and Canada. Heroin laboratories were first found near Marseille in 1937. The trade reached its peak in the 1960s, when French traffickers supplied the United States with 80 percent of its heroin, and was dismantled in the early 1970s after Turkey banned the poppy and French and American police shut the laboratories. The story follows the route, the seizures that mark it, the gangs and the roundups, to the death of Marcel Francisci in 1982.""",
        outcome="Turkey's poppy ban of 1971 and the 1972-73 raids on Marseille laboratories broke the chain; the Corsican old guard faded by 1982.",
        uncertainty="""Every sea lane (Istanbul, Beirut or Marseille to New York or Miami) is reconstructed; the sources name ports and ships, not courses. The Turkish poppy area, the Marseille laboratory area and the gang-war zone are rough areas drawn around named places. Step dates for the late 1940s supply are an approximation of the article's undated account. The part played by Jean Jehan rests on the testimony of Sonny Grosso and William Friedkin, and the Wikipedia article gives no firm date for the end of the network.""",
        legend=[{"swatch": "#b91c1c", "label": "Smuggling lane (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Poppy, laboratory and gang-war areas", "style": "fill"}],
        sources=[{"title": "French Connection - Wikipedia", "url": "https://en.wikipedia.org/wiki/French_Connection", "kind": "web"}],
        sides=[{"id": "c", "name": "The Corsican network", "color": "#b91c1c"}],
        units=[{"id": "base", "side": "c", "kind": "caravan", "label": "Morphine base"},
               {"id": "liner", "side": "c", "kind": "merchant_ship", "label": "Heroin crossing by liner"},
               {"id": "boat", "side": "c", "kind": "ship", "label": "Shrimp boat Caprice des Temps"}],
        features=features,
    )
