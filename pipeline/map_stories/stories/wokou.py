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
ROUTE_KOREA = [TSUSHIMA, (128.9, 34.8), GEOJE, (127.5, 34.6), MOKPO]
ROUTE_NORTH = [MOKPO, (126.2, 35.5), GUNSAN, (126.3, 36.7), (126.5, 37.4)]
ROUTE_CHINA = [SHUANGYU, NINGBO, TAIZHOU, (120.5, 27.2), (119.6, 25.9), CHONGWU]
ROUTE_TO_CHINA = [GOTO, (126.0, 31.5), (123.5, 30.3), SHUANGYU]
ROUTE_LUZON = [(120.3, 25.0), (120.3, 21.5), APARRI]
ROUTE_LUZON2 = [APARRI, (120.2, 17.2), LINGAYEN, (120.4, 15.2), MANILA]


def build() -> dict:
    st = Story()
    ent_wk = lambda **k: ent("Wokou", "Q697605", role="the raiders", **k)

    st.step("origins", "Raiders from the island belt", "13th century", """The span opens with the earliest raiding that Korean and Chinese records call wokou, Japanese pirates. The bands came from small islands in the Sea of Japan and East China Sea: Tsushima, Iki and the Gotō Islands off Kyushu, poor places where farming could not carry the people. The word itself is far older, and the crews were never one nation. This opening picture is deliberately schematic: the sources used here give the raiders' home waters and the two coasts they struck, not a dated first raid.""",
            date=when(1223, end=(1273,)),
            camera={"center": [127.5, 34.3], "zoom": 5.2},
            entities=[ent_wk(), ent(*JOSEON, show=False, role="later target")])
    for f in ("tsushima", "iki", "goto"):
        st.state(f, active=True)
    for fid in ("route-north", "route-oei", "route-china", "route-luzon", "south-coast", "china-coast"):
        st.state(fid, active=False)
    st.state("route-korea", active=True, line=chain(ROUTE_KOREA[:2]))
    st.put("wk", start=list(TSUSHIMA), at=[128.9, 34.8], move="sail")
    conj(st)

    st.step("mongols", "After the Mongol invasions", "1274 to 1280s", """The Mongol invasions of Japan in 1274 and later left the island communities poorer and the coasts of Korea and China worse defended, since both had been drawn into the war. Under those conditions the raiding from Tsushima, Iki and the Gotō Islands grew bolder. The Korean annals later ran the wave together year after year, and the Mongol-era collapse of coast defence is the explanation the sources give for it.""",
            date=when(1274, end=(1299,)),
            camera={"center": [127.5, 34.3], "zoom": 5.2},
            entities=[ent("Mongol invasions of Japan", "Q208156", role="the cause of the early wave")])
    st.state("route-korea", line=chain(ROUTE_KOREA[:3]))
    st.put("wk", at=list(GEOJE), move="sail", via=[(128.9, 34.8)])
    conj(st)

    st.step("korea-south", "Annual raids on the southern provinces", "from about 1350", """Korean records call the wokou especially rampant from roughly 1350. They struck Jeolla and Gyeongsang, the southern coast of Korea, almost every year. Then they pushed north into Chungcheong and the Gyeonggi region around the capital. Rice stores, ships and captives were the targets. The raiders moved by sea and river and the line here is a schematic of that northward drift.""",
            date=when(1350, end=(1376,)),
            camera={"center": [127.2, 35.6], "zoom": 5.6},
            entities=[ent("Jeolla", "Q715812", role="raided province"), ent("Gyeongsang Province", "Q698206", role="raided province")])
    st.state("route-korea", line=chain(ROUTE_KOREA))
    st.state("south-coast", active=True, state="infected", area=hull(*R_KOREA_SOUTH, km=45))
    st.put("wk", at=list(MOKPO), move="sail", via=[(128.9, 34.8), (127.5, 34.6)])
    conj(st)

    st.step("north", "Raids reach Chungcheong and Gyeonggi", "late 14th century", """The sources describe the raiding as moving northwards from the southern provinces to Chungcheong and Gyeonggi. Gyeonggi Province, the area around the capital, is named in the account. The date of each thrust is not given, so the step sits in the decades before 1380 and the route up the west coast is reconstructed from the order of provinces named, not traced from the sources.""",
            date=when(1377),
            camera={"center": [126.9, 36.0], "zoom": 5.8},
            entities=[ent("Gyeonggi Province", "Q20937", role="the capital region")])
    st.state("route-north", active=True, line=chain(ROUTE_NORTH))
    st.state("south-coast", state="peak")
    st.put("wk", at=[126.5, 37.4], move="sail", via=ROUTE_NORTH[1:-1])
    conj(st)
    st.note((126.9, 37.0), "Capital region threatened", "event")

    st.step("jinpo", "Guns against the raiders", "1380", """Goryeo had founded an Office of Gunpowder Weapons in 1377, and the raiders had no such weapons. In 1380 the History of Goryeo records a sea battle at Jinpo, where a hundred warships were sent against the pirates and 334 captives were released. Sorties decreased after that. The office was closed twelve years later, but the gunpowder edge had done its work. Jinpo is placed at the mouth of the Geum river near Gunsan, which is a reconstruction.""",
            date=when(1380),
            camera={"center": [127.0, 35.9], "zoom": 6.2},
            entities=[ent(*JOSEON, show=False, role="successor state")])
    st.state("jinpo", active=True, state="held")
    st.state("south-coast", state="recovered")
    st.put("wk", at=list(GUNSAN), move="retreat")
    st.hide("wk")
    st.put("kr", start=[126.6, 35.7], at=list(GUNSAN), move="advance")

    st.step("suppress", "Strikes at the islands", "1389 and 1396", """Before the great expedition, Korea had twice struck at Tsushima. The Ōei Invasion article names a first suppression in February 1389 and a second in December 1396, both meant to end piracy in the strait. They did not. Korean diplomacy ran in parallel: the envoy Jeong Mong-ju went to Japan, where the Kyushu governor Imagawa Sadayo suppressed pirates and sent captured people and property back to Korea.""",
            date=when(1389, end=(1396, 12)),
            camera={"center": [128.6, 34.5], "zoom": 6.0},
            entities=[ent(*JOSEON, show=True, role="launched the raids on Tsushima"), ent("Imagawa Sadayo", "Q281350", role="Kyushu governor"), ent("Jeong Mong-ju", "Q469423", role="Korean envoy")])
    st.put("kr", start=list(GUNSAN), at=list(TSUSHIMA), move="sail", via=[(126.5, 34.6), (128.6, 34.5)])
    conj(st)

    st.step("ningbo1405", "Pirates sent to Ningbo", "1405", """Japan and Ming China also dealt with the problem. In 1405 the shogun Ashikaga Yoshimitsu sent twenty captured pirates to China, where they were boiled in a cauldron at Ningbo. The gesture shows the Japanese central authority acting against the raiders and offering them to the Ming court as part of its dealings with it. It did not end raiding on the Chinese coast, which grew again in the sixteenth century.""",
            date=when(1405),
            camera={"center": [125.0, 31.5], "zoom": 4.6},
            entities=[ent("Ashikaga Yoshimitsu", "Q248381", role="sent the captives"), ent(*MING, show=True, role="received them")])
    st.hide("kr")
    st.state("ningbo", active=True)
    st.put("wk", start=list(TSUSHIMA), at=list(NINGBO), move="sail", via=[(127.0, 32.5), (124.0, 30.8)])
    conj(st)

    st.step("oei1419", "The Ōei Invasion of Tsushima", "June to July 1419", """General Yi Chongmu sailed from Geoje Island on 19 June 1419 with 227 ships and 17,285 men, the largest operation against the wokou. On 20 June the Koreans seized 129 pirate ships, burned 1,939 houses, killed 114 people and freed 131 Chinese captives. On 29 June more than 100 soldiers were killed, a number later corrected to 180; Sō clan records give 2,500. Worsening weather and losses led the army to withdraw to Geoje on 3 July.""",
            date=when(1419, 6, end=(1419, 7)),
            camera={"center": [129.0, 34.7], "zoom": 6.5},
            entities=[ent("Ōei Invasion", "Q701121", role="the expedition"), ent("Yi Chongmu", "Q484608", role="Korean general"), ent(*JOSEON, show=True, role="sent the fleet"), ent("Sō clan", "Q1064889", role="lords of Tsushima")])
    st.hide("wk")
    st.put("kr", start=list(GEOJE), at=list(TSUSHIMA), move="sail", via=[(129.0, 34.7)])
    st.state("route-oei", active=True, line=chain([GEOJE, (129.0, 34.7), TSUSHIMA]))

    st.step("gyehae", "The Treaty of Gyehae", "1443", """In 1443 Joseon concluded the Treaty of Gyehae with Sō Sadamori of Tsushima, which gave the Sō clan trade privileges. Raiding along the Korean peninsula calmed down after that. The sources frame it as the end of the early wokou: a licensed trade at Korean ports took the place of the raid, and the Korean problem faded while the Chinese one was about to return.""",
            date=when(1443),
            camera={"center": [129.0, 34.6], "zoom": 6.0},
            entities=[ent("Treaty of Gyehae", "Q703454", role="agreement"), ent(*JOSEON, show=True, role="signatory"), ent("Sō clan", "Q1064889", role="trade privileges")])
    st.hide("kr")
    st.state("busan", active=True)
    st.state("south-coast", active=False)
    st.state("route-oei", active=False)

    st.step("ningbo1523", "The Ningbo incident and the smugglers", "1523 to 1540s", """After the 1523 Ningbo incident, order collapsed on the offshore islands of Zhejiang and Fujian such as Shuangyu. The Ming ban on private maritime trade shrank the navy and left smuggling to grow, and Chinese traders cut off from legal trade took to it. Officials with ties to the pirates profited, which made central control hard. The sources stress that sixteenth-century wokou were largely Chinese-led.""",
            date=when(1523, end=(1542,)),
            camera={"center": [122.0, 29.0], "zoom": 6.0},
            entities=[ent(*MING, show=True, role="imposed the trade ban")])
    st.state("shuangyu", active=True, state="founded")
    st.state("ningbo", active=True)
    st.put("wk", start=list(GOTO), at=list(SHUANGYU), move="sail", via=ROUTE_TO_CHINA[1:-1])
    st.state("route-china", active=True, line=chain(ROUTE_TO_CHINA))
    conj(st)

    st.step("tanegashima", "Wang Zhi and the Portuguese", "1543", """The Portuguese reached Japan in 1543, landing at Tanegashima in the south. The wokou merchant-mediator Wang Zhi helped them speak to the local lord. Subrahmanyam argues that the pirates also stimulated clandestine private trade on the Fujian and Zhejiang coasts with the Portuguese, which let travellers and Jesuits such as Francis Xavier record information about China in the 1540s and early 1550s.""",
            date=when(1543),
            camera={"center": [126.0, 31.0], "zoom": 5.0},
            entities=[ent("Wang Zhi", "Q7967778", role="wokou merchant-mediator"), ent("Francis Xavier", "Q163900", role="Jesuit who recorded China")])
    st.state("tanegashima", active=True)
    st.put("wk", at=list(TANEGASHIMA), move="sail", via=[(127.0, 31.0), (124.0, 30.2)] )
    st.state("route-china", line=chain(ROUTE_TO_CHINA, [SHUANGYU, TANEGASHIMA]))
    conj(st)

    st.step("jiajing", "The Jiajing raids", "1553 to 1556", """In the 1550s the Jiajing wokou raids terrorised the Chinese coast. The Jiajing Emperor's court answered with two commanders. Yu Dayou was assigned to defend the coast, and in 1553 the 26-year-old Qi Jiguang became Assistant Regional Military Commissioner and was promoted to full commissioner in Zhejiang about a year later after his successes. Coastal forts built against the raiders survive in Zhejiang and Fujian, among them Pucheng and Chongwu.""",
            date=when(1553, end=(1556,)),
            camera={"center": [121.0, 28.0], "zoom": 5.6},
            entities=[ent("Jiajing Emperor", "Q10011", role="Ming emperor"), ent("Qi Jiguang", "Q439768", role="Ming commander"), ent("Yu Dayou", "Q2549495", role="Ming commander"), ent(*MING, show=True, role="defender")])
    st.state("china-coast", active=True, state="infected", area=hull(NINGBO, TAIZHOU, CHONGWU, HANGZHOU_BAY, km=35))
    st.state("chongwu", active=True)
    st.state("route-china", line=chain(ROUTE_CHINA))
    st.put("wk", at=list(CHONGWU), move="sail", via=ROUTE_CHINA[1:-1])
    st.put("mg", start=list(HANGZHOU_BAY), at=list(TAIZHOU), move="march", via=[(120.8, 29.3)])
    conj(st)

    st.step("captives", "Captives carried to Kyushu", "1556", """Zheng Shungong's 1556 report counted 200 to 300 Chinese slaves in Satsuma, treated like cattle for labour. The sources say the wokou took part in human trafficking and slavery in Japan around the 1550s, and that many Japanese suffered the same fate. The step marks the return voyage with the captives and shows that the raid was also a trade in people.""",
            date=when(1556),
            camera={"center": [126.0, 31.0], "zoom": 5.0},
            entities=[ent(*MING, show=True, role="source of the report")])
    st.state("china-coast", state="peak")
    st.hide("mg")
    st.put("wk", start=list(CHONGWU), at=list(TANEGASHIMA), move="sail", via=[(121.0, 26.0), (124.0, 28.0)])
    conj(st)

    st.step("luzon", "Aparri, Cagayan and Limahong", "1582", """The wokou also reached the Philippines. Aparri in northern Luzon became a pirate city-state under their patronage, and in 1582 Spanish soldiers fought them in the Cagayan battles. The Chinese pirate-warlord Limahong tried and failed to take Manila, then set up a temporary pirate state in Caboloan, around Pangasinan, before the Spanish drove him out. Lingayen stands for Pangasinan here, a loose reading of where that state lay.""",
            date=when(1582),
            camera={"center": [121.5, 17.5], "zoom": 5.4},
            entities=[ent("Limahong", "Q706515", role="Chinese pirate-warlord")])
    st.hide("mg")
    st.state("aparri", active=True, state="founded")
    st.state("manila", active=True)
    st.state("lingayen", active=True)
    st.state("route-luzon", active=True, line=chain(ROUTE_LUZON, ROUTE_LUZON2))
    st.put("wk", start=list(CHONGWU), at=list(APARRI), move="sail", via=ROUTE_LUZON[:-1])
    conj(st)

    st.step("end", "Disappearance by the 17th century", "to 1600", """The wokou were gone by the seventeenth century. The sources give two causes: Chinese reprisals, and strong clampdowns by the Japanese authorities. They do not give a single date for the end, so this closing step marks the span's last year only. What stayed behind were the coastal forts of Zhejiang and Fujian, the Philippine town of Aparri, and a record in Korean, Chinese and Spanish chronicles.""",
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
        march("route-luzon", "Raiding in the Philippines", sea_chain(ROUTE_LUZON + ROUTE_LUZON2), route_kind="campaign"),
        region("south-coast", "affected", "Korean south coast raided", hull(*R_KOREA_SOUTH, km=45), side="w"),
        region("china-coast", "affected", "Chinese coast raided", hull(NINGBO, TAIZHOU, CHONGWU, HANGZHOU_BAY, km=35), side="w"),
    ]
    return st.doc(
        schema=3, slug="wokou", kind="campaign",
        entity={"name": "Wokou", "wikidata": "Q697605"},
        title="The wokou raids, 1223-1600", date_label="1223-1600", year=1223,
        period={"start": {"year": 1223}, "end": {"year": 1600}},
        camera={"center": [124.0, 31.0], "zoom": 4.2},
        intro="""Wokou means Japanese pirates, but the raiders of the Sea of Japan and the East China Sea were never one people and in the later centuries were often Chinese. This story follows them from the island bases of Tsushima, Iki and the Gotō Islands across roughly four centuries. The early wave hit Korea after the Mongol invasions and was met by gunpowder weapons, a series of expeditions to Tsushima and, in 1443, a trade treaty. The later wave struck the Ming coast in the 1550s, fed by the trade ban, and finally reached Luzon. Routes and raided coasts are schematic reconstructions, not tracks recorded in the sources.""",
        outcome="Korea quieted after 1443, Ming coastal defence and Japanese pressure ended the Chinese raids, and the wokou vanished by the 17th century.",
        uncertainty="All routes and the two raided-coast regions are schematic and conjectural; the sources give provinces and coasts, not tracks. Jinpo is placed at Gunsan by inference. The 1223 opening and the step on the northward drift are undated in the sources used and dated to the span or to 1377 only for sequence. Korean sources put Ōei losses at about 180 and Sō clan records at 2,500. The Philippine step is loosely placed.",
        legend=[{"swatch": "#b91c1c", "label": "Raided coast (conjectural)", "style": "fill"}, {"swatch": "#1d4ed8", "label": "Raid or expedition route (reconstructed)", "style": "line"}],
        sources=[{"title": "Wokou - Wikipedia", "url": "https://en.wikipedia.org/wiki/Wokou", "kind": "web"}, {"title": "Ōei Invasion - Wikipedia", "url": "https://en.wikipedia.org/wiki/%C5%8Cei_Invasion", "kind": "web"}],
        sides=[{"id": "w", "name": "Wokou", "color": "#b91c1c", "polity": {"name": "Wokou", "wikidata": "Q697605"}},
               {"id": "k", "name": "Joseon and Goryeo", "color": "#1d4ed8", "polity": {"name": JOSEON[0], "wikidata": JOSEON[1]}},
               {"id": "m", "name": "Ming China", "color": "#ca8a04", "polity": {"name": MING[0], "wikidata": MING[1]}}],
        units=[{"id": "wk", "side": "w", "kind": "fleet", "label": "Wokou raiders"},
               {"id": "kr", "side": "k", "kind": "fleet", "label": "Korean fleet"},
               {"id": "mg", "side": "m", "kind": "army", "label": "Ming coastal army"}],
        features=features,
    )
