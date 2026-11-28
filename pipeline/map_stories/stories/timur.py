"""Timur's campaigns, 1370-1405 — map story builder (schema 3, expansion).
Sources: Wikipedia "Timur" (sections on the rise to power, Persia, the Tokhtamysh war, the Delhi campaign, the Levant,
Anatolia, the Ming plan and death), plus "Battle of the Kondurcha River", "Siege of Baghdad (1393)" and "Sarai (city)",
read through `brief` and `research`.
Anchors: town points from OSM/Wikidata P625 via `places`; Kondurcha and Ankara from their battle P625; Sarai at
Selitrennoye gorodishche (the Sarai article's consensus site of New Sarai).
Reconstructed: every march line (the article names towns, not roads), the Terek (on the OSM river line), Indus-crossing
and Mazandaran points, and the hulls of conquered land."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

SAM = (66.976, 39.655)        # Samarkand P625
BALKH = (66.899, 36.758)      # Balkh P625
HERAT = (62.216, 34.349)      # OSM
MASHHAD = (59.606, 36.297)
MAZAN = (53.0, 36.5)          # Mazandaran passage, conjectural
SOLT = (48.794, 36.435)       # Soltaniyeh OSM
TABRIZ = (46.298, 38.074)
BAGHDAD = (44.366, 33.315)    # Q1530 P625
KOND = (50.45, 53.45)         # Kondurcha P625
OTRAR = (68.303, 42.852)      # Otrar OSM (Farab)
TEREK = (45.03, 43.72)        # conjectural: on the Terek (OSM line) east of Mozdok
ASTRA = (48.033, 46.350)
SARAI = (47.435, 47.181)      # Selitrennoye gorodishche, consensus site of New Sarai (Sarai article)
SHIRAZ = (52.538, 29.606)     # OSM
TEHRAN = (51.390, 35.689)     # OSM
ISFAHAN = (51.665, 32.671)    # OSM, unlabelled waypoint
YELETS = (38.529, 52.615)
TULAMBA = (72.240, 30.526)
MULTAN = (71.472, 30.198)
BHATNER = (74.326, 29.586)
DELHI = (77.22, 28.633)
INDUS = (70.9, 31.6)          # crossing point, conjectural
TBILISI = (44.801, 41.693)
SIVAS = (37.040, 39.747)
ALEPPO = (37.164, 36.199)
DAMASCUS = (36.310, 33.513)
ANKARA = (32.95, 40.15)       # Battle of Ankara P625
SMYRNA = (27.128, 38.419)
ARDABIL = (48.29, 38.25)      # conjectural point
BUKHARA = (64.415, 39.776)

LA = [SAM, (67.8, 38.3), BALKH]
LB = [BALKH, (64.5, 35.8), HERAT]
LC = [HERAT, MASHHAD, MAZAN, SOLT, TABRIZ]
LH = [SAM, OTRAR, (65.0, 49.0), (57.0, 52.5), KOND]
LBG = [SAM, (62.0, 38.0), MASHHAD, MAZAN, ISFAHAN, SHIRAZ, BAGHDAD]
LT = [BAGHDAD, TABRIZ, TBILISI, (44.6, 42.7), TEREK]
LT2 = [TEREK, (43.0, 49.0), YELETS, SARAI, ASTRA]
LI = [SAM, BALKH, (69.2, 34.5), INDUS, TULAMBA, BHATNER, DELHI]
LW = [SAM, MASHHAD, SOLT, TABRIZ, TBILISI, SIVAS, ALEPPO, DAMASCUS, BAGHDAD]
LA2 = [BAGHDAD, SIVAS, ANKARA]
LS = [ANKARA, SMYRNA]
LR = [SMYRNA, SIVAS, ARDABIL, MAZAN, MASHHAD, BUKHARA, SAM]
LM = [SAM, (68.0, 41.0), OTRAR]

TIMURID = ("Timurid Empire", "Q484195")
HORDE = ("Golden Horde", "Q79965")
CHAG = ("Chagatai Khanate", "Q487829")
DELHI_S = ("Delhi Sultanate", "Q229411")


def build() -> dict:
    st = Story()

    st.step("balkh", "Master of Transoxiana", "About 1370", """Timur began as a Barlas commander in the western
        Chagatai Khanate, ruling through puppet khans of Genghis Khan's line. His brother-in-law Husayn became a rival, losing
        support at Balkh through heavy taxes, and around 1370 surrendered and was killed. Timur was proclaimed sovereign at
        Balkh and took Husayn's widow, a Genghisid, as his wife, which let him rule in the Chagatai name. Samarkand became his
        capital and the base of every campaign that follows.""",
            date=when(1370), entities=[ent("Timur", "Q8462", role="conqueror"),
                                       ent(*CHAG, role="the khanate he took over"),
                                       ent("Samarkand", "Q5753", role="capital"), ent("Balkh", "Q182159", role="proclaimed sovereign")])
    st.state("persia", active=False)
    st.state("samarkand", active=True)
    st.state("balkh", active=True)
    st.state("home", active=True, area=hull(SAM, BALKH, BUKHARA, OTRAR, km=60))
    st.state("route", active=True, line=chain(LA))
    st.put("timur", start=list(SAM), at=list(BALKH), move="march", via=[(67.8, 38.3)])
    conj(st)

    st.step("khorasan", "Herat and Khorasan", "1381-1385", """Timur reached Persian Khorasan by 1381, when the Sarbadar
        ruler surrendered, and began the conquest of Persia in 1383 at Herat, capital of the Kartid dynasty. The city refused
        to yield and was reduced to rubble with most of its people massacred; the Kartids then submitted as vassals and were
        annexed outright in 1389 by his son Miran Shah. A general was sent against rebellious Kandahar. Herat lay in ruins
        until Shah Rukh rebuilt it around 1415.""",
            date=when(1381, end=(1385, 12)), entities=[ent(*TIMURID, role="his new empire", show=True),
                                                       ent("Miran Shah", "Q936616", role="son and governor")])
    st.state("herat", active=True, state="captured", by="t")
    st.state("khorasan", active=True, area=hull(HERAT, MASHHAD, BALKH, SAM, km=60))
    st.state("route", line=chain(LA, LB))
    st.put("timur", at=list(HERAT), move="march", via=[(64.5, 35.8)])
    conj(st)

    st.step("west-persia", "Mazandaran, Soltaniyeh, Tabriz", "1384-1386", """Timur turned west through Mazandaran
        into the Zagros and besieged Soltaniyeh in 1384. Tehran surrendered and was spared. When Khorasan rebelled he destroyed
        Isfizar, and Sistan was ravaged with its capital Zaranj razed. In 1386 he came through Mazandaran again, bypassed
        Soltaniyeh and took Tabriz and Maragha with little resistance, setting heavy taxes. Since the death of the Ilkhan
        Abu Sa'id in 1335 Persia had been split among seven dynasties, among them the Kartids, Jalayirids, Muzaffarids and
        Sarbadars.""",
            date=when(1384, end=(1386, 12)), entities=[ent(*TIMURID, role="conqueror of Persia", show=True)])
    st.state("soltaniyeh", active=True, state="captured", by="t")
    st.state("tabriz", active=True, state="captured", by="t")
    st.state("persia", active=True, area=hull(MASHHAD, HERAT, SOLT, TABRIZ, TEHRAN, km=60))
    st.state("route", line=chain(LA, LB, LC))
    st.put("timur", at=list(TABRIZ), move="march", via=LC[1:-1])
    conj(st)

    st.step("kondurcha", "Tokhtamysh on the Volga steppe", "June 1391", """Tokhtamysh, khan of the Golden Horde and once
        Timur's protege, invaded Azerbaijan in 1385 and started a long war. Timur answered with more than 100,000 men, marched
        north over 700 miles into the steppe and then west on a front over ten miles wide, so far north that summer days
        strained his soldiers' prayers. On 18 June 1391 he boxed the Horde against the Volga bank at Kondurcha, but let
        Tokhtamysh and part of his army escape.""",
            date=when(1391, 6), entities=[ent(*HORDE, role="enemy", show=True),
                                          ent("Battle of the Kondurcha River", "Q1085253", role="decisive battle")])
    st.state("kondurcha", active=True)
    st.state("route2", active=True, line=chain(LH))
    st.hide("timur")
    st.put("timur", start=list(SAM), at=list(KOND), move="march", via=LH[1:-1])
    conj(st)

    st.step("baghdad93", "Shiraz and Baghdad", "1392-1393", """In 1392 Timur began a five-year campaign in the west,
        attacking Persian Kurdistan and the Ismailis of Mazandaran. In May 1393 his army crippled the fortified Ismaili village
        of Anjudan, flooding its tunnels by cutting into a channel overhead; why he attacked it is not well understood. Shiraz
        surrendered that year and the Muzaffarids were annexed. In August 1393 he caught Baghdad, the Jalayirid capital, by
        surprise after marching there from Shiraz in only eight days. Sultan Ahmad Jalayir fled to Syria, and Timur left the
        city after two months; the governor he installed was driven out when Ahmad returned.""",
            date=when(1392, end=(1393, 10)), entities=[ent(*TIMURID, role="expanding west", show=True),
                                                        ent("Siege of Baghdad", "Q110425583", role="1393 capture"),
                                                        ent("Baghdad", "Q1530", role="Jalayirid capital, taken")])
    st.state("shiraz", active=True, state="captured", by="t")
    st.state("baghdad", active=True, state="captured", by="t")
    st.state("persia", area=hull(MASHHAD, HERAT, TABRIZ, BAGHDAD, SHIRAZ, km=60))
    st.state("route3", active=True, line=chain(LBG))
    st.hide("timur")
    st.put("timur", start=list(SAM), at=list(BAGHDAD), move="march", via=LBG[1:-1])
    conj(st)

    st.step("terek", "Terek: the end of Tokhtamysh", "1395", """After completing the conquest of western Persia, Armenia
        and Azerbaijan and subjugating Georgia in 1393-1394, Timur struck the Horde a second time, going round by the
        Caucasus instead of the steppe. In 1395 he defeated Tokhtamysh at the Terek River, ending the struggle between the two
        rulers. Tokhtamysh never recovered his power and was killed about a decade later near present-day Tyumen. The battlefield
        is placed on the Terek only as a best guess; the source gives the river, not a site.""",
            date=when(1395), camera={"center": [45.0, 41.0], "zoom": 4.6},
            entities=[ent(*HORDE, role="defeated", show=True), ent(*TIMURID, show=True)])
    st.state("terek", active=True)
    st.state("baghdad", state="contested")
    st.state("route3", line=chain(LBG))
    st.state("route4", active=True, line=chain(LT))
    st.put("timur", at=list(TEREK), move="march", via=LT[1:-1])
    conj(st)

    st.step("sarai", "Moscow spared, Sarai burned", "1395-1396", """Russian Orthodox tradition holds that in 1395 Timur
        reached the frontier of Ryazan, took Yelets and advanced towards Moscow, then withdrew after the clergy brought the
        icon of the Theotokos of Vladimir to the city; that northern thrust is drawn as conjectural. His army destroyed
        Astrakhan and, in the winter of 1395-1396, sacked and burned Sarai, the Horde's capital, disrupting the Golden Horde's
        Silk Road. The Horde broke into smaller khanates within half a century, which let Moscow rise as the dominant Russian
        state.""",
            date=when(1395, end=(1396, 2)), camera={"center": [43.5, 49.0], "zoom": 4.0},
            entities=[ent(*HORDE, role="its capital destroyed", show=True), ent(*TIMURID, show=True)])
    st.state("sarai", active=True, state="destroyed")
    st.state("astrakhan", active=True, state="destroyed")
    st.state("yelets", active=True, state="captured", by="t")
    st.state("horde-front", active=True, area=hull(TEREK, ASTRA, SARAI, (42.0, 49.5), KOND, km=60))
    st.state("route4", line=chain(LT, LT2[1:]))
    st.put("timur", at=list(ASTRA), move="march", via=LT2[1:-1])
    conj(st)

    st.step("indus", "Across the Indus", "September-November 1398", """The Delhi Sultanate under the Tughluqs had
        declined, most of its provincial governors asserting their independence, and this anarchy drew Timur's attention.
        On 30 September 1398 he crossed the Indus with about 90,000 men. Tulamba was
        sacked and its people massacred; his grandson Pir Muhammad took Multan after a siege of six months. A force of 2,000
        under Malik Jasrat was beaten on the Sutlej, and the fort of Bhatner was captured and demolished. Local Jat peasants who
        raided his caravans were hunted down.""",
            date=when(1398, 9, end=(1398, 11)), camera={"center": [73.8, 30.2], "zoom": 5.4},
            entities=[ent(*DELHI_S, role="target", show=True),
                                                           ent(*TIMURID, show=True)])
    st.state("tulamba", active=True, state="captured", by="t")
    st.state("multan", active=True, state="captured", by="t")
    st.state("bhatner", active=True, state="captured", by="t")
    st.state("india-front", active=True, area=hull(INDUS, MULTAN, BHATNER, TULAMBA, km=50))
    st.state("route5", active=True, line=chain(LI[:-1]))
    st.hide("timur")
    st.put("timur", start=list(SAM), at=list(BHATNER), move="march", via=LI[1:-2])
    conj(st)

    st.step("delhi", "The sack of Delhi", "17 December 1398", """Before the battle at Delhi, Timur killed some 100,000
        captives he feared might revolt. Facing Sultan Mahmud Shah's armored war elephants, he dug a trench and drove camels
        loaded with burning hay at the beasts, which panicked and stampeded back into their own lines. Delhi was sacked and its
        people enslaved; a rising by the citizens brought a further massacre. The city, one of the richest in the world, took
        almost a century to recover.""",
            date=when(1398, 12, end=(1398, 12)), camera={"center": [73.8, 30.2], "zoom": 5.4},
            entities=[ent(*DELHI_S, role="defeated", show=True),
                                                            ent(*TIMURID, show=True)])
    st.state("delhi", active=True, state="captured", by="t")
    st.state("india-front", area=hull(INDUS, MULTAN, BHATNER, DELHI, TULAMBA, km=50))
    st.state("route5", line=chain(LI))
    st.put("timur", at=list(DELHI), move="march")
    conj(st)

    st.step("caucasus", "Armenia and Georgia", "1400", """Before 1399 ended Timur had started a war with the Ottoman
        sultan Bayezid I and the Mamluk sultan Faraj. Bayezid was annexing the lands of Turkmen rulers in Anatolia, and those
        rulers, over whom Timur claimed sovereignty, took refuge behind him. In 1400 he invaded Armenia and Georgia, one of
        several raids on Transcaucasia between 1386 and 1404; Tiflis was only finally conquered in 1404, when King George VII
        was forced to recognise his suzerainty. More than 60,000 people were enslaved. He also sacked Sivas in Asia Minor.""",
            date=when(1400), camera={"center": [41.5, 39.5], "zoom": 4.4},
            entities=[ent("Bayezid I", "Q128358", role="rival"), ent(*TIMURID, show=True)])
    st.state("tbilisi", active=True, state="contested")
    st.state("sivas", active=True, state="captured", by="t")
    st.state("route6", active=True, line=chain([SAM, MASHHAD, SOLT, TABRIZ, TBILISI, SIVAS]))
    st.hide("timur")
    st.put("timur", start=list(SAM), at=list(SIVAS), move="march", via=[MASHHAD, SOLT, TABRIZ, TBILISI])
    conj(st)

    st.step("syria", "Aleppo, Damascus and Baghdad", "1400-1401", """Timur next struck Syria, sacking Aleppo and Damascus; at
        Damascus the people were massacred except for the artisans, who were deported to Samarkand. In June 1401 he took
        Baghdad: 20,000 citizens were massacred, and every soldier was ordered to bring back at least two severed heads, so that
        when men ran out many killed earlier prisoners, and then their own wives. The article does not date the Syrian cities
        more closely than 1400-1401, so the step spans both years.""",
            date=when(1400, end=(1401, 6)), camera={"center": [40.0, 35.0], "zoom": 4.6},
            entities=[ent(*TIMURID, show=True), ent("Baghdad", "Q1530", role="sacked June 1401")])
    st.state("aleppo", active=True, state="captured", by="t")
    st.state("damascus", active=True, state="captured", by="t")
    st.state("baghdad", state="captured", by="t")
    st.state("route6", line=chain(LW))
    st.put("timur", at=list(BAGHDAD), move="march", via=[ALEPPO, DAMASCUS])
    conj(st)

    st.step("ankara", "Ankara: Bayezid captured", "20 July 1402", """After years of insulting letters, Timur invaded Anatolia
        and beat Bayezid I at Ankara on 20 July 1402. The sultan was taken prisoner and died in captivity, opening the twelve
        years of the Ottoman Interregnum. Timur said he was restoring Seljuq authority, the rightful Anatolian rule granted by the
        Mongols, a stance that shows his interest in Genghisid legitimacy. Bayezid's son Mehmed Celebi acted as his vassal in
        the early interregnum.""",
            date=when(1402, 7, end=(1402, 7)), camera={"center": [32.0, 39.0], "zoom": 5.0}, entities=[ent("Battle of Ankara", "Q209387", role="decisive battle"),
                                                         ent("Bayezid I", "Q128358", role="captured"),
                                                         ent(*TIMURID, show=True)])
    st.state("ankara", active=True)
    st.state("anatolia", active=True, area=hull(SIVAS, ANKARA, SMYRNA, (35.0, 37.3), km=70))
    st.state("route6", line=chain(LW, LA2[1:]))
    st.put("timur", at=list(ANKARA), move="march", via=[SIVAS])
    conj(st)

    st.step("smyrna", "Smyrna and the Aegean", "December 1402-1403", """In December 1402 Timur besieged and took Smyrna,
        stronghold of the Christian Knights Hospitaller, after which he styled himself ghazi, a warrior of Islam; his soldiers
        carried out a mass beheading there. In February 1403 the Treaty of Gallipoli followed; Timur was furious that Genoese and Venetian
        ships had ferried the Ottoman army to safety in Thrace. He then began to prepare his return to Central Asia and
        left Anatolia to the Ottoman princes.""",
            date=when(1402, 12, end=(1403, 2)), camera={"center": [32.0, 39.0], "zoom": 5.0},
            entities=[ent(*TIMURID, show=True)])
    st.state("smyrna", active=True, state="captured", by="t")
    st.state("route6", line=chain(LW, LA2[1:], LS[1:]))
    st.put("timur", at=list(SMYRNA), move="march", via=[(30.0, 39.0)])
    conj(st)

    st.step("return", "Home to Samarkand", "1403-1404", """While Timur was in Anatolia, Qara Yusuf took Baghdad in 1402;
        Timur sent his grandson Abu Bakr to win it back. Timur himself went home through Persia, resting at Ardabil, where he
        gave Ali Safavi, leader of the Safaviyya, several captives, then by Khorasan to Samarkand. There he spent nine months
        in celebration and preparation for an invasion of Mongolia and China. Only Ardabil and Khorasan are named on the way
        home, so the rest of the line is a guess.""",
            date=when(1403, end=(1404, 10)), entities=[ent(*TIMURID, show=True), ent("Samarkand", "Q5753", role="victory celebrations")])
    st.state("tbilisi", state="captured", by="t")
    st.state("route7", active=True, line=chain(LR))
    st.put("timur", at=list(SAM), move="march", via=[SIVAS, ARDABIL, MAZAN, MASHHAD, BUKHARA])
    conj(st)

    st.step("ming", "Death on the road to China", "December 1404-February 1405", """The Hongwu Emperor's envoys had treated
        Timur as a subject in 1394; he detained the ambassadors, and later Ming embassies fared no better. He made an alliance with
        surviving Mongol tribes and prepared for war. In December 1404 he set out in an unusual winter campaign, fell ill beyond
        the Syr Darya and died at Farab on 17 or 18 February 1405, before reaching the Chinese border. His body was taken to
        Samarkand, and his grandson Khalil Sultan freed the Ming envoys.""",
            date=when(1404, 12, end=(1405, 2)), camera={"center": [67.6, 41.2], "zoom": 5.6},
            entities=[ent("Khalil Sultan", "Q1367188", role="released the envoys"),
                                                          ent("Gur-e-Amir", "Q1256223", role="his tomb")])
    st.state("otrar", active=True)
    st.state("route8", active=True, line=chain(LM))
    st.put("timur", at=list(OTRAR), move="march", via=[(68.0, 41.0)])
    conj(st)

    features = [
        city("samarkand", SAM, "Samarkand", name="Samarkand", qid="Q5753", kind="city"),
        city("balkh", BALKH, "Balkh", name="Balkh", qid="Q182159", kind="city"),
        city("herat", HERAT, "Herat", name="Herat", kind="city"),
        city("soltaniyeh", SOLT, "Soltaniyeh", name="Soltaniyeh", kind="town"),
        city("tabriz", TABRIZ, "Tabriz", name="Tabriz", kind="city"),
        city("shiraz", SHIRAZ, "Shiraz", name="Shiraz", kind="city"),
        city("baghdad", BAGHDAD, "Baghdad", name="Baghdad", qid="Q1530", kind="city"),
        city("sarai", SARAI, "Sarai", name="Sarai", kind="city"),
        city("astrakhan", ASTRA, "Astrakhan", name="Astrakhan", kind="city"),
        city("yelets", YELETS, "Yelets", name="Yelets", kind="town"),
        city("tulamba", TULAMBA, "Tulamba", name="Tulamba", kind="town"),
        city("multan", MULTAN, "Multan", name="Multan", kind="city"),
        city("bhatner", BHATNER, "Bhatner", name="Bhatner", kind="town"),
        city("delhi", DELHI, "Delhi", name="Delhi", kind="city"),
        city("tbilisi", TBILISI, "Tiflis", name="Tbilisi", kind="city"),
        city("sivas", SIVAS, "Sivas", name="Sivas", kind="city"),
        city("aleppo", ALEPPO, "Aleppo", name="Aleppo", kind="city"),
        city("damascus", DAMASCUS, "Damascus", name="Damascus", kind="city"),
        city("ankara", ANKARA, "Ankara", name="Ankara", kind="city"),
        city("smyrna", SMYRNA, "Smyrna", name="Izmir", kind="port"),
        city("otrar", OTRAR, "Farab (Otrar)", name="Otrar", kind="town"),
        site("kondurcha", KOND, "Kondurcha River, 1391", "Battle of the Kondurcha River", "Q1085253"),
        site("terek", TEREK, "Terek River, 1395", "Battle of the Terek River", None),
        march("route", "Rise: Samarkand-Balkh-Herat", chain(LA, LB, LC), route_kind="campaign"),
        march("route2", "Steppe march to the Volga, 1391", chain(LH), route_kind="campaign"),
        march("route3", "Persia and Baghdad, 1393", chain(LBG), route_kind="campaign"),
        march("route4", "Caucasus and Golden Horde, 1395", chain(LT, LT2[1:]), route_kind="campaign"),
        march("route5", "Indian campaign, 1398", chain(LI), route_kind="campaign"),
        march("route6", "Caucasus, Syria and Anatolia, 1400-1403", chain(LW, LA2[1:], LS[1:]), route_kind="campaign"),
        march("route7", "Return to Samarkand", chain(LR), route_kind="campaign"),
        march("route8", "Last march, 1404-05", chain(LM), route_kind="campaign"),
        region("home", "extent", "Timur's heartland", hull(SAM, BALKH, BUKHARA, OTRAR, km=60), side="t"),
        region("khorasan", "extent", "Khorasan by 1383", hull(HERAT, MASHHAD, BALKH, SAM, km=60), side="t"),
        region("persia", "extent", "Persia taken", hull(MASHHAD, HERAT, SOLT, TABRIZ, TEHRAN, km=60), side="t"),
        region("horde-front", "front", "Golden Horde ravaged", hull(TEREK, ASTRA, SARAI, (42.0, 49.5), KOND, km=60), side="t"),
        region("india-front", "front", "Line of the Indian raid", hull(INDUS, MULTAN, BHATNER, DELHI, TULAMBA, km=50), side="t"),
        region("anatolia", "extent", "Anatolia under his campaign", hull(SIVAS, ANKARA, SMYRNA, (35.0, 37.3), km=70), side="t"),
    ]
    for f in features:
        if f.get("id") in ("route", "route2", "route3", "route4", "route5", "route6", "route7", "route8", "home", "khorasan", "persia", "horde-front", "india-front", "anatolia"):
            f["conjectural"] = True
    return st.doc(
        schema=3, slug="timur", kind="expansion",
        entity={"name": "Timur", "wikidata": "Q8462"},
        title="Timur's campaigns, 1370-1405", date_label="1370-1405", year=1370,
        period={"start": {"year": 1370}, "end": {"year": 1405, "month": 2}},
        camera={"center": [55.0, 38.0], "zoom": 3.0},
        intro="""Timur, called Tamerlane, was a Turco-Mongol commander of the Barlas people who made himself master of the
        western Chagatai Khanate around 1370 and spent thirty-five years at war. From Samarkand his armies went west over Persia,
        north across the steppe to break the Golden Horde, south over the Indus to sack Delhi, and then to Syria, Baghdad and
        Anatolia, where he captured the Ottoman sultan Bayezid at Ankara in 1402. He died on the road to China in
        February 1405. This map follows the main campaigns in order, one front at a time; the army and its routes are drawn between the towns the sources name, and the shaded land is only approximate.""",
        outcome="A Timurid Empire over Central Asia, Iran and Afghanistan that fragmented shortly after his death; the Golden Horde never recovered, and Delhi took almost a century to recover.",
        uncertainty="""Every march line is reconstructed from the towns the sources name; none is traced by a source. The
        Mazandaran passage, the Indus crossing point and the Terek battlefield are conjectural. Sarai is placed at Selitrennoye,
        which most scholars now take for New Sarai; it was long sought at Tsarev, and the identification of the sites is
        still debated. The regions are rough hulls around named places, not borders. The northern thrust to Yelets and Moscow
        rests on Russian Orthodox tradition; the Timur article also says that after Kondurcha his army burned Ryazan and
        was pulled back from Moscow by Tokhtamysh's renewed campaign. The Syrian cities are not dated more closely than
        1400-1401 here. Later Timurid histories give his birth as 1336, but sources from his lifetime point to the late
        1320s.""",
        legend=[{"swatch": "#b91c1c", "label": "Timur's march (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Land taken (approximate)", "style": "fill"}],
        sources=[{"title": "Timur - Wikipedia", "url": "https://en.wikipedia.org/wiki/Timur", "kind": "web"},
                 {"title": "Battle of the Kondurcha River - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_the_Kondurcha_River", "kind": "web"},
                 {"title": "Siege of Baghdad (1393) - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Siege_of_Baghdad_(1393)", "kind": "web"},
                 {"title": "Sarai (city) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Sarai_(city)", "kind": "web"}],
        sides=[{"id": "t", "name": "Timur", "color": "#b91c1c", "polity": {"name": TIMURID[0], "wikidata": TIMURID[1]}}],
        units=[{"id": "timur", "side": "t", "kind": "army", "label": "Timur's army"}],
        features=features,
    )
