"""Chinese Civil War, 1927-1950 — map story builder (schema 3, war).
Sources: the Wikipedia articles Chinese Civil War, Long March, Liaoshen/Huaihai/Pingjin/Taiyuan campaigns,
Battle of Guningtou and Battle of Hainan Island, read through `brief` and `research`.
Anchors: city points from OSM/Wikidata P625 (places tool) and the Guningtou P625; reconstructed: every march
and sea line, the Jiangxi base, the Yan'an base, the Manchurian front and the 1949 Communist area (hulls).

SUPPORT:
nanchang: Chinese Civil War > Early communist uprisings
guangzhou: Chinese Civil War > Early communist uprisings
jiangxi: Chinese Civil War > Early communist uprisings
breakout: Chinese Civil War > Long March
shaanxi: Chinese Civil War > Long March; Chinese Civil War > Xi'an incident; Long March > 1935
xian: Chinese Civil War > Xi'an incident; Xi'an Incident > lead
interlude: Chinese Civil War > Interlude; Chinese Civil War > Disposition of forces
race: Chinese Civil War > Immediate clashes; Chinese Civil War > Disposition of forces
resumed: Chinese Civil War > Major campaigns; Chinese Civil War > Immediate clashes
liaoshen: Chinese Civil War > Major campaigns
huaihai: Chinese Civil War > Major campaigns; Chinese Civil War > Disposition of forces; Huaihai campaign > lead
pingjin: Chinese Civil War > Major campaigns
yangtze: Chinese Civil War > Communist southern advances
guningtou: Chinese Civil War > Communist southern advances; Chinese Civil War > Retreat to Taiwan; Battle of Guningtou > 27 October 1949; Battle of Guningtou > 28 October 1949
hainan: Chinese Civil War > Communist southern advances
aftermath: Chinese Civil War > Retreat to Taiwan; Chinese Civil War > Continued nationalist resistance
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

NANCHANG = (115.89, 28.68)
RUIJIN = (116.03, 25.89)
GANZHOU = (114.93, 25.83)
JIAN = (114.98, 27.11)
GUANGCHANG = (116.33, 26.84)
ZUNYI = (106.93, 27.70)
WUQI = (108.17, 36.92)
YANAN = (109.49, 36.60)
ZICHANG = (109.67, 37.14)
HUINING = (105.05, 35.69)
XIAN = (108.93, 34.27)
WUHAN = (114.30, 30.60)
NANJING = (118.78, 32.06)
SHANGHAI = (121.47, 31.23)
GUANGZHOU = (113.26, 23.13)
CHONGQING = (106.51, 29.55)
CHENGDU = (104.06, 30.66)
TAIPEI = (121.56, 25.04)
BEIJING = (116.41, 39.90)
TIANJIN = (117.20, 39.08)
TAIYUAN = (112.54, 37.87)
JINZHOU = (121.12, 41.10)
SHENYANG = (123.43, 41.80)
CHANGCHUN = (125.32, 43.88)
HARBIN = (126.64, 45.76)
SIPING = (124.36, 43.17)
JINAN = (117.0, 36.65)
XUZHOU = (117.18, 34.26)
ZHANGJIAKOU = (114.88, 40.77)
DABIE = (115.4, 31.3)
KINMEN = (118.309, 24.482)
XIAMEN = (118.09, 24.48)
HAIKOU = (110.33, 20.03)
ZHOUSHAN = (122.2, 29.99)
CHONGQING_Q = "Q11725"

# Long March, reconstructed in the mainstream outline (west, then north)
LM1 = [RUIJIN, (113.2, 25.6), (110.9, 25.9), (108.4, 26.5), ZUNYI]
LM2 = [ZUNYI, (104.6, 26.9), (101.9, 26.1), (102.23, 29.91), (102.9, 32.4), (104.4, 34.2), WUQI]
ZHANG = [(102.9, 32.4), (101.8, 34.2), (103.6, 36.1), (102.6, 37.9)]
# 1927 march south and the later Communist advance
M1927 = [NANCHANG, (115.9, 27.0), (116.4, 25.0), (116.7, 23.6)]
YELLOW = [(114.9, 35.4), (115.3, 33.3), DABIE]
YANGTZE = [(117.5, 33.0), (118.2, 32.0)]
KMT_GOV = [NANJING, (116.0, 26.5), GUANGZHOU]
KMT_GOV2 = [GUANGZHOU, (110.0, 26.5), CHONGQING]
KMT_GOV3 = [CHONGQING, CHENGDU]
KMT_GOV4 = [CHENGDU, (110.0, 28.0), (117.0, 27.0), (121.0, 24.0), TAIPEI]
HAINAN_SEA = [(110.28, 20.52), (110.05, 20.28), (109.82, 20.05)]
LI_MI = [(102.7, 25.0), (100.5, 22.8), (99.3, 21.3)]

ROC = ("Republic of China", "Q13426199")
CCP = ("Chinese Communist Party", "Q17427")
KMT = ("Kuomintang", "Q31113")
PRC = ("People's Republic of China", "Q148")
CSR = ("Chinese Soviet Republic", "Q1135255")
USSR = ("Soviet Union", "Q15180")
JAPAN = ("Empire of Japan", "Q188712")
PLA = ("People's Liberation Army", "Q200106")


def build() -> dict:
    st = Story()

    st.step("nanchang", "The Nanchang uprising", "August 1927", """On 1 August 1927 the Communist Party rose at Nanchang against the Nationalist government at Wuhan, after the Shanghai massacre ended the alliance of the two parties. The rising created the Red Army. On 4 August its main force left the city and headed south for Guangdong, while Nationalist troops quickly reoccupied Nanchang and the Communists who stayed behind went into hiding. Chiang Kai-shek announced a temporary retirement on 14 August, and the Wuhan and Nanjing factions of the Kuomintang joined again against the Communists.""",
            date=when(1927, 8), camera={"center": [115.5, 27.0], "zoom": 5.2},
            entities=[ent(*ROC, role="the government the rising challenged", show=True),
                      ent(*CCP, role="launched the rising"),
                      ent("Nanchang Uprising", "Q476634", role="the first armed act of the war"),
                      ent("Shanghai Massacre", "Q1195058", role="ended the First United Front")])
    st.state("nanchang", active=True)
    st.state("southern-march", active=True, line=chain(M1927))
    st.put("ccp-main", at=list(NANCHANG))
    st.put("ccp-main", start=list(NANCHANG), at=list(M1927[-1]), move="march", via=M1927[1:-1])
    conj(st)
    st.put("kmt-main", start=list(WUHAN), at=list(NANCHANG), move="advance", via=[(115.0, 29.6)])
    conj(st)

    st.step("guangzhou", "Autumn risings and Guangzhou", "September to December 1927", """The Communists tried to take Changsha, Shantou and Guangzhou, and the Red Army of mutinous Nationalist soldiers and armed peasants held several areas in the south. Mao Zedong's Autumn Harvest Uprising in September failed. On 11 December the Party began the Guangzhou Uprising and proclaimed a soviet the next day, but a counter-attack under General Zhang Fakui retook the city by 13 December. China now had three rival capitals: Beijing, Wuhan and Nanjing, which stayed the Nationalist capital for a decade.""",
            date=when(1927, 9, end=(1927, 12)), camera={"center": [114.5, 26.5], "zoom": 5.0},
            entities=[ent(*CCP, role="rose at Guangzhou"),
                      ent("Guangzhou Uprising", "Q1038900", role="lost within three days"),
                      ent("Guangzhou", "Q16572", role="city of the rising")])
    st.state("guangzhou", active=True, state="contested")
    st.put("gz-rising", at=list(GUANGZHOU))
    st.put("kmt-main", start=list(NANCHANG), at=list(GUANGZHOU), move="advance", via=[(115.5, 25.5), (114.3, 24.0)])
    conj(st)

    st.step("jiangxi", "The Jiangxi base and the encirclement campaigns", "1930 to 1934", """After the Nationalists' own Central Plains War of 1930, Chiang turned on the Communist pockets with five encirclement campaigns. The first and second failed, the third was abandoned after the Mukden Incident, and the fourth, in 1932 and 1933, ended with his armies badly mauled in the heart of the Soviet republic. The Chinese Soviet Republic held an area around Ruijin in Jiangxi. In the fifth campaign the Nationalists advanced slowly and built blockhouses about eight kilometres apart, cutting off the Communists' food and supplies.""",
            date=when(1930, 1, end=(1934, 10)), camera={"center": [116.0, 27.0], "zoom": 5.8},
            entities=[ent(*CSR, role="the Communist state in Jiangxi", show=True),
                      ent(*ROC, role="ran the campaigns", show=True),
                      ent("Chiang Kai-shek", "Q16574", role="launched the five campaigns")])
    st.state("jiangxi-base", active=True, area=hull(RUIJIN, GANZHOU, JIAN, GUANGCHANG, km=20))
    st.state("ruijin", active=True)
    st.hide("gz-rising")
    st.put("ccp-main", start=list(M1927[-1]), at=list(RUIJIN), move="march", via=[(116.4, 24.8), (116.2, 25.5)])
    conj(st)
    st.put("kmt-main", start=list(GUANGZHOU), at=list(NANCHANG), move="advance", via=[(114.5, 25.5), (115.2, 27.0)])
    conj(st)

    st.step("breakout", "The Long March begins", "October 1934 to January 1935", """In October 1934 the Communists broke out through gaps in the blockhouse ring, which was manned by the forces of a warlord ally of Chiang rather than regular Nationalist troops. The warlord armies were reluctant to lose men and pursued with little vigour, and the main Nationalist forces were busy with Zhang Guotao's larger army. The First Front Army turned west and north through hard country. After the Zunyi Conference in January 1935 Zhou Enlai was the leading military commander.""",
            date=when(1934, 10, end=(1935, 1)), camera={"center": [110.0, 26.5], "zoom": 5.4},
            entities=[ent(*CCP, role="broke out of the encirclement"),
                      ent("Long March", "Q46333", role="the year-long retreat"),
                      ent("Zunyi Conference", "Q30341", role="January 1935 leadership meeting"),
                      ent("Zhou Enlai", "Q17410", role="leading military commander after Zunyi"),
                      ent("Mao Zedong", "Q5816", role="rose to preeminence during the march")])
    st.state("long-march", active=True, line=chain(LM1))
    st.state("zunyi", active=True)
    st.put("ccp-main", start=list(RUIJIN), at=list(ZUNYI), move="march", via=LM1[1:-1])
    conj(st)

    st.step("shaanxi", "To northern Shaanxi", "1935", """The march went on west and then north, through some of the hardest terrain in western China, and ended in the interior of Shaanxi. Mao estimated the distance at 12,500 km; another account gives over 9,000 km in 370 days. Of the 90,000 to 100,000 who left the Soviet republic, only about 7,000 to 8,000 reached Shaanxi. Zhang Guotao's Fourth Front Army took a separate route through the northwest and was largely destroyed by Chiang's forces and their Ma clique allies. In November Mao took over Zhou's leading role.""",
            date=when(1935, 1, end=(1935, 11)), camera={"center": [105.0, 32.0], "zoom": 4.6},
            entities=[ent(*CCP, role="ended the march in Shaanxi"),
                      ent("Zhang Guotao", "Q532973", role="led the Fourth Front Army"),
                      ent("Shaanxi", "Q47974", role="the march's goal")])
    st.state("long-march", line=chain(LM1, LM2))
    st.state("zhang-route", active=True, line=chain(ZHANG))
    st.state("wuqi", active=True)
    st.state("jiangxi-base", active=False)
    st.put("ccp-main", start=list(ZUNYI), at=list(WUQI), move="march", via=LM2[1:-1])
    conj(st)
    st.put("zhang-army", start=list(LM2[4]), at=list(ZHANG[-1]), move="march", via=ZHANG[1:-1])
    conj(st)

    st.step("xian", "The Xi'an Incident", "December 1936", """Japan had invaded Manchuria in 1931, yet Chiang held to his policy of internal pacification before resistance. By 1936 the Communists had signed secret ceasefires with Zhang Xueliang of the Northeastern Army and Yang Hucheng of the Northwestern Army, both angry that the civil war took priority over fighting Japan. The Xi'an Incident of 12 to 26 December 1936 ended with Chiang forced to accept a Second United Front against Japan. It closed the ten-year civil war.""",
            date=when(1936, 12, end=(1936, 12)), camera={"center": [108.5, 35.0], "zoom": 6.0},
            entities=[ent("Xi'an Incident", "Q244941", role="forced the truce"),
                      ent(*ROC, role="Chiang's government", show=True),
                      ent(*CCP, role="negotiated with the northwestern generals"),
                      ent("Shaanxi", "Q47974", role="province of the incident")])
    st.state("xian-site", active=True)
    st.hide("zhang-army")
    st.hide("kmt-main")

    st.step("interlude", "War against Japan, uneasy truce", "1937 to 1945", """From 1937 the two parties fought the Japanese invasion together in name, though armed clashes between them stayed common. The Communists' guerrilla war behind Japanese lines let them grow from about 40,000 to over a million regular troops by the end of the war, backed by a large militia, and their liberated zone held 19 base areas, a quarter of the country's territory and a third of its population. The Nationalist government sat at Chongqing, and the Communists were based at Yan'an.""",
            date=when(1937, 7, end=(1945, 8)), camera={"center": [112.0, 33.5], "zoom": 4.2},
            entities=[ent("Second Sino-Japanese War", "Q170314", role="the common war"),
                      ent(*JAPAN, role="the invader", show=True),
                      ent(*ROC, role="Nationalist government at Chongqing", show=True),
                      ent("Chongqing", CHONGQING_Q, role="wartime Nationalist capital")])
    st.state("chongqing", active=True)
    st.state("yanan", active=True)
    st.state("yan-base", active=True, area=hull(YANAN, ZICHANG, WUQI, HUINING, km=25))
    st.put("ccp-main", start=list(WUQI), at=list(YANAN), move="march")
    conj(st)
    st.put("kmt-gov", at=list(CHONGQING))

    st.step("race", "The race for the Japanese surrender", "August to December 1945", """When Japan collapsed, Nationalist and Communist radio stations both ordered Japanese units to surrender to them. The Allied terms favoured the Nationalists, but the Soviet Union took the surrender in Manchuria, where the Nationalists had no troops and about 700,000 Japanese soldiers laid down arms. The Soviets delayed leaving while the United States airlifted Nationalist troops to key northern cities. Mao and Chiang met at Chongqing from 28 August to 10 October and signed the Double Tenth Agreement, which yielded little. By 26 November Chiang's forces had reached Jinzhou.""",
            date=when(1945, 8, end=(1945, 12)), camera={"center": [120.0, 40.5], "zoom": 4.4},
            entities=[ent("Soviet invasion of Manchuria", "Q6165880", role="destroyed the Kwantung Army"),
                      ent(*USSR, role="held Manchuria until 1946", show=True),
                      ent(*ROC, role="moved troops north, airlifted by the US", show=True),
                      ent(*CCP, role="took surrenders and moved into the northeast"),
                      ent("Chongqing", CHONGQING_Q, role="site of the 1945 talks")])
    st.hide("kmt-gov")
    st.state("shenyang", active=True)
    st.state("jinzhou", active=True)
    st.put("soviet", at=list(SHENYANG))
    st.put("kmt-ne", start=list(BEIJING), at=list(JINZHOU), move="advance", via=[(118.2, 39.6), (119.6, 40.1)])
    conj(st)
    st.put("ccp-ne", start=list(YANAN), at=list(SIPING), move="march", via=[(113.0, 37.7), (117.0, 40.8), (121.0, 42.5)])
    conj(st)

    st.step("resumed", "Full war resumes", "June 1946 to 1947", """Full-scale war broke out on 26 June 1946. On 20 July Chiang opened a large assault on Communist areas in North China with 113 brigades. The Communists gave up ground to keep their forces, and the Nationalists took Yan'an in March 1947, a symbolic victory. Chiang then shifted from broad offensives to chosen targets in Shandong and Shaanxi, and failed there too. On 30 June 1947 Communist troops crossed the Yellow River and moved to the Dabie Mountains, and counter-attacks opened in the northeast, North China and East China.""",
            date=when(1946, 6, end=(1947, 9)), camera={"center": [113.5, 37.0], "zoom": 4.6},
            entities=[ent(*ROC, role="launched the 1946 offensive", show=True),
                      ent(*PLA, role="the Communist army"),
                      ent("Chiang Kai-shek", "Q16574", role="Nationalist leader"),
                      ent("Mao Zedong", "Q5816", role="Communist leader")])
    st.state("yanan", state="captured", by="kmt")
    st.state("dabie", active=True)
    st.hide("ccp-main")
    st.hide("soviet")
    st.put("kmt-main", start=list(WUHAN), at=list(YANAN), move="advance", via=[(111.0, 33.0), (109.0, 34.5)])
    conj(st)
    st.put("ccp-east", start=[115.2, 36.2], at=list(DABIE), move="march", via=YELLOW[:-1])
    conj(st)

    st.step("liaoshen", "The Liaoshen Campaign", "September to November 1948", """Lin Biao led the Liaoshen Campaign, launched on 12 September 1948 with Jinzhou as its focus. The Communists stormed Jinzhou on 14 October and took it within 24 hours. Most of about 90,000 Nationalist casualties there were taken into the Communist ranks. The Changchun garrison surrendered on 19 October and Shenyang fell on 1 November. The northeast was Communist by the end of the year, and the captured tanks and heavy guns equipped the armies that went south. Jinan fell on 24 September.""",
            date=when(1948, 9, end=(1948, 11)), camera={"center": [123.0, 42.0], "zoom": 5.2},
            entities=[ent("Liaoshen Campaign", "Q4272689", role="decided the northeast"),
                      ent("Lin Biao", "Q315475", role="Communist commander"),
                      ent(*PLA, role="the attackers")])
    st.hide("kmt-main")
    st.hide("ccp-east")
    st.state("jinzhou", state="captured", by="ccp")
    st.state("changchun", active=True, state="captured", by="ccp")
    st.state("shenyang", state="captured", by="ccp")
    st.state("jinan", active=True, state="captured", by="ccp")
    st.state("ne-front", active=True, area=hull(SHENYANG, CHANGCHUN, HARBIN, JINZHOU, km=25))
    st.put("ccp-ne", start=list(SIPING), at=list(JINZHOU), move="attack", via=[(123.0, 42.0)])
    conj(st)

    st.step("huaihai", "The Huaihai Campaign", "November 1948 to January 1949", """The Huaihai Campaign, the largest operation of the war, secured east-central China for the Communists. A large number of Nationalist troops deserted or changed sides, and peasants were mobilised on a huge scale: 5,430,000 are recorded for this campaign alone. The campaign ran from 6 November 1948 to 10 January 1949. Its outcome was decisive for the military result of the war.""",
            date=when(1948, 11, end=(1949, 1)), camera={"center": [117.0, 34.5], "zoom": 5.6},
            entities=[ent("Huaihai Campaign", "Q372153", role="largest campaign of the war"),
                      ent("Su Yu", "Q840370", role="Communist commander in the east"),
                      ent("Du Yuming", "Q5310099", role="Nationalist commander")])
    st.hide("kmt-ne")
    st.hide("ccp-ne")
    st.state("xuzhou", active=True, state="contested")
    st.put("ccp-east", start=list(DABIE), at=list(XUZHOU), move="attack", via=[(116.5, 32.8)])
    conj(st)

    st.step("pingjin", "The Pingjin Campaign", "November 1948 to January 1949", """The Pingjin Campaign lasted 64 days. The Communists brought 890,000 troops from the northeast against about 600,000 Nationalists and took Zhangjiakou, Tianjin with its port and the Dagu garrison, suffering heavy casualties. About 520,000 Nationalists were killed, wounded or captured in the campaign. In January 1949 Fu Zuoyi surrendered Beiping by negotiation, with no fighting. The defeat ended the Nationalists' ability to field a large force on the mainland.""",
            date=when(1948, 11, end=(1949, 1)), camera={"center": [116.0, 39.5], "zoom": 5.8},
            entities=[ent("Pingjin Campaign", "Q4348111", role="took Beijing and Tianjin"),
                      ent("Beijing", "Q956", role="Beiping, surrendered by negotiation")])
    st.state("beijing", active=True, state="captured", by="ccp")
    st.state("tianjin", active=True, state="captured", by="ccp")
    st.put("ccp-north", start=list(JINZHOU), at=list(TIANJIN), move="attack", via=[(119.5, 40.2), (118.0, 39.5)])
    conj(st)
    st.hide("ccp-east")

    st.step("yangtze", "Across the Yangtze", "April 1949", """The Communists took Taiyuan, the last Nationalist urban stronghold in the north, on 24 April after a siege of over six months. Stalin had urged Mao not to cross the Yangtze, but Mao refused and the Yangtze River Crossing Campaign opened on 21 April. Nanjing fell on 23 April. The Nationalist government moved to Guangzhou, then to Chongqing on 15 October, to Chengdu on 25 November and finally to Taiwan on 7 December. By late 1949 the People's Liberation Army was pursuing the remnants of the Nationalist forces southwards through southern China.""",
            date=when(1949, 4, end=(1949, 6)), camera={"center": [115.0, 33.5], "zoom": 4.4},
            entities=[ent("Yangtze River Crossing campaign", "Q15896860", role="broke the Nationalist line"),
                      ent("Taiyuan Campaign", "Q6122219", role="the last northern stronghold"),
                      ent("Nanjing", "Q16666", role="captured on 23 April"),
                      ent(*ROC, role="retreated south", show=True)])
    st.state("taiyuan", active=True, state="captured", by="ccp")
    st.state("nanjing", active=True, state="captured", by="ccp")
    st.state("ccp-area", active=True, area=hull(HARBIN, SHENYANG, BEIJING, TIANJIN, JINAN, XUZHOU, NANJING, TAIYUAN, YANAN, km=20))
    st.put("ccp-east", start=list(XUZHOU), at=list(NANJING), move="attack", via=YANGTZE[:1])
    conj(st)
    st.put("kmt-gov", start=list(NANJING), at=list(GUANGZHOU), move="retreat", via=KMT_GOV[1:-1])
    conj(st)

    st.step("guningtou", "A republic proclaimed, a landing repelled", "October to December 1949", """On 1 October 1949 Mao proclaimed the People's Republic of China, with its capital at Beijing. A Communist attempt to take Quemoy was beaten in the Battle of Guningtou, which began on 25 October; major fighting ended on 27 October and the battle officially closed on 28 October. The defeat halted the advance towards Taiwan. The Nationalist government went from Guangzhou to Chongqing and then Chengdu, and proclaimed Taipei its temporary capital in December. Most remaining resistance collapsed after the fall of Chengdu on 10 December, though some continued in the far south.""",
            date=when(1949, 10, end=(1949, 12)), camera={"center": [113.0, 28.0], "zoom": 4.6},
            entities=[ent(*PRC, role="proclaimed 1 October 1949", show=True),
                      ent(*ROC, role="withdrew to Taiwan", show=True),
                      ent("Battle of Guningtou", "Q699096", role="Quemoy landing repelled"),
                      ent("Kinmen County", "Q249870", role="Quemoy"),
                      ent("Chongqing", CHONGQING_Q, role="seat from 15 October")])
    st.hide("ccp-north")
    st.hide("ccp-east")
    st.state("guningtou-site", active=True)
    st.state("taipei", active=True, state="held", by="kmt")
    st.state("chengdu", active=True, state="captured", by="ccp")
    st.put("kmt-gov", start=list(GUANGZHOU), at=list(TAIPEI), move="retreat", via=[(110.0, 26.5), CHONGQING, CHENGDU])
    conj(st)

    st.step("hainan", "Hainan and the offshore islands", "1950", """The Communists' amphibious operations of 1950 had more success. They took Hainan Island in April 1950, the Wanshan Islands off Guangdong between May and August, and Zhoushan off Zhejiang in May. With Tibet also taken, the Communists held the whole mainland by late 1951, apart from Quemoy and Matsu. Remnant Nationalist troops left on the mainland fought a guerrilla war that the Communist side later put down in its campaigns against bandits and counter-revolutionaries.""",
            date=when(1950, 4, end=(1950, 5)), camera={"center": [114.0, 24.0], "zoom": 4.8},
            entities=[ent("Battle of Hainan Island", "Q6484605", role="April 1950 landing"),
                      ent(*PRC, role="completed the conquest of the mainland coast", show=True)])
    st.state("hainan-haikou", active=True, state="captured", by="ccp")
    st.state("zhoushan", active=True, state="captured", by="ccp")
    st.put("ccp-fleet", at=[110.28, 20.52])
    st.put("ccp-fleet", start=[110.28, 20.52], at=HAINAN_SEA[-1] and list(HAINAN_SEA[-1]), move="landing", via=HAINAN_SEA[1:-1])
    conj(st)

    st.step("aftermath", "Two states, scattered remnants", "1950 to 1987", """In Taiwan the Nationalist government rebuilt its army and party and carried out land reform between 1949 and 1953. About 2 million mainlanders went there with it. About 3,000 Nationalist soldiers under General Li Mi retreated into Burma and raided Yunnan with covert CIA support. After Burma appealed to the United Nations in 1953, about 6,000 soldiers were evacuated to Taiwan by the end of 1954, though thousands stayed. From 1951 to 1954 CIA-trained irregulars raided the coast from offshore islands. Formal planning for a mainland counteroffensive ended in 1972, and in 1987 Taiwan let veterans visit relatives on the mainland.""",
            date=when(1950, 6, end=(1987, 12)), camera={"center": [108.0, 24.0], "zoom": 4.2},
            entities=[ent("Taiwan", "Q865", role="the Nationalist refuge"),
                      ent(*PRC, role="governed the mainland", show=True)])
    st.state("li-mi-route", active=True, line=chain(LI_MI))
    st.put("kmt-burma", at=list(LI_MI[-1]))
    st.put("kmt-burma", start=list(LI_MI[0]), at=list(LI_MI[-1]), move="march", via=LI_MI[1:-1])
    conj(st)
    st.hide("kmt-gov")
    st.hide("ccp-fleet")

    features = [
        city("nanchang", NANCHANG, "Nanchang", name="Nanchang", kind="city"),
        city("guangzhou", GUANGZHOU, "Guangzhou", name="Guangzhou", qid="Q16572", kind="city"),
        city("ruijin", RUIJIN, "Ruijin", name="Ruijin", kind="town"),
        city("zunyi", ZUNYI, "Zunyi", name="Zunyi", kind="town"),
        city("wuqi", WUQI, "Wuqi", name="Wuqi", kind="town"),
        site("xian-site", XIAN, "Xi'an Incident, 1936", "Xi'an Incident", "Q244941"),
        city("yanan", YANAN, "Yan'an", name="Yan'an", kind="city"),
        city("chongqing", CHONGQING, "Chongqing", name="Chongqing", qid=CHONGQING_Q, kind="city"),
        city("shenyang", SHENYANG, "Shenyang", name="Shenyang", kind="city"),
        city("jinzhou", JINZHOU, "Jinzhou", name="Jinzhou", kind="city"),
        city("changchun", CHANGCHUN, "Changchun", name="Changchun", kind="city"),
        city("jinan", JINAN, "Jinan", name="Jinan", kind="city"),
        city("xuzhou", XUZHOU, "Xuzhou", name="Xuzhou", kind="city"),
        city("beijing", BEIJING, "Beiping", name="Beijing", qid="Q956", kind="city"),
        city("tianjin", TIANJIN, "Tianjin", name="Tianjin", kind="city"),
        city("taiyuan", TAIYUAN, "Taiyuan", name="Taiyuan", kind="city"),
        city("nanjing", NANJING, "Nanjing", name="Nanjing", qid="Q16666", kind="city"),
        city("chengdu", CHENGDU, "Chengdu", name="Chengdu", kind="city"),
        city("taipei", TAIPEI, "Taipei", name="Taipei", kind="city"),
        city("hainan-haikou", HAIKOU, "Haikou", name="Haikou", kind="port"),
        city("zhoushan", ZHOUSHAN, "Zhoushan", name="Zhoushan", kind="port"),
        site("dabie", DABIE, "Dabie Mountains", "Dabie Mountains", None),
        site("guningtou-site", KINMEN, "Battle of Guningtou, 1949", "Battle of Guningtou", "Q699096"),
        march("southern-march", "Nanchang force's march south, August 1927", chain(M1927), route_kind="campaign"),
        march("long-march", "Long March, 1934-35", chain(LM1, LM2), route_kind="campaign"),
        march("zhang-route", "Fourth Front Army's route", chain(ZHANG), route_kind="campaign"),
        march("li-mi-route", "Li Mi's retreat into Burma", chain(LI_MI), route_kind="campaign"),
        region("jiangxi-base", "extent", "Jiangxi Soviet area", hull(RUIJIN, GANZHOU, JIAN, GUANGCHANG, km=20), side="ccp"),
        region("yan-base", "extent", "Yan'an base area", hull(YANAN, ZICHANG, WUQI, HUINING, km=25), side="ccp"),
        region("ne-front", "front", "Northeast taken by 1948", hull(SHENYANG, CHANGCHUN, HARBIN, JINZHOU, km=25), side="ccp"),
        region("ccp-area", "extent", "Communist-held north and east, April 1949", hull(HARBIN, SHENYANG, BEIJING, TIANJIN, JINAN, XUZHOU, NANJING, TAIYUAN, YANAN, km=20), side="ccp"),
    ]
    for f in features:
        if f["id"] in ("southern-march", "long-march", "zhang-route", "li-mi-route", "jiangxi-base", "yan-base", "ne-front", "ccp-area", "dabie"):
            f["conjectural"] = True

    return st.doc(
        schema=3, slug="chinese-civil-war", kind="war",
        entity={"name": "Chinese Civil War", "wikidata": "Q179975"},
        title="The Chinese Civil War, 1927-1950", date_label="1927–1987", year=1927,
        period={"start": {"year": 1927, "month": 8}, "end": {"year": 1987, "month": 12}},
        camera={"center": [112.0, 33.0], "zoom": 3.9},
        intro="""The Chinese Civil War was fought between the Nationalist government of the Republic of China under the Kuomintang and the Chinese Communist Party. Fighting began on 1 August 1927 at Nanchang, after the Shanghai massacre broke the First United Front. It ran through ten years of campaigns in the south and the Long March to Shaanxi. It paused for the war against Japan from 1937, though clashes went on. Full war resumed in 1946, and in 1948 and 1949 the Communists won the northeast, the Huai valley and the Beijing-Tianjin area, crossed the Yangtze, and proclaimed the People's Republic on 1 October 1949. The Nationalist government retreated to Taiwan on 7 December 1949.""",
        outcome="Communist victory: the People's Republic took the mainland, and the Nationalist government held Taiwan and a few islands.",
        uncertainty="""The marches, the base areas, the Northeast front, the 1949 Communist area, the Hainan crossing and the army and government moves are reconstructed, not traced. Estimates of the Long March distance differ: Mao's 12,500 km, the 10,000 km of his poem of October 1935, over 9,000 km in 370 days in another account, and about 6,000 km by Ed Jocelyn and Andrew McEwen, who retraced the route in 2003. Sources differ on the start of the Pingjin Campaign (21 or 29 November 1948) and the start of the Yangtze crossing (20 or 21 April 1949). Figures for the Communist forces in 1945 vary: a main force of 1.2 million backed by a militia of 2 million in one account, 1.27 million men and 2.68 million militia in the autumn of 1945 in another. Communist losses in the Pingjin Campaign are given as 40,000 at Zhangjiakou alone in one account and 39,000 for the whole campaign, from PRC sources, in another. The Taiyuan toll of Nationalist officials who killed themselves is disputed: about 46 on mainland Chinese evidence, 120 to 130 in Nationalist records, 500 in the commemorative tradition. The Taiyuan casualty figures, more than 130,000 Nationalist defenders killed and 45,000 Communist soldiers dead, come from Communist records.""",
        legend=[{"swatch": "#dc2626", "label": "Communist forces and areas", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Nationalist forces", "style": "fill"},
                {"swatch": "#dc2626", "label": "Marches (reconstructed)", "style": "line"}],
        sources=[{"title": "Chinese Civil War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Chinese_Civil_War", "kind": "web"},
                 {"title": "Long March — Wikipedia", "url": "https://en.wikipedia.org/wiki/Long_March", "kind": "web"},
                 {"title": "Xi'an Incident — Wikipedia", "url": "https://en.wikipedia.org/wiki/Xi'an_Incident", "kind": "web"},
                 {"title": "Liaoshen campaign — Wikipedia", "url": "https://en.wikipedia.org/wiki/Liaoshen_campaign", "kind": "web"},
                 {"title": "Huaihai campaign — Wikipedia", "url": "https://en.wikipedia.org/wiki/Huaihai_campaign", "kind": "web"},
                 {"title": "Pingjin campaign — Wikipedia", "url": "https://en.wikipedia.org/wiki/Pingjin_campaign", "kind": "web"},
                 {"title": "Battle of Guningtou — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Guningtou", "kind": "web"}],
        sides=[{"id": "ccp", "name": "Chinese Communist Party", "color": "#dc2626", "polity": {"name": CCP[0], "wikidata": CCP[1]}},
               {"id": "kmt", "name": "Nationalist government", "color": "#1d4ed8", "polity": {"name": ROC[0], "wikidata": ROC[1]}},
               {"id": "ussr", "name": "Soviet Union", "color": "#6b7280", "polity": {"name": USSR[0], "wikidata": USSR[1]}}],
        units=[{"id": "ccp-main", "side": "ccp", "kind": "army", "label": "Red Army main force"},
               {"id": "gz-rising", "side": "ccp", "kind": "group", "label": "Guangzhou rising"},
               {"id": "kmt-main", "side": "kmt", "kind": "army", "label": "Nationalist armies"},
               {"id": "zhang-army", "side": "ccp", "kind": "army", "label": "Fourth Front Army"},
               {"id": "kmt-gov", "side": "kmt", "kind": "expedition", "label": "Nationalist government"},
               {"id": "soviet", "side": "ussr", "kind": "army", "label": "Soviet forces in Manchuria"},
               {"id": "kmt-ne", "side": "kmt", "kind": "army", "label": "Nationalist northern armies"},
               {"id": "ccp-ne", "side": "ccp", "kind": "army", "label": "Northeast army (Lin Biao)"},
               {"id": "ccp-east", "side": "ccp", "kind": "army", "label": "Communist eastern armies"},
               {"id": "ccp-north", "side": "ccp", "kind": "army", "label": "Pingjin forces"},
               {"id": "ccp-fleet", "side": "ccp", "kind": "fleet", "label": "Hainan landing force"},
               {"id": "kmt-burma", "side": "kmt", "kind": "group", "label": "Li Mi's troops"}],
        features=features,
    )
