"""The Ming treasure voyages, 1405–1433 — map story builder (schema 3, exploration).

One route per voyage, switched on as the fleet sails; ports as features.

Anchors: port coordinates are each place's own Wikidata P625 (Nanjing, Taicang for
Liujiagang, Changle, Quy Nhơn for Vijaya, Surabaya, Palembang, Malacca, Pasai for
Semudera, Galle, Colombo, Kotte, Beruwala, Cochin, Calicut, Hormuz, Aden,
Mogadishu, Malindi, Jeddah, Mecca, Beijing). Lambri is placed at the northern tip
of Sumatra by the Banda Aceh area (conjectural). Facts from the Wikipedia articles
"Ming treasure voyages" (Creation of the fleet, the seven voyage sections,
Nanjing garrison, Personnel and organization, Military affairs, Causes of
cessation, Historiography) and "Zheng He" (Size of ships), read through
`research`. The sea lanes are reconstructions: they are drawn through the
capes and straits the ports imply (the Taiwan Strait, the Karimata Strait, the
Singapore Strait, the Strait of Malacca, Cape Comorin, the Strait of Hormuz,
Bab-el-Mandeb), and only the port order comes from the sources. The Xia Xiyang
dates for the seventh voyage are the one dated itinerary.
"""

from pipeline.map_stories.layout import Story, ent, route, when

# ── ports (lon, lat) ─────────────────────────────────────────────────────────
CHRONICLE = "ming-china-treasure-fleets-the-forbidden-city-and-the-fall-of-beijing-c-13991644"
CHRONICLE_ENTRIES = {
    "first-leaves": 12, "kotte": 18, "fourth-voyage": 19, "fifth-voyage": 21, "sixth-voyage": 25,
    "garrison": 28, "seventh-out": 30, "seventh-home": 33,
}

NANJING = (118.77889, 32.06083)      # P625
TAICANG = (121.10435, 31.45152)      # P625; Liujiagang lay on the lower Yangtze here
CHANGLE = (119.50611, 25.96253)      # P625 (Changle district, Fuzhou)
VIJAYA = (109.23168, 13.76986)       # Quy Nhơn P625 (Vijaya, Champa)
SURABAYA = (112.73777, -7.24628)     # P625
PALEMBANG = (104.76444, -2.98333)    # P625
MALACCA = (102.25111, 2.18889)       # P625
SEMUDERA = (97.20056, 5.13406)       # Samudera Pasai P625
LAMBRI = (95.30, 5.58)               # conjectural: northern tip of Sumatra, by Banda Aceh
GALLE = (80.21556, 6.03278)          # P625
BERUWALA = (79.98333, 6.46667)       # P625
COLOMBO = (79.86056, 6.92667)        # P625
KOTTE = (79.91639, 6.9)              # Sri Jayawardenepura Kotte P625
COCHIN = (76.28333, 9.96667)         # Kochi P625
CALICUT = (75.78028, 11.24778)       # Kozhikode P625
HORMUZ = (56.46, 27.0675)            # Hormuz Island P625
ADEN = (45.03333, 12.8)              # P625
MOGADISHU = (45.34194, 2.03917)      # P625
MALINDI = (40.11667, -3.21944)       # P625
JEDDAH = (39.16111, 21.52917)        # P625
MECCA = (39.82611, 21.4225)          # P625
BEIJING = (116.40753, 39.90403)      # P625

# ── sea lanes, waypoints in sailing order (conjectural; named straits and capes) ──
YANGTZE = [NANJING, (119.2, 32.25), (119.45, 32.25), (119.85, 32.2), (120.1, 32.05), (120.3, 31.95), (120.6, 31.98),
           (120.9, 31.9), (121.15, 31.65), TAICANG]                                       # down the Yangtze to Liujiagang
TAICANG_CHANGLE = [TAICANG, (121.9, 31.3), (122.3, 30.0), (122.0, 28.2), (121.0, 26.8), (119.9, 26.3), CHANGLE]
COAST = YANGTZE + TAICANG_CHANGLE[1:]
CHANGLE_VIJAYA = [CHANGLE, (120.3, 24.6), (118.6, 22.9), (116.5, 21.7), (113.6, 19.0), (111.8, 16.4), (110.0, 14.4), VIJAYA]
# via the Karimata Strait to Java, and Java to Palembang, then up to the Singapore Strait
VIJAYA_SURABAYA = [VIJAYA, (109.7, 11.5), (109.4, 9.0), (108.4, 6.0), (108.6, 2.5), (108.2, -1.9), (110.5, -4.9), (112.0, -6.3),
                   (112.6, -6.7), SURABAYA]
SURABAYA_PALEMBANG = [SURABAYA, (112.6, -6.7), (110.3, -5.5), (107.9, -4.3), (106.6, -3.6), (106.25, -3.1), (106.05, -2.88), (105.85, -2.66), (105.71, -2.41), (105.4, -2.27),
                      (105.05, -2.15), PALEMBANG]
PALEMBANG_MALACCA = [PALEMBANG, (105.05, -2.15), (105.2, -1.0), (105.5, 0.4), (104.9, 1.3), (104.4, 1.32), (104.2, 1.2), (103.5, 1.1), (102.7, 1.6), MALACCA]
# straight up the Malay coast to the Singapore Strait (fourth voyage: Kelantan, Pahang, Malacca)
VIJAYA_MALACCA = [VIJAYA, (109.7, 11.5), (108.6, 8.9), (105.8, 5.8), (104.8, 3.6), (104.6, 1.6), (104.4, 1.32), (104.2, 1.2), (103.5, 1.1), (102.7, 1.6), MALACCA]
# fourth voyage: down the Malay coast, then Palembang and Java, back north to Malacca (ports from its list; order conjectural)
FOURTH_EAST = ([VIJAYA, (109.7, 11.5), (108.6, 8.9), (105.8, 5.8), (104.8, 3.6), (104.6, 1.6), (104.9, 1.3), (105.5, 0.4), (105.2, -1.0), (105.05, -2.15), PALEMBANG]
               + list(reversed(SURABAYA_PALEMBANG))[1:] + SURABAYA_PALEMBANG[1:] + PALEMBANG_MALACCA[1:])
