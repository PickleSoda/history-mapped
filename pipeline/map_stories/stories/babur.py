"""Babur from Fergana to Kabul and Delhi, 1494-1530 — map story builder (schema 3, expansion).
Sources: the Wikipedia articles on Babur, the First Battle of Panipat, Khanwa, Chanderi and Ghaghra, read through `brief` and `research`.
Anchors: cities and battle sites from their P625 (Wikidata), Panipat and Samarkand also OSM; Akhsikath from its P625 (Q2495429).
Reconstructed: every march line and waypoint, and the extent regions (hulls round named places), none traced by the sources."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

ANDIJAN = (72.351, 40.783)      # P625
AKH = (71.451, 40.887)          # Akhsikath P625 (Q2495429)
KHUJAND = (69.62, 40.28)        # waypoint
SAMARKAND = (66.976, 39.655)    # P625
TASHKENT = (69.279, 41.311)     # P625
HISSAR = (68.7, 38.5)           # waypoint
KUNDUZ = (68.85, 36.73)         # waypoint
HINDUKUSH = (69.4, 35.3)        # waypoint, passes north of Kabul
KABUL = (69.166, 34.533)        # P625
BAMIYAN = (67.82, 34.82)        # waypoint
HERAT = (62.203, 34.342)        # P625
GHAZNI = (68.42, 33.55)         # waypoint
KANDAHAR = (65.716, 31.621)     # P625
JALALABAD = (70.45, 34.43)      # waypoint
KHYBER = (71.144, 34.094)       # OSM pass
PESHAWAR = (71.568, 34.014)     # P625
ATTOCK = (72.25, 33.9)          # Indus crossing, approximate
LAHORE = (74.344, 31.550)       # P625
DIPALPUR = (73.653, 30.671)     # P625 (Q2985681)
SIRHIND = (76.38, 30.64)        # approximate
PANIPAT = (76.973, 29.402)      # battle P625
DELHI = (77.217, 28.667)        # P625
AGRA = (78.02, 27.18)           # P625
KHANWA = (77.543, 27.035)       # battle P625
GWALIOR = (78.178, 26.213)      # P625
CHANDERI = (78.1, 24.7)         # battle P625
KANAUJ = (79.92, 27.05)         # waypoint
ALLAHABAD = (81.85, 25.45)      # waypoint on the Ganges
BUXAR = (83.98, 25.57)          # waypoint
GHAGHRA = (84.8, 25.8)          # battle P625
SAMBHAL = (78.56, 28.58)        # approximate

K_FERG_SAM = [AKH, KHUJAND, (68.0, 39.9), SAMARKAND]
K_SAM_TASH = [SAMARKAND, (68.4, 40.1), KHUJAND, TASHKENT]
K_TASH_KAB = [TASHKENT, KHUJAND, (69.0, 39.9), HISSAR, KUNDUZ, HINDUKUSH, KABUL]
K_KAB_HER = [KABUL, BAMIYAN, (64.5, 34.6), HERAT]
K_HER_KAB = [HERAT, (64.5, 34.6), BAMIYAN, KABUL]
K_KAB_SAM = [KABUL, HINDUKUSH, KUNDUZ, HISSAR, SAMARKAND]
K_SAM_KAB = [SAMARKAND, HISSAR, KUNDUZ, HINDUKUSH, KABUL]
K_KAB_KAN = [KABUL, GHAZNI, (66.8, 32.4), KANDAHAR]
K_KAN_LAH = [KANDAHAR, GHAZNI, KABUL, JALALABAD, KHYBER, PESHAWAR, ATTOCK, (73.3, 32.9), LAHORE]
K_LAH_DIP = [LAHORE, DIPALPUR]
K_DIP_PES = [DIPALPUR, LAHORE, (73.3, 32.9), ATTOCK, PESHAWAR]
K_PES_LAH = [PESHAWAR, ATTOCK, (73.3, 32.9), LAHORE]
K_LAH_PAN = [LAHORE, (75.5, 31.0), SIRHIND, (76.7, 29.9), PANIPAT]
K_PAN_AGRA = [PANIPAT, DELHI, (77.7, 27.9), AGRA]
K_AGRA_KHANWA = [AGRA, KHANWA]
K_KHANWA_CHAN = [KHANWA, GWALIOR, (78.2, 25.4), CHANDERI]
K_CHAN_GHAG = [CHANDERI, (79.0, 26.0), KANAUJ, (80.9, 26.4), ALLAHABAD, BUXAR, GHAGHRA]
K_GHAG_AGRA = [GHAGHRA, BUXAR, ALLAHABAD, KANAUJ, AGRA]

TIMURID = ("Timurid Empire", "Q484195")
FERGANA = ("Principality of Fergana", "Q131127812")
BUKHARA = ("Khanate of Bukhara", "Q577668")
SAFAVID = ("Safavid Iran", "Q18234383")
DELHI_SULT = ("Delhi Sultanate", "Q229411")
MUGHAL = ("Mughal Empire", "Q33296")
BABUR = ("Babur", "Q797848")


def build() -> dict:
    st = Story()
    rid = "route"

    st.step("fergana", "A boy king in Fergana", "1494", """In June 1494 Umar Shaikh Mirza, the Timurid ruler of Fergana, died when a dovecote beside his palace gave way, and his eldest son Babur, aged eleven, took the throne at Akhsikath. Uncles on neighbouring thrones and nobles who preferred his younger brother Jahangir threatened him from the start. His maternal grandmother Aisan Daulat Begum did much to hold the kingdom together. Around him ruled Timurid and Chinggisid relatives who fought constantly, above all over Samarkand to the west, then held by his paternal cousin. The boy's ambition fixed on that city.""",
            date=when(1494, 6, end=(1496, 12)),
            camera={"center": [70.5, 40.6], "zoom": 5.4},
            entities=[ent(*BABUR, role="Timurid prince, ruler of Fergana"), ent(*FERGANA, role="his inheritance", show=True),
                      ent("Umar Shaikh Mirza II", "Q3351845", role="his father"), ent(*TIMURID, role="the wider dynasty's realm", show=True)])
    st.state("andijan", active=True)
    st.state("fergana-area", active=True, area=hull(ANDIJAN, AKH, KHUJAND, km=40))
    st.put("babur", at=list(AKH))

    st.step("samarkand1", "Samarkand taken and lost", "1497", """In 1497 Babur laid siege to Samarkand for about seven months and finally won it, aged fifteen. Desertions thinned his army, and he fell seriously ill. Meanwhile nobles at home who favoured his brother seized Fergana, some 350 km away. While he marched to recover it he left Samarkand to Sultan Ali Mirza and found himself with neither land. He had held the city for about a hundred days, and he counted its loss his greatest, brooding on it even after his conquests in India. The attempt began a pattern of conquests that slipped away.""",
            date=when(1497, 5, end=(1497, 12)),
            camera={"center": [68.8, 40.1], "zoom": 5.6},
            entities=[ent(*BABUR, role="besieger"), ent("Siege of Samarkand", "Q7510367", role="the 1497 siege"), ent(*TIMURID, show=True),
                      ent("Sultan Ali Mirza", "Q16703137", role="left in the city")])
    st.state("samarkand", active=True, state="captured", by="babur")
    st.state("fergana-area", active=False)
    st.state(rid, active=True, line=chain(K_FERG_SAM))
    st.put("babur", at=list(SAMARKAND), move="march", via=K_FERG_SAM[1:-1]); conj(st)
    st.note(offset(SAMARKAND, north=-45_000), "Held about 100 days", "event")

    st.step("samarkand2", "Shaybani and the lost homeland", "1500–1501", """After three years of building an army, with many recruits from Badakhshan, Babur besieged Samarkand again in 1500 and 1501 and briefly held it. Then Muhammad Shaybani, Khan of the Uzbeks, besieged him there. To leave safely Babur had to give his sister Khanzada to Shaybani in marriage. He tried to retake Fergana and lost the battle, and fled with a few followers into the mountains, living among hill tribes. Shaybani went on to found the Khanate of Bukhara.""",
            date=when(1500, 1, end=(1501, 12)),
            entities=[ent(*BABUR, role="besieged in Samarkand"), ent(*BUKHARA, role="Shaybani's khanate", show=True), ent("Siege of Samarkand", "Q7510370", role="the 1501 siege"),
                      ent(*TIMURID, show=True)])
    st.state(rid, line=chain(K_FERG_SAM, [SAMARKAND, (68.4, 40.1)]))
    st.state("bukhara", active=True)
    st.put("babur", at=list(SAMARKAND))
    st.note(offset(SAMARKAND, east=30_000, north=-45_000), "Khanzada given to Shaybani", "event")

    st.step("exile", "Exile in Tashkent", "1502", """By 1502 Babur had given up hope of Fergana. He went to Tashkent, ruled by his maternal uncle, who gave him a cold welcome. He wrote that he endured much poverty and humiliation there, with no country and no hope of one. Ten years after taking the throne he had won and lost several short-lived victories and lived on the help of friends and peasants. Kabul, on the far side of the Hindu Kush, was about to offer the chance he lacked.""",
            date=when(1502, 1, end=(1503, 12)),
            entities=[ent(*BABUR, role="exile"), ent(*BUKHARA, show=True)])
    st.state("tashkent", active=True)
    st.state("samarkand", state=None)
    st.state("fergana-area", active=False)
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH))
    st.put("babur", start=list(SAMARKAND), at=list(TASHKENT), move="retreat", via=K_SAM_TASH[1:-1]); conj(st)

    st.step("kabul", "Over the Hindu Kush to Kabul", "October 1504", """Kabul had been ruled by Babur's uncle Ulugh Beg II, who died in 1502 and left an infant heir. The Arghun chief Mukim Beg then claimed it, opposed by the local people. In October 1504 Babur crossed the snowy Hindu Kush and took Kabul from the Arghun chieftains, who fell back on Kandahar. He gained a mountain kingdom and a base he would rule from until 1526. Its revenues were small, which soon pushed him to look southeast toward Hindustan.""",
            date=when(1504, 10),
            camera={"center": [67.5, 37.5], "zoom": 4.6},
            entities=[ent(*BABUR, role="conqueror of Kabul"), ent("Siege of Kabul", "Q7510123", role="the 1504 capture"), ent(*BUKHARA, show=True)])
    st.state("kabul", active=True, state="captured", by="babur")
    st.state("kabul-area", active=True, area=hull(KABUL, GHAZNI, JALALABAD, km=60))
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH, K_TASH_KAB))
    st.put("babur", start=list(TASHKENT), at=list(KABUL), move="march", via=K_TASH_KAB[1:-1]); conj(st)

    st.step("herat", "First look at Hindustan and Herat", "1505–1506", """In 1505 Babur rode out of Kabul on his first expedition to India, a brief raid through the Khyber Pass, because the mountains paid so little. The same year he agreed to join Sultan Husayn Mirza of Herat against Shaybani, but Husayn died in 1506 and his sons would not fight. Babur stayed two months at Herat, then the cultural capital of the eastern Muslim world, and was impressed by its learning. Scarce supplies drove him back to Kabul. Shaybani later overran Herat, leaving Babur the only reigning Timurid apart from Uways Mirza in Badakhshan.""",
            date=when(1505, 1, end=(1506, 12)),
            entities=[ent(*BABUR, role="visitor at the Timurid court"), ent(*TIMURID, show=True), ent(*BUKHARA, show=True)])
    st.state("herat", active=True)
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH, K_TASH_KAB, K_KAB_HER))
    st.put("babur", start=list(KABUL), at=list(HERAT), move="march", via=K_KAB_HER[1:-1]); conj(st)
    st.note(offset(KHYBER, north=35_000), "First raid via Khyber, 1505", "event")

    st.step("samarkand3", "Safavid allies, Samarkand a third time", "1511–1514", """Shah Ismail I of Persia killed Shaybani in 1510, and the remaining Timurids saw their chance. Babur accepted Safavid overlordship in return for help, left his brother Nasir Mirza in Kabul and took Samarkand for the third time in 1511, and Bukhara too. By 1512 the Uzbeks had won both back. Ismail returned Babur's sister Khanzada, who had been held by Shaybani. Babur went back to Kabul in 1514, having lost Central Asia for good, and turned to the land beyond the Indus.""",
            date=when(1511, 1, end=(1514, 12)),
            camera={"center": [66.0, 36.0], "zoom": 4.2},
            entities=[ent(*BABUR, role="Safavid vassal"), ent(*SAFAVID, role="ally and suzerain", show=True), ent(*BUKHARA, show=True)])
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH, K_TASH_KAB, K_KAB_HER, K_HER_KAB, K_KAB_SAM))
    st.state("samarkand", state="captured", by="babur")
    st.put("babur", start=list(HERAT), at=list(SAMARKAND), move="march", via=K_HER_KAB[1:] + K_KAB_SAM[1:-1]); conj(st)

    st.step("kandahar", "Quieter years: Bajaur, Badakhshan, Kandahar", "1514–1522", """Back in Kabul, Babur spent about eleven years on small revolts by Afghan tribes, nobles and relatives and on raids over the eastern mountains. He began to modernise and train his army. He took Bajaur in 1519 and married Bibi Mubarika, daughter of the Yusufzai chief Shah Mansur. The same year he reached the Chenab in Punjab. In 1521 he took Badakhshan on the death of Uways Mirza, and in 1522 he besieged and annexed Kandahar, driving the Arghuns into Sindh.""",
            date=when(1514, 1, end=(1522, 12)),
            camera={"center": [68.0, 34.5], "zoom": 5.0},
            entities=[ent(*BABUR, role="ruler of Kabul"), ent("Mubarika Yusufzai", "Q3918316", role="his wife from 1519")])
    st.state("kandahar", active=True, state="captured", by="babur")
    st.state("samarkand", state=None)
    st.state("kabul-area", area=hull(KABUL, KANDAHAR, KUNDUZ, JALALABAD, km=60))
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH, K_TASH_KAB, K_KAB_HER, K_HER_KAB, K_KAB_SAM, K_SAM_KAB, K_KAB_KAN))
    st.put("babur", start=list(SAMARKAND), at=list(KANDAHAR), move="march", via=K_SAM_KAB[1:] + K_KAB_KAN[1:-1]); conj(st)

    st.step("lahore", "Invited to Punjab", "1524", """Until 1524 Babur aimed only at Punjab, once part of Timur's empire. The Delhi Sultanate under Ibrahim Lodi was crumbling and its nobles defected. Daulat Khan Lodi, governor of Punjab, and Ibrahim's uncle Ala-ud-Din invited Babur in. He set out in 1524, but found Daulat Khan already expelled from Lahore by Ibrahim's forces. The Lodi army marched out and was routed. Babur burned Lahore for two days and moved on to Dipalpur, where he made Alam Khan, another rebel uncle of Ibrahim, governor before returning to Kabul. Alam Khan was soon overthrown and fled to Kabul too.""",
            date=when(1524, 1, end=(1524, 12)),
            camera={"center": [72.5, 32.5], "zoom": 5.2},
            entities=[ent(*BABUR, role="invader"), ent(*DELHI_SULT, role="ruled by Ibrahim Lodi", show=True)])
    st.state("lahore", active=True, state="burning")
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH, K_TASH_KAB, K_KAB_HER, K_HER_KAB, K_KAB_SAM, K_SAM_KAB, K_KAB_KAN, K_KAN_LAH, K_LAH_DIP))
    st.put("babur", start=list(KANDAHAR), at=list(DIPALPUR), move="march", via=K_KAN_LAH[1:]); conj(st)

    st.step("punjab", "Master of Punjab", "November–December 1525", """In November 1525 Babur learned at Peshawar that Daulat Khan Lodi had switched sides, and Babur drove out Ala-ud-Din. He marched on Lahore to meet Daulat Khan, whose army melted away as he approached. Daulat surrendered and was pardoned. Within three weeks of crossing the Indus Babur was master of Punjab. The next prize was Delhi, and with it a direct clash with the sultan's far larger army.""",
            date=when(1525, 11, end=(1525, 12)),
            camera={"center": [73.8, 32.0], "zoom": 5.6},
            entities=[ent(*BABUR, role="conqueror of Punjab"), ent(*DELHI_SULT, show=True)])
    st.state("peshawar", active=True)
    st.state("lahore", state="captured", by="babur")
    st.state("punjab-area", active=True, area=hull(PESHAWAR, LAHORE, DIPALPUR, SIRHIND, km=50))
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH, K_TASH_KAB, K_KAB_HER, K_HER_KAB, K_KAB_SAM, K_SAM_KAB, K_KAB_KAN, K_KAN_LAH, K_LAH_DIP, K_DIP_PES, K_PES_LAH))
    st.put("babur", start=list(PESHAWAR), at=list(LAHORE), move="march", via=K_PES_LAH[1:-1]); conj(st)

    st.step("panipat", "Panipat", "20–21 April 1526", """Babur reached Panipat on 20 April 1526 by way of Sirhind. Ibrahim Lodi's far larger army met him there with 1,000 elephants; accounts put it at 50,000 to 70,000 effective men or as many as 100,000, against Babur's 12,000. In the battle that began next day Babur held a front of roughly 700 baggage carts lashed together in the Ottoman manner, with gaps for cavalry and matchlock men and field guns behind, served by the Ottoman gunners Ustad Ali Quli and Mustafa Rumi. His flanking tactic and the guns frightened the elephants and the Lodi host was routed. Ibrahim died on the field, ending the Lodi dynasty.""",
            date=when(1526, 4, end=(1526, 4)),
            camera={"center": [76.3, 29.9], "zoom": 6.4},
            entities=[ent(*BABUR, role="victor"), ent("First Battle of Panipat", "Q605321", role="the decisive battle"), ent(*DELHI_SULT, role="defeated", show=True)])
    st.state("panipat-site", active=True)
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH, K_TASH_KAB, K_KAB_HER, K_HER_KAB, K_KAB_SAM, K_SAM_KAB, K_KAB_KAN, K_KAN_LAH, K_LAH_DIP, K_DIP_PES, K_PES_LAH, K_LAH_PAN))
    st.put("babur", start=list(LAHORE), at=offset(PANIPAT, east=4_000, north=-1_000), move="march", via=K_LAH_PAN[1:-1]); conj(st)
    st.put("lodi", start=list(DELHI), at=offset(PANIPAT, east=4_000, north=-11_000), move="march")

    st.step("agra", "Delhi and Agra", "1526", """After Panipat Babur occupied Delhi, Gwalior and Agra, took the Lodi throne and so founded the Mughal state in India. Many of his men reportedly wanted to go home to the mountains, put off by the harsh climate, and many retainers, including his close friend Khwaja Kalan, returned to Kabul. Babur kept the rest by persuasion and set about holding the conquest. Before he could rule north India he had to fend off challengers, and the greatest was the Rajput ruler of Mewar, Rana Sanga.""",
            date=when(1526, 4, end=(1526, 12)),
            camera={"center": [77.6, 28.0], "zoom": 6.2},
            entities=[ent(*BABUR, role="first Mughal ruler"), ent(*MUGHAL, role="the new empire", show=True), ent(*DELHI_SULT, show=True)])
    st.hide("lodi")
    st.state("delhi", active=True, state="captured", by="babur")
    st.state("agra", active=True, state="captured", by="babur")
    st.state("hindustan", active=True, area=hull(PANIPAT, DELHI, AGRA, GWALIOR, km=50))
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH, K_TASH_KAB, K_KAB_HER, K_HER_KAB, K_KAB_SAM, K_SAM_KAB, K_KAB_KAN, K_KAN_LAH, K_LAH_DIP, K_DIP_PES, K_PES_LAH, K_LAH_PAN, K_PAN_AGRA))
    st.put("babur", start=list(PANIPAT), at=list(AGRA), move="march", via=K_PAN_AGRA[1:-1])

    st.step("khanwa", "Khanwa against Rana Sanga", "16 March 1527", """Rana Sanga of Mewar meant to overthrow Babur, whom he saw as a foreigner ruling in India, and to extend Rajput territory to Delhi and Agra, backed by Afghan chiefs and local lords. Hearing of Sanga's advance on Agra, Babur, having annexed Gwalior and Bayana, took up a defensive position at Khanwa. On the eve, with his men shaken by an astrologer's prophecy of defeat, he declared the fight a holy war and publicly renounced wine for good. On 16 March 1527 his guns behind linked carts, again directed by Mustafa Rumi, helped break the Rajput charges, and Babur won a decisive victory. According to K. V. Krishna Rao, the Hindu chief Silhadi went over to Babur with 6,000 men.""",
            date=when(1527, 3, end=(1527, 3)),
            camera={"center": [77.8, 27.3], "zoom": 7.2},
            entities=[ent(*BABUR, role="victor"), ent("Battle of Khanwa", "Q4166578", role="the battle"), ent(*MUGHAL, show=True)])
    st.state("khanwa-site", active=True)
    st.state("hindustan", area=hull(PANIPAT, DELHI, AGRA, GWALIOR, KHANWA, km=60))
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH, K_TASH_KAB, K_KAB_HER, K_HER_KAB, K_KAB_SAM, K_SAM_KAB, K_KAB_KAN, K_KAN_LAH, K_LAH_DIP, K_DIP_PES, K_PES_LAH, K_LAH_PAN, K_PAN_AGRA, K_AGRA_KHANWA))
    st.put("babur", start=list(AGRA), at=list(KHANWA), move="march")

    st.step("chanderi", "Chanderi", "20 January 1528", """Hearing that Rana Sanga was preparing to fight again, Babur chose to cut him off from one of his staunchest allies, Medini Rai, the ruler of Malwa. He reached the fortress on 20 January 1528 and offered Shamsabad in exchange for it; the offer was refused. His men took the outer fort at night and the upper fort the next morning, and Babur himself was surprised that it fell within an hour of the final assault. Medini Rai then held a jauhar in which the women and children in the fortress burned themselves, and a few soldiers killed one another in his house.""",
            date=when(1528, 1, end=(1528, 1)),
            camera={"center": [78.3, 25.8], "zoom": 6.6},
            entities=[ent(*BABUR, role="besieger"), ent("Battle of Chanderi", "Q20312954", role="the assault"), ent(*MUGHAL, show=True)])
    st.state("chanderi-site", active=True)
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH, K_TASH_KAB, K_KAB_HER, K_HER_KAB, K_KAB_SAM, K_SAM_KAB, K_KAB_KAN, K_KAN_LAH, K_LAH_DIP, K_DIP_PES, K_PES_LAH, K_LAH_PAN, K_PAN_AGRA, K_AGRA_KHANWA, K_KHANWA_CHAN))
    st.put("babur", start=list(KHANWA), at=list(CHANDERI), move="march", via=K_KHANWA_CHAN[1:-1]); conj(st)

    st.step("ghaghra", "Down the Ganges to the Ghaghra", "Spring 1529", """By 1529 most major opposition in Hindustan had been beaten or had submitted. Babur turned to the eastern Gangetic plain, where Afghan Lodi loyalists remained, as did Biban and Bayezid, whom the account calls traitors. In the spring he marched down the Ganges against the Afghan confederacy of Sultan Mahmud Lodi and the Sultanate of Bengal under Nusrat Shah. In May 1529 at the Ghaghra his field artillery and coordinated cavalry defeated the coalition. Nusrat Shah sued for peace and Mahmud Lodi's influence collapsed, ending organised Afghan resistance.""",
            date=when(1529, 3, end=(1529, 5)),
            camera={"center": [81.5, 26.0], "zoom": 5.6},
            entities=[ent(*BABUR, role="victor"), ent("Battle of Ghaghra", "Q4871091", role="the final major battle"), ent(*MUGHAL, show=True)])
    st.state("ghaghra-site", active=True)
    st.state("hindustan", area=hull(PANIPAT, DELHI, AGRA, GWALIOR, KHANWA, ALLAHABAD, BUXAR, km=60))
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH, K_TASH_KAB, K_KAB_HER, K_HER_KAB, K_KAB_SAM, K_SAM_KAB, K_KAB_KAN, K_KAN_LAH, K_LAH_DIP, K_DIP_PES, K_PES_LAH, K_LAH_PAN, K_PAN_AGRA, K_AGRA_KHANWA, K_KHANWA_CHAN, K_CHAN_GHAG))
    st.put("babur", start=list(CHANDERI), at=list(GHAGHRA), move="march", via=K_CHAN_GHAG[1:-1]); conj(st)

    st.step("death", "Death at Agra", "26 December 1530", """In 1530 Babur's heir Humayun fell gravely ill at Sambhal. By the account of his daughter Gulbadan Begum, Babur walked three times round the sickbed and prayed that the illness pass to him. Humayun recovered and Babur declined. He died at Agra on 26 December 1530 (5 January 1531 in the modern calendar) and Humayun succeeded him. He was buried first at Agra and later, as he wished, moved to the Bagh-e Babur in Kabul between 1539 and 1544. He left his lands divided between Humayun and Kamran Mirza, roughly six parts to five.""",
            date=when(1530, 12, end=(1530, 12)),
            camera={"center": [74.0, 30.5], "zoom": 4.4},
            entities=[ent(*BABUR, role="dies"), ent("Humayun", "Q486188", role="successor"), ent("Gulbadan Begum", "Q2041521", role="chronicler"),
                      ent("Kamran Mirza", "Q12419221", role="his son, heir to a share"), ent(*MUGHAL, show=True)])
    st.state(rid, line=chain(K_FERG_SAM, K_SAM_TASH, K_TASH_KAB, K_KAB_HER, K_HER_KAB, K_KAB_SAM, K_SAM_KAB, K_KAB_KAN, K_KAN_LAH, K_LAH_DIP, K_DIP_PES, K_PES_LAH, K_LAH_PAN, K_PAN_AGRA, K_AGRA_KHANWA, K_KHANWA_CHAN, K_CHAN_GHAG, K_GHAG_AGRA))
    st.put("babur", start=list(GHAGHRA), at=list(AGRA), move="march", via=K_GHAG_AGRA[1:-1]); conj(st)
    st.note(offset(SAMBHAL, north=30_000), "Humayun ill at Sambhal", "event")

    features = [
        city("andijan", ANDIJAN, "Andijan", name="Andijan", qid="Q487656"),
        city("samarkand", SAMARKAND, "Samarkand", name="Samarkand", qid="Q5753"),
        city("tashkent", TASHKENT, "Tashkent", name="Tashkent", qid="Q269"),
        city("bukhara", (64.415, 39.776), "Bukhara", name="Bukhara"),
        city("kabul", KABUL, "Kabul", name="Kabul", qid="Q5838"),
        city("herat", HERAT, "Herat", name="Herat", qid="Q45313"),
        city("kandahar", KANDAHAR, "Kandahar", name="Kandahar", qid="Q45604"),
        city("peshawar", PESHAWAR, "Peshawar", name="Peshawar", qid="Q1113311"),
        city("lahore", LAHORE, "Lahore", name="Lahore", qid="Q11739"),
        city("delhi", DELHI, "Delhi", name="Delhi", qid="Q1353"),
        city("agra", AGRA, "Agra", name="Agra", qid="Q42941"),
        site("panipat-site", PANIPAT, "Panipat, 1526", "First Battle of Panipat", "Q605321"),
        site("khanwa-site", KHANWA, "Khanwa, 1527", "Battle of Khanwa", "Q4166578"),
        site("chanderi-site", CHANDERI, "Chanderi, 1528", "Battle of Chanderi", "Q20312954"),
        site("ghaghra-site", GHAGHRA, "Ghaghra, 1529", "Battle of Ghaghra", "Q4871091"),
        march(rid, "Babur's marches, 1494–1530", chain(K_FERG_SAM), route_kind="campaign"),
        region("fergana-area", "extent", "Fergana, Babur's first kingdom", hull(ANDIJAN, AKH, KHUJAND, km=40), side="babur"),
        region("kabul-area", "extent", "Babur's kingdom of Kabul", hull(KABUL, GHAZNI, JALALABAD, km=60), side="babur"),
        region("punjab-area", "extent", "Punjab, won in 1525", hull(PESHAWAR, LAHORE, DIPALPUR, SIRHIND, km=50), side="babur"),
        region("hindustan", "extent", "Babur's Hindustan", hull(PANIPAT, DELHI, AGRA, GWALIOR, km=50), side="babur"),
    ]
    for f in features:
        if f["id"] in ("fergana-area", "kabul-area", "punjab-area", "hindustan"):
            f["conjectural"] = True
    return st.doc(
        schema=3, slug="babur", kind="expansion",
        entity={"name": "Babur", "wikidata": "Q797848"},
        title="Babur from Fergana to Kabul and Delhi, 1494–1530", date_label="1494–1530", year=1494,
        period={"start": {"year": 1494, "month": 6}, "end": {"year": 1530, "month": 12}},
        camera={"center": [72.0, 35.0], "zoom": 3.9},
        intro="""Zahir ud-Din Muhammad Babur, called Babur, was a descendant of Timur through his father and of Genghis Khan through his mother. He became ruler of the small Timurid principality of Fergana at eleven in 1494 and spent his youth trying, and failing, to hold Samarkand against his relatives and the Uzbek khan Shaybani. Driven into exile, he seized Kabul in 1504 and made the mountain city his base until 1526. Pushed out of Central Asia for good, he turned south and east. At Panipat in 1526 he broke the Lodi sultanate of Delhi, and victories over the Rajputs and the eastern Afghans founded the Mughal Empire. He died at Agra in 1530.""",
        outcome="Babur's victories at Panipat, Khanwa and the Ghaghra founded the Mughal Empire in north India, which his son Humayun inherited at Agra in 1530.",
        uncertainty="Babur's exact routes are not recorded; every march line and waypoint is a reconstruction from the named stops. The extents of the four areas he held (Fergana, Kabul, Punjab, Hindustan) are approximate, reconstructed round named towns. Two figures for Ibrahim Lodi's strength at Panipat are given, neither with a named source: one gives about 100,000 men and 1,000 elephants; another gives an effective 50,000 to 70,000 with 1,000 war elephants, against Babur's 12,000. Silhadi's defection at Khanwa is K. V. Krishna Rao's account. Babur's age at his accession in 1494 is given both as eleven and as twelve, and one account puts his first capture of Samarkand two years after his accession, where another dates it to 1497. The positions of the armies at Panipat are a schematic reconstruction.",
        legend=[{"swatch": "#b45309", "label": "Babur's marches (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Land under Babur (approximate)", "style": "fill"}],
        sources=[{"title": "Babur — Wikipedia", "url": "https://en.wikipedia.org/wiki/Babur", "kind": "web"},
                 {"title": "First Battle of Panipat — Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Battle_of_Panipat", "kind": "web"}],
        sides=[{"id": "babur", "name": "Babur", "color": "#b45309", "polity": {"name": MUGHAL[0], "wikidata": MUGHAL[1]}},
               {"id": "lodi", "name": "Lodi sultanate", "color": "#475569", "polity": {"name": DELHI_SULT[0], "wikidata": DELHI_SULT[1]}}],
        units=[{"id": "babur", "side": "babur", "kind": "army", "label": "Babur and his army"},
               {"id": "lodi", "side": "lodi", "kind": "army", "label": "Ibrahim Lodi's army"}],
        features=features,
    )
