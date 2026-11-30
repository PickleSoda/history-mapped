"""East India Company, 1600-1874 — map story builder (schema 3, expansion).
Sources: Wikipedia 'East India Company' (History, Foothold in India, Expansion, China, Disestablishment) via `research`;
Wikidata dates for the wars named. Anchors: towns and battles from their P625 (Surat, Madras, Bombay, Calcutta,
Masulipatnam, Plassey, Buxar, Swally); Srirangapatna, Pune, Lahore, Delhi, Kanpur, Guangzhou, Ambon, Bantam from `places`.
Reconstructed: every sea route, the army moves, and the hand-drawn Company-territory hulls (rough, conjectural)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

LONDON = (-0.1, 51.5)
CAPE = (18.48, -34.48)
SURAT = (72.84, 21.205)
BOMBAY = (72.832, 18.939)
MADRAS = (80.275, 13.0825)
MASULI = (81.133, 16.167)
CALCUTTA = (88.37, 22.5675)
PLASSEY = (88.25, 23.8)
BUXAR = (83.983, 25.567)
PATNA = (85.14, 25.6)
CUTTACK = (85.88, 20.46)
PURNIA = (87.47, 25.78)
RANGPUR = (89.25, 25.75)
SRIRANGA = (76.685, 12.423)
PUNE = (73.855, 18.521)
DELHI = (77.22, 28.63)
KANPUR = (80.32, 26.46)
LAHORE = (74.314, 31.566)
MULTAN = (71.472, 30.198)
CANTON = (113.259, 23.129)
HONGKONG = (114.159, 22.278)
AMBON = (128.08, -3.64)
BANTAM = (106.163, -6.037)
SWALLY = (72.617, 21.167)
STHELENA = (-5.715, -15.965)

LEG_CAPE = [LONDON, (0.55, 51.48), (1.0, 51.5), (1.7, 51.45), (1.75, 51.0), (0.6, 50.55), (-1.0, 50.35), (-5.0, 49.0), (-14.0, 38.0),
            (-18.5, 33.5), (-19.5, 28.5), (-20.0, 15.0), (-12.0, -10.0), (5.0, -30.0), CAPE]
LEG_INDIAN = [CAPE, (20.0, -35.7), (26.0, -34.7), (31.5, -31.6), (35.0, -28.0), (48.0, -10.0), (62.0, 10.0), SURAT]
LEG_SOUTH = [SURAT, (72.5, 20.9), (72.25, 19.5), (72.5, 15.0), (74.5, 9.0), (77.5, 7.5), (80.0, 5.45), (81.4, 5.8),
             (82.3, 7.0), (82.1, 9.3), (80.6, 12.0), MADRAS]
LEG_BENGAL = [MADRAS, (82.5, 16.0), (86.0, 19.5), (88.2, 21.3), CALCUTTA]
LEG_CHINA = [MADRAS, (86.0, 9.0), (95.0, 6.3), (97.6, 5.8), (100.0, 3.5), (103.3, 1.22), (103.8, 1.19), (104.42, 1.3), (108.0, 5.0),
             (112.0, 15.0), (113.6, 21.5), (113.76, 22.2), (113.72, 22.5), (113.66, 22.78), (113.45, 23.05), CANTON]
MARCH_BUXAR = [PLASSEY, (87.5, 24.8), PATNA, BUXAR]

POLITY_ENG = ("Kingdom of England", "Q179876")
MUGHAL = ("Mughal Empire", "Q33296")
BENGAL = ("Bengal", "Q80338")
RULE = ("Company rule in India", "Q2001966")
EIC = ("East India Company", "Q83164")
BRITISH = ("British Empire", "Q8680")


def build() -> dict:
    st = Story()

    st.step("charter", "A London company for the Indies", "December 1600",
        """On 31 December 1600 Elizabeth I granted a charter to the Earl of Cumberland and 218 others, creating the Governor and Company of Merchants of London trading into the East Indies, a joint-stock company for the Indian Ocean trade. The charter gave it a fifteen-year monopoly of English trade east of the Cape of Good Hope and west of the Straits of Magellan, with Thomas Smythe as its first governor. Its first voyage, under James Lancaster in Red Dragon in 1601, set up factories at Bantam on Java and in the Moluccas.""",
        date=when(1600, 12), camera={"center": [10.0, 30.0], "zoom": 2.6},
        entities=[ent(*EIC, role="the company", show=False), ent(*POLITY_ENG, role="home kingdom", show=True)])
    st.state("london", active=True)
    st.put("fleet", at=list(LONDON))

    st.step("surat-1608", "Ships at Surat", "1608",
        """Company ships docked at Surat in Gujarat in 1608. The way to India ran south through the Atlantic and round the Cape of Good Hope, the route James Lancaster had first taken to the Arabian Sea in 1591. The company's first temporary factory on Indian soil had already been set up in 1605 at Masulipatnam, on the Andhra coast of the Bay of Bengal. In 1609 James I renewed the company's charter for an indefinite period, on condition that its privileges would lapse if its trade was unprofitable for three years running.""",
        date=when(1608), camera={"center": [40.0, 5.0], "zoom": 2.4},
        entities=[ent(*MUGHAL, role="the realm that held the ports", show=True)])
    st.state("route-out", active=True, line=chain(LEG_CAPE, LEG_INDIAN))
    st.state("surat", active=True)
    st.state("masulipatnam", active=True)
    st.put("fleet", start=list(LONDON), at=list(SURAT), move="sail", via=LEG_CAPE[1:] + LEG_INDIAN[1:-1])
    conj(st)

    st.step("roe-1615", "Swally, a factory and an embassy", "1612-1615",
        """On 29-30 November 1612 four company galleons beat four Portuguese galleons and 26 barks off Suvali (Swally), a village near Surat. The company's first permanent factory followed at Surat in 1613. In 1615 James I sent Sir Thomas Roe to the Mughal emperor Jahangir to arrange a commercial treaty. Jahangir wrote back that English merchants were free to live, buy and sell in his ports and cities, and that neither the Portuguese nor anyone else should molest them.""",
        date=when(1612, 11, end=(1615, 12)), camera={"center": [75.0, 18.0], "zoom": 4.6},
        entities=[ent("Battle of Swally", "Q2092338", role="naval fight with the Portuguese"),
                  ent(*MUGHAL, role="granted trading rights", show=True),
                  ent("Portuguese India", "Q323904", role="rival", show=True)])
    st.state("swally", active=True)
    st.put("fleet", at=list(SWALLY))

    st.step("amboyna", "Amboyna and the turn to India", "1623",
        """The company's early profits came mainly from piracy in the Spice Islands, where it competed fiercely with the Dutch East India Company. The Dutch, better financed and backed by their government, won a near-monopoly there. In 1623 the company's factory at Amboyna in the Moluccas was attacked by the Dutch, a major setback that made the company formally abandon its efforts in the Spice Islands. It turned instead to India, and to Bengal in particular, where it was by then making steady, if less exciting, profits.""",
        date=when(1623), camera={"center": [105.0, 8.0], "zoom": 3.0},
        entities=[ent("VOC", "Q159766", role="Dutch rival", show=True),
                  ent("Maluku Islands", "Q3827", role="the spice islands")])
    st.state("ambon", active=True)
    st.state("bantam", active=True)
    st.put("fleet", start=list(SWALLY), at=list(SURAT))

    st.step("forts-1639", "Madras, Bombay and the factories", "1639-1647",
        """The company set up trading posts at Surat in 1619 and at Madras in 1639, where Fort St George was built. By 1647 it had 23 factories and settlements in India and 90 employees. Later, Portugal ceded Bombay to England as part of the dowry of Catherine of Braganza on her marriage to Charles II, and Bombay Castle became another company fort. Many of the major factories grew into populous, commercially influential cities, among them the walled forts of Fort William in Bengal, Fort St George in Madras and Bombay Castle.""",
        date=when(1639, end=(1647, 12)), camera={"center": [78.0, 16.0], "zoom": 4.0},
        entities=[ent("Madras", "Q1352", role="Fort St George"), ent("Bombay", "Q1156", role="Bombay Castle")])
    st.state("route-south", active=True, line=chain(LEG_SOUTH))
    st.state("madras", active=True)
    st.put("fleet", start=list(SURAT), at=list(MADRAS), move="sail", via=LEG_SOUTH[1:-1])
    conj(st)

    st.step("mughal-war", "Defeat by the Mughals", "1686-1695",
        """In 1686 the company opened naval operations against Shaista Khan, the Mughal governor of Bengal, which led to the siege of Bombay and the intervention of the emperor Aurangzeb. In 1689 a Mughal fleet under Sidi Yaqub attacked Bombay, and in 1690 the company surrendered; its envoys prostrated themselves before the emperor and paid a large indemnity. It then re-established itself at Bombay and set up a new base at Calcutta. In 1695 the pirate Henry Every took the Mughal treasure ship Ganj-i-Sawai; Aurangzeb had four company factories attacked and closed and their officers imprisoned, and the company promised to pay all reparations.""",
        date=when(1686, end=(1695, 12)), camera={"center": [80.0, 18.0], "zoom": 3.8},
        entities=[ent("Aurangzeb", "Q485547", role="Mughal emperor"), ent("Henry Every", "Q456882", role="pirate whose raid angered the emperor"),
                  ent(*MUGHAL, role="defeated the company", show=True)])
    st.state("route-bengal", active=True, line=chain(LEG_BENGAL))
    st.state("bombay", active=True)
    st.state("calcutta", active=True)
    st.put("fleet", start=list(MADRAS), at=list(CALCUTTA), move="sail", via=LEG_BENGAL[1:-1])
    conj(st)

    st.step("anarchy-1707", "After Aurangzeb", "1707-1756",
        """When Aurangzeb died in 1707, Bengal and other Mughal provinces fell into anarchy. Taxation collapsed, great rebellions broke out and almost every fief became effectively independent, with Delhi often held by Maratha, Afghan or usurping generals. The company used the chaos to take slow control of Bengal's affairs, to fight the French company for the east coast, and to sponsor rival powers on the subcontinent. Its factories became fortresses, and sepoys trained and armed on European lines began to change the way wars were fought.""",
        date=when(1707, end=(1756, 12)), camera={"center": [80.0, 22.0], "zoom": 3.8},
        entities=[ent(*MUGHAL, role="breaking up", show=True), ent("Maratha Empire", "Q83618", role="rising power", show=True),
                  ent(*BENGAL, role="the province the company eyed", show=True)])
    st.state("bengal-hold", active=True, state="contested", area=hull(CALCUTTA, PLASSEY, (87.0, 22.3), km=40))

    st.step("plassey", "Plassey, 1757", "23 June 1757",
        """At Plassey, on 23 June 1757, Robert Clive's force of roughly 800 soldiers and 2,200 sepoys defeated the Nawab of Bengal, Siraj ud-Daula. The victory owed more to a prior conspiracy with the nawab's commander Mir Jafar than to force. Mir Jafar was installed as nawab and the company received a settlement worth 3 million pounds. Mir Jafar's dependence on company backing drew the company deeper into governing Bengal. This was its first real territorial and financial foothold.""",
        date=when(1757, 6), camera={"center": [88.0, 23.3], "zoom": 6.0},
        entities=[ent("Battle of Plassey", "Q203233", role="Clive's victory"), ent(*BENGAL, role="the nawab's province", show=True)])
    st.put("army-bengal", start=list(CALCUTTA), at=list(PLASSEY), move="march")
    st.state("plassey-site", active=True)
    st.state("bengal-hold", state="captured", by="eic", area=hull(CALCUTTA, PLASSEY, (87.0, 22.3), (88.2, 24.2), km=45))

    st.step("diwani-1765", "Buxar and the diwani", "1764-1765",
        """On 22-23 October 1764 company forces under Hector Munro defeated the Mughal emperor Shah Alam II and his allies at Buxar, on the Ganges about 130 km west of Patna. In 1765 the Mughal emperor Shah Alam II granted the company the diwani, the right to collect and run the revenues of Bengal, Bihar and Orissa. That gave a trading firm a public revenue unmatched by any European enterprise, and let it pay for Bengal cloth from local taxes instead of silver from home. The company had become a territorial and fiscal power as much as a commercial one.""",
        date=when(1764, 10, end=(1765, 12)), camera={"center": [86.0, 23.5], "zoom": 5.0},
        entities=[ent("Battle of Buxar", "Q2355467", role="battle of 1764"), ent(*RULE, role="the company's rule", show=True),
                  ent(*BENGAL, role="its revenues", show=True)])
    st.put("army-bengal", start=list(PLASSEY), at=list(BUXAR), move="march", via=MARCH_BUXAR[1:-1])
    conj(st)
    st.state("buxar-site", active=True)
    st.state("bengal-hold", state="captured", by="eic", area=hull(CALCUTTA, BUXAR, PATNA, CUTTACK, km=60))

    st.step("famine-1770", "The cost of tax farming", "1770",
        """The Great Bengal famine struck Bengal and Bihar in 1769-1770, under the dual government that followed the diwani: the company collected the revenue while the nawab still ran the civil administration. Crop failures in 1768 and 1769 and a smallpox epidemic were its manifest causes. The company had farmed out tax collection and bought rice for its army, gave little direct relief and did not cut taxes. Between seven and ten million people were thought to have died, though some scholars consider these figures exaggerated and estimate at least one million deaths.""",
        date=when(1770), camera={"center": [87.5, 23.5], "zoom": 5.4},
        entities=[ent("Great Bengal famine of 1770", "Q2477522", role="famine in Company Bengal")])
    st.state("famine", active=True, state="peak", area=hull(CALCUTTA, PATNA, PURNIA, RANGPUR, (88.7, 24.0), km=50))

    st.step("mysore-1799", "Seringapatam, 1799", "1798-1799",
        """In the Fourth Anglo-Mysore War of 1798-1799 the company, with the Marathas and the Hyderabad state on its side, fought Tipu Sultan of Mysore. Three armies, one of them from Bombay, marched into Mysore in 1799 and besieged its capital, Srirangapatna (Seringapatam). On 4 May a final assault under Sir David Baird took the fort in about an hour, and Tipu was shot. Mysore, under a restored Wadiyar dynasty, became a princely state in a subsidiary alliance with the company and ceded Coimbatore and Dakshina Kannada to the British.""",
        date=when(1798, end=(1799, 5)), camera={"center": [78.0, 14.0], "zoom": 5.0},
        entities=[ent("Fourth Anglo-Mysore War", "Q617782", role="war of 1798-99"), ent("Mysore", "Q266923", role="defeated state", show=True)])
    st.hide("fleet")
    st.hide("army-bengal")
    st.put("army-madras", start=list(MADRAS), at=list(SRIRANGA), move="march", via=[(78.3, 12.9)])
    conj(st)
    st.state("srirangapatna", active=True, state="captured", by="eic")

    st.step("maratha-1818", "The Maratha collapse", "1817-1819",
        """The Third Anglo-Maratha War began on 5 November 1817, when the Peshwa Baji Rao II attacked the under-strength British cantonment at Pune; after the Battle of Khadki, Pune was surrendered to the British. The Peshwa fled and was pursued until he surrendered on 3 June 1818, and the war ran on into 1819. Most of his territory was annexed to the Bombay Presidency, while Nagpur, Indore, Gwalior and Jhansi became princely states acknowledging British control. The war left the company in control of most of India.""",
        date=when(1817, 11, end=(1819, 4)), camera={"center": [77.0, 20.0], "zoom": 4.2},
        entities=[ent("Third Anglo-Maratha War", "Q617210", role="war of 1817-19"), ent("Maratha Empire", "Q83618", role="defeated", show=True),
                  ent(*RULE, role="paramount power", show=True)])
    st.put("army-bombay", start=list(BOMBAY), at=list(PUNE), move="march")
    st.state("pune", active=True, state="captured", by="eic")
    st.state("bengal-hold", state="captured", by="eic", area=hull(CALCUTTA, BOMBAY, PUNE, MADRAS, DELHI, CUTTACK, km=60))

    st.step("china-opium", "Tea, silver and opium", "1715-1842",
        """British trade with China began in 1699, and in 1715 the company set up a permanent factory at Guangzhou (Canton). From the 1770s it sold opium to Chinese merchants in exchange for porcelain and tea, though the Qing banned the trade in 1796 and 1800. In India the drug was grown under a company monopoly; according to the economic historian Rolf Bauer, its farmers received less for raw opium than it cost to grow. Britain went to war with China in 1839, and the Treaty of Nanjing in 1842 ceded Hong Kong and gave British merchants special treatment.""",
        date=when(1839, end=(1842, 8)), camera={"center": [100.0, 12.0], "zoom": 3.0},
        entities=[ent("Qing dynasty", "Q8733", role="ruling China", show=True), ent("Treaty of Nanjing", "Q238262", role="1842 treaty"),
                  ent("Canton system", "Q2617767", role="the Guangzhou trade regime")])
    st.state("route-china", active=True, line=chain(LEG_CHINA))
    st.state("canton", active=True)
    st.state("hongkong", active=True)
    st.put("fleet", start=list(CALCUTTA), at=list(CANTON), move="sail", via=LEG_BENGAL[-2:0:-1] + [MADRAS] + LEG_CHINA[1:-1])
    conj(st)

    st.step("sikh-1849", "The last conquests", "1848-1849",
        """The company had handed its commercial trading assets in India to the government in 1833, but its armies fought on. The Second Anglo-Sikh War began in April 1848, when two British officers sent to take charge of Multan were murdered there and Sikh troops rose in revolt. Lord Dalhousie gathered an army for operations in November; Multan fell to General Whish on 22 January 1849, and on 21 February Gough won a complete victory at Gujrat. The Punjab was then annexed for the company. By 1858 most of modern India, Pakistan and Bangladesh, with Lower Burma, was ruled by the company or by princely states tied to it by treaties.""",
        date=when(1848, 4, end=(1849, 3)), camera={"center": [76.0, 28.0], "zoom": 4.2},
        entities=[ent("Second Anglo-Sikh War", "Q243590", role="last big war"), ent(*RULE, role="company government", show=True)])
    st.hide("fleet")
    st.hide("army-madras")
    st.put("army-bengal", start=list(BUXAR), at=list(MULTAN), move="march", via=[KANPUR, DELHI, LAHORE])
    conj(st)
    st.state("multan", active=True, state="captured", by="eic")
    st.state("lahore", active=True)
    st.state("bengal-hold", state="captured", by="eic", area=hull(CALCUTTA, BOMBAY, PUNE, MADRAS, DELHI, LAHORE, MULTAN, CUTTACK, km=60))

    st.step("rebellion-1857", "Rebellion and nationalisation", "1857-1858",
        """The Indian Rebellion of 1857 began on 10 May as a mutiny of company sepoys at Meerut, north-east of Delhi, and the rebels soon reached Delhi, where the Mughal ruler Bahadur Shah Zafar was declared emperor. With reinforcements, the company retook Kanpur by mid-July and Delhi by the end of September, and the rising was contained with the rebels' defeat at Gwalior on 20 June 1858. Under the Government of India Act 1858 the British government then took over the company's Indian possessions, its administrative machinery and its armed forces, and Company rule gave way to the British Raj.""",
        date=when(1857, 5, end=(1858, 8)), camera={"center": [79.0, 26.0], "zoom": 5.0},
        entities=[ent("Indian Rebellion of 1857", "Q129864", role="the rising"), ent("British Raj", "Q129286", role="the Crown's rule", show=True)])
    st.hide("army-bombay")
    st.put("army-bengal", start=list(MULTAN), at=list(DELHI), move="march", via=[LAHORE])
    st.state("delhi", active=True, state="contested")
    st.state("kanpur", active=True, state="contested")

    st.step("dissolution", "Dissolved, 1874", "1 June 1874",
        """The company lingered in vestigial form after 1858, managing the tea trade for the British government and the supply of Saint Helena. The East India Stock Dividend Redemption Act took effect on 1 January 1874 and the company was formally dissolved on 1 June 1874 after a final dividend. Its debts were serviced from Indian taxes until the Second World War. The Times said that it had accomplished a work no other trading company had attempted.""",
        date=when(1874, 6), camera={"center": [30.0, 5.0], "zoom": 1.8},
        entities=[ent(*BRITISH, role="successor of the company's power", show=True), ent("Saint Helena", "Q34497", role="island supplied by the company")])
    st.state("sthelena", active=True)
    st.state("london", state="founded")

    features = [
        city("london", LONDON, "London", name="London", kind="city"),
        city("surat", SURAT, "Surat", name="Surat", qid="Q4629", kind="port"),
        city("masulipatnam", MASULI, "Masulipatnam", name="Masulipatnam", qid="Q845662", kind="port"),
        city("madras", MADRAS, "Madras (Fort St George)", name="Madras", qid="Q1352", kind="port"),
        city("bombay", BOMBAY, "Bombay", name="Bombay", qid="Q1156", kind="port"),
        city("calcutta", CALCUTTA, "Calcutta (Fort William)", name="Calcutta", qid="Q1348", kind="port"),
        city("canton", CANTON, "Canton", name="Guangzhou", kind="port"),
        city("hongkong", HONGKONG, "Hong Kong", name="Hong Kong Island", qid="Q19483", kind="port"),
        city("ambon", AMBON, "Amboyna", name="Ambon", kind="port"),
        city("bantam", BANTAM, "Bantam", name="Bantam", kind="port"),
        city("srirangapatna", SRIRANGA, "Seringapatam", name="Srirangapatna", kind="city"),
        city("pune", PUNE, "Pune", name="Pune", kind="city"),
        city("lahore", LAHORE, "Lahore", name="Lahore", kind="city"),
        city("multan", MULTAN, "Multan", name="Multan", kind="city"),
        city("delhi", DELHI, "Delhi", name="Delhi", kind="city"),
        city("kanpur", KANPUR, "Kanpur", name="Kanpur", kind="city"),
        city("sthelena", STHELENA, "Saint Helena", name="Saint Helena", qid="Q34497", kind="port"),
        site("swally", SWALLY, "Swally, 1612", "Battle of Swally", "Q2092338"),
        site("plassey-site", PLASSEY, "Plassey, 1757", "Battle of Plassey", "Q203233"),
        site("buxar-site", BUXAR, "Buxar, 1764", "Battle of Buxar", "Q2355467"),
        march("route-out", "Outward voyage by the Cape", sea_chain(LEG_CAPE, LEG_INDIAN), route_kind="voyage"),
        march("route-south", "Surat to Madras", sea_chain(LEG_SOUTH), route_kind="voyage"),
        march("route-bengal", "Madras to Bengal", sea_chain(LEG_BENGAL), route_kind="voyage"),
        march("route-china", "Madras to Canton", sea_chain(LEG_CHINA), route_kind="trade"),
        region("bengal-hold", "extent", "Company-held land (rough)", hull(CALCUTTA, PLASSEY, km=40), side="eic"),
        region("famine", "affected", "Famine area 1770 (rough)", hull(CALCUTTA, PATNA, km=50), side="eic"),
    ]
    return st.doc(
        schema=3, slug="east-india-company", kind="expansion",
        entity={"name": "East India Company", "wikidata": "Q83164"},
        title="The East India Company, 1600-1874", date_label="1600-1874", year=1600,
        period={"start": {"year": 1600, "month": 12}, "end": {"year": 1874, "month": 6}},
        camera={"center": [60.0, 20.0], "zoom": 2.6},
        intro="""An English joint-stock company chartered on 31 December 1600 for the Indian Ocean trade ended as the ruler of much of the Indian subcontinent. Its first voyages went round the Cape to Bantam and the Spice Islands; after the Dutch drove it from the islands it turned to India, with factories at Masulipatnam, Surat and Madras and later Bombay and Calcutta, and it lost a war to the Mughals in 1686-1690. After 1707 the Mughal order broke up, and Plassey in 1757 and the diwani of 1765 made the company a territorial and fiscal power. Wars against Mysore, the Marathas and the Sikhs followed, along with an opium trade to China. After the rebellion of 1857 the Crown took over, and the company was dissolved in 1874. This replay follows the posts, the fleets and the armies, and the widening land the company held.""",
        outcome="The Crown took over the company's Indian rule in 1858 and the company itself was dissolved on 1 June 1874.",
        uncertainty="All sea routes and the army moves are reconstructed, as are the extents of Company-held land and of the famine zone: rough outlines round named places, not actual borders. Bombay passed from Portugal to England on 11 May 1661 as part of Catherine of Braganza's dowry, and under a royal charter of 27 March 1668 the Crown leased it to the company. The battle of Swally is dated 29-30 November 1612, and also 9-10 December 1612, the same days in the other calendar style; the account of the fighting itself has a skirmish on the 29th and the main action at daylight on 30 October, followed by a standoff until 5 December. The 1770 famine's death toll is disputed: seven to ten million in the usual estimates, at least one million in lower scholarly ones. The exact course of the Sikh war and of the 1857 rising is simplified.",
        legend=[{"swatch": "#1d4ed8", "label": "Sea route (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Company-held land (rough)", "style": "fill"}],
        sources=[{"title": "East India Company - Wikipedia", "url": "https://en.wikipedia.org/wiki/East_India_Company", "kind": "web"}]
        + [{"title": f"{t} - Wikipedia", "url": "https://en.wikipedia.org/wiki/" + t.replace(" ", "_"), "kind": "web"}
           for t in ("Battle of Swally", "Battle of Buxar", "Great Bengal famine of 1770", "Fourth Anglo-Mysore War",
                     "Third Anglo-Maratha War", "Second Anglo-Sikh War", "Indian Rebellion of 1857")],
        sides=[{"id": "eic", "name": "East India Company", "color": "#dc2626", "polity": {"name": EIC[0], "wikidata": EIC[1]}}],
        units=[{"id": "fleet", "side": "eic", "kind": "fleet", "label": "Company ships"},
               {"id": "army-bengal", "side": "eic", "kind": "army", "label": "Bengal army"},
               {"id": "army-madras", "side": "eic", "kind": "army", "label": "Madras army"},
               {"id": "army-bombay", "side": "eic", "kind": "army", "label": "Bombay army"}],
        features=features,
    )
