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
FT_MITCHELL = (-85.022, 32.342)
CUSSETA = (-84.773, 32.305)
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

CHOCTAW = [DANCING, (-89.5, 34.0), MEMPHIS, (-91.5, 35.0), LITTLE_ROCK, (-93.8, 34.6), CHOCTAW_LANDS]
CREEK = [FT_MITCHELL, (-87.8, 33.5), (-89.5, 34.5), MEMPHIS, LITTLE_ROCK, (-93.6, 35.4), FT_GIBSON]
CHEROKEE_A = [RED_CLAY, CLEVELAND, CHATTANOOGA, NASHVILLE, HOPKINSVILLE]
CHEROKEE_B = [HOPKINSVILLE, GOLCONDA, MANTLE]
CHEROKEE_C = [MANTLE, CAPE_G, (-91.0, 37.3), SPRINGFIELD, FT_GIBSON]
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
    homeland = hull(DAHLONEGA, DANCING, FT_MITCHELL, (-81.6, 28.5), (-83.0, 31.0), NEW_ECHOTA, km=45)
    territory = hull((-94.7, 34.0), (-97.2, 34.4), (-97.2, 36.8), (-94.7, 36.8), km=20)

    st.step("act", "The Removal Act", "May 1830",
            """In 1830 most of the Chickasaw, Choctaw, Creek, Seminole and Cherokee still lived in their southeastern homelands, in self-governing nations. Andrew Jackson, president since 1829, asked Congress for a removal bill. The Senate passed it 28 to 19 and the House 102 to 97, and he signed it at the end of May. The law did not itself order anyone out; it let the president offer land west of the Mississippi in exchange for land in the east. In practice officials used pressure, fraud and delay to make the offers hard to refuse.""",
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
            """On 27 September 1830 the Choctaw signed the Treaty of Dancing Rabbit Creek and gave up their remaining lands in Mississippi, one of the largest cessions between the United States and Native Americans not won by war. They became the first nation removed. Parties moved west in stages from 1831, crossing Arkansas on foot and by steamboat. When the people reached Little Rock a chief described the journey as a trail of tears and death, the phrase later attached to all the removals.""",
            date=when(1830, 9, end=(1833, 12)), camera={"center": [-91.0, 34.6], "zoom": 5.0},
            entities=[ent("Treaty of Dancing Rabbit Creek", "Q178346", role="signed 1830"), ent(*US, show=True),
                      ent("Little Rock", "Q33405", role="town on the route")])
    st.state("choctawroute", active=True, line=chain(CHOCTAW))
    st.state("dancing", active=True)
    st.state("littlerock", active=True)
    st.put("choctaw", at=list(CHOCTAW_LANDS), move="migrate", via=CHOCTAW[1:-1])
    conj(st)

    st.step("courts", "Courts and Georgia", "1831–1832",
            """Gold found near Dahlonega in 1829 drew prospectors onto Cherokee land, and Georgia extended its laws over it. The Cherokee Nation went to the Supreme Court. In Cherokee Nation v. Georgia (1831) the court declined to hear the case, saying the Cherokee were not a sovereign nation; in Worcester v. Georgia (1832) it held that Georgia had no authority in Cherokee territory. Georgia ignored the ruling, and Jackson, busy with the nullification crisis, did not enforce it, using the dispute to press the Cherokee to sign a treaty.""",
            date=when(1831, 1, end=(1832, 12)), camera={"center": [-84.6, 34.6], "zoom": 6.4},
            entities=[ent(*CHER, role="plaintiff", show=True), ent("Jeremiah Evarts", "Q6180829", role="missionary organiser"),
                      ent("Supreme Court of the United States", "Q11201", role="court")])
    st.hide("choctaw")
    st.state("dahlonega", active=True)
    st.state("newechota", active=True)

    st.step("memphis", "Winter at Memphis", "Winter 1831",
            """In the exceptionally cold winter of 1831 the French observer Alexis de Tocqueville saw an exhausted party of Choctaw men, women and children come out of the forest near Memphis to be put on a steamboat across the Mississippi. He wrote of ruin and a final farewell, and noted that the Choctaw were calm but sombre. His account is one of the few outside eyewitness descriptions of the early removals. The Choctaw route shown is a reconstruction between the named places.""",
            date=when(1831, 12), camera={"center": [-90.5, 35.0], "zoom": 6.0},
            entities=[ent("Alexis de Tocqueville", "Q140694", role="eyewitness"), ent("Memphis", "Q16563", role="crossing point")])
    st.state("memphis", active=True)
    st.hide("choctaw")

    st.step("creek32", "Creek land is ceded", "March 1832",
            """The Creek national council signed the Treaty of Cusseta in March 1832, giving up their remaining land east of the Mississippi, then a small strip of eastern Alabama, and accepting removal. Over the next years speculators and merchants swindled many families out of land and goods, and the army sometimes had to step in. The Chickasaw, who were to be paid in money rather than swap land, would later buy western land from the Choctaw. Both nations were still at home, waiting for the move.""",
            date=when(1832, 3), camera={"center": [-86.5, 33.0], "zoom": 5.4},
            entities=[ent("Treaty of Cusseta", "Q1545704", role="signed 1832"), ent(*CREEKP, role="ceded Alabama", show=True)])
    st.state("cusseta", active=True)

    st.step("echota", "Treaty of New Echota", "December 1835",
            """On 29 December 1835 a small faction of about twenty Cherokee, not the elected leadership, signed the Treaty of New Echota, trading the nation's eastern lands for land in the west. Most Cherokee later blamed the faction for what followed. Congress passed the treaty by a single vote. The same winter the Seminole in Florida refused to leave, and the Second Seminole War began, which would last until 1842 and kill more than 1,500 American soldiers.""",
            date=when(1835, 12), camera={"center": [-84.0, 31.0], "zoom": 4.4},
            entities=[ent("Treaty of New Echota", "Q1049395", role="signed 1835"), ent(*CHER, show=True),
                      ent("Second Seminole War", "Q2976715", role="began Dec 1835")])
    st.state("seminolearea", active=True, area=hull(FT_PEYTON, (-81.9, 27.2), EVERGLADES, (-80.4, 27.5), km=40))
    st.put("seminole", start=list(EVERGLADES), at=list(EVERGLADES), move="march")

    st.step("creek36", "The Creek detachments", "September 1836",
            """After the Creek War of 1836 the government stopped asking for voluntary departure. Some 16,000 Creek were held in camps and organised into five detachments bound for Fort Gibson. Leaders won wagons and medicine, families burned lightwood over their ancestors' graves, and the sacred plates travelled at the head of each column. The first detachment left in September 1836, over bad roads and with little clean water. The recorded deaths were small, 78 in the first group of 2,318.""",
            date=when(1836, 9, end=(1837, 3)), camera={"center": [-89.5, 34.0], "zoom": 4.9},
            entities=[ent(*CREEKP, show=True), ent(*US, role="organised the march", show=True)])
    st.hide("seminole")
    st.state("creekroute", active=True, line=chain(CREEK))
    st.state("fortmitchell", active=True)
    st.put("creek", start=list(FT_MITCHELL), at=list(FT_GIBSON), move="migrate", via=CREEK[1:-1])
    conj(st)

    st.step("osceola", "Osceola and the Chickasaw", "1837",
            """In 1837 General Jesup had the Seminole leader Osceola seized under a flag of truce near Fort Peyton; he died in prison the following January. The Seminole war went on from the Everglades, and some Seminole moved west. That year more than 300 Creek being taken west drowned in the Mississippi near Baton Rouge. The Chickasaw, who had agreed to pay the Choctaw $530,000 for their western land, mostly crossed in 1837 and 1838; the $3 million owed to them went unpaid for nearly thirty years.""",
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
            """Forced removal of the Cherokee began in May 1838. About 2,000 had already gone voluntarily. President Van Buren sent General Winfield Scott with some 7,000 militia, regulars and volunteers, and on 17 May Scott issued Order No. 25 calling for kindness toward the people. About 13,000 Cherokee were gathered into camps around Cleveland, Tennessee, and Red Clay, the last eastern capital. Their land was opened to settlers at once. Disease in the crowded camps began the death toll.""",
            date=when(1838, 5), camera={"center": [-84.8, 34.9], "zoom": 7.0},
            entities=[ent(*VAN, role="president"), ent(*CHER, show=True), ent(*US, show=True)])
    st.hide("seminole")
    st.hide("creek")
    st.hide("chickasaw")
    st.state("redclay", active=True)
    st.state("cleveland", active=True)
    st.put("cherokee", start=list(RED_CLAY), at=list(CLEVELAND), move="march")

    st.step("north", "Removal in the north", "Late 1838",
            """North of the Ohio the tribes were smaller and the process was piecemeal. The Potawatomi were forced out of Wisconsin and Michigan in late 1838 and resettled in Kansas Territory. In the Second Treaty of Buffalo Creek (1838) the Seneca ceded their New York land for land in Indian Territory, though the sale was later found to be fraudulent. Shawnee, Lenape and others had earlier gone from Ohio and Indiana; Sauk and Fox were pushed into Iowa after Black Hawk's war. The northern line shown is only a generalised direction.""",
            date=when(1838, 9), camera={"center": [-89.0, 40.0], "zoom": 4.4},
            entities=[ent("Shawnee", "Q253436", role="removed from Ohio")])
    st.state("northroute", active=True, line=chain(NORTH))
    st.put("northgroups", start=list(NORTH[0]), at=list(NORTH[-1]), move="migrate", via=NORTH[1:-1])
    conj(st)

    st.step("march", "The march in winter", "October–December 1838",
            """The Cherokee left in detachments in autumn, and in winter began a march of about a thousand miles, many on foot without shoes. Sickness meant they were barred from towns, forcing long detours across Tennessee and Kentucky. They reached the Ohio opposite Golconda, Illinois, around 3 December, where a ferryman charged a dollar a head and they sheltered under Mantle Rock until their turn came. Many died huddled there. The route across Tennessee and Kentucky is reconstructed.""",
            date=when(1838, 10, end=(1838, 12)), camera={"center": [-87.0, 36.4], "zoom": 5.8},
            entities=[ent(*CHER, show=True)])
    st.hide("northgroups")
    st.state("cherokeeroute", active=True, line=chain(CHEROKEE_A, CHEROKEE_B))
    st.state("golconda", active=True)
    st.state("mantle", active=True)
    st.put("cherokee", at=list(MANTLE), move="march", via=CHEROKEE_A[1:] + CHEROKEE_B[1:-1])
    conj(st)

    st.step("illinois", "Ice on the Mississippi", "December 1838–March 1839",
            """The crossing of southern Illinois was where most Cherokee deaths occurred. On 26 December an agent wrote that the streams were frozen eight to twelve inches thick and that ice drifting in the Mississippi made crossing impossible; one detachment had covered only 65 miles in a month. Crossing the sixty miles of land between the Ohio and the Mississippi took almost three months. Estimates put Cherokee deaths on the whole removal at about 4,000, most from disease, malnutrition and cold. The westward route beyond Cape Girardeau is a reconstruction.""",
            date=when(1838, 12, end=(1839, 3)), camera={"center": [-91.0, 36.8], "zoom": 5.4},
            entities=[ent(*IT, role="destination", show=True)])
    pass
    st.state("cherokeeroute", line=chain(CHEROKEE_A, CHEROKEE_B, CHEROKEE_C))
    st.state("capeg", active=True)
    st.put("cherokee", at=list(FT_GIBSON), move="march", via=CHEROKEE_C[1:-1])
    conj(st)

    st.step("end", "The last Seminole war years", "1842",
            """The Second Seminole War ended in August 1842 at a cost of over 1,500 American lives and some $20 million. Some Seminole had gone west; others withdrew deeper into the Everglades and stayed. For the Southeast, the removals closed a chapter: the Five Civilized Tribes were resettled in Indian Territory, the Cherokee in its northeast corner and a strip of Kansas, the Chickasaw buying land from the Choctaw. Roughly 60,000 people, with thousands of enslaved Black people among them, had been moved.""",
            date=when(1842, 8), camera={"center": [-86.0, 30.5], "zoom": 4.4},
            entities=[ent("Second Seminole War", "Q2976715", role="ended 1842"), ent(*IT, show=True)])
    st.put("seminole", at=list(EVERGLADES), move="march")

    st.step("legacy", "A long reckoning", "1898 and after",
            """The northern removals were still being litigated half a century on. The Seneca claimed they had been defrauded in the 1838 sale, and only in 1898 did the Court of Claims award about two million dollars to the New York Indians. Historians now describe the removals as ethnic cleansing, and some scholars call them genocide. The Cherokee Trail of Tears, with perhaps 4,000 dead, remains the best-known episode, and the Choctaw phrase about a trail of tears and death became its name.""",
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
        city("cusseta", CUSSETA, "Cusseta"),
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
        intro="""Between 1830 and the 1850s the United States government moved some 60,000 members of the Cherokee, Muscogee (Creek), Seminole, Chickasaw and Choctaw nations, with thousands of enslaved Black people, from the southeastern states to Indian Territory, roughly today's Oklahoma. The Indian Removal Act of 1830 let the president trade western land for eastern land, and officials used fraud, force and the pressure of Georgia and settlers to make the treaties stick. Most of the work was done under Martin Van Buren. Thousands died of cold, hunger and disease, about 4,000 of them Cherokee in 1838–39. This story follows each nation and the northern tribes in date order.""",
        outcome="""About 60,000 people were removed to Indian Territory, thousands died on the way, and the southeastern homelands were opened to settlers.""",
        uncertainty="""Every route line is reconstructed between named towns; the sources trace only some crossings (Memphis, Little Rock, Golconda, Mantle Rock, Baton Rouge). The Cherokee path west of Cape Girardeau, the Creek, Choctaw and Chickasaw lines, the Seminole theatre and the homeland and Indian Territory areas are conjectural. The northern line is a generalised direction. The Indian Removal Act is given as 28 May in one source passage and 30 May in another. Death tolls are estimates.""",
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
