"""Qin's unification of the Warring States and southward expansion, 230-206 BCE — map story builder (schema 3, expansion).
Sources: Wikipedia 'Qin dynasty', 'Qin's wars of unification', 'Qin Shi Huang', 'Chu (state)' and 'Lingqu', read through `brief` and `research`.
Anchors: Wikidata P625 for Luoyang, Xi'an, Chu, Wei, Qi, Qin (brief), the mausoleum, the Great Wall.
Reconstructed: all routes and the regions of conquered land (hulls around the named capitals), plus the
positions of Xinzheng, Handan, Ji, Shouchun, Xianyang, Guangzhou, Lingqu, Pingyuanjin, Shaqiu, Ordos (approximate modern locations)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

XIANYANG = (108.70, 34.33)
XINZHENG = (113.74, 34.40)
HANDAN = (114.48, 36.60)
JI = (116.40, 39.90)
DALIANG = (114.35, 34.80)
SHOUCHUN = (116.78, 32.58)
LINZI = (118.34, 36.87)
LUOYANG = (112.42, 34.66)
ORDOS = (109.5, 39.6)
LINGQU = (110.67, 25.62)
GUANGZHOU = (113.26, 23.13)
GUILIN = (110.29, 25.27)
SHAQIU = (115.0, 37.1)
PINGYUAN = (116.43, 37.17)
DAZE = (116.9, 33.4)
HENEI = (113.93, 35.30)
YI_RIVER = (115.45, 39.30)
CHU_BORDER = (114.5, 33.6)
CHEN = (114.88, 33.73)
PINGYU = (114.62, 32.96)

QIN = ("Qin (state)", "Q34756")
EMP = ("Qin dynasty", "Q7183")
HAN_S = ("Han (state)", "Q1574130")
ZHAO = ("Zhao", "Q197430")
YAN = ("Yan", "Q1055713")
WEI = ("Wei", "Q912052")
CHU = ("Chu", "Q504759")
QI = ("Qi", "Q837855")
ZHOU = ("Zhou dynasty", "Q35216")

E_HAN = [XIANYANG, (110.6, 35.0), (113.3, 35.1), XINZHENG]
E_ZHAO = [XINZHENG, HENEI, HANDAN]
E_YAN = [HANDAN, (114.9, 38.0), YI_RIVER, JI]
E_WEI = [XINZHENG, CHU_BORDER, DALIANG]
E_CHU = [DALIANG, CHEN, PINGYU, SHOUCHUN]
E_QI = [JI, (117.0, 38.2), LINZI]
N_ROUTE = [XIANYANG, (108.9, 36.5), (109.3, 38.0), ORDOS]
S_ROUTE1 = [XIANYANG, (111.0, 31.0), (110.5, 28.0), LINGQU]
S_ROUTE2 = [LINGQU, (112.3, 24.3), GUANGZHOU]
TOUR = [XIANYANG, (112.0, 34.8), (117.0, 35.3), (119.4, 35.5), PINGYUAN, SHAQIU]
RETURN = [SHAQIU, (112.0, 34.8), XIANYANG]


def build() -> dict:
    st = Story()
    st.step("han", "Han falls", "230 BCE",
            """The Warring States period had left seven major kingdoms, and Qin, in the west, had become the most powerful. The reforms of Shang Yang had strengthened it, and Fan Sui, prime minister from 266 BCE, pursued a policy of conquering the other states. In 230 BCE King Ying Zheng began the series of wars that would end the period, striking first at Han, the weakest of the seven and Qin's neighbour directly to the east. A Qin army under Neishi Teng moved south, crossed the Yellow River and took the Han capital, Xinzheng, within a year. King An of Han surrendered, and his lands became Qin's Yingchuan Commandery.""",
            date=when(-230), camera={"center": [112.5, 35.5], "zoom": 5.2},
            entities=[ent(*QIN, role="attacker", show=True), ent(*HAN_S, role="first victim", show=True),
                      ent("Qin's wars of unification", "Q2986801", role="the war")])
    st.state("conq", active=True, state="captured", by="qin", area=hull(XINZHENG, XIANYANG, LUOYANG, km=50))
    st.state("route", active=True, line=chain(E_HAN))
    st.state("xinzheng", active=True, state="captured", by="qin")
    st.put("qineast", start=list(XIANYANG), at=list(XINZHENG), move="march", via=E_HAN[1:-1])
    conj(st)

    st.step("zhao", "Zhao surrenders", "228 BCE",
            """Zhao lay to the north, and its general Li Mu had beaten Qin armies in 233 and 232 BCE. In 229 BCE three Qin armies, from Shangdi, Jingxing and Henei, converged on the Zhao capital Handan, but Li Mu held them to a stalemate. Qin agents then bribed the minister Guo Kai to accuse Li Mu of plotting, and King Qian had him arrested and executed. In 228 BCE Qin took Dongyang and, seven months later, occupied Handan and captured the king. His brother Prince Jia fled to Dai and ruled there as king until Qin took it in 222 BCE. The line on the map follows only the army from Henei.""",
            date=when(-228), camera={"center": [112.5, 36.0], "zoom": 5.2},
            entities=[ent(*QIN, show=True), ent(*ZHAO, role="surrendered", show=True),
                      ent("Li Mu", "Q714415", role="Zhao general")])
    st.state("conq", area=hull(XINZHENG, XIANYANG, LUOYANG, HANDAN, km=60))
    st.state("route", line=chain(E_HAN, E_ZHAO))
    st.state("handan", active=True, state="captured", by="qin")
    st.put("qineast", at=list(HANDAN), move="march", via=E_ZHAO[1:-1])
    conj(st)

    st.step("yan", "Yan in the far north", "226 BCE",
            """Yan, the northernmost state, came next. In 227 BCE its crown prince Dan had sent the assassin Jing Ke to kill the Qin king, and the attempt failed. In 226 BCE Ying Zheng used it as a casus belli: Wang Jian and Xin Sheng defeated Yan and its allies from Dai on the Yi River and took the Yan capital, Ji, in today's Beijing. King Xi and the prince fell back to the Liaodong Peninsula; pursued there, the king had Dan executed and sent his head to Qin, which bought three years of peace. Yan was finished only in 222 BCE, when Wang Ben and Li Xin captured King Xi.""",
            date=when(-226), entities=[ent(*QIN, show=True), ent(*YAN, role="capital taken", show=True),
                                       ent("Wang Jian", "Q706855", role="Qin general")])
    st.state("conq", area=hull(XINZHENG, XIANYANG, HANDAN, JI, km=60))
    st.state("route", line=chain(E_HAN, E_ZHAO, E_YAN))
    st.state("ji", active=True, state="captured", by="qin")
    st.put("qineast", at=list(JI), move="march", via=E_YAN[1:-1])
    conj(st)

    st.step("wei", "Daliang taken", "225 BCE",
            """In 225 BCE the Qin general Wang Ben first took more than ten cities on the northern border of Chu, to guard his flank, and then turned north against Wei. Its capital Daliang, near today's Kaifeng, stood among rivers and a canal behind a broad moat, so Wang Ben's men spent three months diverting the Yellow River and the Hong Canal to flood it. The article on the wars puts the dead at over 100,000, civilians among them. King Jia of Wei surrendered. Chu and Qi, and the Yan and Dai remnants in the north, were now all that was left. The approach on the map, from the Chu border, is a reconstruction.""",
            date=when(-225), entities=[ent(*QIN, show=True), ent(*WEI, role="conquered", show=True),
                                       ent("Wang Ben", "Q10417152", role="Qin general")])
    st.state("conq", area=hull(XINZHENG, XIANYANG, HANDAN, JI, DALIANG, km=60))
    st.state("routew", active=True, line=chain(E_WEI))
    st.state("daliang", active=True, state="captured", by="qin")
    st.hide("qineast")
    st.put("qinwc", start=list(XINZHENG), at=list(DALIANG), move="march", via=E_WEI[1:-1])
    conj(st)

    st.step("chu", "Chu surrenders", "223 BCE",
            """Against Chu, Ying Zheng first sent Li Xin and Meng Tian with 200,000 men; after early gains, most of Li Xin's army was destroyed by the Chu general Xiang Yan, helped by a revolt at Chen. The king then recalled Wang Jian and gave him the 600,000 troops he had asked for, by the wars article's account. In 224 BCE Wang Jian passed Chen, camped at Pingyu and held his ground against Chu attacks, then routed the retreating Chu army; Xiang Yan was killed. In 223 BCE Wang Jian took the Chu capital, Shouchun, and captured King Fuchu, and Chu was forced to surrender. The next year Wang Jian and Meng Wu moved on into the Wuyue region.""",
            date=when(-223), entities=[ent(*QIN, show=True), ent(*CHU, role="surrendered", show=True),
                                       ent("Wang Jian", "Q706855", role="Qin general")])
    st.state("conq", area=hull(XINZHENG, XIANYANG, HANDAN, JI, DALIANG, SHOUCHUN, (112.2, 30.4), km=60))
    st.state("routew", line=chain(E_WEI, E_CHU))
    st.state("shouchun", active=True, state="captured", by="qin")
    st.put("qinwc", at=list(SHOUCHUN), move="march", via=E_CHU[1:-1])
    conj(st)

    st.step("qi", "Qi, the last state", "221 BCE",
            """Qi, on the Shandong coast, was the last state standing; its chancellor Hou Sheng, bribed by Qin agents, had kept it from helping the others. In 221 BCE Qi hurried poorly equipped troops to its western border, but a Qin army under Li Xin avoided them and came down into Qi from the former Yan lands. Meeting little resistance, it appeared at the gates of the capital, Linzi, and King Tian Jian surrendered without a fight. The Qin dynasty article places Qin's deposing of the Zhou remnants at Luoyang between Chu's surrender and this campaign, although its own dates for the Zhou dynasty end in 256 BCE.""",
            date=when(-221), entities=[ent(*QIN, show=True), ent(*QI, role="last to fall", show=True),
                                       ent(*ZHOU, role="remnants deposed at Luoyang"),
                                       ent("Luoyang", "Q187136", role="Zhou seat")])
    st.state("conq", area=hull(XINZHENG, XIANYANG, HANDAN, JI, DALIANG, SHOUCHUN, LINZI, (112.2, 30.4), km=60))
    st.state("routeq", active=True, line=chain(E_QI))
    st.state("linzi", active=True, state="captured", by="qin")
    st.hide("qinwc")
    st.put("lixin", start=list(JI), at=list(LINZI), move="march", via=E_QI[1:-1])
    conj(st)

    st.step("emperor", "The First Emperor", "221 BCE",
            """With the conquests complete, Ying Zheng became the effective ruler of China. He took the title Shi Huangdi, First Emperor, combining the old titles of the Three Sovereigns and Five Emperors, and made Xianyang his capital. He assigned the conquered lands to officials chosen for the task rather than to royal kinsmen. He also ordered all weapons outside Qin hands confiscated and melted down, and the metal was enough for twelve large statues at the capital. The wars of unification became the Qin dynasty, the first imperial dynasty of China.""",
            date=when(-221, 12), entities=[ent(*EMP, role="the new empire", show=True),
                                          ent("Qin Shi Huang", "Q7192", role="First Emperor")])
    st.hide("lixin")
    st.state("capital", active=True)
    st.state("emp", active=True, state="held", by="qin", area=hull(XINZHENG, XIANYANG, HANDAN, JI, SHOUCHUN, LINZI, (112.2, 30.4), km=70))
    st.note(offset_pt(XIANYANG), "Xianyang, imperial capital", "label")

    st.step("ordos", "Meng Tian in the Ordos", "215 BCE",
            """On the northern frontier the Xiongnu of the Ordos Desert, to Qin's north-west, were barred from trading with the local Qin peasants and raided them instead. In retaliation the general Meng Tian led a campaign, and in 215 BCE the region was conquered and agriculture established there; the local peasants were discontented and later revolted. The article on the wars gives Meng Tian over 300,000 troops. The empire also joined older walls along its northern border into what would become the Great Wall. The route shown runs from Xianyang north to the Ordos and is a reconstruction.""",
            date=when(-215), camera={"center": [110.0, 36.5], "zoom": 5.0},
            entities=[ent(*EMP, show=True), ent("Meng Tian", "Q1151702", role="Qin general"),
                      ent("Great Wall of China", "Q12501", role="northern frontier works")])
    st.state("routen", active=True, line=chain(N_ROUTE))
    st.state("north", active=True, state="held", by="qin", area=hull(ORDOS, (108.0, 38.0), (111.0, 38.5), (110.0, 40.0), km=70))
    st.put("qinnorth", start=list(XIANYANG), at=list(ORDOS), move="march", via=N_ROUTE[1:-1])
    conj(st)

    st.step("south1", "Into Baiyue country", "214 BCE",
            """In 214 BCE, by the Qin dynasty article's figures, Qin Shi Huang held his northern border with about 100,000 men and sent 500,000 south against the Baiyue peoples. The army did not know the jungle terrain and was defeated by the southern tribes' guerrilla tactics, losing over 100,000 men. Even in defeat Qin built a canal to the south, which carried supplies and reinforcements for a second attack. The article on the emperor names it as the Lingqu, begun in 214 BCE to link the Xiang River, which flows to the Yangtze, with the Li River, which flows to the Pearl; the map marks it near today's Guilin. The march route is a reconstruction.""",
            date=when(-214), camera={"center": [111.0, 28.0], "zoom": 4.6},
            entities=[ent(*EMP, show=True)])
    st.state("routes", active=True, line=chain(S_ROUTE1))
    st.state("lingqu", active=True)
    st.hide("qinnorth")
    st.put("qinsouth", start=list(XIANYANG), at=list(LINGQU), move="march", via=S_ROUTE1[1:-1])
    conj(st)

    st.step("south2", "Guangzhou and the far south", "after 214 BCE",
            """Supplied by the canal, the second attack succeeded. Qin armies conquered the coastal lands around Guangzhou and took the territories the article calls Fuzhou and Guilin; they may have struck as far south as Hanoi, which the article gives only as a possibility. Qin Shi Huang then moved over 100,000 prisoners and exiles, by the article's figure, to colonise the new lands, and the article judges him extremely successful in extending his boundaries in the south. The second attack is not dated beyond following the first, and the shaded area, from Guilin to Guangzhou, is only a sketch of the gains.""",
            date=when(-214, 6, end=(-210, 1)), camera={"center": [110.5, 26.0], "zoom": 4.4},
            entities=[ent(*EMP, show=True)])
    st.state("routes", line=chain(S_ROUTE1, S_ROUTE2))
    st.state("south", active=True, state="held", by="qin", area=hull(GUILIN, GUANGZHOU, (108.5, 23.5), km=80))
    st.state("guangzhou", active=True, state="captured", by="qin")
    st.put("qinsouth", at=list(GUANGZHOU), move="march", via=S_ROUTE2[1:-1])
    conj(st)

    st.step("death", "The emperor dies", "210 BCE",
            """Partly because of three attempts on his life, Qin Shi Huang had become paranoid and obsessed with immortality. In 210 BCE, on a trip to the eastern frontiers to obtain an elixir of immortality, he died; the article on the emperor says he fell ill at Pingyuanjin and died at the palace in Shaqiu prefecture. The chief eunuch Zhao Gao and the prime minister Li Si hid the news until they had altered his will. Fusu, the eldest son, was meant to inherit; a forged order made him take his life, and another son, Huhai, took the throne as Qin Er Shi. The tour route on the map is conjectural.""",
            date=when(-210), camera={"center": [112.0, 35.5], "zoom": 5.0},
            entities=[ent(*EMP, show=True), ent("Qin Shi Huang", "Q7192", role="dies"),
                      ent("Zhao Gao", "Q197436", role="eunuch"), ent("Li Si", "Q152919", role="prime minister"),
                      ent("Qin Er Shi", "Q7196", role="second emperor"),
                      ent("Mausoleum of the First Qin Emperor", "Q910180", role="his tomb")])
    st.hide("qinsouth")
    st.state("routet", active=True, line=chain(TOUR, RETURN))
    st.put("emperor", start=list(XIANYANG), at=list(SHAQIU), move="march", via=TOUR[1:-1])
    conj(st)
    st.state("shaqiu", active=True)
    st.note(PINGYUAN, "Pingyuanjin: the emperor falls ill", "event")

    st.step("revolt", "Revolt across the empire", "209 BCE",
            """Qin Er Shi executed ministers and imperial princes, kept up huge building projects, enlarged the army and raised taxes, and men across China revolted and declared themselves kings of seized lands. In 209 BCE a Chu peasant, Chen Sheng, led the Dazexiang Uprising with Wu Guang and proclaimed himself King of Rising Chu. Qin crushed it, but other rebellions spread over the next three years, fed by regional differences that had persisted despite Qin's push for uniformity, and rebels set a new king on the throne of Chu. Li Si was tried and executed after a quarrel with Zhao Gao. The uprising's site on the map is approximate.""",
            date=when(-209), camera={"center": [113.0, 34.5], "zoom": 4.6},
            entities=[ent(*EMP, show=True), ent("Qin Er Shi", "Q7196", role="emperor"),
                      ent("Chen Sheng", "Q699882", role="rebel leader"),
                      ent("Chu", "Q504759", role="the old state the rebels revived")])
    st.state("revoltarea", active=True, state="contested", area=hull(DAZE, SHOUCHUN, DALIANG, (112.2, 30.4), km=100))
    st.state("daze", active=True, state="burning")
    st.hide("emperor")

    st.step("fall", "Xianyang surrenders", "207 BCE",
            """At court, the emperor blamed Zhao Gao for the rebellion, and Zhao answered with a conspiracy in which Qin Er Shi was cornered and forced to commit suicide. Ziying, a son of Fusu, took the throne, at once executed Zhao Gao, and tried to hold on by calling himself merely one king among the others. When Chu rebels under the lieutenant Liu Bang arrived at Xianyang in 207 BCE, Ziying surrendered. Liu spared him at first, but he was executed shortly afterwards by the Chu leader Xiang Yu. The rebels' route to Xianyang is conjectural.""",
            date=when(-207), camera={"center": [110.5, 34.5], "zoom": 5.4},
            entities=[ent(*EMP, show=True), ent("Ziying", "Q7203", role="last ruler"),
                      ent("Emperor Gaozu of Han", "Q7210", role="Liu Bang, the rebel leader"),
                      ent("Xiang Yu", "Q182266", role="Chu leader")])
    st.put("rebels", start=list(DALIANG), at=list(XIANYANG), move="march", via=[(111.5, 34.6), (110.0, 34.3)])
    conj(st)
    st.state("emp", state="contested", by="rebels")
    st.state("xianyang", active=True, state="captured", by="rebels")

    st.step("end", "The dynasty ends", "206 BCE",
            """In 206 BCE Xianyang was destroyed, which historians take as the end of the imperial Qin dynasty; the article on the wars says Xiang Yu's forces overran the city. The dynasty had lasted fourteen years with only two emperors, the shortest of any major Chinese dynasty. Its lands were split into the Eighteen Kingdoms, and the Chu-Han Contention between Xiang Yu and Liu Bang ended with Liu founding the Han dynasty in 202 BCE. The Han largely kept Qin's military and administrative practices, so Qin is credited with the imperial system that lasted in some form until 1911. Xianyang lay near modern Xi'an.""",
            date=when(-206), camera={"center": [108.9, 34.3], "zoom": 5.4},
            entities=[ent(*EMP, role="ended", show=True),
                      ent("Han Dynasty", "Q7209", role="successor", show=True),
                      ent("Xiang Yu", "Q182266", role="Chu leader"),
                      ent("Xi'an", "Q5826", role="modern city near Xianyang")])
    st.hide("rebels")
    st.state("emp", state="abandoned")
    st.state("xianyang", state="destroyed")

    features = [
        city("xinzheng", XINZHENG, "Xinzheng", name="Xinzheng", kind="city"),
        city("handan", HANDAN, "Handan", name="Handan", kind="city"),
        city("ji", JI, "Ji", name="Ji", kind="city"),
        city("daliang", DALIANG, "Daliang", name="Kaifeng", kind="city"),
        city("shouchun", SHOUCHUN, "Shouchun", name="Shouchun", kind="city"),
        city("linzi", LINZI, "Linzi", name="Linzi", kind="city"),
        city("capital", XIANYANG, "Xianyang", name="Xianyang", kind="city"),
        city("xianyang", XIANYANG, "Xianyang", name="Xianyang", kind="city"),
        city("guangzhou", GUANGZHOU, "Guangzhou", name="Guangzhou", kind="port"),
        city("lingqu", LINGQU, "Lingqu canal", name="Lingqu canal", kind="site"),
        city("shaqiu", SHAQIU, "Shaqiu, where Qin Shi Huang died", kind="site"),
        city("daze", DAZE, "Dazexiang, revolt of 209 BCE", kind="site"),
        march("route", "Qin against Han, Zhao and Yan, 230-226 BCE", chain(E_HAN), route_kind="campaign"),
        march("routew", "Qin against Wei and Chu, 225-223 BCE", chain(E_WEI), route_kind="campaign"),
        march("routeq", "Li Xin against Qi, 221 BCE", chain(E_QI), route_kind="campaign"),
        march("routen", "Meng Tian to the Ordos, 215 BCE", chain(N_ROUTE), route_kind="campaign"),
        march("routes", "Southern campaign, from 214 BCE", chain(S_ROUTE1), route_kind="campaign"),
        march("routet", "The last tour, 210 BCE", chain(TOUR), route_kind="road"),
        region("conq", "extent", "Qin and its conquests, 230-221 BCE", hull(XINZHENG, XIANYANG, km=50), side="qin"),
        region("emp", "extent", "Qin empire, 221 BCE", hull(XINZHENG, XIANYANG, km=50), side="qin"),
        region("north", "extent", "Ordos, 215 BCE", hull(ORDOS, km=40), side="qin"),
        region("south", "extent", "Southern lands, from 214 BCE", hull(GUANGZHOU, km=40), side="qin"),
        region("revoltarea", "front", "Revolt, 209 BCE", hull(DAZE, km=40), side="rebels"),
    ]
    return st.doc(
        schema=3, slug="qin-dynasty", kind="expansion",
        entity={"name": "Qin dynasty", "wikidata": "Q7183"},
        title="Qin: unification and the push south, 230-206 BCE", date_label="230-206 BCE", year=-230,
        period={"start": {"year": -230}, "end": {"year": -206}},
        camera={"center": [112.0, 33.0], "zoom": 4.2},
        intro="""In 230 BCE the western state of Qin, under King Ying Zheng, began a series of wars against the six other kingdoms of the Warring States period. Han, Zhao, Yan, Wei, Chu and Qi fell one after another, the last in 221 BCE, and Ying Zheng took the title of First Emperor. The new empire then pushed outward: north into the Ordos against the Xiongnu in 215 BCE, and south in 214 BCE against the Baiyue, with a great army and a canal for supply. After the emperor's death in 210 BCE the empire fell into revolt, and Ziying surrendered Xianyang to Liu Bang in 207 BCE. The story follows the conquests, the frontier campaigns and the collapse.""",
        outcome="""Qin ended the Warring States, created the first Chinese empire and extended it to the south, but it fell within fourteen years; the Han kept its institutions.""",
        uncertainty="""All routes (the campaigns against the six states, the Ordos, the southern march, the emperor's last tour and the rebels' advance) are reconstructed between named places, as are the shaded areas of land; the Zhao line shows only one of three armies. Xinzheng, Handan, Ji, Daliang, Shouchun, Linzi, Xianyang, Guangzhou, Lingqu, Pingyuanjin and Shaqiu are placed at modern equivalents, and the site of the Dazexiang Uprising is approximate. The two main articles differ: the Qin dynasty article has Ziying surrender in 207 BCE, gives the dynasty fourteen years and two emperors, and puts about 100,000 men on the northern border in 214 BCE; the article on the wars has the surrender in 206 BCE, fifteen years, Ziying as third emperor and over 300,000 men under Meng Tian in 215 BCE. The Qin dynasty article dates the Zhou dynasty's end to 256 BCE yet places Qin's deposing of its remnants at Luoyang between 223 and 221 BCE. Army sizes and death tolls are the articles' figures. The second southern campaign has no precise date, and Hanoi is only a possible limit.""",
        legend=[{"swatch": "#b91c1c", "label": "Qin campaigns (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Land held by Qin", "style": "fill"},
                {"swatch": "#2563eb", "label": "Rebels", "style": "fill"}],
        sources=[{"title": "Qin dynasty - Wikipedia", "url": "https://en.wikipedia.org/wiki/Qin_dynasty", "kind": "web"},
                 {"title": "Qin's wars of unification - Wikipedia", "url": "https://en.wikipedia.org/wiki/Qin%27s_wars_of_unification", "kind": "web"},
                 {"title": "Qin Shi Huang - Wikipedia", "url": "https://en.wikipedia.org/wiki/Qin_Shi_Huang", "kind": "web"},
                 {"title": "Chu (state) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Chu_(state)", "kind": "web"},
                 {"title": "Lingqu - Wikipedia", "url": "https://en.wikipedia.org/wiki/Lingqu", "kind": "web"}],
        sides=[{"id": "qin", "name": "Qin", "color": "#b91c1c", "polity": {"name": EMP[0], "wikidata": EMP[1]}},
               {"id": "rebels", "name": "Rebels (Chu)", "color": "#2563eb", "polity": {"name": "Chu (restored by the rebels)"}}],
        units=[{"id": "qineast", "side": "qin", "kind": "army", "label": "Qin armies: Han, Zhao, Yan"},
               {"id": "qinwc", "side": "qin", "kind": "army", "label": "Qin armies: Wei, Chu"},
               {"id": "lixin", "side": "qin", "kind": "army", "label": "Li Xin's army"},
               {"id": "qinnorth", "side": "qin", "kind": "army", "label": "Meng Tian's army"},
               {"id": "qinsouth", "side": "qin", "kind": "army", "label": "Southern army"},
               {"id": "emperor", "side": "qin", "kind": "expedition", "label": "Emperor's last tour"},
               {"id": "rebels", "side": "rebels", "kind": "army", "label": "Liu Bang's rebels"}],
        features=features,
    )


def offset_pt(p):
    return [p[0] + 0.0, p[1] - 0.8]
