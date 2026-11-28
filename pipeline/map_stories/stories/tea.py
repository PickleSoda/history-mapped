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

TANG_JAPAN = [XIAN, (112.0, 33.5), NANJING, (125.0, 31.0), (131.0, 32.0), KYOTO]
KOREA = [NANJING, (123.0, 35.0), (126.5, 36.5)]
MACAU_JAVA = [MACAU, (110.0, 16.0), (107.5, 8.0), (105.0, 0.0), BATAVIA]
HIRADO_EU = [HIRADO, (124.0, 28.0), (113.0, 12.0), (104.0, 1.8), (95.0, 3.0), (80.0, 4.0),
             (60.0, -18.0), (30.0, -34.6), (18.0, -35.5), (8.0, -18.0), (-20.0, 10.0),
             (-16.0, 28.0), (-11.0, 40.0), (-5.0, 48.0), (2.0, 51.0), AMSTERDAM]
ATLANTIC_NY = [AMSTERDAM, (2.0, 51.0), (-5.0, 49.0), (-30.0, 47.0), (-60.0, 41.0), NEWYORK]
RUSSIA = [(116.4, 39.9), (110.0, 44.0), (104.0, 49.0), (90.0, 52.0), (70.0, 55.0), (50.0, 56.0), MOSCOW]
LONDON_BOSTON = [LONDON, (1.0, 51.0), (-6.0, 49.5), (-30.0, 47.0), (-60.0, 42.5), BOSTON]
SHANGHAI_ASSAM = [(121.0, 31.0), (121.5, 24.5), (115.0, 20.0), (105.0, 8.0), (98.0, 8.0), (88.0, 20.0), (88.0, 22.0)]
FORTUNE = [(121.0, 31.0), (118.0, 28.0), (114.0, 24.0), (113.259, 23.129)]


