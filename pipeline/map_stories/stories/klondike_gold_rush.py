"""The Klondike Gold Rush, 1896-1899 — map story builder (schema 3, migration).

Sources: the Wikipedia article "Klondike Gold Rush" (sections Discovery, Beginning of the
stampede, Routes to the Klondike, End of the gold rush), read through `brief` and `research`.
Anchors: Seattle, San Francisco, Dawson, Whitehorse, Wrangell, Valdez, Ashcroft, Edmonton, St. Michael,
Fort Yukon from P625 or OSM places; Skagway, Dyea, Chilkoot and White Passes, the lakes and Miles Canyon
from OSM/Wikidata points. Reconstructed: every route line (waypoints between the named places),
the goldfield and boat-camp areas, and unit positions. The Pacific is crossed only along the Alaskan coast,
so everything stays in the western hemisphere."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

SEATTLE = (-122.33, 47.605)
SF = (-122.42, 37.775)
SKAGWAY = (-135.32, 59.46)
DYEA = (-135.35, 59.50)
CHILKOOT = (-135.238, 59.697)
WHITE = (-135.137, 59.626)
LINDEMAN = (-135.04, 59.81)
BENNETT = (-135.02, 59.77)
CARCROSS = (-134.7, 60.17)
TAGISH = (-134.27, 60.31)
MILES = (-135.03, 60.66)
WHITEHORSE = (-135.056, 60.717)
LABERGE = (-135.2, 61.17)
FIVEFINGER = (-136.35, 62.27)
SELKIRK = (-137.387, 62.775)
DAWSON = (-139.432, 64.061)
BONANZA = (-139.267, 63.919)
FORTYMILE = (-141.3, 64.43)
CIRCLE = (-144.07, 65.83)
FTYUKON = (-145.274, 66.565)
STMICHAEL = (-162.039, 63.478)
WRANGELL = (-132.383, 56.471)
GLENORA = (-131.5, 57.85)
TESLIN = (-132.7, 60.2)
ASHCROFT = (-121.284, 50.721)
VALDEZ = (-146.349, 61.13)
EDMONTON = (-113.5, 53.533)

SEA_IP = [SEATTLE, (-122.65, 48.15), (-123.37, 48.43), (-123.5, 49.2), (-125.9, 50.5), (-127.5, 50.85),
          (-130.0, 52.8), (-132.0, 54.6), (-132.4, 56.0), (-133.3, 57.05), (-134.0, 58.0), (-135.0, 59.0), (-135.3, 59.4)]
SEA_AW = [SEATTLE, (-122.65, 48.15), (-124.8, 48.4), (-135.0, 53.0), (-148.0, 56.0), (-153.0, 54.5),
          (-160.0, 53.7), (-164.9, 54.33), (-166.0, 56.5), (-165.5, 60.0), (-163.3, 62.8), STMICHAEL]
RIV_AW = [STMICHAEL, (-160.2, 62.65), (-155.5, 64.0), (-151.9, 65.17), FTYUKON, CIRCLE, (-141.5, 64.5), DAWSON]
CHIL = [DYEA, (-135.28, 59.6), CHILKOOT, LINDEMAN, BENNETT]
WHT = [SKAGWAY, (-135.2, 59.55), WHITE, (-135.08, 59.7), BENNETT]
LAKES = [BENNETT, CARCROSS, TAGISH, (-134.3, 60.45), MILES, WHITEHORSE]
YUKON = [WHITEHORSE, LABERGE, FIVEFINGER, SELKIRK, (-138.3, 63.4), DAWSON]
STIK = [WRANGELL, (-132.2, 56.8), GLENORA, TESLIN, (-135.2, 60.95)]
ASH = [ASHCROFT, (-122.5, 53.0), (-127.6, 55.3), GLENORA]

ALASKA = ("Alaska", "Q797")
YUKONT = ("Yukon", "Q2009")
NWMP = ("North-West Mounted Police", "Q2506428")


def build() -> dict:
    st = Story()

    st.step("discovery", "Gold on Rabbit Creek", "August 1896", """On 16 August 1896 George Carmack and two Tagish men, Skookum Jim and Tagish Charlie, prospected a Klondike tributary then called Rabbit Creek, later Bonanza Creek. Sources disagree on whether Carmack or Skookum Jim found the gold; the party let Carmack stand as discoverer because they feared an Indigenous claimant would not be recognised. The ground was staked and registered the next day at the police post by the Fortymile River. By the end of the month the whole creek was claimed, and the neighbouring Eldorado Creek proved richer still.""",
            date=when(1896, 8), camera={"center": [-140.5, 64.2], "zoom": 6.2},
            entities=[ent("Yukon", role="the region of the strike", show=True),
                      ent("George Carmack", "Q720659", role="official discoverer"),
                      ent("Keish", "Q981428", role="Skookum Jim, co-discoverer"),
                      ent("Dawson Charlie", "Q3892534", role="Tagish Charlie, co-discoverer")])
    st.state("goldfield", active=True)
    st.state("bonanza", active=True)
    st.put("locals", at=list(BONANZA))
    st.put("locals", start=list(BONANZA), at=list(FORTYMILE), move="march")
    conj(st)

    st.step("circle", "News crosses the winter", "December 1896", """The mining camps of the Yukon valley heard first. Word reached Circle City just before Christmas, and in spite of the cold many men set out at once by dog sled, wanting to arrive before the best ground was gone. The outside world knew nothing yet. Canadian officials had sent word to Ottawa, which paid little attention, and ice closed the river to boats, so nothing could leave the valley before June 1897. Dawson, a camp at the mouth of the Klondike, had perhaps 500 people.""",
            date=when(1896, 12, end=(1897, 3)),
            entities=[ent("Dawson City", "Q372324", role="camp at the Klondike mouth", show=False),
                      ent("Ottawa", "Q1930", role="Canadian capital, slow to react")])
    st.state("circle", active=True)
    st.state("dawson", active=True)
    st.put("sled", start=list(CIRCLE), at=list(DAWSON), move="march", via=[(-142.0, 65.1)])
    conj(st)

    st.step("ships", "Gold reaches the coast", "July 1897", """The first boats left the Yukon in June 1897 with the season's gold and the full story. On 14 July the Excelsior docked at San Francisco, and on 17 July the Portland reached Seattle. The press put the gold aboard at about 1,139,000 dollars, an undercount. Hard times after the Panic of 1893 and a shortage of gold made the news irresistible. Seattle's publicists, led by the newspaperman Erastus Brainerd, sold the city as the outfitting port, and it beat San Francisco for the trade.""",
            date=when(1897, 7), camera={"center": [-128.0, 52.0], "zoom": 3.8},
            entities=[ent("Seattle", "Q5083", role="outfitting port", show=False),
                      ent("San Francisco", "Q62", role="rival port"),
                      ent("Erastus Brainerd", "Q5385002", role="Seattle publicist"),
                      ent("Panic of 1893", "Q2418422", role="economic backdrop")])
    st.state("seattle", active=True)
    st.state("sf", active=True)
    st.state("route-allwater", active=True, line=sea_chain(SEA_AW[:4]))
    st.hide("locals")
    st.hide("sled")
    st.put("portland", start=list(STMICHAEL), at=list(SEATTLE), move="sail", via=SEA_AW[-2:0:-1])
    conj(st)

    st.step("allwater", "The rich man's route", "July 1897", """The all-water route ran from Seattle across the north Pacific to St. Michael on the Yukon delta, then up the river by steamer, about 4,700 miles in all. Fares began near 150 dollars and settled at 1,000 dollars in winter 1897-98. About 1,800 people tried it in 1897. The river froze in October and only 43 reached Dawson before winter, of whom 35 had thrown away their gear to get there. The rest were stranded in camps along the ice.""",
            date=when(1897, 7, end=(1897, 10)), camera={"center": [-146.0, 58.5], "zoom": 3.0},
            entities=[ent("Alaska", "Q797", role="district crossed by the route", show=True)])
    st.state("route-allwater", line=sea_chain(SEA_AW))
    st.state("route-yukon", active=True, line=chain(RIV_AW))
    st.state("stmichael", active=True)
    st.state("fortyukon", active=True)
    st.hide("portland")
    st.put("allwater", start=list(SEATTLE), at=list(STMICHAEL), move="sail", via=SEA_AW[1:-1])
    conj(st)

    st.step("insidepassage", "Up the Inside Passage", "August 1897", """Most stampeders chose Skagway and Dyea, at the head of Lynn Canal at the end of the Inside Passage. Every kind of hull was pressed into service, old paddle wheelers, fishing boats, barges and coal ships still black with dust. All were overloaded and some sank. A cabin ticket to Dyea began at 40 dollars and soon fetched premiums. Wrangell and Juneau were the doors to other trails. In all, perhaps 100,000 set out for the goldfields, although only 30,000 to 40,000 got there.""",
            date=when(1897, 8, end=(1897, 11)), camera={"center": [-130.0, 54.5], "zoom": 4.2},
            entities=[ent("Seattle", "Q5083", role="main departure port", show=False),
                      ent("Alaska", "Q797", role="district of Skagway and Dyea", show=True),
                      ent("William D. Wood", "Q130385357", role="Seattle mayor who resigned to run a transport company")])
    st.state("route-ip", active=True, line=sea_chain(SEA_IP))
    st.state("skagway", active=True)
    st.state("dyea", active=True)
    st.state("wrangell", active=True)
    st.hide("allwater")
    st.put("fleet", start=list(SEATTLE), at=list(SKAGWAY), move="sail", via=SEA_IP[1:-1])
    conj(st)

    st.step("whitepass", "Dead Horse Trail", "September 1897", """Those landing at Skagway took the White Pass to Bennett Lake. The trail narrowed to two feet in places and was strewn with sharp rocks, and so many horses died that it was nicknamed Dead Horse Trail. By late 1897 rain and traffic had made it impassable and it was closed, leaving around 5,000 people stuck in Skagway. A toll road for wagons was later built, and frozen ground let the route reopen. Everything had to be relayed in packs of about 65 pounds.""",
            date=when(1897, 9, end=(1897, 12)), camera={"center": [-135.2, 59.7], "zoom": 7.6},
            entities=[ent("Alaska", "Q797", role="the ports", show=True)])
    st.state("route-white", active=True, line=chain(WHT[:3]))
    st.state("whitepass", active=True)
    st.hide("fleet")
    st.put("whitegroup", start=list(SKAGWAY), at=list(WHITE), move="march", via=[(-135.2, 59.55)])
    conj(st)

    st.step("chilkoot", "Over the Chilkoot", "December 1897", """Dyea's trail climbed to a flat ledge called the Scales, where goods were weighed before entering Canada, and then up a slope too steep for animals. Around 22,000 used it. Stampeders cut a 1,500-step staircase into the ice, the Golden Steps, and Archie Burns built the first tramway by December 1897. The North-West Mounted Police stationed at the summit and at the White Pass enforced the rule that each person bring a year's food, roughly 1,150 pounds, and charged customs, which Americans resented.""",
            date=when(1897, 12, end=(1898, 3)), camera={"center": [-135.2, 59.75], "zoom": 8.0},
            entities=[ent(*NWMP, role="manned the border posts", show=False),
                      ent("Sam Steele", "Q2219427", role="Mounted Police commander in the Yukon"),
                      ent("Eric A. Hegg", "Q5385972", role="photographer of the pass")])
    st.state("route-chil", active=True, line=chain(CHIL[:3]))
    st.state("chilkoot", active=True)
    st.put("chilgroup", start=list(DYEA), at=list(CHILKOOT), move="march", via=[(-135.28, 59.6)])
    conj(st)
    st.put("nwmp", at=list(CHILKOOT))

    st.step("altroutes", "The other roads", "February 1898", """Dozens of other trails were tried in 1898. The Stikine route went up the river from Wrangell to Glenora and overland to Teslin Lake. The Ashcroft route in British Columbia ran about 1,000 miles to Glenora; at least 1,500 tried it and about 5,000 the Stikine. Three Edmonton routes were barely trails, and of 1,660 who tried them 685 arrived. From Valdez, 3,500 faced a glacier that only 200 crossed. These all-Canadian and all-American routes avoided customs and cost many lives, with scurvy a killer.""",
            date=when(1898, 2, end=(1898, 6)), camera={"center": [-130.0, 56.0], "zoom": 4.6},
            entities=[ent("Edmonton", "Q2096", role="start of three overland routes"),
                      ent("Scurvy", "Q163865", role="disease along the Valdez route")])
    st.state("route-stik", active=True, line=chain(STIK))
    st.state("route-ash", active=True, line=chain(ASH))
    st.state("ashcroft", active=True)
    st.state("edmonton", active=True)
    st.state("valdez", active=True)
    st.hide("whitegroup")
    st.hide("chilgroup")
    st.put("stikgroup", start=list(WRANGELL), at=list(TESLIN), move="march", via=[(-132.2, 56.8), GLENORA])
    conj(st)

    st.step("lakes", "Boats at the headwaters", "April 1898", """On 3 April 1898 an avalanche on the Chilkoot killed more than 60 travellers. At Lindeman and Bennett lakes the survivors waited out the ice, felling the forests for timber to build boats. When the lakes opened in May 1898, 7,124 boats of every quality set out for the 500 miles to Dawson. An aerial tramway lifted about nine tonnes an hour to the summit that spring. Whitehorse grew at the head of navigation, below the lakes.""",
            date=when(1898, 4, end=(1898, 5)), camera={"center": [-135.0, 60.0], "zoom": 7.0},
            entities=[ent("Whitehorse", "Q2055", role="downstream of the rapids", show=False)])
    st.state("campsite", active=True)
    st.state("bennett", active=True)
    st.state("route-lakes", active=True, line=chain(LAKES[:3]))
    st.hide("stikgroup")
    st.hide("nwmp")
    st.put("boats", at=list(BENNETT))

    st.step("river", "Down the Yukon", "June 1898", """The route downstream passed Miles Canyon and the White Horse Rapids, where many boats broke up and several hundred died. The Mounted Police inspected every craft, banned women and children from the rapids and required a licensed pilot, around 25 dollars. Norman Macaulay's horse-powered tramway later carried boats around the canyon. Then came Lake Laberge, Five Finger Rapids and Fort Selkirk, and the last stretch to Dawson, where those who arrived by summer found most claims long since staked.""",
            date=when(1898, 6), camera={"center": [-136.5, 62.0], "zoom": 5.6},
            entities=[ent(*NWMP, role="vetted the boats", show=False),
                      ent("Yukon", "Q2009", role="territory created in 1898", show=True)])
    st.state("route-lakes", line=chain(LAKES))
    st.state("route-yukonriver", active=True, line=chain(YUKON))
    st.state("miles", active=True)
    st.state("whitehorse", active=True)
    st.put("boats", start=list(BENNETT), at=list(DAWSON), move="sail",
           via=[CARCROSS, TAGISH, MILES, WHITEHORSE, LABERGE, FIVEFINGER, SELKIRK])
    conj(st)

    st.step("dawson", "Dawson City boom", "Summer 1898", """Dawson, 500 people in 1896, held roughly 17,000 by summer 1898, the largest town in the north-west. Prices were extreme and wages fell as more men arrived; many found nothing left to claim. Mounted Police kept order. Life brought saloons, theatres and later bathtubs, pianos and billiard tables. Jack London left for gold but earned more working for others. The rush peaked between summer 1897 and summer 1898.""",
            date=when(1898, 7, end=(1898, 9)), camera={"center": [-139.4, 64.0], "zoom": 8.0},
            entities=[ent("Dawson City", "Q372324", role="boom town", show=True),
                      ent("Jack London", "Q45765", role="writer who joined the rush"),
                      ent("Pierre Berton", "Q606553", role="historian of the rush")])
    st.state("dawson", active=True)
    st.state("goldfield", active=True)

    st.step("end", "The rush ebbs", "1899", """From the summer of 1898 disappointed arrivals went home. Casual wages fell to about 100 dollars a month by 1899. The Spanish-American War took the Klondike out of the headlines, and 'go to the Klondike' became an insult. By 1899 the telegraph linked Skagway and Dawson, and the White Pass and Yukon Route railway, begun in 1898, reached the Yukon in 1900 and made the Chilkoot obsolete. Dawson turned into a sober town.""",
            date=when(1899, 1, end=(1899, 12)), camera={"center": [-136.0, 62.0], "zoom": 5.0},
            entities=[ent("Dawson City", "Q372324", role="town in decline", show=True),
                      ent("Yukon", "Q2009", role="territory", show=True)])
    st.state("dawson", active=True)
    st.state("skagway", active=True)
    st.hide("boats")

    features = [
        city("seattle", SEATTLE, "Seattle", name="Seattle", qid="Q5083", kind="port"),
        city("sf", SF, "San Francisco", name="San Francisco", qid="Q62", kind="port"),
        city("skagway", SKAGWAY, "Skagway", kind="port"),
        city("dyea", DYEA, "Dyea", kind="port"),
        city("wrangell", WRANGELL, "Wrangell", kind="port"),
        city("stmichael", STMICHAEL, "St. Michael", kind="port"),
        city("circle", CIRCLE, "Circle City"),
        city("fortyukon", FTYUKON, "Fort Yukon"),
        city("dawson", DAWSON, "Dawson City", name="Dawson City", qid="Q372324"),
        city("whitehorse", WHITEHORSE, "Whitehorse", name="Whitehorse", qid="Q2055"),
        city("ashcroft", ASHCROFT, "Ashcroft"),
        city("edmonton", EDMONTON, "Edmonton", name="Edmonton", qid="Q2096"),
        city("valdez", VALDEZ, "Valdez", kind="port"),
        site("bonanza", BONANZA, "Bonanza Creek", "Klondike Gold Rush", "Q631489"),
        {"id": "chilkoot", "kind": "pass", "label": "Chilkoot Pass", "at": list(CHILKOOT), "active": False},
        {"id": "whitepass", "kind": "pass", "label": "White Pass", "at": list(WHITE), "active": False},
        {"id": "bennett", "kind": "site", "label": "Lake Bennett", "at": list(BENNETT), "active": False},
        {"id": "miles", "kind": "site", "label": "Miles Canyon", "at": list(MILES), "active": False},
        region("goldfield", "extent", "Klondike goldfields", hull(BONANZA, DAWSON, (-139.1, 63.85), km=22)),
        region("campsite", "affected", "Boat-building camps", hull(LINDEMAN, BENNETT, CARCROSS, km=10)),
        march("route-ip", "Inside Passage", sea_chain(SEA_IP), route_kind="voyage"),
        march("route-allwater", "All-water route: Pacific leg", sea_chain(SEA_AW), route_kind="voyage"),
        march("route-yukon", "All-water route: Yukon River leg", chain(RIV_AW), route_kind="migration"),
        march("route-chil", "Chilkoot Trail", chain(CHIL), route_kind="migration"),
        march("route-white", "White Pass Trail", chain(WHT), route_kind="migration"),
        march("route-lakes", "Lakes to Whitehorse", chain(LAKES), route_kind="migration"),
        march("route-yukonriver", "Yukon River to Dawson", chain(YUKON), route_kind="migration"),
        march("route-stik", "Stikine route", chain(STIK), route_kind="migration"),
        march("route-ash", "Ashcroft route", chain(ASH), route_kind="migration"),
    ]
    return st.doc(
        schema=3, slug="klondike-gold-rush", kind="migration",
        entity={"name": "Klondike Gold Rush", "wikidata": "Q631489"},
        title="The Klondike Gold Rush, 1896-1899", date_label="1896-1899", year=1896,
        period={"start": {"year": 1896, "month": 8}, "end": {"year": 1899, "month": 12}},
        camera={"center": [-138.0, 58.0], "zoom": 4.0},
        intro="""In August 1896 gold was found on a tributary of the Klondike River in Yukon, and the news that reached San Francisco and Seattle the next summer set off one of history's great stampedes. An estimated 100,000 people set out, most of them Americans with no mining experience, and only 30,000 to 40,000 reached Dawson City. Most went by sea to Skagway and Dyea, then climbed the Chilkoot or White Pass and floated down the Yukon River, each hauling about a ton of Canadian-required supplies. Others took the long all-water route or trails from Wrangell, Valdez, Ashcroft and Edmonton. Few got rich, and the rush faded in 1898 and 1899.""",
        outcome="Dawson peaked near 17,000 people in 1898 and then emptied. The rush ended by 1899 as the telegraph came and the White Pass railway made the passes obsolete.",
        uncertainty="""Every route line is a reconstruction from named places, not a surveyed track: the Inside Passage and Pacific legs, the Yukon River legs, the Chilkoot and White Pass trails, and the Stikine and Ashcroft routes. The Edmonton and Valdez trails are named but not drawn. The goldfield and boat-camp areas are approximate. Skagway, Dyea, Fort Yukon, Circle and Fortymile points are place centroids. Sources disagree on who found the gold first, Carmack or Skookum Jim, and the totals (100,000 setting out, 30,000-40,000 arriving) are estimates. Positions of the units are illustrative.""",
        legend=[{"swatch": "#b45309", "label": "Trail or river route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Sea route (reconstructed)", "style": "line"},
                {"swatch": "#ca8a04", "label": "Goldfield area", "style": "fill"}],
        sources=[{"title": "Klondike Gold Rush - Wikipedia", "url": "https://en.wikipedia.org/wiki/Klondike_Gold_Rush", "kind": "web"}],
        sides=[{"id": "stampede", "name": "Stampeders", "color": "#b45309"},
               {"id": "law", "name": "Mounted Police", "color": "#b91c1c"}],
        units=[{"id": "locals", "side": "stampede", "kind": "group", "label": "Carmack's party"},
               {"id": "sled", "side": "stampede", "kind": "group", "label": "Sled parties from Circle"},
               {"id": "portland", "side": "stampede", "kind": "merchant_ship", "label": "Portland with gold"},
               {"id": "allwater", "side": "stampede", "kind": "expedition", "label": "All-water travellers"},
               {"id": "fleet", "side": "stampede", "kind": "fleet", "label": "Steamers to Skagway"},
               {"id": "whitegroup", "side": "stampede", "kind": "group", "label": "White Pass packers"},
               {"id": "chilgroup", "side": "stampede", "kind": "group", "label": "Chilkoot packers"},
               {"id": "nwmp", "side": "law", "kind": "group", "label": "Mounted Police post"},
               {"id": "stikgroup", "side": "stampede", "kind": "group", "label": "Stikine route party"},
               {"id": "boats", "side": "stampede", "kind": "fleet", "label": "Boat flotilla"}],
        features=features,
    )
