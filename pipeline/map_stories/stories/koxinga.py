"""Koxinga and the Zheng family's sea power, 1646-1662 — map story builder (schema 3, campaign).
Sources: Wikipedia 'Koxinga' and 'Siege of Fort Zeelandia', read through `brief` and `research`.
Anchors: towns and the fort from their P625 / places lookups; reconstructed: all routes, the Xianxia Pass point,
the Fujian and Yangtze-mouth hulls, the Taiwan landing area. No trans-Pacific leg is drawn."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

FUZHOU = (119.292, 26.077)
XIAMEN = (118.085, 24.480)
KINMEN = (118.386, 24.448)
QUANZHOU = (118.672, 24.876)
TONGAN = (118.15, 24.73)
PASS = (118.0, 27.3)
ZHOUSHAN = (122.203, 29.987)
NANJING = (118.779, 32.044)
CHONGMING = (121.45, 31.65)
PENGHU = (119.566, 23.570)
TAINAN = (120.185, 22.991)
ZEELANDIA = (120.161, 23.002)
LUZON_MANILA = (120.980, 14.590)
HIRADO = (129.554, 33.368)

FLEET_SOUTH = [XIAMEN, (118.9, 24.0), PENGHU]
FLEET_TAIWAN = [PENGHU, (120.0, 23.3), ZEELANDIA]
YANGTZE = [XIAMEN, (120.5, 26.5), (122.0, 29.0), ZHOUSHAN, (122.2, 30.8), CHONGMING, (120.0, 32.0), NANJING]
MANILA_LEG = [TAINAN, (120.4, 21.5), (120.2, 18.0), LUZON_MANILA]
FUJIAN_LAND = [PASS, FUZHOU]

MING = ("Southern Ming", "Q1198163")
QING = ("Qing dynasty", "Q8733")
DUTCH = ("Dutch Formosa", "Q699446")
VOC = ("Dutch East India Company", "Q159766")
TUNG = ("Kingdom of Tungning", "Q152855")
SPAIN = ("Captaincy General of the Philippines", "Q2721139")


def build() -> dict:
    st = Story()
    st.step("fall-of-fujian", "The Qing break into Fujian", "September–October 1646",
            """The Southern Ming court at Fuzhou lived under the protection of the Zheng family fleet and army. Koxinga, young and newly honoured with the imperial surname, had begun to lead Ming troops. His father Zheng Zhilong would not back a counteroffensive and ordered the defender of the Xianxia Pass to fall back, so the Qing columns crossed the mountains of northern Fujian almost unopposed. The Longwu Emperor was captured and executed in October. The family's strength lay at sea and on the coast, not in the passes the court relied on.""",
            date=when(1646, 9, end=(1646, 10)), camera={"center": [119.0, 26.5], "zoom": 5.4},
            entities=[ent(*MING, role="court at Fuzhou", show=True), ent(*QING, role="invaders", show=True),
                      ent("Zhu Yujian", "Q45697", role="Longwu Emperor"), ent("Zheng Zhilong", "Q652211", role="withheld support")])
    st.state("qing-route", active=True, line=chain(FUJIAN_LAND))
    st.state("fuzhou", active=True)
    st.put("qing", start=list(PASS), at=list(FUZHOU), move="advance")
    conj(st)

    st.step("surrender", "Zheng Zhilong surrenders", "November 1646",
            """Qing envoys offered Zheng Zhilong the governorship of Fujian and Guangdong, and on 21 November 1646 he gave himself up at Fuzhou against his family's wishes. His son did not follow. Koxinga and his uncles inherited the family's military forces, and Koxinga worked from the Xiamen area, recruiting men for several months. The surrender split the house of Zheng: the father went north into Qing service, the son kept the ships.""",
            date=when(1646, 11), camera={"center": [118.9, 25.3], "zoom": 6.0},
            entities=[ent("Zheng Zhilong", "Q652211", role="surrendered"), ent(*QING, show=True),
                      ent("Koxinga", "Q197615", role="took the fleet"), ent("Xiamen", "Q68744", role="his base")])
    st.state("xiamen", active=True)
    st.put("zheng-fleet", start=list(FUZHOU), at=list(XIAMEN), move="sail", via=[(119.6, 25.5), (119.0, 24.9)])
    conj(st)

    st.step("raids", "Amphibious raids and the loss of Anping", "1647",
            """With naval superiority Koxinga raided Manchu-held Fujian from the sea and took Tong'an in Quanzhou prefecture in early 1647, but his troops could not hold what they had won. A Qing counterattack in the spring stormed Anping, the family's home town. His mother, Lady Tagawa, who had come from Japan in 1645 and had refused to follow her husband into surrender, was caught there and died by her own hand according to the traditional account.""",
            date=when(1647, 1, end=(1647, 5)), camera={"center": [118.4, 24.8], "zoom": 7.0},
            entities=[ent("Tagawa Matsu", "Q699779", role="his mother"), ent("Hirado", "Q328601", role="his birthplace")])
    st.state("tongan", active=True, state="captured", by="z")
    st.put("zheng-fleet", at=list(TONGAN), move="attack", via=[(118.1, 24.55)])
    st.put("qing", start=list(FUZHOU), at=list(QUANZHOU), move="advance")
    conj(st)

    st.step("yanping", "Prince of Yanping", "1650–1654",
            """By 1650 Koxinga headed the Zheng family and pledged himself to the Yongli Emperor, who named him Prince of Yanping. He could do nothing for the fugitive court and turned instead to making his own position on the southeast coast secure, winning a run of successes in southern Fujian in 1651 and 1652. Zheng Zhilong, writing from Beijing, urged talks, and the negotiations dragged on until November 1654 before failing. The Qing then named Prince Jidu to lead an attack on his territory.""",
            date=when(1650, 1, end=(1654, 11)), camera={"center": [118.2, 24.8], "zoom": 6.6},
            entities=[ent("Zhu Youlang", "Q1326844", role="Yongli Emperor"), ent(*MING, show=True), ent("Ming Zheng", "Q11088223", role="the Zheng regime")])
    st.state("fujian-zone", active=True, area=hull(XIAMEN, KINMEN, QUANZHOU, TONGAN, km=40))
    st.put("zheng-fleet", at=list(XIAMEN), move="sail", via=[(118.2, 24.6)])
    st.hide("qing")

    st.step("kinmen", "Defeat of the Qing fleet at Kinmen", "May 1656",
            """On 9 May 1656 Prince Jidu attacked Kinmen, the island off Xiamen where Koxinga trained his troops. A great storm helped the defenders, and the Manchus lost most of their fleet. Koxinga had already sent a naval commander to take Zhoushan, and with Qing sea power in Fujian briefly gone he could send a large army there as a base for an advance on Nanjing. The clash made the Zheng fleet the strongest force on the coast.""",
            date=when(1656, 5, end=(1656, 6)), camera={"center": [119.5, 26.5], "zoom": 5.4},
            entities=[ent(*QING, show=True)])
    st.state("kinmen", active=True, state="held")
    st.state("zhoushan", active=True, state="captured", by="z")
    st.put("qing-fleet", start=[119.2, 24.0], at=list(KINMEN), move="attack", via=[(118.8, 24.2)])
    st.put("zheng-fleet", at=list(KINMEN), move="back_water")
    conj(st)

    st.step("nanjing", "The Yangtze campaign and Nanjing", "August–September 1659",
            """Koxinga's fleet sailed from the Zhoushan base up the Yangtze and, after taking many counties by surprise, laid siege to Nanjing from 24 August. He had announced the decisive battle in advance, which gave the Qing time to prepare. The siege lasted almost three weeks, his troops never closed the encirclement, and Qing cavalry sorties beat his men. A threat to the Grand Canal supply line had alarmed Beijing, but the army was defeated and slipped back to its ships.""",
            date=when(1659, 8, end=(1659, 9)), camera={"center": [120.0, 30.5], "zoom": 5.0},
            entities=[ent("Nanjing", "Q16666", role="besieged city"), ent(*QING, show=True)])
    st.hide("qing-fleet")
    st.state("yangtze-route", active=True, line=sea_chain(YANGTZE))
    st.state("nanjing", active=True, state="contested")
    st.put("zheng-fleet", start=list(KINMEN), at=list(NANJING), move="sail", via=YANGTZE[1:-1])
    st.put("zheng-army", start=list(ZHOUSHAN), at=list(NANJING), move="march", via=[CHONGMING])
    conj(st)

    st.step("retreat", "Back to the coast and a new horizon", "Autumn 1659–1660",
            """After the defeat the Zheng forces withdrew down the river to their ships, and the hold on the Zhoushan and Fujian coast grew harder to keep. The attempt to reach the Ming's old capital had failed, and the Qing were pressing the coast. Koxinga began to look for a base beyond reach of the mainland armies. Taiwan, held by the Dutch East India Company's colony, lay across the strait from Xiamen.""",
            date=when(1659, 9, end=(1660, 12)), camera={"center": [120.3, 28.5], "zoom": 5.0},
            entities=[ent(*DUTCH, role="the island's colonists", show=True)])
    st.state("nanjing", state="held")
    st.put("zheng-fleet", at=list(XIAMEN), move="sail", via=[(121.5, 30.5), (122.0, 29.0), (120.5, 26.5)])
    st.hide("zheng-army")
    conj(st)

    st.step("landing", "Landing on Taiwan", "March–May 1661",
            """In spring 1661 Koxinga took a large fleet from Kinmen, off Xiamen, by way of the Penghu islands and landed at Lakjemuyse near Fort Zeelandia. Aboriginal groups who had stood with the Dutch against the Guo Huaiyi rising of 1652 now went over to him, and he had a musketeer regiment of former Portuguese and Dutch slaves. On 4 April Valentyn surrendered Fort Provintia, and on 7 April the Chinese army surrounded Fort Zeelandia. Koxinga's claim was that the island had always belonged to China.""",
            date=when(1661, 3, end=(1661, 4)), camera={"center": [120.3, 23.3], "zoom": 7.2},
            entities=[ent(*DUTCH, show=True), ent(*VOC, role="colonial power"), ent("Siege of Fort Zeelandia", "Q697621", role="the siege begins")])
    st.state("taiwan-route", active=True, line=sea_chain(FLEET_SOUTH, FLEET_TAIWAN))
    st.state("fujian-zone", active=False)
    st.state("provintia", active=True, state="captured", by="z")
    st.state("zeelandia", active=True, state="contested")
    st.put("zheng-fleet", start=list(XIAMEN), at=[120.05, 23.05], move="sail", via=[(118.9, 24.0), PENGHU, (119.9, 23.3)])
    st.put("zheng-army", start=[120.05, 23.05], at=[120.17, 23.0], move="landing")
    st.put("dutch-fleet", start=[120.12, 22.95], at=list(ZEELANDIA), move="back_water")
    conj(st)

    st.step("blockade", "Assault repelled, blockade and relief fleets", "April–December 1661",
            """Koxinga's first night bombardment and assault on Zeelandia was driven back with the loss of hundreds of his best soldiers, so he chose to starve the fort out. A relief fleet of twelve ships and 700 men sent from Batavia reached Taiwan on 5 July, and on 23 July it fought a major action against his blockade. A second attempt in October also failed, with the flagship Koukercken aground and sunk. In December deserting German mercenaries reported low morale, and a new assault was beaten off.""",
            date=when(1661, 4, end=(1661, 12)), camera={"center": [120.1, 23.0], "zoom": 8.4},
            entities=[ent("Frederick Coyett", "Q704384", role="Dutch governor"), ent(*VOC, show=True)])
    st.state("zeelandia", state="contested")
    st.put("dutch-fleet", at=[120.07, 22.95], move="attack", via=[(120.1, 22.98)])
    st.put("zheng-army", at=[120.18, 23.01], move="march")

    st.step("surrender-fort", "Fall of Fort Zeelandia", "January–February 1662",
            """In January 1662 a German sergeant, Hans Jurgen Radis, is said to have told Koxinga that a redoubt held the key to the fort, and it fell within a day. This comes from Governor Coyett's own account, which Chinese records do not support. A bombardment began on 12 January, and on 1 February 1662 Coyett surrendered. Thirty-eight years of Dutch rule ended, and the Kingdom of Tungning took over the island.""",
            date=when(1662, 1, end=(1662, 2)), camera={"center": [120.15, 23.0], "zoom": 9.0},
            entities=[ent("Siege of Fort Zeelandia", "Q697621", role="siege ends"), ent(*TUNG, role="successor state"),
                      ent("Frederick Coyett", "Q704384", role="surrendered")])
    st.state("zeelandia", state="captured", by="z")
    st.state("tainan", active=True, state="founded")
    st.hide("dutch-fleet")
    st.put("zheng-army", at=list(ZEELANDIA), move="attack")

    st.step("manila", "The demand on Manila", "1662",
            """Koxinga's forces raided several towns in the Philippines in 1662. His chief adviser, the Italian friar Vittorio Riccio, went to Manila to demand tribute from the Spanish colonial government, with a threat of expulsion if it was refused. The Spaniards would not pay and reinforced the garrisons around Manila. They also withdrew from their fort at Zamboanga on Mindanao and gave up the Moluccas. No attack was launched, since he died that year.""",
            date=when(1662, 3, end=(1662, 5)), camera={"center": [120.5, 18.5], "zoom": 5.2},
            entities=[ent(*SPAIN, show=True), ent("Luzon", "Q125384", role="the planned target")])
    st.state("manila-route", active=True, line=sea_chain(MANILA_LEG))
    st.state("manila", active=True, state="contested")
    st.put("envoy", start=list(TAINAN), at=list(LUZON_MANILA), move="sail", via=MANILA_LEG[1:-1])
    conj(st)

    st.step("death", "Death of Koxinga", "June 1662",
            """Koxinga died of an unspecified illness in June 1662, at 37, a few months after taking Taiwan. Contemporaries named heat stroke and cold, and modern historians suspect malaria. Qing history claimed he went mad when officers refused to execute his son Zheng Jing for an affair. Zheng Jing succeeded as Prince of Yanping, and Tungning survived until 1683. The invasion of Luzon never took place.""",
            date=when(1662, 6), camera={"center": [120.3, 23.5], "zoom": 6.5},
            entities=[ent("Zheng Jing", "Q84018", role="successor"), ent(*TUNG)])
    st.state("tungning", active=True, area=hull(TAINAN, ZEELANDIA, (120.3, 23.4), (120.2, 22.7), km=25))
    st.hide("envoy")
    st.put("zheng-fleet", at=list(TAINAN), move="sail", via=[(120.0, 23.1)])

    features = [
        city("fuzhou", FUZHOU, "Fuzhou", name="Fuzhou", kind="city"),
        city("xiamen", XIAMEN, "Xiamen", name="Xiamen", qid="Q68744", kind="port"),
        city("tongan", TONGAN, "Tong'an", name="Tong'an", kind="town"),
        city("kinmen", KINMEN, "Kinmen", name="Kinmen", kind="port"),
        city("zhoushan", ZHOUSHAN, "Zhoushan", name="Zhoushan", kind="port"),
        city("nanjing", NANJING, "Nanjing", name="Nanjing", qid="Q16666", kind="city"),
        city("tainan", TAINAN, "Tainan", name="Tainan", kind="city"),
        city("manila", LUZON_MANILA, "Manila", name="Manila", kind="city"),
        city("provintia", (120.20, 23.0), "Fort Provintia", name="Fort Provintia", kind="site"),
        site("zeelandia", ZEELANDIA, "Siege of Fort Zeelandia, 1661–62", "Siege of Fort Zeelandia", "Q697621"),
        march("qing-route", "Qing advance on Fuzhou, 1646", chain(FUJIAN_LAND), route_kind="campaign"),
        march("yangtze-route", "Yangtze expedition, 1659", sea_chain(YANGTZE), route_kind="campaign"),
        march("taiwan-route", "Crossing to Taiwan, 1661", sea_chain(FLEET_SOUTH), route_kind="voyage"),
        march("manila-route", "Envoy to Manila, 1662", sea_chain(MANILA_LEG), route_kind="voyage"),
        region("fujian-zone", "extent", "Zheng-held coast, c. 1650", hull(XIAMEN, KINMEN, QUANZHOU, km=40), side="z"),
        region("tungning", "extent", "Zheng rule on Taiwan, 1662", hull(TAINAN, ZEELANDIA, km=25), side="z"),
    ]
    return st.doc(
        schema=3, slug="koxinga", kind="campaign",
        entity={"name": "Koxinga", "wikidata": "Q197615"},
        title="Koxinga and the Zheng fleet, 1646–1662", date_label="1646–1662", year=1646,
        period={"start": {"year": 1646, "month": 9}, "end": {"year": 1662, "month": 6}},
        camera={"center": [119.5, 26.0], "zoom": 5.0},
        intro="""When the Qing swept into Fujian in 1646 the Zheng family held the coast through its ships, and its heir, known as Koxinga, kept the fleet while his father surrendered. For sixteen years he fought the Qing from the sea: raids on the mainland, the victory at Kinmen, and a failed drive up the Yangtze to Nanjing in 1659. Then he turned to Taiwan, landed in 1661, outlasted two Dutch relief fleets and took Fort Zeelandia on 1 February 1662. The story follows these moves to his death that June, with a last threat to Manila. It is a story of a maritime regime that lost the mainland and found an island, and its sources are mostly Chinese and Dutch accounts that disagree on details.""",
        outcome="""Koxinga drove the Dutch from Taiwan and founded the Kingdom of Tungning, which his heirs held until 1683, but he died in 1662 before his planned invasion of Luzon.""",
        uncertainty="""All sea and land routes, the Xianxia Pass position, the Zheng-held coastal zone and the Taiwan area are reconstructed from the narrative, not traced by the sources. The Yangtze expedition is dated 1659 from general knowledge, as the section read gives only the day. Radis's defection rests on Coyett's account alone and Chinese records do not mention it. Accounts of Koxinga's death differ: illness, probably malaria, or a fit of madness in Qing history. Unit positions are schematic, and no trans-Pacific leg is drawn.""",
        legend=[{"swatch": "#1d4ed8", "label": "Zheng fleet and routes (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Qing", "style": "dot"},
                {"swatch": "#ea580c", "label": "Dutch", "style": "dot"}],
        sources=[{"title": "Koxinga — Wikipedia", "url": "https://en.wikipedia.org/wiki/Koxinga", "kind": "web"},
                 {"title": "Siege of Fort Zeelandia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Fort_Zeelandia", "kind": "web"}],
        sides=[{"id": "z", "name": "Zheng family", "color": "#1d4ed8", "polity": {"name": MING[0], "wikidata": MING[1]}},
               {"id": "q", "name": "Qing", "color": "#b91c1c", "polity": {"name": QING[0], "wikidata": QING[1]}},
               {"id": "d", "name": "Dutch East India Company", "color": "#ea580c", "polity": {"name": VOC[0], "wikidata": VOC[1]}}],
        units=[{"id": "zheng-fleet", "side": "z", "kind": "fleet", "label": "Zheng fleet"},
               {"id": "zheng-army", "side": "z", "kind": "army", "label": "Koxinga's army"},
               {"id": "envoy", "side": "z", "kind": "ship", "label": "Riccio's mission"},
               {"id": "qing", "side": "q", "kind": "army", "label": "Qing army"},
               {"id": "qing-fleet", "side": "q", "kind": "fleet", "label": "Qing fleet"},
               {"id": "dutch-fleet", "side": "d", "kind": "fleet", "label": "Dutch ships"}],
        features=features,
    )
