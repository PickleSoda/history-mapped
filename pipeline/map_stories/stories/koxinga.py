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
PENGHU = (119.566, 23.570)
TAINAN = (120.185, 22.991)
ZEELANDIA = (120.161, 23.002)
LUZON_MANILA = (120.980, 14.590)
HIRADO = (129.554, 33.368)

NANJING_RIVER = (118.75, 32.10)
FLEET_SOUTH = [KINMEN, (118.9, 24.0), PENGHU]
FLEET_TAIWAN = [PENGHU, (120.0, 23.3), ZEELANDIA]
RIVER = [(122.1, 31.35), (121.6, 31.5), (121.15, 31.72), (120.75, 31.92), (120.27, 31.95), (119.95, 32.05),
         (119.75, 32.25), (119.45, 32.25), (119.1, 32.25), (118.85, 32.17)]
YANGTZE = [ZHOUSHAN, (122.2, 30.8), *RIVER, NANJING_RIVER]
COAST_SOUTH = [(122.9, 30.4), (122.9, 29.8), (122.6, 29.0), (121.9, 28.0), (121.0, 27.0), (120.3, 26.2),
               (119.9, 25.2), (119.2, 24.6), (118.3, 24.33)]
MANILA_LEG = [TAINAN, (120.4, 21.5), (120.2, 18.0), (119.7, 16.2), (119.6, 15.5), (120.1, 14.5), (120.6, 14.33), LUZON_MANILA]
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
            """The Longwu Emperor's Southern Ming court sat at Fuzhou, a city the Zheng family controlled, and was safe for a time behind Fujian's natural defences and the family's military resources. Koxinga, newly honoured with the imperial surname, had begun to lead Ming troops. His father Zheng Zhilong would not back a counteroffensive and ordered the defender of the Xianxia Pass to fall back to Fuzhou, so the Qing met little resistance, and in September they broke through the poorly defended mountain passes into Fujian. Zheng Zhilong withdrew to his coastal fortress and the emperor faced the Qing alone. The Longwu Emperor was captured and executed in October.""",
            date=when(1646, 9, end=(1646, 10)), camera={"center": [119.0, 26.5], "zoom": 5.4},
            entities=[ent(*MING, role="court at Fuzhou", show=True), ent(*QING, role="invaders", show=True),
                      ent("Zhu Yujian", "Q45697", role="Longwu Emperor"), ent("Zheng Zhilong", "Q652211", role="withheld support")])
    st.state("qing-route", active=True, line=chain(FUJIAN_LAND))
    st.state("fuzhou", active=True)
    st.put("qing", start=list(PASS), at=list(FUZHOU), move="advance")
    conj(st)

    st.step("surrender", "Zheng Zhilong surrenders", "November 1646",
            """Qing envoys offered Zheng Zhilong the governorship of Fujian and Guangdong, and on 21 November 1646 he gave himself up at Fuzhou against his family's wishes. His son did not follow. Koxinga and his uncles were left to lead the family's military forces, and Koxinga worked from the Xiamen area, recruiting men for several months. The surrender split the house of Zheng: the Qing put the father under house arrest and took him to Beijing, while the son took to the sea.""",
            date=when(1646, 11), camera={"center": [118.9, 25.3], "zoom": 6.0},
            entities=[ent("Zheng Zhilong", "Q652211", role="surrendered"), ent(*QING, show=True),
                      ent("Koxinga", "Q197615", role="fought on"), ent("Xiamen", "Q68744", role="his base")])
    st.state("xiamen", active=True)
    st.put("zheng-fleet", at=list(XIAMEN))

    st.step("raids", "Amphibious raids and the loss of Anping", "1647",
            """With naval superiority Koxinga raided Manchu-held Fujian from the sea and took Tong'an in Quanzhou prefecture in early 1647, but his troops could not hold what they had won. A Qing counterattack in the spring stormed Anping, the family's home town. His mother, Lady Tagawa, who had come from Japan in 1645 and had not followed her husband into surrender, was caught there and died by her own hand according to the traditional account.""",
            date=when(1647, 1, end=(1647, 5)), camera={"center": [118.4, 24.8], "zoom": 7.0},
            entities=[ent("Tagawa Matsu", "Q699779", role="his mother"), ent("Hirado", "Q328601", role="his birthplace")])
    st.state("tongan", active=True, state="captured", by="z")
    st.put("zheng-fleet", at=list(TONGAN), move="attack", via=[(118.1, 24.55)])
    st.put("qing", start=list(FUZHOU), at=list(QUANZHOU), move="advance")
    conj(st)

    st.step("yanping", "Prince of Yanping", "1650–1655",
            """By 1650 Koxinga headed the Zheng family and pledged himself to the Yongli Emperor. He could do nothing for the fugitive court and turned instead to making his own position on the southeast coast secure, winning a run of successes in southern Fujian in 1651 and 1652. Zheng Zhilong, writing from Beijing, urged talks, and the negotiations dragged on until November 1654 before failing. The Qing then named Prince Jidu to lead an attack on his territory. In 1655 the Yongli Emperor made Koxinga Prince of Yanping.""",
            date=when(1650, 1, end=(1655, 12)), camera={"center": [118.2, 24.8], "zoom": 6.6},
            entities=[ent("Zhu Youlang", "Q1326844", role="Yongli Emperor"), ent(*MING, show=True), ent("Ming Zheng", "Q11088223", role="the Zheng regime")])
    st.state("fujian-zone", active=True, area=hull(XIAMEN, KINMEN, km=40))
    st.put("zheng-fleet", at=list(XIAMEN), move="sail", via=[(118.2, 24.6)])
    st.hide("qing")
    st.state("qing-route", active=False)

    st.step("kinmen", "Defeat of the Qing fleet at Kinmen", "May 1656",
            """On 9 May 1656 Prince Jidu attacked Kinmen, the island off Xiamen where Koxinga trained his troops. A great storm helped the defenders, and the Manchus lost most of their fleet. Koxinga had already sent a naval commander to take Zhoushan, and with Qing sea power in Fujian briefly gone he could send a large army there as a base for an advance on Nanjing.""",
            date=when(1656, 5, end=(1656, 6)), camera={"center": [119.5, 26.5], "zoom": 5.4},
            entities=[ent(*QING, show=True)])
    st.state("kinmen", active=True, state="held")
    st.state("zhoushan", active=True, state="captured", by="z")
    st.put("qing-fleet", start=[119.2, 24.0], at=list(KINMEN), move="attack", via=[(118.8, 24.2)])
    st.put("zheng-fleet", at=list(KINMEN), move="back_water")
    conj(st)

    st.step("nanjing", "The Yangtze campaign and Nanjing", "August–September 1659",
            """In 1659 Koxinga's fleet sailed up the Yangtze and, after taking many counties by surprise, laid siege to Nanjing from 24 August. He had announced the decisive battle in advance, which gave the Qing time to prepare. The siege lasted almost three weeks, his troops never closed the encirclement, and Qing cavalry sorties beat his men. A threat to the Grand Canal supply line had alarmed Beijing, but the army was defeated and slipped back to its ships.""",
            date=when(1659, 8, end=(1659, 9)), camera={"center": [120.0, 30.5], "zoom": 5.0},
            entities=[ent("Nanjing", "Q16666", role="besieged city"), ent(*QING, show=True)])
    st.hide("qing-fleet")
    st.state("yangtze-route", active=True, line=sea_chain(YANGTZE))
    st.state("nanjing", active=True, state="contested")
    st.put("zheng-fleet", at=list(NANJING_RIVER), move="sail", via=[*reversed(COAST_SOUTH), *YANGTZE[1:-1]])
    st.put("zheng-army", start=list(RIVER[-1]), at=list(NANJING), move="landing")
    conj(st)

    st.step("retreat", "Back to the coast and a new horizon", "Autumn 1659–1660",
            """After the defeat at Nanjing the Zheng forces slipped back to their ships. Koxinga judged that the Qing had made their position in China secure, while his own troops needed more supplies and soldiers, and he began to look for a new base. He Bin, a Chinese man working for the Dutch East India Company on Taiwan, fled to Koxinga's base at Xiamen and gave him a map of the island.""",
            date=when(1659, 9, end=(1660, 12)), camera={"center": [120.3, 28.5], "zoom": 5.0},
            entities=[ent(*DUTCH, role="the island's colonists", show=True)])
    st.state("nanjing", state="held")
    st.put("zheng-fleet", at=list(XIAMEN), move="sail", via=[*reversed(RIVER), *COAST_SOUTH])
    st.hide("zheng-army")
    conj(st)

    st.step("landing", "Landing on Taiwan", "March–May 1661",
            """In spring 1661 Koxinga took a large fleet from Kinmen, off Xiamen, by way of the Penghu islands and landed at Lakjemuyse near Fort Zeelandia. Aboriginal groups who had stood with the Dutch against the Guo Huaiyi rising of 1652 now went over to him, and he had a musketeer regiment of former Portuguese and Dutch slaves. On 4 April Valentyn surrendered Fort Provintia, and on 7 April the Chinese army surrounded Fort Zeelandia. Koxinga's claim was that the island had always belonged to China.""",
            date=when(1661, 3, end=(1661, 5)), camera={"center": [120.3, 23.3], "zoom": 7.2},
            entities=[ent(*DUTCH, show=True), ent(*VOC, role="colonial power"), ent("Siege of Fort Zeelandia", "Q697621", role="the siege begins")])
    st.state("taiwan-route", active=True, line=sea_chain(FLEET_SOUTH, FLEET_TAIWAN))
    st.state("fujian-zone", active=False)
    st.state("provintia", active=True, state="captured", by="z")
    st.state("zeelandia", active=True, state="contested")
    st.put("zheng-fleet", at=[120.05, 23.05], move="sail", via=[KINMEN, (118.9, 24.0), PENGHU, (119.9, 23.3)])
    st.put("zheng-army", start=[120.05, 23.05], at=[120.17, 23.0], move="landing")
    st.put("dutch-fleet", start=[120.12, 22.95], at=list(ZEELANDIA), move="back_water")
    conj(st)

    st.step("blockade", "Assault repelled, blockade and relief fleet", "April–December 1661",
            """Koxinga's first night bombardment and assault on Zeelandia was driven back with the loss of hundreds of his best soldiers, so he chose to starve the fort out. A relief fleet of twelve ships and 700 men sent from Batavia reached Taiwan on 5 July, and on 23 July it fought a major action against his blockade. A second attempt in October also failed, with the flagship Koukercken aground and sunk. In December deserting German mercenaries reported low morale, and a new assault was beaten off.""",
            date=when(1661, 4, end=(1661, 12)), camera={"center": [120.1, 23.0], "zoom": 8.4},
            entities=[ent("Frederick Coyett", "Q704384", role="Dutch governor"), ent(*VOC, show=True)])
    st.state("zeelandia", state="contested")
    st.put("dutch-fleet", at=[120.07, 22.95], move="attack", via=[(120.1, 22.98)])
    st.put("zheng-army", at=[120.18, 23.01], move="march")

    st.step("surrender-fort", "Fall of Fort Zeelandia", "January–February 1662",
            """In January 1662 a German sergeant, Hans Jurgen Radis, is said to have defected and shown Koxinga how to take the fortress from a redoubt whose importance the Chinese had missed, and the redoubt fell within a day. The claim comes from the account Governor Coyett wrote after the siege, which scholars note sought to clear him of blame; a Swiss soldier also wrote of the betrayal, but Ming records mention no defector. A bombardment began on 12 January, and on 1 February 1662 Coyett surrendered. Thirty-eight years of Dutch rule ended, and the Kingdom of Tungning took over the island.""",
            date=when(1662, 1, end=(1662, 2)), camera={"center": [120.15, 23.0], "zoom": 9.0},
            entities=[ent("Siege of Fort Zeelandia", "Q697621", role="siege ends"), ent(*TUNG, role="successor state"),
                      ent("Frederick Coyett", "Q704384", role="surrendered")])
    st.state("zeelandia", state="captured", by="z")
    st.state("tainan", active=True, state="held")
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
        region("fujian-zone", "extent", "Zheng-held coast, c. 1650", hull(XIAMEN, KINMEN, km=40), side="z"),
        region("tungning", "extent", "Zheng rule on Taiwan, 1662", hull(TAINAN, ZEELANDIA, km=25), side="z"),
    ]
    return st.doc(
        schema=3, slug="koxinga", kind="campaign",
        entity={"name": "Koxinga", "wikidata": "Q197615"},
        title="Koxinga and the Zheng fleet, 1646–1662", date_label="1646–1662", year=1646,
        period={"start": {"year": 1646, "month": 9}, "end": {"year": 1662, "month": 6}},
        camera={"center": [119.5, 26.0], "zoom": 5.0},
        intro="""When the Qing invaded Fujian in 1646, Zheng Zhilong, the Longwu Emperor's strongest ally, surrendered, while his son, known as Koxinga, took to the sea. With his fleet he fought the Qing from the coast: raids on the mainland, the victory at Kinmen, and a failed drive up the Yangtze to Nanjing in 1659. Then he turned to Taiwan, landed in 1661, beat off a Dutch relief fleet and took Fort Zeelandia on 1 February 1662. The story follows these moves to his death that June, with a last threat to Manila. It is the story of a maritime power that could not defeat the Qing on the mainland and made Taiwan its base, and part of the Dutch account of the siege finds no echo in Ming records.""",
        outcome="""Koxinga drove the Dutch from Taiwan and founded the Kingdom of Tungning, which his heirs held until 1683, but he died in 1662 before his planned invasion of Luzon.""",
        uncertainty="""All sea and land routes, the Xianxia Pass position, the Zheng-held coastal zone and the area of Zheng rule on Taiwan are approximate reconstructions, and unit positions are schematic. Some dates differ between accounts: the Longwu Emperor's capture is put on 6 October 1646 or in August, Zheng Zhilong's surrender on 21 November 1646 or in December, and the attempt on Nanjing in 1659 either from 24 August or in June. The title of Prince of Yanping is dated 1655; another account names it with his pledge to the Yongli Emperor by 1650 without giving a year. Coyett's surrender is dated 1 February 1662; one account gives 10 February. Radis's defection is told in Coyett's account and independently by a Swiss soldier; another version says the claim appears only in Coyett's account and has Radis warn Koxinga away from ramparts the Dutch would blow up. Ming records mention no defector. Accounts of Koxinga's death differ: contemporaries named heat stroke and cold, modern historians suspect malaria, suggested causes also include pneumonia and dysentery, and Qing history claimed a fit of madness.""",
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
