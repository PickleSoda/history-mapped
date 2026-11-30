"""Crimean War, 1853-1856 - map story builder (schema 3, war).
Sources: the Wikipedia article "Crimean War" (lead and the Danube, Black Sea, Crimean, Siege of Sevastopol,
Caucasus, Baltic, Azov, Sinop and peace sections), read through `brief` and `research`.
Anchors: battle sites from their P625 (brief), except the Chernaya (Wikidata's point lies ~17 km up the valley;
placed at Traktir Bridge by the siege lines, as the battle article describes); Kars, Balaklava, Saky and Mykolaivka
from their P625; other towns from well-known modern coordinates.
Reconstructed: all routes, the Danubian occupation hulls, the siege lines, the Bessarabian cession area."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

SEVASTOPOL = (33.5225, 44.605)
SINOP = (35.15, 42.02)
SILISTRA = (27.26, 44.119)
ALMA = (33.669, 44.831)
BALACLAVA = (33.573, 44.572)
BALAKLAVA_PORT = (33.598, 44.505)
INKERMAN = (33.592, 44.585)
CHERNAYA = (33.66, 44.545)
BOMARSUND = (20.238, 60.212)
BUCHAREST = (26.10, 44.43)
IASI = (27.59, 47.16)
FOCSANI = (27.18, 45.70)
CRAIOVA = (23.80, 44.33)
CALAFAT = (22.93, 43.99)
OLTENITA = (26.64, 44.09)
GIURGIU = (25.97, 43.90)
VARNA = (27.92, 43.20)
CONSTANTINOPLE = (28.98, 41.01)
YEVPATORIA = (33.36, 45.20)
LANDING = (33.60, 45.03)  # the Kalamita Bay beaches, between Saky and Mykolaivka
KAMIESCH = (33.43, 44.58)
KERCH = (36.47, 45.36)
TAGANROG = (38.90, 47.21)
KINBURN = (31.52, 46.58)
SVEABORG = (24.99, 60.145)
KRONSTADT = (29.77, 59.99)
KARS = (43.096, 40.608)
GYUMRI = (43.84, 40.79)
BATUM = (41.64, 41.64)
SUKHUM = (41.02, 43.00)
INGUR = (41.58, 42.40)
ODESSA = (30.73, 46.48)
PARIS = (2.35, 48.86)

RU = ("Russian Empire", "Q34266")
OT = ("Ottoman Empire", "Q12560")
UK = ("United Kingdom of Great Britain and Ireland", "Q174193")
FR = ("Second French Empire", "Q71092")
SA = ("Kingdom of Sardinia", "Q2577303")

L_SINOP = [SEVASTOPOL, (33.47, 44.635), (33.33, 44.61), (33.40, 44.45), (34.5, 43.3), SINOP]  # out of the roadstead, round Cape Chersonesus
L_CRIMEA = [VARNA, (30.5, 44.2), (32.2, 44.9), (33.3, 45.1), LANDING]
L_ALMA = [LANDING, (33.62, 44.93), ALMA]
L_FLANK = [ALMA, (33.66, 44.64), (33.65, 44.55), BALAKLAVA_PORT]
# Wallachia and Moldavia west of the Prut, down to the Danube's north bank (two hulls, joined)
WALLACHIA = hull(CALAFAT, (22.66, 44.63), (23.27, 45.04), (24.37, 45.10), FOCSANI, (27.97, 45.27),
                 OLTENITA, GIURGIU, km=15)
MOLDAVIA = hull((26.67, 47.75), IASI, (28.05, 45.43), FOCSANI, (26.91, 46.57), (26.37, 46.93), km=15)
PRINCIPALITIES = merge_rings(WALLACHIA, MOLDAVIA)
# the Allied-held Chersonese upland: the French base at Kamiesch, the British at Balaklava,
# and the trench lines south of the city (kept clear of Sevastopol itself)
SIEGE = hull(KAMIESCH, (33.47, 44.596), (33.52, 44.588), (33.555, 44.590), INKERMAN, BALAKLAVA_PORT, km=0.6)


def build() -> dict:
    st = Story()

    st.step("principalities", "Russia occupies the Principalities", "July 1853", """
        The quarrel began over the Tsar's demand to protect the Sultan's Orthodox subjects. When the Porte refused, Russian troops crossed the Prut in July 1853 and occupied Moldavia and Wallachia, bringing an army to the north bank of the Danube. The Ottomans answered by massing forces at Vidin in the west and Silistra in the east. Austria, concerned by the armies gathering on the river, moved forces into Transylvania; fearing Russia more than the Ottomans, it resisted Russian approaches and stayed neutral. Britain and France, anxious to keep the Ottoman Empire standing as a counterweight to Russia, sent their fleets towards the Dardanelles.""",
            date=when(1853, 7), camera={"center": [27.5, 45.0], "zoom": 5.0},
            entities=[ent(*RU, role="occupied the Principalities", show=True), ent(*OT, role="defender", show=True),
                      ent("Danubian Principalities", "Q627527", role="occupied territory", show=True)])
    st.state("principalities-area", active=True)
    st.put("ru-danube", start=list(IASI), at=list(BUCHAREST), move="march", via=[FOCSANI])
    conj(st)
    st.state("bucharest", active=True)

    st.step("danube-opens", "The Ottomans cross the Danube", "October 1853", """
        The Ottomans issued an ultimatum in September and declared war in October. Omar Pasha crossed the Danube at Vidin and took Calafat, while other forces crossed at Silistra and attacked the Russians at Oltenita, where a Russian counterattack was beaten back. Calafat was contested into 1854: the Ottomans won at Chetatea in January, and the Russians besieged the town from late January until May. Far to the east, on the Caucasus front, the Ottomans seized the border fort of Saint Nicholas in a surprise night attack on 27/28 October.""",
            date=when(1853, 10, end=(1853, 12)),
            entities=[ent(*OT, role="declared war", show=True), ent(*RU, show=True),
                      ent("Omar Pasha", "Q560045", role="Ottoman commander")])
    st.put("ot-danube", start=list(SILISTRA), at=list(OLTENITA), move="attack")
    st.put("ot-kars", at=list(KARS))
    st.put("ru-cauc", at=list(GYUMRI))
    st.state("calafat", active=True)
    st.state("oltenita", active=True)

    st.step("sinop", "The Battle of Sinop", "30 November 1853", """
        A small Russian force found the Ottoman squadron sheltering in Sinop and blockaded it from 23 November. Once reinforced, six Russian ships of the line and five smaller warships under Nakhimov entered the harbour on 30 November and destroyed eleven Ottoman warships, mostly frigates, anchored under the guns of the shore batteries. The two empires were already at war and there was no evidence of Russian atrocities, yet the British and French press called it the massacre of Sinope, and public outrage pushed both governments towards intervention.""",
            date=when(1853, 11, end=(1853, 11)), camera={"center": [34.0, 43.2], "zoom": 5.2},
            entities=[ent("Battle of Sinop", "Q427958", role="Russian naval victory", show=True),
                      ent("Pavel Nakhimov", "Q345365", role="Russian admiral")])
    st.state("r-sinop", active=True, line=chain(L_SINOP))
    st.state("sinop-site", active=True)
    st.put("ru-fleet", start=list(SEVASTOPOL), at=[35.10, 42.05], move="sail", via=L_SINOP[1:-1])
    conj(st)
    st.put("ot-fleet", at=[35.20, 41.99], state="sunk")

    st.step("fleets-war", "Britain and France enter", "January-March 1854", """
        On 3 January 1854 the Anglo-French fleets entered the Black Sea to cover the Ottomans, and the Russians abandoned their coastal line from Anapa southward. Russia ignored an Anglo-French ultimatum of 27 February to leave the Principalities, and France and Britain declared war on 27 and 28 March. After the declaration a British frigate, HMS Furious, was fired on outside Odessa harbour, and in response an Anglo-French fleet bombarded the port and did much damage to the town.""",
            date=when(1854, 1, end=(1854, 3)), camera={"center": [31.0, 43.5], "zoom": 5.0},
            entities=[ent(*UK, role="declared war", show=True), ent(*FR, role="declared war", show=True)])
    st.hide("ot-fleet")
    st.hide("ru-fleet")
    st.put("al-fleet", start=[29.1, 41.2], at=[30.5, 44.3], move="sail", via=[(29.6, 42.8)])
    conj(st)
    st.state("odessa", active=True)
    st.note(ODESSA, "Odessa bombarded", "event")

    st.step("silistra", "Silistra holds", "April-June 1854", """
        In spring 1854 the Russians crossed the lower Danube into Dobruja and reached the lines of Trajan's Wall. In the centre about 60,000 Russians laid siege to Silistra, held by some 15,000 defenders with three months of supplies. In the west, Austrian forces that had swollen to 280,000 men dissuaded the Russians from attacking Vidin. The Orthodox Serbs and Bulgarians failed to rise, and on 23 June the Russians lifted the siege. The British and French, still short of equipment, could not take the field yet.""",
            date=when(1854, 4, end=(1854, 6)), camera={"center": [27.5, 44.4], "zoom": 6.0},
            entities=[ent("Siege of Silistra", "Q815207", role="Ottoman defence", show=True),
                      ent(*RU, show=True), ent(*OT, show=True)])
    st.put("ru-danube", at=[27.45, 44.25], move="advance", via=[(26.8, 44.5)])
    conj(st)
    st.state("silistra-site", active=True)

    st.step("varna", "Varna and the Russian withdrawal", "June-July 1854", """
        In June the Allied fleets carried the expeditionary force to Varna on the Black Sea coast, but it made little advance from its base there. In July the Ottomans under Omar Pasha crossed into Wallachia and took Giurgiu on 7 July, threatening Bucharest. Faced with an Austrian ultimatum, Nicholas I ordered the Russians out of the Principalities on 26 July. The stated cause of the war had gone, but press and public opinion in Britain and France would not let it end.""",
            date=when(1854, 6, end=(1854, 7)), camera={"center": [27.0, 44.0], "zoom": 5.8},
            entities=[ent(*UK, show=True), ent(*FR, show=True), ent("Omar Pasha", "Q560045", role="took Giurgiu")])
    st.put("al-army", start=list(CONSTANTINOPLE), at=list(VARNA), move="sail", via=[(29.5, 42.2)])
    conj(st)
    st.put("ot-danube", at=list(GIURGIU), move="attack", via=[(26.5, 43.9)])
    st.put("ru-danube", at=list(IASI), move="retreat", via=[BUCHAREST, FOCSANI])
    conj(st)
    st.state("principalities-area", active=False)
    st.state("giurgiu", active=True)
    st.state("varna-city", active=True)

    st.step("bomarsund", "Bomarsund and the Baltic", "August 1854", """
        An Anglo-French fleet entered the Baltic in April 1854 and returned in August, the largest force assembled since the Napoleonic Wars. Its commanders, Napier and Parseval-Deschenes, judged the Sveaborg fortress too well defended to engage and kept mostly to blockading trade, but a Franco-British force captured and destroyed the Russian fortress of Bomarsund on the Aland Islands. The Baltic operations were chiefly meant to pin down the Russian army guarding the capital and to choke seaborne trade, and in that they succeeded.""",
            date=when(1854, 8), camera={"center": [22.0, 59.9], "zoom": 5.2},
            entities=[ent("Battle of Bomarsund", "Q2091915", role="allied capture", show=True), ent(*RU, show=True)])
    st.put("bal-fleet", at=list(BOMARSUND))
    st.state("bomarsund-site", active=True)
    st.state("kronstadt", active=True)

    st.step("landing", "The landing in the Crimea", "September 1854", """
        After long preparation about 360 ships sailed for the Crimea in seven columns, each steamer towing two sailing vessels. The fleet anchored off Yevpatoria on 13 September, and the town surrendered. The troops then landed on the sandy beaches of Kalamita Bay on 14 September, where the Russians, expecting a landing at Katcha, were taken by surprise. Landing the stores, horses and guns took another four days. The Russian fleet declined to engage and kept to Sevastopol as a fleet in being.""",
            date=when(1854, 9, end=(1854, 9)), camera={"center": [33.0, 45.0], "zoom": 6.5},
            entities=[ent(*UK, show=True), ent(*FR, show=True), ent(*OT, show=True)])
    st.state("r-crimea", active=True, line=sea_chain(L_CRIMEA))
    st.put("al-army", start=list(VARNA), at=list(LANDING), move="sail", via=L_CRIMEA[1:-1])
    conj(st)
    st.put("al-fleet", start=[30.5, 44.3], at=[33.45, 45.05], move="sail", via=[(31.8, 44.9), (33.0, 45.1)])
    conj(st)
    st.state("yevpatoria", active=True)

    st.step("alma", "The Alma", "20 September 1854", """
        Marching south, the Allies met the Russian army on the heights above the River Alma. After about three hours the frontal attack drove the Russians from their dug-in positions. The war's overview article puts the losses at 3,300 Allied and 6,000 Russian; the battle's own article gives 4,103 and about 5,700. The Allies did not pursue, one of the war's many strategic errors, and the Russians themselves noted that had the Allies pressed south that day they would easily have taken Sevastopol.""",
            date=when(1854, 9, end=(1854, 9)), camera={"center": [33.5, 44.9], "zoom": 8.0},
            entities=[ent("Battle of Alma", "Q913604", role="Allied victory", show=True)])
    st.state("r-alma", active=True, line=chain(L_ALMA))
    st.put("al-army", at=[33.60, 44.80], move="advance", via=[(33.62, 44.93)])
    st.put("ru-crimea", at=[33.72, 44.82])
    st.state("alma-site", active=True)

    st.step("siege-begins", "Balaclava and Inkerman", "October-November 1854", """
        Judging the north side too strongly held, the commanders marched the army round to the south of Sevastopol, with the British basing themselves at Balaclava and the French at Kamiesch. The first bombardment opened on 17 October with 126 guns, but the Russians soon outgunned the Allies. A Russian counterattack on the Balaclava base on 25 October was repulsed, as was a second at Inkerman on 5 November. The front settled into the long siege.""",
            date=when(1854, 10, end=(1854, 11)), camera={"center": [33.58, 44.6], "zoom": 10.0},
            entities=[ent("Siege of Sevastopol", "Q815216", role="siege opens", show=True),
                      ent("Battle of Balaclava", "Q464512", role="Russian counterattack", show=True),
                      ent("Battle of Inkerman", "Q770536", role="Russian defeat", show=True),
                      ent("FitzRoy Somerset, 1st Baron Raglan", "Q335138", role="British commander")])
    st.state("r-flank", active=True, line=chain(L_FLANK))
    st.put("al-army", at=[33.55, 44.55], move="march", via=[(33.66, 44.64), (33.65, 44.56)])
    conj(st)
    st.put("ru-crimea", at=[33.64, 44.62], move="advance")
    st.state("siege-lines", active=True)
    st.state("balaclava-site", active=True)
    st.state("inkerman-site", active=True)
    st.state("sevastopol", active=True)

    st.step("winter", "A winter of mud and sickness", "November 1854-March 1855", """
        On 14 November the Balaklava Storm sank some thirty Allied transports, among them one carrying winter clothing. The road from the coast dissolved into a quagmire, a tramway and a telegraph were ordered but long delayed, and the troops suffered badly from cold and sickness. In February 1855 the Russians attacked the Allied base at Eupatoria and were beaten; Nicholas I, sick and remorseful, caught pneumonia and died on 2 March.""",
            date=when(1854, 11, end=(1855, 3)), camera={"center": [33.58, 44.6], "zoom": 10.0},
            entities=[ent("Nicholas I of Russia", "Q130734", role="died 2 March 1855")])
    st.state("eupatoria-site", active=True)

    st.step("azov-kerch", "Kerch and the Sea of Azov", "May-September 1855", """
        To open another front and cut Russian supplies to Sevastopol, 60 ships carrying 7,000 French, 5,000 Ottoman and 3,000 British troops set off for Kerch on 24 May 1855, and the landings succeeded. Anglo-French warships passed the Kerch Strait and struck at Russian posts along the Sea of Azov. At Taganrog, the main hub near Rostov, the governor refused to surrender; the town was shelled and a landing was thrown back by Don Cossacks. A gunboat grounded there in July was captured and blown up, and the squadron left the gulf on 2 September.""",
            date=when(1855, 5, end=(1855, 9)), camera={"center": [36.5, 45.8], "zoom": 6.0},
            entities=[ent(*UK, show=True), ent(*FR, show=True)])
    st.put("az-squadron", start=list(KAMIESCH), at=[36.6, 45.3], move="sail",
           via=[(34.0, 44.3), (35.4, 44.7), (36.45, 44.95), (36.54, 45.15)])  # round Cape Takil into the Kerch Strait
    conj(st)
    st.state("kerch", active=True)
    st.state("taganrog", active=True)
    st.state("r-azov", active=True, line=sea_chain([(36.6, 45.3), (37.3, 46.2), (38.4, 47.0), TAGANROG]))

    st.step("sevastopol-falls", "The fall of Sevastopol", "June-September 1855", """
        The first general assault, on 18 June, failed with heavy losses; Raglan died on 28 June and Nakhimov fell on 30 June. In August the Russians struck at the Allied flank on the Chernaya and were beaten by French, Sardinian and Ottoman troops. After a sixth bombardment the French took the Malakoff on 8 September, while the British assault on the Redan remains disputed. The Russians blew up their magazines and withdrew north, and the city fell on 9 September, after a siege the main account counts at 337 days.""",
            date=when(1855, 6, end=(1855, 9)), camera={"center": [33.65, 44.58], "zoom": 10.2},
            entities=[ent("Battle of the Chernaya", "Q2342758", role="Russian defeat", show=True),
                      ent("Siege of Sevastopol", "Q815216", role="Allied capture", show=True),
                      ent(*SA, role="sent troops", show=True)])
    st.put("ru-crimea", at=[33.68, 44.565], move="attack")
    st.put("al-army", at=[33.58, 44.57])
    st.state("chernaya-site", active=True)
    st.state("sevastopol", state="captured", by="al")

    st.step("sveaborg-kinburn", "Sveaborg and Kinburn", "August-October 1855", """
        In August 1855 the Allied Baltic fleet bombarded Sveaborg for two days with more than 1,000 guns, firing over 20,000 shells, but did not defeat the Russian batteries. A great flotilla of more than 350 gunboats and mortar vessels, the Great Armament, was built for 1856 but never struck. In the Black Sea, the Allies attacked Kinburn in the Dnieper estuary on 17 October, in the first use of ironclad ships in naval warfare.""",
            date=when(1855, 8, end=(1855, 10)), camera={"center": [27.0, 53.0], "zoom": 3.6},
            entities=[ent(*UK, show=True), ent(*FR, show=True)])
    st.put("bal-fleet", at=list(SVEABORG), move="sail",
           via=[(21.5, 59.8), (23.0, 59.68), (24.4, 59.87), (24.95, 60.08)])  # south of Hanko and Porkkala
    conj(st)
    st.put("al-fleet", start=[33.45, 45.05], at=[31.7, 46.45], move="sail", via=[(32.6, 45.4), (32.0, 45.6)])
    conj(st)
    st.state("kinburn", active=True)
    st.state("sveaborg", active=True)

    st.step("kars", "Kars and the Georgian coast", "September-December 1855", """
        In the Caucasus the Russians under Muravyov had been blockading Kars since the early summer, expecting to starve it. News of Sevastopol's fall led him to try a direct assault on 29 September, which failed with some 8,000 Russian losses, and the blockade resumed. Omar Pasha meanwhile landed at Batum and Sukhum Kale in September, crossed the Ingur on 7 November and then stalled in rain and mud. Kars surrendered on 28 November, and Omar fell back to the Ingur.""",
            date=when(1855, 9, end=(1855, 12)), camera={"center": [42.0, 41.9], "zoom": 6.4},
            entities=[ent(*RU, role="took Kars", show=True), ent(*OT, show=True),
                      ent("Nikolay Muravyov-Karsky", "Q715262", role="Russian commander")])
    st.put("ru-cauc", at=[42.98, 40.57], move="advance", via=[(43.45, 40.70)])
    conj(st)
    st.state("kars-city", state="captured", by="ru")
    st.put("omar-geo", start=list(SUKHUM), at=list(INGUR), move="march")
    conj(st)
    st.state("batum", active=True)

    st.step("peace", "The Treaty of Paris", "February-March 1856", """
        Diplomatically isolated and facing the prospect of invasion from the west, Russia sought peace, and France and Austria also wanted the war to end. Talks in Paris from February 1856 went surprisingly easily, since France had no special interests in the Black Sea and did not back harsh British and Austrian terms. The Treaty of Paris, signed on 30 March, returned Kars to the Ottomans and Sevastopol and the other Allied conquests to Russia. Russia gave up Southern Bessarabia and the Danube mouths, and both Tsar and Sultan agreed to keep no naval arsenal on the Black Sea. The Principalities passed nominally to the Ottomans but in practice became independent.""",
            date=when(1856, 2, end=(1856, 3)), camera={"center": [28.0, 44.5], "zoom": 4.4},
            entities=[ent("Treaty of Paris (1856)", "Q319260", role="ended the war", show=True),
                      ent(*RU, show=True), ent(*OT, show=True)])
    st.state("bessarabia", active=True)
    st.state("kars-city", state="held")

    features = [
        city("bucharest", BUCHAREST, "Bucharest", name="Bucharest"),
        city("calafat", CALAFAT, "Calafat", name="Calafat"),
        city("oltenita", OLTENITA, "Oltenita", name="Oltenita"),
        city("giurgiu", GIURGIU, "Giurgiu", name="Giurgiu"),
        city("varna-city", VARNA, "Varna", name="Varna", kind="port"),
        city("odessa", ODESSA, "Odessa", name="Odessa", kind="port"),
        city("yevpatoria", YEVPATORIA, "Yevpatoria", name="Yevpatoria", kind="port"),
        city("sevastopol", SEVASTOPOL, "Sevastopol", name="Sevastopol", qid="Q7525", kind="port"),
        city("kerch", KERCH, "Kerch", name="Kerch", kind="port"),
        city("taganrog", TAGANROG, "Taganrog", name="Taganrog", kind="port"),
        city("kinburn", KINBURN, "Kinburn", name="Kinburn", kind="port"),
        city("sveaborg", SVEABORG, "Sveaborg", name="Sveaborg", kind="port"),
        city("kronstadt", KRONSTADT, "Kronstadt", name="Kronstadt", kind="port"),
        city("kars-city", KARS, "Kars", name="Kars"),
        city("batum", BATUM, "Batum", name="Batumi", kind="port"),
        site("sinop-site", SINOP, "Battle of Sinop, 1853", "Battle of Sinop", "Q427958"),
        site("silistra-site", SILISTRA, "Siege of Silistra, 1854", "Siege of Silistra", "Q815207"),
        site("bomarsund-site", BOMARSUND, "Bomarsund, 1854", "Battle of Bomarsund", "Q2091915"),
        site("alma-site", ALMA, "Battle of the Alma, 1854", "Battle of Alma", "Q913604"),
        site("balaclava-site", BALACLAVA, "Battle of Balaclava, 1854", "Battle of Balaclava", "Q464512"),
        site("inkerman-site", INKERMAN, "Battle of Inkerman, 1854", "Battle of Inkerman", "Q770536"),
        site("chernaya-site", CHERNAYA, "Battle of the Chernaya, 1855", "Battle of the Chernaya", "Q2342758"),
        site("eupatoria-site", (33.38, 45.19), "Battle of Eupatoria, 1855", "Battle of Eupatoria", None),
        march("r-sinop", "Russian squadron to Sinop", sea_chain(L_SINOP), route_kind="voyage"),
        march("r-crimea", "Allied crossing to the Crimea", sea_chain(L_CRIMEA), route_kind="voyage"),
        march("r-alma", "March from the landing to the Alma", chain(L_ALMA), route_kind="campaign"),
        march("r-flank", "Flank march to Balaclava", chain(L_FLANK), route_kind="campaign"),
        march("r-azov", "Allied squadron in the Sea of Azov", sea_chain([(36.6, 45.3), (37.3, 46.2), (38.4, 47.0), TAGANROG]), route_kind="voyage"),
        region("principalities-area", "extent", "Russian-occupied Principalities, 1853-54",
               PRINCIPALITIES, side="ru"),
        region("siege-lines", "front", "Allied siege lines before Sevastopol",
               SIEGE, side="al"),
        region("bessarabia", "affected", "Southern Bessarabia, ceded by Russia",
               hull((28.29, 45.46), (28.84, 45.35), (28.61, 45.68), (28.2, 45.9), km=15), side="ot"),
    ]
    return st.doc(
        schema=3, slug="crimean-war", kind="war",
        entity={"name": "Crimean War", "wikidata": "Q254106"},
        title="The Crimean War, 1853-1856", date_label="1853-1856", year=1853,
        period={"start": {"year": 1853, "month": 7}, "end": {"year": 1856, "month": 3}},
        camera={"center": [32.0, 46.0], "zoom": 4.4},
        intro="""The Crimean War grew from the long decline of the Ottoman Empire and the Tsar's demand to protect the Sultan's Orthodox subjects. Russia occupied the Danubian Principalities in 1853, the Ottomans declared war, and Russian destruction of an Ottoman squadron at Sinop drew Britain and France in on the Ottoman side, joined later by Sardinia. After the Russian advance on the Danube was halted at Silistra and Russia left the Principalities, the Allies landed in the Crimea in September 1854 and besieged Sevastopol for eleven months, while smaller fronts flared in the Caucasus, the Baltic and the Sea of Azov. Disease killed far more soldiers than battle. The war ended with the Treaty of Paris in March 1856.""",
        outcome="""Allied victory. The Treaty of Paris of 30 March 1856 demilitarised the Black Sea, returned Kars to the Ottomans and took Southern Bessarabia and the Danube mouths from Russia.""",
        uncertainty="""All routes (Allied sea crossings, the march to the Alma, the flank march, Azov and Baltic voyages, Omar Pasha's march) are reconstructed from named places, not traced by the sources. The Principalities, siege-line and Southern Bessarabia areas are approximate hulls around named towns. Unit positions are schematic. Casualty figures vary widely by source; the few given here (the Alma, Kars) are those of the cited articles, and the Alma figures differ between them. Whether the British took the Redan is disputed between British and Russian historians. The Silistra siege is dated from 5 April, 14 April or 11 May in different articles, and its end to 23 or 25 June; the Siege of Sevastopol is counted from 25 September or 17 October 1854. The Chernaya battle pin is placed at Traktir Bridge by the siege lines, not at Wikidata's point well up the valley; the landing beach and the siege-line hull are likewise placed from descriptions.""",
        legend=[{"swatch": "#b91c1c", "label": "Russian Empire", "style": "fill"},
                {"swatch": "#15803d", "label": "Ottoman Empire", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Allies (Britain, France, Sardinia)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Route (reconstructed)", "style": "line"}],
        sources=[{"title": "Crimean War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Crimean_War", "kind": "web"},
                 {"title": "Battle of the Alma - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Alma", "kind": "web"},
                 {"title": "Battle of the Chernaya - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Chernaya", "kind": "web"}],
        sides=[{"id": "ru", "name": "Russian Empire", "color": "#b91c1c", "polity": {"name": RU[0], "wikidata": RU[1]}},
               {"id": "ot", "name": "Ottoman Empire", "color": "#15803d", "polity": {"name": OT[0], "wikidata": OT[1]}},
               {"id": "al", "name": "Allies", "color": "#1d4ed8", "polity": {"name": UK[0], "wikidata": UK[1]}}],
        units=[{"id": "ru-danube", "side": "ru", "kind": "army", "label": "Russian army on the Danube"},
               {"id": "ot-danube", "side": "ot", "kind": "army", "label": "Ottoman Danube army"},
               {"id": "ot-kars", "side": "ot", "kind": "army", "label": "Ottoman army at Kars"},
               {"id": "ru-cauc", "side": "ru", "kind": "army", "label": "Russian Caucasus army"},
               {"id": "omar-geo", "side": "ot", "kind": "army", "label": "Ottoman force in Abkhazia"},
               {"id": "ru-fleet", "side": "ru", "kind": "fleet", "label": "Nakhimov's squadron"},
               {"id": "ot-fleet", "side": "ot", "kind": "fleet", "label": "Ottoman squadron"},
               {"id": "al-fleet", "side": "al", "kind": "fleet", "label": "Anglo-French fleet"},
               {"id": "al-army", "side": "al", "kind": "army", "label": "Allied army"},
               {"id": "ru-crimea", "side": "ru", "kind": "army", "label": "Russian Crimean army"},
               {"id": "bal-fleet", "side": "al", "kind": "fleet", "label": "Baltic fleet"},
               {"id": "az-squadron", "side": "al", "kind": "fleet", "label": "Azov squadron"}],
        features=features,
    )
