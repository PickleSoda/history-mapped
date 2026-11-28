"""Taiping Rebellion, 1850-1864 — map story builder (schema 3, war).
Sources: Wikipedia 'Taiping Rebellion' and 'Northern Expedition (Taiping Rebellion)', read through `brief` and `research`.
Anchors: cities from OSM/Wikidata points; reconstructed: every march and expedition line, the Taiping territory hulls,
the retreat and destruction site of the northern army."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

# ── places (lon, lat) ──
JINTIAN = (110.07, 23.39)      # Guiping (Jintian), places
YONGAN = (110.52, 24.19)       # Yong'an, now Mengshan
QUANZHOU = (111.07, 25.93)
CHANGSHA = (112.97, 28.20)
YUEYANG = (113.12, 29.36)
WUHAN = (114.29, 30.58)        # Wuchang
JIUJIANG = (115.95, 29.67)
ANQING = (117.05, 30.53)
NANJING = (118.78, 32.04)
YANGZHOU = (119.41, 32.40)
PUKOU = (118.72, 32.12)        # conjectural point (opposite Nanjing)
CHUZHOU = (118.30, 32.30)      # conjectural
KAIFENG = (114.31, 34.80)
FAN = (115.50, 35.85)          # Fan County, approximate
HUAIQING = (112.94, 35.10)
SHANXI_TURN = (111.80, 35.70)  # conjectural
TIANJIN = (117.20, 39.08)
BEIJING = (116.40, 39.90)
JINGXIAN = (116.26, 37.69)
HANGZHOU = (120.21, 30.25)
SUZHOU = (120.62, 31.31)
CHANGZHOU = (119.97, 31.81)
SHANGHAI = (121.47, 31.23)
NINGBO = (121.55, 29.87)
CHENGDU = (104.06, 30.66)
NANCHANG = (115.90, 28.68)

MARCH1 = [JINTIAN, YONGAN, QUANZHOU]
MARCH2 = [QUANZHOU, (112.2, 27.2), CHANGSHA, YUEYANG, WUHAN]
MARCH3 = [WUHAN, JIUJIANG, ANQING, (118.0, 31.5), NANJING]
N1 = [YANGZHOU, PUKOU, CHUZHOU, (117.0, 33.0), (115.8, 33.9), FAN]
N2 = [FAN, (114.2, 35.6), HUAIQING]
N3 = [HUAIQING, SHANXI_TURN, (112.6, 37.0), (114.5, 38.0), JINGXIAN, TIANJIN]
N4 = [TIANJIN, (116.8, 38.0), (116.3, 37.0)]
E1 = [NANJING, CHANGZHOU, SUZHOU]
E2 = [SUZHOU, (121.0, 30.8), HANGZHOU, (121.0, 30.1), NINGBO]

TAIPING = ("Taiping Heavenly Kingdom", "Q3486676")
QING = ("Qing dynasty", "Q8733")


def build() -> dict:
    st = Story()

    st.step("jintian", "Jintian rising", "December 1850 – January 1851", """
        In Guangxi, local officials began persecuting the God Worshipping Society, founded by Feng Yunshan around the
        teaching of Hong Xiuquan, a Hakka who believed himself the younger brother of Jesus. After a small battle in late
        December 1850, a rebel army of about ten thousand organised by Feng Yunshan and Wei Changhui routed the Qing
        forces stationed at Jintian, in present Guiping, in early January 1851, and then turned back a reprisal by the
        Green Standard Army. On 11 January 1851 Hong proclaimed himself Heavenly King of the Heavenly Kingdom of Great
        Peace.""",
            date=when(1850, 12, end=(1851, 1)), camera={"center": [112.0, 26.0], "zoom": 5.2},
            entities=[ent(*TAIPING, role="proclaimed 11 January 1851", show=True),
                      ent(*QING, role="ruling dynasty", show=True),
                      ent("Hong Xiuquan", "Q334732", role="Heavenly King"),
                      ent("Feng Yunshan", "Q3068367", role="co-organiser")])
    st.put("taiping", start=list(JINTIAN), at=list(JINTIAN), label="Taiping host")
    st.put("qing-south", start=list(JINTIAN), at=[110.3, 23.0], label="Qing garrisons")
    st.state("jintian", active=True, state="held")

    st.step("north-march", "North into Hunan", "September 1851 – 1852", """
        Hard pressed by Qing forces closing in on them, the Taipings began marching north in September 1851. They pressed
        into Hunan along the Xiang River, besieged Changsha and occupied Yuezhou before reaching the Yangtze. Their way of
        conquest was to take major cities, hold them, and march out into the countryside around them to recruit local
        farmers. The sources give the order of the stages, not the day-by-day line, so the track drawn here joins the
        named cities by the river valleys.""",
            date=when(1851, 9, end=(1852, 11)), camera={"center": [112.5, 27.5], "zoom": 5.4},
            entities=[ent(*TAIPING, show=True), ent(*QING, show=True)])
    st.state("march", active=True, line=chain(MARCH1, MARCH2[:4]))
    st.put("taiping", at=list(YUEYANG), move="march", via=[QUANZHOU, (112.2, 27.2), CHANGSHA])
    conj(st)
    st.state("changsha", active=True, state="contested")
    st.hide("qing-south")
    st.state("yueyang", active=True, state="captured", by="taiping")

    st.step("wuchang", "Wuchang taken", "December 1852", """
        Reaching the Yangtze, the Taipings captured Wuchang, in Hubei, in December 1852. Estimates put their army at
        around 500,000 soldiers that year. At Wuchang the leadership decided to move east along the river, and for more
        than a decade Taiping armies would occupy and fight across much of the middle and lower Yangtze valley, where a
        small Taiping navy made up of captured boats worked the river and its tributaries.""",
            date=when(1852, 12), camera={"center": [114.5, 30.3], "zoom": 6.0},
            entities=[ent(*TAIPING, show=True)])
    st.state("march", line=chain(MARCH1, MARCH2))
    st.state("changsha", active=False)
    st.state("jintian", active=False)
    st.put("taiping", at=list(WUHAN), move="march", via=[YUEYANG])
    st.state("wuhan", active=True, state="captured", by="taiping")

    st.step("nanjing", "Down the Yangtze to Nanjing", "February – March 1853", """
        The host followed the river east. Anqing fell in February 1853, and on 19 March the Taipings seized Nanjing.
        Hong renamed it Tianjing, the heavenly capital. Holding the Manchus to be demons, the Taipings killed the city's
        Manchu men, then drove the Manchu women outside the city and burned them to death. For eleven years Nanjing would
        be the seat of the kingdom, and its fall would end the Taiping regime. The march in between is a reconstruction
        from the named cities along the river.""",
            date=when(1853, 2, end=(1853, 3)), camera={"center": [116.5, 31.3], "zoom": 5.6},
            entities=[ent(*TAIPING, show=True), ent("Nanjing", "Q16666", role="made capital, Tianjing")])
    st.state("march", line=chain(MARCH1, MARCH2, MARCH3))
    st.put("taiping", at=list(NANJING), move="march", via=[JIUJIANG, ANQING, (118.0, 31.5)])
    conj(st)
    st.state("anqing", active=True, state="captured", by="taiping")
    st.state("nanjing-c", active=True, state="captured", by="taiping")
    st.state("terr1853", active=True, area=hull(WUHAN, ANQING, NANJING, YANGZHOU, JIUJIANG, km=40))

    st.step("north-depart", "The Northern Expedition sets out", "May – June 1853", """
        Yang Xiuqing planned a pincer: one army would march on Beijing, then turn west to meet a second, the Western
        Expedition, sent against Sichuan. Under Lin Fengxiang and Li Kaifang the northern army left Yangzhou on 8 May 1853
        after breaking Qishan's lines. It crossed Anhui and Henan fast, with no garrisons or supply posts behind it and no
        sieges of strong towns. At the Yellow River the Qing had pulled the boats off the south bank, but boats were
        found at Fan County in late June.""",
            date=when(1853, 5, end=(1853, 6)), camera={"center": [117.0, 34.0], "zoom": 5.4},
            entities=[ent("Northern Expedition", "Q6140803", role="campaign", show=False),
                      ent("Qishan", "Q700481", role="Qing imperial commissioner"),
                      ent(*QING, show=True), ent(*TAIPING, show=True)])
    st.put("north", start=list(YANGZHOU), at=list(FAN), move="march", via=N1[1:-1], label="Northern Expedition")
    conj(st)
    st.state("north-route", active=True, line=chain(N1))

    st.step("huaiqing", "Stalled at Huaiqing", "July – autumn 1853", """
        Only thirty to forty thousand men got across the Yellow River before Qing troops arrived, and the army was split.
        Recruiting locals as it went, it swelled to seventy or eighty thousand by the time it reached Huaiqing in Henan.
        There it broke its own rule and besieged the city for about two months. The failure cost heavy losses and handed
        Beijing the time to organise. The rebels sometimes worked with Nian militias.""",
            date=when(1853, 7, end=(1853, 10)), camera={"center": [114.0, 35.5], "zoom": 6.0},
            entities=[ent("Nian Rebellion", "Q965649", role="occasional allies"),
                      ent(*TAIPING, show=True), ent(*QING, show=True)])
    st.put("north", at=list(HUAIQING), move="march", via=[(114.2, 35.6)])
    st.state("north-route", line=chain(N1, N2))
    st.state("huaiqing-c", active=True, state="contested")

    st.step("tianjin", "Toward Beijing, then Tianjin", "October 1853 – February 1854", """
        Leaving Huaiqing the army retreated west into Shanxi, then turned north again toward Zhili. The Manchu court
        was so sure Beijing would fall that it ordered tax revenue sent to Manchuria and called in troops from Manchuria
        and Mongolia. On 30 October, however, the rebels marched toward Tianjin instead of storming the capital.
        Reinforcements were expected by February, but the Taiping troops could not cope with the northern winter, and on
        5 February Li Kaifang ordered a retreat south. Qing generals even broke the dikes of the Grand Canal to flood the
        rebels.""",
            date=when(1853, 10, end=(1854, 2)), camera={"center": [115.5, 37.5], "zoom": 5.4},
            entities=[ent("Sengge Rinchen", "Q981183", role="Qing commander"),
                      ent("Beijing", "Q956", role="the objective"),
                      ent(*QING, show=True)])
    st.put("north", at=list(TIANJIN), move="march", via=N3[1:-1])
    conj(st)
    st.state("north-route", line=chain(N1, N2, N3))
    st.state("huaiqing-c", active=False)
    st.state("tianjin", active=True, state="held")

    st.step("north-end", "The northern army destroyed", "February 1854 – May 1855", """
        A relief army sent north from Anqing in early 1854 never reached the expedition, and the delay before Beijing had
        given the imperial army time to regroup and counterattack. By 31 March 1855 almost the whole force had been
        destroyed, and Li Kaifang and his chief officers were captured on 31 May 1855. The Wikipedia article gives about
        eight thousand Qing killed and twenty thousand elite Taiping troops annihilated. The concurrent Western
        Expedition achieved only limited success.""",
            date=when(1854, 2, end=(1855, 5)), camera={"center": [116.5, 37.5], "zoom": 5.6},
            entities=[ent("Li Kaifang", "Q6146941", role="expedition commander, captured 1855"),
                      ent(*QING, show=True)])
    st.put("north", at=list(N4[-1]), move="retreat", via=N4[1:-1])
    conj(st)
    st.state("north-route", line=chain(N1, N2, N3, N4))
    st.hide("north")

    st.step("tianjing-incident", "The Tianjing Incident", "1856", """
        The leaders in Nanjing turned on each other. Hong Xiuquan, withdrawn into written proclamations, distrusted Yang
        Xiuqing, who spoke as the voice of God. In the Tianjing Incident of 1856 Yang and his followers were killed by
        Wei Changhui and Qin Rigang on Hong's orders. Shi Dakai protested the bloodshed, and his family was killed
        in turn. Wei and Qin were then executed. Shi, given command of five Taiping armies merged into one, feared for
        his life, left the capital and headed west toward Sichuan. The internal conflict left the Taipings severely
        weakened.""",
            date=when(1856, 9), camera={"center": [116.0, 31.0], "zoom": 5.4},
            entities=[ent("Yang Xiuqing", "Q1050020", role="killed 1856"),
                      ent("Shi Dakai", "Q2033146", role="left the capital"),
                      ent("Wei Changhui", "Q3109831", role="killer of Yang, executed"),
                      ent(*TAIPING, show=True)])
    st.put("shi-dakai", start=list(NANJING), at=[111.5, 30.6], move="march", via=[ANQING, WUHAN], label="Shi Dakai's army")
    conj(st)
    st.state("tianjin", active=False)

    st.step("xiang", "Zeng Guofan's Xiang Army pushes back", "December 1856 – September 1858", """
        In Hunan the local irregular Xiang Army, raised and led by Zeng Guofan, became the main force fighting the
        Taipings for the Qing and slowly turned them back in the west. Qing forces retook Wuchang for the last time in
        December 1856, and the Xiang Army took Jiujiang in May 1858 and the rest of Jiangxi by September. Zeng bypassed
        the professional regular armies, recruiting his men from local villages and paying and drilling them well.""",
            date=when(1856, 12, end=(1858, 9)), camera={"center": [115.5, 30.0], "zoom": 5.8},
            entities=[ent("Zeng Guofan", "Q189512", role="Qing commander"),
                      ent("Xiang Army", "Q2862893", role="Qing militia"),
                      ent(*QING, show=True)])
    st.state("wuhan", state="captured", by="qing")
    st.state("yueyang", active=False)
    st.state("terr1853", area=hull(ANQING, NANJING, YANGZHOU, (117.5, 30.0), km=35))
    st.put("xiang", start=list(CHANGSHA), at=list(JIUJIANG), move="advance", via=[YUEYANG, WUHAN])
    conj(st)
    st.state("jiujiang", active=True, state="captured", by="qing")

    st.step("jiangnan", "The rich east: Suzhou and Hangzhou", "March – June 1860", """
        In 1859 Hong Rengan, Hong's cousin, joined the court and drew up an ambitious plan to widen the kingdom. The
        Taipings took Hangzhou on 19 March 1860. In May they routed the Qing forces that had besieged Nanjing since 1853,
        which opened the way into southern Jiangsu and Zhejiang, the wealthiest region of the empire: Changzhou fell on
        26 May and Suzhou on 2 June. While the Taipings were busy in Jiangsu, Zeng's forces moved down the Yangtze.""",
            date=when(1860, 3, end=(1860, 6)), camera={"center": [119.5, 30.8], "zoom": 6.0},
            entities=[ent("Hong Rengan", "Q709518", role="architect of the expansion"),
                      ent("Hangzhou", "Q4970", role="taken 19 March 1860"),
                      ent(*TAIPING, show=True)])
    st.put("taiping", start=list(NANJING), at=list(SUZHOU), move="march", via=[CHANGZHOU])
    st.state("east-route", active=True, line=chain(E1))
    conj(st)
    st.state("terr1860", active=True, area=hull(ANQING, NANJING, SUZHOU, HANGZHOU, (118.8, 30.4), km=35))
    st.state("suzhou", active=True, state="captured", by="taiping")
    st.state("hangzhou", active=True, state="captured", by="taiping")

    st.step("shanghai1861", "Shanghai, the foreign shield", "June 1861 – September 1862", """
        A Taiping attempt on Shanghai began in June 1861 and was repulsed after fifteen months by Qing troops with European
        officers under Frederick Townsend Ward. This force became the Ever Victorious Army, later commanded by Charles
        George Gordon. The European powers had stayed officially neutral. In late 1861 the rebels refused a British
        request not to attack Shanghai; according to the historian Prescott Clarke, that refusal and the Taiping
        occupation of Ningbo in December led to limited British and French intervention. Western help for the Qing was
        also driven by fear that a successful rebellion would make China strong enough to resist Western power.""",
            date=when(1861, 6, end=(1862, 9)), camera={"center": [121.0, 31.2], "zoom": 6.6},
            entities=[ent("Ever Victorious Army", "Q2571227", role="Qing force with foreign officers"),
                      ent("Frederick Townsend Ward", "Q1453038", role="commander"),
                      ent("Shanghai", "Q8686", role="treaty port"),
                      ent(*QING, show=True), ent(*TAIPING, show=True)])
    st.put("taiping", at=[121.0, 31.2], move="march", via=[(120.8, 31.3)])
    st.put("eva", start=list(SHANGHAI), at=list(SHANGHAI), label="Ever Victorious Army")
    st.state("shanghai", active=True, state="held")

    st.step("anqing", "Anqing falls", "September 1861", """
        Zeng Guofan's Xiang Army took Anqing on 5 September 1861, when troops under Zeng Guoquan breached the walls after
        a siege begun the year before. A naval blockade imposed by the Royal Navy had helped, cutting the rebels off from
        foreign merchants. Held by the Taipings since 1853, Anqing was their base for Anhui, Hubei and Hunan and gave
        access to the lower Yangtze down to Nanjing; Zeng made it his headquarters for the assault on the capital.
        Around the same time the Xianfeng Emperor died and the Tongzhi Emperor came to the throne.""",
            date=when(1861, 9), camera={"center": [117.5, 30.8], "zoom": 6.2},
            entities=[ent("Battle of Anqing", "Q10946696", role="Qing victory"),
                      ent("Zeng Guofan", "Q189512", role="Qing commander"),
                      ent(*QING, show=True)])
    st.put("xiang", at=list(ANQING), move="advance", via=[(116.55, 29.9)])
    st.state("anqing", state="captured", by="qing")

    st.step("eastern", "The Eastern Expedition", "December 1861 – May 1862", """
        Near the end of 1861 the Taipings launched a last Eastern Expedition. Ningbo fell easily on 9 December, and
        Hangzhou was besieged and captured on 31 December, as the Wikipedia article gives it. In January 1862 they
        surrounded Shanghai but could not take it. The Ever Victorious Army repulsed another attack in 1862 and helped
        defend treaty ports such as Ningbo, reclaimed on 10 May.""",
            date=when(1861, 12, end=(1862, 5)), camera={"center": [121.0, 30.6], "zoom": 6.4},
            entities=[ent("Ever Victorious Army", "Q2571227", role="defended the treaty ports"),
                      ent(*TAIPING, show=True), ent(*QING, show=True)])
    st.put("taiping", at=list(NINGBO), move="march", via=[(121.0, 30.8), HANGZHOU, (121.0, 30.1)])
    st.put("eva", at=list(NINGBO), move="advance", via=[(121.9, 30.4)])
    conj(st)
    st.state("east-route", line=chain(E1, E2))
    st.state("ningbo", active=True, state="captured", by="taiping")

    st.step("siege-nanjing", "Nanjing besieged", "May 1862 – June 1864", """
        In May 1862 the Xiang Army besieged Nanjing, and attempts by the numerically superior Taiping army to break the
        siege failed. Hong declared that God would defend the city while food ran low. In 1863 Shi Dakai surrendered to
        the Qing near the Sichuan capital, Chengdu, and was executed by slow slicing. The Qing forces, reorganised under
        Zeng Guofan, Zuo Zongtang and Li Hongzhang, who each led personally loyal soldiers, had re-established control in
        most areas by early 1864.""",
            date=when(1862, 5, end=(1864, 6)), camera={"center": [116.0, 31.0], "zoom": 5.0},
            entities=[ent("Li Hongzhang", "Q378517", role="Qing commander"),
                      ent("Zuo Zongtang", "Q230200", role="Qing commander"),
                      ent("Shi Dakai", "Q2033146", role="surrendered 1863"),
                      ent(*QING, show=True)])
    st.put("xiang", at=[118.9, 32.0], move="advance", via=[(118.0, 31.5)])
    st.put("taiping", at=list(NANJING), move="retreat", via=[(120.0, 31.8)])
    st.put("shi-dakai", at=list(CHENGDU), move="march", via=[(108.5, 30.0)])
    conj(st)
    st.state("terr1860", area=hull(NANJING, CHANGZHOU, (119.3, 31.0), km=25))
    st.state("nanjing-c", state="contested")
    st.state("ningbo", state="captured", by="qing")

    st.step("fall", "The fall of Tianjing", "June – October 1864", """
        Hong Xiuquan, poisoned by wild vegetables he ate as food ran out, perhaps meaning to kill himself, died in June
        1864 after a twenty-day illness. His fifteen-year-old eldest son Hong Tianguifu succeeded him. In July the
        imperial armies took Nanjing after street-by-street fighting in the Third Battle of Nanjing, and most Taiping
        princes were executed. On 1 August Zeng had Hong's body exhumed, dismembered and cremated, and its ashes fired
        from a cannon. Tianguifu escaped but was captured on 25 October and later executed. The remaining loyalists were
        pushed into the highlands; one of the last, Wang Haiyang, was beaten in Guangdong on 29 January 1866.""",
            date=when(1864, 6, end=(1864, 10)), camera={"center": [117.5, 31.5], "zoom": 5.4},
            entities=[ent("Hong Tianguifu", "Q707858", role="last Heavenly King"),
                      ent("Zeng Guofan", "Q189512", role="victor"),
                      ent(*QING, show=True), ent(*TAIPING, show=True)])
    st.put("xiang", at=list(NANJING), move="attack")
    st.state("nanjing-c", state="captured", by="qing")
    st.state("terr1860", active=False)
    st.state("suzhou", active=False)
    st.state("hangzhou", active=False)
    st.hide("taiping")
    st.hide("shi-dakai")

    features = [
        city("jintian", JINTIAN, "Jintian (Guiping)", name="Guiping", kind="town"),
        city("changsha", CHANGSHA, "Changsha", name="Changsha", kind="city"),
        city("yueyang", YUEYANG, "Yuezhou", name="Yueyang", kind="city"),
        city("wuhan", WUHAN, "Wuchang", name="Wuhan", qid="Q11746", kind="city"),
        city("anqing", ANQING, "Anqing", name="Anqing", kind="city"),
        city("nanjing-c", NANJING, "Nanjing (Tianjing)", name="Nanjing", qid="Q16666", kind="city"),
        city("huaiqing-c", HUAIQING, "Huaiqing", name="Huaiqing", kind="city"),
        city("tianjin", TIANJIN, "Tianjin", name="Tianjin", kind="port"),
        city("beijing", BEIJING, "Beijing", name="Beijing", qid="Q956", kind="city"),
        city("jiujiang", JIUJIANG, "Jiujiang", name="Jiujiang", kind="city"),
        city("suzhou", SUZHOU, "Suzhou", name="Suzhou", kind="city"),
        city("hangzhou", HANGZHOU, "Hangzhou", name="Hangzhou", qid="Q4970", kind="city"),
        city("shanghai", SHANGHAI, "Shanghai", name="Shanghai", qid="Q8686", kind="port"),
        city("ningbo", NINGBO, "Ningbo", name="Ningbo", kind="port"),
        march("march", "Taiping march Guangxi to Nanjing, 1851-53", chain(MARCH1, MARCH2, MARCH3), route_kind="campaign"),
        march("north-route", "Northern Expedition, 1853-55", chain(N1, N2, N3, N4), route_kind="campaign"),
        march("east-route", "Taiping advance into Jiangnan, 1860-61", chain(E1, E2), route_kind="campaign"),
        region("terr1853", "extent", "Taiping-held Yangtze valley, 1853", hull(WUHAN, ANQING, NANJING, YANGZHOU, JIUJIANG, km=40), side="taiping"),
        region("terr1860", "extent", "Taiping-held lands, 1860", hull(ANQING, NANJING, SUZHOU, HANGZHOU, (118.8, 30.4), km=35), side="taiping"),
    ]
    return st.doc(
        schema=3, slug="taiping-rebellion", kind="war",
        entity={"name": "Taiping Rebellion", "wikidata": "Q192408"},
        title="Taiping Rebellion, 1850-1864", date_label="1850–1864", year=1850,
        period={"start": {"year": 1850, "month": 12}, "end": {"year": 1864, "month": 10}},
        camera={"center": [113.5, 31.0], "zoom": 4.6},
        intro="""The Taiping Rebellion was a civil war in Qing China, fought from 1850 to 1864 between the dynasty and the
        Taiping Heavenly Kingdom, founded by Hong Xiuquan, a Hakka who after a series of visions proclaimed himself the
        younger brother of Jesus. A syncretic Christian movement from Guangxi
        grew into an army that marched north along the Xiang valley, took the Yangtze cities down to Nanjing in 1853, and
        governed a state of nearly thirty million people at its height. It sent an army north that turned toward Tianjin
        instead of storming Beijing and was destroyed, tore itself apart in 1856, and was ground down by provincial armies
        raised by Zeng Guofan and his colleagues. The most widely cited estimates put the dead at twenty to thirty
        million, and some analysts claim as many as a hundred million; either way it was the deadliest civil war in
        history. This replay follows the advance from Guangxi to Nanjing, the northern expedition, and the collapse.""",
        outcome="Qing victory. Nanjing fell in July 1864, ending the Taiping regime; remnant armies fought on, the last wiped out in 1871, and the victory came at great cost to the dynasty's economy and political stability.",
        uncertainty="""Every march line is a reconstruction joining the cities named in the sources; the sources give no day-by-day
        track, and the Northern Expedition's turns in Shanxi and Zhili and its destruction site are drawn from the order
        of the account, not from a known route; the source says only that the army marched towards Tianjin, so its
        farthest point is placed at the city. The Taiping territory hulls are approximate drawings, not borders. With
        no reliable census the death toll is speculative: the most widely cited estimates are 20 to 30 million, and some
        analysts claim up to 100 million. The main Wikipedia article places the fall of Hangzhou both in March 1860 and
        on 31 December 1861, which this story follows as two separate events, and dates the Taiping capture of Anqing to
        February 1853, where the Battle of Anqing article says June 1853. Fan County and the Pukou and Chuzhou points are
        approximate.""",
        legend=[{"swatch": "#b91c1c", "label": "Taiping marches (reconstructed)", "style": "line"},
                {"swatch": "#ef4444", "label": "Taiping-held land (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Qing and allied forces", "style": "dot"}],
        sources=[{"title": "Taiping Rebellion - Wikipedia", "url": "https://en.wikipedia.org/wiki/Taiping_Rebellion", "kind": "web"},
                 {"title": "Northern Expedition (Taiping Rebellion) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Northern_Expedition_(Taiping_Rebellion)", "kind": "web"},
                 {"title": "Battle of Anqing - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Anqing", "kind": "web"}],
        sides=[{"id": "taiping", "name": "Taiping Heavenly Kingdom", "color": "#b91c1c", "polity": {"name": TAIPING[0], "wikidata": TAIPING[1]}},
               {"id": "qing", "name": "Qing dynasty and allies", "color": "#1d4ed8", "polity": {"name": QING[0], "wikidata": QING[1]}}],
        units=[{"id": "taiping", "side": "taiping", "kind": "army", "label": "Taiping main host"},
               {"id": "north", "side": "taiping", "kind": "army", "label": "Northern Expedition"},
               {"id": "shi-dakai", "side": "taiping", "kind": "army", "label": "Shi Dakai's western army"},
               {"id": "qing-south", "side": "qing", "kind": "army", "label": "Qing garrisons"},
               {"id": "xiang", "side": "qing", "kind": "army", "label": "Xiang Army"},
               {"id": "eva", "side": "qing", "kind": "army", "label": "Ever Victorious Army"}],
        features=features,
    )
