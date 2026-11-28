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

LEG1 = [AMS, (1.8, 51.0), (-5.5, 48.2), (-12.5, 38.0), (-18.5, 22.0), (-17.0, 5.0), (-5.0, -15.0), (8.0, -30.0), (CAPETOWN[0] - 0.9, -34.6)]
LEG2 = [(17.5, -35.4), (35.0, -38.0), (65.0, -38.5), (95.0, -28.0), (104.0, -10.0), (105.8, -6.0), BANTEN]
LEG3 = [BANTEN, (106.6, -5.8), BATAVIA]
JAPAN = [BATAVIA, (108.0, -3.0), (109.5, 3.0), (113.0, 10.0), (117.5, 17.0), (119.2, 22.0), (119.0, 24.5), (123.0, 28.5), (127.5, 31.5), DEJIMA]
CEYLON = [BATAVIA, (105.8, -6.2), (97.0, -6.0), (88.0, -1.0), (82.0, 4.0), GALLE]
MALABAR = [GALLE, (79.0, 6.0), (77.0, 7.5), COCHIN]
SPICE = [BATAVIA, (111.0, -5.2), (116.5, -5.6), (121.5, -7.0), (126.0, -6.6), (129.2, -5.4), BANDA]
AMBON_LEG = [BANDA, (129.0, -4.3), AMBON]

VOC = ("Dutch East India Company", "Q159766")
REPUBLIC = ("Dutch Republic", "Q170072")


