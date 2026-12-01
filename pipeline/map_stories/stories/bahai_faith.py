"""Baháʼí Faith, 1844-1963 — map story builder (schema 3, diffusion).

Sources: Wikipedia articles "Baháʼí Faith", "History of the Baháʼí Faith", "ʻAbdu'l-Bahá",
"Baháʼí Faith in the United States", "Baháʼu'lláh" and "ʻAbdu'l-Bahá's journeys to the West", read through `brief` and `research`.
Anchors: cities from OSM/Wikidata points via `places`; Haifa, Acre, Baghdad, Istanbul, Edirne and the
Síyáh-Chál, Shrine of the Báb and Shrine of Baháʼu'lláh from the brief's P625.
Reconstructed: every route between named places (waypoints are mine), the sea crossings, and the
hulls that show where communities lay.

SUPPORT:
declaration: Baháʼí Faith > Báb; History of the Baháʼí Faith > Bábism
imprisonment: History of the Baháʼí Faith > Bábism; Baháʼí Faith > Báb
siyah-chal: Baháʼí Faith > Baháʼu'lláh; History of the Baháʼí Faith > Within the Bábí movement; Baháʼu'lláh > Arrest and imprisonment
baghdad: Baháʼí Faith > Baháʼu'lláh; History of the Baháʼí Faith > Within the Bábí movement; Baháʼu'lláh > Banishment from Persia; Baháʼu'lláh > Baghdad; Subh-i-Azal > lead
ridvan: History of the Baháʼí Faith > Declaration and afterwards (1863–1892); Baháʼí Faith > Baháʼu'lláh; Baháʼu'lláh > Invitation to Constantinople; Baháʼu'lláh > Sojourn in Constantinople
edirne: History of the Baháʼí Faith > Declaration and afterwards (1863–1892)
acre: History of the Baháʼí Faith > Declaration and afterwards (1863–1892); Baháʼí Faith > Baháʼu'lláh
reach-1892: History of the Baháʼí Faith > Declaration and afterwards (1863–1892)
west-seeded: Baháʼí Faith in the United States > First community; Baháʼí Faith in the United States > Green Acre
remains-shrine: History of the Baháʼí Faith > Bábism; Baháʼí Faith > Báb; Baháʼí Faith > ʻAbdu'l-Bahá
europe-1911: ʻAbdu'l-Bahá > Journeys to the West; Baháʼí Faith > ʻAbdu'l-Bahá; ʻAbdu'l-Bahá's journeys to the West > Trip to Egypt; ʻAbdu'l-Bahá's journeys to the West > Great Britain; ʻAbdu'l-Bahá's journeys to the West > France
america-1912: ʻAbdu'l-Bahá > Journeys to the West; ʻAbdu'l-Bahá's journeys to the West > On the RMS Cedric
plans-1937: Baháʼí Faith > Shoghi Effendi; Baháʼí Faith in the United States > First Seven Year Plan
crusade-1953: Baháʼí Faith > Shoghi Effendi; Baháʼí Faith > Demographics; History of the Baháʼí Faith > Ministry of the Custodians (1957–1963)
persecution-1955: Baháʼí Faith > Persecution > Iran
custodians-1957: Baháʼí Faith > Shoghi Effendi; History of the Baháʼí Faith > Ministry of the Custodians (1957–1963)
house-of-justice-1963: Baháʼí Faith > Universal House of Justice; History of the Baháʼí Faith > Ministry of the Custodians (1957–1963); Baháʼí Faith > Demographics
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) ──
SHIRAZ = (52.538, 29.606)
ISFAHAN = (51.665, 32.671)
TEHRAN = (51.390, 35.689)
SIYAH_CHAL = (51.420, 35.680)        # P625 (brief)
MAKU = (44.452, 39.291)
TABRIZ = (46.298, 38.074)
BAGHDAD = (44.387, 33.306)
ISTANBUL = (28.976, 41.006)
EDIRNE = (26.559, 41.676)
ACRE = (35.076, 32.928)
HAIFA = (34.998, 32.819)
CAIRO = (31.236, 30.044)
DELHI = (77.220, 28.633)
ASHGABAT = (58.382, 37.940)
NEW_YORK = (-74.006, 40.713)
CHICAGO = (-87.624, 41.876)
WILMETTE = (-87.712, 42.076)
KENOSHA = (-87.821, 42.585)
ELIOT = (-70.778, 43.108)
LONDON = (-0.128, 51.507)
PARIS = (2.348, 48.854)
ALEXANDRIA = (29.895, 31.199)        # places (OSM)
PORT_SAID = (32.306, 31.263)         # places (OSM)
MARSEILLE = (5.378, 43.296)          # places (OSM)
THONON = (6.478, 46.373)             # places (OSM)
BRISTOL = (-2.597, 51.454)           # places (OSM)
NAPLES = (14.249, 40.836)            # places (OSM)
TBILISI = (44.801, 41.693)           # places (OSM), hull point only
SHRINE_BAB = (34.987, 32.814)        # P625 (brief)
SHRINE_BAHA = (35.092, 32.943)       # P625 (brief)

# ── waypoint segments (reconstructed) ──
KERMANSHAH = (47.06, 34.31)
MOSUL = (43.13, 36.34)
DIYARBAKIR = (40.22, 37.91)
DAMASCUS = (36.29, 33.51)
BEIRUT = (35.50, 33.89)

BAB1 = [SHIRAZ, ISFAHAN, (51.0, 35.0), (49.0, 37.0), TABRIZ]
BAB2 = [TABRIZ, MAKU]
BAB3 = [MAKU, TABRIZ]
EXILE1 = [TEHRAN, KERMANSHAH, BAGHDAD]
EXILE2 = [BAGHDAD, MOSUL, DIYARBAKIR, (37.0, 39.75), (32.9, 39.95), (30.0, 40.75), ISTANBUL]   # over land
EXILE3 = [ISTANBUL, (27.8, 41.2), EDIRNE]
EXILE4 = [EDIRNE, (26.67, 40.41), (26.0, 39.9), (24.9, 36.2), (27.5, 34.4), (31.5, 33.6), ACRE]
REMAINS = [TABRIZ, ISFAHAN, KERMANSHAH, BAGHDAD, DAMASCUS, BEIRUT, ACRE]
# 1910-11: Haifa to Port Said, Alexandria, Marseille, Lake Geneva, London, Bristol, London, Paris
EUR1 = [HAIFA, PORT_SAID, (31.8, 31.75), (30.4, 31.65), (30.1, 31.45), ALEXANDRIA, (25.0, 33.9), (15.6, 36.3), (12.0, 37.3),
        (9.8, 37.8), (7.5, 38.5), (6.0, 41.0), (5.0, 42.3), MARSEILLE, THONON, LONDON, BRISTOL, LONDON, PARIS]
# December 1911: back to Egypt (port of return not known; drawn through Marseille)
RET1 = [PARIS, MARSEILLE, (5.0, 42.3), (6.0, 41.0), (7.5, 38.5), (9.8, 37.8), (12.0, 37.3), (15.6, 36.3), (25.0, 33.9), ALEXANDRIA]
# 1912: the Cedric from Alexandria by way of Naples and Gibraltar to New York
EUR2 = [ALEXANDRIA, (25.0, 33.9), (15.6, 36.3), (12.0, 37.3), (11.8, 38.3), (13.6, 40.3), NAPLES, (13.6, 40.3), (9.0, 38.5),
        (2.0, 37.5), (-2.0, 36.4), (-5.6, 35.95), (-7.0, 35.95), (-20.0, 36.0), (-40.0, 38.5), (-65.0, 40.3), (-73.6, 40.35),
        (-74.03, 40.52), (-74.045, 40.6), NEW_YORK]
AMER = [NEW_YORK, (-80.0, 41.3), CHICAGO, (-80.0, 41.3), NEW_YORK, (-71.5, 43.0), ELIOT]

QAJAR = ("Qajar Iran", "Q63158027")
OTTOMAN = ("Ottoman Empire", "Q12560")
BAB = ("Báb", "Q104273")
BAHA = ("Baháʼu'lláh", "Q101054")
ABDU = ("ʻAbdu'l-Bahá", "Q216954")
SHOGHI = ("Shoghi Effendi", "Q318441")
BABISM = ("Bábí movement", "Q204128")


def build() -> dict:
    st = Story()

    # 1
    st.step("declaration", "A Gate opens in Shiraz", "May 1844", """On the evening of 22 May 1844 Siyyid ʻAlí-Muhammad of Shiraz
        gained his first convert and took the title of the Báb, the Gate. He was born in Shiraz in 1819 to a merchant family, and his first
        followers came largely from the Shaykhí school of Shia thought. Within five months seventeen more disciples had recognised him; the
        eighteen, later called the Letters of the Living, were sent to carry the message across Iran and Iraq. His followers were known as
        Bábís. The movement is the root from which the Baháʼí Faith grew, so the replay starts here, in the Qajar shah's Persia.""",
            date=when(1844, 5), camera={"center": [51.0, 31.0], "zoom": 4.6},
            entities=[ent(*QAJAR, role="the state the movement arose in", show=True), ent(*BAB, role="founder of the Bábí movement"),
                      ent(*BABISM, role="the movement"), ent("Shaykhism", "Q1344318", role="the school his first followers came from")])
    st.state("shiraz", active=True)
    st.state("bab-zone", active=True, state="infected", area=hull(SHIRAZ, ISFAHAN, (52.0, 30.8), km=60))
    st.put("bab", at=list(SHIRAZ))

    # 2
    st.step("imprisonment", "Prison fortresses of Azerbaijan", "1845–1850", """The Báb's teaching alarmed the clergy. He was under house
        arrest in Shiraz from June 1845 to September 1846, then spent months in Isfahan debating clergy, many of whom became sympathetic. When the
        shah called for him to be brought to Tehran, the prime minister halted the escort outside the capital and had him sent to the fortress of
        Máh-Kú near the Turkish border, then in April 1848 to Chihríq. Bábism kept spreading, and in 1849 the government sent troops
        against Bábís. In mid-1850 the Báb was brought back to Tabríz and shot there on 9 July 1850.""",
            date=when(1845, 6, end=(1850, 7)), camera={"center": [48.5, 34.5], "zoom": 4.4},
            entities=[ent(*QAJAR, show=True), ent(*BAB, role="prisoner, executed 9 July 1850")])
    st.state("route-bab", active=True, line=chain(BAB1, BAB2, BAB3))
    st.state("isfahan", active=True); st.state("tabriz", active=True, state="contested"); st.state("maku", active=True)
    st.state("bab-zone", area=hull(SHIRAZ, ISFAHAN, TEHRAN, TABRIZ, MAKU, km=70))
    st.put("bab", at=list(TABRIZ), move="march", via=BAB1[1:] + BAB2[1:])
    conj(st)
    st.note(offset(TABRIZ, east=-15_000, north=-15_000), "The Báb shot at Tabríz, 9 July 1850", "death")

    # 3
    st.step("siyah-chal", "Tehran, the dungeon and the assassination attempt", "August–December 1852",
            """On 15 August 1852 a few Bábís tried and failed to kill the shah. Baháʼu'lláh, an early follower of the Báb, had
        condemned the plan when he heard of it and was not involved, but the whole community was blamed. About fifty Bábís were killed in
        Tehran and violence spread across the country. Baháʼu'lláh was held in the Síyáh-Chál, the underground dungeon of Tehran, until
        the Russian ambassador's intervention won his release after four months. He later said that the revelation of his mission came to him there.""",
            date=when(1852, 8, end=(1852, 12)), camera={"center": [51.4, 35.7], "zoom": 6.2},
            entities=[ent(*QAJAR, show=True), ent(*BAHA, role="imprisoned, later founder"), ent("Naser al-Din Shah", "Q159416", role="the shah attacked"),
                      ent("Síyáh-Chál", "Q2120320", role="the dungeon")])
    st.hide("bab")
    st.state("tehran", active=True); st.state("siyah-chal", active=True, state="held")
    st.put("bl", at=list(TEHRAN))

    # 4
    st.step("baghdad", "Exile to Baghdad", "1853–1863", """After his release Baháʼu'lláh was banished from Iran. In January 1853 he and his family set out
        on a three-month journey to Baghdad, in the Ottoman Empire, where he and other Bábís lived in exile. His leadership revived the
        persecuted community back in Iran, and the Iranian authorities asked for his removal. Tension grew with his half-brother
        Ṣubḥ-i-Azal, whom the Báb had designated a leading figure among the Bábís and who did not accept Baháʼu'lláh's later claim.""",
            date=when(1853), camera={"center": [47.5, 34.5], "zoom": 5.2},
            entities=[ent(*OTTOMAN, show=True), ent(*QAJAR, show=True), ent(*BAHA, role="in exile"),
                      ent("Baghdad", "Q1530", role="place of exile"), ent("Subh-i-Azal", "Q923673", role="appointed leader of the Bábís")])
    st.state("route-bl", active=True, line=chain(EXILE1))
    st.state("baghdad", active=True)
    st.put("bl", at=list(BAGHDAD), move="march", via=EXILE1[1:-1])
    conj(st)

    # 5
    st.step("ridvan", "Ridván and the summons to Constantinople", "April–August 1863", """From 22 April 1863 Baháʼu'lláh camped for twelve
        days in the Garden of Ridván on the Tigris near Baghdad, and there declared to his companions that he was the messenger the Báb had
        foretold. Baháʼís keep the twelve days as the festival of Ridván. That April, after Persia pressed for his removal from Baghdad, the
        sultan had invited him to reside in the Ottoman capital; he left the garden on 3 May and travelled over land to Constantinople,
        arriving on 16 August 1863.""",
            date=when(1863, 4, end=(1863, 8)), camera={"center": [36.0, 37.5], "zoom": 4.4},
            entities=[ent(*OTTOMAN, show=True), ent(*BAHA, role="declared his mission"), ent("Istanbul", "Q406", role="the capital he was summoned to")])
    st.state("route-bl", line=chain(EXILE1, EXILE2))
    st.state("istanbul", active=True)
    st.put("bl", at=list(ISTANBUL), move="march", via=EXILE2[1:-1])
    conj(st)
    st.note(offset(BAGHDAD, east=5_000, north=5_000), "Garden of Ridván, from 22 April 1863", "event")

    # 6
    st.step("edirne", "Adrianople and the letters to rulers", "December 1863–1868", """Baháʼu'lláh stayed less than four months in Constantinople
        before the sultan's government, under pressure from the Persian ambassador, banished him to Adrianople. He and his family set out in
        December 1863 on a journey of twelve days, and he stayed there four and a half years. In Adrianople his claim became public through letters.
        When Ṣubḥ-i-Azal refused it, the Bábí community split: the followers of Baháʼu'lláh, the vast majority, became known as Baháʼís,
        and those of Ṣubḥ-i-Azal as Azalis. From 1866 he wrote to rulers including Pius IX, Napoleon III, Alexander II and Queen Victoria.""",
            date=when(1863, 12, end=(1868, 8)), camera={"center": [30.0, 41.0], "zoom": 5.4},
            entities=[ent(*OTTOMAN, show=True), ent(*BAHA, role="under house arrest"), ent("Edirne", "Q43387", role="place of exile"),
                      ent("Pope Pius IX", "Q43720", role="addressed in a letter"), ent("Napoleon III", "Q7721", role="addressed in a letter"),
                      ent("Queen Victoria", "Q9439", role="addressed in a letter")])
    st.state("route-bl", line=chain(EXILE1, EXILE2, EXILE3))
    st.state("edirne", active=True)
    st.put("bl", at=list(EDIRNE), move="march", via=EXILE3[1:-1])
    conj(st)

    # 7
    st.step("acre", "The prison city of Acre", "August 1868", """A decree of 1868 banished all Bábís to Cyprus or ʻAkká, and Baháʼu'lláh and his
        family left Adrianople on 12 August 1868, arriving by land and sea in Acre on 31 August. The first years in the Ottoman penal colony were
        harsh, and his son Mírzá Mihdí died there. In time the conditions eased and he was allowed to live outside the walls. He spent his last
        years in the mansion of Bahjí, still formally a prisoner, wrote the Kitáb-i-Aqdas, and died on 29 May 1892. His grave at Bahjí is the
        point Baháʼís face in prayer.""",
            date=when(1868, 8), camera={"center": [32.0, 37.0], "zoom": 4.2},
            entities=[ent(*OTTOMAN, show=True), ent(*BAHA, role="prisoner of the sultan"), ent("Acre", "Q126084", role="penal colony"),
                      ent("Shrine of Bahá'u'lláh", "Q187499", role="his burial place at Bahjí")])
    st.state("route-bl", line=chain(EXILE1, EXILE2, EXILE3, EXILE4))
    st.state("acre", active=True)
    st.put("bl", at=list(ACRE), move="sail", via=EXILE4[1:-1])
    conj(st)

    # 8
    st.step("reach-1892", "The community at Baháʼu'lláh's death", "1892", """By the time Baháʼu'lláh died on 29 May 1892, Baháʼí communities
        existed in Armenia, Burma, Egypt, Georgia, India, Lebanon, what is now Pakistan, Sudan, Syria, Turkey and Turkmenistan, as well as in
        his native Iran. The mass of believers lay in the Persian and Ottoman world. His will named his eldest
        son ʻAbbás Effendi, known as ʻAbdu'l-Bahá, as leader of the community. ʻAbdu'l-Bahá had shared the exile and was himself still a prisoner.""",
            date=when(1892, 5), camera={"center": [48.0, 34.0], "zoom": 3.5},
            entities=[ent(*OTTOMAN, show=True), ent(*QAJAR, show=True), ent(*ABDU, role="successor named in the will"), ent(*BAHA, role="died 1892")])
    st.hide("bl")
    st.state("shrine-baha", active=True)
    st.state("cairo", active=True); st.state("delhi", active=True); st.state("ashgabat", active=True)
    st.state("reach-1892", active=True, state="new", area=hull(CAIRO, DELHI, ASHGABAT, TABRIZ, TBILISI, ISTANBUL, km=150))

    # 9
    st.step("west-seeded", "The first converts in America", "1894–1900", """The faith reached the West slowly. Ibrahim Kheiralla settled in New York,
        moved to Chicago in 1894 on the interest raised by the Parliament of Religions, and taught classes there; Thornton Chase, who joined, is
        generally counted the first lasting Western Baháʼí. A community soon grew in Kenosha. In 1898 Kheiralla and other American pilgrims
        visited ʻAbdu'l-Bahá in Palestine, and Kheiralla was later declared a Covenant-breaker after claiming independent leadership. Sarah
        Farmer, founder of the Green Acre summer school in Maine, met ʻAbdu'l-Bahá in 1900 and converted.""",
            date=when(1894, 1, end=(1900, 12)), camera={"center": [-82.0, 41.5], "zoom": 4.6},
            entities=[ent("Baháʼí Faith in the United States", "Q47002394", role="the first Western community"), ent(*ABDU, role="head of the faith in Acre")])
    st.state("chicago", active=True); st.state("kenosha", active=True); st.state("newyork", active=True); st.state("eliot", active=True)
    st.state("us-seed", active=True, state="new", area=hull(CHICAGO, KENOSHA, NEW_YORK, ELIOT, km=80))
    st.put("pilgrims", at=list(CHICAGO))
    st.note(offset(CHICAGO, east=-15_000, north=-15_000), "Chicago: Thornton Chase, first lasting convert", "event")

    # 10
    st.step("remains-shrine", "The Báb comes home to Mount Carmel", "1899–1909", """The Báb's remains had been hidden after his death by a handful of Bábís
        and were carried in secret by way of Isfahan, Kermanshah, Baghdad and Damascus to Beirut and then by sea to Acre, arriving in 1899. In 1908
        the Young Turk Revolution freed all political and religious prisoners in the Ottoman Empire and ʻAbdu'l-Bahá was released. In 1909 he buried the
        Báb in a tomb he had built on Mount Carmel in Haifa, on the site Baháʼu'lláh had pointed out. The Shrine of the Báb has since become a
        centre of pilgrimage, and Haifa the seat of the faith's world centre.""",
            date=when(1899, 1, end=(1909, 12)), camera={"center": [40.0, 33.5], "zoom": 4.6},
            entities=[ent(*OTTOMAN, show=True), ent(*ABDU, role="freed in 1908, built the tomb"), ent("Haifa", "Q41621", role="site of the shrine"),
                      ent("Shrine of the Báb", "Q1462314", role="tomb built 1909"), ent(*BAB, role="his remains reburied")])
    st.hide("pilgrims")
    st.state("route-remains", active=True, line=chain(REMAINS))
    st.state("haifa", active=True); st.state("shrine-bab", active=True, state="founded")
    st.put("remains", start=list(TABRIZ), at=list(HAIFA), move="march", via=REMAINS[1:])
    conj(st)

    # 11
    st.step("europe-1911", "ʻAbdu'l-Bahá in Europe", "August–December 1911", """In 1910, free to leave, ʻAbdu'l-Bahá began a three-year journey to
        Egypt, Europe and North America. He sailed from Haifa to Port Said on 29 August 1910 and stayed about a year in Egypt, then on
        11 August 1911 left for Marseille. From August to December 1911 he visited cities in Europe including London, Bristol and Paris, to
        support the small Western communities and spread his father's teachings. After a stay by Lake Geneva he reached London on 4 September,
        went twice to Bristol, and on 3 October left London for Paris, where he stayed nine weeks. On 2 December 1911 he left France to
        return to Egypt.""",
            date=when(1911, 8, end=(1911, 12)), camera={"center": [15.0, 42.0], "zoom": 3.4},
            entities=[ent(*ABDU, role="travelling teacher")])
    st.hide("remains")
    st.state("route-ab", active=True, line=chain(EUR1, RET1))
    st.state("paris", active=True); st.state("london", active=True); st.state("alexandria", active=True)
    st.put("ab", start=list(HAIFA), at=list(ALEXANDRIA), move="sail", via=EUR1[1:] + RET1[1:-1])
    conj(st)

    # 12
    st.step("america-1912", "Across North America", "March–December 1912", """ʻAbdu'l-Bahá boarded the RMS Cedric at Alexandria on 25 March
        1912 and sailed by way of Naples and Gibraltar to New York, arriving on 11 April; he had declined passage on the Titanic. He spent most of his time in New York but visited Chicago, Cleveland, Pittsburgh,
        Washington, Boston and Philadelphia, and later New Hampshire, the Green Acre school in Maine, Montreal, then Minneapolis, San Francisco and Los
        Angeles, returning east at the end of October. His talks, which stressed the oneness of humanity, equality of women and men, and world peace,
        were the subject of hundreds of newspaper articles. He sailed back to Europe on 5 December 1912.""",
            date=when(1912, 3, end=(1912, 12)), camera={"center": [-76.0, 42.0], "zoom": 4.4},
            entities=[ent(*ABDU, role="on tour"), ent("Baháʼí Faith in the United States", "Q47002394", role="host community")])
    st.state("route-ab2", active=True, line=chain(EUR2, AMER))
    st.state("us-seed", area=hull(CHICAGO, KENOSHA, NEW_YORK, ELIOT, (-77.0, 38.9), km=120))
    st.put("ab", at=list(ELIOT), move="sail", via=EUR2[1:] + AMER[1:-1])
    conj(st)
    st.note(offset(NEW_YORK, east=5_000, north=-10_000), "New York, 11 April 1912", "event")

    # 13
    st.step("plans-1937", "Shoghi Effendi's plans", "1937–1944", """ʻAbdu'l-Bahá died on 28 November 1921, and his will made his eldest grandson Shoghi Effendi the
        first Guardian of the faith. From Haifa, where he developed the Baháʼí World Centre, Shoghi Effendi built an administrative order and
        launched plans for expansion. The first, in 1937, asked the Baháʼís of North America to establish the faith in every country of Latin America
        and to finish the outer structure of the House of Worship in Wilmette, Illinois. A 1936 religious census by the US government had counted 2,584 Baháʼís;
        by 1944 every US state had at least one local assembly and about 4,800 Baháʼís were reported.""",
            date=when(1937), camera={"center": [-30.0, 38.0], "zoom": 2.6},
            entities=[ent(*SHOGHI, role="first Guardian"), ent("Haifa", "Q41621", role="seat of the world centre")])
    st.hide("ab")
    st.state("wilmette", active=True, state="founded")
    st.state("us-seed", area=hull(CHICAGO, WILMETTE, NEW_YORK, ELIOT, (-77.0, 38.9), km=150))
    st.put("pioneers", at=list(WILMETTE))

    # 14
    st.step("crusade-1953", "The Ten Year Crusade", "1953", """In 1953 Shoghi Effendi launched the first international plan, the Ten Year Crusade, with
        goals of founding communities and institutions, translating texts into new languages and sending pioneers to lands the faith had not
        reached. Twelve National Spiritual Assemblies existed when it began. There were roughly 200,000 Baháʼís in 1950; until the 1950s the
        vast majority had lived in Iran, with converts elsewhere found mostly in India and the Western world. Most of the growth in the late
        20th century was seeded from North America by the planned migration of individuals.""",
            date=when(1953), camera={"center": [20.0, 35.0], "zoom": 2.4},
            entities=[ent(*SHOGHI, role="launched the Crusade"), ent("Haifa", "Q41621", role="seat of the world centre")])
    st.hide("pioneers")
    st.state("haifa", state="held")

    # 15
    st.step("persecution-1955", "Persecution in the birthplace", "1955", """In Iran the faith had never been free of attack: more than 100 Baháʼís were
        killed in Yazd in 1903, and the Baháʼí schools in Tehran were closed in the 1930s and 1940s. In 1955 an approved and coordinated anti-Baháʼí
        campaign began, with propaganda on state radio and in official newspapers, and the Baháʼí centre in Tehran was demolished on the
        order of the military governor. After the 1979 revolution Iranian Baháʼís would suffer further arrests, expulsions from
        university and the loss of property.""",
            date=when(1955), camera={"center": [51.4, 35.0], "zoom": 5.0},
            entities=[ent("Baháʼí Faith", "Q22679", role="the community under attack")])
    st.state("tehran", state="contested")

    # 16
    st.step("custodians-1957", "A leader dies without a successor", "1957", """Shoghi Effendi died unexpectedly after a short illness on 4 November
        1957 in London and was buried there. He had no children and no successor could be named, so the Hands of the Cause he had appointed
        took over as a collective leadership. They carried on the Ten Year Crusade and organised the first election of the Universal House of
        Justice, making themselves ineligible for it.""",
            date=when(1957, 11), camera={"center": [10.0, 45.0], "zoom": 3.2},
            entities=[ent(*SHOGHI, role="died in London"), ent("Haifa", "Q41621", role="seat of the world centre")])
    st.state("london", state="held")

    # 17
    st.step("house-of-justice-1963", "The Universal House of Justice", "1963", """At the close of the Ten Year Crusade in 1963 the first Universal House of Justice
        was elected by the delegates of the National Spiritual Assemblies, which had grown to 56 countries and territories from 12 in 1953. The
        elected nine-member body, based in Haifa, remains the supreme governing body. It ruled that no further Guardian could be appointed.
        Its later plans took the faith on, with over 4 million believers reported by the late 1980s and
        the Ruhi courses becoming the main way of deepening in the late 1990s.""",
            date=when(1963), camera={"center": [34.99, 32.82], "zoom": 4.4},
            entities=[ent("Haifa", "Q41621", role="seat of the House of Justice")])
    st.state("haifa", state="peak")

    features = [
        city("shiraz", SHIRAZ, "Shiraz", name="Shiraz"),
        city("isfahan", ISFAHAN, "Isfahan", name="Isfahan"),
        city("tabriz", TABRIZ, "Tabríz", name="Tabriz"),
        city("maku", MAKU, "Máh-Kú", name="Maku"),
        city("tehran", TEHRAN, "Tehran", name="Tehran"),
        site("siyah-chal", SIYAH_CHAL, "Síyáh-Chál dungeon", "Síyáh-Chál", "Q2120320"),
        city("baghdad", BAGHDAD, "Baghdad", name="Baghdad", qid="Q1530"),
        city("istanbul", ISTANBUL, "Constantinople", name="Istanbul", qid="Q406", kind="port"),
        city("edirne", EDIRNE, "Adrianople", name="Edirne", qid="Q43387"),
        city("acre", ACRE, "Acre", name="Acre", qid="Q126084", kind="port"),
        city("haifa", HAIFA, "Haifa", name="Haifa", qid="Q41621", kind="port"),
        site("shrine-baha", SHRINE_BAHA, "Shrine of Baháʼu'lláh", "Shrine of Bahá'u'lláh", "Q187499"),
        site("shrine-bab", SHRINE_BAB, "Shrine of the Báb", "Shrine of the Báb", "Q1462314"),
        city("cairo", CAIRO, "Cairo", name="Cairo"),
        city("delhi", DELHI, "Delhi", name="Delhi"),
        city("ashgabat", ASHGABAT, "Ashgabat", name="Ashgabat"),
        city("newyork", NEW_YORK, "New York", name="New York", kind="port"),
        city("chicago", CHICAGO, "Chicago", name="Chicago"),
        city("kenosha", KENOSHA, "Kenosha", name="Kenosha"),
        city("eliot", ELIOT, "Green Acre, Eliot", name="Eliot, Maine"),
        city("wilmette", WILMETTE, "Wilmette", name="Wilmette"),
        city("paris", PARIS, "Paris", name="Paris"),
        city("alexandria", ALEXANDRIA, "Alexandria", name="Alexandria", qid="Q87", kind="port"),
        city("london", LONDON, "London", name="London", kind="port"),
        march("route-bab", "The Báb's captivity, 1845–50", chain(BAB1, BAB2, BAB3), route_kind="road"),
        march("route-bl", "Baháʼu'lláh's exiles, 1853–68", chain(EXILE1, EXILE2, EXILE3, EXILE4), route_kind="migration"),
        march("route-remains", "The Báb's remains, to 1899", chain(REMAINS), route_kind="pilgrimage"),
        march("route-ab", "ʻAbdu'l-Bahá to Egypt and Europe, 1910–11", chain(EUR1, RET1), route_kind="voyage"),
        march("route-ab2", "ʻAbdu'l-Bahá to North America, 1912", chain(EUR2, AMER), route_kind="voyage"),
        region("bab-zone", "spread", "Bábí movement in Iran", hull(SHIRAZ, ISFAHAN, TEHRAN, TABRIZ, km=70), side="b"),
        region("reach-1892", "extent", "Baháʼí communities by 1892", hull(CAIRO, DELHI, ASHGABAT, TABRIZ, TBILISI, ISTANBUL, km=150), side="b"),
        region("us-seed", "spread", "Baháʼí communities in the United States", hull(CHICAGO, KENOSHA, NEW_YORK, ELIOT, km=80), side="b"),
    ]
    return st.doc(
        schema=3, slug="bahai-faith", kind="diffusion",
        entity={"name": "Baháʼí Faith", "wikidata": "Q22679"},
        title="The Baháʼí Faith: from Persia to the world, 1844–1963", date_label="1844–1963", year=1844,
        period={"start": {"year": 1844, "month": 5}, "end": {"year": 1963}},
        camera={"center": [40.0, 33.0], "zoom": 3.0},
        intro="""A religion that began with a merchant's son in Shiraz in 1844 and became a worldwide community within a century. The Báb,
            executed in 1850, was followed by Baháʼu'lláh, who was driven from Tehran to Baghdad, Constantinople, Adrianople and finally the
            Ottoman prison city of Acre. His son ʻAbdu'l-Bahá carried the message to Europe and North America, and ʻAbdu'l-Bahá's grandson Shoghi Effendi
            organised the community into a worldwide plan. This replay follows the people and places from the Báb's declaration to the first
            election of the Universal House of Justice in 1963.""",
        outcome="By 1963 an elected Universal House of Justice sat in Haifa, and national assemblies existed in 56 countries and territories; its later plans carried the growth to the end of the century.",
        uncertainty="""Every route between named places is reconstructed: the Báb's road to Tabríz, Baháʼu'lláh's roads to Baghdad, Constantinople and Adrianople, the sea
            passage to Acre, the carrying of the Báb's remains, and ʻAbdu'l-Bahá's voyages, including his departure from Alexandria in August 1911 and his return to Egypt by way of
            Marseille that December. Scholars dispute the nature of the Báb's designation of Ṣubḥ-i-Azal: a full succession, a nominal or
            protective designation pending the promised one, or part of the Báb's rejection of formal successorship. Accounts of the 1852 attempt on the shah differ:
            two Bábí youths in one, about three Bábís in another. So do the figures for the killings that followed: about fifty Bábís killed in
            Tehran, with hundreds reported killed in the newspapers by October and tens of thousands by the end of December; a slaughter of
            several thousand; or at least 10,000 killed that year. Baháʼu'lláh's letters to rulers are dated from 1866 in Adrianople in one account; another
            dates the first, to the Ottoman sultan, to 1863 in Constantinople. Membership
            figures are estimates: the 1936 count of 2,584 comes from a religious census by the US government, while no counter is named for
            the figures of about 200,000 in 1950 and over 4 million by the late 1980s.""",
        legend=[{"swatch": "#7c3aed", "label": "Route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Community area (approximate)", "style": "fill"},
                {"swatch": "#0f766e", "label": "Place", "style": "dot"}],
        sources=[{"title": "Baháʼí Faith — Wikipedia", "url": "https://en.wikipedia.org/wiki/Baháʼí_Faith", "kind": "web"},
                 {"title": "History of the Baháʼí Faith — Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_the_Baháʼí_Faith", "kind": "web"},
                 {"title": "ʻAbdu'l-Bahá — Wikipedia", "url": "https://en.wikipedia.org/wiki/ʻAbdu'l-Bahá", "kind": "web"},
                 {"title": "Baháʼí Faith in the United States — Wikipedia", "url": "https://en.wikipedia.org/wiki/Baháʼí_Faith_in_the_United_States", "kind": "web"},
                 {"title": "Baháʼu'lláh — Wikipedia", "url": "https://en.wikipedia.org/wiki/Baháʼu'lláh", "kind": "web"},
                 {"title": "ʻAbdu'l-Bahá's journeys to the West — Wikipedia", "url": "https://en.wikipedia.org/wiki/ʻAbdu'l-Bahá's_journeys_to_the_West", "kind": "web"}],
        sides=[{"id": "b", "name": "Baháʼí community", "color": "#7c3aed"}],
        units=[{"id": "bab", "side": "b", "kind": "group", "label": "The Báb"},
               {"id": "bl", "side": "b", "kind": "group", "label": "Baháʼu'lláh"},
               {"id": "remains", "side": "b", "kind": "group", "label": "The Báb's remains"},
               {"id": "ab", "side": "b", "kind": "expedition", "label": "ʻAbdu'l-Bahá"},
               {"id": "pilgrims", "side": "b", "kind": "group", "label": "Early American Baháʼís"},
               {"id": "pioneers", "side": "b", "kind": "group", "label": "Pioneers from North America"}],
        features=features,
    )
