"""Cotton, c. 3400 BC to 1997: from the Indus and the Americas to Africa, Europe and the American South (schema 3, diffusion).
Sources: the Wikipedia article Cotton (History: South Asia, Americas, Levant, Iran, Arabia, Kingdom of Kush, China, Eastern world,
Europe, Mughal India, East India Company, Industrial Revolution, United States), read through `brief` and `research`.
Anchors: town and site points from Wikidata P625 or OSM (Mohenjo-daro, Mehrgarh, Tel Tsaf, Merv, Ray, Dhaka, Venice,
Manchester, Liverpool, Birmingham, Meroe, Cairo, Palermo, Charleston); the American sites are left unmarked (over 10,000 km out). Reconstructed: every trade line and every
shaded area (hulls around named places), and where the text names only a country (Yunnan, Antwerp as port, the Cotton Belt)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

MOHENJO = (68.139, 27.329)
MEHRGARH = (67.671, 29.213)
TEHUACAN = (-97.394, 18.463)
HUACA = (-79.307, -7.924)
TELTSAF = (35.548, 32.407)
MEROE = (33.748, 16.938)
MERV = (62.193, 37.663)
RAY = (51.434, 35.598)
CAIRO = (31.236, 30.044)
ALEX = (29.895, 31.199)
ASYUT = (31.18, 27.18)
LUXOR = (32.644, 25.697)
PALERMO = (13.352, 38.111)
VENICE = (12.335, 45.437)
ANTWERP = (4.40, 51.22)
YUNNAN = (102.7, 25.0)
DHAKA = (90.389, 23.764)
LONDON = (-0.1275, 51.507)
MANCH = (-2.245, 53.479)
LIVERPOOL = (-2.99, 53.407)
BIRM = (-1.903, 52.48)
CHARLESTON = (-79.94, 32.79)
SAVANNAH = (-81.1, 32.08)
BIRMAL = (-86.8, 33.52)
CAPE = (18.474, -34.357)
GIB = (-5.6, 36.0)
BAGHDAD = (44.4, 33.3)

INDUS_PT = (68.85, 27.75)  # an unnamed point on the Indus (Mohenjo-daro was abandoned by c. 1700 BC)

OW1 = [INDUS_PT, (65.7, 31.6), (64.0, 34.5), MERV, (57.0, 36.8), RAY]
OW2 = [RAY, BAGHDAD, (36.3, 33.5), CAIRO]
# west of Sicily and round Capo San Vito into Palermo (not across the island)
MED1 = [CAIRO, ALEX, (22.0, 34.0), (15.0, 36.3), (11.8, 37.5), (12.0, 38.4), (12.9, 38.35), (13.45, 38.2), PALERMO]
# Strait of Messina, round the toe of Calabria and Santa Maria di Leuca, then up the Adriatic
MED2 = [PALERMO, (13.45, 38.2), (14.5, 38.3), (15.4, 38.33), (15.66, 38.26), (15.61, 38.18), (15.6, 38.05),
        (15.6, 37.93), (16.15, 37.82), (17.3, 38.85), (18.45, 39.72), (18.75, 40.15), (17.2, 41.7), (16.0, 42.5),
        (13.2, 44.5), VENICE]
EUR = [VENICE, (11.5, 46.5), (8.0, 49.0), ANTWERP]
BRIT = [ANTWERP, (2.0, 51.2), LONDON, (-1.0, 52.0), MANCH]
# down the Meghna past Chandpur and Bhola to the bay, south of Sri Lanka, down the Mozambique Channel and along the Natal coast round the Cape
INDIA_SEA = [DHAKA, (90.62, 23.25), (90.6, 23.1), (90.62, 22.95), (90.7, 22.85), (90.74, 22.72), (90.8, 22.62),
             (90.9, 22.5), (90.95, 22.0), (90.5, 21.3), (86.0, 17.0), (82.3, 7.0), (80.6, 5.4), (75.0, -2.0), (53.5, -8.5),
             (48.5, -11.0), (42.0, -16.5), (39.0, -22.0), (36.0, -26.0), (32.0, -30.5), (27.5, -34.2), (24.5, -34.6),
             (20.0, -35.1), CAPE]
# off West Africa, west of the Canaries and Madeira, up the Channel, through the Dover strait and up the Thames
INDIA_SEA2 = [CAPE, (5.0, -20.0), (-15.0, 5.0), (-19.0, 12.0), (-19.5, 20.0), (-18.0, 25.0), (-20.0, 31.0), (-12.0, 41.0),
              (-6.0, 48.5), (-2.5, 50.0), (0.4, 50.6), (1.45, 51.0), (1.65, 51.42), (0.9, 51.5), (0.45, 51.47), LONDON]
# up St George's Channel, round Anglesey and into the Mersey
IRISH = [(-5.6, 52.5), (-5.0, 53.2), (-4.8, 53.5), (-3.25, 53.5), (-3.04, 53.45), LIVERPOOL]
ATL = [CHARLESTON, (-72.0, 34.0), (-45.0, 44.0), (-22.0, 50.0), (-10.0, 51.0), (-6.0, 51.8)] + IRISH
# at sea off the North African coast, through Gibraltar, round Cape St Vincent and up St George's Channel
EGY = [ALEX, (22.0, 34.0), (15.0, 36.3), (11.5, 37.45), (9.8, 37.8), (7.5, 37.4), (3.0, 37.1), (-1.5, 36.1), (-4.5, 36.1),
       (-5.5, 35.96), (-6.4, 35.95), (-9.3, 36.7), (-9.9, 38.0), (-10.0, 46.0), (-6.0, 50.0), (-5.9, 51.5)] + IRISH

INDUS = ("Indus Valley Civilisation", "Q42534")
KUSH = ("Kingdom of Kush", "Q241790")
ACH = ("Achaemenid Empire", "Q389688")
ROMAN = ("Roman Empire", "Q2277")
DELHI = ("Delhi Sultanate", "Q229411")
MUGHAL = ("Mughal Empire", "Q33296")
BRITAIN = ("British Empire", "Q8680")
USA = ("United States", "Q30")
CSA = ("Confederate States of America", "Q81931")


def build() -> dict:
    st = Story()

    st.step("americas", "Cotton in Mexico and Peru", "c. 3400-2300 BC", """Cotton was domesticated independently in the Old World and the New, and in the Americas two native species were brought into use. In Mexico Gossypium hirsutum was domesticated between about 3400 and 2300 BC, and bolls from a cave near Tehuacan are dated as early as 5500 BC. In Peru Gossypium barbadense was cultivated at Ancon by about 4200 BC, and indigo-dyed cloth fragments from Huaca Prieta belong to the fourth or third millennium BC. Grown upriver and made into nets, it was traded to fishing villages on the coast for fish, and it became the backbone of coastal cultures such as the Norte Chico, Moche and Nazca.""",
            date=when(-3400, end=(-2300,)), camera={"center": [-88.0, 5.5], "zoom": 3.2},
            entities=[ent("Caral-Supe civilization", "Q153836", role="Norte Chico, a coastal culture built on cotton"),
                      ent("Moche culture", "Q208188", role="later coastal culture built on cotton")])

    st.step("indus", "Cotton thread on the Indus", "3rd millennium BC", """Fragments of cotton cloth and spindle whorls from the third millennium BC at Mohenjo-daro and other Indus sites show that the Indus cities used cotton. The Indus Valley civilisation is a likely place for the first cultivation of the tree cotton Gossypium arboreum, and cotton may have been an important export. Earlier still, in the sixth millennium BC, a few mineralised fibres of cotton thread were left in a string of eight copper beads at Mehrgarh, at the foot of the Bolan Pass. Cotton microremains, some dyed, from Tel Tsaf in the Jordan Valley are dated to 5200 BC; research suggests they might come from wild South Asian cotton.""",
            date=when(-3000, end=(-2001,)), camera={"center": [52.5, 30.0], "zoom": 3.5},
            entities=[ent(*INDUS, role="likely first cultivators of tree cotton", show=True)])
    st.state("indus-area", active=True, state="new", area=hull(MOHENJO, MEHRGARH, (72.0, 25.0), km=120))
    st.state("mohenjo", active=True)
    st.state("mehrgarh", active=True)
    st.state("teltsaf", active=True)
    st.put("cv", at=list(INDUS_PT))
    st.note(offset_note(MEHRGARH), "Cotton thread in a string of copper beads", "event")

    st.step("iran", "Persian fields and Greek wonder", "5th-4th century BC", """In Iran the history of cotton goes back to the Achaemenid era of the fifth century BC, though few sources describe its planting before Islam; cotton was commonly grown at Merv, Ray and Pars. The Greeks and the Arabs were not familiar with cotton until the wars of Alexander the Great, when his contemporary Megasthenes told Seleucus I Nicator of trees in Indica on which wool grew, perhaps the tree cotton native to India. Herodotus wrote that in India trees grew wild producing wool, which is why northern Europeans later took cotton for a tree.""",
            date=when(-500, end=(-301,)), camera={"center": [58.0, 33.0], "zoom": 4.0},
            entities=[ent(*ACH, role="ruled Iran when its cotton history begins", show=True)])
    st.state("iran-area", active=True, state="new", area=hull(MERV, RAY, (52.5, 29.5), km=100))
    st.state("merv", active=True)
    st.state("ray", active=True)
    st.state("mohenjo", active=False)
    st.state("route-ow", active=True, line=chain(OW1))
    st.put("cv", start=list(INDUS_PT), at=list(RAY), move="trade", via=OW1[1:-1])
    conj(st)

    st.step("kush", "Cloth wealth of Meroe", "4th century BC - 4th century AD", """Around the fourth century BC the growing of cotton and the skill of spinning and weaving it reached a high level at Meroe in the Kingdom of Kush, and the export of textiles was one of Meroe's sources of wealth. Many cotton textiles survive from the Meroitic period, which began in the third century BC; most come from Lower Nubia, and cotton makes up 85 percent of the textiles from Classic and Late Meroitic sites. In the Sudanese climate cotton needed extra irrigation and labour, which likely restricted it to the elite. By one account the Aksumite king Ezana boasted in his inscription of destroying large cotton plantations in Meroe, though whether he attacked the town itself is doubted. A different species, Gossypium herbaceum, may have been domesticated in eastern Sudan as early as 5000 BC.""",
            date=when(-400, end=(350,)), camera={"center": [34.5, 20.0], "zoom": 4.6},
            entities=[ent(*KUSH, role="cotton-weaving kingdom of the Middle Nile", show=True)])
    st.state("kush-area", active=True, state="new", area=hull(MEROE, (31.95, 22.7), (31.5, 21.0), (33.5, 20.0), (35.5, 15.0), km=80))
    st.state("meroe", active=True)
    st.hide("cv")

    st.step("han", "Cotton in southern China", "Han dynasty, 202 BC - AD 220", """During the Han dynasty (202 BC - AD 220), cotton was grown by Chinese peoples in the southern province of Yunnan. According to the Columbia Encyclopedia, cotton clothed the people of ancient India, Egypt and China.""",
            date=when(-202, end=(220,)), camera={"center": [98.0, 25.0], "zoom": 4.2},
            entities=[ent("Han dynasty", "Q7209", role="dynasty under which cotton was grown in Yunnan", show=False)])
    st.state("yunnan-area", active=True, state="new", area=hull(YUNNAN, (100.0, 23.0), (104.5, 26.0), km=100))

    st.step("egypt", "Egypt grows and spins", "1st-7th century AD", """Egyptians grew and spun cotton in the first seven centuries of the Christian era, most of which Egypt spent as a province of the Roman Empire. According to the Columbia Encyclopedia, hundreds of years before the Christian era cotton textiles were woven in India with matchless skill, and their use spread to the Mediterranean countries.""",
            date=when(1, end=(700,)), camera={"center": [34.0, 29.0], "zoom": 4.3},
            entities=[ent("Roman Egypt", "Q202311", role="the Roman province where cotton was grown and spun", show=False),
                      ent(*ROMAN, role="ruled Egypt for most of these centuries", show=True)])
    st.state("egypt-area", active=True, state="new", area=hull(CAIRO, ALEX, ASYUT, LUXOR, km=80))
    st.state("route-ow", line=chain(OW1, OW2))
    st.put("cv", start=list(RAY), at=list(CAIRO), move="trade", via=OW2[1:-1], state="ready")
    conj(st)

    st.step("gin", "Gins and spinning wheels", "6th-14th century", """Handheld roller gins had been used in India since the sixth century and passed from there to other lands. Between the twelfth and fourteenth centuries dual-roller gins appeared in India and China, and the Indian version was in use all over the Mediterranean cotton trade by the sixteenth century. The earliest clear pictures of the spinning wheel come from the Islamic world in the eleventh century, and the first unambiguous Indian mention dates to 1350, so the wheel probably crossed from Iran to India under the Delhi Sultanate.""",
            date=when(500, end=(1350,)), camera={"center": [64.0, 28.0], "zoom": 3.4},
            entities=[ent(*DELHI, role="received the spinning wheel", show=True)])
    st.state("gin-area", active=True, state="new", area=hull(MOHENJO, DHAKA, (77.0, 12.0), (73.0, 20.0), km=150))
    st.note((72.0, 36.0), "Spinning wheel: Iran to India", "event")
    st.state("meroe", active=False)

    st.step("sicily", "Cotton weaving enters Latin Europe", "12th century", """Cotton manufacture came to Europe with the Muslim conquests of the Iberian Peninsula and Sicily. After the Normans conquered Sicily, the knowledge of cotton weaving spread to northern Italy in the twelfth century, and from there to the rest of the continent.""",
            date=when(1100, end=(1200,)), camera={"center": [22.0, 36.0], "zoom": 4.0},
            entities=[])
    st.state("route-med", active=True, line=sea_chain(MED1))
    st.state("cairo", active=True)
    st.state("palermo", active=True)
    st.state("sicily-area", active=True, state="new", area=hull(PALERMO, (15.1, 37.0), (12.6, 37.7), km=60))
    st.put("cv", start=list(CAIRO), at=list(PALERMO), move="trade", via=MED1[1:-1])
    conj(st)

    st.step("venice", "A ware for Venice and Antwerp", "c. 1350-1500", """The spinning wheel reached Europe about 1350 and sped up cotton spinning. Still, northern Europeans knew cotton only as an imported fibre, and John Mandeville wrote in 1350 of a tree in India whose branches bore small lambs. The German name Baumwolle, tree wool, keeps the old error. By the fifteenth century Venice, Antwerp and Haarlem were important ports for the cotton trade, and the sale and carriage of cotton fabrics had become very profitable.""",
            date=when(1350, end=(1500,)), camera={"center": [10.0, 46.0], "zoom": 4.2},
            entities=[])
    st.state("route-med", line=sea_chain(MED1, MED2))
    st.state("route-eu", active=True, line=chain(EUR))
    st.state("venice", active=True)
    st.state("antwerp", active=True)
    st.put("cv", start=list(PALERMO), at=list(ANTWERP), move="trade", via=MED2[1:] + EUR[1:-1])
    conj(st)

    st.step("mughal", "Mughal cloth for the world", "16th-18th century", """Under the Mughal Empire, from the early sixteenth century, India's output of both raw cotton and cotton cloth rose. A new revenue system favoured cash crops such as cotton and indigo; the worm-gear roller gin came into use around the sixteenth century, and a crank handle was added to the gin. Cotton textiles were the empire's largest manufacturing industry and a large part of its foreign trade: piece goods, calicos and muslins, with the Bengal Subah round its capital Dhaka as the chief centre. In the eighteenth century Indian cotton textiles were the most important manufactured goods in world trade, sold from the Americas to Japan.""",
            date=when(1526, end=(1750,)), camera={"center": [80.0, 22.0], "zoom": 4.2},
            entities=[ent(*MUGHAL, role="state that promoted cotton cash crops", show=True)])
    st.hide("cv")
    st.state("bengal-area", active=True, state="new", area=hull(DHAKA, (88.0, 22.0), (92.0, 24.5), (89.0, 26.0), km=80))
    st.state("dhaka", active=True)

    st.step("calico", "Calico and the East India Company", "1660s-1721", """After the restoration of the monarchy in the 1660s the English East India Company brought in cheap, bright calico and chintz, at first as a sideline to its spice trade; by the late seventeenth century it outsold the spices in value. English weavers, spinners, dyers, shepherds and farmers objected, and the calico question was a major political issue from the 1680s to the 1730s. The Calico Act of 1700 banned imports of cotton cloth, but there was no penalty for selling it, so smuggling was common. A stricter law of 1721 banned most sales, except thread, fustian and raw cotton.""",
            date=when(1660, end=(1721,)), camera={"center": [40.0, 25.0], "zoom": 2.6},
            entities=[ent("East India Company", "Q83164", role="brought calico and chintz to England", show=False),
                      ent("Kingdom of England", "Q179876", role="the home market; its Parliament passed the Calico Act", show=False)])
    st.state("route-in", active=True, line=sea_chain(INDIA_SEA, INDIA_SEA2))
    st.state("london", active=True)
    st.put("eic", start=list(DHAKA), at=list(LONDON), move="sail", via=INDIA_SEA[1:] + INDIA_SEA2[1:-1])
    conj(st)

    st.step("mills", "Mills of Lancashire", "1738-1775", """The 1721 exemption for raw cotton became the seed of a new native industry, first making fustian. In 1738 Lewis Paul and John Wyatt of Birmingham patented a roller spinning machine; Hargreaves's jenny of 1764, Arkwright's frame of 1769 and Crompton's mule of 1775 followed. Mill owners pressed Parliament, and the acts were repealed in 1774. Demand for raw cotton then doubled within a couple of years and again every decade into the 1840s. Manchester came to be called Cottonopolis.""",
            date=when(1738, end=(1775,)), camera={"center": [-2.0, 53.0], "zoom": 6.2},
            entities=[ent("Birmingham", "Q2256", role="Paul and Wyatt's roller spinning patent"),
                      ent("Manchester", "Q18125", role="Cottonopolis"),
                      ent("Kingdom of Great Britain", "Q161885", role="its Parliament repealed the calico acts in 1774", show=False)])
    st.state("lanc-area", active=True, state="new", area=hull(MANCH, LIVERPOOL, (-2.1, 53.75), km=25))
    st.state("manch", active=True)
    st.state("birm", active=True)
    st.state("liverpool", active=True)
    st.hide("eic")

    st.step("gin1793", "The gin and the Atlantic bale", "1793-1840s", """The modern cotton gin is credited to Eli Whitney in 1793. Whitney patented his own design, but the gin he manufactured was a prior design by Henry Holmes, and it cut the labour of one bale from over 600 hours to about a dozen. The British trade chain became raw fibre from colonial plantations, cloth from Lancashire mills, and exports on British ships to West Africa, India and China. By the 1840s India could not supply the quantities that mechanised mills needed, and long-staple American cotton, from the species Gossypium hirsutum and G. barbadense, proved better. Traders turned to plantations in the United States and the Caribbean.""",
            date=when(1793, end=(1849,)), camera={"center": [-44.0, 41.0], "zoom": 2.5},
            entities=[ent(*USA, role="grew the American cotton", show=True)])
    st.state("south-area", active=True, state="new", area=hull(CHARLESTON, SAVANNAH, BIRMAL, km=100))
    st.state("charleston", active=True)
    st.state("route-atl", active=True, line=sea_chain(ATL))
    st.put("atl", start=list(CHARLESTON), at=list(LIVERPOOL), move="trade", via=ATL[1:-1])
    conj(st)

    st.step("king", "King Cotton", "1850s-1860", """By the mid-nineteenth century King Cotton was the backbone of the southern American economy, and growing and picking it was the leading work of enslaved people. It brought wealth and capital to the antebellum South and raw material to the textile industries of the Northeast and northwestern Europe. In 1860 the slogan Cotton is King summed up the belief of Southern leaders that Europe would back an independent Confederacy to protect its cotton supply.""",
            date=when(1850, end=(1860,)), camera={"center": [-87.0, 33.0], "zoom": 4.6},
            entities=[ent(*USA, show=True), ent(*CSA, role="the state Southern leaders expected Europe to back", show=False)])
    st.state("south-area", area=hull(CHARLESTON, SAVANNAH, BIRMAL, (-85.0, 31.0), (-86.5, 35.0), km=130))
    st.hide("cv")
    st.hide("eic")
    st.hide("atl")

    st.step("famine", "Blockade, famine and Egypt", "1861-1882", """In the American Civil War, cotton exports fell under a Union blockade of Southern ports and a Confederate decision to hold back exports in hope of forcing Britain to recognise the new state. The Lancashire Cotton Famine sent Britain and France to Egyptian cotton, and traders put money into plantations. Egypt's viceroy Isma'il borrowed heavily from European banks. After 1865 traders went back to cheap American cotton, Egypt went bankrupt in 1876, and in 1882 the British Empire occupied the country; meanwhile Australia and India grew more cotton for Britain.""",
            date=when(1861, end=(1882,)), camera={"center": [-26.0, 40.0], "zoom": 2.4},
            entities=[ent("Khedivate of Egypt", "Q127861", role="substitute supplier, a khedivate from 1867, bankrupt in 1876", show=False),
                      ent(*BRITAIN, show=True),
                      ent("Muhammad Ali dynasty", "Q142913", role="dynasty of the viceroy Isma'il")])
    st.state("egypt-area", state="peak")
    st.state("route-egy", active=True, line=sea_chain(EGY))
    st.put("egy", start=list(ALEX), at=list(LIVERPOOL), move="trade", via=EGY[1:-1])
    conj(st)

    st.step("south", "Sharecropping and machines", "1865-1997", """After slavery ended in 1865 cotton remained a key crop of the Southern economy, and sharecropping evolved, in which landless farmers worked land owned by others for a share of the profits. Until mechanical pickers were developed, farmers needed extra hands to pick by hand; picking was a source of income for families across the South, and rural schools split their vacations so children could work the harvest. In the middle twentieth century employment in cotton farming fell as machines replaced labourers and the rural workforce shrank in the world wars. Cotton remains a major American export, grown on large farms in California, Arizona and the Deep South; Texas named it its State Fiber and Fabric in 1997.""",
            date=when(1865, end=(1997,)), camera={"center": [-92.0, 33.0], "zoom": 4.0},
            entities=[ent(*USA, show=True)])
    st.state("south-area", state="recovered", area=hull(CHARLESTON, SAVANNAH, BIRMAL, (-85.0, 31.0), (-86.5, 35.0), km=150))
    st.hide("egy")

    features = [
        city("mohenjo", MOHENJO, "Mohenjo-daro", name="Mohenjo-daro", qid="Q5725", kind="city"),
        city("mehrgarh", MEHRGARH, "Mehrgarh", name="Mehrgarh", qid="Q242148", kind="site"),
        site("teltsaf", TELTSAF, "Tel Tsaf (fibres, c. 5200 BC)", "Tel Tsaf", "Q7695583"),
        city("merv", MERV, "Merv", name="Merv", qid="Q193325", kind="city"),
        city("ray", RAY, "Ray", name="Ray", qid="Q636188", kind="city"),
        city("meroe", MEROE, "Meroe", name="Meroë", qid="Q5780", kind="city"),
        city("cairo", CAIRO, "Cairo", name="Cairo", kind="city"),
        city("palermo", PALERMO, "Palermo", name="Palermo", kind="port"),
        city("venice", VENICE, "Venice", name="Venice", qid="Q641", kind="port"),
        city("antwerp", ANTWERP, "Antwerp", name="Antwerp", kind="port"),
        city("dhaka", DHAKA, "Dhaka", name="Dhaka", qid="Q1354", kind="city"),
        city("london", LONDON, "London", name="London", kind="port"),
        city("manch", MANCH, "Manchester", name="Manchester", qid="Q18125", kind="city"),
        city("birm", BIRM, "Birmingham", name="Birmingham", qid="Q2256", kind="city"),
        city("liverpool", LIVERPOOL, "Liverpool", name="Liverpool", qid="Q24826", kind="port"),
        city("charleston", CHARLESTON, "Charleston", name="Charleston", kind="port"),
        march("route-ow", "Indian cloth to the Mediterranean (reconstructed)", chain(OW1, OW2), route_kind="trade"),
        march("route-med", "Mediterranean cotton route (reconstructed)", sea_chain(MED1, MED2), route_kind="trade"),
        march("route-eu", "Italy to the Low Countries (reconstructed)", chain(EUR), route_kind="trade"),
        march("route-in", "Indian cotton voyage via the Cape (reconstructed)", sea_chain(INDIA_SEA, INDIA_SEA2), route_kind="voyage"),
        march("route-atl", "American cotton to Lancashire (reconstructed)", sea_chain(ATL), route_kind="voyage"),
        march("route-egy", "Egyptian cotton to Lancashire (reconstructed)", sea_chain(EGY), route_kind="voyage"),
        region("indus-area", "spread", "Indus cotton lands", hull(MOHENJO, MEHRGARH, (72.0, 25.0), km=120), side="ow"),
        region("iran-area", "spread", "Iranian cotton lands", hull(MERV, RAY, (52.5, 29.5), km=100), side="ow"),
        region("kush-area", "spread", "Meroitic cotton lands", hull(MEROE, (31.95, 22.7), (31.5, 21.0), (33.5, 20.0), (35.5, 15.0), km=80), side="ow"),
        region("yunnan-area", "spread", "Yunnan cotton", hull(YUNNAN, (100.0, 23.0), (104.5, 26.0), km=100), side="ow"),
        region("egypt-area", "affected", "Egyptian cotton lands", hull(CAIRO, ALEX, ASYUT, LUXOR, km=80), side="ow"),
        region("gin-area", "spread", "Indian cotton lands with gins", hull(MOHENJO, DHAKA, (77.0, 12.0), (73.0, 20.0), km=150), side="ow"),
        region("sicily-area", "spread", "Sicily", hull(PALERMO, (15.1, 37.0), (12.6, 37.7), km=60), side="ow"),
        region("bengal-area", "spread", "Bengal weaving", hull(DHAKA, (88.0, 22.0), (92.0, 24.5), (89.0, 26.0), km=80), side="ow"),
        region("lanc-area", "spread", "Lancashire mills", hull(MANCH, LIVERPOOL, (-2.1, 53.75), km=25), side="br"),
        region("south-area", "extent", "Cotton South", hull(CHARLESTON, SAVANNAH, BIRMAL, (-85.0, 31.0), (-86.5, 35.0), km=150), side="us"),
    ]
    for f in features:
        if f.get("kind") in ("spread", "extent", "affected", "region"):
            f["conjectural"] = True
    return st.doc(
        schema=3, slug="cotton", kind="diffusion",
        entity={"name": "Cotton", "wikidata": "Q11457"},
        title="Cotton: from the Indus to the American South", date_label="c. 3400 BC - 1997", year=-3400,
        period={"start": {"year": -3400}, "end": {"year": 1997}},
        camera={"center": [20.0, 30.0], "zoom": 1.9},
        intro="Cotton was domesticated independently in the Old World and the New. In the Americas the early finds come from Mexico and Peru; in the Old World the earliest evidence is from Mehrgarh, with later finds at Mohenjo-daro in the Indus lands, where the tree cotton of India was likely first cultivated. Cotton then appears in Achaemenid Iran, at Meroe in the Kingdom of Kush, in Han Yunnan and in Roman Egypt, while Indian cloth found its way to the Mediterranean. Cotton weaving entered Europe through Muslim Iberia and Sicily and reached northern Italy in the twelfth century. Mughal India, above all Bengal, then sold its cloth from the Americas to Japan, and the English East India Company brought its calico home; the mills of Lancashire later drew their raw cotton from plantations worked by enslaved people in the American South. The story follows that spread to 1997.",
        outcome="Britain overtook India as the world's leading maker of cotton cloth in the nineteenth century, and European mills came to prefer American and Egyptian cotton to Indian. In 2022 China, India and the United States were the largest producers.",
        uncertainty="The trade routes and cotton areas are reconstructions: the line from the Indus through Iran to the Nile stands for the spread of Indian cloth to the Mediterranean, and the Mediterranean and Italian lines and the voyages from Dhaka, Charleston and Alexandria are likewise reconstructed. The cotton areas are hulls around named places; Yunnan, the Egyptian Delta and Valley, Antwerp and the Cotton South are placed only approximately, and cotton growing at Merv, Ray and Pars is placed here without a date. The Han dynasty is dated 202 BC - AD 220, broken by the Xin dynasty of AD 9-23; the account of Han cotton in Yunnan gives 207 BC as its start. Gossypium herbaceum may have been domesticated in eastern Sudan around 5000 BC; the Tel Tsaf fibres are only suggested to be South Asian. Ezana's campaign is told two ways: in one, his inscription boasts that he destroyed large cotton plantations in Meroe; in the other, his trilingual stele describes a war against Kush at the confluence of the Atbara and the Nile and does not mention Meroe, suggesting he did not attack the town. India's 25 percent share of the global textile trade in the early eighteenth century is given without a named source. Accounts of Egypt after 1865 differ: in one, British and French traders abandoned Egyptian cotton for American, sending Egypt into the deficit that led to bankruptcy in 1876; in the other, Egyptian exports kept growing after American cotton returned, to 1.2 million bales a year by 1903.",
        legend=[{"swatch": "#b45309", "label": "Cotton lands (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Trade or voyage (reconstructed)", "style": "line"}],
        sources=[{"title": "Cotton - Wikipedia", "url": "https://en.wikipedia.org/wiki/Cotton", "kind": "web"},
                 {"title": "Kingdom of Kush - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kingdom_of_Kush", "kind": "web"}],
        sides=[{"id": "ow", "name": "Old World cotton", "color": "#b45309"},
               {"id": "am", "name": "American cotton", "color": "#15803d"},
               {"id": "br", "name": "Britain", "color": "#1d4ed8"},
               {"id": "us", "name": "American South", "color": "#be123c"}],
        units=[{"id": "cv", "side": "ow", "kind": "caravan", "label": "Cotton and cloth"},
               {"id": "eic", "side": "br", "kind": "merchant_ship", "label": "East India Company cargo"},
               {"id": "atl", "side": "us", "kind": "merchant_ship", "label": "American bales"},
               {"id": "egy", "side": "br", "kind": "merchant_ship", "label": "Egyptian bales"}],
        features=features,
    )


def offset_note(p):
    return (p[0] - 3.0, p[1] + 1.6)
