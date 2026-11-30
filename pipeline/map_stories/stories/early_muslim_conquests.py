"""The early Muslim conquests, 632-661 — map story builder (schema 3, expansion).

Whole-span replay of the Rashidun Caliphate's growth: the Ridda wars in Arabia, Khalid
ibn al-Walid in Iraq and Syria, Yarmuk, Jerusalem, al-Qadisiyya and Ctesiphon, Egypt,
Nahavand and the fall of the Sasanians, the Maghreb raid of 647, Cyprus and the first
fleets, and the First Fitna. The caliphate's land is one growing region; each army's
route is a line that lengthens step by step.

Anchors: battle and city points from each article's Wikidata P625 (Yarmuk, Ajnadayn,
Fahl, Heliopolis, Jalula, Siffin, Camel, Masts, Yamama, Ctesiphon, Damascus,
Jerusalem); towns from OSM through `places`. Wikidata gives Nahavand the same point as
al-Qadisiyya (44.5, 31.58), which is wrong for Nahavand, so Nahavand uses the town's
own OSM point and is conjectural; Qadisiyya's point is marked conjectural too. Facts
from the Wikipedia articles "Rashidun Caliphate" (history, military expansion,
crisis sections), "Arab conquest of Egypt", "Muslim conquest of the Maghreb" and
"Muslim conquest of Cyprus", read through `research`. All routes, regions and the
positions of armies between named places are reconstructions (`conjectural`).
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
MEDINA = (39.61112, 24.47115)          # OSM
MECCA = (39.82687, 21.42085)           # OSM
TAIF = (40.41583, 21.27028)            # OSM
SANAA = (44.2, 15.35)                  # OSM
YAMAMA = (46.45665, 24.88666)          # Battle of al-Yamama P625
KUFA = (44.40311, 32.03444)            # OSM (Hira lay beside it)
ANBAR = (43.78757, 33.35321)           # Fallujah, OSM (Anbar's ruins nearby)
BASRA = (47.8091, 30.49524)            # OSM
DUMAT = (39.86673, 29.80592)           # Dumat al-Jandal, OSM
FIRAZ = (41.6, 34.45)                  # conjectural: the Euphrates frontier at Firaz
PALMYRA = (38.25926, 34.55266)         # Tadmur, OSM
BOSRA = (36.48057, 32.51914)           # OSM
AJNADAYN = (34.95, 31.68333)           # Battle of Ajnadayn P625
DAMASCUS = (36.29194, 33.51306)        # Siege of Damascus P625
FAHL = (35.61667, 32.45)               # Battle of Fahl P625
HOMS = (36.71667, 34.73333)            # Emesa, OSM
YARMUK = (35.95472, 32.81417)          # Battle of the Yarmuk P625
JERUSALEM = (35.2167, 31.7833)         # First Muslim conquest of Jerusalem P625
GAZA = (34.45814, 31.51287)            # OSM
HAIFA = (34.99839, 32.81912)           # OSM
BEIRUT = (35.50256, 33.88923)          # OSM
LATAKIA = (35.78, 35.52)               # coast at Latakia, OSM (centroid is inland)
ANTIOCH = (36.16376, 36.20365)         # OSM
ALEPPO = (37.16373, 36.19924)          # OSM
QINNASRIN = (37.0, 36.0)               # conjectural: Qinnasrin south-west of Aleppo
AQABA = (35.00754, 29.52665)           # OSM
TABUK = (36.56705, 28.40125)           # OSM
TARSUS = (34.89515, 36.91648)          # OSM
CILICIAN_GATES = (34.77, 37.28)        # conjectural pass vertex
KAYSERI = (35.48732, 38.7219)          # Caesarea Mazaca, OSM
KARAMAN_MARASH = (36.93, 37.58)        # Kahramanmaras, vertex for the Taurus frontier
QADISIYYA = (44.40, 31.86)             # likely site per the battle article: a field ~19 km south of Kufa (2024)
CTESIPHON = (44.58083, 33.09361)       # Ctesiphon P625
JALULA = (45.1667, 34.2833)            # Battle of Jalula P625
QASR_SHIRIN = (45.57, 34.51)           # vertex on the Zagros road
KERMANSHAH = (47.07, 34.31)            # vertex on the Zagros road
NAHAVAND = (48.37162, 34.18969)        # Nahavand town, OSM (Wikidata point wrong)
HAMADAN = (48.51525, 34.79929)         # OSM
AHVAZ = (48.67, 31.32)                 # vertex for Khuzestan
REY = (51.43666, 35.59035)             # OSM
ISFAHAN = (51.665, 32.67079)           # OSM
SHIRAZ = (52.5378, 29.60602)           # OSM
DAMGHAN = (54.0, 36.4)                 # conjectural vertex on the Khurasan road
NISHAPUR = (58.79223, 36.21056)        # OSM
ISTAKHR = (52.9094, 29.9817)           # DB point
KERMAN = (57.0678, 30.2911)            # Kirman, DB point
ZARANJ = (61.86, 30.96)                # Sakastan, DB point
HERAT_V = (62.2162, 34.3491)           # Herat, DB point: conjectural vertex on the road to Merv
JABIYA = (35.9967, 32.9189)            # DB point
MERV = (61.83985, 37.59401)            # Mary, OSM
EL_ARISH = (33.79835, 31.12364)        # OSM
PELUSIUM = (32.54029, 31.0428)         # OSM
BILBEIS = (31.56463, 30.41876)         # OSM
HELIOPOLIS = (31.28889, 30.12944)      # Battle of Heliopolis P625
BABYLON = (31.23495, 30.00755)         # fortress of Babylon at Old Cairo, OSM
ALEXANDRIA = (29.89517, 31.19918)      # OSM
LUXOR = (32.64719, 25.7021)            # Thebaid, OSM
MARSA_MATRUH = (27.23953, 31.35286)    # OSM
TOBRUK = (23.96, 32.07738)             # OSM
DERNA = (22.63832, 32.75938)           # OSM
BARQA = (20.83274, 32.48532)           # Barce / Al Marj, OSM
AJDABIYA = (20.22336, 30.75496)        # OSM
SIRTE = (16.58362, 31.20596)           # OSM
TRIPOLI = (13.17779, 32.89667)         # OSM
GABES = (10.10044, 33.88781)           # OSM
SUFETULA = (9.12034, 35.24034)         # Sbeitla, OSM
SALAMIS = (33.90249, 35.1793)          # Salamis (Constantia), OSM
CAPE_GRECO = (34.08, 34.96)            # vertex
HERAKLION = (25.13328, 35.33908)       # Crete, OSM
RHODES = (28.22737, 36.44372)          # Rhodes city, OSM
MASTS = (30.26073, 36.28189)           # Battle of the Masts P625 (off Lycia)
SIFFIN = (39.0167, 35.95)              # Battle of Siffin P625
CAMEL = (47.8167, 30.5)                # Battle of the Camel P625 (near Basra)
RAQQA = (39.00892, 35.94968)           # OSM

# ── route lines: waypoints in marching order ────────────────────────────────
L_RIDDA = [MEDINA, (42.3, 25.0), (44.5, 25.0), YAMAMA]
L_IRAQ = [YAMAMA, (47.0, 27.2), (47.4, 29.0), (46.3, 30.6), KUFA, ANBAR, (42.5, 32.3), (41.0, 31.0), DUMAT, (40.4, 32.4), (41.0, 33.6), FIRAZ]
L_DESERT = [FIRAZ, (39.6, 34.3), PALMYRA, (37.0, 34.0), (36.4, 33.5), BOSRA]
L_SYRIA = [BOSRA, AJNADAYN, DAMASCUS, FAHL, (36.3, 33.5), (36.55, 34.2), HOMS]
L_YARMUK = [HOMS, (36.3, 33.6), (36.0, 33.0), YARMUK]
L_JERUSALEM = [YARMUK, (35.8, 32.2), JERUSALEM]
L_UMAR = [MEDINA, (37.8, 26.6), TABUK, (36.3, 29.5), (35.9, 30.8), (36.0, 31.9), JABIYA, JERUSALEM]
L_NORTH = [HOMS, (36.9, 35.5), QINNASRIN, ALEPPO, (36.5, 36.2), ANTIOCH]
L_SAD = [MEDINA, (42.2, 26.2), (43.4, 28.5), (44.0, 30.5), QADISIYYA]
L_CTES = [QADISIYYA, (44.3, 32.4), (44.5, 32.8), CTESIPHON, (45.0, 33.7), JALULA]
L_EGYPT = [GAZA, (34.1, 31.3), EL_ARISH, PELUSIUM, BILBEIS, HELIOPOLIS, BABYLON, (30.8, 30.5), ALEXANDRIA]
L_NUMAN = [KUFA, (44.4, 32.6), CTESIPHON, JALULA, QASR_SHIRIN, KERMANSHAH, NAHAVAND]
L_EAST = [NAHAVAND, HAMADAN, REY, DAMGHAN, NISHAPUR, MERV]
L_YAZD = [CTESIPHON, QASR_SHIRIN, KERMANSHAH, HAMADAN]
L_YAZD2 = [NAHAVAND, ISFAHAN, ISTAKHR, KERMAN, ZARANJ, HERAT_V, MERV]
L_CYR = [ALEXANDRIA, MARSA_MATRUH, TOBRUK, DERNA, BARQA]
L_TRIP = [BARQA, AJDABIYA, SIRTE, (15.1, 32.4), TRIPOLI]
L_SUF = [TRIPOLI, GABES, (9.2, 34.5), SUFETULA]
L_FLEET1 = [LATAKIA, (34.9, 35.5), SALAMIS]
L_FLEET2 = [SALAMIS, CAPE_GRECO, (33.7, 34.72), (33.0, 34.45), (31.0, 34.5), (27.5, 34.8), (26.2, 35.2), (26.5, 35.8), (27.6, 36.1), RHODES]
L_ANATOLIA = [DAMASCUS, HOMS, (36.5, 35.5), ANTIOCH, (36.25, 36.6), (36.15, 36.95), (35.4, 37.0), TARSUS, CILICIAN_GATES, KAYSERI]
L_ALI = [MEDINA, (42.0, 26.5), (44.5, 28.3), (46.5, 29.6), BASRA, (46.0, 31.2), KUFA, ANBAR, (42.3, 34.5), (40.6, 35.4), SIFFIN]
L_MUAWIYA = [DAMASCUS, HOMS, (36.9, 35.5), ALEPPO, (38.0, 36.1), SIFFIN]


def _line(*segments: list) -> list:
    """Join waypoint segments (each starting where the last ended) into one route line."""
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts)


def _sea(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts, sea=True)


def _hull(*pts, km: float = 35) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── the caliphate's land at each stage (schematic hulls around named places) ─
ARABIA = _hull(MEDINA, MECCA, TAIF, YAMAMA, SANAA, (47.0, 27.0), km=50)
IRAQ_633 = _hull(KUFA, ANBAR, (46.0, 31.3), km=25)
SYRIA_634 = _hull(BOSRA, DAMASCUS, AJNADAYN, FAHL, km=30)
SYRIA_635 = _hull(BOSRA, DAMASCUS, AJNADAYN, FAHL, HOMS, km=30)
SYRIA_636 = _hull(BOSRA, YARMUK, km=30)
SYRIA_637 = _hull(GAZA, HAIFA, BEIRUT, LATAKIA, ANTIOCH, ALEPPO, PALMYRA, BOSRA, AQABA, km=18)
MESOPOTAMIA_637 = _hull(ANBAR, CTESIPHON, JALULA, KUFA, (47.0, 31.0), km=35)
EGYPT_641 = merge_rings(_hull(PELUSIUM, ALEXANDRIA, BABYLON, km=30), _hull(BABYLON, LUXOR, km=30))
ZAGROS_642 = _hull(JALULA, HAMADAN, NAHAVAND, AHVAZ, (47.0, 31.0), km=40)
PERSIA_651 = _hull(HAMADAN, REY, NISHAPUR, MERV, SHIRAZ, ISFAHAN, AHVAZ, km=40)
CYRENAICA = merge_rings(_hull(ALEXANDRIA, MARSA_MATRUH, TOBRUK, km=25), _hull(TOBRUK, DERNA, BARQA, km=25))
TAURUS = _hull(ANTIOCH, ALEPPO, TARSUS, KARAMAN_MARASH, km=30)
TRIPOLITANIA = merge_rings(_hull(BARQA, AJDABIYA, km=25), _hull(AJDABIYA, SIRTE, km=25),
                           _hull(SIRTE, (15.1, 32.4), TRIPOLI, km=25), _hull(TRIPOLI, GABES, SUFETULA, km=25))
SYRIA_MUAWIYA = _hull(DAMASCUS, HOMS, ALEPPO, JERUSALEM, BEIRUT, km=25)
IRAQ_ALI = _hull(KUFA, BASRA, ANBAR, CTESIPHON, km=35)

CALIPHATE = ("Rashidun Caliphate", "Q12490507")
BYZANTINE = ("Byzantine Empire", "Q12544")
SASANIAN = ("Sasanian Empire", "Q83891")


def polities(caliph: str | None = None, byz: str | None = None, sas: str | None = None) -> list[dict]:
    out = [ent(*CALIPHATE, role=caliph, show=True)]
    if byz is not None:
        out.append(ent(*BYZANTINE, role=byz, show=True))
    if sas is not None:
        out.append(ent(*SASANIAN, role=sas, show=True))
    return out


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    def grow(area) -> None:  # noqa: ANN001
        st.state("caliphate", active=True, area=area)

    # 1 ── Jun 632 – Mar 633
    st.step("ridda", "The Ridda wars in Arabia", "June 632 – March 633", """
        When Muhammad died in June 632 the new community in Medina faced revolt. Tribes across the peninsula
        refused obedience or the alms tax, and several leaders claimed prophethood; only Mecca, Medina, the Banu
        Thaqif of Taif and the Banu Abd al-Qays of Oman stayed firm. Abu Bakr, the first caliph, split his forces into corps, sent the strongest under
        Khalid ibn al-Walid, and chose his order: first the tribes near Medina, then those between Najd and
        al-Bahrayn, last the strongest enemy, Musaylima, who claimed to be a prophet, in al-Yamama. Khalid beat Musaylima at the
        battle of al-Yamama in December 632. By the Muslim year 12, which began on 18 March 633, the peninsula was
        united under the caliph.""",
        date=when(632, 6, end=(633, 3)), camera={"center": [43.0, 24.0], "zoom": 5.2},
        entities=polities("peninsula reunited by March 633")
        + [ent("Abu Bakr", "Q334923", role="first caliph, 632-634"), ent("Khalid ibn al-Walid", "Q26918", role="strongest corps commander"),
           ent("Ridda wars", "Q1348630", role="632-633"), ent("Battle of al-Yamama", "Q2456292", role="Musaylima beaten"),
           ent("Medina", "Q35484", role="seat of the caliph"), ent("Mecca", "Q5806", role="stayed loyal")])
    grow(ARABIA)
    st.state("medina", active=True)
    st.state("mecca", active=True)
    st.state("yamama", active=True, state="contested")
    st.state("route-ridda", active=True, line=_line(L_RIDDA))
    st.put("khalid", start=offset(MEDINA, east=0, north=-8_000), move="march", via=L_RIDDA[1:-1], at=offset(YAMAMA, east=-10_000, north=-4_000),
           mlabel="against Musaylima", state="engaged")
    conj()
    st.note(offset(YAMAMA, east=30_000, north=40_000), "Musaylima defeated, December 632", "clash")

    # 2 ── Apr – Dec 633
    st.step("iraq", "Khalid in Iraq", "April – December 633", """
        After the Ridda wars Abu Bakr sent Khalid against the Sasanian frontier. Khalid entered southern Iraq with
        about 18,000 men and won four battles in a row: Chains and the River in April 633, Walaja and Ullais in
        May. Hira fell in the last week of May, Anbar after a siege in July, and Ayn al-Tamr soon after. A call
        for help took him to Dumat al-Jandal in northern Arabia in August, where he defeated the rebels. In
        November he broke the Persian and Christian Arab auxiliaries assembling against him one by one, and in
        December, at the border city of Firaz, beat the combined Sasanian, Byzantine and Christian Arab forces,
        the last battle of his conquest of Iraq.""",
        date=when(633, 4, end=(633, 12)), camera={"center": [44.0, 31.5], "zoom": 6.0},
        entities=polities("takes southern Iraq", sas="loses the Euphrates lowlands")
        + [ent("Battle of Chains", "Q2026625", role="April 633"), ent("Battle of Walaja", "Q2542830", role="May 633, a pincer"),
           ent("Muslim conquest of Persia", "Q887684", role="633-651")])
    grow(merge_rings(ARABIA, IRAQ_633))
    st.state("yamama", state=None)
    st.state("hira", active=True, state="captured", held_by="caliphate")
    st.state("anbar", active=True, state="captured", held_by="caliphate")
    st.state("dumat", active=True)
    st.state("route-iraq", active=True, line=_line(L_IRAQ))
    st.put("khalid", start=offset(YAMAMA, east=-10_000, north=-4_000), move="march", via=L_IRAQ[1:-1], at=offset(FIRAZ, east=-6_000, north=-8_000),
           state="ready", mlabel="Hira, Anbar, Dumat, Firaz")
    conj()
    st.note(offset(KUFA, east=-35_000, north=-30_000), "Hira falls, May 633", "capture")

    # 3 ── Jun – Sep 634
    st.step("syria-634", "Across the desert to Syria", "April – September 634", """
        Abu Bakr sent four armies into Byzantine Syria and ordered Khalid to bring half his troops from Iraq.
        Khalid took an unconventional route, a perilous march across the Syrian Desert (five days in one account; another
        counts six days through a waterless trek), and appeared in the north of the
        province, taking the border forts. At Bosra he took over the combined command, and the town, the Ghassanid
        capital, surrendered after a short siege, in May or July 634. At Ajnadayn, in July or August 634 or, by another
        dating, January 635, the Muslims beat a Byzantine army, the first great
        pitched battle between the two sides. Damascus fell after a siege, on 19 September 634 in some accounts; in
        another it capitulated in August or September 635, after Fahl. A last attack on the retreating
        garrison at Marj al-Dibaj followed.""",
        date=when(634, 4, end=(634, 9)), camera={"center": [37.0, 33.0], "zoom": 6.2},
        entities=polities("invades Syria", byz="loses central Syria")
        + [ent("Battle of Bosra", "Q2756897", role="Ghassanid capital, surrendered 634"), ent("Battle of Ajnadayn", "Q888904", role="first great pitched battle"),
           ent("Siege of Damascus", "Q639827", role="taken 634 or 635"), ent("Muslim conquest of Syria", "Q248984", role="634-638"),
           ent("Damascus", "Q3766", role="Byzantine stronghold")])
    grow(merge_rings(ARABIA, IRAQ_633, SYRIA_634))
    st.state("route-iraq", active=False)
    st.state("hira", active=False)
    st.state("anbar", active=False)
    st.state("dumat", active=False)
    st.state("bosra", active=True, state="captured", held_by="caliphate")
    st.state("ajnadayn", active=True, state="contested")
    st.state("damascus", active=True, state="captured", held_by="caliphate")
    st.state("route-desert", active=True, line=_line(L_DESERT))
    st.state("route-syria", active=True, line=_line(L_DESERT, L_SYRIA[:3]))
    st.put("khalid", start=offset(FIRAZ, east=-6_000, north=-8_000), move="march", via=L_DESERT[1:-1], at=offset(BOSRA, east=-4_000, north=6_000),
           mlabel="across the Syrian Desert")
    conj()
    st.put("syria-army", at=offset(BOSRA, east=8_000, north=-4_000), mlabel="the four Syrian corps")
    st.put("syria-army", move="march", via=[AJNADAYN, (35.5, 32.8)], at=offset(DAMASCUS, east=8_000, north=-6_000))
    conj()
    st.note(offset(AJNADAYN, east=-40_000, north=-20_000), "Ajnadayn: Byzantine army beaten", "clash")

    # 4 ── Aug 634 – Mar 636
    st.step("umar-syria", "Umar succeeds; Fahl and Emesa", "August 634 – March 636", """
        Abu Bakr died on 22 August 634 and Umar took his place. Abu Ubayda ibn al-Jarrah replaced Khalid as
        overall commander, at once on Umar's order in one account, probably after the Yarmuk in another, and he
        kept Khalid at his side. In Iraq the reinforcement under Abu Ubayd was beaten at
        the Battle of the Bridge in October, and al-Muthanna saved the army from complete disaster by defending a
        bridge over the Euphrates. In Syria the last large
        Byzantine garrison fell at Fahl on 23 January 635, the key to Palestine, and an army sent by Heraclius
        was destroyed at Marj al-Rum. Emesa, which had bought a year's truce, was taken after a siege, in
        March 636 in one account, in December 635 or January 636 in another.""",
        date=when(634, 8, end=(636, 3)), camera={"center": [37.0, 33.8], "zoom": 6.0},
        entities=polities("Umar succeeds Abu Bakr", byz="loses Palestine's gate and Emesa")
        + [ent("Umar", "Q8467", role="second caliph, 634-644"), ent("Abu Ubayda ibn al-Jarrah", "Q747731", role="supreme commander in Syria"),
           ent("Battle of Fahl", "Q1030249", role="23 January 635"), ent("Battle of the Bridge", "Q2067496", role="Muslim defeat, October 634")])
    grow(merge_rings(ARABIA, SYRIA_635))
    st.state("ajnadayn", state=None)
    st.state("fahl", active=True, state="contested")
    st.state("homs", active=True, state="captured", held_by="caliphate")
    st.state("route-syria", line=_line(L_DESERT, L_SYRIA))
    st.put("khalid", move="march", via=L_SYRIA[3:-1], at=offset(HOMS, east=-8_000, north=-8_000), mlabel="Fahl, then north to Emesa")
    conj()
    st.put("syria-army", move="march", via=L_SYRIA[3:-1], at=offset(HOMS, east=-14_000, north=-14_000))
    conj()
    st.note(offset(BOSRA, east=-60_000, north=-45_000), "Fahl: the last large garrison, 23 January 635", "clash")

    # 5 ── Aug 636
    st.step("yarmuk", "The Battle of the Yarmuk", "15-20 August 636", """
        Heraclius sent a great army to retake Syria. Abu Ubayda gave up the conquered towns, returned the tribute
        he had gathered and withdrew to the plain of the Yarmuk, where Khalid urged the whole army to gather. The
        Muslims arrived in early July, a week or two before the Byzantines. In the six days of fighting from 15
        August Abu Ubayda handed command to Khalid, and the Muslims defeated the numerically superior imperial
        army. Syria lay open: the victory effectively ended Byzantine rule there.""",
        date=when(636, 8, end=(636, 8, 20)), camera={"center": [36.2, 33.0], "zoom": 7.0},
        entities=polities("Syria opens", byz="field army destroyed")
        + [ent("Battle of the Yarmuk", "Q194226", role="Rashidun victory, 15-20 August 636"), ent("Khalid ibn al-Walid", "Q26918", role="given command in the battle")])
    grow(merge_rings(ARABIA, SYRIA_636))
    st.state("fahl", state=None)
    st.state("damascus", active=False)
    st.state("yarmuk", active=True, state="contested")
    st.state("route-yarmuk", active=True, line=_line(L_YARMUK))
    st.put("khalid", start=offset(HOMS, east=-8_000, north=-8_000), move="march", via=L_YARMUK[1:-1], at=offset(YARMUK, east=6_000, north=-4_000), state="engaged")
    conj()
    st.put("syria-army", start=offset(HOMS, east=-14_000, north=-14_000), move="march", via=L_YARMUK[1:-1], at=offset(YARMUK, east=8_000, north=4_000), state="engaged")
    conj()
    st.put("byz-army", at=offset(YARMUK, east=-9_000, north=6_000), state="destroyed", mlabel="Heraclius' army")
    st.note(offset(YARMUK, east=-40_000, north=-30_000), "Byzantine army routed", "clash")

    # 6 ── Nov 636 – Oct 637
    st.step("jerusalem", "Jerusalem and northern Syria", "November 636 – October 637", """
        After Yarmuk Abu Ubayda held a council of war on the next target. In one account the commanders settled
        on Jerusalem; in another, unable to choose between Jerusalem and Caesarea, Abu Ubayda wrote to Umar, who
        ordered them to take Jerusalem. The siege brought great hunger, and the city agreed to
        surrender to Caliph Umar in person on generous terms: protection, freedom of worship, no churches turned
        into mosques and a lighter tax than Byzantium's. Umar came in person, by way of Jabiya,
        dressed plainly, and prayed outside the Church of the Holy Sepulchre. One account has him arrive in early
        April 637; the surrender is dated to 637 or 638, and academic historians tend to prefer 638. Abu Ubayda and Khalid went north:
        Qinnasrin fell in June 637, Aleppo in October, and Antioch on 30 October after the Iron Bridge. For
        centuries afterwards the line between Christian and Muslim lands ran along the border between Anatolia
        and Syria.""",
        date=when(636, 11, end=(637, 10)), camera={"center": [36.5, 33.6], "zoom": 5.8},
        entities=polities("Jerusalem and the north", byz="loses Syria and Palestine")
        + [ent("First Muslim conquest of Jerusalem", "Q815154", role="surrendered to Umar, 637 or 638"), ent("Jerusalem", "Q1218", role="surrendered on terms"),
           ent("Umar", "Q8467", role="came to Jerusalem")])
    grow(merge_rings(ARABIA, SYRIA_637))
    st.state("yarmuk", state=None)
    st.state("damascus", active=True)
    st.state("jerusalem", active=True, state="captured", held_by="caliphate")
    st.state("antioch", active=True, state="captured", held_by="caliphate")
    st.state("aleppo", active=True, state="captured", held_by="caliphate")
    st.state("route-north", active=True, line=_line(L_NORTH))
    st.state("route-umar", active=True, line=_line(L_UMAR))
    st.put("umar", start=offset(MEDINA, east=0, north=6_000), move="march", via=L_UMAR[1:-1], at=offset(JERUSALEM, east=-5_000, north=-4_000),
           mlabel="Umar to Jerusalem")
    conj()
    st.put("khalid", start=offset(YARMUK, east=6_000, north=-4_000), move="march", via=L_NORTH[1:-1], at=offset(ANTIOCH, east=14_000, north=-12_000), state="ready",
           mlabel="Qinnasrin, Aleppo, Antioch")
    conj()
    st.put("syria-army", start=offset(YARMUK, east=8_000, north=4_000), move="march", via=L_NORTH[1:-1], at=offset(ANTIOCH, east=22_000, north=-16_000), state="ready")
    conj()
    st.hide("byz-army")

    # 7 ── Nov 636
    st.step("qadisiyya", "Al-Qadisiyya", "16-19 November 636", """
        After Khalid left for Syria the Sasanians set out to win back Iraq, and the Muslims fell back to the edge
        of the Arabian desert. Umar raised a new army under Sa'd ibn Abi Waqqas and sent it into Iraq, in May 636,
        before the Yarmuk, or only after it by one account; after the Yarmuk he reinforced it with veterans from
        the Syrian front. At al-Qadisiyya, near modern Najaf, the Persians prevailed at first, but on the fourth and
        last day the Persian commander Rostam Farrokhzad was killed, in circumstances the accounts tell
        differently, and the Sasanian front collapsed. The road to the Sasanian capital was open.""",
        date=when(636, 11, 16, end=(636, 11, 19)), camera={"center": [44.5, 32.0], "zoom": 6.9},
        entities=polities("wins Iraq's gate", sas="army broken, Rostam killed")
        + [ent("Battle of al-Qadisiyyah", "Q836844", role="16-19 November 636"), ent("Sa'd ibn Abi Waqqas", "Q380184", role="commander"),
           ent("Yazdegerd III", "Q208463", role="last Sasanian king")])
    grow(merge_rings(ARABIA, SYRIA_637))
    st.state("route-umar", active=False)
    st.state("qadisiyya", active=True, state="contested")
    st.state("ctesiphon", active=True)
    st.state("route-sad", active=True, line=_line(L_SAD))
    st.hide("umar")
    st.hide("khalid")
    st.hide("syria-army")
    st.put("sad", start=offset(MEDINA, east=0, north=6_000), move="march", via=L_SAD[1:-1], at=offset(QADISIYYA, east=-6_000, north=-8_000), state="engaged",
           mlabel="reinforced from Syria")
    conj()
    st.put("persian-army", at=offset(QADISIYYA, east=10_000, north=8_000), state="routed", mlabel="Rostam's army")
    st.put("yazdegerd", at=offset(CTESIPHON, east=0, north=6_000))
    st.note(offset(QADISIYYA, east=30_000, north=-35_000), "Rostam killed on the last day", "death")

    # 8 ── Jan – Apr 637
    st.step("ctesiphon", "Ctesiphon falls", "January – April 637", """
        The army moved on the Sasanian capital and besieged Ctesiphon from January 637. Yazdegerd III abandoned it
        after a short siege and withdrew into the foothills of the Zagros to regroup; the Arabs took the city in
        March and followed him east. They defeated a large Sasanian counterattack at Jalula, and fought
        other engagements at Qasr-e Shirin and Masabadhan. By the middle of the seventh century the Arabs held
        all of Mesopotamia, including the province of Khuzestan. Umar is said to have been unwilling to send
        his troops through the Zagros onto the plateau.""",
        date=when(637, 1, end=(637, 4)), camera={"center": [45.2, 33.4], "zoom": 6.6},
        entities=polities("takes the Sasanian capital", sas="loses Mesopotamia")
        + [ent("Siege of Ctesiphon", "Q4118093", role="January-March 637"), ent("Ctesiphon", "Q192541", role="capital taken, March 637"),
           ent("Battle of Jalula", "Q2700721", role="counterattack beaten, April 637")])
    grow(merge_rings(ARABIA, MESOPOTAMIA_637, SYRIA_637))
    st.state("qadisiyya", state=None)
    st.state("ctesiphon", state="captured", held_by="caliphate")
    st.state("jalula", active=True, state="contested")
    st.state("route-sad", line=_line(L_SAD, L_CTES))
    st.put("sad", move="march", via=L_CTES[1:-1], at=offset(JALULA, east=-6_000, north=-8_000), state="ready",
           mlabel="Hashim ibn Utba to Jalula")
    conj()
    st.put("yazdegerd", move="retreat", via=L_YAZD[1:-1], at=offset(HAMADAN, east=-8_000, north=-6_000), mlabel="into the Zagros")
    conj()
    st.hide("persian-army")

    # 9 ── Dec 639 – Nov 641
    st.step("egypt", "Amr ibn al-As takes Egypt", "December 639 – November 641", """
        Egypt, the Byzantine granary, had been held by the Sasanians for a decade until 629. In one account Amr ibn al-As began
        the conquest on his own initiative; in another he persuaded Umar to approve it, and the caliph is said to
        have had a change of heart too late to stop it. In December 639 Amr entered Sinai, took Pelusium and beat a counterattack at Bilbeis.
        He then turned not on Alexandria but on the fortress of Babylon, near modern Cairo, and in July 640 took
        Heliopolis. The walled towns of the Delta, protected by water, held out for a year
        or more, as Amr lacked siege machinery, but Alexandria surrendered by a treaty of 8 November 641, and Upper Egypt (the Thebaid) yielded almost
        without a fight.""",
        date=when(639, 12, end=(641, 11)), camera={"center": [31.5, 30.2], "zoom": 6.4},
        entities=polities("takes the Nile valley", byz="loses Egypt")
        + [ent("Arab conquest of Egypt", "Q317519", role="639-642"), ent("Amr ibn al-As", "Q314781", role="conqueror of Egypt"),
           ent("Battle of Heliopolis", "Q2237576", role="6 July 640"), ent("Siege of Alexandria", "Q815105", role="surrendered by treaty, 641"),
           ent("Alexandria", "Q87", role="Egypt's capital")])
    grow(merge_rings(ARABIA, MESOPOTAMIA_637, SYRIA_637, EGYPT_641))
    st.state("jalula", state=None)
    st.state("route-egypt", active=True, line=_line(L_EGYPT))
    st.state("heliopolis", active=True, state="contested")
    st.state("alexandria", active=True, state="captured", held_by="caliphate")
    st.state("babylon", active=True, state="captured", held_by="caliphate")
    st.state("pelusium", active=True, state="captured", held_by="caliphate")
    st.hide("sad")
    st.hide("yazdegerd")
    st.put("amr", start=offset(GAZA, east=-6_000, north=8_000), move="march", via=L_EGYPT[1:-1], at=offset(ALEXANDRIA, east=14_000, north=-10_000),
           mlabel="Pelusium, Babylon, Alexandria")
    conj()
    st.note(offset(HELIOPOLIS, east=40_000, north=40_000), "Heliopolis taken, July 640", "clash")

    # 10 ── 641/642
    st.step("nahavand", "Nahavand, the victory of victories", "642", """
        Yazdegerd raised a new army, which made a stand in 642 at Nahavand, some forty miles south of Hamadan.
        Umar's general al-Nu'man ibn Muqrin attacked and defeated it; both he and the Persian commander Firuzan
        died in the battle. The Muslims called it the victory of victories, and the Persians were never again
        able to offer effective resistance as one army. The Sasanians then lost the surrounding cities,
        including Isfahan.""",
        date=when(642), camera={"center": [47.0, 33.8], "zoom": 6.4},
        entities=polities("the western plateau", sas="last field army lost")
        + [ent("Battle of Nahavand", "Q603549", role="642"), ent("Yazdegerd III", "Q208463", role="raised his last army")])
    grow(merge_rings(ARABIA, MESOPOTAMIA_637, SYRIA_637, EGYPT_641, ZAGROS_642))
    st.state("heliopolis", state=None)
    st.state("nahavand", active=True, state="contested", conjectural=True)
    st.state("route-numan", active=True, line=_line(L_NUMAN))
    st.hide("amr")
    st.put("numan", start=offset(KUFA, east=-6_000, north=-4_000), move="march", via=L_NUMAN[1:-1], at=offset(NAHAVAND, east=-10_000, north=-6_000), state="engaged",
           mlabel="al-Nu'man ibn Muqrin")
    conj()
    st.put("yazdegerd", at=offset(HAMADAN, east=-8_000, north=-6_000))

    # 11 ── 642-651
    st.step("persia-fall", "The fall of the Sasanian Empire", "642-651", """
        The conquest of the plateau was slow, since distances were great and towns and fortresses had to be taken
        one by one. Yazdegerd fled with a dwindling band from Isfahan to Istakhr, Kirman and Sakastan, and at
        last to Merv in Khurasan; a miller killed him near Merv in 651. From 642 the armies took Iran, then
        Khurasan, Makran and the lands of the Caucasus, some of which had to be won again under Uthman, who
        succeeded Umar in 644. One account adds Transoxania to Umar's conquests; another has Umar forbid his
        general Ahnaf ibn Qays to cross the Oxus. Yazdegerd's death ended the Sasanian Empire, the conquest of Persia
        was complete by 651, and under Uthman the caliphate's frontier reached the Oxus and the lower Indus.""",
        date=when(642, end=(651,)), camera={"center": [54.0, 34.0], "zoom": 4.6},
        entities=polities("the whole Iranian plateau", sas="ends 651")
        + [ent("Muslim conquest of Persia", "Q887684", role="completed in 651"), ent("Uthman", "Q37731", role="third caliph from 644"),
           ent("Yazdegerd III", "Q208463", role="killed near Merv, 651")])
    grow(merge_rings(ARABIA, MESOPOTAMIA_637, SYRIA_637, EGYPT_641, ZAGROS_642, PERSIA_651))
    st.state("nahavand", state=None)
    st.state("merv", active=True)
    st.state("route-east", active=True, line=_line(L_EAST))
    st.hide("numan")
    st.put("east-army", start=offset(NAHAVAND, east=-10_000, north=-6_000), move="march", via=L_EAST[1:-1],
           at=offset(MERV, east=-20_000, north=-10_000), state="ready", mlabel="schematic advance")
    conj()
    st.put("yazdegerd", move="retreat", via=L_YAZD2[1:-1], at=offset(MERV, east=4_000, north=6_000), state="killed",
           mlabel="Isfahan, Istakhr, Kirman, Sakastan, Merv")
    conj()
    st.note(offset(MERV, east=-80_000, north=-90_000), "Yazdegerd murdered; the last Sasanian king", "death")

    # 12 ── 647
    st.step("maghreb", "Cyrenaica, Tripoli and Sufetula", "647", """
        With the Byzantines gone from Egypt, the exarch Gregory declared the African province independent.
        Abd Allah ibn Sa'd, governor of Egypt, sent raiding parties west, and Uthman approved a full campaign with
        10,000 reinforcements. The army assembled in Cyrenaica and went on to take Tripoli and then Sufetula,
        Gregory's capital, where Gregory was killed in 647; by Ibn al-Athir's account the winning tactics were
        Abd Allah ibn al-Zubayr's. The Africans
        paid tribute and the Muslims left, withdrawing to Barqa; no annexation followed. After the First Fitna
        they pulled back to Egypt, and the next invasion came only in 664.""",
        date=when(647), camera={"center": [16.0, 32.8], "zoom": 5.0},
        entities=polities("raids Tripolitania and Byzantine Africa", byz="Exarchate of Africa shaken")
        + [ent("Muslim conquest of the Maghreb", "Q925960", role="647-709"), ent("Uthman", "Q37731", role="approved the campaign")])
    grow(merge_rings(ARABIA, MESOPOTAMIA_637, SYRIA_637, EGYPT_641, ZAGROS_642, PERSIA_651, CYRENAICA))
    st.state("merv", state=None)
    st.state("route-east", active=False)
    st.state("route-numan", active=False)
    st.state("barqa", active=True, state="captured", held_by="caliphate")
    st.state("tripoli", active=True, state="captured", held_by="caliphate")
    st.state("sufetula", active=True, state="contested")
    st.state("tripolitania", active=True, area=TRIPOLITANIA)
    st.state("route-maghreb", active=True, line=_line(L_CYR, L_TRIP, L_SUF))
    st.hide("east-army")
    st.hide("yazdegerd")
    st.put("abdallah", start=offset(ALEXANDRIA, east=14_000, north=-10_000), move="march", via=(L_CYR[1:] + L_TRIP[1:] + L_SUF[1:-1]),
           at=offset(SUFETULA, east=-10_000, north=-6_000), state="engaged", mlabel="Cyrenaica, Tripoli, Sufetula")
    conj()
    st.put("gregory", at=offset(SUFETULA, east=10_000, north=6_000), state="routed", mlabel="Gregory the Patrician")

    # 13 ── 647-655
    st.step("fleets", "Anatolia, Cyprus and the first fleets", "647-655", """
        Umar had refused Mu'awiya's plan for a navy, thinking the risk too great; Uthman approved it. In 647
        Mu'awiya, governor of Syria, led an army into Cappadocia as far as Caesarea Mazaca, and in 648 raiders
        reached Phrygia. In 649 or 650 his fleet took Constantia, capital of Cyprus, after a short siege and made
        a treaty; after a breach it returned, in 650 or 654, with 500 ships and 12,000 men and left a garrison.
        The fleet also struck Crete and Rhodes. The Taurus remained the line in Anatolia, and in 655 Constans II's fleet was beaten
        off Lycia at the Battle of the Masts.""",
        date=when(647, end=(655,)), camera={"center": [33.0, 36.0], "zoom": 5.3},
        entities=polities("first naval campaigns", byz="loses Cyprus; Crete and Rhodes attacked")
        + [ent("Mu'awiya I", "Q181154", role="governor of Syria, fleet and army"), ent("Battle of the Masts", "Q1278576", role="655, off Lycia"),
           ent("Uthman", "Q37731", role="approved the navy")])
    grow(merge_rings(ARABIA, MESOPOTAMIA_637, SYRIA_637, EGYPT_641, ZAGROS_642, PERSIA_651, CYRENAICA, TAURUS))
    st.state("route-maghreb", active=False)
    st.state("tripolitania", active=False)
    st.state("sufetula", state=None)
    st.state("barqa", active=False)
    st.state("tripoli", state=None)
    st.state("salamis", active=True, state="captured", held_by="caliphate")
    st.state("masts", active=True, state="contested")
    st.state("route-anatolia", active=True, line=_line(L_ANATOLIA))
    st.state("route-fleet", active=True, line=_sea(L_FLEET1, L_FLEET2))
    st.hide("abdallah")
    st.hide("gregory")
    st.put("anatolia-raid", start=offset(DAMASCUS, east=0, north=6_000), move="march", via=L_ANATOLIA[1:-1], at=offset(KAYSERI, east=-6_000, north=-8_000),
           mlabel="647: Cappadocia")
    conj()
    st.put("muawiya-fleet", start=offset(LATAKIA, east=-8_000, north=0), move="sail", via=(L_FLEET1[1:] + L_FLEET2[1:-1]), at=offset(RHODES, east=-8_000, north=6_000),
           mlabel="Cyprus, Crete, Rhodes")
    conj()

    # 14 ── 656-661
    st.step("fitna", "The First Fitna", "656-661", """
        Uthman was murdered in June 656, ending the expansion. Ali, chosen caliph by the rebels and the townspeople
        of Medina, moved the capital to Kufa and beat Talha, al-Zubayr and Aisha at the Battle of the Camel, near
        Basra. Mu'awiya, Uthman's cousin and governor of Syria, demanded vengeance, and Ali's Iraqis fought his
        Syrians to a stalemate at Siffin in July 657; an arbitration failed and the Kharijites broke away. Weakened,
        Ali lost most of the caliphate to Mu'awiya, recognized at Jerusalem in 660. Ali was assassinated by a Kharijite in 661, and
        his son Hasan gave up the title; Mu'awiya entered Kufa and founded the Umayyad Caliphate.""",
        date=when(656, 6, end=(661, 7)), camera={"center": [42.0, 33.0], "zoom": 5.3},
        entities=polities("splits in civil war")
        + [ent("First Fitna", "Q1417059", role="656-661"), ent("Ali ibn Abi Talib", "Q39619", role="fourth caliph, 656-661"),
           ent("Mu'awiya I", "Q181154", role="governor of Syria; founds the Umayyads"), ent("Uthman", "Q37731", role="murdered June 656"),
           ent("Battle of the Camel", "Q1133574", role="656, near Basra"), ent("Battle of Siffin", "Q735876", role="July 657, stalemate")])
    st.state("masts", state=None)
    st.state("route-anatolia", active=False)
    st.state("route-fleet", active=False)
    st.state("salamis", active=False)
    st.state("kufa", active=True)
    st.state("camel", active=True, state="contested")
    st.state("siffin", active=True, state="contested")
    st.state("muawiya-syria", active=True, area=SYRIA_MUAWIYA)
    st.state("ali-iraq", active=True, area=IRAQ_ALI)
    st.state("route-ali", active=True, line=_line(L_ALI))
    st.state("route-muawiya", active=True, line=_line(L_MUAWIYA))
    st.hide("anatolia-raid")
    st.hide("muawiya-fleet")
    st.put("ali", start=offset(MEDINA, east=0, north=-6_000), move="march", via=L_ALI[1:-1], at=offset(SIFFIN, east=-8_000, north=-6_000), state="engaged",
           mlabel="Medina, Basra, Kufa, Siffin")
    conj()
    st.put("muawiya-army", start=offset(DAMASCUS, east=0, north=6_000), move="march", via=L_MUAWIYA[1:-1], at=offset(SIFFIN, east=8_000, north=6_000), state="engaged",
           mlabel="Syrians")
    conj()
    st.note(offset(CAMEL, east=-20_000, north=-40_000), "Camel, 656: Talha killed", "death")

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "side": side, "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("medina", MEDINA, "Medina", "caliphate", "Medina", "Q35484"),
        city("mecca", MECCA, "Mecca", "caliphate", "Mecca", "Q5806"),
        city("hira", KUFA, "Hira", "sasanian"),
        city("anbar", ANBAR, "Anbar", "sasanian"),
        city("dumat", DUMAT, "Dumat al-Jandal", "caliphate"),
        city("bosra", BOSRA, "Bosra", "byzantine"),
        city("damascus", DAMASCUS, "Damascus", "byzantine", "Damascus", "Q3766"),
        city("homs", HOMS, "Emesa", "byzantine"),
        city("jerusalem", JERUSALEM, "Jerusalem", "byzantine", "Jerusalem", "Q1218"),
        city("antioch", ANTIOCH, "Antioch", "byzantine"),
        city("aleppo", ALEPPO, "Aleppo", "byzantine"),
        city("ctesiphon", CTESIPHON, "Ctesiphon", "sasanian", "Ctesiphon", "Q192541"),
        city("kufa", KUFA, "Kufa (Ali's capital)", "caliphate"),
        city("pelusium", PELUSIUM, "Pelusium", "byzantine"),
        city("babylon", BABYLON, "Babylon fortress", "byzantine"),
        city("alexandria", ALEXANDRIA, "Alexandria", "byzantine", "Alexandria", "Q87"),
        city("merv", MERV, "Merv", "sasanian"),
        city("barqa", BARQA, "Barqa", "byzantine"),
        city("tripoli", TRIPOLI, "Tripoli", "byzantine"),
        city("sufetula", SUFETULA, "Sufetula", "byzantine"),
        city("salamis", SALAMIS, "Constantia (Salamis)", "byzantine"),
        site("yamama", YAMAMA, "Al-Yamama, 632", "Battle of al-Yamama", "Q2456292"),
        site("ajnadayn", AJNADAYN, "Ajnadayn, 634", "Battle of Ajnadayn", "Q888904"),
        site("fahl", FAHL, "Fahl, 635", "Battle of Fahl", "Q1030249"),
        site("yarmuk", YARMUK, "Yarmuk, 636", "Battle of the Yarmuk", "Q194226"),
        site("qadisiyya", QADISIYYA, "Al-Qadisiyya, 636", "Battle of al-Qadisiyyah", "Q836844", conjectural=True),
        site("jalula", JALULA, "Jalula, 637", "Battle of Jalula", "Q2700721"),
        site("heliopolis", HELIOPOLIS, "Heliopolis, 640", "Battle of Heliopolis", "Q2237576"),
        site("nahavand", NAHAVAND, "Nahavand, 642", "Battle of Nahavand", "Q603549", conjectural=True),
        site("masts", MASTS, "Masts, 655", "Battle of the Masts", "Q1278576"),
        site("camel", CAMEL, "Camel, 656", "Battle of the Camel", "Q1133574"),
        site("siffin", SIFFIN, "Siffin, 657", "Battle of Siffin", "Q735876"),
        region("caliphate", "extent", "Land under the caliphate", "caliphate", ARABIA),
        region("tripolitania", "influence", "Tripolitania and Africa: tribute, no occupation", "caliphate", TRIPOLITANIA),
        region("muawiya-syria", "influence", "Mu'awiya's Syria", "caliphate", SYRIA_MUAWIYA),
        region("ali-iraq", "influence", "Ali's Iraq", "caliphate", IRAQ_ALI),
        march("route-ridda", "Khalid to al-Yamama, 632", "caliphate", _line(L_RIDDA)),
        march("route-iraq", "Khalid in Iraq, 633", "caliphate", _line(L_IRAQ)),
        march("route-desert", "Khalid across the desert, 634", "caliphate", _line(L_DESERT)),
        march("route-syria", "The conquest of Syria, 634-636", "caliphate", _line(L_DESERT, L_SYRIA)),
        march("route-yarmuk", "To the Yarmuk, 636", "caliphate", _line(L_YARMUK)),
        march("route-north", "Northern Syria, 637", "caliphate", _line(L_NORTH)),
        march("route-umar", "Umar to Jerusalem, 637 or 638", "caliphate", _line(L_UMAR)),
        march("route-sad", "Sa'd to Ctesiphon, Hashim to Jalula, 636-637", "caliphate", _line(L_SAD, L_CTES)),
        march("route-egypt", "Amr in Egypt, 639-641", "caliphate", _line(L_EGYPT)),
        march("route-numan", "Al-Nu'man to Nahavand, 642", "caliphate", _line(L_NUMAN)),
        march("route-east", "Axis of the advance east, 642-651", "caliphate", _line(L_EAST)),
        march("route-maghreb", "Into Africa, 647", "caliphate", _line(L_CYR, L_TRIP, L_SUF)),
        march("route-anatolia", "Mu'awiya into Cappadocia, 647", "caliphate", _line(L_ANATOLIA)),
        march("route-fleet", "Mu'awiya's fleet, 649-654", "caliphate", _sea(L_FLEET1, L_FLEET2), kind="voyage"),
        march("route-ali", "Ali's march to Siffin, 656-657", "caliphate", _line(L_ALI)),
        march("route-muawiya", "Mu'awiya to Siffin, 657", "caliphate", _line(L_MUAWIYA)),
    ]

    return st.doc(
        schema=3,
        slug="early-muslim-conquests",
        kind="expansion",
        entity={"name": "Rashidun Caliphate", "wikidata": "Q12490507"},
        title="The early Muslim conquests, 632–661",
        date_label="632-661",
        year=632,
        period={"start": {"year": 632}, "end": {"year": 661}},
        camera={"center": [42.0, 31.0], "zoom": 3.9},
        intro=(
            "When Muhammad died in 632 his religion dominated the Hejaz, and tribes across Arabia were breaking away. "
            "Within thirty years the four caliphs who followed him, Abu Bakr, Umar, Uthman and Ali, ruled land from Libya "
            "to the Oxus. Abu Bakr first put down the Ridda revolts in Arabia and then sent Khalid ibn al-Walid against the "
            "Sasanian frontier in Iraq and the Byzantine province of Syria. Yarmuk in 636 broke Byzantine power in the "
            "Levant, and al-Qadisiyya the same year opened the road to Ctesiphon. Amr ibn al-As took Egypt, a Muslim fleet "
            "took Cyprus, and by 651 the conquest of Persia was complete and the last Sasanian king had been killed near "
            "Merv. Then the expansion stalled in civil war: after Uthman's murder the First Fitna split the caliphate "
            "between Ali and Mu'awiya. The routes and shaded areas are reconstructions."
        ),
        outcome=("The caliphate won most of two empires: the Sasanian Empire was conquered, and the Byzantines lost Syria, "
                 "Egypt and Cyrenaica. After the Fitna, Mu'awiya founded the Umayyad Caliphate in 661."),
        uncertainty=(
            "The routes are reconstructions and the shaded land is not a border; tribute districts such as Tripolitania were raided, not held. "
            "Accounts differ on dates: Jerusalem's surrender 637 or 638 (academic historians tend to prefer 638); the Yarmuk August 636, or October in one account; the first Cyprus expedition 648/649, 649 or 650, the second 650, 653 or 654; the Masts 654 or 655; the next invasion of Africa 664 or 665; Nahavand 642, or December 641 in one account. "
            "Numbers are contested: at the Yarmuk modern estimates give 15,000-27,000 Muslims against 20,000-40,000 Byzantines, primary Arab sources give the Byzantines 100,000-200,000, and one account puts the odds at five to one. For al-Qadisiyya one account has 36,000 men plus 7,500 from Syria, another about 30,000 rising to 36,000 with the Syrian contingent and local allies; some modern estimates put each side near 30,000, but most scholars think the Sasanians far outnumbered the Muslims. Some accounts give losses of 20,000 Persians and 10,500 Arabs. "
            "Cyprus's 12,000 men appear as garrison or as invading force, and Crete and Rhodes as conquered or raided. After Sufetula the army withdrew to Barqa, or to Egypt in 648. Heliopolis is told as a lure from Babylon, as an ambush, and as an indecisive clash before the city was stormed. "
            "In 2024 researchers from Durham University and the University of al-Qadisiyyah put the battle's likely site 19 km south of Kufa. The Arabic accounts were written later, in Abbasid times."
        ),
        legend=[
            {"swatch": "#15803d", "label": "Caliphate's armies and land (reconstructed)", "style": "fill"},
            {"swatch": "#15803d", "label": "Campaign route (reconstructed)", "style": "line"},
        ],
        sources=[
            {"title": "Rashidun Caliphate — Wikipedia", "url": "https://en.wikipedia.org/wiki/Rashidun_Caliphate", "kind": "web"},
            {"title": "Arab conquest of Egypt — Wikipedia", "url": "https://en.wikipedia.org/wiki/Arab_conquest_of_Egypt", "kind": "web"},
            {"title": "Muslim conquest of the Maghreb — Wikipedia", "url": "https://en.wikipedia.org/wiki/Muslim_conquest_of_the_Maghreb", "kind": "web"},
            {"title": "Muslim conquest of Cyprus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Muslim_conquest_of_Cyprus", "kind": "web"},
            {"title": "Battle of the Yarmuk — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Yarmuk", "kind": "web"},
            {"title": "Battle of al-Qadisiyyah — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_al-Qadisiyyah", "kind": "web"},
            {"title": "First Muslim conquest of Jerusalem — Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Muslim_conquest_of_Jerusalem", "kind": "web"},
            {"title": "Battle of Nahavand — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Nahavand", "kind": "web"},
            {"title": "Yazdegerd III — Wikipedia", "url": "https://en.wikipedia.org/wiki/Yazdegerd_III", "kind": "web"},
        ],
        sides=[
            {"id": "caliphate", "name": "The Rashidun Caliphate", "color": "#15803d", "polity": {"name": "Rashidun Caliphate", "wikidata": "Q12490507"},
             "commanders": [{"name": "Khalid ibn al-Walid", "wikidata": "Q26918", "role": "Iraq and Syria"},
                            {"name": "Abu Ubayda ibn al-Jarrah", "wikidata": "Q747731", "role": "Syria"},
                            {"name": "Sa'd ibn Abi Waqqas", "wikidata": "Q380184", "role": "al-Qadisiyya"},
                            {"name": "Amr ibn al-As", "wikidata": "Q314781", "role": "Egypt"},
                            {"name": "Mu'awiya I", "wikidata": "Q181154", "role": "Syria, Cyprus; then rival caliph"}]},
            {"id": "byzantine", "name": "The Byzantine Empire", "color": "#7c3aed", "polity": {"name": "Byzantine Empire", "wikidata": "Q12544"},
             "commanders": []},
            {"id": "sasanian", "name": "The Sasanian Empire", "color": "#b45309", "polity": {"name": "Sasanian Empire", "wikidata": "Q83891"},
             "commanders": [{"name": "Yazdegerd III", "wikidata": "Q208463", "role": "last king"}]},
        ],
        units=[
            {"id": "khalid", "side": "caliphate", "kind": "army", "label": "Khalid ibn al-Walid's army"},
            {"id": "syria-army", "side": "caliphate", "kind": "army", "label": "The Syrian corps"},
            {"id": "umar", "side": "caliphate", "kind": "group", "label": "Caliph Umar's party"},
            {"id": "sad", "side": "caliphate", "kind": "army", "label": "Sa'd ibn Abi Waqqas' army"},
            {"id": "amr", "side": "caliphate", "kind": "army", "label": "Amr ibn al-As' army"},
            {"id": "numan", "side": "caliphate", "kind": "army", "label": "Al-Nu'man ibn Muqrin's army"},
            {"id": "east-army", "side": "caliphate", "kind": "army", "label": "The caliphate's eastern armies"},
            {"id": "abdallah", "side": "caliphate", "kind": "army", "label": "Abd Allah ibn Sa'd's army"},
            {"id": "anatolia-raid", "side": "caliphate", "kind": "army", "label": "Mu'awiya's Anatolian raid"},
            {"id": "muawiya-fleet", "side": "caliphate", "kind": "fleet", "label": "Mu'awiya's fleet"},
            {"id": "ali", "side": "caliphate", "kind": "army", "label": "Ali's Iraqi army"},
            {"id": "muawiya-army", "side": "caliphate", "kind": "army", "label": "Mu'awiya's Syrian army"},
            {"id": "byz-army", "side": "byzantine", "kind": "army", "label": "Byzantine army at the Yarmuk"},
            {"id": "gregory", "side": "byzantine", "kind": "army", "label": "Gregory's African army"},
            {"id": "persian-army", "side": "sasanian", "kind": "army", "label": "Rostam's army"},
            {"id": "yazdegerd", "side": "sasanian", "kind": "group", "label": "Yazdegerd III's court"},
        ],
        features=features,
    )
