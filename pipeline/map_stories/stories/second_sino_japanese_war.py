"""Second Sino-Japanese War, 1937-1945 -- map story builder (schema 3, war).

Sources: the Wikipedia articles Second Sino-Japanese War, Battle of Shanghai, Battle of Taierzhuang, Battle of Xuzhou,
Battle of Wuhan, Canton Operation, Battle of Changsha (1939), Operation Ichi-Go, Battle of Guilin-Liuzhou, Battle of
Taiyuan, Battle of Hengyang, read through `brief` and `research`.
Anchors: cities and battle sites at their Wikidata P625 (Marco Polo Bridge, Taierzhuang, Yenangyaung, Myitkyina from
`places`). Reconstructed: every advance and retreat arrow, the Japanese-held and front areas, the Yangtze and Burma
waypoints, the Daya Bay approach to Guangzhou, the Shaan-Gan-Ning base area outline.

SUPPORT:
marco-polo: Second Sino-Japanese War > Marco Polo Bridge incident
beiping-tianjin: Second Sino-Japanese War > Beiping-Tianjin campaign
shanghai: Second Sino-Japanese War > Battle of Shanghai; Battle of Shanghai > lead
north-china: Second Sino-Japanese War > Battle of Shanghai; 1938: Strategic retreat; Formation and collapse of the United Front; Battle of Taiyuan > lead
nanjing: Second Sino-Japanese War > Fall of Nanjing and massacre
xuzhou: Second Sino-Japanese War > Xuzhou and Wuhan; Battle of Taierzhuang > lead; Battle of Xuzhou > lead
wuhan: Second Sino-Japanese War > Xuzhou and Wuhan; Battle of Wuhan > lead
canton: Canton Operation > lead, Background, Japanese blockade; Second Sino-Japanese War > 1938: Strategic retreat
changsha: Second Sino-Japanese War > Chinese counter-offensives; Battle of Changsha (1939) > lead
divided-front: Second Sino-Japanese War > Chinese counter-offensives; Formation and collapse of the United Front
three-alls: Second Sino-Japanese War > Three Alls Policy; Embargoes; Aerial bombardment
burma: Second Sino-Japanese War > Burma campaign; Tensions with Allied commanders
ichigo-hunan: Second Sino-Japanese War > Operation Ichi-Go; Operation Ichi-Go > lead; Battle of Hengyang > lead
ichigo-guangxi: Second Sino-Japanese War > Operation Ichi-Go; Battle of Guilin-Liuzhou > lead
manchuria: Second Sino-Japanese War > Japanese surrender; Final Chinese offensives; lead; Soviet invasion of Manchuria > Summary, Campaign, Transbaikal Front, 1st Far Eastern Front
surrender: Second Sino-Japanese War > Japanese surrender; Aftermath
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# -- places (lon, lat): Wikidata P625 unless noted --
MARCO = (116.213, 39.849)       # Marco Polo Bridge incident P625
BEIJING = (116.408, 39.904)
TIANJIN = (117.206, 39.147)
TAIYUAN = (112.542, 37.873)
JINAN = (117.114, 36.652)       # places
SHANGHAI = (121.469, 31.232)
SUZHOU = (120.59, 31.30)        # waypoint, conjectural
CHANGZHOU = (119.97, 31.81)     # waypoint, conjectural
NANJING = (118.779, 32.061)
BENGBU = (117.39, 32.92)        # waypoint, conjectural
XUZHOU = (117.186, 34.261)
TAIERZHUANG = (117.731, 34.557)  # battle P625
KAIFENG = (114.345, 34.795)
ZHENGZHOU = (113.661, 34.749)
ANQING = (117.05, 30.53)        # waypoint, conjectural
JIUJIANG = (116.002, 29.705)
WUHAN = (114.298, 30.595)
YICHANG = (111.3, 30.7)         # Yangtze waypoint, conjectural
GORGES = (108.4, 30.8)          # Yangtze waypoint, conjectural
CHONGQING = (106.507, 29.55)
GUANGZHOU = (113.26, 23.13)
DAYA = (114.4, 22.6)            # approach to Guangzhou, conjectural
HONGKONG = (114.158, 22.282)
CHANGSHA = (112.971, 28.199)
HENGYANG = (112.586, 26.897)
GUILIN = (110.283, 25.267)
YANAN = (109.486, 36.595)
KUNMING = (102.706, 25.043)
MYITKYINA = (97.4, 25.383)      # places
YENANGYAUNG = (94.873, 20.461)  # places
MONGYU = (98.0, 24.0)           # conjectural: where Chinese columns from India and Yunnan met
CHANGCHUN = (125.318, 43.884)   # places
TAMSAG = (117.349, 47.197)      # places (Tamsagbulag); conjectural start of the western pincer in Mongolia
ARXAN = (119.937, 47.171)       # places; conjectural crossing of the Greater Khingan
ULANHOT = (122.087, 46.070)     # places; conjectural waypoint
IMAN = (133.735, 45.934)        # places (Dalnerechensk, Soviet bank of the Ussuri); conjectural start of the eastern pincer
MISHAN = (131.871, 45.545)      # places; north of Lake Khanka
MUDANJIANG = (129.611, 44.579)  # places
JILIN = (126.544, 43.835)       # places

JAPAN = ("Empire of Japan", "Q188712")
ROC = ("Republic of China", "Q13426199")

NORTH_RAIL = [TIANJIN, (117.0, 38.0), JINAN]
TAIYUAN_AXIS = [BEIJING, (115.0, 39.0), (113.6, 38.3), TAIYUAN]
SHANGHAI_NANJING = [SHANGHAI, SUZHOU, CHANGZHOU, NANJING]
PINCER_N = [JINAN, (117.4, 35.4), TAIERZHUANG, XUZHOU]
PINCER_S = [NANJING, BENGBU, XUZHOU]
YANGTZE_WUHAN = [NANJING, ANQING, JIUJIANG, WUHAN]
GOV_RETREAT = [WUHAN, YICHANG, GORGES, CHONGQING]
ICHIGO_1 = [KAIFENG, (114.1, 32.5), WUHAN]
ICHIGO_2 = [WUHAN, (113.4, 29.4), CHANGSHA, HENGYANG]
ICHIGO_3 = [HENGYANG, (111.5, 26.2), GUILIN]

NORTH_1937 = hull(BEIJING, TIANJIN, km=35)
NORTH_NOV = hull(BEIJING, TIANJIN, TAIYUAN, JINAN, km=50)
NORTH_1938 = hull(BEIJING, TIANJIN, TAIYUAN, JINAN, KAIFENG, km=50)
CENTRAL_DEC = hull(SHANGHAI, SUZHOU, NANJING, km=40)
CENTRAL_1938 = hull(SHANGHAI, NANJING, JIUJIANG, WUHAN, km=40)
SOUTH_1938 = hull(GUANGZHOU, (113.7, 23.0), km=45)
BASE_CCP = hull(YANAN, (109.0, 37.2), (110.0, 35.9), km=50)
ICHIGO_FRONT_1 = hull(KAIFENG, WUHAN, CHANGSHA, HENGYANG, km=45)
ICHIGO_FRONT_2 = hull(KAIFENG, WUHAN, CHANGSHA, HENGYANG, GUILIN, km=45)


def build() -> dict:
    st = Story()

    # 1 ---------------------------------------------------------------
    st.step("marco-polo", "Marco Polo Bridge", "7-17 July 1937", """
        On the night of 7 July 1937 units of the Japanese China Garrison Army were conducting exercises near Wanping, close to
        Beiping (Beijing), and demanded entry to the walled town after a soldier was reported missing. The Chinese 29th Army
        garrison refused, and shots were exchanged. Who fired first is highly contested, and the cause remains unknown. A local
        ceasefire was agreed on 11 July, but Chiang Kai-shek ordered four Central Army divisions into Hebei and Tokyo approved
        sending three divisions from Japan. On 17 July Chiang's Lushan Statement said China had reached its limit of endurance,
        turning a local incident into a national cause.""",
            date=when(1937, 7, end=(1937, 7)),
            camera={"center": [116.6, 39.5], "zoom": 6.2},
            entities=[ent("Marco Polo Bridge incident", "Q219230", role="opening clash"),
                      ent(*JAPAN, role="China Garrison Army", show=True),
                      ent(*ROC, role="29th Army", show=True),
                      ent("Chiang Kai-shek", "Q16574", role="Chinese leader")])
    st.state("marco", active=True)
    st.state("beijing", active=True)
    st.put("jn", at=list(offset(MARCO, east=7000, north=-1000)))
    st.put("c29", at=list(offset(MARCO, east=-5000, north=1000)))

    # 2 ---------------------------------------------------------------
    st.step("beiping-tianjin", "Beiping and Tianjin fall", "28-30 July 1937", """
        Fighting resumed after the Langfang Incident on 25 July and the Guanganmen Incident on 26 July. On 28 July the Japanese
        20th Division and three independent combined brigades attacked the 29th Army. General Song Zheyuan ordered a general
        withdrawal, so there was little combat inside Beiping, which the Japanese took on 29 July. Most of the intense fighting
        was at Tianjin, where the Taku Forts fell on 30 July. The army had been ordered not to go beyond the Yongding River,
        and Tokyo said it wanted Chinese cooperation, not Chinese land. The Tongzhou mutiny of 29 July, in which Chinese soldiers
        of a Japanese-backed government killed about 200 Japanese and Korean civilians, hardened feeling in Japan.""",
            date=when(1937, 7, end=(1937, 7)),
            camera={"center": [116.8, 39.4], "zoom": 6.2},
            entities=[ent(*JAPAN, role="attacker", show=True), ent(*ROC, role="defender", show=True)])
    st.state("beijing", state="captured", by="japan")
    st.state("tianjin", active=True, state="captured", by="japan")
    st.state("jp-north", active=True, area=NORTH_1937)
    st.state("route-north-1", active=True, line=chain([MARCO, BEIJING, TIANJIN]))
    st.put("jn", start=list(offset(MARCO, east=7000, north=-1000)), at=list(TIANJIN), move="advance", via=[BEIJING])
    conj(st)
    st.put("c29", start=list(offset(MARCO, east=-5000, north=1000)), at=[115.6, 38.9], move="retreat")
    conj(st)

    # 3 ---------------------------------------------------------------
    st.step("shanghai", "Battle of Shanghai", "13 August - November 1937", """
        Tokyo had been content with its gains in the north, but on 9 August the shooting of two Japanese officers at Hongqiao
        airfield, the Oyama Incident, brought a crisis in Shanghai. Chiang Kai-shek concentrated his best troops north of the
        city to impress its foreign community. Fighting began on 13 August, with trench and urban warfare after Japanese
        reinforcements landed in the north in late August. China and the Soviet Union signed a non-aggression pact on 21 August,
        and Soviet aid followed, though the USSR never intervened directly. The Japanese had taken Dachang by 26 October, a landing
        in Hangzhou Bay on 5 November came behind the Chinese lines, and the Chinese army began a general retreat. Japan committed over 300,000
        troops.""",
            date=when(1937, 8, end=(1937, 11)),
            camera={"center": [120.0, 31.5], "zoom": 6.3},
            entities=[ent("Battle of Shanghai", "Q254599", role="main battle"),
                      ent(*JAPAN, role="attacker", show=True), ent(*ROC, role="defender", show=True)])
    st.hide("jn")
    st.hide("c29")
    st.state("shanghai", active=True, state="captured", by="japan")
    st.put("jc", at=list(offset(SHANGHAI, east=6000, north=5000)))
    st.put("cn", at=list(offset(SHANGHAI, east=-12000, north=10000)))
    st.note([121.1, 30.72], "Landing in Hangzhou Bay, 5 Nov", "event")

    # 4 ---------------------------------------------------------------
    st.step("north-china", "Taiyuan and the Yellow River", "September - November 1937", """
        While the battle in Shanghai continued, Japanese forces in the north advanced along the railway lines until they
        reached Jinan and the Yellow River. Together with Mengjiang troops they invaded Taiyuan and the North China area. The
        Battle of Taiyuan, from September to November 1937, ended in a Japanese victory that took most of Shanxi and the
        arsenal at Taiyuan, and effectively ended large-scale organised resistance in North China. Under the United Front formed
        after the Xi'an Incident, Communist-led troops fought alongside Nationalist forces at Taiyuan. By March 1938 the Japanese
        controlled almost all of North China, though Communist-led rural resistance stayed active.""",
            date=when(1937, 9, end=(1937, 11)),
            camera={"center": [118.0, 35.0], "zoom": 4.6},
            entities=[ent("Battle of Taiyuan", "Q709521", role="Shanxi campaign"),
                      ent(*JAPAN, role="attacker", show=True), ent(*ROC, role="defender", show=True),
                      ent("Chinese Communist Party", "Q17427", role="allied in the United Front")])
    st.state("taiyuan", active=True, state="captured", by="japan")
    st.state("jinan", active=True)
    st.state("jp-north", area=NORTH_NOV)
    st.state("route-north-2", active=True, line=chain(NORTH_RAIL))
    st.state("route-north-3", active=True, line=chain(TAIYUAN_AXIS))
    st.put("jn", start=list(BEIJING), at=list(TAIYUAN), move="advance", via=TAIYUAN_AXIS[1:-1])
    conj(st)
    st.put("ccp", at=list(offset(TAIYUAN, east=-30000, north=20000)))

    # 5 ---------------------------------------------------------------
    st.step("nanjing", "Nanjing and the massacre", "December 1937", """
        In November the Japanese began a campaign against Nanjing, the Nationalist capital, which the Army General Staff
        authorised on 28 November. Japanese forces inflicted heavy casualties on the Chinese soldiers defending the city. From 13
        December Japanese troops committed mass murder and tens of thousands of rapes against Chinese civilians, summarily
        executed thousands of captured Chinese soldiers, and looted and burned the city, destroying more than a third of its
        buildings. The International Military Tribunal for the Far East estimated at least 200,000 murders and 20,000 rapes; the
        number killed has been much debated. The Nationalist government
        re-established itself at Chongqing, its wartime seat until 1945, and on 16 January 1938 Prime Minister Konoe declared
        that Japan would no longer deal with Chiang's government.""",
            date=when(1937, 12, end=(1937, 12)),
            camera={"center": [119.3, 31.9], "zoom": 6.8},
            entities=[ent("Battle of Nanking (1937)", "Q701180", role="battle for the capital"),
                      ent("Nanjing Massacre", "Q192055", role="atrocities after the capture"),
                      ent(*JAPAN, role="attacker", show=True), ent(*ROC, role="defender", show=True)])
    st.state("nanjing", active=True, state="captured", by="japan")
    st.state("jp-central", active=True, area=CENTRAL_DEC)
    st.state("route-sh-nj", active=True, line=chain(SHANGHAI_NANJING))
    st.put("jc", start=list(offset(SHANGHAI, east=6000, north=5000)), at=list(NANJING), move="advance", via=SHANGHAI_NANJING[1:-1])
    conj(st)
    st.put("cn", start=list(offset(SHANGHAI, east=-12000, north=10000)), at=list(offset(NANJING, east=-8000)), move="retreat",
           via=SHANGHAI_NANJING[1:-1])
    conj(st)
    st.hide("ccp")

    # 6 ---------------------------------------------------------------
    st.step("xuzhou", "Taierzhuang and Xuzhou", "March - May 1938", """
        After Nanjing, Japanese field commanders escalated the war in Jiangsu to destroy the Chinese forces around Xuzhou,
        junction of the Jinpu and Longhai railways. They overcame resistance around Bengbu and Teng xian but were halted at
        Linyi, and were then defeated at Taierzhuang in late March and early April 1938, where night attacks and close fighting
        offset their advantage in firepower and the Chinese cut their supply lines. It was the first major Chinese victory of the
        war. Japan then attempted a large pincer movement, but the majority of the Chinese forces, some 200,000 to 300,000
        troops in 40 divisions, broke out of the encirclement and retreated to defend Wuhan.""",
            date=when(1938, 3, end=(1938, 5)),
            camera={"center": [117.3, 34.4], "zoom": 6.2},
            entities=[ent("Battle of Taierzhuang", "Q626796", role="Chinese victory"),
                      ent("Battle of Xuzhou", "Q709421", role="campaign"),
                      ent(*JAPAN, role="attacker", show=True), ent(*ROC, role="defender", show=True)])
    st.state("xuzhou", active=True)
    st.state("taierzhuang", active=True, state="contested")
    st.state("route-pincer-n", active=True, line=chain(PINCER_N))
    st.state("route-pincer-s", active=True, line=chain(PINCER_S))
    st.hide("jn")
    st.hide("jc")
    st.hide("cn")
    st.put("jn", start=list(JINAN), at=list(offset(TAIERZHUANG, north=40000)), move="advance")
    conj(st)
    st.put("jc", start=list(NANJING), at=list(offset(XUZHOU, east=-30000, north=-70000)), move="advance", via=[BENGBU])
    conj(st)
    st.put("cn", start=list(XUZHOU), at=list(TAIERZHUANG))

    # 7 ---------------------------------------------------------------
    st.step("wuhan", "Battle of Wuhan", "June - October 1938", """
        After Xuzhou the Imperial Army committed almost all of its armies in China against Wuhan, then the political, economic and
        military centre of China, hoping to destroy the National Revolutionary Army and force a peace. It took Kaifeng on 6 June
        and threatened Zhengzhou, junction of two railways. Some 400,000 Japanese troops faced over a million Chinese troops in the
        central Yangtze region, whose commanders had learned from Shanghai and Nanjing and checked the Japanese at many points.
        The Japanese used poison gas and committed atrocities such as the killings at Jiujiang. After four months the Nationalists
        abandoned Wuhan in October. Both sides suffered tremendous casualties, for Japan its heaviest losses of the war.""",
            date=when(1938, 6, end=(1938, 10)),
            camera={"center": [115.8, 32.4], "zoom": 5.4},
            entities=[ent("Battle of Wuhan", "Q2038907", role="largest battle of the war"),
                      ent(*JAPAN, role="attacker", show=True), ent(*ROC, role="defender", show=True)])
    st.state("wuhan", active=True, state="captured", by="japan")
    st.state("kaifeng", active=True, state="captured", by="japan")
    st.state("jiujiang", active=True)
    st.state("jp-north", area=NORTH_1938)
    st.state("jp-central", area=CENTRAL_1938)
    st.state("route-yangtze", active=True, line=chain(YANGTZE_WUHAN))
    st.hide("jc")
    st.hide("jn")
    st.hide("cn")
    st.put("jc", start=list(NANJING), at=list(offset(WUHAN, east=60000, north=10000)), move="advance", via=YANGTZE_WUHAN[1:-1])
    conj(st)
    st.put("jn", start=list(TAIERZHUANG), at=list(KAIFENG), move="advance", via=[(116.0, 34.5)])
    conj(st)
    st.put("cn", start=list(XUZHOU), at=list(offset(WUHAN, east=20000, north=-10000)), move="retreat", via=[(115.5, 33.5)])
    conj(st)
    st.put("cg", at=list(WUHAN))

    # 8 ---------------------------------------------------------------
    st.step("canton", "Canton Operation", "12-29 October 1938", """
        About 80 percent of the supplies reaching Chinese forces in the interior from abroad passed through Guangzhou, which was
        joined by rail to Hong Kong and to Hankou. Japan had blockaded the coast and bombed Guangzhou since 1937, and once Wuhan
        was committed it could no longer keep the fighting local. The Canton Operation of 12 to 29 October 1938 put about 70,000
        Japanese troops, supported by naval forces, against about 80,000 Chinese troops under Yu Hanmou, and ended in a Japanese
        victory. With Wuhan lost, the Nationalist government and armies retreated to Chongqing. By late 1938 Japan controlled
        China's main coastal cities and major railway lines.""",
            date=when(1938, 10, end=(1938, 10)),
            camera={"center": [110.0, 28.0], "zoom": 4.6},
            entities=[ent("Canton Operation", "Q5033913", role="seizure of the main supply port"),
                      ent(*JAPAN, role="attacker", show=True), ent(*ROC, role="defender", show=True)])
    st.state("guangzhou", active=True, state="captured", by="japan")
    st.state("chongqing", active=True)
    st.state("jp-south", active=True, area=SOUTH_1938)
    st.state("route-gov", active=True, line=chain(GOV_RETREAT))
    st.state("route-canton", active=True, line=chain([DAYA, GUANGZHOU]))
    st.put("js", start=list(DAYA), at=list(GUANGZHOU), move="advance")
    conj(st)
    st.put("cg", start=list(WUHAN), at=list(CHONGQING), move="retreat", via=GOV_RETREAT[1:-1])
    conj(st)

    # 9 ---------------------------------------------------------------
    st.step("changsha", "Changsha and the stalemate", "September - December 1939", """
        By 1939 the Nationalist army had withdrawn to the southwest and northwest, and China was divided into Japanese-occupied
        territory, the Nationalist region and Communist-led areas. The main Chinese aim was to drag out the war of attrition,
        exhausting Japanese resources while building up China's military capacity. The First Battle of Changsha, from 14 or 17
        September to 6 October 1939, was the first of four Japanese attempts to take the city of Changsha in Hunan and ended in a
        Japanese defeat. The first large Chinese counter-offensive, launched in December 1939, was defeated because of China's
        low military-industrial capacity and limited experience in modern warfare. Afterwards Chiang could not risk more all-out
        offensives with his poorly trained and under-equipped armies.""",
            date=when(1939, 9, end=(1939, 12)),
            camera={"center": [112.5, 29.5], "zoom": 5.4},
            entities=[ent("Battle of Changsha", "Q709333", role="Japanese defeat"),
                      ent(*JAPAN, role="attacker", show=True), ent(*ROC, role="defender", show=True)])
    st.state("changsha", active=True)
    st.hide("js")
    st.hide("jn")
    st.hide("cn")
    st.put("jc", start=list(offset(WUHAN, east=60000, north=10000)), at=list(offset(CHANGSHA, north=60000)), move="advance",
           via=[(113.6, 29.7)])
    conj(st)
    st.put("cn", start=list(WUHAN), at=list(CHANGSHA), move="retreat", via=[(113.5, 29.3)])
    conj(st)

    # 10 --------------------------------------------------------------
    st.step("divided-front", "A divided front", "1940 - April 1941", """
        In 1940 the Chinese Red Army launched a major offensive in north China, destroying railways and a major coal mine. Japan
        struggled to administer and garrison what it held, and set up friendly governments, notably the regime headed by Wang
        Jingwei, a rival of Chiang within the Kuomintang, which remained unpopular and largely ineffective. The United Front formed
        after the Xi'an Incident was fraying: the Communists absorbed guerrilla forces behind Japanese lines, open clashes between
        Nationalists and Communists multiplied, and the New Fourth Army Incident of January 1941 followed. Soviet aid to China
        halted in April 1941 after the Soviet-Japanese Neutrality Pact.""",
            date=when(1940, 1, end=(1941, 4)),
            camera={"center": [110.0, 34.0], "zoom": 4.6},
            entities=[ent("Chinese Communist Party", "Q17427", role="base areas around Yan'an"),
                      ent("Kuomintang", "Q31113", role="Nationalist government"),
                      ent("Wang Jingwei regime", "Q696242", role="Japanese-backed government"),
                      ent(*JAPAN, role="occupier", show=True), ent(*ROC, role="Nationalist China", show=True)])
    st.state("yanan", active=True)
    st.state("ccp-base", active=True, area=BASE_CCP)
    st.hide("jc")
    st.hide("cn")
    st.put("ccp", at=list(YANAN))

    # 11 --------------------------------------------------------------
    st.step("three-alls", "Three Alls and the wider war", "December 1941 - 1942", """
        By the end of 1941 Japan occupied much of north and coastal China. From 1941 to 1942 it concentrated most of its forces in
        China against the Communist bases behind its lines, applying the Three Alls Policy of kill all, loot all, burn all, with
        massacres, deportations, mass rape and forced starvation that killed millions of civilians but only marginally reduced
        guerrilla activity. After the attack on Pearl Harbor in December 1941 China joined the Allies, and the war became part of
        the Pacific theatre. Japan seized British Hong Kong that month. The Zhejiang-Jiangxi Campaign, begun on 15 May 1942 after
        the Doolittle Raid, spread disease; Chinese estimates give as many as 250,000 civilian deaths from it.""",
            date=when(1941, 12, end=(1942, 12)),
            camera={"center": [112.0, 32.0], "zoom": 4.6},
            entities=[ent("Attack on Pearl Harbor", "Q52418", role="brought the United States into the war"),
                      ent("World War II", "Q362", role="the wider war"),
                      ent(*JAPAN, role="occupier", show=True), ent(*ROC, role="Allied belligerent", show=True)])
    st.state("hongkong", active=True, state="captured", by="japan")
    st.put("jn", start=list(TAIYUAN), at=[114.0, 38.5], move="attack")  # conjectural: CCP bases behind Japanese lines
    conj(st)
    st.put("ccp", start=list(YANAN), at=list(offset(YANAN, east=15000, north=10000)))

    # 12 --------------------------------------------------------------
    st.step("burma", "Burma, the Hump and the Ledo Road", "April 1942 - 1943", """
        Sea routes and the Yunnan-Vietnam railway had been closed since 1940, and after the Burma Road closed in 1942 foreign aid
        was largely limited to what could be flown in over the Hump, until the road reopened as the Ledo Road in 1945. On 16 April
        1942, 7,000 British soldiers encircled by the Japanese 33rd Division at Yenangyaung were rescued by the Chinese 38th
        Division. Chinese forces advanced into northern Burma in late 1943 and besieged Japanese troops at Myitkyina. Chiang was
        named Allied commander-in-chief in the China theatre in 1942, and Stilwell served for a time as his chief of staff. Their
        relations soon broke down. Stilwell wanted total control of Chinese troops and an aggressive strategy, while Chiang
        preferred a patient and less expensive strategy of out-waiting the Japanese. Some historians, such as Barbara Tuchman,
        put the breakdown largely down to the corruption and inefficiency of the Kuomintang government; others, such as Ray Huang
        and Hans van de Ven, depict a more complicated situation.""",
            date=when(1942, 4, end=(1943, 12)),
            camera={"center": [99.0, 23.0], "zoom": 4.8},
            entities=[ent("Burma campaign", "Q221519", role="theatre"),
                      ent("Joseph Stilwell", "Q346551", role="chief of staff to Chiang"),
                      ent(*ROC, role="supplied by air over the Hump", show=True)])
    st.state("kunming", active=True)
    st.state("myitkyina", active=True)
    st.state("yenangyaung", active=True)
    st.hide("jn")
    st.hide("ccp")
    st.put("cc", start=list(KUNMING), at=list(YENANGYAUNG), move="advance", via=[(99.5, 24.5), (97.7, 22.9)])
    conj(st)
    st.note(offset(KUNMING, east=-60000, north=60000), "Air supply over the Hump", "label")

    # 13 --------------------------------------------------------------
    st.step("ichigo-hunan", "Ichi-Go: Henan and Hunan", "April - August 1944", """
        In April 1944 Japan began Operation Ichi-Go, the largest campaign of the war, mobilising 500,000 troops, 100,000 horses,
        1,500 artillery pieces and 800 tanks. Its two aims were to open a land route to French Indochina and to capture the air
        bases in southeast China from which American bombers attacked Japan and its shipping. The operation consisted of three
        battles, in Henan, Hunan and Guangxi, and advanced along the railway lines against poorly supplied and unprepared Chinese
        armies. In Hunan the fighting included Changsha and the defence of Hengyang, from 23 June to 8 August 1944; Hengyang fell,
        but Japanese casualties there exceeded the total number of its Chinese defenders.""",
            date=when(1944, 4, end=(1944, 8)),
            camera={"center": [112.5, 31.0], "zoom": 5.0},
            entities=[ent("Operation Ichi-Go", "Q696448", role="Japanese offensive"),
                      ent("Defense of Hengyang", "Q5251446", role="siege in Hunan"),
                      ent(*JAPAN, role="attacker", show=True), ent(*ROC, role="defender", show=True)])
    st.state("hengyang", active=True, state="captured", by="japan")
    st.state("zhengzhou", active=True)
    st.state("jp-ichigo", active=True, area=ICHIGO_FRONT_1)
    st.state("route-ichigo-1", active=True, line=chain(ICHIGO_1, ICHIGO_2))
    st.hide("cc")
    st.put("jx", start=list(KAIFENG), at=list(HENGYANG), move="advance", via=[(114.1, 32.5), WUHAN, (113.4, 29.4), CHANGSHA])
    conj(st)
    st.put("cn", start=list(CHANGSHA), at=list(offset(HENGYANG, east=-3000)))

    # 14 --------------------------------------------------------------
    st.step("ichigo-guangxi", "Ichi-Go: Guilin and Liuzhou", "August - December 1944", """
        In August the Japanese 11th and 23rd Armies attacked toward Guilin and Liuzhou. Only about 20,000 Chinese troops, mostly
        remnants from Hengyang, were at Guilin when the assault began on 1 November, under the command of Bai Chongxi. After ten
        days of fighting the Japanese took Guilin and Liuzhou on the same day, and by 24 November held 75 counties in Guangxi. In
        late November the advance slowed about 300 miles from Chongqing. Ichi-Go took the American air bases and established a
        potential railway corridor from Manchukuo to Hanoi, but too late to affect the war's outcome; the poorly supplied Chinese
        armies lost large swathes of territory. By the end
        of 1944 Chinese troops under Sun Li-jen from India and under Wei Lihuang from Yunnan joined at Mong-Yu, driving the
        Japanese out of north Burma.""",
            date=when(1944, 8, end=(1944, 12)),
            camera={"center": [108.5, 28.0], "zoom": 4.8},
            entities=[ent("Battle of Guilin-Liuzhou", "Q700646", role="third phase of Ichi-Go"),
                      ent("Operation Ichi-Go", "Q696448", role="Japanese offensive"),
                      ent(*JAPAN, role="attacker", show=True), ent(*ROC, role="defender", show=True)])
    st.state("guilin", active=True, state="captured", by="japan")
    st.state("jp-ichigo", area=ICHIGO_FRONT_2)
    st.state("route-ichigo-1", line=chain(ICHIGO_1, ICHIGO_2, ICHIGO_3))
    st.put("jx", start=list(HENGYANG), at=list(GUILIN), move="advance", via=[(111.5, 26.2)])
    conj(st)
    st.put("cn", start=list(offset(HENGYANG, east=-3000)), at=list(offset(GUILIN, east=-4000)), move="retreat", via=[(111.5, 26.2)])
    conj(st)
    st.put("cc", start=list(MYITKYINA), at=list(MONGYU), move="advance", via=[(97.7, 24.7)])
    conj(st)

    # 15 --------------------------------------------------------------
    st.step("manchuria", "Soviet entry and capitulation", "August 1945", """
        The Japanese received the Soviet declaration of war an hour before midnight on 8 August 1945, and the invasion of
        Manchuria began just after midnight. The Kwantung Army there, over a million men but short of armour,
        artillery and air support, was destroyed by the Soviets. Emperor Hirohito announced the capitulation to the Allies on 15
        August. Throughout the war Japan had won tactical successes, seized most of China's industrial capacity and occupied most
        major cities, but the occupation was costly, at about 50,000 military deaths and 200,000 wounded each year, and it
        did not achieve its strategic aims. Manchukuo, the state set up in 1932, ended with the war.""",
            date=when(1945, 8, end=(1945, 8)),
            camera={"center": [122.0, 40.0], "zoom": 4.0},
            entities=[ent("Soviet invasion of Manchuria", "Q6165880", role="Soviet offensive"),
                      ent("Red Army", "Q251395", role="attacker in Manchuria"),
                      ent("Manchukuo", "Q30623", role="Japanese puppet state", show=True),
                      ent(*JAPAN, role="capitulated", show=True)])
    st.state("changchun", active=True)
    st.hide("jx")
    st.hide("cn")
    st.hide("cc")
    st.state("guilin", state="held", by="china")
    st.state("jp-ichigo", area=ICHIGO_FRONT_1)
    st.put("ru", start=list(TAMSAG), at=list(offset(CHANGCHUN, east=-6000)), move="advance", via=[ARXAN, ULANHOT])
    conj(st)
    st.put("ru2", start=list(IMAN), at=list(offset(CHANGCHUN, east=6000)), move="advance",
           via=[MISHAN, MUDANJIANG, JILIN])
    conj(st)

    # 16 --------------------------------------------------------------
    st.step("surrender", "Surrender at Nanjing", "2-9 September 1945", """
        The formal surrender was signed aboard USS Missouri on 2 September 1945, with the Chinese general Hsu Yung-chang among the
        Allied commanders present. General MacArthur ordered Japanese forces in China outside Manchuria, in Taiwan and in French
        Indochina north of 16 degrees north to surrender to Chiang Kai-shek, and the troops in China formally surrendered at
        Nanjing on 9 September at 9 a.m., an hour, day and month chosen for the number nine. There General Yasuji Okamura signed
        the surrender document, and Kuomintang General He Yingqin accepted it. Chiang relied on American transport
        to move Nationalist troops into formerly occupied areas, where corruption and looting fed views of a botched liberation. He
        also left Japanese and puppet-regime troops on duty in some areas to keep them from surrendering to the Communists.""",
            date=when(1945, 9, end=(1945, 9)),
            camera={"center": [114.0, 32.0], "zoom": 4.4},
            entities=[ent(*ROC, role="received the surrender", show=True),
                      ent("Chiang Kai-shek", "Q16574", role="Japanese forces in China ordered to surrender to him"),
                      ent("Chinese Communist Party", "Q17427", role="rival claimant to the occupied areas")])
    st.state("nanjing", state="held")
    st.hide("ru")
    st.hide("ru2")
    st.note(NANJING, "Japanese forces in China surrender, 9 Sep 1945", "event")

    features = [
        city("beijing", BEIJING, "Beiping (Beijing)", name="Beijing", qid="Q956"),
        city("tianjin", TIANJIN, "Tianjin", name="Tianjin", qid="Q11736"),
        city("taiyuan", TAIYUAN, "Taiyuan", name="Taiyuan", qid="Q72778"),
        city("jinan", JINAN, "Jinan"),
        city("shanghai", SHANGHAI, "Shanghai", name="Shanghai", qid="Q8686", kind="port"),
        city("nanjing", NANJING, "Nanjing", name="Nanjing", qid="Q16666"),
        city("xuzhou", XUZHOU, "Xuzhou"),
        city("kaifeng", KAIFENG, "Kaifeng", name="Kaifeng", qid="Q208471"),
        city("jiujiang", JIUJIANG, "Jiujiang"),
        city("wuhan", WUHAN, "Wuhan", name="Wuhan", qid="Q11746"),
        city("chongqing", CHONGQING, "Chongqing", name="Chongqing", qid="Q11725"),
        city("guangzhou", GUANGZHOU, "Guangzhou (Canton)", name="Guangzhou", qid="Q16572", kind="port"),
        city("hongkong", HONGKONG, "Hong Kong", kind="port"),
        city("changsha", CHANGSHA, "Changsha"),
        city("hengyang", HENGYANG, "Hengyang"),
        city("zhengzhou", ZHENGZHOU, "Zhengzhou"),
        city("guilin", GUILIN, "Guilin", name="Guilin", qid="Q189633"),
        city("yanan", YANAN, "Yan'an", name="Yan'an", qid="Q515388"),
        city("kunming", KUNMING, "Kunming", name="Kunming", qid="Q182852"),
        city("myitkyina", MYITKYINA, "Myitkyina"),
        city("yenangyaung", YENANGYAUNG, "Yenangyaung"),
        city("changchun", CHANGCHUN, "Changchun"),
        site("marco", MARCO, "Marco Polo Bridge, 7 Jul 1937", "Marco Polo Bridge incident", "Q219230"),
        site("taierzhuang", TAIERZHUANG, "Taierzhuang, Mar-Apr 1938", "Battle of Taierzhuang", "Q626796"),
        march("route-north-1", "Japanese advance, Marco Polo Bridge to Tianjin", chain([MARCO, BEIJING, TIANJIN]), side="japan"),
        march("route-north-2", "Japanese advance along the railway to Jinan", chain(NORTH_RAIL), side="japan"),
        march("route-north-3", "Japanese advance on Taiyuan", chain(TAIYUAN_AXIS), side="japan"),
        march("route-sh-nj", "Japanese advance, Shanghai to Nanjing", chain(SHANGHAI_NANJING), side="japan"),
        march("route-pincer-n", "Japanese thrust from the north toward Xuzhou", chain(PINCER_N), side="japan"),
        march("route-pincer-s", "Japanese thrust from the south toward Xuzhou", chain(PINCER_S), side="japan"),
        march("route-yangtze", "Japanese advance up the Yangtze to Wuhan", chain(YANGTZE_WUHAN), side="japan"),
        march("route-gov", "Nationalist government's retreat to Chongqing", chain(GOV_RETREAT), side="china"),
        march("route-canton", "Japanese approach to Guangzhou", chain([DAYA, GUANGZHOU]), side="japan"),
        march("route-ichigo-1", "Ichi-Go: Henan, Hunan and Guangxi", chain(ICHIGO_1, ICHIGO_2, ICHIGO_3), side="japan"),
        region("jp-north", "extent", "Japanese-held North China (approximate)", NORTH_1937, side="japan"),
        region("jp-central", "extent", "Japanese-held lower Yangtze (approximate)", CENTRAL_DEC, side="japan"),
        region("jp-south", "extent", "Japanese-held Guangzhou area (approximate)", SOUTH_1938, side="japan"),
        region("ccp-base", "influence", "Communist base area around Yan'an (approximate)", BASE_CCP, side="ccp"),
        region("jp-ichigo", "front", "Ichi-Go front (approximate)", ICHIGO_FRONT_1, side="japan"),
    ]

    return st.doc(
        schema=3, slug="second-sino-japanese-war", kind="war",
        entity={"name": "Second Sino-Japanese War", "wikidata": "Q170314"},
        title="Second Sino-Japanese War, 1937-1945", date_label="1937-1945", year=1937,
        period={"start": {"year": 1937, "month": 7}, "end": {"year": 1945, "month": 9}},
        camera={"center": [112.0, 33.0], "zoom": 3.9},
        intro="""The Second Sino-Japanese War was fought between the Republic of China and the Empire of Japan and its puppet
            states from 1937 to 1945, after a period of conflict that began with the Mukden incident of 1931. It is often regarded
            as the beginning of World War II in Asia and was the largest Asian war of the 20th century. Fighting began near Beiping
            on 7 July 1937 and became a full-scale invasion. This story follows the Japanese advance from Beijing and Tianjin to
            Shanghai, Nanjing, Wuhan and Guangzhou, the Chinese strategy of trading space for time that moved the Nationalist
            government to Chongqing, the stalemate that set in from 1939, Operation Ichi-Go of 1944, and the surrender of 1945.""",
        outcome="Allied victory: Japan capitulated in August 1945, its troops in China surrendered at Nanjing on 9 September, and China recovered territory lost since 1895; the Chinese Civil War resumed.",
        uncertainty="""All arrows, waypoints and shaded areas are reconstructions; unit
            placement within battles is schematic. Who
            fired first at the Marco Polo Bridge is highly contested. Japanese strength in the Nanjing campaign is given as 220,000 or 200,000.
            Chinese military losses there are given as about 50,000 killed, including 17 generals, or as 13,000 to 20,000 killed
            in action and over 30,000 prisoners executed. Estimates of those killed in the massacre range from 100,000 to over
            300,000 in one account, and from 40,000 (the city alone) to over 340,000 (the Shanghai-Nanjing region) in another,
            where newer estimates give 100,000 to 200,000; estimates of rapes range from 4,000 to over 80,000. At Wuhan, Chinese
            losses are given as up to 500,000 soldiers killed or wounded or up to one million military and civilian casualties; Japanese losses as up to 200,000, or 31,486 to 35,500 killed and wounded
            by Japanese claims. Chinese casualties in Ichi-Go are given as 300,000, 366,354 (Chinese Army statistics of 1944) or
            500,000 to 600,000 (China's Bitter Victory). Modern estimates of Chinese war deaths range from 10 to 20 million, with
            a consensus of 15 to 16 million; official statistics of the People's Republic of China list over 35 million
            casualties, including over 20 million dead. The start of the Soviet invasion of Manchuria is dated 8 or 9 August.""",
        legend=[
            {"swatch": "#b91c1c", "label": "Japanese-held area (approximate)", "style": "fill"},
            {"swatch": "#b91c1c", "label": "Japanese advance (reconstructed)", "style": "line"},
            {"swatch": "#1d4ed8", "label": "Nationalist government's retreat", "style": "line"},
            {"swatch": "#d97706", "label": "Communist base area (approximate)", "style": "fill"},
            {"swatch": "#475569", "label": "City or battle site", "style": "dot"},
        ],
        sources=[
            {"title": "Second Sino-Japanese War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Second_Sino-Japanese_War", "kind": "web"},
            {"title": "Operation Ichi-Go - Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Ichi-Go", "kind": "web"},
            {"title": "Canton Operation - Wikipedia", "url": "https://en.wikipedia.org/wiki/Canton_Operation", "kind": "web"},
            {"title": "Battle of Wuhan - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Wuhan", "kind": "web"},
        ],
        sides=[
            {"id": "japan", "name": "Empire of Japan", "color": "#b91c1c", "polity": {"name": JAPAN[0], "wikidata": JAPAN[1]}},
            {"id": "china", "name": "Republic of China", "color": "#1d4ed8", "polity": {"name": ROC[0], "wikidata": ROC[1]}},
            {"id": "ccp", "name": "Chinese Communist Party", "color": "#d97706", "polity": {"name": "Chinese Communist Party", "wikidata": "Q17427"}},
            {"id": "ussr", "name": "Soviet Union", "color": "#7c3aed"},
        ],
        units=[
            {"id": "jn", "side": "japan", "kind": "army", "label": "Japanese North China forces"},
            {"id": "jc", "side": "japan", "kind": "army", "label": "Japanese Central China forces"},
            {"id": "js", "side": "japan", "kind": "army", "label": "Japanese force, Canton Operation"},
            {"id": "jx", "side": "japan", "kind": "army", "label": "Japanese Ichi-Go forces"},
            {"id": "c29", "side": "china", "kind": "army", "label": "Chinese 29th Army"},
            {"id": "cn", "side": "china", "kind": "army", "label": "National Revolutionary Army"},
            {"id": "cg", "side": "china", "kind": "group", "label": "Nationalist government"},
            {"id": "cc", "side": "china", "kind": "army", "label": "Chinese forces in Burma"},
            {"id": "ccp", "side": "ccp", "kind": "army", "label": "Communist-led forces"},
            {"id": "ru", "side": "ussr", "kind": "army", "label": "Red Army, Transbaikal Front (western pincer)"},
            {"id": "ru2", "side": "ussr", "kind": "army", "label": "Red Army, 1st Far Eastern Front (eastern pincer)"},
        ],
        features=features,
    )
