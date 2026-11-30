"""Hong Kong flu, 1968-1972 -- map story builder (schema 3, epidemic).
Sources: the Wikipedia article "Hong Kong flu" (sections on the outbreak, the international spread, India, Japan,
Australia, the United Kingdom, the United States, Africa, mortality and the post-pandemic years), via brief/research.
Anchors: city points are common modern coordinates; British Hong Kong and Melbourne from their P625 (brief).
Reconstructed: every region hull and both sea lanes (conjectural); the Pacific crossing is not drawn."""
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import city, conj, hull, march, region, sea_chain

HK = (114.160, 22.280)
GZ = (113.26, 23.13)
CHENGDU = (104.07, 30.67)
XIAN = (108.94, 34.34)
LANZHOU = (103.83, 36.06)
TAIYUAN = (112.55, 37.87)
SINGAPORE = (103.82, 1.35)
KL = (101.69, 3.14)
MANILA = (120.98, 14.60)
SAIGON = (106.695, 10.777)
BANGKOK = (100.50, 13.75)
MADRAS = (80.27, 13.08)
COONOOR = (76.80, 11.35)
BOMBAY = (72.88, 19.08)
DARWIN = (130.84, -12.46)
MELBOURNE = (144.963, -37.814)
SYDNEY = (151.21, -33.87)
BRISBANE = (153.03, -27.47)
TOKYO = (139.69, 35.69)
OSAKA = (135.50, 34.69)
LONDON = (-0.13, 51.51)
BIRMINGHAM = (-1.90, 52.48)
LEWIS = (-6.6, 58.2)
PARIS = (2.35, 48.86)
MOSCOW = (37.62, 55.75)
ATLANTA = (-84.39, 33.75)
SAN_DIEGO = (-117.16, 32.72)
NEW_YORK = (-74.0, 40.71)
CHICAGO = (-87.63, 41.88)
BANJUL = (-16.58, 13.45)
DAKAR = (-17.45, 14.69)
CAIRO = (31.24, 30.04)
KHARTOUM = (32.53, 15.50)
KAMPALA = (32.58, 0.35)
NAIROBI = (36.82, -1.29)
DAR = (39.28, -6.79)
JOHANNESBURG = (28.04, -26.20)
DURBAN = (31.02, -29.86)
CAPE_TOWN = (18.42, -33.92)

# Hong Kong to Singapore round the Johor tip; Singapore up the Malacca Strait, north of Aceh and south of the Nicobars.
SEA1 = [HK, (112.0, 17.0), (108.0, 8.0), (104.4, 1.25), SINGAPORE]
SEA2 = [SINGAPORE, (103.6, 1.15), (101.0, 2.6), (98.8, 4.6), (96.5, 6.0), (94.8, 6.2), (86.0, 8.5), MADRAS]

# The provinces the article names (Guangdong, Sichuan, Gansu, Shaanxi, Shanxi); Singapore and Malaya;
# Africa as separate patches round the countries the article reports, not one hull across the Gulf of Guinea.
CHINA_AREA = hull(GZ, CHENGDU, LANZHOU, XIAN, TAIYUAN, km=120)
SEA_AREA = hull(SINGAPORE, KL, km=150)
AFRICA_AREA = merge_rings(hull(BANJUL, DAKAR, km=150), hull(CAIRO, KHARTOUM, KAMPALA, NAIROBI, DAR, km=200),
                          hull(JOHANNESBURG, DURBAN, CAPE_TOWN, km=120))

HKP = ("British Hong Kong", "Q1054923")
PRC = ("People's Republic of China", "Q148")