def build() -> dict:
    st = Story()
    all_cities = ["amsterdam", "banten", "batavia", "ambon", "banda", "capetown", "galle", "colombo", "cochin",
                  "malacca", "dejima", "hirado", "zeelandia", "penghu", "nagapattinam", "pulicat"]

    st.step("charter", "A monopoly chartered at Amsterdam", "March 1602", """Dutch merchants had sailed to Banten in 1595 and to the Spice Islands in 1598, and Jacob van Neck's eight ships came home with a profit of about 400 percent. Rival Dutch syndicates were now bidding against each other, while the English had pooled their capital in 1600. On 20 March 1602 the States General merged the Dutch ventures into one United East India Company, with a monopoly of Asian trade for 21 years, a capital of 6,440,200 guilders, and the right to build forts, keep armies and make treaties. Shares could be bought by any citizen.""",
            date=when(1602, 3), camera={"center": [10.0, 40.0], "zoom": 3.4},
            entities=[ent(*VOC, role="the chartered company"), ent(*REPUBLIC, role="granted the charter", show=True),
                      ent("Amsterdam", "Q727", role="seat of the main chamber"),
                      ent("Jacob van Neck", "Q2617124", role="led the first fleet to Maluku"),
                      ent("Cornelis de Houtman", "Q558994", role="led the 1595 voyage")])
    st.state("amsterdam", active=True)
    st.put("fleet", at=list(AMS))

    st.step("banten", "The first post at Banten", "1603", """The company's fleets now sailed the long Cape route that the Portuguese had kept secret. In February 1603 it took the carrack Santa Catarina off the Malay coast, and a joint Dutch and English force took another off Macau; the sale of the two cargoes was worth over half the original capital. In 1603 the first permanent Dutch post in Indonesia was set up at Banten, the pepper port of West Java. Banten was ruled by a strong local sultan and crowded with Chinese and English traders, a weakness that later drove the search for a better base.""",
            date=when(1603), camera={"center": [55.0, -5.0], "zoom": 1.9},
            entities=[ent(*VOC, show=False), ent("Banten", "Q2086056", role="first permanent post")])
    st.state("route", active=True, line=chain(LEG1, LEG2))
    st.state("banten", active=True)
    st.put("fleet", start=list(AMS), at=list(BANTEN), move="sail", via=LEG1[1:] + LEG2[:-1])
    conj(st)

    st.step("hirado", "A trading post in Japan", "1609", """In 1609 the company opened a post at Hirado, in western Japan, the first of its stations on the Japanese islands. It was small, but it mattered more than it looked: Japanese silver and copper would later pay for Indian cloth and Chinese silk, which in turn bought spices. The company's Japanese base stood at Hirado and then Nagasaki from 1609 to 1641. The post is anchored to the town; the shipping lane to it is drawn later, when Batavia could supply it.""",
            date=when(1609), camera={"center": [112.0, 18.0], "zoom": 2.6},
            entities=[ent(*VOC, show=False)])
    st.state("hirado", active=True)

    st.step("batavia", "Coen takes Jayakarta and builds Batavia", "May 1619", """The first governors-general worked from Ambon, which sat among the spices but far from Asia's trade lanes. In 1619 Jan Pieterszoon Coen, now governor-general, stormed Jayakarta on 30 May with nineteen ships and drove out the Banten forces. On the ashes he founded Batavia, the headquarters of the company in Asia. Coen's larger idea was a trade inside Asia whose profits would pay for spices, so that silver need not be shipped out from Europe. Batavia became the hub of every Dutch lane in the East.""",
            date=when(1619, 5), camera={"center": [108.0, -4.0], "zoom": 5.2},
            entities=[ent("Jan Pieterszoon Coen", "Q470856", role="governor-general"), ent("Batavia", "Q1199713", role="new headquarters"),
                      ent(*VOC, show=False)])
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.state("batavia", active=True, state="founded")
    st.put("fleet", at=list(BATAVIA), move="sail", via=[(106.5, -5.8)])

    st.step("banda", "Banda, Amboyna and the Pescadores", "1620-1624", """The 1620s were the company's violent years. The Banda Islands were emptied of most of their people, who were driven away, starved or killed, so that Dutch-run plantations could grow nutmeg. The Amboyna massacre of 1623 belongs to the rivalry with the English over the same trade. Farther north, an attempt to force Ming China open by arms failed: the Chinese defeated the Dutch in a war over the Penghu islands in 1623 and 1624, and the company abandoned its Fort Vlissingen there for Taiwan.""",
            date=when(1620, end=(1624,)), camera={"center": [118.0, 8.0], "zoom": 3.4},
            entities=[ent("Banda Islands", "Q739411", role="nutmeg islands cleared for plantations"), ent("Amboyna massacre", "Q2081717", role="1623"),
                      ent("Ming dynasty", "Q9903", role="defeated the VOC at Penghu", show=True)])
    st.state("rspice", active=True, line=chain(SPICE, AMBON_LEG))
    st.state("banda", active=True)
    st.state("ambon", active=True)
    st.state("penghu", active=True, state="abandoned")
    st.state("spiceisles", active=True, area=hull(AMBON, BANDA, TERNATE, km=70))
    st.hide("fleet")
    st.put("spice", start=list(BATAVIA), at=list(AMBON), move="sail", via=SPICE[1:] + AMBON_LEG[1:-1])
    conj(st)

    st.step("captures", "Galle, Malacca and Dejima", "1640-1641", """In 1640 the company took the port of Galle in Ceylon from the Portuguese, breaking their hold on cinnamon, and in 1641 it took Malacca, which commanded the strait. The same year its Japanese post moved from Hirado to the island of Dejima in Nagasaki, where it stayed for over two hundred years as the only place in Japan where Europeans might trade. Batavia now had three working lanes: to the Spice Islands, to Ceylon and to Japan, each fed by goods the others supplied.""",
            date=when(1640, end=(1641,)), camera={"center": [105.0, 8.0], "zoom": 2.7},
            entities=[ent("Dutch Ceylon", "Q1841483", role="Galle, 1640", show=True), ent("Dutch Malacca", "Q949314", role="taken 1641", show=True),
                      ent("Dejima", "Q640267", role="post from 1641")])
    st.state("rceylon", active=True, line=chain(CEYLON))
    st.state("rjapan", active=True, line=chain(JAPAN))
    st.state("galle", active=True, state="captured", by="voc")
    st.state("malacca", active=True, state="captured", by="voc")
    st.state("dejima", active=True)
    st.hide("spice")
    st.put("ceylon", start=list(BATAVIA), at=list(GALLE), move="sail", via=CEYLON[1:-1])
    conj(st)
    st.put("japan", start=list(BATAVIA), at=list(DEJIMA), move="sail", via=JAPAN[1:-1])
    conj(st)

    st.step("cape", "A refreshment post at the Cape", "April 1652", """In 1652 Jan van Riebeeck set up a supply station at the Cape of Storms to serve company ships on the way to and from East Asia. Non-company ships could use it but were charged heavily. It was meant as a garden and a harbour, not a colony, yet it grew into the Cape Colony as Dutch and other European settlers arrived. Halfway down the long voyage, the station shortened sickness and hunger on a run that otherwise lasted many months.""",
            date=when(1652, 4), camera={"center": [20.0, -22.0], "zoom": 2.9},
            entities=[ent("Jan van Riebeeck", "Q294769", role="founded the station"), ent("Dutch Cape Colony", "Q4807130", role="grew from the post", show=True),
                      ent("Cape Town", "Q5465", role="the post's site")])
    st.state("capetown", active=True, state="founded")
    st.hide("fleet")
    st.hide("ceylon")
    st.hide("japan")
    st.put("fleet", start=list(AMS), at=list(CAPETOWN), move="sail", via=LEG1[1:-1])
    conj(st)

    st.step("ceylon", "Colombo, Malabar and the loss of Taiwan", "1658-1663", """Colombo fell to the company in 1658 after a siege under Gerard Hulft, with help from the king of Kandy, and by 1659 the Portuguese were gone from the coast of Ceylon, leaving the cinnamon monopoly to the Dutch. The company then went after the Malabar Coast of India so that neither the Portuguese nor the English could return. In the east it lost ground: in 1661 and 1662 Koxinga's fleet besieged Fort Zeelandia, defeated the relief force from Java, and forced Frederick Coyett to surrender Taiwan.""",
            date=when(1658, end=(1663,)), camera={"center": [95.0, 12.0], "zoom": 3.1},
            entities=[ent("Colombo", "Q35381", role="taken 1658"), ent("Dutch Malabar", "Q5317339", role="from 1661", show=True), ent("Dutch Ceylon", "Q1841483", show=True)])
    st.state("colombo", active=True, state="captured", by="voc")
    st.state("cochin", active=True)
    st.state("zeelandia", active=True, state="abandoned")
    st.state("rmalabar", active=True, line=chain(MALABAR))
    st.state("ceylonarea", active=True, area=hull(GALLE, COLOMBO, km=30))
    st.state("malabararea", active=True, area=hull(COCHIN, (75.8, 11.25), km=30))
    st.put("ceylon", start=list(GALLE), at=list(COCHIN), move="sail", via=MALABAR[1:-1])
    conj(st)

    st.step("peak", "The richest private company", "1669", """By 1669 the company was the richest private company the world had known. It had more than 150 merchant ships, 40 warships, 50,000 employees and a private army of 10,000, and it paid a dividend of 40 percent on the original investment. Silver and copper from Japan bought Indian and Chinese cloth, silk and porcelain, which were traded within Asia for spices or carried home. Posts stretched from Persia and Bengal to Siam, the Coromandel Coast and the Cape; Batavia stood at the centre of them all.""",
            date=when(1669), camera={"center": [60.0, 0.0], "zoom": 1.9},
            entities=[ent(*VOC, show=False), ent("Dutch Bengal", "Q3432234", role="a main source of profit")])
    st.state("nagapattinam", active=True)
    st.state("pulicat", active=True)
    st.hide("ceylon")
    st.put("fleet", start=list(CAPETOWN), at=list(BATAVIA), move="sail", via=LEG2[:-1] + [LEG3[1]])
    conj(st)

    st.step("bantenclosed", "Pepper wars and a shrinking Japan trade", "1684", """From about 1670 growth stalled. Japan's shogunate limited exports of silver and gold, and by 1685 the island no longer carried the company's Asian trade. The Third Anglo-Dutch War interrupted the Europe run and opened the pepper market to the English company, which flooded it. The Dutch could outlast the English, whose shares fell from 600 to 250 by 1683, but French and Danish companies were also pressing in. In 1684 the company closed the open pepper market of Banten by treaty with the sultan and moved its Coromandel stronghold from Pulicat to Nagapattinam.""",
            date=when(1684), camera={"center": [95.0, 5.0], "zoom": 2.7},
            entities=[ent("East India Company", "Q83164", role="English rival"), ent("Danish East India Company", "Q826616", role="rival"),
                      ent("Banten", "Q2086056", role="pepper market closed by treaty")])
    st.state("banten", state="captured", by="voc")

    st.step("zamorin", "The Malabar Coast given up", "1710-1721", """In 1710 the company forced the Zamorin of Calicut to trade only with it and to expel other Europeans. In 1715, urged on by the English, the Zamorin renounced the treaty. A Dutch army put down the revolt, but the Zamorin kept trading with the English and French. In 1721 the company decided that the pepper and spice trade of Malabar was no longer worth the cost, scaled down its garrisons and in effect left the field to the English. This was the first large retreat from a region that had been won by arms.""",
            date=when(1710, end=(1721,)), camera={"center": [78.0, 10.0], "zoom": 5.0},
            entities=[ent("Dutch Malabar", "Q5317339", role="garrisons reduced", show=True), ent("East India Company", "Q83164", show=False)])
    st.state("malabararea", state="disrupted")

    st.step("massacre", "Batavia 1740 and Colachel 1741", "1740-1741", """After 1730 the company's fortunes fell. In 1740 Batavia's Chinese community, hit by the failing sugar trade, was the target of rumours of deportation; troops searched Chinese houses for weapons, a fire broke out, and soldiers and poor townspeople killed and plundered the Chinese. The directors ordered an official inquiry into the government of the Indies for the first time. In 1741 the warriors of Travancore under Marthanda Varma beat the Dutch at Colachel and took their commander captive.""",
            date=when(1740, end=(1741,)), camera={"center": [92.0, 0.0], "zoom": 3.0},
            entities=[ent("Batavia", "Q1199713", role="1740 massacre")])
    st.state("batavia", state="disrupted")
    st.state("cochin", state="disrupted")

    st.step("war", "The Fourth Anglo-Dutch War", "1780-1783", """In 1780 war with Britain broke out, and British attacks cut the company's fleet by half and badly weakened its Asian position. The war cost it damages of up to 43 million guilders; loans to keep it running reduced its net assets to zero. Before the war the company had still been an enormous concern, with Asian capital of 46 million guilders, and had confined itself to a belt from Ceylon through the archipelago. After 1783 its financial troubles grew worse, and the phrase perished under corruption began to be used of it.""",
            date=when(1780, end=(1783,)), camera={"center": [60.0, -5.0], "zoom": 2.0},
            entities=[ent(*REPUBLIC, role="at war with Britain", show=True)])
    st.state("fleetrange", active=True, area=hull(GALLE, BATAVIA, AMBON, COLOMBO, km=80))
    st.state("batavia", state="held")

    st.step("end", "Nationalised on the last day of 1799", "1795-1799", """After the French invasion of 1795 the Dutch Republic was replaced by the Batavian Republic, which put it at war with Britain and exposed company ships and colonies to attack. In 1796 the directors were dismissed and a state committee took over management. The charter was renewed several times, then allowed to lapse on 31 December 1799, and the company became state property. Its posts passed to the state, and Dutch rule in the East continued as the Dutch East Indies.""",
            date=when(1795, end=(1799, 12)), camera={"center": [60.0, 0.0], "zoom": 2.0},
            entities=[ent("Batavian Republic", "Q188553", role="state that took over", show=True), ent("Dutch East Indies", "Q188161", role="successor colony")])
    st.state("fleetrange", state="recovered")
    st.state("capetown", state="captured", by="voc")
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
        city("hirado", HIRADO, "Hirado", name="Hirado", kind="port"),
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
        region("malabararea", "extent", "Dutch Malabar", hull(COCHIN, (75.8, 11.25), km=30), side="voc"),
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
        intro="""The Dutch East India Company, the VOC, was chartered in March 1602 as a joint-stock company with a monopoly of Dutch trade east of the Cape. It sent ships round Africa to Batavia, its Asian headquarters, and from there ran lanes to the Spice Islands, Ceylon, India, Taiwan and Japan. Its idea was that trade inside Asia would pay for spices bound for Europe. The company fought Portuguese, English, Chinese and Indian rulers for posts, and it lost some of them. This story follows the Cape route, its main forts and factories, and the long decline to nationalisation at the end of 1799. The lanes are drawn only as far as the sources name ports and stops.""",
        outcome="""The company's charter lapsed on 31 December 1799 and the state took over its debts and posts, leaving the Dutch East Indies, Ceylon until 1796 and the Cape Colony as its legacy.""",
        uncertainty="""Every shipping lane is a reconstruction through named capes and straits (Cape of Good Hope, Sunda Strait, Karimata, Taiwan Strait); the sources name ports, not courses. The Spice Islands, Ceylon, Malabar and 1780 belt areas are rough hulls, not borders. The Banten and Cape steps simplify dates where the sources are general, and the article gives 1609 for Hirado without exact month. The article's own range for the Dutch Coromandel is inconsistent, so it is not drawn. The trans-Pacific Manila link is left out.""",
        legend=[{"swatch": "#c2410c", "label": "Trade lane (reconstructed)", "style": "line"},
                {"swatch": "#fb923c", "label": "Area of Dutch control (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Port or fort", "style": "dot"}],
        sources=[{"title": "Dutch East India Company — Wikipedia", "url": "https://en.wikipedia.org/wiki/Dutch_East_India_Company", "kind": "web"}],
        sides=[{"id": "voc", "name": "Dutch East India Company", "color": "#c2410c", "polity": {"name": VOC[0], "wikidata": VOC[1]}}],
        units=[{"id": "fleet", "side": "voc", "kind": "merchant_ship", "label": "Europe fleet"},
               {"id": "spice", "side": "voc", "kind": "merchant_ship", "label": "Spice Islands ship"},
               {"id": "ceylon", "side": "voc", "kind": "merchant_ship", "label": "Ceylon ship"},
               {"id": "japan", "side": "voc", "kind": "merchant_ship", "label": "Japan ship"}],
        features=features,
    )
