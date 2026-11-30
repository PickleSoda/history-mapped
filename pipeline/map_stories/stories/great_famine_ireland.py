"""Great Famine (Ireland), 1845-1852 — map story builder (schema 3, migration).
Sources: the Wikipedia article "Great Famine (Ireland)" (sections on blight, government response,
charity, eviction, emigration, death toll), read through `brief` and `research`; town points from their P625.
Reconstructed: the blight regions, every sea lane (Irish Sea, Atlantic to Grosse Ile, New York and Boston,
the long route to Sydney) and the emigrant groups that ride them. No leg crosses the 180th meridian."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

DUBLIN = (-6.260, 53.350)
BELFAST = (-5.930, 54.597)
CORK = (-8.473, 51.900)
COBH = (-8.297, 51.851)
GALWAY = (-9.049, 53.272)
WESTPORT = (-9.539, 53.796)
SKIBBEREEN = (-9.264, 51.549)
LIVERPOOL = (-2.992, 53.407)
WIGHT = (-1.300, 50.700)
BALLINGARRY = (-7.540, 52.590)
GROSSE = (-70.672, 47.028)
QUEBEC = (-71.224, 46.816)
NEWYORK = (-74.006, 40.713)
BOSTON = (-71.060, 42.360)
SYDNEY = (151.210, -33.868)
DONEGAL = (-8.10, 54.75)       # conjectural corner of the hull, not a sourced point
ARMAGH = (-6.65, 54.35)        # conjectural corner of the hull

L_LIV = [DUBLIN, (-4.6, 53.65), LIVERPOOL]
L_ATL = [GALWAY, (-9.2, 53.225), (-9.45, 53.19), (-9.70, 53.185), (-10.0, 53.21), (-30.0, 49.5), (-50.0, 46.0),
         (-56.0, 46.45), (-59.5, 47.3)]  # Galway Bay, north of the Aran Islands, south of Burin and St Pierre, to Cabot Strait
L_GULF = [(-59.5, 47.3), (-63.0, 48.9), (-66.5, 49.5), (-68.3, 48.85), (-70.0, 47.7), GROSSE]
L_QC = [GROSSE, (-70.80, 46.96), (-70.90, 46.91), (-70.97, 46.875), (-71.02, 46.858), (-71.15, 46.856), (-71.20, 46.83),
        QUEBEC]               # the south channel of the Ile d'Orleans
CORK_OUT = [COBH, (-8.268, 51.83), (-8.262, 51.80), (-8.25, 51.77), (-8.32, 51.66)]  # out of Cork Harbour past Roches Point
L_NY = CORK_OUT + [(-8.6, 51.52), (-9.5, 51.32), (-12.0, 51.2), (-35.0, 45.0), (-55.0, 41.5), (-69.5, 40.3),
                   (-73.5, 40.3), (-73.97, 40.47), (-74.045, 40.6), (-74.03, 40.68), NEWYORK]  # off West Cork; the Narrows
L_BOS = [(-55.0, 41.5), (-65.0, 42.5), (-70.8, 42.3), BOSTON]
L_AUS = CORK_OUT + [(-12.0, 49.5), (-15.0, 38.0), (-18.5, 33.5), (-22.0, 20.0), (-24.0, 0.0), (-8.0, -30.0), (18.0, -38.0),
                    (60.0, -42.0), (110.0, -40.0), (142.8, -39.25), (146.5, -39.35), (147.6, -38.95), (148.6, -38.3),
                    (149.6, -38.0), (150.3, -37.6), (150.5, -36.0), (151.0, -35.2), (151.35, -34.3), (151.35, -33.84),
                    (151.25, -33.845), SYDNEY]  # west of Madeira; Bass Strait north of King Island; off Cape Howe

UK = ("United Kingdom of Great Britain and Ireland", "Q174193")


def build() -> dict:
    st = Story()

    st.step("blight-arrives", "Blight reaches Ireland", "August–September 1845", """
        In the summer of 1845 a rot new to Europe moved through the potato fields of Belgium, the Netherlands, northern
        France and southern England. The Gardeners' Chronicle reported a blight of unusual character on the Isle of Wight
        on 16 August. On 11 September the Freeman's Journal reported the disease in Irish potatoes, especially in the north,
        and on 13 September the Gardeners' Chronicle announced that the potato murrain had declared itself in Ireland. The
        government in London stayed optimistic for some weeks, as the reports it received conflicted. The blight was a
        European event, but in Ireland absentee landlordism and dependence on a single crop made its impact far greater.""",
            date=when(1845, 8, end=(1845, 9)), camera={"center": [-4.0, 52.8], "zoom": 5.0},
            entities=[ent(*UK, role="ruled Ireland from London", show=True)])
    st.state("wight", active=True)
    st.state("blightfirst", active=True)
    st.state("dublin", active=True)
    st.state("belfast", active=True)

    st.step("first-failure", "The harvest rots", "October–November 1845", """
        Only at harvest in October did the scale of the loss show. In mid-October Peel wrote that he found the reports very
        alarming, but allayed his fears by citing a tendency to exaggeration in Irish news. Estimates put the destroyed crop
        at between a third and a half of the cultivated acreage, and the Dublin Mansion House relief committee declared on
        19 November that well over a third of the potato crop had gone. That month Peel secretly bought maize and cornmeal
        worth 100,000 pounds from America; the first shipment reached Ireland only in February 1846. The historian
        F. S. L. Lyons called this response to the early, less severe phase of the famine prompt and relatively successful.""",
            date=when(1845, 10, end=(1845, 11)), camera={"center": [-7.5, 53.2], "zoom": 5.6},
            entities=[ent(*UK, show=True)])
    st.state("blightfirst", active=False)
    st.state("blightall", active=True)
    st.state("cork", active=True)
    st.state("galway", active=True)

    st.step("black-1846", "Three quarters lost", "Summer–autumn 1846", """
        The blight returned in 1846 and took about three quarters of the harvest. According to Cormac Ó Gráda, the first
        deaths from starvation were recorded that autumn. Over three million Irish people depended wholly on the potato, and
        hunger and famine were widespread. Peel's successor Russell and his Whig ministry trusted the market to bring in
        food, refused to interfere with the movement of food to England and halted the earlier relief. Their new public
        works employed between a third and half a million people by December 1846 but proved impossible to administer
        effectively.""",
            date=when(1846, end=(1846, 12)), camera={"center": [-7.5, 53.2], "zoom": 5.6},
            entities=[ent(*UK, role="Russell's Whig ministry", show=True)])
    st.state("blightall", active=True)
    st.state("westport", active=True)

    st.step("winter-1846", "Skibbereen and the soup kitchens", "December 1846 – March 1847", """
        Skibbereen in West Cork was one of the areas hardest hit in the winter of 1846 to 1847, and initiatives that began
        there inspired British relief efforts, among them the British Relief Association, the Queen's Letters and the
        government's soup kitchens. Founded on 1 January 1847, the Association raised money in England, America and
        Australia, helped by a Queen's Letter from Victoria. The Society of Friends tried to fill the gap left by the end of
        government relief. In January 1847 the government, realising that non-interference had failed, turned to a mix of
        workhouse relief and soup kitchens. The cost of the Poor Law fell mainly on local landlords, some of whom tried to
        reduce it by evicting their tenants, and the great mass of evictions came in 1847.""",
            date=when(1846, 12, end=(1847, 3)), camera={"center": [-8.3, 52.6], "zoom": 6.0},
            entities=[ent(*UK, show=True)])
    st.state("skibbereen", active=True)
    st.state("westhit", active=True)

    st.step("to-liverpool", "Across the Irish Sea", "1847 and after", """
        Short-distance emigrants, mainly to Britain, may have numbered 200,000 or more, and England, Scotland and South
        Wales were among the main destinations of the famine years. Liverpool saw a particularly strong influx: by 1851 at
        least a quarter of its people were Irish-born. The city came to be nicknamed Ireland's second capital, and in 1885
        it became the only place outside Ireland to elect an Irish nationalist to Parliament, T. P. O'Connor, re-electing
        him unopposed until he died in 1929. The newcomers would heavily influence the city's identity and culture.""",
            date=when(1847, end=(1851, 12)), camera={"center": [-4.5, 53.4], "zoom": 6.0},
            entities=[ent(*UK, show=True)])
    st.state("livroute", active=True, line=chain(L_LIV))
    st.state("liverpool", active=True)
    st.put("emliv", start=list(DUBLIN), at=list(LIVERPOOL), move="sail", via=L_LIV[1:-1])
    conj(st)

    st.step("grosse-ile", "Fever ships to Quebec", "1847", """
        More than 100,000 Irish sailed for Canada in 1847, and an estimated one in five died of disease and malnutrition.
        Canada could not close its ports to Irish ships, because it was part of the British Empire, and emigrants could get
        cheap passage in the holds of timber ships returning empty. Overcrowded, poorly maintained and badly provisioned
        vessels known as coffin ships sailed from small, unregulated harbours in the west of Ireland, and mortality was high.
        Ships were quarantined at Grosse Isle, an island in the St Lawrence near Quebec City, where thousands died. Toronto,
        with fewer than 20,000 people, received 38,000 Irish that year.""",
            date=when(1847, end=(1847, 12)), camera={"center": [-45.0, 50.0], "zoom": 3.0},
            entities=[ent(*UK, show=True)])
    st.state("atlroute", active=True, line=chain(L_ATL, L_GULF, L_QC))
    st.state("grosseile", active=True, state="infected")
    st.state("quebec", active=True)
    st.put("emcan", start=list(GALWAY), at=list(GROSSE), move="sail", via=L_ATL[1:] + L_GULF[1:-1])
    conj(st)

    st.step("new-york-boston", "Landfall in the American ports", "1847–1851", """
        In America most Irish became city-dwellers; with little money, many settled in the cities where their ships had
        landed. By 1850 the Irish made up about a quarter of the population of New York, Boston, Philadelphia and
        Baltimore. There were about a million long-distance emigrants between 1846 and 1851, mainly to North America; the
        1851 census gives 967,952. During the worst of the famine about 250,000 left in a single year, and western Ireland
        saw the most emigrants. Others went to Australia.""",
            date=when(1847, end=(1851, 12)), camera={"center": [38.0, 5.0], "zoom": 1.0},
            entities=[ent(*UK, show=True)])
    st.state("nyroute", active=True, line=chain(L_NY))
    st.state("bosroute", active=True, line=chain(L_BOS))
    st.state("ausroute", active=True, line=chain(L_AUS))
    st.state("cobh", active=True)
    st.state("newyork", active=True)
    st.state("boston", active=True)
    st.state("sydney", active=True)
    st.put("emus", start=list(COBH), at=list(NEWYORK), move="sail", via=L_NY[1:-1])
    conj(st)
    st.put("emaus", start=list(COBH), at=list(SYDNEY), move="sail", via=L_AUS[1:-1])
    conj(st)

    st.step("poor-law-1847", "The Poor Law and the Gregory clause", "June 1847", """
        In June 1847 the Poor Relief (Ireland) Act embodied the principle, popular in Britain, that Irish property must
        support Irish poverty, and the cost of relief fell mainly on local landlords. Its Gregory clause, a Tory amendment
        named for MP William Gregory, barred anyone holding more than a quarter acre from relief, so a farmer had to
        surrender his land to the landlord to be fed. Together these measures drove thousands of people off the land. Some
        landlords also gave relief through the conversionist practice called souperism.""",
            date=when(1847, 6), camera={"center": [-8.0, 53.0], "zoom": 5.8},
            entities=[ent(*UK, show=True)])
    st.hide("emliv"); st.hide("emcan"); st.hide("emus"); st.hide("emaus")

    st.step("ballingarry-1848", "Rising and a third bad harvest", "July 1848", """
        Seed potatoes had been scarce in 1847 and few were sown, so hunger continued despite average yields, and in 1848
        the yield was only two thirds of normal. Revolution was running across Europe that year, and on 29 July the Young
        Ireland rebellion, part of the wider Revolutions of 1848, was fought near Ballingarry in County Tipperary; it failed.
        Blight itself also fed the continental upheavals: its effect on the food supply had caused 100,000 deaths outside
        Ireland and influenced much of the unrest that culminated in the revolutions of 1848.""",
            date=when(1848, 7), camera={"center": [-8.0, 53.0], "zoom": 5.8},
            entities=[ent(*UK, show=True), ent("Young Ireland rebellion", "Q3321690", role="rising at Ballingarry"),
                      ent("Revolutions of 1848", "Q3588", role="the continental setting")])
    st.state("ballingarry", active=True)

    st.step("evictions", "Debt, auctions and evictions", "1849–1850", """
        The Incumbered Estates Act of 1849 let the creditors of indebted landlords have estates auctioned off at low
        prices. Wealthy British speculators bought them and took a harsh view of the tenants who stayed, raising rents and
        evicting them to create large cattle pastures. According to James S. Donnelly Jr., it is impossible to be sure how
        many were evicted: the police, who began counting only in 1849, recorded almost 250,000 people officially evicted
        between 1849 and 1854, a figure he considers an underestimate. West Clare and County Mayo were among the worst
        areas. By 1854 between 1.5 and 2 million Irish had left their country.""",
            date=when(1849, end=(1850, 12)), camera={"center": [-8.0, 53.2], "zoom": 5.5},
            entities=[ent(*UK, show=True)])
    st.state("westhit", active=True)

    st.step("census-1851", "Counting the loss", "1851–1852", """
        The census of 1851 counted 6,552,385 people, against 8,175,124 in 1841, a fall of over 1.5 million in ten years; the
        commissioners estimated that at the earlier rate of growth the population could have reached just over 9 million.
        They recorded 21,770 deaths from starvation in the previous decade and 400,720 from disease, fever above all, and
        acknowledged that the true number was probably higher: whole villages had been effaced. Later estimates vary:
        R. F. Foster gives at least 775,000 deaths and J. J. Lee at least 800,000, Joel Mokyr's county estimates run from
        1.1 to 1.5 million for 1846 to 1851, and the most widely accepted figure is one million. The famine ended by about
        1852, and Ireland's population went on falling for a century.""",
            date=when(1851, end=(1852, 12)), camera={"center": [-8.0, 53.2], "zoom": 5.0},
            entities=[ent(*UK, show=True)])
    st.state("blightall", active=False)
    st.state("westhit", active=True)

    features = [
        city("dublin", DUBLIN, "Dublin", name="Dublin", qid="Q1761", kind="port"),
        city("belfast", BELFAST, "Belfast", name="Belfast", qid="Q10686", kind="port"),
        city("cork", CORK, "Cork", name="Cork (city)", qid="Q36647", kind="port"),
        city("cobh", COBH, "Cove (Cobh)", name="Cóbh", qid="Q733093", kind="port"),
        city("galway", GALWAY, "Galway", name="Galway", qid="Q129610", kind="port"),
        city("westport", WESTPORT, "Westport", name="Westport, County Mayo", qid="Q1017331", kind="port"),
        city("skibbereen", SKIBBEREEN, "Skibbereen", name="Skibbereen", qid="Q1930746", kind="town"),
        city("liverpool", LIVERPOOL, "Liverpool", name="Liverpool", qid="Q24826", kind="port"),
        city("quebec", QUEBEC, "Quebec City", name="Quebec City", qid="Q2145", kind="port"),
        city("newyork", NEWYORK, "New York", name="New York", qid="Q60", kind="port"),
        city("boston", BOSTON, "Boston", name="Boston", qid="Q100", kind="port"),
        city("sydney", SYDNEY, "Sydney", name="Sydney", qid="Q3130", kind="port"),
        site("wight", WIGHT, "Isle of Wight, blight reported 16 August 1845", "Isle of Wight", "Q9679"),
        site("grosseile", GROSSE, "Grosse Isle quarantine station", "Grosse Isle", "Q3117068"),
        site("ballingarry", BALLINGARRY, "Ballingarry, July 1848", "Young Ireland rebellion", "Q3321690"),
        march("livroute", "Dublin to Liverpool", sea_chain(L_LIV), route_kind="migration"),
        march("atlroute", "Galway to Grosse Isle and Quebec", sea_chain(L_ATL + L_GULF[1:] + L_QC[1:]), route_kind="migration"),
        march("nyroute", "Cove to New York", sea_chain(L_NY), route_kind="migration"),
        march("bosroute", "To Boston", sea_chain(L_BOS), route_kind="migration"),
        march("ausroute", "Cove to Sydney by the Cape", sea_chain(L_AUS), route_kind="migration"),
        region("blightfirst", "spread", "First reports, autumn 1845",
               hull(BELFAST, DUBLIN, ARMAGH, km=25), side="irl", conjectural=True),
        region("blightall", "affected", "Blight across the island",
               hull(BELFAST, DONEGAL, WESTPORT, GALWAY, SKIBBEREEN, CORK, DUBLIN, km=15), side="irl", conjectural=True),
        region("westhit", "affected", "The hardest-hit west and south",
               hull(DONEGAL, WESTPORT, GALWAY, SKIBBEREEN, CORK, km=20), side="irl", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="great-famine-ireland", kind="migration",
        entity={"name": "Great Famine (Ireland)", "wikidata": "Q188371"},
        title="The Great Famine and the Irish emigration, 1845–1852", date_label="1845–1852", year=1845,
        period={"start": {"year": 1845, "month": 8}, "end": {"year": 1852, "month": 12}},
        camera={"center": [-8.0, 53.3], "zoom": 5.5},
        intro="""From 1845 to 1852 Ireland suffered a famine that killed roughly a million people, by the most widely accepted
        estimate, and drove over one million more to emigrate. The immediate cause was the potato blight that swept Europe,
        but the scale of the disaster owed much to a single-crop diet, to absentee landlords and to a government in London
        that, after the first season, trusted the market and limited relief. This story follows the blight from the Isle of
        Wight to Ireland, the hard winter at Skibbereen, and the emigrants' sea lanes to Liverpool, Grosse Isle and Quebec,
        New York, Boston and Sydney, and ends with the census that measured the loss.""",
        outcome="By the 1851 census Ireland had 6,552,385 people against 8,175,124 in 1841, and emigration continued.",
        uncertainty="""The blight regions are conjectural hulls drawn around named places. Every sea lane and its emigrant group is
        reconstructed: no departure ports, tracks or sailing dates are recorded beyond the small western harbours of the
        coffin ships, so Galway stands for those harbours, and Cove (Queenstown from 1849, now Cobh), Dublin and Sydney are
        assumed. The death toll is contested: the 1851 census commissioners recorded 21,770 deaths from starvation and
        400,720 from disease and called the count incomplete; R. F. Foster gives at least 775,000, J. J. Lee at least
        800,000 and Joel Mokyr 1.1 to 1.5 million for 1846 to 1851; the true figure likely lies between half a million and 1.5 million, and the most widely accepted estimate is one million.
        Grosse Isle deaths are given as over 5,000, or as over 3,000 on the island with over 5,000 buried there. Police
        recorded almost 250,000 people evicted in 1849 to 1854, an underestimate according to James S. Donnelly Jr., who
        puts the total with "voluntary" surrenders over 1846 to 1854 almost certainly above half a million; unsourced figures
        give 90,000 driven off the land in 1849, 104,000 in 1850 and some 50,000 families evicted in 1849 to 1854.
        Emigration totals vary by period: 1.5 to 2 million by 1854, at least 2.1 million in 1845 to 1855. The Gregory
        clause's limit is given both as more than and as at least a quarter acre.""",
        legend=[{"swatch": "#15803d", "label": "Emigrant sea lane (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Blight and hardest-hit areas (conjectural)", "style": "fill"}],
        sources=[{"title": "Great Famine (Ireland) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Great_Famine_(Ireland)", "kind": "web"}],
        sides=[{"id": "irl", "name": "Irish people", "color": "#15803d"},
               {"id": "uk", "name": "United Kingdom", "color": "#b91c1c",
                "polity": {"name": UK[0], "wikidata": UK[1]}}],
        units=[{"id": "emliv", "side": "irl", "kind": "group", "label": "Emigrants to Liverpool"},
               {"id": "emcan", "side": "irl", "kind": "group", "label": "Emigrants to Canada"},
               {"id": "emus", "side": "irl", "kind": "group", "label": "Emigrants to New York"},
               {"id": "emaus", "side": "irl", "kind": "group", "label": "Emigrants to Australia"}],
        features=features,
    )
