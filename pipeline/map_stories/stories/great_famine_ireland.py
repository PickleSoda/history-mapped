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
L_ATL = [COBH, (-12.0, 51.2), (-30.0, 48.5), (-50.0, 46.0), (-59.5, 47.3)]       # to Cabot Strait
L_GULF = [(-59.5, 47.3), (-63.0, 48.9), (-66.5, 49.5), (-68.3, 48.85), (-70.0, 47.7), GROSSE, QUEBEC]
L_NY = [COBH, (-12.0, 51.2), (-35.0, 45.0), (-55.0, 41.5), (-69.5, 40.3), (-73.5, 40.3), NEWYORK]
L_BOS = [(-55.0, 41.5), (-65.0, 42.5), (-70.8, 42.3), BOSTON]
L_AUS = [COBH, (-12.0, 49.5), (-15.0, 38.0), (-22.0, 20.0), (-24.0, 0.0), (-8.0, -30.0), (18.0, -38.0),
         (60.0, -42.0), (110.0, -40.0), (146.0, -39.5), (150.5, -36.0), SYDNEY]

UK = ("United Kingdom of Great Britain and Ireland", "Q174193")


def build() -> dict:
    st = Story()

    st.step("blight-arrives", "Blight reaches Ireland", "August–September 1845", """
        In the summer of 1845 a rot new to Europe moved through the potato fields of Belgium, the Netherlands, northern
        France and southern England. The Gardeners' Chronicle reported a blight of unusual character on the Isle of Wight
        on 16 August, and on 13 September announced that the potato murrain had declared itself in Ireland. Dublin papers
        spoke of the disease especially in the north. London stayed hopeful: reports conflicted, and Peel dismissed Irish
        news as prone to exaggeration. The blight was a European event, but only Ireland had millions living on one crop.""",
            date=when(1845, 8, end=(1845, 9)), camera={"center": [-4.0, 52.8], "zoom": 5.0},
            entities=[ent(*UK, role="ruled Ireland from London", show=True)])
    st.state("wight", active=True)
    st.state("blightfirst", active=True)
    st.state("dublin", active=True)
    st.state("belfast", active=True)

    st.step("first-failure", "The harvest rots", "October–November 1845", """
        Only at harvest in October did the scale of the loss show. Estimates put the destroyed crop at between a third and a
        half of the acreage under potatoes, and the Dublin Mansion House relief committee declared on 19 November that
        well over a third had gone. Peel's government acted quickly, secretly buying maize and cornmeal worth 100,000 pounds
        to hold prices down. Historians judge this first response prompt and fairly successful, because the loss was
        severe but not yet total, and the next season would show how much that had mattered.""",
            date=when(1845, 10, end=(1845, 11)), camera={"center": [-7.5, 53.2], "zoom": 5.6},
            entities=[ent(*UK, show=True)])
    st.state("blightfirst", active=False)
    st.state("blightall", active=True)
    st.state("cork", active=True)
    st.state("galway", active=True)

    st.step("black-1846", "Three quarters lost", "Summer–autumn 1846", """
        The blight returned in 1846 and took about three quarters of the harvest. This time the first recorded deaths from
        starvation came in the autumn, and hunger fell hardest on the west, where over three million people depended wholly
        on the potato. Peel's successor Russell and his Whig ministry trusted the market to bring in food, refused to stop
        grain leaving Ireland and wound down the earlier relief. Public works, begun as the substitute, employed between a
        third and half a million people by December 1846 and proved almost impossible to administer.""",
            date=when(1846, end=(1846, 12)), camera={"center": [-7.5, 53.2], "zoom": 5.6},
            entities=[ent(*UK, role="Russell's Whig ministry", show=True)])
    st.state("blightall", active=True)
    st.state("westhit", active=True)
    st.state("westport", active=True)

    st.step("winter-1846", "Skibbereen and the soup kitchens", "December 1846 – March 1847", """
        Winter 1846 to 1847 was among the worst of the famine, and Skibbereen in County Cork became its byword. Relief
        initiatives born there inspired the British Relief Association, founded on 1 January 1847, and the Queen's Letters
        that raised money in Britain, America and Australia. The Society of Friends stepped in where state aid had stopped.
        In January 1847 the government abandoned non-interference for a mix of workhouse relief and soup kitchens, which
        meant admitting that the earlier policy had failed. Landlords, charged for the poor rate, started to evict.""",
            date=when(1846, 12, end=(1847, 3)), camera={"center": [-8.3, 52.6], "zoom": 6.0},
            entities=[ent(*UK, show=True)])
    st.state("skibbereen", active=True)

    st.step("to-liverpool", "Across the Irish Sea", "1847 and after", """
        The nearest refuge was Britain. Short-distance emigrants, mostly to England, Scotland and South Wales, may number
        200,000 or more, and Liverpool took the greater share. By the 1851 census at least a quarter of its people had
        been born in Ireland. The port that handled the crossing was to be called Ireland's second capital, and in 1885 it
        returned an Irish nationalist to Parliament, T. P. O'Connor, and went on re-electing him unopposed until he died in
        1929. Many who landed there had no money to travel further, so the city absorbed them as it was.""",
            date=when(1847, end=(1851, 12)), camera={"center": [-4.5, 53.4], "zoom": 6.0},
            entities=[ent(*UK, show=True)])
    st.state("livroute", active=True, line=chain(L_LIV))
    st.state("liverpool", active=True)
    st.put("emliv", start=list(DUBLIN), at=list(LIVERPOOL), move="sail", via=L_LIV[1:-1])
    conj(st)

    st.step("grosse-ile", "Fever ships to Quebec", "1847", """
        More than 100,000 Irish sailed for Canada in 1847, and an estimated one in five died of disease or hunger. Canada
        could not shut its ports to them, because it belonged to the Empire, and cheap passage was to be had in the holds
        of timber ships returning empty. The overcrowded, poorly provisioned craft that left small western harbours were
        known as coffin ships. Quarantine fell on Grosse Isle in the St Lawrence below Quebec City, where over 5,000 died.
        Toronto, with fewer than 20,000 people, received 38,000 Irish that year.""",
            date=when(1847, end=(1847, 12)), camera={"center": [-45.0, 50.0], "zoom": 3.0},
            entities=[ent(*UK, show=True)])
    st.state("atlroute", active=True, line=chain(L_ATL, L_GULF))
    st.state("grosseile", active=True, state="infected")
    st.state("quebec", active=True)
    st.state("cobh", active=True)
    st.put("emcan", start=list(COBH), at=list(GROSSE), move="sail", via=L_ATL[1:] + L_GULF[1:-2])
    conj(st)

    st.step("new-york-boston", "Landfall in the American ports", "1847–1851", """
        Most emigrants who chose the United States arrived penniless and stayed in the city where their ship put them. By
        1850 the Irish made up about a quarter of the population of New York, Boston, Philadelphia and Baltimore. About a
        million people left Ireland on long voyages between 1846 and 1851, the 1851 census giving 967,952, and in the worst
        year roughly 250,000 went. Others took ships for Australia: here Sydney stands as the destination, and the long
        route south round the Cape of Good Hope is reconstructed, since the sources give no ports or tracks.""",
            date=when(1847, end=(1851, 12)),
            entities=[ent(*UK, show=True)])
    st.state("nyroute", active=True, line=chain(L_NY))
    st.state("bosroute", active=True, line=chain(L_BOS))
    st.state("ausroute", active=True, line=chain(L_AUS))
    st.state("newyork", active=True)
    st.state("boston", active=True)
    st.state("sydney", active=True)
    st.put("emus", start=list(COBH), at=list(NEWYORK), move="sail", via=L_NY[1:-1])
    conj(st)
    st.put("emaus", start=list(COBH), at=list(SYDNEY), move="sail", via=L_AUS[1:-1])
    conj(st)

    st.step("poor-law-1847", "The Poor Law and the Gregory clause", "June 1847", """
        In June 1847 the Poor Relief Act put the principle that Irish property must support Irish poverty into law, and the
        cost of relief fell on local landlords. The Gregory clause, named for MP William Gregory, barred anyone holding more
        than a quarter acre from relief, so a farmer had to surrender his land to be fed. Landlords seeking to cut their
        poor rates evicted: 90,000 people were driven off the land in 1849 and 104,000 in 1850. Some also offered soup in
        return for conversion, the practice called souperism.""",
            date=when(1847, 6), camera={"center": [-8.0, 53.0], "zoom": 5.8},
            entities=[ent(*UK, show=True)])
    st.hide("emliv"); st.hide("emcan"); st.hide("emus"); st.hide("emaus")

    st.step("ballingarry-1848", "Rising and a third bad harvest", "July 1848", """
        The potato yield in 1848 was only two thirds of the normal, so hunger continued after the near-total losses of
        1846 and the few seed potatoes planted in 1847. Revolution was running across Europe that year, and in late July
        the Young Ireland rebellion broke out at Ballingarry in County Tipperary, the Irish strand of that year's unrest. Blight itself also fed the
        continental upheavals, since it had caused 100,000 deaths outside Ireland and influenced much of the unrest that
        culminated in the revolutions of 1848.""",
            date=when(1848, 7), camera={"center": [-8.0, 53.0], "zoom": 5.8},
            entities=[ent(*UK, show=True), ent("Young Ireland rebellion", "Q3321690", role="rising at Ballingarry"),
                      ent("Revolutions of 1848", "Q3588", role="the continental setting")])
    st.state("ballingarry", active=True)

    st.step("evictions", "Debt, auctions and evictions", "1849–1850", """
        The Incumbered Estates Act of 1849 let the creditors of indebted landlords have estates auctioned off cheaply. Rich
        British buyers bought them and took a harsh view of those who stayed, raising rents and clearing tenants for cattle
        pasture. Between 1849 and 1854 some 50,000 families were evicted. Emigration from the west continued, so the places
        hardest hit lost population twice over, first to death and then to the emigrant ships. Between 1.5 and 2 million
        people left Ireland by 1854.""",
            date=when(1849, end=(1850, 12)), camera={"center": [-8.0, 53.2], "zoom": 5.5},
            entities=[ent(*UK, show=True)])
    st.state("westhit", active=True)

    st.step("census-1851", "Counting the loss", "1851–1852", """
        The census of 1851 counted 6,552,385 people, against 8,175,124 in 1841, a fall of over 1.5 million in ten years, when
        the earlier rate of growth would have given over 9 million. The commissioners recorded 21,770 deaths from starvation
        and 400,720 from disease, mainly fever and dysentery, and admitted the count was low: whole villages had vanished.
        Later estimates run from at least 775,000 to between 1 and 1.5 million deaths, and the famine ended by about 1852
        with an Ireland that continued to lose people for generations.""",
            date=when(1851, end=(1852, 12)), camera={"center": [-8.0, 53.2], "zoom": 5.0},
            entities=[ent(*UK, show=True)])
    st.state("blightall", active=False)
    st.state("westhit", active=True)

    features = [
        city("dublin", DUBLIN, "Dublin", name="Dublin", qid="Q1761", kind="port"),
        city("belfast", BELFAST, "Belfast", name="Belfast", qid="Q10686", kind="port"),
        city("cork", CORK, "Cork", name="Cork (city)", qid="Q36647", kind="port"),
        city("cobh", COBH, "Cobh", name="Cóbh", qid="Q733093", kind="port"),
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
        march("atlroute", "Cobh to Grosse Isle and Quebec", sea_chain(L_ATL + L_GULF[1:]), route_kind="migration"),
        march("nyroute", "Cobh to New York", sea_chain(L_NY), route_kind="migration"),
        march("bosroute", "To Boston", sea_chain(L_BOS), route_kind="migration"),
        march("ausroute", "Cobh to Sydney by the Cape", sea_chain(L_AUS), route_kind="migration"),
        region("blightfirst", "spread", "First reports, autumn 1845",
               hull(BELFAST, DUBLIN, ARMAGH, km=25), side="irl", conjectural=True),
        region("blightall", "affected", "Blight across the island, 1845–1849",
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
        intro="""From 1845 to 1852 Ireland suffered a famine in which between 775,000 and 1.5 million people died and over one
        million more emigrated. The immediate cause was the potato blight that swept Europe, but the disaster rested on a
        single-crop diet, on absentee landlords and on a government in London that, after the first season, trusted the market
        and limited relief. This story follows the blight from the Isle of Wight to Ireland, the worst winters in the
        west, and the emigrants' sea lanes to Liverpool, Grosse Isle and Quebec, New York, Boston and Sydney, and ends with
        the census that measured the loss.""",
        outcome="By the 1851 census Ireland had 6.55 million people against 8.18 million ten years earlier, and emigration continued.",
        uncertainty="""The blight regions are hulls drawn around named places (conjectural), not surveyed boundaries. Every sea lane
        and the groups that sail them are reconstructed: the sources name destinations, not ports of departure, tracks or
        dates, so the Atlantic routes, the Irish Sea lane and the route to Sydney round the Cape are drawn by the usual sailing
        practice. Emigration steps are dated by the periods the sources give. Death toll estimates differ: the 1851 census
        gives about 420,000 recorded deaths, later scholars say at least 775,000, up to 1 to 1.5 million.""",
        legend=[{"swatch": "#15803d", "label": "Emigrant sea lane (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Blight and hardest-hit areas (conjectural)", "style": "fill"}],
        sources=[{"title": "Great Famine (Ireland) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Great_Famine_(Ireland)", "kind": "web"}],
        sides=[{"id": "irl", "name": "Irish people", "color": "#15803d"},
               {"id": "uk", "name": "United Kingdom", "color": "#b91c1c",
                "polity": {"name": UK[0], "wikidata": UK[1]}}],
        units=[{"id": "emliv", "side": "irl", "kind": "group", "label": "Emigrants to Liverpool"},
               {"id": "emcan", "side": "irl", "kind": "group", "label": "Emigrants to Canada"},
               {"id": "emus", "side": "irl", "kind": "group", "label": "Emigrants to New York"},
               {"id": "emaus", "side": "irl", "kind": "group", "label": "Emigrants to Sydney"}],
        features=features,
    )
