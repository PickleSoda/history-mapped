"""The first voyage of James Cook, 1768-1771 — map story builder (schema 3, exploration).
Sources: Wikipedia 'James Cook' (First voyage) and 'First voyage of James Cook', read through brief/research.
Anchors: Plymouth, Cape Horn, Matavai Bay, Poverty Bay, Mercury Bay, Queen Charlotte Sound, Cape Farewell, Point Hicks,
Botany Bay, Seventeen Seventy, Endeavour River area, Cape York, Possession Island, Batavia, Cape of Good Hope, Saint Helena
from OSM/Wikidata points; reconstructed: every sea leg between named landfalls (open-ocean waypoints are conjectural)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain

PLYMOUTH = (-4.142, 50.371)
MADEIRA = (-16.98, 32.75)
RIO = (-43.209, -22.911)
HORN = (-67.289, -55.979)
TAHITI = (-149.497, -17.500)      # Matavai Bay
RAIATEA = (-151.448, -16.819)
POVERTY = (177.99, -38.71)
KIDNAP = (177.096, -39.643)
EASTCAPE = (178.55, -37.69)
MERCURY = (175.702, -36.833)
REINGA = (172.677, -34.427)
EGMONT = (173.75, -39.30)
QCS = (174.27, -41.14)
FAREWELL = (172.698, -40.50)
HICKS = (149.276, -37.80)
BOTANY = (151.18, -33.98)
SEVENTEEN = (151.885, -24.164)
REEF = (145.55, -15.9)
ENDEAVOUR_R = (145.25, -15.46)
YORK = (142.53, -10.687)
POSSESSION = (142.398, -10.729)
BATAVIA = (106.827, -6.175)
CAPE = (18.472, -34.358)
HELENA = (-5.713, -15.969)
DOWNS = (1.4, 51.2)

L1 = [PLYMOUTH, (-9.5, 47.0), (-15.0, 38.0), MADEIRA]
L2 = [MADEIRA, (-22.0, 15.0), (-33.0, -5.0), RIO]
L3 = [RIO, (-55.0, -40.0), (-65.0, -54.0), HORN]
L4 = [HORN, (-80.0, -58.0), (-105.0, -45.0), (-130.0, -30.0), TAHITI]
L5 = [TAHITI, RAIATEA, (-153.0, -30.0), (-160.0, -40.0), (-179.0, -40.0), (178.5, -39.3), POVERTY]
L6 = [POVERTY, KIDNAP, EASTCAPE, MERCURY, (174.5, -35.3), REINGA]
L7 = [REINGA, (171.8, -36.5), EGMONT, QCS]
L8 = [QCS, FAREWELL, (170.5, -43.0), (166.5, -46.0), (169.0, -47.2), (172.5, -44.5), (174.3, -41.5)]
L9 = [(174.3, -41.5), FAREWELL, (165.0, -40.0), (156.0, -38.0), HICKS]
L10 = [HICKS, (150.5, -35.5), BOTANY, (153.5, -28.0), SEVENTEEN, (151.0, -21.0), REEF]
L11 = [REEF, ENDEAVOUR_R, (145.0, -13.5), YORK, POSSESSION]
L12 = [POSSESSION, (140.0, -10.5), (130.0, -10.5), (118.0, -9.0), BATAVIA]
L13 = [BATAVIA, (100.0, -7.5), (80.0, -14.0), (55.0, -26.0), (30.0, -36.0), CAPE, (8.0, -30.0), (-3.0, -20.0), HELENA]
L14 = [HELENA, (-15.0, 0.0), (-20.0, 20.0), (-15.0, 40.0), (-8.0, 48.0), DOWNS]

GB = ("Kingdom of Great Britain", "Q161885")
RS = ("Royal Society", "Q123885")
COOK = ("James Cook", "Q7324")
BANKS = ("Joseph Banks", "Q153408")
SHIP = ("HMS Endeavour", "Q312224")


def build() -> dict:
    st = Story()

    st.step("departure", "Out of Plymouth", "August 1768", """HMS Endeavour, a converted collier, left England on 25 August 1768 with a company of 73 sailors and 12 marines under the 39-year-old lieutenant James Cook. The public aim was to watch the 1769 transit of Venus from Tahiti for the Royal Society and Navy; secret orders added a search for the supposed southern continent. Among the passengers were the botanist Joseph Banks and his team, the astronomer Charles Green, and the artist Sydney Parkinson. The ship ran south by Madeira, Brazil's coast and the Atlantic.""",
            date=when(1768, 8, end=(1768, 12)), camera={"center": [-24.0, 14.0], "zoom": 2.3},
            entities=[ent(*GB, role="sponsoring state", show=True), ent(*RS, role="co-sponsor"), ent(*COOK, role="commander"), ent(*SHIP, role="the ship"), ent(*BANKS, role="naturalist")])
    st.state("route", active=True, line=chain(L1, L2))
    st.state("plymouth", active=True)
    st.state("rio", active=True)
    st.put("ship", start=list(PLYMOUTH), at=list(RIO), move="sail", via=L1[1:] + L2[1:-1])
    conj(st)

    st.step("horn", "Tierra del Fuego and Cape Horn", "January 1769", """From the South American coast Endeavour pushed into the far south to round Cape Horn into the Pacific. A stop in Tierra del Fuego gave Cook the material for his first anthropological essay, on the Haush people. Banks led an overnight botanical excursion ashore, and during it his two black servants, Thomas Richmond and George Dorlton, froze to death. The Horn passage was the voyage's first great test of the ship and her people.""",
            date=when(1769, 1, end=(1769, 2)), camera={"center": [-62.0, -50.0], "zoom": 3.6},
            entities=[ent(*COOK, role="commander"), ent(*BANKS, role="naturalist")])
    st.state("route", line=chain(L1, L2, L3))
    st.state("horn", active=True)
    st.put("ship", at=list(HORN), move="sail", via=L3[1:-1])
    conj(st)

    st.step("tahiti", "Tahiti and the transit of Venus", "April–July 1769", """After a long crossing of the Pacific Endeavour reached Tahiti on 13 April 1769, and the transit of Venus was observed from Matavai Bay. Cook's crew were the first Europeans to see Tahitians surfing. The visit was marked by quarrels over stolen goods, rocks taken from a sacred marae for ballast, and two marines who deserted for local wives. Cook then sailed to Huahine and Raiatea and named the group the Society Islands, claiming it for Britain.""",
            date=when(1769, 4, end=(1769, 8)), camera={"center": [-150.0, -17.0], "zoom": 5.0},
            entities=[ent(*GB, role="claimed the islands", show=True), ent("Society Islands", "Q118920", role="islands named by Cook"), ent("Tahiti", "Q42000", role="transit of Venus station"), ent(*COOK, role="commander")])
    st.state("route", line=chain(L1, L2, L3, L4))
    st.state("tahiti", active=True, state="held")
    st.put("ship", at=list(TAHITI), move="sail", via=L4[1:-1])
    conj(st)

    st.step("southern", "South, then west to New Zealand", "August–October 1769", """Following his secret orders Cook turned south to look for Terra Australis, then west toward the land charted by Tasman in the previous century. Tupaia, a Tahitian priest, had joined the ship as guide and interpreter. On 8 October 1769 the coast of New Zealand's North Island was sighted. The long leg ended at Poverty Bay.""",
            date=when(1769, 8, end=(1769, 10)), camera={"center": [-175.0, -30.0], "zoom": 3.4},
            entities=[ent(*COOK, role="commander"), ent("Tupaia", "Q1729807", role="Tahitian navigator and interpreter")])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("raiatea", active=True)
    st.put("ship", at=list(POVERTY), move="sail", via=L5[1:-1])
    conj(st)

    st.step("poverty", "First contacts at Poverty Bay", "October–November 1769", """On landing near the Turanganui River, Cook with Tupaia's help became the first European to speak with Maori. Yet the first two days ended in violence and several Maori were shot dead. Cook's method was greetings and gifts, but he answered perceived threat with quick force despite his instructions. He moved on south to Cape Kidnappers, turned back, and anchored at Mercury Bay on 9 November, where he watched the transit of Mercury and claimed the bay for Britain.""",
            date=when(1769, 10, end=(1769, 11)), camera={"center": [176.0, -38.0], "zoom": 5.4},
            entities=[ent(*COOK, role="commander"), ent("Tupaia", "Q1729807", role="interpreter"), ent("Māori", "Q6122670", role="people met on the coast")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6[:4]))
    st.state("poverty", active=True)
    st.state("mercury", active=True, state="captured", by="gb")
    st.put("ship", at=list(MERCURY), move="sail", via=[KIDNAP, EASTCAPE])
    conj(st)

    st.step("north", "Round the North Island", "December 1769 – January 1770", """From Mercury Bay Cook followed the coast north to its tip, then came down the west side, mapping as he went. In January 1770 he anchored in Queen Charlotte Sound at the top of the South Island, claimed it for Britain, and found that Maori there had recently eaten enemies they had killed. The sound later became a favourite base. Cook also established that a strait divided the two main islands.""",
            date=when(1769, 12, end=(1770, 1)), camera={"center": [174.5, -37.5], "zoom": 5.2},
            entities=[ent(*COOK, role="commander"), ent("Māori", "Q6122670", role="local people")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7))
    st.state("qcs", active=True, state="captured", by="gb")
    st.put("ship", at=list(QCS), move="sail", via=L6[4:] + L7[1:-1])
    conj(st)

    st.step("south", "Round the South Island", "February–March 1770", """From Queen Charlotte Sound Cook passed through the strait, now named after him, and then ran down the east coast of the South Island, round its southern end and up the west coast, so completing the circumnavigation of New Zealand's two main islands. He mapped almost the whole coastline. His charts proved so accurate that they remained in use for generations. He left New Zealand from Cape Farewell convinced that no great southern continent lay in these latitudes.""",
            date=when(1770, 2, end=(1770, 3)), camera={"center": [171.0, -43.5], "zoom": 5.0},
            entities=[ent(*COOK, role="commander"), ent("New Zealand", "Q664", role="coast charted")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8))
    st.put("ship", at=list(QCS), move="sail", via=L8[1:-1])
    conj(st)

    st.step("hicks", "Landfall on Australia's east coast", "April 1770", """With no southern continent to find, Cook sailed west across the Tasman Sea rather than back toward Cape Horn. On 19 April 1770 Point Hicks was sighted, making his crew the first Europeans known to have met Australia's eastern coast. They then ran north with the land in view, charting and naming features. Several Aboriginal people were seen on shore, but the ship could not close enough for contact.""",
            date=when(1770, 4, end=(1770, 4)), camera={"center": [158.0, -38.0], "zoom": 4.0},
            entities=[ent(*COOK, role="commander"), ent(*GB, role="claimant", show=True)])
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
    st.put("ship", at=list(SEVENTEEN), move="sail", via=L10[1:4])
    conj(st)

    st.step("reef", "Aground on the Great Barrier Reef", "June–August 1770", """Heading north through shallow, dangerous water, Endeavour ran aground on the reef at high tide on 11 June. Excess weight, including six cannon, was thrown overboard, and after 27 hours she was hauled off, leaking badly. The crew fothered the hull with a sail dragged beneath it. Cook beached her at the mouth of the Endeavour River for seven weeks of repairs. There Banks documented the kangaroo, and a dispute over green turtles led Cook to order shots that lightly wounded one Guugu Yimithirr man.""",
            date=when(1770, 6, end=(1770, 8)), camera={"center": [147.5, -15.0], "zoom": 5.4},
            entities=[ent(*COOK, role="commander"), ent(*SHIP, role="ship aground")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11[:2]))
    st.state("reef", active=True, state="disrupted")
    st.state("endeavour-river", active=True)
    st.put("ship", at=list(ENDEAVOUR_R), move="sail", via=[REEF])
    conj(st)

    st.step("possession", "Cape York and Possession Island", "August 1770", """Repaired, Cook worked on up to the north-eastern tip of the continent at Cape York. From a nearby island he scanned the waters ahead for a way through. There he claimed the whole stretch of Australian coast he had surveyed as British territory and named the place Possession Island. Endeavour then turned west into the shallow, hazardous Torres Strait and headed for the Dutch port of Batavia.""",
            date=when(1770, 8, end=(1770, 8)), camera={"center": [143.5, -11.5], "zoom": 6.0},
            entities=[ent(*GB, role="claimant", show=True), ent(*COOK, role="commander")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11))
    st.state("york", active=True)
    st.state("possession", active=True, state="captured", by="gb")
    st.put("ship", at=list(POSSESSION), move="sail", via=[(145.0, -13.5), YORK])
    conj(st)

    st.step("batavia", "Repairs and sickness at Batavia", "October–December 1770", """At Batavia, in October 1770, the Dutch dockyard was used to inspect and repair the damage from the reef. The stay brought the worst outbreak of illness of any Cook voyage. Seven crew died at Batavia, and a further 23 died on the way home. Most deaths were from dysentery, with some tuberculosis and possibly typhoid, often made worse by malaria. Among the dead, in the months to come, were the astronomer Charles Green and the artist Sydney Parkinson.""",
            date=when(1770, 10, end=(1770, 12)), camera={"center": [118.0, -9.0], "zoom": 4.4},
            entities=[ent("Batavia", "Q1199713", role="Dutch port"), ent("Charles Green", "Q224476", role="astronomer"), ent("Sydney Parkinson", "Q530787", role="artist")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12))
    st.state("batavia", active=True, state="infected")
    st.put("ship", at=list(BATAVIA), move="sail", via=L12[1:-1])
    conj(st)

    st.step("home", "Home by the Cape and Saint Helena", "January–July 1771", """Leaving Batavia in late December 1770, Endeavour crossed the Indian Ocean to the Cape of Good Hope, then went on to Saint Helena, where she arrived on 30 April 1771. She finally anchored in the Downs on 12 July 1771. Cook was made a commander that August, and a book from his and Banks's journals appeared in 1773. He was to lead two further Pacific voyages.""",
            date=when(1771, 1, end=(1771, 7)), camera={"center": [-2.0, 5.0], "zoom": 1.9},
            entities=[ent("Cape Town", "Q5465", role="Cape of Good Hope"), ent("Saint Helena", "Q192184", role="island stop"), ent(*GB, role="home", show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14))
    st.state("cape", active=True)
    st.state("helena", active=True)
    st.state("downs", active=True)
    st.put("ship", at=list(DOWNS), move="sail", via=L13[1:] + L14[1:-1])
    conj(st)

    allL = [L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14]
    features = [
        city("plymouth", PLYMOUTH, "Plymouth", name="Plymouth", qid="Q43382", kind="port"),
        city("rio", RIO, "Rio de Janeiro", name="Rio de Janeiro", kind="port"),
        city("horn", HORN, "Cape Horn", name="Cape Horn", kind="site"),
        city("tahiti", TAHITI, "Matavai Bay, Tahiti", name="Tahiti", qid="Q42000", kind="port"),
        city("raiatea", RAIATEA, "Raiatea", name="Raiatea", kind="site"),
        city("poverty", POVERTY, "Poverty Bay", name="Poverty Bay", kind="site"),
        city("mercury", MERCURY, "Mercury Bay", name="Mercury Bay", kind="site"),
        city("qcs", QCS, "Queen Charlotte Sound", name="Queen Charlotte Sound", kind="site"),
        city("hicks", HICKS, "Point Hicks", name="Point Hicks", kind="site"),
        city("botany", BOTANY, "Botany Bay", name="Botany Bay", qid="Q894682", kind="site"),
        city("seventeen", SEVENTEEN, "Bustard Bay", name="Bustard Bay", kind="site"),
        city("reef", REEF, "Aground on the reef", name="Great Barrier Reef", kind="site"),
        city("endeavour-river", ENDEAVOUR_R, "Endeavour River", name="Endeavour River", kind="site"),
        city("york", YORK, "Cape York", name="Cape York", kind="site"),
        city("possession", POSSESSION, "Possession Island", name="Possession Island", kind="site"),
        city("batavia", BATAVIA, "Batavia", name="Batavia", qid="Q1199713", kind="port"),
        city("cape", CAPE, "Cape of Good Hope", name="Cape of Good Hope", kind="site"),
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
        intro="""In August 1768 HMS Endeavour sailed from Plymouth under Lieutenant James Cook on a joint Navy and Royal Society expedition. The stated goal was to observe the 1769 transit of Venus from Tahiti; secret orders added a hunt for the postulated southern continent and the claiming of lands for Britain. The ship rounded Cape Horn, crossed the Pacific, circumnavigated New Zealand's two main islands, then became the first known European vessel to meet Australia's east coast, nearly wrecking on the Great Barrier Reef. After repairs at Batavia, where dysentery and malaria killed many, she came home by the Cape and Saint Helena in July 1771, having sailed round the world.""",
        outcome="Cook mapped New Zealand and Australia's east coast, claimed both for Britain and proved no habitable southern continent lay in the explored latitudes; about thirty crew died of disease on the Batavia leg and homeward run.",
        uncertainty="Every sea leg is a reconstruction through waypoints chosen to fit the named landfalls: the Atlantic and Cape Horn legs, the Pacific crossings, the New Zealand circuit, the Tasman crossing, the reef track and the Indian and Atlantic homeward legs are conjectural. The harbour points come from map data and may sit a few kilometres from the actual anchorage. Cooktown-area and reef-grounding positions are approximate. Month-level dates for the Cape Horn passage and Cook Strait are given loosely.",
        legend=[{"swatch": "#b91c1c", "label": "Endeavour's route (reconstructed)", "style": "line"}],
        sources=[{"title": "James Cook — Wikipedia", "url": "https://en.wikipedia.org/wiki/James_Cook", "kind": "web"},
                 {"title": "First voyage of James Cook — Wikipedia", "url": "https://en.wikipedia.org/wiki/First_voyage_of_James_Cook", "kind": "web"}],
        sides=[{"id": "gb", "name": "Great Britain", "color": "#b91c1c", "polity": {"name": GB[0], "wikidata": GB[1]}}],
        units=[{"id": "ship", "side": "gb", "kind": "ship", "label": "HMS Endeavour"}],
        features=features,
    )
