"""Rum-running in the Prohibition era, 1920-1933 — map story builder (schema 3, trade_route).
Sources: Wikipedia articles Rum-running, Prohibition in the United States, Prohibition in Canada and
William McCoy (rum runner), read through `brief` and `research`.
Anchors: ports and cities from their P625 (Nassau, Bimini, Saint-Pierre, Detroit, Windsor, Galveston, Danzig,
Hamburg, Tallinn, San Francisco, Los Angeles, Miami, Kiel).
Reconstructed: every sea lane and lane across the Detroit River (the sources name ends of a run, not tracks),
the Rum Row areas off New Jersey (the sources give the 3-mile and 12-mile limits and the New Jersey coast, not
a map), the position of McCoy's capture and every ship position."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
NASSAU = (-77.339, 25.078)      # Q2467 P625
BIMINI = (-79.25, 25.733)       # Q863476 P625
MIAMI = (-80.194, 25.774)       # places (OSM)
NEWYORK = (-74.006, 40.713)     # Q60 P625
SPM = (-56.178, 46.778)         # Saint-Pierre, Q185678 P625
DETROIT = (-83.047, 42.332)     # Q12439 P625
WINDSOR = (-83.035, 42.317)     # Q182625 P625
GALVESTON = (-94.795, 29.301)   # Q135744 P625
SANFRAN = (-122.419, 37.775)    # Q62 P625
LOSANG = (-118.244, 34.052)     # Q65 P625
HAMBURG = (10.0, 53.55)         # Q1055 P625
KIEL = (10.14, 54.33)           # approximate (conjectural)
DANZIG = (18.67, 54.40)         # port of the Free City (approximate)
TALLINN = (24.757, 59.437)      # places (OSM)
FREEPORT = (-73.584, 40.658)    # Freeport, New York (OSM)
HOLLYHILL = (-81.038, 29.244)   # McCoy's hometown (OSM)

ROWROW = (-73.9, 40.2)          # conjectural: ships anchored just beyond three miles off New Jersey
ROWROW12 = (-73.65, 40.15)      # conjectural: beyond twelve miles after April 1924
CAPTURE = (-73.93, 40.1)        # conjectural: "just outside U.S. territorial waters", Nov 1923 (no position given)

# Sea lanes, as waypoint segments.
BIM_MIA = [BIMINI, (-79.9, 25.76), (-80.06, 25.77)]
# Nassau out by the Northwest Providence Channel, round West End, then north in the Florida Strait.
NAS_ROW1 = [(-77.32, 25.12), (-77.8, 26.05), (-78.6, 26.2), (-79.3, 26.4), (-79.6, 27.2), (-79.5, 28.5)]
NAS_ROW2 = [(-79.5, 28.5), (-79.0, 31.0), (-75.9, 34.2), (-74.5, 35.1), (-74.0, 37.5), (-73.7, 39.4), ROWROW]
SPM_ROW = [(-56.2, 46.7), (-58.0, 45.7), (-59.0, 44.0), (-62.0, 42.8), (-65.6, 42.4), (-67.5, 41.2), (-70.0, 40.4),
           (-72.5, 40.2), ROWROW]
DET_LANE = [WINDSOR, (-83.041, 42.324), DETROIT]
GULF_BAH = [(-77.32, 25.12), (-77.8, 26.05), (-78.6, 26.2), (-79.3, 26.3), (-79.7, 25.5), (-80.05, 24.9),
            (-80.7, 24.55), (-81.8, 24.2), (-84.0, 25.0), (-86.5, 28.0), (-88.0, 29.2)]
GULF_E = [(-88.0, 29.2), (-89.5, 28.6), (-91.5, 28.8), (-93.5, 29.3), GALVESTON]
GULF_MEX = [(-96.5, 26.0), (-95.5, 28.0), (-94.9, 29.2)]
# Down the west coast from the Strait of Juan de Fuca (Canada named, no port) to San Francisco, then Los Angeles.
WEST = [(-124.9, 48.45), (-125.1, 47.0), (-124.8, 44.5), (-124.8, 42.8), (-124.7, 40.4), (-123.95, 38.9),
        (-123.4, 38.2), (-122.75, 37.7), (-122.3, 36.6), (-121.95, 35.7), (-121.0, 34.45), (-120.3, 34.3),
        (-119.6, 34.25), (-119.0, 33.95), (-118.55, 33.82)]
# Danzig north, west of Saaremaa and Hiiumaa, into the Gulf of Finland.
DAN_FIN = [(18.72, 54.45), (19.2, 55.0), (20.3, 57.0), (20.9, 58.0), (21.4, 59.0), (22.5, 59.4), (24.0, 59.75),
           (24.9, 60.0)]
HAM_KIEL = [HAMBURG, (9.2, 53.85)]

US = ("United States", "Q30")
CAN = ("Canada", "Q16")
BAH = ("British Bahamas", "Q131612041")
FIN = ("Finland", "Q33")
DAN = ("Free City of Danzig", "Q216173")
FRA = ("French colonial empire", "Q179023")
NFL = ("Newfoundland", "Q38610")
USCG = ("United States Coast Guard", "Q11224")
MCCOY = ("William McCoy", "Q1658466")
VOLSTEAD = ("Volstead Act", "Q1613068")


def build() -> dict:
    st = Story()

    # 1 ── the law and the first run
    st.step("dry-law", "A dry nation and a wet sea", "January 1920", """
        The Eighteenth Amendment, ratified in January 1919, took effect a year later, and the Volstead Act defined
        which drinks were prohibited. Distilleries and breweries in Canada, Mexico and the Caribbean flourished as their
        products were consumed by visiting Americans or smuggled into the United States. The
        Bahamas, a British colony, became a hub for rum-running. From Bimini, in the western Bahamas, ships carried
        cheap Caribbean rum to Florida speakeasies, and Captain Bill McCoy brought rum into south Florida through
        Government Cut, the channel into the port of Miami. Rum's cheapness made it a low-profit cargo, though, and
        the trade soon moved to better goods.""",
            date=when(1920, 1), camera={"center": [-79.0, 26.5], "zoom": 5.2},
            entities=[ent(*US, role="prohibited alcohol", show=True),
                      ent(*BAH, role="hub for rum-running"),
                      ent("Eighteenth Amendment", "Q156784", role="began national prohibition"),
                      ent(*VOLSTEAD, role="defined intoxicating liquor"),
                      ent("Bimini", "Q863476", role="first smuggling base")])
    st.state("lane-bimini", active=True, line=chain(BIM_MIA))
    st.state("bimini", active=True)
    st.state("miami", active=True)
    st.put("bimini-boat", start=list(BIMINI), at=list(BIM_MIA[-1]), move="trade", via=BIM_MIA[1:-1])
    conj(st)

    # 2 ── Nassau to Rum Row
    st.step("rum-row", "Rum Row off New Jersey", "1920 onward", """
        Rum-runners soon traded for whisky, gin and champagne, which sold dearly in New York, Boston and Chicago. The
        trick credited to Bill McCoy was to keep a large ship just outside the three-mile limit and sell to local
        fishermen and small boat captains who slipped ashore in any creek. McCoy worked from Nassau and Bimini
        and spent most of his time off New Jersey. The line of waiting ships was called Rum Row, and it grew
        biggest off New York and Philadelphia, where as many as sixty ships lay at once.""",
            date=when(1920, end=(1924, 4)), camera={"center": [-76.0, 32.5], "zoom": 4.3},
            entities=[ent(*MCCOY, role="rum-runner"),
                      ent("New Jersey", "Q1408", role="coast of the Row", show=True),
                      ent("Nassau", "Q2467", role="loading port"),
                      ent("New York", "Q60", role="main market")])
    st.hide("bimini-boat")
    st.state("lane-nassau", active=True, line=chain(NAS_ROW1, NAS_ROW2))
    st.state("nassau", active=True)
    st.state("newyork", active=True)
    st.state("rowrow", active=True)
    st.put("mccoy", start=list(NASSAU), at=list(ROWROW), move="trade", via=NAS_ROW1 + NAS_ROW2[:-1])
    conj(st)
    st.note(offset(ROWROW, east=60_000, north=0), "Up to 60 ships at once", "event")

    # 3 ── the fleet
    st.step("fleets", "Ships built for the trade", "1920s", """
        The first rum-runners were fishing boats such as the schooner Nellie J. Banks, excursion boats and small
        merchant craft. As the stakes rose the ships grew larger and more specialised. Converted fishing ships such as
        McCoy's Tomoka waited on Rum Row and were soon joined by small motor freighters built in Nova Scotia, with
        low grey hulls, hidden compartments and powerful wireless sets, while fast shore boats carried aircraft
        engines, machine guns and armour. Some builders, such as Fred and Mirto Scopinich's Freeport Point Shipyard,
        supplied both sides. Most of the Coast Guard's patrol boats were 75-foot craft with a top speed of about
        twelve knots. A rum-running captain could make several hundred thousand dollars a year; the Commandant of the
        Coast Guard earned $6,000.""",
            date=when(1920, end=(1924, 4)), camera={"center": [-73.8, 40.2], "zoom": 7.0},
            entities=[ent(*USCG, role="enforcement at sea", show=False),
                      ent(*MCCOY, role="rum-runner")])
    st.put("cutter", at=offset(ROWROW, east=15_000, north=-20_000))
    st.put("shore-boat", start=list(offset(ROWROW, east=-5_000, north=10_000)), at=list(offset(NEWYORK, east=8_000, north=-30_000)),
           move="trade", via=[offset(ROWROW, east=-18_000, north=20_000)])
    conj(st)

    # 4 ── Detroit River
    st.step("detroit", "Whisky across the Detroit River", "1920-1927", """
        The Detroit River, part of the border with Canada, was notoriously difficult to control. Ontario had its own
        prohibition from 1916, yet it let breweries and distilleries stay open for the export market, and the
        "export" might be a small boat from Windsor across the river to Detroit. Hiram Walker founded the distillery
        that made Canadian Club, and Rocco Perri of Hamilton exported liquor from old Canadian distilleries to the
        United States. Rum-runners also used the Great Lakes and the Saint Lawrence. Ontario's own law lasted until
        1927.""",
            date=when(1920, end=(1927, 12)), camera={"center": [-83.04, 42.32], "zoom": 10.0},
            entities=[ent(*CAN, role="source of whisky", show=True),
                      ent("Windsor", "Q182625", role="export point"),
                      ent("Detroit", "Q12439", role="importing city"),
                      ent("Hiram Walker", "Q3308917", role="founded the Canadian Club distillery")])
    st.hide("mccoy")
    st.hide("cutter")
    st.hide("shore-boat")
    st.state("lane-detroit", active=True, line=chain(DET_LANE))
    st.state("windsor", active=True)
    st.state("detroit", active=True)
    st.put("river-boats", start=list(WINDSOR), at=list(DETROIT), move="trade", via=[DET_LANE[1]])
    conj(st)

    # 5 ── Saint-Pierre
    st.step("saint-pierre", "The French islands", "1920s", """
        Saint-Pierre and Miquelon, French islands south of Newfoundland, were an important base for well-known
        smugglers, among them Al Capone and McCoy, who did most of his dealing on Rum Row off New Jersey. In Nova
        Scotia, Halifax's seaport culture lessened support for the provincial ban and made it hard to enforce.""",
            date=when(1920, end=(1933, 12)), camera={"center": [-64.0, 43.5], "zoom": 4.2},
            entities=[ent(*FRA, role="owner of the islands", show=True),
                      ent("Saint-Pierre", "Q185678", role="smuggling base"),
                      ent(*NFL, role="neighbouring dominion", show=True)])
    st.hide("river-boats")
    st.state("lane-spm", active=True, line=chain(SPM_ROW))
    st.state("spm", active=True)
    st.put("spm-ship", start=list(SPM), at=list(ROWROW), move="trade", via=SPM_ROW[1:-1])
    conj(st)

    # 6 ── Gulf and Pacific coasts
    st.step("other-coasts", "The Gulf and the Pacific coasts", "1920s", """
        Rum Row was not the only front for the Coast Guard. The Gulf of Mexico teemed with ships running liquor from
        Mexico and the Bahamas to Galveston, the Louisiana swamps and the Alabama coast. Rum-runners also made the
        trip through Canada and down the west coast to San Francisco and Los Angeles. Valleys, mountains, lakes and
        swamps, long seaways and ports, and the borders with Canada and Mexico made it very hard for Prohibition
        agents, short of resources, to stop the bootleggers.""",
            date=when(1920, end=(1933, 12)), camera={"center": [-100.0, 30.0], "zoom": 3.4},
            entities=[ent(*US, role="long coast to guard", show=True),
                      ent("Galveston", "Q135744", role="Gulf landing")])
    st.hide("spm-ship")
    st.state("lane-gulf", active=True, line=chain(GULF_BAH, GULF_E))
    st.state("lane-mex", active=True, line=chain(GULF_MEX))
    st.state("lane-west", active=True, line=chain(WEST))
    st.state("galveston", active=True)
    st.state("sanfran", active=True)
    st.state("losang", active=True)
    st.put("gulf-ship", start=list(NASSAU), at=list(GALVESTON), move="trade", via=GULF_BAH[1:] + GULF_E[1:-1])
    conj(st)
    st.put("west-ship", start=list(WEST[0]), at=list(WEST[-1]), move="trade", via=WEST[1:-1])
    conj(st)

    # 7 ── capture of the Tomoka
    st.step("seneca", "The Seneca takes the Tomoka", "November 1923", """
        McCoy became a main target of Assistant Attorney General Mabel Walker Willebrandt. In November 1923 the
        Coast Guard cutter Seneca, with orders to take him even in international waters, met the Tomoka, a schooner
        McCoy had placed under British registry, just outside American territorial waters. By McCoy's own account he
        sailed off with the boarding party aboard, put them back on the Seneca when they pleaded, and surrendered
        after the cutter fired four-inch shells. He pleaded guilty and served nine months in a New Jersey jail.""",
            date=when(1923, 11), camera={"center": [-73.8, 40.1], "zoom": 7.5},
            entities=[ent(*MCCOY, role="captain of the Tomoka"),
                      ent(*USCG, role="cutter Seneca", show=False)])
    st.hide("gulf-ship")
    st.hide("west-ship")
    st.put("mccoy", start=list(NASSAU), at=list(CAPTURE), move="trade", via=NAS_ROW1 + NAS_ROW2[:-1], state="captured", by="law")
    conj(st)
    st.put("cutter", at=offset(CAPTURE, east=4_000, north=-3_000))
    st.state("capture", active=True)

    # 8 ── twelve miles
    st.step("twelve-miles", "Twelve miles out", "21 April 1924", """
        An act of Congress of 21 April 1924 pushed the limit from three miles to twelve, which made the trip harder
        for smaller, less seaworthy craft, and the Row had to anchor farther out. Ships taken were often sold at
        auction shortly after a trial, frequently back to their owners, and some were captured three or four times
        before they were finally sunk or retired.""",
            date=when(1924, 4), camera={"center": [-73.8, 40.1], "zoom": 7.0},
            entities=[ent("United States Congress", "Q11268", role="extended the limit"),
                      ent(*USCG, role="patrols")])
    st.hide("mccoy")
    st.state("rowrow", area=hull((-73.5, 40.33), (-73.4, 39.9), (-73.8, 39.4), (-73.95, 39.35), km=5))
    st.put("cutter", at=offset(ROWROW12, east=0, north=-20_000))
    st.put("spm-ship", start=list(SPM), at=list(ROWROW12), move="trade", via=SPM_ROW[1:-1])
    conj(st)

    # 9 ── Baltic
    st.step("baltic", "The Baltic's Rum Row", "1925", """
        A similar trade ran in northern Europe. Finland banned alcohol totally from 1919 to 1931, Norway restricted
        liquor over 20 per cent from 1917 to 1927, and Sweden's Bratt system heavily restricted the sale of alcohol.
        Rectified spirit from Germany, Poland and the Netherlands left legally and tax-free on large ships from
        Hamburg, Tallinn, Kiel and especially the Free City of Danzig. The ships stayed in international waters and
        small boats landed the cargo. Despite efforts led by Finland, among them the Helsinki Convention of 1925,
        smugglers got round the laws, for instance with flags of convenience.""",
            date=when(1925), camera={"center": [17.0, 57.5], "zoom": 4.6},
            entities=[ent(*FIN, role="total ban 1919-1931", show=True),
                      ent(*DAN, role="main export port", show=True),
                      ent("Hamburg", "Q1055", role="spirit port")])
    st.hide("spm-ship")
    st.hide("cutter")
    st.state("lane-baltic", active=True, line=chain(DAN_FIN))
    st.state("hamburg", active=True)
    st.state("kiel", active=True)
    st.state("danzig", active=True)
    st.state("tallinn", active=True)
    st.put("spirit-ship", start=list(DANZIG), at=[24.9, 60.0], move="trade", via=DAN_FIN[1:-1])
    conj(st)

    # 10 ── Ontario repeal
    st.step("ontario", "Ontario ends its law", "1927", """
        In 1927, after the Ferguson government won re-election on a platform that included repeal of the Ontario
        Temperance Act, the province replaced it with the Liquor Control Act and created the Liquor Control Board of
        Ontario. New Brunswick also dropped prohibition that year. From 1921 to 1925 five provinces had already
        repealed, and Quebec had legalised spirits in government stores. Across the river, national prohibition in
        the United States lasted until 1933.""",
            date=when(1927), camera={"center": [-83.04, 42.32], "zoom": 10.0},
            entities=[ent(*CAN, role="provinces repealing", show=True),
                      ent("Windsor", "Q182625", role="export point")])
    st.hide("spirit-ship")
    st.put("river-boats", start=list(WINDSOR), at=list(DETROIT), move="trade", via=[DET_LANE[1]])
    conj(st)

    # 11 ── wet tide
    st.step("wet-tide", "The wet tide rises", "1930-1931", """
        Nova Scotia dropped prohibition in 1930 after a referendum held in October 1929. The Wickersham Commission's
        report of 7 January 1931 documented the widespread evasion of Prohibition. In the same year Finland ended its
        total ban. Before 1920 about 14 per cent of federal, state and
        local tax revenue in the United States had come from alcohol, and when the Great Depression cut tax revenue,
        governments needed that income.""",
            date=when(1930, end=(1931, 12)), camera={"center": [-62.0, 44.5], "zoom": 4.4},
            entities=[ent("Halifax", "Q2141", role="Nova Scotia's port"),
                      ent(*US, role="Wickersham report", show=True)])
    st.hide("river-boats")
    st.state("lane-baltic", active=False)

    # 12 ── beer
    st.step("beer", "Beer and light wine return", "22 March 1933", """
        On 22 March 1933 Franklin Roosevelt signed the Cullen-Harrison Act, which allowed the manufacture and sale of
        3.2 per cent beer and light wines, against the 0.5 per cent limit of the Volstead Act; the act took effect on
        7 April. Roosevelt's 1932 platform had included repeal of the Eighteenth Amendment. In St Louis the major
        brewery had 50,000 barrels of beer ready for distribution from 22 March and was the first producer to
        resupply the market.""",
            date=when(1933, 3), camera={"center": [-90.0, 38.0], "zoom": 3.6},
            entities=[ent("Cullen-Harrison Act", "Q4880101", role="legalised 3.2% beer"),
                      ent(*US, role="repealing", show=True)])
    st.state("rowrow", active=False)

    # 13 ── repeal
    st.step("repeal", "Repeal and what remained", "5 December 1933", """
        The Twenty-first Amendment was ratified on 5 December 1933, when Utah became the 36th state to approve it,
        and ended national prohibition. Many bootleggers and suppliers moved into the legal liquor business, and some
        crime syndicates spread their protection rackets to legal liquor sales. Smuggling did not end with repeal:
        bootlegging in dry areas of the Appalachian United States went on into the 1970s.""",
            date=when(1933, 12), camera={"center": [-77.0, 36.0], "zoom": 3.4},
            entities=[ent("Twenty-first Amendment", "Q213443", role="repealed prohibition"),
                      ent(*US, role="end of prohibition", show=True)])
    for fid in ("lane-bimini", "lane-nassau", "lane-spm", "lane-detroit", "lane-gulf", "lane-mex", "lane-west"):
        st.state(fid, active=False)

    features = [
        city("bimini", BIMINI, "Bimini", name="Bimini", qid="Q863476", kind="port"),
        city("nassau", NASSAU, "Nassau", name="Nassau", qid="Q2467", kind="port"),
        city("miami", MIAMI, "Miami", kind="port"),
        city("newyork", NEWYORK, "New York", name="New York", qid="Q60", kind="port"),
        city("spm", SPM, "Saint-Pierre", name="Saint-Pierre", qid="Q185678", kind="port"),
        city("windsor", WINDSOR, "Windsor", name="Windsor", qid="Q182625", kind="city"),
        city("detroit", DETROIT, "Detroit", name="Detroit", qid="Q12439", kind="city"),
        city("galveston", GALVESTON, "Galveston", name="Galveston", qid="Q135744", kind="port"),
        city("sanfran", SANFRAN, "San Francisco", name="San Francisco", qid="Q62", kind="port"),
        city("losang", LOSANG, "Los Angeles", name="Los Angeles", qid="Q65", kind="port"),
        city("hamburg", HAMBURG, "Hamburg", name="Hamburg", qid="Q1055", kind="port"),
        city("kiel", KIEL, "Kiel", kind="port"),
        city("danzig", DANZIG, "Danzig", kind="port"),
        city("tallinn", TALLINN, "Tallinn", kind="port"),
        site("capture", CAPTURE, "Tomoka taken by the Seneca, 1923 (position conjectural)", "Capture of the Tomoka", None, conjectural=True),
        march("lane-bimini", "Bimini to Miami", sea_chain(BIM_MIA), route_kind="trade"),
        march("lane-nassau", "Nassau to Rum Row", sea_chain(NAS_ROW1, NAS_ROW2), route_kind="trade"),
        march("lane-spm", "Saint-Pierre to Rum Row", sea_chain(SPM_ROW), route_kind="trade"),
        march("lane-detroit", "Windsor to Detroit", chain(DET_LANE), route_kind="trade"),
        march("lane-gulf", "Bahamas to Galveston", sea_chain(GULF_BAH, GULF_E), route_kind="trade"),
        march("lane-mex", "Mexico to Galveston", sea_chain(GULF_MEX), route_kind="trade"),
        march("lane-west", "Down the west coast", sea_chain(WEST), route_kind="trade"),
        march("lane-baltic", "Danzig to Finland", sea_chain(DAN_FIN), route_kind="trade"),
        region("rowrow", "affected", "Rum Row off New Jersey",
               hull((-73.88, 40.42), (-73.82, 40.0), (-74.05, 39.55), (-74.15, 39.5), km=4), side="runners"),
    ]
    return st.doc(
        schema=3, slug="rum-running", kind="trade_route",
        entity={"name": "rum-running", "wikidata": "Q1977245"},
        title="Rum-running in the Prohibition era, 1920-1933", date_label="1920-1933", year=1920,
        period={"start": {"year": 1920, "month": 1}, "end": {"year": 1933, "month": 12}},
        camera={"center": [-78.0, 36.0], "zoom": 3.4},
        intro="""When the United States banned the making and sale of alcohol in 1920, the sea and the border became the supply line. Ships
            loaded in the Bahamas, Saint-Pierre and Canadian ports and waited outside American jurisdiction, selling to
            small boats that ran the cargo ashore. This story follows that trade: first Bimini and Nassau, then Rum Row
            off New Jersey, the whisky route across the Detroit River from Ontario, and the French islands off
            Newfoundland. It also looks at the coasts of the Gulf and the Pacific, and at the Baltic where Finland's
            ban fed a similar trade. The story ends with the beer act and the repeal of 1933.""",
        outcome=("Repeal in 1933 ended national prohibition, and many bootleggers moved into the legal liquor business, "
                 "though smuggling went on in dry areas."),
        uncertainty="""Every sea lane and the Detroit River crossing is reconstructed: only the two ends of a run are
            recorded, not its track, and the run from Saint-Pierre to Rum Row is assumed from McCoy's use of both. The
            Pacific trade is said only to have run through Canada and down the west coast. The Rum Row anchorages off
            New Jersey are placed only by the 3-mile and 12-mile limits and the coast. The capture of the Tomoka is
            placed only "just outside U.S. territorial waters", off no named coast, and accounts of it differ. One
            dates it to 15 November 1923 and says McCoy chased the boarding party off with a machine gun and
            surrendered when the Seneca put a shell just off his hull. Another gives 23 November as the date of the
            Seneca's orders to capture him; in a New York Times report the Tomoka was boarded, turned out to sea and answered a
            shot across her bow with machine-gun fire, and McCoy said he sailed off with the boarding party aboard and
            surrendered after four-inch shells. National prohibition began on 16 January 1920 by one account and
            17 January by another. One figure, given without a named source, has 75 per cent of all liquor smuggled
            into the United States coming through Detroit. McCoy's rum-running is dated only to Prohibition, so
            several steps carry date ranges, and no year is given for McCoy's schooners or the Saint-Pierre trade.""",
        legend=[{"swatch": "#b45309", "label": "Smuggling lane (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Rum Row (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Port or city", "style": "dot"}],
        sources=[{"title": "Rum-running — Wikipedia", "url": "https://en.wikipedia.org/wiki/Rum-running", "kind": "web"},
                 {"title": "Prohibition in the United States — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Prohibition_in_the_United_States", "kind": "web"},
                 {"title": "Prohibition in Canada — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Prohibition_in_Canada", "kind": "web"},
                 {"title": "William McCoy (rum runner) — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/William_McCoy_(rum_runner)", "kind": "web"}],
        sides=[{"id": "runners", "name": "Rum-runners", "color": "#b45309"},
               {"id": "law", "name": "United States enforcement", "color": "#1d4ed8",
                "polity": {"name": "United States", "wikidata": "Q30"}}],
        units=[{"id": "bimini-boat", "side": "runners", "kind": "merchant_ship", "label": "Bimini rum boat"},
               {"id": "mccoy", "side": "runners", "kind": "merchant_ship", "label": "McCoy's Tomoka"},
               {"id": "cutter", "side": "law", "kind": "ship", "label": "Coast Guard cutter"},
               {"id": "shore-boat", "side": "runners", "kind": "merchant_ship", "label": "Contact boat"},
               {"id": "river-boats", "side": "runners", "kind": "merchant_ship", "label": "Detroit River boats"},
               {"id": "spm-ship", "side": "runners", "kind": "merchant_ship", "label": "Saint-Pierre ship"},
               {"id": "gulf-ship", "side": "runners", "kind": "merchant_ship", "label": "Gulf runner"},
               {"id": "west-ship", "side": "runners", "kind": "merchant_ship", "label": "Pacific runner"},
               {"id": "spirit-ship", "side": "runners", "kind": "merchant_ship", "label": "Danzig spirit ship"}],
        features=features,
    )
