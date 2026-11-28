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
ALG_ISCHIA = [ALGIERS, (7.0, 38.0), (11.0, 39.0), (13.80, 40.70)]
ISCHIA_LIPARI = [(13.80, 40.70), (14.5, 39.5), (15.0, 38.56)]
TRI_GOZO = [(13.2, 33.1), (13.8, 34.6), (14.30, 36.15)]
GOZO_VIESTE = [(14.30, 36.15), (15.6, 37.5), (17.0, 39.5), (19.0, 40.0), (17.8, 41.6), (16.35, 41.92)]
SALE_ICE = [(-6.9, 34.1), (-10.5, 36.5), (-12.0, 45.0), (-14.0, 55.0), (-18.5, 62.0), (-22.4, 63.76)]
ICE_EAST = [(-22.4, 63.76), (-20.4, 63.30)]
ALG_IRE = [(3.1, 36.9), (-0.5, 36.4), (-2.2, 36.2), (-5.6, 35.95), (-7.5, 36.4), (-9.4, 36.9), (-10.5, 42.0), (-11.5, 47.0), (-9.45, 51.44)]
IRE_PENZ = [(-9.45, 51.44), (-8.0, 50.0), (-5.5, 50.05)]
STRAIT_TRIPOLI = [(-5.8, 36.0), (0.0, 37.2), (8.0, 38.0), (11.5, 37.8), (12.5, 35.0), (13.3, 33.15)]
GIB_ALGIERS = [(-5.6, 35.95), (0.0, 37.2), (3.1, 36.95)]

POLITY_ALG = ("Regency of Algiers", "Q3045696")
POLITY_OTT = ("Ottoman Empire", "Q12560")
POLITY_TUNIS = ("Tunis eyalet", "Q20018403")
POLITY_SALE = ("Republic of Salé", "Q2412900")
POLITY_POR = ("Portugal", "Q45")
POLITY_RN = ("Royal Navy", "Q172771")


