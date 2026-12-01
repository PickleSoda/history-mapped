"""First Sino-Japanese War, 1894-1895 - map story builder (schema 3, war).
Sources: the Wikipedia article on the war (Background, Opening troop movements, Sinking of the Kowshing, Fighting in
southern Korea, Battle of Pyongyang, Defeat of the Beiyang fleet, Invasion of Manchuria, Fall of Lushunkou, Fall of
Weihaiwei, Advance in Manchuria and peace talks, Pescadores, Treaty of Shimonoseki, Japanese invasion of Taiwan) and the
articles on the battles of Pungdo, Seonghwan, the Yalu River, Jiuliancheng and Weihaiwei, read through brief and research.
Anchors: battle sites from their P625; cities from OSM-derived points. Reconstructed: every army and fleet route, the
Kabayama landing point, the Japanese approach to Weihaiwei, the area held by Japan after each phase.

SUPPORT:
korea-crisis: First Sino-Japanese War > lead; Prelude to the war; Opening troop movements
kowshing: First Sino-Japanese War > Sinking of the Kowshing; Battle of Pungdo > lead
seonghwan: First Sino-Japanese War > Fighting in southern Korea; Declaration of War; Battle of Seonghwan > lead
pyongyang: First Sino-Japanese War > Battle of Pyongyang
yalu: First Sino-Japanese War > Defeat of the Beiyang fleet; Battle of the Yalu River (1894) > lead
yalu-crossing: First Sino-Japanese War > Invasion of Manchuria; Battle of Jiuliancheng > lead
port-arthur: First Sino-Japanese War > Fall of Lushunkou; Invasion of Manchuria
liaodong-winter: First Sino-Japanese War > Fall of Lushunkou; Advance in Manchuria and peace talks
weihaiwei: First Sino-Japanese War > Fall of Weihaiwei; Battle of Weihaiwei > lead
manchuria-peace: First Sino-Japanese War > Advance in Manchuria and peace talks
pescadores: First Sino-Japanese War > Occupation of the Pescadores Islands
shimonoseki: First Sino-Japanese War > Treaty of Shimonoseki; Aftermath > In Europe
taiwan: First Sino-Japanese War > Japanese invasion of Taiwan
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

SEOUL = (126.99, 37.56)
INCHEON = (126.705, 37.456)
ASAN = (127.003, 36.790)
PYONGYANG = (125.753, 39.020)
UIJU = (124.52, 40.196)
FENGHUANG = (124.07, 40.457)
HAICHENG = (122.748, 40.852)
YINGKOU = (122.232, 40.665)
SHENYANG = (123.428, 41.803)
DALIAN = (121.61, 38.913)
PORT_ARTHUR = (121.28, 38.835)
WEIHAIWEI = (122.171, 37.497)
MAGONG = (119.578, 23.566)
KEELUNG = (121.745, 25.132)
TAIPEI = (121.564, 25.038)
TAINAN = (120.185, 22.991)
SASEBO = (129.715, 33.18)
HIROSHIMA = (132.452, 34.392)
SHIMONOSEKI = (130.942, 33.958)
PUNGDO = (126.583, 37.097)
SEONGHWAN = (127.121, 36.910)
YALU_BATTLE = (123.126, 39.214)
JIULIANCHENG = (124.448, 40.172)
TIANJIN = (117.196, 39.084)

QING = ("Qing dynasty", "Q8733")
JAPAN = ("Empire of Japan", "Q188712")

# Reconstructed waypoints
J_SEA_KOREA = [SASEBO, (129.45, 34.3), (128.3, 34.2), (126.2, 34.3), (125.6, 35.6), (126.1, 36.7), (126.4, 37.35), INCHEON]
J_MARCH_PY = [SEOUL, (126.6, 38.0), (125.9, 38.6), PYONGYANG]
J_MARCH_YALU = [PYONGYANG, (125.2, 39.8), UIJU, (124.45, 40.15)]
J_MARCH_FENG = [(124.45, 40.15), FENGHUANG]
J_SEA2 = [HIROSHIMA, (132.35, 33.85), (131.8, 33.75), (131.2, 33.95), SHIMONOSEKI, (129.9, 34.4), (128.3, 34.2), (126.2, 34.3), (125.6, 35.6), (125.0, 37.0), (124.6, 38.4), (123.0, 38.9), (121.7, 38.7)]
J_SEA_WEIHAI = [PORT_ARTHUR, (121.2, 38.6), (121.9, 38.0), (122.9, 37.6), (122.8, 37.2)]
J_MARCH_WEIHAI = [(122.8, 37.2), (122.4, 37.3), WEIHAIWEI]
J_MARCH_MANCH = [FENGHUANG, (123.2, 40.55), HAICHENG, YINGKOU]
J_SEA_PESC = [SASEBO, (129.35, 32.6), (127.6, 29.8), (124.5, 26.5), (121.8, 25.9), (120.4, 25.0), (119.8, 24.1), MAGONG]
J_SEA_TAIWAN = [(122.4, 25.6), (122.05, 25.2)]
J_LAND_TAIWAN = [(122.05, 25.2), KEELUNG, TAIPEI, (121.0, 24.6), (120.7, 24.1), (120.45, 23.5), TAINAN]
Q_SEA = [DALIAN, (122.3, 38.8), (123.0, 39.0), YALU_BATTLE]
Q_TRANSPORT = [(122.5, 38.9), (123.6, 39.4), (124.3, 39.7)]
Q_SEA_WEI = [YALU_BATTLE, (122.9, 38.8), (122.0, 38.2), (121.9, 37.6), WEIHAIWEI]
Q_KOREA_RETREAT = [SEONGHWAN, (127.55, 37.35), (127.45, 38.1), (126.6, 38.75), PYONGYANG]
Q_PY_RETREAT = [PYONGYANG, (125.4, 39.7), UIJU]


def build() -> dict:
    st = Story()

    st.step("korea-crisis", "Two armies in Korea", "June-July 1894",
            """Korea was a Qing tributary that Japan saw as a target of its own expansion. In June 1894 the Korean court
            asked Beijing to help put down the Tonghak rising, and the Qing sent troops. Japan held that this broke the 1885
            Convention of Tientsin and sent about 8,000 men, who landed at Incheon and moved on Seoul. On 23 July they
            occupied the Gyeongbokgung palace and installed a pro-Japanese government. That government authorised Japan to
            expel the Chinese, who held Asan on the west coast and were supplied only by sea. Japan planned first to win
            command of the sea, so that its armies could cross to the mainland.""",
            date=when(1894, 6, end=(1894, 7)), camera={"center": [127.5, 36.5], "zoom": 5.2},
            entities=[ent(*QING, role="Korea's suzerain; sent troops to Asan", show=True),
                      ent(*JAPAN, role="landed troops at Incheon and took Seoul", show=True),
                      ent("Joseon", "Q28179", role="the contested Korean kingdom"),
                      ent("Seoul", "Q8684", role="occupied by Japanese troops, 23 July")])
    st.state("sea-incheon", active=True, line=chain(J_SEA_KOREA))
    st.state("incheon", active=True)
    st.state("seoul", active=True, state="captured", by="japan")
    st.put("jp-army", start=list(INCHEON), at=list(SEOUL), move="march")
    st.put("qing-asan", start=list(ASAN), at=list(ASAN))
    conj(st)

    st.step("kowshing", "Pungdo and the Kowshing", "25 July 1894",
            """On 25 July the Japanese cruisers Yoshino, Naniwa and Akitsushima, patrolling off Asan Bay, met the cruiser
            Jiyuan and the gunboat Kwang-yi, which had come out to meet the transport Kowshing. The Jiyuan escaped and the
            Kwang-yi ran aground, where her magazine exploded. Captain Tōgō in the Naniwa then stopped the Kowshing, a
            British-owned steamer carrying Chinese troops to reinforce Asan. After four hours of talks, with the troops
            refusing to surrender and threatening the British captain, he ordered her fired on and she sank. The sinking
            nearly caused a diplomatic incident with Britain, but the action was judged lawful.""",
            date=when(1894, 7, 25), camera={"center": [126.6, 37.0], "zoom": 7.0},
            entities=[ent("Battle of Pungdo", "Q701890", role="the cruiser action off Asan", show=False),
                      ent("Tōgō Heihachirō", "Q296785", role="captain of the Naniwa"),
                      ent(*JAPAN, role="its flying squadron won at Pungdo and sank the Kowshing", show=True),
                      ent(*QING, role="its transport was sunk; its escorts wrecked, captured or driven off", show=True)])
    st.put("jp-fleet", start=list(SASEBO), at=[126.45, 37.05], move="sail", via=J_SEA_KOREA[1:-2])
    st.put("qing-asan", at=list(ASAN))
    st.state("pungdo", active=True)
    conj(st)

    st.step("seonghwan", "Seonghwan and the declaration of war", "28 July - 1 August 1894",
            """Major-General Ōshima led a mixed brigade of about 4,000 south from Seoul against the Chinese at Seonghwan,
            east of Asan, under General Ye Zhichao, who had fortified the place with earthworks and flooded fields. After a
            night fight on 28 July a flanking attack broke the defence and the Chinese fled for Pyongyang, leaving their
            guns. Japan took Asan on 29 July, which ended the threat to Seoul. The Chinese lost about 500 killed and
            wounded, the Japanese 88. Ye's reports to the throne claimed a victory. On 1 August war was formally declared
            between China and Japan.""",
            date=when(1894, 7, 28, end=(1894, 8, 1)), camera={"center": [127.0, 37.3], "zoom": 6.4},
            entities=[ent("Battle of Seonghwan", "Q705072", role="the Japanese victory south of Seoul", show=False),
                      ent("Ye Zhichao", "Q15920315", role="Chinese commander"),
                      ent(*JAPAN, role="declared war 1 August", show=True),
                      ent(*QING, role="declared war", show=True)])
    st.put("jp-army", at=list(SEONGHWAN), move="attack", via=[(126.99, 37.0)])
    st.put("qing-asan", at=list(SEONGHWAN))
    st.state("seonghwan-site", active=True)
    st.state("asan", active=True, state="captured", by="japan")
    conj(st)

    st.step("pyongyang", "The fall of Pyongyang", "15-16 September 1894",
            """The Chinese then concentrated on holding Pyongyang, the last defensible position before the Yalu, and spent about two months
            building 27 forts there; the Qing deployed 13,000 troops. At 04:30 on 15 September about 23,800 Japanese
            converged on the city from four directions. Artillery from the east and a feint from the south covered the main
            blow from the north. The fighting was among the fiercest of the war. General Zuo Baogui was killed by Japanese
            artillery. In heavy overnight rain the survivors slipped out towards Uiju, and on the morning of 16 September
            the Japanese army entered the city. No effective Chinese force remained in Korea.""",
            date=when(1894, 9, 15, end=(1894, 9, 16)), camera={"center": [126.0, 38.8], "zoom": 6.4},
            entities=[ent("Zuo Baogui", "Q11057016", role="Chinese general, killed"),
                      ent(*JAPAN, role="took the city", show=True),
                      ent(*QING, role="lost northern Korea", show=True)])
    st.state("route-pyongyang", active=True, line=chain(J_MARCH_PY))
    st.put("jp-army", at=list(PYONGYANG), move="attack", via=J_MARCH_PY[1:-1])
    st.put("qing-asan", at=list(PYONGYANG), move="march", via=Q_KOREA_RETREAT[1:-1])
    st.state("pyongyang-site", active=True, state="captured", by="japan")
    st.state("japan-korea", active=True, area=hull(SEOUL, PYONGYANG, INCHEON, ASAN, (127.5, 38.6), km=30))
    conj(st)

    st.step("yalu", "Battle of the Yalu River", "17 September 1894",
            """Admiral Ding had been escorting transports with 4,500 troops from Dalian to the mouth of the Yalu River. On 17
            September the Japanese Combined Fleet under Admiral Itō Sukeyuki met the Beiyang Fleet there, and the fight
            lasted from late morning until dusk. The Chinese landed their troops by sunset, but most of the Beiyang Fleet had
            fled or been sunk, and the two big ironclads Dingyuan and Zhenyuan were nearly out of ammunition. The
            Japanese had the advantage in speed and in the number of quick-firing guns. Japan now held command of the Yellow Sea, which allowed
            it to land armies at will.""",
            date=when(1894, 9, 17), camera={"center": [123.4, 39.2], "zoom": 6.6},
            entities=[ent("Battle of the Yalu River", "Q385180", role="the largest naval action of the war"),
                      ent("Itō Sukeyuki", "Q710382", role="Japanese admiral"),
                      ent("Ding Ruchang", "Q259375", role="Beiyang Fleet admiral"),
                      ent("Beiyang Fleet", "Q702430", role="the Chinese northern fleet"),
                      ent(*JAPAN, role="won command of the sea", show=True),
                      ent(*QING, role="its fleet was defeated", show=True)])
    st.state("route-qing-fleet", active=True, line=chain(Q_SEA))
    st.put("qing-fleet", start=list(DALIAN), at=list(YALU_BATTLE), move="sail", via=Q_SEA[1:-1])
    st.put("jp-fleet", start=[126.45, 37.05], at=[123.35, 39.05], move="sail", via=[(125.0, 37.2), (124.2, 38.1)])
    st.state("yalu-site", active=True)
    conj(st)

    st.step("yalu-crossing", "Across the Yalu", "23-30 October 1894",
            """With the Chinese gone from Korea, Japan aimed at the two naval bases guarding the Bohai Sea, Port Arthur and
            Weihaiwei, while its First Army marched into Manchuria. Under General Yamagata it reached the Yalu on 23 October
            and crossed unseen on a pontoon bridge the next day. It took Hushan on 25 October, and when it came to
            Jiuliancheng the defenders under General Song Qing had fled. The whole river line was abandoned by 26 October.
            The Chinese fell back on Fenghuangcheng, which they left on 30 October, and Song Qing's force retreated towards
            Mukden. On 24 October the Second Army under General Ōyama reached the Liaodong coast by sea.""",
            date=when(1894, 10, 23, end=(1894, 10, 30)), camera={"center": [124.0, 40.0], "zoom": 6.0},
            entities=[ent("Battle of Jiuliancheng", "Q1209808", role="Japanese crossing; the Chinese fled"),
                      ent("Yamagata Aritomo", "Q297636", role="commander of the First Army"),
                      ent("Song Qing", "Q7561037", role="Chinese commander at the Yalu"),
                      ent("Ōyama Iwao", "Q359819", role="commander of the Second Army"),
                      ent(*JAPAN, role="invaded Manchuria", show=True),
                      ent(*QING, role="abandoned the Yalu line", show=True)])
    st.state("route-yalu", active=True, line=chain(J_MARCH_PY, J_MARCH_YALU, J_MARCH_FENG))
    st.hide("qing-fleet")
    st.put("jp-army", at=list(FENGHUANG), move="march", via=J_MARCH_YALU[1:] + [(124.2, 40.3)])
    st.put("qing-asan", at=[123.6, 41.3], move="retreat", via=[(124.5, 40.35), (123.9, 40.8)])
    st.put("jp-army2", start=list(HIROSHIMA), at=[121.7, 38.7], move="sail", via=J_SEA2[1:-1])
    st.state("sea-army2", active=True, line=chain(J_SEA2))
    st.state("jiuliancheng-site", active=True)
    conj(st)

    st.step("port-arthur", "The capture of Port Arthur", "21 November 1894",
            """By 21 November the Second Army had taken the naval base of Port Arthur, at the tip of the Liaodong Peninsula,
            with few casualties of its own and little resistance. The Japanese then killed civilians in the town, an
            event known as the Port Arthur massacre; unconfirmed estimates run to thousands. The Japanese gave as their
            motive the sight of the mutilated remains of their dead. Reports of the massacre were at first widely doubted
            abroad. The Chinese government did not at first admit the loss. With the base went the only docks able to
            repair the Beiyang Fleet's warships.""",
            date=when(1894, 11, 21), camera={"center": [122.0, 39.2], "zoom": 6.6},
            entities=[ent("Battle of Lushunkou", "Q1208996", role="capture of Port Arthur"),
                      ent("Ōyama Iwao", "Q359819", role="commanded the Second Army"),
                      ent(*JAPAN, role="took the naval base", show=True),
                      ent(*QING, role="lost the naval base and its repair docks", show=True)])
    st.hide("qing-asan")
    st.hide("jp-fleet")
    st.put("jp-army2", at=list(PORT_ARTHUR), move="attack", via=[(121.5, 38.95)])
    st.state("port-arthur", active=True, state="captured", by="japan")
    st.state("dalian", active=True, state="captured", by="japan")
    st.state("port-arthur-site", active=True)
    st.state("japan-liaodong", active=True, area=hull(PORT_ARTHUR, DALIAN, (122.0, 39.4), (121.3, 39.5), km=22))
    conj(st)

    st.step("weihaiwei", "The siege of Weihaiwei", "20 January - 12 February 1895",
            """The remaining Chinese fleet had retreated behind the fortifications of Weihaiwei on the Shandong coast.
            Japanese ground forces landed at Rongcheng, east of the base, and, working with the navy, outflanked the harbour
            defences by marching across the Shandong peninsula to its landward side. The siege lasted 23 days, with the main land and naval fighting
            between 20 January and 12 February 1895. The historian Jonathan Spence notes that the Chinese admiral retired
            his fleet behind a curtain of contact mines and took no further part in the fighting. On 12
            February the base and the remaining ships of the Beiyang Fleet were surrendered to the Japanese.""",
            date=when(1895, 1, 20, end=(1895, 2, 12)), camera={"center": [122.0, 37.7], "zoom": 7.2},
            entities=[ent("Battle of Weihaiwei", "Q1185335", role="siege of the Chinese naval base"),
                      ent("Ding Ruchang", "Q259375", role="Beiyang Fleet admiral at Weihaiwei"),
                      ent("Ōyama Iwao", "Q359819", role="Japanese commander"),
                      ent(*JAPAN, role="besieged the base", show=True),
                      ent(*QING, role="lost the Beiyang Fleet", show=True)])
    st.hide("jp-army")
    st.state("route-weihai", active=True, line=chain(J_SEA_WEIHAI, J_MARCH_WEIHAI))
    st.put("jp-army2", at=list(WEIHAIWEI), move="march", via=J_SEA_WEIHAI[1:] + J_MARCH_WEIHAI[1:-1])
    st.put("qing-fleet", start=[121.9, 37.6], at=list(WEIHAIWEI))
    st.state("weihaiwei", active=True, state="captured", by="japan")
    st.state("weihaiwei-site", active=True)
    conj(st)

    st.step("manchuria-peace", "Southern Manchuria and the peace talks", "February - March 1895",
            """Earlier, Kaipeng (Gaizhou) fell to the First Army by 10 December, and General Nozu took over its command from
            Yamagata, who was ill. After Weihaiwei the Japanese pressed further into southern Manchuria. Qing envoys sent
            to ask for terms were refused on 2 February as not properly empowered. General Katsura's 3rd Division beat off
            a Chinese attempt to retake Haicheng on 16 February, then took Liaoyang on 4 March and Yingkou on 6 March, which
            left no Chinese force between the Japanese and the Shanhai Pass. Li Hongzhang, named envoy, reached Shimonoseki
            on 19 March; on 24 March a Japanese nationalist shot and wounded him, and an armistice for Manchuria and north
            China followed on 30 March.""",
            date=when(1895, 2, 2, end=(1895, 3, 30)), camera={"center": [124.0, 40.0], "zoom": 5.8},
            entities=[ent("Li Hongzhang", "Q378517", role="Qing envoy at Shimonoseki, shot 24 March"),
                      ent("Katsura Tarō", "Q159048", role="commander of the 3rd Division"),
                      ent("Nozu Michitsura", "Q1188963", role="took over the First Army"),
                      ent(*JAPAN, role="advanced in southern Manchuria", show=True),
                      ent(*QING, role="sued for peace", show=True)])
    st.state("route-manch", active=True, line=chain(J_MARCH_PY, J_MARCH_YALU, J_MARCH_FENG, J_MARCH_MANCH[1:]))
    st.hide("jp-army2")
    st.hide("qing-fleet")
    st.put("jp-army", at=list(YINGKOU), move="march", via=J_MARCH_MANCH[1:-1])
    st.state("yingkou", active=True, state="captured", by="japan")
    st.state("haicheng", active=True, state="captured", by="japan")
    st.state("japan-manchuria", active=True, area=hull(FENGHUANG, HAICHENG, YINGKOU, PORT_ARTHUR, (123.0, 40.2), km=25))
    conj(st)

    st.step("pescadores", "The Pescadores", "March 1895",
            """Even before the Shimonoseki talks opened, Japan prepared to take Taiwan, beginning with the Pescadores (Penghu)
            islands off its west coast. A reinforced infantry regiment of 2,800 men and an artillery battery sailed from
            Sasebo on 15 March with seven cruisers and five torpedo boats. Bad weather delayed the landing until 23 March,
            when Lizhangjiao was taken by 14:00. On 24 March the force entered Magong, and by 26 March all the islands were
            Japanese. Japan lost 28 killed and wounded, the Chinese almost 350 killed or wounded and nearly 1,000 taken
            prisoner. The capture cut off reinforcement of Taiwan and strengthened Japan's demand for its cession.""",
            date=when(1895, 3, 15, end=(1895, 3, 26)), camera={"center": [123.0, 27.0], "zoom": 4.6},
            entities=[ent(*JAPAN, role="took the Pescadores", show=True),
                      ent(*QING, role="lost the islands", show=True)])
    st.hide("jp-army")
    st.state("sea-pescadores", active=True, line=chain(J_SEA_PESC))
    st.put("jp-expedition", start=list(SASEBO), at=list(MAGONG), move="sail", via=J_SEA_PESC[1:-1])
    st.state("magong", active=True, state="captured", by="japan")
    conj(st)

    st.step("shimonoseki", "The Treaty of Shimonoseki", "17 April 1895",
            """The treaty was signed on 17 April 1895. China recognised the full independence of Korea and ceded the
            Liaodong Peninsula, Taiwan and the Penghu Islands to Japan, and agreed to pay 200 million taels of silver.
            Japan's Itō Hirobumi and Mutsu Munemitsu negotiated with Li Hongzhang. Within days Russia, Germany and France
            made the Triple Intervention and forced Japan to give up Liaodong in return for a further 30 million taels. The
            status of the Senkaku or Diaoyu islands, which Japan annexed that year, is still disputed: Japan says the
            step was independent of the treaty, China that they were implied in the cession of Taiwan.""",
            date=when(1895, 4, 17, end=(1895, 4, 23)), camera={"center": [125.0, 33.0], "zoom": 4.2},
            entities=[ent("Treaty of Shimonoseki", "Q269655", role="ended the war"),
                      ent("Triple Intervention", "Q696874", role="forced Japan to return Liaodong"),
                      ent("Itō Hirobumi", "Q174971", role="Japanese prime minister"),
                      ent("Li Hongzhang", "Q378517", role="Chinese plenipotentiary"),
                      ent(*JAPAN, role="victor", show=True), ent(*QING, role="ceded Taiwan and Penghu", show=True)])
    st.hide("jp-expedition")
    st.state("shimonoseki", active=True)
    st.state("japan-manchuria", active=False)
    st.state("japan-liaodong", active=False)
    st.state("ceded-taiwan", active=True, area=hull((121.0, 25.2), (121.9, 24.8), (120.1, 22.4), (120.9, 22.0), (119.5, 23.5), (119.6, 23.7), km=25))
    st.state("ceded-liaodong", active=True, area=hull(PORT_ARTHUR, DALIAN, (122.0, 39.6), (121.3, 39.6), km=25))

    st.step("taiwan", "Taiwan: the last campaign", "May - October 1895",
            """Qing officials in Taiwan refused the cession and on 23 May declared an independent Republic of Formosa. On 29
            May Japanese forces under Admiral Kabayama Sukenori landed in northern Taiwan. In a five-month campaign they
            beat the republican forces and occupied the main towns. It effectively ended on 21 October 1895, when the
            second Republican president Liu Yongfu fled and the capital Tainan surrendered. The Cambridge Modern History
            records that after the cession a bitter guerrilla resistance went on for nearly two years, and that Japanese
            losses there from battle and disease far exceeded those of the whole Manchurian campaign.""",
            date=when(1895, 5, 23, end=(1895, 10, 21)), camera={"center": [121.0, 24.0], "zoom": 6.6},
            entities=[ent("Kabayama Sukenori", "Q590021", role="Japanese commander"),
                      ent(*JAPAN, role="occupied Taiwan", show=True),
                      ent(*QING, role="had ceded the island", show=True)])
    st.state("ceded-taiwan", active=False)
    st.state("route-taiwan", active=True, line=chain(J_SEA_TAIWAN, J_LAND_TAIWAN))
    st.put("jp-taiwan", start=[122.4, 25.6], at=list(TAINAN), move="march", via=J_SEA_TAIWAN[1:] + J_LAND_TAIWAN[1:-1])
    st.state("tainan", active=True, state="captured", by="japan")
    st.state("taipei", active=True, state="captured", by="japan")
    conj(st)

    features = [
        city("seoul", SEOUL, "Seoul", name="Seoul", qid="Q8684", kind="city"),
        city("incheon", INCHEON, "Incheon", name="Incheon", kind="port"),
        city("asan", ASAN, "Asan", name="Asan", kind="town"),
        city("dalian", DALIAN, "Dalian", name="Dalian", kind="port"),
        city("port-arthur", PORT_ARTHUR, "Port Arthur", name="Lüshunkou", kind="port"),
        city("weihaiwei", WEIHAIWEI, "Weihaiwei", name="Weihai", kind="port"),
        city("haicheng", HAICHENG, "Haicheng", name="Haicheng", kind="town"),
        city("yingkou", YINGKOU, "Yingkou", name="Yingkou", kind="port"),
        city("magong", MAGONG, "Magong", name="Magong", kind="port"),
        city("tainan", TAINAN, "Tainan", name="Tainan", kind="city"),
        city("taipei", TAIPEI, "Taipei", name="Taipei", kind="city"),
        city("shimonoseki", SHIMONOSEKI, "Shimonoseki", name="Shimonoseki", kind="port"),
        site("pungdo", PUNGDO, "Battle of Pungdo, 25 July 1894", "Battle of Pungdo", "Q701890"),
        site("seonghwan-site", SEONGHWAN, "Battle of Seonghwan, 28-29 July 1894", "Battle of Seonghwan", "Q705072"),
        site("pyongyang-site", PYONGYANG, "Battle of Pyongyang, 15 September 1894", "Battle of Pyongyang", None),
        site("yalu-site", YALU_BATTLE, "Battle of the Yalu River, 17 September 1894", "Battle of the Yalu River", "Q385180"),
        site("jiuliancheng-site", JIULIANCHENG, "Jiuliancheng, 24-26 October 1894", "Battle of Jiuliancheng", "Q1209808"),
        site("port-arthur-site", (121.28, 38.835), "Capture of Port Arthur, 21 November 1894", "Battle of Lushunkou", "Q1208996"),
        site("weihaiwei-site", (122.171, 37.497), "Siege of Weihaiwei, Jan-Feb 1895", "Battle of Weihaiwei", "Q1185335"),
        march("sea-incheon", "Japanese landing route to Incheon", sea_chain(J_SEA_KOREA), route_kind="voyage"),
        march("route-pyongyang", "Japanese advance to Pyongyang", chain(J_MARCH_PY), route_kind="campaign"),
        march("route-qing-fleet", "Beiyang Fleet to the Yalu", sea_chain(Q_SEA), route_kind="voyage"),
        march("route-yalu", "First Army to the Yalu and Fenghuangcheng", chain(J_MARCH_PY, J_MARCH_YALU, J_MARCH_FENG), route_kind="campaign"),
        march("sea-army2", "Second Army to Liaodong", sea_chain(J_SEA2), route_kind="voyage"),
        march("route-weihai", "Second Army to Weihaiwei", chain(J_SEA_WEIHAI, J_MARCH_WEIHAI), route_kind="campaign"),
        march("route-manch", "First Army in southern Manchuria", chain(J_MARCH_PY, J_MARCH_YALU, J_MARCH_FENG, J_MARCH_MANCH[1:]), route_kind="campaign"),
        march("sea-pescadores", "Pescadores expedition", sea_chain(J_SEA_PESC), route_kind="voyage"),
        march("route-taiwan", "Japanese conquest of Taiwan", chain(J_SEA_TAIWAN, J_LAND_TAIWAN), route_kind="campaign"),
        region("japan-korea", "extent", "Korea under Japanese control, 1894", hull(SEOUL, PYONGYANG, INCHEON, ASAN, km=30), side="japan", conjectural=True),
        region("japan-liaodong", "extent", "Liaodong taken, Nov 1894", hull(PORT_ARTHUR, DALIAN, km=22), side="japan", conjectural=True),
        region("japan-manchuria", "extent", "Southern Manchuria held, March 1895", hull(FENGHUANG, HAICHENG, YINGKOU, PORT_ARTHUR, km=25), side="japan", conjectural=True),
        region("ceded-taiwan", "extent", "Taiwan and Penghu ceded", hull((121.0, 25.2), (120.1, 22.4), (119.5, 23.5), km=25), side="japan", conjectural=True),
        region("ceded-liaodong", "extent", "Liaodong ceded, then returned", hull(PORT_ARTHUR, DALIAN, (122.0, 39.6), km=25), side="japan", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="first-sino-japanese-war", kind="war",
        entity={"name": "First Sino-Japanese War", "wikidata": "Q178687"},
        title="First Sino-Japanese War, 1894-1895", date_label="1894-1895", year=1894,
        period={"start": {"year": 1894, "month": 6}, "end": {"year": 1895, "month": 10}},
        camera={"center": [124.0, 36.5], "zoom": 4.6},
        intro="""The First Sino-Japanese War (25 July 1894 to 17 April 1895) was fought between the Qing dynasty and the
        Empire of Japan mainly for influence over Korea. Korea was a Qing tributary, and Japan saw it as a target of its own
        expansion. A Tonghak rising in Korea in 1894 brought Chinese troops and then a larger Japanese force, which seized
        Seoul and installed a friendly government. Japan then won the fight on land at Pyongyang and at sea off the Yalu,
        crossed into Manchuria, took the bases of Port Arthur and Weihaiwei, and occupied the Pescadores. China sued for
        peace and signed the Treaty of Shimonoseki, ceding Taiwan and Penghu. This story follows the war from the Korean
        crisis through the Taiwan campaign.""",
        outcome="Japan won. China gave up its suzerainty over Korea and ceded Taiwan and Penghu; Liaodong was returned after the Triple Intervention.",
        uncertainty="""All army, fleet and landing routes are reconstructed between named places. The Kabayama landing point in
        northern Taiwan, the route by which the Second Army reached Shandong, the line of its march to Weihaiwei and the
        shaded areas of Japanese control and cession are conjectural. The Qing force sent to Korea in June 1894 is given
        as 2,700 to 2,800 troops; as 2,500 men landed at Asan, joined by 400 more on 25 June for about 2,900 under Ye
        Zhichao by the end of June; and as about 2,465 soldiers transported on 6 June. The Kowshing's troops are given as
        1,100 in one account and 1,200 in another. Dates of the fighting at Seonghwan are given as 27-28 and 28-29 July in
        different accounts, and the Japanese are recorded both as taking Asan on 29 July and as entering it on 30 July.
        One account has war declared between China and Japan on 1 August; another has China issuing its declaration on
        31 July and Japan on 1 August. Casualty claims conflict: Ye Zhichao reported to the throne that he had inflicted
        over 2,000 casualties at Seonghwan, where the Japanese lost 88, and the number killed at Port Arthur is only
        estimated. Chinese losses at the Yalu are given as eight of ten warships destroyed, and elsewhere as one
        protected cruiser, one armoured cruiser and two light cruisers sunk and one composite cruiser scuttled;
        contemporary accounts also disagree on the size and make-up of the two fleets.""",
        legend=[{"swatch": "#b91c1c", "label": "Japanese advance (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Chinese movement (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Area under Japanese control", "style": "fill"}],
        sources=[{"title": "First Sino-Japanese War - Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Sino-Japanese_War", "kind": "web"}],
        sides=[{"id": "japan", "name": "Empire of Japan", "color": "#b91c1c", "polity": {"name": JAPAN[0], "wikidata": JAPAN[1]}},
               {"id": "qing", "name": "Qing dynasty", "color": "#1d4ed8", "polity": {"name": QING[0], "wikidata": QING[1]}}],
        units=[{"id": "jp-army", "side": "japan", "kind": "army", "label": "Japanese First Army / Fifth Division"},
               {"id": "jp-army2", "side": "japan", "kind": "army", "label": "Japanese Second Army"},
               {"id": "jp-fleet", "side": "japan", "kind": "fleet", "label": "Japanese Combined Fleet"},
               {"id": "jp-expedition", "side": "japan", "kind": "expedition", "label": "Pescadores expedition"},
               {"id": "jp-taiwan", "side": "japan", "kind": "army", "label": "Kabayama's Taiwan force"},
               {"id": "qing-asan", "side": "qing", "kind": "army", "label": "Chinese army in Korea"},
               {"id": "qing-fleet", "side": "qing", "kind": "fleet", "label": "Beiyang Fleet"}],
        features=features,
    )
