"""The potato from the Andes to Europe, China and India, 1530-2000 — map story builder (schema 3, diffusion).
Sources: the Wikipedia articles Potato, History of the potato, Great Famine (Ireland), Antoine-Augustin Parmentier,
Potato production in China, Columbian exchange, Spanish conquest of the Inca Empire, Lima, Seville, Ming dynasty,
read through `brief` and `research`.
Anchors: city points from OSM/Wikidata through `places` (Lake Titicaca, Lima, Seville, Paris, Dublin ...).
Reconstructed (conjectural): the Atlantic crossing route, the Derry-New Hampshire line, every spread region,
the Chinese and South Asian areas."""
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

TITICACA = (-69.376, -15.760)
LIMA = (-77.031, -12.046)
CALLAO = (-77.15, -12.05)
SEVILLE = (-5.995, 37.389)
MADRID = (-3.704, 40.417)
LAS_PALMAS = (-15.43, 28.13)
PARIS = (2.348, 48.854)
ANTWERP = (4.400, 51.221)
COLOGNE = (6.96, 50.94)
STRASBOURG = (7.75, 48.58)
MILAN = (9.19, 45.46)
NANTES = (-1.55, 47.22)
LYON = (4.83, 45.76)
STUTTGART = (9.18, 48.78)
HAMBURG = (9.99, 53.55)
STETTIN = (14.55, 53.43)
BRESLAU = (17.04, 51.11)
BERLIN = (13.395, 52.517)
LONDON = (-0.128, 51.507)
LANCASHIRE = (-2.6, 53.8)
GALWAY = (-9.05, 53.27)
DUBLIN = (-6.261, 53.349)
CORK = (-8.473, 51.899)
DERRY = (-7.309, 54.997)
HIGHLANDS = (-5.0, 57.0)
NEW_HAMPSHIRE = (-71.5, 43.2)
FORT_ROSS = (-123.243, 38.514)
BEIJING = (116.391, 39.906)
HARBIN = (126.6, 45.8)
HOHHOT = (111.75, 40.84)
LANZHOU = (103.83, 36.06)
TAIYUAN = (112.55, 37.87)
CHENGDU = (104.07, 30.67)
KOLKATA = (88.364, 22.573)
DARJEELING = (88.26, 27.04)
SHIMLA = (77.17, 31.10)
SURAT = (72.83, 21.17)
AJMER = (74.64, 26.45)
CHIOE = (-73.9, -42.6)
ANCON = (-77.166, -11.768)

# Pacific leg offshore of Peru and Ecuador, east of the Azuero Peninsula into the Gulf of Panama;
# overland across the isthmus (the text's "across Panama"); out of the Caribbean by the Mona Passage;
# into Seville up the Guadalquivir.
VOY1 = [CALLAO, (-80.0, -9.0), (-81.9, -5.0), (-81.4, -1.0), (-80.5, 5.0), (-79.6, 7.6), (-79.52, 8.98), (-79.5, 9.7)]
VOY2 = [(-79.5, 9.7), (-68.4, 17.2), (-68.1, 18.9), (-45.0, 33.0), (-20.0, 37.5), (-9.0, 36.5), (-6.46, 36.8),
        (-6.37, 36.81), (-6.1, 37.15), SEVILLE]
LAND1 = [SEVILLE, MADRID, (-1.0, 43.0), PARIS]
EU_LINE = chain(LAND1, [PARIS, ANTWERP, COLOGNE])
IRISH_1719 = [DERRY, (-7.05, 55.13), (-6.97, 55.2), (-6.88, 55.28), (-7.5, 55.6), (-30.0, 52.0), (-55.0, 46.0),
              (-64.5, 42.6), (-70.6, 43.0), NEW_HAMPSHIRE]
# 1588-1715: Iberia, France to the Rhineland and northern Italy, Ireland and England, joined on land
EUROPE_1700 = merge_rings(hull(SEVILLE, MADRID, (-8.7, 42.2), (-1.0, 43.2), km=90),
                          hull((-1.0, 43.2), PARIS, ANTWERP, COLOGNE, STRASBOURG, MILAN, km=90),
                          hull(CORK, GALWAY, DUBLIN, LANCASHIRE, LONDON, km=80))
# after 1750: Ireland and England, northern France, the Low Countries and Germany to Prussia
EUROPE_1800 = merge_rings(hull(CORK, GALWAY, DERRY, LANCASHIRE, LONDON, km=80),
                          hull(NANTES, ANTWERP, HAMBURG, STETTIN, BRESLAU, STUTTGART, LYON, km=90))
