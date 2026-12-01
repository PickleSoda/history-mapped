"""The steam engine from Newcomen and Watt across Europe, America and Asia, 1712-1850 — map story builder (schema 3, diffusion).

Sources: Wikipedia articles Steam engine, Newcomen atmospheric engine, Watt steam engine, Steamboat, Industrial Revolution,
Tsarskoye Selo Railway, Saint-Étienne–Lyon railway, Tom Thumb (locomotive), Great Indian Peninsula Railway,
read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points (places); Merthyr Tydfil and Middleton Railway from Wikidata P625.
Reconstructed (conjectural): every spread line and shaded area; the Wheal Vor pit (location uncertain in the source),
Kinneil/Coalbrookdale-type sites are not drawn; Hungarian, Swedish and French engine sites are placed at the mining towns
named by the sources' region, not at a recorded shaft.

SUPPORT:
tipton-1712: Newcomen atmospheric engine > Introduction and spread; Steam engine > Pumping engines; Steam engine > Piston steam engines
british-mines: Newcomen atmospheric engine > Introduction and spread
continental-sites: Newcomen atmospheric engine > Introduction and spread; Newcomen atmospheric engine > Development and application; Steam engine > Piston steam engines
watt-soho: Watt steam engine > Separate condenser; Watt steam engine > The partnership of Matthew Boulton and James Watt; Steam engine > Piston steam engines; Boulton and Watt > lead
rotary-factories: Steam engine > Piston steam engines; Steam engine > Steam locomotives
high-pressure: Steam engine > High-pressure engines
first-steamboats: Steamboat > 19th century
first-locomotive: Steam engine > Steam locomotives
hudson-steamboat: Steamboat > 19th century; Steamboat > Mississippi and Missouri river traffic
clyde-thames: Steamboat > 19th century
rails-britain: Steam engine > Steam locomotives; Tom Thumb (locomotive) > lead
wallonia-france: Industrial Revolution > Belgium; Industrial Revolution > France; Saint-Étienne–Lyon railway > lead
russia-germany: Tsarskoye Selo Railway > lead; Industrial Revolution > Germany; Industrial Revolution > Austria-Hungary
india-1850: Great Indian Peninsula Railway > lead; Industrial Revolution > Japan
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
TIPTON = (-2.069, 52.529)          # places (Conygree Coalworks, Bloomfield Colliery area)
WHEAL_VOR = (-5.321, 50.128)       # places; the early Cornish engine's location is uncertain in the source
NEWCASTLE = (-1.613, 54.974)       # places
BIRMINGHAM = (-1.903, 52.480)      # Soho works lay in this town
FALKIRK = (-3.784, 55.999)         # Carron Ironworks area
KINNEIL = (-3.6342, 56.0071)       # Kinneil House (DB point), site of Watt's prototype engine
ABERCYNON = (-3.32666, 51.6445)    # Abercynon (Wikidata P625), end of the Pen-y-darren tramway
DUMBARTON = (-4.5472, 55.9486)     # Dumbarton (DB point), where the Margery was launched
GRAVESEND = (0.3686, 51.4417)      # Gravesend (DB point), the Margery's London-to-Gravesend service
MANCHESTER = (-2.245, 53.480)
LIVERPOOL = (-2.99, 53.41)
STOCKTON = (-1.31, 54.564)
MERTHYR = (-3.37861, 51.74557)     # Merthyr Tydfil
MIDDLETON = (-1.5386, 53.7751)     # Middleton Railway P625
GRANGEMOUTH = (-3.723, 56.019)
GLASGOW = (-4.250, 55.861)
LONDON = (-0.1276, 51.507)
CAMBORNE = (-5.299, 50.214)
LIEGE = (5.574, 50.645)
SERAING = (5.509, 50.615)
CHARLEROI = (4.4445, 50.4116)
PASSY = (2.28414, 48.85711)        # Passy (Wikidata P625), first Newcomen engine in France, 1726
BRUSSELS = (4.352, 50.847)
SAINT_ETIENNE = (4.387, 45.440)
LYON = (4.832, 45.758)
BANSKA = (18.899, 48.458)          # Banská Štiavnica
DANNEMORA = (17.86, 60.203)
PRAGUE = (14.421, 50.087)
STPETERSBURG = (30.316, 59.939)
NEW_YORK = (-74.006, 40.713)
ALBANY = (-73.755, 42.651)
BALTIMORE = (-76.611, 39.291)
BOMBAY = (72.869, 19.06)
THANE = (72.9633, 19.18)           # Thane (DB point), end of the first GIPR section
STUTTGART = (9.18, 48.778)

GB = ("Kingdom of Great Britain", "Q161885")
UK = ("United Kingdom of Great Britain and Ireland", "Q174193")
FRANCE = ("Kingdom of France", "Q70972")
RUSSIA = ("Russian Empire", "Q34266")
HAB = ("Habsburg monarchy", "Q153136")
US = ("United States", "Q30")
BELGIUM = ("Belgium", "Q31")
INDIA = ("Company rule in India", "Q2001966")

NEWCOMEN = ("Thomas Newcomen", "Q193042")
SAVERY = ("Thomas Savery", "Q310720")
WATT = ("James Watt", "Q9041")
BW = ("Boulton and Watt", "Q895118")
TREV = ("Richard Trevithick", "Q217157")
EVANS = ("Oliver Evans", "Q2020205")
MURDOCH = ("William Murdoch", "Q451444")
STEPHENSON = ("George Stephenson", "Q133614")
FITCH = ("John Fitch", "Q578827")

# ── route legs ──
BRIT = [TIPTON, (-2.4, 53.6), NEWCASTLE]
LEG_SW = [TIPTON, (-3.5, 51.5), (-4.4, 50.7), WHEAL_VOR]
CONT_BELGIUM = [(-1.4, 52.6), (0.5, 51.8), (1.6, 51.1), (3.0, 51.0), (4.4, 50.9), LIEGE]
CONT_HUNGARY = [LIEGE, (8.0, 50.2), (11.5, 49.4), (15.0, 48.9), BANSKA]
CONT_SWEDEN = [(-1.6, 55.0), (3.0, 56.4), (7.5, 57.7), (10.8, 57.9), (11.6, 56.4), (12.55, 56.05), (12.8, 55.4), (14.0, 55.2), (14.7, 55.65), (16.5, 56.0), (17.6, 57.0), (17.6, 58.0), (18.5, 59.0), (19.2, 60.0)]
WATT_LEG = [KINNEIL, (-3.0, 55.4), (-2.3, 54.5), (-1.9, 53.5), BIRMINGHAM]
PENYDARREN = [MERTHYR, (-3.345, 51.71), (-3.335, 51.675), ABERCYNON]   # down the Taff valley
COLONIES = [(-5.0, 50.1), (-30.0, 46.0), (-60.0, 42.5), (-70.5, 41.0), NEW_YORK]
CLYDE = [GRANGEMOUTH, (-3.95, 55.95), GLASGOW]
HUDSON = [NEW_YORK, (-73.95, 41.0), (-73.95, 41.8), ALBANY]
RAIL_GB = [STOCKTON, (-1.6, 54.2), (-2.0, 53.7), LIVERPOOL, MANCHESTER]
CONT_FRANCE = [(1.0, 51.1), (2.5, 50.0), (3.5, 47.5), LYON, SAINT_ETIENNE]
CONT_RUSSIA = [(-1.6, 55.0), (3.0, 56.4), (7.5, 57.7), (10.8, 57.9), (11.6, 56.4), (12.55, 56.05), (12.8, 55.4), (13.0, 55.1), (14.0, 55.2), (16.0, 55.4), (19.5, 56.0), (20.5, 57.5), (20.8, 58.5), (21.5, 59.3), (24.0, 59.8), (27.0, 59.9), (29.0, 59.95), STPETERSBURG]
INDIA_SEA = [(-4.2, 50.2), (-9.0, 48.5), (-11.0, 43.5), (-11.0, 37.0), (-18.5, 29.0), (-20.0, 15.0), (-16.0, 5.0), (-5.0, -5.0), (5.0, -20.0), (10.0, -30.0), (16.0, -35.5), (22.0, -37.0), (35.0, -32.0), (48.0, -30.0), (52.0, -27.0), (60.0, -24.0), (62.0, -14.0), (62.0, -8.0), (66.0, 0.0), (68.0, 8.0), BOMBAY]


def build() -> dict:
    st = Story()

    # 1 ──
    st.step("tipton-1712", "A pump for flooded coal pits", "1712", """In 1698 Thomas Savery had patented a steam pump that raised water by condensing steam, but it lifted only a limited height and was prone to boiler explosions. About 1712 Thomas Newcomen, a West Country ironmonger, built a piston engine that condensed steam under a piston within a cylinder so that the air outside pushed the piston down and worked a pump through a rocking beam. The best-recorded early engines stood in the Black Country, at Conygree Coalworks in Tipton and near Wolverhampton. Another was in Cornwall, and one was in operation at Wheal Vor mine in 1715.""",
            date=when(1712, end=(1715,)), camera={"center": [-3.2, 52.2], "zoom": 5.4},
            entities=[ent(*GB, role="where the engine was built", show=True),
                      ent(*NEWCOMEN, role="builder of the atmospheric engine"), ent(*SAVERY, role="patentee of the earlier steam pump")])
    st.state("tipton", active=True)
    st.state("wheal-vor", active=True)
    st.state("route-sw", active=True, line=chain(LEG_SW))
    st.state("area-brit", active=True, state="new", area=hull(TIPTON, (-2.2, 52.2), km=30))

    # 2 ──
    st.step("british-mines", "Orders from wet mines across England", "to 1729", """Because Savery's patent still ran, Newcomen worked under it, and engines were ordered from wet mines across England. They pumped coal pits and Cornish tin mines. By Newcomen's death in 1729 he and others had put up more than a hundred engines, in the West Country and the Midlands, in north Wales, near Newcastle and in Cumbria. In 1742 Abraham Darby II used one to return water to his waterwheels. The engine burned a great deal of fuel for the work it did.""",
            date=when(1716, end=(1729,)), camera={"center": [-2.8, 53.2], "zoom": 5.0},
            entities=[ent(*GB, show=True), ent(*NEWCOMEN, role="builder")])
    st.state("route-brit", active=True, line=chain(BRIT))
    st.state("newcastle", active=True)
    st.state("area-brit", area=hull(TIPTON, NEWCASTLE, WHEAL_VOR, MERTHYR, (-2.9, 54.6), km=50))

    # 3 ──
    st.step("continental-sites", "Engines abroad", "from 1726", """Small numbers of Newcomen engines were built outside Britain, in France, Belgium, Spain and Hungary and at Dannemora in Sweden. The first in France was built at Passy in 1726 to pump water from the Seine to the city of Paris. In 1720 Jacob Leupold also described a two-cylinder high-pressure engine in print.""",
            date=when(1726, end=(1750,)), camera={"center": [10.0, 52.5], "zoom": 3.6},
            entities=[ent(*FRANCE, role="one place with a small number of engines", show=True), ent(*HAB, role="includes Hungarian mines", show=True),
                      ent("Jacob Leupold", "Q91646", role="described a two-cylinder engine in 1720")])
    st.state("route-belgium", active=True, line=chain(CONT_BELGIUM))
    st.state("route-hungary", active=True, line=chain(CONT_HUNGARY))
    st.state("route-sweden", active=True, line=sea_chain(CONT_SWEDEN) + chain([CONT_SWEDEN[-1], DANNEMORA])[1:])
    st.state("liege", active=True)
    st.state("passy", active=True)
    st.state("banska", active=True)
    st.state("dannemora", active=True)
    st.state("area-brit", state="peak")

    # 4 ──
    st.step("watt-soho", "A separate condenser at Soho", "1763–1776", """In 1763 James Watt, an instrument maker at the University of Glasgow, was given a model Newcomen engine to repair and noted how inefficient it was; he went on to conceive a separate condenser. Dr Roebuck of the Carron Ironworks near Falkirk funded a prototype engine at Kinneil House and helped him get his patent in 1769. It took John Wilkinson's boring machine of 1774, which cast and precisely bored large cylinders, to make the prototype work after Matthew Boulton had it moved to his Soho works. The finished engine used much less coal than a Newcomen engine for the same work. Boulton and Watt began production in 1775; engines at Bloomfield Colliery in Tipton, at Broseley and at Bow in east London were working by the summer of 1776.""",
            date=when(1763, end=(1776,)), camera={"center": [-2.5, 53.5], "zoom": 5.4},
            entities=[ent(*GB, show=True), ent(*WATT, role="inventor of the separate condenser"), ent(*BW, role="engine makers from 1775"),
                      ent("Scotland", "Q22", role="where Watt and the Carron works were")])
    st.state("falkirk", active=True)
    st.state("birmingham", active=True)
    st.state("route-watt", active=True, line=chain(WATT_LEG))
    st.state("area-watt", active=True, state="new", area=hull(BIRMINGHAM, TIPTON, LONDON, (-2.4, 52.6), km=35))

    # 5 ──
    st.step("rotary-factories", "Rotary motion lets factories leave the rivers", "1780–1784", """In 1780 James Pickard patented a flywheel and crankshaft for an improved Newcomen engine. Watt developed his engine to give rotary motion, so factories could be sited away from rivers, which quickened the pace of the Industrial Revolution. In 1784 the Scot William Murdoch built a model steam road locomotive. In the United States, John Fitch built an early working model of a rail locomotive, probably in the 1780s or 1790s.""",
            date=when(1780, end=(1784,)), camera={"center": [-2.5, 53.3], "zoom": 5.4},
            entities=[ent(*GB, show=True), ent(*WATT, role="rotary engines"), ent(*MURDOCH, role="built a model road locomotive in 1784"),
                      ent(*FITCH, role="built a working locomotive model in the United States")])
    st.state("area-watt", state="peak")

    # 6 ──
    st.step("high-pressure", "Watt's patent ends; high pressure arrives", "1800–1802", """Watt's patent had blocked high-pressure and compound engines; after it expired in 1800 Richard Trevithick, and separately Oliver Evans in 1801, brought out engines running on high-pressure steam. Trevithick took his patent in 1802, and Evans had built several working models before that. These were much more powerful for their cylinder size and could be made small enough for transport. The Cornish engine, a compound design built by Trevithick and others in the 1810s, was used in mines and for water supply until the late nineteenth century.""",
            date=when(1800, end=(1802,)), camera={"center": [-3.0, 52.0], "zoom": 5.2},
            entities=[ent(*UK, role="from 1801", show=True), ent(*TREV, role="high-pressure engine, 1802 patent"), ent(*EVANS, role="high-pressure engine models in the United States")])
    st.state("camborne", active=True)
    st.state("area-cornwall", active=True, state="new", area=hull(CAMBORNE, WHEAL_VOR, (-4.9, 50.35), km=20))

    # 7 ──
    st.step("first-steamboats", "The first practical steamboat", "1801–1803", """A boat built at Grangemouth to William Symington's design for the Forth and Clyde Canal Company, with a vertical engine driving paddle wheels through a crank, passed trials on the River Carron in June 1801; the same year he patented a horizontal engine linked directly to a crank. His second boat for the canal, the Charlotte Dundas, first sailed on the canal in Glasgow on 4 January 1803. On 28 March 1803 she towed two 70-ton barges about 30 km along the canal in nine and a quarter hours despite a headwind. The American Robert Fulton watched the trials; in 1803 he ran his own steamboat on the Seine.""",
            date=when(1801, end=(1803, 3)), camera={"center": [-3.9, 56.0], "zoom": 7.0},
            entities=[ent(*UK, show=True), ent("Robert Fulton", "Q192496", role="watched the trials")])
    st.state("grangemouth", active=True)
    st.state("glasgow", active=True)
    st.state("route-carron", active=True, line=chain(CLYDE))

    # 8 ──
    st.step("first-locomotive", "The first railway journey", "21 February 1804", """On 21 February 1804 Trevithick's locomotive hauled 10 tonnes of iron, 70 passengers and five wagons along the tramway from Pen-y-darren ironworks near Merthyr Tydfil to Abercynon in south Wales, the first railway journey. It used high-pressure steam, which made it lighter and more efficient. Trevithick went to the Newcastle area later that year, and the colliery railways of the north-east became the leading centre of locomotive work. In 1812 Matthew Murray's Salamanca ran on the Middleton Railway.""",
            date=when(1804, 2, end=(1812,)), camera={"center": [-2.5, 53.5], "zoom": 5.4},
            entities=[ent(*UK, show=True), ent(*TREV, role="built the locomotive"), ent("Merthyr Tydfil", "Q752762", role="Pen-y-darren ironworks"),
                      ent("Wales", "Q25", role="the tramway's country"), ent("Middleton Railway", "Q1931930", role="Salamanca, 1812"),
                      ent("Matthew Murray", "Q3299773", role="built Salamanca")])
    st.state("merthyr", active=True)
    st.state("middleton", active=True)
    st.state("route-penydarren", active=True, line=chain(PENYDARREN))

    # 9 ──
    st.step("hudson-steamboat", "A Boulton and Watt engine on the Hudson", "1807", """Fulton had a Boulton and Watt engine shipped to America, and his first proper steamship, the North River Steamboat, later known as Clermont, was built in 1807. She carried passengers from New York City to Albany, about 150 miles, in 32 hours, and is described as the first commercially successful steamboat. In the same year Robert L. Stevens began running the Phoenix, with a high-pressure engine alongside a low-pressure condensing one. Oliver Evans designed and built the first steamboats powered by high pressure alone, Aetna and Pennsylvania. For most of the nineteenth century paddle steamers dominated trade on the Mississippi.""",
            date=when(1807), camera={"center": [-74.5, 41.3], "zoom": 6.0},
            entities=[ent(*US, role="where the steamboats ran", show=True), ent(*BW, role="supplied the engine"), ent(*EVANS, role="first all high-pressure steamboats")])
    st.state("new-york", active=True)
    st.state("albany", active=True)
    st.state("route-atlantic", active=True, line=sea_chain(COLONIES))
    st.state("route-hudson", active=True, line=chain(HUDSON))

    # 10 ──
    st.step("clyde-thames", "Steamboats on British rivers", "1812–1815", """In 1812 Henry Bell's Comet began the first commercial passenger steamboat service in Europe, on the Clyde in Scotland. The Margery, launched at Dumbarton in 1814, became in January 1815 the first steamboat on the Thames, to the amazement of Londoners, and ran a London-to-Gravesend service until 1816. In America, John Stevens' Juliana had in October 1811 become the first steam-powered ferry between Hoboken and New York City.""",
            date=when(1812, end=(1815, 1)), camera={"center": [-2.5, 54.5], "zoom": 5.0},
            entities=[ent(*UK, show=True)])
    st.state("london", active=True)
    st.state("area-clyde", active=True, state="new", area=hull(GLASGOW, DUMBARTON, km=10))
    st.state("area-thames", active=True, state="new", area=hull(LONDON, GRAVESEND, km=8))

    # 11 ──
    st.step("rails-britain", "From colliery tramways to public railways", "1825–1830", """In 1825 George Stephenson built Locomotion for the Stockton and Darlington Railway, the first public steam railway in the world. In 1829 his Rocket won the Rainhill Trials, and in 1830 the Liverpool and Manchester Railway opened, using steam power alone for passengers and freight. Across the Atlantic, Peter Cooper built Tom Thumb in 1829 to persuade the Baltimore and Ohio Railroad to use steam; it lost a race to a horse after a breakdown but the company committed to steam locomotives.""",
            date=when(1825, end=(1830,)), camera={"center": [-2.2, 54.0], "zoom": 5.4},
            entities=[ent(*UK, show=True), ent(*STEPHENSON, role="built Locomotion and the Rocket"), ent(*US, role="Baltimore and Ohio Railroad", show=True)])
    st.state("stockton", active=True)
    st.state("liverpool", active=True)
    st.state("manchester", active=True)
    st.state("baltimore", active=True)
    st.state("route-rail", active=True, line=chain(RAIL_GB))

    # 12 ──
    st.step("wallonia-france", "Coal, iron and railways in Belgium and France", "1825–1833", """John Cockerill, an Englishman settled in Belgium, had by 1825 built a works at Seraing near Liège that joined all stages of production from engineering to raw materials. From the 1820s, and especially after independence in 1830, coke blast furnaces and puddling and rolling mills rose in the coal-mining areas around Liège and Charleroi, and Belgium became the second country of the Industrial Revolution. In France the Saint-Étienne to Lyon line was built between 1828 and 1833 by Camille and Marc Seguin. Most French historians see no clear take-off in France, but slow and steady growth through the 18th and 19th centuries.""",
            date=when(1825, end=(1833,)), camera={"center": [4.5, 48.3], "zoom": 4.6},
            entities=[ent(*BELGIUM, role="from 1830", show=True), ent("July Monarchy", "Q58202", role="France in the 1830s", show=True)])
    st.state("seraing", active=True)
    st.state("charleroi", active=True)
    st.state("saint-etienne", active=True)
    st.state("lyon", active=True)
    st.state("route-france", active=True, line=sea_chain(CONT_FRANCE[:2]) + chain(CONT_FRANCE[2:]))
    st.state("area-wallonia", active=True, state="new", area=hull(LIEGE, CHARLEROI, SERAING, km=22))

    # 13 ──
    st.step("russia-germany", "Railways reach Russia and Germany", "1837–1840s", """The Tsarskoye Selo Railway, 27 km from Saint Petersburg to Pavlovsk, was Russia's first public line. Test trips in 1836 used horse-drawn trains; the line opened on 30 October 1837, when an eight-carriage train was hauled by a steam locomotive. In Germany, political disunity made railways hard to build in the 1830s, yet by the 1840s trunk lines joined the major cities and engineering and hardware came from Britain. By 1850 Germany could meet its own demand for railway construction. In the Habsburg lands the first steam engines had appeared in Bohemia and Moravia a few years after 1801, but the railway system was built only between 1850 and 1873.""",
            date=when(1837, end=(1850,)), camera={"center": [18.0, 53.0], "zoom": 3.8},
            entities=[ent(*RUSSIA, role="first public railway", show=True), ent(*HAB, role="Bohemian lands", show=True)])
    st.state("saint-petersburg", active=True)
    st.state("prague", active=True)
    st.state("route-russia", active=True, line=sea_chain(CONT_RUSSIA))

    # 14 ──
    st.step("india-1850", "Plans for Indian railways", "1847–1850", """The British East India Company ruled in India. In 1847 the Great Indian Peninsula Railway Company signed a contract with the Company to build a line of 56 km that was to form part of a trunk line linking Bombay with Khandesh and Berar and the other presidencies. The company was incorporated by Act of Parliament on 1 August 1849. In Japan, industrialisation began about 1870, when the Meiji government began building railways and sent students west.""",
            date=when(1847, end=(1850,)), camera={"center": [60.0, 20.0], "zoom": 2.6},
            entities=[ent(*INDIA, role="British East India Company rule", show=True), ent(*UK, role="home of the railway company", show=True)])
    st.state("bombay", active=True)
    st.state("route-india", active=True, line=sea_chain(INDIA_SEA))
    st.state("area-india", active=True, state="new", area=hull(BOMBAY, THANE, km=15))

    features = [
        city("tipton", TIPTON, "Tipton, 1712", name=None, kind="mine"),
        city("wheal-vor", WHEAL_VOR, "Wheal Vor mine", kind="mine", conjectural=True),
        city("newcastle", NEWCASTLE, "Newcastle", kind="city"),
        city("falkirk", FALKIRK, "Carron Ironworks, Falkirk", kind="city"),
        city("birmingham", BIRMINGHAM, "Soho works, Birmingham", kind="city"),
        city("manchester", MANCHESTER, "Manchester", kind="city"),
        city("camborne", CAMBORNE, "Cornish mines", kind="mine"),
        city("grangemouth", GRANGEMOUTH, "Grangemouth", kind="port"),
        city("glasgow", GLASGOW, "Glasgow", kind="port"),
        city("london", LONDON, "London", kind="port"),
        city("merthyr", MERTHYR, "Merthyr Tydfil", name="Merthyr Tydfil", qid="Q752762"),
        city("middleton", MIDDLETON, "Middleton Railway", name="Middleton Railway", qid="Q1931930"),
        city("stockton", STOCKTON, "Stockton", kind="city"),
        city("liverpool", LIVERPOOL, "Liverpool", kind="port"),
        city("liege", LIEGE, "Liège coalfield", kind="mine", conjectural=True),
        city("passy", PASSY, "Passy, 1726", kind="city"),
        city("banska", BANSKA, "Banská Štiavnica", kind="mine", conjectural=True),
        city("dannemora", DANNEMORA, "Dannemora", kind="mine"),
        city("seraing", SERAING, "Seraing", kind="city"),
        city("charleroi", CHARLEROI, "Charleroi", kind="city"),
        city("saint-etienne", SAINT_ETIENNE, "Saint-Étienne", kind="city"),
        city("lyon", LYON, "Lyon", kind="city"),
        city("saint-petersburg", STPETERSBURG, "Saint Petersburg", kind="port"),
        city("prague", PRAGUE, "Prague", kind="city"),
        city("new-york", NEW_YORK, "New York", kind="port"),
        city("albany", ALBANY, "Albany", kind="port"),
        city("baltimore", BALTIMORE, "Baltimore", kind="port"),
        city("bombay", BOMBAY, "Bombay", kind="port"),
        march("route-sw", "Newcomen engines to Cornwall", chain(LEG_SW), route_kind="trade"),
        march("route-brit", "To the north-east", chain(BRIT), route_kind="trade"),
        march("route-belgium", "To the Liège coalfield", chain(CONT_BELGIUM), route_kind="trade"),
        march("route-hungary", "To Hungarian mines", chain(CONT_HUNGARY), route_kind="trade"),
        march("route-sweden", "To Dannemora", sea_chain(CONT_SWEDEN) + chain([CONT_SWEDEN[-1], DANNEMORA])[1:], route_kind="trade"),
        march("route-watt", "Watt's prototype: Kinneil House to Soho", chain(WATT_LEG), route_kind="trade"),
        march("route-carron", "Forth and Clyde Canal", chain(CLYDE), route_kind="trade"),
        march("route-penydarren", "Pen-y-darren tramway", chain(PENYDARREN), route_kind="trade"),
        march("route-atlantic", "A Boulton and Watt engine to America", sea_chain(COLONIES), route_kind="voyage"),
        march("route-hudson", "Hudson River steamboat", chain(HUDSON), route_kind="trade"),
        march("route-rail", "From the Stockton and Darlington to the Liverpool and Manchester", chain(RAIL_GB), route_kind="trade"),
        march("route-france", "Britain to the Saint-Étienne line", sea_chain(CONT_FRANCE[:2]) + chain(CONT_FRANCE[2:]), route_kind="trade"),
        march("route-russia", "Britain to Saint Petersburg", sea_chain(CONT_RUSSIA), route_kind="trade"),
        march("route-india", "Britain to Bombay", sea_chain(INDIA_SEA), route_kind="voyage"),
        region("area-brit", "spread", "Newcomen engines in Britain", hull(TIPTON, (-2.2, 52.2), km=30), side="e"),
        region("area-watt", "spread", "Watt engines in Britain", hull(BIRMINGHAM, TIPTON, km=30), side="e"),
        region("area-cornwall", "spread", "Cornish engine houses", hull(CAMBORNE, WHEAL_VOR, km=20), side="e"),
        region("area-clyde", "spread", "Steamboats on the Clyde", hull(GLASGOW, DUMBARTON, km=10), side="e"),
        region("area-thames", "spread", "Steamboats on the Thames", hull(LONDON, GRAVESEND, km=8), side="e"),
        region("area-wallonia", "spread", "Walloon coalfield", hull(LIEGE, CHARLEROI, km=22), side="e"),
        region("area-india", "spread", "Bombay, planned trunk line", hull(BOMBAY, THANE, km=15), side="e"),
    ]
    return st.doc(
        schema=3, slug="steam-engine", kind="diffusion",
        entity={"name": "Steam engine", "wikidata": "Q12760"},
        title="The steam engine spreads from Newcomen and Watt, 1712–1850", date_label="1712–1850", year=1712,
        period={"start": {"year": 1712}, "end": {"year": 1850}},
        camera={"center": [-2.5, 53.0], "zoom": 4.0},
        intro="""About 1712 Thomas Newcomen built a piston engine that pumped water out of coal pits in the English Midlands. Engines of his type went to Cornwall, Newcastle and a few mines on the Continent. From 1775 Boulton and Watt, near Birmingham, produced a far more fuel-efficient engine. After Watt's patent ran out in 1800, high-pressure engines could be made small enough for transport, and the first railway journey was made in 1804. Steamboats were tried on the Forth and Clyde Canal in 1801 and 1803 and ran on the Hudson from 1807 and on the Clyde from 1812, and by the 1830s railway lines were opening in France and Russia. By 1850 a railway from Bombay was under contract. The story follows the technology by its documented stages, not engine by engine.""",
        outcome="By 1850 steam drove mines, factories, boats and railways in Britain, parts of the Continent and the United States; a railway company for Bombay was incorporated in 1849, and Japan's industrialisation began about 1870.",
        uncertainty="Every route path and shaded area is reconstructed; most lines show how the technology spread, not particular shipments. Except for the Passy engine of 1726, the Newcomen engines in France, Belgium, Spain, Hungary and Sweden are neither dated nor placed at a shaft; the Liège and Banská Štiavnica points are conjectural mining districts. The location of the early Cornish engine is uncertain, though one was in operation at Wheal Vor mine in 1715. By Newcomen's death in 1729 over a hundred of his engines had been installed, and hundreds were built in the 18th century; another account, undated, counts seventy-five pumping engines installed at mines in Britain, France, Holland, Sweden and Russia. Watt's separate condenser is dated to 1764 in one account and to 1765, when he conceived it, in another. Figures for Watt's fuel saving also differ: about 75 per cent less fuel than a similar Newcomen engine; half as much coal as John Smeaton's improved Newcomen engine, for Boulton and Watt's early engines; and roughly double the Newcomen engine's fuel efficiency. Oliver Evans built the first high-pressure engine in the United States in 1801 in one account; in another he designed an improved high-pressure engine that year but did not build it, and patented it in 1804. Evidence of a Newcomen engine at early coal mines in Midlothian, Virginia, was found in 2010; it is undated and not drawn. The step dates for 1840s Germany are approximate.",
        legend=[{"swatch": "#b45309", "label": "Spread of engines (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Area of engines", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Mines, works and ports", "style": "dot"}],
        sources=[{"title": "Steam engine — Wikipedia", "url": "https://en.wikipedia.org/wiki/Steam_engine", "kind": "web"},
                 {"title": "Newcomen atmospheric engine — Wikipedia", "url": "https://en.wikipedia.org/wiki/Newcomen_atmospheric_engine", "kind": "web"},
                 {"title": "Watt steam engine — Wikipedia", "url": "https://en.wikipedia.org/wiki/Watt_steam_engine", "kind": "web"},
                 {"title": "Steamboat — Wikipedia", "url": "https://en.wikipedia.org/wiki/Steamboat", "kind": "web"},
                 {"title": "Industrial Revolution — Wikipedia", "url": "https://en.wikipedia.org/wiki/Industrial_Revolution", "kind": "web"},
                 {"title": "Boulton and Watt — Wikipedia", "url": "https://en.wikipedia.org/wiki/Boulton_and_Watt", "kind": "web"},
                 {"title": "Tom Thumb (locomotive) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Tom_Thumb_(locomotive)", "kind": "web"},
                 {"title": "Saint-Étienne–Lyon railway — Wikipedia", "url": "https://en.wikipedia.org/wiki/Saint-%C3%89tienne%E2%80%93Lyon_railway", "kind": "web"},
                 {"title": "Tsarskoye Selo Railway — Wikipedia", "url": "https://en.wikipedia.org/wiki/Tsarskoye_Selo_Railway", "kind": "web"},
                 {"title": "Great Indian Peninsula Railway — Wikipedia", "url": "https://en.wikipedia.org/wiki/Great_Indian_Peninsula_Railway", "kind": "web"}],
        sides=[{"id": "e", "name": "Steam technology", "color": "#b45309", "polity": {"name": GB[0], "wikidata": GB[1]}}],
        units=[],
        features=features,
    )
