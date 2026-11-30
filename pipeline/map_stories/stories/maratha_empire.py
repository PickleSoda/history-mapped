"""Maratha Empire, 1674-1818 — map story builder (schema 3, expansion).
Sources: Wikipedia 'Maratha Empire', 'Third Battle of Panipat' and 'Third Anglo-Maratha War', read through brief/research.
Anchors: towns and forts from OSM/Wikidata points (places tool). Reconstructed: all march lines, all hand-made regions
(rough extents of Maratha reach), and the paths of units between named places."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

RAIGAD = (73.446, 18.236)
PRATAPGAD = (73.578, 17.936)
TORNA = (73.628, 18.269)
PANHALA = (74.113, 16.807)
SATARA = (74.004, 17.688)
KOLHAPUR = (74.241, 16.703)
PUNE = (73.855, 18.521)
NASHIK = (73.790, 20.011)
AHMEDNAGAR = (74.749, 19.093)
BIJAPUR = (75.718, 16.827)
GOLCONDA = (78.406, 17.387)
SANGAMESHWAR = (73.546, 17.202)
GINGEE = (79.396, 12.251)
BURHANPUR = (76.229, 21.312)
BHOPAL = (77.402, 23.259)
GWALIOR = (78.157, 26.204)
DELHI = (77.217, 28.666)
AGRA = (78.010, 27.175)
PANIPAT = (76.97, 29.39)
LAHORE = (74.314, 31.566)
NAGPUR = (79.082, 21.150)
CUTTACK = (85.879, 20.469)
ARCOT = (79.320, 12.908)
TRICHY = (78.688, 10.807)
SERINGAPATAM = (76.685, 12.423)
INDORE = (75.866, 22.725)
BARODA = (73.12, 22.18)
SURAT = (72.832, 21.209)
VASAI = (72.805, 19.343)
MAHIDPUR = (75.636, 23.515)
KOREGAON = (74.058, 18.645)
PATDUR = (76.214, 19.586)
ANUPSHAHR = (78.268, 28.357)
SHAHDARA = (77.290, 28.673)
BAGHPAT = (77.219, 28.943)
SAMALKHA = (77.009, 29.238)
DUR_CAMP = (76.99, 29.30)
PURANDAR = (73.970, 18.277)
SOLAPUR = (75.901, 17.670)
ASHTI = (75.410, 17.844)
ATTOCK = (72.361, 33.770)

MAR = ("Maratha Empire", "Q83618")
MUG = ("Mughal Empire", "Q33296")
DUR = ("Durrani Empire", "Q467627")
EIC = ("East India Company", "Q83164")

L_SOUTH = [BURHANPUR, (77.0, 20.2), AHMEDNAGAR, (75.2, 17.8), BIJAPUR]
L_GOLCONDA = [BIJAPUR, (77.0, 17.1), GOLCONDA]
L_GINGEE = [RAIGAD, (73.4, 16.5), (74.6, 14.8), (76.5, 13.2), GINGEE]
L_DELHI1719 = [SATARA, PUNE, NASHIK, BURHANPUR, BHOPAL, GWALIOR, DELHI]
L_BHOPAL = [PUNE, NASHIK, (76.5, 22.0), BHOPAL]
L_PALKHED = [PUNE, NASHIK]
L_DELHI1737 = [PUNE, BURHANPUR, BHOPAL, GWALIOR, DELHI]
L_BHONSLE = [NAGPUR, (78.5, 17.5), ARCOT, TRICHY]
L_BENGAL = [NAGPUR, (83.0, 21.8), CUTTACK, (87.0, 22.8)]
L_N1757 = [PUNE, BURHANPUR, GWALIOR, DELHI, PANIPAT, LAHORE]
L_BHAU = [PATDUR, BURHANPUR, BHOPAL, GWALIOR, AGRA, DELHI, PANIPAT]
L_DUR = [ANUPSHAHR, SHAHDARA, BAGHPAT, SAMALKHA, DUR_CAMP]
L_SHINDE = [PUNE, BHOPAL, GWALIOR]
L_SHINDE2 = [GWALIOR, AGRA, DELHI]
L_SOUTH_WAR = [PUNE, (75.0, 16.5), SERINGAPATAM]
L_HOLKAR = [INDORE, (76.5, 21.5), NASHIK, PUNE]
L_FLIGHT = [PUNE, PURANDAR, SATARA, KOREGAON, (74.5, 16.2), SOLAPUR, ASHTI]
L_BRIT = [(72.9, 19.0), PUNE]


def build() -> dict:
    st = Story()
    st.step("coronation", "Shivaji's kingdom at Raigad", "June 1674",
            """Shivaji had won his first forts from the Sultanate of Bijapur from 1645, starting with Torna, and built a compact realm in the hills of the western Deccan, with some 300 forts and naval bases on the west coast by his death. On 6 June 1674 he was crowned Chhatrapati at Raigad, sovereign of the new Maratha kingdom. The realm covered only about 4.1% of the subcontinent, though it was spread over large tracts. The heartland outline is a rough reconstruction around the hill forts of Raigad, Torna, Pratapgad and Panhala.""",
            date=when(1674, 6), camera={"center": [74.5, 17.8], "zoom": 5.6},
            entities=[ent(*MAR, role="the new kingdom", show=True), ent("Shivaji", "Q239505", role="founder, crowned Chhatrapati"),
                      ent(*MUG, role="the great neighbour to the north", show=True)])
    st.state("core", active=True, area=hull(RAIGAD, TORNA, PRATAPGAD, PANHALA, SATARA, PUNE, km=35))
    for f in ("raigad", "pune"):
        st.state(f, active=True)
    st.put("maratha", at=list(RAIGAD))

    st.step("aurangzeb-south", "Aurangzeb marches south", "1681 to 1689",
            """Shivaji died in 1680 and his son Sambhaji took the throne the next year. Emperor Aurangzeb, to break the alliance between his rebel son Akbar and the Marathas, moved south in 1681 with his whole court and an army one estimate puts at about 500,000. He went on to take the sultanates of Bijapur and Golconda, while Sambhaji led the Marathas against the Mughals with success for eight years. The emperor stayed in the Deccan for the rest of his reign, and the war cost his men and treasury dearly.""",
            date=when(1681, 1, end=(1689, 1)), camera={"center": [76.5, 18.0], "zoom": 5.0},
            entities=[ent("Aurangzeb", "Q485547", role="emperor in the Deccan"), ent("Sambhaji", "Q2737041", role="second Chhatrapati"),
                      ent(*MUG, show=True), ent(*MAR, show=True)])
    st.put("mughal", start=list(BURHANPUR), at=list(GOLCONDA), move="march", via=L_SOUTH[1:] + L_GOLCONDA[1:-1])
    conj(st)
    st.state("route-south", active=True, line=chain(L_SOUTH, L_GOLCONDA[1:]))
    for f in ("bijapur", "golconda"):
        st.state(f, active=True, state="captured", by="g")

    st.step("sambhaji", "Sambhaji taken; the court moves to Gingee", "1689 to 1700",
            """In February 1689 Sambhaji was ambushed and seized at Sangameshwar by Mughal troops and executed in March. His half-brother Rajaram took the throne while the Mughal siege of Raigad went on, and fled to Vishalgad and then to Gingee, in present-day Tamil Nadu. From there the Marathas raided Mughal territory and won forts back under commanders such as Santaji Ghorpade and Dhanaji Jadhav. Rajaram offered a truce in 1697, which Aurangzeb turned down. Rajaram died in 1700 and his widow Tarabai took control in the name of her son, Shivaji II.""",
            date=when(1689, 2, end=(1700, 3)), camera={"center": [76.5, 16.0], "zoom": 5.0},
            entities=[ent("Sambhaji", "Q2737041", role="captured and executed"), ent("Aurangzeb", "Q485547"),
                      ent(*MAR, show=True), ent("Gingee Fort", "Q3536493", role="Rajaram's refuge")])
    st.state("route-south", active=False)
    st.state("gingee", active=True)
    st.state("sangameshwar", active=True, state="contested")
    st.put("maratha", start=list(RAIGAD), at=list(GINGEE), move="march", via=L_GINGEE[1:-1])
    conj(st)
    st.state("route-gingee", active=True, line=chain(L_GINGEE))

    st.step("shahu", "Aurangzeb's death and a divided house", "1707",
            """Aurangzeb died in 1707 after a quarter-century in the south. The new emperor, Bahadur Shah I, released Shivaji's grandson Shahu, who claimed the throne against his aunt Tarabai and her son. Two rival seats of government came into being, Shahu's at Satara and Tarabai's at Kolhapur, and the Mughal-Maratha war turned three-cornered. In 1713 Shahu named Balaji Vishwanath as his Peshwa, and the Peshwa won Mughal recognition of Shahu as Shivaji's rightful heir. In later decades the Peshwas, of the Bhat family, became the effective rulers of the state.""",
            date=when(1707), camera={"center": [75.5, 17.5], "zoom": 5.6},
            entities=[ent("Shahu I", "Q3633171", role="Chhatrapati at Satara"), ent("Balaji Vishwanath", "Q4849857", role="Peshwa from 1713"),
                      ent(*MAR, show=True)])
    st.hide("mughal")
    st.hide("maratha")
    st.state("route-gingee", active=False)
    st.state("gingee", active=False)
    st.state("sangameshwar", active=False)
    for f in ("satara", "kolhapur"):
        st.state(f, active=True, state="contested")
    st.state("core", area=hull(RAIGAD, PUNE, SATARA, KOLHAPUR, PANHALA, km=50))

    st.step("delhi-1719", "To Delhi with the Sayyids", "1719",
            """Balaji Vishwanath led a Maratha force to Delhi in 1719 alongside Sayyid Hussain Ali, the Mughal governor of the Deccan, and the emperor Farrukhsiyar was deposed. The new teenage emperor, a puppet of the Sayyid brothers, granted Shahu the right to collect chauth and sardeshmukhi from the six Mughal provinces of the Deccan, and full possession of the lands Shivaji had held in 1680. Balaji also won the release of Shahu's mother, Yesubai, from Mughal captivity. From Shahu's time the Marathas recognised the Mughal emperor as their nominal overlord.""",
            date=when(1719), camera={"center": [76.0, 23.0], "zoom": 4.6},
            entities=[ent("Balaji Vishwanath", "Q4849857", role="led the Maratha force"), ent(*MUG, role="its emperor was deposed", show=True),
                      ent(*MAR, show=True)])
    st.put("maratha2", at=list(SATARA))
    st.put("maratha2", at=list(DELHI), move="march", via=L_DELHI1719[1:-1])
    conj(st)
    st.state("route-1719", active=True, line=chain(L_DELHI1719))
    st.state("delhi", active=True)
    for f in ("bijapur", "golconda"):
        st.state(f, active=False)

    st.step("bajirao", "Baji Rao I breaks out of the Deccan", "1728 to 1740",
            """Baji Rao I became Peshwa in 1720, after his father's death. On 28 February 1728 he defeated the Nizam, Qamar-ud-din Khan, at Palkhed near Nashik. In 1737 the Marathas raided the outskirts of Delhi, and the Nizam, coming to the Mughals' aid, was beaten at Bhopal, after which the Mughals paid a large tribute and ceded Malwa. His brother Chimaji Appa took Vasai from the Portuguese in 1739. Baji Rao is credited with expanding the kingdom tenfold, from 3% to 30% of the modern Indian landscape, between 1720 and 1740.""",
            date=when(1728, 2, end=(1740, 4)), camera={"center": [75.5, 22.0], "zoom": 4.6},
            entities=[ent("Baji Rao I", "Q2514706", role="Peshwa"), ent(*MUG, show=True), ent(*MAR, show=True),
                      ent("Portuguese India", "Q323904", role="lost Vasai")])
    st.put("maratha2", start=list(DELHI), at=list(DELHI))
    st.hide("maratha2")
    st.put("peshwa", at=list(PUNE))
    st.put("peshwa", at=list(DELHI), move="march", via=L_DELHI1737[1:-1])
    conj(st)
    st.state("route-1737", active=True, line=chain(L_DELHI1737))
    st.state("route-1719", active=False)
    st.state("palkhed", active=True, state="held")
    st.state("vasai", active=True, state="captured", by="m")
    st.state("bhopal", active=True)
    st.state("reach", active=True, area=hull(KOLHAPUR, SATARA, PUNE, SURAT, BARODA, INDORE, BHOPAL, BURHANPUR, km=70))
    st.state("core", active=False)

    st.step("bhonsle-east", "Raghuji Bhonsle in the south and east", "1740 to 1751",
            """While the Peshwa's armies pressed north, Raghuji Bhonsle of Nagpur turned both south and east. In 1740 he beat the Nawab of Arcot, Dost Ali, at the Damalcherry pass and took Arcot, then forced Chanda Sahib to surrender Trichinopoly in March 1741. Between 1741 and 1748 he launched six expeditions into Bengal, and Odisha was annexed. In 1751 the Nawab Alivardi Khan ceded Cuttack and agreed to pay an annual chauth. Sources of the time record the plundering and killing in Bengal.""",
            date=when(1740, 1, end=(1751, 12)), camera={"center": [80.5, 17.5], "zoom": 4.6},
            entities=[ent(*MAR, show=True), ent(*MUG, role="Bengal was its province", show=False)])
    st.hide("peshwa")
    st.put("bhonsle", at=list(NAGPUR))
    st.put("bhonsle", at=list(TRICHY), move="march", via=L_BHONSLE[1:-1])
    conj(st)
    st.state("route-south-east", active=True, line=chain(L_BHONSLE))
    st.state("cuttack", active=True, state="captured", by="m")
    st.state("bengal", active=True, area=hull(NAGPUR, CUTTACK, (87.0, 22.8), (84.0, 24.5), km=60))
    st.state("route-1737", active=False)
    st.state("arcot", active=True)
    st.state("palkhed", active=False)

    st.step("delhi-1757", "Raghunath Rao reaches Delhi and Lahore", "1756 to 1758",
            """After the Afghan Ahmad Shah Abdali plundered Delhi in 1756 and withdrew, Raghunath Rao, brother of the Peshwa Balaji Bajirao, pushed into the gap. Delhi was taken by his army in August 1757 against the Afghan garrison. In 1758 Raghunath Rao and Adina Beg Khan, with Sikh help, drove the Afghans out of Lahore, and the Maratha and Sikh horse pursued them and took Attock. This was the high-water mark of Maratha expansion. Delhi was sacked ten times by the Marathas between 1737 and 1788.""",
            date=when(1757, 8, end=(1758, 12)), camera={"center": [75.5, 27.5], "zoom": 4.6},
            entities=[ent("Raghunathrao", "Q7283047", role="commander"), ent(*MAR, show=True), ent(*DUR, role="its garrison was beaten", show=True)])
    st.hide("bhonsle")
    st.put("north", at=list(PUNE))
    st.put("north", at=list(LAHORE), move="march", via=L_N1757[1:-1])
    conj(st)
    st.state("route-north", active=True, line=chain(L_N1757))
    st.state("delhi", state="captured", by="m")
    st.state("route-south-east", active=False)
    st.state("lahore", active=True, state="contested")
    st.state("attock", active=True, state="captured", by="m")
    st.state("arcot", active=False)
    st.state("bengal", active=False)
    st.state("reach", area=hull(KOLHAPUR, PUNE, SURAT, INDORE, GWALIOR, DELHI, LAHORE, CUTTACK, km=80))

    st.step("bhau-march", "Sadashivrao Bhau marches north", "1760",
            """To answer the Afghan return, a fresh army under Sadashivrao Bhau, third in authority after the Chhatrapati and the Peshwa, set out north from Patdur on 14 March 1760. One estimate puts it at 45,000 to 60,000 troops with roughly 200,000 non-combatants, many of them pilgrims; the bulk of the army stayed in the Deccan with the Peshwa. Ahmad Shah Durrani, backed by the Rohillas of Najib-ud-Daula, won over Shuja-ud-Daula of Oudh at Anupshahr. In late October he crossed the Yamuna at Baghpat, and the Marathas dug in at Panipat, each army now blocking the other's road home.""",
            date=when(1760, 3, end=(1760, 12)), camera={"center": [76.5, 25.0], "zoom": 4.6},
            entities=[ent("Sadashivrao Bhau", "Q3632646", role="commander"), ent(*DUR, role="invading army", show=True), ent(*MAR, show=True)])
    st.hide("north")
    st.put("bhau", at=list(PATDUR))
    st.put("bhau", at=list(PANIPAT), move="march", via=L_BHAU[1:-1])
    conj(st)
    st.put("durrani", at=list(ANUPSHAHR))
    st.put("durrani", at=list(DUR_CAMP), move="march", via=L_DUR[1:-1])
    conj(st)
    st.state("route-bhau", active=True, line=chain(L_BHAU))
    st.state("route-north", active=False)
    st.state("lahore", active=False)
    st.state("attock", active=False)
    st.state("reach", area=hull(KOLHAPUR, PUNE, SURAT, INDORE, GWALIOR, DELHI, CUTTACK, km=80))

    st.step("panipat", "The Third Battle of Panipat", "14 January 1761",
            """On 14 January 1761, after two months of skirmishes around the besieged Maratha camp, the Maratha army met Ahmad Shah Durrani and his allies at Panipat, about 97 km north of Delhi. The Afghan side destroyed several Maratha flanks and won. Losses on both sides are heavily disputed; it is believed that 60,000 to 70,000 troops were killed in the fighting. According to the eyewitness chronicle of Kashi Raja, about 40,000 Maratha prisoners were massacred the next day. Shejwalkar put the Maratha dead, soldiers and non-combatants, during and after the battle, at no fewer than 100,000.""",
            date=when(1761, 1), camera={"center": [77.0, 29.4], "zoom": 7.0},
            entities=[ent("Third Battle of Panipat", "Q1259218", role="the decisive battle"), ent("Sadashivrao Bhau", "Q3632646", role="killed in the battle"),
                      ent(*DUR, show=True), ent(*MAR, show=True)])
    st.state("panipat", active=True, state="contested")
    st.state("reach", area=hull(KOLHAPUR, PUNE, SURAT, INDORE, GWALIOR, BHOPAL, km=80))

    st.step("shinde", "Mahadaji Shinde restores Maratha power", "1771 to 1788",
            """Panipat did not end Maratha power, and Peshwa Madhavrao I, who died in 1772, is credited with its revival. In early 1771 Mahadaji Shinde of Gwalior recaptured Delhi and installed Shah Alam II as a puppet on the Mughal throne. Assisted by Benoit de Boigne, Shinde beat the Jats and Rohillas, and Delhi stayed under Maratha control for three decades. He took the fortress of Gwalior in 1783 and was named deputy regent of Mughal affairs in 1784. In 1788 the Rohilla chief Ghulam Kadir seized Delhi and blinded Shah Alam II. Mahadaji killed him, took Delhi on 2 October and restored the emperor to the throne, acting as his protector.""",
            date=when(1771, 1, end=(1788, 10)), camera={"center": [77.0, 26.5], "zoom": 5.0},
            entities=[ent("Madhavrao I", "Q5971343", role="Peshwa credited with the revival"), ent("Shah Alam II", "Q719449", role="emperor under Maratha protection"),
                      ent(*MAR, show=True), ent(*MUG, show=True)])
    st.hide("bhau"); st.hide("durrani")
    st.put("shinde", at=list(PUNE))
    st.put("shinde", at=list(DELHI), move="march", via=L_SHINDE[1:] + L_SHINDE2[1:-1])
    conj(st)
    st.state("route-bhau", active=False)
    st.state("panipat", active=False)
    st.state("gwalior", active=True, state="captured", by="m")
    st.state("delhi", state="held")
    st.state("reach", area=hull(KOLHAPUR, PUNE, SURAT, INDORE, GWALIOR, DELHI, AGRA, CUTTACK, km=80))

    st.step("wars-with-company", "The Company and Mysore", "1775 to 1799",
            """The East India Company stepped into Maratha affairs in 1775, backing Raghunath Rao's claim to be Peshwa. Maratha forces under Tukoji Rao Holkar and Mahadaji Shinde beat a British force at Wadgaon, but the British disavowed the heavy surrender terms, and the war ended in 1782 with the pre-war position restored and Raghunath Rao dropped. From 1785 to 1787 the Marathas fought Tipu Sultan of Mysore, and victory at Gajendragad pushed their border to the Tungabhadra. From 1790 their cavalry helped the Company against Mysore, which fell in 1799, and then raided the region for plunder.""",
            date=when(1775, 1, end=(1799, 5)), camera={"center": [76.0, 15.5], "zoom": 5.0},
            entities=[ent("Raghunathrao", "Q7283047", role="claimant the Company backed"), ent("Tipu Sultan", "Q10088", role="ruler of Mysore"),
                      ent(*EIC, role="intervening power", show=True), ent(*MAR, show=True)])
    st.hide("shinde")
    st.put("south", at=list(PUNE))
    st.put("south", at=list(SERINGAPATAM), move="march", via=L_SOUTH_WAR[1:-1])
    conj(st)
    st.state("seringapatam", active=True, state="contested")

    st.step("second-war", "Poona, Bassein and the Second Anglo-Maratha War", "1802 to 1805",
            """In 1802 Yashwantrao Holkar marched on Pune and defeated the Peshwa Baji Rao II, who fled on a British warship and signed the treaty of Bassein, in effect becoming a client of the British. The Gaekwad of Baroda had already accepted British protection on 26 July 1802. In response the Bhonsle and Shinde attacked the British, and both were beaten in the Second Anglo-Maratha War of 1803 to 1805; Daulat Rao Scindia ceded Haryana by the treaty of Surji-Anjangaon on 30 December 1803. The frontier of British India reached the Yamuna, and defeat at Delhi in 1803 cost the Marathas their influence there.""",
            date=when(1802, 5, end=(1805, 12)), camera={"center": [76.0, 22.0], "zoom": 4.7},
            entities=[ent("Baji Rao II", "Q4848887", role="Peshwa, driven from Pune"), ent("Second Anglo-Maratha War", "Q233642", role="the war"),
                      ent("Baroda State", "Q808575", role="took British protection"), ent("Indore State", "Q716890", role="Holkar's state"),
                      ent(*EIC, show=True), ent(*MAR, show=True)])
    st.hide("south")
    st.put("holkar", at=list(INDORE))
    st.put("holkar", at=list(PUNE), move="march", via=L_HOLKAR[1:-1])
    conj(st)
    st.state("delhi", state="captured", by="b")
    st.state("seringapatam", active=False)
    st.state("reach", area=hull(KOLHAPUR, PUNE, SURAT, INDORE, GWALIOR, NAGPUR, km=80))

    st.step("third-war", "The Third Anglo-Maratha War", "1817 to 1818",
            """In 1817 the Peshwa, with Mudhoji II Bhonsle of Nagpur and Malharrao Holkar III of Indore, rose against the Company to regain the power lost by the treaty of Bassein; Scindia was pressed into neutrality. The Company won quickly at Khadki, Sitabuldi near Nagpur and Mahidpur, and a Company force of 500 infantry and 200 horse held Koregaon on 1 January 1818. Baji Rao II fled south towards Karnataka, doubled back towards Solapur, lost his general Bapu Gokhale at Ashti and surrendered on 3 June 1818. He was pensioned at Bithur near Kanpur, most of his lands went to the Bombay Presidency, and Satara was kept as a princely state until 1848.""",
            date=when(1817, 11, end=(1818, 6)), camera={"center": [76.0, 20.0], "zoom": 5.2},
            entities=[ent("Third Anglo-Maratha War", "Q617210", role="the final war"), ent("Baji Rao II", "Q4848887", role="last Peshwa"),
                      ent(*EIC, role="victor", show=True), ent(*MAR, show=True)])
    st.hide("holkar")
    st.put("peshwa2", at=list(PUNE))
    st.put("peshwa2", at=list(ASHTI), move="march", via=L_FLIGHT[1:-1])
    conj(st)
    st.put("company", at=[72.9, 19.0])
    st.put("company", at=list(PUNE), move="march", via=[(73.4, 18.9)])
    st.state("mahidpur", active=True, state="contested")
    st.state("koregaon", active=True, state="held")
    st.state("reach", area=hull(SATARA, KOLHAPUR, km=35))
    st.state("annexed", active=True, state="captured", by="b", area=hull(PUNE, NASHIK, AHMEDNAGAR, km=50))

    features = [
        city("raigad", RAIGAD, "Raigad", name="Raigad Fort", kind="site"),
        city("pune", PUNE, "Pune", name="Pune", qid="Q1538", kind="city"),
        city("satara", SATARA, "Satara", name="Satara", kind="city"),
        city("kolhapur", KOLHAPUR, "Kolhapur", name="Kolhapur", kind="city"),
        city("bijapur", BIJAPUR, "Bijapur", name="Bijapur", kind="city"),
        city("golconda", GOLCONDA, "Golconda", name="Golconda", kind="site"),
        city("sangameshwar", SANGAMESHWAR, "Sangameshwar", name="Sangameshwar", kind="town"),
        city("gingee", GINGEE, "Gingee", name="Gingee Fort", qid="Q3536493", kind="site"),
        city("delhi", DELHI, "Delhi", name="Delhi", qid="Q1353", kind="city"),
        city("palkhed", NASHIK, "Palkhed (near Nashik)", name="Battle of Palkhed", kind="site"),
        city("vasai", VASAI, "Vasai", name="Vasai", kind="port"),
        city("bhopal", BHOPAL, "Bhopal", name="Bhopal", kind="city"),
        city("cuttack", CUTTACK, "Cuttack", name="Cuttack", kind="city"),
        city("arcot", ARCOT, "Arcot", name="Arcot", kind="city"),
        city("lahore", LAHORE, "Lahore", name="Lahore", kind="city"),
        city("attock", ATTOCK, "Attock", name="Attock", kind="town"),
        city("gwalior", GWALIOR, "Gwalior", name="Gwalior", kind="city"),
        city("seringapatam", SERINGAPATAM, "Seringapatam", name="Srirangapatna", kind="city"),
        city("mahidpur", MAHIDPUR, "Mahidpur", name="Mahidpur", kind="site"),
        city("koregaon", KOREGAON, "Koregaon", name="Koregaon", kind="village"),
        site("panipat", PANIPAT, "Third Battle of Panipat, 1761", "Third Battle of Panipat", "Q1259218"),
        region("core", "extent", "Maratha heartland (rough)", hull(RAIGAD, TORNA, PRATAPGAD, PANHALA, SATARA, PUNE, km=35), side="m"),
        region("reach", "extent", "Maratha reach (rough)", hull(KOLHAPUR, SATARA, PUNE, SURAT, BARODA, INDORE, BHOPAL, BURHANPUR, km=70), side="m"),
        region("bengal", "influence", "Bhonsle raids and Odisha", hull(NAGPUR, CUTTACK, (87.0, 22.8), km=60), side="m"),
        region("annexed", "front", "Peshwa lands annexed, 1818", hull(PUNE, NASHIK, AHMEDNAGAR, km=50), side="b"),
        march("route-south", "Aurangzeb's march south", chain(L_SOUTH, L_GOLCONDA[1:]), route_kind="campaign"),
        march("route-gingee", "Rajaram to Gingee", chain(L_GINGEE), route_kind="campaign"),
        march("route-1719", "To Delhi, 1719", chain(L_DELHI1719), route_kind="campaign"),
        march("route-1737", "Baji Rao's march to Delhi, 1737", chain(L_DELHI1737), route_kind="campaign"),
        march("route-south-east", "Bhonsle to Trichinopoly", chain(L_BHONSLE), route_kind="campaign"),
        march("route-north", "Raghunath Rao's march, 1757", chain(L_N1757), route_kind="campaign"),
        march("route-bhau", "Bhau's march to Panipat", chain(L_BHAU), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="maratha-empire", kind="expansion",
        entity={"name": "Maratha Empire", "wikidata": "Q83618"},
        title="The Maratha Empire, 1674-1818", date_label="1674-1818", year=1674,
        period={"start": {"year": 1674, "month": 6}, "end": {"year": 1818, "month": 6}},
        camera={"center": [77.0, 20.5], "zoom": 4.3},
        intro="""In 1674 Shivaji, a Maratha noble from the hills of the western Deccan, was crowned Chhatrapati at Raigad, the head of a small but fortified kingdom carved out of the Sultanate of Bijapur. Emperor Aurangzeb spent the last quarter-century of his reign in the Deccan fighting it, at great cost to his men and treasury. In the 18th century, under the Peshwas, the Marathas rode into Malwa, Gujarat, Bengal, Delhi and the Punjab, and at Panipat in 1761 were beaten by an Afghan army. They rebuilt, held Delhi for three decades, and were broken by the East India Company in 1817 and 1818. This story follows the main thrusts in date order.""",
        outcome="The Company broke the confederacy in 1817 and 1818, annexed most of the Peshwa's lands and kept Satara as a princely state until 1848.",
        uncertainty="""Every march line and every unit path is a reconstruction from named stops; the exact routes are not recorded. The regions (the heartland, the reach and the Bengal area) are rough hulls around named places, not real borders; real extents shifted and were mostly claims to tribute. Troop numbers, such as about 500,000 for Aurangzeb's army and 45,000 to 60,000 for Bhau's, are given without a named source and are uncertain. The losses at Panipat are disputed: 60,000 to 70,000 troops killed in the fighting is the believed figure, while Shejwalkar counts at least 100,000 Marathas, soldiers and non-combatants, dead during and after the battle. Accounts differ on when Bhau's army retook Delhi: December 1759 in one, August 1760 in another. Fort positions are approximate. Palkhed is placed at Nashik, as the battle was fought at the village of Palkhed near that city. The Peshwa's 1818 flight is traced only as far as Ashti, taken to be the village of that name near Pandharpur, an unconfirmed identification; where he surrendered is not given.""",
        legend=[{"swatch": "#f59e0b", "label": "Maratha reach (rough)", "style": "fill"},
                {"swatch": "#b91c1c", "label": "March (reconstructed)", "style": "line"}],
        sources=[{"title": "Maratha Empire - Wikipedia", "url": "https://en.wikipedia.org/wiki/Maratha_Empire", "kind": "web"},
                 {"title": "Shivaji - Wikipedia", "url": "https://en.wikipedia.org/wiki/Shivaji", "kind": "web"},
                 {"title": "Third Battle of Panipat - Wikipedia", "url": "https://en.wikipedia.org/wiki/Third_Battle_of_Panipat", "kind": "web"},
                 {"title": "Third Anglo-Maratha War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Third_Anglo-Maratha_War", "kind": "web"}],
        sides=[{"id": "m", "name": "Marathas", "color": "#f59e0b", "polity": {"name": MAR[0], "wikidata": MAR[1]}},
               {"id": "g", "name": "Mughals", "color": "#15803d", "polity": {"name": MUG[0], "wikidata": MUG[1]}},
               {"id": "d", "name": "Durrani and allies", "color": "#7c3aed", "polity": {"name": DUR[0], "wikidata": DUR[1]}},
               {"id": "b", "name": "East India Company", "color": "#b91c1c", "polity": {"name": EIC[0], "wikidata": EIC[1]}}],
        units=[{"id": "maratha", "side": "m", "kind": "army", "label": "Maratha army"},
               {"id": "maratha2", "side": "m", "kind": "army", "label": "Balaji's force"},
               {"id": "mughal", "side": "g", "kind": "army", "label": "Aurangzeb's army"},
               {"id": "peshwa", "side": "m", "kind": "army", "label": "Baji Rao's army"},
               {"id": "bhonsle", "side": "m", "kind": "army", "label": "Raghuji Bhonsle"},
               {"id": "north", "side": "m", "kind": "army", "label": "Raghunath Rao"},
               {"id": "bhau", "side": "m", "kind": "army", "label": "Bhau's army"},
               {"id": "durrani", "side": "d", "kind": "army", "label": "Ahmad Shah's army"},
               {"id": "shinde", "side": "m", "kind": "army", "label": "Mahadaji Shinde"},
               {"id": "south", "side": "m", "kind": "army", "label": "Maratha cavalry"},
               {"id": "holkar", "side": "m", "kind": "army", "label": "Yashwantrao Holkar"},
               {"id": "peshwa2", "side": "m", "kind": "army", "label": "Peshwa Baji Rao II"},
               {"id": "company", "side": "b", "kind": "army", "label": "Company army"}],
        features=features,
    )
