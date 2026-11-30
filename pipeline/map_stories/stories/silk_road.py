"""The Silk Road, c. 130 BC – 1453 — map story builder (schema 3, trade_route).

Anchors: city coordinates are Wikidata P625 points read through `research`
(Samarkand, Merv, Ctesiphon, Palmyra, Dunhuang, Kashgar, Chang'an, Constantinople,
Baghdad, Bukhara, Hotan, Turpan, Tabriz, Karakorum, Khanbaliq, Trabzon, Alexandria,
Balkh, Taxila, Yumen Pass, Mogao Caves, Battle of Talas); Kaffa is the Genoese
colony's own point as used in the Black Death story. Facts come from the Wikipedia
articles "Silk Road" (Routes, Initiation in China, Roman Empire, Byzantine Empire,
Tang dynasty, Sogdian-Turkic tribes, Islamic era, Mongol Empire, Transmission of
Buddhism, Maritime route), "Battle of Talas", "Marco Polo", "Black Death" (Origin) and
"Mongol invasion of Khwarazmia", read through `research`.

Reconstructed: every route line is drawn through named oases, passes, straits and
capes to show which places the network joined, not the tracks caravans took; the
shaded regions are hulls around named towns; the journeys of Zhang Qian, the Byzantine
monks, the Sogdian embassy, Xuanzang, Marco Polo and the plague ships are schematic.
"""

from pipeline.map_stories.geo import hull_region
from pipeline.map_stories.layout import Story, ent, route, when

# ── places: (lon, lat) ───────────────────────────────────────────────────────
CHANGAN = (108.8586, 34.3083)
TIANSHUI = (105.72, 34.58)
LANZHOU = (103.8318, 36.0617)
ZHANGYE = (100.4553, 38.9354)
DUNHUANG = (94.6639, 40.1411)
YUMEN = (93.8638, 40.3522)
MOGAO = (94.8042, 40.0372)
HAMI = (93.51, 42.82)
TURPAN = (89.1822, 42.95)
KUCHA = (82.9, 41.65)
AKSU = (80.26, 41.17)
KASHGAR = (75.9833, 39.45)
HOTAN = (79.9327, 37.1012)
YARKAND = (77.25, 38.41)
TORUGART = (75.4, 40.52)
KOKAND = (70.9425, 40.5286)
FERGANA = (71.7864, 40.3864)
SAMARKAND = (66.9758, 39.6547)
BUKHARA = (64.4286, 39.7747)
MERV = (62.1925, 37.6628)
BALKH = (66.8989, 36.7581)
BAMYAN = (67.8167, 34.8167)
KABUL = (69.17, 34.52)
TAXILA = (72.7875, 33.7458)
TASHKENT = (69.2797, 41.3111)
URGENCH = (60.6249, 41.5345)
TALAS = (72.2333, 42.525)
BURANA = (75.25, 42.75)  # Chüy Valley cemeteries; place conjectural
NISHAPUR = (58.8, 36.2)
RAYY = (51.4, 35.7)
HAMADAN = (48.5, 34.8)
CTESIPHON = (44.5808, 33.0936)
BAGHDAD = (44.3661, 33.3153)
PALMYRA = (38.2698, 34.5504)
ANTIOCH = (36.1817, 36.2047)
TABRIZ = (46.2961, 38.0739)
TREBIZOND = (39.7225, 41.005)
CONSTANTINOPLE = (28.9760, 41.0122)
ALEXANDRIA = (29.8925, 31.1975)
KAFFA = (35.3754, 45.0337)
KARAKORUM = (102.8238, 47.1975)
KHANBALIQ = (116.4, 39.9333)
SHANGDU = (116.18, 42.36)  # Xanadu; approximate
HORMUZ = (56.4523, 27.0924)
ACRE = (35.07, 32.92)
VENICE = (12.3319, 45.4397)
GENOA = (8.9339, 44.4073)
MESSINA = (15.5542, 38.1938)
GUANGZHOU = (113.26, 23.13)
MYOS_HORMOS = (33.9, 27.2)

