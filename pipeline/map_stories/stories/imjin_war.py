"""Imjin War (Japanese invasions of Korea), 1592-1598 — map story builder (schema 3, war).
Sources: the Wikipedia article on the Imjin War, read through `brief` and `research` (sections on the landing,
Chungju, Hanseong, Pyongyang, the naval campaigns, the Ming intervention, the truce, the second invasion).
Anchors: towns and straits from `places` (OSM/Wikidata points); Byeokjegwan from its own Q-id.
Reconstructed: every march and sea route (waypoints are mine), the shaded Japanese-held areas, Uiju as the king's
refuge, the exact fleet positions at Okpo, Chilcheollyang, Myeongnyang and Noryang."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

TSUSHIMA = (129.333, 34.417)   # P625 (brief)
BUSAN = (129.075, 35.180)
DONGNAE = (129.077, 35.205)
DAEGU = (128.60, 35.87)        # waypoint only, conjectural
GYEONGJU = (129.217, 35.850)   # P625 (brief)
SANGJU = (128.159, 36.410)
CHUNGJU = (127.926, 36.991)
SEOUL = (126.978, 37.567)
KAESONG = (126.543, 37.969)
PYONGYANG = (125.753, 39.020)
ANBYON = (127.52, 39.03)       # waypoint only
HAMHUNG = (127.538, 39.917)
SONGJIN = (129.199, 40.674)    # modern Kimchaek (places)
KILJU = (129.323, 40.961)
KYONGSONG = (129.605, 41.586)
PURYONG = (129.713, 42.063)
HOERYONG = (129.754, 42.434)
UIJU = (124.67, 40.21)
JINJU = (128.108, 35.180)
HAENGJU = (126.808, 37.597)
BYEOKJEGWAN = (126.899, 37.704)
NAMWON = (127.390, 35.416)
ULSAN = (129.312, 35.539)
SUNCHEON = (127.487, 34.951)
SUNCHEON_CASTLE = (127.581, 34.907)  # Konishi's coastal castle (places: ruins)
NORYANG = (127.87, 34.935)
YEOSU = (127.660, 34.755)
OKPO = (128.693, 34.895)
HANSAN = (128.5025, 34.762)    # Wikidata P625 of the battle
MYEONGNYANG = (126.31, 34.571)
SACHEON = (128.065, 35.003)
CHILCHEON = (128.60, 34.975)   # strait between Geoje and Chilcheon island (battle article); Wikidata's point lies 17 km south

# sea waypoints (conjectural), checked against SRTM to sit on water
YEOSU_SEA = (127.85, 34.66)
OKPO_SEA = (128.80, 34.80)
HANSAN_SEA = (128.43, 34.74)
GYEONNAE = (128.465, 34.86)    # in the Gyeonnaeryang strait
BUSAN_SEA = (129.13, 35.06)
TSU_SEA = (129.28, 34.50)
CHIL_SEA = CHILCHEON
MYEONG_SEA = (126.36, 34.555)  # the bay at the south-east mouth of the strait
NORYANG_SEA = (127.90, 34.95)  # east mouth of the Noryang strait

JOSEON = ("Joseon", "Q28179")
MING = ("Ming dynasty", "Q9903")
JAPAN = ("Azuchi-Momoyama period", "Q319531")

# land legs
L_KONISHI1 = [TSUSHIMA, BUSAN, DONGNAE]
L_KONISHI2 = [DONGNAE, DAEGU, SANGJU, CHUNGJU]
L_KONISHI3 = [CHUNGJU, SEOUL]
L_KONISHI4 = [SEOUL, KAESONG, PYONGYANG]
L_KATO1 = [BUSAN, GYEONGJU, DAEGU, CHUNGJU]
L_KATO2 = [SEOUL, ANBYON, HAMHUNG, SONGJIN, KILJU, KYONGSONG, PURYONG, HOERYONG]
L_MING1 = [UIJU, (125.2, 39.75), PYONGYANG]
L_MING2 = [PYONGYANG, KAESONG, BYEOKJEGWAN]
L_RETREAT = [SEOUL, CHUNGJU, DAEGU, BUSAN]
# sea legs
S_YI1 = [YEOSU_SEA, (128.10, 34.60), (128.40, 34.66), (128.60, 34.70), (128.75, 34.68), OKPO_SEA]
S_YI2 = [OKPO_SEA, (128.75, 34.68), (128.60, 34.70), HANSAN_SEA]
S_MYEONG = [YEOSU_SEA, (127.85, 34.50), (127.6, 34.35), (127.3, 34.30), (126.9, 34.22), (126.70, 34.16),
            (126.48, 34.22), (126.43, 34.35), (126.42, 34.48), MYEONG_SEA]
KATO_AREA = merge_rings(hull(ANBYON, HAMHUNG, km=30), hull(HAMHUNG, SONGJIN, km=30),
                        hull(SONGJIN, KILJU, KYONGSONG, km=30), hull(KYONGSONG, PURYONG, HOERYONG, km=30))


def pt(p, dlon, dlat):
    return [p[0] + dlon, p[1] + dlat]


def build() -> dict:
    st = Story()

    # 1 ── landing
    st.step("landing", "The landing at Busan", "May 1592",
            """On 23 May 1592 Konishi Yukinaga's First Division, about 7,000 men, crossed from Tsushima and anchored off
            Busan. The local Korean naval commander took the fleet for traders, and when So Yoshitoshi's request for
            passage to China was refused the port was stormed; its commander Chong Pal died and the nearby fort of
            Dadaejin was taken with no prisoners. On 25 May the division reached Dongnae. Its commander Song Sang-hyeon
            refused to let the army pass and the fortress fell within a day, its people slaughtered. The terror
            Konishi hoped for stirred Korean anger instead.""",
            date=when(1592, 5, end=(1592, 5)), camera={"center": [128.9, 35.2], "zoom": 8.0},
            entities=[ent(*JOSEON, role="invaded kingdom", show=True),
                      ent(*JAPAN, role="launched the invasion"),
                      ent("Toyotomi Hideyoshi", "Q187550", role="ruler of Japan"),
                      ent("Konishi Yukinaga", "Q942553", role="First Division"),
                      ent("Sō Yoshitoshi", "Q1328807", role="envoy and officer"),
                      ent("Imjin War", "Q576338", role="the war")])
    st.state("tsushima", active=True)
    st.state("busan", active=True, state="captured", by="j")
    st.state("dongnae", active=True, state="captured", by="j")
    st.state("hroute", active=True, line=chain(L_KONISHI1))
    st.put("j1", start=list(TSUSHIMA), at=list(DONGNAE), move="landing", via=[list(BUSAN)])
    st.note(pt(BUSAN, -0.25, 0.12), "7,000 men of the First Division", "event")

    # 2 ── Chungju
    st.step("chungju", "Sangju and Chungju", "May–June 1592",
            """Katō Kiyomasa's Second Division landed at Busan on 27 May and took Gyeongju on 30 May; Kuroda
            Nagamasa's Third Division landed west of the Nakdong a day after Katō. Konishi took Miryang and Daegu and
            crossed the Nakdong. At Sangju on 4 June General Yi Il, with fewer than 1,000 men, was driven off with 700
            casualties. Yi Il had meant to block the Joryeong pass, but General Sin Rip chose to fight in the open
            fields of Tangeumdae by Chungju, where on 6 June his new cavalry levies stood with two rivers at their
            backs. Konishi's arquebusiers fired into both flanks and front, two charges failed, Sin Rip killed
            himself in the river, and the Koreans who fled to it drowned or were cut down.""",
            date=when(1592, 6, end=(1592, 6)), camera={"center": [128.4, 36.2], "zoom": 6.6},
            entities=[ent(*JOSEON, show=True),
                      ent("Katō Kiyomasa", "Q1069843", role="Second Division"),
                      ent("Kuroda Nagamasa", "Q950496", role="Third Division"),
                      ent("Gyeongju", "Q42097", role="taken 30 May")])
    st.state("hroute", line=chain(L_KONISHI1, L_KONISHI2))
    st.state("gyeongju", active=True, state="captured", by="j")
    st.state("sangju", active=True, state="captured", by="j")
    st.state("chungju", active=True, state="captured", by="j")
    st.state("kroute", active=True, line=chain(L_KATO1))
    st.put("j1", at=list(CHUNGJU), move="march", via=[list(DAEGU), list(SANGJU)])
    st.put("j2", start=list(BUSAN), at=pt(CHUNGJU, 0.06, -0.05), move="march", via=[list(GYEONGJU), list(DAEGU)])
    conj(st)

    # 3 ── Hanseong
    st.step("hanseong", "The fall of Hanseong", "June 1592",
            """Katō and Konishi quarrelled over precedence, and Nabeshima Naoshige proposed that the two divisions
            race to the capital by separate routes. Konishi, crossing the Han upstream, reached Hanseong on 10 June.
            King Seonjo had fled the day before, parts of the city had already been looted and burned, and the gates
            stood locked until the Japanese forced a floodgate. Katō arrived next day, the Third and Fourth Divisions
            the day after. The Koreans burned stretches of the Imjin River's southern shore to deny the Japanese the
            materials for a crossing, and the court withdrew toward Pyongyang.""",
            date=when(1592, 6, end=(1592, 6)), camera={"center": [127.4, 37.4], "zoom": 7.0},
            entities=[ent(*JOSEON, show=True),
                      ent("Seonjo of Joseon", "Q484359", role="king, fled the capital")])
    st.state("hroute", line=chain(L_KONISHI1, L_KONISHI2, L_KONISHI3))
    st.state("kroute", line=chain(L_KATO1, [CHUNGJU, SEOUL]))
    st.state("seoul", active=True, state="captured", by="j")
    st.put("j1", at=pt(SEOUL, -0.08, 0.05), move="march")
    st.put("j2", at=pt(SEOUL, 0.08, -0.03), move="march")
    conj(st)

    # 4 ── Pyongyang
    st.step("pyongyang", "North to Pyongyang", "July 1592",
            """The Japanese then divided their tasks: the First Division pursued the king into Pyongan, while other
            divisions were sent against Hamgyong, Gangwon and Jeolla or held the remaining provinces. Kuroda's Third Division joined
            Konishi at Chunghwa, and at Pyongyang 30,000 Japanese faced 10,000 Koreans behind the Taedong. A Korean
            night raid across the river was caught from behind;
            when the Japanese then found the shallows and began crossing, the defenders abandoned the city. On 20 July
            the First and Third Divisions entered the empty town and captured large stores of grain. The government
            went on to Uiju, within reach of China.""",
            date=when(1592, 7, end=(1592, 7)), camera={"center": [126.5, 38.3], "zoom": 6.8},
            entities=[ent(*JOSEON, show=True),
                      ent("Kuroda Nagamasa", "Q950496", role="Third Division")])
    st.state("hroute", line=chain(L_KONISHI1, L_KONISHI2, L_KONISHI3, L_KONISHI4))
    st.state("kaesong", active=True, state="captured", by="j")
    st.state("pyongyang", active=True, state="captured", by="j")
    st.state("uiju", active=True)
    st.state("occupied", active=True, area=hull(BUSAN, SANGJU, SEOUL, PYONGYANG, GYEONGJU, km=45))
    st.put("j1", at=list(PYONGYANG), move="march", via=[list(KAESONG)])
    conj(st)

    # 5 ── early naval sorties
    st.step("okpo", "Yi Sun-sin takes the sea", "Summer 1592",
            """While the armies marched north, Yi Sun-sin and Yi Okki sailed from the west, where the only two
            surviving Korean fleets were active, joined by ships of Won Gyun, who had fled with only four. Guided by fishermen scouts, they destroyed
            26 Japanese ships at Okpo and 11 more at Jeokjinpo the next day without losing a ship. Feigned withdrawals
            then drew out and destroyed the squadrons at Sacheon, where Yi's newly completed turtle ship led the
            attack, at Dangpo and at Danghangpo. The order and dates of these actions are recorded inconsistently;
            together they make up one summer campaign. The news of Okpo shocked the Japanese generals, who feared being cut off
            from Japan.""",
            date=when(1592, 7, end=(1592, 7)), camera={"center": [128.2, 34.8], "zoom": 8.2},
            entities=[ent(*JOSEON, show=True),
                      ent("Yi Sun-sin", "Q50184", role="admiral"),
                      ent("Yi Ŏkki", "Q482906", role="admiral"),
                      ent("Won Gyun", "Q379659", role="commander, Gyeongsang right navy")])
    st.state("yroute", active=True, line=chain(sea_chain(S_YI1)))
    st.state("okpo", active=True, state="contested")
    st.state("sacheon", active=True, state="contested")
    st.put("kfleet", start=list(YEOSU_SEA), at=list(OKPO_SEA), move="sail", via=[list(p) for p in S_YI1[1:-1]])
    st.put("jfleet", start=list(TSU_SEA), at=pt(OKPO_SEA, 0.05, 0.04), move="sail", via=[list(BUSAN_SEA)])
    conj(st)

    # 6 ── Hansan
    st.step("hansan", "Hansan Island", "August 1592",
            """Hideyoshi recalled Wakisaka Yasuharu and two other commanders from land duty to destroy the Korean
            fleet. On 14 August Yi Sun-sin, with 53 ships including Yi Okki's, found 82 Japanese vessels in the narrow
            Gyeonnaeryang strait off Geoje. Six bait ships drew out 63 of them into open water, where the Korean
            line encircled them. Japan lost 59 ships, 47 destroyed and 12 taken, with none of the Korean ships lost.
            Wakisaka escaped on a fast flagship. Hideyoshi ordered all naval operations stopped, and the sea route
            round the western coast stayed closed.""",
            date=when(1592, 8, end=(1592, 8)), camera={"center": [128.4, 34.75], "zoom": 8.4},
            entities=[ent(*JOSEON, show=True),
                      ent("Wakisaka Yasuharu", "Q1194978", role="Japanese admiral"),
                      ent("Yi Sun-sin", "Q50184", role="admiral")])
    st.state("yroute", line=chain(sea_chain(S_YI1), sea_chain(S_YI2)))
    st.state("hansan", active=True, state="contested")
    st.put("kfleet", at=list(HANSAN_SEA), move="sail", via=[list(p) for p in S_YI2[1:-1]])
    st.put("jfleet", at=[128.47, 34.75], move="sail",
           via=[[128.85, 34.95], [128.75, 35.04], [128.66, 35.04], [128.55, 34.95], [128.47, 34.90], list(GYEONNAE),
                [128.45, 34.78]])
    conj(st)

    # 7 ── Kato north
    st.step("hamgyong", "Katō in Hamgyong", "August–October 1592",
            """Katō Kiyomasa led more than 20,000 men across the peninsula and up the east coast, took Hamhung and
            beat the northern army at Songjin on 23 August. On 30 August he entered Hoeryong, where local people had
            already seized two Korean princes and the governor, and he raided a Jurchen castle across the Tumen.
            Nurhaci offered help to Joseon and Ming, and was refused. Local risings then retook towns, and at the
            end of October a Japanese detachment was burned out on Mount Jangdeok. Katō's remaining garrisons fell
            back on Kilju castle, which the Koreans besieged for three months.""",
            date=when(1592, 8, end=(1592, 10)), camera={"center": [128.0, 40.4], "zoom": 6.0},
            entities=[ent(*JOSEON, show=True),
                      ent("Katō Kiyomasa", "Q1069843", role="Second Division")])
    st.state("kroute", line=chain(L_KATO1, [CHUNGJU, SEOUL], L_KATO2[1:]))
    st.state("hamhung", active=True, state="captured", by="j")
    st.state("hoeryong", active=True, state="captured", by="j")
    st.state("karea", active=True, area=KATO_AREA)
    st.hide("kfleet")
    st.hide("jfleet")
    st.put("j2", at=list(HOERYONG), move="march", via=[list(p) for p in L_KATO2[1:-1]])
    conj(st)

    # 8 ── Ming
    st.step("ming", "The Ming army retakes Pyongyang", "January–February 1593",
            """Once the Ningxia revolt was crushed the Ming had troops to spare, and in January 1593 the emperor sent
            Li Rusong into Korea with about 40,000 men by Song Yingchang's letters; King Seonjo welcomed the generals
            at Uiju. Before Pyongyang the allied army counted 43,000 Chinese, 10,000 Koreans, guerrillas and some
            5,000 warrior monks. In the siege a Japanese night raid was lured into
            a trap by a feigned retreat, monks stormed Moranbong, and cannon and fire arrows set the city alight.
            Konishi's men broke out through the eastern walls and ran for Hanseong under ambush. Katō, short of food
            and freezing, abandoned Hamgyong and reached Hanseong around the end of February.""",
            date=when(1593, 1, end=(1593, 2)), camera={"center": [126.8, 39.2], "zoom": 6.6},
            entities=[ent(*JOSEON, show=True), ent(*MING, role="intervened", show=True),
                      ent("Li Rusong", "Q712027", role="Ming commander"),
                      ent("Wanli Emperor", "Q10061", role="sent the army")])
    st.state("mroute", active=True, line=chain(L_MING1))
    st.state("pyongyang", state="contested")
    st.state("occupied", area=hull(BUSAN, SANGJU, SEOUL, KAESONG, GYEONGJU, km=45))
    st.state("karea", active=False)
    st.put("ming", start=list(UIJU), at=list(PYONGYANG), move="march", via=[[125.2, 39.75]])
    st.put("j1", at=pt(SEOUL, -0.06, 0.04), move="retreat", via=[list(KAESONG)])
    st.put("j2", at=pt(SEOUL, 0.08, -0.03), move="retreat",
           via=[list(KYONGSONG), list(KILJU), list(SONGJIN), list(HAMHUNG), list(ANBYON)])
    conj(st)

    # 9 ── Byeokjegwan and Haengju
    st.step("byeokje", "Byeokjegwan and Haengju", "January–March 1593",
            """Li Rusong retook Kaesong on 19 January and pushed on toward Hanseong with 20,000 men. On 26 January
            at Byeokjegwan he met some 30,000 Japanese, and his scouts and then his own elite retinue took heavy
            losses before both sides disengaged. Li grew cautious for the rest of the war. Kwon Yul, holding the
            stockade at Haengju above the Han with 2,300 soldiers, monks and guerrillas, beat off some 30,000
            Japanese with massed fire of hwacha rocket carts, stones and bows. Japan's strength was cut from about 150,000 to some
            53,000, and the army pulled toward the coast.""",
            date=when(1593, 1, end=(1593, 3)), camera={"center": [126.9, 37.7], "zoom": 8.0},
            entities=[ent(*JOSEON, show=True), ent(*MING, show=True),
                      ent("Battle of Byeokjegwan", "Q484029", role="26 January 1593"),
                      ent("Gwon Yul", "Q485290", role="defended Haengju"),
                      ent("Li Rusong", "Q712027", role="Ming commander")])
    st.state("mroute", line=chain(L_MING1, L_MING2))
    st.state("byeokje", active=True, state="contested")
    st.state("haengju", active=True, state="held")
    st.put("ming", at=list(BYEOKJEGWAN), move="advance", via=[list(KAESONG)])
    st.put("kwon", at=list(HAENGJU), move="march", start=pt(HAENGJU, -0.2, -0.2))
    conj(st)

    # 10 ── Jinju and the withdrawal
    st.step("jinju", "Second siege of Jinju and withdrawal", "July 1593–May 1594",
            """Hideyoshi ordered revenge for the failed first siege of Jinju. Ukita Hideie brought some 90,000 men,
            the largest Japanese force for any single operation of the war. Kim Chonil held the city with about 4,000
            soldiers among some 60,000 people inside, civilians included. On 27 July a thunderstorm stopped the
            defenders burning the armoured carts, and Japanese sappers broke a section of the wall. Korean accounts
            say almost all of the 60,000 were killed; Japanese accounts mention 20,000 heads sent back to Japan. The
            army did not advance but returned to the coast. By 18 May 1594 all Japanese forces had withdrawn to the
            Busan area under a ceasefire.""",
            date=when(1593, 7, end=(1594, 5)), camera={"center": [128.6, 35.5], "zoom": 7.6},
            entities=[ent(*JOSEON, show=True), ent(*MING, show=True),
                      ent("Ukita Hideie", "Q1329792", role="commander at Jinju")])
    st.state("jinju", active=True, state="captured", by="j")
    st.state("occupied", area=hull(BUSAN, ULSAN, JINJU, km=30))
    st.state("rroute", active=True, line=chain(L_RETREAT))
    st.hide("kwon")
    st.put("jsouth", start=list(BUSAN), at=list(JINJU), move="attack", via=[[128.6, 35.25]])
    st.put("j1", at=pt(BUSAN, 0.05, 0.08), move="retreat", via=[list(CHUNGJU), list(DAEGU)])
    st.put("j2", at=pt(ULSAN, -0.08, -0.1), move="retreat", via=[list(CHUNGJU), list(DAEGU), list(GYEONGJU)])
    st.put("ming", at=pt(SEOUL, 0.02, 0.1), move="march")
    conj(st)

    # 11 ── truce
    st.step("truce", "Truce and failed peace", "1594–early 1597",
            """The Ming kept about 16,000 men in Korea to guard the truce and negotiated with Hideyoshi. Each side
            was misled by its own envoys: the Chinese told their emperor that Japan would become a vassal, and
            Hideyoshi's agents told him that China sued for peace. His demands were a Ming princess for the Japanese
            emperor, the southern Korean provinces, restored trade and Korean hostages. There was nothing to
            reconcile. Korea meanwhile reformed its army. Early in 1597 hostilities resumed.""",
            date=when(1594, 5, end=(1597, 1)), camera={"center": [128.5, 36.5], "zoom": 6.4},
            entities=[ent(*JOSEON, show=True), ent(*MING, show=True),
                      ent("Toyotomi Hideyoshi", "Q187550", role="demanded the south")])
    st.state("rroute", active=False)
    st.hide("jsouth")

    # 12 ── second invasion
    st.step("chilcheon", "Chilcheollyang and Namwon", "August–September 1597",
            """A Japanese plot fed the court a spy's tip, and officials ordered a surprise sortie; when Yi Sun-sin
            refused it as a trap, King Seonjo had him demoted and jailed. Won Gyun, his successor, sailed with over
            100 ships toward Busan without planning and was destroyed at Chilcheollyang, Japan's only decisive naval
            win of the war. Won was killed after struggling ashore. Only the 13 ships kept back by Pae Sol survived.
            With the sea clear, the armies of Mori Hidemoto and Ukita Hideie marched on Jeonju, and Ukita's force
            took Namwon, held by 6,000 including 3,000 Chinese. The Japanese commander Okochi Hidemoto
            counted 3,725 Korean dead, whose noses were salted and sent to Japan.""",
            date=when(1597, 8, end=(1597, 9)), camera={"center": [128.1, 35.2], "zoom": 7.4},
            entities=[ent(*JOSEON, show=True), ent(*MING, show=True),
                      ent("Won Gyun", "Q379659", role="lost the fleet"),
                      ent("Yi Sun-sin", "Q50184", role="dismissed and jailed"),
                      ent("Mōri Hidemoto", "Q1133105", role="army commander")])
    st.state("namwon", active=True, state="captured", by="j")
    st.state("jroute", active=True, line=chain([BUSAN, JINJU, NAMWON]))
    st.state("chilcheon", active=True, state="contested")
    st.put("wonfleet", start=list(YEOSU_SEA), at=list(CHIL_SEA), move="sail",
           via=[[128.10, 34.60], [128.40, 34.66], [128.45, 34.76], [128.46, 34.80], list(GYEONNAE),
                [128.47, 34.90], [128.50, 34.94]])
    conj(st)
    st.put("jfleet", start=list(BUSAN_SEA), at=[128.63, 35.005], move="sail",
           via=[[128.95, 34.98], [128.75, 35.04], [128.66, 35.04]])
    st.put("jsouth", start=list(BUSAN), at=list(NAMWON), move="attack", via=[list(JINJU)])
    conj(st)

    # 13 ── Myeongnyang
    st.step("myeongnyang", "Myeongnyang", "26 October 1597",
            """On land the Japanese drive north had already been halted on 16 October at Jiksan, where a Ming force
            stood in Kuroda Nagamasa's way. King Seonjo reinstated Yi Sun-sin, who found his navy reduced to the
            thirteen ships Pae Sol had saved. On 26 October in the Myeongnyang Strait he met a Japanese fleet of
            about 133 warships, with some 200 supply ships behind them. Using the narrow passage, he set his ships
            in a battle line that kept the Japanese from bringing their numbers to bear. The Koreans lost no ship,
            destroyed about 30 warships and badly damaged 30 more, and took back the initiative at sea. Still
            outnumbered, Yi then withdrew to the Yellow Sea to resupply, and Japanese ships raided the west coast
            near Yeonggwang.""",
            date=when(1597, 10, end=(1597, 10)), camera={"center": [126.9, 34.7], "zoom": 8.0},
            entities=[ent(*JOSEON, show=True),
                      ent("Yi Sun-sin", "Q50184", role="admiral")])
    st.state("myroute", active=True, line=sea_chain(S_MYEONG))
    st.state("myeongnyang", active=True, state="contested")
    st.hide("wonfleet")
    st.hide("jsouth")
    st.put("kfleet", start=list(YEOSU_SEA), at=[126.30, 34.58], move="sail",
           via=[list(p) for p in S_MYEONG[1:]])
    st.put("jfleet", start=[128.40, 34.66], at=[126.37, 34.54], move="sail",
           via=[[128.25, 34.55], [127.6, 34.28], [126.9, 34.22], [126.70, 34.16], [126.48, 34.22],
                [126.43, 34.35], [126.42, 34.48]])
    conj(st)

    # 14 ── Ulsan
    st.step("ulsan", "The siege of Ulsan", "January 1598",
            """Falling back after the news of Myeongnyang, Katō Kiyomasa's army looted Gyeongju, the old Silla
            capital, destroying temples including Bulguksa, then withdrew to Ulsan. Cut off from supply by sea, the
            Japanese held on in their coastal castles. The Ming opened their first major offensive of the second
            phase at Ulsan on 29 January, catching the garrison of about 7,000 outside its unfinished walls. Some
            36,000 troops nearly took the fort, but a relief army under Mori Hidemoto crossed the river. As more
            Japanese arrived, Ma Gui ordered a retreat; confusion and heavy rain turned it into a rout that cost the
            allies 20,000 men. The south-coast castles held.""",
            date=when(1598, 1, end=(1598, 1)), camera={"center": [129.0, 35.7], "zoom": 7.8},
            entities=[ent(*JOSEON, show=True), ent(*MING, show=True),
                      ent("Mōri Hidemoto", "Q1133105", role="relieved Ulsan")])
    st.state("ulsan", active=True, state="contested")
    st.state("occupied", area=hull(BUSAN, ULSAN, JINJU, SUNCHEON, km=30))
    st.hide("kfleet")
    st.hide("jfleet")
    st.put("ming", start=pt(SEOUL, 0.02, 0.1), at=pt(ULSAN, -0.12, 0.12), move="march",
           via=[list(CHUNGJU), list(DAEGU), list(GYEONGJU)])
    st.put("j2", at=list(ULSAN), move="march")
    conj(st)

    # 15 ── Hideyoshi dies
    st.step("hideyoshi", "Hideyoshi dies", "September–October 1598",
            """In the autumn of 1598 the allies attacked the Japanese forts along the south coast, at Sacheon,
            Ulsan and Suncheon, and all three held. Toyotomi Hideyoshi died on 18 September. The Council of Five
            Elders kept it secret to preserve morale, then in late October ordered all forces withdrawn from Korea.
            Konishi Yukinaga's men at Suncheon were blockaded by sea; Shimazu Yoshihiro gathered a fleet to bring
            them out together. The war that had begun as a road to China would end as an evacuation.""",
            date=when(1598, 9, end=(1598, 10)), camera={"center": [128.2, 35.1], "zoom": 7.4},
            entities=[ent(*JOSEON, show=True), ent(*MING, show=True),
                      ent("Toyotomi Hideyoshi", "Q187550", role="died 18 September"),
                      ent("Shimazu Yoshihiro", "Q1156288", role="commander at Sacheon")])
    st.state("suncheon", active=True, state="contested")
    st.hide("ming")
    st.put("mingw", start=pt(SUNCHEON, -0.3, 0.6), at=pt(SUNCHEON, 0.05, 0.2), move="march")
    st.put("j1", at=list(SUNCHEON_CASTLE), move="march", via=[list(JINJU), list(SACHEON)])
    conj(st)

    # 16 ── Noryang
    st.step("noryang", "Noryang", "16 December 1598",
            """The last battle was the largest and bloodiest. About 500 ships under Shimazu Yoshihiro gathered to
            join the blockaded Konishi and sail home by way of Busan. Yi Sun-sin and the Ming general Chen Lin
            attacked in the narrow Noryang strait in the dark with cannon and fire arrows. By dawn more than half the
            Japanese fleet was scattered or destroyed, but both Yi Sun-sin and the Ming officer Deng Zilong died
            in the pursuit. Konishi slipped away south of Namhae, and the armies embarked at Busan between 21 and 24
            December. The invasion was over.""",
            date=when(1598, 12, end=(1598, 12)), camera={"center": [127.9, 34.9], "zoom": 9.0},
            entities=[ent(*JOSEON, show=True), ent(*MING, show=True),
                      ent("Yi Sun-sin", "Q50184", role="killed in the pursuit"),
                      ent("Chen Lin", "Q1063358", role="Ming admiral"),
                      ent("Konishi Yukinaga", "Q942553", role="escaped by the south")])
    st.state("noryang", active=True, state="contested")
    st.hide("mingw")
    st.put("kfleet", start=list(YEOSU_SEA), at=list(NORYANG_SEA), move="attack",
           via=[[127.80, 34.80], [127.80, 34.90], [127.84, 34.94]])
    st.put("jfleet", start=[128.03, 34.96], at=[127.95, 34.955], move="sail")
    conj(st)

    features = [
        city("tsushima", TSUSHIMA, "Tsushima", name="Tsushima Island", qid="Q52051", kind="port"),
        city("busan", BUSAN, "Busan", name="Busan", kind="port"),
        city("dongnae", DONGNAE, "Dongnae", name="Dongnae", kind="city"),
        city("gyeongju", GYEONGJU, "Gyeongju", name="Gyeongju", qid="Q42097", kind="city"),
        city("sangju", SANGJU, "Sangju", name="Sangju", kind="city"),
        city("chungju", CHUNGJU, "Chungju", name="Chungju", kind="city"),
        city("seoul", SEOUL, "Hanseong", name="Seoul", kind="city"),
        city("kaesong", KAESONG, "Kaesong", name="Kaesong", kind="city"),
        city("pyongyang", PYONGYANG, "Pyongyang", name="Pyongyang", kind="city"),
        city("uiju", UIJU, "Uiju", name="Uiju", kind="city"),
        city("hamhung", HAMHUNG, "Hamhung", name="Hamhung", kind="city"),
        city("hoeryong", HOERYONG, "Hoeryong", name="Hoeryong", kind="city"),
        city("jinju", JINJU, "Jinju", name="Jinju", kind="city"),
        city("namwon", NAMWON, "Namwon", name="Namwon", kind="city"),
        city("ulsan", ULSAN, "Ulsan", name="Ulsan", kind="city"),
        city("suncheon", SUNCHEON, "Suncheon", name="Suncheon", kind="city"),
        site("okpo", OKPO, "Okpo, 1592", "Battle of Okpo", None),
        site("sacheon", SACHEON, "Sacheon, 1592", "Battle of Sacheon", None),
        site("hansan", HANSAN, "Hansan Island, 1592", "Battle of Hansan Island", None),
        site("byeokje", BYEOKJEGWAN, "Byeokjegwan, 1593", "Battle of Byeokjegwan", "Q484029"),
        site("haengju", HAENGJU, "Haengju, 1593", "Battle of Haengju", None),
        site("chilcheon", CHILCHEON, "Chilcheollyang, 1597", "Battle of Chilcheollyang", "Q483088"),
        site("myeongnyang", MYEONGNYANG, "Myeongnyang, 1597", "Battle of Myeongnyang", None),
        site("noryang", NORYANG, "Noryang, 1598", "Battle of Noryang", None),
        march("hroute", "Konishi's march to Pyongyang, 1592",
              chain(L_KONISHI1, L_KONISHI2, L_KONISHI3, L_KONISHI4), route_kind="campaign"),
        march("kroute", "Katō's march to Hoeryong, 1592", chain(L_KATO1, [CHUNGJU, SEOUL], L_KATO2[1:]),
              route_kind="campaign"),
        march("mroute", "Ming advance, 1593", chain(L_MING1, L_MING2), route_kind="campaign"),
        march("rroute", "Japanese withdrawal to Busan, 1593–94", chain(L_RETREAT), route_kind="campaign"),
        march("jroute", "Japanese advance into Jeolla, 1597", chain([BUSAN, JINJU, NAMWON]), route_kind="campaign"),
        march("yroute", "Yi Sun-sin's sorties, 1592", chain(sea_chain(S_YI1), sea_chain(S_YI2)), route_kind="voyage"),
        march("myroute", "Yi Sun-sin to Myeongnyang, 1597", sea_chain(S_MYEONG), route_kind="voyage"),
        region("occupied", "extent", "Japanese-held ground", hull(BUSAN, SANGJU, SEOUL, PYONGYANG, GYEONGJU, km=45), side="j"),
        region("karea", "extent", "Katō's hold on Hamgyong", KATO_AREA, side="j"),
    ]
    return st.doc(
        schema=3, slug="imjin-war", kind="war",
        entity={"name": "Imjin War", "wikidata": "Q576338"},
        title="The Imjin War: Japan's invasions of Korea, 1592–1598", date_label="1592–1598", year=1592,
        period={"start": {"year": 1592, "month": 5}, "end": {"year": 1598, "month": 12}},
        camera={"center": [127.8, 36.5], "zoom": 5.8},
        intro="""In 1592 Toyotomi Hideyoshi, ruler of a newly unified Japan, mobilised about 158,800 soldiers, labourers
        and transport troops to cross Korea and conquer Ming China. Landing at Busan on 23 May, his armies took Hanseong in under three weeks and Pyongyang
        by July. The advance then stalled: Yi Sun-sin's fleet cut the sea supply route, local militias wore down
        the garrisons, and a Ming army drove the Japanese back to the coast. After a failed truce Japan returned in
        1597 and was again stopped, until Hideyoshi's death in September 1598 let the armies go home. The account follows
        the land campaign north from Busan, the naval campaign that decided it, and the second invasion.""",
        outcome="""Japan withdrew at the end of 1598 with nothing gained. Korea suffered most; George H. Jones put the
        war's military and civilian casualties at a million. Ming China bore a heavy financial burden, and the war
        weakened the Toyotomi clan, whose heir Tokugawa Ieyasu displaced.""",
        uncertainty="""All march and sailing routes are reconstructed from the places named along them; the
        waypoints (Daegu, Anbyon, the sea points off Okpo, Hansan, Chilcheollyang, Myeongnyang and Noryang) are
        conjectural. Chilcheollyang was fought in the strait between Geoje and Chilcheon island, where Won Gyun's
        fleet had sat for a week. The extent of Japanese-held ground is approximate, outlined round the named
        towns. Uiju as the court's refuge and the sites of Byeokjegwan and Myeongnyang are set at their modern
        locations. The dates given for the first naval battles conflict with one another, and the Pyongyang siege
        is dated to 5 February 1593 although Kaesong, retaken after Pyongyang, is dated to 19 January. Accounts
        of Haengju differ on the Japanese commander: one names Katō Kiyomasa, another Ukita Hideie with Konishi
        Yukinaga, Kuroda Nagamasa, Ishida Mitsunari and Kobayakawa Takakage. Casualty figures differ widely
        between Korean, Japanese and Chinese accounts.""",
        legend=[{"swatch": "#b91c1c", "label": "Japanese advance (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Korean and naval routes (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Japanese-held ground (approximate)", "style": "fill"}],
        sources=[{"title": "Imjin War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Imjin_War", "kind": "web"}],
        sides=[{"id": "j", "name": "Japan", "color": "#b91c1c", "polity": {"name": JAPAN[0], "wikidata": JAPAN[1]}},
               {"id": "k", "name": "Joseon", "color": "#1d4ed8", "polity": {"name": JOSEON[0], "wikidata": JOSEON[1]}},
               {"id": "m", "name": "Ming China", "color": "#ca8a04", "polity": {"name": MING[0], "wikidata": MING[1]}}],
        units=[{"id": "j1", "side": "j", "kind": "army", "label": "Konishi's First Division"},
               {"id": "j2", "side": "j", "kind": "army", "label": "Katō's Second Division"},
               {"id": "jsouth", "side": "j", "kind": "army", "label": "Ukita Hideie's army"},
               {"id": "jfleet", "side": "j", "kind": "fleet", "label": "Japanese fleet"},
               {"id": "kfleet", "side": "k", "kind": "fleet", "label": "Yi Sun-sin's fleet"},
               {"id": "wonfleet", "side": "k", "kind": "fleet", "label": "Won Gyun's fleet"},
               {"id": "kwon", "side": "k", "kind": "army", "label": "Kwon Yul's garrison"},
               {"id": "ming", "side": "m", "kind": "army", "label": "Ming army"},
               {"id": "mingw", "side": "m", "kind": "army", "label": "Ming western force"}],
        features=features,
    )
