"""Chocolate: cacao from the Andes to Mesoamerica, Spain, Europe and West Africa, 3300 BC to 1977 — map story builder (schema 3, diffusion).
Sources: Wikipedia articles Chocolate, History of chocolate, Cocoa bean, Tetteh Quarshie, Daniel Peter, Menier Chocolate, Cadbury (read through brief/research).
Anchors: city and region points from Wikidata/OSM (places); Santa Ana-La Florida from OSM.
Reconstructed: every route (overland, coastal and Atlantic), every spread region, the sites of Olmec and Honduran finds, and the unit movements."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

SALF = (-79.13, -4.64)        # Santa Ana-La Florida (OSM archaeological site)
GUAYAQUIL = (-79.88, -2.19)
PANAMA = (-79.5, 8.95)        # isthmus waypoint (conjectural)
HONDURAS = (-87.9, 15.5)      # Ulúa valley area, 'Puerto Escondido' finds (conjectural)
TAPACHULA = (-92.32, 14.93)   # Soconusco
SANLORENZO = (-94.76, 17.76)
TENOCH = (-99.13, 19.43)      # Mexico City / Tenochtitlan
VERACRUZ = (-96.13, 19.18)
MERIDA = (-89.62, 20.97)
COBAN = (-90.38, 15.47)
GULFHOND = (-88.2, 15.9)
SEVILLE = (-5.99, 37.39)
SANLUCAR = (-6.35, 36.78)
MADRID = (-3.70, 40.42)
BARCELONA = (2.17, 41.39)
LISBON = (-9.14, 38.72)
PORTO = (-8.61, 41.15)
BAYONNE = (-1.47, 43.49)
PARIS = (2.35, 48.86)
LYON = (4.83, 45.76)
CALAIS = (1.86, 50.95)
LONDON = (-0.12, 51.51)
BRISTOL = (-2.59, 51.45)
BIRMINGHAM = (-1.90, 52.48)
GENOA = (8.93, 44.41)
FLORENCE = (11.25, 43.77)
ROME = (12.50, 41.90)
AMSTERDAM = (4.90, 52.37)
VEVEY = (6.84, 46.46)
CARACAS = (-66.90, 10.50)
LAGUAIRA = (-66.93, 10.60)
CUMANA = (-64.18, 10.46)
MARACAIBO = (-71.64, 10.65)
MANILA = (120.98, 14.60)
SAOTOME = (6.73, 0.34)
PRINCIPE = (7.40, 1.62)
BAHIA = (-38.5, -12.97)
FERNANDO = (8.70, 3.55)
ACCRA = (-0.20, 5.55)
KUMASI = (-1.62, 6.69)
ABIDJAN = (-4.02, 5.35)
SOMEWHERE_YAM = (-5.28, 6.82)
HERSHEY = (-76.65, 40.29)
NOISIEL = (2.62, 48.85)
JAMAICA = (-77.3, 18.1)
TRINIDAD = (-61.2, 10.5)

ANDES_LEG = [SALF, (-80.2, -1.5), PANAMA, (-83.5, 11.0), HONDURAS, (-90.0, 14.6), TAPACHULA]
TRIB_LEG = [TAPACHULA, (-94.2, 16.3), (-96.5, 17.6), (-98.0, 18.8), TENOCH]
ATL_OUT = [GULFHOND, (-86.0, 21.9), (-84.6, 23.3), (-81.0, 23.8), (-65.0, 31.0), (-40.0, 36.0), (-15.0, 36.8), SANLUCAR]
VEN_LEG = [LAGUAIRA, (-66.5, 12.8), (-61.0, 19.5), (-50.0, 28.0), (-40.0, 36.0)]
EURO_LEG1 = [SEVILLE, MADRID]
EURO_LEG2 = [MADRID, BAYONNE, PARIS]
EURO_LEG3 = [PARIS, CALAIS, LONDON]
AFR_LEG1 = [BAHIA, (-20.0, -8.0), (-5.0, -3.0), (3.0, 0.0), SAOTOME]
AFR_LEG2 = [FERNANDO, (4.0, 3.8), (0.5, 4.8), ACCRA]
AFR_LEG3 = [ACCRA, (-0.3, 5.2), (-2.1, 4.5), (-3.0, 4.2), (-7.6, 4.0), (-12.0, 6.0), (-14.5, 9.0), (-17.8, 11.5), (-18.2, 15.0), (-20.0, 25.0), (-19.0, 30.0),
            (-13.0, 36.0), (-9.4, 43.2), (-5.1, 48.6), (-1.0, 50.3), (1.0, 50.75), (1.6, 51.1), (1.65, 51.4), (1.2, 51.5)]
ACAPULCO = (-99.88, 16.84)    # New Spain's Pacific port (waypoint, not named in the sources)
GUAY_LEG = [GUAYAQUIL, (-80.2, -2.8), (-81.5, -2.0), (-84.0, 4.0), (-90.0, 11.0), (-95.0, 14.5), (-98.5, 15.9), (-99.95, 16.6), ACAPULCO]
VEN_EURO = VEN_LEG + [(-15.0, 36.8), SANLUCAR]
CARIB = merge_rings(hull((-61.4, 10.6), (-61.1, 10.2), km=40), hull((-78.0, 18.3), (-76.6, 18.0), km=50))

CHOC = ("Chocolate", "Q195")
MAYO = ("Mayo-Chinchipe", "Q58216521")
OLMEC = ("Olmec", "Q135364")
MAYA = ("Maya civilization", "Q28567")
AZTEC = ("Aztec Empire", "Q2608489")
SPAINEMP = ("Spanish Empire", "Q80702")
SPAIN = ("Kingdom of Spain", "Q3399982")
HABSPAIN = ("Habsburg Spain", "Q600093")
FRANCE = ("Kingdom of France", "Q70972")
PORTUGAL = ("Kingdom of Portugal", "Q45670")
DUTCH = ("Netherlands", None)
GHANA = ("Gold Coast Colony", "Q503623")


def build() -> dict:
    st = Story()

    st.step("domestication", "A tree tamed in south-east Ecuador", "about 3300 BC",
        """The oldest sign of cacao farming sits at Santa Ana-La Florida, in the south-east of what is now Ecuador. The Mayo-Chinchipe people there kept the tree about 5,300 years before the present, long before anyone in Mesoamerica did. The wild tree grows in the Amazon basin and the Andean foothills, and its natural range may once have been wider. Chocolate as a drink is still far in the future: evidence suggests the sweet pulp, not the bean, first drew people to the plant, and no one knows when a drink that was truly chocolate began.""",
        date=when(-3300), camera={"center": [-80.0, 0.0], "zoom": 5.0},
        entities=[ent(*CHOC, role="the subject"), ent(*MAYO, role="first cacao growers")])
    st.state("salf", active=True)
    st.put("beans", at=list(SALF))

    st.step("north", "Cacao reaches Mesoamerica", "1900 to 1400 BC",
        """Carried by people, the domesticated tree spread along the Pacific coast of South America, and cacao was domesticated in Central America roughly 1,500 years after the Ecuadorian start. On the Pacific coast of Chiapas the Mokayan were drinking bitter, frothy cacao by 1900 BC. Pre-Olmec peoples on the Gulf coast of Veracruz prepared it by 1750 BC, and pottery residue from a site called Puerto Escondido in Honduras shows cacao products there between 1500 and 1400 BC.""",
        date=when(-1900, end=(-1400,)), camera={"center": [-86.0, 8.0], "zoom": 3.6},
        entities=[ent(*CHOC, role="the subject")])
    st.state("randes", active=True, line=chain(ANDES_LEG))
    st.state("soconusco", active=True)
    st.put("beans", start=list(SALF), at=list(TAPACHULA), move="migrate", via=ANDES_LEG[1:-1])
    conj(st)

    st.step("olmecmaya", "Olmec drinkers, Maya currency", "1400 to 400 BC",
        """In Veracruz and Tabasco, home of the earliest major Mesoamerican civilization, there is evidence that the Olmec fermented the sweet pulp round the beans into an alcoholic drink, and large vessels suggest cacao at mass gatherings. By 600 BC the Maya were taking chocolate at ceremonies, feasts and weddings, and by 400 BC at the latest beans served as money. Much of the cacao the Maya drank came from Chontalpa in Tabasco, since Yucatan is a hard place to grow it.""",
        date=when(-1400, end=(-400,)), camera={"center": [-92.0, 17.5], "zoom": 5.0},
        entities=[ent(*OLMEC, role="early users"), ent(*MAYA, role="ceremony and currency"), ent("Mesoamerica", "Q13703", role="the culture area")])
    st.state("meso", active=True, state="infected", area=hull(TAPACHULA, SANLORENZO, MERIDA, km=90))
    st.state("sanlorenzo", active=True)
    st.state("merida", active=True)

    st.step("aztec", "Tribute and a gift of the gods", "15th century to 1519",
        """The Aztecs prized chocolate as a luxury for rulers, lords, nobles and long-distance traders, and offered it to the gods. Frost stops cacao growing on the central plateau, so the beans came from far off, mostly from Soconusco, a region they conquered for its cacao. Its conquered people had to pay tribute in cacao, and the beans also served as money. The drink was bitter, flavoured with vanilla, earflower or chili, and capped with foam made by pouring it from a height. Soldiers on campaign carried it as pellets or wafers.""",
        date=when(1428, end=(1519,)), camera={"center": [-94.5, 17.0], "zoom": 5.2},
        entities=[ent(*AZTEC, role="took cacao as tribute", show=True)])
    st.state("rtrib", active=True, line=chain(TRIB_LEG))
    st.state("tenoch", active=True)
    st.state("meso", state="peak")
    st.hide("beans")
    st.put("tribute", start=list(TAPACHULA), at=list(TENOCH), move="trade", via=TRIB_LEG[1:-1])
    conj(st)

    st.step("canoe", "Spaniards meet the beans", "1502 to 1524",
        """On 15 August 1502, near an island in the Gulf of Honduras, men of Columbus's fourth voyage came upon a Maya trading canoe and noted how the crew reacted when some beans were dropped. They saw value but did not know what the beans were. Hernan Cortes may have been the first European to see chocolate in use, at Moctezuma's court in 1520. Cortes and his native allies defeated the Aztec Empire in 1521, and by 1524 the Spanish held central Mexico and pressed cacao production under forced labour.""",
        date=when(1502, 8, end=(1524,)), camera={"center": [-92.0, 18.0], "zoom": 4.4},
        entities=[ent(*SPAINEMP, role="the conquerors", show=True), ent("Hernan Cortes", "Q7326", role="conqueror"), ent("Moctezuma II", "Q141791", role="ruler whose court served chocolate"), ent(*AZTEC, role="conquered 1521")])
    st.state("gulfhond", active=True)
    st.state("tenoch", state="captured", by="spain")
    st.note(GULFHOND, "Maya canoe met, 15 Aug 1502", "event")

    st.step("shift", "Production moves south and east", "1525 to 1630",
        """Disease and violence cut the native population of Mexico in the 16th century and cacao output fell with it. Planters answered by growing more on the Guayaquil coast of Ecuador and in Venezuela, using enslaved Africans; this was the hardier Forastero type, judged drier and more bitter than Mesoamerican Criollo. The Spanish also carried the tree into the Caribbean about 1525, and it spread from Trinidad to Jamaica. Cheap Guayaquil beans flooded Mexico in the early 1600s, and bans on them around 1630 were evaded by smugglers.""",
        date=when(1525, end=(1630,)), camera={"center": [-80.0, 8.0], "zoom": 3.4},
        entities=[ent(*SPAINEMP, role="ruled the producing colonies", show=True)])
    st.state("tenoch", active=False)
    st.state("guayaquil", active=True)
    st.state("caracas", active=True)
    st.state("rguay", active=True, line=chain(GUAY_LEG))
    st.state("guayext", active=True, state="infected", area=hull(GUAYAQUIL, (-79.8, -0.8), km=60))
    st.state("venext", active=True, state="infected", area=hull(CARACAS, CUMANA, MARACAIBO, km=50))
    st.state("carib", active=True, state="infected", area=CARIB)
    st.hide("tribute")
    st.put("shipguay", start=list(GUAYAQUIL), at=list(ACAPULCO), move="trade", via=GUAY_LEG[1:-1])
    conj(st)

    st.step("court", "Maya nobles at the Spanish court", "1544 to 1585",
        """The earliest documented arrival of chocolate in Spain is 1544, when Dominican friars brought Q'eqchi' Maya nobles to the Spanish court. There is no evidence Cortes introduced it, and the first official shipment of cacao to Europe is recorded only in 1585. Spain first valued chocolate as medicine, and royal physician Francisco Hernandez wrote of its cures. Spaniards in the colonies learned to sweeten it, spice it with familiar flavours and serve it warm. By the 17th century Madrid held about 700,000 pounds of cacao in store.""",
        date=when(1544, end=(1585,)), camera={"center": [-40.0, 30.0], "zoom": 2.9},
        entities=[ent(*HABSPAIN, role="first European taker", show=True), ent(*SPAINEMP, role="carried the beans")])
    st.hide("shipguay")
    st.state("ratl", active=True, line=chain(ATL_OUT))
    st.state("seville", active=True)
    st.state("madrid", active=True)
    st.state("reuro", active=True, line=chain(EURO_LEG1))
    st.state("spainext", active=True, state="infected", area=hull(SEVILLE, MADRID, BARCELONA, km=70))
    st.put("friars", start=list(GULFHOND), at=list(SEVILLE), move="sail", via=ATL_OUT[1:])
    conj(st)

    st.step("europe", "From Spain across Catholic Europe", "17th century",
        """From Spain chocolate went to Portugal, to Italy in the 17th century and on from there, carried along by missionaries and religious orders and by cosmopolitanism. A long argument ran from the late 16th to the early 18th century over whether chocolate broke the fast, and several popes judged that it did not. Most of the cacao came from Venezuela. By the 1670s French aristocratic women drank it widely, and the silver chocolate pot was a French invention. A Paris physician's 1684 thesis settled its medical standing.""",
        date=when(1600, end=(1684,)), camera={"center": [2.0, 44.0], "zoom": 4.3},
        entities=[ent(*HABSPAIN, role="source of the habit", show=True), ent(*FRANCE, role="took to chocolate", show=True), ent(*PORTUGAL, role="early receiver", show=True), ent("Catholic Church", "Q9592", role="orders spread it; fast debate")])
    st.state("reuro", line=chain(EURO_LEG1, EURO_LEG2))
    st.hide("friars")
    st.state("rven", active=True, line=chain(VEN_EURO))
    st.put("shipven", start=list(LAGUAIRA), at=list(SANLUCAR), move="trade", via=VEN_EURO[1:-1])
    conj(st)
    st.state("lisbon", active=True)
    st.state("paris", active=True)
    st.state("portext", active=True, state="infected", area=hull(LISBON, PORTO, km=40))
    st.state("italyext", active=True, state="infected", area=hull(GENOA, FLORENCE, ROME, km=50))
    st.state("franceext", active=True, state="infected", area=hull(BAYONNE, PARIS, LYON, km=60))
    st.put("pot", start=list(MADRID), at=list(PARIS), move="trade", via=[list(BAYONNE)])
    conj(st)

    st.step("england", "Coffee houses, Jamaica and the Navy", "1655 to 1700",
        """Chocolate came to England from France about 1657, alongside tea and coffee, and met a backlash on medical grounds. Cocoa came from Jamaica, which the British took from Spain in 1655. In England it was a plain commercial product sold in coffee houses to anyone who could pay, and by the end of the century the Royal Navy had to include it in rations. From England it passed to the North American colonies by the late 1600s. In the Philippines the Spanish had made it a drink of the elite.""",
        date=when(1655, end=(1700,)), camera={"center": [-20.0, 40.0], "zoom": 3.0},
        entities=[ent("Kingdom of England", "Q179876", role="coffee-house chocolate", show=True), ent(*SPAINEMP, role="held the Philippines", show=True)])
    st.state("reuro", line=chain(EURO_LEG1, EURO_LEG2, EURO_LEG3))
    st.hide("shipven")
    st.state("london", active=True)
    st.state("engext", active=True, state="infected", area=hull(LONDON, BRISTOL, km=40))
    st.put("pot", at=list(LONDON), move="trade", via=[list(CALAIS)])
    conj(st)

    st.step("elite", "A Catholic, aristocratic drink", "18th century",
        """In the 1700s chocolate was thought southern European, aristocratic and Catholic, set against bourgeois coffee and proletarian alcohol, and it was still made much as Native Americans had made it. Drinking chocolate meant grated chocolate mixed with hot water, milk or wine, sometimes sugared and spiced, then frothed. It was also eaten as bars, pastilles, ices and in dishes. Linnaeus named the tree Theobroma, food of the gods, in 1753, and Charles III expelled the Jesuits, big importers and drinkers in Spain, in 1767.""",
        date=when(1753, end=(1767,)), camera={"center": [-5.0, 42.0], "zoom": 4.2},
        entities=[ent(*SPAIN, role="Jesuits expelled 1767", show=True)])
    st.hide("pot")

    st.step("industry", "Presses, bars and Quaker firms", "1819 to 1879",
        """The 19th century turned a drink into a food. Switzerland's first chocolate factory opened in 1819 and Philippe Suchard followed in 1826. In 1828 Coenraad van Houten patented a press that split cocoa butter from the liquor, the basis of cheap cocoa powder, and in 1830 Menier's mill at Noisiel became France's first mechanized cocoa-powder factory. Fry's is credited with eating chocolate in Britain in 1847. Quaker firms Fry's, Cadbury and Rowntree's saw chocolate as an alternative to alcohol, and Cadbury opened Bournville in 1879. Daniel Peter of Vevey is credited with milk chocolate in 1875 or 1876.""",
        date=when(1819, end=(1879,)), camera={"center": [3.0, 48.0], "zoom": 4.5},
        entities=[ent("Coenraad Johannes van Houten", "Q906203", role="cocoa press patent 1828"), ent("Philippe Suchard", "Q124040", role="Swiss factory 1826"), ent(*DUTCH, role="Dutch process cocoa"), ent("Daniel Peter", "Q118173", role="milk chocolate, Vevey")])
    st.state("amsterdam", active=True)
    st.state("vevey", active=True)
    st.state("bournville", active=True)
    st.state("noisiel", active=True)
    st.state("indext", active=True, state="peak", area=hull(BIRMINGHAM, BRISTOL, AMSTERDAM, NOISIEL, VEVEY, km=60))

    st.step("africasaotome", "Cacao crosses the South Atlantic", "1824 to 1905",
        """After Portugal's colonies in South America gained independence, the Portuguese began commercial cacao growing in West Africa. They brought the crop from Brazil to Sao Tome in 1824 and recreated the slave plantation system there. When Portugal outlawed slavery in 1869, under heavy international pressure, production was kept up with a captive workforce created through "legal trickery". Cultivation soon spread across Africa, and Sao Tome and Principe became the largest producer in 1905.""",
        date=when(1824, end=(1905,)), camera={"center": [-15.5, -4.0], "zoom": 2.9},
        entities=[ent(*PORTUGAL, role="planted the crop", show=True)])
    st.state("saotome", active=True)
    st.state("rafr1", active=True, line=chain(AFR_LEG1))
    st.state("stpext", active=True, state="infected", area=hull(SAOTOME, PRINCIPE, km=40))
    st.put("shipafr", start=list(BAHIA), at=list(SAOTOME), move="sail", via=AFR_LEG1[1:-1])
    conj(st)

    st.step("goldcoast", "Quarshie and the Gold Coast", "1870 to 1911",
        """Tetteh Quarshie, a Ghanaian agriculturalist, is credited with bringing cocoa to the Gold Coast: he went to Fernando Po (now Bioko) in 1870, came home in 1876 with beans and planted them at Mampong in 1879, and other farmers soon followed. A 1908 report by a Cadbury agent called conditions in the Portuguese cacao colonies de facto slavery, and in 1909 Fry's, Cadbury and Rowntree's boycotted them. Cadbury moved its buying to the Gold Coast, which became the largest producer in 1911 and kept that rank until 1977.""",
        date=when(1870, end=(1911,)), camera={"center": [2.5, 5.0], "zoom": 5.0},
        entities=[ent(*GHANA, role="became the top producer", show=True), ent("Cadbury", "Q6677525", role="boycott and sourcing shift"), ent("Tetteh Quarshie", "Q2406883", role="credited with Gold Coast cocoa")])
    st.state("fernando", active=True)
    st.state("accra", active=True)
    st.state("rafr2", active=True, line=chain(AFR_LEG2))
    st.state("gcext", active=True, state="infected", area=hull(ACCRA, KUMASI, km=60))
    st.hide("shipafr")
    st.put("quarshie", start=list(FERNANDO), at=list(ACCRA), move="sail", via=AFR_LEG2[1:-1])
    conj(st)

    st.step("massmarket", "A mass market in the West", "1879 to 1914",
        """From 1880 to 1914 chocolate became a mass-market food in Western nations, though its sales stayed largely there. US consumption rose 414 percent between 1896 and 1909 and English consumption quadrupled from 1880 to 1902. Rodolphe Lindt invented conching in 1879, giving the smooth bar, and Hershey bars went on sale in 1900. Cadbury launched Dairy Milk in 1905. Prices fell sharply in the 1890s and 1900s as growing moved from the Americas to Asia and Africa. Eating chocolate overtook drinking in the early 1900s.""",
        date=when(1879, end=(1914,)), camera={"center": [-30.0, 40.0], "zoom": 2.6},
        entities=[ent("The Hershey Company", "Q1056637", role="mass-made milk chocolate"), ent("Cadbury", "Q6677525", role="Dairy Milk 1905")])
    st.hide("quarshie")
    st.state("hershey", active=True)
    st.state("rafr3", active=True, line=chain(AFR_LEG3))
    st.put("cocoaship", start=list(ACCRA), at=[1.2, 51.5], move="trade", via=AFR_LEG3[1:-1])
    conj(st)

    st.step("ivorycoast", "West Africa takes the crown", "1911 to 1977",
        """The growth of the West African crop was driven by colonial pressure and a European market. The Gold Coast, today Ghana, led from 1911 until the Ivory Coast overtook it in 1977. Slave labour among African cacao growers drew public attention again in the early 21st century. Beans from a tree that grows naturally only within about 20 degrees of the equator now come mostly from West Africa, while the biggest market for chocolate stays in the West.""",
        date=when(1911, end=(1977,)), camera={"center": [-5.0, 8.0], "zoom": 4.6},
        entities=[ent("Ivory Coast", "Q1008", role="top producer from 1977", show=True), ent(*GHANA, role="top producer from 1911"), ent("Ghana", "Q117", role="top producer until 1977")])
    st.hide("cocoaship")
    st.state("abidjan", active=True)
    st.state("ciext", active=True, state="peak", area=hull(ABIDJAN, SOMEWHERE_YAM, km=70))
    st.state("gcext", state="peak")

    features = [
        city("salf", SALF, "Santa Ana-La Florida", name="Santa Ana-La Florida", kind="site"),
        city("soconusco", TAPACHULA, "Soconusco", name="Soconusco", qid="Q2269745", kind="site"),
        city("sanlorenzo", SANLORENZO, "San Lorenzo (Olmec)", name="San Lorenzo Tenochtitlan", kind="site"),
        city("merida", MERIDA, "Yucatan", name="Yucatan", kind="site"),
        city("tenoch", TENOCH, "Tenochtitlan", name="Tenochtitlan", qid="Q13695", kind="city"),
        city("gulfhond", GULFHOND, "Gulf of Honduras", name="Gulf of Honduras", kind="site"),
        city("guayaquil", GUAYAQUIL, "Guayaquil", name="Guayaquil", qid="Q43509", kind="port"),
        city("caracas", CARACAS, "Caracas coast", name="Caracas", qid="Q1533", kind="city"),
        city("seville", SEVILLE, "Seville", name="Seville", qid="Q8717", kind="port"),
        city("madrid", MADRID, "Madrid", name="Madrid", qid="Q2807", kind="city"),
        city("lisbon", LISBON, "Lisbon", name="Lisbon", kind="port"),
        city("paris", PARIS, "Paris", name="Paris", kind="city"),
        city("london", LONDON, "London", name="London", qid="Q84", kind="port"),
        city("amsterdam", AMSTERDAM, "Amsterdam", name="Amsterdam", qid="Q727", kind="port"),
        city("vevey", VEVEY, "Vevey", name="Vevey", qid="Q68160", kind="town"),
        city("bournville", (-1.93, 52.43), "Bournville", name="Bournville", qid="Q4950318", kind="town"),
        city("noisiel", NOISIEL, "Noisiel", name="Noisiel", kind="town"),
        city("saotome", SAOTOME, "Sao Tome", name="Sao Tome", qid="Q3932", kind="port"),
        city("fernando", FERNANDO, "Fernando Po (Bioko)", kind="port"),
        city("accra", ACCRA, "Accra", name="Accra", kind="port"),
        city("hershey", HERSHEY, "Hershey", name="Hershey, Pennsylvania", qid="Q868666", kind="town"),
        city("abidjan", ABIDJAN, "Abidjan", name="Abidjan", kind="port"),
        march("randes", "Cacao north from Ecuador (reconstructed)", chain(ANDES_LEG), route_kind="migration"),
        march("rtrib", "Soconusco tribute road (reconstructed)", chain(TRIB_LEG), route_kind="trade"),
        march("rguay", "Guayaquil beans to New Spain (reconstructed)", sea_chain(GUAY_LEG), route_kind="trade"),
        march("rven", "Venezuelan beans to Spain (reconstructed)", sea_chain(VEN_EURO), route_kind="trade"),
        march("ratl", "Gulf of Honduras to Seville (reconstructed)", sea_chain(ATL_OUT), route_kind="voyage"),
        march("reuro", "Spain, France, England (reconstructed)", chain(EURO_LEG1), route_kind="trade"),
        march("rafr1", "Brazil to Sao Tome (reconstructed)", sea_chain(AFR_LEG1), route_kind="voyage"),
        march("rafr2", "Fernando Po to the Gold Coast (reconstructed)", sea_chain(AFR_LEG2), route_kind="voyage"),
        march("rafr3", "West African cocoa to Europe (reconstructed)", sea_chain(AFR_LEG3), route_kind="trade"),
        region("meso", "extent", "Where Mesoamericans drank cacao", hull(TAPACHULA, SANLORENZO, MERIDA, km=90), side="meso"),
        region("guayext", "spread", "Guayaquil plantations", hull(GUAYAQUIL, (-79.8, -0.8), km=60), side="spain"),
        region("venext", "spread", "Venezuelan coast", hull(CARACAS, CUMANA, MARACAIBO, km=50), side="spain"),
        region("carib", "spread", "Trinidad and Jamaica", CARIB, side="spain"),
        region("spainext", "spread", "Spain", hull(SEVILLE, MADRID, BARCELONA, km=70), side="europe"),
        region("portext", "spread", "Portugal", hull(LISBON, PORTO, km=40), side="europe"),
        region("italyext", "spread", "Italy", hull(GENOA, FLORENCE, ROME, km=50), side="europe"),
        region("franceext", "spread", "France", hull(BAYONNE, PARIS, LYON, km=60), side="europe"),
        region("engext", "spread", "England", hull(LONDON, BRISTOL, km=40), side="europe"),
        region("indext", "extent", "Factory centres", hull(BIRMINGHAM, BRISTOL, AMSTERDAM, NOISIEL, VEVEY, km=60), side="europe"),
        region("stpext", "spread", "Sao Tome and Principe", hull(SAOTOME, PRINCIPE, km=40), side="africa"),
        region("gcext", "spread", "Gold Coast cocoa belt", hull(ACCRA, KUMASI, km=60), side="africa"),
        region("ciext", "spread", "Ivory Coast cocoa belt", hull(ABIDJAN, SOMEWHERE_YAM, km=70), side="africa"),
    ]
    return st.doc(
        schema=3, slug="chocolate", kind="diffusion",
        entity={"name": "Chocolate", "wikidata": "Q195"},
        title="Chocolate: cacao from Ecuador to the world, 3300 BC to 1977",
        date_label="3300 BC to 1977", year=-3300,
        period={"start": {"year": -3300}, "end": {"year": 1977}},
        camera={"center": [-30.0, 25.0], "zoom": 2.3},
        intro="""Chocolate began as a tree of the Amazon. The Mayo-Chinchipe of south-east Ecuador were growing cacao some 5,300 years ago, and the crop moved north into Mesoamerica, where the Olmec, Maya and Aztecs drank it and its beans served in ceremonies, as tribute and as money. Spain met it in the early 16th century, shifted production to Ecuador and Venezuela, and from 1544 the habit reached its court and spread on to Portugal, Italy, France and England. The 19th century added presses, milk and machinery. Portuguese planters took the crop to Sao Tome, the Ghanaian Tetteh Quarshie is credited with bringing it to the Gold Coast, and West Africa took the lead: the Gold Coast led world production from 1911 and the Ivory Coast from 1977.""",
        outcome="""A forest tree of the Americas became a global food, now grown mostly in West Africa and eaten most in the West.""",
        uncertainty="""Every route here is reconstructed: the Ecuador to Soconusco path, the Soconusco tribute road, the Guayaquil run to New Spain (Acapulco is only an assumed end), the Atlantic voyages and the road through Spain and France. Only finds and dates are known, not tracks. Accounts disagree on Puerto Escondido: one puts it in Honduras with cacao at 1500 to 1400 BC, another calls it a Mexican city with finds from 1851 to 1045 BC. The Honduran site is placed in the Ulua valley as a guess, and the San Lorenzo point is the Olmec site, not proof of the first drink. All spread regions are rough hulls round named places. The first-use date is rounded from 5,300 years before the present. How the 1544 delegation travelled is not recorded. Quarshie's credit was questioned under Governor Guggisberg (1919 to 1927): the judge William Brandford Griffith claimed it for his father, Governor Griffith, Basel missionaries recorded their own trials, and the historian Akosua Larbi says Rev. Haas first brought cocoa from Brazil and that missionaries grew it between 1851 and the 1880s. Ghana is also described as the largest exporter from 1910 to 1980, against the largest producer from 1911 to 1977 given here. Fry's is credited with introducing eating chocolate to Britain in 1847, but John Cadbury began selling chocolate for eating in 1842, perhaps the first in Britain. Seville, Amsterdam, Caracas, Bahia, Accra and Abidjan are markers for the named countries and regions, not recorded sites.""",
        legend=[{"swatch": "#7c4a1e", "label": "Cacao route (reconstructed)", "style": "line"},
                {"swatch": "#c28a3a", "label": "Area where cacao spread", "style": "fill"},
                {"swatch": "#2f6f4f", "label": "West African growing belt", "style": "fill"}],
        sources=[{"title": "Chocolate - Wikipedia", "url": "https://en.wikipedia.org/wiki/Chocolate", "kind": "web"},
                 {"title": "History of chocolate - Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_chocolate", "kind": "web"},
                 {"title": "Cocoa bean - Wikipedia", "url": "https://en.wikipedia.org/wiki/Cocoa_bean", "kind": "web"},
                 {"title": "Tetteh Quarshie - Wikipedia", "url": "https://en.wikipedia.org/wiki/Tetteh_Quarshie", "kind": "web"},
                 {"title": "Daniel Peter - Wikipedia", "url": "https://en.wikipedia.org/wiki/Daniel_Peter", "kind": "web"},
                 {"title": "Menier Chocolate - Wikipedia", "url": "https://en.wikipedia.org/wiki/Menier_Chocolate", "kind": "web"},
                 {"title": "Cadbury - Wikipedia", "url": "https://en.wikipedia.org/wiki/Cadbury", "kind": "web"},
                 {"title": "The Hershey Company - Wikipedia", "url": "https://en.wikipedia.org/wiki/The_Hershey_Company", "kind": "web"}],
        sides=[{"id": "meso", "name": "Mesoamerican peoples", "color": "#7c4a1e"},
               {"id": "spain", "name": "Spanish colonies", "color": "#b91c1c", "polity": {"name": "Spanish Empire", "wikidata": "Q80702"}},
               {"id": "europe", "name": "European consumers and makers", "color": "#1d4ed8"},
               {"id": "africa", "name": "West African growers", "color": "#2f6f4f"}],
        units=[{"id": "beans", "side": "meso", "kind": "caravan", "label": "Cacao moving north"},
               {"id": "tribute", "side": "meso", "kind": "caravan", "label": "Soconusco tribute beans"},
               {"id": "shipguay", "side": "spain", "kind": "merchant_ship", "label": "Guayaquil cacao ship"},
               {"id": "shipven", "side": "spain", "kind": "merchant_ship", "label": "Venezuelan cacao ship"},
               {"id": "friars", "side": "spain", "kind": "expedition", "label": "Friars with Maya nobles"},
               {"id": "pot", "side": "europe", "kind": "caravan", "label": "Chocolate spreading by road"},
               {"id": "shipafr", "side": "africa", "kind": "merchant_ship", "label": "Brazilian cacao to Sao Tome"},
               {"id": "quarshie", "side": "africa", "kind": "group", "label": "Tetteh Quarshie"},
               {"id": "cocoaship", "side": "africa", "kind": "merchant_ship", "label": "Cocoa for Europe"}],
        features=features,
    )
