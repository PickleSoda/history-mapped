"""Hayreddin Barbarossa, 1504-1546 — map story builder (schema 3, campaign).
Sources: Wikipedia, Hayreddin Barbarossa (lead, Early career, Pasha of Algiers, Kapudan-i Derya,
Franco-Ottoman alliance, Retirement and death), read through `brief` and `research`.
Anchors: town and battle points from Wikidata/OSM via `places`; Preveza, Tunis (1535) and Nice from their own P625.
Reconstructed: every sailing line (waypoints named after capes and straits), the area held from Algiers, the
Italian raiding coast. Nothing here crosses the 180th meridian."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

DJERBA = (10.886, 33.774)
GOULETTE = (10.304, 36.816)
TUNIS = (10.167, 36.80)
BEJAIA = (5.064, 36.751)
JIJEL = (5.771, 36.817)
CHERCHELL = (2.190, 36.608)
ALGIERS = (3.059, 36.773)
PENON = (3.068, 36.787)
TLEMCEN = (-1.317, 34.883)
ORAN = (-0.633, 35.697)
MYTILENE = (26.554, 39.105)
ISTANBUL = (28.960, 41.010)
PREVEZA = (20.750, 38.959)
CORON = (21.956, 36.796)
PATRAS = (21.735, 38.246)
MESSINA = (15.554, 38.194)
REGGIO = (15.640, 38.104)
OTRANTO = (18.491, 40.146)
CORFU = (19.918, 39.622)
NICE = (7.267, 43.70)
TOULON = (5.930, 43.126)
GIBRALTAR = (-5.347, 36.129)
LIPARI = (14.955, 38.467)
ISCHIA = (13.947, 40.734)
MAHON = (4.3, 39.9)
MALLORCA = (2.650, 39.570)
CABRERA = (2.947, 39.145)

# sea waypoints (conjectural)
CAPE_BON = (11.1, 37.2)
SICILY_S = (12.5, 36.2)
CAPE_PASSERO = (15.3, 36.6)
STRAIT_MESSINA = (15.62, 38.0)
CAPE_SPARTIVENTO = (16.2, 37.8)
CAPE_MATAPAN = (22.4, 36.3)
CAPE_MALEA = (23.2, 36.4)
CYCLADES = (25.0, 37.6)
SARDINIA_S = (9.0, 38.5)
BALEARIC_S = (3.6, 38.9)
CAPE_BLANC = (9.9, 37.5)
CAPE_CARBON = (5.2, 37.0)
CAPE_TENES = (1.3, 36.7)
STRAIT_GIB = (-5.6, 35.95)
CAPE_ANTIBES = (7.2, 43.45)
BONIFACIO = (9.2, 41.3)
ELBA = (10.4, 42.7)
CAPRI = (14.2, 40.5)
ZANTE = (20.5, 37.6)
ISLES = (11.0, 40.2)
PREVEZA_W = (20.6, 38.97)
SW_MOREA = (21.5, 36.6)

# reusable sea chains (conjectural): each runs one way; reverse with [::-1]
MESSINA_N2S = [(14.6, 38.75), (15.4, 38.45), (15.66, 38.29), (15.6, 38.12), (15.58, 37.9)]
# Cape Malea up the Aegean, through the Dardanelles and the Sea of Marmara (ends short of the city)
MALEA_TO_IST = [CAPE_MALEA, (24.1, 36.95), (24.62, 37.35), (24.6, 37.8), (24.66, 38.07), (24.9, 38.6), (25.0, 39.0),
                (25.8, 39.75), (26.2, 40.02), (26.395, 40.15), (26.5, 40.24), (26.68, 40.38), (26.85, 40.47),
                (27.2, 40.56), (27.6, 40.82), (28.5, 40.88)]
IST_TO_MALEA = [ISTANBUL] + MALEA_TO_IST[::-1]
# Cape Bon west along the African coast to Algiers
BON_TO_ALGIERS = [CAPE_BON, (10.6, 37.25), CAPE_BLANC, (7.5, 37.5), CAPE_CARBON, (3.8, 37.0), ALGIERS]
GOULETTE_OUT = [GOULETTE, (10.45, 37.0), (10.6, 37.25)]
# Ionian side: Preveza down the west coast of Greece to Cape Malea
PREVEZA_TO_MALEA = [PREVEZA_W, (20.35, 38.75), (20.2, 38.2), ZANTE, SW_MOREA, CAPE_MATAPAN, CAPE_MALEA]
# Tyrrhenian north from the Messina approach to the Ligurian Sea
TYRRH_TO_LIGURIA = [(13.5, 40.3), (12.15, 41.55), (10.95, 42.2), (9.95, 42.75), (9.95, 43.2), (8.0, 43.2)]

OTT = ("Ottoman Empire", "Q12560")
GEN = ("Republic of Genoa", "Q174306")
HOSP = ("Knights Hospitaller", "Q187549")
CHARLES = ("Charles V", "Q32500")
DORIA = ("Andrea Doria", "Q156521")
SULEIMAN = ("Suleiman the Magnificent", "Q8474")
FRANCIS = ("Francis I of France", "Q129857")
ORUC = ("Oruç Reis", "Q470634")
HAYR = ("Hayreddin Barbarossa", "Q200582")


def build() -> dict:
    st = Story()

    L1 = [DJERBA, (11.3, 34.0), (11.6, 34.6), (11.45, 35.25), (11.4, 36.2), CAPE_BON, (10.6, 37.25), (10.45, 37.0), GOULETTE]
    st.step("djerba", "Djerba and La Goulette", "1504",
            """Khizr began as a seaman in the Aegean, working out of Thessaloniki, while his brother Oruç operated in the Levant. In 1503 Oruç took Djerba as a base in the western Mediterranean and Khizr joined him there. In 1504 the brothers asked the Hafsid ruler of Tunis for the port of La Goulette and were allowed it on condition of a third of their spoils. From there they took papal galleys near Elba and a Sicilian warship near Lipari, and raided Calabria in 1505.""",
            date=when(1504, end=(1505,)), camera={"center": [12.5, 36.5], "zoom": 5.0},
            entities=[ent(*HAYR, role="corsair captain"), ent(*ORUC, role="elder brother"), ent(*OTT, role="later patron")])
    st.state("djerba", active=True)
    st.state("goulette", active=True)
    st.state("r1", active=True, line=chain(L1))
    st.put("fleet", start=list(DJERBA), at=list(offset(GOULETTE, north=6000)), move="sail", via=L1[1:-1])
    conj(st)

    L2 = GOULETTE_OUT + [CAPE_BLANC, (7.5, 37.5), BEJAIA, JIJEL, (3.8, 37.0), (2.9, 36.9), CHERCHELL]
    st.step("bougie", "Raids and a move to the west", "1510–1514",
            """Through the 1510s the brothers raided Sicily, Calabria, Liguria and the Spanish coast, and in 1512 helped the exiled ruler of Bougie against the Spaniards, where Oruç lost an arm. Their fame grew with each haul of ships; the tale goes that the name Barbarossa came from Baba Oruç, Father Oruç, for ferrying Muslims out of Spain. In 1513 and 1514 they shifted their base to Cherchell, west of Algiers, destroyed two Spanish forts at Bougie and took Jijel, then Mahdia.""",
            date=when(1510, end=(1514,)), camera={"center": [6.0, 37.5], "zoom": 5.0},
            entities=[ent(*HAYR, role="co-commander"), ent(*ORUC, role="Silver Arm"), ent(*GEN, role="victim of raids")])
    st.state("r1", line=chain(L1, L2))
    st.state("cherchell", active=True)
    st.state("bejaia", active=True)
    st.state("jijel", active=True, state="captured", by="o")
    st.put("fleet", at=list(offset(CHERCHELL, north=5000)), move="sail", via=L2[1:-1])
    conj(st)

    st.step("algiers1516", "Algiers taken", "1516–1517",
            """In 1516 the brothers took Algiers. The Spaniards held on to the Peñón, the fortified islet off the town, and asked Charles V to intervene, but the Spanish fleet failed to expel the brothers. Seeking protection from Spain's chief rival, Oruç offered Algiers to Selim I in 1517; the sultan accepted it as a province and named him its governor and chief sea governor of the western Mediterranean.""",
            date=when(1516, 9, end=(1517,)), camera={"center": [3.5, 36.9], "zoom": 6.5},
            entities=[ent("Capture of Algiers", "Q4188858", role="1516"), ent(*ORUC, role="sultan, then governor"),
                      ent("Selim I", "Q494660", role="accepted Algiers")])
    st.state("algiers", active=True, state="captured", by="o")
    st.state("penon", active=True, state="contested")
    st.state("regency", active=True, area=hull(ALGIERS, CHERCHELL, JIJEL, (3.0, 35.9), km=30))
    st.put("fleet", at=list(offset(ALGIERS, north=4000)), move="sail", via=[(2.9, 36.9)])
    conj(st)

    st.step("tlemcen", "Tlemcen and the loss of Oruç", "1518–1519",
            """Oruç took Tlemcen and had its ruler executed, but in 1518 a Spanish force from Oran with local allies marched on the city, and Oruç and Ishak were killed after a defence of about twenty days. Khizr took the name Barbarossa and in 1519 sought the sultan's backing. Selim named him beylerbey and sent janissaries, galleys and cannon. He retook Tlemcen in December 1518, took Bône and beat a Spanish-Italian army before Algiers in 1519.""",
            date=when(1518, 5, end=(1519,)), camera={"center": [1.0, 36.0], "zoom": 5.8},
            entities=[ent(*ORUC, role="killed at Tlemcen"), ent("Selim I", "Q494660", role="named him beylerbey"), ent(*OTT, show=True),
                      ent("Tlemcen", "Q185134", role="city"), ent("Oran", "Q131818", role="Spanish base")])
    st.state("tlemcen", active=True, state="captured", by="o")
    st.state("oran", active=True, state="held")
    st.state("regency", area=hull(ALGIERS, CHERCHELL, JIJEL, TLEMCEN, (3.0, 35.2), km=40))
    st.state("oruc-route", active=True, line=chain([ALGIERS, (0.8, 35.6), TLEMCEN]))
    st.put("fleet", at=list(offset(ALGIERS, north=4000)))

    L5 = [ALGIERS, BALEARIC_S, SARDINIA_S, (13.0, 38.2)] + MESSINA_N2S + [CAPE_SPARTIVENTO]
    st.step("raids", "Raiding Italy and Spain", "1526–1530",
            """In 1524 Barbarossa had lost Algiers to a local Kabyle chieftain and fallen back on Jijel, but he kept raiding the Christian coasts. In 1526 he landed at Crotone in Calabria and sacked it, then fell on Reggio and the Messina fort before turning off Piombino when Doria's galleys and the Knights appeared. In May 1529, back in power in Algiers, he took the Peñón from its Spanish garrison. In August 1529 he raided the Spanish coast, and later carried tens of thousands of Andalusian Muslims across the strait to Algiers in seven crossings. He raided Marseilles and the Balearics in 1530 and took Cabrera as a supply base.""",
            date=when(1526, end=(1530,)), camera={"center": [8.5, 38.5], "zoom": 4.4},
            entities=[ent("Capture of Peñón of Algiers (1529)", "Q3403025", role="May 1529"), ent("Peñón of Algiers", "Q7179708", role="islet fortress"),
                      ent(*DORIA, role="Genoese admiral"), ent("Piombino", "Q157824", role="turned back off here")])
    st.state("r2", active=True, line=chain(L5))
    st.state("penon", state="captured", by="o")
    st.state("reggio", active=True)
    st.state("cabrera", active=True, state="captured", by="o")
    st.put("fleet", at=list(offset(REGGIO, east=-12000, north=-6000)), move="sail", via=L5[1:-1])
    conj(st)

    L6 = [REGGIO, (15.58, 37.9), (15.45, 37.4), CAPE_PASSERO, SICILY_S] + BON_TO_ALGIERS
    st.step("doria1531", "Doria repulsed; the sultan's summons", "1531–1532",
            """Charles V sent Andrea Doria in 1531 to retake Jijel and the Peñón, and Barbarossa repulsed his Spanish-Genoese fleet of forty galleys. That year he raided Favignana, where the flagship of the Maltese Knights attacked his fleet without success, and assaulted Tripoli, which Charles had given the Order. When Doria seized Coron, Patras and Lepanto in 1532, Suleiman saw the need for a strong sea commander and summoned Barbarossa, who sailed in August, raided Sardinia, Corsica and Elba on the way, and took eighteen galleys near Messina.""",
            date=when(1531, end=(1532, 8)), camera={"center": [10.5, 37.5], "zoom": 4.6},
            entities=[ent(*DORIA, role="sent against Algiers"), ent(*CHARLES, role="emperor"), ent(*HOSP, role="Knights of Malta"),
                      ent(*SULEIMAN, role="summoned him")])
    st.state("r2", line=chain(L5, L6))
    st.put("fleet", at=list(offset(ALGIERS, north=4000)), move="sail", via=L6[1:-1])
    conj(st)

    L7 = ([ALGIERS, SARDINIA_S, (9.8, 39.0), (9.95, 40.3), (9.85, 41.0), (9.6, 41.4), ELBA, (12.0, 39.0)] + MESSINA_N2S
          + [CAPE_SPARTIVENTO] + PREVEZA_TO_MALEA + MALEA_TO_IST[1:] + [ISTANBUL])
    st.step("istanbul1533", "Kapudan Pasha", "1532–1533",
            """Barbarossa raided the Calabrian coast and sailed for Preveza, where Doria's forces fled after a short fight, but only after he had taken seven of their galleys. He reached Preveza with forty-four galleys, sent twenty-five back to Algiers and went on to Constantinople with nineteen. Suleiman received him at Topkapi and made him Kapudan-i Derya, grand admiral of the navy, and beylerbey of North Africa, with the sanjaks of Rhodes, Euboea and Chios. In 1533 he sent an embassy to Francis I of France, who later asked him for naval support against the Habsburgs.""",
            date=when(1532, 9, end=(1533,)), camera={"center": [18.0, 39.0], "zoom": 4.0},
            entities=[ent(*SULEIMAN, role="appointed him"), ent(*FRANCIS, role="ally"), ent(*OTT, role="his sultanate", show=True),
                      ent("Constantinople", "Q16869", role="seat of the admiral")])
    st.state("r3", active=True, line=chain(L7))
    st.state("istanbul", active=True)
    st.put("fleet", at=list(offset(ISTANBUL, east=-9000, north=-14000)), move="sail", via=L7[1:-1])
    conj(st)

    L8 = IST_TO_MALEA + [CAPE_MATAPAN, CORON, (21.9, 36.62), SW_MOREA, (21.3, 37.1), (21.0, 37.95), (21.2, 38.22), PATRAS]
    L8b = ([PATRAS, (21.2, 38.22), (21.0, 37.95), (20.6, 38.0), CAPE_SPARTIVENTO] + MESSINA_N2S[::-1]
           + [CAPRI, ISCHIA, (13.4, 41.15), (12.9, 40.8), (12.3, 38.3), (10.6, 37.25), (10.45, 37.0), GOULETTE])
    st.step("tunis1534", "From the Morea to Tunis", "1534",
            """Barbarossa sailed from Constantinople with eighty galleys in spring 1534 and retook Coron, Patras and Lepanto. In July he crossed the Strait of Messina, plundered Calabria, raided Capri and the Gulf of Naples and struck Sperlonga and Fondi, the attack on Fondi setting the church bells of Rome ringing in alarm. In August he took Tunis and its Hafsid sultan, Mulay Hassan, fled. Charles V reportedly sent an agent with an offer of North African lordship, which Barbarossa refused.""",
            date=when(1534, 4, end=(1534, 8)), camera={"center": [17.0, 38.5], "zoom": 4.2},
            entities=[ent("Conquest of Tunis (1534)", "Q5245689", role="August 1534"), ent(*CHARLES, role="Habsburg emperor"), ent(*OTT, show=True)])
    st.state("r4", active=True, line=chain(L8, L8b))
    st.state("tunis", active=True, state="captured", by="o")
    st.state("coron", active=True, state="captured", by="o")
    st.put("fleet", start=list(offset(ISTANBUL, east=-9000, north=-14000)), at=list(offset(GOULETTE, north=6000)), move="sail", via=(L8 + L8b)[1:-1])
    conj(st)

    L9 = GOULETTE_OUT + BON_TO_ALGIERS[2:]
    st.step("tunis1535", "Tunis lost, Algiers kept", "1535",
            """Mulay Hassan appealed to Charles V, whose Spanish-Italian force recaptured Tunis, Bône and Mahdia in 1535. Barbarossa got away to Algiers, from where he raided the Spanish coast, destroyed the ports of Mallorca and Menorca, took Spanish and Genoese galleys and freed their Muslim oarsmen. In September 1535 he repulsed a further Spanish attack on Tlemcen.""",
            date=when(1535, 6, end=(1535, 9)), camera={"center": [9.0, 38.5], "zoom": 4.5},
            entities=[ent("Conquest of Tunis (1535)", "Q700893", role="Habsburg recapture"), ent(*CHARLES, role="led the expedition"),
                      ent("Tlemcen", "Q185134", role="attack repulsed")])
    st.state("tunis", state="held")
    st.state("tunis", state="recovered")
    st.state("r4", line=chain(L8, L8b, L9))
    st.put("fleet", at=list(offset(ALGIERS, north=4000)), move="sail", via=L9[1:-1])
    conj(st)

    L10a = BON_TO_ALGIERS[::-1] + [SICILY_S, CAPE_PASSERO, SW_MOREA, CAPE_MATAPAN] + MALEA_TO_IST + [ISTANBUL]
    L10 = IST_TO_MALEA + [CAPE_MATAPAN, SW_MOREA, ZANTE, (20.2, 38.2), (20.35, 38.75), (19.6, 39.3), (18.7, 39.9), OTRANTO,
                          (19.85, 39.32), (20.18, 39.33), (20.12, 39.48), (20.0, 39.6), CORFU]
    st.step("otranto1537", "Otranto and Corfu", "1536–1537",
            """In 1536 Barbarossa was recalled to Constantinople to take command of 200 ships against the Kingdom of Naples. In July 1537 he landed at Otranto and took the town, the fortress of Castro and Ugento in Apulia. In August he and Lutfi Pasha took the Venetian islands of Syros, Aegina, Ios, Paros, Tinos, Karpathos, Kasos, Kythira and Naxos. At Corfu he stripped the countryside, but a garrison of 4,000 with 700 guns repelled assaults on the Old Fortress. These losses pushed Venice toward a Holy League.""",
            date=when(1537, 7, end=(1537, 9)), camera={"center": [20.0, 39.0], "zoom": 5.0},
            entities=[ent(*OTT, show=True), ent(*SULEIMAN, role="sultan")])
    st.state("r5", active=True, line=chain(L10a, L10))
    st.state("otranto", active=True, state="captured", by="o")
    st.state("corfu", active=True, state="held")
    st.put("fleet", at=list(offset(CORFU, east=6000)), move="sail", via=(L10a + L10)[1:-1])
    conj(st)

    L11 = [CORFU, (20.0, 39.6), (20.12, 39.48), (20.18, 39.33), (20.32, 39.2), PREVEZA_W, PREVEZA]
    st.step("preveza", "Preveza", "September 1538",
            """In February 1538 Pope Paul III assembled a Holy League of the papacy, Spain, the Empire, Venice and the Knights. On 28 September, near Preveza, Barbarossa's fleet defeated the League's combined fleet under Andrea Doria, despite the League's great advantage in numbers and tonnage. The victory secured Ottoman dominance over the Mediterranean until Lepanto in 1571.""",
            date=when(1538, 9, 28), camera={"center": [20.6, 38.8], "zoom": 7.0},
            entities=[ent("Battle of Preveza", "Q1054975", role="decisive victory"), ent(*DORIA, role="League commander"), ent(*OTT, show=True)])
    st.state("r5", line=chain(L10a, L10, L11))
    st.state("preveza", active=True, state="contested")
    st.put("fleet", at=list(offset(PREVEZA, east=-15000, north=-3000)), move="sail", via=L11[1:-1])
    conj(st)

    st.step("aegean1539", "Mopping up the Aegean", "1539–1541",
            """In summer 1539 Barbarossa took Skiathos, Skyros, Andros and Serifos, retook Castelnuovo, took Risan, and with Sinan Reis assailed Cattaro and Santa Veneranda near Pesaro. Venice signed peace in October 1540, accepting the Ottoman gains and paying 300,000 ducats. In 1540 he is said to have sacked Gibraltar, taking 75 prisoners. Charles V offered him the Admiralty and North African command; he refused, and in October 1541 the emperor himself besieged Algiers, but a storm wrecked the landing and he withdrew.""",
            date=when(1539, 6, end=(1541, 10)), camera={"center": [12.0, 37.8], "zoom": 3.6},
            entities=[ent(*CHARLES, role="siege of Algiers"), ent(*DORIA, role="commanded the fleet"), ent(*OTT, show=True)])
    st.state("algiers", state="held")
    st.state("gibraltar", active=True, state="burning")
    st.put("fleet", at=list(offset(ISTANBUL, east=-9000, north=-14000)), move="sail", via=PREVEZA_TO_MALEA + MALEA_TO_IST[1:])
    conj(st)

    L12 = (IST_TO_MALEA + [CAPE_MATAPAN, SW_MOREA, CAPE_SPARTIVENTO] + MESSINA_N2S[::-1]
           + TYRRH_TO_LIGURIA + [NICE])
    st.step("nice1543", "Nice and Toulon", "1543–1544",
            """In mid-May 1543 Barbarossa left the Sea of Marmara with a fleet carrying some 30,000 men to aid France. Passing the Strait of Messina, he called on Diego Gaetani, governor of Reggio Calabria, to surrender; Gaetani answered with cannon fire that killed three Turkish sailors. In August the French and Ottomans attacked Nice for Francis I: the town surrendered, but they could not take the castle, and in September they withdrew as an Imperial army moved to relieve it. He sacked San Remo and other Ligurian ports. Francis ordered Toulon evacuated and placed it in Barbarossa's hands, and for about six months it served as a Turkish base, with a mosque and a slave market. He was later recalled to Constantinople.""",
            date=when(1543, 5, end=(1544, 5)), camera={"center": [8.0, 41.5], "zoom": 5.0},
            entities=[ent("Siege of Nice", "Q815184", role="1543"), ent(*FRANCIS, role="French ally"), ent(*OTT, show=True)])
    st.state("r6", active=True, line=chain(L12))
    st.state("nice", active=True, state="contested")
    st.state("toulon", active=True, state="held", by="o")
    st.put("fleet", at=list(offset(NICE, east=2000, north=-9000)), move="sail", via=L12[1:-1])
    conj(st)

    L13 = ([NICE] + TYRRH_TO_LIGURIA[::-1][:4] + [ISCHIA, LIPARI] + MESSINA_N2S[1:]
           + [CAPE_SPARTIVENTO, SW_MOREA, CAPE_MATAPAN] + MALEA_TO_IST + [ISTANBUL])
    st.step("ischia1544", "The last Italian landings", "1544",
            """Leaving Provence in May 1544, Barbarossa hit San Remo a third time and took money from Genoa to spare its other towns. At Elba he threatened Piombino until its lord freed Sinan Reis's captured son. In July he landed at Ischia and Procida, driving off thirty galleys under Giannettino Doria, then crossed the strait for landings near Reggio and at Cariati. At Lipari he shelled the citadel for fifteen days until it fell, his last landing in Italy.""",
            date=when(1544, 5, end=(1544, 8)), camera={"center": [20.0, 39.8], "zoom": 3.8},
            entities=[ent("Lipari", "Q496389", role="last landing"), ent("Piombino", "Q157824", role="threatened"), ent(*GEN, role="paid him off")])
    st.state("r6", line=chain(L12, L13))
    st.state("lipari", active=True, state="captured", by="o")
    st.put("fleet", at=list(offset(ISTANBUL, east=-9000, north=-14000)), move="sail", via=L13[1:-1])
    conj(st)

    st.step("death1546", "Retirement and death", "1545–1546",
            """In 1545 Barbarossa sailed on his last campaign, shelling Spanish mainland ports and landing at Mallorca and Menorca for the final time. He went back to Constantinople and retired, leaving his son Hasan Pasha as his successor at Algiers. He dictated his memoirs to Muradi Sinan Reis. He died in 1546 in his seaside palace at Büyükdere on the Bosphorus and lies in a mausoleum built by the architect Sinan near the ferry port of Besiktas.""",
            date=when(1545, end=(1546, 7)), camera={"center": [22.0, 39.0], "zoom": 3.6},
            entities=[ent("Hasan Pasha", "Q3128171", role="son, ruler of Algiers"), ent(*OTT, show=True)])
    st.state("istanbul", state="held")
    st.put("fleet", at=list(offset(ISTANBUL, east=-9000, north=-14000)))

    features = [
        city("djerba", DJERBA, "Djerba", name="Djerba", kind="port"),
        city("goulette", GOULETTE, "La Goulette", name="La Goulette", kind="port"),
        city("tunis", TUNIS, "Tunis", name="Tunis", kind="city"),
        city("bejaia", BEJAIA, "Bougie", name="Béjaïa", kind="port"),
        city("jijel", JIJEL, "Jijel", name="Jijel", kind="port"),
        city("cherchell", CHERCHELL, "Cherchell", name="Cherchell", kind="port"),
        city("algiers", ALGIERS, "Algiers", name="Algiers", kind="city"),
        city("penon", PENON, "Peñón", name="Peñón of Algiers", qid="Q7179708", kind="site"),
        city("tlemcen", TLEMCEN, "Tlemcen", name="Tlemcen", qid="Q185134", kind="city"),
        city("oran", ORAN, "Oran", name="Oran", qid="Q131818", kind="port"),
        city("reggio", REGGIO, "Reggio", name="Reggio Calabria", kind="port"),
        city("cabrera", CABRERA, "Cabrera", name="Cabrera", kind="port"),
        city("istanbul", ISTANBUL, "Constantinople", name="Constantinople", qid="Q16869", kind="city"),
        city("coron", CORON, "Coron", name="Coron", kind="port"),
        city("otranto", OTRANTO, "Otranto", name="Otranto", kind="port"),
        city("corfu", CORFU, "Corfu", name="Corfu", kind="port"),
        city("nice", NICE, "Nice", name="Nice", kind="port"),
        city("toulon", TOULON, "Toulon", name="Toulon", kind="port"),
        city("gibraltar", GIBRALTAR, "Gibraltar", name="Gibraltar", kind="port"),
        city("lipari", LIPARI, "Lipari", name="Lipari", qid="Q496389", kind="port"),
        site("preveza", PREVEZA, "Battle of Preveza, 1538", "Battle of Preveza", "Q1054975"),
        march("r1", "Corsair voyages, 1503–1514", sea_chain(L1), route_kind="voyage"),
        march("r2", "Raids and the call to Constantinople, 1526–1532", sea_chain(L5), route_kind="voyage"),
        march("r3", "To Constantinople, 1532–33", sea_chain(L7), route_kind="voyage"),
        march("r4", "The 1534–35 campaign", sea_chain(L8), route_kind="voyage"),
        march("r5", "Otranto, Corfu, Preveza, 1537–38", sea_chain(L10), route_kind="voyage"),
        march("r6", "The French alliance, 1543–44", sea_chain(L12), route_kind="voyage"),
        march("oruc-route", "Oruç to Tlemcen, 1517–18", chain([ALGIERS, TLEMCEN]), route_kind="campaign"),
        region("regency", "extent", "Land held from Algiers", hull(ALGIERS, CHERCHELL, JIJEL, (3.0, 35.9), km=30), side="o"),
    ]
    return st.doc(
        schema=3, slug="hayreddin-barbarossa", kind="campaign",
        entity={"name": "Hayreddin Barbarossa", "wikidata": "Q200582"},
        title="Hayreddin Barbarossa, corsair admiral, 1504–1546", date_label="1504–1546", year=1504,
        period={"start": {"year": 1504}, "end": {"year": 1546, "month": 7}},
        camera={"center": [14.0, 38.0], "zoom": 3.6},
        intro="""Hayreddin Barbarossa was born on Lesbos and began as a sea trader and privateer with his brothers. From Djerba and La Goulette, then Cherchell, they raided the Christian coasts of Spain and Italy, and in 1516 took Algiers, which Oruç offered to the Ottoman sultan the next year. After Oruç died at Tlemcen in 1518, Khizr took the name Barbarossa and became the sultan's beylerbey at Algiers, and in 1533 Suleiman made him grand admiral. This story follows him from his first base on Djerba through Tunis, Preveza and Nice to his death at Constantinople in 1546, with the raiding years, the Habsburg counter-strokes and the French alliance in between. Every sailing line is a reconstruction between the named ports.""",
        outcome="Barbarossa served the Ottomans as beylerbey at Algiers and then as grand admiral, and established an Ottoman supremacy in the Mediterranean that lasted until Lepanto in 1571.",
        uncertainty="""Sailing lines are reconstructed between recorded ports, so waypoints at capes and straits are conjectural; the 1535 line follows the coast to Algiers. The area held from Algiers is an outline, not a border, and is kept through his loss of the town in 1524. His birth falls between 1466 and 1483. Accounts differ. Jijel was taken from Genoese control in 1514, or from the Spaniards in 1516. In 1516 the brothers took Algiers from the Spaniards as its ruler Abu Hamo Musa III fled, or were invited in by its ruler Sālim al-Tūmī, whom Oruç had strangled. Coron, Patras and Lepanto, taken by Doria in 1532, were recaptured by Yahya Pashazade Mehmed Bey, or by Barbarossa in April 1534. Charles V's 1535 force is given as 300 galleys and 24,000 soldiers, or as officially about 25,000 soldiers, with 412 ships by Cereceda's count. Barbarossa left Tunis well before the landing and raided the Tyrrhenian coast, or commanded the defence of La Goulette and Tunis, lost the ships he had left in the lake and escaped by Bône to Algiers. At Preveza his forces were led by Sinan Reis, or he led from the centre with Sinan Reis beside him; historian Roger Merriman found accounts of the battle "so contradictory that it is almost impossible to reach the truth". The 1543 fleet is given as 210 ships, or as 110 galleys and 50 galiots. Nice fell on 5 August 1543, or was attacked from 6 August and surrendered on 22 August, its castle untaken. The Habsburg–Ottoman truce is dated to 1544, or to 10 November 1545.""",
        legend=[{"swatch": "#b91c1c", "label": "Fleet route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Land held from Algiers", "style": "fill"}],
        sources=[{"title": "Hayreddin Barbarossa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Hayreddin_Barbarossa", "kind": "web"},
                 {"title": "Capture of Algiers (1516) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Capture_of_Algiers_(1516)", "kind": "web"},
                 {"title": "Capture of Peñón of Algiers (1529) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Capture_of_Pe%C3%B1%C3%B3n_of_Algiers_(1529)", "kind": "web"},
                 {"title": "Conquest of Tunis (1535) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Conquest_of_Tunis_(1535)", "kind": "web"},
                 {"title": "Battle of Preveza — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Preveza", "kind": "web"},
                 {"title": "Siege of Nice — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Nice", "kind": "web"},
                 {"title": "Cherchell — Wikipedia", "url": "https://en.wikipedia.org/wiki/Cherchell", "kind": "web"}],
        sides=[{"id": "o", "name": "Barbarossa and the Ottomans", "color": "#b91c1c", "polity": {"name": OTT[0], "wikidata": OTT[1]}}],
        units=[{"id": "fleet", "side": "o", "kind": "fleet", "label": "Barbarossa's fleet"}],
        features=features,
    )
