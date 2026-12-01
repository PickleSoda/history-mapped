"""Boxer Rebellion, 1899-1901 — map story builder (schema 3, war).

Sources: Wikipedia "Boxer Rebellion", read through `brief` and `research`.
Anchors: cities and the Dagu Forts from their P625 (brief) or from `places`; the Legation Quarter
is placed by hand south of the Forbidden City.
Reconstructed: every march and rail line (Boxer spread, the guards' train, Seymour's advance and retreat, the relief march,
the court's flight), the Xigu arsenal point, and every shaded area.

SUPPORT:
origins: Boxer Rebellion > Origin of the Boxers; Boxer Rebellion > lead
spread-north: Boxer Rebellion > Intensifying crisis
guards-to-beijing: Boxer Rebellion > Intensifying crisis
seymour-sets-out: Boxer Rebellion > Seymour Expedition; Dong Fuxiang > Military career
dagu-forts: Boxer Rebellion > Siege of the Beijing legations; Boxer Rebellion > Gaselee Expedition
seymour-retreat: Boxer Rebellion > Seymour Expedition
court-declares-war: Boxer Rebellion > Siege of the Beijing legations; Boxer Rebellion > Intensifying crisis; Boxer Rebellion > Allied occupation and atrocities (Enhai); Clemens von Ketteler > Boxer rebellion and death
siege: Boxer Rebellion > Siege of the Beijing legations
manchuria: Boxer Rebellion > Russian invasion of Manchuria; Boxer Rebellion > Allied occupation and atrocities; Paul von Rennenkampf > Boxer Rebellion
taiyuan: Boxer Rebellion > Massacre of missionaries and Chinese Christians; Yuxian (Qing dynasty) > Boxer Uprising (Thompson)
tianjin: Boxer Rebellion > Gaselee Expedition; Alfred Gaselee > Boxer Uprising; Eight-Nation Alliance > Japan
relief-march: Boxer Rebellion > Gaselee Expedition
relief-beijing: Boxer Rebellion > Gaselee Expedition
court-flight: Boxer Rebellion > Qing court flight to Xi'an; Boxer Rebellion > Indemnity; Yuxian (Qing dynasty) > Boxer Uprising (Taiyuan stay)
occupation: Boxer Rebellion > Allied occupation and atrocities
protocol: Boxer Rebellion > Indemnity; Boxer Rebellion > Long-term consequences; Yikuang > Service under the Guangxu Emperor
uncertainty: also Eight-Nation Alliance > lead, Japan (strength); Clemens von Ketteler; Paul von Rennenkampf; Yuxian (Qing dynasty)
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) ──
GUAN = (115.445, 36.483)         # Guan County, places
JINAN = (117.114, 36.652)        # places
ZHUOZHOU = (115.969, 39.483)     # places
TAKU = (117.705, 38.977)         # Taku (Dagu) Forts P625
TIANJIN = (117.206, 39.147)      # P625
YANGCUN = (117.07, 39.383)       # places
LANGFANG = (116.693, 39.530)     # places
BEIHE_PT = (116.90, 39.50)       # conjectural point on the Beihe, Seymour's turn
XIGU = (117.20, 39.17)           # conjectural, Xigu arsenal near Tianjin
BEICANG = (117.12, 39.28)        # conjectural, Beicang
MATOU = (116.95, 39.62)          # conjectural waypoint on the road to Tongzhou
TONGZHOU = (116.652, 39.907)     # places
BEIJING = (116.391, 39.906)      # places
FORBIDDEN = (116.391, 39.916)    # Forbidden City P625
LEGATIONS = (116.405, 39.902)    # Legation Quarter, hand-placed south-east of the palace (conjectural)
TAIYUAN = (112.544, 37.870)      # places
XIAN = (108.942, 34.261)         # places
BLAG = (127.534, 50.260)         # places
HARBIN = (126.628, 45.759)       # places
SHENYANG = (123.428, 41.803)     # places
PORT_ARTHUR = (121.257, 38.851)  # Lüshunkou, places
SHANGHAI = (121.470, 31.231)
WUHAN = (114.292, 30.579)
NANJING = (118.779, 32.044)
BOHAI_FLEET = (118.00, 38.80)    # off the Taku coast, conjectural

SEG_SPREAD = [GUAN, (115.3, 37.7), (115.6, 38.6), ZHUOZHOU]
SEG_TRAIN = [TAKU, TIANJIN, YANGCUN, LANGFANG, BEIJING]
SEG_SEY1 = [TAKU, TIANJIN, YANGCUN, LANGFANG]
SEG_SEY2 = [LANGFANG, BEIHE_PT]
SEG_SEY3 = [BEIHE_PT, XIGU, TIANJIN]
SEG_REL = [TIANJIN, BEICANG, YANGCUN, MATOU, TONGZHOU, BEIJING]
SEG_FLIGHT1 = [BEIJING, (114.0, 39.3), TAIYUAN]
SEG_FLIGHT2 = [TAIYUAN, (110.9, 35.5), XIAN]

QING = ("Qing dynasty", "Q8733")
BOXERS = ("Boxers", "Q1335146")
ALLIANCE = ("Eight-Nation Alliance", "Q320404")
BRIT = ("British Empire", "Q8680")
RUS = ("Russian Empire", "Q34266")
JAP = ("Empire of Japan", "Q188712")
GER = ("German Empire", "Q43287")
FRA = ("French Third Republic", "Q70802")
USA = ("United States", "Q30")
ITA = ("Kingdom of Italy", "Q172579")
AUH = ("Austria-Hungary", "Q28513")


def build() -> dict:
    st = Story()

    st.step("origins", "Boxers in Shandong", "September – December 1899",
            """The Righteous and Harmonious Fists arose in inland Shandong, a province long troubled by sects and martial societies. Villagers feared foreign spheres of influence after the First Sino-Japanese War and resented missionaries who shielded their converts in court; floods and drought in 1898 deepened the anger. In 1895 the prefect Yuxian had worked with the Big Swords Society against bandits, and the Boxers came to see missionaries as the chief enemy and Chinese converts as a lesser one. Leaders such as Zhu Hongdeng took up the slogan to revive the Qing and destroy the foreigners. In December 1899 the court replaced Yuxian as Shandong governor with Yuan Shikai, who tried to suppress the movement.""",
            date=when(1899, 9, end=(1899, 12)), camera={"center": [117.0, 37.0], "zoom": 5.6},
            entities=[ent("Shandong", "Q43407", role="where the Boxers arose"),
                      ent(*BOXERS, role="the movement", show=False),
                      ent("Yuxian", "Q842272", role="prefect, then governor of Shandong"),
                      ent("Yuan Shikai", "Q210329", role="governor of Shandong from December 1899"),
                      ent(*QING, role="ruling dynasty", show=True)])
    st.state("boxer-area", active=True)
    st.state("jinan", active=True)
    st.put("boxers", at=list(GUAN))

    st.step("spread-north", "Spread across the North China Plain", "January – May 1900",
            """In January 1900 the conservatives at court prevailed and Empress Dowager Cixi issued edicts in the Boxers' defence, although few provincial officials followed her lead. In the spring the movement spread rapidly north from Shandong into the countryside near Beijing. Boxers burned churches, killed Chinese Christians and cowed officials who stood in their way. In April foreign warships took up stations in Bohai Bay as a show of force. Yuxian, moved to Shanxi, continued to back the Boxers.""",
            date=when(1900, 1, end=(1900, 5)), camera={"center": [116.5, 38.4], "zoom": 5.2},
            entities=[ent("Empress Dowager Cixi", "Q47842", role="turned to support the Boxers"),
                      ent(*QING, role="court in Beijing", show=True),
                      ent(*BOXERS, role="spreading north")])
    st.state("boxer-area", area=hull(GUAN, JINAN, TIANJIN, ZHUOZHOU, km=35))
    st.state("tianjin", active=True)
    st.state("beijing", active=True)
    st.put("boxers", at=list(ZHUOZHOU), move="migrate", via=SEG_SPREAD[1:-1])
    conj(st)
    st.put("fleet", at=list(BOHAI_FLEET))

    st.step("guards-to-beijing", "Guards sent to the legations", "30 May – 5 June 1900",
            """On 30 May the diplomats, led by the British minister Claude MacDonald, asked for troops to guard the legations. The Chinese government reluctantly agreed, and next day a multinational force of 435 naval troops from eight countries landed from the warships and went by train from the Taku Forts to Beijing, setting up perimeters around their missions. On 5 June Boxers in the countryside cut the railway to Tianjin, and Beijing was isolated.""",
            date=when(1900, 5, end=(1900, 6)), camera={"center": [117.0, 39.4], "zoom": 6.3},
            entities=[ent("Claude Maxwell MacDonald", "Q1096957", role="British minister"),
                      ent(*ALLIANCE, role="powers sending troops"),
                      ent(*QING, role="host government", show=True)])
    st.state("taku", active=True)
    st.state("rail", active=True, line=chain(SEG_TRAIN))
    st.put("guards", start=list(TAKU), at=list(BEIJING), move="march", via=SEG_TRAIN[1:-1])
    conj(st)

    st.step("seymour-sets-out", "Seymour's relief column", "10 – 18 June 1900",
            """On 10 June a second force of 2,000 sailors and marines under Vice Admiral Edward Seymour, the British the largest contingent, went by train from Taku to Tianjin, about 120 km from Beijing, and on towards the capital. The line beyond Tianjin had been cut. General Nie Shicheng, bewildered by conflicting orders, let the trains pass. At Langfang the rails were torn up in front and behind, and the column was attacked from all sides by irregulars and imperial troops. Some 5,000 of Dong Fuxiang's Gansu Braves and an unknown number of Boxers won a costly victory over the column there on 18 June.""",
            date=when(1900, 6, end=(1900, 6)), camera={"center": [117.0, 39.3], "zoom": 6.4},
            entities=[ent("Nie Shicheng", "Q2578502", role="Qing general at Tianjin"),
                      ent("Dong Fuxiang", "Q5295726", role="commander of the Gansu Braves"),
                      ent(*BRIT, role="largest contingent", show=True),
                      ent(*QING, role="imperial troops", show=True)])
    st.state("rail", line=chain(SEG_TRAIN))
    st.state("langfang", active=True, state="contested")
    st.put("seymour", start=list(TAKU), at=list(LANGFANG), move="march", via=SEG_SEY1[1:-1])
    conj(st)
    st.put("boxers", at=list(BEIJING), move="march", via=[(116.2, 39.6)])
    conj(st)

    st.step("dagu-forts", "The Dagu Forts fall", "17 June 1900",
            """On 17 June allied forces under the Russian admiral Yevgeni Alekseyev took the Dagu Forts, which command the approaches to Tianjin, and began landing larger numbers of troops there. The same day, the Chinese court received an ultimatum; the empress dowager is recorded as answering that the nation faced extinction and that it would be better to fight. On 19 June news of the forts' fall reached her, and an order followed for the foreigners in Beijing to leave within 24 hours. The Qing had laid electric mines in the Beihe River on 15 June to stop allied ships.""",
            date=when(1900, 6, end=(1900, 6)), camera={"center": [117.6, 39.0], "zoom": 7.2},
            entities=[ent("Dagu Forts", "Q548289", role="seized by the allies"),
                      ent("Yevgeni Alekseyev", "Q701150", role="Russian admiral"),
                      ent(*RUS, role="commander of the assault", show=True),
                      ent(*QING, role="holders of the forts", show=True)])
    st.state("taku", state="captured", by="allies")
    st.put("fleet", at=[117.92, 38.93], move="sail")
    conj(st)

    st.step("seymour-retreat", "Seymour turns back", "19 – 26 June 1900",
            """Learning of the attacks on the Legation Quarter, Seymour pressed on along the Beihe River towards Tongzhou, 25 km from Beijing, but stiffening resistance halted him on 19 June and he retreated south along the river with over 200 wounded and little food or ammunition. His men found a hidden Qing arsenal, the Xigu arsenal, dug in and held on. A Chinese servant slipped through the lines to Tianjin, and a relief column of 1,800 men reached the column on 25 June. The arsenal was destroyed and all marched back to Tianjin unopposed next day. Seymour lost 62 killed and 228 wounded.""",
            date=when(1900, 6, end=(1900, 6)), camera={"center": [117.0, 39.35], "zoom": 7.0},
            entities=[ent(*BRIT, role="Seymour's largest contingent", show=True),
                      ent(*RUS, role="900 troops in the relief column")])
    st.state("xigu", active=True, state="destroyed")
    st.put("seymour", at=list(TIANJIN), move="march", via=[BEIHE_PT, XIGU])
    conj(st)

    st.step("court-declares-war", "The court declares war", "20 – 21 June 1900",
            """On 12 June the German minister Clemens von Ketteler assaulted a suspected Boxer, and thousands of Boxers burst into Beijing's walled city and burned churches. On 20 June Ketteler set out against advice to carry his complaints to the Qing authorities and was killed in the street by the Manchu captain Enhai. On 21 June an imperial decree declared hostilities and ordered the regular army to join the Boxers. Governors in the south, among them Li Hongzhang, Zhang Zhidong, Liu Kunyi and Yuan Shikai, refused to treat it as lawful and formed the Mutual Protection of Southeast China, keeping most Chinese forces out of the war.""",
            date=when(1900, 6, end=(1900, 6)), camera={"center": [116.5, 34.5], "zoom": 4.2},
            entities=[ent("Clemens von Ketteler", "Q215788", role="German minister, killed"),
                      ent("Li Hongzhang", "Q378517", role="southern governor"),
                      ent("Zhang Zhidong", "Q197344", role="governor at Wuhan"),
                      ent("Liu Kunyi", "Q338088", role="governor at Nanjing"),
                      ent("Mutual Protection of Southeast China", "Q838098", role="neutral southern governors"),
                      ent(*QING, role="court at war", show=True)])
    st.state("wuhan", active=True)
    st.state("nanjing", active=True)
    st.state("shanghai", active=True)

    st.step("siege", "The siege of the legations", "20 June – 14 August 1900",
            """Chinese troops and Boxers besieged the Legation Quarter from 20 June to 14 August. Inside were 473 foreign civilians, 409 soldiers, marines and sailors of eight countries and about 3,000 Chinese Christians, under MacDonald; the defenders had three machine guns and one old cannon nicknamed the International Gun. The Beitang cathedral held out separately with 43 French and Italian soldiers and about 3,200 Chinese Catholics. The Chinese pressed forward by barricades and mines rather than a direct assault. On 30 June the Germans were driven off the Tartar Wall, and on 3 July 56 British, Russian and American marines and sailors under Captain Myers cleared a barricade on the wall. An armistice came on 17 July.""",
            date=when(1900, 6, end=(1900, 8)), camera={"center": [116.42, 39.91], "zoom": 10.5},
            entities=[ent("Claude Maxwell MacDonald", "Q1096957", role="commander of the defence"),
                      ent("Forbidden City", "Q80290", role="palace beside the quarter"),
                      ent(*BRIT, role="host of the refugees", show=True), ent(*USA, role="held the Tartar Wall"),
                      ent(*GER, role="held the Tartar Wall"), ent(*JAP, role="held the Fu"),
                      ent(*ITA, role="held the Fu"), ent(*FRA, role="defended the legations"),
                      ent(*AUH, role="defended the legations"), ent(*QING, role="besiegers", show=True)])
    st.state("legations", active=True, state="contested")
    st.put("defenders", at=list(LEGATIONS))
    st.put("besiegers", at=offset(LEGATIONS, east=700, north=500))
    st.put("boxers", at=offset(LEGATIONS, east=-900, north=700))
    st.hide("guards")
    st.hide("seymour")
    st.hide("fleet")

    st.step("manchuria", "Russia moves into Manchuria", "June – July 1900",
            """Local Chinese in Manchuria were angered by Russian advances and harassed Russian institutions such as the Chinese Eastern Railway, guarded by Pavel Mishchenko's troops. In June the Chinese bombarded Blagoveshchensk, on the Russian bank of the Amur. At the insistence of war minister Aleksey Kuropatkin, Russia used the Boxer activity as pretext to send some 200,000 troops into the region to crush the Boxers, and from late July, after the occupation of Aigun near Blagoveshchensk, Paul von Rennenkampf led a cavalry raid into Manchuria. On 27 July arson destroyed a railway bridge and a barracks, and Boxers attacked the railway and burned the Yantai mines. Russia went on to occupy Manchuria.""",
            date=when(1900, 6, end=(1900, 7)), camera={"center": [125.0, 45.0], "zoom": 4.4},
            entities=[ent("Aleksey Kuropatkin", "Q527156", role="Russian war minister"),
                      ent("Paul von Rennenkampf", "Q4012", role="led a cavalry raid"),
                      ent("Pavel Mishchenko", "Q2443464", role="guarded the railway"),
                      ent(*RUS, role="invader of Manchuria", show=True), ent(*QING, role="Manchuria's sovereign", show=True)])
    st.state("blag", active=True)
    st.state("harbin", active=True)
    st.state("mukden", active=True)
    st.state("port-arthur", active=True)
    st.state("russian-front", active=True)
    st.put("russians", start=list(BLAG), at=list(HARBIN), move="march", via=[(127.0, 48.0), (126.9, 46.9)])
    conj(st)

    st.step("taiyuan", "Shanxi and the Taiyuan reports", "9 July 1900",
            """After the declaration of war Yuxian, named governor of Shanxi in March, pursued a harsh anti-foreign and anti-Christian policy. On 9 July reports circulated that he had executed forty-four foreigners, women and children among them, from missionary families he had invited to the provincial capital Taiyuan on a promise of protection. The historian Roger R. Thompson has questioned the purported eyewitness account, but the Taiyuan massacre became a notorious symbol of Chinese anger. By summer's end more foreigners and as many as 2,000 Chinese Christians had been put to death in Shanxi. Across the north, Orthodox, Protestant and Catholic missionaries and converts were killed by Boxers and by government troops alike.""",
            date=when(1900, 7), camera={"center": [113.0, 38.0], "zoom": 6.0},
            entities=[ent("Yuxian", "Q842272", role="governor of Shanxi"),
                      ent(*QING, role="provincial authorities", show=True)])
    st.state("taiyuan", active=True)
    st.hide("russians")

    st.step("tianjin", "Tianjin taken", "14 July 1900",
            """The British general Alfred Gaselee acted as commanding officer of the Eight-Nation Alliance; he was nominally put in charge of the expedition because the powers refused to let the Japanese general Yamaguchi Motomi, the highest-ranking officer present, lead it. Japanese forces under Fukushima Yasumasa and Yamaguchi, over 20,840 men, were the largest contingent. The French under General Frey were largely conscripts from Indochina. The international force captured Tianjin on 14 July, at the cost of its heaviest casualties of the whole conflict, and made the city its base for the march on the capital. The Qing defenders included Nie Shicheng's modernised Tenacious Army.""",
            date=when(1900, 7), camera={"center": [116.9, 39.5], "zoom": 7.6},
            entities=[ent("Alfred Gaselee", "Q4722709", role="allied commander"),
                      ent("Fukushima Yasumasa", "Q481405", role="Japanese commander"),
                      ent("Yamaguchi Motomi", "Q11467415", role="Japanese commander"),
                      ent("Henri Frey", "Q18114987", role="French commander"),
                      ent("Tianjin", "Q11736", role="city taken by the allies"),
                      ent(*JAP, role="largest contingent", show=True),
                      ent(*QING, role="defenders", show=True)])
    st.state("tianjin", state="captured", by="allies")
    st.put("allies", at=list(TIANJIN))

    st.step("relief-march", "March from Tianjin", "4 – 14 August 1900",
            """From Tianjin about 20,000 allied troops marched towards Beijing, some 120 km away. Roughly 70,000 Qing imperial troops and between 50,000 and 100,000 Boxers were reported along the route on 4 August, yet the allies met only minor resistance, fighting at Beicang and Yangcun, where the Russian general Nikolai Linevich led the assault with American and British troops. The weather was a major obstacle: in humid heat of up to 42 °C, plagued by insects, soldiers became dehydrated, some died of the heat, and horses died. Atrocities were committed by both sides along the road.""",
            date=when(1900, 8, end=(1900, 8)), camera={"center": [117.0, 39.6], "zoom": 7.6},
            entities=[ent("Nikolai Linevich", "Q888207", role="Russian general at Yangcun"),
                      ent("Alfred Gaselee", "Q4722709", role="allied commander"),
                      ent("Adna Chaffee", "Q2541061", role="American commander"),
                      ent(*USA, role="China Relief Expedition", show=True),
                      ent(*RUS, role="assaulted at Yangcun"), ent(*QING, role="resisting", show=True)])
    st.state("route-relief", active=True, line=chain(SEG_REL[:4]))
    st.put("allies", at=list(MATOU), move="march", via=[BEICANG, YANGCUN])
    conj(st)

    st.step("relief-beijing", "Relief of the legations", "14 – 16 August 1900",
            """The allied force reached Beijing on 14 August, and the British won the race to the besieged Legation Quarter, arriving that afternoon and relieving it. American marines scaling the city wall became the campaign's iconic image. The Beitang cathedral was relieved on 16 August, first by Japanese soldiers and then officially by the French. The siege had lasted from 20 June. The Gansu Braves, the most ferocious of the besiegers, and Prince Duan's Tiger Spirit Division, which had joined them in attacking the foreigners, had failed to take the quarter.""",
            date=when(1900, 8, end=(1900, 8)), camera={"center": [116.5, 39.9], "zoom": 9.4},
            entities=[ent(*BRIT, role="first to reach the legations", show=True),
                      ent(*JAP, role="relieved the Beitang"), ent(*FRA, role="officially relieved the Beitang"),
                      ent(*USA, role="scaled the walls"), ent("Forbidden City", "Q80290", role="the court's palace")])
    st.state("route-relief", line=chain(SEG_REL))
    st.state("legations", state="held")
    st.put("allies", at=list(BEIJING), move="march", via=[TONGZHOU])
    conj(st)
    st.put("defenders", start=list(LEGATIONS), at=list(LEGATIONS))
    st.hide("besiegers")
    st.hide("boxers")
    st.state("beijing", state="captured", by="allies")
    st.state("boxer-area", active=False)

    st.step("court-flight", "The court flees to Xi'an", "August 1900",
            """As the foreign armies reached Beijing the Qing court left the capital, Cixi disguised as a Buddhist nun. The journey was hard for lack of preparation, and the empress dowager insisted it was a tour of inspection, not a retreat. After weeks of travel, including several weeks at Taiyuan, where Yuxian received the court, the party arrived in Xi'an, beyond protective mountain passes and in country guarded by the Gansu Braves. The foreigners had no orders to pursue her and stayed put. Some of Cixi's advisers urged continuing the war, but she judged the terms offered generous enough and accepted them once assured of her continued reign.""",
            date=when(1900, 8, end=(1900, 10)), camera={"center": [112.0, 36.8], "zoom": 5.0},
            entities=[ent("Empress Dowager Cixi", "Q47842", role="fled with the court"),
                      ent("Guangxu Emperor", "Q299710", role="emperor"),
                      ent("Yuxian", "Q842272", role="received the court at Taiyuan"),
                      ent(*QING, role="court in exile", show=True)])
    st.state("route-flight", active=True, line=chain(SEG_FLIGHT1, SEG_FLIGHT2))
    st.state("xian", active=True)
    st.put("court", start=list(BEIJING), at=list(XIAN), move="march", via=SEG_FLIGHT1[1:] + SEG_FLIGHT2[1:-1])
    conj(st)

    st.step("occupation", "Occupation and punitive expeditions", "September 1900 – 1901",
            """The Alliance occupied Beijing, Tianjin and Zhili province for more than a year under the German field marshal Alfred von Waldersee, who reached China only after the main fighting. Russia held Manchuria; the rest of China, protected by the southern governors' pact, was not occupied. From September 1900 to March 1901 the powers sent punitive expeditions into the countryside, with looting, burning and killing of civilians, and British and American observers criticised the Germans, Russians and Japanese most. Yuan Shikai's army, paid by Americans and British, killed tens of thousands in the anti-Boxer campaign in Zhili and Shandong.""",
            date=when(1900, 9, end=(1901, 8)), camera={"center": [118.0, 40.0], "zoom": 5.0},
            entities=[ent("Alfred von Waldersee", "Q60680", role="allied supreme commander"),
                      ent("Yuan Shikai", "Q210329", role="suppressed the Boxers"),
                      ent(*GER, role="punitive expeditions", show=True), ent(*RUS, role="held Manchuria", show=True),
                      ent(*QING, role="occupied", show=True)])
    st.state("occupied-zone", active=True, state="captured", by="allies")
    st.state("russian-front", state="captured", by="russia")
    st.put("allies", at=list(BEIJING))
    st.hide("court")
    st.hide("defenders")
    st.put("russians", start=list(HARBIN), at=list(SHENYANG), move="march", via=[(125.5, 43.9)])
    conj(st)

    st.step("protocol", "The Boxer Protocol", "7 September 1901",
            """On 7 September 1901 the Qing court accepted the Boxer Protocol with the Eight-Nation Alliance. It ordered ten high-ranking officials executed, along with others found guilty of killing foreigners, and set an indemnity of 450,000,000 taels of silver, payable by 1940, or 982,238,150 taels with 4 per cent interest. Yuxian was executed, but the court refused to execute Dong Fuxiang, who was cashiered. China paid 668,661,220 taels between 1901 and 1939, and the debt was lifted during the Second World War. Part of the American share funded Chinese students in the United States and the institute that became Tsinghua University.""",
            date=when(1901, 9), camera={"center": [116.5, 36.5], "zoom": 4.4},
            entities=[ent("Boxer Protocol", "Q672556", role="peace treaty"),
                      ent("Yikuang, Prince Qing", "Q1204208", role="signed for the Qing"),
                      ent("Dong Fuxiang", "Q5295726", role="spared execution"),
                      ent("Empress Dowager Cixi", "Q47842", role="accepted the terms"),
                      ent(*ALLIANCE, role="signatory"), ent(*QING, role="paid the indemnity", show=True)])
    st.state("occupied-zone", state="held")
    st.hide("allies")
    st.hide("russians")

    features = [
        city("jinan", JINAN, "Jinan", name="Jinan", kind="city"),
        city("tianjin", TIANJIN, "Tianjin", name="Tianjin", qid="Q11736", kind="port"),
        city("beijing", BEIJING, "Beijing", name="Beijing", kind="city"),
        city("taiyuan", TAIYUAN, "Taiyuan", name="Taiyuan", kind="city"),
        city("xian", XIAN, "Xi'an", name="Xi'an", kind="city"),
        city("wuhan", WUHAN, "Wuhan", name="Wuhan", kind="city"),
        city("nanjing", NANJING, "Nanjing", name="Nanjing", kind="city"),
        city("shanghai", SHANGHAI, "Shanghai", name="Shanghai", kind="port"),
        city("blag", BLAG, "Blagoveshchensk", name="Blagoveshchensk", kind="city"),
        city("harbin", HARBIN, "Harbin", name="Harbin", kind="city"),
        city("mukden", SHENYANG, "Mukden", name="Shenyang", kind="city"),
        city("port-arthur", PORT_ARTHUR, "Port Arthur", name="Lüshunkou", kind="port"),
        site("taku", TAKU, "Dagu Forts", "Dagu Forts", "Q548289"),
        site("langfang", LANGFANG, "Fighting at Langfang, 18 June", "Langfang", None),
        site("xigu", XIGU, "Xigu arsenal (placed approximately)", "Xigu arsenal", None, conjectural=True),
        site("legations", LEGATIONS, "Legation Quarter", "Legation Quarter, Beijing", None, conjectural=True),
        march("rail", "Tianjin–Beijing railway, 1900", chain(SEG_TRAIN), route_kind="campaign"),
        march("route-relief", "Gaselee's march, August 1900", chain(SEG_REL), route_kind="campaign"),
        march("route-flight", "The court's flight, 1900", chain(SEG_FLIGHT1, SEG_FLIGHT2), route_kind="campaign"),
        region("boxer-area", "spread", "Boxer-active countryside", hull(GUAN, JINAN, (116.3, 35.8), km=35), side="boxers", conjectural=True),
        region("occupied-zone", "extent", "Allied-occupied zone around Beijing and Tianjin", hull(BEIJING, TIANJIN, ZHUOZHOU, km=30), side="allies", conjectural=True),
        region("russian-front", "front", "Russian operations in Manchuria", hull(BLAG, HARBIN, SHENYANG, PORT_ARTHUR, km=35), side="russia", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="boxer-rebellion", kind="war",
        entity={"name": "Boxer Rebellion", "wikidata": "Q150229"},
        title="Boxer Rebellion, 1899–1901", date_label="1899–1901", year=1899,
        period={"start": {"year": 1899, "month": 9}, "end": {"year": 1901, "month": 9}},
        camera={"center": [117.0, 38.5], "zoom": 5.0},
        intro="""The Boxer Rising began among villagers of inland Shandong who feared foreign influence and resented missionaries and their converts. From 1899 the Society of Righteous and Harmonious Fists spread across Shandong and the North China Plain, burning churches and killing Chinese Christians, and in June 1900 converged on Beijing under the slogan of supporting the Qing and destroying the foreigners. The court first hesitated, then declared war on 21 June. Foreign diplomats and refugees held out in the Legation Quarter until an Eight-Nation Alliance force marched from Tianjin and relieved them in August. The court fled to Xi'an, the powers occupied the north, Russia took Manchuria, and in 1901 the Boxer Protocol imposed a vast indemnity.""",
        outcome="The Eight-Nation Alliance relieved the legations on 14 August 1900; the Boxer Protocol of 7 September 1901 imposed an indemnity of 450,000,000 taels and executions.",
        uncertainty="""The Boxers' spread, the rail and march lines, the court's road via Taiyuan, Seymour's turn on the Beihe, the Xigu arsenal, the Russian moves and the shaded areas are reconstructed, and the Legation Quarter's position is approximate. The besiegers' numbers are unknown, and those of Qing troops and Boxers on the road to Beijing approximate. Seymour's losses are given as 62 killed and 228 wounded, and as more than 300 casualties. The Alliance is given as eventually 55,000 strong, or about 45,000. About 20,000 marched on Beijing; the expeditionary force when the siege was lifted is also given as about 33,000, of whom 13,000 were Japanese, though the Japanese, over 20,840, are also called the majority. Ketteler is said to have been bound for the palace and killed by a Hushenying (Tiger Spirit Division) captain, or bound for the Zongli Yamen and shot by one of a party resembling imperial lancers or Hushenying bannermen. Accounts differ too on whether his 12 June assault on a suspected Boxer prompted the Boxers' entry into the walled city or followed it. Russia's 200,000 troops in Manchuria are said to have been led by Paul von Rennenkampf, whose own campaign was a cavalry raid by a small detachment. The historian Roger R. Thompson questions the eyewitness account of the Taiyuan massacre and finds the evidence points to a mob rather than Yuxian's orders. Death tolls for Christians are estimates, and each side blamed the other for the fire that destroyed the Hanlin Academy's books.""",
        legend=[{"swatch": "#b91c1c", "label": "Boxers and Qing forces", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Eight-Nation Alliance", "style": "fill"},
                {"swatch": "#475569", "label": "Russia in Manchuria", "style": "fill"},
                {"swatch": "#f59e0b", "label": "Marches and rail (reconstructed)", "style": "line"}],
        sources=[{"title": "Boxer Rebellion — Wikipedia", "url": "https://en.wikipedia.org/wiki/Boxer_Rebellion", "kind": "web"}],
        sides=[{"id": "allies", "name": "Eight-Nation Alliance", "color": "#1d4ed8"},
               {"id": "qing", "name": "Qing court and army", "color": "#b91c1c", "polity": {"name": QING[0], "wikidata": QING[1]}},
               {"id": "boxers", "name": "Boxers", "color": "#f59e0b", "polity": {"name": BOXERS[0], "wikidata": BOXERS[1]}},
               {"id": "russia", "name": "Russian Empire", "color": "#475569", "polity": {"name": RUS[0], "wikidata": RUS[1]}}],
        units=[{"id": "boxers", "side": "boxers", "kind": "group", "label": "Boxers"},
               {"id": "fleet", "side": "allies", "kind": "fleet", "label": "Allied warships, Bohai Bay"},
               {"id": "guards", "side": "allies", "kind": "army", "label": "Legation guard, 435 men"},
               {"id": "seymour", "side": "allies", "kind": "army", "label": "Seymour's column, 2,000"},
               {"id": "defenders", "side": "allies", "kind": "army", "label": "Legation defenders"},
               {"id": "besiegers", "side": "qing", "kind": "army", "label": "Qing troops besieging"},
               {"id": "russians", "side": "russia", "kind": "army", "label": "Russian army in Manchuria"},
               {"id": "allies", "side": "allies", "kind": "army", "label": "Gaselee's force"},
               {"id": "court", "side": "qing", "kind": "expedition", "label": "The Qing court"}],
        features=features,
    )
