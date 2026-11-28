"""The Manila galleon, 1565-1815 - map story builder (schema 3, trade_route).
Sources: the Wikipedia article "Manila galleon", read through `brief` and `research`.
Anchors: Manila, Acapulco, Guam, Cebu, Monterey, Cabo San Lucas, Cape Mendocino and the San Bernardino Strait from
P625/OSM points (brief and `places`). Reconstructed: every sea track (the article names landmarks, not tracks),
the Fujian-Manila lane, the China Road line, the Oregon wreck and the Japan wreck positions."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

ACAPULCO = (-99.887, 16.863)
MANILA = (120.977, 14.596)
CAVITE = (120.867, 14.267)
CEBU = (123.902, 10.293)
GUAM = (144.765, 13.450)
SAN_BERN = (124.239, 12.649)
MONTEREY = (-121.895, 36.600)
CABO = (-109.9, 22.88)          # Cabo San Lucas, approximate
CATALINA = (-118.4, 33.4)       # Santa Catalina Island, approximate
MENDOCINO = (-124.409, 40.440)
VERACRUZ = (-96.138, 19.200)
MEXICO_CITY = (-99.133, 19.433)
QUANZHOU = (118.586, 24.914)
MANILA_BAY = (120.767, 14.517)
OREGON = (-123.95, 45.7)        # conjectural: Beeswax wreck, Oregon coast
JAPAN_WRECK = (133.5, 33.3)     # conjectural: San Felipe 1596, Japan

SPAIN = ("Spanish Empire", "Q80702")
NEWSPAIN = ("New Spain", "Q170603")
EAST_INDIES = ("Spanish East Indies", "Q910648")

# Eastbound (tornaviaje) legs: Cebu -> Kuroshio -> 38N -> California -> Acapulco
E1 = [CEBU, (123.9, 11.3), SAN_BERN, (127.0, 13.5)]
E2 = [(127.0, 13.5), (131.0, 22.0), (137.0, 30.5), (145.0, 36.0), (160.0, 38.0), (178.0, 38.0)]
E3 = [(-178.0, 38.0), (-160.0, 38.0), (-140.0, 35.5), CATALINA]
E4 = [CATALINA, (-114.5, 28.5), CABO, (-105.3, 21.5), (-102.0, 18.0), ACAPULCO]
# Westbound legs: Acapulco -> low latitudes -> Guam -> San Bernardino Strait -> Manila
W1 = [ACAPULCO, (-106.0, 14.5), (-125.0, 13.0), (-150.0, 13.0), (-170.0, 13.2), (-179.0, 13.3)]
W2 = [(179.0, 13.3), (165.0, 13.4), GUAM, (135.0, 12.9), (128.0, 12.7), SAN_BERN, (123.2, 12.8), (121.9, 13.8), CAVITE]
# Overland and Asian feeder lanes
CHINA_ROAD = [ACAPULCO, (-100.5, 17.6), (-99.9, 18.8), MEXICO_CITY, (-97.5, 19.0), VERACRUZ]
FUJIAN_LANE = [QUANZHOU, (119.6, 21.5), (120.3, 17.5), MANILA_BAY]


def build() -> dict:
    st = Story()

    st.step("tornaviaje", "Cebu, and a return nobody had found", "June 1565", """In 1565 Spain held a foothold in the Philippines but no way home. Magellan's crossing in 1521 had run with the trade winds, and later ships sent east from the islands, in 1529 and 1543, had failed to find a wind to carry them back. Miguel Lopez de Legazpi's expedition, sailing from New Spain in 1564, now needed a return track. The Augustinian navigator Andres de Urdaneta reasoned that the Pacific might turn in a great gyre, as the Atlantic does. His ship, the San Pedro, left the central Philippines about the start of June, 129 days before Acapulco.""",
            date=when(1565, 6), camera={"center": [135.0, 20.0], "zoom": 3.4},
            entities=[ent(*SPAIN, role="sponsor", show=True), ent(*EAST_INDIES, role="new colony", show=True),
                      ent("Andrés de Urdaneta", "Q316780", role="navigator"), ent("Ferdinand Magellan", "Q1496", role="first crossed westward, 1521")])
    st.state("route-e", active=True, line=chain(E1))
    st.state("cebu", active=True)
    st.state("manila", active=True)
    st.put("san-pedro", start=list(CEBU), at=list(E1[-1]), move="sail", via=E1[1:-1])
    conj(st)

    st.step("north-38", "North to the 38th parallel", "July to September 1565", """Instead of heading east along the equator, where the winds blow against a ship, Urdaneta turned north. Riding the Kuroshio, the warm current that flows up past Taiwan and Japan, the San Pedro climbed as far as the 38th parallel, level with the east coast of Japan, until it met the westerlies. These carried it across the empty north Pacific. The crew had not been provisioned for so long a voyage, and most of them died on the way. Alonso de Arellano, who had taken a more southerly route in a different ship, had already reached Mexico ahead of him.""",
            date=when(1565, 7, end=(1565, 9)), camera={"center": [175.0, 32.0], "zoom": 3.0},
            entities=[ent("Andrés de Urdaneta", "Q316780", role="navigator"), ent("Alonso de Arellano", "Q1350464", role="took the southerly route, arrived first"),
                      ent(*SPAIN, show=True)])
    st.state("route-e", line=chain(E1, E2, E3))
    st.put("san-pedro", at=[-140.0, 35.5], move="sail", via=E2[1:] + E3[:2])
    conj(st)
    st.note((165.0, 41.0), "About 38 degrees north", "label")

    st.step("landfall", "California coast and Acapulco", "October 1565", """The San Pedro made landfall near Santa Catalina Island on the California coast, then followed the shore south past the tip of Baja California and on to San Blas and Acapulco, where it arrived on 8 October 1565. The crossing had taken 129 days. The voyage settled the question that had defeated the expeditions of the previous forty years: there was a loop, outward along low latitudes with the trade winds and home along high ones with the westerlies. Every galleon sailed it for the next 250 years. The exact track beyond the named landmarks is reconstructed.""",
            date=when(1565, 10), camera={"center": [-115.0, 28.0], "zoom": 3.3},
            entities=[ent(*NEWSPAIN, role="eastern terminus", show=True), ent("Acapulco", "Q81398", role="port of arrival"),
                      ent("Andrés de Urdaneta", "Q316780", role="navigator")])
    st.state("route-e", line=chain(E1, E2, E3, E4))
    st.state("acapulco", active=True)
    st.put("san-pedro", at=list(ACAPULCO), move="sail", via=E4[:-1])
    conj(st)

    st.step("manila-terminus", "Manila becomes the western end", "1571", """Manila was founded as a Spanish city in 1571 and soon replaced Cebu as the colony's centre. The Chinese goods that fed the trade arrived there, and the galleons were built in the yards at Cavite on Manila Bay from Philippine hardwood, with Manila hemp for rigging. Crews were mostly Filipino. Spaniards, many of them Basque, held the officers' posts. The westbound track left Acapulco in spring, ran along the low latitudes, called at the Mariana Islands and threaded the San Bernardino Strait to Cavite by June or July, completing the annual circuit.""",
            date=when(1571), camera={"center": [175.0, 18.0], "zoom": 2.0},
            entities=[ent("Manila", "Q1461", role="western terminus", show=False), ent("Cavite", "Q13785", role="shipyard and port"),
                      ent("Mariana Islands", "Q153732", role="watering stop"), ent(*EAST_INDIES, show=True)])
    st.hide("san-pedro")
    st.state("route-w", active=True, line=chain(W1, W2))
    st.state("cavite", active=True)
    st.state("guam", active=True)
    st.put("galleon-w", start=list(ACAPULCO), at=list(CAVITE), move="sail", via=W1[1:] + W2[:-1])
    conj(st)

    st.step("pirates", "Drake and Cavendish on the coast", "1587", """The galleons carried silver out and silk back, which made them targets. Francis Drake reached the California coast in 1579 after taking a Spanish ship bound for Manila, hoping to catch a returning galleon. He failed, but left an English claim somewhere on the northern coast, taken today to be Drakes Bay. In 1587 Thomas Cavendish was luckier and took the Santa Ana off Baja California. The Spaniards charted Morro Bay that year and Drakes Bay and Monterey Bay in 1594. The galleons otherwise kept well offshore, and for two centuries none found the Golden Gate.""",
            date=when(1587), camera={"center": [-118.0, 31.0], "zoom": 4.0},
            entities=[ent(*NEWSPAIN, show=True)])
    st.hide("galleon-w")
    st.put("galleon-e", start=list(CATALINA), at=list(CABO), move="sail", via=[(-114.5, 28.5)])
    conj(st)
    st.put("cavendish", start=[-112.5, 25.0], at=list(CABO), move="attack")
    st.state("cabo", active=True, state="captured", by="eng")
    st.note(offset(CABO, east=-250_000, north=-250_000), "Santa Ana taken, 1587", "capture")

    st.step("decree", "A monopoly, and the China supply", "1593", """Profits were so high that Seville merchants asked Philip II to shield the Casa de Contratacion's monopoly. A decree of 1593 limited sailings to two ships a year from either port, with one held in reserve at each end, and approved an armed escort. Cargoes still outran the rules through contraband and under-declared holds. Merchants from the Fujian coast, around Quanzhou and Yuegang, brought silk, porcelain, lacquer and spices to Manila and took payment in silver from New Spain and Potosi. At Acapulco, mule trains carried the goods along the China Road to Mexico City and on to Veracruz and the Spanish treasure fleet.""",
            date=when(1593), camera={"center": [0.0, 20.0], "zoom": 1.6},
            entities=[ent(*SPAIN, show=True), ent("Quanzhou", "Q68695", role="Fujian port feeding Manila"), ent("Habsburg Spain", "Q600093", role="Philip II's crown")])
    st.hide("galleon-e")
    st.hide("cavendish")
    st.state("cabo", active=False)
    st.state("lane-fujian", active=True, line=chain(FUJIAN_LANE))
    st.state("china-road", active=True, line=chain(CHINA_ROAD))
    st.state("quanzhou", active=True)
    st.state("mexico-city", active=True)
    st.state("veracruz", active=True)
    st.put("junk", start=list(QUANZHOU), at=list(MANILA_BAY), move="trade", via=FUJIAN_LANE[1:-1])
    st.put("mules", start=list(ACAPULCO), at=list(VERACRUZ), move="trade", via=CHINA_ROAD[1:-1])
    conj(st)

    st.step("wrecks", "Storm, shoal and a wreck on the Oregon coast", "1596 to 1693", """The crossing was dangerous. Between 1576 and 1798 twenty galleons were lost inside the Philippine archipelago alone, and in 1596 the San Felipe was wrecked in Japan. Overloaded holds, with goods on deck and barges in tow, slowed ships and raised the odds of disaster. Around 1693 a galleon, probably the Santo Cristo de Burgos, is believed to have broken up on the Oregon coast, the so-called Beeswax wreck, remembered in the oral histories of the Tillamook and Clatsop. The positions shown are approximate. Hawaiian tradition of a lost ship, the Konaliloha, is not placed.""",
            date=when(1596, end=(1693,)), camera={"center": [-150.0, 42.0], "zoom": 2.6},
            entities=[ent(*SPAIN, show=True)])
    st.hide("junk")
    st.hide("mules")
    st.state("lane-fujian", active=False)
    st.state("china-road", active=False)
    st.state("oregon-wreck", active=True, state="destroyed")
    st.state("japan-wreck", active=True, state="destroyed")

    st.step("san-diego", "Van Noort at Manila Bay", "December 1600", """War reached the Philippines end of the route too. In 1600 the Dutch commander Oliver van Noort, who had come round South America, met the galleon San Diego in Manila Bay, and the Spanish ship was sunk. Of the 108 vessels that served as Manila galleons between 1565 and 1815, 26 were captured or sunk by an enemy in wartime. The protection of an armada, approved in 1593, was only partial, and Dutch and English raiders returned again and again as the Spanish monopoly grew rich.""",
            date=when(1600), camera={"center": [121.0, 14.5], "zoom": 6.0},
            entities=[ent("Manila", "Q1461", role="Spanish capital"), ent("Manila Bay", "Q676154", role="site of the sinking"), ent(*EAST_INDIES, show=True)])
    st.state("oregon-wreck", active=False)
    st.state("japan-wreck", active=False)
    st.state("san-diego", active=True, state="destroyed")

    st.step("anson", "Rogers, Anson and the registered ships", "1709 to 1743", """British naval raiders took up the hunt in the 18th century. Woodes Rogers captured the Nuestra Senora de la Encarnacion in 1709, and in 1743 George Anson took the Nuestra Senora de la Covadonga. In 1740 the Spanish crown, as part of the Bourbon Reforms, began allowing registered ships, the navios de registro, to sail alone outside the galleon convoy; they were quicker and slipped past the Royal Navy more easily. The galleon system carried on beside them for decades. Neither capture position is given in the article, so none is drawn.""",
            date=when(1743), camera={"center": [175.0, 25.0], "zoom": 2.0},
            entities=[ent(*SPAIN, show=True)])
    st.state("san-diego", active=False)
    st.state("route-e", line=chain(E1, E2, E3, E4))
    st.put("galleon-e", at=list(CABO))
    st.hide("galleon-e")

    st.step("strait-1762", "The action in the San Bernardino Strait", "30 October 1762", """During the Seven Years War, Britain seized Manila in 1762. On 30 October that year HMS Panther and HMS Argo took the Nuestra Senora de la Santisima Trinidad in the San Bernardino Strait, the narrow gate by which the westbound galleons entered the archipelago after crossing the whole Pacific. A British squadron under Samuel Cornish had also taken a ship of the same name. The sea lane the galleons had run for two centuries was never entirely safe, but this capture, at the very mouth of the colony, was the most vivid proof of it.""",
            date=when(1762, 10), camera={"center": [124.2, 12.6], "zoom": 6.5},
            entities=[ent(*EAST_INDIES, show=True), ent("Manila", "Q1461", role="Britain occupied it in 1762")])
    st.state("sanbern-action", active=True, state="captured", by="eng")
    st.state("sanbern", active=True)

    st.step("monterey", "Monterey, a stop on the last leg", "1769 to 1794", """California had long been only a landmark on the galleons' homeward voyage. The first reason Spain explored it was to find way stations for ships worn out by months at sea. In 1769 the Portola expedition founded ports at San Diego and Monterey, which became the capital of Alta California. Between 1777 and 1794 the Crown ordered the galleon to call at Monterey, about two months and three weeks out from Manila, and some 40 days short of Acapulco. Before 1769 the stop had been occasional, after 1794 it was dropped.""",
            date=when(1777, end=(1794,)), camera={"center": [-120.0, 30.0], "zoom": 3.6},
            entities=[ent(*NEWSPAIN, show=True)])
    st.state("sanbern-action", active=False)
    st.state("monterey", active=True)
    st.state("route-e", line=chain(E1, E2, E3, [CATALINA, (-120.5, 35.0), MONTEREY]), active=True)
    st.put("galleon-e", start=[-140.0, 35.5], at=list(MONTEREY), move="sail", via=[(-128.0, 36.0)])
    conj(st)

    st.step("end", "Suppression and the last ship", "1813 to 1815", """Mexico's war of independence broke out in 1810 and cut the Acapulco end of the line. In 1813 the Cortes of Cadiz decreed the end of the route, and in 1814 Ferdinand VII ratified the dissolution. The last ship to reach Manila, the San Fernando or Magallanes, arrived empty, its cargo having been requisitioned in Mexico. The trade formally ended in 1815, a few years before Mexico gained independence in 1821. Madrid then governed the Philippines directly. Steamships and the Suez Canal later cut the passage from Spain to Manila to about 40 days.""",
            date=when(1813, end=(1815,)), camera={"center": [175.0, 18.0], "zoom": 2.0},
            entities=[ent("Mexican War of Independence", "Q68750", role="cut the route"), ent(*NEWSPAIN, show=True), ent(*EAST_INDIES, show=True)])
    st.hide("galleon-e")
    st.state("monterey", active=False)
    st.state("route-w", line=chain(W1, W2))
    st.put("galleon-w", start=list(ACAPULCO), at=list(CAVITE), move="sail", via=W1[1:] + W2[:-1])
    conj(st)

    features = [
        city("manila", MANILA, "Manila", name="Manila", qid="Q1461", kind="port"),
        city("acapulco", ACAPULCO, "Acapulco", name="Acapulco de Juárez", qid="Q81398", kind="port"),
        city("cebu", CEBU, "Cebu", name="Cebu", kind="port"),
        city("cavite", CAVITE, "Cavite shipyards", name="Cavite", qid="Q13785", kind="port"),
        city("guam", GUAM, "Marianas (Guam)", name="Mariana Islands", qid="Q153732", kind="port"),
        city("quanzhou", QUANZHOU, "Quanzhou", name="Quanzhou", qid="Q68695", kind="port"),
        city("mexico-city", MEXICO_CITY, "Mexico City", name="Mexico City", kind="market"),
        city("veracruz", VERACRUZ, "Veracruz", name="Veracruz", kind="port"),
        city("monterey", MONTEREY, "Monterey", name="Monterey", kind="port"),
        city("cabo", CABO, "Cabo San Lucas", name="Cabo San Lucas", kind="port"),
        city("sanbern", SAN_BERN, "San Bernardino Strait", kind="site"),
        site("sanbern-action", offset(SAN_BERN, east=15_000), "Action of 30 October 1762", "Action of 30 October 1762", None),
        site("san-diego", MANILA_BAY, "San Diego sunk, 1600", "Sinking of the San Diego", None),
        site("oregon-wreck", OREGON, "Beeswax wreck, c. 1693 (approx.)", "Beeswax wreck", None, conjectural=True),
        site("japan-wreck", JAPAN_WRECK, "San Felipe, 1596 (approx.)", "San Felipe wreck", None, conjectural=True),
        march("route-e", "Urdaneta's return route (tornaviaje)", sea_chain(E1, E2, E3, E4), route_kind="voyage"),
        march("route-w", "Westbound track, Acapulco to Manila", sea_chain(W1, W2), route_kind="trade"),
        march("lane-fujian", "Fujian to Manila lane", sea_chain(FUJIAN_LANE), route_kind="trade"),
        march("china-road", "The China Road", chain(CHINA_ROAD), route_kind="trade"),
    ]
    return st.doc(
        schema=3, slug="manila-galleon", kind="trade_route",
        entity={"name": "Manila galleon", "wikidata": "Q683846"},
        title="The Manila galleon, 1565-1815", date_label="1565–1815", year=1565,
        period={"start": {"year": 1565, "month": 6}, "end": {"year": 1815}},
        camera={"center": [170.0, 22.0], "zoom": 2.2},
        intro="""For two and a half centuries a Spanish ship crossed the Pacific every year, and sometimes two. The Manila galleons linked Acapulco in New Spain with Manila in the Philippines, and through Manila with the merchants of Fujian. The route was opened in 1565 when Andres de Urdaneta found the return passage that Spain had sought for forty years, climbing north on the Kuroshio to the westerlies. New World silver went west; Chinese silk and porcelain, Asian spices and many other goods came east and were carried across Mexico to the Atlantic. Galleons were built at Cavite, crewed largely by Filipinos, and hunted by English and Dutch raiders. This story follows the lane from its first crossing to the end of the trade in 1815.""",
        outcome="The route ran until 1815, a lifeline for Spain's Pacific colony and an early link between all the inhabited continents.",
        uncertainty="No source traces the sea tracks, so all of them are reconstructed from the named landmarks: the Cebu to San Bernardino Strait leg, the track north to 38 degrees and across, the California landfall to Acapulco, the westbound low-latitude track via Guam, the Fujian to Manila lane and the China Road line. The Oregon and Japan wreck positions, the Cavendish capture off Baja California and the Monterey call are approximate. The date of departure from Cebu is inferred from the 129-day passage ending on 8 October 1565.",
        legend=[{"swatch": "#1d4ed8", "label": "Eastbound return route (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Westbound and feeder lanes (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Wrecks, captures and sinkings", "style": "dot"}],
        sources=[{"title": "Manila galleon — Wikipedia", "url": "https://en.wikipedia.org/wiki/Manila_galleon", "kind": "web"}],
        sides=[{"id": "es", "name": "Spain", "color": "#b45309", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}},
               {"id": "eng", "name": "Raiders", "color": "#b91c1c"},
               {"id": "cn", "name": "Fujian merchants", "color": "#15803d"}],
        units=[{"id": "san-pedro", "side": "es", "kind": "ship", "label": "San Pedro (Urdaneta)"},
               {"id": "galleon-w", "side": "es", "kind": "merchant_ship", "label": "Galleon, westbound"},
               {"id": "galleon-e", "side": "es", "kind": "merchant_ship", "label": "Galleon, eastbound"},
               {"id": "cavendish", "side": "eng", "kind": "ship", "label": "Cavendish"},
               {"id": "junk", "side": "cn", "kind": "merchant_ship", "label": "Fujian junk"},
               {"id": "mules", "side": "es", "kind": "caravan", "label": "Mule trains"}],
        features=features,
    )
