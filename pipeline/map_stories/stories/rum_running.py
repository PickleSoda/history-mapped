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
CAPTURE = (-73.5, 40.0)         # conjectural: the Seneca's capture of the Tomoka, 23 Nov 1923 (position not given)

# Sea lanes, as waypoint segments.
BIM_MIA = [BIMINI, (-79.9, 25.76), (-80.06, 25.77)]
NAS_ROW1 = [(-77.32, 25.12), (-77.8, 26.1), (-78.8, 27.1), (-79.5, 28.5)]
NAS_ROW2 = [(-79.5, 28.5), (-79.0, 31.0), (-75.9, 34.2), (-74.5, 35.1), (-74.0, 37.5), (-73.7, 39.4), ROWROW]
SPM_ROW = [(-56.2, 46.7), (-58.0, 45.7), (-59.0, 44.0), (-62.0, 42.8), (-65.6, 42.4), (-67.5, 41.2), (-70.0, 40.4),
           (-72.5, 40.2), ROWROW]
DET_LANE = [WINDSOR, (-83.041, 42.324), DETROIT]
GULF_BAH = [(-77.32, 25.12), (-77.3, 24.2), (-80.0, 24.2), (-81.8, 24.2), (-84.0, 25.0), (-86.5, 28.0), (-88.0, 29.2)]
GULF_E = [(-88.0, 29.2), (-89.5, 28.6), (-91.5, 28.8), (-93.5, 29.3), GALVESTON]
GULF_MEX = [(-96.5, 26.0), (-95.5, 28.0), (-94.9, 29.2)]
WEST = [(-118.6, 33.7), (-120.6, 34.3), (-122.0, 36.4), (-122.7, 37.7)]
KIEL_DAN = [(10.28, 54.45), (11.2, 54.55), (13.5, 54.97), (16.0, 55.1), (18.5, 54.8), (18.72, 54.45)]
DAN_FIN = [(18.72, 54.45), (19.2, 55.0), (20.3, 57.0), (21.8, 58.0), (22.9, 59.2), (24.0, 59.9), (24.9, 60.0)]
HAM_KIEL = [HAMBURG, (9.2, 53.85)]