def build() -> dict:
    st = Story()
    # 1
    st.step("barbarossas", "The Barbarossa brothers", "1502–1518",
            """Before the regencies existed, the red-bearded brothers Oruç and Hayreddin showed what a corsair captain could become. Oruç made Djerba his base in 1503 and lost his left arm fighting the Spaniards at Béjaïa in 1512. In 1516 he seized Algiers with Berber allies from Kuku, beat a Spanish expedition and ruled as Sultan of Algiers. The Spanish captured and killed him at Tlemcen in 1518, leaving the Algerian base to his brother.""",
            date=when(1502, 1, end=(1518, 12)),
            camera={"center": [6.0, 36.0], "zoom": 5.0},
            entities=[ent("Oruç Reis", "Q470634", role="corsair, took Algiers"),
                      ent("Hayreddin Barbarossa", "Q200582", role="his brother"),
                      ent("Capture of Algiers (1516)", "Q4188858", role="the seizure of the city"),
                      ent(*POLITY_ALG, role="state that grew from the seizure", show=True)])
    st.state("route-b", active=True, line=chain([DJERBA, (9.0, 35.3), (6.5, 37.4), BEJAIA, ALGIERS]))
    st.state("algiers", active=True)
    st.state("bejaia", active=True)
    st.state("djerba", active=True)
    st.put("algiers-fleet", start=list(DJERBA), at=list(ALGIERS), move="sail",
           via=[(9.0, 35.3), (6.5, 37.4), list(BEJAIA)])
    conj(st)
    st.note(offset(BEJAIA, east=0, north=-90_000), "Béjaïa 1512: Oruç loses his arm", "event")

    # 2
    st.step("ischia", "Ischia and Lipari", "1544",
            """By the middle of the century the corsair fleets served the Ottoman sultan directly. In 1544 Hayreddin, by then admiral-in-chief of the sultan's fleet, captured the island of Ischia and took 4,000 prisoners. He also enslaved some 2,000 to 7,000 inhabitants of Lipari. The raiders ranged far from Algiers, up the Italian coast, and the Italian south learned to watch its horizon. The article gives the totals but not the order of the two blows.""",
            date=when(1544),
            camera={"center": [11.0, 38.5], "zoom": 5.0},
            entities=[ent("Hayreddin Barbarossa", "Q200582", role="admiral-in-chief"),
                      ent(*POLITY_OTT, role="the corsairs' sovereign", show=True)])
    st.state("route-b", line=chain([DJERBA, (9.0, 35.3), (6.5, 37.4), BEJAIA, ALGIERS]))
    st.state("route-i", active=True, line=chain(ALG_ISCHIA, ISCHIA_LIPARI))
    st.state("ischia", active=True, state="captured", by="corsairs")
    st.state("lipari", active=True, state="captured", by="corsairs")
    st.put("algiers-fleet", start=list(ALGIERS), at=[15.0, 38.56], move="sail",
           via=[list(p) for p in ALG_ISCHIA[1:]] + [list(p) for p in ISCHIA_LIPARI[1:-1]])
    conj(st)

    # 3
    st.step("gozo-vieste", "Gozo and Vieste", "1551–1554",
            """Turgut Reis, working from Tripolitania, carried the war to Malta's neighbour. In 1551 he enslaved the whole population of the island of Gozo, between 5,000 and 6,000 people, and sent them to Tripolitania. In 1554 his corsairs sacked Vieste on the Adriatic coast of Italy, beheading 5,000 of its inhabitants and carrying off another 6,000. The numbers come from the corsair literature and are large for such small places, but they show the scale of the razzia.""",
            date=when(1551, end=(1554, 12)),
            camera={"center": [15.2, 38.0], "zoom": 5.0},
            entities=[ent("Turgut Reis", "Q367350", role="corsair commander"),
                      ent(*POLITY_OTT, role="the corsairs' sovereign", show=True)])
    st.hide("algiers-fleet")
    st.state("route-i", active=False)
    st.state("route-g", active=True, line=chain(TRI_GOZO, GOZO_VIESTE))
    st.state("gozo", active=True, state="captured", by="corsairs")
    st.state("vieste", active=True, state="destroyed")
    st.put("tripoli-fleet", start=[13.2, 33.1], at=[16.35, 41.92], move="sail",
           via=[list(p) for p in TRI_GOZO[1:]] + [list(p) for p in GOZO_VIESTE[1:-1]])
    conj(st)

    # 4
    st.step("regencies", "Three autonomous regencies", "1559–1587",
            """From 1559 Algiers, Tunis and Tripoli, though nominally Ottoman, were autonomous military republics that chose their rulers and lived on booty taken from Spain and Portugal. In the first period, to 1587, the beylerbeys were the sultan's admirals who commanded great fleets for political ends. After 1587 their successors cared only for plunder. Cruisers were fitted out by investors and commanded by reises, who paid a tenth of each prize to the pasha, agha, dey or bey.""",
            date=when(1559, end=(1587, 12)),
            camera={"center": [8.5, 35.5], "zoom": 5.0},
            entities=[ent(*POLITY_ALG, role="Algiers", show=True),
                      ent(*POLITY_TUNIS, role="Tunis, from 1574", show=True),
                      ent(*POLITY_OTT, role="nominal sovereign", show=True)])
    st.hide("tripoli-fleet")
    st.state("route-g", active=False)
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
            """Out on the Atlantic the Republic of Salé was a second base. Jan Janszoon, a Dutch privateer taken at the Canaries by Algerian corsairs in 1618, converted, took the name Murat Reis, and settled at Salé in 1619, where he became its pirate president, though largely ceremonially. English pirates unwelcome under James I also found markets and repair yards on the Barbary coast, and many converted. Salé's ships worked the Atlantic as Algiers' worked the Mediterranean.""",
            date=when(1618, end=(1627, 6)),
            camera={"center": [-3.0, 40.0], "zoom": 4.2},
            entities=[ent("Jan Mourad Janszoon", "Q544509", role="Murat Reis"),
                      ent(*POLITY_SALE, role="pirate city-state", show=True)])
    st.hide("stephen-fleet")
    st.state("sale", active=True)
    st.put("sale-fleet", start=list(SALE), at=[-6.9, 34.1])

    # 7
    st.step("iceland", "The Turkish Abductions", "June–July 1627",
            """In the summer of 1627 pirates from Algiers and Salé reached the farthest north any Barbary raiders are known to have gone. They struck Grindavík, the East Fjords and the Westman Islands of Iceland. About 51 people were killed and close to 400 were carried off to slavery. Ransoms were eventually paid, nine to eighteen years later, for the release of just 50 captives. Iceland remembers the event as Tyrkjaránið, though Turkish here meant Muslim of the Mediterranean in general. Janszoon is widely thought to have played a leading part.""",
            date=when(1627, 6, end=(1627, 7)),
            camera={"center": [-17.0, 60.0], "zoom": 3.6},
            entities=[ent("Turkish Abductions", "Q2149737", role="the raid"),
                      ent("Iceland", "Q189", role="raided country"),
                      ent("Jan Mourad Janszoon", "Q544509", role="widely thought a leader")])
    st.state("route-ice", active=True, line=chain(SALE_ICE, ICE_EAST))
    st.state("grindavik", active=True, state="captured", by="corsairs")
    st.state("vestmann", active=True, state="captured", by="corsairs")
    st.state("eastfjords", active=True, state="captured", by="corsairs")
    st.put("sale-fleet", start=[-6.9, 34.1], at=[-20.4, 63.30], move="sail",
           via=[list(p) for p in SALE_ICE[1:]])
    conj(st)
    st.note(offset(EAST_FJORDS, east=150_000, north=60_000), "About 400 taken, 51 killed", "capture")

    # 8
    st.step("baltimore", "Baltimore", "June 1631",
            """In June 1631 Murat Reis, with corsairs from Algiers and armed Ottoman troops, stormed ashore at the little harbour village of Baltimore in County Cork. They took almost all the villagers away to slavery in North Africa. Some of the prisoners ended their days chained to galley oars, while women spent long years in harems. Only two of the captives ever returned to Ireland. Janszoon's career ran on: he held Lundy in the Bristol Channel as a base until 1632, until the Knights of Malta captured him off Tunis in 1635. He escaped in 1640.""",
            date=when(1631, 6),
            camera={"center": [-6.0, 46.0], "zoom": 3.8},
            entities=[ent("Sack of Baltimore", "Q4118844", role="the raid"),
                      ent("Jan Mourad Janszoon", "Q544509", role="Murat Reis"),
                      ent(*POLITY_ALG, role="home port of the raiders", show=True)])
    st.hide("sale-fleet")
    st.state("route-ice", active=False)
    st.state("route-ire", active=True, line=chain(ALG_IRE))
    st.state("baltimore", active=True, state="captured", by="corsairs")
    st.state("lundy", active=True)
    st.put("algiers-fleet", start=list(ALGIERS), at=[-9.45, 51.44], move="sail",
           via=[list(p) for p in ALG_IRE[1:-1]])
    conj(st)

    # 9
    st.step("penzance", "Penzance and the ransom economy", "1640",
            """England was hit as well. In 1640 Algerian corsairs raided Penzance and enslaved 60 men, women and children. Algiers held more than 20,000 captives at the time; the rich could buy release by ransom, the poor were condemned, and masters sometimes allowed freedom to those who professed Islam. Morocco's Sultan Moulay Ismail, the second Alawi ruler, did not take to the sea himself but encouraged and profited from the corsairs, especially the slaves they delivered.""",
            date=when(1640),
            camera={"center": [-6.0, 47.0], "zoom": 3.8},
            entities=[ent(*POLITY_ALG, role="home port of the raiders", show=True)])
    st.state("route-ire", line=chain(ALG_IRE, IRE_PENZ))
    st.state("penzance", active=True, state="captured", by="corsairs")
    st.put("algiers-fleet", at=[-5.5, 50.05], move="sail", via=[[-8.0, 50.0]])
    conj(st)

    # 10
    st.step("narborough", "Narborough's treaty", "1675",
            """The European answer was slow and mostly diplomatic. In 1675 a Royal Navy squadron under Sir John Narborough negotiated a lasting peace with Tunis, and after bombarding the city to induce compliance, with Tripoli. Peace with one regency did not bind another, nor stop captains who were at war on their own account. Through the following century, states such as Denmark-Norway ran redemption funds instead: its slave fund of 1715 ransomed 165 captives between 1716 and 1736.""",
            date=when(1675),
            camera={"center": [10.0, 36.0], "zoom": 5.0},
            entities=[ent(*POLITY_RN, role="squadron under Narborough"),
                      ent(*POLITY_TUNIS, role="treaty with Britain", show=True)])
    st.hide("algiers-fleet")
    st.state("route-ire", active=False)
    st.state("tunis", state="held")
    st.put("rn-fleet", start=[0.0, 37.3], at=[10.5, 37.2], move="sail", via=[[5.0, 37.9]])
    conj(st)

    # 11
    st.step("portugal-treaty", "Portugal makes peace with Morocco", "1774–1798",
            """In 1774 the Portuguese crown signed a treaty with Morocco that ended raids from that country and opened Moroccan ports to the Portuguese Navy, which had been created in part against such attacks. Portugal then blocked the Strait of Gibraltar to corsair ships until it signed a truce with Algiers in 1793, which exposed American ships to attack. Raids on land went on: in 1798 Tunisians attacked an islet near Sardinia and took over 900 people into slavery.""",
            date=when(1774, end=(1798, 12)),
            camera={"center": [0.0, 37.0], "zoom": 4.4},
            entities=[ent(*POLITY_POR, role="treaty with Morocco, 1774", show=True),
                      ent("Sardinia", "Q1462", role="islet raided 1798")])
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
    st.step("second-war", "The Second Barbary War", "June 1815",
            """The corsairs resumed attacks on American vessels during the War of 1812, with British encouragement. Once peace with Britain returned, President Madison directed forces against the Barbary states in the Second Barbary War. It lasted only three days and ended on 19 June 1815. The United States no longer owed tribute and gained full shipping rights in the Mediterranean, and incidents of piracy fell sharply. With the Napoleonic Wars over, Britain also no longer needed the regencies as a source of supplies for Gibraltar and its fleet.""",
            date=when(1815, 6, end=(1815, 6)),
            camera={"center": [3.0, 36.5], "zoom": 5.0},
            entities=[ent("Second Barbary War", "Q233505", role="June 1815"),
                      ent(*POLITY_ALG, role="the target", show=True)])
    st.hide("us-fleet")
    st.state("route-us", active=False)
    st.state("tripoli", state="held")
    st.state("route-us2", active=True, line=chain(GIB_ALGIERS))
    st.put("us2-fleet", start=[-5.6, 35.95], at=[3.1, 36.95], move="attack", via=[[0.0, 37.2]])
    conj(st)

    # 14
    st.step("exmouth", "Exmouth at Algiers", "27 August 1816",
            """The dey's treaty broke down when Algiers massacred 200 Corsican, Sicilian and Sardinian fishermen under British protection. On 27 August 1816 an Anglo-Dutch fleet under Admiral Edward Pellew, Lord Exmouth, bombarded the ships and harbour defences. Allied casualties were about 900 dead and wounded, and the fight was reckoned fiercer than Trafalgar. After a second bombardment was threatened the dey capitulated, freed around 3,000 slaves and signed against enslaving Europeans. Raiding resumed on a smaller scale until a British fleet under Neale threatened Algiers again in 1824.""",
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
            """Corsair activity based at Algiers did not entirely cease until France conquered the regency in 1830. The conquest began in June and the regency's sovereign period ended on 5 July 1830. Some later pressure fell on Morocco: Sweden-Norway and Denmark forced a treaty in 1843–45 to end the annual tribute they paid, and the last bombardment of a Moroccan city for piracy was at Salé in 1851, after this story's span. Historians estimate 1 to 1.25 million Europeans were enslaved across the whole period, a figure contested.""",
            date=when(1830, 6, end=(1830, 7)),
            camera={"center": [3.0, 36.8], "zoom": 5.4},
            entities=[ent("French conquest of Algeria", "Q2629782", role="ended corsair Algiers"),
                      ent("France", "Q142", role="conqueror"),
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
        march("route-b", "Barbarossa's route, 1502–1516", sea_chain([DJERBA, (9.0, 35.3), (6.5, 37.4), BEJAIA, ALGIERS]), route_kind="campaign"),
        march("route-i", "Hayreddin's raid, 1544", sea_chain(ALG_ISCHIA, ISCHIA_LIPARI), route_kind="campaign"),
        march("route-g", "Turgut's raids, 1551–54", sea_chain(TRI_GOZO, GOZO_VIESTE), route_kind="campaign"),
        march("route-ice", "To Iceland, 1627", sea_chain(SALE_ICE, ICE_EAST), route_kind="campaign"),
        march("route-ire", "To Baltimore and Penzance", sea_chain(ALG_IRE, IRE_PENZ), route_kind="campaign"),
        march("route-us", "The American squadron, 1801", sea_chain(STRAIT_TRIPOLI), route_kind="campaign"),
        march("route-us2", "Second Barbary War, 1815", sea_chain(GIB_ALGIERS), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="barbary-pirates", kind="campaign",
        entity={"name": "Barbary corsairs", "wikidata": "Q899359"},
        title="The Barbary corsairs, 1502–1830", date_label="1502–1830", year=1502,
        period={"start": {"year": 1502}, "end": {"year": 1830, "month": 7}},
        camera={"center": [3.0, 40.0], "zoom": 3.4},
        intro="""From the early sixteenth century to 1830 corsairs based in Algiers, Tunis, Tripoli and Salé seized ships and raided coastal towns from Italy and Spain to Ireland, England and Iceland, selling their captives at North African slave markets. Their captains were often the sultan's admirals, later private entrepreneurs paying a tenth of their prizes to the ruler. This story follows the best documented raids and the Christian answers, from the Barbarossa brothers through the Turkish Abductions of 1627 and the sack of Baltimore in 1631 to the Barbary Wars of the United States and the end of Algiers as a corsair base.""",
        outcome="Treaties, ransom funds, the Barbary Wars and the 1816 bombardment weakened the corsairs; France's conquest of Algiers in 1830 finally ended their main base.",
        uncertainty="Casualty and captive figures are the article's and vary widely; the claim of 1 to 1.25 million Europeans enslaved is one scholar's estimate. Every sea route is a reconstructed line through named straits and capes; the home port of each fleet in each raid, the position of Kerkennah and the East Fjords, and the extent of the regencies are conjectural. Janszoon's exact part in the 1627 Iceland raid is only 'widely believed', and the order of the Iceland landings is not given. The Atlantic raids are not mapped beyond Penzance. Ottoman-era Tripolitania appears as Tripoli.",
        legend=[{"swatch": "#b91c1c", "label": "Corsair raid route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Regency territory (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "European and American fleets", "style": "dot"}],
        sources=[{"title": "Barbary corsairs — Wikipedia", "url": "https://en.wikipedia.org/wiki/Barbary_corsairs", "kind": "web"},
                 {"title": "Turkish Abductions — Wikipedia", "url": "https://en.wikipedia.org/wiki/Turkish_Abductions", "kind": "web"},
                 {"title": "Barbary Wars — Wikipedia", "url": "https://en.wikipedia.org/wiki/Barbary_Wars", "kind": "web"},
                 {"title": "Bombardment of Algiers (1816) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bombardment_of_Algiers_(1816)", "kind": "web"}],
        sides=[{"id": "corsairs", "name": "Barbary corsairs", "color": "#b91c1c", "polity": {"name": POLITY_ALG[0], "wikidata": POLITY_ALG[1]}},
               {"id": "christians", "name": "European and American navies", "color": "#1d4ed8"},
               {"id": "french", "name": "France", "color": "#0e7490"}],
        units=[{"id": "algiers-fleet", "side": "corsairs", "kind": "fleet", "label": "Algiers corsairs"},
               {"id": "tripoli-fleet", "side": "corsairs", "kind": "fleet", "label": "Turgut's corsairs"},
               {"id": "sale-fleet", "side": "corsairs", "kind": "fleet", "label": "Salé corsairs"},
               {"id": "stephen-fleet", "side": "christians", "kind": "fleet", "label": "Knights of Saint Stephen"},
               {"id": "rn-fleet", "side": "christians", "kind": "fleet", "label": "Narborough's squadron"},
               {"id": "us-fleet", "side": "christians", "kind": "fleet", "label": "US squadron"},
               {"id": "us2-fleet", "side": "christians", "kind": "fleet", "label": "US squadron, 1815"},
               {"id": "allied-fleet", "side": "christians", "kind": "fleet", "label": "Anglo-Dutch fleet"},
               {"id": "french-fleet", "side": "french", "kind": "fleet", "label": "French fleet"}],
        features=features,
    )
