"""Green Revolution, 1943-1980 - map story builder (schema 3, diffusion).
Sources: the Wikipedia articles Green Revolution (Q186050), Norman Borlaug, CIMMYT, IRRI, IR8, Masagana 99 and CGIAR, read through brief and research.
Anchors: cities from OSM/Wikidata points via places; reconstructed: transfer links (seed and know-how moved by
unknown means), the regional areas (rough hulls).

SUPPORT:
mexico-begins: Green Revolution > Development in Mexico; Norman Borlaug > Wheat research in Mexico
mexico-wheat: Green Revolution > Development in Mexico; Norman Borlaug > Double harvest season
china-own-path: Green Revolution > Green Revolution in China
irri-founded: Green Revolution > IR8 rice and the Philippines; International Rice Research Institute > lead
india-punjab: Green Revolution > Start in India; Norman Borlaug > Expansion to South Asia: the Green Revolution
ir8-bred: Green Revolution > IR8 rice and the Philippines; Green Revolution > High-yielding varieties; IR8 > lead
miracle-rice: Green Revolution > Start in India; Green Revolution > Use of the term
cgiar: Green Revolution > Consultative Group on International Agricultural Research; CGIAR > Early years (1971–1990)
philippines-masagana: Green Revolution > IR8 rice and the Philippines; Masagana 99 > lead
asia-doubling: Green Revolution > High-yielding varieties; Green Revolution > Production increases
africa-limits: Green Revolution > Problems in Africa; Norman Borlaug > Production in Africa
uncertainty: International Maize and Wheat Improvement Center > Origins; Green Revolution > lead
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import city, hull, region

MEXICO_CITY = (-99.133, 19.433)
OBREGON = (-109.934, 27.485)
LOS_BANOS = (121.222, 14.179)
MANILA = (120.98, 14.59)
LUDHIANA = (75.852, 30.909)
LAHORE = (74.314, 31.566)
DELHI = (77.209, 28.614)
CONAKRY = (-13.70, 9.517)
NEWYORK = (-74.006, 40.713)
WASHINGTON = (-77.036, 38.895)

MEXICO = ("Mexico", "Q96")
INDIA = ("India", "Q668")
PAKISTAN = ("Pakistan", "Q843")
PHIL = ("Republic of the Philippines", "Q928")
CHINA = ("People's Republic of China", "Q148")
BRAZIL = ("Brazil", "Q155")
ROCK = ("Rockefeller Foundation", "Q862034")
BORLAUG = ("Norman Borlaug", "Q154824")

NW_MEX = hull(OBREGON, (-110.5, 28.5), (-108.5, 26.5), km=70)
PUNJAB = hull(LUDHIANA, DELHI, (75.0, 32.0), km=60)
LUZON = hull(LOS_BANOS, MANILA, (121.0, 16.0), km=50)
ASIA_RICE = hull(LUDHIANA, DELHI, (90.0, 23.0), (100.0, 14.0), km=150)


def build() -> dict:
    st = Story()

    st.step("mexico-begins", "Mexico: the first station", "1940–1943",
            """A lengthy visit to Mexico in 1940 by Henry A. Wallace, then Vice President-elect of the United States, left him appalled at the country's meagre maize yields. He persuaded the Rockefeller Foundation to fund an agricultural station for hybridizing maize and wheat for arid land. The young Iowa agronomist Norman Borlaug, who would breed its wheat, arrived in Mexico in 1944. President Manuel Avila Camacho's government backed the work. In 1941 a team of United States scientists surveyed Mexican farming, and in 1943 the Mexican government founded the centre that became CIMMYT. In that same year Mexico imported half its wheat.""",
            date=when(1943, 1, end=(1943, 12)),
            camera={"center": [-100.0, 24.0], "zoom": 4.2},
            entities=[ent(*MEXICO, role="host of the first programme", show=True),
                      ent(*BORLAUG, role="plant breeder"),
                      ent("Henry A. Wallace", "Q251666", role="persuaded the Rockefeller Foundation"),
                      ent(*ROCK, role="funder")])
    st.state("mexico", active=True, state="founded")

    st.step("china-own-path", "China: a separate road", "1949–1950",
            """The People's Republic was founded in 1949 and made agricultural development a priority. The Agrarian Reform Law of 1950 ended private ownership of land and gave it back to the peasants. China's route to higher yields did not begin from the American programme. It leaned on state-sponsored research working with peasant knowledge, earlier international research, biological pest control and multi-cropping. Yuan Longping, prominent in developing productive hybrid rice, was dubbed "the father of hybrid rice".""",
            date=when(1950, 1),
            camera={"center": [108.0, 30.0], "zoom": 3.6},
            entities=[ent(*CHINA, role="its own parallel programme", show=True),
                      ent("Yuan Longping", "Q3141326", role="hybrid rice breeder")])

    st.step("mexico-wheat", "Mexico feeds itself", "1956–1964",
            """The Mexican effort paid off in wheat. From 1945 Borlaug bred wheat twice a year, in summer in the central highlands and then at the Valle del Yaqui research station near Ciudad Obregón, Sonora. In 1943 Mexico had imported half of its wheat requirements. By 1956 it was self-sufficient, and by 1964 it was exporting half a million tons. Within twenty years of Wallace's visit, maize output had tripled and wheat output had grown five-fold. Mexico became the showcase for extending the programme across Latin America, Africa and Asia. The package needed fertilizer, pesticide and water, which often lay beyond small farmers' reach, and in Mexico's centre and south production languished.""",
            date=when(1956, 1, end=(1964, 12)),
            camera={"center": [-100.0, 24.0], "zoom": 4.2},
            entities=[ent(*MEXICO, role="now an exporter", show=True),
                      ent(*BORLAUG, role="wheat breeder")])
    st.state("nw-mexico", active=True, state="peak", area=NW_MEX)

    st.step("irri-founded", "The rice institute at Los Banos", "1960–1962",
            """In 1960, during President Carlos P. Garcia's administration, the Philippine government joined the Ford and Rockefeller Foundations to found the International Rice Research Institute. A cross between the varieties Dee-Geo-Woo-Gen and Peta was made there in 1962. The institute, based at Los Baños, went on to develop rice varieties that contributed to the Green Revolution of the 1960s.""",
            date=when(1960, 1, end=(1962, 12)),
            camera={"center": [121.0, 15.0], "zoom": 5.0},
            entities=[ent(*PHIL, role="host of the institute", show=True),
                      ent("Carlos P. Garcia", "Q319939", role="president"),
                      ent(*ROCK, role="co-founder")])
    st.state("los-banos", active=True, state="founded")

    st.step("india-punjab", "India: wheat seed to Punjab", "1961–1960s",
            """In the early 1960s, at the request of M. S. Swaminathan, Borlaug was invited to India. Despite hurdles raised by the grain monopolies, the Ford Foundation and the Indian government arranged to import wheat seed from CIMMYT. The Indian government chose the state of Punjab as the first site to try the new crops, for its reliable water, the fertile Indus plains and its farming record. India then started its own programme of plant breeding, irrigation and financing of agrochemicals.""",
            date=when(1961, 1),
            camera={"center": [76.0, 30.0], "zoom": 5.0},
            entities=[ent(*INDIA, role="imported CIMMYT wheat seed", show=True),
                      ent("M. S. Swaminathan", role="sought Borlaug's visit"),
                      ent(*PAKISTAN, role="also took the CIMMYT varieties", show=True),
                      ent(*BORLAUG, role="visiting breeder")])
    st.state("punjab", active=True, state="infected", area=PUNJAB)
    st.state("ludhiana", active=True)

    st.step("asia-doubling", "Harvests double", "1961–1985",
            """CIMMYT's breeding programmes helped spread high-yielding varieties in Mexico and in Asian countries such as India and Pakistan, and harvests in those countries doubled. Cereal production in developing nations more than doubled between 1961 and 1985. Its rise owed about equally to irrigation, fertilizer and seed development, at least for Asian rice. Rice yields in India were about two tons per hectare in the 1960s and had risen to six by the mid-1990s. The new varieties outperformed traditional ones when given enough irrigation, pesticide and fertilizer, and the energy needed to grow a crop rose faster than output.""",
            date=when(1961, 6, end=(1985, 12)),
            camera={"center": [85.0, 25.0], "zoom": 3.4},
            entities=[ent(*INDIA, role="doubled harvests", show=True),
                      ent(*PAKISTAN, role="doubled harvests", show=True)])
    st.state("punjab", state="peak")

    st.step("ir8-bred", "IR8 is released", "1966",
            """In 1966 one of the breeding lines from the 1962 cross became a new cultivar, IR8 rice. A semi-dwarf plant, it could take up more nitrogen than traditional kinds without falling over before harvest, as cereals that absorbed extra nitrogen typically did. It needed fertilizer and pesticide but gave much higher yields.""",
            date=when(1966, 1),
            camera={"center": [121.0, 15.0], "zoom": 5.0},
            entities=[ent(*PHIL, role="home of IR8", show=True)])
    st.state("luzon", active=True, state="infected", area=LUZON)

    st.step("miracle-rice", "Miracle rice across Asia", "1968",
            """On 8 March 1968 William S. Gaud, administrator of the United States Agency for International Development, named the new agricultural wave the Green Revolution. That year Indian agronomist S. K. De Datta reported that IR8 yielded about 5 tons per hectare with no fertilizer and nearly 10 under the best conditions, around ten times traditional rice. India soon adopted IR8, and it was a success across Asia as Miracle Rice. In the 1960s Asia faced a food crisis, and high-yield rice spread widely.""",
            date=when(1968, 3),
            camera={"center": [95.0, 22.0], "zoom": 3.4},
            entities=[ent("United States Agency for International Development", "Q217072", role="Gaud's agency"),
                      ent(*INDIA, role="adopted IR8", show=True),
                      ent(*PHIL, role="source of IR8", show=True)])
    st.state("asia-rice", active=True, state="infected", area=ASIA_RICE)

    st.step("cgiar", "A network of research centres", "1970–1971",
            """Borlaug won the Nobel Peace Prize in 1970. That year foundation officials proposed a worldwide network of agricultural research centres under a permanent secretariat. With the World Bank's support it became the Consultative Group on International Agricultural Research, established on 19 May 1971; the FAO and the United Nations Development Programme were among its backers. Over time it added many research centres around the world. From the 1980s donors pressed it to answer criticisms of the Green Revolution, and it adopted more holistic farming-systems methods.""",
            date=when(1971, 5),
            camera={"center": [-30.0, 35.0], "zoom": 2.6},
            entities=[ent("Food and Agriculture Organization", "Q82151", role="backer"),
                      ent("United Nations Development Programme", "Q161718", role="backer"),
                      ent(*BORLAUG, role="Nobel Peace Prize, 1970")])

    st.step("philippines-masagana", "The Philippines: credit trouble", "1966–1980",
            """In 1973, at a time of rice shortage, the government of President Ferdinand Marcos launched Masagana 99, with the promotion of IR8 as its lynchpin alongside a credit programme. Annual rice production rose from 3.7 to 7.7 million tons in two decades. According to Food and Agriculture Organization data, the switch to IR8 made the Philippines a rice exporter for the first time in the twentieth century, though imports still exceeded exports. From 1966 to 1986 it imported about 2,679,000 metric tons of milled rice and exported only 632,000. By 1980 problems with the credit scheme meant the loans reached only rich landowners and left poor farmers in debt. Masagana 99 was also noted as a vehicle of political patronage.""",
            date=when(1980, 1),
            camera={"center": [121.0, 15.0], "zoom": 5.0},
            entities=[ent(*PHIL, role="Masagana 99", show=True),
                      ent("Ferdinand Marcos", "Q1463", role="president")])
    st.state("luzon", state="recovered")

    st.step("africa-limits", "Africa: a harder fit", "1980s–1990s",
            """Attempts to carry the Mexican and Indian successes into Africa have generally been less successful. Writers cite corruption, insecurity, weak infrastructure and little will in governments. Environmental causes matter too, such as scarce irrigation water and the great variety of slopes and soils within a small area. In 1984, during the Ethiopian famine, Ryoichi Sasakawa asked Borlaug why the methods used in Asia had not been extended to Africa; Borlaug agreed to help and assisted in creating the Sasakawa Africa Association. A later West African rice programme, NERICA, has had its one success in Guinea.""",
            date=when(1980, 6, end=(2000, 12)),
            camera={"center": [20.0, 20.0], "zoom": 1.6},
            entities=[ent(*MEXICO, role="model for Africa", show=True), ent(*INDIA, role="model for Africa", show=True),
                      ent(*BORLAUG, role="Sasakawa Africa Association")])

    features = [
        city("mexico", MEXICO_CITY, "Mexico City", name="Mexico City", qid="Q1489", kind="city"),
        city("los-banos", LOS_BANOS, "IRRI, Los Banos", name="Los Banos", kind="site"),
        city("ludhiana", LUDHIANA, "Ludhiana, Punjab", name="Ludhiana", kind="city"),
        region("nw-mexico", "spread", "Northwest Mexico irrigated farmland", NW_MEX, side="gr"),
        region("luzon", "spread", "Luzon rice lands", LUZON, side="gr"),
        region("punjab", "spread", "Punjab, India", PUNJAB, side="gr"),
        region("asia-rice", "spread", "Asian rice belt (rough)", ASIA_RICE, side="gr"),
    ]
    return st.doc(
        schema=3, slug="green-revolution", kind="expansion",
        entity={"name": "Green Revolution", "wikidata": "Q186050"},
        title="The Green Revolution, 1943-1980", date_label="1943-1980", year=1943,
        period={"start": {"year": 1943}, "end": {"year": 2000}},
        camera={"center": [0.0, 20.0], "zoom": 1.8},
        intro="""The Green Revolution was a spread of high-yield wheat, rice and maize, together with fertilizer, pesticide and controlled water, across much of the developing world. It began after Henry A. Wallace's 1940 visit to Mexico, where the Rockefeller Foundation funded an agricultural station and Norman Borlaug bred high-yield wheat. By 1943 the Mexican government had founded the centre that became CIMMYT. In the 1960s the dwarf wheats reached India and Pakistan, and the Philippines-bred rice IR8 spread across Asia. China followed a separate road, and efforts in Africa had less success. The story follows these paths from 1943 to about 1980, then looks at Africa.""",
        outcome="Cereal output more than doubled in developing countries between 1961 and 1985, at the cost of heavy input needs and uneven gains.",
        uncertainty="""No transfer routes are drawn: in 1965 the first shipment of that year's seed import for India and Pakistan went by truck convoy from Mexico to Los Angeles, then by freighter bound for Bombay and Karachi. The shaded areas are rough reconstructed outlines; China has none. One account has Wallace hire Borlaug to lead the Mexican station; another has Borlaug arrive in 1944 in a wheat research team assembled by George Harrar, his boss. One has the Mexican government found CIMMYT in 1943; another has it and the Rockefeller Foundation found the Office of Special Studies that year, renamed CIMMYT in 1963. Borlaug's invitation to India is dated 1961, by Swaminathan as adviser to the agriculture minister, in one account; in another, Swaminathan, then at the Indian Agricultural Research Institute, asked for the visit in May 1962, and Borlaug went in March 1963. Punjab is named as the first site for the new crops; the second account has strains grown at the institute in New Delhi in March 1962 and later test plots at Delhi, Ludhiana and elsewhere. The CGIAR's founding co-sponsors are given as the FAO, IFAD and UNDP; another account names the World Bank, FAO and UNDP as its backers. Dates for the period vary: 1940–1970 in one view of Mexico, while the changes are also described as emerging in developed countries in the early 20th century and spreading worldwide until the late 1980s. Several steps carry ranges for undated figures.""",
        legend=[{"swatch": "#16a34a", "label": "Area of adoption (reconstructed)", "style": "fill"},
                {"swatch": "#b45309", "label": "Place", "style": "dot"}],
        sources=[{"title": "Green Revolution - Wikipedia", "url": "https://en.wikipedia.org/wiki/Green_Revolution", "kind": "web"},
                 {"title": "Norman Borlaug - Wikipedia", "url": "https://en.wikipedia.org/wiki/Norman_Borlaug", "kind": "web"},
                 {"title": "International Maize and Wheat Improvement Center - Wikipedia", "url": "https://en.wikipedia.org/wiki/International_Maize_and_Wheat_Improvement_Center", "kind": "web"},
                 {"title": "International Rice Research Institute - Wikipedia", "url": "https://en.wikipedia.org/wiki/International_Rice_Research_Institute", "kind": "web"},
                 {"title": "IR8 - Wikipedia", "url": "https://en.wikipedia.org/wiki/IR8", "kind": "web"},
                 {"title": "Masagana 99 - Wikipedia", "url": "https://en.wikipedia.org/wiki/Masagana_99", "kind": "web"},
                 {"title": "CGIAR - Wikipedia", "url": "https://en.wikipedia.org/wiki/CGIAR", "kind": "web"}],
        sides=[{"id": "gr", "name": "High-yield programmes", "color": "#16a34a"}],
        units=[],
        features=features,
    )
