"""The Great Migration of African Americans, 1910-1970 — map story builder (schema 3, migration).
Sources: Wikipedia "Great Migration (African American)", read through `brief` and `research`.
Anchors: city points from their P625 (brief) or OSM place search. Reconstructed: every migration line and the
two destination regions (the sources name origin-destination pairings, not rail or road paths)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

CHICAGO = (-87.628, 41.882)
DETROIT = (-83.048, 42.332)
CLEVELAND = (-81.695, 41.499)
PHILA = (-75.164, 39.953)
NYC = (-74.006, 40.713)
DC = (-77.037, 38.895)
BALTIMORE = (-76.611, 39.291)
STL = (-90.199, 38.626)
KC = (-94.578, 39.100)
PITT = (-80.003, 40.441)
INDY = (-86.158, 39.769)
MEMPHIS = (-90.052, 35.146)
OMAHA = (-95.938, 41.259)
LA = (-118.244, 34.052)
SF = (-122.419, 37.775)
OAKLAND = (-122.271, 37.804)
PHOENIX = (-112.074, 33.448)
DENVER = (-104.985, 39.739)
SEATTLE = (-122.330, 47.605)
HOUSTON = (-95.368, 29.759)
NEWORL = (-90.063, 29.957)
JACKSON = (-90.183, 32.300)
BIRM = (-86.802, 33.521)
HARLEM = (-73.948, 40.809)
DELTA = (-90.6, 33.4)          # conjectural: a Mississippi origin point
VIRGINIA = (-78.0, 37.2)       # conjectural: a Virginia origin point
LOUISVILLE = (-85.759, 38.253)
ESTL = (-90.158, 38.625)        # East St. Louis, Illinois (P625)
ELAINE = (-90.854, 34.309)      # Elaine, Arkansas (P625)
KNOXVILLE = (-83.923, 35.962)   # Knoxville, Tennessee (P625)
CINCI = (-84.512, 39.103)

L_CHI = [DELTA, MEMPHIS, (-89.2, 37.0), (-88.3, 39.0), CHICAGO]
L_EAST = [VIRGINIA, DC, BALTIMORE, PHILA, NYC]
L_ALA = [BIRM, LOUISVILLE, CINCI, (-83.8, 41.2), DETROIT]
L_WEST = [HOUSTON, (-100.0, 31.5), (-106.5, 31.8), PHOENIX, LA, (-120.5, 36.0), OAKLAND]
L_MISS2 = [JACKSON, MEMPHIS, STL, CHICAGO]
L_LA = [NEWORL, HOUSTON, (-104.0, 32.0), PHOENIX, LA]

MS = ("Mississippi", "Q1494")
AL = ("Alabama", "Q173")
LA_ST = ("Louisiana (U.S. state)", "Q1588")
SC = ("South Carolina", "Q1456")
TX = ("Texas", "Q1439")
CA = ("California", "Q99")


def build() -> dict:
    st = Story()

    st.step("roots", "Leaving the cotton South", "1910 – 1916", """Until 1910 more than nine in ten Black Americans lived in the South, and in South Carolina and Mississippi they were the majority. The reasons for leaving ran together: Jim Crow segregation, convict leasing, lynching, exclusion from politics, the sharecropping system, and boll weevil infestations and flooding. The pull came from the North, where around 1.2 million European immigrants had arrived in 1914 but only 300,000 the next year, and the First World War left steel mills, railroads, packing plants and car factories short of hands.""",
            date=when(1910, 1, end=(1916, 12)), camera={"center": [-88.0, 36.5], "zoom": 4.0},
            entities=[ent(*MS, role="Black-majority origin state", show=True), ent(*AL, role="origin state", show=True),
                      ent(*LA_ST, role="origin state", show=True)])
    st.state("delta", active=True, area=hull(DELTA, JACKSON, MEMPHIS, BIRM, km=60))
    st.put("gdelta", start=list(DELTA), at=list(DELTA))

    st.step("drive", "The Defender calls the Great Northern Drive", "May 1917", """The Chicago Defender, a Black newspaper, urged Southerners north, calling the North a promised land and printing job listings and train timetables and naming churches and organisations that could help with housing and work. It named 15 May 1917 the Great Northern Drive, hoping for at least 110,000 arrivals in Chicago alone. Almost half of those who left Mississippi in the first wave ended up in Chicago. By a conservative estimate, 400,000 African Americans left the South from 1916 through 1918.""",
            date=when(1917, 5), camera={"center": [-88.5, 37.5], "zoom": 4.4},
            entities=[ent(*MS, role="origin of the Chicago stream", show=True), ent("Chicago", "Q1297", role="destination")])
    st.state("rchi", active=True, line=chain(L_CHI))
    st.state("chicago", active=True)
    st.state("delta", active=True)
    st.put("gdelta", at=list(CHICAGO), move="migrate", via=L_CHI[1:-1])
    conj(st)

    st.step("eaststl", "Riot in East St. Louis", "July 1917", """Northern jobs did not mean welcome. Tension built in the factories, driven largely by white workers, and the American Federation of Labor called for separating European and African Americans at work. In East St. Louis, Illinois, white Americans attacked African Americans from late May to early July 1917. Known as one of the bloodiest workplace riots, the violence killed between 40 and 200 African Americans, by the various estimates, and drove more than 6,000 from their homes. The NAACP answered with the Silent March in New York, where some 10,000 African Americans marched on 28 July.""",
            date=when(1917, 7), camera={"center": [-82.0, 39.5], "zoom": 4.6},
            entities=[ent("East St. Louis massacre", "Q5329420", role="attacks on African Americans, May–July 1917"),
                      ent("Silent Parade", "Q7514632", role="NAACP protest march, New York")])
    st.state("nyc", active=True)
    st.note(ESTL, "East St. Louis: an estimated 40 to 200 African Americans killed", "death")

    st.step("east", "The Atlantic stream to Philadelphia and New York", "1917 – 1920s", """A second current ran along the East Coast. Migrants from Virginia tended to settle in Philadelphia, and many from Georgia and South Carolina went to New York, Baltimore, Washington and Philadelphia. Philadelphia, New York and Baltimore, with Detroit, Chicago and Cleveland, saw some of the biggest increases of the early century, and tens of thousands of Black workers were recruited for industrial jobs such as those of the Pennsylvania Railroad's expansion. Between 1910 and 1930 the Black population of the Northern states grew by about 40 percent through migration, and the newcomers competed with millions of European immigrants for jobs and scarce housing.""",
            date=when(1917, 8, end=(1929, 12)), camera={"center": [-77.5, 39.5], "zoom": 5.0},
            entities=[ent("Philadelphia", "Q1345", role="Virginia migrants' destination"), ent("New York", "Q60", role="destination"),
                      ent(*SC, role="origin state", show=True)])
    st.state("reast", active=True, line=chain(L_EAST))
    st.state("phila", active=True)
    st.state("nyc", active=True)
    st.state("baltimore", active=True)
    st.put("geast", start=list(VIRGINIA), at=list(PHILA), move="migrate", via=[DC, BALTIMORE])
    conj(st)

    st.step("redsummer", "The Red Summer of 1919", "Summer – autumn 1919", """An official 1922 report on race relations in Chicago found that, above all, many Black workers had taken the jobs of white men who went to war, and that men returning in 1918 found those jobs held by Black workers willing to work for far less. In the late summer and autumn of 1919 violence and prolonged rioting between Black and white Americans struck Washington, Chicago, Omaha, Knoxville and Elaine, Arkansas; in most places white Americans attacked Black Americans, many of whom fought back. The rioting peaked in Chicago, where 38 people died, about 500 were injured and over a thousand lost their homes. Around Elaine, a rural town 70 miles south-west of Memphis, white mobs killed many Black people, by estimates from 25 to several hundred, and five white men died. The Red Summer made many aware of the growing racial tension in America.""",
            date=when(1919, 7, end=(1919, 10)), camera={"center": [-86.0, 38.5], "zoom": 4.2},
            entities=[ent("Red Summer", "Q2981049", role="riots and attacks of 1919"), ent("Chicago race riot of 1919", "Q1091648", role="riot, 38 dead"),
                      ent("Washington race riot of 1919", "Q42377055", role="riot"), ent("Knoxville riot of 1919", "Q6423693", role="riot"),
                      ent("Elaine massacre", "Q5353272", role="killings around Elaine, Arkansas")])
    st.state("chicago", active=True, state="contested")
    st.state("dc", active=True, state="contested")
    st.state("omaha", active=True, state="contested")
    st.state("knoxville", active=True, state="contested")
    st.state("elaine", active=True, state="contested")
    st.note(CHICAGO, "Chicago: 38 dead, about 500 injured", "death")

    st.step("twenties", "A Black North takes shape", "1920s – 1930", """By James Gregory's count in The Southern Diaspora, 204,000 Black Southerners left in the first decade of the century; the pace quickened with the First World War and carried through the 1920s, and by 1930 there were 1.3 million former Southerners living in other regions. Eight cities drew two thirds of the first-wave migrants: New York and Chicago, followed by Philadelphia, St. Louis, Detroit, Kansas City, Pittsburgh and Indianapolis. The migration gave rise to the Harlem Renaissance of the 1920s, fed also by immigrants from the Caribbean, and to the Chicago Black Renaissance.""",
            date=when(1920, 1, end=(1930, 12)), camera={"center": [-84.0, 40.0], "zoom": 4.4},
            entities=[ent("Detroit", "Q12439", role="first-wave destination"), ent("Cleveland", "Q37320", role="first-wave destination"),
                      ent("Harlem", "Q189074", role="cultural centre")])
    st.state("firstwave", active=True, area=hull(CHICAGO, DETROIT, CLEVELAND, PITT, PHILA, NYC, STL, km=50))
    for c in ("detroit", "cleveland", "pitt", "stl", "kc", "indy", "harlem"):
        st.state(c, active=True)
    st.put("gala", start=list(BIRM), at=list(DETROIT), move="migrate", via=L_ALA[1:-1])
    conj(st)

    st.step("depression", "The Depression slows the flow", "1930s", """The Great Depression wiped out jobs in the northern industrial belt, especially for African Americans, and for a time sharply reduced migration. In the 1930s and 1940s the mechanisation of farming all but ended sharecropping, which had existed since the Civil War, and forced many landless Black farmers off the land.""",
            date=when(1931, 1, end=(1939, 12)), camera={"center": [-86.0, 38.5], "zoom": 4.0},
            entities=[ent("Great Depression", "Q8698", role="sharply cuts migration for a time")])
    st.state("firstwave", active=True)
    st.hide("gala")

    st.step("west", "War industry pulls Black Southerners west", "1941 – 1945", """With the defence build-up for World War II, migration revived, and the West joined the destinations. The closest big cities drew the most people, so Texas and Louisiana sent a disproportionate share to Los Angeles and San Francisco, with Oakland, Phoenix, Denver, Seattle and Portland also gaining. War work also drew Black migrants to Southern industrial cities such as Louisville.""",
            date=when(1941, 1, end=(1945, 9)), camera={"center": [-106.0, 35.5], "zoom": 3.6},
            entities=[ent(*TX, role="origin state", show=True), ent(*LA_ST, role="origin state", show=True),
                      ent(*CA, role="destination state", show=True), ent("Los Angeles", "Q65", role="destination"),
                      ent("San Francisco", "Q62", role="destination")])
    st.state("rwest", active=True, line=chain(L_WEST))
    st.state("westwave", active=True, area=hull(LA, OAKLAND, SF, km=45))
    for c in ("la", "sf", "oakland", "houston"):
        st.state(c, active=True)
    st.put("gwest", start=list(HOUSTON), at=list(OAKLAND), move="migrate", via=L_WEST[1:-1])
    conj(st)

    st.step("forties", "1.4 million in the 1940s", "1946 – 1949", """Postwar prosperity kept the flow going; over the whole decade, war years included, about 1.4 million Black Southerners moved north or west. Many people from Alabama went to Cleveland and Detroit. Where destinations lay at similar distances, chain migration counted for more, as migrants followed the path of those before them. Exclusionary housing policies meant to keep Black families out of the developing suburbs often left urban areas overcrowded: in the New York and northern New Jersey suburbs, fewer than 100 of 67,000 GI Bill-insured mortgages went to non-whites. Racial violence returned to Chicago in the 1940s, and to Detroit and other cities, as tensions over housing and job discrimination grew.""",
            date=when(1946, 1, end=(1949, 12)), camera={"center": [-86.0, 39.0], "zoom": 4.2},
            entities=[ent(*AL, role="origin state", show=True), ent("Detroit", "Q12439", role="destination")])
    st.state("rala", active=True, line=chain(L_ALA))
    st.hide("gwest")
    st.put("gala", start=list(BIRM), at=list(DETROIT), move="migrate", via=L_ALA[1:-1])
    conj(st)

    st.step("fifties", "1.1 million in the 1950s", "1950 – 1959", """Another 1.1 million left in the 1950s. The second wave kept enlarging the cities the first had built up: in Chicago the Black population grew from 278,000 in 1940 to 813,000 in 1960. Many people from Mississippi went directly north by train to Chicago, Milwaukee and St. Louis.""",
            date=when(1950, 1, end=(1959, 12)), camera={"center": [-88.0, 38.0], "zoom": 4.2},
            entities=[ent(*MS, role="origin state", show=True), ent("Chicago", "Q1297", role="destination")])
    st.state("rmiss2", active=True, line=chain(L_MISS2))
    st.state("chicago", active=True)
    st.put("gmiss2", start=list(JACKSON), at=list(CHICAGO), move="migrate", via=L_MISS2[1:-1])
    conj(st)

    st.step("sixties", "2.4 million in the 1960s and early 1970s", "1960 – 1970", """About 2.4 million people left in the 1960s and early 1970s, the largest of these decade totals. In the second wave people from Texas, Louisiana and Mississippi went west to Oakland, Los Angeles, Portland, Phoenix, Denver and Seattle. By the end of the migration just over half of Black Americans lived in the South and a little under half in the North and West, and by 1970 more than 80 percent lived in cities.""",
            date=when(1960, 1, end=(1970, 12)), camera={"center": [-102.0, 34.5], "zoom": 3.4},
            entities=[ent(*LA_ST, role="origin state", show=True), ent("Los Angeles", "Q65", role="destination")])
    st.state("rla", active=True, line=chain(L_LA))
    st.state("la", active=True)
    st.put("gla", start=list(NEWORL), at=list(LA), move="migrate", via=L_LA[1:-1])
    conj(st)

    st.step("end", "The movement ends", "1970 and after", """By the late 1970s, as deindustrialisation and the Rust Belt crisis took hold, the Great Migration came to an end. In all some six million Black Americans had left the rural South, mostly for the then-largest cities of the country, where they established culturally influential communities of their own. Since the civil rights movement the trend has reversed, far more slowly, with more Black Americans moving to the South.""",
            date=when(1970, 7, end=(1970, 12)), camera={"center": [-95.0, 38.0], "zoom": 3.4},
            entities=[ent("Chicago", "Q1297", role="destination"), ent("Detroit", "Q12439", role="destination")])
    st.state("firstwave", active=True)
    st.state("westwave", active=True)

    features = [
        city("chicago", CHICAGO, "Chicago", name="Chicago", qid="Q1297"),
        city("detroit", DETROIT, "Detroit", name="Detroit", qid="Q12439"),
        city("cleveland", CLEVELAND, "Cleveland", name="Cleveland", qid="Q37320"),
        city("phila", PHILA, "Philadelphia", name="Philadelphia", qid="Q1345"),
        city("nyc", NYC, "New York", name="New York", qid="Q60"),
        city("harlem", HARLEM, "Harlem", name="Harlem", qid="Q189074"),
        city("dc", DC, "Washington, D.C.", name="Washington, D.C.", qid="Q61"),
        city("stl", STL, "St. Louis", name="St. Louis", qid="Q38022"),
        city("la", LA, "Los Angeles", name="Los Angeles", qid="Q65", kind="port"),
        city("sf", SF, "San Francisco", name="San Francisco", qid="Q62", kind="port"),
        city("baltimore", BALTIMORE, "Baltimore"),
        city("omaha", OMAHA, "Omaha"),
        city("pitt", PITT, "Pittsburgh"),
        city("kc", KC, "Kansas City"),
        city("indy", INDY, "Indianapolis"),
        city("oakland", OAKLAND, "Oakland"),
        city("houston", HOUSTON, "Houston"),
        city("knoxville", KNOXVILLE, "Knoxville", name="Knoxville", qid="Q185582"),
        city("elaine", ELAINE, "Elaine, Arkansas"),
        march("rchi", "Mississippi to Chicago", chain(L_CHI), route_kind="migration"),
        march("reast", "Atlantic stream to Philadelphia and New York", chain(L_EAST), route_kind="migration"),
        march("rala", "Alabama to Detroit", chain(L_ALA), route_kind="migration"),
        march("rwest", "Texas to California", chain(L_WEST), route_kind="migration"),
        march("rmiss2", "Mississippi to Chicago, 1950s", chain(L_MISS2), route_kind="migration"),
        march("rla", "Louisiana to Los Angeles", chain(L_LA), route_kind="migration"),
        region("delta", "spread", "Mississippi Delta and neighbouring origin areas", hull(DELTA, JACKSON, MEMPHIS, BIRM, km=60), side="m"),
        region("firstwave", "extent", "First-wave northern cities", hull(CHICAGO, DETROIT, CLEVELAND, PITT, PHILA, NYC, STL, km=50), side="m"),
        region("westwave", "extent", "California destinations", hull(LA, OAKLAND, SF, km=45), side="m"),
    ]
    return st.doc(
        schema=3, slug="great-migration-african-american", kind="migration",
        entity={"name": "Great Migration", "wikidata": "Q1506365"},
        title="The Great Migration of African Americans, 1910–1970", date_label="1910–1970", year=1910,
        period={"start": {"year": 1910}, "end": {"year": 1970}},
        camera={"center": [-92.0, 38.5], "zoom": 3.4},
        intro="Between 1910 and 1970 some six million Black Americans left the rural South for cities of the Northeast, Midwest and West. Segregation, lynching, sharecropping and the boll weevil pushed them; factory work, short of hands in the First World War as European immigration fell, pulled them. They moved along regional pairings: Mississippi to Chicago, Virginia to Philadelphia, Texas and Louisiana to California. Some historians distinguish a first wave, from 1910 to 1940, and a second that ran to 1970. The migrants met racial violence, were urged north by the Chicago Defender and built Black urban communities of their own, until the movement came to an end in the late 1970s.",
        outcome="By 1970 more than 10.6 million African Americans, 47 percent of the total, lived outside the South; the migration came to an end in the late 1970s as deindustrialisation and the Rust Belt crisis took hold.",
        uncertainty="The migration is dated 1910-1970, though it came to an end only by the late 1970s. Every migration line and the three shaded areas are reconstructions: only origin-destination pairings and decade totals are recorded, not routes, and the origin points are representative. The 1940s Alabama-Detroit and 1950s Mississippi-Chicago lines apply undated pairings to those decades. The second wave is dated from 1940 in one account and from the mid-1940s in another. The waves are put at about 1.6 million (1910-1940) and at least five million (1940-1970); James Gregory counts 1.3 million former Southerners living elsewhere by 1930, and the totals of 1.4, 1.1 and 2.4 million for the 1940s to the early 1970s carry no named authority. East St. Louis: the police chief estimated 100 African Americans killed, Ida B. Wells 40 to 150, the NAACP 100 to 200; a Congressional committee reported at least 39 African Americans and 8 whites dead. The Silent March is placed in Harlem with over 10,000 marchers in one account, and on Fifth Avenue from 57th Street to Madison Square with 8,000 to 15,000 in another. One account has the Red Summer's deaths peak in Chicago (38 dead; injured given as 500, 527 or 537); another puts the highest toll around Elaine, Arkansas: an estimated 100 to 240 Black people and five white people. Early estimates for Elaine ran from 25, by the NAACP's Walter Francis White, to more than a hundred; recent ones run into the hundreds.",
        legend=[{"swatch": "#b45309", "label": "Migration stream (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Area of origin or settlement (approximate)", "style": "fill"}],
        sources=[{"title": "Great Migration (African American) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Great_Migration_(African_American)", "kind": "web"},
                 {"title": "East St. Louis massacre — Wikipedia", "url": "https://en.wikipedia.org/wiki/East_St._Louis_massacre", "kind": "web"},
                 {"title": "Silent Parade — Wikipedia", "url": "https://en.wikipedia.org/wiki/Silent_Parade", "kind": "web"},
                 {"title": "Red Summer — Wikipedia", "url": "https://en.wikipedia.org/wiki/Red_Summer", "kind": "web"},
                 {"title": "Chicago race riot of 1919 — Wikipedia", "url": "https://en.wikipedia.org/wiki/Chicago_race_riot_of_1919", "kind": "web"},
                 {"title": "Elaine massacre — Wikipedia", "url": "https://en.wikipedia.org/wiki/Elaine_massacre", "kind": "web"}],
        sides=[{"id": "m", "name": "Black migrants", "color": "#b45309"}],
        units=[{"id": "gdelta", "side": "m", "kind": "group", "label": "Mississippi migrants"},
               {"id": "gala", "side": "m", "kind": "group", "label": "Alabama migrants"},
               {"id": "geast", "side": "m", "kind": "group", "label": "Virginia migrants"},
               {"id": "gwest", "side": "m", "kind": "group", "label": "Texas migrants"},
               {"id": "gmiss2", "side": "m", "kind": "group", "label": "Mississippi migrants, 1950s"},
               {"id": "gla", "side": "m", "kind": "group", "label": "Louisiana migrants"}],
        features=features,
    )
