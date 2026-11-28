"""Year Without a Summer, 1815-1818 - map story builder (schema 3, epidemic scale).
Sources: Wikipedia 'Year Without a Summer' and '1815 eruption of Mount Tambora', read through brief and research.
Anchors: towns from their OSM/Wikidata points via `places`; Tambora from its P625.
Reconstructed: the aerosol veil and every affected region (hulls around named places), the migration route, the Giétro site."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

TAMBORA = (118.0, -8.25)       # P625 (brief)
CALCUTTA = (88.364, 22.573)
KUNMING = (102.717, 25.040)
WUHAN = (114.3, 30.6)          # Yangtze valley anchor, approximate
JIANGXI = (116.0, 27.3)        # P625 of the province
ANHUI = (117.0, 31.83)
HSINCHU = (120.969, 24.807)
MOSCOW = (37.617, 55.751)
DUBLIN = (-6.261, 53.349)
LONDON = (-0.128, 51.507)
EDINBURGH = (-3.19, 55.95)
PARIS = (2.348, 48.853)
STUTTGART = (9.180, 48.778)
MILAN = (9.19, 45.46)
GENEVA = (6.147, 46.202)
DIODATI = (6.17, 46.22)        # Cologny, approximate
GIETRO = (7.25, 46.0)          # approximate, conjectural
BERN = (7.452, 46.948)
ALBANY = (-73.755, 42.651)
CUMMINGTON = (-72.894, 42.461)
DENNYSVILLE = (-67.229, 44.904)
CAPE_MAY = (-74.921, 38.933)
QUEBEC = (-71.208, 46.814)
NORWICH_VT = (-72.31, 43.72)   # approximate
PALMYRA = (-77.23, 43.07)      # approximate
INDIANA = (-86.1, 39.8)        # approximate

BRITAIN = ("United Kingdom of Great Britain and Ireland", "Q174193")
FRANCE = ("Bourbon Restoration", "Q207162")
QING = ("Qing dynasty", "Q8733")
AUSTRIA = ("Austrian Empire", "Q131964")
WURT = ("Württemberg", "Q159626")
CH = ("Switzerland", "Q39")
VEIL = [TAMBORA, CALCUTTA, MOSCOW, LONDON, ALBANY]
MIGRATION = [NORWICH_VT, ALBANY, PALMYRA, INDIANA]


def build() -> dict:
    st = Story()
    veil_a = hull(TAMBORA, (95.0, 5.0), (105.0, -10.0), km=300)
    veil_b = hull(TAMBORA, CALCUTTA, MOSCOW, LONDON, km=250)
    veil_c = hull((100.0, -10.0), (110.0, 45.0), (40.0, 62.0), (-10.0, 58.0), (-80.0, 47.0), (-78.0, 36.0), (-10.0, 20.0), (40.0, 0.0), km=100)

    st.step("eruption", "Tambora erupts", "April 1815",
            """On Sumbawa in the Dutch East Indies, Mount Tambora reached its violent climax on 10 April 1815. It was a VEI-7 eruption, the most powerful in recorded history and the most recent confirmed one of that size, throwing 37 to 45 cubic kilometres of rock-equivalent into the air. The Philippine volcano Mayon had erupted the year before, and the sources suggest it may have added to the effect. Steaming and small blasts went on for months afterwards. Ash and sulfur gases rose into the stratosphere, where they would circle the globe.""",
            date=when(1815, 4), camera={"center": [112.0, 0.0], "zoom": 3.6},
            entities=[ent("1815 eruption of Mount Tambora", "Q3591483", role="the eruption", show=False),
                      ent("Netherlands East Indies", "Q188161", role="colony of Sumbawa", show=True)])
    st.state("tambora", active=True, state="burning")
    st.state("veil", active=True, state="infected", area=veil_a)

    st.step("veil", "A veil round the world", "1815 to spring 1816",
            """Over the following year the sulfate aerosols spread through the stratosphere and dimmed the sun. Sunsets turned red, and in later years painters such as Turner and Friedrich were thought to show the change, though the sources hedge on the details. In Hungary snow fell brown with ash, and in northern Italy red snow fell through the year. The extent drawn here is a rough reconstruction of a veil that reached every continent, not a measured boundary.""",
            date=when(1815, 6, end=(1816, 4)), camera={"center": [40.0, 30.0], "zoom": 1.6},
            entities=[ent("Napoleonic Wars", "Q78994", role="the war that had just ended")])
    st.state("veil", area=veil_c)

    st.step("new-england", "Frost in the New England summer", "May to August 1816",
            """In the eastern United States a dry fog reddened the sun until sunspots could be seen by eye. Frost killed most crops on the high ground of Massachusetts, New Hampshire, Vermont and upstate New York in May. On 6 June snow fell at Albany and at Dennysville, Maine, and Cape May saw five nights of frost in late June. Corn ripened so poorly that at most a quarter was usable. Quebec ran out of bread and milk, and Nova Scotians boiled wild herbs. Frost returned on 20 and 21 August as far south as Virginia.""",
            date=when(1816, 5, end=(1816, 8)), camera={"center": [-72.0, 43.0], "zoom": 4.6},
            entities=[ent("Massachusetts", "Q771", role="hard-hit state", show=True)])
    st.state("veil", active=False)
    st.state("ne-frost", active=True, state="peak", area=hull(CUMMINGTON, ALBANY, DENNYSVILLE, CAPE_MAY, QUEBEC, km=60))
    for f in ("albany", "dennysville"):
        st.state(f, active=True)

    st.step("britain", "Rain, flood and hunger in the isles", "Summer 1816 to 1817",
            """Cold and heavy rain ruined harvests in Great Britain and Ireland. The Central England record puts 1816 as its third coldest summer, with the coldest July on record. Wheat, oat and potato crops failed in northern and southwestern Ireland, and famine followed. Food prices rose across Europe, and hungry crowds gathered at grain markets and bakeries. The riots of 1816 and 1817 were the most violent on the continent since the French Revolution, at a time when Europe was still recovering from the Napoleonic Wars.""",
            date=when(1816, 6, end=(1817, 6)), camera={"center": [5.0, 49.0], "zoom": 4.0},
            entities=[ent(*BRITAIN, role="suffered famine and riots", show=True),
                      ent(*FRANCE, role="food riots", show=True)])
    st.state("eu-famine", active=True, state="peak",
             area=hull(DUBLIN, EDINBURGH, LONDON, PARIS, STUTTGART, MILAN, km=80))
    st.state("dublin", active=True)
    st.state("ne-frost", active=False)

    st.step("diodati", "Ghost stories at Lake Geneva", "June 1816",
            """Incessant rain in the wet, ungenial summer of 1816 kept Mary Shelley, Percy Shelley, Lord Byron, John Polidori and their friends indoors at the Villa Diodati on Lake Geneva. Byron proposed a contest to write the most frightening tale. Shelley conceived Frankenstein, and Polidori built The Vampyre on Byron's fragment. Byron's poem Darkness drew on a day when fowls went to roost at noon and candles were lit as at midnight.""",
            date=when(1816, 6), camera={"center": [7.0, 46.5], "zoom": 7.0},
            entities=[ent("Lord Byron", "Q5679", role="poet at the villa"), ent(*CH, role="host country", show=True)])
    st.state("diodati", active=True)
    st.state("eu-famine", active=False)
    st.state("geneva", active=True)

    st.step("china", "Floods, frost and famine in the Qing empire", "1816 to 1817",
            """The monsoon was disrupted in China and the Yangtze valley flooded. Frost damaged fields at Fort Shuangcheng, and conscripts deserted. Summer snow or sleet fell in Jiangxi and Anhui, and snow was reported at Hsinchu and Miaoli in Taiwan. A large famine in Yunnan helped turn the fortunes of the ruling Qing dynasty. Japan, wary after the Tenmei famine, saw cold damage to crops but reported no crop failures and no ill effect on population.""",
            date=when(1816, 6, end=(1817, 12)), camera={"center": [108.0, 28.0], "zoom": 4.4},
            entities=[ent(*QING, role="ruling dynasty", show=True), ent("Yunnan", "Q43194", role="famine region")])
    st.state("china-hit", active=True, state="peak", area=hull(KUNMING, WUHAN, JIANGXI, ANHUI, HSINCHU, km=100))
    st.state("kunming", active=True)
    st.state("diodati", active=False)

    st.step("typhus", "Hunger, typhus and flight in Central Europe", "1816 to 1819",
            """Famine brought typhus epidemics to Ireland, Italy, Switzerland and Scotland between 1816 and 1819, and over 65,000 people died as it spread out of Ireland. Floods stopped grain moving on the Rhine. In German lands prices rose, and emigration drained more people than excess deaths did. Only Württemberg saw deaths exceed births. Eastern Switzerland, dense and industrialised, suffered famine, while Austria avoided it.""",
            date=when(1816, 9, end=(1819, 12)), camera={"center": [9.0, 48.0], "zoom": 4.6},
            entities=[ent(*WURT, role="deaths exceeded births", show=True), ent(*AUSTRIA, role="avoided famine", show=True)])
    st.state("stuttgart", active=True)

    st.step("spared", "Regions that kept their harvests", "1816",
            """Harvests were not poor everywhere. Scandinavia and the northern Baltic were almost normal, as were eastern Europe and western Russia, and Alexander I was able to give grain to western Europe. This step has no region drawn, because the source describes the contrast only in general terms. The same pattern, a dry spared north-east beside a drowned west, is one reason the cause was not guessed at the time.""",
            date=when(1816, 10), camera={"center": [30.0, 56.0], "zoom": 3.4},
            entities=[])
    st.state("moscow", active=True)

    st.step("westward", "New Englanders move west", "1816 to 1817",
            """The failed crops are thought to have helped push many thousands of families out of New England toward western New York and the Northwest Territory, seeking milder weather and richer soil. Vermont lost between 10,000 and 15,000 people in 1816 and 1817, wiping out seven years of growth. Indiana became a state in December 1816 and Illinois two years later. Among those leaving was the Joseph Smith family, who moved from Norwich, Vermont, to Palmyra, New York. The path drawn is a schematic of the flow.""",
            date=when(1816, 12, end=(1817, 12)), camera={"center": [-78.0, 42.0], "zoom": 4.8},
            entities=[ent("Massachusetts", "Q771", role="origin of many emigrants", show=True)])
    st.state("exodus", active=True, line=chain(MIGRATION))
    st.state("palmyra", active=True)

    st.step("cholera", "Late monsoon and cholera", "1816 to 1817",
            """In India the summer monsoon came late and then brought torrential rain. The wet weather aggravated the spread of cholera from the region near the Ganges in Bengal, and the disease reached as far as Moscow. Bengal also reported abnormal cold and snow in the winter monsoon. The drawn path of the epidemic is a loose reconstruction from the article's wording, since the sources give only its start and its far end.""",
            date=when(1817, 1, end=(1818, 12)), camera={"center": [65.0, 40.0], "zoom": 2.8},
            entities=[ent("Bengal", "Q80338", role="where cholera spread from"), ent("Cholera", "Q12090", role="disease")])
    st.state("cholera-path", active=True, line=chain([CALCUTTA, (70.0, 32.0), (50.0, 43.0), MOSCOW]))
    st.state("calcutta", active=True)
    st.state("china-hit", active=False)
    st.state("moscow", active=True)

    st.step("gietro-flood", "The Giétro ice dam bursts", "June 1818",
            """In western Switzerland the cold summers of 1816 and 1817 let an ice dam grow below a tongue of the Giétro Glacier in the Val de Bagnes, trapping a lake. Engineer Ignaz Venetz worked to drain it, but the dam collapsed in June 1818 and the flood killed forty people. The glacier's exact point on the map is approximate here, and the flood is not traced. The ice dam formed after two summers of unusual cold, a slow local echo of the eruption three years earlier.""",
            date=when(1818, 6), camera={"center": [7.3, 46.1], "zoom": 8.0},
            entities=[ent("Ignaz Venetz", "Q115896", role="engineer"), ent(*CH, role="location", show=True)])
    st.state("gietro", active=True, state="destroyed")

    st.step("legacy", "What the cold left behind", "1816 to 1818",
            """The shortage of oats for horses may have set Karl Drais thinking about a horseless carriage, leading to the draisine and the precursor of the bicycle. Justus von Liebig, who knew the famine as a child in Darmstadt, later studied plant nutrition and introduced mineral fertilizers. Historians also link the migration to western New York with the later centring of the abolitionist movement there. These links are possibilities offered by the sources, not proofs.""",
            date=when(1818, 12), camera={"center": [10.0, 48.0], "zoom": 3.4},
            entities=[])
    st.state("darmstadt", active=True)

    features = [
        site("tambora", TAMBORA, "Mount Tambora", "1815 eruption of Mount Tambora", "Q3591483"),
        region("veil", "spread", "Stratospheric aerosol veil (reconstructed)", veil_a, side="s", conjectural=True),
        region("ne-frost", "affected", "Frost-stricken New England (reconstructed)", hull(CUMMINGTON, ALBANY, km=60), side="s", conjectural=True),
        region("eu-famine", "affected", "Famine and food riots (reconstructed)", hull(DUBLIN, LONDON, PARIS, km=80), side="s", conjectural=True),
        region("china-hit", "affected", "Floods and famine in China (reconstructed)", hull(KUNMING, WUHAN, km=100), side="s", conjectural=True),
        city("albany", ALBANY, "Albany: snow, 6 June", name="Albany", kind="city"),
        city("dennysville", DENNYSVILLE, "Dennysville: snow, 6 June", name="Dennysville", kind="town"),
        city("dublin", DUBLIN, "Dublin", name="Dublin", kind="city"),
        city("geneva", GENEVA, "Geneva", name="Geneva", kind="city"),
        site("diodati", DIODATI, "Villa Diodati", "Villa Diodati", None),
        city("kunming", KUNMING, "Kunming, Yunnan", name="Kunming", kind="city"),
        city("calcutta", CALCUTTA, "Calcutta", name="Kolkata", kind="port"),
        city("moscow", MOSCOW, "Moscow", name="Moscow", kind="city"),
        city("stuttgart", STUTTGART, "Stuttgart, Württemberg", name="Stuttgart", kind="city"),
        city("quebec", QUEBEC, "Quebec", name="Quebec City", kind="city"),
        city("cummington", CUMMINGTON, "Cummington", name="Cummington", kind="town"),
        city("cape-may", CAPE_MAY, "Cape May", name="Cape May", kind="town"),
        city("norwich", NORWICH_VT, "Norwich, Vermont", name="Norwich", kind="town"),
        city("palmyra", PALMYRA, "Palmyra, New York", name="Palmyra", kind="town"),
        site("gietro", GIETRO, "Giétro Glacier lake (approximate)", "Giétro Glacier", None),
        city("darmstadt", (8.65, 49.87), "Darmstadt", name="Darmstadt", kind="city"),
        march("cholera-path", "Cholera from Bengal to Moscow (schematic)", chain([CALCUTTA, (70.0, 32.0), (50.0, 43.0), MOSCOW]), route_kind="trade"),
        march("exodus", "Emigration from New England (schematic)", chain(MIGRATION), route_kind="migration"),
    ]
    return st.doc(
        schema=3, slug="year-without-a-summer", kind="epidemic",
        entity={"name": "Year Without a Summer", "wikidata": "Q209625"},
        title="The Year Without a Summer, 1815-1818", date_label="1815-1818", year=1815,
        period={"start": {"year": 1815, "month": 4}, "end": {"year": 1819, "month": 12}},
        camera={"center": [30.0, 30.0], "zoom": 1.6},
        intro="""In April 1815 Mount Tambora, on Sumbawa in the Dutch East Indies, produced the largest eruption in recorded history. Its ash and sulfur aerosols reached the stratosphere, and in 1816 the Northern Hemisphere had cool, wet and frosty weather. Summer temperatures in Europe were the coldest recorded between 1766 and 2000, and the global average fell by roughly half a degree. The story follows the cold and its effects: frost in New England, flood and famine in Britain, Ireland and China, cholera from Bengal, typhus in Europe, emigration to the American west, the Giétro flood in Switzerland, and a few cultural by-products such as Frankenstein.""",
        outcome="Harvests recovered after 1817, but the crisis left famine, epidemics, mass migration and a legacy in art, literature and invention.",
        uncertainty="""The veil, every affected region, the cholera path and the New England migration line are reconstructions drawn as hulls and schematic lines around named places; the sources give no boundaries. Villa Diodati (Cologny), Palmyra, Norwich, Wuhan, Indiana and the Giétro lake are approximate positions. The article says the anomaly was predominantly volcanic, possibly worsened by Mayon in 1814; other climate factors are not weighed here. Japan's mild outcome and Austria's escape from famine are reported in general terms only.""",
        legend=[{"swatch": "#b45309", "label": "Affected area (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Route (schematic)", "style": "line"}],
        sources=[{"title": "Year Without a Summer - Wikipedia", "url": "https://en.wikipedia.org/wiki/Year_Without_a_Summer", "kind": "web"},
                 {"title": "1815 eruption of Mount Tambora - Wikipedia", "url": "https://en.wikipedia.org/wiki/1815_eruption_of_Mount_Tambora", "kind": "web"}],
        sides=[{"id": "s", "name": "Affected regions", "color": "#b45309"}],
        units=[],
        features=features,
    )
