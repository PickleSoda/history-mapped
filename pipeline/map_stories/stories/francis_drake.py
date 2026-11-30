"""Francis Drake, 1572-1596 — map story builder (schema 3, exploration).
Sources: the Wikipedia articles on Francis Drake, Francis Drake's circumnavigation, the Battle of Santo Domingo and the Battle of San Juan (1595), read through `brief` and `research`.
Anchors: towns and ports from OSM/Wikidata points (Plymouth, Cadiz, Valparaiso, Santo Domingo, Cartagena, Portobelo and the like), Drake's Bay from its OSM point.
Reconstructed: every sailing line (waypoints chosen by us), the raiding area on the Isthmus, the Nova Albion anchorage area."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

PLY = (-4.142, 50.371)
NDD = (-79.469, 9.582)
PORTOBELO = (-79.655, 9.554)
PANAMA = (-79.52, 8.98)
CAPEVERDE = (-23.51, 14.92)
SANJULIAN = (-67.73, -49.307)
VALP = (-71.62, -33.046)
CALLAO = (-77.15, -12.05)
GUATULCO = (-96.13, 15.75)
DRAKES = (-122.92, 38.01)
TERNATE = (127.383, 0.785)
CAPE = (18.47, -34.36)
CAPE_SEA = (18.35, -34.5)  # offshore of the cape, for the sailing line
FREETOWN = (-13.268, 8.479)
VIGO = (-8.728, 42.199)
SANTODOMINGO = (-69.892, 18.471)
CARTAGENA = (-75.544, 10.427)
STAUG = (-81.315, 29.895)
ROANOKE = (-75.657, 35.879)
PORTSMOUTH = (-1.09, 50.80)
CADIZ = (-6.293, 36.53)
LISBON = (-9.14, 38.71)
CORUNA = (-8.41, 43.37)
LASPALMAS = (-15.435, 28.129)
SANJUAN = (-66.12, 18.46)
GRAVELINES = (2.13, 51.0)
CALAIS = (1.85, 50.96)

# 1572-73 (north of La Guajira and Aruba, through the Dominica and Guadeloupe passages)
L72 = [PLY, (-20, 36), (-45, 24), (-61.35, 15.1), (-72, 13.2), NDD]
L73 = [NDD, (-72, 13.0), (-62.0, 16.55), (-40, 27), (-18, 40), PLY]
# circumnavigation: offshore of Brazil, through the strait round Cape Froward,
# offshore of northern Peru, Cape Arago, Point Reyes; Palau, Mindanao and Siau to
# Ternate; Celebes, the Banda Sea, north of Timor, the Savu Sea and Java's south coast;
# round Cape Agulhas; offshore of Liberia, Guinea and Senegal
C1 = [PLY, (-10, 43), (-17, 30), CAPEVERDE]
C2 = [CAPEVERDE, (-30, 2), (-38, -15), (-37, -20), (-41, -25), (-52, -35), (-60, -44), SANJULIAN]
C3 = [SANJULIAN, (-68.2, -52.25), (-69.6, -52.52), (-70.17, -52.68), (-70.55, -52.95), (-70.72, -53.3),
      (-70.78, -53.7), (-71.3, -53.98), (-71.9, -53.8), (-72.4, -53.58), (-72.68, -53.49), (-73.0, -53.37),
      (-73.37, -53.17), (-73.85, -52.98), (-74.3, -52.8), (-74.9, -52.55)]
C4 = [(-74.9, -52.55), (-75.8, -53.5), (-77, -55.5), (-77, -45), (-74.2, -38.4), (-73.9, -36.5), VALP, (-78, -20), CALLAO,
      (-78.8, -10.0), (-80.1, -7.8), (-81.7, -5.2), (-81.3, -2.4), (-81, -1.5), (-90, 8), GUATULCO]
C5 = [GUATULCO, (-108, 18), (-112, 22), (-118, 28), (-125, 38), (-127, 44), (-126.5, 48)]
C5b = [(-126.5, 48), (-125.0, 45.5), (-124.55, 43.3), (-124.8, 40), (-123.1, 37.95), DRAKES]
C6 = [DRAKES, (-135, 28), (-150, 18), (-170, 12), (176, 10), (150, 9), (134.6, 7.9), (127.0, 5.8), (125.6, 3.0),
      (125.55, 2.6), TERNATE]
C7 = [TERNATE, (125.8, -0.2), (123.9, -1.4), (124.2, -2.6), (126.0, -4.6), (127.6, -7.0), (126.8, -8.15), (125.0, -8.6),
      (123.0, -9.3), (121.2, -10.2), (120.5, -10.8), (118.0, -10.8), (110.0, -8.6), (109.0, -7.85), (80, -20), (50, -32),
      (30, -36), (20, -35.6), CAPE_SEA]
C8 = [CAPE_SEA, (12, -22), (5, -5), (-7.7, 3.8), (-11.5, 6.3), (-13.2, 7.2), (-13.6, 8.3), FREETOWN]
C9 = [FREETOWN, (-14.5, 8.5), (-18.0, 12.5), (-21, 24), (-14, 36), (-9, 45), PLY]
# 1585-86 (off Galicia, east of Boa Vista and south of Fogo, south of Puerto Rico, round western Cuba, offshore of Florida
# and the Outer Banks, south of Cornwall and the Isle of Wight)
G1 = [PLY, (-7, 47), (-9.7, 43.4), (-9.6, 42.5), (-9.0, 42.12), VIGO]
G2 = [VIGO, (-9.0, 42.12), (-14, 30), (-21.8, 17.0), (-22.5, 14.75), CAPEVERDE]
G3 = [CAPEVERDE, (-23.6, 14.75), (-24.4, 14.6), (-45, 16), (-62, 17.5), (-67.2, 17.7), (-68.6, 17.95), SANTODOMINGO]
G4 = [SANTODOMINGO, (-72, 14), (-75.9, 10.8), CARTAGENA]
G5 = [CARTAGENA, (-82, 15), (-85.4, 21.6), (-84.9, 22.3), (-80.5, 24.5), (-79.9, 25.3), (-79.9, 27.0), (-80.3, 28.4), STAUG]
G6 = [STAUG, (-79, 32), (-77.5, 33.6), (-76.0, 34.3), (-75.2, 35.2), (-75.5, 35.9)]
G7 = [(-75.5, 35.9), (-65, 40), (-40, 46), (-20, 49), (-7, 49.5), (-5.2, 49.8), (-3.6, 50.1), (-2.4, 50.45), (-1.2, 50.52),
      (-0.95, 50.68), PORTSMOUTH]
# 1587 (off Galicia and Portugal, round Cape St Vincent)
E1 = [PLY, (-8, 46), (-10.2, 43), (-10, 38.5), (-9.2, 36.75), CADIZ]
E2 = [CADIZ, (-8.9, 36.85), (-9.25, 37.2), (-9.3, 38.3), (-9.45, 38.62), LISBON]
E3 = [LISBON, (-9.45, 38.62), (-9.8, 39.4), (-10.2, 43), PLY]
# 1588 (south of Bolt Head, north of Cap Gris-Nez)
A1 = [PLY, (-4.15, 50.28), (-3.6, 50.1), (0.5, 50.3), (1.4, 50.85), (1.75, 51.02), CALAIS, GRAVELINES]
# 1589 (round Cape Finisterre both ways)
EA1 = [PLY, (-6, 46), CORUNA]
EA2 = [CORUNA, (-8.6, 43.55), (-9.6, 43.35), (-10.0, 42.5), (-10, 40), (-9.6, 38.65)]
EA3 = [(-9.6, 38.65), (-9.9, 41), (-9.0, 42.12), VIGO]
EA4 = [VIGO, (-9.0, 42.12), (-9.6, 42.5), (-9.7, 43.4), (-8.5, 45.5), PLY]
# 1595-96 (round the south of Gran Canaria and the west end of Puerto Rico)
Z1 = [PLY, (-12, 40), LASPALMAS]
Z2 = [LASPALMAS, (-15.34, 28.08), (-15.3, 27.9), (-15.45, 27.6), (-40, 23), (-58, 20), SANJUAN]
Z3 = [SANJUAN, (-66.5, 18.6), (-67.45, 18.6), (-67.6, 18.0), (-72, 14), (-77, 11), NDD]
Z4 = [NDD, (-79.56, 9.64), PORTOBELO]

ENGLAND = ("Kingdom of England", "Q179876")
SPAIN = ("Spanish Empire", "Q80702")
DRAKE = ("Francis Drake", "Q36517")


def mv(st, uid, leg, move="sail", **kw):
    st.put(uid, at=list(leg[-1]), move=move, via=[list(p) for p in leg[1:-1]], **kw)
    conj(st)


def build() -> dict:
    st = Story()

    # 1
    st.step("nombre-de-dios", "Two small ships for Nombre de Dios", "May to July 1572", """
        Drake's first independent enterprise was aimed at the Isthmus of Panama, where Peruvian silver and gold came ashore to be carried overland to the Caribbean and loaded for Spain. He left Plymouth on 24 May 1572 with 73 men in two small vessels, Pascha and Swan. In late July he took Nombre de Dios but was badly wounded when the Spanish came down from Panama, and his men withdrew without the treasure in the royal store. He then turned to raiding galleons and, with escaped African slaves, the Cimarrones, the mule trains.""",
            date=when(1572, 5, end=(1572, 8)), camera={"center": [-45.0, 28.0], "zoom": 3.0},
            entities=[ent(*ENGLAND, role="Drake's home kingdom", show=True), ent(*SPAIN, role="owner of the Isthmus route", show=True),
                      ent(*DRAKE, role="leader")])
    st.state("r72", active=True, line=sea_chain(L72))
    st.state("plymouth", active=True)
    st.state("nombre", active=True)
    st.state("isthmus", active=True)
    st.put("d72", start=list(PLY), at=list(NDD), move="sail", via=[list(p) for p in L72[1:-1]])
    conj(st)

    # 2
    st.step("silver-train", "The silver train", "February to August 1573", """
        Allied with the Cimarrones, Drake climbed a tall tree in the Isthmus's central mountains on 11 February 1573 and, with John Oxenham, saw the Pacific, which he vowed to sail. On 1 April, together with the French privateer Guillaume Le Testu, he ambushed a mule convoy near Nombre de Dios and took some 20 tons of silver and gold. The party buried much of it and dragged the rest toward the coast, where their boats were gone; Drake rafted along the shore to the pinnaces. By the second week of August he was back in Plymouth, rich and famous.""",
            date=when(1573, 2, end=(1573, 8)),
            entities=[ent(*ENGLAND, show=True), ent(*SPAIN, show=True), ent("Portobelo", "Q797147", role="harbour on the same coast"),
                      ent("Philip II of Spain", "Q34417", role="king of Spain, made a truce with England")])
    st.state("r72", line=sea_chain(L72, L73))
    st.state("silver", active=True, state="contested")
    mv(st, "d72", L73)

    # 3
    st.step("depart-1577", "The Famous Voyage sets out", "November to December 1577", """
        A syndicate that included Walsingham, Leicester, John Hawkins, Christopher Hatton and Drake himself financed an attack on Spain's Pacific coast. Drake first sailed on 15 November 1577 but gales drove him into Falmouth and back to Plymouth. He sailed again on 13 December with four other ships and 164 men, in Pelican. Off the Cape Verde Islands he added a captured Portuguese merchantman, Mary, and seized her captain, Nuno da Silva, a pilot who knew South American waters.""",
            date=when(1577, 12), camera={"center": [-20.0, 32.0], "zoom": 3.4},
            entities=[ent(*ENGLAND, role="Drake's home kingdom; no formal commission", show=True), ent("Elizabeth I of England", "Q7207", role="queen, likely an investor"),
                      ent("Christopher Hatton", "Q1216173", role="backer; the Golden Hind was renamed for his arms"),
                      ent("John Hawkins", "Q315490", role="cousin and backer"),
                      ent("Francis Drake's circumnavigation", "Q2558706", role="the voyage"), ent(*DRAKE, role="commander")])
    st.hide("d72")
    st.state("rcirc", active=True, line=sea_chain(C1))
    st.state("capeverde", active=True)
    st.put("hind", start=list(PLY), at=list(CAPEVERDE), move="sail", via=[list(p) for p in C1[1:-1]])
    conj(st)

    # 4
    st.step("san-julian", "Winter at Puerto San Julian", "May to August 1578", """
        Attrition thinned the fleet on the Atlantic crossing, and Drake scuttled Christopher and the flyboat Swan. He wintered in Puerto San Julian, where Magellan had put mutineers to death half a century earlier. There he tried his co-commander Thomas Doughty for mutiny and treason, and had him beheaded on 2 July 1578. The rotting Mary was stripped and abandoned. Drake then prepared to enter the Strait of Magellan with the three ships that remained.""",
            date=when(1578, 5, end=(1578, 8)), camera={"center": [-40.0, -30.0], "zoom": 3.2},
            entities=[ent(*DRAKE, role="commander")])
    st.state("rcirc", line=sea_chain(C1, C2))
    st.state("sanjulian", active=True)
    mv(st, "hind", C2)

    # 5
    st.step("strait", "Through the Strait of Magellan", "August to September 1578", """
        On 20 August 1578 Pelican was renamed Golden Hind in honour of Hatton's arms. Drake took the three ships into the strait and, after a passage of 16 days, reached the Pacific in September 1578. Storms then destroyed Marigold, and Elizabeth, under John Wynter, turned back for England, leaving Golden Hind alone. Pushed south, Drake found an island he called Elizabeth Island and probably reached about 55 degrees south. In the strait his men fought local people, and a bark infusion proved a remedy for scurvy.""",
            date=when(1578, 9), camera={"center": [-72.0, -50.0], "zoom": 4.2},
            entities=[ent(*DRAKE, role="commander")])
    st.state("rcirc", line=sea_chain(C1, C2, C3))
    mv(st, "hind", C3)

    # 6
    st.step("spanish-coast", "Raiding the Spanish Pacific coast", "Late 1578 to April 1579", """
        Alone in the Golden Hind, Drake sailed north. Mapuche arrows wounded him and his servant Diego on Mocha Island. On 5 December he sacked Valparaiso, then took a Spanish ship off Lima carrying Peruvian gold, and chased down Nuestra Senora de la Concepcion, the Cacafuego, his richest prize, with silver, gold and jewels. He dined with her officers and released them with gifts. After provisioning at Guatulco on 13 to 16 April he weighed the ways home. Back south through the strait he ruled out, for its weather and the Spanish on that coast; that left north for the rumoured Strait of Anian, or west across the Pacific.""",
            date=when(1578, 12, end=(1579, 4)), camera={"center": [-88.0, -8.0], "zoom": 2.5},
            entities=[ent("Valparaiso", "Q33986", role="port sacked"), ent(*SPAIN, role="owner of the coast", show=True), ent(*DRAKE, role="commander")])
    st.state("rcirc", line=sea_chain(C1, C2, C3, C4))
    st.state("valparaiso", active=True, state="captured", by="eng")
    st.state("guatulco", active=True)
    mv(st, "hind", C4)

    # 7
    st.step("nova-albion", "Nova Albion", "May to July 1579", """
        Drake took Golden Hind north, beyond Spanish settlement, and reached at least 48 degrees north, though the limit is debated. On 5 June 1579 he touched the Oregon coast near Cape Arago, then sailed south. On 17 June he anchored in a sheltered cove in northern California and claimed the land for Elizabeth as Nova Albion, posting an engraved brass plate. The crew built a fort and careened the ship over several weeks, on friendly terms with the Coast Miwok. They left on 23 July and stopped at the Farallon Islands to hunt seals. The exact cove is still argued.""",
            date=when(1579, 5, end=(1579, 7)), camera={"center": [-122.0, 38.0], "zoom": 4.4},
            entities=[ent(*ENGLAND, role="claimant of Nova Albion", show=True), ent(*DRAKE, role="commander")])
    st.state("rcirc", line=sea_chain(C1, C2, C3, C4, C5, C5b))
    st.state("albion", active=True, state="contested", area=hull(DRAKES, (-122.7, 38.2), km=14))
    st.state("drakesbay", active=True)
    st.put("hind", at=list(DRAKES), move="sail", via=[list(p) for p in (C5 + C5b[1:])[1:-1]])
    conj(st)

    # 8
    st.step("across", "Across the Pacific to the Moluccas", "July 1579 to July 1580", """
        From the Californian coast Drake struck south-west for the winds that would carry him across the Pacific and reached the Moluccas a few months later. Diego died of his wounds. He befriended Sultan Babullah of Ternate and became entangled in Portuguese intrigues there. Golden Hind stuck on a reef and was almost lost; the crew waited three days for the tide and threw cargo overboard. Harry Kelsey argues, against the consensus, that the departure was from Magdalena Bay. Drake rounded the Cape of Good Hope and reached Sierra Leone by 22 July 1580.""",
            date=when(1579, 7, end=(1580, 7)), camera={"center": [112.0, 2.0], "zoom": 1.0},
            entities=[ent("Sierra Leone", role="coast reached on the way home"), ent(*DRAKE, role="commander")])
    st.state("rcirc", line=sea_chain(C1, C2, C3, C4, C5, C5b, C6, C7, C8))
    st.state("ternate", active=True)
    st.state("cape", active=True)
    st.put("hind", start=list(DRAKES), at=list(FREETOWN), move="sail", via=[list(p) for p in (C6 + C7[1:] + C8[1:])[1:-1]])
    conj(st)

    # 9
    st.step("home-1580", "Home to Plymouth", "September 1580 to April 1581", """
        On 26 September 1580 Golden Hind sailed into Plymouth with Drake and 59 men, loaded with spices and Spanish treasure. The queen's half-share surpassed the rest of the crown's income for that year. Drake was hailed as the first Englishman to circle the globe, and the second voyage to do so with a ship intact after Elcano. Elizabeth ordered the accounts of the voyage kept secret on pain of death, to keep Spain in the dark. On 4 April 1581 she awarded him a knighthood aboard the ship at Deptford; the French diplomat Marchaumont performed the dubbing.""",
            date=when(1580, 9, end=(1581, 4)), camera={"center": [-10.0, 40.0], "zoom": 3.4},
            entities=[ent(*ENGLAND, role="beneficiary", show=True), ent("Elizabeth I of England", "Q7207", role="queen, awarded his knighthood"),
                      ent("Francis Drake's circumnavigation", "Q2558706", role="the voyage completed")])
    st.state("rcirc", line=sea_chain(C1, C2, C3, C4, C5, C5b, C6, C7, C8, C9))
    mv(st, "hind", C9)

    # 10
    st.step("great-expedition-1", "The Great Expedition: Vigo to Santo Domingo", "September 1585 to February 1586", """
        With war with Spain under way, Elizabeth sent Drake to strike the Spanish colonies. He left Plymouth in September 1585 with twenty-one ships and 1,800 soldiers under Christopher Carleill. He held Vigo for two weeks for supplies, plundered Santiago in the Cape Verde Islands, and crossed the Atlantic. On 1 January 1586 his men captured Santo Domingo, which they occupied for a month before leaving on 1 February with booty and a ransom of 25,000 ducats.""",
            date=when(1585, 9, end=(1586, 2)), camera={"center": [-40.0, 30.0], "zoom": 2.8},
            entities=[ent(*ENGLAND, show=True), ent(*SPAIN, show=True), ent("Anglo-Spanish War", "Q430726", role="the war"),
                      ent("Battle of Santo Domingo", "Q15145340", role="captured on 1 January 1586"), ent(*DRAKE, role="commander")])
    st.hide("hind")
    st.state("r85", active=True, line=sea_chain(G1, G2, G3))
    st.state("vigo", active=True, state="contested")
    st.state("santodomingo", active=True, state="captured", by="eng")
    st.put("f85", start=list(PLY), at=list(SANTODOMINGO), move="sail", via=[list(p) for p in (G1 + G2[1:] + G3[1:])[1:-1]])
    conj(st)

    # 11
    st.step("great-expedition-2", "Cartagena, St Augustine and Roanoke", "February to July 1586", """
        From Santo Domingo Drake took Cartagena de Indias, in present-day Colombia, which was better defended but paid a richer ransom, and he freed a hundred Turkish slaves there. On the return leg, on 6 June 1586, he attacked the wooden Spanish fort at San Agustin in Florida and burned the town. He then found Raleigh's settlement at Roanoke and took the original colonists home before Grenville arrived with supplies. He reached Portsmouth on 22 July to a hero's welcome.""",
            date=when(1586, 2, end=(1586, 7)), camera={"center": [-45.0, 32.0], "zoom": 2.4},
            entities=[ent(*SPAIN, show=True), ent("Richard Grenville", "Q389665", role="arrived at Roanoke after Drake"), ent(*DRAKE, role="commander")])
    st.state("r85", line=sea_chain(G1, G2, G3, G4, G5, G6, G7))
    st.state("cartagena", active=True, state="captured", by="eng")
    st.state("staugustine", active=True, state="burning")
    st.state("roanoke", active=True)
    st.put("f85", start=list(SANTODOMINGO), at=list(PORTSMOUTH), move="sail", via=[list(p) for p in (G4 + G5[1:] + G6[1:] + G7[1:])[1:-1]])
    conj(st)

    # 12
    st.step("cadiz", "Singeing the King's beard", "April to May 1587", """
        On 15 March 1587 Drake took a new commission to disrupt supply shipping to Lisbon, trouble the fleets in port and strike the Armada if it had sailed. He reached Cadiz on 19 April and found the harbour packed with ships and stores. Early next morning he pressed into the inner harbour and did great damage; he claimed 39 ships sunk, the Spanish admitted 24. He then patrolled between Lisbon and Cape St Vincent for a month and, by his own estimate, seized enough barrel staves for 25,000 to 30,000 casks. The raid, called the singeing of the King's beard, delayed the invasion by a year.""",
            date=when(1587, 4, end=(1587, 5)), camera={"center": [-8.0, 40.0], "zoom": 4.4},
            entities=[ent(*ENGLAND, show=True), ent(*SPAIN, show=True), ent("Cadiz", "Q15682", role="port raided"),
                      ent("Philip II of Spain", "Q34417", role="king whose invasion fleet was damaged")])
    st.hide("f85")
    st.state("r87", active=True, line=sea_chain(E1, E2, E3))
    st.state("cadiz", active=True, state="burning")
    st.state("lisbon", active=True)
    st.put("f87", start=list(PLY), at=list(LISBON), move="sail", via=[list(p) for p in (E1 + E2[1:])[1:-1]])
    conj(st)

    # 13
    st.step("armada", "Vice admiral against the Armada", "July to August 1588", """
        The Spanish Armada reached the English coast on 29 July 1588. An English fleet of fifty-five ships left Plymouth under Lord Howard of Effingham, with Drake as vice admiral in Revenge. Drake broke off the chase to take the disabled Nuestra Senora del Rosario and her admiral, Pedro de Valdes, which left the English in disarray overnight. At Calais the English sent in eight fire ships; the decisive fight came next day off Gravelines, where Drake, Hawkins and Frobisher pounded the Spanish ships. The Armada fled round the British Isles and lost some 63 ships.""",
            date=when(1588, 7, end=(1588, 8)), camera={"center": [-1.0, 50.5], "zoom": 5.2},
            entities=[ent(*ENGLAND, show=True), ent(*SPAIN, show=True), ent("Spanish Armada", "Q179684", role="invasion fleet"),
                      ent("John Hawkins", "Q315490", role="rear admiral of the English fleet"), ent(*DRAKE, role="vice admiral")])
    st.hide("f87")
    st.state("r88", active=True, line=sea_chain(A1))
    st.state("gravelines", active=True, state="contested")
    st.put("rev", start=list(PLY), at=list(GRAVELINES), move="sail", via=[list(p) for p in A1[1:-1]])
    conj(st)

    # 14
    st.step("english-armada", "The English Armada", "1589", """
        In 1589 the English sent an armada of their own, under Drake and the soldier John Norris, to destroy the Spanish fleet in northern ports, raise Portugal for the pretender Dom Antonio and take the Azores. At Coruna they destroyed a few ships but were repelled. Norris marched on Lisbon while Drake anchored at the mouth of the Tagus instead of bringing the heavy guns; the hoped-for rising never came. On the way home Drake sacked Vigo for two days. The expedition cost thousands of English lives, and Drake was out of favour and without a command until 1595.""",
            date=when(1589, 5), camera={"center": [-6.0, 44.0], "zoom": 3.8},
            entities=[ent(*ENGLAND, show=True), ent(*SPAIN, show=True), ent("Siege of Coruna", "Q55635543", role="repulse at A Coruna"),
                      ent(*DRAKE, role="naval commander")])
    st.hide("rev")
    st.state("r89", active=True, line=sea_chain(EA1, EA2, EA3, EA4))
    st.state("coruna", active=True, state="contested")
    st.state("lisbon", active=True)
    st.state("vigo", active=True, state="burning")
    st.put("f89", start=list(PLY), at=list(PLY), move="sail", via=[list(p) for p in (EA1 + EA2[1:] + EA3[1:] + EA4[1:])[1:-1]])
    conj(st)

    # 15
    st.step("last-voyage-1", "Las Palmas and San Juan", "October to November 1595", """
        After six years without command Drake sailed in 1595 for the Spanish Main with John Hawkins. He failed to take Las Palmas in the Canaries. On 22 November, with 27 ships and 2,500 men, the English tried San Juan in Puerto Rico. They could not land at the Escambron cove, and Drake then tried to sail into the bay. A cannonball from El Morro passed through his stateroom, but he survived. Hawkins had died of a fever on 12 November, and Drake abandoned the attempt and sailed for Panama. It was a Spanish victory.""",
            date=when(1595, 10, end=(1595, 11)), camera={"center": [-40.0, 26.0], "zoom": 3.0},
            entities=[ent(*SPAIN, show=True), ent("Battle of Las Palmas", "Q4871538", role="failed attack"),
                      ent("Battle of San Juan", "Q4872281", role="Spanish victory"), ent("John Hawkins", "Q315490", role="co-commander, died during the voyage"),
                      ent(*DRAKE, role="commander")])
    st.hide("f89")
    st.state("r95", active=True, line=sea_chain(Z1, Z2))
    st.state("laspalmas", active=True, state="contested")
    st.state("sanjuan", active=True, state="contested")
    st.put("f95", start=list(PLY), at=list(SANJUAN), move="sail", via=[list(p) for p in (Z1 + Z2[1:])[1:-1]])
    conj(st)

    # 16
    st.step("death", "Death off Portobelo", "Late 1595 to January 1596", """
        Drake and his second-in-command, Thomas Baskerville, captured and burned Nombre de Dios, the town of his first raid, and set out overland to attack Panama. Spanish defenders had barricaded the road; the English suffered heavy losses and gave up. On 28 January 1596 Drake died of dysentery aged about 56, with the fleet anchored off Portobelo. He was buried at sea in a lead coffin nearby. The coffin has never been found, and the fleet withdrew in defeat. The man who began on this coast ended on it.""",
            date=when(1595, 12, end=(1596, 1)), camera={"center": [-76.0, 13.0], "zoom": 4.4},
            entities=[ent("Portobelo", "Q797147", role="where he died"), ent(*SPAIN, show=True), ent(*DRAKE, role="commander")])
    st.state("r95", line=sea_chain(Z1, Z2, Z3, Z4))
    st.state("nombre", state="burning")
    st.state("portobelo", active=True, state="contested")
    st.state("isthmus", active=True)
    st.put("f95", start=list(SANJUAN), at=list(PORTOBELO), move="sail", via=[list(p) for p in (Z3 + Z4[1:])[1:-1]])
    conj(st)

    features = [
        city("plymouth", PLY, "Plymouth", name="Plymouth", qid="Q43382", kind="port"),
        city("nombre", NDD, "Nombre de Dios", name="Nombre de Dios", kind="port"),
        city("portobelo", PORTOBELO, "Portobelo", name="Portobelo", qid="Q797147", kind="port"),
        city("capeverde", CAPEVERDE, "Santiago, Cape Verde", name="Praia", kind="port"),
        city("sanjulian", SANJULIAN, "Puerto San Julian", name="Puerto San Julian", kind="port"),
        city("valparaiso", VALP, "Valparaiso", name="Valparaiso", qid="Q33986", kind="port"),
        city("guatulco", GUATULCO, "Guatulco", name="Guatulco", kind="port"),
        site("drakesbay", DRAKES, "Drake's Bay (reputed Nova Albion)", "Drakes Bay", None, conjectural=True),
        city("ternate", TERNATE, "Ternate", name="Ternate", kind="port"),
        city("cape", CAPE, "Cape of Good Hope", name="Cape of Good Hope", kind="site"),
        city("vigo", VIGO, "Vigo", name="Vigo", kind="port"),
        site("santodomingo", SANTODOMINGO, "Santo Domingo, 1586", "Battle of Santo Domingo", "Q15145340"),
        city("cartagena", CARTAGENA, "Cartagena de Indias", name="Cartagena", kind="port"),
        city("staugustine", STAUG, "San Agustin", name="San Agustin", kind="port"),
        city("roanoke", ROANOKE, "Roanoke", name="Roanoke", kind="site"),
        city("cadiz", CADIZ, "Cadiz", name="Cadiz", qid="Q15682", kind="port"),
        city("lisbon", LISBON, "Lisbon", name="Lisbon", qid="Q597", kind="port"),
        site("gravelines", GRAVELINES, "Gravelines, 1588", "Gravelines", None, conjectural=True),
        site("coruna", CORUNA, "Coruna, 1589", "Siege of Coruna", "Q55635543", conjectural=True),
        site("laspalmas", LASPALMAS, "Las Palmas, 1595", "Battle of Las Palmas", "Q4871538", conjectural=True),
        site("sanjuan", SANJUAN, "San Juan, 1595", "Battle of San Juan", "Q4872281", conjectural=True),
        region("isthmus", "front", "Isthmus of Panama raiding ground", hull(NDD, PORTOBELO, PANAMA, km=20)),
        region("silver", "front", "Mule-train route to Nombre de Dios", hull(NDD, (-79.49, 9.47), km=8)),
        region("albion", "extent", "Nova Albion anchorage area", hull(DRAKES, (-122.7, 38.2), km=14)),
        march("r72", "Drake's 1572-73 voyage", sea_chain(L72), route_kind="voyage"),
        march("rcirc", "Circumnavigation, 1577-80", sea_chain(C1), route_kind="voyage"),
        march("r85", "The Great Expedition, 1585-86", sea_chain(G1), route_kind="voyage"),
        march("r87", "Cadiz raid, 1587", sea_chain(E1), route_kind="voyage"),
        march("r88", "Against the Armada, 1588", sea_chain(A1), route_kind="voyage"),
        march("r89", "English Armada, 1589", sea_chain(EA1), route_kind="voyage"),
        march("r95", "Last voyage, 1595-96", sea_chain(Z1), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="francis-drake", kind="exploration",
        entity={"name": "Francis Drake", "wikidata": "Q36517"},
        title="Francis Drake: raids on the Spanish Main and the circumnavigation, 1572-1596",
        date_label="1572-1596", year=1572,
        period={"start": {"year": 1572, "month": 5}, "end": {"year": 1596, "month": 1}},
        camera={"center": [-40.0, 20.0], "zoom": 2.2},
        intro="""Francis Drake rose from a simple seaman, trained in Plymouth, to the privateer the Spanish called El Draque, and his career ran along Spain's lifelines. In 1572 he led two small ships to the Isthmus of Panama, where the silver of Peru crossed to the Caribbean, and in 1573 he came home rich. From 1577 to 1580 he took the Golden Hind through the Strait of Magellan, up the Pacific coast of the Americas, across the ocean and round Africa, the second circumnavigation in a single expedition and England's first. Once war with Spain broke out in 1585 he raided Santo Domingo, Cartagena and Cadiz, fought the Armada as vice admiral, and in 1595 returned to the Spanish Main, where he died off Portobelo in January 1596.""",
        outcome="""Drake's voyages made him England's hero and Spain's pirate, carried an English ship across a Pacific that had been of exclusive Spanish interest, and helped delay and defeat the Armada. His last expedition failed and ended with his burial at sea off Portobelo.""",
        uncertainty="""All sailing lines are reconstructed: sources give landfalls, not tracks, so waypoints in the Atlantic, the Strait of Magellan, the Pacific crossing, the East Indies and the Cape route are our estimates. The Nova Albion anchorage is disputed: Drakes Bay is the officially recognised site, but proposals run from Alaska to northern Mexico, so the region is drawn conjecturally, as is the Isthmus raiding ground. How far north Drake reached (at least 48 degrees, by most accounts) and where he began the Pacific crossing (Harry Kelsey, against the consensus, proposes Magdalena Bay) are debated. At Cadiz Drake claimed 39 ships sunk; the Spanish admitted 24. English dead in 1589 were 11,000 according to Bucholz and Key, 8,000 to 11,000 according to Robert Hutchinson, and over 20,000 by Gorrochategui Santos's count. Gravelines, Coruna, Las Palmas and San Juan use town points, not battlefield positions.""",
        legend=[{"swatch": "#1d4ed8", "label": "Drake's voyages (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Raiding ground / claimed area", "style": "fill"},
                {"swatch": "#475569", "label": "Ports and sites", "style": "dot"}],
        sources=[{"title": "Francis Drake - Wikipedia", "url": "https://en.wikipedia.org/wiki/Francis_Drake", "kind": "web"},
                 {"title": "Francis Drake's circumnavigation - Wikipedia", "url": "https://en.wikipedia.org/wiki/Francis_Drake%27s_circumnavigation", "kind": "web"},
                 {"title": "Battle of Santo Domingo (1586) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Santo_Domingo_(1586)", "kind": "web"},
                 {"title": "Battle of San Juan (1595) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_San_Juan_(1595)", "kind": "web"}],
        sides=[{"id": "eng", "name": "England", "color": "#1d4ed8", "polity": {"name": ENGLAND[0], "wikidata": ENGLAND[1]}},
               {"id": "spa", "name": "Spain", "color": "#b45309", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}}],
        units=[{"id": "d72", "side": "eng", "kind": "fleet", "label": "Pascha and Swan"},
               {"id": "hind", "side": "eng", "kind": "ship", "label": "Pelican / Golden Hind"},
               {"id": "f85", "side": "eng", "kind": "fleet", "label": "Drake's 21 ships, 1585"},
               {"id": "f87", "side": "eng", "kind": "fleet", "label": "Cadiz squadron"},
               {"id": "rev", "side": "eng", "kind": "ship", "label": "Revenge"},
               {"id": "f89", "side": "eng", "kind": "fleet", "label": "English Armada"},
               {"id": "f95", "side": "eng", "kind": "fleet", "label": "Drake and Hawkins, 1595"}],
        features=features,
    )
