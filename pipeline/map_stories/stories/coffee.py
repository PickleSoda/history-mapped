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
CAPE = (18.3, -34.6)  # offshore of the Cape of Good Hope, so the lane rounds it
MARTINIQUE = (-61.0, 14.64)
RIO = (-43.21, -22.91)
SAOPAULO = (-46.63, -23.55)
SANTOS = (-46.33, -23.96)

RED1 = [ZEILA, (43.35, 12.65), MOCHA]
RED2 = [MOCHA, (42.0, 16.0), (40.0, 20.4), JEDDAH]
LAND_CAIRO = [JEDDAH, (39.5, 22.6), (38.8, 24.2), (37.3, 26.0), (36.3, 27.6), (35.15, 29.65), (33.8, 29.9), (32.6, 30.0), CAIRO]
LAND_IST = [CAIRO, (32.3, 30.6), (33.8, 31.0), (34.6, 31.4), (35.5, 32.5), (36.3, 33.5), (37.16, 36.2), (36.4, 36.95), (35.3, 37.0), (32.5, 37.9),
            (30.5, 39.8), (30.0, 40.8), (29.45, 40.98), (29.03, 41.03), ISTANBUL]
SEA_VEN = [ISTANBUL, (28.0, 40.8), (27.0, 40.5), (26.6, 40.33), (26.35, 40.1), (26.0, 39.9), (24.5, 38.0), (24.15, 37.6), (23.4, 36.1), (22.4, 35.95),
           (21.4, 36.6), (20.3, 37.5), (19.5, 38.8), (19.0, 40.2), (17.5, 41.6), (15.5, 42.6), (13.8, 44.0), VENICE]
ATL = [(-5.0, 47.5), (-9.5, 43.5), (-12.0, 38.0), (-18.5, 33.5), (-19.5, 29.5), (-25.0, 22.0), (-40.0, 17.0), (-55.0, 15.0), MARTINIQUE]
CARIB = [MARTINIQUE, (-63.0, 15.8), (-65.0, 17.0), (-67.5, 17.8), (-69.5, 18.2), (-70.5, 17.8), (-71.5, 17.1), (-72.5, 18.1)]
SEA_VOC1 = [BATAVIA, (101.0, -8.5), (80.0, -20.0), (55.0, -30.0), (35.0, -34.0), (26.0, -35.0), (20.0, -35.4), CAPE]
SEA_VOC2 = [CAPE, (12.0, -28.0), (5.0, -10.0), (-20.0, 15.0), (-14.0, 30.0), (-12.0, 40.0), (-9.8, 43.5), (-6.0, 46.5), (-5.6, 48.8), (-1.5, 50.1),
            (1.45, 51.0), (2.0, 51.3), (3.0, 52.3), AMSTERDAM]

OTTO = ("Ottoman Empire", "Q12560")
VOC = ("Dutch East India Company", "Q159766")
EIC = ("East India Company", "Q83164")


