"""California gold rush, 1848-1855 — map story builder (schema 3, migration).
Sources: the Wikipedia article "California gold rush", read through `brief` and `research`; the overland step also
draws on "California Trail", the natives step on "Bridge Gulch massacre", the statehood step on "Sacramento,
California" and "Compromise of 1850".
Anchors: Sutter's Mill, Coloma, Sutter's Fort, Sacramento, San Francisco from their P625; trail towns and
ports from the places tool. Reconstructed: every voyage, trail and road line (waypoints follow the mainstream
picture of the routes, not a surveyed track), the Oregon and Sonora roads, and the extent of the diggings."""
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

SF = (-122.419, 37.775)
GATE = (-122.52, 37.80)
SACRAMENTO = (-121.494, 38.581)
MILL = (-120.892, 38.803)
FORT = (-121.47, 38.572)
STOCKTON = (-121.291, 37.958)
NYC = (-74.006, 40.713)
HORN = (-67.289, -55.979)
RIO = (-43.209, -22.911)
VALPARAISO = (-71.620, -33.046)
CHAGRES = (-79.99, 9.31)
PANAMA = (-79.534, 8.971)
ACAPULCO = (-99.894, 16.868)
HONOLULU = (-157.856, 21.305)
INDEPENDENCE = (-94.414, 39.092)
LARAMIE = (-104.518, 42.213)
SOUTHPASS = (-108.914, 42.370)
FORTHALL = (-112.438, 43.033)
SLC = (-111.887, 40.760)
CARSON = (-119.989, 38.694)
SONORA = (-110.952, 29.082)
OREGON_CITY = (-122.60, 45.36)        # approximate, conjectural start of the Siskiyou road
SISKIYOU = (-122.60, 42.06)           # approximate pass area
REDDING = (-122.39, 40.59)            # approximate waypoint in the upper Sacramento valley
SANJUAN_N = (-83.70, 10.92)           # approximate Caribbean end of the Nicaragua route
SANJUAN_S = (-85.87, 11.25)
# Gold Country towns the source names (State Route 49 towns; the 1851 northern strikes)
SONORA_CA = (-120.382, 37.984)
JACKSON = (-120.774, 38.349)
PLACERVILLE = (-120.798, 38.730)
AUBURN = (-121.077, 38.897)
NEVADA_CITY = (-121.017, 39.262)
SHASTA = (-122.49, 40.60)
WEAVERVILLE = (-122.94, 40.73)
YREKA = (-122.63, 41.73)
BRIDGE_GULCH = (-123.104, 40.492)     # P625 of the Bridge Gulch massacre article

# Atlantic leg through the Windward Passage, east of Jamaica (keeps the line off Cuba)
CARIB = [NYC, (-72.0, 28.0), (-73.2, 22.0), (-74.0, 21.0), (-73.75, 20.0), (-75.5, 17.0)]
HORN_A = [NYC, (-62.0, 28.0), (-38.0, 0.0), (-33.5, -6.0), (-37.5, -14.0), (-40.0, -22.5), (-42.0, -23.3), RIO,
          (-52.0, -42.0), (-56.0, -53.5), (-62.0, -55.0), HORN]   # east and south of the Falklands
HORN_B = [HORN, (-70.0, -56.5), (-76.5, -53.5), (-77.0, -50.0), (-75.0, -38.0), VALPARAISO, (-82.0, -20.0),
          (-93.0, 0.0), (-108.0, 20.0), (-122.0, 33.0), GATE]
ISTH_A = CARIB + [CHAGRES]
# offshore of the Michoacan-Colima coast after Acapulco
ISTH_B = [PANAMA, (-79.4, 8.4), (-79.8, 7.2), (-82.0, 7.0), (-88.0, 7.5), ACAPULCO, (-104.5, 17.2), (-112.0, 22.0),
          (-120.0, 31.0), GATE]
OVER_A = [INDEPENDENCE, (-99.0, 40.6), LARAMIE, SOUTHPASS, FORTHALL]
OVER_B = [FORTHALL, (-115.0, 41.6), (-117.5, 40.9), (-118.8, 39.8), CARSON, FORT]
# east of the Galapagos
CHILE = [VALPARAISO, (-78.0, -25.0), (-84.0, -8.0), (-87.0, 0.0), (-96.0, 6.0), (-110.0, 20.0), (-122.0, 33.0), GATE]
HAWAII = [HONOLULU, (-150.0, 26.0), (-138.0, 33.0), (-128.0, 36.5), GATE]
SONORAN = [SONORA, (-113.0, 31.8), (-117.1, 32.7), (-118.2, 34.05), (-120.5, 36.5), STOCKTON]
OREGON = [OREGON_CITY, SISKIYOU, REDDING, (-121.8, 39.3), MILL]
NICA = CARIB + [SANJUAN_N, SANJUAN_S, (-92.0, 9.0), (-110.0, 20.0), (-122.0, 33.0), GATE]


