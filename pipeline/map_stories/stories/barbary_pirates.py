"""Barbary corsairs, 1502-1830 — map story builder (schema 3, campaign).
Sources: the Wikipedia articles 'Barbary corsairs', 'Turkish Abductions', 'Barbary Wars' and
'Bombardment of Algiers (1816)', read through `brief` and `research`.
Anchors: city and island points from OSM / Wikidata P625 (via `places`); Baltimore and Algiers from their P625.
Reconstructed: every sea route (waypoints through named straits and capes), the raiders' home bases for each
raid, the East Fjords position, the Kerkennah point and the extent of the three regencies."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

ALGIERS = (3.059, 36.776)
TUNIS = (10.186, 36.800)
TRIPOLI = (13.178, 32.897)
SALE = (-6.814, 34.045)
DJERBA = (10.886, 33.774)
BEJAIA = (5.064, 36.751)
ISCHIA = (13.947, 40.734)
LIPARI = (14.956, 38.469)
GOZO = (14.258, 36.047)
VIESTE = (16.179, 41.883)
ANNABA = (7.755, 36.898)
KERKENNAH = (11.15, 34.72)
BALTIMORE = (-9.372, 51.483)
PENZANCE = (-5.535, 50.119)
LUNDY = (-4.669, 51.180)
GRINDAVIK = (-22.432, 63.844)
VESTMANN = (-20.270, 63.427)
EAST_FJORDS = (-14.2, 64.7)
GIBRALTAR = (-5.347, 36.129)
VALLETTA = (14.514, 35.899)

# sea waypoints
ROUTE_B = [DJERBA, (11.3, 34.3), (11.6, 35.2), (11.3, 36.4), (11.3, 37.2), (10.0, 37.5), (8.0, 37.3),
           (6.5, 37.2), (5.2, 36.85), (4.2, 37.05), (3.2, 36.85), ALGIERS]
PROVENCE_ISCHIA = [(7.05, 43.45), (9.6, 43.25), (10.0, 42.75), (10.1, 41.0), (13.80, 40.70)]
ISCHIA_LIPARI = [(13.80, 40.70), (14.6, 40.2), (15.15, 39.95), (15.0, 38.56)]
GOZO_1551 = [(15.6, 37.25), (14.7, 35.7), (14.2, 35.8), (14.22, 35.99), (13.4, 33.1)]
VIESTE_1554 = [(20.0, 38.0), (19.2, 39.8), (18.9, 40.4), (17.6, 41.5), (16.35, 41.92)]
SALE_ICE = [(-6.9, 34.1), (-10.5, 36.5), (-12.0, 45.0), (-14.0, 55.0), (-18.5, 62.0), (-22.4, 63.76)]
ALG_ICE = [(3.1, 36.9), (-0.5, 36.4), (-2.2, 36.2), (-5.6, 35.95), (-7.5, 36.4), (-9.4, 36.9), (-10.5, 42.0),
           (-11.5, 47.0), (-11.5, 53.0), (-9.0, 58.6), (-12.0, 63.6), (-13.75, 64.62)]
ICE_SOUTH = [(-13.75, 64.62), (-14.4, 64.05), (-16.5, 63.6), (-18.6, 63.25), (-20.4, 63.30)]
ALG_IRE = [(3.1, 36.9), (-0.5, 36.4), (-2.2, 36.2), (-5.6, 35.95), (-7.5, 36.4), (-9.4, 36.9), (-10.5, 42.0), (-11.5, 47.0), (-9.45, 51.44)]
ALG_PENZ = [(3.1, 36.9), (-0.5, 36.4), (-2.2, 36.2), (-5.6, 35.95), (-7.5, 36.4), (-9.4, 36.9), (-10.5, 42.0), (-9.0, 48.0), (-6.0, 49.6), (-5.5, 50.05)]
STRAIT_TRIPOLI = [(-5.8, 36.0), (0.0, 37.2), (8.0, 38.0), (11.5, 37.8), (12.5, 35.0), (13.3, 33.15)]
GIB_ALGIERS = [(-5.6, 35.95), (-2.2, 36.55), (0.0, 37.0), (3.1, 36.95)]

POLITY_ALG = ("Regency of Algiers", "Q3045696")
POLITY_OTT = ("Ottoman Empire", "Q12560")
POLITY_TUNIS = ("Tunis eyalet", "Q20018403")
POLITY_SALE = ("Republic of Salé", "Q2412900")
POLITY_POR = ("Kingdom of Portugal", "Q45670")
POLITY_RN = ("Royal Navy", "Q172771")


def build() -> dict:
    st = Story()
    # 1
    st.step("barbarossas", "The Barbarossa brothers", "1502–1518",
            """Before the regencies existed, the brothers Oruç and Hayreddin, called Barbarossa after Oruç's red beard, showed what a corsair captain could become. Oruç made Djerba his base in 1503 and lost his left arm fighting the Spaniards at Béjaïa in 1512. In 1516 he seized Algiers with Berber allies from Kuku, beat a Spanish expedition and ruled as Sultan of Algiers. The Spanish captured and killed him at Tlemcen in 1518, leaving the Algerian base to his brother.""",
            date=when(1502, 1, end=(1518, 12)),
            camera={"center": [6.0, 36.0], "zoom": 5.0},
            entities=[ent("Oruç Reis", "Q470634", role="corsair, took Algiers"),
                      ent("Hayreddin Barbarossa", "Q200582", role="his brother"),
                      ent("Capture of Algiers (1516)", "Q4188858", role="the seizure of the city"),
                      ent(*POLITY_ALG, role="state that grew from the seizure", show=True)])
    st.state("route-b", active=True, line=chain(ROUTE_B))
    st.state("algiers", active=True)
    st.state("bejaia", active=True)
    st.state("djerba", active=True)
    st.put("algiers-fleet", start=list(DJERBA), at=list(ALGIERS), move="sail",
           via=[list(p) for p in ROUTE_B[1:-1]])
    conj(st)
    st.note(offset(BEJAIA, east=0, north=-90_000), "Béjaïa 1512: Oruç loses his arm", "event")

    # 2
    st.step("ischia", "Ischia and Lipari", "1544",
            """Oruç's youngest brother Hayreddin became admiral-in-chief of the Ottoman sultan's fleet. In 1543 he took it west to help France, then the Ottomans' ally, and held Toulon for six months. Recalled after a truce in 1544, he left Provence in May, appeared before Elba in June and assaulted the coasts of Sardinia. In July he landed on Ischia, captured it and took 4,000 prisoners. After further landings, at Cape Palinuro and near Reggio Calabria, his last landing in Italy was at Lipari, whose citadel he bombarded for 15 days and captured, enslaving some 2,000 to 7,000 of its inhabitants.""",
            date=when(1544, 5, end=(1544, 12)),
            camera={"center": [11.0, 40.5], "zoom": 4.8},
            entities=[ent("Hayreddin Barbarossa", "Q200582", role="admiral-in-chief"),
                      ent(*POLITY_OTT, role="the corsairs' sovereign", show=True)])
    st.hide("algiers-fleet")
    st.state("route-b", active=False)
    st.state("route-i", active=True, line=chain(PROVENCE_ISCHIA, ISCHIA_LIPARI))
    st.state("ischia", active=True, state="captured", by="corsairs")
    st.state("lipari", active=True, state="captured", by="corsairs")
    st.put("ottoman-fleet", start=list(PROVENCE_ISCHIA[0]), at=[15.0, 38.56], move="sail",
           via=[list(p) for p in PROVENCE_ISCHIA[1:]] + [list(p) for p in ISCHIA_LIPARI[1:-1]])
    conj(st)

    # 3
    st.step("gozo-vieste", "Gozo and Vieste", "1551–1554",
            """In 1551 Turgut Reis and the Ottoman admiral Sinan Pasha sailed from Istanbul with 112 galleys, bombarded the eastern shore of Sicily and failed to take Malta. They turned on the neighbouring island of Gozo, enslaved its whole population, between 5,000 and 6,000 people, and shipped the captives to Libya; that August Turgut took Tripoli from the Knights of St. John. In 1554 he sailed from the Bosphorus with 60 galleys, by way of Chios, into the Adriatic, where his corsairs sacked Vieste, beheading 5,000 of its inhabitants and carrying off another 6,000.""",
            date=when(1551, end=(1554, 12)),
            camera={"center": [16.5, 37.5], "zoom": 5.0},
            entities=[ent("Turgut Reis", "Q367350", role="corsair commander"),
                      ent(*POLITY_OTT, role="the corsairs' sovereign", show=True)])
    st.hide("ottoman-fleet")
    st.state("route-i", active=False)
    st.state("route-g", active=True, line=chain(GOZO_1551))
    st.state("route-v", active=True, line=chain(VIESTE_1554))
    st.state("gozo", active=True, state="captured", by="corsairs")
    st.state("vieste", active=True, state="destroyed")
    st.put("tripoli-fleet", start=list(GOZO_1551[0]), at=list(GOZO_1551[-1]), move="sail",
           via=[list(p) for p in GOZO_1551[1:-1]])
    st.put("vieste-fleet", start=list(VIESTE_1554[0]), at=list(VIESTE_1554[-1]), move="sail",
           via=[list(p) for p in VIESTE_1554[1:-1]])
    conj(st)

    # 4
    st.step("regencies", "Three autonomous regencies", "1559–1587",
            """From 1559 Algiers, Tunis and Tripoli, though nominally Ottoman, were autonomous military republics that chose their rulers and lived on booty taken from Spain and Portugal. In the first period, to 1587, the beylerbeys were the sultan's admirals who commanded great fleets for political ends. After 1587 their successors cared only for plunder. Cruisers were fitted out by investors and commanded by reises, and a tenth of the value of each prize went to the pasha or his successors, the agha, dey or bey.""",
            date=when(1559, end=(1587, 12)),
            camera={"center": [8.5, 35.5], "zoom": 5.0},
            entities=[ent(*POLITY_ALG, role="Algiers", show=True),
                      ent(*POLITY_TUNIS, role="Tunis, from 1574", show=True),
                      ent(*POLITY_OTT, role="nominal sovereign", show=True)])
    st.hide("tripoli-fleet")
    st.hide("vieste-fleet")
    st.state("route-g", active=False)
    st.state("route-v", active=False)
    st.state("regencies", active=True)
    st.state("tunis", active=True)
    st.state("tripoli", active=True)
    st.state("algiers", active=True)
    st.note(offset(TUNIS, east=-260_000, north=-380_000), "10% of each prize to the ruler", "label")

    # 5
    st.step("counterstrikes", "Christian counterstrokes", "1607–1611",
            """The sea war cut both ways. In 1607 the Knights of Saint Stephen, led by Jacopo Inghirami, sacked Bona in what is now Algeria, killing 470 and taking 1,464 captives; Florence celebrated it in frescoes in the Palazzo Pitti. In 1611 Spanish galleys from Naples with the Knights of Malta raided the Kerkennah Islands off Tunisia and took almost 500 Muslim captives. The Knights of Saint Stephen may have captured about 14,000 Muslims between 1568 and 1634.""",
            date=when(1607, end=(1611, 12)),
            camera={"center": [10.0, 36.5], "zoom": 5.2},
            entities=[ent("Order of Saint Stephen", "Q426575", role="sacked Bona in 1607")])
    st.state("annaba", active=True, state="captured", by="christians")
    st.state("kerkennah", active=True, state="captured", by="christians")
    st.put("stephen-fleet", start=[10.0, 38.6], at=[7.9, 37.1], move="attack", via=[[8.8, 37.9]])
    conj(st)
    st.note(offset(ANNABA, east=-120_000, north=-80_000), "Bona 1607: 470 killed, 1,464 taken", "capture")

    # 6
    st.step("sale", "Salé and Janszoon", "1618–1627",
            """Raids were also launched from Salé and other ports in Morocco. Jan Janszoon, a Dutch privateer taken at the Canaries by Algerian corsairs in 1618, converted, took the name Murat Reis, and settled at Salé in 1619, where he became its pirate president, though largely ceremonially. English pirates unwelcome under James I also found markets and repair yards on the Barbary coast, and many converted. Around 1600 European pirates brought advanced sailing and shipbuilding techniques to the Barbary Coast, which let the corsairs extend their raids into the Atlantic.""",
            date=when(1618, end=(1627, 6)),
            camera={"center": [-3.0, 40.0], "zoom": 4.2},
            entities=[ent("Jan Mourad Janszoon", "Q544509", role="Murat Reis"),
                      ent(*POLITY_SALE, role="pirate city-state", show=True)])
    st.hide("stephen-fleet")
    st.state("sale", active=True)
    st.put("sale-fleet", start=list(SALE), at=[-6.9, 34.1])

    # 7
    st.step("iceland", "The Turkish Abductions", "June–July 1627",
            """Iceland had already been raided, with the Faroe Islands, in 1607. In 1627 the raiders came in two groups, from Salé and a month later from Algiers. The Salé group, commanded by Murat Reis, Jan Janszoon, raided Grindavík on 20 June, failed to land at Bessastaðir, the Danish-Norwegian governor's seat, and sailed home to sell its captives at Salé. The Algiers group looted the East Fjords from 5 to 13 July, turned back along the south coast and raided Vestmannaeyjar, the Westman Islands, from 16 to 19 July. About 51 people were killed and close to 400 were carried off to slavery; ransoms paid nine to eighteen years later freed 50 of them. Iceland remembers the raids as Tyrkjaránið, though Turkish here meant Muslim of the Mediterranean in general.""",
            date=when(1627, 6, end=(1627, 7)),
            camera={"center": [-9.5, 54.0], "zoom": 3.2},
            entities=[ent("Turkish Abductions", "Q2149737", role="the raid"),
                      ent("Denmark–Norway", "Q62651", role="ruled Iceland"),
                      ent("Jan Mourad Janszoon", "Q544509", role="commanded the Salé group"),
                      ent(*POLITY_ALG, role="home port of the second group")])
    st.state("route-ice", active=True, line=chain(SALE_ICE))
    st.state("route-ice-alg", active=True, line=chain(ALG_ICE, ICE_SOUTH))
    st.state("grindavik", active=True, state="captured", by="corsairs")
    st.state("vestmann", active=True, state="captured", by="corsairs")
    st.state("eastfjords", active=True, state="captured", by="corsairs")
    st.put("sale-fleet", start=[-6.9, 34.1], at=list(SALE_ICE[-1]), move="sail",
           via=[list(p) for p in SALE_ICE[1:-1]])
    st.put("algiers-fleet", start=list(ALG_ICE[0]), at=list(ICE_SOUTH[-1]), move="sail",
           via=[list(p) for p in ALG_ICE[1:]] + [list(p) for p in ICE_SOUTH[1:-1]])
    conj(st)
    st.note(offset(EAST_FJORDS, east=150_000, north=60_000), "About 400 taken, 51 killed", "capture")

    # 8
    st.step("baltimore", "Baltimore", "June 1631",
            """In June 1631 Murat Reis, with corsairs from Algiers and armed Ottoman troops, stormed ashore at the little harbour village of Baltimore in County Cork. They took almost all the villagers away to slavery in North Africa. Some of the prisoners ended their days chained to galley oars, while women spent long years in harems. Hardly any of the captives ever returned to Ireland. Janszoon had held the island of Lundy in the Bristol Channel as a raiding base since 1627 and kept it until 1632; in 1635 the Knights of Malta captured him near the Tunisian coast, and he escaped in 1640.""",
            date=when(1631, 6),
            camera={"center": [-6.0, 46.0], "zoom": 3.8},
            entities=[ent("Sack of Baltimore", "Q4118844", role="the raid"),
                      ent("Jan Mourad Janszoon", "Q544509", role="Murat Reis"),
                      ent(*POLITY_ALG, role="home port of the raiders", show=True)])
    st.hide("sale-fleet")
    st.state("route-ice", active=False)
    st.state("route-ice-alg", active=False)
    st.state("route-ire", active=True, line=chain(ALG_IRE))
    st.state("baltimore", active=True, state="captured", by="corsairs")
    st.state("lundy", active=True)
    st.put("algiers-fleet", start=list(ALGIERS), at=[-9.45, 51.44], move="sail",
           via=[list(p) for p in ALG_IRE[1:-1]])
    conj(st)

    # 9
    st.step("penzance", "Penzance and the ransom economy", "1640",
            """England was hit as well. In 1640 Algerian corsairs raided Penzance and enslaved 60 men, women and children. More than 20,000 captives were said to be held in Algiers alone; the rich could buy release by ransom, the poor were condemned, and masters sometimes allowed freedom to those who professed Islam. Later, from 1672 to 1727, Morocco's Sultan Moulay Ismail, the second Alawi ruler, did not take to the sea himself but encouraged and profited from the corsairs, especially the slaves they delivered.""",
            date=when(1640),
            camera={"center": [-6.0, 47.0], "zoom": 3.8},
            entities=[ent(*POLITY_ALG, role="home port of the raiders", show=True)])
    st.state("route-ire", active=False)
    st.state("route-pen", active=True, line=chain(ALG_PENZ))
    st.state("penzance", active=True, state="captured", by="corsairs")
    st.put("algiers-fleet", start=list(ALG_PENZ[0]), at=list(ALG_PENZ[-1]), move="sail",
           via=[list(p) for p in ALG_PENZ[1:-1]])
    conj(st)

    # 10
    st.step("narborough", "Narborough's treaty", "1675",
            """In the latter part of the 17th century the more powerful European navies began to compel the Barbary states to make peace. In 1675 a Royal Navy squadron under Sir John Narborough negotiated a lasting peace with Tunis, and after bombarding the city to induce compliance, with Tripoli. Christian states without such protection went on suffering until the early 19th century. Some entered the redemption business: Denmark's state slave fund of 1715, fed by a compulsory insurance for seafarers, ransomed 165 captives between 1716 and 1736.""",
            date=when(1675),
            camera={"center": [10.0, 36.0], "zoom": 5.0},
            entities=[ent(*POLITY_RN, role="squadron under Narborough"),
                      ent(*POLITY_TUNIS, role="peace of 1675", show=True)])
    st.hide("algiers-fleet")
    st.state("route-pen", active=False)
    st.state("tunis", state="held")
    st.put("rn-fleet", start=[0.0, 37.3], at=[10.5, 37.2], move="sail", via=[[5.0, 37.9]])
    conj(st)

    # 11
    st.step("portugal-treaty", "Portugal makes peace with Morocco", "1774–1798",
            """In 1774 the Portuguese crown signed a treaty with Morocco that ended raids from that country and opened Moroccan ports to the Portuguese Navy, which had been created in part against such attacks. Portugal blocked corsair ships from crossing the Strait of Gibraltar, but in 1793 it signed a truce with Algiers, which exposed American ships to attack. Raids on land went on: in 1798 Tunisians attacked an islet near Sardinia and took over 900 people into slavery.""",
            date=when(1774, end=(1798, 12)),
            camera={"center": [0.0, 37.0], "zoom": 4.4},
            entities=[ent(*POLITY_POR, role="treaty with Morocco, 1774", show=True),
                      ent("Sardinia", "Q1462", role="island off which an islet was raided, 1798")])
    st.hide("rn-fleet")
    st.state("sale", state="held")
    st.state("tunis", state="held")

    # 12
    st.step("us-tribute", "American tribute and the First Barbary War", "1794–1805",
            """Until 1776 British treaties had shielded American ships. After independence the corsairs attacked them, though Morocco recognised the United States in 1777 and signed a treaty in 1786. The threat led to the founding of the United States Navy in 1794. From 1795 the annual tribute to Algiers equalled 20% of federal expenditure. When Jefferson took office he sent a fleet in 1801 that bombarded fortified cities in what are now Libya, Tunisia and Algeria, extracting safe conduct. The First Barbary War ended in June 1805.""",
            date=when(1794, end=(1805, 6)),
            camera={"center": [5.0, 36.0], "zoom": 4.4},
            entities=[ent("First Barbary War", "Q468293", role="1801–1805"),
                      ent("Barbary Wars", "Q807741", role="series of two wars")])
    st.state("route-us", active=True, line=chain(STRAIT_TRIPOLI))
    st.state("tripoli", state="contested")
    st.put("us-fleet", start=[-5.8, 36.0], at=[13.3, 33.15], move="sail",
           via=[list(p) for p in STRAIT_TRIPOLI[1:-1]])
    conj(st)

    # 13
    st.step("second-war", "The Second Barbary War", "June–July 1815",
            """The corsairs resumed attacks on American vessels during the War of 1812, with British encouragement. Once peace with Britain returned, President Madison directed forces against the Barbary states in the Second Barbary War. Commodore Stephen Decatur's squadron sailed from New York, captured the Algerian flagship off Cape Gata soon after leaving Gibraltar, and reached Algiers on 29 June; the dey signed a treaty in the Bay of Algiers on 3 July 1815. The United States no longer owed tribute and gained full shipping rights in the Mediterranean, and incidents of piracy fell sharply. With the Napoleonic Wars over, Britain also no longer needed the regencies as a source of supplies for Gibraltar and its fleet.""",
            date=when(1815, 6, end=(1815, 7)),
            camera={"center": [3.0, 36.5], "zoom": 5.0},
            entities=[ent("Second Barbary War", "Q233505", role="June 1815"),
                      ent(*POLITY_ALG, role="the target", show=True)])
    st.hide("us-fleet")
    st.state("route-us", active=False)
    st.state("tripoli", state="held")
    st.state("route-us2", active=True, line=chain(GIB_ALGIERS))
    st.put("us2-fleet", start=list(GIB_ALGIERS[0]), at=list(GIB_ALGIERS[-1]), move="attack",
           via=[list(p) for p in GIB_ALGIERS[1:-1]])
    conj(st)

    # 14
    st.step("exmouth", "Exmouth at Algiers", "27 August 1816",
            """The dey's treaty broke down when Algiers massacred 200 Corsican, Sicilian and Sardinian fishermen under British protection. On 27 August 1816 an Anglo-Dutch fleet under Admiral Edward Pellew, Lord Exmouth, bombarded the ships and harbour defences of Algiers. Losses in the fleet were heavy, and the fight was considered more ferocious than Trafalgar. The next day Exmouth threatened to renew the bombardment and the dey capitulated, not realising that the fleet had fired off almost all its ammunition. He signed a treaty against enslaving Europeans and freed 1,083 Christian slaves; over 3,000 in all were later freed. Algiers renewed its slave raiding on a smaller scale, and in 1824 a British fleet under Admiral Sir Harry Burrard Neale was fired on and had to threaten another bombardment before the 1816 treaty was renewed.""",
            date=when(1816, 8, end=(1816, 8)),
            camera={"center": [3.0, 36.8], "zoom": 6.0},
            entities=[ent("Bombardment of Algiers (1816)", "Q891806", role="the bombardment"),
                      ent("Edward Pellew, 1st Viscount Exmouth", "Q335338", role="commander"),
                      ent(*POLITY_RN, role="British share of the fleet"),
                      ent(*POLITY_ALG, role="bombarded", show=True)])
    st.hide("us2-fleet")
    st.state("route-us2", active=False)
    st.state("algiers", state="contested")
    st.put("allied-fleet", start=[-5.6, 35.95], at=[3.1, 36.95], move="attack", via=[[0.0, 37.2]])
    conj(st)

    # 15
    st.step("french", "France ends the Algerian base", "1830",
            """Corsair activity based at Algiers did not entirely cease until France conquered the regency in 1830. King Charles X launched the invasion on 14 June 1830; Algiers surrendered on 5 July and Dey Hussein went into exile in Naples, which marked the end of the regency. Some later pressure fell on Morocco: in 1843–45 the navies of Sweden-Norway and Denmark pressed its sultan to halt the annual tribute they paid for safe passage, leading to the Treaty of Larache, and the last bombardment of a Moroccan city for piracy was at Salé in 1851, after this story's span. The historian Robert Davis estimates that between 1 million and 1.25 million Europeans were captured by Barbary corsairs and sold as slaves between the 16th and 19th centuries, a figure other historians have questioned.""",
            date=when(1830, 6, end=(1830, 7)),
            camera={"center": [3.0, 36.8], "zoom": 5.4},
            entities=[ent("French conquest of Algeria", "Q2629782", role="ended corsair Algiers"),
                      ent("Bourbon Restoration in France", "Q207162", role="conqueror, under Charles X"),
                      ent(*POLITY_ALG, role="ended 5 July 1830", show=True)])
    st.hide("allied-fleet")
    st.state("algiers", state="captured", by="french")
    st.put("french-fleet", start=[0.0, 38.0], at=[2.9, 36.9], move="landing")
    conj(st)

    features = [
        city("algiers", ALGIERS, "Algiers", name="Algiers", qid="Q3561", kind="port"),
        city("tunis", TUNIS, "Tunis", name="Tunis", kind="port"),
        city("tripoli", TRIPOLI, "Tripoli", name="Tripoli", kind="port"),
        city("sale", SALE, "Salé", name="Salé", kind="port"),
        city("bejaia", BEJAIA, "Béjaïa", name="Béjaïa", kind="port"),
        city("djerba", DJERBA, "Djerba", name="Djerba", kind="port"),
        city("annaba", ANNABA, "Bona (Annaba)", name="Annaba", kind="port"),
        city("kerkennah", KERKENNAH, "Kerkennah Islands", name="Kerkennah Islands", kind="site"),
        city("ischia", ISCHIA, "Ischia", name="Ischia", kind="port"),
        city("lipari", LIPARI, "Lipari", name="Lipari", kind="port"),
        city("gozo", GOZO, "Gozo", name="Gozo", kind="port"),
        city("vieste", VIESTE, "Vieste", name="Vieste", kind="port"),
        city("grindavik", GRINDAVIK, "Grindavík", name="Grindavík", kind="port"),
        city("vestmann", VESTMANN, "Westman Islands", name="Vestmannaeyjar", kind="port"),
        city("eastfjords", EAST_FJORDS, "East Fjords", name="East Fjords", kind="site"),
        city("baltimore", BALTIMORE, "Baltimore", name="Baltimore", qid="Q805740", kind="port"),
        city("penzance", PENZANCE, "Penzance", name="Penzance", kind="port"),
        city("lundy", LUNDY, "Lundy", name="Lundy", kind="site"),
        region("regencies", "extent", "The three regencies",
               hull(ALGIERS, TUNIS, TRIPOLI, km=60), side="corsairs"),
        march("route-b", "Barbarossa's route, 1502–1516", sea_chain(ROUTE_B), route_kind="campaign"),
        march("route-i", "Hayreddin's raid, 1544", sea_chain(PROVENCE_ISCHIA, ISCHIA_LIPARI), route_kind="campaign"),
        march("route-g", "Gozo to Libya, 1551", sea_chain(GOZO_1551), route_kind="campaign"),
        march("route-v", "Into the Adriatic, 1554", sea_chain(VIESTE_1554), route_kind="campaign"),
        march("route-ice", "Salé group to Grindavík, 1627", sea_chain(SALE_ICE), route_kind="campaign"),
        march("route-ice-alg", "Algiers group to the East Fjords and Westman Islands, 1627", sea_chain(ALG_ICE, ICE_SOUTH), route_kind="campaign"),
        march("route-ire", "To Baltimore, 1631", sea_chain(ALG_IRE), route_kind="campaign"),
        march("route-pen", "To Penzance, 1640", sea_chain(ALG_PENZ), route_kind="campaign"),
        march("route-us", "The American squadron, 1801", sea_chain(STRAIT_TRIPOLI), route_kind="campaign"),
        march("route-us2", "Second Barbary War, 1815", sea_chain(GIB_ALGIERS), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="barbary-pirates", kind="campaign",
        entity={"name": "Barbary corsairs", "wikidata": "Q899359"},
        title="The Barbary corsairs, 1502–1830", date_label="1502–1830", year=1502,
        period={"start": {"year": 1502}, "end": {"year": 1830, "month": 7}},
        camera={"center": [3.0, 40.0], "zoom": 3.4},
        intro="""From the early sixteenth century to 1830 corsairs based in Algiers, Tunis, Tripoli and Salé seized ships and raided coastal towns from Italy and Spain to Ireland, England and Iceland, selling their captives at North African slave markets. Their early leaders were often the sultan's admirals; later, investors fitted out the cruisers and a tenth of each prize went to the ruler. This story follows a selection of the raids and the Christian answers, from the Barbarossa brothers through the Turkish Abductions of 1627 and the sack of Baltimore in 1631 to the Barbary Wars of the United States and the end of Algiers as a corsair base.""",
        outcome="Treaties, ransom funds, the Barbary Wars and the 1816 bombardment weakened the corsairs; France's conquest of Algiers in 1830 finally ended their main base.",
        uncertainty="The estimate of 1 to 1.25 million Europeans enslaved is Robert Davis's; David Earle thinks he may be exaggerating, while Ian Blanchard found a number over a million in line with his expectations. Oruç is said to have been captured and killed by the Spanish at Tlemcen in 1518, but Spanish sources place his death near Oujda or Debdou. Janszoon is named as commander of the Salé group in Iceland in 1627, but also described only as widely believed to have been a primary player, and the Algiers ships as possibly connected to his raid. Salé Rovers are said to have declared an independent republic in 1619 with Janszoon as president, while the republic is also dated to April 1627, after the Moriscos expelled the sultan's governor. At Baltimore, at least 107 captives, or 108, are given, with some reports as high as 237; two of them returned to Ireland by one account, at most three by another, one ransomed almost at once and two in 1646. The Second Barbary War is dated 17–19 June 1815, three days, though the squadron reached Algiers on 29 June and the treaty was signed on 3 July. Casualties at Algiers in 1816 are given as 900 dead and wounded on the allied side, as more than 900 killed and wounded on the British side, and by nation as 141 British killed and 742 wounded and 13 Dutch killed and 52 wounded. Every sea route is a reconstructed line through named straits and capes; the position of Kerkennah and the East Fjords and the extent of the regencies are approximate.",
        legend=[{"swatch": "#b91c1c", "label": "Corsair raid route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Regency territory (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "European and American fleets", "style": "dot"}],
        sources=[{"title": "Barbary corsairs — Wikipedia", "url": "https://en.wikipedia.org/wiki/Barbary_corsairs", "kind": "web"},
                 {"title": "Turkish Abductions — Wikipedia", "url": "https://en.wikipedia.org/wiki/Turkish_Abductions", "kind": "web"},
                 {"title": "Barbary Wars — Wikipedia", "url": "https://en.wikipedia.org/wiki/Barbary_Wars", "kind": "web"},
                 {"title": "Bombardment of Algiers (1816) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bombardment_of_Algiers_(1816)", "kind": "web"},
                 {"title": "Aruj Barbarossa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Aruj_Barbarossa", "kind": "web"},
                 {"title": "Republic of Salé — Wikipedia", "url": "https://en.wikipedia.org/wiki/Republic_of_Sal%C3%A9", "kind": "web"},
                 {"title": "Hayreddin Barbarossa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Hayreddin_Barbarossa", "kind": "web"},
                 {"title": "Dragut — Wikipedia", "url": "https://en.wikipedia.org/wiki/Dragut", "kind": "web"},
                 {"title": "Jan Janszoon — Wikipedia", "url": "https://en.wikipedia.org/wiki/Jan_Janszoon", "kind": "web"},
                 {"title": "Sack of Baltimore — Wikipedia", "url": "https://en.wikipedia.org/wiki/Sack_of_Baltimore", "kind": "web"},
                 {"title": "Ismail Ibn Sharif — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ismail_Ibn_Sharif", "kind": "web"},
                 {"title": "Second Barbary War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Second_Barbary_War", "kind": "web"},
                 {"title": "Regency of Algiers — Wikipedia", "url": "https://en.wikipedia.org/wiki/Regency_of_Algiers", "kind": "web"}],
        sides=[{"id": "corsairs", "name": "Barbary corsairs", "color": "#b91c1c", "polity": {"name": POLITY_ALG[0], "wikidata": POLITY_ALG[1]}},
               {"id": "christians", "name": "European and American navies", "color": "#1d4ed8"},
               {"id": "french", "name": "France", "color": "#0e7490"}],
        units=[{"id": "algiers-fleet", "side": "corsairs", "kind": "fleet", "label": "Algiers corsairs"},
               {"id": "ottoman-fleet", "side": "corsairs", "kind": "fleet", "label": "Hayreddin's Ottoman fleet"},
               {"id": "tripoli-fleet", "side": "corsairs", "kind": "fleet", "label": "Turgut and Sinan Pasha, 1551"},
               {"id": "vieste-fleet", "side": "corsairs", "kind": "fleet", "label": "Turgut's galleys, 1554"},
               {"id": "sale-fleet", "side": "corsairs", "kind": "fleet", "label": "Salé corsairs"},
               {"id": "stephen-fleet", "side": "christians", "kind": "fleet", "label": "Knights of Saint Stephen"},
               {"id": "rn-fleet", "side": "christians", "kind": "fleet", "label": "Narborough's squadron"},
               {"id": "us-fleet", "side": "christians", "kind": "fleet", "label": "US squadron"},
               {"id": "us2-fleet", "side": "christians", "kind": "fleet", "label": "US squadron, 1815"},
               {"id": "allied-fleet", "side": "christians", "kind": "fleet", "label": "Anglo-Dutch fleet"},
               {"id": "french-fleet", "side": "french", "kind": "fleet", "label": "French fleet"}],
        features=features,
    )