def build() -> dict:
    st = Story()
    CHINA = ("Han dynasty", "Q7209")
    TANG = ("Tang dynasty", "Q9683")
    SONG = ("Song dynasty", "Q7462")
    EIC = ("East India Company", "Q83164")
    st.step("origin", "A shrub of the south-western borderlands", "Before the Han",
            """The tea plant, Camellia sinensis, belongs to the hill country where south-western China, north-eastern India and northern Myanmar meet. Its probable centre of origin lies near the source of the Irrawaddy, from which it fanned out into south-east China, Indo-China and Assam. Leaves were eaten, put in soups or fermented and chewed for a long time before anyone steeped them. Drinking may have begun in Yunnan as medicine. Genetic work suggests the Chinese small-leaf and Assam types diverged tens of thousands of years ago, and that Indian Assam tea was domesticated independently.""",
            date=when(-200), camera={"center": [100.0, 26.0], "zoom": 4.6},
            entities=[ent("Yunnan", "Q43194", role="where drinking may have begun", show=True),
                      ent("Myanmar", "Q836", role="part of the native range")])
    st.state("home", active=True, area=hull((95.0, 28.5), (98.0, 21.0), (104.0, 22.5), (108.0, 25.5), (110.0, 29.0), km=60))
    st.state("yunnan", active=True)

    st.step("sichuan", "Boiled in Sichuan, bought in Wuyang", "Second century to 59 BC",
            """Written and physical traces start under the Han. The earliest known physical tea, found in 2016 in the tomb of Emperor Jing of Han near Xi'an, shows that Han emperors drank it by the second century BC. Wang Bao's labour contract of 59 BC tells a youth to boil tea and to buy it at Wuyang, the first known mention of boiling. Cultivation is first recorded on Meng Mountain near Chengdu. Before the Tang the habit stayed mostly southern, centred on Jiankang, and northern aristocrats thought it poorer than yogurt.""",
            date=when(-150, end=(-59,)), camera={"center": [108.0, 31.0], "zoom": 5.0},
            entities=[ent(*CHINA, role="its emperors drank tea", show=True), ent("Hua Tuo", "Q31749", role="3rd-century physician who praised bitter tu")])
    st.state("chengdu", active=True)
    st.state("xian", active=True)
    st.state("hancore", active=True, area=hull(CHENGDU, XIAN, (111.0, 30.0), (106.0, 27.5), km=70))
    st.put("teagroup", start=list(YUNNAN), at=list(CHENGDU), move="spread")
    conj(st)

    st.step("tang", "Lu Yu and the Classic of Tea", "8th century",
            """Under the Tang tea became a drink of the whole country. Lu Yu, who lived from 733 to 804, wrote the Classic of Tea, and the modern word cha appears there, made by dropping a stroke from the older tu. Tea was pressed into cakes and boiled, with Lu Yu allowing salt but little else. From Tang China the habit travelled to Korea, Japan and Vietnam. The routes drawn here are conjectural lines between known centres.""",
            date=when(780), camera={"center": [120.0, 33.0], "zoom": 4.4},
            entities=[ent(*TANG, role="made tea a national drink", show=True), ent("Lu Yu", "Q948270", role="author of the Classic of Tea"),
                      ent("Japan", "Q17", role="received tea"), ent("Korea", "Q18097", role="received tea")])
    st.state("kyoto", active=True)
    st.state("routeeast", active=True, line=chain(TANG_JAPAN))
    st.state("routekorea", active=True, line=chain(KOREA))
    st.state("eastasia", active=True, area=hull(XIAN, NANJING, KYOTO, (126.5, 36.5), (108.0, 21.0), km=70))
    st.put("teagroup", start=list(CHENGDU), at=list(KYOTO), move="spread", via=TANG_JAPAN[1:-1])
    conj(st)

    st.step("song", "Loose leaf and the pan", "Song to Ming, 960-1500",
            """Preparation changed more than the geography. By the Song loose-leaf tea had appeared next to cakes. Under the Yuan and Ming, fresh leaves were stirred in a hot dry pan, rolled and dried, which stopped them from darkening and kept tea green. In the 15th century oolong was developed by letting leaves partly oxidize, and yellow tea came from a careless batch of green. Later Western buyers preferred the fully oxidized black tea. The step marks a change of technique, with no new region.""",
            date=when(960, end=(1500,)), camera={"center": [112.0, 30.0], "zoom": 4.4},
            entities=[ent(*SONG, role="loose-leaf tea appeared", show=True), ent("Mongol Empire", "Q12557", role="Yuan rule over China")])
    st.hide("teagroup")
    st.state("routeeast", intensity=0.5)

    st.step("portuguese", "Chá reaches Venice and Macao", "1545-1567",
            """Western priests and merchants met tea in 16th-century China and called it chá. The earliest European printed reference, as chiai, is in Ramusio's Delle navigationi e viaggi of 1545. In 1567, according to the tradition recorded, Cossack leaders Petrov and Yalyshev met tea on a visit to China. Macao, held by the Portuguese Empire, was where Westerners met the trade, though the sources give no shipment from it before the Dutch cargo of 1607.""",
            date=when(1545, end=(1567,)), camera={"center": [110.0, 28.0], "zoom": 4.2},
            entities=[ent("Portuguese Empire", "Q200464", role="held Macao", show=True), ent("Macau", "Q14773", role="western priests and merchants met tea here")])
    st.hide("teagroup")
    st.state("macau", active=True)
    st.state("guangzhou", active=True)

    st.step("dutch", "The Dutch carry it home", "1607-1664",
            """In 1607 the Dutch East India Company moved a cargo of tea from Macao to Java. Two years later it bought the first consignment shipped from Hirado in Japan to Europe. Tea grew fashionable in The Hague, and the Dutch spread it to Germany and France and across the Atlantic to New Amsterdam, today's New York. The sea lines are reconstructed, following the usual Cape route of the day, and the dating of the New Amsterdam leg is only bounded by the colony's existence.""",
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
            """The first English word for tea appears in 1615, when Richard Wickham of the East India Company's Japan office asked a Macao merchant for the best sort of chaw. Peter Mundy found it in Fujian in 1637 and wrote that it was only water with a herb boiled in it. A London coffee house sold tea in 1657, Samuel Pepys tasted it in 1660, and Catherine of Braganza brought the habit to Charles II's court in 1662. Even so, it stayed expensive and rare in Britain until the 18th century.""",
            date=when(1615, end=(1662,)), camera={"center": [20.0, 40.0], "zoom": 2.4},
            entities=[ent(*EIC, role="its Japan office wrote the first English record", show=True), ent("British", "Q842438", role="new drinkers")])
    st.hide("teagroup")
    st.hide("ship2")
    st.state("london", active=True)
    st.state("europetea", active=True, area=hull(AMSTERDAM, LONDON, (2.35, 48.85), (13.4, 52.5), km=120))

    st.step("russia", "Camels, furs and a khan's gift", "1638-1679",
            """Russia's tea came overland. According to one account the Mongolian khan gave Tsar Michael I about four poods of it in 1638, and another gives 250 pounds carried by the envoy Vassili Starkov, possibly in 1636. Starkov first saw no use for a load of dead leaves. In 1679 Russia concluded a treaty for regular supplies of Chinese tea by camel caravan, in exchange for furs. The caravan road drawn here is a straight reconstruction across the steppe.""",
            date=when(1638, end=(1679,)), camera={"center": [75.0, 47.0], "zoom": 2.9},
            entities=[ent("Silk Road", "Q36288", role="the older overland corridor"), ent("Central Asia", "Q27275", role="crossed by the caravans")])
    st.hide("teagroup")
    st.hide("ship")
    st.hide("ship2")
    st.state("moscow", active=True)
    st.state("routerussia", active=True, line=chain(RUSSIA))
    st.put("caravan", start=[116.4, 39.9], at=list(MOSCOW), move="trade", via=RUSSIA[1:-1])
    conj(st)

    st.step("silver", "Silver out, opium in", "1685",
            """In 1685 the Qing Kangxi Emperor decreed that goods bought from China must be paid for in silver coin or bullion. Tea and other Chinese goods thus drew silver out of European hands. Traders looked for something China would buy, found opium, and attempts by the Chinese government to curb that trade led to war. This step marks the point where tea trade begins to shape politics; the wars themselves lie beyond this map story's focus, and the sources used do not date them.""",
            date=when(1685), camera={"center": [112.0, 24.0], "zoom": 4.4},
            entities=[ent(*EIC, role="trader", show=True), ent("Qing dynasty", "Q8733", role="issued the silver decree", show=False)])
    st.hide("teagroup")
    st.hide("ship")
    st.hide("ship2")
    st.hide("caravan")
    st.state("guangzhou", state="held")
    st.hide("caravan")

    st.step("smuggling", "Smugglers, a tax and the Boston harbour", "1720s-1785",
            """In the 1720s English drinkers settled on black tea with sugar and milk. Smuggling in the 18th century brought tea within reach of ordinary people until the government removed the tax by 1785, ending the trade. Across the Atlantic the Tea Act, passed on 10 May 1773, let the East India Company sell Chinese tea in the colonies without paying taxes apart from the Townshend duties. On 16 December 1773 the Sons of Liberty dumped tea in Boston harbour, a protest that fed into the American Revolution.""",
            date=when(1773, 12, end=(1785,)), camera={"center": [-35.0, 46.0], "zoom": 2.7},
            entities=[ent("British", "Q842438", role="smuggling and taxation", show=False), ent(*EIC, role="sold tea in the colonies", show=True),
                      ent("Boston", "Q100", role="site of the Tea Party")])
    st.hide("teagroup")
    st.hide("caravan")
    st.state("boston", active=True, state="contested")
    st.state("routeboston", active=True, line=chain(LONDON_BOSTON))
    st.put("ship2", start=list(NEWYORK), at=list(BOSTON), move="sail")
    st.put("ship3", start=list(LONDON), at=list(BOSTON), move="sail", via=LONDON_BOSTON[1:-1])
    conj(st)

    st.step("india", "Breaking the monopoly in Assam and Darjeeling", "1836-1856",
            """The British brought Chinese small-leaf tea into India in 1836 to break the Chinese monopoly. In 1841 Archibald Campbell took seeds from Kumaun to Darjeeling, and the Alubari garden opened in 1856. In 1848 Robert Fortune was sent by the East India Company on a secret mission to bring the plant to Britain. His Chinese plants went to the Himalayas, though most died. The British found a different tea native to Assam and hybridized it with the Chinese type, offering land in Assam to any European who would grow it for export.""",
            date=when(1836, end=(1856,)), camera={"center": [100.0, 25.0], "zoom": 3.6},
            entities=[ent("Company rule in India", "Q2001966", role="ran the plantations", show=True), ent("Assam", "Q1164", role="native tea and plantations")])
    st.hide("ship")
    st.hide("ship2")
    st.hide("ship3")
    st.state("darjeeling", active=True, state="founded")
    st.state("routeassam", active=True, line=chain(SHANGHAI_ASSAM))
    st.state("indiatea", active=True, area=hull(ASSAM, DARJEELING, (91.0, 27.5), (92.5, 24.5), km=80))
    st.put("teagroup", start=list(KYOTO), at=list(DARJEELING), move="spread", via=[(125.0, 31.0), (121.0, 31.0), (105.0, 8.0), (88.0, 21.0)])
    conj(st)

    st.step("ceylon", "Ceylon and the falling price", "1867-1900",
            """The British introduced the tea industry to Sri Lanka, then Ceylon, in 1867. Indian tea began arriving in Europe in large quantities, and the price fell steadily through the 19th century. By the late 19th century tea was an everyday drink for all levels of society in Britain and Ireland, no longer a luxury for festivals, wakes and work gatherings. In India itself, tea was first drunk mainly by Anglo-Indians; it became widely drunk only in the 1950s after an India Tea Board advertising campaign.""",
            date=when(1867, end=(1900,)), camera={"center": [70.0, 20.0], "zoom": 2.6},
            entities=[ent("British Ceylon", "Q918153", role="new plantation island", show=True), ent("Colombo", "Q35381", role="port")])
    st.hide("ship")
    st.hide("ship2")
    st.state("colombo", active=True)
    st.state("ceylontea", active=True, area=hull((80.5, 7.3), (80.8, 6.5), (80.7, 7.9), km=40))
    st.state("routeceylon", active=True, line=chain([COLOMBO, (70.0, 8.0), (45.0, 12.0), (35.0, 28.0), (20.0, 33.0), (-5.0, 36.0), (-10.0, 42.0), (-5.0, 48.0), (0.0, 51.0), LONDON]))
    st.put("ship3", start=list(BOSTON), at=list(COLOMBO), move="sail", via=[(-30.0, 47.0), (-5.0, 36.0), (35.0, 28.0), (45.0, 12.0)])
    conj(st)

    features = [
        city("yunnan", YUNNAN, "Yunnan", name="Yunnan", qid="Q43194", kind="city"),
        city("chengdu", CHENGDU, "Chengdu", name="Chengdu", qid="Q30002", kind="city"),
        city("xian", XIAN, "Xi'an", name="Xi'an", qid="Q5826", kind="city"),
        city("kyoto", KYOTO, "Kyoto", name="Kyoto", qid="Q34600", kind="city"),
        city("macau", MACAU, "Macao", name="Macau", qid="Q14773", kind="port"),
        city("guangzhou", GUANGZHOU, "Guangzhou", name="Guangzhou", qid="Q16572", kind="port"),
        city("hirado", HIRADO, "Hirado", name="Hirado", kind="port"),
        city("batavia", BATAVIA, "Java (Batavia)", name="Batavia", kind="port"),
        city("amsterdam", AMSTERDAM, "Amsterdam", name="Amsterdam", qid="Q727", kind="port"),
        city("newyork", NEWYORK, "New Amsterdam", name="New York City", qid="Q60", kind="port"),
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
        march("routeceylon", "Ceylon to London (reconstructed)", sea_chain([COLOMBO, (70.0, 8.0), (45.0, 12.0), (35.0, 28.0), (20.0, 33.0), (-5.0, 36.0), (-10.0, 42.0), (-5.0, 48.0), (0.0, 51.0), LONDON]), route_kind="voyage", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="tea", kind="trade_route",
        entity={"name": "Tea", "wikidata": "Q6097"},
        title="Tea from China to the world, c. 200 BC to 1900", date_label="c. 200 BC-1900", year=-200,
        period={"start": {"year": -200}, "end": {"year": 1900}},
        camera={"center": [80.0, 30.0], "zoom": 2.2},
        intro="""Tea is a leaf from the hills where south-western China, north-eastern India and northern Myanmar meet. People ate it long before they steeped it. By the Han it was boiled in Sichuan, by the Tang it was a national drink and went on to Korea, Japan and Vietnam, and in the 16th century priests and merchants carried the word and then the leaf to Europe. Dutch ships, Russian camel trains, English coffee houses and the Boston protest followed, and in the 19th century British planters moved production to Assam, Darjeeling and Ceylon. This story follows the diffusion from the sources' scattered dates.""",
        outcome="By 1900 tea was an everyday drink in Britain and a plantation crop across India and Ceylon, no longer a Chinese monopoly.",
        uncertainty="""Every route is reconstructed, since the sources give no tracks: the Tang lines to Korea and Japan, the Dutch Cape and Atlantic voyages, the Russian caravan road, the voyages to Boston and Assam and the Ceylon-London line. The native-range hull and all spread regions are conjectural and not drawn from a source. The tea plant's origin is itself speculative, and sources differ on Russia's first tea, 1636 and 250 pounds against 1638 and four poods. Date ranges of the steps bracket the dated events they mention. A Pacific leg, such as Manila galleons or Polynesia, is omitted. Opium War dates are not given in the sources used.""",
        legend=[{"swatch": "#15803d", "label": "Spread of tea (reconstructed)", "style": "fill"},
                {"swatch": "#b45309", "label": "Trade and sea routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Tea — Wikipedia", "url": "https://en.wikipedia.org/wiki/Tea", "kind": "web"},
                 {"title": "Boston Tea Party — Wikipedia", "url": "https://en.wikipedia.org/wiki/Boston_Tea_Party", "kind": "web"}],
        sides=[{"id": "t", "name": "Tea", "color": "#15803d"}],
        units=[{"id": "teagroup", "side": "t", "kind": "group", "label": "Tea and its growers"},
               {"id": "ship", "side": "t", "kind": "merchant_ship", "label": "Dutch tea cargo"},
               {"id": "ship2", "side": "t", "kind": "merchant_ship", "label": "Ship to New Amsterdam"},
               {"id": "ship3", "side": "t", "kind": "merchant_ship", "label": "East Indiaman"},
               {"id": "caravan", "side": "t", "kind": "caravan", "label": "Camel caravan"}],
        features=features,
    )
