"""Ibn Battuta's travels, 1325-1354 — map story builder (schema 3, exploration).
Sources: the Wikipedia article on Ibn Battuta (sections on the pilgrimage, Iraq and Iran, Arabia, Somalia, the Swahili
coast, Anatolia, Central Asia, South Asia, Southeast Asia, China, the return, Mali) read through `brief` and `research`.
Anchors: city points are Wikidata P625 (brief) or OSM/Wikidata via `places`. Reconstructed: every route line between
named stops (the Rihla gives stops and rough times, not roads or sea lanes), the sites of Taghaza, Tasarahla, Takedda,
Mali's capital, Sarai, Majar and Pasai, and the order and dating of the 1328-1333 years, which the sources dispute.
The route stays east of the Atlantic and west of the antimeridian."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march

# ── places (lon, lat) ──
TANGIER = (-5.804, 35.769)
TLEMCEN = (-1.317, 34.883)
BEJAIA = (5.064, 36.751)
TUNIS = (10.18, 36.801)
ALEX = (29.893, 31.198)
CAIRO = (31.236, 30.044)
JERUSALEM = (35.234, 31.777)
DAMASCUS = (36.292, 33.513)
MEDINA = (39.61, 24.47)
MECCA = (39.826, 21.423)
NAJAF = (44.33, 32.0)
BASRA = (47.81, 30.515)
ISFAHAN = (51.67, 32.65)
SHIRAZ = (52.531, 29.610)
BAGHDAD = (44.366, 33.315)
TABRIZ = (46.296, 38.074)
MOSUL = (43.12, 36.34)
JEDDAH = (39.161, 21.529)
ADEN = (45.033, 12.8)
ZEILA = (43.47, 11.35)
GUARDAFUI = (51.286, 11.833)
MOGADISHU = (45.342, 2.039)
MOMBASA = (39.667, -4.051)
KILWA = (39.523, -8.958)
HORMUZ = (56.203, 26.449)
LATAKIA = (35.78, 35.52)
ALANYA = (32.0, 36.54)
ANTALYA = (30.71, 36.89)
EGIRDIR = (30.85, 37.87)
KONYA = (32.492, 37.873)
IZNIK = (29.72, 40.43)
SINOPE = (35.15, 42.03)
CRIMEA = (35.38, 45.03)       # conjectural landfall
# Strait of Malacca and Singapore Strait, eastbound (reversed for the voyage home)
MALACCA = [(101.0, 2.8), (102.5, 1.9), (103.6, 1.15), (104.5, 1.35)]
AZOV = (39.42, 47.11)
MAJAR = (44.0, 44.2)          # conjectural
BOLGHAR = (49.05, 54.97)
ASTRAKHAN = (48.04, 46.35)
ISTANBUL = (28.96, 41.01)
SARAI = (46.0, 48.7)          # conjectural (Sarai al-Jadid)
BUKHARA = (64.42, 39.77)
SAMARKAND = (66.976, 39.655)
BALKH = (66.9, 36.76)
INDUS = (71.9, 33.6)          # conjectural crossing
PAKPATTAN = (73.39, 30.34)
DELHI = (77.217, 28.667)
KHAMBHAT = (72.62, 22.31)
CALICUT = (75.78, 11.25)
HONNAVAR = (74.44, 14.28)
MALE = (73.508, 4.175)
ADAMS_PEAK = (80.5, 6.81)
MADURAI = (78.12, 9.92)
CHITTAGONG = (91.834, 22.334)
SYLHET = (91.87, 24.89)
PASAI = (97.6, 5.2)           # conjectural
QUANZHOU = (118.586, 24.914)
GUANGZHOU = (113.259, 23.129)
FUZHOU = (119.30, 26.07)
HANGZHOU = (120.167, 30.25)
BEIJING = (116.408, 39.904)
HOMS = (36.72, 34.73)
GAZA = (34.47, 31.5)
SARDINIA = (9.1, 39.2)        # conjectural (south coast)
FEZ = (-5.003, 34.043)
GIBRALTAR = (-5.35, 36.14)
GRANADA = (-3.6, 37.18)
MARRAKESH = (-7.981, 31.629)
SIJILMASA = (-4.28, 31.28)
TAGHAZA = (-4.0, 22.6)        # conjectural
TASARAHLA = (-6.0, 21.0)      # conjectural
OUALATA = (-7.024, 17.298)
MALI_CAPITAL = (-8.0, 12.7)   # conjectural
TIMBUKTU = (-2.999, 16.773)
GAO = (-0.041, 16.279)
TAKEDDA = (7.3, 17.4)         # conjectural

MARINID = ("Marinid Sultanate", "Q582861")
MAMLUK = ("Mamluk Sultanate", "Q282428")
ILKHANATE = ("Ilkhanate", "Q178084")
HORDE = ("Golden Horde", "Q79965")
DELHI_S = ("Delhi Sultanate", "Q229411")
YUAN = ("Yuan dynasty", "Q7313")
MALI = ("Mali Empire", "Q184536")
KILWA_S = ("Kilwa Sultanate", "Q3107156")
HIM = ("Ibn Battuta", "Q7331")

# id, point, label, DB name, qid, kind
CITIES = [
    ("tangier", TANGIER, "Tangier", "Tangier", "Q126148", "port"),
    ("tunis", TUNIS, "Tunis", "Tunis", "Q3572", "port"),
    ("alexandria", ALEX, "Alexandria", "Alexandria", "Q87", "port"),
    ("cairo", CAIRO, "Cairo", "Cairo", "Q85", "city"),
    ("damascus", DAMASCUS, "Damascus", "Damascus", "Q3766", "city"),
    ("medina", MEDINA, "Medina", "Medina", "Q35484", "city"),
    ("mecca", MECCA, "Mecca", "Mecca", "Q5806", "city"),
    ("basra", BASRA, "Basra", "Basra", "Q48195", "port"),
    ("shiraz", SHIRAZ, "Shiraz", "Shiraz", "Q6397066", "city"),
    ("baghdad", BAGHDAD, "Baghdad", "Baghdad", "Q1530", "city"),
    ("tabriz", TABRIZ, "Tabriz", "Tabriz", "Q80053", "city"),
    ("aden", ADEN, "Aden", "Aden", "Q131694", "port"),
    ("mogadishu", MOGADISHU, "Mogadishu", "Mogadishu", "Q2449", "port"),
    ("kilwa", KILWA, "Kilwa", "Kilwa Kisiwani", "Q1741475", "port"),
    ("istanbul", ISTANBUL, "Constantinople", "Constantinople", "Q16869", "city"),
    ("samarkand", SAMARKAND, "Samarkand", "Samarkand", "Q5753", "city"),
    ("delhi", DELHI, "Delhi", "Delhi", "Q1353", "city"),
    ("calicut", CALICUT, "Calicut", "Calicut", "Q28729", "port"),
    ("male", MALE, "Malé", "Malé", "Q9347", "port"),
    ("quanzhou", QUANZHOU, "Quanzhou", "Quanzhou", "Q68695", "port"),
    ("hangzhou", HANGZHOU, "Hangzhou", "Hangzhou", "Q4970", "city"),
    ("beijing", BEIJING, "Khanbaliq (Beijing)", "Khanbaliq", "Q101186473", "city"),
    ("fez", FEZ, "Fez", "Fez", "Q80985", "city"),
    ("granada", GRANADA, "Granada", None, None, "city"),
    ("sijilmasa", SIJILMASA, "Sijilmasa", "Sijilmasa", "Q1334331", "market"),
    ("oualata", OUALATA, "Oualata", "Oualata", "Q162281", "market"),
    ("timbuktu", TIMBUKTU, "Timbuktu", "Timbuktu", "Q9427", "market"),
    ("taghaza", TAGHAZA, "Taghaza (salt mines)", None, None, "mine"),
]


def build() -> dict:
    st = Story()
    acc: list = []

    def leg(*segs, move="explore", first=None):
        """Extend the route line with segments and move the traveller along them."""
        line = chain(*segs)
        acc.append(line)
        st.state("route", active=True, line=chain(*acc))
        if first:
            st.put("ibn", start=list(first), at=list(line[-1]), move=move, via=[list(p) for p in line[1:-1]])
        else:
            st.put("ibn", at=list(line[-1]), move=move, via=[list(p) for p in line[1:-1]])
        conj(st)

    def on(*ids):
        for i in ids:
            st.state(i, active=True)

    # 1
    st.step("leaving-tangier", "Leaving Tangier for the hajj", "June 1325 – spring 1326",
            """In mid-June 1325, at the age of twenty-one, Ibn Battuta left Tangier alone to make the pilgrimage to Mecca, a
            journey that would normally have taken about sixteen months. He went east along the North African coast through
            Tlemcen, Bejaia and Tunis, where he stayed two months, joining caravans for safety. In early spring 1326, after
            more than 3,500 km, he reached Alexandria, then under the Mamluks. He would not see Morocco again for twenty-four years.""",
            date=when(1325, 6, end=(1326, 3)), camera={"center": [10.0, 34.0], "zoom": 4.2},
            entities=[ent(*MARINID, role="his home sultanate", show=True), ent(*HIM, role="traveller")])
    leg([TANGIER, (-5.3, 35.2), (-4.0, 34.2), (-1.9, 34.68), TLEMCEN, BEJAIA, TUNIS, (10.55, 35.8), (10.76, 34.74),
         (10.3, 34.55), (9.95, 34.2), (10.1, 33.88), (10.55, 33.3), (11.3, 33.05), (12.1, 32.8), (12.5, 32.7),
         (13.19, 32.85), (14.2, 32.55), (15.09, 32.33), (15.0, 31.8), (16.0, 31.0), (16.59, 31.15), (17.6, 30.75),
         (18.6, 30.4), (19.1, 30.1), (19.6, 30.3), (20.25, 30.7), (20.15, 31.9), (21.0, 32.4), (22.6, 32.7), (23.0, 32.2),
         (23.5, 32.0), (24.5, 31.9), (25.15, 31.45), (27.2, 31.2), (28.9, 30.75), ALEX], first=TANGIER)
    on("tangier", "tunis", "alexandria")
    st.note(TUNIS, "Two months in Tunis", "label")

    # 2
    st.step("cairo-to-mecca", "Cairo, Damascus and the first hajj", "1326",
            """From Alexandria he went to Cairo. A first attempt to cross to the Red Sea port of Aydhab failed because of a
            local rising, so he turned north, visiting Jerusalem and Bethlehem under Mamluk protection, and spent Ramadan, in
            August, in Damascus. A pilgrim caravan took him south to Medina and on to Mecca, where he completed his first
            pilgrimage in November and took the title el-Hajji. He chose not to go home but to see more of the world.""",
            date=when(1326, 4, end=(1326, 11)), camera={"center": [34.0, 28.0], "zoom": 4.4},
            entities=[ent(*MAMLUK, role="ruled Egypt and Syria", show=True)])
    leg([ALEX, CAIRO, (33.5, 30.9), JERUSALEM, DAMASCUS], [DAMASCUS, (37.5, 29.0), MEDINA, MECCA])
    on("cairo", "damascus", "medina", "mecca")

    # 3
    st.step("iraq-iran", "Najaf, Basra and Shiraz", "late 1326 – 1327",
            """After a month in Mecca he rode north with the returning caravan to Najaf, then began a six-month detour
            rather than follow it on to Baghdad. He went down the Tigris to Basra, crossed the Zagros to Isfahan, and
            reached Shiraz, a flourishing city spared the destruction the Mongols had brought to many towns farther north. He returned over the mountains to Baghdad in June
            1327, where parts of the city still lay ruined from Hulagu's sack of 1258.""",
            date=when(1326, 11, end=(1327, 6)), camera={"center": [46.0, 31.5], "zoom": 5.0},
            entities=[ent(*ILKHANATE, role="Mongol rulers of Iraq and Iran", show=True)])
    leg([MECCA, MEDINA, (42.5, 28.0), NAJAF], [NAJAF, (46.3, 32.2), BASRA], [BASRA, ISFAHAN, SHIRAZ, BAGHDAD])
    on("basra", "shiraz", "baghdad")

    # 4
    st.step("tabriz-and-back", "To Tabriz and back to Mecca", "mid–late 1327",
            """In Baghdad he found Abu Said, the last ruler of a united Ilkhanate, leaving with his court, and travelled with
            them for a time before turning north to Tabriz, a trading hub that had opened its gates to the Mongols. He
            then went up the Tigris to Mosul, Cizre and Mardin, and met a Kurdish mystic near Sinjar. Back in Mosul he
            joined a caravan of pilgrims bound for Baghdad, where it met the main caravan across the desert, and he reached
            Mecca ill for his second hajj. The Rihla has him stay there about three years, from September 1327 to autumn
            1330, though commentators suggest he may have left after the hajj of 1328.""",
            date=when(1327, 7, end=(1327, 11)), camera={"center": [43.0, 28.0], "zoom": 4.0},
            entities=[ent(*ILKHANATE, role="Abu Said's realm", show=True)])
    leg([BAGHDAD, TABRIZ, MOSUL, BAGHDAD], [BAGHDAD, (42.0, 29.5), MECCA])
    on("tabriz")

    # 5
    st.step("red-sea-africa", "Yemen, Somalia and the Swahili coast", "1328–30 or 1330–32",
            """After the hajj of 1328 or 1330 he went down the Red Sea from Jeddah in small sewn-plank boats to Yemen, then
            to Aden, which he reached around the beginning of 1329 or 1331. He took ship to Zeila and Cape Guardafui, and to
            Mogadishu, which he found at the height of its prosperity under a Somali sultan, famed for cloth. He went on by
            way of Mombasa to Kilwa, a gold-trade port whose sultan he praised. He dates his Kilwa visit to 1330, while his
            arrival at Mogadishu, earlier on the same voyage, is given as 1332.""",
            date=when(1328, 12, end=(1332,)), camera={"center": [43.0, 6.0], "zoom": 3.8},
            entities=[ent(*KILWA_S, role="gold-trade sultanate", show=True)])
    leg([MECCA, JEDDAH, (40.4, 17.0), (42.8, 14.5), ADEN], [ADEN, ZEILA, (46.0, 11.3), (50.0, 12.0), (51.1, 12.15), GUARDAFUI],
        [GUARDAFUI, (51.7, 11.0), (51.8, 10.2), (50.5, 8.0), (49.0, 4.0), (46.3, 1.8), MOGADISHU],
        [MOGADISHU, (42.5, -0.5), (40.6, -3.4), MOMBASA, (40.1, -4.6), (40.0, -5.6), (39.8, -6.6), (40.0, -8.0), (39.7, -8.8),
         KILWA], move="sail")
    on("aden", "mogadishu", "kilwa")

    # 6
    st.step("anatolia", "Across Anatolia", "1330–31 or 1332–33",
            """With the change of the monsoon he sailed back by Oman and Hormuz to Mecca for the hajj of 1330 (or 1332).
            Planning to seek a post at the court of Delhi, he then went by the Red Sea and the Nile to Cairo, through
            Palestine to Latakia, and took a Genoese ship to Alanya. In Anatolia the fityan brotherhoods housed him in more
            than twenty-five towns; he spent Ramadan at Eğirdir. At Iznik, just conquered by the Ottoman ruler Orhan, he was
            received by Orhan's wife, and he saw Bursa, the Ottoman capital. His order of towns is confused: historians
            believe he visited a number of towns in central Anatolia, but not in the order he gives.""",
            date=when(1330, 10, end=(1333, 5)), camera={"center": [38.0, 34.0], "zoom": 3.9},
            entities=[ent(*MAMLUK, role="crossed on the way", show=True)])
    leg([KILWA, (44.0, -5.0), (55.5, 10.5), (58.3, 18.0), (60.3, 22.2), (59.3, 23.2), (57.0, 25.0), (56.6, 26.6), HORMUZ],
        [HORMUZ, (54.0, 26.1), (51.6, 26.5), (50.1, 26.4), (45.0, 24.7), MECCA],
        [MECCA, JEDDAH, (36.33, 22.34), (32.9, 24.1), CAIRO], [CAIRO, GAZA, LATAKIA],
        [LATAKIA, (34.6, 35.85), (33.0, 35.85), (31.9, 36.3), ALANYA, ANTALYA, EGIRDIR, KONYA], [KONYA, IZNIK, SINOPE], move="explore")

    # 7
    st.step("golden-horde", "The Golden Horde and Constantinople", "to late 1332 (or 1334)",
            """By sea from Sinope he reached the Crimea and the Golden Horde, met the khan's emir at Azov, and went by the
            city of Majar to Uzbeg Khan's travelling court. He describes a journey from there to Bolghar, which would be the
            northernmost point he reached, though modern scholars consider that trip very unlikely. With the khan's court
            he moved to Astrakhan. There he joined the party of the khan's wife Bayalun, a Byzantine princess going home to
            give birth, and so entered Constantinople, his first visit beyond the Muslim world. He met the emperor
            Andronikos III and saw Hagia Sophia. He arrived towards the end of 1332 (or 1334).""",
            date=when(1332, end=(1334,)), camera={"center": [42.0, 46.5], "zoom": 4.0},
            entities=[ent(*HORDE, role="host of the court", show=True)])
    leg([SINOPE, CRIMEA, AZOV, MAJAR, BOLGHAR, ASTRAKHAN], [ASTRAKHAN, (38.0, 46.8), (33.0, 44.0), ISTANBUL])
    on("istanbul")
    st.note(BOLGHAR, "Bolghar: his farthest north, if he went", "label")

    # 8
    st.step("to-india", "Samarkand, the Hindu Kush and the Indus", "1333",
            """He returned to Astrakhan and the capital Sarai, then crossed the steppe past the Caspian and Aral seas to
            Bukhara and Samarkand, whose ruined walls recalled the Mongol conquest. There he visited the court of the
            Chagatai khan Tarmashirin. He passed through Afghanistan and over the Hindu Kush, and reached the Indus on 12
            September 1333. By which route he entered India is uncertain: perhaps the Khyber Pass, perhaps farther south.""",
            date=when(1333, 4, end=(1334, 2)), camera={"center": [62.0, 40.0], "zoom": 3.8},
            entities=[ent(*DELHI_S, role="the sultanate he sought", show=True)])
    leg([ISTANBUL, (33.0, 44.0), (38.0, 46.8), ASTRAKHAN, SARAI], [SARAI, (56.0, 45.0), BUKHARA, SAMARKAND, BALKH],
        [BALKH, (69.5, 35.2), INDUS, PAKPATTAN, DELHI])
    on("samarkand", "delhi")

    # 9
    st.step("delhi", "Judge at the court of Delhi", "to 1341",
            """Sultan Muhammad bin Tughluq, renowned as the wealthiest man in the Muslim world, made him a qadi. Ibn Battuta found
            Islamic law hard to enforce beyond the court, and for six years he swung between favour and suspicion of
            treason. The sultan blocked a plan to leave on another pilgrimage. The chance came in 1341, when a Yuan embassy
            asked leave to rebuild a Himalayan Buddhist temple, and the sultan put him in charge of the return mission.""",
            date=when(1334, 2, end=(1341, 6)), camera={"center": [76.0, 27.0], "zoom": 5.0},
            entities=[ent(*DELHI_S, role="served its sultan", show=True), ent("Muhammad bin Tughluq", "Q381830", role="sultan")])
    st.note(DELHI, "Six years as qadi", "label")

    # 10
    st.step("calicut-maldives", "Shipwreck, Calicut and the Maldives", "from 1341",
            """On the road to the coast his party was attacked by bandits and he was robbed and briefly captured, but he
            caught up within ten days. From Khambhat they sailed to Calicut, where a storm sank one ship of the embassy
            while he was ashore and the other sailed on without him. Afraid to go back to Delhi, he lived in southern
            India under a local ruler, then went to the Maldives, where he was made chief judge and married into the
            royal family. He stayed about nine months.""",
            date=when(1341, 7, end=(1344, 3)), camera={"center": [75.0, 15.0], "zoom": 3.7},
            entities=[ent(*DELHI_S, role="the embassy's sender", show=True)])
    leg([DELHI, (74.64, 26.45), KHAMBHAT, (72.5, 21.0), (72.3, 19.5), (73.3, 15.5), (74.3, 13.0), (75.2, 11.6), CALICUT],
        [CALICUT, (75.3, 11.6), (74.6, 13.0), (74.3, 13.8), HONNAVAR, (74.0, 10.0), MALE], move="sail")
    on("calicut", "male")

    # 11
    st.step("ceylon-bengal", "Sri Lanka, Madurai and Bengal", "to 1345",
            """After resigning as judge he visited Sri Lanka, where he saw Sri Pada and the Tenavaram temple, and his ship
            nearly foundered, with pirates attacking the rescue boat. He worked his way to the Madurai sultanate in India,
            went back to the Maldives and took a Chinese junk to Chittagong. From there he spent a month on a mountain road
            to Sylhet to meet the saint Shah Jalal in 1345, went on north into Assam, then turned back to resume his voyage
            to China.""",
            date=when(1344, 3, end=(1345, 3)), camera={"center": [84.0, 15.0], "zoom": 3.8},
            entities=[ent(*HIM, role="traveller")])
    leg([MALE, (77.0, 5.0), (79.8, 8.0), ADAMS_PEAK, MADURAI], [MADURAI, (77.0, 6.0), MALE],
        [MALE, (80.6, 5.3), (85.0, 8.0), CHITTAGONG, SYLHET])
    on("male")

    # 12
    st.step("to-china", "Sumatra and the sea to China", "1345",
            """After a forty-day voyage from Sunur Kawan he reached Samudra Pasai in northern Sumatra, whose pious sultan
            hosted him two weeks; no land farther east was ruled by a Muslim. The sultan sent him on in one of his own
            junks. He describes sailing 21 days to Mul Jawa, on Java, and then to Kaylukari in the land of Tawalisi, where
            he says he met a princess, Urduja; where Kaylukari and Tawalisi lay is disputed, with Champa, the Philippines
            and Guangdong among the proposals. He reached Quanzhou in 1345.""",
            date=when(1345, 3, end=(1345, 12)), camera={"center": [105.0, 14.0], "zoom": 3.6},
            entities=[ent(*YUAN, role="rulers of China", show=True)])
    leg([SYLHET, CHITTAGONG, (91.6, 21.0), (93.5, 15.0), (95.0, 8.0), PASAI],
        [PASAI, *MALACCA, (109.0, 8.0), (113.5, 16.5), (117.0, 22.0), QUANZHOU], move="sail")
    on("quanzhou")

    # 13
    st.step("china", "Quanzhou, Hangzhou and Khanbaliq", "1345 – 1346",
            """In Quanzhou, which Muslims called Zaitun, he was welcomed by the head of the Muslim merchants and praised the
            craftsmen, silk, porcelain and paper money, and described the building of large ships. He went south to
            Guangzhou, back north to Fuzhou, and on to Hangzhou, one of the largest cities he had seen. He then followed the
            Grand Canal to Khanbaliq, where, he says, he presented himself as the long-lost ambassador of the Delhi Sultanate
            and was invited to the court of Emperor Huizong. Scholars point out errors in his account of China, such as
            confusing the Yellow River with the Grand Canal, and some question whether he visited China at all.""",
            date=when(1345, 12, end=(1346, 6)), camera={"center": [116.0, 32.0], "zoom": 3.9},
            entities=[ent(*YUAN, role="ruling China", show=True)])
    leg([QUANZHOU, (116.5, 22.7), GUANGZHOU], [GUANGZHOU, (116.5, 22.7), QUANZHOU, FUZHOU, HANGZHOU, (117.0, 36.7), BEIJING])
    on("hangzhou", "beijing")

    # 14
    st.step("homeward", "The long way home", "1346 – 1348",
            """He left Quanzhou in 1346 on a junk of the sultan of Samudra Pasai and lost much of what he had gathered to
            overcharging crew. At Calicut he again thought of Delhi but decided against it. He passed the Strait of
            Hormuz, learning that Abu Said had died; his realm had since collapsed in civil war. He went on to Basra. In
            1348 he reached Damascus, meaning to retrace the route of his first hajj.""",
            date=when(1346, 6, end=(1348, 4)), camera={"center": [80.0, 18.0], "zoom": 2.9},
            entities=[ent(*ILKHANATE, role="collapsing as he passed", show=False)])
    leg([BEIJING, (117.0, 36.7), HANGZHOU, FUZHOU, QUANZHOU],
        [QUANZHOU, (113.5, 16.5), (109.0, 8.0), *reversed(MALACCA), (98.5, 4.6), (97.5, 5.8), (95.0, 6.0), (85.0, 6.5),
         (80.6, 5.4), (77.3, 7.4), (75.6, 10.0), (75.3, 11.0), CALICUT],
        [CALICUT, (68.0, 17.0), (60.3, 22.2), (59.3, 23.2), (57.0, 25.0), (56.6, 26.6), HORMUZ, (54.0, 26.1), (51.5, 27.2),
         (50.2, 29.0), BASRA], [BASRA, (43.5, 32.4), (40.0, 34.5), DAMASCUS], move="sail")

    # 15
    st.step("black-death", "The Black Death in Syria and Egypt", "1348",
            """Back in Damascus he learned that his father had died fifteen years earlier. The Black Death was now spreading.
            He stopped at Homs as plague moved through Syria, Palestine and Arabia, heard of terrible tolls in Gaza,
            and was in Damascus in July when deaths there reached about 2,400 a day. Gaza he found depopulated; in Egypt
            Cairo's toll was reported at up to 1,100 a day. He still performed a pilgrimage, before turning homeward.""",
            date=when(1348, 5, end=(1348, 12)), camera={"center": [37.0, 27.0], "zoom": 4.0},
            entities=[ent(*MAMLUK, role="stricken by plague", show=True)])
    leg([DAMASCUS, HOMS, DAMASCUS], [DAMASCUS, GAZA, CAIRO, (33.5, 27.5), MECCA])
    on("cairo")

    # 16
    st.step("home-and-granada", "Sardinia, Tangier and Granada", "1349 – 1350",
            """He made one last detour, to Sardinia, then returned to Tangier by way of Fez in 1349, nearly a quarter of a
            century after leaving, to find his mother dead as well. After a few days he set out for al-Andalus to help
            defend Gibraltar from Alfonso XI of Castile, but the king had died of the plague and the threat had passed. He
            turned the trip into a tour that ended in Granada, then returned through Marrakesh, almost a ghost town after
            the plague and the move of the capital to Fez.""",
            date=when(1349, end=(1351,)), camera={"center": [3.0, 36.0], "zoom": 4.2},
            entities=[ent(*MARINID, role="his sultan's realm", show=True)])
    leg([MECCA, (33.5, 27.5), CAIRO, ALEX], [ALEX, (18.0, 36.0), (12.0, 36.9), SARDINIA, (9.0, 38.8), (3.0, 36.5), FEZ, TANGIER],
        [TANGIER, GIBRALTAR, GRANADA],
        [GRANADA, (-5.5, 34.5), MARRAKESH], move="explore")
    on("fez", "granada")

    # 17
    st.step("sahara-mali", "Across the Sahara to Mali", "autumn 1351 – 1353",
            """He left Fez in autumn 1351 and bought camels at Sijilmasa, then set out with a caravan in February 1352. After
            25 days they reached the salt mines of Taghaza, whose houses were built of salt slabs, then crossed the
            hardest stage to Oualata, the southern end of the trade route. The crossing took two months over some 1,600 km.
            He went on to the Mali capital and the court of Mansa Suleyman, and then to Timbuktu, still a small town, and
            to Gao, where he stayed a month.""",
            date=when(1351, 10, end=(1353, 6)), camera={"center": [-4.0, 21.0], "zoom": 4.3},
            entities=[ent(*MALI, role="visited under Mansa Suleyman", show=True)])
    leg([MARRAKESH, (-5.5, 34.5), FEZ], [FEZ, SIJILMASA, TAGHAZA, TASARAHLA, OUALATA, (-5.0, 14.5), MALI_CAPITAL],
        [MALI_CAPITAL, (-6.0, 13.5), (-4.0, 14.5), TIMBUKTU, GAO], move="march")
    on("sijilmasa", "oualata", "timbuktu", "taghaza")
    st.note(MALI_CAPITAL, "Mali's capital (site uncertain)", "label")

    # 18
    st.step("last-return", "The summons home", "September 1353 – early 1354",
            """From Gao he set off with a large caravan for the oasis of Takedda. On the way across the desert a message
            reached him from the sultan of Morocco ordering him home. He left for Sijilmasa in September 1353 with a caravan
            that carried 600 women slaves, and arrived back in Morocco early in 1354. His journeys had covered about
            117,000 km. At the suggestion of the Marinid ruler Abu Inan Faris he dictated his account to the scholar Ibn
            Juzayy. His itinerary gives scholars a glimpse of when Islam first began to spread into the heart of West Africa.""",
            date=when(1353, 9, end=(1354, 3)), camera={"center": [0.0, 24.0], "zoom": 4.3},
            entities=[ent(*MARINID, role="his sultan ordered him home", show=True)])
    leg([GAO, TAKEDDA, (5.5, 23.3), SIJILMASA, FEZ], move="march")

    features = [city(i, p, lab, name=nm, qid=q, kind=k) if nm else city(i, p, lab, kind=k)
                for i, p, lab, nm, q, k in CITIES]
    features.append(march("route", "Ibn Battuta's route, 1325–1354", chain([TANGIER, TLEMCEN]), route_kind="road"))
    return st.doc(
        schema=3, slug="ibn-battuta", kind="exploration",
        entity={"name": "Ibn Battuta", "wikidata": "Q7331"},
        title="Ibn Battuta's travels, 1325–1354", date_label="1325–1354", year=1325,
        period={"start": {"year": 1325, "month": 6}, "end": {"year": 1354, "month": 3}},
        camera={"center": [50.0, 28.0], "zoom": 2.2},
        intro="""In June 1325 a twenty-one-year-old from a family of Islamic legal scholars left Tangier to make the
        pilgrimage to Mecca. Between then and 1354 he travelled through much of the Islamic world and beyond: North Africa, Egypt and Syria, Iraq and Iran, Arabia, the Somali and Swahili coasts, Anatolia, the Golden
        Horde, Central Asia, Delhi, the Maldives, Bengal, Sumatra and China, and then al-Andalus, the Sahara and the Mali
        Empire. About 117,000 km in all, more than Marco Polo or Zheng He. His account, the Rihla, dictated after his
        return, is the only source for his journeys; its chronology is often uncertain, and modern scholars do not
        believe he visited every place it describes.""",
        outcome="""The Rihla, dictated to Ibn Juzayy and completed in 1355, is the only source for his journeys. Even if not
        all of it rests on what he saw himself, it is an important account of much of the 14th-century world.""",
        uncertainty="""The routes between the stops the Rihla names are reconstructed. Its chronology for 1327 to 1333 is
        disputed: the Rihla has him in Mecca from September 1327 to autumn 1330, but commentators suggest he may have left
        after the hajj of 1328, and the dates that follow come in pairs: Aden around the beginning of 1329 or 1331, the
        next hajj 1330 or 1332, Ramadan at Eğirdir June 1331 or May 1333, Constantinople late 1332 or 1334. He dates his
        Kilwa visit to 1330, though his arrival at Mogadishu, earlier on that voyage, is given as 1332. Modern scholars do
        not believe he visited every place he describes: they consider his trip up the Volga to Bolghar very unlikely,
        have serious doubts about his tour of Anatolia, whose order of towns is confused, and some question whether he
        visited China at all, since parts of his description may be copied from other writers. The temple the Yuan embassy of 1341 asked to rebuild
        is described both as a Himalayan Buddhist temple popular with Chinese pilgrims and as a sacked temple at Sambhal. The sites of Sarai, Majar,
        Pasai, Taghaza, Tasarahla, Takedda, the Mali capital and the Indus crossing are approximate. Sunur Kawan, his port
        of departure for Sumatra, is not located, and where Kaylukari and Tawalisi lay is disputed; Henry Yule and William Henry Scott consider both Tawalisi and
        Urduja fictitious.""",
        legend=[{"swatch": "#b45309", "label": "Route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Places he stayed", "style": "dot"}],
        sources=[{"title": "Ibn Battuta — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ibn_Battuta", "kind": "web"}],
        sides=[{"id": "ib", "name": "Ibn Battuta", "color": "#b45309", "polity": {"name": MARINID[0], "wikidata": MARINID[1]}}],
        units=[{"id": "ibn", "side": "ib", "kind": "expedition", "label": "Ibn Battuta"}],
        features=features,
    )
