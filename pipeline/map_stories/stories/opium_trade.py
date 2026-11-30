"""Opium trade from India to Canton, 1770s-1860 with a short later coda — map story builder (schema 3, trade_route).
Sources: Wikipedia 'Opium' (History: Prohibition and conflict in China, Prohibitions in China, Recreational use in China,
Prohibition outside China, Indochina tax), 'Canton System', 'First Opium War', 'Second Opium War', 'Treaty of Nanking',
'Treaty of Tientsin', 'Lin Zexu', 'East India Company' (China), 'Malwa' (Geography), read through brief and research.
Anchors: cities, ports and straits from their Wikidata P625 (research); the Ganges line threads the P625 of the river towns;
the Malwa area hulls the Malwa article's districts; Nanjing, Tianjin, Beijing and the Pearl River mouth are approximate.
Reconstructed: every route line, the Bengal and Malwa poppy areas, the Golden Triangle area."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

CALCUTTA = (88.37, 22.5675)
PATNA = (85.141, 25.61)
VARANASI = (83.013, 25.319)
BOMBAY = (72.832, 18.939)      # DB point (Q1156): the Fort at the island's south end
MALWA = (75.54, 22.42)
MACAU = (113.538, 22.19)
GUANGZHOU = (113.26, 23.13)
FACTORIES = (113.248, 23.1138)
HUMEN = (113.605, 22.802)
HONGKONG = (114.159, 22.278)
ESTUARY = (113.85, 22.1)       # approximate: mouth of the Pearl River (conjectural anchorage)
SHANGHAI = (121.469, 31.2325)
NANJING = (118.78, 32.06)      # approximate
TIANJIN = (117.2, 39.13)       # approximate
BEIJING = (116.4, 39.9)        # approximate

# river towns (P625): Mokama, Munger, Bhagalpur, Sahibganj, Rajmahal, Farakka, Murshidabad, Nabadwip, Chinsurah
GANGES = [PATNA, (85.919, 25.39), (86.465, 25.381), (87.017, 25.25), (87.65, 25.25), (87.84, 25.05), (87.9, 24.817),
          (88.27, 24.18), (88.366, 23.409), (88.397, 22.909), CALCUTTA]
GANGES_UP = [VARANASI, (83.567, 25.583), (83.981, 25.56), PATNA]   # Ghazipur, Buxar
# down the Hooghly past Diamond Harbour and Sagar Island before the open bay
SEA_A = [CALCUTTA, (88.19, 22.19), (88.0, 21.5), (88.5, 19.0), (90.0, 13.0), (94.0, 8.0), (98.0, 5.8)]
# mid-strait past Rupat and Bengkalis, then south of Tanjung Piai and Singapore, north of Karimun and Batam
SEA_B = [(98.0, 5.8), (99.5, 4.6), (101.0, 2.5), (102.4, 1.85), (103.2, 1.35), (103.55, 1.17), (103.85, 1.2), (104.05, 1.25),
         (104.4, 1.3)]
SEA_C = [(104.4, 1.3), (107.5, 5.0), (110.5, 9.0), (113.5, 15.5), (113.6, 20.0), ESTUARY]
MALWA_LAND = [MALWA, (74.3, 21.0), BOMBAY]
BOMBAY_SEA = [BOMBAY, (72.86, 18.88), (71.5, 14.0), (75.0, 8.0), (80.5, 5.2), (86.0, 5.0), (92.0, 5.4), (98.0, 5.8)]
POEARL_UP = [ESTUARY, (113.75, 22.5), HUMEN, (113.4, 23.0), GUANGZHOU]
# kept offshore past Shantou, Nan'ao, Pingtan and the Zhejiang islands
WAR_FLEET = [HONGKONG, (115.0, 22.2), (116.5, 22.75), (117.5, 23.3), (118.8, 24.2), (120.3, 25.6), (121.3, 27.3),
             (122.3, 28.5), (122.5, 29.0), (122.4, 31.0), (122.1, 31.15),
             # up the Yangtze's south channel past Wusong, the Sutong, Jiangyin, Runyang and Nanjing bridge sites
             (121.53, 31.4), (121.3, 31.57), (120.995, 31.777), (120.83, 31.97), (120.6, 32.07), (120.27, 31.95),
             (120.05, 31.96), (119.75, 32.12), (119.55, 32.22), (119.36, 32.22), (119.1, 32.22), (118.9, 32.16),
             (118.74, 32.11), NANJING]
# Malwa article's districts (P625): Neemuch, Mandsaur, Rajgarh, Shajapur, Dewas, Indore, Dhar, Jhabua
MALWA_AREA = [(74.87, 24.45), (75.08, 24.03), (76.733, 24.008), (76.27, 23.43), (76.067, 22.967), (75.855, 22.719),
              (75.303, 22.599), (74.6, 22.77)]
WAR2 = [HONGKONG, (113.9, 22.4), HUMEN, (113.4, 23.0), (113.3, 23.07)]

QING = ("Qing dynasty", "Q8733")
BEIC = ("East India Company", "Q83164")
CANTON_SYS = ("Canton system", "Q2617767")
COHONG = ("Cohong", "Q845741")
W1 = ("First Opium War", "Q191282")
W2 = ("Second Opium War", "Q418151")
LIN = ("Lin Zexu", "Q184999")
DAOGUANG = ("Daoguang Emperor", "Q334351")


def build() -> dict:
    st = Story()

    st.step("canton-system", "Tea, silver and a single port", "1770s and after", """A Qing order of 1757 had pushed all trade with
        the West to one southern port, Canton. There the Cohong, a guild of Chinese merchants licensed in 1760, dealt with Western ships
        from the Thirteen Factories on the Pearl River. British demand for Chinese tea ran far ahead of Chinese interest in British goods,
        and China was repaid mostly in silver, so British silver stocks drained. The merchants looked for a commodity China would buy
        and did not itself grow in quantity. Opium, available from British-held India, would become it. A first ban of 1729 punished
        sellers and den keepers but not users, and opium use kept growing.""",
            date=when(1770, end=(1798, 12)),
            camera={"center": [105.0, 18.0], "zoom": 3.2},
            entities=[ent(*QING, role="restricted foreign trade to Canton", show=True),
                      ent(*CANTON_SYS, role="one-port trade policy"),
                      ent(*COHONG, role="licensed merchant guild"),
                      ent(*BEIC, role="British buyer of tea", show=True),
                      ent("Guangzhou", "Q16572", role="the only open port")])
    st.state("guangzhou", active=True)
    st.state("calcutta", active=True)
    st.state("macau", active=True)
    st.state("factories", active=True)
    st.note(offset(GUANGZHOU, east=-100_000, north=80_000), "Thirteen Factories, Canton", "label")

    st.step("bengal", "A monopoly crop in Bengal", "1780s to 1790s", """In India, growing the poppy, making the opium and shipping it
        to China were all under the East India Company, which ran the trade as a strict monopoly through a web of agencies. Raw opium
        was made into balls and packed into chests of about 60 to 65 kilograms, one picul each. The Company auctioned the chests at
        Calcutta, on the understanding that the private buyers would smuggle them into China. Bengal opium was so highly prized that
        it fetched twice the price of the Chinese product. The growing area shown, along the middle Ganges in what are now Bihar and
        Uttar Pradesh, is approximate.""",
            date=when(1780, end=(1799, 12)),
            camera={"center": [88.0, 23.5], "zoom": 5.0},
            entities=[ent(*BEIC, role="monopoly producer and auctioneer", show=True),
                      ent("Calcutta", "Q1348", role="auction town"),
                      ent("Patna", "Q80484", role="named by Lin Zexu as an opium source")])
    st.state("poppy-bengal", active=True)
    st.state("route-ganges", active=True, line=chain(GANGES_UP, GANGES))
    st.state("patna", active=True)
    st.state("varanasi", active=True)
    st.put("bengal-chests", start=list(PATNA), at=list(CALCUTTA), move="trade", via=GANGES[1:-1])
    conj(st)
    st.note(offset(CALCUTTA, east=-150_000, north=-100_000), "Chests auctioned at Calcutta", "event")

    st.step("ban-and-smuggling", "A ban, and more smuggling", "1799 to 1820", """By 1799 opium was banned outright in China, and the ban
        stood until 1860. Smuggling rose all the same. It had been about 200 chests a year under the Yongzheng Emperor and reached
        1,000 under Qianlong. Under the Jiaqing Emperor it came to 4,000. Auctioned chests left Calcutta by private ships, down the Bay of
        Bengal and through the Strait of Malacca, to be landed illegally on the south China coast. The route is the standard sea
        lane, drawn as a reconstruction. Officials who should have enforced the ban often took part.""",
            date=when(1799, end=(1820, 12)),
            camera={"center": [97.0, 14.0], "zoom": 3.4},
            entities=[ent(*QING, role="banned opium outright by 1799", show=True),
                      ent(*BEIC, role="source of the chests", show=True)])
    st.state("route-sea", active=True, line=chain(SEA_A, SEA_B, SEA_C))
    st.state("route-ganges", line=chain(GANGES_UP, GANGES))
    st.state("estuary", active=True)
    st.put("opium-fleet", start=list(CALCUTTA), at=list(ESTUARY), move="trade", via=SEA_A[1:] + SEA_B + SEA_C[:-1])
    conj(st)
    st.hide("bengal-chests")
    st.note(offset(ESTUARY, east=-100_000, north=-350_000), "Smuggled in; 4,000 chests a year", "event")

    st.step("rivals", "Malwa and other rivals", "1820s", """The Company had rivals. Portuguese traders carried opium from the
        independent Malwa states of western India, but by 1820 the British could restrict that trade: Malwa opium had to pass through
        Bombay on its way to an entrepot, and the British charged a pass duty there. Malwa farmland, long given to cotton, had been hit by
        factory-made cloth, and opium was a lucrative replacement. In the 1820s the newly independent United States also entered the
        Canton market, selling Turkish opium. The overland leg from Malwa to Bombay is reconstructed. The Turkish route is not drawn.""",
            date=when(1820, end=(1829, 12)),
            camera={"center": [80.0, 17.0], "zoom": 4.4},
            entities=[ent("Malwa", "Q550691", role="independent opium-growing region"),
                      ent("Mumbai", "Q1156", role="pass-duty point")])
    st.state("poppy-malwa", active=True)
    st.hide("opium-fleet")
    st.state("route-malwa", active=True, line=chain(MALWA_LAND))
    st.state("bombay", active=True)
    st.put("malwa-ship", start=list(MALWA), at=list(BOMBAY), move="trade", via=MALWA_LAND[1:-1])
    conj(st)
    st.note(offset(BOMBAY, east=-250_000, north=-50_000), "Pass duty charged at Bombay", "event")

    st.step("daoguang-boom", "Thirty thousand chests", "1830 to 1838", """Under the Daoguang Emperor, smuggling reached about 30,000 chests
        a year. The flow of silver had already reversed between 1804 and 1820, and between 1814 and 1850 the trade drained roughly 11
        percent of China's money supply. Opium smoking had begun as an elite luxury. By 1861 Wang Tao could write that even a village
        without a rice store would have a shop selling it. Senior officials were colluding with the trade. The Malwa lane is drawn on
        from Bombay to the Pearl River as a reconstruction.""",
            date=when(1830, end=(1838, 12)),
            camera={"center": [98.0, 12.0], "zoom": 3.3},
            entities=[ent(*DAOGUANG, role="emperor, ordered a crackdown"),
                      ent(*QING, role="losing silver", show=True),
                      ent(*BEIC, role="producer", show=True)])
    st.state("route-malwa", line=chain(MALWA_LAND, BOMBAY_SEA, SEA_B, SEA_C))
    st.put("malwa-ship", start=list(BOMBAY), at=list(ESTUARY), move="trade", via=BOMBAY_SEA[1:] + SEA_B + SEA_C[:-1])
    conj(st)
    st.note(offset(ESTUARY, east=-400_000, north=300_000), "About 30,000 chests a year", "event")

    st.step("lin-zexu", "Lin Zexu at Canton", "1839", """The Daoguang Emperor refused to legalise and tax opium and sent Lin Zexu to
        Guangzhou to end the trade for good. Lin wrote to Queen Victoria, though she never received the letter, and then used force in
        the foreign merchants' enclave. British and American dealers surrendered about 20,000 chests, and from 3 June 1839 Lin had the
        opium destroyed in public at Humen, down the Pearl River from Guangzhou. A chest had been worth nearly US$1,000 in 1800, so the
        loss was heavy.""",
            date=when(1839),
            camera={"center": [113.5, 22.9], "zoom": 8.0},
            entities=[ent(*LIN, role="imperial commissioner"),
                      ent(*DAOGUANG, role="ordered the ban enforced"),
                      ent("Guangzhou", "Q16572", role="where Lin forced the surrender"),
                      ent(*BEIC, role="source of the opium", show=True)])
    st.state("guangzhou", state="held")
    st.state("humen", active=True)
    st.hide("opium-fleet")
    st.hide("malwa-ship")
    st.note(offset(HUMEN, east=10_000, north=-15_000), "20,000 chests destroyed at Humen", "event")

    st.step("first-war", "Warships for free trade", "1840 to 1841", """The British government backed its merchants' demand for
        compensation, insisting on free trade and equal standing with China, and in June 1840 a naval expedition arrived. Fighting had
        begun in 1839 and lasted until 1842. After the British took the Humen forts in January 1841, Charles Elliot and the Qing
        commissioner Qishan agreed the Convention of Chuenpi, which would have given Britain Hong Kong and trade concessions. British
        forces occupied Hong Kong that month, but both governments rejected the convention and the fighting went on.""",
            date=when(1840, end=(1841, 12)),
            camera={"center": [113.9, 22.6], "zoom": 8.2},
            entities=[ent(*W1, role="the war"),
                      ent(*QING, role="defender", show=True),
                      ent("Hong Kong Island", "Q19483", role="occupied in January 1841")])
    st.state("hongkong", active=True, state="captured", held_by="brit")
    st.put("royal-fleet", at=list(HUMEN))
    st.note(offset(HUMEN, east=10_000, north=-20_000), "Convention of Chuenpi, 1841", "event")

    st.step("nanking", "The Treaty of Nanking", "29 August 1842", """With British warships poised to attack Nanjing, British and Chinese
        officials negotiated aboard HMS Cornwallis in the Yangtze. The treaty of 29 August 1842 had thirteen articles. China was to pay an
        indemnity, cede Hong Kong Island and open five treaty ports, Canton, Amoy, Fuzhou, Ningbo and Shanghai, which ended the Canton
        system. Opium itself was not legalised, and the trade went on. The fleet's path up the coast and the Yangtze is reconstructed.""",
            date=when(1842, 8),
            camera={"center": [118.0, 27.5], "zoom": 4.6},
            entities=[ent("Treaty of Nanjing", "Q238262", role="ended the war"),
                      ent(*W1, role="concluded"),
                      ent(*QING, role="signed under duress", show=True),
                      ent("Shanghai", "Q8686", role="one of the treaty ports")])
    st.state("nanjing", active=True)
    st.state("shanghai", active=True)
    st.state("route-war", active=True, line=chain(WAR_FLEET))
    st.put("royal-fleet", start=list(HUMEN), at=list(NANJING), move="sail", via=[WAR2[1], *WAR_FLEET[:-1]])
    conj(st)

    st.step("arrow-war", "The Arrow War at Canton", "1856 to 1857", """On 8 October 1856 Qing officials seized the Arrow, a British-registered
        ship, and arrested its Chinese crew. The consul Harry Parkes protested. On 22 October Viceroy Ye Mingchen handed over most of the
        men but not all, and the next day British gunboats shelled Canton. London sent a naval force under Michael Seymour, and France,
        citing the murder of a missionary, joined it. The allies gathered at Hong Kong, stormed Canton in December 1857 and captured Ye.
        The war would end in the forced legalisation of the opium trade.""",
            date=when(1856, 10, end=(1857, 12)),
            camera={"center": [113.7, 22.9], "zoom": 8.5},
            entities=[ent(*W2, role="the war"),
                      ent(*QING, role="defender", show=True),
                      ent("Guangzhou", "Q16572", role="stormed in December 1857")])
    st.state("route-war", active=False)
    st.hide("royal-fleet")
    st.put("seymour-fleet", start=list(HONGKONG), at=list(WAR2[-1]), move="sail", via=WAR2[1:-1])
    st.state("guangzhou", state="captured", held_by="brit")
    conj(st)

    st.step("tientsin", "Opium legalised", "1858 to 1860", """The Treaties of Tientsin, signed in June 1858 by China with Britain, France, the
        United States and Russia, opened more ports, allowed legations in Beijing and missionaries in the country, and effectively
        legalised the opium import. They were confirmed in the Convention of Peking of 1860. After 1860 the old ban was
        gone. China was forced to allow what it had spent decades fighting, and its own growers soon moved in. The sites are approximate
        and no fleet movement is drawn.""",
            date=when(1858, 6, end=(1860, 12)),
            camera={"center": [117.0, 36.0], "zoom": 4.8},
            entities=[ent("Treaties of Tianjin", "Q612577", role="legalised the import"),
                      ent(*W2, role="ended with the Convention of Peking"),
                      ent(*QING, role="forced to concede", show=True)])
    st.hide("seymour-fleet")
    st.state("tianjin", active=True)
    st.state("beijing", active=True)
    st.note(offset(TIANJIN, east=-60_000, north=-80_000), "Treaties of Tientsin, 1858", "event")

    st.step("domestic", "China grows its own", "1879 to 1906", """After the legalisation China began massive domestic production. Imports peaked in
        1879 at 6,700 tons. By 1906 China made 85 percent of the world's opium, some 35,000 tons, and about 27 percent of adult men,
        13.5 million people, used it regularly, although the 1906 figures have been criticised as overestimates. In
        1906 an anti-opium campaign aimed to end the problem within ten years. It succeeded for a time, but use rebounded after 1916.""",
            date=when(1879, end=(1906, 12)),
            camera={"center": [108.0, 28.0], "zoom": 3.6},
            entities=[ent(*QING, role="ruled the world's largest market", show=True)])
    st.state("guangzhou", state="held", held_by=None)
    st.note(offset(SHANGHAI, east=-1_000_000, north=-150_000), "35,000 tons made in China, 1906", "event")
    st.note(offset(BEIJING, east=-150_000, north=-60_000), "1906 ten-year anti-opium plan", "event")

    st.step("golden-triangle", "After 1949, the Golden Triangle", "1950s to 1971", """The Communist government is generally credited with ending
        opium use and growing in China during the 1950s by harsh repression and social reform. Ten million addicts were forced into
        treatment and dealers were executed. What was left of the trade moved south of the border into the Golden Triangle, serving
        Southeast Asia and reaching American soldiers in the Vietnam War: a study of soldiers returning home in 1971 found 20 percent
        of them dependent enough to suffer withdrawal. The area shown is approximate.""",
            date=when(1950, end=(1971, 12)),
            camera={"center": [100.0, 21.0], "zoom": 5.2},
            entities=[ent("Myanmar", "Q836", role="part of the Golden Triangle"),
                      ent("Thailand", "Q869", role="part of the Golden Triangle"),
                      ent("Laos", "Q819", role="part of the Golden Triangle"),
                      ent("People's Republic of China", "Q148", role="ended domestic opium")])
    st.state("golden-triangle", active=True)

    features = [
        city("calcutta", CALCUTTA, "Calcutta", name="Calcutta", qid="Q1348", kind="port"),
        city("patna", PATNA, "Patna", name="Patna", qid="Q80484", kind="city"),
        city("varanasi", VARANASI, "Varanasi", name="Varanasi", qid="Q79980", kind="city"),
        city("bombay", BOMBAY, "Bombay", name="Bombay", qid="Q1156", kind="port"),
        city("macau", MACAU, "Macau", name="Portuguese Macau", qid="Q3916279", kind="port"),
        city("guangzhou", GUANGZHOU, "Canton", name="Guangzhou", qid="Q16572", kind="port"),
        city("hongkong", HONGKONG, "Hong Kong", name="British Hong Kong", qid="Q1054923", kind="port"),
        city("shanghai", SHANGHAI, "Shanghai", name="Shanghai", qid="Q8686", kind="port"),
        city("nanjing", NANJING, "Nanjing", name="Nanjing", kind="city"),
        city("tianjin", TIANJIN, "Tianjin", name="Tianjin", kind="city"),
        city("beijing", BEIJING, "Beijing", name="Beijing", kind="city"),
        site("factories", FACTORIES, "Thirteen Factories", "Thirteen Factories", "Q371818"),
        site("humen", HUMEN, "Humen", "Humen", "Q477137"),
        site("estuary", ESTUARY, "Pearl River mouth (approx.)", "Pearl River estuary", None, conjectural=True),
        march("route-ganges", "Bengal opium down the Ganges", chain(GANGES_UP, GANGES), route_kind="trade"),
        march("route-sea", "Calcutta to the Pearl River", sea_chain(SEA_A, SEA_B, SEA_C), route_kind="trade"),
        march("route-malwa", "Malwa opium via Bombay", sea_chain(MALWA_LAND, BOMBAY_SEA, SEA_B, SEA_C), route_kind="trade"),
        march("route-war", "British fleet to Nanjing", sea_chain(WAR_FLEET), route_kind="campaign"),
        region("poppy-bengal", "extent", "Bengal growing districts (approx.)",
               hull(PATNA, VARANASI, (84.3, 26.2), (84.5, 24.8), km=45), side="brit", conjectural=True),
        region("poppy-malwa", "extent", "Malwa growing area (approx.)",
               hull(*MALWA_AREA, km=20), conjectural=True),
        region("golden-triangle", "extent", "Golden Triangle (approx.)",
               hull((98.5, 21.5), (101.5, 21.0), (101.5, 19.0), (98.5, 19.5), km=30), conjectural=True),
    ]
    return st.doc(
        schema=3, slug="opium-trade", kind="trade_route",
        entity={"name": "opium", "wikidata": "Q46452"},
        title="The opium trade from India to Canton, 1770s-1860", date_label="1770s-1860", year=1770,
        period={"start": {"year": 1770}, "end": {"year": 1971}},
        camera={"center": [100.0, 18.0], "zoom": 3.0},
        intro="""In the late 18th century British demand for Chinese tea ran far ahead of Chinese demand for British goods, and the Qing
            confined Western trade to Canton. From the 1770s the East India Company found a remedy in opium, grown under its monopoly in India
            and auctioned at Calcutta to private merchants, who smuggled it into China, where its sale had been banned since 1729. Smuggling
            grew from hundreds of chests a year to some 30,000 under the Daoguang Emperor and turned the flow of silver round. Lin Zexu's
            destruction of the surrendered stocks at Humen in 1839 led to the First Opium War, the cession of Hong Kong and five treaty ports.
            A second war, in which France joined Britain, brought the effective legalisation of imports in 1858. A short coda follows
            China's own production and the later Golden Triangle.""",
        outcome="The trade drained China of silver, brought about two wars and the treaty ports, and was legalised in 1858; China's campaign to end it began in 1906.",
        uncertainty="""All route lines (the Ganges, the sea lanes from Calcutta and from Bombay, the fleet's path to Nanjing) and the Bengal, Malwa
            and Golden Triangle areas are reconstructions; the sources read do not trace them. The pass between Malwa and Bombay is a guess,
            and the Pearl River anchorage, Nanjing, Tianjin and Beijing are approximate points. The Bengal area follows the East India Company
            article's 'what are now Uttar Pradesh and Bihar'; Varanasi and Patna as its ends are this map's choice. The articles differ on dates: Company opium sales to China began in the 1770s
            (East India Company) or 1781 (First Opium War); the outright ban came in 1799 (Opium), in 1796 with a Canton order of 1799 (First
            Opium War), or in 1796 and 1800 (East India Company); Lin's destruction is dated 1838 in the Opium article (and in one passage of
            the First Opium War article) but June 1839 in the First Opium War lead and the Lin Zexu article. The chest counts by reign are the Opium article's; the First Opium War article has nearly
            20,000 chests by 1831 and about twice that by the end of the decade. The Opium article's 1906 figures have been criticised as
            overestimates.""",
        legend=[{"swatch": "#b45309", "label": "Opium trade lane (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "British fleet track", "style": "line"},
                {"swatch": "#16a34a", "label": "Poppy-growing area (approx.)", "style": "fill"}],
        sources=[{"title": "Opium — Wikipedia", "url": "https://en.wikipedia.org/wiki/Opium", "kind": "web"},
                 {"title": "First Opium War — Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Opium_War", "kind": "web"},
                 {"title": "Canton System — Wikipedia", "url": "https://en.wikipedia.org/wiki/Canton_System", "kind": "web"},
                 {"title": "Second Opium War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Second_Opium_War", "kind": "web"},
                 {"title": "Treaty of Nanking — Wikipedia", "url": "https://en.wikipedia.org/wiki/Treaty_of_Nanking", "kind": "web"},
                 {"title": "Treaty of Tientsin — Wikipedia", "url": "https://en.wikipedia.org/wiki/Treaty_of_Tientsin", "kind": "web"},
                 {"title": "Lin Zexu — Wikipedia", "url": "https://en.wikipedia.org/wiki/Lin_Zexu", "kind": "web"},
                 {"title": "East India Company — Wikipedia", "url": "https://en.wikipedia.org/wiki/East_India_Company", "kind": "web"},
                 {"title": "Golden Triangle (Southeast Asia) — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Golden_Triangle_(Southeast_Asia)", "kind": "web"}],
        sides=[{"id": "brit", "name": "British East India Company and Britain", "color": "#1d4ed8",
                "polity": {"name": BEIC[0], "wikidata": BEIC[1]}},
               {"id": "qing", "name": "Qing China", "color": "#b91c1c",
                "polity": {"name": QING[0], "wikidata": QING[1]}}],
        units=[{"id": "bengal-chests", "side": "brit", "kind": "merchant_ship", "label": "Company chests, Patna to Calcutta"},
               {"id": "opium-fleet", "side": "brit", "kind": "merchant_ship", "label": "Smuggling ships from Calcutta"},
               {"id": "malwa-ship", "side": "brit", "kind": "merchant_ship", "label": "Malwa opium"},
               {"id": "royal-fleet", "side": "brit", "kind": "fleet", "label": "British naval force"},
               {"id": "seymour-fleet", "side": "brit", "kind": "fleet", "label": "Seymour's naval force"}],
        features=features,
    )