def build() -> dict:
    st = Story()

    st.step("hong-kong", "A cough in the colony", "July 1968",
            """The first recorded cases appeared in British Hong Kong on 13 July 1968. Two days earlier a Hong Kong paper had reported respiratory illness in Guangdong, and later accounts pointed to epidemics in Sichuan, Gansu, Shaanxi and Shanxi that spring. With little laboratory evidence from those outbreaks and strained relations between Chinese and foreign health authorities, nobody could confirm that the Hong Kong virus was behind them. In the colony the outbreak peaked within two weeks, lasted about six, and reached some 500,000 people, roughly 15 percent of the population, with mild symptoms and few deaths.""",
            date=when(1968, 7, end=(1968, 8)), camera={"center": [112.0, 25.0], "zoom": 4.6},
            entities=[ent(*HKP, role="first recorded outbreak", show=True), ent(*PRC, role="suspected earlier outbreaks", show=True)])
    st.state("china", active=True, state="infected", area=CHINA_AREA)
    st.state("hk-area", active=True, state="peak", area=hull(HK, offset(HK, east=15_000, north=15_000), km=25))
    st.state("hongkong", active=True, state="infected")
    st.put("carriers", start=list(HK), at=list(HK))

    st.step("se-asia", "Singapore, the Philippines, Malaysia", "August 1968",
            """By 13 August virologists saw that the Hong Kong strains differed markedly from earlier influenza, and on 16 August the World Health Organization warned of worldwide spread. An influenza-like outbreak in Singapore in the second week of August was the first sign beyond the colony. Around then the Philippines and Malaysia also reported outbreaks, and before the month was out an epidemic was under way in the Republic of Vietnam. Before the end of July the South China Morning Post had already said the colony had served, unwillingly, as "an entrepot for a sneeze".""",
            date=when(1968, 8), camera={"center": [112.0, 12.0], "zoom": 4.0},
            entities=[ent("Singapore", "Q334", role="first spread outside Hong Kong", show=True), ent("Republic of the Philippines", "Q928", role="outbreak"),
                      ent("Federation of Malaysia", "Q833", role="outbreak")])
    st.state("route-asia", active=True, line=sea_chain(SEA1))
    st.state("sea-area", active=True, state="infected", area=SEA_AREA)
    st.state("singapore", active=True, state="infected")
    st.state("manila", active=True, state="infected")
    st.state("hk-area", state="recovered")
    st.put("carriers", at=list(SINGAPORE), move="spread", via=SEA1[1:-1])
    conj(st)

    st.step("vietnam", "Epidemic in South Vietnam", "Late August 1968",
            """Before the end of August an epidemic was running in the Republic of Vietnam. Troops returning from the war there would carry the virus into the United States the next month. Thailand followed in September, along with India, northern Australia and Europe. So far the pandemic resembled that of 1957, which had spread unchecked through spring and summer and was worldwide by October. Within a few months the two diverged: after September there was little sign of spread into new areas, despite repeated importations.""",
            date=when(1968, 8, end=(1968, 9)), camera={"center": [108.0, 12.0], "zoom": 4.6},
            entities=[ent("Republic of Vietnam", "Q180573", role="epidemic", show=True), ent("Thailand", "Q869", role="outbreak"),
                      ent("1957 Asian influenza pandemic", "Q1434550", role="comparison")])
    st.state("saigon", active=True, state="infected")
    st.state("indochina-area", active=True, state="infected", area=hull(SAIGON, BANGKOK, offset(SAIGON, north=500_000), km=130))
    st.hide("carriers")
    st.put("troops", start=list(SAIGON), at=list(SAIGON))

    st.step("india", "The Rajula docks at Madras", "September 1968",
            """On 8 September the ship S.S. Rajula reached Madras from Singapore with 16 suspected cases on board, some confirmed as the pandemic virus. Hospitals reported eight typical cases the next day and 7,661 by 17 September, falling to 68 by 31 October. It then crossed Madras State, while Bombay had a moderate epidemic from the second week of September. Strains found at Coonoor and Ooty in late August suggest the virus may already have been present.""",
            date=when(1968, 9), camera={"center": [82.0, 14.0], "zoom": 4.4},
            entities=[ent("India", "Q668", role="epidemic in Madras State and Bombay", show=True)])
    st.state("route-india", active=True, line=sea_chain(SEA2))
    st.state("india-area", active=True, state="peak", area=hull(MADRAS, COONOOR, BOMBAY, km=150))
    st.state("madras", active=True, state="infected")
    st.hide("troops")
    st.state("bombay", active=True, state="infected")
    st.put("ship", start=list(SINGAPORE), at=list(MADRAS), move="sail", via=SEA2[1:-1])
    conj(st)

    st.step("australia", "The Northern Territory", "September 1968",
            """The pandemic reached Australia in September 1968, causing a severe epidemic among the general population of the Northern Territory. No outbreaks were reported elsewhere in the country until the next year. The Northern Territory was hit again in 1969, more widely and severely than the first time, and for a third year in 1970, when the disease was milder than in 1968 and 1969. The southern cities would see their epidemics only in the winters of 1969 and 1970.""",
            date=when(1968, 9), camera={"center": [132.0, -14.0], "zoom": 4.2},
            entities=[ent("Australia", "Q408", role="northern epidemic", show=True)])
    st.state("darwin", active=True, state="infected")
    st.hide("ship")
    st.state("nt-area", active=True, state="peak", area=hull(DARWIN, offset(DARWIN, north=-500_000), offset(DARWIN, east=300_000, north=-200_000), km=120))
    st.state("sea-area", state="recovered")

    st.step("us-arrival", "Home from Vietnam", "September 1968",
            """The first US case was reported in Atlanta on 2 September: a Marine Corps major who fell ill four days after returning from Vietnam, followed two days later by his wife. The first outbreak struck a Marine Corps school in San Diego that same week, and more followed among service people linked to Southeast Asia. Isolated returnees seeded the country through September. The sea or air route by which they carried it across the Pacific is not recorded.""",
            date=when(1968, 9), camera={"center": [-98.0, 36.0], "zoom": 3.6},
            entities=[ent("United States", "Q30", role="seeded by returning troops", show=True)])
    st.hide("troops")
    st.put("troops-us", start=list(ATLANTA), at=list(ATLANTA))
    st.state("san-diego", active=True, state="infected")
    st.state("atlanta", active=True, state="infected")

    st.step("japan", "Schools in Japan", "October 1968 to March 1969",
            """The virus entered Japan repeatedly in August and September but sparked no larger outbreak. The first true epidemic began in early October, confined almost entirely to schools. Only in January 1969 did it take on the features of a general epidemic, spreading from the large cities into smaller towns and villages. By 13 March it had mostly subsided in the big cities. A seasonal influenza B epidemic ran at the same time, so the two are hard to separate.""",
            date=when(1968, 10, end=(1969, 3)), camera={"center": [136.0, 35.5], "zoom": 5.0},
            entities=[ent("Japan", "Q17", role="school epidemic, then general", show=True)])
    st.state("japan-area", active=True, state="infected", area=hull(TOKYO, OSAKA, km=100))
    st.state("tokyo", active=True, state="infected")
    st.hide("troops-us")

    st.step("us-wide", "All fifty states", "December 1968",
            """Civilian outbreaks began in late September and October, activity rose markedly in November, and 21 states were affected by Thanksgiving. By December the epidemic was widespread and involved all 50 states before year's end, with colleges and hospitals hit hard, in places attacking more than 40 percent of their populations. In North America, unlike Europe and Japan, the first season, 1968 to 1969, was worse than the second. An estimated 28,100 to 56,300 Americans died that winter, mostly aged 65 and over. In mid-December the first cases appeared in the USSR.""",
            date=when(1968, 12), camera={"center": [-96.0, 38.0], "zoom": 3.4},
            entities=[ent("United States", "Q30", role="epidemic in all 50 states", show=True), ent("Soviet Union", "Q15180", role="first cases mid-December")])
    st.state("us-area", active=True, state="peak", area=hull(SAN_DIEGO, ATLANTA, CHICAGO, NEW_YORK, km=250))
    st.state("new-york", active=True, state="infected")
    st.state("chicago", active=True, state="infected")
    st.state("india-area", state="recovered")

    st.step("europe-1", "A mild first winter in Britain", "Winter 1968-69",
            """The virus was isolated in London in early August 1968 from a toddler with no known contact with travellers from the Far East, yet for months there was only scattered spread. Community outbreaks came at the year's end and in January and February 1969. New sickness claims rose sharply in the first week of 1969 but reached only just over 300,000 in a week, against a weekly peak of 485,000 in the 1967 to 1968 H2N2 epidemic, and the wave strained neither doctors nor hospitals. Europe's first season was generally mild.""",
            date=when(1968, 12, end=(1969, 4)), camera={"center": [8.0, 50.0], "zoom": 4.2},
            entities=[ent("United Kingdom", "Q145", role="mild first wave", show=True)])
    st.state("uk-area", active=True, state="infected", area=hull(LONDON, BIRMINGHAM, offset(LONDON, east=-250_000, north=50_000), km=100))
    st.state("london", active=True, state="infected")
    st.state("europe-area", active=True, state="infected", area=hull(PARIS, LONDON, MOSCOW, km=300))

    st.step("southern", "Africa and the southern winter", "March-August 1969",
            """Africa's timing varied. Egypt may have peaked in December 1968, the Gambia between November 1968 and March 1969, and South Africa's epidemic began about mid-March 1969 and peaked in May and June. In East Africa, Kenya, Tanzania and Uganda rose from April to August, Sudan from February to June. In Australia, mild outbreaks began in mid-May 1969; Melbourne's suburbs flared in mid-June, peaked about 20 July and eased by mid-August, while Sydney's ran from early July. Data for Africa came from mixed methods and are not strictly comparable.""",
            date=when(1969, 3, end=(1969, 8)), camera={"center": [68.0, -10.0], "zoom": 1.95},
            entities=[ent("Australia", "Q408", role="1969 southern epidemic", show=True), ent("Melbourne", "Q3141", role="peak about 20 July")])
    st.state("africa-area", active=True, state="infected", area=AFRICA_AREA)
    st.state("aus-area", active=True, state="peak", area=hull(MELBOURNE, SYDNEY, BRISBANE, km=150))
    st.state("melbourne", active=True, state="infected")
    st.state("uk-area", state="recovered")
    st.state("us-area", state="recovered")

    st.step("second-wave", "The second winter", "Autumn 1969 to early 1970",
            """The virus reappeared on the Isle of Lewis in October 1969 and in southern England in November, then sickness claims rose sharply in early December. Birmingham limited hospital admissions to emergencies, and London's hospitals went on yellow alert on 16 December. Japan's second wave began in late November around Tokyo and was more severe than the first. In Britain, France, Japan and Australia the second season was two to five times more severe than the first, and about two thirds of Japan's pandemic mortality fell in 1969 to 1970.""",
            date=when(1969, 10, end=(1970, 2)), camera={"center": [66.0, 40.0], "zoom": 2.05},
            entities=[ent("United Kingdom", "Q145", role="severe second wave", show=True), ent("Japan", "Q17", role="second wave more severe", show=True)])
    st.state("uk-area", state="peak")
    st.state("europe-area", state="peak")
    st.state("japan-area", state="peak")
    st.state("birmingham", active=True, state="infected")
    st.state("lewis", active=True, state="infected")
    st.state("aus-area", state="recovered")

    st.step("1970", "Australia again, 1970", "June-August 1970",
            """Australia's 1970 wave was reportedly more widespread than 1969's. Queensland had a widespread epidemic between 1 June and early July, New South Wales, especially Sydney, from 10 June to mid-August, and Victoria a moderate one in mid-June to August. Excess mortality was higher than in the 1969 wave. For the whole pandemic, the World Health Organization and Encyclopaedia Britannica estimate one to four million deaths worldwide, the US Centers for Disease Control and Prevention one million. Its death rate was lower than in most other pandemics of the century.""",
            date=when(1970, 6, end=(1970, 8)), camera={"center": [140.0, -28.0], "zoom": 3.6},
            entities=[ent("Australia", "Q408", role="stronger 1970 wave", show=True)])
    st.state("aus-area", state="peak")
    st.state("europe-area", state="recovered")
    st.state("uk-area", state="recovered")
    st.state("japan-area", state="recovered")

    st.step("legacy", "Drift and a new variant", "1971-1972",
            """The pandemic virus displaced H2N2 and, after low activity in the 1970 to 1971 seasons, kept circulating. In July 1971 Coonoor, India, had a fairly extensive outbreak; samples were collected, but their significance went unrecognised at the time. In early 1972 one of over 700 English isolates showed considerable drift, later named A/England/42/72, and matched the Indian virus. In May 1972 it struck Malaysia, Singapore and Australia, then the northern hemisphere. H3N2 remains in circulation as a seasonal flu.""",
            date=when(1971, 7, end=(1972, 6)), camera={"center": [72.0, 6.0], "zoom": 1.85},
            entities=[ent("India", "Q668", role="Coonoor outbreak 1971", show=True), ent("United Kingdom", "Q145", role="A/England/42/72", show=True)])
    st.state("coonoor", active=True, state="peak")
    st.state("london", state="peak")
    st.state("singapore", state="peak")
    st.state("aus-area", state="peak")
    for fid in ("china", "indochina-area", "africa-area", "nt-area"):
        st.state(fid, state="recovered")

    features = [
        city("hongkong", HK, "Hong Kong", name="British Hong Kong", qid="Q1054923", kind="outbreak"),
        city("singapore", SINGAPORE, "Singapore", name="Singapore", qid="Q334", kind="port"),
        city("manila", MANILA, "Manila", name="Manila", kind="port"),
        city("saigon", SAIGON, "Saigon", name="Saigon", kind="port"),
        city("madras", MADRAS, "Madras", name="Chennai", kind="port"),
        city("bombay", BOMBAY, "Bombay", name="Mumbai", kind="port"),
        city("coonoor", COONOOR, "Coonoor", name="Coonoor", kind="outbreak"),
        city("darwin", DARWIN, "Darwin", name="Darwin", kind="port"),
        city("melbourne", MELBOURNE, "Melbourne", name="Melbourne", qid="Q3141", kind="city"),
        city("tokyo", TOKYO, "Tokyo", name="Tokyo", kind="city"),
        city("london", LONDON, "London", name="London", kind="city"),
        city("birmingham", BIRMINGHAM, "Birmingham", name="Birmingham", kind="city"),
        city("lewis", LEWIS, "Isle of Lewis", name="Isle of Lewis", kind="outbreak"),
        city("atlanta", ATLANTA, "Atlanta", name="Atlanta", kind="outbreak"),
        city("san-diego", SAN_DIEGO, "San Diego", name="San Diego", kind="outbreak"),
        city("new-york", NEW_YORK, "New York", name="New York City", kind="city"),
        city("chicago", CHICAGO, "Chicago", name="Chicago", kind="city"),
        march("route-asia", "Hong Kong to Singapore (path and means not recorded)", sea_chain(SEA1), route_kind="voyage"),
        march("route-india", "S.S. Rajula, Singapore to Madras (lane reconstructed)", sea_chain(SEA2), route_kind="voyage"),
        region("china", "spread", "Suspected earlier outbreaks in China", CHINA_AREA, side="v", conjectural=True),
        region("hk-area", "spread", "Hong Kong outbreak", hull(HK, offset(HK, east=15_000, north=15_000), km=25), side="v", conjectural=True),
        region("sea-area", "spread", "Singapore and Malaysia, August 1968", SEA_AREA, side="v", conjectural=True),
        region("indochina-area", "spread", "Vietnam and Thailand", hull(SAIGON, BANGKOK, offset(SAIGON, north=500_000), km=130), side="v", conjectural=True),
        region("india-area", "spread", "India", hull(MADRAS, COONOOR, BOMBAY, km=150), side="v", conjectural=True),
        region("nt-area", "spread", "Northern Territory", hull(DARWIN, offset(DARWIN, north=-500_000), offset(DARWIN, east=300_000, north=-200_000), km=120), side="v", conjectural=True),
        region("japan-area", "spread", "Japan", hull(TOKYO, OSAKA, km=100), side="v", conjectural=True),
        region("us-area", "spread", "United States", hull(SAN_DIEGO, ATLANTA, CHICAGO, NEW_YORK, km=250), side="v", conjectural=True),
        region("uk-area", "spread", "Britain", hull(LONDON, BIRMINGHAM, offset(LONDON, east=-250_000, north=50_000), km=100), side="v", conjectural=True),
        region("europe-area", "spread", "Europe and USSR", hull(PARIS, LONDON, MOSCOW, km=300), side="v", conjectural=True),
        region("africa-area", "spread", "Africa (reported countries)", AFRICA_AREA, side="v", conjectural=True),
        region("aus-area", "spread", "Eastern Australia", hull(MELBOURNE, SYDNEY, BRISBANE, km=150), side="v", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="hong-kong-flu", kind="epidemic",
        entity={"name": "Hong Kong flu", "wikidata": "Q1069785"},
        title="Hong Kong flu, 1968-1972", date_label="1968-1972", year=1968,
        period={"start": {"year": 1968, "month": 7}, "end": {"year": 1972, "month": 6}},
        camera={"center": [100.0, 25.0], "zoom": 2.2},
        intro="The Hong Kong flu was an H3N2 influenza pandemic of 1968 to 1970 that killed, by World Health Organization estimates, between one and four million people. It descended from the H2N2 virus of the 1957 Asian flu through antigenic shift, picking up a new hemagglutinin gene and a PB1 gene from an avian virus. The first recorded cases came in British Hong Kong on 13 July 1968, though mainland epidemics may have preceded them. By September it had reached Southeast Asia, India, northern Australia, Europe and the United States; a ship from Singapore landed suspected cases at Madras, and servicemen brought it home from Vietnam. Unlike 1957, many countries saw only mild first epidemics; in Britain, France and Japan the second winter, 1969 to 1970, was the worse one, as was Australia's second season in 1970. This replay follows the spread by season, and ends with the drifted variant of 1971 and 1972.",
        outcome="Its death rate was lower than in most 20th-century pandemics, but the H3N2 virus displaced H2N2 and still circulates as a seasonal flu.",
        uncertainty="The China origin and both sea lanes (Hong Kong to Singapore, Singapore to Madras) are reconstructions; how the virus reached Singapore is not recorded, nor the sea or air route by which returnees carried it across the Pacific to the United States. Death toll estimates differ: one to four million (WHO, Encyclopaedia Britannica) or one million (US CDC). City locations are modern. Locating the outbreaks in the Philippines, South Vietnam and the Northern Territory at Manila, Saigon and Darwin is a reconstruction, and each affected area is a rough outline around the places named. Strains isolated at Coonoor and Ooty at the end of August suggest the virus had probably reached India before the Rajula docked; seasonal influenza B in Japan blurs that wave.",
        legend=[{"swatch": "#dc2626", "label": "Area affected (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Sea lane (reconstructed)", "style": "line"}],
        sources=[{"title": "Hong Kong flu - Wikipedia", "url": "https://en.wikipedia.org/wiki/Hong_Kong_flu", "kind": "web"}],
        sides=[{"id": "v", "name": "H3N2 virus", "color": "#dc2626"}],
        units=[{"id": "carriers", "side": "v", "kind": "group", "label": "Spread from Hong Kong (means not recorded)"},
               {"id": "ship", "side": "v", "kind": "merchant_ship", "label": "S.S. Rajula"},
               {"id": "troops", "side": "v", "kind": "group", "label": "Servicemen in Vietnam"},
               {"id": "troops-us", "side": "v", "kind": "group", "label": "Servicemen home in the US"}],
        features=features,
    )