MALACCA_SEMUDERA = [MALACCA, (101.2, 2.7), (100.2, 3.5), (99.2, 4.7), (98.0, 5.4), (97.4, 5.35), SEMUDERA]
SEMUDERA_LAMBRI = [SEMUDERA, (96.4, 5.6), (95.6, 5.85), LAMBRI]
# open-ocean crossing from Lambri to the south of Ceylon
LAMBRI_CEYLON = [LAMBRI, (94.6, 6.2), (88.0, 5.9), (84.0, 5.5), (81.6, 5.5), (80.2, 5.7), GALLE]
GALLE_COLOMBO = [GALLE, (79.75, 6.2), (79.8, 6.45), (79.7, 6.9), COLOMBO]
# round Cape Comorin to Cochin and Calicut
CEYLON_COCHIN = [(79.75, 6.2), (77.6, 7.2), (76.2, 8.6), (75.8, 9.8), COCHIN]
COCHIN_CALICUT = [COCHIN, (75.7, 10.7), (75.5, 11.2), CALICUT]
CEYLON_WEST_COCHIN = [(79.7, 6.9), (78.5, 7.3), (76.2, 8.6), (75.8, 9.8), COCHIN]
CALICUT_HORMUZ = [CALICUT, (73.5, 12.0), (71.0, 13.5), (66.0, 18.0), (62.0, 21.6), (60.3, 22.9), (59.3, 24.3), (57.8, 25.2), (56.8, 26.0), (56.6, 26.7), HORMUZ]
HORMUZ_ADEN = [HORMUZ, (56.6, 26.7), (56.8, 26.0), (57.8, 25.2), (59.3, 24.3), (60.3, 22.9), (60.0, 21.0), (59.9, 20.0), (58.8, 17.9),
               (55.0, 15.8), (50.5, 13.8), (47.0, 12.4), ADEN]
ADEN_MOGADISHU = [ADEN, (47.5, 12.2), (51.0, 12.3), (52.4, 11.9), (52.6, 11.3), (51.9, 9.0), (50.5, 6.0), (47.5, 3.0), MOGADISHU]
MOGADISHU_MALINDI = [MOGADISHU, (44.7, 0.7), (43.0, -1.0), (41.5, -2.8), (40.4, -3.2), MALINDI]
ADEN_JEDDAH = [ADEN, (44.6, 12.5), (43.6, 12.35), (43.3, 12.6), (43.0, 13.3), (41.4, 14.6), (39.8, 18.0), (38.7, 21.3), JEDDAH]
CALICUT_ADEN = [CALICUT, (73.5, 12.0), (68.0, 12.5), (60.0, 12.5), (54.0, 13.3), (51.0, 13.0), (47.5, 12.4), ADEN]


LAMBRI_SCEYLON = [LAMBRI, (94.6, 6.2), (88.0, 5.9), (84.0, 5.5), (81.6, 5.5), (80.2, 5.7), (79.75, 6.2)]

# seventh voyage (Xia Xiyang, Fei Xin): Semudera, three days off Cuilanxu (probably Great Nicobar), Beruwala, Calicut
NICOBAR = (94.0, 6.6)                # conjectural: off the southern tip of Great Nicobar
SEMUDERA_NICOBAR = [SEMUDERA, (96.4, 5.6), NICOBAR]
NICOBAR_BERUWALA = [NICOBAR, (88.0, 5.9), (84.0, 5.5), (81.6, 5.5), (80.2, 5.7), (79.75, 6.2), (79.9, 6.42), BERUWALA]
BERUWALA_COCHIN = [BERUWALA, (79.8, 6.5), (77.6, 7.2), (76.2, 8.6), (75.8, 9.8), COCHIN]


def _join(*segments: list) -> list:
    """Join waypoint segments (each starting where the last ended) into one list."""
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return pts


def _sea(*segments: list) -> list:
    return route(*_join(*segments), sea=True)


# homeward legs, reversed from the outward lanes (conjectural)
BACK1 = list(reversed(_join(PALEMBANG_MALACCA, MALACCA_SEMUDERA, SEMUDERA_LAMBRI, LAMBRI_SCEYLON, CEYLON_COCHIN, COCHIN_CALICUT)))[1:-1]
BACK4 = list(reversed(_join(LAMBRI_SCEYLON, CEYLON_COCHIN, COCHIN_CALICUT, CALICUT_HORMUZ)))[1:]


