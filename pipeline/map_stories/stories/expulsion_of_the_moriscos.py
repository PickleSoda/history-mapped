"""Expulsion of the Moriscos, 1609-1614 — map story builder (schema 3, migration).
Sources: the Wikipedia article "Expulsion of the Moriscos", read through `brief` and `research`.
Anchors: ports and towns from their P625 / OSM points (Dénia, Alicante, Valencia, Alfaques, Tortosa, Agde, Oran, Tetouan);
the Ayora and Laguar valleys from place points. Reconstructed: the sailing lanes, the overland columns, the shaded
areas of Morisco settlement and the rebel pockets. The trans-Pacific or other far legs: none in this subject."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

VALENCIA = (-0.376, 39.470)
DENIA = (0.106, 38.841)
ALICANTE = (-0.488, 38.344)
ALFAQUES = (0.664, 40.611)
TORTOSA = (0.521, 40.811)
ZARAGOZA = (-0.881, 41.652)
AYORA = (-1.057, 39.060)
LAGUAR = (-0.133, 38.767)
PERPIGNAN = (2.895, 42.699)
AGDE = (3.471, 43.312)
SEVILLE = (-5.995, 37.389)
CARTAGENA = (-0.988, 37.615)
PLASENCIA = (-6.090, 40.030)
MADRID = (-3.704, 40.417)
ORAN = (-0.650, 35.704)
TETOUAN = (-5.376, 35.570)
GRANADA = (-3.600, 37.175)
BARCELONA = (2.17, 41.38)

# sea lanes, reconstructed; Oran and Tetouan stand in for northwestern Algeria and northern Morocco
DENIA_ORAN = [DENIA, (0.3, 38.85), (0.35, 38.7), (0.1, 38.3), (-0.6, 36.6), ORAN]  # round Cap de la Nau
# Mediterranean approach to Tetouan's coast, east of the Strait
MED_TETOUAN = [(-4.0, 36.1), (-4.8, 35.85), (-5.15, 35.7), (-5.28, 35.62)]
ALICANTE_TETOUAN = [ALICANTE, (-0.4, 38.1), (-0.6, 37.5), (-2.0, 36.55)] + MED_TETOUAN
ALFAQUES_TETOUAN = [ALFAQUES, (1.1, 40.0), (0.4, 38.6), (-1.5, 36.5)] + MED_TETOUAN
CARTAGENA_ORAN = [CARTAGENA, (-0.9, 36.6), ORAN]
# down the Guadalquivir, round Chipiona and Cádiz, through the Strait and round Ceuta
SEVILLE_TETOUAN = [SEVILLE, (-6.15, 37.1), (-6.27, 36.93), (-6.37, 36.8), (-6.47, 36.8), (-6.55, 36.6), (-6.1, 36.0),
                   (-5.6, 35.97), (-5.22, 35.93), (-5.2, 35.72), (-5.28, 35.62)]
# overland columns
ARAGON_ROAD = [ZARAGOZA, (0.0, 41.4), TORTOSA, ALFAQUES]
PYRENEES = [ZARAGOZA, (-0.2, 42.1), (0.5, 42.5), (1.8, 42.6), PERPIGNAN, AGDE]
CASTILE_ROAD = [PLASENCIA, MADRID, (-2.0, 39.0), (-1.4, 38.4), CARTAGENA]

CROWN = ("Spanish Empire", "Q80702")
VAL = ("Kingdom of Valencia", "Q142417")
ARA = ("Crown of Aragon", "Q204920")
CAS = ("Crown of Castile", "Q217196")
CAT = ("Principality of Catalonia", "Q15581")


def build() -> dict:
    st = Story()
    Q = "Q2345573"

    st.step("edict", "The edict of April 1609", "9 April 1609", """King Philip III signs the decree of expulsion, pressed by his favourite the Duke of Lerma with the help of the Archbishop of Valencia, Juan de Ribera, who also pointed out that the Moriscos' goods would fill the royal treasury. The Moriscos were descendants of Spain's Muslims who had been forced to convert to Christianity. Modern studies estimate that 500,000 to about a million lived in a Spain of about 8.5 million, thickest in the former Crown of Aragon, where they were an estimated fifth of the people, and above all in the Valencia area, where they were a third. The plan is kept secret and begins with Valencia, where the Morisco population is greatest.""",
            date=when(1609, 4), camera={"center": [-2.0, 39.8], "zoom": 5.2},
            entities=[ent(*CROWN, role="issued the edict", show=True), ent("Philip III of Spain", "Q34464", role="king"),
                      ent("Francisco Gómez de Sandoval", "Q691678", role="Duke of Lerma"),
                      ent("Juan de Ribera", "Q1650331", role="Archbishop of Valencia"), ent(*VAL, show=True)])
    st.state("mor-valencia", active=True, area=hull(VALENCIA, DENIA, AYORA, (-0.7, 39.9), km=35))
    st.state("madrid", active=True)

    st.step("tercios", "Troops take the ports", "September 1609", """Through September, tercio battalions from Italy arrive and take positions at the main ports of the Valencian coast: the Alfaques, Dénia and Alicante. The Valencian nobles, who stand to lose their workers, protest; the government offers them some of the confiscated land, which is far from enough. The Moriscos may carry what they can bear, but their houses and fields pass to their lords, and destroying them is a capital crime. Six families in every hundred may stay to keep the villages running.""",
            date=when(1609, 9), camera={"center": [-0.2, 39.3], "zoom": 6.4},
            entities=[ent(*VAL, show=True), ent("Spanish tercios", "Q749150", role="garrisoned the ports")])
    st.put("tercio-dn", start=list(offset(DENIA, east=60_000, north=-15_000)), at=list(DENIA), move="march")
    st.put("tercio-al", start=list(offset(ALICANTE, east=40_000, north=-60_000)), at=list(ALICANTE), move="march")
    st.put("tercio-af", start=list(offset(ALFAQUES, east=80_000, north=-60_000)), at=list(ALFAQUES), move="march")
    conj(st)
    st.state("dn", active=True)
    st.state("al", active=True)

    st.step("sail-val", "The first Valencian sailings", "30 September – December 1609", """On 30 September the first exiles are taken to the ports and forced to pay their own passage. Ships carry them to the northern Maghreb, mainly northern Morocco. Small revolts break out on some ships, and some of the exiles are killed fighting the crews; in their host countries the newcomers are at times attacked as invaders. Within three months about 116,000 Moriscos are transported from the Kingdom of Valencia to the Maghreb.""",
            date=when(1609, 9, end=(1609, 12)), camera={"center": [-2.4, 37.6], "zoom": 5.4},
            entities=[ent(*VAL, show=True), ent("Dénia", "Q646725", role="port of embarkation"), ent("Alicante", "Q11959", role="port of embarkation")])
    st.state("lane-dn", active=True, line=chain(DENIA_ORAN))
    st.state("lane-al", active=True, line=chain(ALICANTE_TETOUAN))
    st.state("oran", active=True)
    st.state("tetouan", active=True)
    st.hide("tercio-af")
    st.put("exiles-dn", start=list(DENIA), at=list(ORAN), move="sail", via=DENIA_ORAN[1:-1])
    st.put("exiles-al", start=list(ALICANTE), at=list(TETOUAN), move="sail", via=ALICANTE_TETOUAN[1:-1])
    conj(st)

    st.step("revolt", "Risings at Ayora and Laguar", "20 October – November 1609", """The ships' troubles frighten those still waiting, and on 20 October a rebellion begins. Some 6,000 rebels hold the remote valley of Ayora and the Muela de Cortes; five days later a new rising breaks out on the southern coast, where some 15,000 rebels hold the Valley of Laguar. The rebels are defeated by November.""",
            date=when(1609, 10, end=(1609, 11)), camera={"center": [-0.6, 38.9], "zoom": 7.0},
            entities=[ent(*VAL, show=True), ent("Spanish tercios", "Q749150", role="garrisoned the Valencian ports")])
    st.hide("exiles-dn")
    st.hide("exiles-al")
    st.state("rebels-ayora", active=True, state="contested", area=hull(AYORA, (-0.86, 39.2), (-1.0, 39.25), km=22))
    st.state("rebels-laguar", active=True, state="contested", area=hull(LAGUAR, (-0.2, 38.7), (-0.05, 38.8), km=18))

    st.step("valencia-done", "Valencia loses a third of its people", "Winter 1609–10", """With the rebels beaten, the Valencian expulsion is completed. A third of the kingdom's people is gone and some counties in the north of the present Alicante province lose almost everyone. The Moriscos make up the overwhelming majority of the kingdom's landless peasants, so the loss falls on the lords whose agricultural incomes depended on them; the Valencia area sees the harshest expulsion of all.""",
            date=when(1609, 12, end=(1610, 3)), camera={"center": [-0.4, 39.0], "zoom": 6.2},
            entities=[ent(*VAL, show=True)])
    st.state("rebels-ayora", active=False)
    st.state("rebels-laguar", active=False)
    st.state("mor-valencia", state="abandoned")
    st.hide("tercio-dn")
    st.hide("tercio-al")

    st.step("aragon", "Aragon follows", "Early 1610", """At the start of 1610 the Moriscos of Aragon proper, not of all the lands of the old Crown of Aragon, are expelled: 41,952 are sent to Morocco by way of the Alfaques, and 13,470 are sent over the Pyrenees into France. The exasperated French send most of them on to the port of Agde, and those who take the land route are charged both the transit fee and the sea fare.""",
            date=when(1610, 1, end=(1610, 6)), camera={"center": [1.0, 41.2], "zoom": 5.4},
            entities=[ent("Kingdom of Aragon", "Q199442", role="its Moriscos expelled", show=True), ent(*ARA)])
    st.state("mor-aragon", active=True, area=hull(ZARAGOZA, TORTOSA, (-1.3, 41.0), (0.0, 41.9), km=40))
    st.state("road-aragon", active=True, line=chain(ARAGON_ROAD))
    st.state("road-pyr", active=True, line=chain(PYRENEES))
    st.state("agde", active=True)
    st.state("alfaques", active=True)
    st.put("exiles-ar", start=list(ZARAGOZA), at=list(ALFAQUES), move="migrate", via=ARAGON_ROAD[1:-1])
    st.put("exiles-fr", start=list(ZARAGOZA), at=list(AGDE), move="migrate", via=PYRENEES[1:-1])
    conj(st)

    st.step("morocco-lane", "Across to Morocco", "1610", """From the Alfaques the exiles from Aragon sail south and west for Morocco. Of those expelled for good, most settle on the Barbary Coast, mainly in northern Morocco and northwestern Algeria, where they are at times attacked as invaders. Many Moriscos also settle in parts of the Ottoman Empire from around 1609 until the 1620s, notably in Galata.""",
            date=when(1610, 4, end=(1610, 9)), camera={"center": [-2.5, 37.8], "zoom": 4.9},
            entities=[ent("Kingdom of Aragon", "Q199442", role="home of these exiles"),
                      ent("Saadi Sultanate", "Q1136188", role="ruled Morocco, divided by a succession war since 1603"),
                      ent("Ottoman Empire", "Q12560", role="place of refuge")])
    st.state("lane-af", active=True, line=chain(ALFAQUES_TETOUAN))
    st.state("tetouan", active=True)
    st.put("exiles-ar", at=list(TETOUAN), move="sail", via=ALFAQUES_TETOUAN[1:-1])
    st.hide("exiles-fr")
    conj(st)

    st.step("catalonia", "Catalonia and the Ebro", "September 1610", """In September 1610 the Moriscos of Catalonia are expelled. Many Moriscos of the Catalan Low Ebro, well integrated into Catalan Christian society, are officially excluded and stay in their villages and towns, and some of those expelled return, unlike the Moriscos of the Catalan low Segre. Because the Principality never had significant Morisco populations like Valencia or Aragon, Catalonia's nobles lose far less income and rise in weight inside the old Crown of Aragon, while Valencia's decline.""",
            date=when(1610, 9), camera={"center": [1.0, 41.2], "zoom": 6.0},
            entities=[ent(*CAT, show=True)])
    st.state("mor-catalonia", active=True, area=hull(TORTOSA, (0.9, 41.2), (0.9, 41.7), km=25))
    st.hide("exiles-ar")

    st.step("andalusia", "Andalusia: some 32,000", "1610", """Andalusia expels some 32,000 Moriscos. Across the Crown of Castile, Andalusia included, many Moriscos were Granada Moriscos deported or dispersed after the Alpujarras war, and they lived dispersed through the land rather than gathered in one district. A study of the Andalusian expulsion finds it an inefficient operation, its severity significantly reduced by resistance from local authorities and populations, and points to a constant flow of returnees from North Africa.""",
            date=when(1610, 10, end=(1610, 12)), camera={"center": [-4.0, 36.8], "zoom": 5.4},
            entities=[ent(*CAS, show=True), ent("Rebellion of the Alpujarras", "Q685757", role="earlier dispersal of Granada's Moriscos"),
                      ent("Kingdom of Granada", "Q1796202", role="Moriscos dispersed from it after the Alpujarras war")])
    st.state("mor-andalusia", active=True, area=hull(SEVILLE, GRANADA, (-4.2, 38.3), km=50))
    st.state("lane-se", active=True, line=chain(SEVILLE_TETOUAN))
    st.state("seville", active=True)
    st.put("exiles-an", start=list(SEVILLE), at=list(TETOUAN), move="sail", via=SEVILLE_TETOUAN[1:-1])
    conj(st)

    st.step("castile", "Castile: slow and half-hearted", "1611–1614", """In Castile, Extremadura and Andalusia, all then part of the Crown of Castile, the expulsion is a difficult task. Moriscos there lived dispersed, were mostly former Mudéjar families highly integrated in mainstream society, and often had Old Christian neighbours who protected them; at Plasencia the Crown officials sent to deport them were jailed on arrival. The Moriscos were first offered voluntary departure, taking their most valuable possessions. The Castilian expulsion lasted from 1611 until 1614.""",
            date=when(1611, 1, end=(1614, 12)), camera={"center": [-3.8, 38.8], "zoom": 5.2},
            entities=[ent(*CAS, show=True), ent("Philip III of Spain", "Q34464", role="king")])
    st.state("mor-castile", active=True, area=hull(PLASENCIA, MADRID, (-3.2, 38.6), (-5.0, 39.0), km=55))
    st.state("road-castile", active=True, line=chain(CASTILE_ROAD))
    st.state("plasencia", active=True)
    st.state("lane-ca", active=True, line=chain(CARTAGENA_ORAN))
    st.hide("exiles-an")
    st.put("exiles-ca", start=list(PLASENCIA), at=list(CARTAGENA), move="migrate", via=CASTILE_ROAD[1:-1])
    st.put("exiles-ca2", start=list(CARTAGENA), at=list(ORAN), move="sail", via=CARTAGENA_ORAN[1:-1])
    conj(st)

    st.step("stayers", "Those who stayed or came back", "1611–1628", """The traditional tally of about 270,000 expelled, with only 15,000 left, has been challenged. Trevor Dadson estimated that as many as 40 percent, around 200,000, never left, and that up to 70,000 of the expelled returned, hidden by neighbours at places like Villarubia de los Ojos. Under Philip IV, in September 1628, the Council of the Supreme Inquisition told the inquisitors in Seville not to prosecute expelled Moriscos unless they caused significant commotion. In Granada a core of active crypto-Muslims was still prosecuted by the Inquisition in 1727, and kept its identity alive until the late 18th century.""",
            date=when(1611, 6, end=(1614, 12)), camera={"center": [-3.0, 37.8], "zoom": 5.2},
            entities=[ent(*CAS, show=True), ent("Spanish Inquisition", "Q184725", role="late tolerance of returnees")])
    st.state("return-lane", active=True, line=chain(list(reversed(SEVILLE_TETOUAN))))
    st.hide("exiles-ca")
    st.hide("exiles-ca2")
    st.put("returnees", start=list(TETOUAN), at=list(SEVILLE), move="migrate", via=list(reversed(SEVILLE_TETOUAN))[1:-1])
    conj(st)

    st.step("aftermath", "Abandoned fields in Valencia", "1614 and after", """By 1614 the decrees have run their course. The Council of Castile concluded in 1619 that the expulsion had no economic impact on the country, and that was basically true for Castile; in Valencia, though, fields lay abandoned, landlords fell into arrears and raised rents on their Christian tenants, which drove off any new tenants. The expulsion was a crippling blow to Aragon and Valencia and shifted weight toward Catalonia. Many exiles settled in northern Morocco and northwestern Algeria, and others reached the Ottoman world.""",
            date=when(1614, 6), camera={"center": [-1.5, 38.8], "zoom": 5.0},
            entities=[ent(*VAL, show=True), ent(*CAT, role="gained relative weight"),
                      ent("Saadi Sultanate", "Q1136188", role="ruled Morocco, where many exiles settled")])
    st.hide("returnees")
    st.state("mor-valencia", state="abandoned")

    features = [
        city("madrid", MADRID, "Madrid", name="Madrid", kind="city"),
        city("dn", DENIA, "Dénia", name="Dénia", qid="Q646725", kind="port"),
        city("al", ALICANTE, "Alicante", name="Alicante", qid="Q11959", kind="port"),
        city("alfaques", ALFAQUES, "Alfaques", name="Los Alfaques", kind="port"),
        city("oran", ORAN, "Oran", name="Oran", kind="port"),
        city("tetouan", TETOUAN, "Tetouan", name="Tetouan", kind="port"),
        city("agde", AGDE, "Agde", name="Agde", kind="port"),
        city("seville", SEVILLE, "Seville", name="Seville", kind="port"),
        city("plasencia", PLASENCIA, "Plasencia", name="Plasencia", kind="city"),
        march("lane-dn", "Dénia to Oran (reconstructed)", sea_chain(DENIA_ORAN), route_kind="migration"),
        march("lane-al", "Alicante to Tetouan (reconstructed)", sea_chain(ALICANTE_TETOUAN), route_kind="migration"),
        march("lane-af", "Alfaques to Tetouan (reconstructed)", sea_chain(ALFAQUES_TETOUAN), route_kind="migration"),
        march("lane-se", "Seville to Tetouan (reconstructed)", sea_chain(SEVILLE_TETOUAN), route_kind="migration"),
        march("lane-ca", "Cartagena to Oran (reconstructed)", sea_chain(CARTAGENA_ORAN), route_kind="migration"),
        march("road-aragon", "Aragon to the Alfaques (reconstructed)", chain(ARAGON_ROAD), route_kind="migration"),
        march("road-pyr", "Aragon over the Pyrenees to Agde (reconstructed)", chain(PYRENEES), route_kind="migration"),
        march("road-castile", "Castile to Cartagena (reconstructed)", chain(CASTILE_ROAD), route_kind="migration"),
        march("return-lane", "Returnees from Morocco (schematic)", sea_chain(list(reversed(SEVILLE_TETOUAN))), route_kind="migration"),
        region("mor-valencia", "extent", "Morisco lands of Valencia", hull(VALENCIA, DENIA, AYORA, km=35), side="mor"),
        region("mor-aragon", "extent", "Morisco lands of Aragon", hull(ZARAGOZA, TORTOSA, km=35), side="mor"),
        region("mor-catalonia", "extent", "Morisco lands of the Ebro", hull(TORTOSA, (0.9, 41.2), km=20), side="mor"),
        region("mor-andalusia", "extent", "Morisco lands of Andalusia", hull(SEVILLE, GRANADA, km=40), side="mor"),
        region("mor-castile", "extent", "Morisco lands of Castile", hull(PLASENCIA, MADRID, km=45), side="mor"),
        region("rebels-ayora", "front", "Rebels of Ayora, 1609", hull(AYORA, (-0.86, 39.2), km=20), side="mor"),
        region("rebels-laguar", "front", "Rebels of Laguar, 1609", hull(LAGUAR, (-0.2, 38.7), km=15), side="mor"),
    ]
    return st.doc(
        schema=3, slug="expulsion-of-the-moriscos", kind="migration",
        entity={"name": "Morisco expulsion", "wikidata": Q},
        title="The Expulsion of the Moriscos, 1609–1614", date_label="1609–1614", year=1609,
        period={"start": {"year": 1609, "month": 4}, "end": {"year": 1614, "month": 12}},
        camera={"center": [-1.5, 38.8], "zoom": 4.8},
        intro="""On 9 April 1609 Philip III of Spain decreed the expulsion of the Moriscos, descendants of Spain's Muslims who had been forced to convert to Christianity; modern studies put their number at half a million to about a million in a population of about 8.5 million. Pressed by the Duke of Lerma and Archbishop Ribera of Valencia, and with Spain feeling threatened by Ottoman raids along its coast and by two earlier Morisco revolts, the Crown began with Valencia, where Moriscos were a third of the people, and over the next five years moved through Aragon, Catalonia, Andalusia and Castile. Most of those expelled for good settled on the Barbary Coast, mainly in northern Morocco and northwestern Algeria, while others were sent over the Pyrenees to France. How many truly left, and how many came back, is now much disputed.""",
        outcome="A large part of the Morisco population was sent to North Africa and France, and Valencia and Aragon were left economically weakened; recent studies find the expulsion far less complete than once thought.",
        uncertainty="All sea lanes, overland columns, the shaded areas of Morisco settlement and the rebel pockets are conjectural reconstructions. The ports of Dénia, Alicante and the Alfaques, and Agde in France, are documented; Zaragoza, Plasencia, Madrid, Seville and Cartagena are stand-in starting points and ports, the Castilian column and the return route are schematic, and Oran and Tetouan stand in as landfalls for northwestern Algeria and northern Morocco. No year is given for the Andalusian expulsion of some 32,000; placing it in 1610, after Catalonia's, is an assumption. Numbers vary widely. For the Moriscos living in Spain, figures of 300,000 to 400,000 are often cited, Lynch and Lapeyre give about 300,000 from records of the expulsion orders, and modern studies estimate 500,000 to about a million. Henri Lapeyre put those expelled at 275,000 to 300,000, and traditional historiography at about 270,000, with as few as 15,000 remaining; Trevor Dadson estimates that as many as 40 percent never left and up to 70,000 of the expelled returned, while another estimate puts those who ultimately returned at 30,000 to 75,000. The rebel numbers of 1609 (6,000 and 15,000) are round figures, and they and the regional counts (116,000 from Valencia, 41,952 and 13,470 from Aragon, some 32,000 from Andalusia) are given without a named source. The Alpujarras revolt is dated 1568–1571, and in some accounts 1568–1573. The Ottoman settlements, notably at Galata, are not drawn.",
        legend=[{"swatch": "#b45309", "label": "Morisco lands before 1609", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Sailing lane or column (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Rebel valley, 1609", "style": "fill"}],
        sources=[{"title": "Expulsion of the Moriscos — Wikipedia", "url": "https://en.wikipedia.org/wiki/Expulsion_of_the_Moriscos", "kind": "web"}],
        sides=[{"id": "crown", "name": "Spanish Crown", "color": "#b91c1c", "polity": {"name": CROWN[0], "wikidata": CROWN[1]}},
               {"id": "mor", "name": "Moriscos", "color": "#b45309"}],
        units=[{"id": "tercio-dn", "side": "crown", "kind": "army", "label": "Tercios at Dénia"},
               {"id": "tercio-al", "side": "crown", "kind": "army", "label": "Tercios at Alicante"},
               {"id": "tercio-af", "side": "crown", "kind": "army", "label": "Tercios at the Alfaques"},
               {"id": "exiles-dn", "side": "mor", "kind": "group", "label": "Exiles from Dénia"},
               {"id": "exiles-al", "side": "mor", "kind": "group", "label": "Exiles from Alicante"},
               {"id": "exiles-ar", "side": "mor", "kind": "group", "label": "Aragonese exiles"},
               {"id": "exiles-fr", "side": "mor", "kind": "group", "label": "Exiles to France"},
               {"id": "exiles-an", "side": "mor", "kind": "group", "label": "Andalusian exiles"},
               {"id": "exiles-ca", "side": "mor", "kind": "group", "label": "Castilian exiles"},
               {"id": "exiles-ca2", "side": "mor", "kind": "group", "label": "Castilian exiles at sea"},
               {"id": "returnees", "side": "mor", "kind": "group", "label": "Returnees"}],
        features=features,
    )