def build() -> dict:
    st = Story()

    st.step("ethiopia", "Wild coffee in southeastern Ethiopia", "From the 14th century", """Coffee seems to have been collected from wild plants at first. There are some indications that its use spread from the 14th century among certain Islamized groups in southeastern Ethiopia, although direct evidence of early consumption is scarce. A tale of a goatherd, later named Kaldi, does not appear before 1671, and the story of a Sheikh Omar exiled from Mocha is likewise a legend without evidence. The Adal Sultanate, whose cities included Harar and the port of Zeila on the Gulf of Aden, kept commercial and cultural ties with the Rasulid sultanate of Yemen across the water, and the use of coffee is believed to have spread across the Red Sea to the Rasulids.""",
            date=when(1400, end=(1450,)), camera={"center": [43.5, 11.5], "zoom": 5.0},
            entities=[ent("Adal Sultanate", "Q2365048", role="trading partner of Yemen", show=True)])
    st.state("harar", active=True)
    st.state("zeila", active=True)
    st.state("origin", active=True, state="new", area=hull(HARAR, ZEILA, (40.5, 8.0), (41.0, 7.0), km=60))
    st.note((41.3, 8.3), "Wild coffee, scarce early evidence", "label")

    st.step("yemen", "The Sufis of Yemen", "Mid-15th century", """By the late 15th century coffee drinking was well established among Sufi communities in Yemen, who used it to stay awake for their religious rituals. The accounts of Ahmed al-Ghaffar, from the middle of the century, place in Yemen the first roasting and brewing of coffee seeds in a way similar to today's. Consumption first appears in Aden, Mocha and Zabid. The Rasulid dynasty ruled Yemen until 1454, when the Tahirids took over. Accounts differ on how coffee reached Yemen: it may have come from Ethiopia by the Red Sea trade; one account credits Muhammad ibn Sa'd al-Dhabhani with bringing it to Aden from the Somali coast, while others say Ali ben Omar of the Shadhili Sufi order first introduced it to Arabia. Later, in 1542, a Portuguese crew met a ship from Zeila carrying clarified butter and coffee to Al-Shihr in Yemen.""",
            date=when(1450, end=(1499,)), camera={"center": [43.8, 13.0], "zoom": 5.4},
            entities=[ent("Rasulid dynasty", "Q2132267", role="ruled Yemen until 1454", show=True),
                      ent("Sufism", "Q9603", role="first drinkers")])
    st.state("route", active=True, line=chain(RED1))
    for c in ("mocha", "zabid", "aden"):
        st.state(c, active=True)
    st.state("yemen-area", active=True, state="new", area=hull(ZABID, MOCHA, ADEN, km=45))
    st.put("dhow", start=list(ZEILA), at=list(MOCHA), move="sail", via=RED1[1:-1]); conj(st)

    st.step("hejaz-cairo", "Cairo and the coffee debate", "Early 16th century", """Al-Jaziri, writing in 1587, says Sufi devotees introduced coffee to Cairo at the start of the 16th century, and by the 16th century it had reached the rest of the Middle East and North Africa. Its permissibility was debated in the Islamic world through the early part of the century, the drink being variously permitted and prohibited until it was accepted by the 1550s. Cairo passed Yemeni coffee on, mainly to Anatolia, North Africa and the Balkans. Later in the century Yemen built a booming coffee economy: farmers grew it on mountain terraces above the Tihamah plain, and trade routes linked its ports to Jeddah and Cairo.""",
            date=when(1500, end=(1550,)), camera={"center": [38.0, 22.0], "zoom": 4.2},
            entities=[ent("Jeddah", "Q374365", role="port on Yemen's coffee trade"), ent("Cairo", "Q85", role="Sufi introduction")])
    st.state("route", line=chain(RED1, RED2, LAND_CAIRO))
    for c in ("jeddah", "cairo"):
        st.state(c, active=True)
    st.put("dhow", at=list(JEDDAH), move="sail", via=RED2[1:-1]); conj(st)
    st.put("caravan1", start=list(JEDDAH), at=list(CAIRO), move="trade", via=LAND_CAIRO[1:-1]); conj(st)
    st.state("levant-area", active=True, state="new", area=hull(MECCA, CAIRO, ZABID, (36.0, 33.0), km=60))

    st.step("istanbul", "The first coffeehouses of Istanbul", "1555", """The first coffeehouse in the Ottoman Empire opened in 1555 in Tahtakale, Istanbul; since Tahtakale lies west of the Bosporus, it was likely the first coffeehouse in Europe. Another account dates the first coffeehouse in Constantinople to 1475, opened by traders arriving from Damascus and Aleppo. Coffeehouses appeared in cities and towns across the empire, and Cairo grew into a major centre of the coffee trade. Thriving trade carried coffee, among many other goods, from the Ottoman Empire on to Venice.""",
            date=when(1555), camera={"center": [30.0, 36.0], "zoom": 4.4},
            entities=[ent(*OTTO, role="coffeehouses across the empire", show=True), ent("Bosporus", "Q35958", role="strait beside Tahtakale")])
    st.state("route", line=chain(RED1, RED2, LAND_CAIRO, LAND_IST))
    st.state("istanbul", active=True)
    st.hide("dhow"); st.hide("caravan1")
    st.put("caravan2", start=list(CAIRO), at=list(ISTANBUL), move="trade", via=LAND_IST[1:-1]); conj(st)
    st.state("ottoman-area", active=True, state="new", area=hull(MECCA, CAIRO, ISTANBUL, ZABID, km=70))

    st.step("venice", "Venice and the Pope's blessing", "1600–1647", """Venice, linked to the Ottoman world by thriving trade, received coffee among its imports. Despite appeals to ban the "Muslim drink", Pope Clement VIII is said to have declared it a Christian beverage in 1600, after which coffee became more widely accepted in Europe; it had spread to Italy by then. Europe's first coffeehouse outside the Ottoman Empire opened in Venice in 1647.""",
            date=when(1600, end=(1647,)), camera={"center": [20.0, 41.5], "zoom": 4.3},
            entities=[ent("Venice", "Q641", role="first European coffeehouse outside the Ottoman Empire"),
                      ent("Pope Clement VIII", "Q170395", role="said to have approved the drink")])
    st.state("route", line=chain(RED1, RED2, LAND_CAIRO, LAND_IST, sea_chain(SEA_VEN)))
    st.state("venice", active=True)
    st.hide("caravan2")
    st.put("galley", start=list(ISTANBUL), at=list(VENICE), move="sail", via=SEA_VEN[1:-1]); conj(st)
    st.state("europe-area", active=True, state="new", area=hull(VENICE, (7.5, 45.0), (11.0, 41.5), (14.0, 40.8), km=60))

    st.step("england", "Oxford, England and France", "1637–1657", """In a diary entry of May 1637 John Evelyn recorded tasting coffee at Oxford, where it had been brought by Nathaniel Conopios of Crete, a student of Balliol College. Oxford's Queen's Lane Coffee House, established in 1654, still exists. Through the efforts of the East India Company coffee became popular in England, and it was introduced in France in 1657. Later, as king from 1660, Charles II briefly outlawed coffeehouses to quell perceived rebellion, and in the 18th century Londoners debated in coffeehouses.""",
            date=when(1637, end=(1657,)), camera={"center": [3.0, 49.0], "zoom": 4.6},
            entities=[ent("Oxford", "Q34217", role="coffee drinking by 1637"), ent("London", "Q84", role="coffeehouse debate, 18th century"),
                      ent("John Evelyn", "Q342712", role="diarist"), ent("Kingdom of France", "Q70972", role="coffee from 1657", show=True),
                      ent(*EIC, role="made coffee popular in England"),
                      ent("Charles II of England", "Q122553", role="briefly outlawed coffeehouses")])
    st.state("oxford", active=True); st.state("london", active=True)
    st.state("europe-area", area=hull(VENICE, OXFORD, LONDON, (2.35, 48.85), (5.37, 43.3), (11.0, 41.5), km=70))

    st.step("vienna", "Coffee after the siege of Vienna", "1683", """Coffee was introduced in Austria and Poland after the Ottoman defeat at the Battle of Vienna on 12 September 1683, when it was captured from the supplies of the defeated Turks. Up to the end of the 17th century Yemen was the world's main producer of coffee and Mocha the world's largest coffee shipping port, and by the 17th century coffee had surpassed the global spice trade.""",
            date=when(1683, 9), camera={"center": [16.0, 47.0], "zoom": 4.8},
            entities=[ent("Battle of Vienna", "Q200855", role="Ottoman defeat", show=False), ent(*OTTO, role="supply train captured", show=True),
                      ent("Mocha", "Q339258", role="world's largest coffee port")])
    st.state("vienna-site", active=True)
    st.state("europe-area", area=hull(VENICE, OXFORD, LONDON, (5.37, 43.3), VIENNA, (19.0, 52.2), km=80))

    st.step("java", "Java coffee reaches the Netherlands", "1711", """The Dutch East India Company was the first to import coffee on a large scale, and the Dutch later grew the crop in Java and Ceylon. Coffee was first grown on Java in 1699, and in 1711 the first Javanese coffee was exported to the Netherlands. Batavia was the Company's Asian capital and Amsterdam its headquarters, and its outpost at the Cape of Good Hope served Company ships on their journeys to and from East Asia. Until the end of the 17th century most of the world's coffee had come from Yemen.""",
            date=when(1711), camera={"center": [50.0, 22.0], "zoom": 1.9},
            entities=[ent(*VOC, role="first large-scale coffee importer", show=True), ent("Java", "Q3757", role="coffee grown from 1699"),
                      ent("Amsterdam", "Q727", role="receiving port")])
    st.state("route-voc", active=True, line=chain(SEA_VOC1, SEA_VOC2))
    st.state("java-area", active=True, state="new", area=hull(BATAVIA, (105.8, -6.4), km=35))
    st.put("voc-ship", start=list(BATAVIA), at=list(AMSTERDAM), move="sail", via=(SEA_VOC1[1:] + SEA_VOC2[1:-1])); conj(st)

    st.step("martinique", "A seedling to Martinique", "1720s", """Frenchman Gabriel de Clieu took a coffee plant to the French territory of Martinique in the 1720s, and much of the world's cultivated arabica descends from it. Coffee thrived in the climate and was conveyed across the Americas. Its plantations made Martinique the first coffee-growing area in the Western Hemisphere.""",
            date=when(1720, end=(1729,)), camera={"center": [-62.0, 15.0], "zoom": 6.0},
            entities=[ent("Martinique", "Q17054", role="Caribbean beachhead", show=True), ent("Kingdom of France", "Q70972", role="colonial power", show=True)])
    st.hide("voc-ship"); st.hide("galley")
    st.state("martinique", active=True)
    st.state("martinique-area", active=True, state="new", area=hull(MARTINIQUE, (-61.1, 14.45), (-60.9, 14.8), km=60))
    st.state("route-atl", active=True, line=chain(ATL))
    st.put("seedling", start=list(ATL[0]), at=list(MARTINIQUE), move="sail", via=ATL[1:-1]); conj(st)

    st.step("brazil-1727", "Brazil and Saint-Domingue", "1727–1788", """Coffee was introduced to Brazil in 1727, though its cultivation did not gather momentum until independence in 1822. Saint-Domingue, now Haiti, grew it from 1734 and by 1788 supplied half the world's coffee. The conditions the enslaved people worked in on its coffee plantations were a factor in the Haitian Revolution, and the coffee industry never fully recovered there. During the 18th century coffee drinking declined in Britain, giving way to tea, while in North America demand for coffee rose so much during the Revolutionary War that dealers hoarded scarce supplies and raised prices, partly because tea from British merchants was harder to get.""",
            date=when(1727, end=(1788,)), camera={"center": [-60.0, -1.0], "zoom": 2.6},
            entities=[ent("Saint-Domingue", "Q861551", role="half the world's coffee by 1788", show=True),
                      ent("Colonial Brazil", "Q2088324", role="introduced in 1727")])
    st.state("route-carib", active=True, line=chain(CARIB))
    st.state("sd-area", active=True, state="peak", area=hull((-72.4, 18.5), (-72.2, 19.7), (-71.9, 19.0), km=25))
    st.state("martinique-area", state="peak")

    st.step("brazil-1800", "Brazil rises", "1800–1852", """Brazil went from essentially no coffee exports in 1800 to being a significant regional producer in 1830 and the largest producer in the world by 1852. After independence in 1822, massive tracts of rainforest were cleared for coffee plantations, first around Rio de Janeiro and later São Paulo. In the 19th century, according to Captain Haines, colonial administrator of Aden, Mocha's coffee trade was captured by British-controlled Aden. In the latter half of the century many Central American countries took up coffee, almost all of them involved in the large-scale displacement and exploitation of indigenous people, and by 1860 the United States was already the world's largest coffee consumer. Those later phases lie beyond this story.""",
            date=when(1800, end=(1852,)), camera={"center": [-48.0, -20.0], "zoom": 4.4},
            entities=[ent("Empire of Brazil", "Q217230", role="largest producer by 1852", show=True)])
    st.state("brazil-area", active=True, state="peak", area=hull(RIO, SAOPAULO, SANTOS, (-46.5, -21.0), (-44.0, -21.5), km=150))
    st.state("sd-area", state="recovered")
    st.state("rio", active=True)
    st.hide("seedling")

    features = [
        city("harar", HARAR, "Harar", name="Harar", kind="city"),
        city("zeila", ZEILA, "Zeila", name="Zeila", qid="Q157800", kind="port"),
        city("zabid", ZABID, "Zabid", name="Zabid", qid="Q138986", kind="city"),
        city("mocha", MOCHA, "Mocha", name="Mocha", qid="Q339258", kind="port"),
        city("aden", ADEN, "Aden", name="Aden", qid="Q131694", kind="port"),
        city("jeddah", JEDDAH, "Jeddah", name="Jeddah", qid="Q374365", kind="port"),
        city("cairo", CAIRO, "Cairo", name="Cairo", qid="Q85", kind="city"),
        city("istanbul", ISTANBUL, "Istanbul", name="Istanbul", qid="Q406", kind="city"),
        city("venice", VENICE, "Venice", name="Venice", qid="Q641", kind="port"),
        city("oxford", OXFORD, "Oxford", name="Oxford", qid="Q34217", kind="city"),
        city("london", LONDON, "London", name="London", qid="Q84", kind="city"),
        site("vienna-site", VIENNA, "Battle of Vienna, 1683", "Battle of Vienna", "Q200855"),
        city("amsterdam", AMSTERDAM, "Amsterdam", name="Amsterdam", qid="Q727", kind="port"),
        city("batavia", BATAVIA, "Batavia", name="Batavia", qid="Q1199713", kind="port"),
        city("martinique", MARTINIQUE, "Martinique", name="Martinique", qid="Q17054", kind="site"),
        city("rio", RIO, "Rio de Janeiro", name="Rio de Janeiro", kind="port"),
        march("route", "Red Sea to Istanbul and Venice, c. 1450-1650", sea_chain(RED1), route_kind="trade"),
        march("route-atl", "Plant carried to Martinique (reconstructed)", sea_chain(ATL), route_kind="voyage"),
        march("route-carib", "Coffee carried on to Saint-Domingue (reconstructed)", sea_chain(CARIB), route_kind="voyage"),
        march("route-voc", "Dutch coffee lane, Batavia to Amsterdam", sea_chain(SEA_VOC1), route_kind="voyage"),
        region("origin", "spread", "Southeastern Ethiopia, early coffee use", hull(HARAR, ZEILA, km=60), side="ar"),
        region("yemen-area", "spread", "Coffee drinking in Yemen", hull(ZABID, MOCHA, km=40), side="ar"),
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
        intro="""Coffee as a drink appears to be a relatively recent development. There are some indications that its use spread from the 14th century among Islamized groups in southeastern Ethiopia, but the earliest reports of drinking come from Sufi circles in mid-15th-century Yemen, which supplied most of the world's coffee until the end of the 17th century. From Yemen it moved up the Red Sea to Jeddah and Cairo, into the coffeehouses of Istanbul, through Venice into Europe, and onward in the hands of Dutch and French planters to Java, Ceylon, Martinique and Saint-Domingue, and then to Brazil. The story follows that spread and stops where Brazil overtakes the rest, before Central America and the nineteenth-century mass market.""",
        outcome="In four centuries coffee left a single corner of the Red Sea and became a plantation crop across three continents; by 1852 Brazil led the world.",
        uncertainty="""There is no confirmed evidence, historical or archaeological, of coffee being drunk before the 15th century, and the origin tales (Kaldi, Sheikh Omar, the angel Gabriel) lack evidence. The accounts of who carried coffee to Yemen conflict. Istanbul's first coffeehouse is dated to 1555, in Tahtakale, and also to 1475, opened by traders from Damascus and Aleppo. Pope Clement VIII's approval of coffee in 1600 is given as fact in one account; another calls it a legend, says 1600 is the year often cited, and that it is not clear whether the story is true. Coffee growing in Saint-Domingue is dated from 1734, and Martinique, planted in the 1720s, is called the first coffee-growing area in the Western Hemisphere; another account, though, lists coffee among the plantation crops of the French colonisation of Hispaniola from 1665. Saint-Domingue's share is given as half the world's coffee by 1788, as about 60 percent of the coffee consumed in Europe in the 1780s, and as half of all the sugar and coffee consumed in Europe and the Americas by 1789. The Atlantic crossing to Martinique is generic. Every route (Red Sea, Jeddah to Cairo, Cairo to Istanbul, Istanbul to Venice, Batavia to Amsterdam, Martinique to Saint-Domingue) and every spread area is reconstructed from named places, not traced.""",
        legend=[{"swatch": "#92400e", "label": "Route (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Where coffee grew or was drunk (approximate)", "style": "fill"}],
        sources=[{"title": "Coffee — Wikipedia", "url": "https://en.wikipedia.org/wiki/Coffee", "kind": "web"},
                 {"title": "Adal Sultanate — Wikipedia", "url": "https://en.wikipedia.org/wiki/Adal_Sultanate", "kind": "web"},
                 {"title": "Zeila — Wikipedia", "url": "https://en.wikipedia.org/wiki/Zeila", "kind": "web"},
                 {"title": "Rasulid dynasty — Wikipedia", "url": "https://en.wikipedia.org/wiki/Rasulid_dynasty", "kind": "web"},
                 {"title": "Cairo — Wikipedia", "url": "https://en.wikipedia.org/wiki/Cairo", "kind": "web"},
                 {"title": "Ottoman Empire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ottoman_Empire", "kind": "web"},
                 {"title": "Pope Clement VIII — Wikipedia", "url": "https://en.wikipedia.org/wiki/Pope_Clement_VIII", "kind": "web"},
                 {"title": "Charles II of England — Wikipedia", "url": "https://en.wikipedia.org/wiki/Charles_II_of_England", "kind": "web"},
                 {"title": "London — Wikipedia", "url": "https://en.wikipedia.org/wiki/London", "kind": "web"},
                 {"title": "Battle of Vienna — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Vienna", "kind": "web"},
                 {"title": "Java — Wikipedia", "url": "https://en.wikipedia.org/wiki/Java", "kind": "web"},
                 {"title": "Dutch East India Company — Wikipedia", "url": "https://en.wikipedia.org/wiki/Dutch_East_India_Company", "kind": "web"},
                 {"title": "Martinique — Wikipedia", "url": "https://en.wikipedia.org/wiki/Martinique", "kind": "web"},
                 {"title": "Saint-Domingue — Wikipedia", "url": "https://en.wikipedia.org/wiki/Saint-Domingue", "kind": "web"}],
        sides=[{"id": "ar", "name": "Arabia and the Ottoman world", "color": "#92400e", "polity": {"name": OTTO[0], "wikidata": OTTO[1]}},
               {"id": "eu", "name": "Europe and its companies", "color": "#1d4ed8", "polity": {"name": VOC[0], "wikidata": VOC[1]}},
               {"id": "co", "name": "American colonies", "color": "#15803d"}],
        units=[{"id": "dhow", "side": "ar", "kind": "merchant_ship", "label": "Red Sea coffee ship"},
               {"id": "caravan1", "side": "ar", "kind": "caravan", "label": "Caravan to Cairo"},
               {"id": "caravan2", "side": "ar", "kind": "caravan", "label": "Caravan to Istanbul"},
               {"id": "galley", "side": "eu", "kind": "merchant_ship", "label": "Trade ship to Venice"},
               {"id": "voc-ship", "side": "eu", "kind": "merchant_ship", "label": "Company ship"},
               {"id": "seedling", "side": "co", "kind": "expedition", "label": "Coffee plant to Martinique"}],
        features=features,
    )