US = ("United States", "Q30")
CAN = ("Canada", "Q16")
BAH = ("The Bahamas", "Q778")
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
        The Eighteenth Amendment, ratified in January 1919, took effect a year later and the Volstead Act defined what
        counted as intoxicating drink. Within days a market worth millions had no legal supplier. The nearest wet
        ground was the Bahamas, a British colony whose merchants could legally sell to anyone. From Bimini, in the
        western islands, ships ran cheap Caribbean rum across the Florida Straits to Miami and its speakeasies. Rum
        was bulky and cheap, though, so the profit was thin, and the trade soon moved to better goods.""",
            date=when(1920, 1), camera={"center": [-79.0, 26.5], "zoom": 5.2},
            entities=[ent(*US, role="prohibited alcohol", show=True),
                      ent(*BAH, role="legal source of supply"),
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
        The first rum-runners were fishing schooners, excursion boats and small coasters, among them the schooner
        Nellie J. Banks. As the stakes rose the vessels became specialised: motor freighters with low grey hulls and
        hidden holds were built in Nova Scotia, and fast shore boats used aircraft engines, armour and machine guns.
        Yards such as the Freeport Point Shipyard in New York built for both sides. Against them stood the Coast
        Guard's chasers, mostly 75-foot craft of about twelve knots, and a crew might earn a captain's pay many
        times over.""",
            date=when(1920, end=(1924, 4)), camera={"center": [-73.8, 40.2], "zoom": 7.0},
            entities=[ent(*USCG, role="enforcement at sea", show=False),
                      ent(*MCCOY, role="rum-runner")])
    st.put("cutter", at=offset(ROWROW, east=15_000, north=-20_000))
    st.put("shore-boat", start=list(offset(ROWROW, east=-5_000, north=10_000)), at=list(offset(NEWYORK, east=8_000, north=-30_000)),
           move="trade", via=[offset(ROWROW, east=-18_000, north=20_000)])
    conj(st)
    st.state("freeport", active=True)

    # 4 ── Detroit River
    st.step("detroit", "Whisky across the Detroit River", "1920-1927", """
        Canada was the biggest single source. Ontario had its own prohibition from 1916, yet it let distilleries and
        breweries keep working for export, and a boat from Windsor across the river to Detroit counted as an export.
        Hiram Walker's distillery made Canadian Club, and Rocco Perri of Hamilton moved liquor from old distilleries
        to American buyers. Rum-runners also used the Great Lakes and the Saint Lawrence. Ontario's own law lasted
        until 1927.""",
            date=when(1920, end=(1927, 12)), camera={"center": [-83.04, 42.32], "zoom": 10.0},
            entities=[ent(*CAN, role="source of whisky", show=True),
                      ent("Windsor", "Q182625", role="export point"),
                      ent("Detroit", "Q12439", role="importing city"),
                      ent("Hiram Walker", "Q3308917", role="distiller")])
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
        Saint-Pierre and Miquelon, a French possession just south of Newfoundland, was an important base for
        smugglers, and McCoy also ran liquor from there. Cargoes made the long passage down past Nova Scotia
        and Cape Cod to the same Rum Row off New Jersey. The islands were outside American law and outside Canadian
        provincial prohibition, and Halifax's seaport culture made Nova Scotia's own ban hard to enforce.""",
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
        The Atlantic was not the only front. The Gulf of Mexico teemed with ships bringing liquor from Mexico and the
        Bahamas to Galveston, the Louisiana swamps and the Alabama coast. On the Pacific, rum-runners also served
        San Francisco and Los Angeles, the sources say by way of Canada. The long, broken shores of bayou, bay and
        inlet were more than a thin Coast Guard could watch, and the geography of America's borders was
        one reason enforcement failed.""",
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
    st.step("seneca", "The Seneca takes the Tomoka", "23 November 1923", """
        By 1923 McCoy had become a main target of Assistant Attorney General Mabel Walker Willebrandt. On 23 November
        the Coast Guard cutter Seneca, with orders to take him even in international waters, boarded the Tomoka,
        a schooner under British registry. McCoy briefly sailed off with the boarding party aboard, then
        surrendered after the cutter fired four-inch shells. He pleaded guilty and served nine months in a New Jersey
        jail. The sources do not fix the place, so the site here is conjectural.""",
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
        An act of Congress of 21 April 1924 pushed the American limit from three miles to twelve. The move made the
        run harder for smaller, less seaworthy craft, and the Row had to anchor farther out, while a trade that
        still paid well went on with faster boats and wireless sets. Some ships were captured three or four times,
        and were sold back to their owners at auction after the trial, so the cost of getting caught was a
        business expense.""",
            date=when(1924, 4), camera={"center": [-73.8, 40.1], "zoom": 7.0},
            entities=[ent("United States Congress", "Q11268", role="extended the limit"),
                      ent(*USCG, role="patrols")])
    st.hide("mccoy")
    st.state("rowrow", area=hull((-73.5, 40.45), (-73.4, 39.9), (-73.8, 39.4), (-73.95, 39.35), km=5))
    st.put("cutter", at=offset(ROWROW12, east=0, north=-20_000))
    st.put("spm-ship", start=list(SPM), at=list(ROWROW12), move="trade", via=SPM_ROW[1:-1])
    conj(st)

    # 9 ── Baltic
    st.step("baltic", "The Baltic's Rum Row", "1925", """
        Spirit smuggling had a second centre in northern Europe. Finland banned alcohol totally from 1919 to 1931,
        Norway restricted liquor over 20 per cent from 1917 to 1927, and Sweden's Bratt system made drink scarce.
        Rectified spirit from Germany, Poland and the Netherlands left legally and tax-free on large ships from
        Hamburg, Tallinn, Kiel and especially the Free City of Danzig. The ships stayed in international waters and
        small boats landed the cargo. The 1925 Helsinki Convention failed to stop flags of convenience.""",
            date=when(1925), camera={"center": [17.0, 57.5], "zoom": 4.6},
            entities=[ent(*FIN, role="total ban 1919-1931", show=True),
                      ent(*DAN, role="main export port", show=True),
                      ent("Hamburg", "Q1055", role="spirit port")])
    st.hide("spm-ship")
    st.hide("cutter")
    st.state("lane-kiel", active=True, line=chain(KIEL_DAN))
    st.state("lane-baltic", active=True, line=chain(DAN_FIN))
    st.state("hamburg", active=True)
    st.state("kiel", active=True)
    st.state("danzig", active=True)
    st.state("tallinn", active=True)
    st.put("spirit-ship", start=list(DANZIG), at=[24.9, 60.0], move="trade", via=DAN_FIN[1:-1])
    conj(st)

    # 10 ── Ontario repeal
    st.step("ontario", "Ontario ends its law", "1927", """
        In 1927, after the Ferguson government won re-election on a promise to scrap the Ontario Temperance Act, the
        province replaced it with the Liquor Control Act and created the Liquor Control Board of Ontario. New
        Brunswick also dropped prohibition that year. The change did not close the export trade, since American
        buyers across the Detroit River still wanted whisky. From 1921 to 1925 five provinces had already repealed,
        and Quebec had legalised spirits in government stores.""",
            date=when(1927), camera={"center": [-83.04, 42.32], "zoom": 10.0},
            entities=[ent(*CAN, role="provinces repealing", show=True),
                      ent("Windsor", "Q182625", role="export point")])
    st.hide("spirit-ship")
    st.put("river-boats", start=list(WINDSOR), at=list(DETROIT), move="trade", via=[DET_LANE[1]])
    conj(st)

    # 11 ── wet tide
    st.step("wet-tide", "The wet tide rises", "1930-1931", """
        Nova Scotia dropped prohibition in 1930 after a referendum, and the Wickersham Commission's report of
        7 January 1931 documented the widespread evasion of the law. In the same year Finland ended its total ban.
        The Depression made the case for taxed liquor, since alcohol had supplied about 14 per cent of public
        revenue before 1920. The rum-runners' ships had for years carried the news of how little the law could
        control.""",
            date=when(1930, end=(1931, 12)), camera={"center": [-62.0, 44.5], "zoom": 4.4},
            entities=[ent("Halifax", "Q2141", role="Nova Scotia's port"),
                      ent(*US, role="Wickersham report", show=True)])
    st.hide("river-boats")
    st.state("lane-baltic", active=False)
    st.state("lane-kiel", active=False)

    # 12 ── beer
    st.step("beer", "Beer and light wine return", "22 March 1933", """
        On 22 March 1933 Franklin Roosevelt signed the Cullen-Harrison Act, which let the United States make and sell
        3.2 per cent beer and light wines, against the 0.5 per cent limit of the Volstead Act. Roosevelt
        had been elected in 1932 partly on a promise to end prohibition. Brewers such as the one in St Louis
        had 50,000 barrels ready on the first day. The smuggler's margin, which rested on a scarce legal supply, began
        to close.""",
            date=when(1933, 3), camera={"center": [-90.0, 38.0], "zoom": 3.6},
            entities=[ent("Cullen-Harrison Act", "Q4880101", role="legalised 3.2% beer"),
                      ent(*US, role="repealing", show=True)])
    st.state("rowrow", active=False)

    # 13 ── repeal
    st.step("repeal", "Repeal and what remained", "5 December 1933", """
        The Twenty-first Amendment was ratified on 5 December 1933, with Utah as the 36th state, and ended national
        prohibition. Many bootleggers and suppliers moved into legal liquor, and some crime syndicates took their
        protection rackets into the legal trade. The Rum Row off New Jersey emptied, the Saint-Pierre trade lost its
        main buyer, and the Detroit River lost its brisk night traffic. In the north of Europe, controls
        on alcohol went on with their own cycles.""",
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
        city("freeport", FREEPORT, "Freeport Point Shipyard", kind="port"),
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
        march("lane-west", "California coast", sea_chain(WEST), route_kind="trade"),
        march("lane-kiel", "Kiel to Danzig", sea_chain(KIEL_DAN), route_kind="trade"),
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
        intro="""When the United States banned alcohol in 1920, the sea and the border became the supply line. Ships
            loaded in the Bahamas, Saint-Pierre and Canadian ports and waited outside American jurisdiction, selling to
            small boats that ran the cargo ashore. This story follows that trade: first Bimini and Nassau, then Rum Row
            off New Jersey, the whisky route across the Detroit River from Ontario, and the French islands off
            Newfoundland. It also looks at the coasts of the Gulf and the Pacific, and at the Baltic where Finland's
            ban fed a similar trade. The story ends with the beer act and the repeal of 1933.""",
        outcome="Repeal in 1933 removed the legal ground of the trade, and many smugglers moved into legal liquor.",
        uncertainty="""Every sea lane and the Detroit River crossing is reconstructed: the sources give the two ends of a
            run, not its track. The Rum Row areas off New Jersey are drawn from the 3-mile and 12-mile limits and the
            coast, not from a source map. The capture of the Tomoka has a date but no stated position, and the rum-running article gives 15 November 1923 where the McCoy article gives 23 November. The sources
            date McCoy's rum-running only to Prohibition, so steps 2 to 6 carry ranges, and say the Pacific
            trade ran by way of Canada without a route. Sources disagree on nothing material, but they give no years for McCoy's schooners or the Saint-Pierre trade.""",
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