# ── route lines, waypoints in travel order east → west ───────────────────────
HEXI = route(CHANGAN, TIANSHUI, LANZHOU, (101.7, 37.9), ZHANGYE, (97.0, 39.8), DUNHUANG)
TARIM_NORTH = route(DUNHUANG, YUMEN, HAMI, TURPAN, (86.6, 42.1), KUCHA, AKSU, (78.0, 40.1), KASHGAR)
TARIM_SOUTH = route(DUNHUANG, (90.0, 39.2), (86.0, 38.1), (82.7, 37.0), HOTAN, YARKAND, KASHGAR)
PAMIR_WEST = route(KASHGAR, TORUGART, (73.2, 40.7), FERGANA, KOKAND, (69.6, 40.28), SAMARKAND, BUKHARA, (63.4, 38.9), MERV)
IRAN = route(MERV, NISHAPUR, RAYY, HAMADAN, CTESIPHON)
LEVANT = route(CTESIPHON, (40.8, 34.6), PALMYRA, (36.7, 34.7), ANTIOCH)
ANATOLIA = route(ANTIOCH, (34.0, 37.4), (32.5, 37.9), (32.85, 39.93), (29.7, 40.4), CONSTANTINOPLE)
KARAKORAM = route(KASHGAR, (75.23, 37.77), (75.42, 36.85), (74.3, 35.9), TAXILA, KABUL, BAMYAN, BALKH, MERV)
# north of the Sea of Azov and through the Perekop isthmus, so the caravan line stays on land
AZOV_LAND = [(39.6, 47.3), (37.5, 47.4), (35.3, 46.9), (33.7, 46.15), (33.75, 45.7), (34.4, 45.3)]
# west of the Aral Sea over the Ustyurt and north of the Caspian shore, past the Ural and Volga mouths
CASPIAN_NORTH = [(58.0, 43.0), (57.0, 45.0), (55.5, 47.0), (51.9, 47.4), (48.0, 47.6), (45.0, 47.4)]
STEPPE = route(TURPAN, (79.0, 43.5), (76.9, 43.24), (71.4, 42.9), TASHKENT, URGENCH, *CASPIAN_NORTH, *AZOV_LAND, KAFFA)
BLACK_SEA = route(KAFFA, (33.5, 43.8), (30.8, 42.3), (29.1, 41.25), CONSTANTINOPLE, sea=True)
MARITIME = route(GUANGZHOU, (113.62, 22.8), (113.72, 22.4), (113.75, 22.05), (110.5, 18.0), (109.8, 12.5), (109.3, 11.2),
                 (107.5, 9.8), (105.2, 8.3), (104.4, 1.28), (103.85, 1.2), (103.4, 1.2), (102.4, 1.85), (101.0, 2.8), (100.0, 3.9),
                 (98.5, 5.0), (96.8, 5.75), (95.4, 6.05),
                 (90.0, 5.5), (80.6, 5.8), (77.4, 7.6), (70.0, 10.0), (60.0, 13.0), (52.0, 12.8), (45.0, 12.2), (43.4, 12.6),
                 (41.0, 15.5), (38.5, 20.0), (35.5, 25.5), MYOS_HORMOS, sea=True)
XUANZANG = route(CHANGAN, TIANSHUI, LANZHOU, ZHANGYE, DUNHUANG, HAMI, TURPAN, KUCHA, AKSU, (78.2, 42.0), BURANA, (71.37, 42.9),
                 TASHKENT, SAMARKAND, (67.2, 38.2), BALKH, BAMYAN, KABUL, TAXILA)
POLO_SEA_WAY = [(13.5, 44.5), (18.5, 41.5), (19.5, 39.8), (21.2, 36.9), (22.5, 36.1), (23.6, 36.0), (26.6, 35.3), (32.0, 34.5)]
POLO_SEA = route(VENICE, *POLO_SEA_WAY, ACRE, sea=True)
POLO_LAND = route(ACRE, (38.3, 34.5), BAGHDAD, (49.5, 30.5), HORMUZ, (57.1, 30.3), BALKH, (72.0, 37.0), KASHGAR, HOTAN, DUNHUANG,
                  ZHANGYE, SHANGDU)
# through the Sea of Marmara and the Dardanelles, west of Tenedos, Lesbos and Psara, and into the Strait of Messina from the south
MARMARA_AEGEAN = [(28.3, 40.85), (27.6, 40.8), (26.95, 40.48), (26.68, 40.38), (26.4, 40.15), (26.15, 40.02), (25.95, 39.95),
                  (25.6, 39.3), (25.3, 38.6), (25.5, 37.5), (22.6, 36.3), (18.5, 37.0), (15.62, 37.95)]
TYRRHENIAN = [(15.64, 38.27), (15.0, 39.6), (11.6, 40.4), (9.9, 43.0), (9.5, 43.8)]
PLAGUE_SEA = route(KAFFA, (33.5, 43.8), (30.8, 42.3), (29.1, 41.25), CONSTANTINOPLE, *MARMARA_AEGEAN, MESSINA, *TYRRHENIAN, GENOA,
                   sea=True)

# ── conjectural regions ──────────────────────────────────────────────────────
HEXI_AREA = hull_region([LANZHOU, ZHANGYE, DUNHUANG], 60)
HAN_TARIM = hull_region([LANZHOU, DUNHUANG, TURPAN, KUCHA, KASHGAR, HOTAN], 60)
TANG_TARIM = hull_region([DUNHUANG, HAMI, TURPAN, KUCHA, KASHGAR, HOTAN], 70)
ABBASID_TRANSOXIANA = hull_region([SAMARKAND, BUKHARA, TASHKENT, MERV, BALKH, KOKAND], 80)
MONGOL_RUIN = hull_region([SAMARKAND, BUKHARA, URGENCH, MERV, NISHAPUR, (62.2, 34.35)], 40)


