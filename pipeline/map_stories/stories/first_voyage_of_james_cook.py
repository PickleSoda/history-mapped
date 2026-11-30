"""The first voyage of James Cook, 1768-1771 — map story builder (schema 3, exploration).
Sources: Wikipedia 'James Cook' (First voyage) and 'First voyage of James Cook', read through brief/research.
Anchors: Plymouth, Cape Horn, Matavai Bay, Poverty Bay, Mercury Bay, Queen Charlotte Sound, Cape Farewell, Point Hicks,
Botany Bay, Seventeen Seventy, Endeavour River area, Cape York, Possession Island, Batavia, Cape of Good Hope, Saint Helena
from OSM/Wikidata points; reconstructed: every sea leg between named landfalls (open-ocean waypoints are conjectural)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain

PLYMOUTH = (-4.142, 50.371)
MADEIRA = (-16.95, 32.5)          # off Funchal
RIO = (-43.209, -22.911)
GUANABARA = (-43.145, -22.95)     # bay entrance
HORN = (-67.289, -55.979)
TAHITI = (-149.497, -17.500)      # Matavai Bay
RAIATEA = (-151.448, -16.819)
POVERTY = (177.99, -38.71)
KIDNAP = (177.096, -39.643)
MERCURY = (175.702, -36.833)
QCS = (174.27, -41.14)
QCS_MOUTH = (174.36, -41.04)
ADMIRALTY = (173.857, -40.962)
HICKS = (149.276, -37.80)
BOTANY = (151.18, -33.98)
BOTANY_MOUTH = (151.24, -34.01)
SEVENTEEN = (151.885, -24.164)
REEF = (145.55, -15.9)
ENDEAVOUR_R = (145.25, -15.46)
YORK = (142.53, -10.687)
POSSESSION = (142.398, -10.729)
SAVU = (121.847, -10.542)
BATAVIA = (106.827, -6.175)
CAPE = (18.472, -34.358)
CAPE_TOWN = (18.424, -33.91)
HELENA = (-5.713, -15.969)
DOWNS = (1.46, 51.22)

L1 = [PLYMOUTH, (-9.5, 47.0), (-15.0, 38.0), MADEIRA]
L2 = [MADEIRA, (-18.8, 30.0), (-22.0, 15.0), (-33.0, -5.0), (-34.0, -8.5), (-36.8, -14.0), (-37.8, -18.5), (-39.8, -21.6),
      (-41.6, -23.2), (-43.13, -23.05), GUANABARA, RIO]
L3 = [RIO, GUANABARA, (-43.13, -23.05), (-55.0, -40.0), (-65.0, -54.0), (-64.95, -54.75), (-65.8, -55.55), (-67.0, -56.2), HORN]
L4 = [HORN, (-80.0, -58.0), (-105.0, -45.0), (-130.0, -30.0), (-149.3, -17.4), TAHITI]
L5 = [TAHITI, RAIATEA, (-153.0, -30.0), (-160.0, -40.0), (-179.0, -40.0), (178.5, -39.3), (178.3, -38.85), POVERTY]
L6 = [POVERTY, (178.3, -38.85), (178.25, -39.2), (177.9, -39.5), (177.35, -39.62), KIDNAP, (177.35, -39.62), (177.9, -39.5),
      (178.25, -39.2), (178.3, -38.85), (178.6, -38.2), (178.75, -37.7), (178.5, -37.5), (177.0, -37.3), (176.05, -36.95), MERCURY]
L7 = [MERCURY, (176.0, -36.78), (175.8, -36.0), (175.0, -35.65), (174.6, -35.1), (173.95, -34.8), (173.2, -34.25),
      (172.6, -34.25), (172.35, -34.6), (172.4, -35.3), (171.8, -36.5), (173.35, -39.25), (174.5, -40.85), QCS_MOUTH, QCS]
L8 = [QCS, QCS_MOUTH, (174.6, -41.35), (175.3, -41.75), (176.3, -41.25), (176.95, -40.5), (176.4, -41.3), (175.3, -41.85),
      (174.6, -42.0), (174.0, -42.6), (173.4, -43.75), (171.8, -45.0), (170.95, -46.0), (169.6, -46.85), (168.4, -47.45),
      (167.4, -47.55), (166.5, -46.9), (166.1, -46.0), (166.45, -45.2), (167.3, -44.5), (169.0, -43.35), (170.75, -42.2),
      (171.6, -41.0), (172.45, -40.3), (173.15, -40.35), (173.75, -40.55), (174.15, -40.62), (174.1, -40.8), (173.95, -40.9), ADMIRALTY]
L9 = [ADMIRALTY, (173.95, -40.9), (174.1, -40.8), (174.15, -40.62), (173.15, -40.3), (165.0, -40.0), (156.0, -38.0), (149.7, -38.0), HICKS]
L10 = [HICKS, (149.7, -38.0), (150.3, -37.4), (150.5, -36.3), (151.0, -35.2), (151.3, -34.3), BOTANY_MOUTH, BOTANY, BOTANY_MOUTH,
       (151.45, -33.95), (151.6, -33.4), (152.5, -32.6), (153.2, -31.4), (153.55, -30.0), (153.9, -28.6), (153.75, -27.3),
       (153.6, -25.6), (153.4, -24.3), (152.3, -23.85), SEVENTEEN]
L11 = [SEVENTEEN, (152.0, -23.6), (151.3, -22.4), (150.6, -21.3), (149.6, -20.3), (148.4, -19.4), (147.2, -18.8), (146.5, -17.8),
       (146.1, -16.6), REEF, ENDEAVOUR_R]
L12 = [ENDEAVOUR_R, (145.45, -15.3), (145.6, -14.9), (145.65, -14.4), (145.0, -13.8), (144.1, -12.9), (143.75, -12.0),
       (143.05, -11.0), (142.75, -10.5), (142.45, -10.6), POSSESSION]
L13 = [POSSESSION, (142.15, -10.82), (141.5, -10.8), (138.0, -10.4), (130.0, -10.6), (125.0, -11.2), (122.5, -11.05),
       (121.85, -10.75), (119.8, -10.65), (116.0, -9.5), (111.0, -8.9), (106.5, -7.8), (105.0, -7.0), (104.95, -6.45),
       (105.65, -6.25), (105.8, -5.9), (106.1, -5.75), (106.65, -5.95), BATAVIA]
L14 = [BATAVIA, (106.65, -5.95), (106.1, -5.75), (105.8, -5.9), (105.65, -6.25), (104.95, -6.45), (100.0, -8.5), (80.0, -14.0),
       (55.0, -26.0), (30.0, -36.0), (21.0, -35.7), (18.45, -34.55), (18.1, -34.1), (18.25, -33.85), CAPE_TOWN]
L15 = [CAPE_TOWN, (18.25, -33.85), (8.0, -30.0), (-3.0, -20.0), HELENA]
L16 = [HELENA, (-15.0, 0.0), (-20.0, 20.0), (-21.0, 29.0), (-15.0, 40.0), (-8.0, 48.0), (-4.0, 49.75), (-1.0, 50.3), (0.5, 50.55),
       (1.3, 50.85), (1.6, 51.1), DOWNS]

GB = ("Kingdom of Great Britain", "Q161885")
RS = ("Royal Society", "Q123885")
COOK = ("James Cook", "Q7324")
BANKS = ("Joseph Banks", "Q153408")
SHIP = ("HMS Endeavour", "Q312224")


def build() -> dict:
    st = Story()

    st.step("departure", "Out of Plymouth", "August 1768", """HMS Endeavour, a converted collier, left Plymouth in late August 1768 with a company of 73 sailors and 12 marines under Lieutenant James Cook, whom the Admiralty had chosen in May, aged 39, to lead the voyage. The public aim was to watch the 1769 transit of Venus from Tahiti for the Royal Society and Navy; secret orders added a search for the supposed southern continent. Among the passengers were the botanist Joseph Banks and his team, the astronomer Charles Green, and the artist Sydney Parkinson. The ship called at Madeira, then crossed the Atlantic to Rio de Janeiro, where she took on fresh food and water and was repaired before sailing on 2 December.""",
            date=when(1768, 8, end=(1768, 12)), camera={"center": [-24.0, 14.0], "zoom": 2.3},
            entities=[ent(*GB, role="sponsoring state", show=True), ent(*RS, role="co-sponsor"), ent(*COOK, role="commander"), ent(*SHIP, role="the ship"), ent(*BANKS, role="naturalist")])
    st.state("route", active=True, line=chain(L1, L2))
    st.state("plymouth", active=True)
    st.state("rio", active=True)
    st.put("ship", start=list(PLYMOUTH), at=list(RIO), move="sail", via=L1[1:] + L2[1:-1])
    conj(st)

    st.step("horn", "Tierra del Fuego and Cape Horn", "January 1769", """From Rio Endeavour headed south for Cape Horn, which she reached in stormy weather on 13 January 1769; wind, rain and contrary tides drove her back for two days before she got past on 16 January. A stop in Tierra del Fuego gave Cook the material for his first anthropological essay, on the Haush people. Banks led an overnight botanical excursion ashore, and during it his two black servants, Thomas Richmond and George Dorlton, froze to death.""",
            date=when(1769, 1, end=(1769, 2)), camera={"center": [-62.0, -50.0], "zoom": 3.6},
            entities=[ent(*COOK, role="commander"), ent(*BANKS, role="naturalist")])
    st.state("route", line=chain(L1, L2, L3))
    st.state("horn", active=True)
    st.put("ship", at=list(HORN), move="sail", via=L3[1:-1])
    conj(st)

    st.step("tahiti", "Tahiti and the transit of Venus", "April–July 1769", """After a long crossing of the Pacific Endeavour reached Matavai Bay, Tahiti, in April 1769. Cook had a small fort and observatory built at what is now Point Venus, and the transit of Venus was observed on 3 June. Cook's crew were the first Europeans to see Tahitians surfing. The visit was marked by quarrels over stolen goods, rocks taken from a sacred marae for ballast, and two marines who deserted for local wives. Cook then sailed to Huahine and Raiatea, where he claimed Raiatea-Taha'a, Huahine, Borabora, Tupai and Maupiti for Britain, naming them the Society Islands.""",
            date=when(1769, 4, end=(1769, 8)), camera={"center": [-150.0, -17.0], "zoom": 5.0},
            entities=[ent(*GB, role="claimed the islands", show=True), ent("Society Islands", "Q118920", role="islands named by Cook"), ent("Tahiti", "Q42000", role="transit of Venus station"), ent(*COOK, role="commander")])
    st.state("route", line=chain(L1, L2, L3, L4))
    st.state("tahiti", active=True)
    st.state("raiatea", active=True, state="captured", by="gb")
    st.put("ship", at=list(TAHITI), move="sail", via=L4[1:-1])
    conj(st)

    st.step("southern", "South, then west to New Zealand", "August–October 1769", """Following his secret orders, Cook sailed south from the Society Islands in August to look for Terra Australis. Reaching 40° south in early September without sighting the supposed continent, he turned west toward New Zealand, which Abel Tasman had reached in 1642. Tupaia, a Tahitian priest and mariner, had joined the ship as pilot and interpreter. Endeavour reached New Zealand on 6 October 1769, and the next day Cook and a landing party went ashore at Poverty Bay.""",
            date=when(1769, 8, end=(1769, 10)), camera={"center": [-175.0, -30.0], "zoom": 3.4},
            entities=[ent(*COOK, role="commander"), ent("Tupaia", "Q1729807", role="Tahitian navigator and interpreter")])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("raiatea", active=True)
    st.put("ship", at=list(POVERTY), move="sail", via=L5[1:-1])
    conj(st)

    st.step("poverty", "First contacts at Poverty Bay", "October–November 1769", """On landing near the Turanganui River, Cook with Tupaia's help became the first European to speak with Maori. Yet the first two days ended in violence and several Maori were shot dead. Cook's method was greetings and gifts, but he answered perceived threat with quick force despite his instructions. He went south as far as Cape Kidnappers, where three more Maori were killed in an encounter on 15 October, then sailed north and anchored at Mercury Bay, where on 9 November he watched the transit of Mercury; he claimed the bay for Britain.""",
            date=when(1769, 10, end=(1769, 11)), camera={"center": [176.0, -38.0], "zoom": 5.4},
            entities=[ent(*COOK, role="commander"), ent("Tupaia", "Q1729807", role="interpreter"), ent("Māori", "Q6122670", role="people met on the coast")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6))
    st.state("poverty", active=True)
    st.state("mercury", active=True, state="captured", by="gb")
    st.put("ship", at=list(MERCURY), move="sail", via=L6[1:-1])
    conj(st)

    st.step("north", "Round the North Island", "November 1769 – January 1770", """Leaving Mercury Bay on 15 November, Cook followed the coast north, rounded North Cape in strong gales, then came down the west side, mapping as he went. In January 1770 he anchored in Queen Charlotte Sound at the top of the South Island, claimed it for Britain, and found that Maori there had recently eaten enemies they had killed. The sound later became a favourite base. Cook also established that a strait divided the two main islands.""",
            date=when(1769, 11, end=(1770, 1)), camera={"center": [174.5, -37.5], "zoom": 5.2},
            entities=[ent(*COOK, role="commander"), ent("Māori", "Q6122670", role="local people")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7))
    st.state("qcs", active=True, state="captured", by="gb")
    st.put("ship", at=list(QCS), move="sail", via=L7[1:-1])
    conj(st)

    st.step("south", "Round the South Island", "February–March 1770", """On 5 February Cook left Queen Charlotte Sound through the strait now named after him and turned north to chart the coast from Cape Palliser to Cape Turnagain, completing the circuit of the North Island. He then ran down the east coast of the South Island, rounded South Cape on 10 March and came up the west coast, re-entering Cook Strait and turning into Admiralty Bay on 27 March. He mapped almost the whole coastline, with two major errors: he took Banks Peninsula for an island and Stewart Island for a peninsula. On 31 March he wrote that the voyage had set aside the arguments for a southern continent, at least north of 40° south. Cape Farewell, which he named, was the last land his crew saw as they left New Zealand.""",
            date=when(1770, 2, end=(1770, 3)), camera={"center": [171.0, -43.5], "zoom": 5.0},
            entities=[ent(*COOK, role="commander"), ent("South Island", "Q120755", role="coast charted")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8))
    st.state("admiralty", active=True)
    st.put("ship", at=list(ADMIRALTY), move="sail", via=L8[1:-1])
    conj(st)

    st.step("hicks", "Landfall on Australia's east coast", "April 1770", """Convinced that no southern continent lay in these latitudes, and judging the ship unfit for a winter passage home by Cape Horn, Cook sailed west across the Tasman Sea. On 19 April 1770 Point Hicks was sighted, making his crew the first Europeans known to have met Australia's eastern coast. They then ran north with the land in view, charting and naming features. Several Aboriginal people were seen on shore, but the ship could not close enough for contact.""",
            date=when(1770, 4, end=(1770, 4)), camera={"center": [158.0, -38.0], "zoom": 4.0},
            entities=[ent(*COOK, role="commander"), ent(*GB, role="sponsoring state", show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9))
    st.state("hicks", active=True)
    st.put("ship", at=list(HICKS), move="sail", via=L9[1:-1])
    conj(st)

    st.step("botany", "Botany Bay", "29 April – May 1770", """On 29 April Endeavour made her first landing on the continent, in Botany Bay. Two Gweagal men opposed it and one was wounded by small shot. Cook left gifts and took forty or fifty spears from the huts. The week there yielded water, timber, fodder and a rich haul of plants for Banks and Solander, which gave the bay its name. Cook tried to open relations but judged the local people wanted the visitors gone. The ship then went on north along the coast, putting in at Bustard Bay in May.""",
            date=when(1770, 4, end=(1770, 5)), camera={"center": [152.5, -29.0], "zoom": 4.4},
            entities=[ent("Botany Bay", "Q894682", role="first landing"), ent("Daniel Solander", "Q39789", role="naturalist"), ent(*BANKS, role="naturalist")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10))
    st.state("botany", active=True)
    st.state("seventeen", active=True)
    st.put("ship", at=list(SEVENTEEN), move="sail", via=L10[1:-1])
    conj(st)

    st.step("reef", "Aground on the Great Barrier Reef", "June–August 1770", """Heading north through shallow, dangerous water, Endeavour ran aground on the reef at high tide on 11 June. Excess weight, including six cannon, was thrown overboard, and she was finally hauled off, leaking badly. The crew fothered the hull with a sail dragged beneath it. Cook beached her at the mouth of the Endeavour River for seven weeks of repairs. There Banks documented the kangaroo, and a dispute over green turtles led Cook to order shots that lightly wounded one of the local Guugu Yimithirr people.""",
            date=when(1770, 6, end=(1770, 8)), camera={"center": [147.5, -15.0], "zoom": 5.4},
            entities=[ent(*COOK, role="commander"), ent(*SHIP, role="ship aground")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11))
    st.state("reef", active=True, state="disrupted")
    st.state("endeavour-river", active=True)
    st.put("ship", at=list(ENDEAVOUR_R), move="sail", via=L11[1:-1])
    conj(st)

    st.step("possession", "Cape York and Possession Island", "August 1770", """Repaired, Cook worked on up to the north-eastern tip of the continent at Cape York. From a nearby island he scanned the waters ahead for a way through. There he claimed the whole stretch of Australian coast he had surveyed as British territory and named the place Possession Island. Endeavour then turned west into the shallow, hazardous Torres Strait and headed for the Dutch port of Batavia.""",
            date=when(1770, 8, end=(1770, 8)), camera={"center": [143.5, -11.5], "zoom": 6.0},
            entities=[ent(*GB, role="claimant", show=True), ent(*COOK, role="commander")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12))
    st.state("york", active=True)
    st.state("possession", active=True, state="captured", by="gb")
    st.put("ship", at=list(POSSESSION), move="sail", via=L12[1:-1])
    conj(st)

    st.step("batavia", "Repairs and sickness at Batavia", "October–December 1770", """After three days at the island of Savu, Endeavour reached Batavia in October 1770, where the Dutch dockyard was used to inspect and repair the damage from the reef. The stay brought the worst outbreak of illness of any Cook voyage. Seven crew died at Batavia, and a further 23 died on the way home. Most deaths were from dysentery, with some tuberculosis and possibly typhoid, often made worse by malaria. Among those who died before the ship reached England were the Tahitian Tupaia, the astronomer Charles Green and the artist Sydney Parkinson.""",
            date=when(1770, 10, end=(1770, 12)), camera={"center": [118.0, -9.0], "zoom": 4.4},
            entities=[ent("Batavia", "Q1199713", role="Dutch port"), ent("Tupaia", "Q1729807", role="died on the voyage"), ent("Charles Green", "Q224476", role="astronomer"), ent("Sydney Parkinson", "Q530787", role="artist")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13))
    st.state("savu", active=True)
    st.state("batavia", active=True, state="infected")
    st.put("ship", at=list(BATAVIA), move="sail", via=L13[1:-1])
    conj(st)

    st.step("home", "Home by the Cape and Saint Helena", "December 1770 – July 1771", """Leaving Batavia on 26 December 1770, Endeavour crossed the Indian Ocean, rounded the Cape of Good Hope on 13 March 1771 and put in at Cape Town for four weeks, with the sick taken ashore for treatment. She went on to Saint Helena, arriving on 30 April, and finally anchored in the Downs on 12 July 1771. Cook was made a commander that August, and a book from his and Banks's journals appeared in 1773. He was to lead two further Pacific voyages.""",
            date=when(1770, 12, end=(1771, 7)), camera={"center": [-2.0, 5.0], "zoom": 1.9},
            entities=[ent("Cape Town", "Q5465", role="port of call"), ent("Saint Helena", "Q34497", role="island stop"), ent(*GB, role="home", show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14, L15, L16))
    st.state("capetown", active=True)
    st.state("cape", active=True)
    st.state("helena", active=True)
    st.state("downs", active=True)
    st.put("ship", at=list(DOWNS), move="sail", via=L14[1:] + L15[1:] + L16[1:-1])
    conj(st)

    allL = [L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14, L15, L16]
    features = [
        city("plymouth", PLYMOUTH, "Plymouth", name="Plymouth", qid="Q43382", kind="port"),
        city("rio", RIO, "Rio de Janeiro", name="Rio de Janeiro", kind="port"),
        city("horn", HORN, "Cape Horn", name="Cape Horn", kind="site"),
        city("tahiti", TAHITI, "Matavai Bay, Tahiti", name="Tahiti", qid="Q42000", kind="port"),
        city("raiatea", RAIATEA, "Raiatea", name="Raiatea", qid="Q847008", kind="site"),
        city("poverty", POVERTY, "Poverty Bay", name="Poverty Bay", kind="site"),
        city("mercury", MERCURY, "Mercury Bay", name="Mercury Bay", kind="site"),
        city("qcs", QCS, "Queen Charlotte Sound", name="Queen Charlotte Sound", kind="site"),
        city("admiralty", ADMIRALTY, "Admiralty Bay", name="Admiralty Bay", qid="Q4683753", kind="site"),
        city("hicks", HICKS, "Point Hicks", name="Point Hicks", kind="site"),
        city("botany", BOTANY, "Botany Bay", name="Botany Bay", qid="Q894682", kind="site"),
        city("seventeen", SEVENTEEN, "Bustard Bay", name="Bustard Bay", kind="site"),
        city("reef", REEF, "Aground on the reef", name="Great Barrier Reef", kind="site"),
        city("endeavour-river", ENDEAVOUR_R, "Endeavour River", name="Endeavour River", kind="site"),
        city("york", YORK, "Cape York", name="Cape York", kind="site"),
        city("possession", POSSESSION, "Possession Island", name="Possession Island", kind="site"),
        city("savu", SAVU, "Savu", name="Savu", qid="Q1469472", kind="site"),
        city("batavia", BATAVIA, "Batavia", name="Batavia", qid="Q1199713", kind="port"),
        city("cape", CAPE, "Cape of Good Hope", name="Cape of Good Hope", qid="Q4092", kind="site"),
        city("capetown", CAPE_TOWN, "Cape Town", name="Cape Town", qid="Q5465", kind="port"),
        city("helena", HELENA, "Saint Helena", name="Saint Helena", qid="Q34497", kind="port"),
        city("downs", DOWNS, "The Downs", name="The Downs", kind="port"),
        march("route", "Endeavour's track, 1768–71", sea_chain(*allL), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="first-voyage-of-james-cook", kind="exploration",
        entity={"name": "James Cook", "wikidata": "Q7324"},
        title="The first voyage of James Cook, 1768–1771", date_label="1768–1771", year=1768,
        period={"start": {"year": 1768, "month": 8}, "end": {"year": 1771, "month": 7}},
        camera={"center": [-20.0, -5.0], "zoom": 1.6},
        intro="""In August 1768 HMS Endeavour sailed from Plymouth under Lieutenant James Cook on a joint Navy and Royal Society expedition. The stated goal was to observe the 1769 transit of Venus from Tahiti; secret orders added a hunt for the postulated southern continent and the claiming of lands for Britain. The ship rounded Cape Horn, crossed the Pacific, circumnavigated New Zealand's two main islands, then became the first known European vessel to meet Australia's east coast, nearly wrecking on the Great Barrier Reef. After repairs at Batavia, where the worst outbreak of illness of any Cook voyage began, she came home by the Cape and Saint Helena in July 1771, having sailed round the world.""",
        outcome="Cook mapped almost all of New Zealand's coast and Australia's east coast, and claimed Mercury Bay, Queen Charlotte Sound and the surveyed Australian coast for Britain; he judged no southern continent lay north of 40° south. Seven crew died at Batavia and 23 more on the way home, mostly of dysentery.",
        uncertainty="Every sea leg is a reconstruction through waypoints chosen to fit the named landfalls: the Atlantic and Cape Horn legs, the Pacific crossings, the New Zealand circuit, the Tasman crossing, the reef track, the passage from Torres Strait by Savu to Batavia and the Indian Ocean and Atlantic homeward legs are conjectural. The harbour points come from map data and may sit a few kilometres from the actual anchorage; the reef-grounding position is approximate, and Cook's Point Hicks was probably somewhat south-west of the modern point of that name. Some dates and figures differ between accounts: the departure from Plymouth is given as 25 and as 26 August 1768, the arrival at Tahiti as 13 and as 10 April 1769, the time Endeavour spent aground on the reef as 27 and as 23 hours, and the end of the voyage on 12 July 1771 as anchoring in the Downs, with Cook going ashore at Deal, and as entering the port of Dover. Accounts also differ on New Zealand: one has the claim at Queen Charlotte Sound on 31 January 1770 as Cook's last there, another has him go ashore in March 1770 to proclaim British sovereignty over New Zealand. Cook's log dates the Point Hicks sighting 19 April 1770 by the nautical reckoning of the day; that date is now called 20 April.",
        legend=[{"swatch": "#b91c1c", "label": "Endeavour's route (reconstructed)", "style": "line"}],
        sources=[{"title": "James Cook — Wikipedia", "url": "https://en.wikipedia.org/wiki/James_Cook", "kind": "web"},
                 {"title": "First voyage of James Cook — Wikipedia", "url": "https://en.wikipedia.org/wiki/First_voyage_of_James_Cook", "kind": "web"},
                 {"title": "HMS Endeavour — Wikipedia", "url": "https://en.wikipedia.org/wiki/HMS_Endeavour", "kind": "web"}],
        sides=[{"id": "gb", "name": "Great Britain", "color": "#b91c1c", "polity": {"name": GB[0], "wikidata": GB[1]}}],
        units=[{"id": "ship", "side": "gb", "kind": "ship", "label": "HMS Endeavour"}],
        features=features,
    )