def band(*towns, km: float = 15) -> list:
    """The diggings as a chain of small hulls along the foothill towns (a convex hull would fill the valley)."""
    return merge_rings(*[hull(a, b, km=km) for a, b in zip(towns, towns[1:])])


MOTHER_LODE = (SONORA_CA, JACKSON, PLACERVILLE, MILL, AUBURN, NEVADA_CITY)
NORTH_MINES = (SHASTA, WEAVERVILLE, YREKA)

US = ("United States", "Q30")
MEX = ("Mexico", "Q96")
CAL = ("California", "Q99")
QING = ("Qing dynasty", "Q8733")
HAW = ("Hawaiian Islands", "Q192626")


def build() -> dict:
    st = Story()

    st.step("discovery", "Gold in the tailrace", "January 1848",
            """On 24 January 1848 James Marshall saw shiny metal in the tailrace of the sawmill he was building on the
            American River near Coloma for John Sutter. The two men tested it privately, and it was gold. Sutter, who feared
            a rush would ruin his plans for an agricultural empire, tried to keep it quiet. The country was still Mexican on
            paper: the Treaty of Cahuenga had ended the fighting in Alta California a year earlier, and the Treaty of
            Guadalupe Hidalgo would hand California to the United States later in 1848. The millrace itself had been dug by
            a crew of Native workers whom Sutter had hired.""",
            date=when(1848, 1, end=(1848, 2)), camera={"center": [-121.3, 38.5], "zoom": 7.0},
            entities=[ent(*MEX, role="held California until 1848", show=True),
                      ent(*US, role="took California by treaty", show=True),
                      ent("James W. Marshall", "Q253373", role="found the gold"),
                      ent("John Sutter", "Q124428", role="owner of the mill"),
                      ent("Sutter's Mill", "Q1973789", role="discovery site")])
    for f in ("mill", "fort"):
        st.state(f, active=True)
    st.state("diggings", active=True, area=hull(MILL, offset(MILL, east=18_000, north=-8_000), offset(MILL, east=-6_000, north=16_000), km=10))
    st.note(MILL, "Marshall's find, 24 Jan 1848", "event")

    st.step("news", "The secret gets out", "February – August 1848",
            """In February Sutter sent Charles Bennett to Monterey to secure the mineral rights to the mill's land. Sworn to
            secrecy, Bennett blurted out the news at Benicia, again in San Francisco, and a third time at Monterey. By March
            the merchant and newspaper publisher Samuel Brannan had confirmed the rumours, set up a store for prospecting
            supplies and walked San Francisco's streets holding up a vial of gold. San Francisco briefly became a ghost town
            of abandoned ships and businesses. That spring the first rush was local: Americans and Europeans farming in
            Northern California, Native Californians and some Californios. On 19 August the New York Herald became the
            first major East Coast newspaper to report the find.""",
            date=when(1848, 2, end=(1848, 8)), camera={"center": [-121.6, 38.2], "zoom": 7.0},
            entities=[ent("Samuel Brannan", "Q936075", role="merchant who spread the news"),
                      ent("San Francisco", "Q62", role="port and supply town"),
                      ent(*US, role="new owner of California", show=True)])
    st.state("sf", active=True)
    st.state("diggings", area=band(PLACERVILLE, MILL, AUBURN))
    st.note(SF, "Brannan's vial of gold, March 1848", "event")

    st.step("near", "Oregonians, Hawaiians, Latin Americans", "Late 1848",
            """Word spread slowly at first, reaching those who lived near California or heard it from ships on the fastest
            sailing routes. The first large group of Americans was several thousand Oregonians who came south down the
            Siskiyou Trail. People from the Hawaiian Islands followed, with several thousand Latin Americans from Mexico,
            Peru and as far away as Chile, by ship and overland. By the end of 1848 some 6,000 Argonauts had come, but
            probably fewer than 500 had crossed the continent from the United States. Ordinary prospectors averaged daily
            finds worth 10 to 15 times an East Coast labourer's daily wage.""",
            date=when(1848, 9, end=(1848, 12)), camera={"center": [-122.0, 37.5], "zoom": 4.2},
            entities=[ent(*MEX, role="Sonora sent miners", show=False),
                      ent(*HAW, role="islands that sent early arrivals", show=False)])
    st.state("routeoregon", active=True, line=chain(OREGON))
    st.state("routehawaii", active=True, line=chain(HAWAII))
    st.state("routesonora", active=True, line=chain(SONORAN))
    st.state("routechile", active=True, line=chain(CHILE))
    st.state("honolulu", active=True)
    st.put("oregon", start=list(OREGON_CITY), at=list(MILL), move="march", via=OREGON[1:-1])
    st.put("hawaii", start=list(HONOLULU), at=list(GATE), move="sail", via=HAWAII[1:-1])
    st.put("sonora", start=list(SONORA), at=list(STOCKTON), move="march", via=SONORAN[1:-1])
    st.put("chile", start=list(VALPARAISO), at=list(GATE), move="sail", via=CHILE[1:-1])
    st.state("diggings", area=band(JACKSON, PLACERVILLE, MILL, AUBURN, NEVADA_CITY))

    st.step("polk", "The President confirms it", "December 1848",
            """After the New York Herald's August report, President James K. Polk confirmed the discovery of gold in an
            address to Congress on 5 December 1848. As a result, gold-seekers from other parts of the United States and
            from other countries began to head for the Gold Country, the Mother Lode. In California, Sutter's business
            plans were ruined: his workers left to dig, and squatters took over his land and stole his crops and cattle.
            San Francisco, about a thousand people in 1848, boomed as merchants and newcomers arrived, living in tents,
            wooden shanties and cabins taken off abandoned ships.""",
            date=when(1848, 12), camera={"center": [-121.2, 38.3], "zoom": 6.6},
            entities=[ent("James K. Polk", "Q11891", role="confirmed the discovery to Congress"),
                      ent("United States Congress", "Q11268", role="addressed 5 December"),
                      ent(*US, role="government of California", show=True)])
    st.state("fort", active=True)
    st.note(FORT, "Squatters take over Sutter's land", "event")

    st.step("horn", "Round Cape Horn", "1849",
            """At first most Argonauts travelled by sea. From the East Coast, a sailing voyage round the tip of South
            America took four to five months and covered about 18,000 nautical miles before a ship reached San Francisco's
            Golden Gate. Each route had its own deadly hazards, from shipwreck to typhoid fever and cholera. In San
            Francisco hundreds of ships were abandoned when their crews deserted for the goldfields. Many were turned into
            warehouses, stores, taverns and hotels, and one into a jail; as the city grew, many others were broken up and
            used as landfill.""",
            date=when(1849), camera={"center": [-72.0, -15.0], "zoom": 1.9},
            entities=[ent(*US, role="home of most Cape Horn travellers", show=True)])
    st.state("routehorn", active=True, line=chain(HORN_A, HORN_B))
    for f in ("nyc", "capehorn", "valparaiso"):
        st.state(f, active=True)
    st.put("horn", start=list(NYC), at=list(GATE), move="sail", via=[tuple(p) for p in HORN_A[1:] + HORN_B[1:-1]])
    conj(st)
    for u in ("oregon", "hawaii", "sonora", "chile"):
        st.hide(u)

    st.step("isthmus", "By steamer and the isthmus", "1849",
            """An alternative was to sail to the Atlantic side of the Isthmus of Panama, take canoes and mules for a week
            through the jungle, and wait on the Pacific side for a ship to San Francisco. Others crossed Nicaragua, and
            some crossed Mexico from Veracruz. The companies that carried them, the U.S. Mail Steamship Company, the
            federally subsidised Pacific Mail Steamship Company and the Accessory Transit Company, made vast fortunes for
            their owners. In the early years much of the San Francisco area's growth came by steamship from New York, with
            overland portages in Nicaragua and Panama.""",
            date=when(1849), camera={"center": [-95.0, 18.0], "zoom": 2.9},
            entities=[ent("Isthmus of Panama", "Q182139", role="isthmus crossing", show=False),
                      ent("Nicaragua", "Q811", role="alternative crossing", show=False)])
    st.state("routeisthmus", active=True, line=chain(ISTH_A, [CHAGRES, PANAMA], ISTH_B))
    st.state("routenica", active=True, line=chain(NICA))
    st.state("panamacity", active=True)
    st.put("isthmus", start=list(NYC), at=list(GATE), move="sail",
           via=[tuple(p) for p in ISTH_A[1:] + [PANAMA] + ISTH_B[1:-1]])
    conj(st)
    st.hide("horn")

    st.step("overland", "Across the continent", "1849",
            """About half of the roughly 90,000 who reached California in 1849 came overland, many of them Americans from
            the East Coast who crossed the Appalachians and went by riverboat and keelboat to the Missouri River, where
            wagon trains assembled. The California Trail followed the Platte, North Platte and Sweetwater valleys past Fort
            Laramie to South Pass, then the Humboldt River across the Great Basin to the deadly Forty Mile Desert and the
            Sierra Nevada, the last major obstacle. Some went by Salt Lake City on the Salt Lake Cutoff. Cholera was the
            main killer on the trail. Probably fewer than 500 had made the crossing in 1848.""",
            date=when(1849), camera={"center": [-108.0, 40.5], "zoom": 4.2},
            entities=[ent(*US, role="source of most overland emigrants", show=True)])
    st.state("routeoverland", active=True, line=chain(OVER_A, OVER_B))
    for f in ("independence", "laramie", "southpass", "slc"):
        st.state(f, active=True)
    st.put("overland", start=list(INDEPENDENCE), at=list(FORT), move="march", via=OVER_A[1:] + OVER_B[1:-1])
    conj(st)

    st.step("world", "The world arrives", "Late 1849",
            """By the beginning of 1849 word had spread round the world, and gold-seekers and merchants came from
            virtually every continent. Australians and New Zealanders picked up the news from ships carrying Hawaiian
            newspapers. Gold-seekers and merchants from China began arriving in modest numbers at Gum San, the Gold
            Mountain, as California was called in Chinese. The first Europeans, reeling from the Revolutions of 1848, began
            arriving late in 1849, mostly from France, with some Germans, Italians and Britons. About 90,000 people reached
            California in 1849, perhaps 50,000 to 60,000 of them Americans. Latin Americans came above all from the mining
            districts near Sonora and from Chile.""",
            date=when(1849, 10, end=(1849, 12)), camera={"center": [-121.5, 38.0], "zoom": 6.0},
            entities=[ent(*QING, role="home of Gum San emigrants", show=False),
                      ent("San Francisco", "Q62", role="main port of arrival", show=True)])
    st.state("sf", state="peak")
    st.state("diggings", area=band(*MOTHER_LODE, km=18))
    st.note(GATE, "Chinese, French, Germans, Britons arrive", "event")

    st.step("state", "Statehood", "September 1850",
            """The rush forced the political question. Towns were chartered, a constitutional convention met, and in 1849
            a state constitution was written and adopted by referendum, with an interim governor and legislature chosen.
            California had never been a formal territory, and on 9 September 1850 it was admitted to the Union as the
            31st state, a free state under the Compromise of 1850. San Francisco had grown from about a thousand people
            in 1848 to some 25,000 full-time residents. Sacramento, on the waterfront Sutter had developed, was
            incorporated as a city in 1850; Samuel Brannan had opened the first supply stores there.""",
            date=when(1850, 9), camera={"center": [-121.8, 38.3], "zoom": 6.5},
            entities=[ent("Compromise of 1850", "Q39392", role="admitted California"),
                      ent(*CAL, role="31st state", show=True),
                      ent(*US, role="admitted the new state", show=True)])
    st.state("sacramento", active=True, state="founded")
    st.hide("isthmus"); st.hide("overland")

    st.step("natives", "Costs to Native Californians", "1850 – 1852",
            """The gold rush had severe effects on Native Californians. Gravel, silt and toxic chemicals from mining killed
            fish and destroyed habitats, game and gathering grounds vanished under camps and towns, and later farming took
            more land, so starvation and disease followed. In some areas there were systematic attacks on tribespeople near
            the mining districts. On 23 April 1852, at Bridge Gulch in Trinity County, after a settler was killed, about 70
            men led by the county sheriff attacked a camp of Wintu from a different band, killing more than 150 by the usual
            count; descendants put the toll at 500 to 600. Whole tribes were displaced in some cases.""",
            date=when(1850, 10, end=(1852, 12)), camera={"center": [-121.6, 39.1], "zoom": 6.0},
            entities=[ent(*CAL, role="state in which it happened", show=True),
                      ent("Bridge Gulch massacre", "Q4966234", role="massacre of Wintu, 1852", show=False)])
    st.state("affected", active=True, area=merge_rings(band(*MOTHER_LODE, km=35), hull(*NORTH_MINES, BRIDGE_GULCH, km=35)))
    st.state("diggings", area=merge_rings(band(*MOTHER_LODE, km=18), band(*NORTH_MINES, km=15)))
    st.note(BRIDGE_GULCH, "Bridge Gulch massacre, 23 Apr 1852", "death")

    st.step("tech", "From pan to hydraulic hose", "1851 – 1855",
            """By 1850 most of the easily reached gold had been collected. Miners moved on from pans to cradles, rockers and
            long toms, and groups diverted whole rivers into sluices to dig the exposed beds. By 1853 hydraulic mining was
            turning high-pressure jets of water on hillside gravels, and hard-rock miners followed quartz veins. Gold could
            increasingly be won only by partnerships and companies with employees. Strikes at Yreka in 1851 drew thousands
            to the far north. Merchants made far more money than miners, and the gold that paid for goods from round the
            world stimulated investment and jobs abroad and reinvigorated the American economy.""",
            date=when(1851, 1, end=(1855, 12)), camera={"center": [-121.6, 39.4], "zoom": 6.0},
            entities=[ent(*US, role="economy stimulated by the gold", show=True)])
    st.state("diggings", area=merge_rings(band(*MOTHER_LODE, km=18), band(*NORTH_MINES, km=15)))

    st.step("end", "Rush gives way to settlement", "1855",
            """By 1855 at least 300,000 gold-seekers, merchants and other immigrants had come, about half by sea and half by
            land. The largest group was still American, with tens of thousands each of Mexicans, Chinese, Britons,
            Australians, French and Latin Americans. Gold could now be won profitably only by medium to large groups of
            workers, and the owners of the mining companies made the money. Agriculture and ranching had spread to feed the
            settlers, and roads, schools, churches and towns had been built. The Panama Railway across the isthmus opened
            in 1855, and the first transcontinental railroad, completed in 1869, cut a journey of weeks or months to days.""",
            date=when(1855, 1, end=(1855, 12)), camera={"center": [-121.8, 38.2], "zoom": 6.2},
            entities=[ent("First Transcontinental Railroad", "Q1753108", role="cut the journey to days in 1869"),
                      ent(*CAL, role="state transformed by the rush", show=True)])
    st.state("sf", state="held")
    st.state("sacramento", state="held")

    features = [
        site("mill", MILL, "Sutter's Mill, Coloma", "Sutter's Mill", "Q1973789"),
        site("fort", FORT, "Sutter's Fort", "Sutter's Fort", "Q2792626"),
        city("sacramento", SACRAMENTO, "Sacramento", name="Sacramento", qid="Q18013", kind="city"),
        city("sf", SF, "San Francisco", name="San Francisco", qid="Q62", kind="port"),
        city("honolulu", HONOLULU, "Honolulu", name="Honolulu", kind="port"),
        city("nyc", NYC, "New York", name="New York City", kind="port"),
        city("capehorn", HORN, "Cape Horn", name="Cape Horn", kind="site"),
        city("valparaiso", VALPARAISO, "Valparaiso", name="Valparaiso", kind="port"),
        city("panamacity", PANAMA, "Panama City", name="Panama City", kind="port"),
        city("acapulco", ACAPULCO, "Acapulco", name="Acapulco", kind="port"),
        city("independence", INDEPENDENCE, "Independence", name="Independence, Missouri", kind="town"),
        city("laramie", LARAMIE, "Fort Laramie", name="Fort Laramie", kind="site"),
        city("southpass", SOUTHPASS, "South Pass", name="South Pass", kind="pass"),
        city("slc", SLC, "Salt Lake City", name="Salt Lake City", kind="city"),
        march("routeoregon", "Siskiyou Trail from Oregon", chain(OREGON), route_kind="migration"),
        march("routehawaii", "From the Hawaiian Islands", sea_chain(HAWAII), route_kind="voyage"),
        march("routesonora", "From Sonora", chain(SONORAN), route_kind="migration"),
        march("routechile", "From Valparaiso", sea_chain(CHILE), route_kind="voyage"),
        march("routehorn", "Round Cape Horn", sea_chain(HORN_A + HORN_B[1:]), route_kind="voyage"),
        march("routeisthmus", "Isthmus of Panama route", sea_chain(ISTH_A) , route_kind="voyage"),
        march("routenica", "Nicaragua route", sea_chain(NICA), route_kind="voyage"),
        march("routeoverland", "California Trail", chain(OVER_A + OVER_B[1:]), route_kind="migration"),
        region("diggings", "extent", "Gold Country diggings", hull(MILL, offset(MILL, east=10_000), offset(MILL, north=10_000), km=10), side="us"),
        region("affected", "affected", "Native lands overrun by mining", hull(MILL, (-120.4, 38.0), (-121.2, 39.8), km=40)),
    ]
    return st.doc(
        schema=3, slug="california-gold-rush", kind="migration",
        entity={"name": "California Gold Rush", "wikidata": "Q17550"},
        title="The California gold rush, 1848-1855", date_label="1848–1855", year=1848,
        period={"start": {"year": 1848, "month": 1}, "end": {"year": 1855, "month": 12}},
        camera={"center": [-95.0, 25.0], "zoom": 2.3},
        intro="""On 24 January 1848 gold turned up in a mill's tailrace in the Sierra Nevada foothills, in a California that
        the United States had recently conquered from Mexico. Over the next seven years about 300,000 people came, from the
        rest of the United States and from virtually every continent. Roughly half arrived by sea and half overland. They
        sailed round Cape Horn, crossed the isthmus of Panama or Nicaragua, drove wagons along the California Trail, came
        north from Sonora, and sailed from Chile and Hawaii. This story replays the routes, the arrival of the
        forty-niners in 1849, statehood in 1850 and the human cost to Native Californians.""",
        outcome="""At least 300,000 people reached California by 1855, the state was admitted in 1850, San Francisco grew into
        a boomtown, and Native Californians suffered starvation, disease, killings and the loss of land and food sources.""",
        uncertainty="""All route lines (Cape Horn, Panama, Nicaragua, the California Trail, the Siskiyou and Sonora roads, and the
        Chile and Hawaii sea lanes) are conjectural reconstructions through named capes, towns and passes, not surveyed
        tracks. The Gold Country and Native-lands regions are drawn around named mining towns, not mapped boundaries.
        Arrival figures are estimates (about 90,000 in 1849, at least 300,000 by 1855). The Bridge Gulch toll of more
        than 150 Wintu is the usual count; descendants say 500 to 600, and the numbers are disputed. The three 1849
        route steps are dated to the year only. Routes from Asia and Australasia cross the Pacific and are mentioned
        in text only.""",
        legend=[{"swatch": "#b45309", "label": "Voyage or trail (reconstructed)", "style": "line"},
                {"swatch": "#facc15", "label": "Gold Country diggings", "style": "fill"},
                {"swatch": "#dc2626", "label": "Native lands overrun", "style": "fill"}],
        sources=[{"title": "California gold rush — Wikipedia", "url": "https://en.wikipedia.org/wiki/California_gold_rush", "kind": "web"},
                 {"title": "California Trail — Wikipedia", "url": "https://en.wikipedia.org/wiki/California_Trail", "kind": "web"},
                 {"title": "Bridge Gulch massacre — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bridge_Gulch_massacre", "kind": "web"},
                 {"title": "Sacramento, California — Wikipedia", "url": "https://en.wikipedia.org/wiki/Sacramento,_California", "kind": "web"},
                 {"title": "Compromise of 1850 — Wikipedia", "url": "https://en.wikipedia.org/wiki/Compromise_of_1850", "kind": "web"}],
        sides=[{"id": "us", "name": "United States", "color": "#1d4ed8", "polity": {"name": US[0], "wikidata": US[1]}},
               {"id": "mex", "name": "Mexico", "color": "#15803d", "polity": {"name": MEX[0], "wikidata": MEX[1]}},
               {"id": "world", "name": "Gold-seekers from abroad", "color": "#a16207"}],
        units=[{"id": "horn", "side": "us", "kind": "fleet", "label": "Cape Horn ships"},
               {"id": "isthmus", "side": "us", "kind": "fleet", "label": "Isthmus travellers"},
               {"id": "overland", "side": "us", "kind": "caravan", "label": "Wagon trains"},
               {"id": "oregon", "side": "us", "kind": "group", "label": "Oregonians"},
               {"id": "hawaii", "side": "world", "kind": "ship", "label": "From Hawaii"},
               {"id": "sonora", "side": "mex", "kind": "group", "label": "Sonorans"},
               {"id": "chile", "side": "world", "kind": "fleet", "label": "Chileans"}],
        features=features,
    )
