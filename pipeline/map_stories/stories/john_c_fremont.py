"""John C. Frémont's western expeditions, 1842-1854 — map story builder (schema 3, exploration).
Sources: the Wikipedia article on John C. Frémont (expedition sections), read through `brief` and `research`.
Anchors: Sutter's Fort from its P625; other towns, passes and lakes are placed from common knowledge of their
modern positions and every route between them is reconstructed (conjectural). The 1846 Mexican War episode is
told only as the end of the third expedition. No trans-Pacific legs."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march

STL = (-90.20, 38.63)
KANSAS = (-94.60, 39.10)
SOUTH_PASS = (-108.90, 42.35)
FREMONT_PEAK = (-109.62, 43.12)
FORT_HALL = (-112.43, 42.97)
GSL = (-112.40, 41.20)
WALLA = (-118.46, 46.04)
DALLES = (-121.18, 45.60)
VANCOUVER = (-122.66, 45.62)
PYRAMID = (-119.60, 40.00)
CARSON_RIV = (-119.78, 38.95)
TAHOE = (-120.00, 39.10)
CARSON_PASS = (-120.00, 38.69)
SUTTER = (-121.47, 38.572)
TEHACHAPI = (-118.60, 35.12)
VICTORVILLE = (-117.30, 34.54)
LASVEGAS = (-115.14, 36.17)
UTAHLAKE = (-111.80, 40.20)
BENT = (-103.43, 38.04)
FORT_BOISE = (-116.95, 43.80)
PLATTE = (-100.5, 41.0)
WALKER = (-118.70, 38.70)
HUMBOLDT = (-116.0, 40.8)
MONTEREY = (-121.89, 36.60)
KLAMATH = (-121.8, 42.4)
FLORENCE = (-105.12, 38.39)
MOSCA = (-105.43, 37.85)
TAOS = (-105.57, 36.41)
COCHETOPA = (-106.60, 38.15)
SANLUIS = (-105.9, 37.6)
PAROWAN = (-112.83, 37.84)
OWENS = (-118.29, 37.17)
SF = (-122.42, 37.77)
KERN = (-118.5, 35.6)
PUEBLO = (-104.61, 38.25)
GILA = (-111.0, 32.6)
LA = (-118.24, 34.05)

R1A = [KANSAS, (-97.5, 40.0), PLATTE, (-104.8, 41.2), (-107.0, 42.0), SOUTH_PASS]
R1B = [SOUTH_PASS, FREMONT_PEAK]
R1C = [FREMONT_PEAK, SOUTH_PASS, PLATTE, KANSAS, STL]
R2A = [KANSAS, (-98.0, 39.2), BENT]
R2B = [BENT, (-105.5, 40.0), (-106.0, 40.5), SOUTH_PASS, FORT_HALL, GSL]
R2C = [GSL, FORT_HALL, FORT_BOISE, WALLA, DALLES]
R2D = [DALLES, VANCOUVER, DALLES, (-120.8, 44.0), (-120.5, 42.0), PYRAMID, CARSON_RIV]
R2E = [CARSON_RIV, TAHOE, CARSON_PASS, SUTTER]
R2F = [SUTTER, (-119.5, 36.5), TEHACHAPI, VICTORVILLE, LASVEGAS, (-112.5, 38.5), UTAHLAKE, (-107.0, 40.0), PUEBLO, BENT, KANSAS, STL]
R3A = [STL, BENT, (-106.5, 39.5), GSL, (-114.0, 40.5), HUMBOLDT, WALKER]
R3B = [WALKER, (-120.0, 38.6), SUTTER, MONTEREY]
R3C = [MONTEREY, (-121.4, 37.4), SUTTER, (-122.0, 40.5), KLAMATH]
R4A = [STL, KANSAS, (-97.0, 38.6), PUEBLO, FLORENCE]
R4B = [FLORENCE, MOSCA, (-106.2, 37.9), (-106.7, 37.6), (-106.0, 37.0), TAOS]
R4C = [TAOS, (-107.5, 35.5), (-110.0, 35.2), GILA, (-114.6, 32.7), LA, SUTTER]
R5A = [STL, KANSAS, BENT, SANLUIS, COCHETOPA]
R5B = [COCHETOPA, (-109.0, 38.5), (-111.5, 38.5), PAROWAN]
R5C = [PAROWAN, (-116.0, 38.0), OWENS, KERN, (-120.0, 36.8), SF]


def build() -> dict:
    st = Story()
    P = ("John C. Frémont", "Q169011")
    carson = ent("Kit Carson", "Q379673", role="guide")
    benton = ent("Thomas Hart Benton", "Q1317969", role="patron and father-in-law")

    st.step("first", "Up the Platte to South Pass", "June 1842",
            """In the summer of 1842 Frémont, a young army topographer, led about two dozen men up from the Kansas River. Senator Benton and other western boosters wanted the Oregon Trail surveyed. By chance he gained Kit Carson as guide. The party followed the Platte toward South Pass, the broad gap in the Rockies that wagon emigrants would use. They reached it by late summer.""",
            date=when(1842, 6, end=(1842, 8)),
            entities=[ent(*P, role="expedition leader"), carson, benton])
    st.state("r1", active=True, line=chain(R1A))
    st.state("kansas", active=True)
    st.state("southpass", active=True)
    st.hide("party")
    st.put("party", start=list(KANSAS), at=list(SOUTH_PASS), move="explore", via=R1A[1:-1])
    conj(st)

    st.step("windriver", "Wind River peak and the wrecked raft", "August 1842",
            """From the Green River side the party turned into the Wind River Range, where Frémont climbed a peak of about 13,745 feet, later named for him, and planted a flag, claiming the Rocky Mountains for the United States. On the way home the men rafted the swollen Platte and lost much of their gear. Frémont reached Washington in October after five months. He and his wife Jessie wrote a report that newspapers reprinted across the country.""",
            date=when(1842, 8, end=(1842, 10)),
            entities=[ent(*P, show=False, role="leader")])
    st.state("r1", line=chain(R1A, R1B, R1C))
    st.state("fpeak", active=True)
    st.state("stl", active=True)
    st.put("party", at=list(STL), move="explore", via=R1C[:-1])
    conj(st)

    st.step("second-out", "To the Columbia", "May 1843",
            """The second expedition, of nearly forty men, left the Missouri frontier in May 1843 with a borrowed howitzer. Carson joined on the Arkansas. Frémont failed to find a new Colorado route to South Pass, so he took the Oregon Trail, passing the great emigrant column of that year, explored the north end of Great Salt Lake, and went by Fort Hall and Fort Boise to the Whitman mission and the Columbia, reaching The Dalles on November 5.""",
            date=when(1843, 5, end=(1843, 11)),
            entities=[ent(*P, role="leader"), carson, benton])
    st.state("r2", active=True, line=chain(R2A, R2B, R2C))
    st.state("fthall", active=True)
    st.state("dalles", active=True)
    st.hide("party")
    st.put("party", start=list(KANSAS), at=list(DALLES), move="explore", via=R2A[1:] + R2B[1:] + R2C[1:-1])
    conj(st)

    st.step("basin", "Down the Cascades to Pyramid Lake", "November 1843 to January 1844",
            """At The Dalles Frémont went to Hudson's Bay Company's Fort Vancouver for supplies. He then chose not to go home but to explore the Great Basin. The party turned south along the east side of the Cascades to Pyramid Lake, which he named, and on to the Carson River by January 18, 1844. Frémont's later reports showed the basin had no outlet to the sea, ending the legend of a Buenaventura River.""",
            date=when(1843, 11, end=(1844, 1)),
            entities=[ent(*P, role="leader")])
    st.state("r2", line=chain(R2A, R2B, R2C, R2D))
    st.state("vancouver", active=True)
    st.state("pyramid", active=True)
    st.put("party", at=list(CARSON_RIV), move="explore", via=R2D[1:-1])
    conj(st)

    st.step("sierra", "Over the Sierra to Sutter's Fort", "January to March 1844",
            """Turning west into snow, the party crossed the Sierra Nevada and Frémont became one of the first Americans to see Lake Tahoe. Carson led the way through a high pass that Frémont named Carson Pass. They came down the American River to Sutter's Fort in early March, where the party was refitted. Frémont heard from settlers that Mexican authority in California was weak.""",
            date=when(1844, 1, end=(1844, 3)),
            entities=[ent(*P, role="leader"), carson, ent("Sutter's Fort", "Q2792626", role="refuge")])
    st.state("r2", line=chain(R2A, R2B, R2C, R2D, R2E))
    st.state("sutter", active=True)
    st.state("tahoe", active=True)
    st.put("party", at=list(SUTTER), move="explore", via=R2E[:-1])
    conj(st)

    st.step("home", "South by the Spanish Trail and home", "March to August 1844",
            """From Sutter's Fort the men went south along the San Joaquin Valley, crossed Tehachapi Pass, met the Spanish Trail near present Victorville, and went northeast past Las Vegas and across Utah. After Utah Lake they passed Bent's Fort and reached St. Louis in August, over a year after leaving. The second report, printed in ten thousand copies by order of Congress, argued that the Oregon Trail was easy and the land fertile.""",
            date=when(1844, 3, end=(1844, 8)),
            entities=[ent(*P, role="leader"), benton])
    st.state("r2", line=chain(R2A, R2B, R2C, R2D, R2E, R2F))
    st.state("lasvegas", active=True)
    st.put("party", at=list(STL), move="explore", via=R2F[1:-1])
    conj(st)

    st.step("third", "The third expedition: across Nevada", "June to December 1845",
            """With war with Mexico in prospect, Benton arranged a third, armed expedition of about sixty men, with Carson and the scouts Joseph Walker and Alexis Godey. It left St. Louis on June 1, 1845, went by Bent's Fort and Great Salt Lake, and split on the Humboldt, then called the Ogden. Frémont struck across Nevada to rendezvous at Walker Lake. He reached Sutter's Fort on December 9.""",
            date=when(1845, 6, end=(1845, 12)),
            entities=[ent(*P, role="leader"), carson, ent("James K. Polk", "Q11891", role="president")])
    st.state("r3", active=True, line=chain(R3A, R3B[:3]))
    st.state("walker", active=True)
    st.hide("party")
    st.put("party", start=list(STL), at=list(SUTTER), move="explore", via=R3A[1:] + [R3B[1]])
    conj(st)

    st.step("california", "California and the road north", "December 1845 to May 1846",
            """Frémont visited Monterey, then the Mexican commandant ordered his armed party out. After a standoff on a ridge now called Fremont Peak, he marched north toward Oregon. On the way his men carried out the Sacramento River massacre, killing many Native Americans; estimates range from over a hundred to several hundred. At Klamath Lake in May he was overtaken by Lieutenant Gillespie, which drew him back into the war.""",
            date=when(1845, 12, end=(1846, 5)),
            entities=[ent(*P, role="leader"), ent("Mexican-American War", "Q6683", role="war that began")])
    st.state("r3", line=chain(R3A, R3B, R3C))
    st.state("monterey", active=True)
    st.state("klamath", active=True)
    st.put("party", at=list(KLAMATH), move="explore", via=R3C[:-1])
    conj(st)

    st.step("fourth-out", "The fourth expedition begins", "October 1848",
            """After his court martial and resignation, Frémont sought to restore his name and to prove a railroad along the 38th parallel could run in winter. Benton had failed to win federal funds, so private backers paid. In October 1848 he left Missouri with about thirty-five men. Carson could not be had as guide. At Bent's Fort trappers warned him off, a foot of snow already lay, but he hired Richens Wootton and later Bill Williams.""",
            date=when(1848, 10, end=(1848, 11)),
            entities=[ent(*P, role="leader"), benton])
    st.state("r4", active=True, line=chain(R4A))
    st.state("pueblo", active=True)
    st.hide("party")
    st.put("party", start=list(STL), at=list(FLORENCE), move="explore", via=R4A[1:-1])
    conj(st)

    st.step("fourth-snow", "Disaster in the San Juan Mountains", "November 1848 to February 1849",
            """On November 25 Frémont turned south from the Arkansas, crossed the Sangre de Cristo by Mosca Pass, and entered the high San Juan country in heavy snow. Mules died, by December 20 only 59 animals lived, and on December 22 he admitted the party must retreat to Taos. Ten men had died by the time the last reached Taos on February 12, 1849. Benjamin Kern and Bill Williams were later killed by Utes while going back for gear.""",
            date=when(1848, 11, end=(1849, 2)),
            entities=[ent(*P, role="leader")])
    st.state("r4", line=chain(R4A, R4B))
    st.state("taos", active=True)
    st.put("party", at=list(TAOS), move="explore", via=R4B[1:-1])
    conj(st)

    st.step("fourth-ca", "On to California by the southern road", "Spring 1849",
            """After recovering at Taos, Frémont and a few survivors left for California by an established southern trade route instead of the mountains. The sources name no waypoints, so the line here is only a plausible reconstruction through the Southwest, ending at Sutter's Fort. The failure did not end Frémont's interest in a central railroad, and the Kern brothers' pictures became early images of the Southwest.""",
            date=when(1849, 3, end=(1849, 6)),
            entities=[ent(*P, role="leader")])
    st.state("r4", line=chain(R4A, R4B, R4C))
    st.put("party", at=list(SUTTER), move="explore", via=R4C[1:-1])
    conj(st)

    st.step("fifth", "The fifth expedition: winter on the 38th parallel", "Autumn 1853 to February 1854",
            """In the fall of 1853 Frémont set out again to test the 38th parallel rail route, deliberately crossing the Rockies and Sierra in winter. His daguerreotypist was Solomon Carvalho. After Bent's Fort and the San Luis Valley the party crossed the Continental Divide at Cochetopa Pass and followed the old Spanish Trail west. Snow slowed them, equipment was dropped and one man died before they reached the Mormon town of Parowan on February 8, 1854.""",
            date=when(1853, 9, end=(1854, 2)),
            entities=[ent(*P, role="leader")])
    st.state("r5", active=True, line=chain(R5A, R5B))
    st.state("parowan", active=True)
    st.state("cochetopa", active=True)
    st.hide("party")
    st.put("party", start=list(STL), at=list(PAROWAN), move="explore", via=R5A[1:] + R5B[1:-1])
    conj(st)

    st.step("sf", "Across the Sierra to San Francisco", "February to April 1854",
            """After two weeks of rest at Parowan the party crossed the Great Basin to Owens Valley near Big Pine, went south, crossed the Sierra into the Kern River drainage and came down into the San Joaquin Valley. Frémont reached San Francisco on April 16, 1854, convinced that winter passage along the 38th parallel was feasible. Later critics doubted that, and other surveys favoured different lines.""",
            date=when(1854, 2, end=(1854, 4)),
            entities=[ent(*P, role="leader")])
    st.state("r5", line=chain(R5A, R5B, R5C))
    st.state("sf", active=True)
    st.put("party", at=list(SF), move="explore", via=R5C[1:-1])
    conj(st)

    features = [
        city("kansas", KANSAS, "Kansas River mouth", name="Kansas City", kind="town"),
        city("stl", STL, "St. Louis", name="St. Louis", kind="city"),
        city("southpass", SOUTH_PASS, "South Pass", kind="site"),
        city("fpeak", FREMONT_PEAK, "Frémont Peak, Wind River Range", kind="site"),
        city("fthall", FORT_HALL, "Fort Hall", kind="site"),
        city("dalles", DALLES, "The Dalles", kind="site"),
        city("vancouver", VANCOUVER, "Fort Vancouver", kind="site"),
        city("pyramid", PYRAMID, "Pyramid Lake", kind="site"),
        city("tahoe", TAHOE, "Lake Tahoe", kind="site"),
        city("sutter", SUTTER, "Sutter's Fort", name="Sutter's Fort", qid="Q2792626", kind="site"),
        city("lasvegas", LASVEGAS, "Las Vegas Spanish Trail", kind="site"),
        city("walker", WALKER, "Walker Lake", kind="site"),
        city("monterey", MONTEREY, "Monterey", name="Monterey", kind="town"),
        city("klamath", KLAMATH, "Klamath Lake", kind="site"),
        city("pueblo", PUEBLO, "Pueblo", name="Pueblo", kind="town"),
        city("taos", TAOS, "Taos", name="Taos", kind="town"),
        city("cochetopa", COCHETOPA, "Cochetopa Pass", kind="site"),
        city("parowan", PAROWAN, "Parowan", name="Parowan", kind="town"),
        city("sf", SF, "San Francisco", name="San Francisco", kind="city"),
        march("r1", "First expedition, 1842", chain(R1A, R1B, R1C), route_kind="campaign"),
        march("r2", "Second expedition, 1843-44", chain(R2A, R2B, R2C, R2D, R2E, R2F), route_kind="campaign"),
        march("r3", "Third expedition, 1845-46", chain(R3A, R3B, R3C), route_kind="campaign"),
        march("r4", "Fourth expedition, 1848-49", chain(R4A, R4B, R4C), route_kind="campaign"),
        march("r5", "Fifth expedition, 1853-54", chain(R5A, R5B, R5C), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="john-c-fremont", kind="exploration",
        entity={"name": "John C. Frémont", "wikidata": "Q169011"},
        title="John C. Frémont's western expeditions, 1842-1854", date_label="1842–1854", year=1842,
        period={"start": {"year": 1842, "month": 6}, "end": {"year": 1854, "month": 4}},
        camera={"center": [-110.0, 39.5], "zoom": 3.9},
        intro="""Between 1842 and 1854 John Charles Frémont led five expeditions into the American West and became known as the Pathfinder. Backed by his father-in-law, Senator Thomas Hart Benton, he surveyed the Oregon Trail, crossed the Great Basin and the Sierra Nevada in winter and mapped passes between the Missouri and the Pacific. His published reports, written with his wife Jessie, drew settlers westward and fed the push toward California. His career also included the deaths of Native Americans at his men's hands and the near-fatal fourth expedition of 1848. This story follows the five journeys in order.""",
        outcome="""The reports and maps helped open the Oregon and California trails and established that the Great Basin drains inward; the winter crossings kept alive the case for a central railroad.""",
        uncertainty="""All routes between named places are reconstructed from the narrative and drawn as straight chains of waypoints, not surveyed tracks. Passes, lakes and campsites are placed from modern positions, not from the expedition journals. The 1849 leg from Taos to California is only a plausible southern line, since the sources name no waypoints. Casualty figures for the 1846 Sacramento River massacre vary widely between eyewitnesses. The Mexican-American War service of 1846-47 is left out.""",
        legend=[{"swatch": "#b45309", "label": "Expedition route (reconstructed)", "style": "line"}],
        sources=[{"title": "John C. Frémont — Wikipedia", "url": "https://en.wikipedia.org/wiki/John_C._Frémont", "kind": "web"}],
        sides=[{"id": "u", "name": "Frémont's party", "color": "#b45309"}],
        units=[{"id": "party", "side": "u", "kind": "expedition", "label": "Frémont's party"}],
        features=features,
    )
