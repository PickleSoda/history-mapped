"""The Scramble for Africa, 1881-1914 — map story builder (schema 3, expansion).

Whole-continent replay in eighteen dated steps: colonial claims as one shaded
region per power that grows step by step, the marches and voyages that matter
(Kitchener up the Nile, Marchand to Fashoda, Samori's flight, Menelik to Adwa),
armies of the contending sides and the resistance, and the polities linked with
`show=True` only inside their own dates so the player outlines them from
OpenHistoricalMap.

Anchors: towns from OSM through `places`; battle and siege sites from each
article's Wikidata P625 (Tel el-Kebir, Khartoum, Omdurman, Fashoda/Kodok, Adwa,
Waterberg, Mafeking, Ladysmith). Facts from the Wikipedia articles "Scramble
for Africa", "Battle of Adwa", "Battle of Omdurman", "Fashoda Incident",
"Second Boer War", "Samori Ture", "Maji Maji Rebellion", "Herero uprising",
read through `research`. The shaded areas are schematic hulls around named
places, not borders; every route is a reconstruction.
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
CAIRO = (31.23573, 30.04439)
ALEXANDRIA = (29.89517, 31.19918)
PORT_SAID = (32.3055, 31.26324)
SUEZ = (32.53709, 29.9745)
ISMAILIA = (32.27708, 30.60438)
TEL_EL_KEBIR = (31.9333, 30.6667)      # Wikidata P625
ASWAN = (32.89731, 24.09107)
WADI_HALFA = (31.35074, 21.8005)
ABU_HAMED = (33.32485, 19.53789)
ATBARA = (33.98073, 17.69072)
KHARTOUM = (32.53, 15.61)              # Siege of Khartoum P625
OMDURMAN = (32.47773, 15.64455)
OMDURMAN_BATTLE = (32.52013, 15.75194) # Battle of Omdurman P625
KODOK = (32.10834, 9.8875)             # Fashoda (Kodok), Fashoda Incident P625
# Nile towns (OSM place=city/town through `places`), vertices that keep the march on the river
BENI_SUEF = (31.09826, 29.07298)
MINYA = (30.75706, 28.08933)
ASYUT = (31.18538, 27.18328)
SOHAG = (31.69926, 26.54775)
QENA = (32.71629, 26.15931)
LUXOR = (32.64719, 25.70210)
EDFU = (32.87472, 24.98028)
ABU_SIMBEL = (31.61791, 22.36096)
AKASHA = (30.70847, 21.08296)
KERMA = (30.40910, 19.59310)
DONGOLA = (30.47316, 19.17285)         # taken by Kitchener 21 September 1896
DEBBA = (30.95119, 18.04399)
KORTI = (31.56498, 18.09737)
MEROWE = (31.81717, 18.48120)
BERBER = (33.99257, 18.02632)
SHENDI = (33.43229, 16.68850)
ED_DUEIM = (32.30946, 13.99719)        # White Nile towns, upstream to Fashoda
KOSTI = (32.67251, 13.15219)
JEBELEIN = (32.80883, 12.59499)
RENK = (32.80877, 11.75194)
MELUT = (32.20247, 10.44197)
TUNIS = (10.18578, 36.80021)
ALGIERS = (3.05884, 36.77293)
CONSTANTINE = (6.60843, 36.36416)
ORAN = (-0.6503, 35.70444)
TRIPOLI = (13.17779, 32.89667)
MISRATA = (15.09058, 32.37459)
BENGHAZI = (20.08122, 32.12002)
TOBRUK = (23.96, 32.07738)
TANGIER = (-5.80447, 35.76949)
AGADIR = (-9.58385, 30.42052)
FEZ = (-5.01619, 34.03465)
RABAT = (-6.84089, 34.02185)
MARRAKESH = (-7.98916, 31.62583)
CEUTA = (-5.30414, 35.88836)
TETOUAN = (-5.37581, 35.56966)
MELILLA = (-2.9409, 35.29187)
ALGECIRAS = (-5.4539, 36.1275)         # Algeciras Conference P625
DAKAR = (-17.44794, 14.69342)
SAINT_LOUIS = (-16.50487, 16.02804)
KAYES = (-11.43791, 14.44341)
BAMAKO = (-8.00034, 12.64932)
SIKASSO = (-5.67775, 11.31655)
KONG = (-4.61065, 9.14868)
MAN = (-7.55037, 7.41026)
CONAKRY = (-13.69984, 9.51706)
BISSANDOUGOU = (-9.15093, 9.93702)     # Samorian state P625
TIMBUKTU = (-3.00873, 16.77191)
NIAMEY = (2.10982, 13.52483)
ZINDER = (8.98917, 13.80634)
LAKE_CHAD = (13.8, 13.07)
OUAGADOUGOU = (-1.52709, 12.36819)
ABOMEY = (1.99363, 7.182)
COTONOU = (2.42525, 6.3677)
LAGOS = (3.39418, 6.45506)
ACCRA = (-0.20124, 5.55711)
KUMASI = (-1.62331, 6.69856)
LOME = (1.21583, 6.13042)
DOUALA = (9.7062, 4.04294)
MONROVIA = (-10.80605, 6.32036)
LIBREVILLE = (9.44188, 0.40865)
BRAZZAVILLE = (15.27123, -4.26944)
KINSHASA = (15.34242, -4.3197)
BOMA = (13.05, -5.85)
KISANGANI = (25.20573, 0.5184)
BUNKEYA = (26.96847, -10.39649)
LUBUMBASHI = (27.48263, -11.66423)
BANGUI = (18.58359, 4.36351)
LUANDA = (13.24395, -8.82727)
BENGUELA = (13.40371, -12.579)
KUITO = (16.939, -12.38494)
ZANZIBAR = (39.20743, -6.16649)
DAR = (39.28036, -6.81608)
MOMBASA = (39.66717, -4.05052)
NAIROBI = (36.81728, -1.289)
KAMPALA = (32.58135, 0.31771)
BERBERA = (45.0134, 10.43862)
MOGADISHU = (45.34192, 2.03493)
MASSAWA = (39.4637, 15.60318)
ASMARA = (38.93268, 15.33897)
ADDIS = (38.75243, 9.03581)
ADWA = (38.97333, 14.01889)            # Battle of Adwa P625
LINDI = (39.71373, -9.99892)
SONGEA = (35.64836, -10.67879)
KILWA = (39.41264, -8.74884)
MAHENGE = (36.71867, -8.68375)
IFAKARA = (36.68485, -8.1321)
TABORA = (32.80977, -5.02024)
MWANZA = (32.90144, -2.51969)
KIGALI = (30.11401, -1.95344)
BUJUMBURA = (29.3675, -3.36381)
CAPE_TOWN = (18.41722, -33.92883)
PORT_ELIZABETH = (25.61867, -33.96186)
EAST_LONDON = (27.89986, -33.01916)
DURBAN = (31.00991, -29.86181)
KIMBERLEY = (24.76423, -28.7383)
MAFEKING = (25.633, -25.85)            # Siege of Mafeking P625
LADYSMITH = (29.78083, -28.55917)      # Siege of Ladysmith P625
PRETORIA = (28.18791, -25.74593)
BLOEMFONTEIN = (26.2155, -29.1164)
LOURENCO = (32.57333, -25.96889)
BEIRA = (34.83581, -19.83407)
MOZ_ISLAND = (40.73209, -15.03776)
BULAWAYO = (28.58871, -20.15606)
HARARE = (31.04569, -17.83177)
VICTORIA_FALLS = (25.84768, -17.9229)
WINDHOEK = (17.07727, -22.57761)
SWAKOPMUND = (14.52897, -22.67684)
LUDERITZ = (15.15727, -26.65001)
KEETMANSHOOP = (18.13419, -26.57909)
OKAHANDJA = (16.91282, -21.97923)
WATERBERG = (17.30806, -20.47667)      # Battle of Waterberg P625

# conjectural vertices
GUELEMOU = (-7.9, 7.0)                 # Guélémou, western Ivory Coast: site not placed by the sources
DABAKALA = (-4.42849, 8.36324)         # Samori's base from 1895 (OSM)
BOUNA = (-2.99898, 9.26872)            # OSM
KANKAN = (-9.31752, 10.62484)          # OSM
SIGUIRI = (-9.17515, 11.41953)         # OSM
ITALIAN_CAMP = (39.2, 13.98)           # conjectural: Italian positions in Tigray, east of Adwa
MATUMBI = (38.7, -8.6)                 # Matumbi Hills
HERERO_FLIGHT = (18.6, -20.9)
FR_SUDAN_E = (23.5, 7.0)               # on Marchand's overland leg
FR_SUDAN_E2 = (28.0, 8.2)
KITCHENER_NILE = [CAIRO, BENI_SUEF, MINYA, ASYUT, SOHAG, QENA, LUXOR, EDFU, ASWAN, ABU_SIMBEL, WADI_HALFA,
                  AKASHA, KERMA, DONGOLA, DEBBA, KORTI, MEROWE, ABU_HAMED, BERBER, ATBARA, SHENDI, OMDURMAN]
KITCHENER_FASHODA = [OMDURMAN, ED_DUEIM, KOSTI, JEBELEIN, RENK, MELUT, KODOK]
MARCHAND = [LIBREVILLE, (12.5, -1.5), (14.0, -3.2), BRAZZAVILLE, (16.5, 0.0), (17.5, 2.5), BANGUI, FR_SUDAN_E, FR_SUDAN_E2, KODOK]
SAMORI_FLIGHT = [DABAKALA, (-5.8, 7.9), MAN, GUELEMOU]
MENELIK = [ADDIS, (38.9, 10.8), (39.0, 12.3), (39.0, 13.4), ADWA]
BARATIERI = [ITALIAN_CAMP, ADWA]
BRIT_SA = [CAPE_TOWN, (21.5, -31.0), KIMBERLEY, BLOEMFONTEIN, (27.4, -27.5), PRETORIA]
GERMAN_GSW = [WINDHOEK, (17.1, -21.5), WATERBERG]
HERERO = [OKAHANDJA, WATERBERG, HERERO_FLIGHT]
MAJI = [MATUMBI, (37.8, -8.3), IFAKARA, MAHENGE]
GERMAN_GEA = [DAR, (38.0, -7.8), (37.2, -8.2), MAHENGE]
FR_SOUDAN = [KAYES, (-9.8, 13.6), (-9.0, 12.9), BAMAKO]


def _line(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts)


def _sea(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts, sea=True)


def _hull(*pts, km: float = 40) -> list:
    return hull_region(list(pts), km, max_points=28)


# ── colonial claims: small hulls around the places the sources name ──────────
# France
FR_N = _hull(ORAN, ALGIERS, CONSTANTINE, TUNIS, km=45)
FR_W83 = merge_rings(FR_N, _hull(SAINT_LOUIS, DAKAR, KAYES, BAMAKO, km=40))
FR_W98 = merge_rings(FR_N, _hull(SAINT_LOUIS, DAKAR, KAYES, BAMAKO, km=40), _hull(BAMAKO, BISSANDOUGOU, CONAKRY, km=45),
                     _hull(BAMAKO, SIKASSO, KONG, MAN, km=45), _hull(KAYES, TIMBUKTU, BAMAKO, km=50))
FR_EQ = _hull(LIBREVILLE, BRAZZAVILLE, BANGUI, km=60)
FR_1914 = merge_rings(FR_W98, FR_EQ, _hull(TIMBUKTU, NIAMEY, ZINDER, LAKE_CHAD, km=55),
                      _hull(OUAGADOUGOU, NIAMEY, ABOMEY, COTONOU, km=45), _hull(BANGUI, LAKE_CHAD, km=65),
                      _hull(RABAT, FEZ, MARRAKESH, AGADIR, km=45))
FR_BRAZZA = _hull(LIBREVILLE, BRAZZAVILLE, km=70)
FR_81 = merge_rings(FR_N, FR_BRAZZA)
# Britain
BR_EGYPT = _hull(ALEXANDRIA, PORT_SAID, SUEZ, CAIRO, ASWAN, km=40)
BR_CAPE = _hull(CAPE_TOWN, PORT_ELIZABETH, EAST_LONDON, DURBAN, LADYSMITH, KIMBERLEY, km=40)
BR_BSAC = _hull(BULAWAYO, HARARE, VICTORIA_FALLS, MAFEKING, km=50)
BR_SUDAN = _hull(WADI_HALFA, ABU_HAMED, KHARTOUM, KODOK, km=70)
BR_1914 = merge_rings(BR_EGYPT, BR_CAPE, BR_BSAC, BR_SUDAN, _hull(MOMBASA, NAIROBI, KAMPALA, km=50), _hull(LAGOS, LAKE_CHAD, km=70),
                      _hull(ACCRA, KUMASI, km=60), _hull(BERBERA, (44.06, 9.56), km=70),
                      _hull(MAFEKING, KIMBERLEY, BLOEMFONTEIN, PRETORIA, LADYSMITH, km=50))
BR_1890 = merge_rings(BR_CAPE, BR_BSAC)
BR_1898 = merge_rings(BR_EGYPT, BR_CAPE, BR_BSAC, BR_SUDAN)
# Germany
DE_1885 = merge_rings(_hull(LOME, (1.0, 9.0), km=40), _hull(DOUALA, (14.0, 6.5), (13.5, 10.0), km=45),
                      _hull(SWAKOPMUND, LUDERITZ, WINDHOEK, KEETMANSHOOP, (20.0, -18.0), km=45),
                      _hull(DAR, LINDI, SONGEA, TABORA, MWANZA, KIGALI, BUJUMBURA, km=40))
# Portugal
PT_COAST = merge_rings(_hull(LUANDA, BENGUELA, km=45), _hull(LOURENCO, BEIRA, km=45), _hull(BEIRA, MOZ_ISLAND, km=45))
PT_1902 = merge_rings(_hull(LUANDA, BENGUELA, KUITO, km=110), _hull(LOURENCO, BEIRA, MOZ_ISLAND, km=110))
PT_PINK = _hull(KUITO, HARARE, BEIRA, km=60)
# Belgium / Leopold
CFS_1885 = _hull(BOMA, KINSHASA, KISANGANI, km=100)
CFS_1891 = _hull(BOMA, KINSHASA, KISANGANI, BUNKEYA, LUBUMBASHI, km=90)
# Italy
IT_1890 = merge_rings(_hull(MASSAWA, ASMARA, km=70), _hull(MOGADISHU, (49.8, 8.0), km=70))
IT_1912 = merge_rings(IT_1890, _hull(TRIPOLI, MISRATA, km=40), _hull(BENGHAZI, TOBRUK, km=40))
# Spain
ES_1912 = merge_rings(_hull(CEUTA, TETOUAN, (-5.2, 35.0), km=35), _hull(MELILLA, (-3.5, 34.9), km=35))
# resistance and fronts
MAHDIST = _hull(KHARTOUM, ATBARA, KODOK, km=120)
SAMORI = _hull(BISSANDOUGOU, KANKAN, SIGUIRI, km=60)
SAMORI_1898 = _hull(DABAKALA, KONG, BOUNA, km=60)
BOER_FRONT = _hull(MAFEKING, KIMBERLEY, LADYSMITH, km=45)
HERERO_LAND = _hull(OKAHANDJA, WATERBERG, WINDHOEK, km=50)
NAMA_LAND = _hull(KEETMANSHOOP, LUDERITZ, km=60)
MAJI_LAND = _hull(KILWA, MAHENGE, IFAKARA, SONGEA, LINDI, km=45)
MOROCCO_FRONT = _hull(TANGIER, FEZ, RABAT, km=45)

SIDE_COLORS = {"britain": "#b91c1c", "france": "#1d4ed8", "germany": "#4b5563", "portugal": "#15803d", "belgium": "#ca8a04",
               "italy": "#0e7490", "spain": "#ea580c", "africa": "#6d28d9", "boers": "#a16207"}


CHRONICLE = "adwa-and-the-lion-of-judah-ethiopia-against-empire-and-the-partition-of-africa-c"
CHRONICLE_ENTRIES = {"berlin": 14, "lines-1890": 24, "adwa": 30, "fashoda": 35, "omdurman": 36}


def build() -> dict:
    st = Story()

    def conj() -> None:
        st.s["moves"][-1]["conjectural"] = True

    UK = ("United Kingdom of Great Britain and Ireland", "Q174193")
    FRANCE = ("French Third Republic", "Q70802")
    GERMANY = ("German Empire", "Q43287")
    PORTUGAL = ("Kingdom of Portugal", "Q45670")
    ITALY = ("Kingdom of Italy", "Q172579")

    # 1 ── 1881
    st.step("coasts-and-canal", "A tenth of Africa, and a canal", "1881", """
        By the 1870s Europeans held about a tenth of Africa, nearly all of it close to the sea: Algeria for France,
        the Cape for Britain, Angola and Mozambique for Portugal. The Suez Canal, opened in 1869, made Egypt the hinge of
        Britain's road to India; Britain bought the Khedive's canal shares in 1875, and when Egypt repudiated its debt in
        1879 Britain and France took joint control of its finances. In 1881 the pace changed. France imposed the Treaty
        of Bardo on Tunisia in May, Pierre de Brazza raised the French flag over the new Brazzaville, and in Sudan the
        Mahdi's revolt cut off Egyptian rule.""",
        date=when(1881, 1, end=(1881, 12)), camera={"center": [16.0, 1.0], "zoom": 2.3},
        entities=[ent(*UK, role="held the Cape; bought the canal shares, 1875", show=True), ent(*FRANCE, role="Algeria, Tunisia from 1881", show=True),
                  ent(*PORTUGAL, role="Angola and Mozambique", show=True),
                  ent("Khedivate of Egypt", "Q127861", role="under joint British-French financial control", show=True),
                  ent("Treaty of Bardo", "Q808027", role="Tunisia, May 1881"),
                  ent("Pierre Savorgnan de Brazza", "Q319834", role="founded Brazzaville, 1881"), ent("Mahdist War", "Q31944", role="from 1881")])
    for fid in ("france", "britain-cape", "portugal"):
        st.state(fid, active=True)
    st.state("france", area=FR_81)
    for fid in ("tunis", "algiers", "brazzaville", "cape-town", "luanda", "lourenco", "cairo", "port-said"):
        st.state(fid, active=True)

    # 2 ── 1882–83
    st.step("samori-1882", "Samori meets the French on the Niger", "1882–83", """
        In the far west France was pushing east from Senegal along the Sahel, and ran into Samori Ture, whose Wassoulou
        empire covered north-eastern Guinea and neighbouring lands. In February 1882 he sacked Kiniéran, a town France
        had just declared a protectorate, and fought a French relief column at Samaya on the 26th. His warriors'
        frontal charges were cut down by modern weapons, so he turned to guerrilla tactics and cavalry raids and harried
        the French back to the Niger. In February 1883 they answered by building a fort at Bamako.""",
        date=when(1882, 2, end=(1883, 2)), camera={"center": [-10.0, 12.0], "zoom": 5.0},
        entities=[ent(*FRANCE, role="pushing east from Senegal", show=True), ent("Wassoulou Empire", "Q568712", role="Samori's state", show=True),
                  ent("Samori Touré", "Q469314", role="resisted France from 1882")])
    st.state("france", area=FR_W83)
    st.state("samori-state", active=True)
    for fid in ("dakar", "kayes", "bamako"):
        st.state(fid, active=True)
    st.put("samori", at=offset(BISSANDOUGOU, east=-10_000, north=20_000))
    st.put("french-soudan", start=KAYES, move="march", via=FR_SOUDAN[1:-1], at=offset(BAMAKO, east=-6_000, north=3_000),
           mlabel="to the Niger; Bamako fort, 1883")
    conj()

    # 3 ── 1882
    st.step("egypt-1882", "Britain takes Egypt", "July–September 1882", """
        In 1882 Egypt tipped into crisis: the Khedive Tewfik faced the Mahdist revolt in the south and a rebellion by his
        own army under Ahmed Urabi, and he appealed for British military help. A British force, with troops from India
        among them, beat the Egyptian army at Tel el-Kebir on 13 September. Britain now administered Egypt, though the
        country stayed nominally Ottoman until 1914 and was never made a colony. The occupation was the first great
        move of the scramble, and it fixed British eyes on the Nile.""",
        date=when(1882, 7, end=(1882, 9, 13)), camera={"center": [31.5, 29.0], "zoom": 5.6},
        entities=[ent(*UK, role="occupied Egypt, 1882", show=True), ent("Khedivate of Egypt", "Q127861", role="Khedive Tewfik", show=True),
                  ent("Anglo-Egyptian War", "Q616939", role="July–September 1882"), ent("Battle of Tell El Kebir", "Q1420382", role="13 September 1882")])
    st.state("britain-egypt", active=True)
    st.state("tel-el-kebir", active=True, state="contested")
    st.state("samori-state", active=False)
    st.state("samori-route", active=False)
    st.hide("samori")
    st.hide("french-soudan")
    st.put("british-egypt", at=offset(ISMAILIA, east=-5_000, north=0))
    st.put("british-egypt", move="advance", at=offset(TEL_EL_KEBIR, east=-4_000, north=-3_000), state="engaged", mlabel="Ismailia to Tel el-Kebir")
    conj()

    # 4 ── 1884–85
    st.step("khartoum", "Khartoum and the Mahdist state", "March 1884 – January 1885", """
        The Egyptian army could not put down the Mahdist revolt. Muhammad Ahmad, who called himself the Mahdi, had cut
        Egyptian authority in Sudan from 1881, and Britain, now answerable for Egypt, was drawn into what became the
        Mahdist War. Rather than send an army, Britain made General Charles Gordon Governor-General of Sudan with orders
        to evacuate Khartoum; he fortified the city instead and was besieged there from 13 March 1884. On 26 January
        1885, as a British relief column approached, a Mahdist army took the city and killed him and the garrison. The
        Mahdi founded a religious state, and the Mahdists held Sudan until 1898.""",
        date=when(1884, 3, end=(1885, 1, 26)), camera={"center": [32.5, 18.0], "zoom": 5.0},
        entities=[ent(*UK, role="Egypt's occupier", show=True), ent("Siege of Khartoum", "Q815159", role="13 March 1884 – 26 January 1885"),
                  ent("Charles George Gordon", "Q310035", role="killed at Khartoum"), ent("Muhammad Ahmad", "Q298678", role="the Mahdi"),
                  ent("Mahdist War", "Q31944", role="1881–99")])
    st.state("tel-el-kebir", active=False)
    st.state("mahdist-state", active=True)
    st.state("khartoum", active=True, state="contested")
    st.state("khartoum-siege", active=True)
    st.hide("british-egypt")
    st.put("gordon", at=offset(KHARTOUM, east=-3_000, north=0), state="engaged")
    st.put("mahdists", at=offset(KHARTOUM, east=-45_000, north=10_000))
    st.put("mahdists", move="attack", at=offset(KHARTOUM, east=8_000, north=-6_000), mlabel="Khartoum taken, 26 January 1885")
    st.put("gordon", state="destroyed")

    # 5 ── Nov 1884 – Feb 1885
    st.step("berlin", "The Berlin Conference", "15 November 1884 – 26 February 1885", """
        In 1884 Bismarck gathered the powers in Berlin. Their main concern was to keep the Europeans out of war with
        one another as they divided the continent. The conference put the area along the Congo River under Leopold II
        as a neutral zone of free trade and navigation, and laid down that no territory could be claimed without
        effective occupation and notice to the other powers, turning informal economic penetration into systematic
        political control. In 1884 Germany declared Togoland, Kamerun and South West Africa under its protection; East
        Africa followed in 1885, and in 1886 Germany and Britain divided between them the mainland claimed by the sultan
        of Zanzibar.""",
        date=when(1884, 11, 15, end=(1885, 2, 26)), camera={"center": [18.0, 0.0], "zoom": 3.4},
        entities=[ent(*GERMANY, role="took four colonies, 1884–85", show=True), ent(*UK, show=True), ent(*FRANCE, show=True), ent(*PORTUGAL, show=True),
                  ent("Berlin Conference", "Q13582", role="15 November 1884 – 26 February 1885"), ent("Otto von Bismarck", "Q8442", role="convened it"),
                  ent("Leopold II", "Q12967", role="given the Congo basin"), ent("Kamerun", "Q668294", role="from 1884"),
                  ent("German South West Africa", "Q153665", role="from 1884"), ent("German East Africa", "Q153963", role="from 1885")])
    st.state("mahdist-state", active=True)
    st.state("khartoum-siege", active=False)
    st.state("khartoum", state=None)
    st.hide("gordon")
    st.hide("mahdists")
    st.state("germany", active=True)
    for fid in ("dar", "windhoek"):
        st.state(fid, active=True)
    st.note(offset(ZANZIBAR, east=50_000, north=120_000), "Zanzibar's mainland divided by Germany and Britain, 1886", "event")

    # 6 ── 1885–1908
    st.step("congo", "Leopold's Congo", "1885–1908", """
        Leopold II treated the Congo as a private estate. Henry Morton Stanley made treaties with river chiefs on his
        behalf, and the Free State was recognised after Berlin. By 1890 it held the river between Leopoldville and
        Stanleyville. Then Leopold and Cecil Rhodes raced for Katanga: Rhodes's two expeditions failed, and when the
        king Msiri refused Leopold's Stairs expedition he was shot, which brought the state to 2.3 million square
        kilometres, seventy-five times Belgium. Its regime of forced labour and mass killing became an international
        scandal. Violence, famine, disease and falling births cut the population; estimates of the loss run from a
        fall of 1.2 to 1.5 million in recent demographic research to the 10 million given by Adam Hochschild. Belgium annexed the colony in 1908.""",
        date=when(1885, 7, end=(1908, 8, 20)), camera={"center": [22.0, -3.0], "zoom": 4.3},
        entities=[ent("Congo Free State", "Q76048", role="1885–1908", show=True), ent("Leopold II", "Q12967", role="its sovereign"),
                  ent("Henry Morton Stanley", "Q171421", role="made treaties for Leopold"), ent("Cecil Rhodes", "Q19825", role="rival for Katanga")])
    st.state("congo-free-state", active=True)
    for fid in ("kinshasa", "boma", "kisangani", "katanga"):
        st.state(fid, active=True)
    st.state("germany", active=True)
    st.note(offset(BUNKEYA, east=0, north=-200_000), "Msiri shot, his head put on a pole", "death")

    # 7 ── 1890
    st.step("lines-1890", "Lines drawn on paper", "1890", """
        In 1890 the powers settled part of their rivalry in treaties. On 11 January Britain gave Portugal an ultimatum
        that forced it to withdraw from the belt of land it claimed between Angola and Mozambique, and the outrage in
        Lisbon shaped what followed. On 1 July the Heligoland-Zanzibar Treaty, in which Germany recognised British
        authority in Zanzibar, made the island a British protectorate. Britain and France agreed that France would
        recognise that protectorate, while Britain accepted French claims to Madagascar and a French sphere in North
        Africa down to the region of Sokoto. In the south Rhodes's company sent a pioneer column north through
        Matabeleland into Mashonaland.""",
        date=when(1890, 1, end=(1890, 7)), camera={"center": [27.0, -9.0], "zoom": 3.6},
        entities=[ent(*UK, role="ultimatum to Portugal, 11 January", show=True), ent(*PORTUGAL, role="forced to yield", show=True),
                  ent(*FRANCE, show=True), ent(*GERMANY, show=True),
                  ent("1890 British Ultimatum", "Q3320778", role="11 January 1890"), ent("Heligoland-Zanzibar Treaty", "Q705537", role="1 July 1890"),
                  ent("Cecil Rhodes", "Q19825", role="sent the Pioneer Column")])
    st.state("britain-south", active=True, area=BR_1890)
    st.state("portugal-pink", active=True)
    st.state("antananarivo", active=True)
    st.state("zanzibar", active=True)
    st.state("congo-free-state", active=True)
    st.note(offset(KUITO, east=250_000, north=-200_000), "Portugal's claimed land bridge", "label")

    # 8 ── 1890–1902
    st.step("portugal-occupies", "Portugal turns claims into occupation", "1890–1902", """
        Stung by the ultimatum and by recession at home, Portugal set out to turn old coastal claims into occupied
        ground. In 1890 an officer annexed Viye in Angola, whose king had humiliated the explorer Silva Porto. In
        Mozambique the emperor Gungunhana of Gaza, who had been scheming with Rhodes, was overthrown in a swift campaign
        planned by António Enes. João de Azevedo Coutinho then cleared the Zambezi valley and closed the work with the
        Barue campaign of 1902, which used some 1,000 soldiers and 15,000 African auxiliaries.""",
        date=when(1890, end=(1902,)), camera={"center": [27.0, -15.0], "zoom": 4.2},
        entities=[ent(*PORTUGAL, role="occupied Angola and Mozambique", show=True), ent(*UK, show=True)])
    st.state("portugal", area=PT_1902)
    st.state("portugal-pink", active=False)
    st.state("antananarivo", active=False)
    st.state("kuito", active=True)
    st.note(offset(BEIRA, east=0, north=250_000), "Gaza overthrown; the Zambezi cleared", "event")

    # 9 ── 1896
    st.step("adwa", "Adwa: Ethiopia stays free", "1 March 1896", """
        Italy had proclaimed Eritrea on the Red Sea after 1889 and held part of Somaliland to the south, and it wanted
        a protectorate over the Ethiopian empire between them, on its own reading of the Treaty of Wuchale. Menelik II
        mobilised a very large army, 73,000 to over 100,000 men, mostly armed with French and Russian rifles. On
        1 March General Baratieri, pressed by Rome, sent his columns from their positions in Tigray against the camp
        near Adwa; they lost touch with one another and were overwhelmed, with some 6,000 Italian and colonial troops
        killed. The Treaty of Addis Ababa recognised Ethiopian independence.""",
        date=when(1896, 3, 1), camera={"center": [39.5, 12.5], "zoom": 5.6},
        entities=[ent(*ITALY, role="proclaimed Eritrea; beaten", show=True), ent("Ethiopian Empire", "Q207521", role="Menelik II", show=True),
                  ent("Battle of Adwa", "Q302519", role="1 March 1896"), ent("First Italo-Ethiopian War", "Q989115", role="1895–96"),
                  ent("Menelik II", "Q244748", role="emperor of Ethiopia")])
    st.state("italy", active=True)
    st.state("adwa-site", active=True, state="contested")
    for fid in ("asmara", "addis-ababa", "kuito"):
        st.state(fid, active=(fid != "kuito"))
    st.state("kuito", active=False)
    st.put("menelik", at=offset(ADDIS, east=0, north=40_000))
    st.put("menelik", move="march", via=MENELIK[1:-1], at=offset(ADWA, east=3_000, north=-3_000), state="engaged", mlabel="73,000 to over 100,000 men")
    conj()
    st.put("baratieri", at=ITALIAN_CAMP)
    st.put("baratieri", move="advance", via=BARATIERI[1:-1], at=offset(ADWA, east=-5_000, north=5_000), state="routed",
           mlabel="from the Italian positions in Tigray")
    conj()
    st.note(offset(ADWA, east=30_000, north=-25_000), "Some 6,000 Italian and colonial troops killed", "death")

    # 10 ── 1898 (Samori)
    st.step("samori-1898", "Samori's last march", "May–September 1898", """
        War between France and Samori, now based in the east at Dabakala, had flared again in August 1897,
        when a French column was destroyed outside Bouna. The fall of Sikasso, the capital of his enemy Kenedougou, on
        1 May 1898 freed the French for a concentrated assault. Samori turned towards Liberia, but a march through
        the mountains of western Ivory Coast, among hostile peoples and under attack from the colonial
        columns, became a disaster in which thousands starved. On 29 September Captain Henri Gouraud, helped by
        deserters, surprised his camp at Guelemou and took him without a fight. He was sentenced to exile in December and
        died in 1900.""",
        date=when(1898, 5, end=(1898, 9, 29)), camera={"center": [-7.5, 10.0], "zoom": 5.6},
        entities=[ent(*FRANCE, show=True), ent("Wassoulou Empire", "Q568712", role="ended 29 September 1898", show=True),
                  ent("Samori Touré", "Q469314", role="captured at Guelemou")])
    st.state("france", area=FR_W98)
    st.state("samori-state", active=True, area=SAMORI_1898, label="Samori's second empire")
    st.state("adwa-site", state=None)
    st.state("asmara", active=False)
    st.state("addis-ababa", active=False)
    st.state("samori-route", active=True, line=_line(SAMORI_FLIGHT))
    st.hide("menelik")
    st.hide("baratieri")
    st.state("sikasso", active=True, state="captured", held_by="france", label="Sikasso (fell 1 May 1898)")
    st.put("samori", start=offset(DABAKALA, east=-10_000, north=10_000), move="march", via=SAMORI_FLIGHT[1:-1], at=offset(GUELEMOU, east=3_000, north=3_000),
           state="captured", by="france", mlabel="flight towards Liberia")
    conj()
    st.put("gouraud", at=offset(GUELEMOU, east=40_000, north=25_000))
    st.put("gouraud", move="attack", at=offset(GUELEMOU, east=-5_000, north=-4_000), mlabel="Guelemou, 29 September")
    conj()

    # 11 ── 2 Sept 1898
    st.step("omdurman", "Omdurman", "2 September 1898", """
        Britain had decided in 1896 to reconquer Sudan, to protect its interests, the Suez Canal above all, and to
        suppress the slave trade; its commander Kitchener also sought revenge for Gordon. His British-Egyptian army
        marched up the Nile with a flotilla of gunboats, beat the Mahdists at the Atbara in April 1898 and met the
        Khalifa Abdallahi's army at Kerreri, north of Omdurman, on 2 September. Some 35,000 to 50,000 Sudanese attacked
        in a disastrous series of charges against lines armed with modern rifles, machine guns and artillery; the 21st
        Lancers, with Winston Churchill among them, charged another force on the British right. A year later the last Mahdist forces were beaten and the
        Anglo-Egyptian Sudan was set up.""",
        date=when(1898, 9, 2), camera={"center": [32.6, 21.0], "zoom": 4.8},
        entities=[ent(*UK, role="Kitchener's reconquest", show=True), ent("Mahdist Sudan", "Q3125368", role="the Khalifa's state", show=True),
                  ent("Battle of Omdurman", "Q1137302", role="2 September 1898"), ent("Horatio Herbert Kitchener", "Q216129", role="commander"),
                  ent("Khalifa Abdallahi ibn Muhammad", "Q307678", role="led the Mahdists")])
    st.state("samori-state", active=False)
    st.state("samori-route", active=False)
    st.state("sikasso", active=False)
    st.hide("samori")
    st.hide("gouraud")
    st.state("mahdist-state", active=True)
    st.state("kitchener-route", active=True, line=_line(KITCHENER_NILE))
    st.state("omdurman-site", active=True, state="contested")
    st.state("khartoum", active=True)
    st.put("kitchener", at=CAIRO)
    st.put("kitchener", move="march", via=KITCHENER_NILE[1:-1], at=offset(OMDURMAN_BATTLE, east=-5_000, north=-6_000), state="engaged", mlabel="up the Nile")
    conj()
    st.put("mahdists", start=offset(OMDURMAN, east=-35_000, north=30_000), move="attack", at=offset(OMDURMAN_BATTLE, east=-12_000, north=14_000), state="routed")

    # 12 ── Fashoda
    st.step("fashoda", "Fashoda", "September–November 1898", """
        France wanted a belt of territory across Africa, and sent an expedition to Fashoda on the White Nile to win the
        Upper Nile and shut Britain out of Sudan. Captain Jean-Baptiste Marchand reached Libreville in June 1896 with
        120 African soldiers and a dozen French officers and staff, steamed up the Ubangi, hauled a steel boat overland
        and reached Fashoda on 10 July 1898. After Omdurman Kitchener went up the river to meet him, with 1,500 men
        against his 132. The meeting was friendly, but in Europe it brought a war scare. Under heavy pressure France
        withdrew in November, leaving the area under Anglo-Egyptian control.""",
        date=when(1898, 9, 18, end=(1898, 11, 3)), camera={"center": [28.0, 9.0], "zoom": 4.4},
        entities=[ent(*FRANCE, role="Marchand's mission", show=True), ent(*UK, role="held the Nile", show=True),
                  ent("Fashoda Incident", "Q722699", role="10 July – 3 November 1898"),
                  ent("Jean-Baptiste Marchand", "Q947371", role="led the French mission"), ent("Horatio Herbert Kitchener", "Q216129", role="met him at Fashoda")])
    st.state("omdurman-site", state=None)
    st.state("mahdist-state", active=False)
    st.state("britain-sudan", active=True)
    st.state("france-eq", active=True)
    st.state("marchand-route", active=True, line=_line(MARCHAND))
    st.state("fashoda-site", active=True, state="contested")
    st.state("kitchener-route", line=_line(KITCHENER_NILE, KITCHENER_FASHODA))
    st.hide("mahdists")
    st.put("kitchener", move="sail", via=KITCHENER_FASHODA[1:-1], at=offset(KODOK, east=6_000, north=-4_000), state="ready", mlabel="1,500 men")
    conj()
    st.put("marchand", at=offset(LIBREVILLE, east=0, north=-20_000))
    st.put("marchand", move="march", via=MARCHAND[1:-1], at=offset(KODOK, east=-4_000, north=3_000), mlabel="132 men; Libreville to Fashoda")
    conj()

    # 13 ── Boer War
    st.step("boer-war", "The Second Boer War", "October 1899 – May 1902", """
        Gold on the Witwatersrand and a quarrel over the rights of British newcomers led to war between Britain and the
        two Boer republics. In the first phase the Boers struck into Natal and the Cape and besieged Ladysmith, Mafeking
        and Kimberley, winning battles at Stormberg, Magersfontein, Colenso and Spion Kop. Then Lord Roberts and
        Kitchener took command of a force of 180,000, relieved the towns and invaded the republics. The Boers fought on as
        guerrillas until the peace of 31 May 1902, when both republics were absorbed into the British Empire.""",
        date=when(1899, 10, 11, end=(1902, 5, 31)), camera={"center": [27.0, -28.5], "zoom": 5.3},
        entities=[ent(*UK, role="victor", show=True), ent("Orange Free State", "Q218023", role="to 1902", show=True),
                  ent("South African Republic", "Q550374", role="to 1902", show=True), ent("Second Boer War", "Q215112", role="1899–1902"),
                  ent("Siege of Mafeking", "Q2090584", role="13 October 1899 – 17 May 1900"), ent("Siege of Ladysmith", "Q2543997", role="2 November 1899 – 28 February 1900")])
    st.state("fashoda-site", state=None)
    st.state("france-eq", active=True)
    st.state("marchand-route", active=False)
    st.state("kitchener-route", active=False)
    st.hide("kitchener")
    st.hide("marchand")
    st.state("boer-front", active=True)
    for fid in ("mafeking", "ladysmith", "kimberley", "pretoria"):
        st.state(fid, active=True, state="contested") if fid in ("mafeking", "ladysmith") else st.state(fid, active=True)
    st.state("british-route", active=True, line=_line(BRIT_SA))
    st.put("boers", at=offset(PRETORIA, east=0, north=-15_000))
    st.put("boers", move="attack", via=[(27.3, -26.8), (28.5, -27.6)], at=offset(LADYSMITH, east=-12_000, north=8_000), mlabel="1899: invasion of Natal and the Cape")
    conj()
    st.put("brit-sa", at=offset(CAPE_TOWN, east=0, north=10_000))
    st.put("brit-sa", move="advance", via=BRIT_SA[1:-1], at=offset(PRETORIA, east=-6_000, north=-5_000), mlabel="1900: Roberts and Kitchener")
    conj()

    # 14 ── Herero
    st.step("herero-nama", "The Herero and Nama war", "1904–1908", """
        In German South West Africa the Herero rose on 12 January 1904 with some 8,000 warriors, killing between 123 and
        160 Germans, mostly farmers and traders, and blockading Windhoek, Okahandja and other places. Germany sent
        troops, and Wilhelm II gave command to General Lothar von Trotha, who beat the Herero at Waterberg on
        11 August. Most escaped east into the Omaheke desert; von Trotha ordered their pursuit there, and on 2 October
        he ordered that any Herero found within German borders be shot. The Nama had also rebelled. German efforts to
        clear the bush of civilians became a genocide: by 1908 tens of thousands of Herero and Nama had been killed,
        starved, died of thirst or been worked to death in camps such as Shark Island.""",
        date=when(1904, 1, 12, end=(1908,)), camera={"center": [17.5, -23.0], "zoom": 5.6},
        entities=[ent(*GERMANY, role="colonial power", show=True), ent("Herero and Nama rebellion", "Q16512674", role="1904–1908"),
                  ent("Battle of Waterberg", "Q178842", role="11 August 1904"), ent("Samuel Maharero", "Q520226", role="Herero chief"),
                  ent("Hendrik Witbooi", "Q705564", role="Nama leader"), ent("Lothar von Trotha", "Q65898", role="German commander"),
                  ent("Herero", "Q170088", role="people"), ent("Nama", "Q694525", role="people")])
    st.state("boer-front", active=False)
    st.state("british-route", active=False)
    st.state("britain-boer", active=True)
    st.hide("boers")
    st.hide("brit-sa")
    for fid in ("mafeking", "ladysmith", "kimberley", "pretoria"):
        st.state(fid, active=False)
    st.state("herero-land", active=True)
    st.state("nama-land", active=True)
    st.state("waterberg-site", active=True, state="contested")
    st.state("herero-route", active=True, line=_line(HERERO))
    st.put("herero", at=offset(OKAHANDJA, east=0, north=8_000))
    st.put("herero", move="retreat", via=HERERO[1:-1], at=offset(HERERO_FLIGHT, east=0, north=0), mlabel="east from Waterberg into the Omaheke")
    conj()
    st.put("german-gsw", at=offset(WINDHOEK, east=0, north=8_000))
    st.put("german-gsw", move="advance", via=GERMAN_GSW[1:-1], at=offset(WATERBERG, east=-12_000, north=-6_000), mlabel="von Trotha's force")
    conj()
    st.note(offset(LUDERITZ, east=40_000, north=40_000), "Shark Island camp", "label")

    # 15 ── First Moroccan crisis
    st.step("morocco-1905", "Morocco: the Tangier crisis", "March 1905 – May 1906", """
        Morocco, still independent, became a stage for the rivalry of the powers. On 31 March 1905 Kaiser Wilhelm II
        landed at Tangier and spoke for Moroccan independence, challenging French influence that Britain and Spain had
        accepted the year before. The crisis peaked in mid-June, when the French foreign minister Théophile Delcassé
        was forced out, but by July Germany was becoming isolated and France agreed to a conference. At the Algeciras
        Conference, which met from January to April 1906, Germany found only Austria-Hungary on its side; the
        agreement it accepted left France in control of the key areas and drew Britain and France closer together.""",
        date=when(1905, 3, 31, end=(1906, 5, 31)), camera={"center": [-6.0, 33.5], "zoom": 5.6},
        entities=[ent(*FRANCE, role="held its position", show=True), ent(*GERMANY, role="challenged it", show=True), ent("Spain", "Q29", role="Algeciras host; backed France", show=True),
                  ent("Algeciras Conference", "Q163573", role="January–April 1906")])
    st.state("herero-land", active=False)
    st.state("nama-land", active=False)
    st.state("waterberg-site", state=None)
    st.state("herero-route", active=False)
    st.hide("herero")
    st.hide("german-gsw")
    st.state("morocco-front", active=True)
    for fid in ("tangier", "rabat"):
        st.state(fid, active=True)
    st.put("kaiser-visit", at=offset(TANGIER, east=-15_000, north=15_000))

    # 16 ── Maji Maji
    st.step("maji-maji", "The Maji Maji rising", "July 1905 – August 1907", """
        In German East Africa the order to grow cotton for export provoked a rising across the south. The medium
        Kinjikitile Ngwale gave out a water medicine, maji, said to turn bullets to water. Matumbi villagers destroyed a
        cotton plot on 31 July 1905, Ngindo, Yao and others joined, and the rebels overran the garrison at Ifakara
        on 16 August before failing at Mahenge. The Ngoni joined the revolt, but on 21 October German troops with
        machine guns attacked their camp and they fell back. Governor von Götzen then waged a scorched-earth campaign;
        tens or even hundreds of thousands of people died in the war, overwhelmingly from famine.""",
        date=when(1905, 7, end=(1907, 8)), camera={"center": [37.5, -8.5], "zoom": 5.6},
        entities=[ent(*GERMANY, role="colonial power", show=True), ent("Maji Maji Rebellion", "Q705553", role="1905–1907"),
                  ent("German East Africa", "Q153963", role="the colony"), ent("Kinjikitile Ngwale", "Q876815", role="spirit medium"),
                  ent("Gustav Adolf von Götzen", "Q66695", role="governor")])
    st.state("morocco-front", active=False)
    st.hide("kaiser-visit")
    st.state("maji-land", active=True)
    st.state("maji-route", active=True, line=_line(MAJI))
    st.put("maji", at=offset(MATUMBI, east=0, north=0))
    st.put("maji", move="advance", via=MAJI[1:-1], at=offset(MAHENGE, east=-6_000, north=5_000), mlabel="from the Matumbi Hills")
    conj()
    st.put("german-gea", at=offset(DAR, east=-4_000, north=0))
    st.put("german-gea", move="advance", via=GERMAN_GEA[1:-1], at=offset(MAHENGE, east=6_000, north=-4_000), mlabel="reinforcements")
    conj()

    # 17 ── 1911–12
    st.step("agadir-libya", "Agadir and Libya", "July 1911 – October 1912", """
        In July 1911 Germany sent the gunboat Panther to Agadir, to press its claim to compensation for accepting French
        control of Morocco. Britain wrongly feared a German naval base. In November a deal gave Germany a slice of
        French Middle Congo, and on 30 March 1912 France and Spain made Morocco a protectorate. Meanwhile Italy, at war
        with the Ottoman Empire from 29 September 1911 to October 1912, took Tripolitania and Cyrenaica, which
        became Italian Libya.""",
        date=when(1911, 7, end=(1912, 10, 18)), camera={"center": [6.0, 31.5], "zoom": 4.3},
        entities=[ent(*FRANCE, role="protectorate over Morocco, 1912", show=True), ent("Spain", "Q29", role="protectorate in Morocco, 1912", show=True),
                  ent(*ITALY, role="took Libya", show=True), ent(*GERMANY, role="won part of Middle Congo", show=True),
                  ent("Agadir Crisis", "Q164771", role="1911"), ent("Italo-Turkish War", "Q203824", role="1911–12")])
    st.state("maji-land", active=False)
    st.state("maji-route", active=False)
    st.hide("maji")
    st.hide("german-gea")
    st.state("france", area=merge_rings(FR_W98, FR_EQ, _hull(RABAT, FEZ, MARRAKESH, AGADIR, km=45)))
    st.state("spain", active=True)
    st.state("italy", active=True, area=IT_1912)
    st.state("tripoli", active=True)
    st.put("panther", at=offset(AGADIR, east=-12_000, north=4_000))

    # 18 ── 1914
    st.step("map-1914", "Africa in 1914", "1914", """
        By 1914 only Ethiopia and Liberia remained outside European control. Ethiopia had beaten Italy at Adwa, and
        Liberia, founded by the American Colonization Society for freed slaves and seen by the powers as an American
        concern, kept its independence. Belgium had taken over the Congo from Leopold in 1908. In 1914 Egypt became a
        British protectorate. In the Horn the Dervish state of
        Mohammed Abdullah Hassan still defied Britain, Italy and Ethiopia, and Portugal's wars of pacification
        continued into the 1910s. Italy would not occupy Ethiopia until 1936.""",
        date=when(1914), camera={"center": [16.0, 1.0], "zoom": 2.3},
        entities=[ent(*UK, show=True), ent(*FRANCE, show=True), ent(*GERMANY, show=True), ent("Belgium", "Q31", role="took over the Congo, 1908", show=True),
                  ent(*ITALY, show=True), ent("Spain", "Q29", show=True), ent("Ethiopian Empire", "Q207521", role="independent", show=True),
                  ent("Liberia", "Q1014", role="independent", show=True), ent("Scramble for Africa", "Q179848", role="1881–1914")])
    for fid in ("morocco-front", "boer-front"):
        st.state(fid, active=False)
    st.state("tripoli", active=True)
    st.state("france", area=FR_1914)
    st.state("britain-south", active=True, area=BR_1914, label="British Africa, schematic")
    st.state("britain-sudan", active=False)
    st.state("britain-egypt", active=False)
    st.state("britain-boer", active=False)
    st.state("portugal", area=PT_1902)
    st.state("congo-free-state", label="Belgian Congo, from 1908")
    st.state("monrovia", active=True)
    st.state("addis-ababa", active=True)
    st.hide("panther")

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "city", "label": label, "at": list(at), "side": side, "active": False, **extra}

    def site(fid: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("cairo", CAIRO, "Cairo", "britain"), city("port-said", PORT_SAID, "Port Said (Suez Canal, 1869)", "britain"),
        city("tunis", TUNIS, "Tunis", "france"), city("algiers", ALGIERS, "Algiers", "france"),
        city("brazzaville", BRAZZAVILLE, "Brazzaville", "france"), city("cape-town", CAPE_TOWN, "Cape Town", "britain"),
        city("luanda", LUANDA, "Luanda", "portugal"), city("lourenco", LOURENCO, "Lourenço Marques", "portugal"),
        city("dakar", DAKAR, "Dakar", "france"), city("kayes", KAYES, "Kayes", "france"), city("bamako", BAMAKO, "Bamako (French fort, 1883)", "france"),
        city("sikasso", SIKASSO, "Sikasso", "france"), city("khartoum", KHARTOUM, "Khartoum", "africa"),
        city("dar", DAR, "Dar es Salaam", "germany"), city("windhoek", WINDHOEK, "Windhoek", "germany"), city("zanzibar", ZANZIBAR, "Zanzibar", "britain"),
        city("kinshasa", KINSHASA, "Leopoldville", "belgium"), city("boma", BOMA, "Boma", "belgium"),
        city("kisangani", KISANGANI, "Stanleyville", "belgium"), city("katanga", BUNKEYA, "Katanga (Msiri's capital)", "belgium"),
        city("antananarivo", (47.52558, -18.91001), "Madagascar (French claim recognised 1890)", "france"),
        city("kuito", KUITO, "Viye (annexed 1890)", "portugal"),
        city("asmara", ASMARA, "Asmara", "italy"), city("addis-ababa", ADDIS, "Addis Ababa", "africa"),
        city("kimberley", KIMBERLEY, "Kimberley", "britain"), city("pretoria", PRETORIA, "Pretoria", "boers"),
        city("tangier", TANGIER, "Tangier", "africa"), city("rabat", RABAT, "Rabat", "africa"),
        city("tripoli", TRIPOLI, "Tripoli", "italy"),
        city("monrovia", MONROVIA, "Monrovia", "africa", entity=ent("Liberia", "Q1014")),
        site("tel-el-kebir", TEL_EL_KEBIR, "Tel el-Kebir, 1882", "Battle of Tell El Kebir", "Q1420382"),
        site("khartoum-siege", KHARTOUM, "Siege of Khartoum, 1884–85", "Siege of Khartoum", "Q815159"),
        site("adwa-site", ADWA, "Adwa, 1896", "Battle of Adwa", "Q302519"),
        site("omdurman-site", OMDURMAN_BATTLE, "Omdurman, 1898", "Battle of Omdurman", "Q1137302"),
        site("fashoda-site", KODOK, "Fashoda, 1898", "Fashoda Incident", "Q722699"),
        site("mafeking", MAFEKING, "Mafeking (besieged 1899–1900)", "Siege of Mafeking", "Q2090584"),
        site("ladysmith", LADYSMITH, "Ladysmith (besieged 1899–1900)", "Siege of Ladysmith", "Q2543997"),
        site("waterberg-site", WATERBERG, "Waterberg, 1904", "Battle of Waterberg", "Q178842"),
        region("france", "extent", "French claims", "france", FR_81),
        region("britain-cape", "extent", "British Cape and Natal", "britain", BR_CAPE),
        region("portugal", "extent", "Portuguese Angola and Mozambique", "portugal", PT_COAST),
        region("samori-state", "extent", "Samori's Wassoulou empire", "africa", SAMORI),
        region("britain-egypt", "extent", "British-occupied Egypt", "britain", BR_EGYPT),
        region("mahdist-state", "extent", "Mahdist state", "africa", MAHDIST),
        region("germany", "extent", "German colonies, 1884–85", "germany", DE_1885),
        region("congo-free-state", "extent", "Congo Free State", "belgium", CFS_1891),
        region("britain-south", "extent", "British South Africa and Rhodesia", "britain", BR_1890),
        region("portugal-pink", "influence", "Portugal's claimed land bridge", "portugal", PT_PINK),
        region("italy", "extent", "Italian Eritrea and Somaliland", "italy", IT_1890),
        region("britain-sudan", "extent", "Anglo-Egyptian Sudan", "britain", BR_SUDAN),
        region("france-eq", "extent", "French Equatorial claims", "france", FR_EQ),
        region("boer-front", "front", "Boer offensive and sieges, 1899–1900", "boers", BOER_FRONT),
        region("britain-boer", "extent", "Boer republics absorbed, 1902", "britain", _hull(MAFEKING, PRETORIA, BLOEMFONTEIN, LADYSMITH, km=60)),
        region("herero-land", "affected", "Herero lands", "africa", HERERO_LAND),
        region("nama-land", "affected", "Nama lands", "africa", NAMA_LAND),
        region("morocco-front", "front", "Morocco in contest", "france", MOROCCO_FRONT),
        region("maji-land", "affected", "Maji Maji rising", "africa", MAJI_LAND),
        region("spain", "extent", "Spanish Morocco", "spain", ES_1912),
        march("samori-route", "Samori's flight, 1898", "africa", _line([BISSANDOUGOU, (-9.4, 11.2)])),
        march("kitchener-route", "Kitchener's advance, 1896–98", "britain", _line(KITCHENER_NILE)),
        march("marchand-route", "Marchand's mission, 1896–98", "france", _line(MARCHAND)),
        march("british-route", "British advance on Pretoria, 1900", "britain", _line(BRIT_SA)),
        march("herero-route", "Herero retreat, 1904", "africa", _line(HERERO)),
        march("maji-route", "Maji Maji advance, 1905", "africa", _line(MAJI)),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        chronicle={"slug": CHRONICLE},
        slug="scramble-for-africa",
        kind="expansion",
        entity={"name": "Scramble for Africa", "wikidata": "Q179848"},
        title="The Scramble for Africa, 1881–1914",
        date_label="1881–1914",
        year=1881,
        period={"start": {"year": 1881}, "end": {"year": 1914}},
        camera={"center": [16.0, 1.0], "zoom": 2.3},
        intro=(
            "In the 1870s Europeans held about a tenth of Africa, nearly all of it near the coast. Within a generation seven "
            "powers, Belgium, France, Germany, Italy, Portugal, Spain and Britain, divided almost the whole continent, driven by "
            "the Second Industrial Revolution, by strategic rivalry and by national pride. Britain's occupation of Egypt in "
            "1882 and Leopold II's acquisition of the Congo were the first great moves, the Berlin Conference of 1884-85 set "
            "the rules, and after them came conquest by gunboat, rifle and machine gun. Africans fought back, from the Mahdist "
            "state and Samori Ture to the Herero, the Nama and the Maji Maji, and Ethiopia beat Italy at Adwa. By 1914 only "
            "Ethiopia and Liberia remained outside European control."
        ),
        outcome="By 1914 almost all of Africa was under European rule, with only Ethiopia and Liberia independent; resistance cost many lives, and Europe's own rivalries brought a war scare at Fashoda and talk of war over Agadir.",
        uncertainty=(
            "Shaded regions are hulls around named towns, not borders: claims overlapped and often rested on treaties "
            "without occupation, and the 1914 picture omits several colonies. All routes are reconstructions; Guelemou's "
            "position is approximate. Dates differ: the Fashoda crisis runs from Marchand's arrival on 10 July 1898, and "
            "Kitchener's gunboats arrived on 18 September or Kitchener on the 19th; Belgium annexed the Congo on 20 August "
            "or 15 November 1908; the Algeciras Conference closed on 7 April 1906, but one account dates the agreement to "
            "31 May. The Dervish state (to 1920), the Mbunda Kingdom (to 1917) and Egba (to 1914) also stayed outside "
            "European control. Death tolls are estimates. Congo: a population fall of 1.2 to 1.5 million (recent "
            "demography), three million (Casement Report), at least five million (Forbath), up to eight million, or ten "
            "million (Hochschild and Vansina, who later revised his view), with disease, famine and fewer births among the "
            "causes. South West Africa: up to 65,000 Herero and 10,000 Nama, or 24,000 to 100,000 Herero, or 34,000 to "
            "110,000 Africans in all. Maji Maji: 75,000 to 300,000. Adwa: 6,133 Italian and colonial dead (George Berkeley) or 5,900 (Richard Caulk). One "
            "account has the Herero trapped in the Namib Desert rather than the Omaheke. A 2024 study found the Berlin "
            "Conference set only the Congo region's borders."
        ),
        legend=[
            {"swatch": "#b91c1c", "label": "British claims", "style": "fill"}, {"swatch": "#1d4ed8", "label": "French claims", "style": "fill"},
            {"swatch": "#4b5563", "label": "German claims", "style": "fill"}, {"swatch": "#15803d", "label": "Portuguese claims", "style": "fill"},
            {"swatch": "#ca8a04", "label": "Congo Free State, then Belgian Congo", "style": "fill"},
            {"swatch": "#0e7490", "label": "Italian claims", "style": "fill"}, {"swatch": "#ea580c", "label": "Spanish claims", "style": "fill"},
            {"swatch": "#6d28d9", "label": "African states and peoples in resistance", "style": "fill"},
            {"swatch": "#6d28d9", "label": "Route (reconstructed)", "style": "line"},
        ],
        sources=[
            {"title": "Scramble for Africa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Scramble_for_Africa", "kind": "web"},
            {"title": "Battle of Adwa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Adwa", "kind": "web"},
            {"title": "Battle of Omdurman — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Omdurman", "kind": "web"},
            {"title": "Fashoda Incident — Wikipedia", "url": "https://en.wikipedia.org/wiki/Fashoda_Incident", "kind": "web"},
            {"title": "Second Boer War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Second_Boer_War", "kind": "web"},
            {"title": "Samori Ture — Wikipedia", "url": "https://en.wikipedia.org/wiki/Samori_Ture", "kind": "web"},
            {"title": "Maji Maji Rebellion — Wikipedia", "url": "https://en.wikipedia.org/wiki/Maji_Maji_Rebellion", "kind": "web"},
            {"title": "Herero and Nama War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Herero_uprising", "kind": "web"},
            {"title": "Battle of Waterberg — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Waterberg", "kind": "web"},
            {"title": "Berlin Conference — Wikipedia", "url": "https://en.wikipedia.org/wiki/Berlin_Conference", "kind": "web"},
            {"title": "Congo Free State — Wikipedia", "url": "https://en.wikipedia.org/wiki/Congo_Free_State", "kind": "web"},
            {"title": "German East Africa — Wikipedia", "url": "https://en.wikipedia.org/wiki/German_East_Africa", "kind": "web"},
            {"title": "Siege of Khartoum — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Khartoum", "kind": "web"},
            {"title": "Heligoland–Zanzibar Treaty — Wikipedia", "url": "https://en.wikipedia.org/wiki/Heligoland%E2%80%93Zanzibar_Treaty", "kind": "web"},
            {"title": "Algeciras Conference — Wikipedia", "url": "https://en.wikipedia.org/wiki/Algeciras_Conference", "kind": "web"},
            {"title": "Agadir Crisis — Wikipedia", "url": "https://en.wikipedia.org/wiki/Agadir_Crisis", "kind": "web"},
        ],
        sides=[{"id": k, "name": n, "color": SIDE_COLORS[k]} for k, n in (
            ("britain", "Britain and Egypt under British control"), ("france", "France"), ("germany", "Germany"), ("portugal", "Portugal"),
            ("belgium", "Leopold II and Belgium"), ("italy", "Italy"), ("spain", "Spain"),
            ("africa", "African states and peoples"), ("boers", "The Boer republics"))],
        units=[
            {"id": "samori", "side": "africa", "kind": "army", "label": "Samori's army"},
            {"id": "french-soudan", "side": "france", "kind": "army", "label": "French Soudan column"},
            {"id": "british-egypt", "side": "britain", "kind": "army", "label": "British expedition"},
            {"id": "gordon", "side": "britain", "kind": "army", "label": "Gordon's garrison"},
            {"id": "mahdists", "side": "africa", "kind": "army", "label": "Mahdist army"},
            {"id": "menelik", "side": "africa", "kind": "army", "label": "Menelik's army"},
            {"id": "baratieri", "side": "italy", "kind": "army", "label": "Baratieri's columns"},
            {"id": "gouraud", "side": "france", "kind": "army", "label": "Gouraud's column"},
            {"id": "kitchener", "side": "britain", "kind": "army", "label": "Kitchener's army"},
            {"id": "marchand", "side": "france", "kind": "expedition", "label": "Marchand mission"},
            {"id": "boers", "side": "boers", "kind": "army", "label": "Boer commandos"},
            {"id": "brit-sa", "side": "britain", "kind": "army", "label": "British field army"},
            {"id": "german-gsw", "side": "germany", "kind": "army", "label": "Von Trotha's force"},
            {"id": "herero", "side": "africa", "kind": "group", "label": "Herero"},
            {"id": "german-gea", "side": "germany", "kind": "army", "label": "German column"},
            {"id": "maji", "side": "africa", "kind": "group", "label": "Maji Maji rebels"},
            {"id": "kaiser-visit", "side": "germany", "kind": "group", "label": "Kaiser at Tangier, 31 March 1905"},
            {"id": "panther", "side": "germany", "kind": "fleet", "label": "Gunboat Panther"},
        ],
        features=features,
    )
