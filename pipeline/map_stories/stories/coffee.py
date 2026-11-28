"""Coffee, 1400-1800 — map story builder (schema 3, diffusion).
Sources: the Wikipedia article "Coffee" (Historical transmission, As a colonial import, Mass production,
Prohibition and condemnation), read through `brief` and `research`.
Anchors: city points from Wikidata/OSM (brief and places); Battle of Vienna from its P625.
Reconstructed: every route and spread area (conjectural); the sources name places and dates, not lanes.
Left out: any trans-Pacific leg (Pacific spread of coffee is beyond this wave's one-side-of-180 rule)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

HARAR = (42.128, 9.312)
ZEILA = (43.474, 11.354)
ZABID = (43.317, 14.2)
MOCHA = (43.25, 13.317)
ADEN = (45.033, 12.8)
MECCA = (39.827, 21.421)
JEDDAH = (39.17, 21.54)
CAIRO = (31.236, 30.044)
ISTANBUL = (28.976, 41.006)
VENICE = (12.335, 45.437)
VIENNA = (16.335, 48.235)
OXFORD = (-1.258, 51.752)
LONDON = (-0.128, 51.507)
AMSTERDAM = (4.892, 52.373)
BATAVIA = (106.843, -6.182)
COLOMBO = (79.854, 6.939)
CAPE = (18.474, -34.357)
MARTINIQUE = (-61.0, 14.64)
RIO = (-43.21, -22.91)
SAOPAULO = (-46.63, -23.55)
SANTOS = (-46.33, -23.96)

RED1 = [ZEILA, (43.35, 12.65), MOCHA]
RED2 = [MOCHA, (42.0, 16.0), (40.0, 20.4), JEDDAH]
LAND_CAIRO = [JEDDAH, (36.5, 25.5), (34.0, 28.0), (32.6, 29.9), CAIRO]
LAND_IST = [CAIRO, (35.5, 32.5), (36.3, 33.5), (37.16, 36.2), (32.5, 37.9), ISTANBUL]
SEA_VEN = [ISTANBUL, (26.4, 40.05), (24.5, 38.0), (23.0, 36.3), (19.5, 38.8), (18.6, 39.9), (15.5, 42.6), (13.8, 44.0), VENICE]
ATL = [(-5.0, 47.5), (-9.5, 43.5), (-12.0, 38.0), (-16.0, 28.5), (-25.0, 22.0), (-40.0, 17.0), (-55.0, 15.0), MARTINIQUE]
CARIB = [MARTINIQUE, (-63.0, 15.8), (-65.0, 17.0), (-67.5, 18.0), (-69.5, 18.2), (-71.0, 18.1), (-72.4, 18.5)]
SEA_VOC1 = [BATAVIA, (101.0, -8.5), (80.0, -20.0), (55.0, -30.0), (35.0, -33.5), CAPE]
SEA_VOC2 = [CAPE, (12.0, -28.0), (5.0, -10.0), (-20.0, 15.0), (-14.0, 30.0), (-12.0, 40.0), (-9.8, 43.5), (-6.0, 46.5), (-1.0, 49.7), (2.0, 51.3), (3.0, 52.3), AMSTERDAM]

OTTO = ("Ottoman Empire", "Q12560")
VOC = ("Dutch East India Company", "Q159766")
EIC = ("East India Company", "Q83164")


def build() -> dict:
    st = Story()

    st.step("ethiopia", "Wild coffee in the Ethiopian highlands", "From the 14th century", """Coffee grew wild before anyone is known to have brewed it. The sources point to the highlands of southeastern Ethiopia, where certain Islamized communities seem to have used the plant from the 14th century, although direct evidence is scarce. Later tales of a goatherd called Kaldi, or of a sheikh exiled from Mocha, first appear in print centuries afterwards and are legend. The Adal Sultanate, with Harar and the port of Zeila on its side of the Red Sea, kept commercial and cultural ties with the Rasulid sultanate across the water, and that link is the likeliest door through which the plant passed.""",
            date=when(1400, end=(1450,)), camera={"center": [43.5, 11.5], "zoom": 5.0},
            entities=[ent("Adal Sultanate", "Q2365048", role="trading partner of Yemen", show=True),
                      ent("Ethiopia", "Q115", role="homeland of the wild plant")])
    st.state("harar", active=True)
    st.state("zeila", active=True)
    st.state("origin", active=True, state="new", area=hull(HARAR, ZEILA, (40.0, 8.0), (38.0, 7.0), km=60))
    st.note((38.5, 9.0), "Wild coffee, scarce early evidence", "label")

    st.step("yemen", "The Sufis of Yemen", "Mid-15th century", """By the late 15th century coffee drinking was well established among Sufi communities in Yemen, who used it to stay awake through night rituals; the brewing of roasted seeds recalls the accounts of Ahmed al-Ghaffar in the 1450s. Consumption first shows up in Aden, Mocha and Zabid under the Rasulid sultanate. Accounts differ on who brought it over: one credits Muhammad ibn Sa'd al-Dhabhani, who is said to have carried it to Aden from the Somali coast, another a Shadhili Sufi, Ali ben Omar. A dhow carrying coffee from Zeila to Al-Shihr is recorded in 1542.""",
            date=when(1450, end=(1499,)), camera={"center": [43.8, 13.0], "zoom": 5.4},
            entities=[ent("Rasulid dynasty", "Q2132267", role="rulers of Yemen", show=True),
                      ent("Sufism", "Q9603", role="first drinkers"), ent("Yemen", "Q805", role="first coffee country")])
    st.state("route", active=True, line=chain(RED1))
    for c in ("mocha", "zabid", "aden"):
        st.state(c, active=True)
    st.state("yemen-area", active=True, state="new", area=hull(ZABID, MOCHA, ADEN, km=45))
    st.put("dhow", start=list(ZEILA), at=list(MOCHA), move="sail", via=RED1[1:-1]); conj(st)

    st.step("hejaz-cairo", "Mecca, Cairo and the lawyers", "Early 16th century", """Coffee left Arabia's south by way of the Red Sea. Al-Jaziri, writing in 1587, says Sufi devotees introduced it to Cairo at the start of the 16th century, and by then it was reaching the rest of the Middle East and North Africa. Its legality was argued through the early century, variously permitted and prohibited, and was settled in favour of drinking by the 1550s. In Yemen a mountain-terrace farming economy was growing up behind Mocha, with trade lanes to Jeddah and Cairo. The drawn line is a plausible lane, not a documented one.""",
            date=when(1500, end=(1550,)), camera={"center": [38.0, 22.0], "zoom": 4.2},
            entities=[ent("Mecca", "Q5806", role="early coffee city"), ent("Cairo", "Q85", role="Sufi introduction")])
    st.state("route", line=chain(RED1, RED2, LAND_CAIRO))
    for c in ("mecca", "cairo"):
        st.state(c, active=True)
    st.put("dhow", at=list(JEDDAH), move="sail", via=RED2[1:-1]); conj(st)
    st.put("caravan1", start=list(JEDDAH), at=list(CAIRO), move="trade", via=LAND_CAIRO[1:-1]); conj(st)
    st.state("levant-area", active=True, state="new", area=hull(MECCA, CAIRO, ZABID, (36.0, 33.0), km=60))

    st.step("istanbul", "The first coffeehouses of Istanbul", "1555", """In the Ottoman capital the first coffeehouse opened in 1555 in Tahtakale, west of the Bosporus, which probably makes it the first on European soil. The article also mentions an earlier opening in 1475 by traders from Damascus and Aleppo; the two dates disagree. Whichever is right, coffeehouses spread through Ottoman cities and became meeting places, while jurists who had argued about the drink came to accept it by the 1550s. From here the trade onward to Venice was short.""",
            date=when(1555), camera={"center": [30.0, 36.0], "zoom": 4.4},
            entities=[ent(*OTTO, role="spread the drink", show=True), ent("Bosporus", "Q35958", role="strait beside Tahtakale")])
    st.state("route", line=chain(RED1, RED2, LAND_CAIRO, LAND_IST))
    st.state("istanbul", active=True)
    st.hide("dhow"); st.hide("caravan1")
    st.put("caravan2", start=list(CAIRO), at=list(ISTANBUL), move="trade", via=LAND_IST[1:-1]); conj(st)
    st.state("ottoman-area", active=True, state="new", area=hull(MECCA, CAIRO, ISTANBUL, ZABID, km=70))

    st.step("venice", "Venice and the Pope's blessing", "1600–1647", """Venice, linked to the Ottoman world by busy trade, received coffee among its imports. Though some appealed to ban it as a Muslim drink, Pope Clement VIII is said to have declared it a Christian beverage in 1600, and the drink had spread across Italy by then. Europe's first coffeehouse outside the Ottoman Empire opened in Venice in 1647. The sea lane drawn from Istanbul through the Aegean and Adriatic is reconstructed.""",
            date=when(1600, end=(1647,)), camera={"center": [20.0, 41.5], "zoom": 4.3},
            entities=[ent("Venice", "Q641", role="first coffeehouse outside the Ottomans"),
                      ent("Pope Clement VIII", "Q170395", role="blessed the drink")])
    st.state("route", line=chain(RED1, RED2, LAND_CAIRO, LAND_IST, sea_chain(SEA_VEN)))
    st.state("venice", active=True)
    st.hide("caravan2")
    st.put("galley", start=list(ISTANBUL), at=list(VENICE), move="sail", via=SEA_VEN[1:-1]); conj(st)
    st.state("europe-area", active=True, state="new", area=hull(VENICE, (7.5, 45.0), (11.0, 41.5), (14.0, 40.8), km=60))

    st.step("england", "Oxford, London and France", "1637–1657", """John Evelyn noted in May 1637 tasting coffee at Oxford, brought by Nathaniel Conopios of Crete, a Balliol student. Queen's Lane Coffee House opened there in 1654 and still stands. English interest grew through the East India Company's trade, and coffee came to France in 1657. Charles II once briefly outlawed coffeehouses, fearing they bred rebellion. The areas shaded are a loose picture of where the drink had taken hold, not a measured border.""",
            date=when(1637, end=(1657,)), camera={"center": [3.0, 49.0], "zoom": 4.6},
            entities=[ent("Oxford", "Q34217", role="coffee drinking by 1637"), ent("London", "Q84", role="coffeehouse city"),
                      ent("John Evelyn", "Q342712", role="diarist"), ent("France", "Q142", role="coffee from 1657", show=True),
                      ent(*EIC, role="brought coffee to England")])
    st.state("oxford", active=True); st.state("london", active=True)
    st.state("europe-area", area=hull(VENICE, OXFORD, LONDON, (2.35, 48.85), (5.37, 43.3), (11.0, 41.5), km=70))

    st.step("vienna", "Coffee after the siege of Vienna", "1683", """After the Ottoman army was beaten at Vienna on 12 September 1683, coffee was found among the captured supplies, and the drink is said to have entered Austria and Poland from that stock. The tale makes a tidy symbol but the article is brief on it. By now Yemen, with Mocha the world's largest coffee port, supplied most of the world's coffee; coffee had outstripped the spice trade in worth during the 17th century.""",
            date=when(1683, 9), camera={"center": [16.0, 47.0], "zoom": 4.8},
            entities=[ent("Battle of Vienna", "Q200855", role="Ottoman defeat", show=False), ent(*OTTO, role="supply train captured", show=True),
                      ent("Mocha", "Q339258", role="world's largest coffee port")])
    st.state("vienna-site", active=True)
    st.state("europe-area", area=hull(VENICE, OXFORD, LONDON, (5.37, 43.3), VIENNA, (19.0, 52.2), km=80))

    st.step("java", "The Dutch plant Java", "1711", """The Dutch East India Company was the first to import coffee on a large scale, and it then grew the crop in Java and Ceylon (Ceylon is not drawn). In 1711 the first Javanese coffee reached the Netherlands. The Company's ships ran from Batavia round the Cape of Good Hope to Amsterdam, a long lane drawn here from the usual sea routes, not from a logbook. Coffee had left Arabia's monopoly for the first time.""",
            date=when(1711), camera={"center": [50.0, 22.0], "zoom": 1.9},
            entities=[ent(*VOC, role="grew and shipped Java coffee", show=True), ent("Java", "Q3757", role="first colonial plantations"),
                      ent("Amsterdam", "Q727", role="receiving port")])
    st.state("route-voc", active=True, line=chain(SEA_VOC1, SEA_VOC2))
    st.state("java-area", active=True, state="new", area=hull(BATAVIA, (105.8, -6.4), km=35))
    st.put("voc-ship", start=list(BATAVIA), at=list(AMSTERDAM), move="sail", via=(SEA_VOC1[1:] + SEA_VOC2[1:-1])); conj(st)

    st.step("martinique", "A seedling to Martinique", "1720s", """Frenchman Gabriel de Clieu took a coffee plant to Martinique in the 1720s, and much of the world's cultivated arabica descends from it. The plant thrived and was conveyed across the Americas. This is the Caribbean's start: a single carried plant, then plantations. The article records no route or port of departure; the crossing drawn is only a generic conjectural line from France.""",
            date=when(1720, end=(1729,)), camera={"center": [-62.0, 15.0], "zoom": 6.0},
            entities=[ent("Martinique", "Q17054", role="Caribbean beachhead", show=True), ent("France", "Q142", role="colonial power", show=True)])
    st.hide("voc-ship"); st.hide("galley")
    st.state("martinique", active=True)
    st.state("martinique-area", active=True, state="new", area=hull(MARTINIQUE, (-61.1, 14.45), (-60.9, 14.8), km=60))
    st.state("route-atl", active=True, line=chain(ATL))
    st.put("seedling", start=list(ATL[0]), at=list(MARTINIQUE), move="sail", via=ATL[1:-1]); conj(st)

    st.step("brazil-1727", "Brazil and Saint-Domingue", "1727–1788", """Coffee reached Brazil in 1727, though planting did not gather pace until independence in 1822. Saint-Domingue, today Haiti, began growing it in 1734 and by 1788 supplied half of the world's coffee. The labour of the enslaved people on its plantations counted among the causes of the Haitian Revolution, and the coffee industry there never fully recovered. In the same decades Britain drifted from coffee to tea, and in the American revolution the shortage of tea raised demand and prices for coffee.""",
            date=when(1727, end=(1788,)), camera={"center": [-60.0, -1.0], "zoom": 2.6},
            entities=[ent("Haiti", "Q790", role="Saint-Domingue, half the world's coffee by 1788", show=True),
                      ent("Brazil", "Q155", role="introduced in 1727"), ent("Suriname", "Q730", role="Dutch Guiana")])
    st.state("brazil-area", active=True, state="new", area=hull(RIO, (-44.5, -22.5), km=150))
    st.state("paramaribo", active=True)
    st.state("route-carib", active=True, line=chain(CARIB))
    st.state("sd-area", active=True, state="peak", area=hull((-72.4, 18.5), (-72.2, 19.7), (-71.9, 19.0), km=25))
    st.state("martinique-area", state="peak")

    st.step("brazil-1800", "Brazil rises", "1800–1852", """Brazil had essentially no coffee exports in 1800, became a significant regional producer by 1830 and the largest in the world by 1852. After independence rainforest was cleared for plantations, first around Rio de Janeiro and then São Paulo. Meanwhile Yemen's lead was gone, Mocha's trade partly captured by British-held Aden. Over the 19th and 20th centuries Central America joined, usually by displacing indigenous people, and the United States became the largest consumer. Those later phases fall outside the span drawn.""",
            date=when(1800, end=(1852,)), camera={"center": [-48.0, -20.0], "zoom": 4.4},
            entities=[ent("Brazil", "Q155", role="largest producer by 1852", show=True)])
    st.state("brazil-area", state="peak", area=hull(RIO, SAOPAULO, SANTOS, (-46.5, -21.0), (-44.0, -21.5), km=150))
    st.state("sd-area", state="recovered")
    st.state("rio", active=True)
    st.hide("seedling")

    features = [
        city("harar", HARAR, "Harar", name="Harar", kind="city"),
        city("zeila", ZEILA, "Zeila", name="Zeila", qid="Q157800", kind="port"),
        city("zabid", ZABID, "Zabid", name="Zabid", qid="Q138986", kind="city"),
        city("mocha", MOCHA, "Mocha", name="Mocha", qid="Q339258", kind="port"),
        city("aden", ADEN, "Aden", name="Aden", qid="Q131694", kind="port"),
        city("mecca", MECCA, "Mecca", name="Mecca", qid="Q5806", kind="city"),
        city("cairo", CAIRO, "Cairo", name="Cairo", qid="Q85", kind="city"),
        city("istanbul", ISTANBUL, "Istanbul", name="Istanbul", qid="Q406", kind="city"),
        city("venice", VENICE, "Venice", name="Venice", qid="Q641", kind="port"),
        city("oxford", OXFORD, "Oxford", name="Oxford", qid="Q34217", kind="city"),
        city("london", LONDON, "London", name="London", qid="Q84", kind="city"),
        site("vienna-site", VIENNA, "Battle of Vienna, 1683", "Battle of Vienna", "Q200855"),
        city("amsterdam", AMSTERDAM, "Amsterdam", name="Amsterdam", qid="Q727", kind="port"),
        city("batavia", BATAVIA, "Batavia", name="Jakarta", qid="Q3630", kind="port"),
        city("martinique", MARTINIQUE, "Martinique", name="Martinique", qid="Q17054", kind="site"),
        city("paramaribo", (-55.166, 5.824), "Paramaribo", name="Paramaribo", kind="port"),
        city("rio", RIO, "Rio de Janeiro", name="Rio de Janeiro", kind="port"),
        march("route", "Red Sea to Istanbul and Venice, c. 1450-1650", sea_chain(RED1), route_kind="trade"),
        march("route-atl", "Plant carried to Martinique (reconstructed)", sea_chain(ATL), route_kind="voyage"),
        march("route-carib", "Coffee carried on to Saint-Domingue (reconstructed)", sea_chain(CARIB), route_kind="voyage"),
        march("route-voc", "Dutch coffee lane, Batavia to Amsterdam", sea_chain(SEA_VOC1), route_kind="voyage"),
        region("origin", "spread", "Ethiopian highlands, wild coffee", hull(HARAR, ZEILA, km=60), side="ar"),
        region("yemen-area", "spread", "Yemen's coffee terraces", hull(ZABID, MOCHA, km=40), side="ar"),
        region("levant-area", "spread", "Coffee in Hejaz and Egypt", hull(MECCA, CAIRO, km=50), side="ar"),
        region("ottoman-area", "spread", "Coffee in the Ottoman world", hull(MECCA, CAIRO, ISTANBUL, km=60), side="ar"),
        region("europe-area", "spread", "Coffee in Europe", hull(VENICE, OXFORD, km=60), side="eu"),
        region("java-area", "spread", "Java plantations", hull(BATAVIA, (105.8, -6.4), km=35), side="eu"),
        region("martinique-area", "spread", "Martinique plantations", hull(MARTINIQUE, (-61.1, 14.45), km=60), side="co"),
        region("brazil-area", "spread", "Brazilian coffee lands", hull(RIO, (-44.5, -22.5), km=120), side="co"),
        region("sd-area", "spread", "Saint-Domingue plantations", hull((-72.4, 18.5), (-72.2, 19.7), km=25), side="co"),
    ]
    return st.doc(
        schema=3, slug="coffee", kind="diffusion",
        entity={"name": "Coffee", "wikidata": "Q8486"},
        title="Coffee: from Ethiopia and Yemen to Europe and the colonies, 1400–1852", date_label="1400–1852", year=1400,
        period={"start": {"year": 1400}, "end": {"year": 1852}},
        camera={"center": [30.0, 20.0], "zoom": 2.2},
        intro="""Coffee as a drink has a short documented history. The wild plant came from the southeastern Ethiopian highlands, but the first firm reports of drinking come from Sufi circles in 15th-century Yemen, which then supplied most of the world's coffee until the end of the 17th century. From Mocha it moved up the Red Sea to Mecca and Cairo, into the coffeehouses of Istanbul, through Venice into Europe, and onward in the hands of Dutch and French planters to Java, Ceylon, Martinique and Saint-Domingue, then Brazil. The story follows that spread and stops where Brazil overtakes the rest, before Central America and the nineteenth-century mass market.""",
        outcome="In four centuries coffee left a single corner of the Red Sea and became a plantation crop across three continents; by 1852 Brazil led the world.",
        uncertainty="""No source places the plant's first drinking before the 15th century, and the origin tales (Kaldi, Sheikh Omar, the angel Gabriel) are legend. The accounts of who carried it to Yemen conflict. The Istanbul coffeehouse is dated 1555 (Tahtakale) and also 1475 in the same article. The Atlantic crossing to Martinique is generic. Every route (Red Sea, Jeddah to Cairo, Cairo to Istanbul, Istanbul to Venice, Batavia to Amsterdam) and every shaded spread area is reconstructed from named places, not traced. No Pacific leg is drawn. The Vienna capture story is told as tradition.""",
        legend=[{"swatch": "#92400e", "label": "Route (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Where coffee grew or was drunk (approximate)", "style": "fill"}],
        sources=[{"title": "Coffee — Wikipedia", "url": "https://en.wikipedia.org/wiki/Coffee", "kind": "web"}],
        sides=[{"id": "ar", "name": "Arabia and the Ottoman world", "color": "#92400e", "polity": {"name": OTTO[0], "wikidata": OTTO[1]}},
               {"id": "eu", "name": "Europe and its companies", "color": "#1d4ed8", "polity": {"name": VOC[0], "wikidata": VOC[1]}},
               {"id": "co", "name": "American colonies", "color": "#15803d"}],
        units=[{"id": "dhow", "side": "ar", "kind": "merchant_ship", "label": "Coffee dhow"},
               {"id": "caravan1", "side": "ar", "kind": "caravan", "label": "Caravan to Cairo"},
               {"id": "caravan2", "side": "ar", "kind": "caravan", "label": "Caravan to Istanbul"},
               {"id": "galley", "side": "eu", "kind": "merchant_ship", "label": "Venetian trade ship"},
               {"id": "voc-ship", "side": "eu", "kind": "merchant_ship", "label": "Company ship"},
               {"id": "seedling", "side": "co", "kind": "expedition", "label": "Coffee plant to Martinique"}],
        features=features,
    )
