"""Tea from China to Japan, Europe, India and the Americas, c. 200 BC to 1900 — map story builder (schema 3, diffusion).
Sources: the Wikipedia article Tea (origin and history, worldwide spread), plus the Boston Tea Party lead.
Anchors: city points from places (OSM boundary/place centres); Q-ids confirmed by research --qids and the DB.
Reconstructed: the botanical origin area, every route (no source traces them), the spread regions.
Left out on purpose: any trans-Pacific leg (Manila galleons, Polynesia), which would cross the 180th meridian."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

YUNNAN = (102.709, 25.049)
CHENGDU = (104.063, 30.660)
XIAN = (108.942, 34.261)
NANJING = (118.779, 32.044)
KYOTO = (135.768, 35.012)
MACAU = (113.538, 22.190)
HIRADO = (129.554, 33.368)
BATAVIA = (106.827, -6.175)
AMSTERDAM = (4.892, 52.373)
NEWYORK = (-74.006, 40.713)
LONDON = (-0.128, 51.507)
BOSTON = (-71.058, 42.359)
MOSCOW = (37.617, 55.751)
DARJEELING = (88.263, 27.038)
ASSAM = (93.0, 26.0)
COLOMBO = (79.854, 6.939)
GUANGZHOU = (113.259, 23.129)

TANG_JAPAN = [XIAN, (112.0, 33.5), NANJING, (122.0, 31.3), (125.0, 31.0), (127.5, 33.0), (129.6, 34.0), (130.9, 33.98),
              (131.7, 33.8), (132.4, 33.75), (133.0, 34.1), (133.6, 34.3), (134.3, 34.42), (135.0, 34.62), (135.4, 34.62), KYOTO]
KOREA = [NANJING, (123.0, 35.0), (126.5, 36.5)]
MACAU_JAVA = [MACAU, (111.5, 15.0), (110.0, 11.0), (108.0, 6.0), (106.5, 1.0), (107.3, -2.5), (106.9, -5.7), BATAVIA]
# Shared sea legs: South China Sea to the Malacca Strait, the Cape run, the Channel approaches.
MALACCA = [(108.0, 6.0), (104.5, 1.4), (103.7, 1.15), (102.0, 2.05), (100.6, 3.2), (98.5, 5.0), (95.5, 6.1)]
CAPE_HOME = [(80.0, 4.0), (60.0, -24.0), (30.0, -34.6), (18.0, -35.5), (8.0, -18.0), (-20.0, 10.0),
             (-16.0, 28.0), (-11.0, 40.0), (-5.6, 49.2)]
CHANNEL = [(-5.6, 49.2), (-2.5, 50.0), (0.0, 50.45), (1.45, 50.97)]
TO_AMSTERDAM = [(1.45, 50.97), (2.6, 51.6), (4.2, 52.45), AMSTERDAM]
TO_LONDON = [(1.45, 50.97), (1.75, 51.3), (1.6, 51.55), (0.9, 51.5), LONDON]
HIRADO_EU = ([HIRADO, (124.0, 28.0), (122.4, 24.0), (121.3, 20.8), (113.0, 12.0)] + MALACCA + CAPE_HOME
             + CHANNEL[1:] + TO_AMSTERDAM[1:])
ATLANTIC_NY = (TO_AMSTERDAM[::-1] + CHANNEL[::-1][1:]
               + [(-30.0, 47.0), (-60.0, 41.0), (-72.5, 40.35), (-73.85, 40.45), (-74.04, 40.6), NEWYORK])
RUSSIA = [(116.4, 39.9), (110.0, 44.0), (104.0, 49.0), (90.0, 52.0), (70.0, 55.0), (50.0, 56.0), MOSCOW]
LONDON_BOSTON = TO_LONDON[::-1] + CHANNEL[::-1][1:] + [(-30.0, 47.0), (-60.0, 42.5), BOSTON]
SHANGHAI_ASSAM = ([(121.0, 31.0), (122.3, 30.9), (123.0, 29.5), (121.8, 27.5), (120.3, 25.0), (118.5, 22.8),
                   (114.0, 19.5), (111.5, 15.0), (110.0, 11.0)] + MALACCA
                  + [(92.0, 6.5), (89.5, 15.0), (88.5, 20.5), (88.0, 22.0)])
COLOMBO_LONDON = [COLOMBO, (79.5, 5.5)] + CAPE_HOME[1:] + CHANNEL[1:] + TO_LONDON[1:]


def build() -> dict:
    st = Story()
    CHINA = ("Han dynasty", "Q7209")
    TANG = ("Tang dynasty", "Q9683")
    SONG = ("Song dynasty", "Q7462")
    EIC = ("East India Company", "Q83164")
    st.step("origin", "A shrub of the south-western borderlands", "Before the Han",
            """The tea plant, Camellia sinensis, originated in the borderlands where south-western China, north-eastern India and northern Myanmar meet. Its probable centre of origin lies near the source of the Irrawaddy, from which it spread out fan-wise into south-east China, Indo-China and Assam. Leaves were eaten raw, added to soups or fermented and chewed for centuries, perhaps millennia, before anyone drank tea. Drinking may have begun in Yunnan as medicine. Genetic estimates put the split between the Chinese small-leaf and Assam types around 22,000 years ago, and suggest that Indian Assam tea was domesticated independently.""",
            date=when(-200), camera={"center": [100.0, 26.0], "zoom": 4.6},
            entities=[ent("Yunnan", "Q43194", role="where drinking may have begun", show=True),
                      ent("Irrawaddy River", "Q26076", role="its source lies near the plant's probable centre of origin")])
    st.state("home", active=True, area=hull((95.0, 28.5), (98.0, 21.0), (104.0, 22.5), (108.0, 25.5), (110.0, 29.0), km=60))
    st.state("yunnan", active=True)

    st.step("sichuan", "Boiled in Sichuan, bought in Wuyang", "Second century to 59 BC",
            """Ancient Chinese texts such as the Shijing use the word tu for a bitter vegetable that may have included tea. The earliest known physical tea, found in 2016 in the mausoleum of Emperor Jing of Han in Xi'an, shows that Han emperors drank tea by the second century BC. Wang Bao's contract for a youth, of 59 BC, tells him to boil tea and to buy it at Wuyang, the first known mention of boiling tea. Cultivation is first recorded in this period, on Meng Mountain near Chengdu. Another early credible record is a later medical text by the Eastern Han physician Hua Tuo (c. 140-208): "to drink bitter t'u constantly makes one think better." Before the Tang the habit stayed mostly southern, centred on Jiankang, and the aristocrats of the Northern dynasties thought it inferior to yogurt.""",
            date=when(-150, end=(-59,)), camera={"center": [108.0, 31.0], "zoom": 5.0},
            entities=[ent(*CHINA, role="its emperors drank tea", show=True), ent("Hua Tuo", "Q31749", role="late Eastern Han physician who praised bitter tu")])
    st.state("chengdu", active=True)
    st.state("xian", active=True)
    st.state("hancore", active=True, area=hull(CHENGDU, XIAN, (111.0, 30.0), (106.0, 27.5), km=70))
    st.put("teagroup", start=list(YUNNAN), at=list(CHENGDU), move="spread")
    conj(st)

    st.step("tang", "Lu Yu and the Classic of Tea", "8th century",
            """Under the Tang tea became widely consumed. Lu Yu, who lived from 733 to 804, wrote the Classic of Tea, and the current Chinese word for tea, cha, appears there, made by dropping a stroke from the older tu. Tea was pressed into cakes and boiled, and Lu Yu disparaged flavouring it with condiments other than salt. He influenced tea drinking across much of China. From Tang China the habit spread to Korea, Japan and Vietnam.""",
            date=when(780), camera={"center": [120.0, 33.0], "zoom": 4.4},
            entities=[ent(*TANG, role="tea became widely consumed", show=True), ent("Lu Yu", "Q948270", role="author of the Classic of Tea"),
                      ent("Japan", "Q17", role="received tea"), ent("Korea", "Q18097", role="received tea")])
    st.state("kyoto", active=True)
    st.state("routeeast", active=True, line=chain(TANG_JAPAN))
    st.state("routekorea", active=True, line=chain(KOREA))
    st.state("eastasia", active=True, area=hull(XIAN, NANJING, KYOTO, (126.5, 36.5), (108.0, 21.0), km=70))
    st.put("teagroup", start=list(CHENGDU), at=list(KYOTO), move="spread", via=TANG_JAPAN[1:-1])
    conj(st)

    st.step("song", "Loose leaf and the pan", "Song to Ming, 960 to the 15th century",
            """Preparation changed more than the geography. By the Song loose-leaf tea had been developed and become common. Under the Yuan and Ming, unoxidized leaves were stirred in a hot dry pan, then rolled and air-dried, which stopped them from darkening and kept tea green. In the 15th century oolong was developed by letting leaves partly oxidize, and under the Ming yellow tea came from careless handling in green-tea production. Western tastes would favour the fully oxidized black tea.""",
            date=when(960, end=(1500,)), camera={"center": [112.0, 30.0], "zoom": 4.4},
            entities=[ent(*SONG, role="loose-leaf tea became common", show=True), ent("Yuan dynasty", "Q7313", role="leaves first stirred in a hot dry pan"),
                      ent("Ming dynasty", "Q9903", role="pan-dried green tea, oolong and yellow tea")])
    st.hide("teagroup")
    st.state("routeeast", intensity=0.5)

    st.step("portuguese", "The word chá reaches Europe", "1545-1567",
            """Western priests and merchants met tea in 16th-century China, where it was called chá. The earliest European reference to tea, written as chiai, is in Delle navigationi e viaggi by the Venetian Giambattista Ramusio, of 1545. In 1567 Russians came in contact with tea when the Cossack leaders Petrov and Yalyshev visited China. The Portuguese, who traded at Macao, picked up the Cantonese pronunciation cha, and through them the word entered English in the 1590s. The first recorded shipment of tea by a European nation came only in 1607.""",
            date=when(1545, end=(1567,)), camera={"center": [110.0, 28.0], "zoom": 4.2},
            entities=[ent("Portuguese Empire", "Q200464", role="its traders at Macao passed on the word cha", show=True), ent("Macau", "Q14773", role="trading post leased to Portugal by the Ming in 1557")])
    st.hide("teagroup")
    st.state("macau", active=True)
    st.state("guangzhou", active=True)

    st.step("dutch", "The Dutch carry it home", "1607-1664",
            """In 1607 the Dutch East India Company moved a cargo of tea from Macao to Java. Two years later it bought the first consignment shipped from Hirado in Japan to Europe. Tea grew fashionable in The Hague, and the Dutch introduced it to Germany and France and across the Atlantic to New Amsterdam, today's New York. Through the Dutch, who traded across their colonial empire, the form tea came into English in the 17th century, from the Malay teh or the Min Chinese tê.""",
            date=when(1607, end=(1664,)), camera={"center": [20.0, 30.0], "zoom": 1.5},
            entities=[ent("Dutch Republic", "Q170072", role="home of the Company", show=True), ent("Dutch Empire", "Q130654", role="its overseas trade")])
    st.state("batavia", active=True)
    st.state("hirado", active=True)
    st.state("amsterdam", active=True)
    st.state("newyork", active=True, state="new")
    st.state("routejava", active=True, line=chain(MACAU_JAVA))
    st.state("routenl", active=True, line=chain(HIRADO_EU))
    st.state("routeny", active=True, line=chain(ATLANTIC_NY))
    st.put("ship", start=list(HIRADO), at=list(AMSTERDAM), move="sail", via=HIRADO_EU[1:-1])
    conj(st)
    st.put("ship2", start=list(AMSTERDAM), at=list(NEWYORK), move="sail", via=ATLANTIC_NY[1:-1])
    conj(st)

    st.step("england", "Chaa, chaw and a queen's habit", "1615-1662",
            """The first record of tea in English is a letter of 1615 in which Richard Wickham, who ran an East India Company office in Japan, asked a merchant in Macao for "the best sort of chaw". Peter Mundy came across tea in Fujian in 1637 and wrote that it was only water with a kind of herb boiled in it. A London coffee house sold tea in 1657, Samuel Pepys tasted it in 1660, and Catherine of Braganza took the habit to the English court when she married Charles II in 1662. Even so, tea was not widely drunk in the British Isles until the 18th century, and it stayed expensive until late in that century.""",
            date=when(1615, end=(1662,)), camera={"center": [20.0, 40.0], "zoom": 2.4},
            entities=[ent(*EIC, role="its Japan office wrote the first English record", show=True), ent("British", "Q842438", role="new drinkers")])
    st.hide("teagroup")
    st.hide("ship2")
    st.state("london", active=True)
    st.state("europetea", active=True, area=hull(AMSTERDAM, LONDON, (2.35, 48.85), (13.4, 52.5), km=120))

    st.step("russia", "Camels, furs and a khan's gift", "1638-1679",
            """Russia's tea came overland. The Mongolian khan gave Tsar Michael I four poods (65-70 kg) of tea in 1638. According to Jeremiah Curtin, it was possibly in 1636 that the envoy Vassili Starkov, sent to the Altyn Khan, was given 250 pounds of tea for the tsar; Starkov at first refused, seeing no use for a load of dead leaves, but the khan insisted. In 1679 Russia concluded a treaty for regular supplies of tea from China by camel caravan, in exchange for furs.""",
            date=when(1638, end=(1679,)), camera={"center": [75.0, 47.0], "zoom": 2.9},
            entities=[ent("Tsardom of Russia", "Q186096", role="concluded the 1679 caravan treaty", show=True),
                      ent("Michael I of Russia", "Q181915", role="received the khan's gift of tea")])
    st.hide("teagroup")
    st.hide("ship")
    st.hide("ship2")
    st.state("moscow", active=True)
    st.state("routerussia", active=True, line=chain(RUSSIA))
    st.put("caravan", start=[116.4, 39.9], at=list(MOSCOW), move="trade", via=RUSSIA[1:-1])
    conj(st)

    st.step("silver", "Silver out, opium in", "1685",
            """The Qing Kangxi Emperor, who had banned foreign products from being sold in China, decreed in 1685 that all goods bought from China must be paid for in silver coin or bullion. Foreign traders therefore had to pay silver for tea and other goods. To earn it back they looked for another product to sell to China and found opium, and the Chinese government's attempts to curtail the opium trade led to war. The need to address the British trade deficit caused by the tea trade resulted in the Opium Wars.""",
            date=when(1685), camera={"center": [112.0, 24.0], "zoom": 4.4},
            entities=[ent("Kangxi Emperor", "Q17790", role="issued the 1685 silver decree", show=True), ent("Qing dynasty", "Q8733", role="the ruling dynasty of China", show=False),
                      ent(*EIC, role="traded in tea and later opium")])
    st.hide("teagroup")
    st.hide("ship")
    st.hide("ship2")
    st.hide("caravan")
    st.state("guangzhou", state="held")
    st.hide("caravan")

    st.step("smuggling", "Smugglers, a tax and the Boston harbour", "1720s-1785",
            """In the 1720s English drinkers settled on black tea with sugar and milk. Tea smuggling in the 18th century let the general public afford tea, until the British government removed the tax on tea by 1785, ending the smuggling trade. Across the Atlantic the Tea Act, passed on 10 May 1773, let the East India Company sell Chinese tea in the colonies without paying taxes apart from the Townshend duties. On 16 December 1773 members of the Sons of Liberty boarded the tea ships in Boston Harbor and threw 340 or 342 chests of tea into the water, a protest that escalated tensions between Great Britain and the Patriots.""",
            date=when(1773, 12, end=(1785,)), camera={"center": [-35.0, 46.0], "zoom": 2.7},
            entities=[ent("Kingdom of Great Britain", "Q161885", role="its government removed the tea tax by 1785", show=False), ent(*EIC, role="sold tea in the colonies", show=True),
                      ent("Boston Tea Party", "Q19024", role="the protest of 16 December 1773")])
    st.hide("teagroup")
    st.hide("caravan")
    st.state("boston", active=True, state="contested")
    st.state("routeboston", active=True, line=chain(LONDON_BOSTON))
    st.hide("ship2")
    st.put("ship3", start=list(LONDON), at=list(BOSTON), move="sail", via=LONDON_BOSTON[1:-1])
    conj(st)

    st.step("india", "Breaking the monopoly in Assam and Darjeeling", "1836-1856",
            """The British brought Chinese small-leaf tea into India in 1836 in an attempt to break the Chinese monopoly. In 1841 Archibald Campbell took seeds from Kumaun to Darjeeling, and the Alubari garden opened in 1856. In 1848 Robert Fortune was sent by the East India Company on a mission to China, begun in high secrecy, to bring the tea plant back to Britain. His Chinese plants went to the Himalayas, though most died. The British found a different tea native to Assam and hybridized it with the Chinese type, offering land in Assam to any European who would grow it for export.""",
            date=when(1836, end=(1856,)), camera={"center": [100.0, 25.0], "zoom": 3.6},
            entities=[ent("Company rule in India", "Q2001966", role="the colonial government that offered land in Assam for tea", show=True)])
    st.hide("ship")
    st.hide("ship2")
    st.hide("ship3")
    st.state("darjeeling", active=True, state="founded")
    st.state("routeassam", active=True, line=chain(SHANGHAI_ASSAM))
    st.state("indiatea", active=True, area=hull(ASSAM, DARJEELING, (91.0, 27.5), (92.5, 24.5), km=80))
    st.put("teagroup", start=list(SHANGHAI_ASSAM[0]), at=list(DARJEELING), move="spread", via=SHANGHAI_ASSAM[1:])
    conj(st)

    st.step("ceylon", "Ceylon and the falling price", "1867 to the late 19th century",
            """The British introduced the tea industry to Sri Lanka, then Ceylon, in 1867. Indian tea began arriving in Europe in large quantities, and the price fell steadily through the 19th century. By the late 19th century tea was an everyday drink for all levels of society in Britain and Ireland, no longer a luxury for festivals, wakes and work gatherings. In India itself, tea was at first drunk only by Anglo-Indians; it became widely drunk there in the 1950s after a successful advertising campaign by the India Tea Board.""",
            date=when(1867, end=(1900,)), camera={"center": [40.0, 8.0], "zoom": 1.6},
            entities=[ent("British Ceylon", "Q918153", role="new plantation island", show=True), ent("Colombo", "Q35381", role="port")])
    st.hide("ship")
    st.hide("ship2")
    st.state("colombo", active=True)
    st.state("ceylontea", active=True, area=hull((80.5, 7.3), (80.8, 6.5), (80.7, 7.9), km=40))
    st.state("routeceylon", active=True, line=chain(COLOMBO_LONDON))
    st.put("ship3", start=list(COLOMBO), at=list(LONDON), move="sail", via=COLOMBO_LONDON[1:-1])
    conj(st)

    features = [
        city("yunnan", YUNNAN, "Yunnan", name="Yunnan", qid="Q43194", kind="city"),
        city("chengdu", CHENGDU, "Chengdu", name="Chengdu", qid="Q30002", kind="city"),
        city("xian", XIAN, "Xi'an", name="Xi'an", qid="Q5826", kind="city"),
        city("kyoto", KYOTO, "Japan", name="Japan", kind="city"),
        city("macau", MACAU, "Macao", name="Macau", qid="Q14773", kind="port"),
        city("guangzhou", GUANGZHOU, "Guangzhou", name="Guangzhou", qid="Q16572", kind="port"),
        city("hirado", HIRADO, "Hirado", name="Hirado", kind="port"),
        city("batavia", BATAVIA, "Java", name="Java", kind="port"),
        city("amsterdam", AMSTERDAM, "Amsterdam", name="Amsterdam", qid="Q727", kind="port"),
        city("newyork", NEWYORK, "New Amsterdam", name="New Amsterdam", qid="Q223308", kind="port"),
        city("london", LONDON, "London", name="London", qid="Q84", kind="port"),
        city("moscow", MOSCOW, "Moscow", name="Moscow", qid="Q649", kind="city"),
        city("boston", BOSTON, "Boston", name="Boston", qid="Q100", kind="port"),
        city("darjeeling", DARJEELING, "Darjeeling", name="Darjeeling", kind="town"),
        city("colombo", COLOMBO, "Colombo", name="Colombo", qid="Q35381", kind="port"),
        region("home", "spread", "Native range of the tea plant", hull((95.0, 28.5), (98.0, 21.0), (104.0, 22.5), (108.0, 25.5), (110.0, 29.0), km=60), side="t", conjectural=True),
        region("hancore", "spread", "Early drinking: Sichuan and the Han heartland", hull(CHENGDU, XIAN, (111.0, 30.0), (106.0, 27.5), km=70), side="t", conjectural=True),
        region("eastasia", "spread", "Tea drinking in Tang China, Korea and Japan", hull(XIAN, NANJING, KYOTO, (126.5, 36.5), (108.0, 21.0), km=70), side="t", conjectural=True),
        region("europetea", "spread", "Tea in north-western Europe", hull(AMSTERDAM, LONDON, (2.35, 48.85), (13.4, 52.5), km=120), side="t", conjectural=True),
        region("indiatea", "spread", "Assam and Darjeeling plantations", hull(ASSAM, DARJEELING, (91.0, 27.5), (92.5, 24.5), km=80), side="t", conjectural=True),
        region("ceylontea", "spread", "Ceylon plantations", hull((80.5, 7.3), (80.8, 6.5), (80.7, 7.9), km=40), side="t", conjectural=True),
        march("routeeast", "Tea to Japan (reconstructed)", sea_chain(TANG_JAPAN), route_kind="trade", conjectural=True),
        march("routekorea", "Tea to Korea (reconstructed)", sea_chain(KOREA), route_kind="trade", conjectural=True),
        march("routejava", "Macao to Java, 1607", sea_chain(MACAU_JAVA), route_kind="voyage", conjectural=True),
        march("routenl", "Hirado to Europe (reconstructed)", sea_chain(HIRADO_EU), route_kind="voyage", conjectural=True),
        march("routeny", "To New Amsterdam (reconstructed)", sea_chain(ATLANTIC_NY), route_kind="voyage", conjectural=True),
        march("routerussia", "Caravan road to Russia (reconstructed)", chain(RUSSIA), route_kind="trade", conjectural=True),
        march("routeboston", "London to Boston (reconstructed)", sea_chain(LONDON_BOSTON), route_kind="voyage", conjectural=True),
        march("routeassam", "Fortune's plants to India (reconstructed)", sea_chain(SHANGHAI_ASSAM), route_kind="voyage", conjectural=True),
        march("routeceylon", "Tea to Europe (reconstructed)", sea_chain(COLOMBO_LONDON), route_kind="voyage", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="tea", kind="trade_route",
        entity={"name": "Tea", "wikidata": "Q6097"},
        title="Tea from China to the world, c. 200 BC to 1900", date_label="c. 200 BC-1900", year=-200,
        period={"start": {"year": -200}, "end": {"year": 1900}},
        camera={"center": [80.0, 30.0], "zoom": 2.2},
        intro="""Tea comes from a shrub that originated in the borderlands of south-western China, north-eastern India and northern Myanmar. People ate the leaves long before they drank them. By the Han tea was being boiled, under the Tang it became widely consumed and spread to Korea, Japan and Vietnam, and in the 16th century Portuguese priests and merchants introduced it to Europe. Dutch ships, Russian camel caravans, English coffee houses and the Boston protest followed, and in the 19th century the British began to grow tea on a large scale in colonial India and Ceylon.""",
        outcome="By the late 19th century tea was an everyday drink for all levels of society in Britain and Ireland, and the British grew it on a large scale in colonial India and Ceylon.",
        uncertainty="""No track is recorded for any route: the lines to Korea and Japan, the Dutch voyages to Java, Europe and New Amsterdam, the Russian caravan road, the voyage to Boston, the passage of Chinese plants to India and the line from Ceylon to Europe are reconstructions, as are the outline of the native range and every spread region. The Chinese small-leaf type has no known wild populations, so its origin is speculative. Russia's first tea is dated two ways: four poods given by the Mongolian khan to Tsar Michael I in 1638, and, according to Jeremiah Curtin, 250 pounds given to the envoy Vassili Starkov, possibly in 1636. The word cha is said to have entered English in the 1590s through the Portuguese, while the first record of tea in English is a letter of 1615. The Dutch introduction of tea to New Amsterdam is undated; the English seized the town and renamed it New York in 1664. A Pacific leg, such as the Manila galleons, is left out.""",
        legend=[{"swatch": "#15803d", "label": "Spread of tea (reconstructed)", "style": "fill"},
                {"swatch": "#b45309", "label": "Trade and sea routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Tea — Wikipedia", "url": "https://en.wikipedia.org/wiki/Tea", "kind": "web"},
                 {"title": "Boston Tea Party — Wikipedia", "url": "https://en.wikipedia.org/wiki/Boston_Tea_Party", "kind": "web"}],
        sides=[{"id": "t", "name": "Tea", "color": "#15803d"}],
        units=[{"id": "teagroup", "side": "t", "kind": "group", "label": "Tea and its growers"},
               {"id": "ship", "side": "t", "kind": "merchant_ship", "label": "Dutch tea cargo"},
               {"id": "ship2", "side": "t", "kind": "merchant_ship", "label": "Ship to New Amsterdam"},
               {"id": "ship3", "side": "t", "kind": "merchant_ship", "label": "Tea ship"},
               {"id": "caravan", "side": "t", "kind": "caravan", "label": "Camel caravan"}],
        features=features,
    )
