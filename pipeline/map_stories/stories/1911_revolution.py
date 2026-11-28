"""1911 Revolution, Oct 1911 - Feb 1912 - map story builder (schema 3, war).
Sources: Wikipedia '1911 Revolution' (sections Wuchang Uprising, Nationwide uprisings, Reactions outside China proper,
Change of government, Establishment of the Republic of China), read through `brief` and `research`.
Anchors: city points from OSM/Wikidata via `places`; Wuchang Uprising P625.
Reconstructed: army movements, the growing 'provinces renouncing the Qing' regions, every route."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

WUCHANG = (114.306, 30.539)
HANKOU = (114.27, 30.60)
HANYANG = (114.213, 30.557)
CHANGSHA = (112.97, 28.20)
XIAN = (108.942, 34.261)
NANCHANG = (115.90, 28.68)
JIUJIANG = (115.947, 29.665)
TAIYUAN = (112.544, 37.87)
KUNMING = (102.717, 25.04)
SHANGHAI = (121.47, 31.231)
ZHENJIANG = (119.42, 32.19)
NANJING = (118.779, 32.044)
GUANGZHOU = (113.259, 23.129)
CHENGDU = (104.063, 30.66)
BEIJING = (116.391, 39.906)
LHASA = (91.117, 29.654)
URGA = (106.92, 47.92)
LANZHOU = (103.83, 36.05)
HANGZHOU = (120.2, 30.25)
FUZHOU = (119.292, 26.078)
GUIYANG = (106.709, 26.588)

QING = ("Qing dynasty", "Q8733")
ROC = ("Republic of China", "Q13426199")
BEIYANG = ("Beiyang Army", "Q1144627")
NEWARMY = ("New Army", "Q1186887")
TMH = ("Tongmenghui", "Q950326")
BOGD = ("Bogd Khanate of Mongolia", "Q2475921")

# Beiyang Army south "by rail" (Battle of Yangxia): waypoints on the Beijing-Hankou line
# (Baoding, Shijiazhuang, Zhengzhou, Xinyang via `places`), unlabelled.
MARCH_N = [BEIJING, (115.491, 38.858), (114.509, 38.043), (113.619, 34.747), (114.085, 32.146), HANKOU]
MARCH_MA = [LANZHOU, (105.7, 35.0), (107.5, 34.4)]
MARCH_UNITED = [ZHENJIANG, (119.0, 32.1), NANJING]


def spread(*pts, km: float = 120) -> list:
    """Approximate republican area: joined circles round the named cities, not one hull
    (a single hull would shade Qing-held Henan and, before November, Sichuan)."""
    return merge_rings(*[hull(p, km=km) for p in pts])


def build() -> dict:
    st = Story()

    st.step("wuchang", "The Wuchang Uprising", "10-11 October 1911",
            """Since the late summer, some Hubei New Army units had been sent to neighbouring Sichuan to put down the Railway Protection Movement. A bomb went off by accident among the conspirators on 9 October and the Viceroy Rui Cheng began to hunt them. Squad leader Xiong Bingkun and others refused to wait and rose at seven in the evening of 10 October. By the morning of the 11th the whole of Wuchang was in their hands, and that evening a Hubei military government was announced, with Li Yuanhong, a high-ranking officer reportedly forced into the post, as its governor.""",
            date=when(1911, 10, end=(1911, 10)),
            camera={"center": [114.3, 30.6], "zoom": 7.0},
            entities=[ent(*QING, role="ruling dynasty", show=True),
                      ent("Wuchang Uprising", "Q339291", role="the flashpoint"),
                      ent(*NEWARMY, role="the mutineers"),
                      ent("Li Yuanhong", "Q716136", role="first revolutionary governor")])
    st.state("wuchang", active=True, state="captured", by="r")
    st.put("wuchang-rev", at=list(WUCHANG))
    st.put("beiyang", at=list(BEIJING))

    st.step("hunan-shaanxi", "Changsha and Xi'an follow", "22-24 October 1911",
            """On 22 October the revolution spread on two fronts at once. In Hunan, Tongmenghui men and defecting New Army units took Changsha and killed the Qing general. In Shaanxi, the Tongmenghui and the Gelaohui secret society took Xi'an after two days of fighting. Its walled Manchu quarter was stormed and set on fire, and after it fell on 24 October the Manchus of the city were killed; estimates of the dead run from 10,000 to about 20,000.""",
            date=when(1911, 10, end=(1911, 10)),
            camera={"center": [111.0, 32.5], "zoom": 5.0},
            entities=[ent(*TMH, role="organised both risings"),
                      ent(*QING, show=True)])
    st.state("changsha", active=True, state="captured", by="r")
    st.state("xian", active=True, state="captured", by="r")
    st.state("rebel-area", active=True, area=spread(WUCHANG, CHANGSHA, XIAN))

    st.step("jiangxi-shanxi-yunnan", "Jiujiang, Taiyuan and Kunming", "23-31 October 1911",
            """Garrison after garrison turned. On 23 October Lin Sen and other Tongmenghui members in Jiangxi plotted a revolt of New Army units, a Qing naval fleet also rose against the state, and the Jiujiang Military Government was set up. On 26 October the Beiyang Army, brought south by rail, attacked the northern suburbs of Hankou. On 29 October Yan Xishan led a New Army rising in Taiyuan, where the Manchus and the Qing governor of Shanxi were killed. On 30 October Cai E, Li Genyuan and other officers rose in Yunnan, took Kunming the next day and chose Cai as military governor.""",
            date=when(1911, 10, end=(1911, 10)),
            camera={"center": [110.0, 32.0], "zoom": 4.6},
            entities=[ent("Cai E", "Q702808", role="Yunnan military governor"),
                      ent(*NEWARMY, role="the mutinous troops"),
                      ent(*BEIYANG, role="attacked Hankou")])
    st.state("jiujiang", active=True, state="captured", by="r")
    st.state("taiyuan", active=True, state="captured", by="r")
    st.state("kunming", active=True, state="captured", by="r")
    st.state("rebel-area", area=spread(WUCHANG, XIAN, TAIYUAN, KUNMING, JIUJIANG, CHANGSHA))
    st.put("beiyang", at=list(HANKOU), move="march", via=MARCH_N[1:-1])
    conj(st)

    st.step("qing-reaction", "Yuan Shikai becomes prime minister", "1-3 November 1911",
            """The Qing court answered in two ways. On 1 November it named Yuan Shikai, leader of the Beiyang Army, prime minister in place of Prince Qing. On 3 November, after a proposal from the constitutional monarchist Cen Chunxuan, it adopted the Nineteen Articles, turning the absolute monarchy into a constitutional one. Huang Xing even cabled Yuan on 9 November to invite him to join the republic. The changes came too late. In the field, Feng Guozhang had ordered Hankou razed, it burned for three days, and by 1 November the Beiyang Army held it.""",
            date=when(1911, 11, end=(1911, 11)),
            camera={"center": [115.0, 35.5], "zoom": 5.0},
            entities=[ent("Yuan Shikai", "Q210329", role="new prime minister"),
                      ent(*BEIYANG, role="took Hankou"),
                      ent("Puyi", "Q185152", role="child emperor"),
                      ent(*QING, show=True)])

    st.step("shanghai-jiangsu", "Shanghai and Jiangsu", "3-11 November 1911",
            """The lower Yangtze followed. On 3 November Tongmenghui and Guangfuhui members and merchants led by Chen Qimei, Song Jiaoren and others rose in Shanghai with help from local police and took the Jiangnan Workshop on the 4th; on 8 November Chen became military governor. On 5 November the Qing governor Cheng Dequan declared Jiangsu independent under gentry pressure. In Zhenjiang, from 7 November, revolutionaries sacked the Manchu quarter and General Zaimu killed himself. On 11 November a united army under Xu Shaozhen formed there, aimed at Nanjing.""",
            date=when(1911, 11, end=(1911, 11)),
            camera={"center": [119.8, 31.4], "zoom": 6.2},
            entities=[ent("Chen Qimei", "Q715393", role="Shanghai military governor"),
                      ent("Song Jiaoren", "Q532587", role="Tongmenghui leader"),
                      ent(*TMH)])
    st.state("shanghai", active=True, state="captured", by="r")
    st.state("zhenjiang", active=True, state="captured", by="r")
    st.state("rebel-area", area=spread(WUCHANG, XIAN, TAIYUAN, KUNMING, JIUJIANG, CHANGSHA, SHANGHAI, ZHENJIANG, HANGZHOU))
    st.put("united", at=list(ZHENJIANG))

    st.step("guangdong", "Guangdong declares independence", "8-9 November 1911",
            """In the far south, near the end of October, the Tongmenghui's Chen Jiongming and others raised local militias in Huazhou, Nanhai, Sunde and Sanshui. On 8 November Hu Hanmin persuaded Generals Li Zhun and Long Jiguang of the Guangdong Navy to back the revolution, and the Qing viceroy Zhang Mingqi had to negotiate with local representatives. On 9 November Guangdong declared independence and elected Hu Hanmin and Chen Jiongming chief and vice-governor; Chen also captured Huizhou. Whether the European colonies of Hong Kong and Macau would pass to the new government was not yet known.""",
            date=when(1911, 11, end=(1911, 11)),
            camera={"center": [112.0, 25.0], "zoom": 5.2},
            entities=[ent("Hu Hanmin", "Q709979", role="Guangdong chief governor"),
                      ent(*TMH)])
    st.state("guangzhou", active=True, state="captured", by="r")
    st.state("rebel-area", area=spread(WUCHANG, XIAN, TAIYUAN, KUNMING, JIUJIANG, CHANGSHA, SHANGHAI, ZHENJIANG, HANGZHOU,
                                       GUANGZHOU))

    st.step("sichuan", "Sichuan breaks away", "21-27 November 1911",
            """Sichuan, home of the railway protests that had drawn Hubei's troops west, broke away in late November. On 21 November Guang'an organised the Great Han Shu Northern Military Government. On 22 November Chengdu and Sichuan declared independence, and by the 27th the Great Han Sichuan Military Government stood, headed by Pu Dianzun. Duanfang, the railway superintendent and banner officer who had led New Army troops against the protests, was also killed.""",
            date=when(1911, 11, end=(1911, 11)),
            camera={"center": [106.0, 30.5], "zoom": 5.4},
            entities=[ent("Chengdu", "Q30002", role="provincial capital")])
    st.state("chengdu", active=True, state="captured", by="r")
    st.state("rebel-area", area=spread(WUCHANG, XIAN, TAIYUAN, KUNMING, JIUJIANG, CHANGSHA, SHANGHAI, ZHENJIANG, HANGZHOU,
                                       GUANGZHOU, FUZHOU, CHENGDU))

    st.step("nanjing", "Hanyang lost, Nanjing won", "21 November - 3 December 1911",
            """Fortunes split. Around Wuhan the Beiyang Army, in Hankou since 1 November, crossed the Han River into Hanyang, and on 27 November, after a week of house-to-house fighting, the revolutionaries gave it up. For safety, their delegates met on 30 November in the British Concession at Hankou. In the east, Xu Shaozhen's united army took the Wulongshan, Mufushan and Yuhuatai strongholds between 24 November and 1 December and entered Nanjing on 2 December. Troops under Su Liangbi massacred Manchus there on the 3rd, and he was arrested. Nanjing was chosen as seat of the provisional government.""",
            date=when(1911, 11, end=(1911, 12)),
            camera={"center": [116.5, 31.5], "zoom": 5.6},
            entities=[ent(*BEIYANG, role="took Hanyang"),
                      ent(*TMH)])
    st.state("nanjing", active=True, state="captured", by="r")
    st.state("hanyang", active=True, state="captured", by="q")
    st.put("united", at=list(NANJING), move="attack", via=[(119.1, 32.1)])
    st.put("wuchang-rev", at=list(WUCHANG), state="wavering")

    st.step("conference", "North-South Conference", "18 December 1911",
            """On 1 December Yuan Shikai agreed a cease-fire and began talks with the revolutionaries in Hankou, and the reluctance of foreign financiers to back either side helped bring both to the table. On 18 December the North-South Conference opened in Shanghai, with Tang Shaoyi for Yuan and Wu Tingfang for the revolutionaries; six foreign powers intervened, and the businessman Edward Selby Little acted as go-between. The outline agreed was that Yuan would force the emperor to abdicate and the southern provinces would accept him as president. Sun Yat-sen, weighing the risk that the republic might lose a civil war or face foreign invasion, agreed.""",
            date=when(1911, 12, end=(1911, 12)),
            camera={"center": [118.0, 33.5], "zoom": 5.0},
            entities=[ent("Yuan Shikai", "Q210329", role="sent Tang Shaoyi to negotiate"),
                      ent("Wu Tingfang", "Q696704", role="southern delegate"),
                      ent("Sun Yat-sen", "Q8573", role="revolutionary leader")])
    st.put("beiyang", state="ready")
    st.state("shanghai", state="held")

    st.step("frontier", "Tibet and Mongolia", "December 1911",
            """The fall of the Qing loosened its hold on the frontier. Zhao Erfeng, who had campaigned across Kham and served as an amban in Tibet, and was viceroy of Sichuan in 1911, was captured and beheaded in Sichuan by republican revolutionaries in December 1911. By the end of 1912 the last Qing troops had been forced out of Tibet through India, and the 13th Dalai Lama, back in January 1913, told the new government he wanted no Chinese rank and was taking up the leadership of Tibet. In Outer Mongolia, whose independence Russia broadly supported, the Bogd Khan became ruler of the Bogd Khanate on 29 December 1911.""",
            date=when(1911, 12, end=(1911, 12)),
            camera={"center": [100.0, 38.0], "zoom": 3.4},
            entities=[ent("Zhao Erfeng", "Q197432", role="viceroy of Sichuan in 1911"),
                      ent(*BOGD, role="Bogd Khan became ruler", show=True),
                      ent(*QING, show=True)])
    st.state("lhasa", active=True)
    st.state("urga", active=True, state="founded")
    st.state("mongol-area", active=True, area=hull(URGA, (100.0, 49.5), (112.0, 49.0), (108.0, 44.5), km=60))
    st.note(offset(CHENGDU, north=-45_000), "Zhao Erfeng beheaded, Dec 1911", "death", conjectural=True)

    st.step("republic", "Sun Yat-sen and the new republic", "29 December 1911 - 1 January 1912",
            """On 29 December Sun Yat-sen was elected first provisional president, and 1 January 1912 was fixed as the first day of year one of the Republic of China. On 3 January the delegates recommended Li Yuanhong as provisional vice-president. The assembly settled the flag by compromise: five horizontal stripes for Han, Manchus, Mongols, Muslims and Tibetans, the Five Races Under One Union. The republic now held Nanjing, but Beijing and the Beiyang Army, still loyal to a Qing court, lay outside its control.""",
            date=when(1911, 12, end=(1912, 1)),
            camera={"center": [117.0, 34.0], "zoom": 4.6},
            entities=[ent(*ROC, role="proclaimed 1 January 1912", show=True),
                      ent("Sun Yat-sen", "Q8573", role="provisional president"),
                      ent("Li Yuanhong", "Q716136", role="vice-president"),
                      ent(*QING, show=True)])
    st.state("nanjing", state="held", by="r")

    st.step("donghuamen", "The Donghuamen bomb", "16 January 1912",
            """Yuan Shikai was now the key to a settlement, and also a target. On 16 January 1912, as he was returning to his residence, he was ambushed in Beijing by a bomb attack organised by the Tongmenghui at Donghuamen, with eighteen revolutionaries taking part. About ten guards died, but Yuan himself was not seriously injured. The next day he sent a message to the revolutionaries pledging his loyalty and asking them to organise no more attempts on his life.""",
            date=when(1912, 1, end=(1912, 1)),
            camera={"center": [116.4, 39.9], "zoom": 7.0},
            entities=[ent("Yuan Shikai", "Q210329", role="target of the attack"),
                      ent(*TMH, role="organised the attack")])
    st.state("donghuamen", active=True)

    st.step("abdication", "The emperor abdicates", "20 January - 15 February 1912",
            """The abdication was prepared in January. On 20 January Wu Tingfang delivered the edict of abdication to Yuan, and on 22 January Sun announced he would resign in Yuan's favour if Yuan supported the abdication. Yuan pressed Empress Dowager Longyu, who on 3 February gave him full authority to negotiate. On 12 February the six-year-old Puyi and Longyu accepted Yuan's terms, ending over two thousand years of imperial rule. In the north-west, news of it reached Ma Anliang's Gansu Hui troops, sent by the Qing against revolutionary Shaanxi, before they attacked Xi'an, and Ma went over to the republic. On 14 February the Provisional Senate voted 20 to 5 for Beijing as capital, then 19 to 6 for Nanjing the next day.""",
            date=when(1912, 1, end=(1912, 2)),
            camera={"center": [116.5, 36.0], "zoom": 5.0},
            entities=[ent("Empress Dowager Longyu", "Q1370907", role="accepted the abdication terms"),
                      ent("Puyi", "Q185152", role="the last emperor"),
                      ent("Yuan Shikai", "Q210329", role="future president"),
                      ent("Ma Anliang", "Q9026427", role="Qing general in Gansu, halted"),
                      ent(*ROC, show=True)])
    st.state("beijing", active=True)
    st.put("ma", at=list(MARCH_MA[-1]), move="march", via=MARCH_MA[1:-1], start=list(LANZHOU))
    conj(st)
    st.hide("united")

    features = [
        site("wuchang", WUCHANG, "Wuchang", "Wuchang Uprising, 10 October 1911", "Q339291"),
        city("hanyang", HANYANG, "Hanyang", name="Hanyang", kind="city"),
        city("changsha", CHANGSHA, "Changsha", name="Changsha", kind="city"),
        city("xian", XIAN, "Xi'an", name="Xi'an", kind="city"),
        city("jiujiang", JIUJIANG, "Jiujiang", name="Jiujiang", kind="city"),
        city("taiyuan", TAIYUAN, "Taiyuan", name="Taiyuan", kind="city"),
        city("kunming", KUNMING, "Kunming", name="Kunming", kind="city"),
        city("shanghai", SHANGHAI, "Shanghai", name="Shanghai", kind="port"),
        city("zhenjiang", ZHENJIANG, "Zhenjiang", name="Zhenjiang", kind="city"),
        city("guangzhou", GUANGZHOU, "Guangzhou", name="Guangzhou", kind="port"),
        city("chengdu", CHENGDU, "Chengdu", name="Chengdu", qid="Q30002", kind="city"),
        city("nanjing", NANJING, "Nanjing", name="Nanjing", kind="city"),
        city("beijing", BEIJING, "Beijing", name="Beijing", kind="city"),
        city("lhasa", LHASA, "Lhasa", name="Lhasa", kind="city"),
        city("urga", URGA, "Urga", name="Urga", kind="city"),
        site("donghuamen", (116.41, 39.91), "Donghuamen, Beijing", "Donghuamen bombing, 16 January 1912", None) if False else
        city("donghuamen", (116.41, 39.91), "Donghuamen", name="Donghuamen", kind="site"),
        march("beiyang-route", "Beiyang Army south by rail, Oct 1911 (reconstructed)", chain(MARCH_N), route_kind="campaign"),
        march("united-route", "United army to Nanjing", chain(MARCH_UNITED), route_kind="campaign"),
        region("rebel-area", "spread", "Provinces renouncing the Qing (approximate)",
               spread(WUCHANG), side="r", conjectural=True),
        region("mongol-area", "extent", "Bogd Khanate (approximate)", hull(URGA, (100.0, 49.5), km=60), side="r", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="1911-revolution", kind="war",
        entity={"name": "1911 Revolution", "wikidata": "Q190517"},
        title="The 1911 Revolution, October 1911 - February 1912", date_label="1911-1912", year=1911,
        period={"start": {"year": 1911, "month": 10}, "end": {"year": 1912, "month": 2}},
        camera={"center": [112.0, 33.0], "zoom": 4.0},
        intro="""On 10 October 1911 New Army soldiers in Wuchang rose against the Qing dynasty, the last imperial house of China. Within weeks, province after province renounced the court: Hunan, Shaanxi, Jiangxi, Shanxi and Yunnan in October, Shanghai, Jiangsu and Guangdong in November, Sichuan late that month. The Qing recalled Yuan Shikai, whose Beiyang Army retook Hankou and Hanyang, but the revolutionaries took Nanjing on 2 December. Rather than a long civil war, both sides negotiated. Sun Yat-sen was elected provisional president and the Republic of China began on 1 January 1912, but it was Yuan who brought the six-year-old Puyi to abdicate on 12 February 1912. The story follows the risings, the war around Wuhan and Nanjing, and the bargain that ended the empire.""",
        outcome="The Qing dynasty fell on 12 February 1912 and the Republic of China replaced it, with Yuan Shikai set to take power in Beijing.",
        uncertainty="""The army movements (the Beiyang advance south by rail, Ma Anliang's column, the united army's approach to Nanjing) are reconstructed from the dated events. Ma's march is not dated in the sources: its start at Lanzhou is assumed, and it is drawn only in the last step, when news of the abdication stopped it. The shaded areas of provinces that renounced the Qing are joined circles round the named cities, plus Hangzhou (Zhejiang, 4 November) and Fuzhou (Fujian, 11 November), not real borders; the Mongolian area is likewise approximate. The 1911 Revolution article says Wuchang and Hanyang fell back to the Qing by 28 November; the Battle of Yangxia article, followed here, has Hankou taken by 1 November and Hanyang on 27 November, with Wuchang still held. Estimates of the Manchus killed at Xi'an run from 10,000 to about 20,000. Where Zhao Erfeng was killed is not stated beyond Sichuan; the marker near Chengdu is a rough placement.""",
        legend=[{"swatch": "#dc2626", "label": "Provinces turned republican (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Qing and Beiyang movements (reconstructed)", "style": "line"}],
        sources=[{"title": "1911 Revolution - Wikipedia", "url": "https://en.wikipedia.org/wiki/1911_Revolution", "kind": "web"},
                 {"title": "Battle of Yangxia - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Yangxia", "kind": "web"},
                 {"title": "Zhao Erfeng - Wikipedia", "url": "https://en.wikipedia.org/wiki/Zhao_Erfeng", "kind": "web"},
                 {"title": "Ma Anliang - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ma_Anliang", "kind": "web"},
                 {"title": "Li Yuanhong - Wikipedia", "url": "https://en.wikipedia.org/wiki/Li_Yuanhong", "kind": "web"}],
        sides=[{"id": "q", "name": "Qing court", "color": "#1d4ed8", "polity": {"name": QING[0], "wikidata": QING[1]}},
               {"id": "r", "name": "Revolutionaries", "color": "#dc2626", "polity": {"name": ROC[0], "wikidata": ROC[1]}}],
        units=[{"id": "wuchang-rev", "side": "r", "kind": "army", "label": "Wuchang rebels"},
               {"id": "beiyang", "side": "q", "kind": "army", "label": "Beiyang Army"},
               {"id": "ma", "side": "q", "kind": "army", "label": "Ma Anliang's Gansu troops"},
               {"id": "united", "side": "r", "kind": "army", "label": "United army (Xu Shaozhen)"}],
        features=features,
    )
