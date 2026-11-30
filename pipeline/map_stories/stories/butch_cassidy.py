"""Butch Cassidy and the Wild Bunch, 1889-1908 — map story builder (schema 3, campaign).
Sources: the Wikipedia article Butch Cassidy, read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points (places tool); reconstructed: the riding routes between hideouts,
the Wilcox escape loop, the Atlantic voyage, the Patagonian and Andean legs, hideout regions.
Trans-Pacific legs: none in the story (Etta Place's return to San Francisco is only mentioned in prose)."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

TELLURIDE = (-107.812, 37.937)
ROOST = (-110.40, 38.35)          # Robbers Roost, approximate (OSM point 13 km off)
DUBOIS = (-109.631, 43.534)
LANDER = (-108.731, 42.833)
LARAMIE = (-105.592, 41.312)
MONTPELIER = (-111.298, 42.322)
CASTLE_GATE = (-110.851, 39.733)
WILCOX = (-106.0, 41.95)          # conjectural: siding near Medicine Bow
HOLE = (-106.6, 43.6)             # Hole-in-the-Wall, approximate
FOLSOM = (-103.918, 36.846)
TIPTON = (-108.30, 41.63)
FORT_WORTH = (-97.333, 32.753)
SAN_ANTONIO = (-98.495, 29.425)
WAGNER = (-108.0, 48.4)           # conjectural: Wagner, Montana
NYC = (-74.006, 40.713)
BUENOS_AIRES = (-58.389, -34.610)
CHOLILA = (-71.431, -42.511)
GALLEGOS = (-69.215, -51.622)
BARILOCHE = (-71.310, -41.133)
VILLA_MERCEDES = (-65.495, -33.687)
SANTIAGO = (-70.651, -33.438)
CONCORDIA = (-66.0, -18.6)        # conjectural: mine site not placed by the sources
SANTA_CRUZ = (-63.18, -17.78)
POTOSI = (-65.75, -19.58)
SAN_VICENTE = (-66.315, -21.267)
TUPIZA = (-65.721, -21.444)

US1 = [TELLURIDE, (-109.55, 38.57), ROOST]
US2 = [ROOST, (-109.8, 41.5), DUBOIS]
US3 = [DUBOIS, LANDER, (-106.5, 41.9), LARAMIE]
US4 = [LARAMIE, (-109.5, 41.6), MONTPELIER]
US5 = [MONTPELIER, (-111.9, 40.8), ROOST, CASTLE_GATE, ROOST]
ESC = [WILCOX, HOLE, (-107.5, 44.3), (-108.8, 43.2), (-108.0, 42.4), (-109.47, 41.53)]
US6 = [ROOST, (-108.5, 41.5), WILCOX]
TX = [TIPTON, (-105.0, 39.5), (-102.0, 36.0), FORT_WORTH]
EAST = [FORT_WORTH, (-90.0, 37.0), (-80.0, 39.5), NYC]
SEA = [NYC, (-70.0, 30.0), (-55.0, 15.0), (-34.0, -6.0), (-38.5, -23.0), (-50.0, -33.0), (-56.0, -35.2), BUENOS_AIRES]
PAT1 = [BUENOS_AIRES, (-63.0, -38.0), (-67.0, -40.5), CHOLILA]
PAT2 = [CHOLILA, (-70.0, -46.5), (-70.0, -49.5), GALLEGOS]
PAT3 = [GALLEGOS, (-70.0, -49.5), (-70.5, -45.0), CHOLILA, BARILOCHE, (-68.0, -37.5), VILLA_MERCEDES]
AND = [VILLA_MERCEDES, (-69.0, -33.0), SANTIAGO]
BOL = [SANTIAGO, (-68.5, -27.0), (-66.5, -22.5), CONCORDIA, SANTA_CRUZ]
FIN = [SANTA_CRUZ, POTOSI, SAN_VICENTE]

PINK = ("Pinkerton Detective Agency", "Q1321823")
UP = ("Union Pacific Railroad", "Q725793")
BOLARMY = ("Bolivian Army", "Q4939559")
BUTCH = ("Butch Cassidy", "Q313574")
SUNDANCE = ("Sundance Kid", "Q460918")
ETTA = ("Etta Place", "Q5404974")
WYT = ("Wyoming Territory", "Q377304")
WY = ("Wyoming", "Q1214")
UT = ("Utah Territory", "Q128026")
UTAH = ("Utah", "Q829")
ID = ("Idaho", "Q1221")


def build() -> dict:
    st = Story()

    st.step("telluride", "The Telluride bank", "June 1889", """On 24 June 1889 Robert LeRoy Parker, better known as Butch Cassidy, joined Matt Warner and two of the McCarty brothers in robbing the San Miguel Valley Bank at Telluride, Colorado. It was his first bank robbery, and the haul was about 21,000 dollars. The robbers then fled to Robbers Roost, a remote hideout in the southeastern corner of Utah Territory.""",
            date=when(1889, 6), camera={"center": [-109.5, 39.5], "zoom": 5.4},
            entities=[ent(*BUTCH, role="the young outlaw"), ent(*UT, role="hideout country", show=True)])
    st.state("telluride", active=True, state="captured", by="bunch")
    st.state("roost", active=True)
    st.state("trail", active=True, line=chain(US1))
    st.put("bunch", start=list(TELLURIDE), at=list(ROOST), move="march", via=US1[1:-1])
    conj(st)
    st.note(offset(TELLURIDE, east=-120_000, north=60_000), "About $21,000 taken", "event")

    st.step("dubois", "Rancher and horse thief", "1890 to 1896", """In 1890 Cassidy bought a ranch near Dubois, Wyoming, across the state from the Hole-in-the-Wall, a hideout favoured by outlaw gangs. The ranch never paid, and it may have been a cover for dealings with those gangs. In 1894 he was arrested at Lander for stealing horses and served eighteen months of a two-year term in the Wyoming State Prison at Laramie. Governor William Richards pardoned him in January 1896. In early 1894 he had also become involved with the rancher Ann Bassett, whose father did business with him, supplying fresh horses and beef.""",
            date=when(1890, 1, end=(1896, 1)), camera={"center": [-108.0, 42.2], "zoom": 5.6},
            entities=[ent(*BUTCH, role="rancher turned convict"), ent(*WY, role="where he ranched and was jailed", show=True)])
    st.state("dubois", active=True)
    st.state("lander", active=True)
    st.state("laramie", active=True, state="held", by="law")
    st.state("hole", active=True)
    st.state("trail", line=chain(US1, US2, US3))
    st.put("bunch", at=list(LARAMIE), move="march", via=US2[1:] + US3[1:-1])
    conj(st)

    st.step("montpelier", "The Wild Bunch gathers", "August 1896", """After his release the gang known as the Wild Bunch assembled around Cassidy: among them Elzy Lay, Harvey Logan (Kid Curry), Ben Kilpatrick, Will Carver and George Curry. On 13 August 1896 he, Lay, Logan and Bob Meeks robbed the bank at Montpelier, Idaho, and got away with roughly 7,000 dollars. Soon afterwards he recruited Harry Longabaugh, the Sundance Kid. The gang typically split up after a robbery, fled in different directions and met again at a set place such as Robbers Roost, the Hole-in-the-Wall or Fannie Porter's brothel in San Antonio.""",
            date=when(1896, 8), camera={"center": [-109.5, 41.5], "zoom": 5.4},
            entities=[ent(*BUTCH, role="gang leader"), ent(*SUNDANCE, role="recruited soon after"), ent(*ID, role="state of the robbery", show=True)])
    st.state("montpelier", active=True, state="captured", by="bunch")
    st.state("hideouts", active=True, area=hull(ROOST, HOLE, DUBOIS, km=60))
    st.state("trail", line=chain(US1, US2, US3, US4))
    st.put("bunch", at=list(MONTPELIER), move="march", via=US4[1:-1])
    conj(st)

    st.step("castlegate", "Castle Gate payroll", "22 April 1897", """Early in 1897 Ann Bassett, Elzy Lay and Lay's girlfriend Maude Davis joined Cassidy at Robbers Roost, where they hid until early April. On 22 April Cassidy and Lay ambushed a small group of men carrying the Pleasant Valley Coal Company payroll at the mining town of Castle Gate, Utah, took a sack of silver coins and fled back to the Roost. Contemporary police records compiled by Portland Detective Day named the gang leader as George Parker, alias Tom Cassidy and Butch Cassidy.""",
            date=when(1897, 4), camera={"center": [-110.8, 40.0], "zoom": 5.8},
            entities=[ent(*BUTCH, role="leader"), ent(*UTAH, role="scene of the robbery", show=True)])
    st.state("castlegate", active=True, state="captured", by="bunch")
    st.state("trail", line=chain(US1, US2, US3, US4, US5))
    st.put("bunch", at=list(ROOST), move="march", via=US5[1:-1])
    conj(st)

    st.step("wilcox", "The Overland Flyer", "2 June 1899", """On 2 June 1899 the gang stopped a Union Pacific Overland Flyer near Wilcox, Wyoming. The raid brought great notoriety and a huge manhunt that failed to find them. Kid Curry and George Curry had a shootout with lawmen afterwards, killing Sheriff Joe Hazen. The escape ran north of the railway round the Powder River country, over the Big Horn Mountains, down through the Wind River country to the Sweetwater and back to the railway at Green River. The Pinkerton detective Charlie Siringo was then assigned to capture the outlaws.""",
            date=when(1899, 6), camera={"center": [-107.5, 42.9], "zoom": 5.8},
            entities=[ent(*UP, role="the railway robbed", show=True), ent(*PINK, role="hired to hunt them"), ent(*WY, role="where it happened", show=True)])
    st.state("wilcox", active=True, state="captured", by="bunch")
    st.state("escape", active=True, line=chain(ESC))
    st.put("bunch", at=list(WILCOX), move="march", via=US6[1:-1])
    conj(st)
    st.note(offset(WILCOX, east=-250_000, north=-150_000), "Escape loop is reconstructed", "label")

    st.step("folsom", "Folsom and the amnesty bid", "July 1899 to August 1900", """On 11 July 1899 Elzy Lay and others robbed a Colorado and Southern train near Folsom, New Mexico, a job Cassidy may have planned and directed. In the shootout that followed Lay killed Sheriff Edward Farr and Henry Love, and he was sentenced to life imprisonment. Cassidy sought amnesty through Utah Governor Heber Wells, who advised him to ask Union Pacific to drop its criminal complaints, and the company's chairman E. H. Harriman tried to meet him through Matt Warner. The chance ended on 29 August 1900, when Cassidy, Longabaugh and others robbed Union Pacific train No. 3 near Tipton, Wyoming, breaking Cassidy's promise to the governor of Wyoming.""",
            date=when(1899, 7, end=(1900, 8)), camera={"center": [-106.0, 39.5], "zoom": 4.6},
            entities=[ent(*UP, role="asked to drop its complaints", show=True), ent(*SUNDANCE, role="took part at Tipton")])
    st.state("folsom", active=True, state="captured", by="bunch")
    st.state("tipton", active=True, state="captured", by="bunch")
    st.state("escape", line=chain(ESC))
    st.put("bunch", at=list(TIPTON), move="march")
    conj(st)

    st.step("fortworth", "The Fort Worth photograph", "December 1900", """In December 1900 Cassidy, Longabaugh, Logan, Carver and Kilpatrick posed in Fort Worth, Texas, for the photograph now known as the Fort Worth Five. The Pinkerton agency obtained a copy and used it on wanted posters. The gang was already losing men: on 17 April 1900 George Curry had been killed in a shootout with the Grand County, Utah, sheriff John Tyler and his deputy. Fannie Porter's brothel in San Antonio was one of the places where the gang regrouped.""",
            date=when(1900, 12), camera={"center": [-100.0, 33.0], "zoom": 5.4},
            entities=[ent(*PINK, role="used the picture", show=True), ent(*BUTCH, role="posed")])
    st.state("fortworth", active=True)
    st.state("sanantonio", active=True)
    st.state("trail", line=chain(US1, US2, US3, US4, US5))
    st.state("south", active=True, line=chain(TX))
    st.put("bunch", at=list(FORT_WORTH), move="march", via=TX[1:-1])
    conj(st)

    st.step("voyage", "Flight to Argentina", "February 1901", """Hunted by many agencies and seeing the gang fall apart, Cassidy and Longabaugh went to New York. On 20 February 1901 they sailed on the British steamer Herminius for Buenos Aires, with Longabaugh's companion Etta Place. Cassidy travelled as James Ryan, posing as Place's brother.""",
            date=when(1901, 2), camera={"center": [-62.0, 3.0], "zoom": 2.2},
            entities=[ent(*BUTCH, role="alias James Ryan"), ent(*SUNDANCE, role="travelling with Place"), ent(*ETTA, role="travelling companion")])
    st.state("nyc", active=True)
    st.state("buenosaires", active=True)
    st.state("sea", active=True, line=sea_chain(SEA))
    st.state("south", line=chain(TX, EAST))
    st.put("bunch", start=list(NYC), at=list(BUENOS_AIRES), move="sail", via=SEA[1:-1])
    conj(st)

    st.step("wagner", "Kid Curry's Great Northern raid", "July to December 1901", """While Cassidy was in Argentina, the Wild Bunch he left behind broke up. On 3 July 1901 Kid Curry and others robbed a Great Northern train near Wagner, Montana, of more than 60,000 dollars. After the gang split up, a posse led by Sheriff Elijah Briant caught Will Carver and killed him. Ben Kilpatrick was captured in St. Louis on 5 November, and the next morning Laura Bullion was found with 8,500 dollars in unsigned banknotes from the robbery. On 13 December Curry killed two Knoxville policemen and escaped, then returned to Montana with Pinkertons and other lawmen on his trail.""",
            date=when(1901, 7, end=(1901, 12)), camera={"center": [-105.0, 42.0], "zoom": 3.8},
            entities=[ent(*PINK, role="pursued the survivors", show=True)])
    st.state("wagner", active=True, state="captured", by="bunch")
    st.put("curry", start=list(FORT_WORTH), at=list(WAGNER), move="march", via=[(-102.0, 38.0), (-104.5, 43.5)])
    st.hide("bunch")
    conj(st)

    st.step("cholila", "A ranch in Chubut", "1901 to 1905", """In Argentina the trio settled on a 15,000 acre ranch on the east bank of the Rio Blanco near Cholila in Chubut, east of the Andes, in a four-room log cabin. A letter Cassidy wrote from Cholila in August 1902, cited by Bruce Chatwin in In Patagonia, describes "our little family of 3" in a four-room house with 300 cattle, 1,500 sheep and 28 horses. They lived as ranchers there until 1905. The Pinkerton agency learned where they were, but the Patagonian winters kept its agent Frank Dimaio from making an arrest.""",
            date=when(1901, 8, end=(1905, 5)), camera={"center": [-67.0, -39.0], "zoom": 4.2},
            entities=[ent(*PINK, role="knew where they were", show=True), ent(*ETTA, role="lived on the ranch")])
    st.state("cholila", active=True, state="founded", by="bunch")
    st.state("south", line=chain(TX, EAST))
    st.state("patagonia", active=True, area=hull(CHOLILA, BARILOCHE, (-71.37, -44.18), km=40))
    st.hide("curry")
    st.put("bunch", start=list(BUENOS_AIRES), at=list(CHOLILA), move="march", via=PAT1[1:-1])
    conj(st)

    st.step("gallegos", "Rio Gallegos and the warrant", "February to May 1905", """On 14 February 1905 two English-speaking bandits held up the Banco de Tarapaca y Argentino at Rio Gallegos, about 1,100 km south of Cholila near the Strait of Magellan, and vanished north across the Patagonian grasslands. The pair might have been Cassidy and Longabaugh. On 1 May the two sold the Cholila ranch, fearing that the law had located them. Governor Julio Lezana issued an arrest warrant, but Sheriff Edward Humphreys, a Welsh-Argentine friendly with Cassidy, tipped them off.""",
            date=when(1905, 2, end=(1905, 5)), camera={"center": [-70.0, -46.0], "zoom": 4.4},
            entities=[ent(*BUTCH, role="possibly one of the robbers"), ent(*SUNDANCE, role="possibly one of the robbers")])
    st.state("gallegos", active=True)
    st.state("south", line=chain(TX, EAST))
    st.state("andes", active=True, line=chain(PAT2))
    st.put("bunch", at=list(GALLEGOS), move="march", via=PAT2[1:-1])
    conj(st)

    st.step("mercedes", "Villa Mercedes and the Andes", "December 1905", """The trio fled north to San Carlos de Bariloche and crossed Lake Nahuel Huapi on the steamer Condor. On 19 December Cassidy, Longabaugh, Place and an unknown male associate robbed the Banco de la Nacion branch at Villa Mercedes in San Luis Province, about 720 km west of Buenos Aires, taking 12,000 pesos. They then fled across the Andes to the safety of Chile.""",
            date=when(1905, 12), camera={"center": [-68.0, -37.0], "zoom": 4.4},
            entities=[ent(*ETTA, role="with the robbers")])
    st.state("bariloche", active=True)
    st.state("mercedes", active=True, state="captured", by="bunch")
    st.state("santiago", active=True)
    st.state("andes", line=chain(PAT2, PAT3, AND))
    st.put("bunch", start=list(GALLEGOS), at=list(SANTIAGO), move="march", via=PAT3[1:] + AND[1:-1])
    conj(st)

    st.step("bolivia", "A mine payroll in Bolivia", "1906 to 1907", """On 30 June 1906 Etta Place decided she had had enough of life on the run, and Longabaugh took her back to San Francisco. Cassidy found honest work under the alias James "Santiago" Maxwell at the Concordia tin mine in the Santa Vera Cruz range of the central Bolivian Andes, where Longabaugh joined him on his return; their main duties included guarding the company payroll. In late 1907 the two went to Santa Cruz, a frontier town in Bolivia's eastern savannah, still hoping to settle down as respectable ranchers.""",
            date=when(1906, 6, end=(1907, 12)), camera={"center": [-66.0, -20.0], "zoom": 4.8},
            entities=[ent(*SUNDANCE, role="joined him at the mine")])
    st.state("concordia", active=True)
    st.state("santacruz", active=True)
    st.state("andes", line=chain(PAT2, PAT3, AND, BOL))
    st.put("bunch", at=list(SANTA_CRUZ), move="march", via=BOL[1:-1])
    conj(st)

    st.step("sanvicente", "San Vicente", "3 to 7 November 1908", """On 3 November 1908 a courier carrying the Aramayo mine payroll was attacked near San Vicente in southern Bolivia by two masked American bandits, believed to be Cassidy and Longabaugh. They lodged in the village with the miner Bonifacio Casasola, who grew suspicious of their mule with the Aramayo brand; a telegraph officer alerted the Abaroa cavalry regiment stationed nearby. On the evening of 6 November soldiers, the police chief and the mayor surrounded the house. The bandits opened fire, killing one soldier, and the gunfight lasted several hours; at about 2 am, in a lull, two shots were fired inside. Two bodies were found the next morning, and the police report speculated that Cassidy had shot the fatally wounded Longabaugh and then himself.""",
            date=when(1908, 11, end=(1908, 11)), camera={"center": [-65.5, -20.5], "zoom": 5.6},
            entities=[ent(*BOLARMY, role="Abaroa cavalry regiment", show=True), ent(*BUTCH, role="believed killed"), ent(*SUNDANCE, role="believed killed")])
    st.state("sanvicente", active=True, state="contested")
    st.state("tupiza", active=True)
    st.state("andes", line=chain(PAT2, PAT3, AND, BOL, FIN))
    st.put("bunch", at=list(SAN_VICENTE), move="march", via=FIN[1:-1])
    st.put("soldiers", start=list(TUPIZA), at=list(SAN_VICENTE), move="march")
    conj(st)

    features = [
        city("telluride", TELLURIDE, "Telluride", name="Telluride", kind="town"),
        site("roost", ROOST, "Robbers Roost (approx.)", "Robbers Roost", None),
        city("dubois", DUBOIS, "Dubois", name="Dubois", kind="town"),
        city("lander", LANDER, "Lander", name="Lander", kind="town"),
        city("laramie", LARAMIE, "Laramie", name="Laramie", kind="town"),
        site("hole", HOLE, "Hole-in-the-Wall (approx.)", "Hole-in-the-Wall", None),
        city("montpelier", MONTPELIER, "Montpelier", name="Montpelier", kind="town"),
        city("castlegate", CASTLE_GATE, "Castle Gate", name="Castle Gate", kind="town"),
        site("wilcox", WILCOX, "Wilcox train robbery (approx.)", "Wilcox train robbery", None),
        site("tipton", TIPTON, "Tipton train robbery", "Tipton train robbery", None),
        city("folsom", FOLSOM, "Folsom", name="Folsom", kind="town"),
        city("fortworth", FORT_WORTH, "Fort Worth", name="Fort Worth", kind="city"),
        city("sanantonio", SAN_ANTONIO, "San Antonio", name="San Antonio", qid="Q975", kind="city"),
        city("nyc", NYC, "New York", name="New York City", kind="port"),
        city("buenosaires", BUENOS_AIRES, "Buenos Aires", name="Buenos Aires", kind="port"),
        site("wagner", WAGNER, "Wagner train robbery (approx.)", "Wagner train robbery", None),
        city("cholila", CHOLILA, "Cholila", name="Cholila", kind="village"),
        city("gallegos", GALLEGOS, "Rio Gallegos", name="Río Gallegos", kind="town"),
        city("bariloche", BARILOCHE, "Bariloche", name="San Carlos de Bariloche", kind="town"),
        city("mercedes", VILLA_MERCEDES, "Villa Mercedes", name="Villa Mercedes", kind="town"),
        city("santiago", SANTIAGO, "Santiago", name="Santiago", kind="city"),
        site("concordia", CONCORDIA, "Concordia mine (approx.)", "Concordia tin mine", None),
        city("santacruz", SANTA_CRUZ, "Santa Cruz", name="Santa Cruz de la Sierra", kind="town"),
        city("sanvicente", SAN_VICENTE, "San Vicente", name="San Vicente", kind="village"),
        city("tupiza", TUPIZA, "Tupiza", name="Tupiza", kind="town"),
        march("trail", "Rides between hideouts, 1889–97", chain(US1, US2, US3, US4, US5), route_kind="campaign"),
        march("escape", "Escape after Wilcox, 1899", chain(ESC), route_kind="campaign"),
        march("south", "To Fort Worth and New York, 1900–01", chain(TX, EAST), route_kind="campaign"),
        march("sea", "Voyage to Buenos Aires, 1901", sea_chain(SEA), route_kind="voyage"),
        march("andes", "Argentina, Chile and Bolivia, 1901–08", chain(PAT2, PAT3, AND, BOL, FIN), route_kind="campaign"),
        region("hideouts", "influence", "Hideout country", hull(ROOST, HOLE, DUBOIS, km=60), side="bunch"),
        region("patagonia", "extent", "The Cholila ranch country", hull(CHOLILA, BARILOCHE, (-71.37, -44.18), km=40), side="bunch"),
    ]
    return st.doc(
        schema=3, slug="butch-cassidy", kind="exploration",
        entity={"name": "Butch Cassidy", "wikidata": "Q313574"},
        title="Butch Cassidy and the Wild Bunch, 1889–1908", date_label="1889–1908", year=1889,
        period={"start": {"year": 1889, "month": 6}, "end": {"year": 1908, "month": 11}},
        camera={"center": [-105.0, 40.0], "zoom": 3.6},
        intro="Robert LeRoy Parker, known as Butch Cassidy, led the Wild Bunch, a gang of train and bank robbers in the Old West. From his first bank robbery at Telluride in 1889 he used hideouts in Utah and Wyoming, robbing banks, a coal company payroll and Union Pacific trains while lawmen, notably the Pinkerton agency, pursued him. By 1901 the gang was falling apart, and he fled with the Sundance Kid and Etta Place to Argentina, where they ranched in Patagonia before returning to crime. The story follows his rides, the hunt for him and the flight south, ending at San Vicente in Bolivia, where two Americans died in a shootout with soldiers in November 1908.",
        outcome="The Wild Bunch was falling apart by 1901 and Cassidy fled to South America. Two Americans died at San Vicente in 1908, but their identity is still disputed.",
        uncertainty="Every riding route, the Atlantic voyage and the Patagonian, Andean and Bolivian legs are reconstructed; the Wilcox escape loop follows the regions named for it, not a known trail. Robbers Roost, the Hole-in-the-Wall, Wilcox, Wagner and the Concordia mine are approximate points. The Rio Gallegos robbers are described only as two English-speaking bandits; they might have been Cassidy and Longabaugh. Contemporary police records compiled by Portland Detective Day say Cassidy was caught after the Castle Gate robbery and sentenced to two years in the Wyoming Penitentiary before being pardoned; his recorded prison term followed his 1894 arrest at Lander and ended with his release and pardon in January 1896. Accounts of late 1905 differ: one says the trio crossed Lake Nahuel Huapi on the steamer Condor by the end of the year; another has them cross the lake into Chile and return to Argentina by the end of the year. Both put the Villa Mercedes robbery on 19 December, followed by flight into Chile. Their destination in Chile is not recorded; the ride to Santiago is reconstructed. The Abaroa cavalry regiment is recorded only as stationed near San Vicente; its approach from Tupiza is reconstructed. The two dead at San Vicente were never positively identified: a 1991 search led by Clyde Snow found no remains with DNA matching living relatives of Cassidy and Longabaugh, and stories of survival exist. The hideout country and the Cholila ranch country are schematic areas.",
        legend=[{"swatch": "#b91c1c", "label": "Rides and flights (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Voyage to Argentina", "style": "line"},
                {"swatch": "#b45309", "label": "Hideout areas (approximate)", "style": "fill"}],
        sources=[{"title": "Butch Cassidy — Wikipedia", "url": "https://en.wikipedia.org/wiki/Butch_Cassidy", "kind": "web"}],
        sides=[{"id": "bunch", "name": "Cassidy and the Wild Bunch", "color": "#b91c1c"},
               {"id": "law", "name": "Lawmen and detectives", "color": "#1d4ed8"}],
        units=[{"id": "bunch", "side": "bunch", "kind": "group", "label": "Cassidy and companions"},
               {"id": "curry", "side": "bunch", "kind": "group", "label": "Kid Curry's raiders"},
               {"id": "soldiers", "side": "law", "kind": "army", "label": "Abaroa cavalry and police"}],
        features=features,
    )