def build() -> dict:
    st = Story()
    _put = st.put

    def put(uid, *args, **kw):  # noqa: ANN001, ANN002, ANN003
        """Story.put with points given as lists (the validator wants [lon, lat])."""
        for key in ("at", "start"):
            if key in kw and kw[key] is not None:
                kw[key] = list(kw[key])
        if kw.get("via"):
            kw["via"] = [list(p) for p in kw["via"]]
        return _put(uid, *args, **kw)

    st.put = put

    def conj() -> None:
        st.s["moves"][-1]["conjectural"] = True

    def sail(uid: str, *segments: list, at, label: str | None = None, fresh: bool = False, **extra) -> None:  # noqa: ANN001
        """Move a unit along the joined segments; a fresh unit starts at the first point."""
        pts = _join(*segments)
        if fresh:
            extra["start"] = pts[0]
        st.put(uid, move="sail", via=pts[1:-1], at=at, mlabel=label, **extra)
        conj()

    ming = ("Ming dynasty", "Q9903")

    # 1 ── 1403–1405
    st.step("fleet-built", "A fleet for the Western Ocean", "1403–1405", """
        In 1403 the Yongle Emperor, on the throne since the year before, ordered the provinces of Fujian, Jiangxi,
        Zhejiang and Huguang and the garrisons of Nanjing and Suzhou to build ships. The treasure ships were built at
        Nanjing, by one account at the Longjiang shipyard on the Qinhuai River, where it meets the Yangtze, and some
        older hulls were converted. The emperor gave the command to the eunuch Zheng He, a Grand Director of the Directorate of Palace
        Servants, and handed him blank scrolls stamped with the imperial seal for orders at sea. Wang Jinghong, Hou
        Xian and other court eunuchs were his deputies, and the crews were mostly soldiers recruited in Fujian.""",
        date=when(1403, end=(1405,)), camera={"center": [112.0, 30.0], "zoom": 4.4},
        entities=[ent("Ming dynasty", "Q9903", role="the empire that built the fleet", show=True), ent("Yongle Emperor", "Q9965", role="ordered the fleet, 1403"),
                  ent("Zheng He", "Q7333", role="admiral of the fleet"), ent("Nanjing", "Q16666", role="capital, where the treasure ships were built")])
    st.state("nanjing", active=True)
    st.put("fleet-1", at=(118.9, 32.04), state="ready")

    # 2 ── July–autumn 1405
    st.step("first-leaves", "The first fleet puts to sea", "July–December 1405", """
        An imperial edict of 11 July 1405 sent Zheng He, Wang Jinghong and others to the countries of the Western
        Ocean, with letters and gifts of gold brocade and silks for their kings. The emperor feasted the crews, and
        prayers and sacrifices were made to Tianfei, the sailors' goddess. By autumn the fleet had gathered at
        Nanjing; it called at Liujiagang on the lower Yangtze, where it was formed into squadrons, and then went down
        the coast to Changle in Fujian to wait for the northeast monsoon. The usual scholarly figure is 317 ships, 62 of
        them treasure ships; the Mingshi gives 27,800 men, and Tan Qian's Guoque 63 treasure ships and 27,870 men.""",
        date=when(1405, 7, end=(1405, 12)), camera={"center": [115.0, 29.0], "zoom": 4.6},
        entities=[ent("Zheng He", "Q7333", role="commander"), ent("Yongle Emperor", "Q9965", role="issued the edict of 11 July 1405")])
    st.state("voyage-1", active=True, line=_sea(COAST))
    for fid in ("taicang", "changle"):
        st.state(fid, active=True)
    sail("fleet-1", COAST, at=(119.9, 26.3), label="first voyage: 317 ships")

    # 3 ── 1406–1407
    st.step("first-voyage", "Champa, Java, Sumatra and Calicut", "1406–1407", """
        From Fujian the fleet crossed the South China Sea to Champa and went on to Java, Malacca, Aru and Semudera, and
        to Lambri in northern Sumatra. From Lambri it struck straight across the Indian Ocean. Three days out a ship
        split off for the Andaman and Nicobar Islands; six days later the fleet sighted the mountains of Ceylon, and two
        days after that it reached the island's west coast, where King Alakeshvara met it with hostility. It sailed on
        to Calicut on the Malabar coast, where, Mills thinks, it may have stayed four months, from December to April
        1407, and round Cape Comorin it turned for home.""",
        date=when(1406, end=(1407, 4)), camera={"center": [95.0, 10.0], "zoom": 3.1},
        entities=[ent("Calicut", "Q28729", role="westernmost port of the first voyage"), ent("Malacca", "Q61089", role="where the Ming set up a depot"),
                  ent("Champa", "Q216786", role="first port of call", show=True)])
    st.state("voyage-1", line=_sea(COAST, CHANGLE_VIJAYA, VIJAYA_SURABAYA, SURABAYA_PALEMBANG, PALEMBANG_MALACCA, MALACCA_SEMUDERA,
                                   SEMUDERA_LAMBRI, LAMBRI_CEYLON, [GALLE, (79.75, 6.2)], CEYLON_COCHIN, COCHIN_CALICUT))
    for fid in ("vijaya", "surabaya", "malacca", "semudera", "lambri", "calicut"):
        st.state(fid, active=True)
    sail("fleet-1", CHANGLE_VIJAYA, VIJAYA_SURABAYA, SURABAYA_PALEMBANG, PALEMBANG_MALACCA,
         MALACCA_SEMUDERA, SEMUDERA_LAMBRI, LAMBRI_CEYLON, [GALLE, (79.75, 6.2)], CEYLON_COCHIN, COCHIN_CALICUT,
         at=(75.5, 11.15), label="Calicut, early 1407")

    # 4 ── 1407
    st.step("palembang", "Chen Zuyi's pirates at Palembang", "1407", """
        On the way home the fleet reached Palembang, where the pirate chief Chen Zuyi had seized the port and was
        dominating the sea lane of the Strait of Malacca. The Chinese fought and destroyed his fleet. Chen and his
        lieutenants were executed at Nanjing when the fleet came back on 2 October 1407. The court named Shi Jinqing
        Pacification Superintendent of Palembang, which gave it a friend at the port, and envoys from Calicut, Quilon,
        Semudera, Aru, Malacca and other lands came to court with the fleet to pay homage and present local goods.""",
        date=when(1407, end=(1407, 10)), camera={"center": [104.0, 0.5], "zoom": 5.4},
        entities=[ent("Chen Zuyi", "Q5091011", role="pirate chief, executed 1407"), ent("Battle of Palembang (1407)", "Q60781746", role="the fight with Chen Zuyi's fleet"),
                  ent("Palembang", "Q8131", role="the port Chen Zuyi had seized")])
    st.state("voyage-1", active=False)
    st.state("palembang", active=True, state="contested")
    st.put("chen-zuyi", at=(104.95, -2.45), state="engaged")
    st.put("fleet-1", move="attack", via=BACK1, at=(105.2, -2.2), state="engaged", mlabel="homeward, the fleet engages the pirates")
    conj()
    st.note((105.4, -1.5), "Chen Zuyi's fleet destroyed", "clash")

    # 5 ── Oct 1407–1409
    st.step("second-voyage", "The second voyage, to Calicut", "October 1407–1409", """
        An order of October 1407, the month the first fleet came home, sent Zheng He, Wang Jinghong and Hou Xian out
        again. On 5 October Wang Hao was ordered to convert 249 ships for embassies to the Western Ocean, and the fleet
        was probably made up of these. A squadron went ahead to Champa, and the main fleet followed by Liujiagang and
        Changle to Champa, Java, Malacca, Semudera, Cochin and Calicut, skipping Ceylon. On this voyage the Chinese
        settled the quarrel with Java over the 170 Ming men whom the king of West Java had killed, for which the court
        demanded 60,000 liang of gold. At Calicut the fleet invested Mana Vikraan as king and raised a tablet. It was
        home in summer 1409.""",
        date=when(1407, 10, end=(1409, 7)), camera={"center": [95.0, 10.0], "zoom": 3.1},
        entities=[ent("Zheng He", "Q7333", role="commander, though some doubt he sailed"), ent("Majapahit", "Q49326", role="the Javanese kingdom, split between a western and an eastern court")])
    st.state("palembang", state=None)
    st.state("cochin", active=True)
    st.hide("chen-zuyi")
    st.hide("fleet-1")
    st.state("voyage-2", active=True, line=_sea(COAST, CHANGLE_VIJAYA, VIJAYA_SURABAYA, SURABAYA_PALEMBANG, PALEMBANG_MALACCA, MALACCA_SEMUDERA,
                                                SEMUDERA_LAMBRI, [LAMBRI, (88.0, 6.0), (80.8, 5.5), (79.75, 6.2)], CEYLON_COCHIN, COCHIN_CALICUT))
    sail("fleet-2", COAST, CHANGLE_VIJAYA, VIJAYA_SURABAYA, SURABAYA_PALEMBANG, PALEMBANG_MALACCA, MALACCA_SEMUDERA, SEMUDERA_LAMBRI,
         [LAMBRI, (88.0, 6.0), (80.8, 5.5), (79.75, 6.2)], CEYLON_COCHIN, COCHIN_CALICUT, at=(75.5, 11.15), label="second voyage: probably 249 ships",
         state="ready", fresh=True)

    # 6 ── Oct 1409–1410
    st.step("third-voyage", "The third voyage reaches Ceylon", "October 1409–1410", """
        The third voyage left Liujiagang in the autumn of 1409 and, after the winter wait at Changle, passed the Wuhumen at
        the mouth of the Min in early 1410. It called at Champa, Java, Malacca, Semudera, then Ceylon, Quilon, Cochin and
        Calicut; Wang Jinghong and Hou Xian made short detours to Siam and other ports. Fei Xin, who sailed on it, counts
        48 ships, which Dreyer takes to be treasure ships, and over 27,000 men; Dreyer thinks support ships went with
        them. The fleet landed at Galle in 1410. The Ming chronicle runs the second and third voyages into one; the
        Liujiagang and Changle inscriptions keep them apart.""",
        date=when(1409, 10, end=(1410, 12)), camera={"center": [95.0, 10.0], "zoom": 3.1},
        entities=[ent("Galle", "Q319366", role="landing in Ceylon, 1410"), ent("Zheng He", "Q7333", role="commander")])
    st.state("voyage-2", active=False)
    st.state("voyage-3", active=True, line=_sea(COAST, CHANGLE_VIJAYA, VIJAYA_SURABAYA, SURABAYA_PALEMBANG, PALEMBANG_MALACCA, MALACCA_SEMUDERA,
                                                SEMUDERA_LAMBRI, LAMBRI_CEYLON, GALLE_COLOMBO, [COLOMBO, (78.5, 7.3), (76.2, 8.6), (75.8, 9.8), COCHIN],
                                                COCHIN_CALICUT))
    for fid in ("galle", "colombo"):
        st.state(fid, active=True)
    st.hide("fleet-2")
    sail("fleet-3", COAST, CHANGLE_VIJAYA, VIJAYA_SURABAYA, SURABAYA_PALEMBANG, PALEMBANG_MALACCA, MALACCA_SEMUDERA, SEMUDERA_LAMBRI, LAMBRI_CEYLON,
         at=(80.2, 5.75), label="third voyage: 48 treasure ships", state="ready", fresh=True)

    # 7 ── 1411
    st.step("kotte", "Kotte falls, Alakeshvara is taken", "1411", """
        On the way home in 1411, by most accounts, the fleet met King Alakeshvara of Ceylon, whom the Ming saw as a
        threat to the countries and waters of Ceylon and southern India. The Chinese thought the Sinhalese rude and
        hostile.
        Zheng He with 2,000 troops went overland to Kotte; the king cut him off from the fleet at Colombo and planned an
        attack on it. Zheng instead took the capital. A Sinhalese army recorded as over 50,000 came back, was beaten
        several times and the king, his family and his officials were captured. Zheng reached Nanjing on 6 July 1411;
        the emperor freed the captives and set Parakramabahu VI on the throne.""",
        date=when(1411, end=(1411, 7)), camera={"center": [80.0, 7.5], "zoom": 6.4},
        entities=[ent("Ming–Kotte War", "Q6864869", role="the war in Ceylon"),
                  ent("Parakramabahu VI", "Q7134858", role="put on the throne by the Ming"), ent("Sri Jayawardenepura Kotte", "Q41963", role="captured capital"),
                  ent("Colombo", "Q35381", role="where the fleet lay")])
    st.state("kotte", active=True, state="captured", held_by="ming")
    st.put("fleet-3", move="sail", via=[(79.75, 6.2), (79.6, 6.5)], at=(79.55, 6.95), state="engaged", mlabel="the fleet at Colombo")
    conj()
    st.put("kotte-army", at=(80.15, 6.85), state="engaged")
    st.put("zheng-troops", start=(79.75, 6.93), move="attack", via=[(79.85, 6.92)], at=KOTTE, mlabel="2,000 troops overland to Kotte")
    conj()
    st.note((80.3, 7.15), "Sinhalese army of 50,000+ beaten", "clash")

    # 8 ── Dec 1413–1415
    st.step("fourth-voyage", "The fourth voyage reaches Hormuz", "December 1413–1415", """
        The fourth voyage was ordered on 18 December 1412. The interpreter Ma Huan joined it, and Hasan, an Arabic speaker
        Zheng found at Xi'an, went for the Muslim lands ahead. The fleet left Nanjing in 1413, probably in the autumn, and
        sailed from Fujian between late December 1413 and January 1414. It called at Champa, Kelantan, Pahang, Malacca,
        Palembang, Java, Lambri and Semudera, then at Ceylon, Cochin and Calicut, and for the first time sailed beyond
        Calicut, by the Maldives to Hormuz at the mouth of the Persian Gulf. Ma Huan counts 63 treasure ships; Fei Xin
        gives 27,670 men, and another record 28,560.""",
        date=when(1413, 12, end=(1415, 3)), camera={"center": [80.0, 14.0], "zoom": 2.9},
        entities=[ent("Ma Huan", "Q702918", role="interpreter, joined the fleet"), ent("Kingdom of Hormuz", "Q2478280", role="farthest port of the fourth voyage"),
                  ent("Kozhikode", "Q28729", role="last port of earlier voyages")])
    st.state("voyage-3", active=False)
    st.state("voyage-4", active=True, line=_sea(COAST, CHANGLE_VIJAYA, FOURTH_EAST, MALACCA_SEMUDERA, SEMUDERA_LAMBRI, LAMBRI_CEYLON, GALLE_COLOMBO,
                                                [COLOMBO, (78.5, 7.3), (76.2, 8.6), (75.8, 9.8), COCHIN], COCHIN_CALICUT, CALICUT_HORMUZ))
    st.state("hormuz", active=True)
    st.state("kotte", state=None)
    st.hide("fleet-3")
    st.hide("kotte-army")
    st.hide("zheng-troops")
    sail("fleet-4", COAST, CHANGLE_VIJAYA, FOURTH_EAST, MALACCA_SEMUDERA, SEMUDERA_LAMBRI, LAMBRI_CEYLON, GALLE_COLOMBO,
         [COLOMBO, (78.5, 7.3), (76.2, 8.6), (75.8, 9.8), COCHIN], COCHIN_CALICUT, CALICUT_HORMUZ, at=(56.7, 26.6), label="fourth voyage: 63 treasure ships",
         state="ready", fresh=True)

    # 9 ── 1415
    st.step("semudera", "Sekandar is chased to Lambri", "1415", """
        On the voyage home in 1415 the fleet stopped in northern Sumatra. Sekandar, a claimant who had seized the throne of
        Semudera from Zain al-Abidin, the king the Ming recognised, had not been acknowledged by China, and Zheng He was
        ordered to punish him. Sekandar's men, said to be tens of thousands, attacked the Chinese and lost; they were
        pursued to Lambri, where Sekandar, his wife and his child were taken. He was shown to the Yongle Emperor at the
        palace gate and later put to death. The fleet reached Nanjing on 12 August 1415, and Zain al-Abidin later sent
        a mission to thank the court.""",
        date=when(1415, end=(1415, 8)), camera={"center": [96.8, 5.5], "zoom": 6.4},
        entities=[ent("Samudera Pasai Sultanate", "Q3284315", role="Semudera, ruled by Zain al-Abidin", show=True), ent("Zheng He", "Q7333", role="ordered to punish the usurper")])
    st.state("voyage-4", active=False)
    st.put("fleet-4", move="attack", via=BACK4, at=(96.5, 5.6), state="engaged", mlabel="homeward, the fleet at Semudera")
    conj()
    st.put("sekandar", at=(96.9, 5.1), state="engaged", mlabel="Sekandar's men")
    st.put("sekandar", move="retreat", via=[(96.2, 5.35)], at=(95.45, 5.5), state="routed")
    conj()
    st.state("semudera", state="contested")
    st.note((96.3, 4.8), "Sekandar taken at Lambri", "capture")

    # 10 ── 1417–1419
    st.step("fifth-voyage", "The fifth voyage reaches Arabia and Africa", "1417–1419", """
        The emperor, back in Nanjing in November 1416, ordered on 28 December the fifth voyage, to take the envoys of 18
        countries home. Zheng may have left in autumn 1417 after loading porcelain at Quanzhou, where a tablet records
        his prayers on 31 May 1417. The fleet called at Champa, Java, Palembang, Malacca, Semudera, Ceylon, Cochin and
        Calicut and went on to Hormuz; its likeliest route then ran by Lasa and Aden and down the East African coast to
        Mogadishu, Brava and Malindi. At Cochin the
        king got a seal and a patent. A Yemeni chronicle puts Chinese ships at Aden in January 1419. The fleet was home
        on 8 August 1419 with lions, leopards, zebras, ostriches and giraffes from the envoys.""",
        date=when(1417, end=(1419, 8)), camera={"center": [62.0, 12.0], "zoom": 2.6},
        entities=[ent("Aden", "Q131694", role="Chinese ships there, January 1419"), ent("Mogadishu", "Q2449", role="East African port"),
                  ent("Malindi", "Q271411", role="last port on the likeliest African route"), ent("Kochi", "Q1800", role="king given a seal")])
    st.state("voyage-5", active=True, line=_sea(COAST, CHANGLE_VIJAYA, VIJAYA_SURABAYA, SURABAYA_PALEMBANG, PALEMBANG_MALACCA, MALACCA_SEMUDERA,
                                                SEMUDERA_LAMBRI, LAMBRI_CEYLON, GALLE_COLOMBO, [COLOMBO, (78.5, 7.3), (76.2, 8.6), (75.8, 9.8), COCHIN],
                                                COCHIN_CALICUT, CALICUT_HORMUZ, HORMUZ_ADEN, ADEN_MOGADISHU, MOGADISHU_MALINDI))
    for fid in ("aden", "mogadishu", "malindi"):
        st.state(fid, active=True)
    st.state("semudera", state=None)
    st.hide("fleet-4")
    st.hide("sekandar")
    sail("fleet-5", COAST, CHANGLE_VIJAYA, VIJAYA_SURABAYA, SURABAYA_PALEMBANG, PALEMBANG_MALACCA, MALACCA_SEMUDERA, SEMUDERA_LAMBRI, LAMBRI_CEYLON,
         GALLE_COLOMBO, [COLOMBO, (78.5, 7.3), (76.2, 8.6), (75.8, 9.8), COCHIN], COCHIN_CALICUT, CALICUT_HORMUZ, HORMUZ_ADEN, ADEN_MOGADISHU,
         MOGADISHU_MALINDI, at=(40.5, -3.15), label="fifth voyage: to Malindi", state="ready", fresh=True)

    # 11 ── 1421–1422
    st.step("sixth-voyage", "The sixth voyage, in squadrons", "March 1421–1422", """
        A decree of 3 March 1421 gave gifts to the envoys of sixteen countries, Hormuz among them, whom the fleet was to
        take home. At Semudera it divided into squadrons; all went on to Ceylon and then parted for southern India, the
        Maldives, Hormuz, Dhofar, Lasa, Aden, and the African ports of Mogadishu and Brava. The eunuch Zhou, probably Zhou
        Man, led a squadron to Aden. Zheng is reported in person only at Ganbali. The squadrons met again at Calicut and
        Semudera, and the fleet was home on 3 September 1422 with envoys from Siam, Semudera, Aden and other lands. No
        figure for the ships or men is recorded.""",
        date=when(1421, 3, end=(1422, 9)), camera={"center": [70.0, 14.0], "zoom": 2.7},
        entities=[ent("Hong Bao", "Q2087245", role="escorted the envoys of sixteen states"), ent("Zheng He", "Q7333", role="commander")])
    st.state("voyage-5", active=False)
    st.state("voyage-6", active=True, line=_sea(COAST, CHANGLE_VIJAYA, VIJAYA_MALACCA, MALACCA_SEMUDERA, SEMUDERA_LAMBRI, LAMBRI_CEYLON, GALLE_COLOMBO,
                                                [COLOMBO, (78.5, 7.3), (76.2, 8.6), (75.8, 9.8), COCHIN], COCHIN_CALICUT, CALICUT_HORMUZ))
    st.hide("fleet-5")
    sail("fleet-6", COAST, CHANGLE_VIJAYA, VIJAYA_MALACCA, MALACCA_SEMUDERA, SEMUDERA_LAMBRI, LAMBRI_CEYLON, GALLE_COLOMBO,
         [COLOMBO, (78.5, 7.3), (76.2, 8.6), (75.8, 9.8), COCHIN], COCHIN_CALICUT, at=(75.5, 11.15), label="main body to Calicut", state="ready", fresh=True)
    sail("sq-hormuz", COCHIN_CALICUT, CALICUT_HORMUZ, at=(56.7, 26.6), label="squadron to Hormuz", fresh=True)
    sail("sq-aden", COCHIN_CALICUT, CALICUT_ADEN, at=(46.5, 12.3), label="squadron to Aden (Zhou)", fresh=True)
    # the Mogadishu squadron probably parted near Quilon
    sail("sq-africa", [(76.2, 8.6), (74.0, 7.6), (60.0, 5.0), (50.0, 3.5), (47.5, 3.0), MOGADISHU], at=(46.9, 2.9), label="squadron to Mogadishu", fresh=True)

    # 12 ── 1422–1430
    st.step("garrison", "The fleet becomes a garrison", "1422–1430", """
        The voyages were suspended on 14 May 1421, while the emperor's campaigns against the Mongols took money and
        attention, and from 1422 to 1431 the fleet lay at Nanjing as part of the city's garrison. In 1424 Zheng He went on a
        mission to Palembang. The Yongle Emperor died on 12 August 1424, and on the day he came to the throne, 7 September,
        his son the Hongxi Emperor ended any further voyages. He made Zheng defender of Nanjing in February 1425. The
        Xuande Emperor, who followed him in May 1425, left the arrangement alone.""",
        date=when(1422, end=(1430,)), camera={"center": [112.0, 30.0], "zoom": 4.4},
        entities=[ent("Hongxi Emperor", "Q9972", role="ended the voyages, 7 September 1424"), ent("Xuande Emperor", "Q9977", role="kept the fleet at Nanjing"),
                  ent("Beijing", "Q956", role="the new capital")])
    st.state("voyage-6", active=False)
    st.state("beijing", active=True)
    for uid in ("fleet-6", "sq-hormuz", "sq-aden", "sq-africa"):
        st.hide(uid)
    st.put("fleet-garrison", at=(118.9, 32.04), state="ready", mlabel="the fleet lies at Nanjing")

    # 13 ── 1431–1432
    st.step("seventh-out", "The seventh voyage sets out", "January 1431–November 1432", """
        On 29 June 1430 the Xuande Emperor ordered a seventh voyage, to revive the tributary ties of the Yongle years. A
        dated itinerary, the Xia Xiyang, has the fleet leave Nanjing on 19 January 1431, reach Liujiagang on 3 February
        and Changle on 8 April; it passed the Wuhumen on 12 January 1432. It was at Vijaya on 27 January, Surabaya from 7
        March to 13 July, Palembang from 24 to 27 July, Malacca from 3 August to 2 September and Semudera from 12
        September to 2 November. Fei Xin has it anchor for three days, from 14 November, at Cuilanxu, probably Great
        Nicobar, held by unfavourable winds and waves. The Liujiagang and Changle inscriptions speak of over a hundred
        large ships, and the fleet had 27,550 men.""",
        date=when(1431, 1, 19, end=(1432, 11)), camera={"center": [105.0, 8.0], "zoom": 3.1},
        entities=[ent("Xuande Emperor", "Q9977", role="ordered the seventh voyage, 29 June 1430"), ent("Zheng He", "Q7333", role="commander"),
                  ent("Surabaya", "Q11462", role="in port from 7 March to 13 July 1432")])
    st.state("voyage-7", active=True, line=_sea(COAST, CHANGLE_VIJAYA, VIJAYA_SURABAYA, SURABAYA_PALEMBANG, PALEMBANG_MALACCA, MALACCA_SEMUDERA,
                                                SEMUDERA_NICOBAR))
    st.state("beijing", active=False)
    st.hide("fleet-garrison")
    sail("fleet-7", COAST, CHANGLE_VIJAYA, VIJAYA_SURABAYA, SURABAYA_PALEMBANG, PALEMBANG_MALACCA, MALACCA_SEMUDERA, SEMUDERA_NICOBAR,
         at=NICOBAR, label="seventh voyage: 100+ large ships", state="ready", fresh=True)

    # 14 ── Nov 1432–Sept 1433
    st.step("seventh-home", "Hormuz, Mecca and home", "November 1432–September 1433", """
        The fleet reached Beruwala in Ceylon on 28 November 1432, Calicut on 10 December and Hormuz on 17 January 1433, the
        farthest port the itinerary names. Other ports were reached by detached ships; the official history adds Aden,
        Dhofar, Lasa, Mogadishu and Brava. Hong Bao's squadron went to Bengal and then Calicut, whence seven men went in a
        ship to Mecca, a trip of a year, and brought back giraffes, lions and ostriches. The fleet left Hormuz on 9 March,
        was at Calicut on 31 March and Malacca on 9 May, Taicang on 7 July and Beijing on 22 July. Envoys of 11 countries,
        Mecca among them, came to court.""",
        date=when(1432, 11, 28, end=(1433, 9)), camera={"center": [75.0, 14.0], "zoom": 2.9},
        entities=[ent("Hong Bao", "Q2087245", role="led the squadron to Bengal; sent seven men on to Mecca"), ent("Mecca", "Q5806", role="reached by seven men from Calicut"),
                  ent("Jeddah", "Q374365", role="Red Sea port of Mecca"), ent("Ma Huan", "Q702918", role="probably among those who went")])
    st.state("voyage-7", line=_sea(COAST, CHANGLE_VIJAYA, VIJAYA_SURABAYA, SURABAYA_PALEMBANG, PALEMBANG_MALACCA, MALACCA_SEMUDERA, SEMUDERA_NICOBAR,
                                   NICOBAR_BERUWALA, BERUWALA_COCHIN, COCHIN_CALICUT, CALICUT_HORMUZ))
    st.state("hong-bao-mecca", active=True, line=_sea(CALICUT_ADEN, ADEN_JEDDAH))
    for fid in ("beruwala", "hormuz", "jeddah", "mecca", "beijing"):
        st.state(fid, active=True)
    sail("fleet-7", NICOBAR_BERUWALA, BERUWALA_COCHIN, COCHIN_CALICUT, CALICUT_HORMUZ,
         at=(56.7, 26.6), label="Hormuz, January–March 1433")
    sail("hong-squadron", COCHIN_CALICUT[1:], CALICUT_ADEN, ADEN_JEDDAH, at=(38.8, 21.25), label="seven men by ship to Mecca", fresh=True)

    # 15 ── 1433–c.1477
    st.step("end", "The voyages end, the records go", "1433–1477", """
        The treasure fleet never sailed again. The reason is argued: cost, the rivalry of the civil officials with the eunuchs, and
        merchants who wanted to break the state's grip on foreign trade have each been blamed. Duyvendak thought the
        cost partly to blame, but Ray, Finlay and Dreyer note that it had not overburdened the treasury. After the Xuande
        Emperor died in 1435, officials closed the offices for seagoing ships, had the ships broken up or altered so they
        could no longer go to sea, moved the mariners to river transport, stopped the court's export manufacture and
        tightened the rules for foreign missions. Zheng He died in 1433 or 1435. Under the Chenghua Emperor an order to fetch
        the voyage records came to nothing; later Ming writers say the official Liu Daxia hid and burned them, which Dreyer doubts.""",
        date=when(1433, 9, end=(1477,)), camera={"center": [105.0, 28.0], "zoom": 3.9},
        entities=[ent("Zheng He", "Q7333", role="died 1433 or 1435"), ent("Beijing", "Q956", role="the court that turned away from the sea")])
    st.state("voyage-7", active=False)
    st.state("hong-bao-mecca", active=False)
    st.hide("fleet-7")
    st.hide("hong-squadron")

    # ── features ─────────────────────────────────────────────────────────────
    def port(fid: str, kind: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": kind, "label": label, "at": list(at), "entity": ent(name, qid), "side": "ming", "active": False, **extra}

    def lane(fid: str, label: str, line: list, **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": "voyage", "label": label, "line": line, "side": "ming", "active": False, "conjectural": True, **extra}

    features = [
        port("nanjing", "city", NANJING, "Nanjing", "Nanjing", "Q16666"),
        port("taicang", "port", TAICANG, "Liujiagang", "Taicang", "Q61985", conjectural=True),
        port("changle", "port", CHANGLE, "Changle", "Changle", "Q766619"),
        port("vijaya", "port", VIJAYA, "Vijaya, Champa", "Champa", "Q216786"),
        port("surabaya", "port", SURABAYA, "Java (Surabaya)", "Surabaya", "Q11462"),
        port("palembang", "port", PALEMBANG, "Palembang", "Palembang", "Q8131"),
        port("malacca", "port", MALACCA, "Malacca", "Malacca", "Q61089"),
        port("semudera", "port", SEMUDERA, "Semudera", "Pasai", "Q3284315"),
        {"id": "lambri", "kind": "port", "label": "Lambri", "at": list(LAMBRI), "side": "ming", "active": False, "conjectural": True},
        port("galle", "port", GALLE, "Galle", "Galle", "Q319366"),
        port("beruwala", "port", BERUWALA, "Beruwala", "Beruwala", "Q829211"),
        port("colombo", "port", COLOMBO, "Colombo", "Colombo", "Q35381"),
        port("kotte", "city", KOTTE, "Kotte", "Sri Jayawardenepura Kotte", "Q41963"),
        port("cochin", "port", COCHIN, "Cochin", "Cochin", "Q1800"),
        port("calicut", "port", CALICUT, "Calicut", "Calicut", "Q28729"),
        port("hormuz", "port", HORMUZ, "Hormuz", "Kingdom of Hormuz", "Q2478280"),
        port("aden", "port", ADEN, "Aden", "Aden", "Q131694"),
        port("mogadishu", "port", MOGADISHU, "Mogadishu", "Mogadishu", "Q2449"),
        port("malindi", "port", MALINDI, "Malindi", "Malindi", "Q271411"),
        port("jeddah", "port", JEDDAH, "Jeddah (port of Mecca)", "Jeddah", "Q374365", conjectural=True),
        port("mecca", "city", MECCA, "Mecca", "Mecca", "Q5806"),
        port("beijing", "city", BEIJING, "Beijing", "Beijing", "Q956"),
        lane("voyage-1", "First voyage, 1405–1407", _sea(COAST)),
        lane("voyage-2", "Second voyage, 1407–1409", _sea(COAST)),
        lane("voyage-3", "Third voyage, 1409–1411", _sea(COAST)),
        lane("voyage-4", "Fourth voyage, 1413–1415", _sea(COAST)),
        lane("voyage-5", "Fifth voyage, 1417–1419", _sea(COAST)),
        lane("voyage-6", "Sixth voyage, 1421–1422", _sea(COAST)),
        lane("voyage-7", "Seventh voyage, 1431–1433", _sea(COAST)),
        lane("hong-bao-mecca", "Hong Bao's men to Mecca", _sea(CALICUT_ADEN, ADEN_JEDDAH)),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        chronicle={"slug": CHRONICLE},
        schema=3,
        slug="treasure-voyages-of-zheng-he",
        kind="exploration",
        entity={"name": "Treasure voyages", "wikidata": "Q699127"},
        title="The Ming treasure voyages, 1405–1433",
        date_label="1405–1433",
        year=1403,
        period={"start": {"year": 1403}, "end": {"year": 1477}},
        camera={"center": [85.0, 14.0], "zoom": 2.9},
        intro=(
            "Between 1405 and 1433 the Ming court sent a great fleet seven times from Nanjing into what it called the Western "
            "Ocean, under the eunuch admiral Zheng He. The first three voyages reached Calicut on India's Malabar coast, the "
            "fourth went on to Hormuz at the mouth of the Persian Gulf, and the last three reached Arabia and the coast of "
            "East Africa. The ships carried silks, porcelain, soldiers and interpreters, and brought home envoys, rare animals "
            "and tribute. The fleet fought a pirate chief at Palembang, a Sinhalese king in Ceylon and a usurper in Sumatra, "
            "and other pirates in the Strait of Malacca. Each voyage is followed port by port, closing with the court's turn "
            "away from the sea and the fate of the records."
        ),
        outcome=("The seventh voyage was the last. After 1435 officials had the seagoing ships broken up or altered so they "
                 "could no longer go to sea, and the treasure fleet never sailed again."),
        uncertainty=(
            "The lanes between ports are reconstructions, and the routes taken are still debated; only the seventh voyage "
            "has a dated itinerary. One account has the first fleet leave on 11 July 1405 from Suzhou; "
            "another dates only the edict to that day and has the fleet gather at Nanjing in the autumn. The treasure ships "
            "were built at the Longjiang shipyard by one account, at a separate Treasure Shipyard by another. Whether Zheng He "
            "sailed on the second voyage is disputed: Duyvendak and Mills think not, Dreyer thinks he did. Dreyer places the "
            "clash in Ceylon on the outward journey in 1410; most authorities put it on the way home in 1411. Which ports "
            "Zheng reached himself is uncertain. The size of the largest ships is disputed: Dreyer gives the nine-masted giants "
            "of Luo Maodeng's 1597 novel no weight as evidence, many scholars propose much shorter lengths, some as low as "
            "60–75 m, and Zhao Zhigang puts the largest at about 70 m. No figures survive for the fifth voyage's fleet, and "
            "none specific for the sixth. Later Ming writers tell that the official Liu Daxia hid and burned the voyage "
            "records; Dreyer doubts it, and Schottenhammer thinks it unclear and suggests the records may have been lost "
            "when Li Zicheng took Beijing in the 17th century."
        ),
        legend=[
            {"swatch": "#b91c1c", "label": "Voyage route, switched on as it sails", "style": "line"},
            {"swatch": "#b45309", "label": "Port of call", "style": "dot"},
            {"swatch": "#475569", "label": "Opponents of the fleet", "style": "dot"},
        ],
        sources=[
            {"title": "Ming treasure voyages — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ming_treasure_voyages", "kind": "web"},
            {"title": "Zheng He — Wikipedia", "url": "https://en.wikipedia.org/wiki/Zheng_He", "kind": "web"},
            {"title": "Ming–Kotte War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ming%E2%80%93Kotte_War", "kind": "web"},
        ],
        sides=[
            {"id": "ming", "name": "Ming China", "color": "#b91c1c", "polity": {"name": ming[0], "wikidata": ming[1]},
             "commanders": [{"name": "Zheng He", "wikidata": "Q7333", "role": "admiral of the treasure fleet"}]},
            {"id": "foes", "name": "Opponents", "color": "#475569"},
        ],
        units=[
            {"id": "fleet-1", "side": "ming", "kind": "fleet", "label": "First fleet: 317 ships"},
            {"id": "fleet-2", "side": "ming", "kind": "fleet", "label": "Second fleet"},
            {"id": "fleet-3", "side": "ming", "kind": "fleet", "label": "Third fleet"},
            {"id": "fleet-4", "side": "ming", "kind": "fleet", "label": "Fourth fleet"},
            {"id": "fleet-5", "side": "ming", "kind": "fleet", "label": "Fifth fleet"},
            {"id": "fleet-6", "side": "ming", "kind": "fleet", "label": "Sixth fleet, main body"},
            {"id": "fleet-garrison", "side": "ming", "kind": "fleet", "label": "Fleet at Nanjing"},
            {"id": "fleet-7", "side": "ming", "kind": "fleet", "label": "Seventh fleet"},
            {"id": "chen-zuyi", "side": "foes", "kind": "fleet", "label": "Chen Zuyi's pirates"},
            {"id": "kotte-army", "side": "foes", "kind": "army", "label": "Alakeshvara's army"},
            {"id": "zheng-troops", "side": "ming", "kind": "army", "label": "Zheng He's 2,000"},
            {"id": "sekandar", "side": "foes", "kind": "army", "label": "Sekandar's men"},
            {"id": "sq-hormuz", "side": "ming", "kind": "fleet", "label": "Squadron to Hormuz"},
            {"id": "sq-aden", "side": "ming", "kind": "fleet", "label": "Squadron to Aden"},
            {"id": "sq-africa", "side": "ming", "kind": "fleet", "label": "Squadron to Mogadishu"},
            {"id": "hong-squadron", "side": "ming", "kind": "ship", "label": "Ship to Mecca"},
        ],
        features=features,
    )
