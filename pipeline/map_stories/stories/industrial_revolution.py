"""Industrial Revolution, 1760-1900: mechanisation spreading from Britain (schema 3, diffusion).
Sources: the Wikipedia article Industrial Revolution, read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points (places tool); reconstructed: the extent regions (hulls around named
centres), Slater's crossing, Cockerill's move, the diffusion routes."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull as _hull, march, region, sea_chain, site

CROMFORD = (-1.560, 53.109)
MANCHESTER = (-2.245, 53.479)
OSWALDTWISTLE = (-2.399, 53.740)
LIVERPOOL = (-2.992, 53.407)
BIRMINGHAM = (-1.903, 52.480)
GLASGOW = (-4.250, 55.861)
COALBROOKDALE = (-2.491, 52.640)
STOCKTON = (-1.318, 54.570)
DARLINGTON = (-1.556, 54.524)
SERAING = (5.509, 50.615)
CHARLEROI = (4.445, 50.412)
MONS = (3.952, 50.455)
LIEGE = (5.574, 50.645)
GHENT = (3.725, 51.054)
DUISBURG = (6.760, 51.435)
ESSEN = (7.016, 51.458)
DORTMUND = (7.465, 51.514)
HAMBURG = (10.001, 53.550)
BREMEN = (8.807, 53.076)
PAWTUCKET = (-71.382, 41.879)
BEVERLY = (-70.878, 42.549)
LOWELL = (-71.309, 42.641)
WALTHAM = (-71.236, 42.376)
NEWYORK = (-74.0, 40.71)
CLEVELAND = (-81.694, 41.500)
CHICAGO = (-87.624, 41.876)
TOKYO = (139.764, 35.677)
YOKOHAMA = (139.634, 35.450)

def hull(*pts, km=35):
    """A coarse hull: every second vertex of the shared hull, so the shaded area stays a rough sketch."""
    ring = _hull(*pts, km=km)
    return ring[:-1:2] + [ring[0]] if ring[0] == ring[-1] else ring[::2]


BRIT = ("United Kingdom of Great Britain and Ireland", "Q174193")
GB = ("Kingdom of Great Britain", "Q161885")
BEL = ("Belgium", "Q31")
GER = ("German Empire", "Q43287")
USA = ("United States", "Q30")
JAP = ("Empire of Japan", "Q188712")

SLATER1 = [CROMFORD, (-5.0, 50.0), (-30.0, 46.0), NEWYORK]
SLATER2 = [NEWYORK, (-72.5, 41.2), PAWTUCKET]


def build() -> dict:
    st = Story()

    st.step("spinning", "Machines for the cotton thread", "1760s-1771",
            """In the 1760s Britain was already the leading commercial nation, and its textile trade was ready for machines. James Hargreaves built the spinning jenny at Oswaldtwistle in Lancashire in 1764, a simple wooden frame with many spindles. Richard Arkwright patented the water frame in 1769 and in 1771 put it to work with water power at Cromford in Derbyshire, which made the mill, rather than the cottage, the place where cotton was made. In the early nineteenth century Manchester would earn the name Cottonopolis. Here the story starts: a small knot of districts in the English Midlands and north.""",
            date=when(1760, end=(1771, 12)), camera={"center": [-2.5, 53.3], "zoom": 6.0},
            entities=[ent(*GB, role="home of the first mechanised industry", show=True),
                      ent("Manchester", "Q18125", role="Cottonopolis"),
                      ent("James Hargreaves", "Q140696", role="inventor of the spinning jenny")])
    st.state("britcore", active=True, area=hull(CROMFORD, MANCHESTER, OSWALDTWISTLE, km=30))
    st.state("cromford", active=True, state="founded")
    st.state("manchester", active=True)

    st.step("steam", "Watt and Boulton's engine", "1775-1778",
            """The steam engine was the second pillar. Newcomen engines, first built before 1712, had long drained mines, but by 1778 the Scottish engineer James Watt, with financial support from the English manufacturer Matthew Boulton, had perfected an engine with a separate condenser that used only a fifth to a quarter as much coal per horsepower-hour. Their firm, Boulton and Watt, was founded around Birmingham in 1775. From 1783 the engine could drive a mill's machinery directly, and by 1800 the firm had built 496 engines, 308 of them for mills. At Coalbrookdale Abraham Darby had begun firing blast furnaces with coke in 1709.""",
            date=when(1775, end=(1778, 12)), camera={"center": [-2.5, 53.0], "zoom": 6.0},
            entities=[ent(*GB, show=True), ent("James Watt", "Q9041", role="engine designer"),
                      ent("Matthew Boulton", "Q469269", role="partner and financier"),
                      ent("Boulton and Watt", "Q895118", role="engine firm"),
                      ent("Birmingham", "Q2256", role="seat of the partnership")])
    st.state("birmingham", active=True)
    st.state("coalbrookdale", active=True)

    st.step("slater", "Slater carries the secret across", "1785-1793",
            """In Britain Edmund Cartwright patented a power loom in 1785, and laws forbade skilled workers to emigrate. Samuel Slater, who had learned the new textile technologies as a boy apprentice in Derbyshire, defied those laws and left for New York in 1789, hoping to make money with his knowledge. In 1793 he founded Slater Mill at Pawtucket, Rhode Island, and he went on to own 13 textile mills. America's first cotton mill, the Beverly Cotton Manufactory in Massachusetts, founded in 1787, had been designed for horse power and lost money for years, but it helped develop the water-powered mill design used at Slater's.""",
            date=when(1785, end=(1793, 12)), camera={"center": [-71.3, 42.2], "zoom": 6.8},
            entities=[ent(*USA, role="first transatlantic recipient", show=True),
                      ent(*GB, show=True)])
    st.state("pawtucket", active=True, state="founded")
    st.state("beverly", active=True, state="founded")
    st.state("neus", active=True, area=hull(PAWTUCKET, BEVERLY, km=20))
    st.put("slater", at=list(PAWTUCKET))

    st.step("steamage", "Steam takes over from the water wheel", "1800-1815",
            """Most industrial power still came from water and wind, but steam grew fast: an estimated 10,000 horsepower in Britain in 1800 became 210,000 by 1815. Around 1800, when the Boulton and Watt patent expired, Richard Trevithick and Oliver Evans began building high-pressure engines, compact enough for locomotives and steamboats. Manchester sprawled with textile factories. In 1800 Charles Tennant developed bleaching powder, and his St Rollox works in Glasgow became the world's largest chemical plant. Samuel Horrocks patented a power loom in 1813; Richard Roberts would improve it in 1822.""",
            date=when(1800, end=(1815, 12)), camera={"center": [-3.0, 54.4], "zoom": 5.6},
            entities=[ent(*BRIT, role="industrial heartland", show=True),
                      ent("Richard Roberts", "Q329017", role="improved the Horrocks loom in 1822")])
    st.hide("slater")
    st.state("glasgow", active=True)

    st.step("lowell", "Mills on the Merrimack", "1810-1826",
            """Francis Cabot Lowell memorised the design of textile machines on a tour of British factories in 1810. The War of 1812 ruined his import business, but he saw demand for home-finished cloth emerging, set up the Boston Manufacturing Company and with partners built America's second cotton-to-cloth mill at Waltham. After his death in 1817 his associates built America's first planned factory town, incorporated in 1826 and named Lowell, with canals drawing 10,000 horsepower from the Merrimack River. American mills had begun with horse power; water power from fast rivers concentrated industry in New England and the north-east.""",
            date=when(1810, end=(1826, 12)), camera={"center": [-71.4, 42.3], "zoom": 6.8},
            entities=[ent(*USA, show=True)])
    st.state("waltham", active=True)
    st.state("lowell", active=True, state="founded")
    st.state("neus", area=hull(PAWTUCKET, BEVERLY, WALTHAM, LOWELL, km=20))

    st.step("rails", "The railway and the iron road", "1825-1830",
            """Steam-hauled public railways began with the Stockton and Darlington in 1825. On 15 September 1830 the Liverpool and Manchester, engineered by Joseph Locke and George Stephenson, opened as the first inter-city line in the world, after the Rainhill trials had shown a workable locomotive. Cheap puddled iron, rolled rails and the high-pressure engine made it possible. Britain now exported something new: a transport system that other countries would copy and, in time, build for themselves.""",
            date=when(1825, end=(1830, 9)), camera={"center": [-2.0, 54.0], "zoom": 6.2},
            entities=[ent(*BRIT, show=True), ent("George Stephenson", "Q133614", role="railway engineer")])
    st.state("britcore", area=hull(CROMFORD, MANCHESTER, OSWALDTWISTLE, BIRMINGHAM, COALBROOKDALE, LIVERPOOL, km=30))
    st.state("stockton", active=True, state="founded")
    st.state("liverpool", active=True)
    st.state("routelm", active=True, line=chain([LIVERPOOL, MANCHESTER]))

    st.step("belgium", "Belgium, the second industrial country", "1825-1830s",
            """Belgium was the second country in which the Industrial Revolution took place, and thanks to coal Wallonia, in the south, took the lead. John Cockerill, a transplanted Englishman, had integrated every stage of production, from engineering to raw materials, in his works at Seraing as early as 1825. From the 1820s, and especially after independence in 1830, coke blast furnaces, puddling and rolling mills went up in the coal areas around Liege and Charleroi, in the Haine, Sambre and Meuse valleys. The historian Philippe Raxhon wrote that the Walloon regions were becoming the second industrial power after Britain. Old cloth-making Ghent was the one industrial centre outside them, and industry grew as villages and towns around mines rather than large cities.""",
            date=when(1825, end=(1835, 12)), camera={"center": [4.5, 50.8], "zoom": 6.8},
            entities=[ent(*BEL, role="first continental follower", show=True)])
    st.state("belgiumind", active=True, area=hull(MONS, CHARLEROI, SERAING, LIEGE, km=15))
    st.state("seraing", active=True, state="founded")
    st.state("charleroi", active=True)
    st.state("liege", active=True)
    st.state("ghent", active=True)
    st.put("cockerill", at=list(SERAING))

    st.step("germany", "German railways and the Ruhr", "1830s-1850",
            """Germany, divided into three dozen states and marked by a pervasive conservatism, found railways hard to build in the 1830s. By the 1840s trunk lines linked the major cities, each state responsible for the track inside its borders. The Germans imported engineering and hardware from Britain at first, but railway shops became centres of training, and by 1850 Germany was self-sufficient in railway construction. The railways in turn drove the growth of the new steel industry. The Ruhr had a head start: as early as 1809 part of it, in Westphalia, was called 'Miniature England'.""",
            date=when(1835, end=(1850, 12)), camera={"center": [7.6, 51.6], "zoom": 6.0},
            entities=[ent("German Confederation", "Q151624", role="the three dozen German states"),
                      ent(*BEL, show=True)])
    st.hide("cockerill")
    st.state("germanyind", active=True, area=hull(DUISBURG, ESSEN, DORTMUND, km=20))

    st.step("usmachine", "The American system", "1850-1860",
            """By the 1850s the United States was no longer just copying British mills. The War Department had developed precision metal machining to make interchangeable parts for firearms, aided by the milling machine, believed to have been invented by the gun contractor Eli Whitney, and by Thomas Blanchard's lathe for copying gun stocks. Machinery and standard parts became known as the American system of manufacturing, and precision methods mechanised shoes and watches: watchmaking was industrialised from 1854 at the Waltham Watch Company. By 1850, especially after the Great Irish Famine, poor immigrant labour had replaced the Waltham-Lowell system.""",
            date=when(1850, end=(1860, 12)), camera={"center": [-71.6, 42.3], "zoom": 6.6},
            entities=[ent(*USA, show=True), ent("Eli Whitney", "Q280930", role="believed to have invented the milling machine"),
                      ent("Great Famine (Ireland)", "Q188371", role="sent immigrant labour")])

    st.step("japan", "Meiji Japan decides to catch up", "c. 1870-1872",
            """Japan's industrial revolution began about 1870, when Meiji leaders decided to catch up with the West. The government built railways, improved roads and began a land reform; Japan's first railway, between Tokyo and Yokohama, opened in 1872. It set up a Western-based school system, sent thousands of students to the United States and Europe, and hired more than 3,000 Westerners to teach modern science, mathematics, technology and languages. In 1871 the Iwakura Mission toured Europe and the United States to learn Western ways, and the result was a deliberate state-led policy of catching up.""",
            date=when(1870, end=(1872, 12)), camera={"center": [139.65, 35.56], "zoom": 8.6},
            entities=[ent(*JAP, role="state-led industrialiser", show=True)])
    st.state("rltokyo", active=True, line=chain([TOKYO, YOKOHAMA]))
    st.state("tokyo", active=True)
    st.state("yokohama", active=True)

    st.step("unified", "Unification and the chemical lead", "1871-1890",
            """German unification in 1871 brought consolidation of the railways, nationalisation into state-owned companies and further rapid growth. The aim was to support industry, so heavy lines crisscrossed the Ruhr and other industrial districts and gave good connections to the major ports of Hamburg and Bremen. By 1880 Germany had 9,400 locomotives and had pulled ahead of France. Building on its lead in chemical research in universities and industrial laboratories, it became dominant in the world's chemical industry in the late nineteenth century. Even in 1890, though, observers found German engineering inferior to Britain's.""",
            date=when(1871, end=(1890, 12)), camera={"center": [8.4, 52.4], "zoom": 5.8},
            entities=[ent(*GER, role="unified industrial power", show=True)])
    st.state("germanyind", area=hull(DUISBURG, ESSEN, DORTMUND, km=30))
    st.state("hamburg", active=True)
    st.state("bremen", active=True)

    st.step("midwest", "Steam carries industry west", "1880-1900",
            """In the late nineteenth century steam-powered manufacturing overtook water-powered manufacturing, which allowed American industry to spread from the river valleys of the north-east to the Midwest. Machine tools and the system of interchangeable parts were the basis for the rise of the United States as the world's leading industrial nation in the late nineteenth century. In Japan the Bank of Japan, founded in 1882, used taxes to fund model steel and textile factories; modern industry appeared first in textiles, cotton and especially silk, which was based in home workshops in rural areas.""",
            date=when(1880, end=(1900, 12)), camera={"center": [-79.0, 41.8], "zoom": 4.6},
            entities=[ent(*USA, show=True), ent(*JAP, show=True)])
    st.state("midwest", active=True, area=hull(CLEVELAND, CHICAGO, km=50))

    features = [
        city("cromford", CROMFORD, "Cromford", name="Cromford", kind="town"),
        city("manchester", MANCHESTER, "Manchester", name="Manchester", qid="Q18125", kind="city"),
        city("birmingham", BIRMINGHAM, "Birmingham", name="Birmingham", qid="Q2256", kind="city"),
        city("coalbrookdale", COALBROOKDALE, "Coalbrookdale", name="Coalbrookdale", kind="town"),
        city("glasgow", GLASGOW, "Glasgow", name="Glasgow", kind="city"),
        city("stockton", STOCKTON, "Stockton", name="Stockton-on-Tees", kind="town"),
        city("liverpool", LIVERPOOL, "Liverpool", name="Liverpool", kind="port"),
        city("seraing", SERAING, "Seraing", name="Seraing", kind="town"),
        city("charleroi", CHARLEROI, "Charleroi", name="Charleroi", kind="town"),
        city("ghent", GHENT, "Ghent", name="Ghent", kind="city"),
        city("liege", LIEGE, "Liege", name="Liege", kind="city"),
        city("hamburg", HAMBURG, "Hamburg", name="Hamburg", kind="port"),
        city("bremen", BREMEN, "Bremen", name="Bremen", kind="port"),
        city("pawtucket", PAWTUCKET, "Pawtucket", name="Pawtucket", kind="town"),
        city("beverly", BEVERLY, "Beverly", name="Beverly", kind="town"),
        city("waltham", WALTHAM, "Waltham", name="Waltham", kind="town"),
        city("lowell", LOWELL, "Lowell", name="Lowell", kind="town"),
        city("tokyo", TOKYO, "Tokyo", name="Tokyo", kind="city"),
        city("yokohama", YOKOHAMA, "Yokohama", name="Yokohama", kind="port"),
        march("routelm", "Liverpool and Manchester Railway, 1830", chain([LIVERPOOL, MANCHESTER]), route_kind="road"),
        march("rltokyo", "Tokyo-Yokohama railway, 1872", chain([TOKYO, YOKOHAMA]), route_kind="road"),
        region("britcore", "extent", "Mechanised districts of Britain", hull(CROMFORD, MANCHESTER, km=30), side="gb"),
        region("belgiumind", "extent", "Walloon industrial belt", hull(SERAING, CHARLEROI, km=12), side="be"),
        region("germanyind", "extent", "The Ruhr", hull(DUISBURG, ESSEN, DORTMUND, km=20), side="de"),
        region("neus", "extent", "New England mill valleys", hull(PAWTUCKET, BEVERLY, km=20), side="us"),
        region("midwest", "extent", "Steam industry in the Midwest", hull(CLEVELAND, CHICAGO, km=40), side="us"),
    ]
    return st.doc(
        schema=3, slug="industrial-revolution", kind="diffusion",
        entity={"name": "Industrial Revolution", "wikidata": "Q2269"},
        title="The Industrial Revolution spreads from Britain, 1760-1900", date_label="1760-1900", year=1760,
        period={"start": {"year": 1760}, "end": {"year": 1900}},
        camera={"center": [-20.0, 48.0], "zoom": 2.6},
        intro="""Around 1760 Great Britain began to move from hand production to machines, new ways of making iron and chemicals, water and steam power, and the factory. The change spread, unevenly, to continental Europe and the United States by about 1840 and to Japan from about 1870. This story follows that spread: the English cotton and coal districts, the passage of Samuel Slater to Rhode Island, the Walloon coalfield, the German railways and Ruhr, the American system of manufacturing and the Meiji state's drive to catch up. Historians still debate when the revolution began and ended and how fast it moved, so each country's extent is a reconstructed reach rather than a fixed border.""",
        outcome="By 1900 mechanised industry had taken root in Britain, Belgium, Germany, the United States and Japan; the United States had risen to be the world's leading industrial nation, and Germany dominated the world's chemical industry.",
        uncertainty="""The extent areas for each country are reconstructed hulls around named centres, not measured borders, and the dates of each step are approximate bands. Slater's route across the Atlantic is not reconstructed, only his mill at Pawtucket: the story fixes only his leaving for New York in 1789 and his founding of Slater Mill in 1793. This story follows John Cockerill only at Seraing, where his works integrated all stages of production as early as 1825, and does not date his move from England. Which countries count as industrialised and when is disputed: continental industrialisation started in Belgium and France, but most French historians argue that France went through no clear take-off, so no extent is reconstructed for France. Historians debate the precise start and end of the revolution: one dating, given without a named source, is 1760-1820, while the revolution had spread to continental Europe and the United States by about 1840 and began in Japan about 1870.""",
        legend=[{"swatch": "#b45309", "label": "Area of mechanised industry (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Route", "style": "line"}],
        sources=[{"title": "Industrial Revolution, Wikipedia", "url": "https://en.wikipedia.org/wiki/Industrial_Revolution", "kind": "web"},
                 {"title": "Boulton & Watt, Wikipedia", "url": "https://en.wikipedia.org/wiki/Boulton_%26_Watt", "kind": "web"},
                 {"title": "Lowell, Massachusetts, Wikipedia", "url": "https://en.wikipedia.org/wiki/Lowell,_Massachusetts", "kind": "web"},
                 {"title": "Rail transport in Japan, Wikipedia", "url": "https://en.wikipedia.org/wiki/Rail_transport_in_Japan", "kind": "web"}],
        sides=[{"id": "gb", "name": "Britain", "color": "#b45309", "polity": {"name": BRIT[0], "wikidata": BRIT[1]}},
               {"id": "be", "name": "Belgium", "color": "#ca8a04", "polity": {"name": BEL[0], "wikidata": BEL[1]}},
               {"id": "de", "name": "Germany", "color": "#475569", "polity": {"name": GER[0], "wikidata": GER[1]}},
               {"id": "us", "name": "United States", "color": "#1d4ed8", "polity": {"name": USA[0], "wikidata": USA[1]}},
               {"id": "jp", "name": "Japan", "color": "#be123c", "polity": {"name": JAP[0], "wikidata": JAP[1]}}],
        units=[{"id": "slater", "side": "us", "kind": "expedition", "label": "Samuel Slater"},
               {"id": "cockerill", "side": "be", "kind": "expedition", "label": "John Cockerill"}],
        features=features,
    )
