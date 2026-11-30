"""Indian removal and the Trail of Tears, 1830-1850 — map story builder (schema 3, migration).
Sources: the Wikipedia articles "Indian removal" and "Trail of Tears", read through `brief` and `research`.
Anchors: towns and forts from OSM/Wikidata points (New Echota, Red Clay, Cleveland, Golconda, Mantle Rock, Fort Gibson,
Memphis, Little Rock, Baton Rouge); reconstructed: every route line between them, the homeland and Indian Territory areas,
the Seminole theatre in Florida. No trans-Pacific leg is involved."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

DANCING = (-88.757, 33.057)      # Dancing Rabbit Creek (Wikidata point)
MEMPHIS = (-90.052, 35.146)
LITTLE_ROCK = (-92.288, 34.744)
FT_GIBSON = (-95.250, 35.798)
FT_SMITH = (-94.427, 35.388)
CHOCTAW_LANDS = (-95.20, 34.20)  # conjectural centre of Choctaw lands in Indian Territory
ARK_POST = (-91.35, 34.02)       # Arkansas Post, approximate (no DB point)
FT_MITCHELL = (-85.022, 32.342)
BATON_ROUGE = (-91.187, 30.449)
NEW_ECHOTA = (-84.908, 34.533)
RED_CLAY = (-84.946, 34.992)
CLEVELAND = (-84.877, 35.160)
DAHLONEGA = (-83.985, 34.533)
CHATTANOOGA = (-85.309, 35.046)
NASHVILLE = (-86.78, 36.16)
HOPKINSVILLE = (-87.49, 36.87)
GOLCONDA = (-88.486, 37.367)
MANTLE = (-88.427, 37.356)
CAPE_G = (-89.518, 37.305)
SPRINGFIELD = (-93.29, 37.21)
FT_PEYTON = (-81.354, 29.827)    # hamlet near the fort; conjectural
EVERGLADES = (-80.90, 25.90)     # conjectural centre of the Seminole refuge
IND_TERR = (-96.5, 35.6)

CHOCTAW = [DANCING, (-89.5, 34.0), MEMPHIS, (-90.6, 34.5), (-91.1, 33.8), ARK_POST, LITTLE_ROCK, (-93.8, 34.6), CHOCTAW_LANDS]
CREEK = [FT_MITCHELL, (-87.8, 33.5), (-89.5, 34.5), MEMPHIS, LITTLE_ROCK, (-93.6, 35.4), FT_GIBSON]
CHEROKEE_A = [CLEVELAND, RED_CLAY, CHATTANOOGA, NASHVILLE, HOPKINSVILLE]   # camps around Cleveland; the march began at Red Clay
CHEROKEE_B = [HOPKINSVILLE, MANTLE]   # they waited at Mantle Rock (Kentucky side), then crossed to Golconda
CHEROKEE_C = [MANTLE, GOLCONDA, CAPE_G, (-91.0, 37.3), SPRINGFIELD, FT_GIBSON]
CHICKASAW = [(-88.9, 34.2), MEMPHIS, LITTLE_ROCK, (-94.0, 34.3), CHOCTAW_LANDS]
NORTH = [(-84.0, 40.3), (-87.0, 40.5), (-91.0, 40.0), (-94.8, 39.2)]
SEMINOLE = [FT_PEYTON, (-81.5, 28.3), EVERGLADES]

US = ("United States", "Q30")
CHER = ("Cherokee Nation", "Q5092177")
CREEKP = ("Muscogee", "Q51705")
IT = ("Indian Territory", "Q868245")
JACKSON = ("Andrew Jackson", "Q11817")
VAN = ("Martin Van Buren", "Q11820")


def build() -> dict:
    st = Story()
    homeland = hull(DAHLONEGA, DANCING, FT_MITCHELL, (-81.6, 28.5), (-83.0, 31.0), NEW_ECHOTA, RED_CLAY, CLEVELAND,
                    (-88.9, 34.2), km=45)
    territory = hull((-94.7, 34.0), (-97.2, 34.4), (-97.2, 36.8), (-94.7, 36.8), km=20)

    st.step("act", "The Removal Act", "May 1830",
            """In 1830 most of the Chickasaw, Choctaw, Creek, Seminole and Cherokee still lived east of the Mississippi in their southeastern homelands, as self-governing nations. Andrew Jackson, president since 1829, made removal his top legislative priority and asked Congress for a bill. After fierce disagreement the Senate passed it 28 to 19 and the House, narrowly, 102 to 97, and he signed it at the end of May. The law did not itself authorise forced removal; it let the president negotiate treaties exchanging land west of the Mississippi for land in the east. In practice officials often abused it, and the Creek signed their treaty under coercion.""",
            date=when(1830, 5), camera={"center": [-88.0, 34.0], "zoom": 4.4},
            entities=[ent(*US, role="enacted the policy", show=True), ent(*JACKSON, role="president"),
                      ent(*CHER, role="nation in Georgia"), ent(*CREEKP, role="nation in Alabama"),
                      ent(*IT, role="the destination")])
    st.state("homeland", active=True, area=homeland)
    st.state("indterr", active=True, area=territory)
    for f in ("newechota", "fortgibson"):
        st.state(f, active=True)
    st.put("choctaw", start=list(DANCING), at=list(DANCING), move="migrate")

    st.step("choctaw", "The Choctaw go first", "September 1830",
            """On 27 September 1830 the Choctaw signed the Treaty of Dancing Rabbit Creek and gave up their remaining lands in Mississippi, one of the largest cessions between the United States and Native Americans not won by war. They became the first nation removed. Parties moved west in three phases from November 1831 to 1833; the group from Memphis went by steamboat up the Arkansas River to Arkansas Post, where ice held it for weeks, and on by wagon to Little Rock. There a Choctaw chief called the trek a "trail of tears and death".""",
            date=when(1830, 9, end=(1833, 12)), camera={"center": [-91.0, 34.6], "zoom": 5.0},
            entities=[ent("Treaty of Dancing Rabbit Creek", "Q178346", role="signed 1830"), ent(*US, show=True),
                      ent("Little Rock", "Q33405", role="town on the route")])
    st.state("choctawroute", active=True, line=chain(CHOCTAW))
    st.state("dancing", active=True)
    st.state("littlerock", active=True)
    st.put("choctaw", at=list(CHOCTAW_LANDS), move="migrate", via=CHOCTAW[1:-1])
    conj(st)

    st.step("courts", "Courts and Georgia", "1831–1832",
            """Gold found near Dahlonega at the end of the 1820s drew prospectors onto Cherokee land, and in 1830 Georgia moved to extend its laws over it. Urged by the missionary organiser Jeremiah Evarts, the Cherokee Nation went to the Supreme Court. In Cherokee Nation v. Georgia (1831) the court declined to hear the case, saying the Cherokee were not a sovereign nation; in Worcester v. Georgia (1832) it held that Georgia could not impose its laws in Cherokee territory. Georgia defied the ruling. Jackson, fearing open war between federal troops and the Georgia militia on top of the nullification crisis in South Carolina, used the dispute to press the Cherokee to sign a removal treaty.""",
            date=when(1831, 1, end=(1832, 12)), camera={"center": [-84.6, 34.6], "zoom": 6.4},
            entities=[ent(*CHER, role="plaintiff", show=True), ent("Jeremiah Evarts", "Q6180829", role="missionary organiser"),
                      ent("Supreme Court of the United States", "Q11201", role="court")])
    st.hide("choctaw")
    st.state("dahlonega", active=True)
    st.state("newechota", active=True)

    st.step("memphis", "Winter at Memphis", "Winter 1831",
            """In 1831, during an exceptionally cold winter, the French historian Alexis de Tocqueville watched an exhausted group of Choctaw men, women and children come out of the forest near Memphis, on their way to the Mississippi to be loaded onto a steamboat. He wrote of "an air of ruin and destruction" and "a final and irrevocable adieu", and found the Choctaw "tranquil but sombre and taciturn". Asked why they were leaving, one man who spoke English answered that it was "to be free".""",
            date=when(1831, 12), camera={"center": [-90.5, 35.0], "zoom": 6.0},
            entities=[ent("Alexis de Tocqueville", "Q140694", role="eyewitness"), ent("Memphis", "Q16563", role="crossing point")])
    st.state("memphis", active=True)
    st.hide("choctaw")

    st.step("creek32", "Creek land is ceded", "March 1832",
            """In March 1832 the Creek national council signed the Treaty of Cusseta, ceding the Creek claims east of the Mississippi, by then a small strip of east central Alabama. The land was divided into individual allotments, which Creeks could sell to fund the move west or keep while living under Alabama law. Over the next years speculators and merchants cheated many families out of their allotments and goods, and the military had to intervene. The Chickasaw, who were to be paid in money rather than exchange land, would later buy western land from the Choctaw. Both nations were still in their eastern lands.""",
            date=when(1832, 3), camera={"center": [-86.5, 33.0], "zoom": 5.4},
            entities=[ent("Treaty of Cusseta", "Q1545704", role="signed 1832"), ent(*CREEKP, role="ceded its last Alabama lands", show=True)])

    st.step("echota", "Treaty of New Echota", "December 1835",
            """On 29 December 1835 a small faction of about twenty Cherokee, not the elected leadership, signed the Treaty of New Echota, trading the nation's eastern lands for land in the west. Most Cherokee later blamed the faction for what followed. Congress passed the treaty by a single vote. The same winter the Seminole in Florida refused to leave, and the Second Seminole War began, which would last until 1842 and cost more than 1,500 US lives.""",
            date=when(1835, 12), camera={"center": [-84.0, 31.0], "zoom": 4.4},
            entities=[ent("Treaty of New Echota", "Q1049395", role="signed 1835"), ent(*CHER, show=True),
                      ent("Second Seminole War", "Q2976715", role="began Dec 1835")])
    st.state("seminolearea", active=True, area=hull(FT_PEYTON, (-81.9, 27.2), EVERGLADES, (-80.4, 27.5), km=40))
    st.put("seminole", start=list(EVERGLADES), at=list(EVERGLADES), move="march")

    st.step("creek36", "The Creek detachments", "September 1836",
            """After the Creek War of 1836 the government stopped trying to persuade the Creek to leave voluntarily. Some 16,000 Creek were placed in camps and organised into five detachments bound for Fort Gibson. Leaders won wagons and medicine, families burned lightwood over their ancestors' graves, and the sacred plates travelled at the head of each column. The detachments set out in September 1836, over bad roads, in worse weather and with little drinkable water. On arrival each detachment recorded its dead, 78 in the first group of 2,318.""",
            date=when(1836, 9, end=(1837, 3)), camera={"center": [-89.5, 34.0], "zoom": 4.9},
            entities=[ent(*CREEKP, show=True), ent(*US, role="organised the march", show=True)])
    st.hide("seminole")
    st.state("creekroute", active=True, line=chain(CREEK))
    st.state("fortmitchell", active=True)
    st.put("creek", start=list(FT_MITCHELL), at=list(FT_GIBSON), move="migrate", via=CREEK[1:-1])
    conj(st)

    st.step("osceola", "Osceola and the Chickasaw", "1837",
            """In 1837 General Thomas Jesup had the Seminole leader Osceola seized when he came under a flag of truce to negotiate near Fort Peyton; he died in prison the following January. The Seminole war went on from the Everglades, and some Seminole moved west. That year more than 300 Creek being taken west drowned in the Mississippi near Baton Rouge. The Chickasaw, who had agreed to pay the Choctaw $530,000 for their western land, mostly moved in 1837 and 1838, gathering at Memphis on 4 July 1837; the $3 million owed to them went unpaid for nearly thirty years.""",
            date=when(1837, 1, end=(1838, 12)), camera={"center": [-87.0, 31.5], "zoom": 4.6},
            entities=[ent("Osceola", "Q335165", role="Seminole leader"), ent("Second Seminole War", "Q2976715", role="ongoing")])
    st.hide("creek")
    st.put("seminole", start=list(EVERGLADES), at=list(EVERGLADES), move="march")
    st.state("baton", active=True, state="disrupted")
    st.state("chickasawroute", active=True, line=chain(CHICKASAW))
    st.put("chickasaw", start=list(CHICKASAW[0]), at=list(CHOCTAW_LANDS), move="migrate", via=CHICKASAW[1:-1])
    st.put("seminole", at=list(FT_PEYTON), move="march")
    conj(st)

    st.step("roundup", "The Cherokee roundup", "May 1838",
            """Forced removal of the Cherokee began in May 1838. About 2,000 had already gone voluntarily. On a final order from President Van Buren, General Winfield Scott led an armed force of some 7,000 militia, regulars and volunteers, and on 17 May he issued Order No. 25, requiring "every possible kindness, compatible with the necessity of removal". About 13,000 Cherokee were moved into camps in eastern Tennessee, around Cleveland. Their land was opened to settlers at once. Communicable diseases spread quickly through the crowded camps and killed many.""",
            date=when(1838, 5), camera={"center": [-84.8, 34.9], "zoom": 7.0},
            entities=[ent(*VAN, role="president"), ent(*CHER, show=True), ent(*US, show=True)])
    st.hide("seminole")
    st.hide("creek")
    st.hide("chickasaw")
    st.state("redclay", active=True)
    st.state("cleveland", active=True)
    st.put("cherokee", start=list(RED_CLAY), at=list(CLEVELAND), move="march")

    st.step("north", "Removal in the north", "Late 1838",
            """North of the Ohio the tribes were smaller and the process was piecemeal. The Potawatomi were forced out of Wisconsin and Michigan in late 1838 and resettled in Kansas Territory. In the Second Treaty of Buffalo Creek (1838) the Seneca gave up all but one small reservation of their New York land for 200,000 acres in Indian Territory; government officials sold the land, and the Seneca later said they had been defrauded. The Lenape, Kickapoo and Shawnee had been removed from Indiana, Michigan and Ohio, and after the Black Hawk War of 1832 the Sauk and Fox were relocated to present-day Iowa.""",
            date=when(1838, 9), camera={"center": [-89.0, 40.0], "zoom": 4.4},
            entities=[ent("Shawnee", "Q253436", role="removed from Ohio")])
    st.state("northroute", active=True, line=chain(NORTH))
    st.put("northgroups", start=list(NORTH[0]), at=list(NORTH[-1]), move="migrate", via=NORTH[1:-1])
    conj(st)

    st.step("march", "The march in winter", "November–December 1838",
            """In November the Cherokee were split into groups of about 1,000 and set out from Red Clay, the last eastern capital, on a march of about a thousand miles, with scant clothing and most on foot without shoes or moccasins. Because of disease they were not allowed into towns or villages, which forced long detours across Tennessee and Kentucky. Around 3 December they reached the Ohio opposite Golconda, Illinois, where Berry's Ferry charged them a dollar a head instead of its usual twelve cents and made them wait until everyone else had crossed; they sheltered under Mantle Rock, a bluff on the Kentucky side. Many died huddled there, and several Cherokee were murdered by locals.""",
            date=when(1838, 11, end=(1838, 12)), camera={"center": [-87.0, 36.4], "zoom": 5.8},
            entities=[ent(*CHER, show=True)])
    st.hide("northgroups")
    st.state("cherokeeroute", active=True, line=chain(CHEROKEE_A, CHEROKEE_B))
    st.state("golconda", active=True)
    st.state("mantle", active=True)
    st.put("cherokee", at=list(MANTLE), move="march", via=CHEROKEE_A[1:] + CHEROKEE_B[1:-1])
    conj(st)

    st.step("illinois", "Ice on the Mississippi", "December 1838–March 1839",
            """The crossing of southern Illinois was where most Cherokee deaths occurred. On 26 December Martin Davis, commissary agent of Moses Daniel's detachment, wrote that the streams were frozen eight to twelve inches thick and that ice floating down the Mississippi made crossing impossible; the detachment had covered only 65 miles in a month. Crossing the sixty miles of land between the Ohio and the Mississippi took almost three months. An estimated 4,000 Cherokee died on the whole removal, most from disease, malnutrition and exposure in an unusually cold winter.""",
            date=when(1838, 12, end=(1839, 3)), camera={"center": [-91.0, 36.8], "zoom": 5.4},
            entities=[ent(*IT, role="destination", show=True)])
    pass
    st.state("cherokeeroute", line=chain(CHEROKEE_A, CHEROKEE_B, CHEROKEE_C))
    st.state("capeg", active=True)
    st.put("cherokee", at=list(FT_GIBSON), move="march", via=CHEROKEE_C[1:-1])
    conj(st)

    st.step("end", "The last Seminole war years", "1842",
            """The Second Seminole War ended in August 1842 at a cost of over 1,500 American lives and some $20 million. Many Seminole were forcibly exiled west to Creek lands; others retreated into the Everglades, where the government gave up trying to subdue them and left fewer than 500 in peace. The Five Civilized Tribes had been resettled in Indian Territory, the Cherokee in its northeast corner and a 70-mile strip of Kansas, the Chickasaw on land bought from the Choctaw. Roughly 60,000 people, thousands of enslaved Black people among them, had been moved.""",
            date=when(1842, 8), camera={"center": [-86.0, 30.5], "zoom": 4.4},
            entities=[ent("Second Seminole War", "Q2976715", role="ended 1842"), ent(*IT, show=True)])
    st.put("seminole", at=list(EVERGLADES), move="march")

    st.step("legacy", "A long reckoning", "1898 and after",
            """The northern removals were still being litigated half a century on. The Seneca said they had been defrauded in the 1838 sale and sued in the Court of Claims; only in 1898 did the United States award about two million dollars to "the New York Indians". Historians have described the removals as paternalism, ethnic cleansing or genocide. Roxanne Dunbar-Ortiz and David Stannard call them genocide and Jeffrey Ostler finds "genocidal dimensions"; Sean Wilentz calls that view a caricature, and Daniel Blake Smith and Justin D. Murphy reject the term. In Cherokee the removal is called nu na da ul tsun yi, "the place where they cried".""",
            date=when(1898, 1), camera={"center": [-92.0, 36.0], "zoom": 3.8},
            entities=[ent(*IT, show=True), ent("Oklahoma", "Q1649", role="state since 1907")])

    features = [
        region("homeland", "extent", "Southeastern homelands, about 1830", homeland, side="nations", conjectural=True),
        region("indterr", "extent", "Indian Territory (Oklahoma)", territory, side="us", conjectural=True),
        region("seminolearea", "front", "Seminole war theatre", hull(FT_PEYTON, EVERGLADES, km=40), side="nations", conjectural=True),
        city("dancing", DANCING, "Dancing Rabbit Creek", name="Treaty of Dancing Rabbit Creek", qid="Q178346", kind="site"),
        city("memphis", MEMPHIS, "Memphis", name="Memphis", qid="Q16563"),
        city("littlerock", LITTLE_ROCK, "Little Rock", name="Little Rock", qid="Q33405"),
        city("fortgibson", FT_GIBSON, "Fort Gibson"),
        city("fortmitchell", FT_MITCHELL, "Fort Mitchell"),
        city("baton", BATON_ROUGE, "Baton Rouge", kind="port"),
        city("newechota", NEW_ECHOTA, "New Echota"),
        city("dahlonega", DAHLONEGA, "Dahlonega"),
        city("redclay", RED_CLAY, "Red Clay"),
        city("cleveland", CLEVELAND, "Cleveland, Tennessee"),
        city("golconda", GOLCONDA, "Golconda, Illinois"),
        site("mantle", MANTLE, "Mantle Rock", "Mantle Rock", None),
        city("capeg", CAPE_G, "Cape Girardeau"),
        march("choctawroute", "Choctaw route (reconstructed)", chain(CHOCTAW), route_kind="migration", side="nations", conjectural=True),
        march("creekroute", "Creek route (reconstructed)", chain(CREEK), route_kind="migration", side="nations", conjectural=True),
        march("chickasawroute", "Chickasaw route (reconstructed)", chain(CHICKASAW), route_kind="migration", side="nations", conjectural=True),
        march("cherokeeroute", "Cherokee route (reconstructed)", chain(CHEROKEE_A, CHEROKEE_B, CHEROKEE_C), route_kind="migration", side="nations", conjectural=True),
        march("northroute", "Northern removals (generalised)", chain(NORTH), route_kind="migration", side="nations", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="trail-of-tears", kind="migration",
        entity={"name": "Indian removal", "wikidata": "Q2519192"},
        title="Indian removal and the Trail of Tears, 1830–1850", date_label="1830–1850", year=1830,
        period={"start": {"year": 1830, "month": 5}, "end": {"year": 1898, "month": 12}},
        camera={"center": [-89.0, 35.5], "zoom": 4.2},
        intro="""Between 1830 and 1850 the United States government forcibly removed about 60,000 members of the Cherokee, Muscogee (Creek), Seminole, Chickasaw and Choctaw nations, including thousands of enslaved Black people, from the southeastern states to Indian Territory, roughly today's Oklahoma. The Indian Removal Act of 1830 let the president negotiate exchanges of eastern land for western land; officials often abused it, while settlers and Georgia pressed for the land. The removals were carried out under Jackson and his successor Martin Van Buren. Thousands died of exposure, disease and starvation, an estimated 4,000 of them Cherokee in 1838–39. This story follows each nation and the northern tribes in date order.""",
        outcome="""About 60,000 people were removed to Indian Territory, thousands died on the way, and the southeastern homelands were opened to settlers.""",
        uncertainty="""Routes are reconstructed; only Memphis (Choctaw, Chickasaw), Arkansas Post and Little Rock (Choctaw), Baton Rouge (Creek) and Golconda and Mantle Rock (Cherokee) are documented. The Cherokee crossing at Cape Girardeau and beyond, the northern direction, the Seminole theatre and the homeland and Indian Territory areas are conjectural. Accounts date the act's signing to 28 or 30 May 1830 and the Dahlonega gold find to 1828 or 1829. One account has the act enforced mainly under Van Buren (1837–1841), another 46,000 people removed from the southeastern states by 1837. The Treaty of Cusseta is described both as Creek acceptance of relocation and as leaving Creeks free to keep Alabama allotments. One account says Jackson chose not to enforce Cherokee claims after Worcester v. Georgia; another that the court asked nothing of federal marshals, leaving nothing to enforce. One account has the Lenape, Kickapoo and Shawnee removed from Indiana, Michigan and Ohio in the 1820s; another has about 200 Ohio Shawnee in Kansas by 1826, the Lewistown band leaving in July 1831 and the remaining 400 after Black Hoof's death. Death tolls are estimates: about 4,000 Cherokee; 2,500–6,000 Choctaw; for the Creek, 78, 37, 12, 36 and 25 deaths recorded by the five 1836 detachments, against another count of 3,500 dead among over 15,000. Historians and the nations debate whether "Trail of Tears" names all removals or the Cherokee one alone; some historians call them ethnic cleansing, others genocide.""",
        legend=[{"swatch": "#b45309", "label": "Removal route (reconstructed)", "style": "line"},
                {"swatch": "#65a30d", "label": "Homelands / Indian Territory", "style": "fill"}],
        sources=[{"title": "Indian removal — Wikipedia", "url": "https://en.wikipedia.org/wiki/Indian_removal", "kind": "web"},
                 {"title": "Trail of Tears — Wikipedia", "url": "https://en.wikipedia.org/wiki/Trail_of_Tears", "kind": "web"}],
        sides=[{"id": "us", "name": "United States", "color": "#1d4ed8", "polity": {"name": US[0], "wikidata": US[1]}},
               {"id": "nations", "name": "Removed nations", "color": "#b45309"}],
        units=[{"id": "choctaw", "side": "nations", "kind": "group", "label": "Choctaw"},
               {"id": "creek", "side": "nations", "kind": "group", "label": "Creek detachments"},
               {"id": "chickasaw", "side": "nations", "kind": "group", "label": "Chickasaw"},
               {"id": "cherokee", "side": "nations", "kind": "group", "label": "Cherokee"},
               {"id": "seminole", "side": "nations", "kind": "group", "label": "Seminole"},
               {"id": "northgroups", "side": "nations", "kind": "group", "label": "Northern tribes"}],
        features=features,
    )
