"""Portuguese Empire, 1415-1600: from Ceuta to Goa, Malacca and Macau — map story builder (schema 3, expansion).

Sources: Wikipedia articles Portuguese Empire (Q200464) and Conquest of Ceuta (Q2888296), read through
brief and research. Anchors: towns from OSM/Wikidata points (places); Ceuta battle P625.
Reconstructed (conjectural): every sailing route, which follows the coasts and capes the article names;
Goa and Cape Verde points; the Brazilian landfall; the trading-post network is an illustration, not a survey.

SUPPORT:
ceuta: Conquest of Ceuta > lead, Background, Itinerary of the Portuguese fleet; Portuguese Empire > lead, Origins (1139-1415)
atlantic: Portuguese Empire > Initial African coastline excursions
gold-coast: Portuguese Empire > Initial African coastline excursions
cape-route: Portuguese Empire > Initial African coastline excursions
da-gama: Portuguese Empire > Treaty of Tordesillas (1494); Portuguese Empire > The Portuguese enter the Indian Ocean
cabral-india: Portuguese Empire > The Portuguese enter the Indian Ocean
red-sea-gate: Portuguese Empire > The Portuguese enter the Indian Ocean
goa-malacca: Portuguese Empire > Goa, Malacca and Southeast Asia
spice-islands: Portuguese Empire > Goa, Malacca and Southeast Asia; Portuguese Empire > Spice Islands (Moluccas) and Treaty of Zaragoza
china: Portuguese Empire > China and Japan
gulf-gujarat: Portuguese Empire > South Asia, Persian Gulf and Red Sea
africa-inland: Portuguese Empire > Sub-Saharan Africa; Portuguese Empire > South Asia, Persian Gulf and Red Sea (Mozambique Island)
brazil: Portuguese Empire > Brazil
nagasaki: Portuguese Empire > lead; Portuguese Empire > China and Japan; Portuguese Empire > Missionary expeditions
iberian-union: Portuguese Empire > Iberian Union, Protestant rivalry, and colonial stasis (1580-1663)
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

LISBON = (-9.139, 38.722)
CEUTA = (-5.356, 35.894)
FUNCHAL = (-16.909, 32.650)
ARGUIN = (-16.463, 20.594)
CAPEVERDE = (-23.6, 15.0)
ELMINA = (-1.351, 5.086)
LUANDA = (13.244, -8.827)
CAPE_GH = (18.474, -34.357)
MOZ = (40.732, -15.038)
CALICUT = (75.775, 11.245)
KOCHI = (76.244, 9.968)
SOCOTRA = (53.893, 12.507)
DIU = (70.985, 20.714)
GOA = (73.91, 15.50)
MALACCA = (102.249, 2.194)
TERNATE = (127.383, 0.785)
MACAU = (113.538, 22.190)
HORMUZ = (56.464, 27.068)
SALVADOR = (-38.481, -12.982)
NAGASAKI = (129.878, 32.750)
BRAZIL_LAND = (-39.0, -16.4)
MOMBASA = (39.667, -4.051)

POL = ("Kingdom of Portugal", "Q45670")

L_CEUTA = [LISBON, (-10.2, 36.9), (-7.5, 35.9), (-5.65, 35.93), (-5.4, 35.92)]
A1 = [LISBON, (-10.3, 36.8), (-13.0, 34.0), (-17.0, 32.2)]
A2 = [(-17.0, 32.2), (-19.0, 28.0), (-16.5, 26.0), (-17.3, 21.3), (-17.2, 20.3), (-16.7, 20.6)]
A3 = [(-16.7, 20.6), (-17.8, 14.7), (-23.0, 14.7)]
G1 = [(-23.0, 14.7), (-17.5, 9.5), (-11.5, 4.5), (-6.0, 4.0), (-1.4, 4.7)]
D1 = [(-1.4, 4.7), (3.0, 3.0), (5.0, -1.0), (8.0, -3.5), (11.0, -6.0)]
D2 = [(11.0, -6.0), (10.0, -12.0), (10.5, -20.0), (12.5, -21.8)]
D3 = [(12.5, -21.8), (13.0, -28.0), (16.5, -35.0), (18.3, -35.2), (20.0, -35.5), (25.0, -35.0), (27.4, -34.2)]
GAMA1 = [LISBON, (-11.0, 34.0), (-19.5, 30.0), (-21.0, 22.0), CAPEVERDE, (-20.0, -20.0), (0.0, -32.0), (16.5, -35.0), (18.3, -35.2)]
GAMA2 = [(18.3, -35.2), (20.0, -35.5), (27.5, -34.2), (34.0, -27.0), (37.5, -22.5), (41.5, -15.5), (42.0, -8.0), (41.5, -3.5)]
GAMA3 = [(41.5, -3.5), (50.0, 0.0), (65.0, 6.0), (74.5, 10.5), (75.4, 11.25)]
CAB1 = [LISBON, (-11.0, 34.0), (-19.5, 30.0), (-21.0, 22.0), CAPEVERDE, (-30.0, 0.0), (-30.0, -8.0), (-33.0, -12.0), (-36.0, -15.5), (-38.3, -16.5)]
IND1 = [(75.4, 11.25), KOCHI]
SOC1 = [(42.0, -2.5), (47.5, 3.0), (51.8, 9.5), (51.8, 12.0), (52.6, 12.7), (53.4, 12.85), (54.0, 12.75)]
SOC2 = [(54.0, 12.75), (58.0, 18.0), (59.9, 22.4), (58.8, 23.7)]
GM1 = [(73.5, 15.4), (73.0, 11.0), (77.4, 7.3), (80.6, 5.2), (88.0, 5.0), (94.5, 6.5), (97.5, 5.6), (99.5, 3.5), (101.9, 2.0)]
SP1 = [(102.0, 2.0), (103.2, 1.25), (103.9, 1.12), (104.6, 1.25), (107.2, -1.5), (107.2, -2.8), (108.3, -4.2), (112.0, -5.5), (118.5, -6.5), (122.0, -5.0), (125.0, -3.0), (127.0, 0.5)]
CH1 = [(102.0, 2.0), (103.2, 1.25), (103.9, 1.12), (104.6, 1.25), (105.5, 3.5), (109.0, 9.0), (111.0, 12.0), (112.5, 17.0), (113.0, 20.8), (113.7, 21.9)]
GU1 = [(73.5, 15.4), (72.0, 19.0), (62.0, 23.0), (59.8, 22.4), (58.5, 24.3), (57.2, 26.0), (56.6, 26.9)]
BR1 = [LISBON, (-20.0, 25.0), (-28.0, 5.0), (-33.0, -8.0), (-38.2, -13.1)]
NG1 = [(113.7, 21.9), (114.5, 21.4), (118.0, 22.3), (119.5, 24.5), (123.0, 30.0), (128.5, 32.0), (129.6, 32.55)]


def build() -> dict:
    st = Story()

    st.step("ceuta", "Ceuta taken, 1415", "August 1415",
            """King John I led a Portuguese force against Ceuta, the North African port held by the Marinid Sultanate, and took the city on 21 August 1415 after a carefully prepared assault. The conquest is the date the Portuguese Empire counts as its start. Portugal had completed its own reconquest of Moorish territory in 1249, and Ceuta, on the Strait of Gibraltar, gave it a foothold in North Africa. The city proved costly to defend, and the trans-Saharan caravans shifted their routes to bypass it. Ceuta stayed Portuguese until it passed to Spain in 1668.""",
            date=when(1415, 8), camera={"center": [-7.5, 36.8], "zoom": 5.2},
            entities=[ent(*POL, role="conqueror", show=True), ent("Conquest of Ceuta", "Q2888296", role="opening act", show=False)])
    st.state("ceuta", active=True, state="captured", by="p")
    st.state("lisbon", active=True)
    st.state("r-ceuta", active=True, line=chain(L_CEUTA))
    st.put("ceuta-fleet", start=list(LISBON), at=[-5.65, 35.93], move="sail", via=L_CEUTA[1:-1])
    conj(st)

    st.step("atlantic", "Islands and the Saharan coast", "1418–1462",
            """From 1418 Portuguese captains probed the Atlantic. Gil Eanes rounded Cape Bojador in 1434, breaking the fear that ships could not return from beyond it, and caravels let crews push on at an average of about a degree of latitude a year. In 1445 they reached Senegal and the Cape Verde peninsula, and the first overseas feitoria, a trade post meant to draw Muslim traders, was set up on the island of Arguin. Sugarcane growing on Madeira expanded from 1455, and the Cape Verde Islands were found in 1456 and settled in 1462. Papal bulls of 1452 and 1455 backed Portugal's monopoly.""",
            date=when(1418, end=(1462, 12)), camera={"center": [-16.0, 26.0], "zoom": 4.0},
            entities=[ent(*POL, show=True), ent("Madeira Island", "Q30188", role="sugar island")])
    st.hide("ceuta-fleet")
    st.state("funchal", active=True, state="founded")
    st.state("arguin", active=True, state="founded")
    st.state("capeverde", active=True, state="founded")
    st.state("r-atl", active=True, line=chain(A1, A2, A3))
    st.put("explorers", start=list(LISBON), at=[-23.0, 14.7], move="sail", via=(A1 + A2 + A3)[1:-1])
    conj(st)

    st.step("gold-coast", "Gold at Elmina", "1469–1481",
            """In 1469 King Afonso V gave the merchant Fernão Gomes a monopoly of part of the Gulf of Guinea in return for exploring the coast. His men found the gold trade at a port they called Mina and set up a trading post, and the islands of São Tomé and Príncipe were found as well. A large Castilian fleet that tried to seize the trade was beaten in the Battle of Guinea in 1478. In 1481 the newly crowned John II ordered São Jorge da Mina built to guard the trade, which was held again as a royal monopoly. The equator had been crossed by Gomes's captains in 1473.""",
            date=when(1469, end=(1481, 12)), camera={"center": [-6.0, 5.0], "zoom": 4.6},
            entities=[ent(*POL, show=True)])
    st.state("elmina", active=True, state="founded")
    st.state("r-atl", line=chain(A1, A2, A3, G1))
    st.put("explorers", at=[-1.4, 4.7], move="sail", via=G1[:-1])
    conj(st)

    st.step("cape-route", "Congo, Cape Cross and the Cape", "1482–1488",
            """Diogo Cão reached the Congo River in 1482 and met the Kingdom of Kongo, which soon developed friendly relations with Portugal. On his 1485–86 expedition he went on to Cape Cross in present-day Namibia. In 1488 Bartolomeu Dias rounded the southern tip of Africa and reached the Great Fish River, disproving the old view from Ptolemy that the Indian Ocean was closed by land. Along the way the Portuguese left padrões, stone crosses carved with the royal arms, to mark claims, and from their forts and posts they traded in gold and slaves. For over a century Portugal held a virtual monopoly on the African seaborne slave trade, and most of the enslaved people it imported were brought to Lisbon.""",
            date=when(1482, end=(1488, 12)), camera={"center": [10.0, -18.0], "zoom": 3.4},
            entities=[ent(*POL, show=True), ent("Bartolomeu Dias", "Q130377", role="rounded the southern cape")])
    st.state("r-atl", line=chain(A1, A2, A3, G1, D1, D2, D3))
    st.put("explorers", at=[27.4, -34.2], move="sail", via=(D1 + D2 + D3)[1:-1])
    conj(st)

    st.step("da-gama", "Tordesillas and da Gama to Calicut", "1494–1498",
            """Columbus's 1492 landfall for Spain led to a dispute settled in 1494 at Tordesillas, which divided the world outside Europe between Portugal and Castile along a meridian 370 leagues west of the Cape Verde islands. Three years later Vasco da Gama's squadron left Portugal, rounded the Cape and followed the East African coast, where a local pilot was taken on board and guided the ships across the Indian Ocean. They reached Calicut, capital of the Zamorin's kingdom in south-western India, in May 1498, the first ocean link between Europe and India.""",
            date=when(1494, 6, end=(1498, 5)), camera={"center": [30.0, -5.0], "zoom": 2.5},
            entities=[ent(*POL, show=True), ent("Treaty of Tordesillas", "Q180897", role="divided the world"),
                      ent("Crown of Castile", "Q217196", role="Portugal's partner in the treaty"),
                      ent("Vasco da Gama", "Q7328", role="captain-major")])
    st.hide("explorers")
    st.state("calicut", active=True)
    st.state("r-gama", active=True, line=chain(GAMA1, GAMA2, GAMA3))
    st.put("gama", start=list(LISBON), at=[75.4, 11.25], move="sail", via=(GAMA1 + GAMA2 + GAMA3)[1:-1])
    conj(st)

    st.step("cabral-india", "Cabral, Brazil and the first Indian posts", "1500–1505",
            """Pedro Álvares Cabral's 1500 fleet, bound for India, followed da Gama's south-westerly course across the Atlantic and made landfall on the Brazilian coast, probably by accident, though some have suspected the Portuguese already knew the land lay on their side of the Tordesillas line. Brazil's early trade was in brazilwood. In India the Portuguese profited from the rivalry between the ruler of Kochi and the Zamorin of Calicut, built Fort Immanuel at Kochi, and founded posts at Quilon and Cannanore. In 1502 the cartaz licensing system began, and in 1505 Francisco de Almeida became the first viceroy of Portuguese India.""",
            date=when(1500, end=(1505, 12)), camera={"center": [10.0, 5.0], "zoom": 1.9},
            entities=[ent(*POL, show=True), ent("Pedro Álvares Cabral", "Q174432", role="commander of the second India fleet")])
    st.hide("gama")
    st.state("calicut", state="contested")
    st.state("kochi", active=True, state="founded")
    st.state("brazil-land", active=True, state="founded")
    st.state("r-cabral", active=True, line=chain(CAB1))
    st.put("cabral", start=list(LISBON), at=[-38.3, -16.5], move="sail", via=CAB1[1:-1])
    conj(st)
    st.note((-38.7, -16.9), "Landfall, 1500", "event")

    st.step("red-sea-gate", "Socotra, Muscat and Diu", "1506–1509",
            """A fleet under Tristão da Cunha and Afonso de Albuquerque took Socotra at the entrance of the Red Sea in 1506 and Muscat in 1507; having failed to take Hormuz, they turned to a strategy of closing off commerce to and from the Indian Ocean. Mamluk and Gujarati forces attacked the Portuguese in the harbour of Chaul, killing Almeida's son, and in 1509 Almeida destroyed the Mamluk and Gujarati fleets in the sea Battle of Diu. Almeida had meanwhile refused to hand the governorship to Albuquerque and held him under house arrest until 1509.""",
            date=when(1506, end=(1509, 12)), camera={"center": [60.0, 10.0], "zoom": 3.6},
            entities=[ent(*POL, show=True)])
    st.hide("cabral")
    st.state("socotra", active=True, state="captured", by="p")
    st.state("diu", active=True, state="contested")
    st.state("r-gate", active=True, line=chain(SOC1, SOC2))
    st.put("india-fleet", start=list(SOC1[0]), at=[58.8, 23.7], move="sail", via=(SOC1 + SOC2)[1:-1])
    conj(st)

    st.step("goa-malacca", "Goa and Malacca", "1510–1511",
            """By the end of 1509 Albuquerque had become viceroy of the East Indies, and his first objective was Goa, strategically placed between Kerala and Gujarat; Old Goa became his capital. He took the city from the Bijapur Sultanate in 1510; it was retaken by Bijapur, and on 25 November, helped by the privateer Timoji, he recaptured it. Goa gained the first Portuguese mint in India. In April 1511 he sailed for Malacca, the largest spice market of the day, and held it by July 1511. A Famosa, a strong gate, was built, and from there Albuquerque sent Duarte Fernandes to Siam and António de Abreu and Francisco Serrão, with Magellan, to explore the Indonesian archipelago.""",
            date=when(1510, end=(1511, 7)), camera={"center": [88.0, 9.0], "zoom": 3.4},
            entities=[ent(*POL, show=True)])
    st.hide("india-fleet")
    st.state("goa", active=True, state="captured", by="p")
    st.state("malacca", active=True, state="captured", by="p")
    st.state("r-gm", active=True, line=chain(GM1))
    st.put("albuquerque", start=list(GOA), at=[101.9, 2.0], move="sail", via=GM1[:-1])
    conj(st)

    st.step("spice-islands", "The Spice Islands", "1512–1529",
            """The Portuguese pushed on south and east of Malacca: Timor was found in 1512, Jorge de Meneses reached New Guinea in 1526, and the Portuguese were established on Ternate in the Moluccas. In 1525 Spain sent García Jofre de Loaísa's expedition, which docked at Tidore, claiming the islands lay in Charles V's half under Tordesillas, which set no eastern limit. Conflict with the Portuguese on nearby Ternate led to nearly a decade of skirmishes, and a resolution came with the Treaty of Zaragoza in 1529, which gave the Moluccas to Portugal and the Philippines to Spain. Trade with Brunei began regularly in 1530.""",
            date=when(1512, end=(1529, 12)), camera={"center": [115.0, -2.0], "zoom": 3.6},
            entities=[ent(*POL, show=True)])
    st.hide("albuquerque")
    st.state("ternate", active=True, state="founded")
    st.state("r-spice", active=True, line=chain(SP1))
    st.put("spice-ship", start=list(MALACCA), at=[127.0, 0.5], move="sail", via=SP1[:-1])
    conj(st)

    st.step("china", "China and the road to Macau", "1514–1557",
            """Albuquerque sent Rafael Perestrello to China in 1514 to open trade, and Jorge Álvares was the first European to reach China by sea. Early attempts to win posts by force failed against the Ming: the Portuguese were beaten at Tunmen in Tamão and lost ships in 1521 and 1548. Simão de Andrade, raiding Chinese shipping from a fort on Tamao island, soured relations, and a Chinese squadron drove the Portuguese away and reclaimed the island. Later, shielding Chinese junks and trading cautiously, they won a Luso-Chinese agreement in 1554 and rented a site at Macau for an annual payment in silver taels. In 1557 the authorities allowed settlement there, as a warehouse linking China, Japan, Goa and Europe.""",
            date=when(1514, end=(1557, 12)), camera={"center": [108.0, 12.0], "zoom": 3.6},
            entities=[ent(*POL, show=True), ent("Portuguese Macau", "Q3916279", role="trading post from 1557")])
    st.hide("spice-ship")
    st.state("macau", active=True, state="founded")
    st.state("r-china", active=True, line=chain(CH1))
    st.put("china-ship", start=list(MALACCA), at=[113.7, 21.9], move="trade", via=CH1[:-1])
    conj(st)

    st.step("gulf-gujarat", "Hormuz, Bahrain and Diu", "1515–1546",
            """Albuquerque took Hormuz at the head of the Persian Gulf in 1515 and made it a vassal state; Aden resisted him that year and his successor Lopo Soares de Albergaria in 1516. In 1521 a force under António Correia captured Bahrain, defeating the Jabrid king Muqrin ibn Zamil. In 1534 Gujarat, pressed by the Mughals, signed the Treaty of Bassein, ceding Daman, Diu, Mumbai and Bassein, and a later treaty allowed a fort at Diu. Gujarat and the Ottomans besieged Diu in 1538 and 1546 and failed both times, though the Ottomans repelled Portuguese attacks in the Red Sea in 1541 and the northern Gulf in 1546 and 1552.""",
            date=when(1515, end=(1546, 12)), camera={"center": [64.0, 22.0], "zoom": 3.6},
            entities=[ent(*POL, show=True)])
    st.hide("china-ship")
    st.state("hormuz", active=True, state="captured", by="p")
    st.state("diu", state="captured", by="p")
    st.state("r-gulf", active=True, line=chain(GU1))
    st.put("gulf-fleet", start=list(GOA), at=[56.6, 26.9], move="sail", via=GU1[:-1])
    conj(st)

    st.step("africa-inland", "Ethiopia, Kongo and Angola", "1520–1579",
            """In 1520 a Portuguese embassy under Rodrigo de Lima reached Ethiopia, which the Portuguese, then searching for Prester John, soon took to be his land. After Adal defeated the Ethiopians at Shimbra Kure in 1529, Portuguese soldiers and muskets helped King Gelawdewos, and the joint Adal-Ottoman force withdrew after Ahmad ibn Ibrahim al-Ghazi died at Wayna Daga in 1543. On the west coast, growing slave trading with Ndongo strained relations between Kongo and the Portuguese; when the Jaga attacked Kongo in 1568 the Portuguese helped defeat them, Kongo allowed settlement on Luanda Island, and Paulo Dias de Novais founded Luanda in 1576. On the east coast the island of Mozambique, on the route from Lisbon to Goa, became a strategic port with Fort São Sebastião, and on the Zambezi the Crown leased estates to prazeiros. In 1579 Ndongo's ruler massacred Portuguese and Kongolese at Kabasa.""",
            date=when(1520, end=(1579, 12)), camera={"center": [24.0, -6.0], "zoom": 3.4},
            entities=[ent(*POL, show=True)])
    st.hide("gulf-fleet")
    st.state("luanda", active=True, state="founded")
    st.state("moz", active=True, state="held")

    st.step("brazil", "Captaincies and the Governor-General", "1531–1567",
            """To stop French brazilwood smuggling, John III sent Martim Afonso de Sousa in 1531, and São Vicente was founded in 1532. Fifteen hereditary captaincies were decreed that September; only Pernambuco and São Vicente prospered, both on sugar. In 1548 the king created a General Government, and in 1549 Tomé de Sousa founded Salvador on the Bay of All Saints, bringing an expedition of about 1,000 people with six Jesuits. Mem de Sá expelled the French from France Antarctique by 1560, destroyed it at Guanabara Bay in 1565–67, and with his nephew Estácio de Sá founded Rio de Janeiro in 1567.""",
            date=when(1531, end=(1567, 12)), camera={"center": [-35.0, -12.0], "zoom": 3.8},
            entities=[ent(*POL, show=True), ent("John III of Portugal", "Q216789", role="king who organised the colony")])
    st.state("salvador", active=True, state="founded")
    st.state("r-brazil", active=True, line=chain(BR1))
    st.put("brazil-fleet", start=list(LISBON), at=[-38.2, -13.1], move="sail", via=BR1[1:-1])
    conj(st)

    st.step("nagasaki", "A chain from Lisbon to Nagasaki", "1571",
            """By 1571 a string of naval outposts stretched from Lisbon along the coasts of Africa, the Middle East and South Asia to Nagasaki. Macau, rented from the Ming, became a warehouse for trade among China, Japan, Goa and Europe; in the 1554 agreement the Portuguese had presented themselves to the Chinese under the name Portuguese rather than Franks. By 1570 they had bought part of a Japanese port and founded a small part of the city of Nagasaki, which became the major trading port in Japan in the triangular trade with China and Europe.""",
            date=when(1571), camera={"center": [100.0, 20.0], "zoom": 2.1},
            entities=[ent(*POL, show=True), ent("Nagasaki", "Q38234", role="eastern end of the chain")])
    st.hide("brazil-fleet")
    st.state("nagasaki", active=True, state="founded")
    st.state("r-nagasaki", active=True, line=chain(NG1))
    st.put("japan-ship", start=list(MACAU), at=[129.6, 32.55], move="trade", via=NG1[1:-1])
    conj(st)

    st.step("iberian-union", "Under the Spanish crown", "1580–1600",
            """King Sebastian's death in 1578 at Alcácer Quibir in Morocco led to a succession crisis, and in 1580 Philip II of Spain invaded Portugal. At the Cortes of Tomar in 1581 he became Philip I of Portugal and promised to keep the two empires legally separate. Every colony accepted this except the Azores, which backed the rival claimant António until Spanish forces captured the islands in 1583. The union dragged Portugal into Spain's wars with England, France and the Dutch; in 1592 an English fleet seized the carrack Madre de Deus off the Azores, a prize that sharpened English interest in the East.""",
            date=when(1580, end=(1600, 12)), camera={"center": [10.0, 20.0], "zoom": 1.8},
            entities=[ent("Iberian Union", "Q377350", role="ruled Portugal and its empire", show=True),
                      ent("Philip II of Spain", "Q34417", role="king of both crowns")])
    st.hide("japan-ship")
    st.state("lisbon", state="held")
    st.note((-28.0, 39.5), "Madre de Deus taken, 1592", "capture")

    features = [
        city("lisbon", LISBON, "Lisbon", name="Lisbon", kind="port"),
        city("ceuta", CEUTA, "Ceuta", name="Ceuta", kind="port"),
        city("funchal", FUNCHAL, "Madeira", name="Madeira (Funchal)", kind="port"),
        city("arguin", ARGUIN, "Arguin", name="Arguin", kind="port"),
        city("capeverde", CAPEVERDE, "Cape Verde Islands", name="Cape Verde Islands", kind="port"),
        city("elmina", ELMINA, "Elmina", name="Elmina", kind="port"),
        city("moz", MOZ, "Mozambique Island", name="Mozambique Island", kind="port"),
        city("calicut", CALICUT, "Calicut", name="Kozhikode", kind="port"),
        city("kochi", KOCHI, "Cochin", name="Kochi", kind="port"),
        city("brazil-land", BRAZIL_LAND, "Brazil landfall", name="Brazilian coast", kind="port"),
        city("socotra", SOCOTRA, "Socotra", name="Socotra", kind="port"),
        city("diu", DIU, "Diu", name="Diu", kind="port"),
        city("goa", GOA, "Goa", name="Goa", kind="port"),
        city("malacca", MALACCA, "Malacca", name="Malacca", kind="port"),
        city("ternate", TERNATE, "Ternate", name="Ternate", kind="port"),
        city("macau", MACAU, "Macau", name="Macau", kind="port"),
        city("hormuz", HORMUZ, "Hormuz", name="Hormuz", kind="port"),
        city("luanda", LUANDA, "Luanda", name="Luanda", kind="port"),
        city("salvador", SALVADOR, "Salvador", name="Salvador", kind="port"),
        city("nagasaki", NAGASAKI, "Nagasaki", name="Nagasaki", kind="port"),
        march("r-ceuta", "Fleet to Ceuta, 1415", sea_chain(L_CEUTA), route_kind="voyage"),
        march("r-atl", "Atlantic Africa route, 1418–1488", sea_chain(A1, A2, A3, G1, D1, D2, D3), route_kind="voyage"),
        march("r-gama", "Da Gama's route, 1497–98", sea_chain(GAMA1, GAMA2, GAMA3), route_kind="voyage"),
        march("r-cabral", "Cabral's route, 1500", sea_chain(CAB1), route_kind="voyage"),
        march("r-gate", "Socotra and Muscat, 1506–07", sea_chain(SOC1, SOC2), route_kind="voyage"),
        march("r-gm", "Goa to Malacca, 1511", sea_chain(GM1), route_kind="voyage"),
        march("r-spice", "Malacca to the Moluccas", sea_chain(SP1), route_kind="trade"),
        march("r-china", "Malacca to Macau", sea_chain(CH1), route_kind="trade"),
        march("r-gulf", "Goa to Hormuz", sea_chain(GU1), route_kind="voyage"),
        march("r-brazil", "Lisbon to Salvador, 1549", sea_chain(BR1), route_kind="voyage"),
        march("r-nagasaki", "Macau to Nagasaki", sea_chain(NG1), route_kind="trade"),
    ]
    return st.doc(
        schema=3, slug="portuguese-empire", kind="expansion",
        entity={"name": "Portuguese Empire", "wikidata": "Q200464"},
        title="The Portuguese Empire, Ceuta to Macau, 1415–1600", date_label="1415–1600", year=1415,
        period={"start": {"year": 1415, "month": 8}, "end": {"year": 1600, "month": 12}},
        camera={"center": [30.0, 15.0], "zoom": 1.9},
        intro="""The Portuguese Empire, first and longest lasting of the European colonial empires, is counted from the capture of Ceuta on 21 August 1415. From 1418 Portuguese ships worked south along the coast of Africa at an average of about a degree of latitude a year, rounded the Cape in 1488, reached India in 1498 and pushed on to Malacca, the Moluccas, Macau and Nagasaki. Along the coasts of Africa and Asia the empire grew as a string of forts and trading posts, while Madeira, the Cape Verde Islands and, from the 1530s, Brazil were settled. This replay follows the voyages and the posts they founded, and ends in 1600 with Portugal under the Spanish crown in the Iberian Union.""",
        outcome="By 1571 Portuguese posts linked Lisbon to Nagasaki; from 1580 the empire was ruled within the Iberian Union with Spain.",
        uncertainty="All sailing routes are reconstructions that follow the named capes, coasts and ports, and none is a traced track: the 1415 line to Ceuta runs direct, though the fleet called at Lagos, Faro, Tarifa and Algeciras on the way; the Atlantic and Africa legs, da Gama's loop, Cabral's crossing, the 1506–07 voyage to Socotra and Muscat (reconstructed from the East African coast onward), and the voyages to Malacca, the Moluccas, Macau, Hormuz, Brazil and Nagasaki. The Goa point is Old Goa, placed approximately, the Cape Verde point is a general position for the islands, and the Brazilian landfall is a general location on the coast. The Tordesillas line is not drawn: the treaty set it 370 leagues west of the Cape Verde islands, but longitude could not then be measured correctly, and the exact boundary was disputed until 1777. The Nagasaki link is a chain of posts, not a single voyage, and the Macau-Nagasaki line only illustrates it. Portugal's imports of enslaved people, during its more than a century of virtual monopoly on the African seaborne slave trade, are put at around 800 a year, an estimate with no named author.",
        legend=[{"swatch": "#1d4ed8", "label": "Sailing route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Portuguese post or port", "style": "dot"}],
        sources=[{"title": "Portuguese Empire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Portuguese_Empire", "kind": "web"},
                 {"title": "Conquest of Ceuta — Wikipedia", "url": "https://en.wikipedia.org/wiki/Conquest_of_Ceuta", "kind": "web"}],
        sides=[{"id": "p", "name": "Portugal", "color": "#1d4ed8", "polity": {"name": POL[0], "wikidata": POL[1]}}],
        units=[{"id": "ceuta-fleet", "side": "p", "kind": "fleet", "label": "Fleet to Ceuta"},
               {"id": "explorers", "side": "p", "kind": "expedition", "label": "African coast voyages"},
               {"id": "gama", "side": "p", "kind": "fleet", "label": "Vasco da Gama"},
               {"id": "cabral", "side": "p", "kind": "fleet", "label": "Cabral's fleet"},
               {"id": "india-fleet", "side": "p", "kind": "fleet", "label": "Indian Ocean fleet"},
               {"id": "albuquerque", "side": "p", "kind": "fleet", "label": "Albuquerque to Malacca"},
               {"id": "spice-ship", "side": "p", "kind": "merchant_ship", "label": "To the Moluccas"},
               {"id": "china-ship", "side": "p", "kind": "merchant_ship", "label": "To Macau"},
               {"id": "gulf-fleet", "side": "p", "kind": "fleet", "label": "Fleet to Hormuz"},
               {"id": "brazil-fleet", "side": "p", "kind": "fleet", "label": "Tomé de Sousa"},
               {"id": "japan-ship", "side": "p", "kind": "merchant_ship", "label": "Macau to Nagasaki"}],
        features=features,
    )
