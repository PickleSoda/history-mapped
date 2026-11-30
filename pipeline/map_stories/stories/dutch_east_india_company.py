"""Dutch East India Company (VOC), 1602-1799 — map story builder (schema 3, trade_route).
Sources: the Wikipedia article on the Dutch East India Company (lead, Origins, Formative years, Growth,
Reorientation, Decline and fall, Main trading posts), read through `brief` and `research`.
Anchors: city and fort points from Wikidata/OSM (brief and `places`). Reconstructed: every shipping lane
(the sources name ports, not courses), the Spice Islands, Ceylon, Malabar and Taiwan areas.
Left out: the VOC's Cape-to-Japan network is mapped west of the 180th meridian only; nothing crosses the Pacific."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

AMS = (4.883, 52.367)          # Amsterdam P625 (brief)
BANTEN = (106.163, -6.037)     # Banten P625
BATAVIA = (106.813, -6.135)    # Batavia P625
CAPETOWN = (18.424, -33.925)   # Cape Town P625
GALLE = (80.215, 6.033)        # places (OSM)
COLOMBO = (79.861, 6.927)      # P625
COCHIN = (76.244, 9.968)       # places (OSM)
AMBON = (128.179, -3.696)      # places
BANDA = (129.898, -4.528)      # Fort Nassau, Banda Neira (OSM)
TERNATE = (127.383, 0.785)     # places
MALACCA = (102.249, 2.194)     # places (OSM city)
DEJIMA = (129.873, 32.744)     # P625
HIRADO = (129.554, 33.368)     # places
ZEELANDIA = (120.161, 23.002)  # Fort Zeelandia, Tainan (OSM)
PENGHU = (119.566, 23.570)     # places
NAGAPATTINAM = (79.843, 10.765)  # places (town)
PULICAT = (80.317, 13.418)     # places
QUILON = (76.591, 8.887)       # places (Kollam, OSM city)
COLACHEL = (77.252, 8.175)     # places (OSM town)

LEG1 = [AMS, (1.8, 51.0), (-3.0, 49.9), (-6.0, 48.6), (-10.2, 44.0), (-12.5, 38.0), (-18.5, 22.0), (-17.0, 5.0), (-5.0, -15.0), (8.0, -30.0), (CAPETOWN[0] - 0.9, -34.6)]
SUNDA = [(104.6, -6.6), (105.6, -6.25), (105.93, -5.92), (106.05, -5.82)]   # through the Sunda Strait, round Java's north-west corner
LEG2 = [(17.5, -35.4), (35.0, -38.0), (65.0, -38.5), (95.0, -28.0), (104.0, -10.0)] + SUNDA + [(106.17, -5.95), BANTEN]
LEG3 = [BANTEN, (106.2, -5.9), (106.6, -5.85), BATAVIA]
JAPAN = [BATAVIA, (107.3, -5.0), (108.8, -3.6), (108.5, -2.0), (108.2, 1.0), (107.0, 4.0), (113.0, 10.0), (117.5, 17.0), (119.2, 22.0), (119.0, 24.5), (123.0, 28.5), (127.5, 31.5), DEJIMA]
CEYLON = [BATAVIA, (106.6, -5.85)] + SUNDA[::-1] + [(97.0, -6.0), (88.0, -1.0), (82.0, 4.0), GALLE]
MALABAR = [GALLE, (79.0, 6.0), (77.0, 7.5), (76.0, 8.8), COCHIN]
SPICE = [BATAVIA, (111.0, -5.2), (116.5, -5.6), (121.5, -7.0), (126.0, -6.6), (129.2, -5.4), BANDA]
AMBON_LEG = [BANDA, (129.0, -4.3), AMBON]

VOC = ("Dutch East India Company", "Q159766")
REPUBLIC = ("Dutch Republic", "Q170072")


def build() -> dict:
    st = Story()
    all_cities = ["amsterdam", "banten", "batavia", "ambon", "banda", "capetown", "galle", "colombo", "cochin",
                  "malacca", "dejima", "hirado", "zeelandia", "penghu", "nagapattinam", "pulicat"]

    st.step("charter", "The States General charters a monopoly", "March 1602", """Dutch merchants had sailed to Banten in 1595 and to the Spice Islands in 1598, and Jacob van Neck's eight ships came home with a profit of about 400 percent. Competing Dutch merchant groups were now sending out rival fleets, while the English had pooled their capital in 1600. On 20 March 1602 the States General merged the Dutch ventures into one United East India Company, with a monopoly of Asian trade for 21 years, a capital of 6,440,200 guilders, and the right to build forts, keep armies and make treaties. Shares could be bought by any citizen.""",
            date=when(1602, 3), camera={"center": [10.0, 40.0], "zoom": 3.4},
            entities=[ent(*VOC, role="the chartered company"), ent(*REPUBLIC, role="granted the charter", show=True),
                      ent("Amsterdam", "Q727", role="seat of the main chamber"),
                      ent("Jacob van Neck", "Q2617124", role="led the first Dutch fleet to Maluku"),
                      ent("Cornelis de Houtman", "Q558994", role="led the 1595 voyage")])
    st.state("amsterdam", active=True)
    st.put("fleet", at=list(AMS))

    st.step("banten", "The first post at Banten", "1603", """The company's fleets now sailed the long Cape route that the Portuguese had kept secret. In February 1603 it took the carrack Santa Catarina off the Malay coast, and a joint Dutch and English force took another off Macau; the sale of the two cargoes was worth over half the original capital. In 1603 the first permanent Dutch post in Indonesia was set up at Banten, the pepper port of West Java. Banten was controlled by a powerful local ruler and faced stiff competition from Chinese and English traders, a weakness that later drove the search for a better base.""",
            date=when(1603), camera={"center": [55.0, -5.0], "zoom": 1.9},
            entities=[ent(*VOC, show=False), ent("Banten", "Q2086056", role="first permanent post")])
    st.state("route", active=True, line=chain(LEG1, LEG2))
    st.state("banten", active=True)
    st.put("fleet", start=list(AMS), at=list(BANTEN), move="sail", via=LEG1[1:] + LEG2[:-1])
    conj(st)

    st.step("hirado", "A trading post in Japan", "1609", """In 1609 the company opened a post at Hirado, the first of its posts in Japan. Japanese silver and copper would later pay for Indian and Chinese silk, cotton and porcelain, which in turn bought spices. The post stayed at Hirado until 1641.""",
            date=when(1609), camera={"center": [112.0, 18.0], "zoom": 2.6},
            entities=[ent(*VOC, show=False)])
    st.state("hirado", active=True)

    st.step("batavia", "Coen takes Jayakarta and builds Batavia", "May 1619", """The first governors-general worked from Ambon, which sat among the spices but far from Asia's trade lanes. In 1619 Jan Pieterszoon Coen, now governor-general, stormed Jayakarta on 30 May with nineteen ships and drove out the Banten forces. On the ashes he founded Batavia, the headquarters of the company in Asia. Coen's larger idea was a trade inside Asia whose profits would pay for spices, so that silver need not be shipped out from Europe. Batavia became the hub of the company's trade in Asia.""",
            date=when(1619, 5), camera={"center": [108.0, -4.0], "zoom": 5.2},
            entities=[ent("Jan Pieterszoon Coen", "Q470856", role="governor-general"), ent("Batavia", "Q1199713", role="new headquarters"),
                      ent(*VOC, show=False)])
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.state("batavia", active=True, state="founded")
    st.put("fleet", at=list(BATAVIA), move="sail", via=LEG3[1:-1])

    st.step("banda", "Banda, Amboyna and the Pescadores", "1620-1624", """In the 1620s almost the entire native population of the Banda Islands was driven away, starved to death or killed, to make way for Dutch plantations growing nutmeg for export. In 1623 company agents on Ambon tortured and executed twenty-one men, ten of them in the service of the English East India Company, on charges of treason; this Amboyna massacre grew out of the rivalry with the English over spices. Farther north, an attempt to force Ming China open by arms failed: the Chinese defeated the Dutch in a war over the Penghu islands in 1623 and 1624, and the company abandoned its Fort Vlissingen there for Taiwan.""",
            date=when(1620, end=(1624,)), camera={"center": [118.0, 8.0], "zoom": 3.4},
            entities=[ent("Banda Islands", "Q739411", role="nutmeg islands cleared for plantations"), ent("Amboyna massacre", "Q2081717", role="1623"),
                      ent("Ming dynasty", "Q9903", role="defeated the VOC at Penghu", show=True)])
    st.state("rspice", active=True, line=chain(SPICE, AMBON_LEG))
    st.state("banda", active=True)
    st.state("ambon", active=True)
    st.state("penghu", active=True, state="abandoned")
    st.state("zeelandia", active=True)
    st.state("spiceisles", active=True, area=hull(AMBON, BANDA, TERNATE, km=70))
    st.hide("fleet")
    st.put("spice", start=list(BATAVIA), at=list(AMBON), move="sail", via=SPICE[1:] + AMBON_LEG[1:-1])
    conj(st)

    st.step("captures", "Galle, Malacca and Dejima", "1640-1641", """In 1640 the company took the port of Galle in Ceylon from the Portuguese, breaking their hold on cinnamon, and in 1641 it took Malacca, which commanded the strait. The same year its Japanese post moved from Hirado to the island of Dejima in Nagasaki, where it stayed for over two hundred years as the only place in Japan where Europeans might trade. Batavia, the hub, now linked the Spice Islands, Ceylon and Japan.""",
            date=when(1640, end=(1641,)), camera={"center": [105.0, 8.0], "zoom": 2.7},
            entities=[ent("Dutch Ceylon", "Q1841483", role="Galle, 1640", show=True), ent("Dutch Malacca", "Q949314", role="taken 1641", show=True),
                      ent("Dejima", "Q640267", role="post from 1641")])
    st.state("rceylon", active=True, line=chain(CEYLON))
    st.state("rjapan", active=True, line=chain(JAPAN))
    st.state("galle", active=True, state="captured", by="voc")
    st.state("malacca", active=True, state="captured", by="voc")
    st.state("dejima", active=True)
    st.state("hirado", state="abandoned")
    st.hide("spice")
    st.put("ceylon", start=list(BATAVIA), at=list(GALLE), move="sail", via=CEYLON[1:-1])
    conj(st)
    st.put("japan", start=list(BATAVIA), at=list(DEJIMA), move="sail", via=JAPAN[1:-1])
    conj(st)

    st.step("cape", "A refreshment post at the Cape", "April 1652", """In 1652 Jan van Riebeeck set up a supply station at the Cape of Storms to serve company ships on the way to and from East Asia. Non-company ships could use it but were charged heavily. It was meant as a garden and a harbour, not a colony, yet it grew into the Cape Colony as Dutch and other European settlers arrived. Its main purpose was to supply fresh provisions to the fleets sailing between the Republic and Batavia, on a run where deaths were very high.""",
            date=when(1652, 4), camera={"center": [20.0, -22.0], "zoom": 2.9},
            entities=[ent("Jan van Riebeeck", "Q294769", role="founded the station"), ent("Dutch Cape Colony", "Q4807130", role="grew from the post", show=True),
                      ent("Cape Town", "Q5465", role="the post's site")])
    st.state("capetown", active=True, state="founded")
    st.hide("fleet")
    st.hide("ceylon")
    st.hide("japan")
    st.put("fleet", start=list(AMS), at=list(CAPETOWN), move="sail", via=LEG1[1:-1])
    conj(st)

    st.step("ceylon", "Colombo, Malabar and the loss of Taiwan", "1658-1663", """Colombo fell to the company in 1658 after a siege under Gerard Hulft, with help from the king of Kandy, and by 1659 the Portuguese were gone from the coast of Ceylon, leaving the cinnamon monopoly to the Dutch. To keep the Portuguese and the English from ever taking Ceylon, the company then seized the Portuguese posts on the Malabar Coast of India; the Portuguese garrison of Cochin capitulated in January 1663. In the east it lost ground: in 1661 and 1662 Koxinga's fleet besieged Fort Zeelandia, defeated the relief force from Java, and forced Frederick Coyett to surrender Taiwan.""",
            date=when(1658, end=(1663,)), camera={"center": [95.0, 12.0], "zoom": 3.1},
            entities=[ent("Colombo", "Q35381", role="taken 1658"), ent("Dutch Malabar", "Q5317339", role="from 1661", show=True), ent("Dutch Ceylon", "Q1841483", show=True),
                      ent("Koxinga", "Q197615", role="took Taiwan from the company")])
    st.state("colombo", active=True, state="captured", by="voc")
    st.state("cochin", active=True)
    st.state("zeelandia", state="captured")
    st.state("rmalabar", active=True, line=chain(MALABAR))
    st.state("ceylonarea", active=True, area=hull(GALLE, COLOMBO, km=30))
    st.state("malabararea", active=True, area=hull(QUILON, COCHIN, km=30))
    st.put("ceylon", start=list(GALLE), at=list(COCHIN), move="sail", via=MALABAR[1:-1])
    conj(st)

    st.step("peak", "The richest private company", "1669", """By 1669 the company was the richest private company the world had known. It had more than 150 merchant ships, 40 warships, 50,000 employees and a private army of 10,000, and it paid a dividend of 40 percent on the original investment. Silver and copper from Japan bought Indian and Chinese cloth, silk and porcelain, which were traded within Asia for spices or carried home. It had posts in Persia, Bengal and Siam, on the Malabar and Coromandel coasts and at the Cape; Batavia stood at the centre of them all.""",
            date=when(1669), camera={"center": [60.0, 0.0], "zoom": 1.9},
            entities=[ent(*VOC, show=False), ent("Dutch Bengal", "Q3432234", role="a main source of profit")])
    st.state("pulicat", active=True)
    st.hide("ceylon")
    st.put("fleet", start=list(CAPETOWN), at=list(BATAVIA), move="sail", via=LEG2[:5] + SUNDA + [(106.6, -5.85)])
    conj(st)

    st.step("bantenclosed", "Pepper wars and a shrinking Japan trade", "1684", """From about 1670 growth stalled. Japan's shogunate limited exports of silver and gold, and by 1685 Japan had ceased to be the linchpin of the company's trade within Asia. The Third Anglo-Dutch War interrupted the Europe run and drove up the price of pepper, drawing the English company into the market, which it flooded with pepper from India. The Dutch could outlast the English, whose shares fell from 600 to 250 by 1683, but French and Danish companies were also pressing in. In 1684 the company closed the open pepper market of Banten by treaty with the sultan. On the Coromandel Coast it moved its chief stronghold from Pulicat to Nagapattinam, to secure the pepper trade against the French and the Danes.""",
            date=when(1684), camera={"center": [95.0, 5.0], "zoom": 2.7},
            entities=[ent("East India Company", "Q83164", role="English rival"), ent("Danish East India Company", "Q826616", role="rival"),
                      ent("Banten", "Q2086056", role="pepper market closed by treaty")])
    st.state("nagapattinam", active=True)

    st.step("zamorin", "Retreat on the Malabar Coast", "1710-1721", """In 1710 the company forced the Zamorin of Calicut to trade only with it and to expel other Europeans. In 1715, urged on by the English, the Zamorin renounced the treaty. A Dutch army put down the revolt for a time, but the Zamorin kept trading with the English and French. In 1721 the company decided that it was no longer worth trying to dominate the pepper and spice trade of Malabar, scaled down its military presence and in effect yielded the area to English influence. Its posts on the coast, centred on Cochin, stayed Dutch until 1795.""",
            date=when(1710, end=(1721,)), camera={"center": [78.0, 10.0], "zoom": 5.0},
            entities=[ent("Dutch Malabar", "Q5317339", role="garrisons reduced", show=True), ent("East India Company", "Q83164", show=False)])
    st.state("malabararea", state="disrupted")

    st.step("massacre", "Batavia 1740 and Colachel 1741", "1740-1741", """After 1730 the company's fortunes fell. From 1720 the market for Indonesian sugar declined, dozens of Chinese sugar traders went bankrupt, and the unemployment that followed left gangs of jobless coolies. In 1740 rumours that the gangs would be deported from the Batavia area led to widespread rioting. Troops searched Chinese houses in Batavia for weapons; when a house burnt down by accident, soldiers and impoverished townspeople began killing and plundering the Chinese community. The directors ordered an official inquiry into the government of the Indies for the first time. In 1741 the warriors of Travancore under Marthanda Varma beat the Dutch at Colachel and captured their commander, Eustachius De Lannoy.""",
            date=when(1740, end=(1741,)), camera={"center": [92.0, 0.0], "zoom": 3.0},
            entities=[ent("Batavia", "Q1199713", role="1740 massacre"), ent("Battle of Colachel", "Q2663849", role="Travancore defeats the company, 1741")])
    st.state("batavia", state="disrupted")
    st.state("colachel", active=True, state="contested")

    st.step("war", "The Fourth Anglo-Dutch War", "1780-1783", """In 1780 war with Britain broke out, and British attacks cut the company's fleet by half and badly weakened its Asian position. The war cost it damages of up to 43 million guilders; loans to keep it running reduced its net assets to zero. Before the war the company had still been an enormous concern, with Asian capital of 46 million guilders, and had confined itself to a belt from Ceylon through the archipelago. After 1783 its financial troubles grew worse, and from about the 1790s the phrase perished under corruption came to sum up its future.""",
            date=when(1780, end=(1783,)), camera={"center": [60.0, -5.0], "zoom": 2.0},
            entities=[ent(*REPUBLIC, role="at war with Britain", show=True)])
    st.state("fleetrange", active=True, area=hull(GALLE, BATAVIA, AMBON, COLOMBO, km=80))
    st.state("batavia", state="held")
    st.state("colachel", active=False)

    st.step("end", "Nationalised on the last day of 1799", "1795-1799", """In early 1795 French intervention brought down the Dutch Republic, and its replacement by the Batavian Republic put the Dutch at war with Britain. British attacks on company shipping and colonies brought more losses. The British occupied the Cape in 1795 and Malacca from the same year, the Malabar posts were surrendered to them in 1795, and the Dutch forces in Ceylon surrendered on 14 February 1796. In 1796 the directors were dismissed and a Committee for Affairs relating to East India Trade and Possessions took over management. The charter was renewed several times, then allowed to expire on 31 December 1799, nationalising the company. The government of the Batavian Republic took over its possessions and debts, and the colony of the Dutch East Indies dates from 1800.""",
            date=when(1795, end=(1799, 12)), camera={"center": [60.0, 0.0], "zoom": 2.0},
            entities=[ent("Batavian Republic", "Q188553", role="state that took over", show=True), ent("Dutch East Indies", "Q188161", role="successor colony")])
    st.state("fleetrange", state="disrupted")
    st.state("capetown", state="captured", by="gb")
    st.state("cochin", state="captured", by="gb")
    st.state("colombo", state="captured", by="gb")
    st.state("galle", state="captured", by="gb")
    st.state("malacca", state="captured", by="gb")
    st.state("ceylonarea", active=False)
    st.state("malabararea", active=False)
    st.hide("fleet")

    features = [
        city("amsterdam", AMS, "Amsterdam", name="Amsterdam", qid="Q727", kind="port"),
        city("banten", BANTEN, "Banten", name="Banten", qid="Q2086056", kind="port"),
        city("batavia", BATAVIA, "Batavia", name="Batavia", qid="Q1199713", kind="port"),
        city("ambon", AMBON, "Ambon", name="Ambon", kind="port"),
        city("banda", BANDA, "Banda Neira", name="Banda Neira", kind="port"),
        city("capetown", CAPETOWN, "Cape Town", name="Cape Town", qid="Q5465", kind="port"),
        city("galle", GALLE, "Galle", name="Galle", kind="port"),
        city("colombo", COLOMBO, "Colombo", name="Colombo", qid="Q35381", kind="port"),
        city("cochin", COCHIN, "Cochin", name="Cochin", kind="port"),
        city("malacca", MALACCA, "Malacca", name="Malacca", kind="port"),
        city("dejima", DEJIMA, "Dejima", name="Dejima", qid="Q640267", kind="port"),
        city("hirado", HIRADO, "Hirado", name="Hirado", qid="Q328601", kind="port"),
        city("colachel", COLACHEL, "Colachel", name="Colachel", kind="site"),
        city("zeelandia", ZEELANDIA, "Fort Zeelandia", name="Fort Zeelandia", kind="port"),
        city("penghu", PENGHU, "Penghu", name="Penghu", kind="port"),
        city("nagapattinam", NAGAPATTINAM, "Nagapattinam", name="Nagapattinam", kind="port"),
        city("pulicat", PULICAT, "Pulicat", name="Pulicat", kind="port"),
        march("route", "Amsterdam to Batavia via the Cape", sea_chain(LEG1, LEG2, LEG3), route_kind="trade"),
        march("rspice", "Batavia to Banda and Ambon", sea_chain(SPICE, AMBON_LEG), route_kind="trade"),
        march("rceylon", "Batavia to Ceylon", sea_chain(CEYLON), route_kind="trade"),
        march("rjapan", "Batavia to Dejima", sea_chain(JAPAN), route_kind="trade"),
        march("rmalabar", "Ceylon to Malabar", sea_chain(MALABAR), route_kind="trade"),
        region("spiceisles", "extent", "Spice Islands under Dutch control", hull(AMBON, BANDA, TERNATE, km=70), side="voc"),
        region("ceylonarea", "extent", "Dutch coast of Ceylon", hull(GALLE, COLOMBO, km=30), side="voc"),
        region("malabararea", "extent", "Dutch Malabar", hull(QUILON, COCHIN, km=30), side="voc"),
        region("fleetrange", "influence", "The company's Asian belt in 1780", hull(GALLE, BATAVIA, AMBON, COLOMBO, km=80), side="voc"),
    ]
    for f in features:
        f["conjectural"] = True if f.get("kind") in ("route", "region") or f["id"].startswith("r") else f.get("conjectural", False)
    return st.doc(
        schema=3, slug="dutch-east-india-company", kind="trade_route",
        entity={"name": "Dutch East India Company", "wikidata": "Q159766"},
        title="The Dutch East India Company's network, 1602-1799", date_label="1602-1799", year=1602,
        period={"start": {"year": 1602, "month": 3}, "end": {"year": 1799, "month": 12}},
        camera={"center": [70.0, 5.0], "zoom": 1.9},
        intro="""The Dutch East India Company, the VOC, was chartered in March 1602 as a joint-stock company with a monopoly of Dutch trade in Asia. It sent ships round Africa to Batavia, its Asian headquarters, and from there ran lanes to the Spice Islands, Ceylon, India, Taiwan and Japan. Its idea was that trade inside Asia would pay for spices bound for Europe. The company fought the Portuguese, the English, Chinese forces and Indian rulers for posts, and it lost some of them. This story follows the Cape route, its main forts and factories, and the long decline to nationalisation at the end of 1799.""",
        outcome="""The company's charter expired on 31 December 1799, and the government of the Batavian Republic took over its possessions and debts; the colony of the Dutch East Indies dates from 1800. By then the Cape, Malacca, the Malabar posts and Ceylon were in British hands.""",
        uncertainty="""Every shipping lane is a reconstruction through named capes and straits (Cape of Good Hope, Sunda Strait, Karimata Strait, Taiwan Strait); it does not follow the company's own charts or sailing instructions. The Spice Islands, Ceylon, Malabar and 1780 belt areas are rough outlines, not borders. The Hirado post is dated only to 1609, and the move of the Coromandel stronghold from Pulicat to Nagapattinam is not dated; it is grouped here with the Banten treaty of 1684. The end of the company is dated in more than one way: its charter expired on 31 December 1799, after its directors had been dismissed in 1796, but one account has the Batavians nationalise the company in 1796 and the company hand its territories to the Batavian Republic in 1798, while the Dutch East Indies is dated from 1800. The French conquest of the Dutch Republic is dated to 1794 in one account and to 1795 in others. The workforce is given as 50,000 employees in 1669, and elsewhere as 25,000 employees working in Asia and 11,000 en route at the height of the company's existence.""",
        legend=[{"swatch": "#c2410c", "label": "Trade lane (reconstructed)", "style": "line"},
                {"swatch": "#fb923c", "label": "Area of Dutch control (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Port or fort", "style": "dot"}],
        sources=[{"title": "Dutch East India Company — Wikipedia", "url": "https://en.wikipedia.org/wiki/Dutch_East_India_Company", "kind": "web"}],
        sides=[{"id": "voc", "name": "Dutch East India Company", "color": "#c2410c", "polity": {"name": VOC[0], "wikidata": VOC[1]}},
               {"id": "gb", "name": "Great Britain", "color": "#b91c1c", "polity": {"name": "Kingdom of Great Britain", "wikidata": "Q161885"}}],
        units=[{"id": "fleet", "side": "voc", "kind": "merchant_ship", "label": "Europe fleet"},
               {"id": "spice", "side": "voc", "kind": "merchant_ship", "label": "Spice Islands ship"},
               {"id": "ceylon", "side": "voc", "kind": "merchant_ship", "label": "Ceylon ship"},
               {"id": "japan", "side": "voc", "kind": "merchant_ship", "label": "Japan ship"}],
        features=features,
    )
