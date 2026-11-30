"""The Latter-day Saint gathering and exodus, 1830-1869 — map story builder (schema 3, migration).
Sources: Wikipedia articles on the Church (Beginnings, Pioneer era), the Mormon Trail, the 1838 Mormon War, Zion's Camp,
the Utah War, Winter Quarters, the handcart pioneers, read through `brief` and `research`.
Anchors: towns from their own P625 or OSM place points (`places`); Haun's Mill from Wikidata Q1034431.
Reconstructed: every overland route between named stops, the Mormon settlement areas, and unit positions between stops."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) ──
FAYETTE = (-76.809, 42.814)      # Fayette NY, OSM point
PALMYRA = (-77.232, 43.064)
BUFFALO = (-78.88, 42.89)        # waypoint
ERIE = (-80.08, 42.13)           # waypoint
KIRTLAND = (-81.362, 41.629)
INDEPENDENCE = (-94.414, 39.092)
LIBERTY = (-94.419, 39.246)
FARWEST = (-94.132, 39.671)
HAUNS = (-93.839, 39.670)        # Wikidata Q1034431
QUINCY = (-91.410, 39.936)
NAUVOO = (-91.382, 40.550)
CARTHAGE = (-91.136, 40.416)
PISGAH = (-94.101, 41.050)
GARDEN = (-93.607, 40.827)
KANESVILLE = (-95.852, 41.259)
WINTERQ = (-95.966, 41.334)
LARAMIE = (-104.518, 42.213)
CHIMNEY = (-103.348, 41.704)
INDROCK = (-107.133, 42.494)
SOUTHPASS = (-108.914, 42.370)
BRIDGER = (-110.392, 41.317)
SLC = (-111.887, 40.760)
ECHO = (-111.443, 40.977)        # Echo, Utah, Wikidata P625 (foot of Echo Canyon)
HENEFER = (-111.498, 41.016)     # Henefer, Utah, Wikidata P625
BIGMTN = (-111.655, 40.829)      # Big Mountain pass, approximate
CAMPFLOYD = (-112.093, 40.261)   # Camp Floyd State Park, Wikidata P625
KEARNY = (-99.0, 40.65)          # Fort Kearny, Wikidata P625
PROMONTORY = (-112.548, 41.619)
IOWACITY = (-91.530, 41.661)
LEAVENWORTH = (-94.925, 39.360)
MEADOWS = (-113.634, 37.497)     # OSM meadow, 12 km off the search point; conjectural
OGDEN = (-111.97, 41.22)
PROVO = (-111.66, 40.23)
PAROWAN = (-112.83, 37.84)

LEG_OHIO = [FAYETTE, BUFFALO, ERIE, KIRTLAND]
LEG_ZION = [KIRTLAND, (-83.0, 39.96), (-86.16, 39.77), (-89.65, 39.80), (-91.37, 39.71), (-93.0, 39.7), LIBERTY]
LEG_MO = [KIRTLAND, (-83.0, 39.96), (-86.16, 39.77), (-89.65, 39.80), (-92.5, 39.7), FARWEST]
LEG_ILL = [FARWEST, (-93.0, 39.7), (-91.37, 39.71), QUINCY, NAUVOO]
LEG_IOWA = [NAUVOO, (-92.3, 40.8), GARDEN, PISGAH, KANESVILLE, WINTERQ]
WASATCH = [(-110.97, 41.20), (-111.20, 41.12), ECHO, HENEFER, BIGMTN]  # Bear River, Echo Canyon, Big Mountain (approximate)
LEG_PLATTE = [WINTERQ, (-97.8, 41.4), (-101.7, 41.3), CHIMNEY, LARAMIE, INDROCK, SOUTHPASS, BRIDGER, *WASATCH, SLC]
LEG_HAND = [IOWACITY, (-93.6, 41.6), KANESVILLE, WINTERQ]
LEG_ARMY = [LEAVENWORTH, KEARNY, (-101.7, 41.3), LARAMIE, INDROCK, SOUTHPASS, BRIDGER, *WASATCH, SLC, CAMPFLOYD]

OHIO = ("Ohio", "Q1397")
MISSOURI = ("Missouri", "Q1581")
ILLINOIS = ("Illinois", "Q1204")
UTAH = ("Utah Territory", "Q128026")
INDIAN_COUNTRY = ("Indian Territory", "Q868245")  # Indian Country of the 1834 act; cut back by the Kansas-Nebraska Act of 1854
JS = ("Joseph Smith", "Q47102")
BY = ("Brigham Young", "Q203559")
CHURCH = ("The Church of Jesus Christ of Latter-day Saints", "Q42504")


def build() -> dict:
    st = Story()

    st.step("organized", "A church organized in western New York", "April 1830",
            """On 6 April 1830 Joseph Smith formally organized the Church of Christ in western New York, in the Palmyra and Fayette country where the Book of Mormon, which he said he had translated from golden plates, had just been published. The first converts were drawn partly by that book. The movement grew out of the religious ferment of the Second Great Awakening, and Smith already thought of a New Jerusalem, called Zion, to be built somewhere in North America. From this small rural base the story begins.""",
            date=when(1830, 4), camera={"center": [-77.5, 43.0], "zoom": 6.0},
            entities=[ent(*JS, role="founder"), ent(*CHURCH, role="the church")])
    st.state("palmyra", active=True)
    st.state("fayette", active=True)
    st.put("church", start=list(FAYETTE), at=list(FAYETTE))

    st.step("kirtland", "Gathering at Kirtland and a claim on Jackson County", "1831",
            """In 1831 the church moved to Kirtland, Ohio, which became its headquarters for the next several years. The same year Smith began planting an outpost in Jackson County, Missouri, where he meant to move the headquarters in time and to build Zion; in August he named Independence its centre place. The church was now split between a base in Ohio and a distant settlement in western Missouri, and that split set the pattern of the following decade: new converts gathering to one place after another.""",
            date=when(1831), camera={"center": [-87.0, 40.5], "zoom": 4.4},
            entities=[ent(*OHIO, role="home of the Kirtland headquarters", show=True), ent(*MISSOURI, role="site of the planned Zion", show=True)])
    st.state("route-ohio", active=True, line=chain(LEG_OHIO))
    st.state("kirtland", active=True)
    st.put("church", at=list(KIRTLAND), move="migrate", via=LEG_OHIO[1:-1])
    conj(st)
    st.state("independence", active=True)
    st.put("missouri", start=list(INDEPENDENCE), at=list(INDEPENDENCE))

    st.step("jackson", "Expelled from Jackson County", "1833",
            """In 1833 Missouri settlers violently expelled the Latter Day Saints from Jackson County. The refugees found shelter in the neighbouring counties, especially Clay County, to the north. The loss struck at the heart of the church's hope for Zion. It also set up a conflict that would recur: a gathering of believers in one county, a hostile reaction from older settlers, and state officials on the settlers' side, among them the lieutenant governor, Lilburn Boggs.""",
            date=when(1833, 11), camera={"center": [-87.5, 40.5], "zoom": 4.3},
            entities=[ent(*MISSOURI, role="state where the settlers drove them out", show=True)])
    st.state("independence", state="contested")
    st.put("missouri", at=list(LIBERTY), move="retreat")
    st.state("liberty", active=True)

    st.step("zion", "Zion's Camp marches west", "May to July 1834",
            """In May and June 1834 Smith led an expedition from Kirtland to Clay County, Missouri, to win back the land in Jackson County. Local militias formed and outnumbered his men, and Smith dictated another revelation saying that the church was not yet worthy to redeem Zion. The camp was disbanded on 25 July 1834 during a cholera epidemic, and most survivors went back to Ohio. It did not regain the land, but it formed a core of leaders who would reappear in later years.""",
            date=when(1834, 5, end=(1834, 7)), camera={"center": [-88.0, 40.2], "zoom": 4.6},
            entities=[ent(*JS, role="leader of the expedition")])
    st.state("route-zion", active=True, line=chain(LEG_ZION))
    st.put("zion", start=list(KIRTLAND), at=list(LIBERTY), move="march", via=LEG_ZION[1:-1])
    conj(st)

    st.step("temple", "The Kirtland Temple and the crash", "1836 to early 1838",
            """Back in Ohio the church flourished. It built the Kirtland Temple, whose 1836 dedication was likened by members to Pentecost, and Smith published new revelations. Then, in 1837, the collapse of the church's financial ventures in Kirtland set off a scandal and widespread defections, and the Ohio headquarters broke up. A wave of Saints headed for northern Missouri, where the state had created Caldwell County in 1836 as a refuge, with Far West as its seat; Mormons had already been buying land there.""",
            date=when(1836, end=(1838, 1)), camera={"center": [-88.0, 40.5], "zoom": 4.5},
            entities=[ent(*OHIO, role="Kirtland headquarters", show=True)])
    st.hide("zion")
    st.state("route-zion", active=False)
    st.state("liberty", state="held")
    st.state("farwest", active=True)
    st.put("missouri", at=list(FARWEST), move="migrate")
    st.note(offset(KIRTLAND, east=15_000, north=-15_000), "Kirtland Temple, dedicated 1836", "event")

    st.step("war", "The Missouri Mormon War", "August to November 1838",
            """Smith regrouped at Far West in 1838. After an election-day brawl at Gallatin on 6 August, vigilantes besieged De Witt and the Mormons raided Daviess County. Governor Lilburn Boggs ordered them exterminated or driven from the state, and some 2,500 troops closed round Caldwell County. On 30 October a militia and mob attacked Haun's Mill and killed 17 Mormons, the bloodiest event of the war. The Saints surrendered at Far West on 1 November, and Smith was jailed at Liberty.""",
            date=when(1838, 8, end=(1838, 11)), camera={"center": [-93.8, 39.7], "zoom": 8.0},
            entities=[ent(*MISSOURI, role="state that expelled the Saints", show=True), ent("Lilburn Boggs", "Q880400", role="governor, issued the order"),
                      ent("Haun's Mill massacre", "Q1034431", role="attack of 30 October 1838")])
    st.hide("missouri")
    st.put("church", start=list(KIRTLAND), at=list(FARWEST), move="migrate", via=LEG_MO[1:-1])
    conj(st)
    st.state("route-mo", active=True, line=chain(LEG_MO))
    st.state("saints-mo", active=True, state="contested", area=hull(FARWEST, HAUNS, km=18))
    st.state("hauns", active=True, state="destroyed")
    st.state("farwest", state="captured", by="mo")

    st.step("illinois", "Across the Mississippi to Nauvoo", "1839",
            """In April 1839 Smith escaped from custody, in circumstances that remain uncertain, and joined about 10,000 displaced Saints who had taken refuge in Illinois. Residents of Quincy took them in, and Smith then bought swampy woodland at the hamlet of Commerce, on the Mississippi north of Quincy. The Saints turned the swampland into a town, renamed it Nauvoo, and made it the church's new headquarters. The journey east from Far West ended the church's years in Missouri.""",
            date=when(1839), camera={"center": [-92.0, 40.2], "zoom": 6.2},
            entities=[ent(*ILLINOIS, role="state that received the refugees", show=True), ent("Nauvoo", "Q576110", role="new headquarters")])
    st.state("saints-mo", active=False)
    st.state("route-ill", active=True, line=chain(LEG_ILL))
    st.state("quincy", active=True)
    st.state("nauvoo", active=True, state="founded")
    st.put("church", at=list(NAUVOO), move="migrate", via=LEG_ILL[1:-1])
    conj(st)

    st.step("nauvoo", "Nauvoo grows", "1840 to 1844",
            """Nauvoo grew quickly. Missionaries sent to Europe and elsewhere brought in new converts, who flooded into the city. In these years Smith introduced polygamy to his closest associates, established temple ceremonies he said the Lord had revealed, and gave members his full account of the First Vision. By 1844 the church had a city of its own on the river, with its own militia and growing weight in Illinois politics. Rising friction with other Illinois residents followed.""",
            date=when(1840, end=(1844, 5)), camera={"center": [-91.4, 40.5], "zoom": 8.5},
            entities=[ent(*JS, role="president"), ent("Nauvoo", "Q576110", role="church headquarters")])
    st.note(offset(NAUVOO, east=45_000, north=30_000), "Converts arrive from Europe", "event")

    st.step("carthage", "Smith killed at Carthage", "27 June 1844",
            """On 27 June 1844 a mob killed Joseph Smith and his brother Hyrum at Carthage, Illinois, where they were held on a treason charge. Hyrum had been named successor, so the double death opened a succession crisis. Brigham Young took the lead of most of the membership. Smaller groups followed other leaders; together with the main church they make up the Latter Day Saint movement, and the largest of them is today's Community of Christ. Over the next two years conflict with other Illinois residents grew.""",
            date=when(1844, 6), camera={"center": [-91.3, 40.5], "zoom": 9.0},
            entities=[ent(*JS, role="killed in Carthage jail"), ent("Hyrum Smith", "Q2976186", role="brother, killed with him"),
                      ent(*BY, role="took leadership of most Saints")])
    st.state("carthage", active=True, state="contested")

    st.step("exodus", "Out of Nauvoo and across Iowa", "February to June 1846",
            """On 4 February 1846 the departure from Nauvoo began under Young, in the worst of winter. The Saints crossed the Mississippi and followed primitive territorial roads and Native American trails across Iowa. Young had planned a summer rush by about 300 men and expected four to six weeks to the Missouri River, but rain, axle-deep mud, swollen rivers and poor preparation stretched the trip to 16 weeks. The first party reached the Missouri on 14 June.""",
            date=when(1846, 2, end=(1846, 6)), camera={"center": [-93.5, 41.0], "zoom": 6.0},
            entities=[ent(*BY, role="leader of the exodus"), ent(*ILLINOIS, role="state they left", show=True)])
    st.state("route-iowa", active=True, line=chain(LEG_IOWA))
    st.state("pisgah", active=True)
    st.state("garden", active=True)
    st.state("nauvoo", state="abandoned")
    st.put("church", at=list(KANESVILLE), move="migrate", via=LEG_IOWA[1:-2])
    conj(st)

    st.step("winterq", "Winter Quarters on the Missouri", "Winter 1846 to 1847",
            """Unable to reach the Great Basin that season, the Saints wintered on the Missouri River. Some founded Kanesville on the Iowa side, today's Council Bluffs; others crossed to the west bank, in present-day Nebraska, and built Winter Quarters, the largest camp. Accounts of its size differ: about 2,500 people and more than 800 cabins in one, an estimated 3,500 people in 700 dwellings in another. Others wintered in Iowa and nearby states. The Mormon Battalion, a volunteer infantry unit enlisted for the Mexican-American War, left in July 1846 and took some of the men away.""",
            date=when(1846, 7, end=(1847, 3)), camera={"center": [-95.9, 41.3], "zoom": 8.5},
            entities=[ent(*BY, role="led the winter camp"), ent(*INDIAN_COUNTRY, role="unorganized Indian Country west of the Missouri, where the camp stood")])
    st.state("kanesville", active=True)
    st.state("winterq", active=True)
    st.put("church", at=list(WINTERQ), move="migrate")

    st.step("vanguard", "The vanguard company to the Salt Lake Valley", "April to July 1847",
            """On 5 April 1847 a vanguard company of 143 men, three women and two children with 73 wagons left Winter Quarters. It reached Fort Laramie on 1 June and went on along the Oregon Trail past South Pass to Fort Bridger on 7 July. There Young chose the rougher track used by the Donner-Reed party the year before; the company came down Echo Canyon and over Big Mountain, and a "mountain fever" struck Young and several others. The company entered the Salt Lake Valley in July 1847, then outside the United States.""",
            date=when(1847, 4, end=(1847, 7)), camera={"center": [-103.0, 41.5], "zoom": 4.6},
            entities=[ent(*BY, role="leader of the vanguard"), ent(*INDIAN_COUNTRY, role="unorganized Indian Country the trail crossed")])
    st.state("route-platte", active=True, line=chain(LEG_PLATTE))
    st.state("laramie", active=True)
    st.state("bridger", active=True)
    st.state("slc", active=True, state="founded")
    st.put("pioneers", start=list(WINTERQ), at=list(SLC), move="migrate", via=LEG_PLATTE[1:-1])
    conj(st)

    st.step("settle", "A territory of settlements", "1848 to 1855",
            """After 1847 the church built a network of settlements in the valleys around the Great Salt Lake and southward, later called the Mormon Corridor. From 1849 a Perpetual Emigration Fund helped poor members to make the journey, and by 1852 most Nauvoo Saints who wished to leave had done so and the Iowa settlements were abandoned. Converts from the eastern states and from Europe kept arriving. Young governed church and territory alike, and publicized plural marriage in 1852.""",
            date=when(1848, end=(1855, 12)), camera={"center": [-111.9, 39.5], "zoom": 6.0},
            entities=[ent(*UTAH, role="territory organized 1850", show=True), ent(*BY, role="church president and governor")])
    st.state("saints-ut", active=True, state="founded", area=hull(SLC, OGDEN, PROVO, PAROWAN, km=35))
    st.put("church", start=list(WINTERQ), at=list(SLC), move="migrate", via=LEG_PLATTE[1:-1])
    conj(st)
    st.hide("pioneers")
    st.state("route-iowa", active=False)

    st.step("handcarts", "Handcart companies", "1856 to 1860",
            """From 1856 the church ran handcart companies to let poor European emigrants reach Salt Lake City cheaply. Almost 3,000 people, with 653 carts and 50 supply wagons in ten companies, made the journey. The early companies set out from the railhead at Iowa City and crossed Iowa to Council Bluffs and the established trail; those of 1859 and 1860 came by rail and riverboat to Omaha instead. Two 1856 companies, under James Willie and Edward Martin, left late and were caught by heavy snowstorms in Wyoming; more than 210 of their 980 emigrants died.""",
            date=when(1856, end=(1860, 12)), camera={"center": [-102.0, 41.5], "zoom": 4.3},
            entities=[ent(*UTAH, role="destination", show=True)])
    st.state("route-hand", active=True, line=chain(LEG_HAND))
    st.put("handcarts", start=list(IOWACITY), at=list(SLC), move="migrate", via=LEG_HAND[1:] + LEG_PLATTE[1:-1])
    conj(st)

    st.step("utahwar", "The Utah War and Mountain Meadows", "May 1857 to July 1858",
            """By 1857 tension had grown again, largely over accusations involving polygamy and Young's theocratic rule. The Utah War of 1857 to 1858 sent a US Army force towards the territory. In September 1857, amid the tension, leaders of a local Mormon militia ordered the massacre of an emigrant party at Mountain Meadows; about 120 people were killed. The army wintered at Fort Bridger. The war ended by negotiation: Young stepped down for Governor Alfred Cumming, and the army was allowed in, in exchange for a pardon of the settlers. In June 1858 it marched unhindered through an emptied Salt Lake City to Camp Floyd.""",
            date=when(1857, 5, end=(1858, 7)), camera={"center": [-108.0, 39.5], "zoom": 4.5},
            entities=[ent(*UTAH, role="territory in confrontation", show=True), ent(*BY, role="governor until replaced")])
    st.hide("handcarts")
    st.state("route-army", active=True, line=chain(LEG_ARMY))
    st.state("meadows", active=True, state="destroyed")
    st.put("army", start=list(LEAVENWORTH), at=list(CAMPFLOYD), move="march", via=LEG_ARMY[1:-1])
    conj(st)

    st.step("railway", "The railway ends the trail", "May 1869",
            """Between 1847 and 1869 about 80,000 settlers reached the Salt Lake Valley and the region around it. In 1869 the first transcontinental railroad was joined at Promontory Summit, 106 km north-west of Salt Lake City. The wagon and handcart trail that had carried the Saints for twenty-odd years gave way to the train, and later emigrants could travel by rail. Missionaries sent out in these decades to the Sandwich Islands, Chile, Australia, South Africa and all over Europe would carry the church well beyond this valley.""",
            date=when(1869, 5), camera={"center": [-111.9, 40.8], "zoom": 7.0},
            entities=[ent(*UTAH, role="home territory", show=True), ent(*CHURCH, role="the church")])
    st.state("promontory", active=True, state="new")
    st.state("saints-ut", state="peak", area=hull(SLC, OGDEN, PROVO, PAROWAN, km=35))
    st.hide("army")
    st.state("route-army", active=False)

    features = [
        city("palmyra", PALMYRA, "Palmyra", name="Palmyra, New York", kind="town"),
        city("fayette", FAYETTE, "Fayette", name="Fayette", qid="Q3359142", kind="town"),
        city("kirtland", KIRTLAND, "Kirtland", name="Kirtland, Ohio", qid="Q932039", kind="town"),
        city("independence", INDEPENDENCE, "Independence", name="Independence", qid="Q24603", kind="town"),
        city("liberty", LIBERTY, "Liberty", name="Liberty, Missouri", kind="town"),
        city("farwest", FARWEST, "Far West", name="Far West, Missouri", kind="town"),
        site("hauns", HAUNS, "Haun's Mill, 1838", "Haun's Mill massacre", "Q1034431"),
        city("quincy", QUINCY, "Quincy", name="Quincy, Illinois", kind="town"),
        city("nauvoo", NAUVOO, "Nauvoo", name="Nauvoo", qid="Q576110", kind="city"),
        city("carthage", CARTHAGE, "Carthage", name="Carthage, Illinois", kind="site"),
        city("pisgah", PISGAH, "Mount Pisgah", name="Mount Pisgah", kind="village"),
        city("garden", GARDEN, "Garden Grove", name="Garden Grove", kind="village"),
        city("kanesville", KANESVILLE, "Kanesville", name="Council Bluffs", kind="town"),
        city("winterq", WINTERQ, "Winter Quarters", name="Winter Quarters", kind="town"),
        city("laramie", LARAMIE, "Fort Laramie", name="Fort Laramie", kind="town"),
        city("bridger", BRIDGER, "Fort Bridger", name="Fort Bridger", kind="town"),
        city("slc", SLC, "Salt Lake City", name="Salt Lake City", qid="Q23337", kind="city"),
        city("meadows", MEADOWS, "Mountain Meadows, 1857", name="Mountain Meadows", kind="site"),
        site("promontory", PROMONTORY, "Promontory Summit, 1869", "Promontory Summit", "Q96771787"),
        march("route-ohio", "Fayette to Kirtland, 1831", chain(LEG_OHIO), route_kind="migration"),
        march("route-zion", "Zion's Camp, 1834", chain(LEG_ZION), route_kind="campaign"),
        march("route-mo", "Kirtland to Far West, 1838", chain(LEG_MO), route_kind="migration"),
        march("route-ill", "Far West to Nauvoo, 1839", chain(LEG_ILL), route_kind="migration"),
        march("route-iowa", "Nauvoo to Winter Quarters, 1846", chain(LEG_IOWA), route_kind="migration"),
        march("route-platte", "The Mormon Trail, 1847", chain(LEG_PLATTE), route_kind="migration"),
        march("route-hand", "Handcart route from Iowa City, 1856", chain(LEG_HAND), route_kind="migration"),
        march("route-army", "US Army column, 1857–58", chain(LEG_ARMY), side="us", route_kind="campaign"),
        region("saints-mo", "front", "Mormon settlement in Caldwell County, 1838", hull(FARWEST, HAUNS, km=18), side="saints"),
        region("saints-ut", "extent", "Mormon settlement in Utah", hull(SLC, OGDEN, km=20), side="saints"),
    ]
    return st.doc(
        schema=3, slug="the-church-of-jesus-christ-of-latter-day-saints", kind="migration",
        entity={"name": "The Church of Jesus Christ of Latter-day Saints", "wikidata": "Q42504"},
        title="From New York to the Salt Lake Valley: the Latter-day Saint gathering, 1830-1869",
        date_label="1830–1869", year=1830,
        period={"start": {"year": 1830, "month": 4}, "end": {"year": 1869, "month": 5}},
        camera={"center": [-95.0, 41.0], "zoom": 3.8},
        intro="""Joseph Smith organized his church in western New York on 6 April 1830, and for the next four decades its members moved from one gathering place to another. They went to Kirtland in Ohio in 1831, to Jackson County and then northern Missouri, where violence drove them out in 1833 and again in 1838, and then to Nauvoo in Illinois from 1839. After Smith was killed in 1844, Brigham Young led most of the church west to Winter Quarters and in 1847 to the Salt Lake Valley. About 80,000 settlers reached Utah between 1847 and 1869, when the transcontinental railway ended the wagon and handcart trail. The map follows the main body, the Missouri groups, the vanguard, the handcarts and the army.""",
        outcome="By 1869 the church had a base in the Great Basin and a settled Utah Territory, and the railway had replaced the trail.",
        uncertainty="""Every overland line between named stops is reconstructed: the Fayette to Kirtland route via Buffalo and Erie, the Kirtland to Missouri roads of Zion's Camp and the 1838 migration, the track across Iowa, the Platte route and the handcart and army paths, all marked conjectural. The Mormon settlement areas in Caldwell County and Utah are hulls round named towns, not surveyed boundaries. Mountain Meadows rests on a rough OSM point. The size of the Iowa and Missouri groups at each date is not given and units mark main bodies only; population figures follow the sources' rounding. Accounts of Winter Quarters differ (about 2,500 people and more than 800 cabins, or an estimated 3,500 in 700 dwellings), the first arrival at the Missouri in 1846 is dated 13 or 14 June, and how Smith escaped custody in 1839 is uncertain: John Whitmer suggested a bribe. The handcart route drawn is the 1856 one from Iowa City, and the Clay County refugees are drawn at its seat, Liberty.""",
        legend=[{"swatch": "#1d4ed8", "label": "Migration route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Armed expedition or column", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Area of Latter-day Saint settlement", "style": "fill"}],
        sources=[{"title": "The Church of Jesus Christ of Latter-day Saints — Wikipedia", "url": "https://en.wikipedia.org/wiki/The_Church_of_Jesus_Christ_of_Latter-day_Saints", "kind": "web"},
                 {"title": "Mormon Trail — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mormon_Trail", "kind": "web"},
                 {"title": "1838 Mormon War — Wikipedia", "url": "https://en.wikipedia.org/wiki/1838_Mormon_War", "kind": "web"},
                 {"title": "Zion's Camp — Wikipedia", "url": "https://en.wikipedia.org/wiki/Zion%27s_Camp", "kind": "web"},
                 {"title": "Joseph Smith — Wikipedia", "url": "https://en.wikipedia.org/wiki/Joseph_Smith", "kind": "web"},
                 {"title": "Winter Quarters (North Omaha, Nebraska) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Winter_Quarters_(North_Omaha,_Nebraska)", "kind": "web"},
                 {"title": "Mormon handcart pioneers — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mormon_handcart_pioneers", "kind": "web"},
                 {"title": "Utah War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Utah_War", "kind": "web"},
                 {"title": "Promontory, Utah — Wikipedia", "url": "https://en.wikipedia.org/wiki/Promontory,_Utah", "kind": "web"}],
        sides=[{"id": "saints", "name": "Latter-day Saints", "color": "#1d4ed8"},
               {"id": "mo", "name": "Missouri authorities and militia", "color": "#b91c1c"},
               {"id": "us", "name": "United States Army", "color": "#92400e"}],
        units=[{"id": "church", "side": "saints", "kind": "group", "label": "Church main body"},
               {"id": "missouri", "side": "saints", "kind": "group", "label": "Saints in Missouri"},
               {"id": "zion", "side": "saints", "kind": "expedition", "label": "Zion's Camp"},
               {"id": "pioneers", "side": "saints", "kind": "group", "label": "Vanguard company, 1847"},
               {"id": "handcarts", "side": "saints", "kind": "caravan", "label": "Handcart companies"},
               {"id": "army", "side": "us", "kind": "army", "label": "US Army column"}],
        features=features,
    )
