"""The Manila galleon, 1565-1815 - map story builder (schema 3, trade_route).
Sources: the Wikipedia article "Manila galleon", read through `brief` and `research`.
Anchors: Manila, Acapulco, Guam, Cebu, Monterey, Cabo San Lucas, Cape Mendocino and the San Bernardino Strait from
P625/OSM points (brief and `places`). Reconstructed: every sea track (the article names landmarks, not tracks),
the Fujian-Manila lane, the China Road line, the Oregon wreck, the Japan wreck and the Santa Ana capture positions."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

ACAPULCO = (-99.887, 16.863)
MANILA = (120.977, 14.596)
CAVITE = (120.9, 14.483)        # Cavite City (Q1482) P625, the port of Cavite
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
SANTA_ANA = (-110.6, 22.5)      # conjectural: Santa Ana taken 1587 "off the coast of Baja California"

SPAIN = ("Spanish Empire", "Q80702")
NEWSPAIN = ("New Spain", "Q170603")
EAST_INDIES = ("Spanish East Indies", "Q910648")

# Eastbound (tornaviaje) legs: Cebu -> Kuroshio -> 38N -> California -> Acapulco
E1 = [CEBU, (124.15, 10.55), (124.2, 11.2), (124.25, 11.9), SAN_BERN, (127.0, 13.5)]
E2 = [(127.0, 13.5), (131.0, 22.0), (137.0, 30.5), (145.0, 36.0), (160.0, 38.0), (178.0, 38.0)]
E3 = [(-178.0, 38.0), (-160.0, 38.0), (-140.0, 35.5), CATALINA]
E4 = [CATALINA, (-117.6, 32.2), (-116.6, 30.3), (-115.6, 28.0), (-114.3, 26.4), (-112.7, 24.4), SANTA_ANA,
      (-109.9, 22.7), (-105.6, 21.4), (-106.0, 20.4), (-105.0, 18.9), (-103.0, 17.7), (-101.0, 17.0), ACAPULCO]
# Monterey call (1777-1794): in from the ocean, not back up from Catalina
E3M = [(-178.0, 38.0), (-160.0, 38.0), (-140.0, 35.5), (-128.0, 36.0), (-122.1, 36.7), MONTEREY]
# Westbound legs: Acapulco -> low latitudes -> Guam -> San Bernardino Strait -> Manila
W1 = [ACAPULCO, (-106.0, 14.5), (-125.0, 13.0), (-150.0, 13.0), (-170.0, 13.2), (-179.0, 13.3)]
W2 = [(179.0, 13.3), (165.0, 13.4), GUAM, (135.0, 12.9), (128.0, 12.7), SAN_BERN, (124.0, 12.47), (123.6, 12.78),
      (123.1, 12.62), (122.5, 12.85), (122.0, 13.05), (121.6, 13.3), (121.2, 13.52), (120.9, 13.58), (120.55, 13.7),
      (120.4, 14.1), (120.6, 14.32), CAVITE]
# Overland and Asian feeder lanes
CHINA_ROAD = [ACAPULCO, (-100.5, 17.6), (-99.9, 18.8), MEXICO_CITY, (-97.5, 19.0), VERACRUZ]
FUJIAN_LANE = [QUANZHOU, (119.6, 21.5), (119.9, 17.8), (119.5, 16.3), (119.7, 15.0), (120.35, 14.3), (120.6, 14.32), MANILA_BAY]


def build() -> dict:
    st = Story()

    st.step("tornaviaje", "Cebu, and a return nobody had found", "June 1565", """In 1565 Spain held a foothold in the Philippines but no way home. Magellan's crossing in 1521 had run with the trade winds, and later ships sent east from the islands, in 1529 and 1543, had failed to find a wind to carry them back. Miguel Lopez de Legazpi's expedition, sailing from New Spain in 1564, had set up a fortified settlement on Cebu and now needed a return track. The Augustinian navigator Andres de Urdaneta reasoned that the Pacific trade winds might move in a gyre, as the Atlantic winds did. On his advice the San Pedro left Cebu on 1 June 1565, a good time to catch the south-west monsoon and avoid the typhoons of later in the season.""",
            date=when(1565, 6), camera={"center": [135.0, 20.0], "zoom": 3.4},
            entities=[ent(*SPAIN, role="sponsor", show=True), ent(*EAST_INDIES, role="new colony", show=True),
                      ent("Andrés de Urdaneta", "Q316780", role="navigator"), ent("Ferdinand Magellan", "Q1496", role="first crossed westward, 1521")])
    st.state("route-e", active=True, line=chain(E1))
    st.state("cebu", active=True)
    st.state("manila", active=True)
    st.put("san-pedro", start=list(CEBU), at=list(E1[-1]), move="sail", via=E1[1:-1])
    conj(st)

    st.step("north-38", "North to the 38th parallel", "July to September 1565", """Instead of trying to sail east against the trade winds, Urdaneta turned north. Riding the Kuroshio, the warm current that flows north along the western side of the Pacific, the San Pedro climbed as far as the 38th parallel, level with the east coast of Japan, until it met the westerlies. These carried it across the north Pacific. The long crossing took a heavy toll on the crew. Alonso de Arellano, who had taken a more southerly route in a different ship, had already reached Mexico ahead of him, landing at Barra de Navidad in August.""",
            date=when(1565, 7, end=(1565, 9)), camera={"center": [175.0, 32.0], "zoom": 3.0},
            entities=[ent("Andrés de Urdaneta", "Q316780", role="navigator"), ent("Alonso de Arellano", "Q1350464", role="took the southerly route, arrived first"),
                      ent(*SPAIN, show=True)])
    st.state("route-e", line=chain(E1, E2, E3))
    st.put("san-pedro", at=[-140.0, 35.5], move="sail", via=E2[1:] + E3[:2])
    conj(st)
    st.note((165.0, 41.0), "About 38 degrees north", "label")

    st.step("landfall", "California coast and Acapulco", "September to October 1565", """The San Pedro sighted Santa Catalina Island off California on 18 September, then followed the shore south past the tip of Baja California and on to San Blas and Acapulco, where it arrived on 8 October 1565. The crossing had taken 129 days. The voyage settled the question that had defeated earlier expeditions: there was a loop, outward along low latitudes with the trade winds and home along high ones with the westerlies. Galleons sailed that loop until 1815, though by the 18th century navigators knew that a less northerly track was enough as they neared the American coast.""",
            date=when(1565, 9, end=(1565, 10)), camera={"center": [-115.0, 28.0], "zoom": 3.3},
            entities=[ent(*NEWSPAIN, role="eastern terminus", show=True), ent("Acapulco", "Q81398", role="port of arrival"),
                      ent("Andrés de Urdaneta", "Q316780", role="navigator")])
    st.state("route-e", line=chain(E1, E2, E3, E4))
    st.state("acapulco", active=True)
    st.put("san-pedro", at=list(ACAPULCO), move="sail", via=E4[:-1])
    conj(st)

    st.step("manila-terminus", "Manila becomes the western end", "1571", """In 1571 the Spaniards captured Maynila and renamed it Manila, which then became the seat of government in place of Cebu. The Chinese goods that fed the trade arrived there, and most galleons were built in the yards at Cavite on Manila Bay from Philippine hardwood, with Manila hemp for rigging. Crews were mostly Filipino. Spaniards, many of them Basque, held the officers' posts. The westbound track from Acapulco ran along the low latitudes, called at the Mariana Islands and threaded the San Bernardino Strait to anchor off Cavite by June or July, completing the annual circuit.""",
            date=when(1571), camera={"center": [175.0, 18.0], "zoom": 2.0},
            entities=[ent("Manila", "Q1461", role="western terminus", show=False), ent("Cavite City", "Q1482", role="shipyard and port"),
                      ent("Mariana Islands", "Q153732", role="watering stop"), ent(*EAST_INDIES, show=True)])
    st.hide("san-pedro")
    st.state("route-w", active=True, line=chain(W1, W2))
    st.state("cavite", active=True)
    st.state("guam", active=True)
    st.put("galleon-w", start=list(ACAPULCO), at=list(CAVITE), move="sail", via=W1[1:] + W2[:-1])
    conj(st)

    st.step("pirates", "Drake and Cavendish on the coast", "1587", """The galleons carried silver out and silk back, which made them targets. Francis Drake reached the California coast in 1579 after taking a Spanish ship bound for Manila, hoping to catch a returning galleon. He failed, but left an English claim somewhere on the northern coast, taken today to be Drakes Bay. In 1587 Thomas Cavendish was luckier and took the Santa Ana off Baja California. The Spaniards found Morro Bay that year and Drakes Bay and Monterey Bay in 1594. The galleons otherwise kept well offshore, and for two centuries none found the Golden Gate.""",
            date=when(1587), camera={"center": [-118.0, 31.0], "zoom": 4.0},
            entities=[ent(*NEWSPAIN, show=True)])
    st.hide("galleon-w")
    st.put("galleon-e", start=list(CATALINA), at=list(SANTA_ANA), move="sail", via=E4[1:6])
    conj(st)
    st.put("cavendish", start=[-111.8, 21.9], at=list(SANTA_ANA), move="attack")
    st.state("cabo", active=True)
    st.state("santa-ana", active=True, state="captured", by="eng")

    st.step("decree", "A monopoly, and the China supply", "1593", """Profits were so high that Seville merchants asked Philip II to shield the Casa de Contratacion's monopoly. A decree of 1593 limited sailings to two ships a year from either port, with one held in reserve at each end, and approved an armed escort. Cargoes still outran the rules through contraband and under-declared holds. Merchants from the Fujian coast, around Quanzhou and Yuegang, brought silk, porcelain, lacquer and spices to Manila and took payment in silver from New Spain and Potosi. At Acapulco, mule trains carried the goods along the China Road to Mexico City and on to Veracruz and the Spanish treasure fleet.""",
            date=when(1593), camera={"center": [0.0, 20.0], "zoom": 1.6},
            entities=[ent(*SPAIN, show=True), ent("Quanzhou", "Q68695", role="Fujian port feeding Manila"), ent("Habsburg Spain", "Q600093", role="Philip II's crown")])
    st.hide("galleon-e")
    st.hide("cavendish")
    st.state("cabo", active=False)
    st.state("santa-ana", active=False)
    st.state("lane-fujian", active=True, line=chain(FUJIAN_LANE))
    st.state("china-road", active=True, line=chain(CHINA_ROAD))
    st.state("quanzhou", active=True)
    st.state("mexico-city", active=True)
    st.state("veracruz", active=True)
    st.put("junk", start=list(QUANZHOU), at=list(MANILA_BAY), move="trade", via=FUJIAN_LANE[1:-1])
    st.put("mules", start=list(ACAPULCO), at=list(VERACRUZ), move="trade", via=CHINA_ROAD[1:-1])
    conj(st)

    st.step("wrecks", "Wrecks from the Philippines to Oregon", "1596 to 1693", """The crossing was dangerous. Between 1576 and 1798 twenty galleons were lost inside the Philippine archipelago alone, and in 1596 the San Felipe was wrecked in Japan. Overloaded holds, with goods on deck and barges in tow, slowed ships and raised the odds of disaster. Around 1693 a galleon, probably the Santo Cristo de Burgos, is believed to have broken up on the Oregon coast, the so-called Beeswax wreck, remembered in the oral histories of the Tillamook and Clatsop. A Hawaiian oral tradition tells of a ship named the Konaliloha, believed to be a Manila galleon, wrecked off the west coast of Hawaii Island sometime in the 16th century, whose survivors married into Hawaiian families.""",
            date=when(1596, end=(1693,)), camera={"center": [-150.0, 42.0], "zoom": 2.6},
            entities=[ent(*SPAIN, show=True)])
    st.hide("junk")
    st.hide("mules")
    st.state("lane-fujian", active=False)
    st.state("china-road", active=False)
    st.state("oregon-wreck", active=True, state="destroyed")
    st.state("japan-wreck", active=True, state="destroyed")

    st.step("san-diego", "Van Noort at Manila Bay", "December 1600", """War reached the Philippines end of the route too. The Dutch captain Olivier van Noort, who had sailed through the Strait of Magellan, berthed his two remaining ships near Corregidor Island at Manila Bay in November and December 1600 and attacked Spanish ships on the route to and from Manila. In the naval combat of Fortune Island on 14 December 1600 the Spanish lost their flagship, the galleon San Diego, but captured the Dutch Eendracht, and Van Noort had to leave the Philippines. Of the 108 vessels that served as Manila galleons between 1565 and 1815, 26 were captured or sunk by an enemy in wartime.""",
            date=when(1600, 12), camera={"center": [121.0, 14.5], "zoom": 6.0},
            entities=[ent("Manila", "Q1461", role="Spanish capital"), ent("Manila Bay", "Q676154", role="site of the sinking"),
                      ent("Olivier van Noort", "Q962732", role="Dutch commander"), ent(*EAST_INDIES, show=True)])
    st.state("oregon-wreck", active=False)
    st.state("japan-wreck", active=False)
    st.state("san-diego", active=True, state="destroyed")

    st.step("anson", "Rogers, Anson and the registered ships", "1709 to 1743", """British raiders took up the hunt in the 18th century. Woodes Rogers captured the Nuestra Senora de la Encarnacion in 1709, and in 1743 George Anson took the Nuestra Senora de la Covadonga. In 1740 the Spanish crown, as part of the Bourbon Reforms, began allowing registered ships, the navios de registro, to sail alone outside the galleon convoy; they were more efficient and better able to avoid capture by the Royal Navy, though they did not at once replace the galleon system.""",
            date=when(1709, end=(1743,)), camera={"center": [175.0, 25.0], "zoom": 2.0},
            entities=[ent(*SPAIN, show=True)])
    st.state("san-diego", active=False)
    st.state("route-e", line=chain(E1, E2, E3, E4))
    st.put("galleon-e", at=list(CABO))
    st.hide("galleon-e")

    st.step("strait-1762", "The action in the San Bernardino Strait", "30 October 1762", """During the Seven Years' War a British expeditionary force captured Manila in October 1762. The Nuestra Senora de la Santisima Trinidad, at the time the largest Manila galleon ever built, had left Cavite for Acapulco on 3 September, her crew unaware that Spain and Britain were at war. Contrary winds held her in the San Bernardino Strait until late September, and a storm on the night of 2 to 3 October brought down her fore and main masts, so she turned back for Cavite. On 30 October, as she passed through the strait, HMS Panther under Hyde Parker and the frigate HMS Argo under Richard King caught her. Dismasted and overcrowded, with nearly 800 people aboard, she resisted for two hours and then surrendered. The Spanish lost 18 killed, 10 wounded and 750 captured, the British 35 killed and 37 wounded.""",
            date=when(1762, 10), camera={"center": [124.2, 12.6], "zoom": 6.5},
            entities=[ent("Action of 30 October 1762", "Q4677343", role="the capture"), ent(*EAST_INDIES, show=True),
                      ent("Manila", "Q1461", role="Britain occupied it in 1762")])
    st.state("sanbern-action", active=True, state="captured", by="eng")
    st.state("sanbern", active=True)

    st.step("monterey", "Monterey, a stop on the last leg", "1769 to 1794", """California had long been only a landmark on the galleons' homeward voyage. The first reason Spain explored it was to find way stations for ships worn out by months at sea. In 1769 the Portola expedition founded ports at San Diego and Monterey, which became the capital of Alta California. Between 1777 and 1794 the Crown ordered the galleon to call at Monterey, about two months and three weeks out from Manila, and some 40 days short of Acapulco. Galleons had stopped there before 1769 too, but the calls became regular only under that order.""",
            date=when(1777, end=(1794,)), camera={"center": [-120.0, 30.0], "zoom": 3.6},
            entities=[ent(*NEWSPAIN, show=True)])
    st.state("sanbern-action", active=False)
    st.state("monterey", active=True)
    st.state("route-e", line=chain(E1, E2, E3M), active=True)
    st.put("galleon-e", start=[-140.0, 35.5], at=list(MONTEREY), move="sail", via=E3M[3:-1])
    conj(st)

    st.step("end", "Suppression and the last ship", "1813 to 1815", """Mexico's war of independence broke out in 1810, and insurgents under Jose Maria Morelos took the port of Acapulco. In 1813 the Cortes of Cadiz decreed the end of the route, and the following year, with the end of the Peninsular War, Ferdinand VII ratified the dissolution. The last ship to reach Manila, the San Fernando or Magallanes, arrived empty, its cargo having been requisitioned in Mexico. The trade formally ended in 1815, a few years before Mexico gained independence in 1821. Madrid then governed the Philippines directly. Steamships and the Suez Canal later cut the passage from Spain to the Philippines to about 40 days.""",
            date=when(1813, end=(1815,)), camera={"center": [175.0, 18.0], "zoom": 2.0},
            entities=[ent("Mexican War of Independence", "Q68750", role="war in New Spain"),
                      ent(*NEWSPAIN, show=True), ent(*EAST_INDIES, show=True)])
    st.hide("galleon-e")
    st.state("monterey", active=False)
    st.state("route-e", line=chain(E1, E2, E3, E4))
    st.state("route-w", line=chain(W1, W2))
    st.put("galleon-w", start=list(ACAPULCO), at=list(CAVITE), move="sail", via=W1[1:] + W2[:-1])
    conj(st)

    features = [
        city("manila", MANILA, "Manila", name="Manila", qid="Q1461", kind="port"),
        city("acapulco", ACAPULCO, "Acapulco", name="Acapulco de Juárez", qid="Q81398", kind="port"),
        city("cebu", CEBU, "Cebu", name="Cebu", kind="port"),
        city("cavite", CAVITE, "Cavite shipyards", name="Cavite City", qid="Q1482", kind="port"),
        city("guam", GUAM, "Marianas (Guam)", name="Mariana Islands", qid="Q153732", kind="port"),
        city("quanzhou", QUANZHOU, "Quanzhou", name="Quanzhou", qid="Q68695", kind="port"),
        city("mexico-city", MEXICO_CITY, "Mexico City", name="Mexico City", kind="market"),
        city("veracruz", VERACRUZ, "Veracruz", name="Veracruz", kind="port"),
        city("monterey", MONTEREY, "Monterey", name="Monterey", kind="port"),
        city("cabo", CABO, "Cabo San Lucas", name="Cabo San Lucas", kind="port"),
        city("sanbern", SAN_BERN, "San Bernardino Strait", kind="site"),
        site("sanbern-action", offset(SAN_BERN, east=15_000), "Action of 30 October 1762", "Action of 30 October 1762", "Q4677343"),
        site("santa-ana", SANTA_ANA, "Santa Ana taken, 1587 (approx.)", "Capture of the Santa Ana", None, conjectural=True),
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
        intro="""For two and a half centuries a Spanish ship crossed the Pacific every year, and sometimes two. The Manila galleons linked Acapulco in New Spain with Manila in the Philippines, and through Manila with the merchants of Fujian. The route was opened in 1565 when Andres de Urdaneta found the return passage that earlier Spanish expeditions had failed to find, climbing north on the Kuroshio to the westerlies. New World silver went west; Chinese silk and porcelain, Asian spices and many other goods came east and were carried across Mexico to the Atlantic. Most galleons were built at Cavite, crewed largely by Filipinos, and hunted by English and Dutch raiders. This story follows the lane from its first crossing to the end of the trade in 1815.""",
        outcome="The route ran until 1815, the main link between the Philippines and Mexico City, and an early instance of a trade connecting all the world's continents.",
        uncertainty="The sea tracks are reconstructed from the named landmarks: the Cebu to San Bernardino Strait leg, the track north to 38 degrees and across, the California landfall to Acapulco, the westbound low-latitude track via Guam, the Fujian to Manila lane and the China Road line. The Oregon and Japan wreck positions, the Cavendish capture off Baja California and the Monterey call are approximate. Accounts of the San Pedro differ: one has Urdaneta commanding the ship; another names Legazpi's seventeen-year-old grandson, Felipe de Salcedo, as commander, with Urdaneta as chief advisor. One says most of the crew died on the voyage, for which they had not been sufficiently provisioned; the other says the ship carried food and water for up to nine months, and that on arrival most of the crew had scurvy and only 18 were strong enough to sail her. The San Diego is recorded as sunk in Manila Bay, in a battle named after Fortune Island. Records credit the 1762 capture of the Nuestra Senora de la Santisima Trinidad both to HMS Panther and HMS Argo and, separately, to Samuel Cornish; whether these describe one capture or two is unclear. The action is described as fought in the San Bernardino Strait, and also as starting there and ending off the coast of Cavite. Manila's capture is dated to October 1762, though one account has it falling just as the Trinidad left port in early September.",
        legend=[{"swatch": "#1d4ed8", "label": "Eastbound return route (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Westbound and feeder lanes (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Wrecks, captures and sinkings", "style": "dot"}],
        sources=[{"title": "Manila galleon — Wikipedia", "url": "https://en.wikipedia.org/wiki/Manila_galleon", "kind": "web"},
                 {"title": "Andrés de Urdaneta — Wikipedia", "url": "https://en.wikipedia.org/wiki/Andr%C3%A9s_de_Urdaneta", "kind": "web"},
                 {"title": "Spanish East Indies — Wikipedia", "url": "https://en.wikipedia.org/wiki/Spanish_East_Indies", "kind": "web"},
                 {"title": "Olivier van Noort — Wikipedia", "url": "https://en.wikipedia.org/wiki/Olivier_van_Noort", "kind": "web"},
                 {"title": "Action of 30 October 1762 — Wikipedia", "url": "https://en.wikipedia.org/wiki/Action_of_30_October_1762", "kind": "web"},
                 {"title": "Mexican War of Independence — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mexican_War_of_Independence", "kind": "web"},
                 {"title": "Kuroshio Current — Wikipedia", "url": "https://en.wikipedia.org/wiki/Kuroshio_Current", "kind": "web"}],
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
