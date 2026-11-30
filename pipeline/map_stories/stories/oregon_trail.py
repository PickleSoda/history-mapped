"""The Oregon Trail, 1840-1869 — map story builder (schema 3, migration).
Sources: the Wikipedia article Oregon Trail (lead, Great Migration of 1843, Early emigrants, Mormon emigration,
Routes by state, Cholera, Deaths, Trail decline), read through `brief` and `research`.
Anchors: Independence, Fort Hall, Fort Kearny, Fort Boise from their P625 (brief); Fort Laramie, Independence Rock,
South Pass, Fort Bridger, The Dalles, Oregon City, Chimney Rock, Soda Springs, Omaha, Whitman Mission from `places`.
Reconstructed: every route line (waypoints named in the article, joined loosely), the cholera and settlement areas."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

INDEP = (-94.414, 39.0925)
KANSAS_X = (-95.7, 39.05)
BLUE = (-96.7, 39.7)
KEARNY = (-99.0, 40.65)
ASH = (-101.7, 41.3)
CHIMNEY = (-103.348, 41.704)
LARAMIE = (-104.518, 42.213)
INDROCK = (-107.133, 42.494)
SPASS = (-108.914, 42.370)
BRIDGER = (-110.392, 41.317)
MONTPELIER = (-111.3, 42.32)
SODA = (-111.604, 42.655)
HALL = (-112.635, 43.020)
AMFALLS = (-112.85, 42.77)
THREEISL = (-115.3, 42.95)
BOISE = (-117.020, 43.824)
FAREWELL = (-117.23, 44.28)
LAGRANDE = (-118.10, 45.32)
WHITMAN = (-118.464, 46.041)
WALLA = (-118.91, 46.08)
PENDLETON = (-118.79, 45.67)
JOHNDAY = (-120.4, 45.7)
DALLES = (-121.184, 45.602)
BARLOW = (-121.75, 45.30)
HOODRIVER = (-121.52, 45.715)
CASCADES = (-121.9, 45.68)
GORGE_W = (-122.22, 45.56)
WASHOUGAL = (-122.35, 45.575)
WILL_MOUTH = (-122.76, 45.645)
PORTLAND = (-122.67, 45.52)
OREGON_CITY = (-122.607, 45.357)
OMAHA = (-95.938, 41.259)
SLC = (-111.89, 40.76)

S_EAST = [INDEP, KANSAS_X, BLUE, KEARNY]
S_PLATTE = [KEARNY, ASH, CHIMNEY, LARAMIE]
S_SWEET = [LARAMIE, INDROCK, SPASS]
S_BEAR = [SPASS, BRIDGER, MONTPELIER, SODA, HALL]
S_SNAKE = [HALL, AMFALLS, THREEISL, BOISE]
S_BLUE = [BOISE, FAREWELL, LAGRANDE, WHITMAN, WALLA]
S_COLUMBIA = [WALLA, JOHNDAY, DALLES]
S_BARLOW = [DALLES, BARLOW, OREGON_CITY]
S_RIVER = [DALLES, HOODRIVER, CASCADES, GORGE_W, WASHOUGAL, WILL_MOUTH, PORTLAND, OREGON_CITY]
S_BYPASS = [BOISE, FAREWELL, LAGRANDE, PENDLETON, JOHNDAY, DALLES]  # after 1847, past the closed Whitman Mission
S_MORMON = [OMAHA, (-98.5, 40.95), (-101.0, 41.2), LARAMIE, INDROCK, SPASS, BRIDGER, SLC]

CH = ("Cholera", "Q12090")
TERR = ("Nebraska Territory", "Q751536")
OREG = ("Oregon", "Q824")


def build() -> dict:
    st = Story()
    full = chain(S_EAST, S_PLATTE, S_SWEET, S_BEAR, S_SNAKE, S_BLUE, S_COLUMBIA)

    st.step("first-wagons", "Wagons to the Columbia", "1840", """The trail was first worn by fur traders and trappers who travelled on foot or horseback from about 1811. In September 1840 Robert Newell and Joseph Meek brought their families and three wagons from Fort Hall to Fort Walla Walla, the first wagons to reach the Columbia River overland. They opened the final leg of the Oregon Trail to wagons. East of Fort Hall wheels were not new: by 1836, when the first migrant wagon train was organized in Independence, Missouri, a wagon trail had been cleared as far as Fort Hall.""",
            date=when(1840, 9), camera={"center": [-114.0, 44.0], "zoom": 4.6},
            entities=[ent("Fort Hall", "Q5471267", role="trading post where the wagons set out")])
    st.state("route", active=True, line=chain(S_SNAKE, S_BLUE))
    st.state("mormon", active=False)
    st.state("barlow", active=False)
    st.state("hall", active=True)
    st.state("walla", active=True)
    st.put("early", start=list(HALL), at=list(WALLA), move="migrate", via=S_SNAKE[1:] + S_BLUE[1:-1])
    conj(st)

    st.step("first-parties", "The first emigrant parties", "1841–1842", """In 1841 the Bartleson-Bidwell Party became the first emigrant group credited with using the trail. It was bound for California, but about half the party left it at Soda Springs, Idaho, and went on to the Willamette Valley, leaving their wagons at Fort Hall. On 16 May 1842 a second organized train of more than 100 pioneers, led by Elijah White, set out from Elm Grove, Missouri. It broke up after Fort Hall, the single men hurrying ahead and the families following. At first the main jumping-off points were Independence and Kansas City, Missouri.""",
            date=when(1841, end=(1842, 12)), camera={"center": [-104.0, 42.0], "zoom": 3.9},
            entities=[ent("Independence", "Q24603", role="jumping-off town")])
    st.state("route", line=full)
    st.state("independence", active=True)
    st.hide("early")
    st.put("parties", start=list(INDEP), at=list(HALL), move="migrate",
           via=S_EAST[1:] + S_PLATTE[1:] + S_SWEET[1:] + S_BEAR[1:-1])
    conj(st)

    st.step("train-1843", "The Great Migration departs", "1843", """In 1843 an estimated 700 to 1,000 emigrants left for Oregon, the first large train, in what was dubbed the Great Migration of 1843. John Gantt, a former army captain and fur trader, was contracted to guide them to Fort Hall for one dollar a person. The trail crossed Kansas, following the Little Blue River to the south side of the Platte, near the site of Fort Kearny, the army post founded in 1848 about 200 miles from the Missouri River, where the trail and its many offshoots nearly all converged.""",
            date=when(1843, end=(1843, 10)), camera={"center": [-99.0, 40.6], "zoom": 5.0},
            entities=[ent("Fort Kearny", "Q5471425", role="convergence point on the Platte")])
    st.hide("parties")
    st.put("train", start=list(INDEP), at=list(KEARNY), move="migrate", via=S_EAST[1:-1])
    conj(st)
    st.state("kearny", active=True)

    st.step("platte-pass", "Up the Platte to South Pass", "1843", """From the lower Platte the wagons went up the braided Platte and the North Platte, past landmarks such as Chimney Rock, to Fort Laramie. Marcus Whitman, who had made a hard midwinter trip from Oregon to St. Louis to appeal his backers' decision to abandon several of the Oregon missions, joined the train on the Platte for the return. Beyond Fort Laramie the trail followed the Sweetwater past Independence Rock, crossing it as many as nine times, and went over the Continental Divide at South Pass, a wide and easy pass.""",
            date=when(1843), camera={"center": [-105.0, 42.0], "zoom": 5.0},
            entities=[ent("Marcus Whitman", "Q979972", role="joined the train on the Platte")])
    st.state("laramie", active=True)
    st.state("spass", active=True)
    st.put("train", at=list(SPASS), move="migrate", via=S_PLATTE[1:] + S_SWEET[1:-1])
    conj(st)

    st.step("blue-mountains", "Fort Hall and the Blue Mountains", "1843", """At Fort Hall agents of the Hudson's Bay Company urged the emigrants to abandon their wagons for pack animals. Whitman disagreed and volunteered to lead the wagons through. The worst obstacle was the Blue Mountains of Oregon, where a road had to be cut through heavy timber. At The Dalles no road passed Mount Hood, so wagons were dismantled and floated down the Columbia while the animals went over a rough track. Nearly all arrived in the Willamette Valley by early October.""",
            date=when(1843, end=(1843, 10)), camera={"center": [-116.0, 44.8], "zoom": 4.3},
            entities=[ent("Fort Hall", "Q5471267", role="where the Hudson's Bay Company urged leaving the wagons"),
                      ent("Pacific Northwest", "Q12603", role="destination")])
    st.state("route", line=chain(S_EAST, S_PLATTE, S_SWEET, S_BEAR, S_SNAKE, S_BLUE, S_COLUMBIA, S_RIVER))
    st.state("hall", state="held")
    st.state("dalles", active=True)
    st.state("orcity", active=True)
    st.put("train", at=list(OREGON_CITY), move="migrate",
           via=S_BEAR[1:] + S_SNAKE[1:] + S_BLUE[1:] + S_COLUMBIA[1:] + S_RIVER[1:-1])
    conj(st)
    st.state("willamette", active=True, state="new")

    st.step("barlow", "The Barlow Road", "1846", """In 1846 the Barlow Road was finished around Mount Hood. It was a toll road, five dollars a wagon and ten cents a head of stock, rough and steep with poor grass, but cheaper and safer than rafting the Columbia gorge and its rapids. With it a passable wagon road ran the whole way from the Missouri to the Willamette Valley, about 2,000 miles. It became the most popular of the routes into the valley, and the trail's busiest years, from 1846 to 1869, began.""",
            date=when(1846), camera={"center": [-121.8, 45.5], "zoom": 7.0},
            entities=[ent("Oregon Country", "Q388164", role="destination")])
    st.state("barlow", active=True, line=chain(S_BARLOW))
    st.hide("train")
    st.put("late", start=list(DALLES), at=list(OREGON_CITY), move="migrate", via=S_BARLOW[1:-1])
    conj(st)

    st.step("mormons", "The Mormon branch", "1847", """After persecution in Missouri and Illinois and the killing of Joseph Smith in 1844, the Latter Day Saints looked west. In 1847 Brigham Young led a small, fast-moving group from the Winter Quarters camps near Omaha and the Iowa settlements around Council Bluffs. They followed the northern bank of the Platte to Fort Laramie and the main trail with Oregon emigrants to Fort Bridger, where they left it and followed the rough Hastings Cutoff through the Wasatch Mountains to the Salt Lake Valley in present-day Utah. Between 1847 and 1860 over 43,000 Mormon settlers followed Young to Utah, and Mormon emigrants arrived in Salt Lake City every year through 1868.""",
            date=when(1847), camera={"center": [-103.0, 41.5], "zoom": 4.4},
            entities=[ent("Brigham Young", "Q203559", role="led the vanguard"),
                      ent("Salt Lake Valley", "Q377106", role="destination")])
    st.state("mormon", active=True, line=chain(S_MORMON))
    st.hide("late")
    st.put("mormon", start=list(OMAHA), at=list(SLC), move="migrate", via=S_MORMON[1:-1])
    conj(st)

    st.step("whitman", "Whitman Mission and the forts", "1847–1848", """In November 1847 a group of Cayuse killed the Whitmans and eleven other settlers, and the mission near Fort Nez Perces closed. The trail then bypassed it and ran almost due west by present Pendleton, across the Umatilla, John Day and Deschutes rivers to The Dalles. In 1848 Fort Kearny was established on the Platte, and about then the army bought Fort Laramie, formerly the trading post Fort John, to protect travellers. Fort Laramie was the last army outpost until the coast, and Kearny the first place on the trail to buy emergency supplies or send mail.""",
            date=when(1847, 11, end=(1848, 12)), camera={"center": [-108.0, 43.8], "zoom": 3.9},
            entities=[ent("Fort Kearny", "Q5471425", role="army post founded 1848"),
                      ent("Marcus Whitman", "Q979972", role="killed at his mission in 1847")])
    st.hide("mormon")
    st.state("whitman", active=True, state="destroyed")
    st.state("route", line=chain(S_EAST, S_PLATTE, S_SWEET, S_BEAR, S_SNAKE, S_BYPASS, S_RIVER))
    st.put("late", start=list(PENDLETON), at=list(DALLES), move="migrate", via=[JOHNDAY])
    conj(st)

    st.step("cholera", "Gold rush and cholera on the Platte", "1849–1855", """The 1849 gold rush swung most emigrants to California; almost 200,000 went there between 1849 and 1860. The California Trail left the main road near the Raft River and Snake River junction. Far to the east, travellers on the combined California, Oregon and Mormon trails shared the camping spots by the freshwater streams along the Platte, and with essentially no sewage facilities these became sources of cholera. Between 1849 and 1855 it killed up to 3 percent of all travellers. The true toll of all causes is unknown, because graves were hidden or trampled.""",
            date=when(1849, end=(1855, 12)), camera={"center": [-103.0, 41.8], "zoom": 5.2},
            entities=[ent(*CH, role="main killer on the trail")])
    st.state("cholera", active=True, state="infected", area=hull(KEARNY, CHIMNEY, LARAMIE, km=60))
    st.put("late", start=list(INDEP), at=list(LARAMIE), move="migrate", via=S_EAST[1:] + S_PLATTE[1:-1])
    conj(st)

    st.step("cutoffs", "Cutoffs, ferries and bridges", "1844–1862", """Travellers improved the road to spread the traffic and save days. The Sublette-Greenwood Cutoff of 1844 left the main trail west of South Pass and cut about 70 miles, at the price of 45 waterless miles. Hudspeth's Cutoff of 1849 skirted Fort Hall, and the McAuley Cutoff of 1852 bypassed the climb over Big Hill. The Lander Road of 1858 and Goodale's Cutoff of 1862 opened new lines west of South Pass and through present-day Idaho. Ferries on the Green River carried wagons in peak season.""",
            date=when(1852, end=(1862, 12)), camera={"center": [-111.0, 42.8], "zoom": 5.4},
            entities=[ent("Fort Hall", "Q5471267", role="bypassed by Hudspeth's Cutoff")])
    st.state("cholera", state="recovered")
    st.put("late", at=list(HALL), move="migrate", via=S_SWEET[1:] + S_BEAR[1:-1])
    conj(st)

    st.step("civil-war", "The Civil War years", "1861–1865", """Travel fell after 1860. The Civil War disrupted the trail, though many travellers in 1861 to 1863 were fleeing the war and its drafts, in both North and South. Native attacks rose after most army troops were withdrawn, as miners and ranchers pushed into native lands. Goodale's Cutoff, developed in Idaho in 1862, kept Oregon-bound travellers away from much of the trouble near the Snake River. The trail now crossed Nebraska Territory and, from 1863, Idaho Territory, and Oregon had been a state since 1859.""",
            date=when(1861, end=(1865, 4)), camera={"center": [-108.0, 42.5], "zoom": 3.9},
            entities=[ent(*TERR, show=True, role="territory the Platte road crossed"),
                      ent("American Civil War", "Q8676", role="disrupted travel"),
                      ent(*OREG, show=True, role="destination state")])
    st.put("late", at=list(BOISE), move="migrate", via=S_SNAKE[1:-1])
    conj(st)

    st.step("railroad", "The railroad ends the wagon road", "1869", """In 1869 the first transcontinental railroad was completed. The trip took seven days and cost as little as 65 dollars, far less than months in a wagon. The trail's years of heaviest traffic, 1846 to 1869, were over, and about 400,000 settlers, farmers, miners, ranchers and business people had used it and its offshoots. Some still drove wagons west into the 1890s. Highways and railroads, among them US 26 and Interstates 80 and 84, later ran beside long stretches of it, and wagon ruts and names carved at registers are preserved.""",
            date=when(1869), camera={"center": [-108.0, 42.5], "zoom": 3.9},
            entities=[ent("First Transcontinental Railroad", "Q1753108", role="replaced the trail"),
                      ent("Oregon", "Q824", role="where the trail ended")])
    st.put("late", at=list(OREGON_CITY), move="migrate", via=S_BYPASS[1:] + [BARLOW])
    conj(st)

    willamette = hull(OREGON_CITY, (-123.04, 44.94), (-123.09, 44.05), km=30)
    features = [
        city("independence", INDEP, "Independence", name="Independence", qid="Q24603"),
        city("kearny", KEARNY, "Fort Kearny", name="Fort Kearny", qid="Q5471425", kind="site"),
        city("laramie", LARAMIE, "Fort Laramie", kind="site"),
        city("spass", SPASS, "South Pass", kind="pass"),
        city("hall", HALL, "Fort Hall", name="Fort Hall", qid="Q5471267", kind="site"),
        city("walla", WALLA, "Fort Walla Walla", kind="site"),
        city("dalles", DALLES, "The Dalles", kind="port"),
        city("orcity", OREGON_CITY, "Oregon City", kind="city"),
        city("whitman", WHITMAN, "Whitman Mission", kind="site"),
        march("route", "Oregon Trail main road", full, side="e", route_kind="migration"),
        march("barlow", "Barlow Road, 1846", chain(S_BARLOW), side="e", route_kind="road"),
        march("mormon", "Mormon branch, 1847", chain(S_MORMON), side="m", route_kind="migration"),
        region("cholera", "affected", "Cholera along the Platte, 1849–55", hull(KEARNY, CHIMNEY, LARAMIE, km=60)),
        region("willamette", "spread", "Willamette Valley settlement", willamette, side="e"),
    ]
    return st.doc(
        schema=3, slug="oregon-trail", kind="migration",
        entity={"name": "Oregon Trail", "wikidata": "Q862312"},
        title="The Oregon Trail, 1840–1869", date_label="1840–1869", year=1840,
        period={"start": {"year": 1840, "month": 9}, "end": {"year": 1869, "month": 12}},
        camera={"center": [-108.0, 42.5], "zoom": 3.9},
        intro="""The Oregon Trail was a wagon road of about 2,170 miles that joined the Missouri River to the valleys of Oregon Territory. Fur traders and trappers laid it out from about 1811 to 1840, and at first it could be used only on foot or horseback. From Independence, Missouri it climbed the Platte and Sweetwater valleys, crossed the Continental Divide at South Pass, followed the Bear and Snake rivers by Fort Hall and Fort Boise, and went over the Blue Mountains to the Columbia and Oregon City. The Great Migration of 1843 opened a wagon road as far as The Dalles, the Barlow Road completed it to the Willamette Valley in 1846, and the transcontinental railroad closed the story in 1869. About 400,000 people used the trail and its offshoots.""",
        outcome="About 400,000 settlers, farmers, miners, ranchers and business people used the trail and its offshoots. Its use declined after the transcontinental railroad was completed in 1869, though some emigrants used it into the 1890s. Its wagon ruts and landmarks are now preserved.",
        uncertainty="Every route line is a reconstruction: named waypoints joined loosely, with variants, cutoffs and ferry sites simplified to one main road. The Mormon branch and the Barlow and Columbia river lines are likewise approximate. The cholera and Willamette Valley areas are hulls around named places, not surveyed limits. Unit starting points and positions are conjectural. The number of deaths is known only from widely varying estimates, because graves were often disguised or run over by livestock: cholera killed up to 3 percent of all travellers in the epidemic years 1849–1855; several estimates put deaths at 3 to 10 percent of emigrants; John Unruh estimated a 4 percent death rate, or 16,000 of 400,000 pioneers on all trails. Emigrant counts for the early years are uncertain too, because the army's Fort Laramie records of about 1849 to 1855 were lost or destroyed. The army's purchase of Fort Laramie is dated 1848 in one account and 1849 in another. Traffic is said both to have declined after 1855, when the Panama Railroad across the isthmus was completed, and to have diminished after 1860 with the disruptions of the Civil War. Newell and Meek's wagons of 1840 are said to have opened the final leg to wagons, yet the settlers of 1843 are also said to have cut the first wagon road over the Blue Mountains.",
        legend=[{"swatch": "#b45309", "label": "Trail (reconstructed)", "style": "line"},
                {"swatch": "#7c3aed", "label": "Mormon branch", "style": "line"},
                {"swatch": "#dc2626", "label": "Cholera area", "style": "fill"}],
        sources=[{"title": "Oregon Trail — Wikipedia", "url": "https://en.wikipedia.org/wiki/Oregon_Trail", "kind": "web"}],
        sides=[{"id": "e", "name": "Emigrants", "color": "#b45309"},
               {"id": "m", "name": "Latter-day Saints", "color": "#7c3aed"}],
        units=[{"id": "parties", "side": "e", "kind": "group", "label": "1841–42 parties"},
               {"id": "early", "side": "e", "kind": "group", "label": "Early parties"},
               {"id": "train", "side": "e", "kind": "group", "label": "The 1843 wagon train"},
               {"id": "late", "side": "e", "kind": "group", "label": "Emigrant wagons"},
               {"id": "mormon", "side": "m", "kind": "group", "label": "Mormon vanguard, 1847"}],
        features=features,
    )