# the main growing regions named by the source: North China and the south-west (Sichuan to northern Yunnan,
# kept inside the 10,000 km story radius)
CHINA_MAIN = merge_rings(hull(HARBIN, HOHHOT, LANZHOU, TAIYUAN, BEIJING, km=150),
                         hull(CHENGDU, (100.5, 27.0), (102.2, 26.2), (105.6, 29.4), km=80))

NAMES = {
    "potato": ("Potato", "Q10998"),
    "inca": ("Tawantinsuyu", "Q28573"),
    "spain": ("Spanish Empire", "Q80702"),
    "france": ("Kingdom of France", "Q70972"),
    "prussia": ("Kingdom of Prussia", "Q27306"),
    "uk": ("United Kingdom of Great Britain and Ireland", "Q174193"),
    "ming": ("Ming dynasty", "Q9903"),
    "qing": ("Qing dynasty", "Q8733"),
    "china": ("People's Republic of China", "Q148"),
}


def E(k, role, show=False):
    n, q = NAMES[k]
    return ent(n, q, role=role, show=show)


def build() -> dict:
    st = Story()

    st.step("andes", "Tubers of the high Andes", "About 1530",
            """Long before any ship crossed the Atlantic, farmers around Lake Titicaca, in what is now southern Peru and north-western Bolivia, had domesticated the potato from a wild species, about 7,000 to 10,000 years ago. The oldest tuber remains confirmed by archaeologists come from Ancón on the central Peruvian coast, about 2500 BC. In the 1530s the cultivated crop belonged to the Andes and to the Chiloé Archipelago of southern Chile, home of the form most widely grown today. The Incas still ate it commonly, though maize had gained ground on it.""",
            date=when(1530, end=(1532, 12)), camera={"center": [-74.0, -14.0], "zoom": 4.2},
            entities=[E("potato", "the crop"), E("inca", "Andean state of the day", show=True)])
    st.state("andes", active=True, state="founded", area=hull(TITICACA, LIMA, ANCON, km=120))
    st.state("titicaca", active=True)
    st.state("ancon", active=True)
    st.note(offset(TITICACA, east=150_000, north=-250_000), "Domesticated 7,000-10,000 years ago", "label")

    st.step("conquest", "The conquest opens the road", "1532-1537",
            """In 1532, 168 Spanish soldiers under Francisco Pizarro and their Indigenous allies captured the Sapa Inca Atahualpa at Cajamarca, the first step in a conquest that took decades. In January 1535 Pizarro founded Lima in the Rímac valley as his capital, near a coast fit for a port and for the link with Spain. The potato was not what the Spaniards came for: conquistadors first met it in 1537, and it was mentioned that year in a military report on raiding an Inca village in a search for gold and silver. Historians call the transfer of plants, animals and diseases between the Americas and the Old World after Columbus the Columbian exchange; the potato was one of its crops.""",
            date=when(1532, end=(1537, 12)), camera={"center": [-76.5, -10.0], "zoom": 5.0},
            entities=[E("spain", "conqueror of the Andes", show=True), E("potato", "the crop")])
    st.note((-78.52, -7.16), "Atahualpa captured at Cajamarca, 1532", "capture")
    st.state("andes", state="peak")
    st.state("lima", active=True, state="founded")

    st.step("crossing", "Across the Atlantic to Spain", "Second half of the 16th century",
            """The Spanish brought the potato to Europe in the second half of the 16th century. Sailors bringing silver home from the Andes presumably carried tubers as food for the voyage, and historians think leftovers were planted ashore. One reconstruction puts it in the Canary Islands around 1562; a receipt dated 28 November 1567 records a delivery from Las Palmas to Antwerp. No source names a ship or the first port in Spain, so the line drawn from Callao across Panama and the Caribbean to Seville, then the only port licensed for the Americas trade, is a reconstruction. Only a few varieties came over.""",
            date=when(1550, end=(1600, 12)), camera={"center": [-45.0, 25.0], "zoom": 2.7},
            entities=[E("spain", "carried the crop", show=True), E("potato", "the crop")])
    st.state("voyage", active=True, line=chain(VOY1, VOY2))
    st.put("ships", start=list(CALLAO), at=list(SEVILLE), move="sail", via=VOY1[1:] + VOY2[1:-1])
    conj(st)
    st.state("seville", active=True)
    st.state("panama", active=True)
    st.state("havana", active=True)
    st.state("cartagena", active=True)
    st.state("quito", active=True)
    st.state("cadiz", active=True)
    st.state("laspalmas", active=True)

    st.step("iberia", "A foothold in Spain", "From about 1570",
            """By one reconstruction the potato reached Spain around 1570, the first of two ports of entry into Europe. The Spaniards regarded it as food for the natives, and in the hot climate of Spain and Portugal maize, grown in Spain since around 1525, proved more popular. Basque fishermen took potatoes as ships' stores on their Atlantic voyages. The Spanish, who held lands across Europe, also brought potatoes for their armies, and peasants along the way took up a crop that marauding soldiers pillaged less often than grain. The shaded area is a reconstruction.""",
            date=when(1570, end=(1600, 12)), camera={"center": [-3.0, 40.0], "zoom": 4.6},
            entities=[E("spain", "first European growers", show=True)])
    st.state("iberia", active=True, state="new", area=hull(SEVILLE, MADRID, (-8.7, 42.2), (-1.0, 43.2), km=70))
    st.hide("ships")
    st.put("carriers", start=list(SEVILLE), at=list(SEVILLE))

    st.step("europe", "Slowly north through Europe", "1588-1715",
            """From Spain the tuber passed slowly across Europe. By the same reconstruction a second entry came through the British Isles between 1588 and 1593, and Ireland was probably the first part of Europe to grow it on a wide scale, in the early 17th century. The botanist Clusius painted a specimen from the Low Countries in 1588 and in 1601 reported potatoes in common use in northern Italy. Elsewhere it was feared as a kind of nightshade, fed to livestock or kept to gardens. By 1715 it was widespread in the Low Countries, the Rhineland, south-western Germany and eastern France. The arrows and area are a reconstruction.""",
            date=when(1588, end=(1715, 12)), camera={"center": [0.0, 46.5], "zoom": 3.9},
            entities=[E("france", "kingdom the crop reached", show=True), E("potato", "the crop")])
    st.state("europe", active=True, state="new", area=EUROPE_1700)
    st.state("routeeu", active=True, line=EU_LINE)
    st.put("carriers", at=list(COLOGNE), move="spread", via=LAND1[1:] + [ANTWERP])
    conj(st)
    st.state("paris", active=True)
    st.state("antwerp", active=True)
    st.state("dublin", active=True)

    st.step("china", "To late Ming China", "Before 1644",
            """The potato reached China from the New World toward the end of the Ming dynasty, which lost its capital Beijing in 1644, and at once became a delicacy of the imperial family. The sources give neither a year nor a route, so the shaded area around the capital is only a loose guide. Its wide spread came under the Qing dynasty: after the middle of the Qianlong era (1735-1796), a growing population, the need for more grain and more mobile peasants carried potato growing rapidly across China. It was promoted as a staple food only in the 20th century.""",
            date=when(1600, end=(1644, 12)), camera={"center": [112.0, 36.0], "zoom": 3.8},
            entities=[E("ming", "dynasty at the time", show=True), E("qing", "dynasty of the later wide spread")])
    st.state("chinazone", active=True, state="new", area=hull(BEIJING, (117.2, 39.13), (112.5, 37.9), (114.5, 38.0), km=90))
    st.hide("carriers")
    st.state("beijing", active=True)

    st.step("india", "Into India", "1675-1800",
            """European travellers noted the potato in 17th-century India. Edward Terry mentioned it at a banquet in Ajmer given by Asaph Khan for the British ambassador Sir Thomas Roe, and a travel record of 1675 found potatoes in the vegetable gardens of Surat and Karnataka. British traders brought it to Bengal as a root crop, called alu, and by the end of the 18th century it was grown across the northern hill areas of India; by the 19th century it had reached Tibet along the trade route from India. The shaded area over Bengal and the northern hills is a reconstruction.""",
            date=when(1675, end=(1799, 12)), camera={"center": [80.0, 25.5], "zoom": 3.8},
            entities=[E("potato", "the crop")])
    st.state("indiazone", active=True, state="new", area=hull(KOLKATA, DARJEELING, SHIMLA, km=120))
    st.state("kolkata", active=True)
    st.state("surat", active=True)
    st.state("ajmer", active=True)

    st.step("staple", "From curiosity to staple", "1750-1800",
            """After 1750 the potato became an important staple and field crop in northern Europe. In France and Germany officials and noble landowners promoted turning fallow land into potato fields; in Prussia Frederick II's government had pushed it since 1744. Famines in the early 1770s and the colder years of the Little Ice Age helped it win acceptance, and by 1800 it was the staple food of one in three Irish people. By one conservative estimate the potato accounts for a quarter of the growth in Old World population and urbanization between 1700 and 1900. The shaded area is a reconstruction.""",
            date=when(1750, end=(1800, 12)), camera={"center": [4.0, 50.0], "zoom": 4.0},
            entities=[E("prussia", "promoted the crop from 1744", show=True), E("potato", "the crop")])
    st.state("europe", state="peak", area=EUROPE_1800)
    st.state("berlin", active=True)
    st.put("carriers", at=list(BERLIN), move="spread", via=[HAMBURG])
    conj(st)

    st.step("france", "Parmentier wins France over", "1771-1794",
            """In France the potato needed a champion. The pharmacist Antoine-Augustin Parmentier, who had eaten it as a prisoner in Prussia, won a 1771 essay contest whose judges voted the potato the best substitute for ordinary flour. He hosted dinners featuring potato dishes and was granted poor ground near Neuilly, west of Paris, to show it would grow there. The bad harvests of 1785 let the scorned tuber stave off famine in northern France, and in 1789 his treatise on its culture and use was printed by order of the king. In 1794 Madame Mérigot's La Cuisinière Républicaine became the first potato cookbook.""",
            date=when(1771, end=(1794, 12)), camera={"center": [3.0, 48.5], "zoom": 5.4},
            entities=[E("france", "country of the campaign", show=True), ent("Antoine-Augustin Parmentier", "Q360312", role="advocate")])
    st.state("paris", active=True)
    st.state("francezone", active=True, state="peak", area=hull(PARIS, (-1.5, 47.2), (2.0, 50.6), (5.0, 47.0), km=100))
    st.hide("carriers")

    st.step("world", "Carried to colonies and ports", "Late 18th to mid-19th century",
            """European mariners, possibly including the Russian-American Company, carried the tuber to territories and ports around the world, especially their colonies. Peter Boomgaard finds it locally abundant in Indonesia by the 1780s. In North America the earliest certain crop had come to New Hampshire from Derry in Ireland in 1719, hence the name 'Irish potato', but as in Europe it was widely planted in the east only after 1750. In 1812 the Russian-American Company's Fort Ross planted the first crop in western North America. Most North American potatoes came by European settlement, not straight from South America. The line from Derry is drawn, not recorded.""",
            date=when(1780, end=(1850, 12)), camera={"center": [-65.0, 45.0], "zoom": 2.4},
            entities=[E("potato", "the crop")])
    st.note((-40.0, 33.0), "Carried to colonies and ports", "label")
    st.state("irish1719", active=True, line=[list(p) for p in IRISH_1719])
    st.state("derry", active=True)
    st.state("newhampshire", active=True)
    st.state("fortross", active=True)

    st.step("blight", "Blight in Ireland and Scotland", "1845-1846",
            """The narrow genetic stock now proved a weakness. Late blight, caused by the oomycete Phytophthora infestans and traced to Mexico, had largely destroyed potato crops in the eastern United States in 1843 and 1844 and probably reached Europe in 1844. In 1845 it spread rapidly through the poorer communities of western Ireland and parts of the Scottish Highlands; an estimated third to half of Ireland's potato acreage was lost that year, and three-quarters of the harvest in 1846. Across Europe its effect on food supply caused an estimated 100,000 deaths outside Ireland and fed the unrest that ended in the revolutions of 1848.""",
            date=when(1845, end=(1846, 12)), camera={"center": [-6.0, 54.0], "zoom": 5.0},
            entities=[ent("Great Famine (Ireland)", "Q188371", role="the famine the blight set off", show=False), E("uk", "ruled Ireland", show=True)])
    for fid in ("irish1719", "derry", "newhampshire", "fortross"):
        st.state(fid, active=False)
    st.state("irish", active=True, state="infected", area=hull(DUBLIN, CORK, (-9.8, 53.6), (-6.5, 54.9), km=60))
    st.state("scots", active=True, state="infected", area=hull(HIGHLANDS, (-6.2, 57.4), (-4.2, 57.5), km=60))
    st.state("dublin", active=True)
    st.state("cork", active=True)

    st.step("famine", "Black '47 and the exodus", "1847-1852",
            """The worst year was 1847, remembered in Ireland as Black '47, when few seed potatoes had been sown. Estimates of the famine's dead from starvation and disease run from 775,000 to 1.5 million, and over a million more emigrated; the population fell by 20 to 25 per cent between 1841 and 1871. A new Whig administration in London, holding to laissez-faire, ended the early relief measures. Large quantities of food were exported from Ireland during the famine, and London's refusal to bar such exports, as had been done before, was an immediate and continuing source of controversy.""",
            date=when(1847, end=(1852, 12)), camera={"center": [-7.0, 54.0], "zoom": 5.2},
            entities=[ent("Great Famine (Ireland)", "Q188371", role="the famine itself", show=False), E("uk", "ruled Ireland", show=True)])
    st.state("irish", state="peak")
    st.state("scots", active=False)

    st.step("china20", "China makes it a staple", "1960s-1990s",
            """In the 20th century China began to promote the potato as a staple food. Output was already rising in the 1960s and early 1970s, after the Great Chinese Famine, and a dramatic surge in 1993, against a slump in European output, propelled China to the forefront of world potato production; the sources credit the 1990s surge to technical advances. The potato is the only crop that can be grown in every region of China, but most of it is planted in North China and the south-west, the two areas shaded here, loosely.""",
            date=when(1960, end=(1999, 12)), camera={"center": [112.0, 35.0], "zoom": 3.2},
            entities=[E("china", "at the forefront of world output by the 1990s", show=True)])
    st.state("chinazone", state="peak", area=CHINA_MAIN)
    st.state("beijing", active=True)

    st.state("lima", active=True)

    features = [
        city("panama", (-79.52, 8.98), "Panama City", name="Panama City", kind="port"),
        city("havana", (-82.37, 23.14), "Havana", name="Havana", kind="port"),
        city("cartagena", (-75.55, 10.4), "Cartagena", name="Cartagena", kind="port"),
        city("quito", (-78.5, -0.22), "Quito", name="Quito", kind="city"),
        city("cadiz", (-6.3, 36.53), "Cádiz", name="Cádiz", kind="port"),
        city("laspalmas", LAS_PALMAS, "Las Palmas", name="Las Palmas de Gran Canaria", kind="port"),
        city("lima", LIMA, "Lima", name="Lima", qid="Q2868", kind="city"),
        site("titicaca", TITICACA, "Lake Titicaca basin, domestication", "Lake Titicaca", None),
        site("ancon", ANCON, "Ancón, tuber remains c. 2500 BC", "Ancón", "Q17620988"),
        city("seville", SEVILLE, "Seville", name="Seville", kind="port"),
        city("paris", PARIS, "Paris", name="Paris", kind="city"),
        city("berlin", BERLIN, "Berlin", name="Berlin", qid="Q64", kind="city"),
        city("dublin", DUBLIN, "Dublin", name="Dublin", kind="city"),
        city("cork", CORK, "Cork", name="Cork", kind="port"),
        city("derry", DERRY, "Derry", name="Derry", kind="port"),
        site("newhampshire", NEW_HAMPSHIRE, "New Hampshire, first certain crop 1719", "New Hampshire", None),
        site("fortross", FORT_ROSS, "Fort Ross, first western crop 1812", "Fort Ross", None),
        city("beijing", BEIJING, "Beijing", name="Beijing", kind="city"),
        city("antwerp", ANTWERP, "Antwerp", name="Antwerp", kind="city"),
        city("surat", SURAT, "Surat", name="Surat", kind="port"),
        city("ajmer", AJMER, "Ajmer", name="Ajmer", kind="city"),
        city("kolkata", KOLKATA, "Kolkata", name="Kolkata", kind="city"),
        march("voyage", "Atlantic crossing to Spain (reconstructed)", [list(p) for p in VOY1 + VOY2[1:]], route_kind="voyage"),
        march("routeeu", "Spread across Europe (reconstructed)", EU_LINE, route_kind="trade"),
        march("irish1719", "Derry to New Hampshire, 1719 (reconstructed)", [list(p) for p in IRISH_1719], route_kind="voyage"),
        region("andes", "extent", "Andean homeland of the potato", hull(TITICACA, LIMA, ANCON, km=120), side="p"),
        region("iberia", "spread", "Iberian first growing", hull(SEVILLE, MADRID, km=70), side="p"),
        region("europe", "spread", "Potato growing in Europe", EUROPE_1700, side="p"),
        region("francezone", "extent", "French campaign area", hull(PARIS, (-1.5, 47.2), km=100), side="p"),
        region("chinazone", "spread", "Potato growing in China", hull(BEIJING, (117.2, 39.13), (112.5, 37.9), (114.5, 38.0), km=90), side="p"),
        region("indiazone", "spread", "Potato growing in India", hull(KOLKATA, DARJEELING, SHIMLA, km=120), side="p"),
        region("irish", "affected", "Blight in Ireland", hull(DUBLIN, CORK, km=60), side="p"),
        region("scots", "affected", "Blight in the Highlands", hull(HIGHLANDS, (-6.2, 57.4), km=60), side="p"),
    ]
    return st.doc(
        schema=3, slug="potato", kind="diffusion",
        entity={"name": "potato", "wikidata": "Q10998"},
        title="The potato from the Andes to Spain, Europe, India and China, 1530-2000",
        date_label="1530-2000", year=1530,
        period={"start": {"year": 1530}, "end": {"year": 1999, "month": 12}},
        camera={"center": [0.0, 30.0], "zoom": 1.9},
        intro="""The potato was domesticated in the high Andes around Lake Titicaca, perhaps 7,000 to 10,000 years ago, and for millennia was an American crop. After the Spanish conquest of the Inca Empire began in 1532, it crossed the Atlantic in the second half of the 16th century and spread slowly through Europe, becoming an important staple after 1750. This story follows it from Lima to the Canaries and Spain, across Europe, into late Ming China and to India, to France under Parmentier and to colonies and ports around the world, and to the blight of 1845 behind Ireland's Great Famine. It ends in the 1990s, when China had moved to the forefront of world production.""",
        outcome="""An Andean crop became a global staple, responsible by one conservative estimate for a quarter of the growth in Old World population and urbanization between 1700 and 1900, and its narrow genetic stock left it open to the blight behind Ireland's Great Famine.""",
        uncertainty="""The sources date the first European crops only roughly and partly by reconstruction (the Canaries around 1562, Spain around 1570, the British Isles 1588-1593) and name no ship or first Spanish port, so the Atlantic route, the spread areas and the arrows through Europe are reconstructions. The Chinese areas are loose guides: for the arrival the sources say only 'late Ming'. The India area follows the regions the sources name, not mapped fields. The Potato article reports DNA analysis tracing more than 99% of current varieties to a subspecies of the lowlands of south-central Chile, beside the single origin in southern Peru and Bolivia; the story follows the Titicaca account without choosing between them.""",
        legend=[{"swatch": "#b45309", "label": "Potato growing (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Route (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Late blight", "style": "fill"}],
        sources=[{"title": "Potato — Wikipedia", "url": "https://en.wikipedia.org/wiki/Potato", "kind": "web"},
                 {"title": "History of the potato — Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_the_potato", "kind": "web"},
                 {"title": "Great Famine (Ireland) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Great_Famine_(Ireland)", "kind": "web"},
                 {"title": "Potato production in China — Wikipedia", "url": "https://en.wikipedia.org/wiki/Potato_production_in_China", "kind": "web"},
                 {"title": "Antoine-Augustin Parmentier — Wikipedia", "url": "https://en.wikipedia.org/wiki/Antoine-Augustin_Parmentier", "kind": "web"},
                 {"title": "Spanish conquest of the Inca Empire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Spanish_conquest_of_the_Inca_Empire", "kind": "web"},
                 {"title": "Lima — Wikipedia", "url": "https://en.wikipedia.org/wiki/Lima", "kind": "web"},
                 {"title": "Columbian exchange — Wikipedia", "url": "https://en.wikipedia.org/wiki/Columbian_exchange", "kind": "web"},
                 {"title": "Seville — Wikipedia", "url": "https://en.wikipedia.org/wiki/Seville", "kind": "web"},
                 {"title": "Ming dynasty — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ming_dynasty", "kind": "web"}],
        sides=[{"id": "p", "name": "The potato's spread", "color": "#b45309"}],
        units=[{"id": "ships", "side": "p", "kind": "fleet", "label": "Ships carrying the tuber"},
               {"id": "carriers", "side": "p", "kind": "caravan", "label": "Tubers moving overland"}],
        features=features,
    )