def build() -> dict:
    st = Story()

    def conj() -> None:
        st.s["moves"][-1]["conjectural"] = True

    def go(uid: str, path: list, kind: str, label: str | None = None) -> None:
        path = [list(p) for p in path]
        st.put(uid, start=path[0], at=path[-1], via=path[1:-1], move=kind, mlabel=label)

    # 1 ── 138–115 BC
    st.step("zhang-qian", "Zhang Qian opens the West", "138–115 BC", """
        In 138 BC the court of the Han emperor Wu sent the envoy Zhang Qian west to make an alliance with the
        Yuezhi against the Xiongnu. Captured on the way by the Xiongnu, he still reached the kingdom of Dayuan
        in Ferghana, the Yuezhi in Transoxiana, Bactria with its Greek remnants, and the Kangju, and he
        reported on Parthia, Mesopotamia and India as well. He came back in 125 BC. His report suggested the
        economic reason for Chinese expansion and wall-building westward, and Han embassies to Central Asia
        followed it; in 121 BC the Han general Huo Qubing drove the Xiongnu from the Hexi Corridor, where
        garrison towns and a wall extended to the Yumen Pass came to secure the route. His last mission, to
        the Wusun, ended in 115 BC, and his journeys are the usual starting point of the Silk Road.""",
        date=when(-138, end=(-115,)), camera={"center": [84.0, 38.5], "zoom": 3.4},
        entities=[ent("Zhang Qian", "Q197276", role="envoy to the West"), ent("Emperor Wu of Han", "Q7225", role="sent him"),
                  ent("Han dynasty", "Q7209", role="the Chinese state", show=True), ent("Xiongnu", "Q188836", role="steppe rivals"),
                  ent("Hexi Corridor", "Q1052359", role="gateway west")])
    for fid in ("changan", "dunhuang", "kashgar", "fergana", "hexi", "han-reach"):
        st.state(fid, active=True)
    st.state("han-reach", area=HEXI_AREA)
    st.state("zq-route", active=True)
    go("zhang-qian", [CHANGAN, DUNHUANG, TURPAN, KASHGAR, TORUGART, FERGANA], "explore", "envoy to Ferghana")
    conj()

    # 2 ── 104–101 BC
    st.step("heavenly-horses", "Horses, embassies and the Tarim oases", "104–101 BC", """
        The Han wanted the tall horses of Dayuan for war against the Xiongnu, and the war of the Heavenly
        Horses, 104 to 101 BC, ended with the Chinese beating Dayuan. Chinese armies now stood in Central
        Asia, and the court sent embassies to Parthia, Syria and India at a rate the Later Han History puts
        at five or six a year at least, often more than ten. Caravans began to link the two northern and
        southern rims of the Taklamakan with Kashgar and the passes beyond it.""",
        date=when(-104, end=(-101,)), camera={"center": [84.0, 38.5], "zoom": 3.4},
        entities=[ent("War of the Heavenly Horses", "Q7968690", role="Han against Dayuan"), ent("Han dynasty", "Q7209", show=True)])
    for fid in ("turpan", "kucha", "hotan", "tarim-north", "tarim-south", "pamir-west"):
        st.state(fid, active=True)
    st.state("han-reach", area=HAN_TARIM)
    st.hide("zhang-qian")
    go("han-caravan", [DUNHUANG, YUMEN, TURPAN, KUCHA, AKSU, KASHGAR, TORUGART, FERGANA], "trade", "silk west, horses east")
    conj()

    # 3 ── 30 BC – 60 AD
    st.step("rome-and-parthia", "Rome buys silk through Parthia", "30 BC – c. AD 60", """
        After Rome took Egypt in 30 BC, trade between the Mediterranean, India and China grew on a new scale.
        Strabo reports up to 120 ships a year leaving Myos Hormos for India, and the Periplus of the
        Erythraean Sea of about AD 60 is a pilot's guide to that trade. On land, Parthia stood between the
        two empires and Rome's wars with it often blocked the road. Silk was the craze, and the Senate
        issued edicts against wearing it, in vain, on economic and moral grounds: silk imports drained gold,
        and silk clothes were thought decadent.""",
        date=when(-30, end=(60,)), camera={"center": [62.0, 33.0], "zoom": 3.3},
        entities=[ent("Roman Empire", "Q2277", role="the western buyer", show=True), ent("Parthian Empire", "Q1986139", role="the go-between", show=True),
                  ent("Ctesiphon", "Q192541", role="Parthian capital"), ent("Palmyra", "Q5747", role="caravan city"),
                  ent("Alexandria", "Q87", role="Roman port")])
    for fid in ("merv", "ctesiphon", "palmyra", "antioch", "alexandria", "myos-hormos", "iran", "levant", "maritime"):
        st.state(fid, active=True)
    st.hide("han-caravan")
    go("parthian-caravan", [MERV, NISHAPUR, RAYY, HAMADAN, CTESIPHON, (40.8, 34.6), PALMYRA, ANTIOCH], "trade", "silk to the Roman frontier")
    conj()
    go("roman-ships", [(45.0, 12.2), (43.4, 12.6), (41.0, 15.5), (38.5, 20.0), (35.5, 25.5), MYOS_HORMOS], "trade", "ships from India")
    conj()

    # 4 ── 58–166
    st.step("kushans-and-ban-chao", "Ban Chao, the Kushans and the Buddha", "AD 58 – 166", """
        In the first century the Han general Ban Chao took troops into the Tarim Basin to police the road
        against Xiongnu raiders and sent the envoy Gan Ying toward Daqin, as the Chinese called Rome. Under the
        Kushans, who held Bactria and Taxila, powerful merchants and monks moved west to east; Buddhism reached
        China in the first century and by the second came in numbers, carried by Parthian, Kushan, Sogdian
        and Kuchean monks. In 166 the first of the Roman embassies recorded in Chinese histories reached China
        by sea, through Chinese-controlled Giao Chỉ.""",
        date=when(58, end=(166,)), camera={"center": [88.0, 36.0], "zoom": 3.2},
        entities=[ent("Ban Chao", "Q366132", role="Han general in the Tarim"), ent("Kushan Empire", "Q25979", role="held Bactria and Taxila", show=True),
                  ent("Han dynasty", "Q7209", show=True), ent("Taxila", "Q156093", role="Kushan merchant city"),
                  ent("Balkh", "Q182159", role="Bactrian trade hub")])
    for fid in ("balkh", "taxila", "karakoram", "mogao"):
        st.state(fid, active=True)
    st.state("han-reach", area=HAN_TARIM)
    st.hide("parthian-caravan")
    st.hide("roman-ships")
    go("kushan-caravan", [TAXILA, (74.3, 35.9), (75.42, 36.85), KASHGAR, HOTAN, DUNHUANG], "trade", "monks and merchants east")
    conj()

    # 5 ── 395–414
    st.step("sogdians", "The Sogdian carriers and Faxian", "395–414 and after", """
        From the fourth century to the eighth, the Sogdians of Samarkand and Bukhara dominated the east-west
        trade as the main caravan merchants of Central Asia, with a trading network that ran from Sogdiana to
        China; A. V. Dybo notes that historians see the carriers
        of a mixed Sogdian and Turkic culture as the road's main driving force. Chinese monks now travelled the other way to
        read Buddhist texts at the source: Faxian made his pilgrimage to India between 395 and 414. Merchants
        endowed monasteries along the road and in return found lodging in them.""",
        date=when(395, end=(414,)), camera={"center": [84.0, 38.5], "zoom": 3.3},
        entities=[ent("Sogdia", "Q486244", role="the merchants' homeland"), ent("Sasanian Empire", "Q83891", role="Iran", show=True),
                  ent("Faxian", "Q312978", role="pilgrim to India"), ent("Samarkand", "Q5753", role="Sogdian city"),
                  ent("Bukhara", "Q5764", role="Sogdian city")])
    for fid in ("samarkand", "bukhara", "bamyan"):
        st.state(fid, active=True)
    st.hide("kushan-caravan")
    go("sogdian-caravan", [SAMARKAND, (69.6, 40.28), KOKAND, TORUGART, KASHGAR, (86.6, 42.1), TURPAN, DUNHUANG, ZHANGYE, LANZHOU], "trade",
       "Sogdian caravan to China")
    conj()

    # 6 ── 527–568
    st.step("silkworms", "Silkworms and a Turkic alliance", "527–568", """
        Procopius says two Nestorian monks found out how silk was made, and Justinian sent monks as spies from
        Constantinople to China and back to steal silkworm eggs, so that silk came to be produced in the
        Mediterranean, particularly in Thrace. In 568 a Sogdian embassy sent by Istämi of
        the First Turkic Khaganate reached Justin II, forming an alliance against Khosrow of Persia that let
        Byzantium buy silk directly from the Sogdians and bypass Sasanian traders. Chinese silk was still
        better than anything made in the West.""",
        date=when(527, end=(568,)), camera={"center": [48.0, 42.0], "zoom": 3.3},
        entities=[ent("Justinian I", "Q41866", role="Byzantine emperor"), ent("Byzantine Empire", "Q12544", role="the western buyer", show=True),
                  ent("Sasanian Empire", "Q83891", role="shut out", show=True), ent("Constantinople", "Q16869", role="Byzantine capital")])
    for fid in ("constantinople", "steppe", "black-sea"):
        st.state(fid, active=True)
    st.hide("sogdian-caravan")
    go("sogdian-embassy", [TASHKENT, URGENCH, *CASPIAN_NORTH, *AZOV_LAND, KAFFA, (33.5, 43.8), (30.8, 42.3),
                           (29.1, 41.25), CONSTANTINOPLE], "trade", "Sogdian embassy, 568")
    conj()

    # 7 ── 629–692
    st.step("tang", "Xuanzang and the Tang reopening", "629–692", """
        The monk Xuanzang left China for India in 629 and came back in 644 or 645, following the oasis road through
        Turpan and Kucha and over the passes to Samarkand, Balkh and Bamyan before turning toward India. In
        639 the Tang general Hou Junji conquered the Western Regions and the road reopened; it closed when
        the Tibetans captured it in 678 and opened again in 692. Persian and Sogdian merchants prospered in
        this second Pax Sinica, and the Tang also built up its maritime trade.""",
        date=when(629, end=(692,)), camera={"center": [88.0, 38.5], "zoom": 3.3},
        entities=[ent("Xuanzang", "Q42063", role="pilgrim to India"), ent("Tang dynasty", "Q9683", role="reopened the road", show=True),
                  ent("Dunhuang", "Q319114", role="gate of the Hexi Corridor"), ent("Mogao Caves", "Q43286", role="Buddhist cave temples")])
    st.state("xuanzang-route", active=True)
    st.state("han-reach", area=TANG_TARIM, label="Tang garrisons of the Tarim")
    st.hide("sogdian-embassy")
    go("xuanzang", [CHANGAN, DUNHUANG, TURPAN, KUCHA, BURANA, TASHKENT, SAMARKAND, BALKH, BAMYAN, TAXILA], "explore", "Xuanzang to India")
    conj()

    # 8 ── 751–755
    st.step("talas", "Talas and the end of Tang reach", "751–755", """
        In July 751 the Tang army of Gao Xianzhi was beaten at the Talas River by an Abbasid army under Ziyad
        ibn Salih, with Karluk troops fighting against the Tang, ending Tang influence in Transoxiana. The
        eleventh-century historian al-Tha'alibi says Chinese prisoners from the battle brought papermaking to
        Samarkand, but paper was already in use in Central Asia before 751. In 755 the
        An Lushan rebellion forced the Tang to pull its troops from the Protectorate, and Tibet took much of the
        Western Regions. Relations between the caliphate and the Tang stayed civil.""",
        date=when(751, end=(755,)), camera={"center": [72.0, 40.5], "zoom": 4.3},
        entities=[ent("Battle of Talas", "Q492415", role="Abbasid victory, 751"), ent("Gao Xianzhi", "Q708541", role="Tang commander"),
                  ent("Abbasid Caliphate", "Q12536", role="victor", show=True), ent("Tang dynasty", "Q9683", show=True)])
    st.state("talas", active=True)
    st.state("han-reach", area=TANG_TARIM, label="Tang garrisons of the Tarim")
    st.state("abbasid-reach", active=True)
    st.hide("xuanzang")
    go("tang-army", [KUCHA, AKSU, KASHGAR, TORUGART, TALAS], "attack", "Tang army, 751")
    conj()

    # 9 ── 762–999
    st.step("baghdad", "Baghdad, Samanids and the Islamic road", "762–999", """
        Once Damascus had overtaken Ctesiphon, the Abbasids built Baghdad and it became the most important
        city on the road. The Persian Samanids, ruling from Bukhara from 819 to 999, carried on the Sogdian
        trading legacy, while in 848 Zhang Yichao won back the Hexi Corridor and Dunhuang from Tibet. By the
        end of the tenth century the Turkic Kara-Khanids held much of Central Asia, and Nestorian
        Christianity, Zoroastrianism, Manichaeism and Buddhism there had virtually disappeared.""",
        date=when(762, end=(999,)), camera={"center": [62.0, 37.5], "zoom": 3.6},
        entities=[ent("Baghdad", "Q1530", role="Abbasid capital, founded 762"), ent("Abbasid Caliphate", "Q12536", show=True),
                  ent("Bukhara", "Q5764", role="Samanid capital"), ent("Dunhuang", "Q319114", role="retaken 848")])
    st.state("baghdad", active=True)
    st.state("ctesiphon", state="abandoned")
    st.state("abbasid-reach", state="held")
    st.hide("tang-army")
    go("islamic-caravan", [BUKHARA, MERV, NISHAPUR, RAYY, HAMADAN, BAGHDAD], "trade", "caravan to Baghdad")
    conj()

    # 10 ── 1219–1221
    st.step("mongol-storm", "The Mongols burn the oases", "1219–1221", """
        Between 1219 and 1221 Genghis Khan's armies invaded the Khwarazmian lands. They isolated and took the
        Transoxianan cities of Bukhara, Samarkand and Gurganj, and Genghis and his youngest son Tolui laid waste
        to Khorasan, destroying Herat, Nishapur and Merv, three of the largest cities in the world. The
        shah, fleeing Subutai and Jebe, died destitute on an island in the Caspian. Yet the same Mongol
        expansion would go on to re-establish the road.""",
        date=when(1219, end=(1221,)), camera={"center": [62.0, 38.5], "zoom": 4.2},
        entities=[ent("Genghis Khan", "Q720", role="led the invasion"), ent("Mongol Empire", "Q12557", role="conqueror", show=True),
                  ent("Bukhara", "Q5764", role="taken and burned"), ent("Samarkand", "Q5753", role="taken and burned"),
                  ent("Merv", "Q193325", role="destroyed")])
    st.state("mongol-ruin", active=True)
    for fid in ("bukhara", "samarkand", "merv"):
        st.state(fid, state="burning")
    st.state("abbasid-reach", active=False)
    st.hide("islamic-caravan")
    st.hide("tang-army")
    go("mongol-army", [KARAKORUM, (90.0, 46.0), (80.0, 45.0), (71.0, 43.0), BUKHARA, SAMARKAND], "attack", "Mongol host (schematic)")
    conj()

    # 11 ── 1271–1295
    st.step("pax-mongolica", "The Mongol peace and Marco Polo", "1271–1295", """
        The Mongols re-established the road through Karakorum and Khanbaliq, and with it came merchants,
        missionaries and envoys. Marco Polo left Venice in 1271 with his father and uncle, sailed to Acre, went
        by land to Hormuz and on to the court of Kublai Khan, and served him for seventeen years before returning
        to Venice in 1295. The Nestorian monk Rabban Bar Sauma travelled west from Khanbaliq and visited the
        courts of Europe in 1287 and 1288 for the Ilkhan Arghun.""",
        date=when(1271, end=(1295,)), camera={"center": [78.0, 38.0], "zoom": 2.6},
        entities=[ent("Marco Polo", "Q6101", role="Venetian traveller"), ent("Kublai Khan", "Q7523", role="Great Khan"),
                  ent("Yuan dynasty", "Q7313", show=True), ent("Mongol Empire", "Q12557", show=True),
                  ent("Rabban Bar Sauma", "Q721469", role="envoy to Europe, 1287–88"), ent("Karakorum", "Q62677", role="Mongol capital"),
                  ent("Khanbaliq", "Q101186473", role="Yuan capital"), ent("Tabriz", "Q80053", role="Ilkhanate centre")])
    for fid in ("karakorum", "khanbaliq", "tabriz", "venice", "polo-sea", "polo-land"):
        st.state(fid, active=True)
    st.state("mongol-ruin", state="recovered")
    for fid in ("bukhara", "samarkand", "merv"):
        st.state(fid, state="recovered")
    st.hide("mongol-army")
    go("polo", [VENICE, *POLO_SEA_WAY, ACRE, BAGHDAD, HORMUZ, BALKH, KASHGAR, DUNHUANG, SHANGDU],
       "explore", "Polo party, 1271–1275")
    conj()

    # 12 ── 1338–1348
    st.step("plague", "Plague travels west", "1338–1348", """
        Graves in the Chüy Valley near Lake Issyk-Kul show a spike of deaths from pestilence in 1338 and
        1339, and a 2022 study of DNA from teeth there found the strain that was the direct ancestor of the
        Black Death. The disease is reported to have entered Europe from the Genoese port of Kaffa in Crimea,
        besieged by the Golden Horde army of Jani Beg: Genoese traders fled across the Black Sea to
        Constantinople, where it arrived in summer 1347, twelve Genoese galleys brought it to Sicily in
        October, and galleys from Kaffa reached Genoa in January 1348. Whether it travelled across the
        steppe by caravan or reached Crimea some other way remains open.""",
        date=when(1338, end=(1348, 1)), camera={"center": [40.0, 42.5], "zoom": 3.3},
        entities=[ent("Black Death", "Q42005", role="pandemic, 1346–1353"), ent("Caffa", "Q4135566", role="Genoese port, besieged by the Golden Horde"),
                  ent("Genoa", "Q1449", role="home of the Kaffa colony"), ent("Constantinople", "Q16869", role="first port after Kaffa"),
                  ent("Trebizond", "Q45301", role="Black Sea entrepôt")])
    for fid in ("burana", "plague-sea"):
        st.state(fid, active=True)
    st.state("burana", state="infected")
    st.state("kaffa", active=True, state="infected")
    st.state("genoa", active=True)
    st.state("trebizond", active=True)
    st.hide("polo")
    go("plague-ship", [KAFFA, (33.5, 43.8), (30.8, 42.3), (29.1, 41.25), CONSTANTINOPLE, *MARMARA_AEGEAN, MESSINA, *TYRRHENIAN, GENOA],
       "sail", "Genoese galleys carry plague")
    conj()

    # 13 ── 1368–1405
    st.step("timur", "Fragmentation and Timur's Samarkand", "1368–1405", """
        When the Mongol Empire fragmented, the great powers along the road became economically and culturally
        separate; Turkmen lords seized lands from the weakening Byzantines, and nomad power declined partly
        because of the Black Death and partly because settled states had gunpowder. In 1370 Samarkand rose again as
        capital of Timur's empire, and he forcibly moved artisans and thinkers from across Asia there, making it
        one of the great trading centres of the Islamic world.""",
        date=when(1368, end=(1405,)), camera={"center": [80.0, 40.0], "zoom": 3.2},
        entities=[ent("Timur", "Q8462", role="founder of the Timurid state"), ent("Timurid Empire", "Q484195", role="from 1370", show=True),
                  ent("Samarkand", "Q5753", role="Timurid capital")])
    st.state("samarkand", state="peak", label="Samarkand (Timurid capital)")
    st.state("mongol-ruin", active=False)
    st.hide("plague-ship")
    go("timurid-caravan", [SAMARKAND, KOKAND, TORUGART, KASHGAR, (86.6, 42.1), TURPAN, DUNHUANG], "trade", "caravan to China")
    conj()

    # 14 ── 1453
    st.step("constantinople-falls", "The land road narrows", "1453", """
        On 29 May 1453 the Ottoman Turks took Constantinople, the Byzantine capital. Ottoman power then began
        competing with other gunpowder states for control of the overland routes, which pushed European states
        to look for alternatives and so began the Age of Discovery. The silk trade went on, with Armenian
        merchants playing a large part, and it flourished until the collapse of the Safavid Empire in the
        1720s disrupted it.""",
        date=when(1453, 4, 6, end=(1453, 5, 29)), camera={"center": [40.0, 40.0], "zoom": 3.8},
        entities=[ent("Fall of Constantinople", "Q160077", role="29 May 1453"), ent("Byzantine Empire", "Q12544", role="ends", show=True),
                  ent("Constantinople", "Q16869", role="taken by the Ottomans")])
    st.state("constantinople", state="captured", held_by="ottoman", label="Constantinople (Ottoman, 1453)")
    st.hide("timurid-caravan")

    # ── features ─────────────────────────────────────────────────────────────
    def town(fid: str, kind: str, at, label: str, side: str, qid: str | None = None, name: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": kind, "label": label, "at": list(at), "side": side, "active": False, **extra}
        if qid:
            f["entity"] = ent(name or label, qid)
        return f

    def lane(fid: str, label: str, line, side: str, rk: str = "trade", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": rk, "label": label, "line": line, "side": side, "active": False,
                "conjectural": True, **extra}

    features = [
        town("changan", "city", CHANGAN, "Chang'an", "china", "Q6501000", "Chang'an", goods=["silk", "lacquerware", "porcelain"]),
        town("dunhuang", "market", DUNHUANG, "Dunhuang", "china", "Q319114", "Dunhuang"),
        town("mogao", "site", MOGAO, "Mogao Caves", "china", "Q43286", "Mogao Caves"),
        town("yumen", "pass", YUMEN, "Yumen Pass", "china"),
        town("turpan", "market", TURPAN, "Turpan", "oases", "Q868527", "Turpan"),
        town("kucha", "market", KUCHA, "Kucha", "oases"),
        town("hotan", "market", HOTAN, "Hotan", "oases", "Q235389", "Hotan"),
        town("kashgar", "market", KASHGAR, "Kashgar", "oases", "Q170521", "Kashgar"),
        town("fergana", "site", FERGANA, "Ferghana (Dayuan)", "oases", goods=["horses"]),
        town("samarkand", "city", SAMARKAND, "Samarkand", "oases", "Q5753", "Samarkand"),
        town("bukhara", "city", BUKHARA, "Bukhara", "oases", "Q5764", "Bukhara", goods=["slaves"]),
        town("merv", "city", MERV, "Merv", "persia", "Q193325", "Merv"),
        town("balkh", "city", BALKH, "Balkh", "oases", "Q182159", "Balkh"),
        town("taxila", "city", TAXILA, "Taxila", "oases", "Q156093", "Taxila"),
        town("bamyan", "site", BAMYAN, "Bamyan", "oases"),
        town("ctesiphon", "city", CTESIPHON, "Ctesiphon", "persia", "Q192541", "Ctesiphon"),
        town("palmyra", "market", PALMYRA, "Palmyra", "west", "Q5747", "Palmyra"),
        town("antioch", "city", ANTIOCH, "Antioch", "west"),
        town("alexandria", "port", ALEXANDRIA, "Alexandria", "west", "Q87", "Alexandria"),
        town("myos-hormos", "port", MYOS_HORMOS, "Myos Hormos", "west", goods=["spices", "glassware", "perfumes"]),
        town("constantinople", "city", CONSTANTINOPLE, "Constantinople", "west", "Q16869", "Constantinople", goods=["silk"]),
        town("baghdad", "city", BAGHDAD, "Baghdad", "persia", "Q1530", "Baghdad"),
        town("talas", "site", TALAS, "Talas River battle", "persia", "Q492415", "Battle of Talas"),
        town("karakorum", "city", KARAKORUM, "Karakorum", "mongol", "Q62677", "Karakorum"),
        town("khanbaliq", "city", KHANBALIQ, "Khanbaliq", "mongol", "Q101186473", "Khanbaliq"),
        town("tabriz", "city", TABRIZ, "Tabriz", "mongol", "Q80053", "Tabriz"),
        town("venice", "port", VENICE, "Venice", "west", "Q641", "Venice"),
        town("genoa", "port", GENOA, "Genoa", "west", "Q1449", "Genoa"),
        town("kaffa", "port", KAFFA, "Kaffa", "west", "Q4135566", "Caffa"),
        town("trebizond", "port", TREBIZOND, "Trebizond", "west", "Q45301", "Trebizond"),
        town("burana", "outbreak", BURANA, "Chüy Valley cemeteries", "oases", conjectural=True),
        lane("hexi", "Hexi Corridor road", HEXI, "china", rk="road"),
        lane("tarim-north", "Northern Tarim route", TARIM_NORTH, "oases", goods=["silk", "horses"], bidirectional=True),
        lane("tarim-south", "Southern Tarim route", TARIM_SOUTH, "oases", goods=["silk"], bidirectional=True),
        lane("pamir-west", "Pamirs to Merv", PAMIR_WEST, "oases", goods=["silk", "horses", "slaves"], bidirectional=True),
        lane("iran", "Merv to Ctesiphon", IRAN, "persia", goods=["silk", "dates", "saffron"], bidirectional=True),
        lane("levant", "To Palmyra and Antioch", LEVANT, "west", goods=["silk", "spices", "glassware"], bidirectional=True),
        lane("karakoram", "Karakoram route", KARAKORAM, "oases", goods=["silk"], bidirectional=True),
        lane("steppe", "Steppe route to the Black Sea", STEPPE, "oases", bidirectional=True),
        lane("black-sea", "Black Sea crossing", BLACK_SEA, "west", rk="voyage", bidirectional=True),
        lane("maritime", "Maritime Silk Road (schematic)", MARITIME, "west", rk="voyage", goods=["spices", "silk"], bidirectional=True),
        lane("zq-route", "Zhang Qian's way", HEXI + TARIM_NORTH[1:] + route(KASHGAR, TORUGART, FERGANA)[1:], "china", rk="pilgrimage"),
        lane("xuanzang-route", "Xuanzang's road to India", XUANZANG, "china", rk="pilgrimage"),
        lane("polo-sea", "Polo by sea to Acre", POLO_SEA, "west", rk="voyage"),
        lane("polo-land", "Polo overland to Cathay", POLO_LAND, "mongol"),
        lane("plague-sea", "Plague ships from Kaffa", PLAGUE_SEA, "west", rk="voyage"),
        {"id": "han-reach", "kind": "region", "region_kind": "extent", "label": "Han reach in the West", "area": HEXI_AREA, "side": "china",
         "active": False, "conjectural": True},
        {"id": "abbasid-reach", "kind": "region", "region_kind": "influence", "label": "Abbasid Transoxiana", "area": ABBASID_TRANSOXIANA,
         "side": "persia", "active": False, "conjectural": True},
        {"id": "mongol-ruin", "kind": "region", "region_kind": "affected", "label": "Cities laid waste, 1219–1221", "area": MONGOL_RUIN,
         "side": "mongol", "active": False, "conjectural": True},
    ]

    return st.doc(
        schema=3,
        slug="silk-road",
        kind="trade_route",
        entity={"name": "Silk Road", "wikidata": "Q36288"},
        title="The Silk Road, c. 130 BC – 1453",
        date_label="2nd century BC – 15th century",
        year=-138,
        period={"start": {"year": -138}, "end": {"year": 1453}},
        camera={"center": [75.0, 38.0], "zoom": 2.6},
        intro=(
            "The Silk Road was a web of caravan tracks, oasis towns and sea lanes that joined China to India, Iran and "
            "the Mediterranean from the second century BC to the middle of the fifteenth century. Few people travelled its "
            "whole length: goods passed from one middleman to the next through the Tarim oases, Sogdian Samarkand, Merv and "
            "Parthian Ctesiphon. Along the same roads went Buddhism, papermaking, silk weaving and, in the end, plague. The "
            "story follows the road from Zhang Qian's missions through the Roman, Byzantine, Tang, Islamic and Mongol ages "
            "to the fall of Constantinople."
        ),
        outcome=("The road never closed at a single date. It is counted as active until the mid-fifteenth century, when, from 1453, "
                 "the Ottomans competed with other gunpowder empires for the overland routes and European states began to seek "
                 "alternatives."),
        uncertainty=(
            "Every route is drawn through named oases, passes, straits and capes to show which places the network joined, "
            "not the tracks used. The journeys of Zhang Qian, the monks of Justinian, the Sogdian embassy of 568, Xuanzang, "
            "Marco Polo and the plague ships are schematic; only Acre, Hormuz and Shangdu are fixed points of Polo's outward "
            "route. The hulls "
            "for Han, Tang and Abbasid reach and for the 1219–1221 devastation are drawn around named towns, not mapped "
            "frontiers. The Chüy Valley point is approximate. The road's beginning is put around 130 BC in one account and "
            "around 114 BC in another, both tied to Zhang Qian's missions. Xuanzang's journey is dated 629–644 in one account "
            "and 629–645 in another, and some versions start it in 627. At Talas, Chinese accounts say the Karluk mercenaries, "
            "two-thirds of the Tang army, defected to the Abbasids on the fifth day, while al-Dhahabi says they were Abbasid "
            "allies from the start. The papermaking story is doubted: paper was already in use in Central Asia, and Jonathan "
            "Bloom says it was used in Samarkand several decades before the battle. The siege of Kaffa is dated 1347 in one "
            "account and 1345–1346 in another. How the plague reached the Black Sea is debated: one view has Silk Road traders "
            "carry it west from Central Asia, while Mark Achtman argues from its dating that it was not carried along the Silk "
            "Road, and Ole Benedictow places its origin in a plague focus on the north-western shore of the Caspian."
        ),
        legend=[
            {"swatch": "#b91c1c", "label": "China and Chinese routes", "style": "dot"},
            {"swatch": "#0f766e", "label": "Oasis and Central Asian trade", "style": "dot"},
            {"swatch": "#0369a1", "label": "Iran and the caliphate", "style": "dot"},
            {"swatch": "#6d28d9", "label": "Rome, Byzantium and the West", "style": "dot"},
            {"swatch": "#b45309", "label": "Mongol world", "style": "dot"},
        ],
        sources=[
            {"title": "Silk Road — Wikipedia", "url": "https://en.wikipedia.org/wiki/Silk_Road", "kind": "web"},
            {"title": "Battle of Talas — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Talas", "kind": "web"},
            {"title": "Marco Polo — Wikipedia", "url": "https://en.wikipedia.org/wiki/Marco_Polo", "kind": "web"},
            {"title": "Black Death — Wikipedia", "url": "https://en.wikipedia.org/wiki/Black_Death", "kind": "web"},
            {"title": "Mongol invasion of Khwarazmia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mongol_invasion_of_Khwarazmia", "kind": "web"},
        ],
        sides=[
            {"id": "china", "name": "China", "color": "#b91c1c"},
            {"id": "oases", "name": "Oasis and Central Asian traders", "color": "#0f766e", "polity": {"name": "Sogdia", "wikidata": "Q486244"}},
            {"id": "persia", "name": "Iran and the caliphate", "color": "#0369a1"},
            {"id": "west", "name": "Rome, Byzantium and the West", "color": "#6d28d9"},
            {"id": "mongol", "name": "Mongol world", "color": "#b45309", "polity": {"name": "Mongol Empire", "wikidata": "Q12557"}},
            {"id": "ottoman", "name": "Ottoman Turks", "color": "#15803d"},
        ],
        units=[
            {"id": "zhang-qian", "side": "china", "kind": "expedition", "label": "Zhang Qian's embassy"},
            {"id": "han-caravan", "side": "china", "kind": "caravan", "label": "Han caravan"},
            {"id": "parthian-caravan", "side": "persia", "kind": "caravan", "label": "Parthian caravan"},
            {"id": "roman-ships", "side": "west", "kind": "merchant_ship", "label": "Roman ships from India"},
            {"id": "kushan-caravan", "side": "oases", "kind": "caravan", "label": "Kushan caravan"},
            {"id": "sogdian-caravan", "side": "oases", "kind": "caravan", "label": "Sogdian caravan"},
            {"id": "sogdian-embassy", "side": "oases", "kind": "group", "label": "Sogdian embassy, 568"},
            {"id": "xuanzang", "side": "china", "kind": "expedition", "label": "Xuanzang"},
            {"id": "tang-army", "side": "china", "kind": "army", "label": "Tang army"},
            {"id": "islamic-caravan", "side": "persia", "kind": "caravan", "label": "Caravan to Baghdad"},
            {"id": "mongol-army", "side": "mongol", "kind": "army", "label": "Mongol army"},
            {"id": "polo", "side": "west", "kind": "expedition", "label": "Marco Polo"},
            {"id": "plague-ship", "side": "west", "kind": "merchant_ship", "label": "Genoese galleys"},
            {"id": "timurid-caravan", "side": "oases", "kind": "caravan", "label": "Samarkand caravan"},
        ],
        features=features,
    )
