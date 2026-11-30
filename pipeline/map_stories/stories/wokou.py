"""Wokou, 1223-1600 - map story builder (schema 3, campaign).
Sources: Wikipedia articles Wokou and Ōei Invasion, read through brief and research.
Anchors: Tsushima, Iki, Tanegashima, Ningbo, Geoje, Manila, Aparri, Lingayen from P625/OSM; Jinpo is placed at Gunsan (conjectural);
Shuangyu from Wikidata. Reconstructed: all raid routes and raided-coast regions (schematic, conjectural).
The Philippine episodes stay west of the antimeridian; no trans-Pacific leg."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

TSUSHIMA = (129.333, 34.417)
IKI = (129.717, 33.783)
GOTO = (129.05, 32.9)
HIRADO = (129.554, 33.368)
TANEGASHIMA = (130.981, 30.574)
GEOJE = (128.621, 34.880)
BUSAN = (129.04, 35.10)
GUNSAN = (126.737, 35.968)
SEOUL = (126.978, 37.566)
MOKPO = (126.39, 34.81)
NINGBO = (121.549, 29.875)
SHUANGYU = (122.10, 29.73)
TAIZHOU = (121.416, 28.658)
CHONGWU = (118.913, 24.899)
HANGZHOU_BAY = (121.0, 30.35)
MANILA = (120.98, 14.59)
LINGAYEN = (120.231, 16.021)
APARRI = (121.637, 18.357)

JOSEON = ("Joseon", "Q28179")
MING = ("Ming dynasty", "Q9903")

R_KOREA_SOUTH = [(126.39, 34.81), (127.7, 34.7), (128.62, 34.88), (129.04, 35.10)]
ROUTE_KOREA = [TSUSHIMA, (128.9, 34.8), GEOJE, (128.4, 34.55), (127.7, 34.3), (126.95, 34.05), (126.3, 34.1), (125.8, 34.5), MOKPO]
ROUTE_NORTH = [MOKPO, (125.8, 34.9), (126.0, 35.3), (126.3, 35.85), (126.1, 36.5), (125.95, 36.9), (126.25, 37.2), (126.5, 37.4)]
ROUTE_CHINA = [SHUANGYU, (122.3, 29.1), (121.85, 28.5), (121.0, 27.2), (120.4, 26.0), (120.05, 25.25), (119.25, 24.75), CHONGWU]
ROUTE_TO_CHINA = [GOTO, (126.0, 31.5), (123.5, 30.3), SHUANGYU]
ROUTE_LUZON = [(119.9, 23.8), (120.1, 22.3), (120.3, 21.2), (120.9, 18.8), (121.2, 18.7), APARRI]
ROUTE_LIMAHONG = [(119.9, 23.8), (120.1, 22.3), (120.0, 20.0), (119.8, 18.0), (119.5, 16.6), (119.6, 15.3), (120.0, 14.45), (120.6, 14.33), MANILA]
ROUTE_LIMAHONG2 = [MANILA, (120.6, 14.33), (120.0, 14.55), (119.7, 15.3), (119.65, 16.55), (120.25, 16.4), LINGAYEN]
SATSUMA_COAST = (130.15, 31.6)
GAEGYEONG_NOTE = (126.6, 37.9)


def build() -> dict:
    st = Story()
    ent_wk = lambda **k: ent("Wokou", "Q697605", role="the raiders", **k)

    st.step("origins", "Raiders from the island belt", "13th century", """Korean and Chinese records call these raiders wokou, Japanese pirates, a word first recorded for raiders whom Gwanggaeto the Great of Goguryeo defeated in 404. In the 13th century wokou established themselves around Tsushima and raided the Korean mainland; the History of Goryeo records 529 wokou raids between 1223 and 1392. Tsushima had almost no land to cultivate, and its islanders lived by fishing and trading. The early wokou mostly camped on the outlying islands of the Japanese archipelago, and they raided Japanese as well as Chinese and Koreans. The prevailing view, set out by Shōsuke Murai in 1988, is that they came from several ethnic groups rather than one nation.""",
            date=when(1223, end=(1273,)),
            camera={"center": [127.5, 34.3], "zoom": 5.2},
            entities=[ent_wk(), ent("Goryeo", "Q28208", show=False, role="raided kingdom")])
    for f in ("tsushima", "iki", "goto"):
        st.state(f, active=True)
    for fid in ("route-north", "route-oei", "route-china", "route-luzon", "south-coast", "china-coast"):
        st.state(fid, active=False)
    st.state("route-korea", active=True, line=sea_chain(ROUTE_KOREA[:2]))
    st.put("wk", start=list(TSUSHIMA), at=[128.9, 34.8], move="sail")
    conj(st)

    st.step("mongols", "After the Mongol invasions", "after 1274 and 1281", """Kublai Khan of the Yuan dynasty launched the Mongol invasions of Japan in 1274 and 1281, after Goryeo had submitted as a vassal; both failed. The war significantly reduced the coastal defences of China and Korea, and the people of Tsushima, Iki and the Gotō Islands fell into extreme poverty. For these reasons the wokou gradually stepped up their looting of the Chinese and Korean coasts, and historians date the "early wokou" from these invasions.""",
            date=when(1274, end=(1299,)),
            camera={"center": [127.5, 34.3], "zoom": 5.2},
            entities=[ent("Mongol invasions of Japan", "Q208156", role="the cause of the early wave")])
    st.state("route-korea", line=sea_chain(ROUTE_KOREA[:3]))
    st.put("wk", at=list(GEOJE), move="sail", via=[(128.9, 34.8)])
    conj(st)

    st.step("korea-south", "Annual raids on the southern provinces", "from about 1350", """According to Korean records, the wokou were particularly rampant from roughly 1350. They invaded the southern provinces of Jeolla and Gyeongsang almost every year, carrying off people and property, and then moved north into the Chungcheong and Gyeonggi areas.""",
            date=when(1350, end=(1376,)),
            camera={"center": [127.2, 35.6], "zoom": 5.6},
            entities=[ent("Jeolla", "Q715812", role="raided province"), ent("Gyeongsang Province", "Q698206", role="raided province")])
    st.state("route-korea", line=sea_chain(ROUTE_KOREA))
    st.state("south-coast", active=True, state="infected", area=hull(*R_KOREA_SOUTH, km=45))
    st.put("wk", at=list(MOKPO), move="sail", via=ROUTE_KOREA[3:-1])
    conj(st)

    st.step("north", "Raids reach Chungcheong and Gyeonggi", "late 14th century", """From the southern provinces the raiders moved north into Chungcheong and Gyeonggi, the area around the Goryeo capital, Gaegyeong. In the reign of King U (1374–1388) there were 378 raids, an average of 27 a year, which threatened not only the south coast but also Gaegyeong itself and reached deep into the interior.""",
            date=when(1377),
            camera={"center": [126.9, 36.0], "zoom": 5.8},
            entities=[ent("Goryeo", "Q28208", role="raided kingdom")])
    st.state("route-north", active=True, line=sea_chain(ROUTE_NORTH))
    st.state("south-coast", state="peak")
    st.put("wk", at=[126.5, 37.4], move="sail", via=ROUTE_NORTH[1:-1])
    conj(st)
    st.note(GAEGYEONG_NOTE, "Capital region threatened", "event")

    st.step("jinpo", "Guns against the raiders", "1380", """Goryeo had founded an Office of Gunpowder Weapons in 1377, and the raiders had no such weapons. The History of Goryeo records sea battles in 1380 in which a hundred warships were sent to Jinpo to rout the pirates there, releasing 334 captives. Wokou sorties decreased thereafter. Gunpowder weapons effectively drove the wokou out, although the office was abolished twelve years after its founding.""",
            date=when(1380),
            camera={"center": [127.0, 35.9], "zoom": 6.2},
            entities=[ent("Goryeo", "Q28208", show=False, role="sent the fleet to Jinpo")])
    st.state("jinpo", active=True, state="held")
    st.state("south-coast", state="recovered")
    st.put("wk", at=list(GUNSAN), move="sail", via=[(126.25, 37.2), (125.95, 36.9), (126.1, 36.5), (126.3, 35.85)])
    conj(st)
    st.hide("wk")
    st.put("kr", start=[126.2, 35.7], at=list(GUNSAN), move="advance")
    conj(st)

    st.step("suppress", "Strikes at the islands", "1389 and 1396", """Before the great expedition, Korea had twice struck at Tsushima. In February 1389 a Goryeo fleet of about 100 ships under General Pak Wi cleared the island of wokou, burned 300 ships and rescued more than 100 Korean prisoners. Raiding waned but did not end after Joseon replaced Goryeo: there were 53 incursions from 1393 to 1397, and in August 1396 a fleet of 120 warships attacked Dongnae in Gyeongsang. A second expedition from December 1396, under Kim Sa-hyeong, Namjae and Yi Mu, was sent to suppress Tsushima and Iki. Diplomacy had been tried earlier: in 1377 the envoy Jeong Mong-ju went to Kyushu, where the governor Imagawa Sadayo defeated many pirate bands and returned captured people and property to Korea.""",
            date=when(1389, end=(1396, 12)),
            camera={"center": [128.6, 34.5], "zoom": 6.0},
            entities=[ent("Goryeo", "Q28208", show=False, role="first expedition, 1389"), ent(*JOSEON, show=True, role="second expedition, 1396"), ent("Imagawa Sadayo", "Q281350", role="Kyushu governor"), ent("Jeong Mong-ju", "Q469423", role="Korean envoy, 1377")])
    st.put("kr", start=list(GUNSAN), at=list(TSUSHIMA), move="sail", via=[(126.3, 35.85), (126.0, 35.3), (125.8, 34.9), (125.8, 34.5), (126.3, 34.1), (126.95, 34.05), (127.7, 34.3), (128.4, 34.55), (128.9, 34.6)])
    conj(st)

    st.step("ningbo1405", "Pirates sent to Ningbo", "1405", """In 1405 Ashikaga Yoshimitsu, shogun from 1368 to 1394 and retired from all public offices since 1395, sent 20 captured pirates to China, where they were boiled in a cauldron in Ningbo. In retirement Yoshimitsu received envoys from the Ming court and forged a Sino-Japanese trade agreement that endured for over a century. Wokou raiding continued in Ming China and peaked in the mid-16th century.""",
            date=when(1405),
            camera={"center": [125.0, 31.5], "zoom": 4.6},
            entities=[ent("Ashikaga Yoshimitsu", "Q248381", role="sent the captives"), ent(*MING, show=True, role="received them")])
    st.hide("kr")
    st.state("ningbo", active=True)

    st.step("oei1419", "The Ōei Invasion of Tsushima", "June to July 1419", """General Yi Chongmu's fleet of 227 ships and 17,285 soldiers sailed from Geoje Island for Tsushima on 19 June 1419, the largest operation against the wokou. According to the Veritable Records of the Joseon Dynasty, on 20 June the Koreans captured 129 wokou ships, burned 1,939 houses, killed 114 people and rescued 131 Chinese captives; on 29 June more than 100 Korean soldiers were killed, a toll the record of 10 July corrected to 180. Japanese records give 2,500 Korean dead, and the diary Kanmon Nikki more than 3,700. The army withdrew to Geoje on 3 July and, after its losses and with the weather worsening, gave up a new landing.""",
            date=when(1419, 6, end=(1419, 7)),
            camera={"center": [129.0, 34.7], "zoom": 6.5},
            entities=[ent("Ōei Invasion", "Q701121", role="the expedition"), ent("Yi Chongmu", "Q484608", role="Korean general"), ent(*JOSEON, show=True, role="sent the fleet"), ent("Sō clan", "Q1064889", role="lords of Tsushima")])
    st.hide("wk")
    st.put("kr", start=list(GEOJE), at=list(TSUSHIMA), move="sail", via=[(129.0, 34.7)])
    conj(st)
    st.state("route-oei", active=True, line=sea_chain([GEOJE, (129.0, 34.7), TSUSHIMA]))

    st.step("gyehae", "The Treaty of Gyehae", "1443", """In 1443 Joseon concluded the Treaty of Gyehae with Sō Sadamori of Tsushima. It provided for the suppression of the wokou and legitimized trade between Tsushima and three Korean ports, allowing 50 Japanese trading ships a year, and it gave the Sō clan a monopoly of Japanese trade with Korea. Wokou activity along the Korean peninsula calmed down, but it continued on the coast of Ming China.""",
            date=when(1443),
            camera={"center": [129.0, 34.6], "zoom": 6.0},
            entities=[ent("Treaty of Gyehae", "Q703454", role="agreement"), ent(*JOSEON, show=True, role="signatory"), ent("Sō clan", "Q1064889", role="trade privileges")])
    st.hide("kr")
    st.state("busan", active=True)
    st.state("south-coast", active=False)
    st.state("route-oei", active=False)
    st.state("route-korea", active=False)
    st.state("route-north", active=False)

    st.step("ningbo1523", "The Ningbo incident and the smugglers", "1523 to 1540s", """After the 1523 Ningbo incident, order collapsed on offshore islands of Zhejiang and Fujian such as Shuangyu. The Ming trade bans had outlawed maritime trade and reduced China's navy, which could not combat the growing smuggling, and the wokou came to control the southeastern coast. Although wokou means "Japanese pirates", the major groups of the 16th century were led by Chinese traders whose livelihoods the bans had halted. Many Chinese officials had relations with the pirates and profited from the piracy, which made central control difficult.""",
            date=when(1523, end=(1542,)),
            camera={"center": [122.0, 29.0], "zoom": 6.0},
            entities=[ent(*MING, show=True, role="imposed the trade ban")])
    st.state("shuangyu", active=True, state="founded")
    st.state("ningbo", active=True)
    st.put("wk", start=list(GOTO), at=list(SHUANGYU), move="sail", via=ROUTE_TO_CHINA[1:-1])
    st.state("route-china", active=True, line=sea_chain(ROUTE_TO_CHINA))
    conj(st)

    st.step("tanegashima", "Wang Zhi and the Portuguese", "1543", """The Portuguese reached Japan in 1543, landing at Tanegashima in the south. The wokou merchant-mediator Wang Zhi helped them speak to the local lord. The historian Sanjay Subrahmanyam argues that the wokou also stimulated clandestine private trade along the Fujian and Zhejiang coasts between local traders and the Portuguese, which allowed travellers and Jesuit missionaries such as Francis Xavier to record much information about China in the 1540s and early 1550s.""",
            date=when(1543),
            camera={"center": [126.0, 31.0], "zoom": 5.0},
            entities=[ent("Wang Zhi", "Q7967778", role="wokou merchant-mediator"), ent("Francis Xavier", "Q163900", role="Jesuit who recorded China")])
    st.state("tanegashima", active=True)
    st.put("wk", at=list(TANEGASHIMA), move="sail", via=[(124.0, 30.2), (127.0, 31.0)])
    st.state("route-china", line=sea_chain(ROUTE_TO_CHINA, [SHUANGYU, TANEGASHIMA]))
    conj(st)

    st.step("jiajing", "The Jiajing raids", "1550s", """In the 1550s the Jiajing wokou raids terrorised the coast of China. Two Ming commanders became known for fighting them. Yu Dayou was a general assigned to defend the coast against the wokou. In 1553 the young Qi Jiguang became Assistant Regional Military Commissioner, charged with taking on the wokou attacking the east coast, and on the eve of the following year he was promoted to full commissioner in Zhejiang for his successes. Some of the coastal forts built against the wokou still stand in Zhejiang and Fujian, among them the restored Pucheng and Chongwu fortresses.""",
            date=when(1553, end=(1555,)),
            camera={"center": [121.0, 28.0], "zoom": 5.6},
            entities=[ent("Jiajing Emperor", "Q10011", role="Ming emperor"), ent("Qi Jiguang", "Q439768", role="Ming commander"), ent("Yu Dayou", "Q2549495", role="Ming commander"), ent(*MING, show=True, role="defender")])
    st.state("china-coast", active=True, state="infected", area=hull(NINGBO, TAIZHOU, CHONGWU, HANGZHOU_BAY, km=35))
    st.state("chongwu", active=True)
    st.state("route-china", line=sea_chain(ROUTE_CHINA))
    st.put("wk", at=list(CHONGWU), move="sail", via=[(123.0, 29.6)] + ROUTE_CHINA[1:-1])
    conj(st)
    st.put("mg", start=[120.6, 29.95], at=list(TAIZHOU), move="march", via=[(120.8, 29.3)])
    conj(st)

    st.step("captives", "Captives carried to Kyushu", "1556", """The wokou were involved in human trafficking and slavery in Japan around the 1550s. Zheng Shungong's 1556 report noted 200 to 300 Chinese slaves in Satsuma, a province on the island of Kyushu, treated "like cattle" for labour, a fate shared by many Japanese.""",
            date=when(1556),
            camera={"center": [126.0, 31.0], "zoom": 5.0},
            entities=[ent("Satsuma Province", "Q667475", role="where the slaves were held")])
    st.state("china-coast", state="peak")
    st.hide("mg")
    st.put("wk", start=list(CHONGWU), at=list(SATSUMA_COAST), move="sail", via=[(121.0, 26.0), (124.0, 28.0), (129.5, 31.2)])
    conj(st)
    st.note((130.48, 31.76), "Satsuma", "label")

    st.step("luzon", "Limahong and the Cagayan battles", "1574 to 1582", """The wokou also reached the Philippines. In 1574 the Chinese pirate and warlord Limahong twice attempted, and failed, to take the Spanish city of Manila. He then sailed north into Lingayen Gulf and built a fort on the Agno River delta in Pangasinan, a temporary pirate state in Caboloan, until Spanish and Luzon forces besieged it for several months and he escaped. Aparri in northern Luzon was established as a pirate city-state under wokou patronage, and in 1582 the area around it saw the Cagayan battles, in which Spanish soldiers defeated the wokou and forced them to leave.""",
            date=when(1574, end=(1582,)),
            camera={"center": [121.0, 17.8], "zoom": 5.2},
            entities=[ent("Limahong", "Q706515", role="Chinese pirate-warlord"), ent("1582 Cagayan battles", "Q8348305", role="battles near Aparri")])
    st.hide("mg")
    st.state("aparri", active=True, state="founded")
    st.state("manila", active=True)
    st.state("lingayen", active=True)
    st.state("route-luzon", active=True, line=sea_chain(ROUTE_LIMAHONG, ROUTE_LIMAHONG2))
    st.put("wk", start=list(CHONGWU), at=list(APARRI), move="sail", via=ROUTE_LUZON[:-1])
    conj(st)

    st.step("end", "Disappearance by the 17th century", "to 1600", """Chinese reprisals and strong clampdowns on pirates by the Japanese authorities saw the wokou disappear by the 17th century. Some of the coastal forts built against them can still be found in Zhejiang and Fujian, among them the ruins of the Liu'ao Fortress in Fujian.""",
            date=when(1600),
            camera={"center": [123.0, 28.0], "zoom": 4.2},
            entities=[ent(*MING, show=True, role="reprisals"), ent("Wokou", "Q697605", role="the raiders")])
    st.hide("wk")
    st.state("china-coast", state="recovered")

    features = [
        city("tsushima", TSUSHIMA, "Tsushima", name="Tsushima Island", qid="Q52051", kind="site"),
        city("iki", IKI, "Iki", name="Iki Island", qid="Q494914", kind="site"),
        city("goto", GOTO, "Gotō Islands", name="Gotō Islands", kind="site"),
        city("tanegashima", TANEGASHIMA, "Tanegashima", name="Tanegashima", qid="Q696228", kind="port"),
        city("ningbo", NINGBO, "Ningbo", name="Ningbo", qid="Q42780", kind="port"),
        city("shuangyu", SHUANGYU, "Shuangyu", name="Shuangyu", kind="port"),
        city("chongwu", CHONGWU, "Chongwu fort", name="Chongwu", kind="site"),
        city("busan", BUSAN, "Busan", name="Busan", kind="port"),
        city("aparri", APARRI, "Aparri", name="Aparri", kind="port"),
        city("manila", MANILA, "Manila", name="Manila", kind="port"),
        city("lingayen", LINGAYEN, "Lingayen (Caboloan)", name="Lingayen", kind="port"),
        site("jinpo", GUNSAN, "Jinpo, 1380 (conjectural)", "Jinpo", None),
        march("route-korea", "Raids on Korea", sea_chain(ROUTE_KOREA), route_kind="campaign"),
        march("route-north", "Raids northward", sea_chain(ROUTE_NORTH), route_kind="campaign"),
        march("route-oei", "Ōei Invasion, 1419", sea_chain([GEOJE, (129.0, 34.7), TSUSHIMA]), route_kind="campaign"),
        march("route-china", "Raids on the Chinese coast", sea_chain(ROUTE_TO_CHINA), route_kind="campaign"),
        march("route-luzon", "Limahong's fleet, 1574", sea_chain(ROUTE_LIMAHONG, ROUTE_LIMAHONG2), route_kind="campaign"),
        region("south-coast", "affected", "Korean south coast raided", hull(*R_KOREA_SOUTH, km=45), side="w"),
        region("china-coast", "affected", "Chinese coast raided", hull(NINGBO, TAIZHOU, CHONGWU, HANGZHOU_BAY, km=35), side="w"),
    ]
    return st.doc(
        schema=3, slug="wokou", kind="campaign",
        entity={"name": "Wokou", "wikidata": "Q697605"},
        title="The wokou raids, 1223-1600", date_label="1223-1600", year=1223,
        period={"start": {"year": 1223}, "end": {"year": 1600}},
        camera={"center": [124.0, 31.0], "zoom": 4.2},
        intro="""Wokou means "Japanese pirates", but the raiders who struck the coasts of Korea and China from islands in the Sea of Japan and the East China Sea were of various East Asian ethnicities, and in the 16th century mostly non-Japanese. This story follows them from the 13th century to their disappearance by the 17th. The early wokou, based on islands such as Tsushima, Iki and the Gotō Islands, intensified their raids after the Mongol invasions of Japan and were met by Korean gunpowder weapons, three expeditions to Tsushima and, in 1443, a trade treaty. The later wokou, whose major groups were led by Chinese traders cut off by the Ming trade bans, peaked in the Jiajing raids of the 1550s and reached the Philippines.""",
        outcome="Wokou activity in Korea declined after the Treaty of Gyehae in 1443; in China it peaked in the 1550s, and Chinese reprisals and Japanese clampdowns saw the wokou disappear by the 17th century.",
        uncertainty="All routes and the two raided-coast regions are schematic reconstructions: provinces, coasts and a few places are recorded, not tracks. Jinpo is placed at the Geum estuary near Gunsan by inference. The History of Goryeo's count of raids begins in 1223, but no first raid is described, and the move north into Chungcheong and Gyeonggi is not dated; it is set at 1377 for sequence. Korean losses in the Ōei Invasion are disputed: the Veritable Records of the Joseon Dynasty give more than 100 killed on 29 June, corrected to 180 in the record of 10 July; Japanese records give 2,500 (attributed both to Sō clan documents and to the later-compiled Taishuu Chronenryaku), and the diary Kanmon Nikki, citing a report by Shōni Mitsusada, more than 3,700 killed by 2 July. Limahong's fort on the Agno River delta is placed at Lingayen, approximately. Who the wokou were is debated: in 1966 Takeo Tanaka proposed that the early wokou were Koreans living on the outlying islands, while Shōsuke Murai's 1988 view that they came from several ethnic groups now prevails; for the later wokou, the History of Ming puts a 1555 raiding party at 30% Japanese, and Censor Du Zhonglu's 1553 memorial at 10% \"barbarian people\", 20% Ryukyuans and the rest from the Fujian and Ningbo areas.",
        legend=[{"swatch": "#b91c1c", "label": "Raided coast (conjectural)", "style": "fill"}, {"swatch": "#1d4ed8", "label": "Raid or expedition route (reconstructed)", "style": "line"}],
        sources=[{"title": "Wokou - Wikipedia", "url": "https://en.wikipedia.org/wiki/Wokou", "kind": "web"}, {"title": "Ōei Invasion - Wikipedia", "url": "https://en.wikipedia.org/wiki/%C5%8Cei_Invasion", "kind": "web"},
                 {"title": "Mongol invasions of Japan - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mongol_invasions_of_Japan", "kind": "web"},
                 {"title": "Ashikaga Yoshimitsu - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ashikaga_Yoshimitsu", "kind": "web"},
                 {"title": "Limahong - Wikipedia", "url": "https://en.wikipedia.org/wiki/Limahong", "kind": "web"},
                 {"title": "1582 Cagayan battles - Wikipedia", "url": "https://en.wikipedia.org/wiki/1582_Cagayan_battles", "kind": "web"}],
        sides=[{"id": "w", "name": "Wokou", "color": "#b91c1c", "polity": {"name": "Wokou", "wikidata": "Q697605"}},
               {"id": "k", "name": "Joseon and Goryeo", "color": "#1d4ed8", "polity": {"name": JOSEON[0], "wikidata": JOSEON[1]}},
               {"id": "m", "name": "Ming China", "color": "#ca8a04", "polity": {"name": MING[0], "wikidata": MING[1]}}],
        units=[{"id": "wk", "side": "w", "kind": "fleet", "label": "Wokou raiders"},
               {"id": "kr", "side": "k", "kind": "fleet", "label": "Korean fleet"},
               {"id": "mg", "side": "m", "kind": "army", "label": "Ming coastal army"}],
        features=features,
    )
