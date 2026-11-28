"""The Great Migration of African Americans, 1916-1970 — map story builder (schema 3, migration).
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
ATLANTA = (-84.390, 33.754)
HARLEM = (-73.948, 40.809)
DELTA = (-90.6, 33.4)          # conjectural: a Mississippi origin point
VIRGINIA = (-78.0, 37.2)       # conjectural: a Virginia origin point
LOUISVILLE = (-85.759, 38.253)
CINCI = (-84.512, 39.103)

L_CHI = [DELTA, JACKSON, MEMPHIS, (-89.2, 37.0), (-88.3, 39.0), CHICAGO]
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

    st.step("roots", "Leaving the cotton South", "1916", """By 1910 more than nine in ten Black Americans still lived in the South, and in Mississippi they were the majority. The reasons for leaving ran together: Jim Crow segregation, convict leasing, lynching, exclusion from politics, the sharecropping system and cotton lost to boll weevil and flood. The pull came from the North, where war in Europe cut immigration from 1.2 million in 1914 to 300,000 the next year, and steel mills, railroads, packing plants and car factories were short of hands.""",
            date=when(1916, 1, end=(1916, 12)), camera={"center": [-88.0, 36.5], "zoom": 4.0},
            entities=[ent(*MS, role="largest Black-majority origin state", show=True), ent(*AL, role="origin state", show=True),
                      ent(*LA_ST, role="origin state", show=True)])
    st.state("delta", active=True, area=hull(DELTA, JACKSON, MEMPHIS, BIRM, km=60))
    st.put("gdelta", start=list(DELTA), at=list(DELTA))

    st.step("drive", "The Defender calls the Great Northern Drive", "May 1917", """The Chicago Defender, a Black newspaper, urged Southerners north, calling the North a promised land and printing job listings and train timetables, plus the names of churches that would help with housing. It named 15 May 1917 the Great Northern Drive, hoping for at least 110,000 arrivals in Chicago alone. Mississippians went there above all: in the first wave almost half of those leaving that state ended up in the city.""",
            date=when(1917, 5), camera={"center": [-88.5, 37.5], "zoom": 4.4},
            entities=[ent(*MS, role="origin of the Chicago stream", show=True), ent("Chicago", "Q1297", role="destination")])
    st.state("rchi", active=True, line=chain(L_CHI))
    st.state("chicago", active=True)
    st.state("delta", active=True)
    st.put("gdelta", at=list(CHICAGO), move="migrate", via=L_CHI[1:-1])
    conj(st)

    st.step("eaststl", "Riot in East St. Louis", "July 1917", """Northern jobs did not mean welcome. White workers resented Black newcomers in the factories, and the American Federation of Labor pushed for separation at work. In 1917 the East St. Louis riot, one of the bloodiest workplace riots of the era, killed somewhere between 40 and 200 Black residents and drove more than 6,000 from their homes. The NAACP answered with a Silent March in Harlem of over 10,000 men and women.""",
            date=when(1917, 7), camera={"center": [-82.0, 39.5], "zoom": 4.6},
            entities=[ent("St. Louis", "Q38022", role="riot in neighbouring East St. Louis"), ent("Harlem", "Q189074", role="Silent March")])
    st.state("stl", active=True, state="contested")
    st.state("harlem", active=True)
    st.note(STL, "East St. Louis riot: 40 to 200 killed", "death")

    st.step("east", "The Atlantic stream to Philadelphia and New York", "1917 – 1920s", """A second current ran along the East Coast. Migrants from Virginia tended to settle in Philadelphia, which with New York, Chicago, Detroit, Cleveland and Baltimore saw the largest early gains. Tens of thousands were recruited directly for industrial work, such as the Pennsylvania Railroad's expansion. Between 1910 and 1930 the Black population of the Northern states grew by about 40 percent through migration, and new neighbourhoods filled in the older cities.""",
            date=when(1917, 8, end=(1929, 12)), camera={"center": [-77.5, 39.5], "zoom": 5.0},
            entities=[ent("Philadelphia", "Q1345", role="Virginia migrants' destination"), ent("New York", "Q60", role="destination"),
                      ent(*SC, role="origin state", show=True)])
    st.state("reast", active=True, line=chain(L_EAST))
    st.state("phila", active=True)
    st.state("nyc", active=True)
    st.state("baltimore", active=True)
    st.put("geast", start=list(VIRGINIA), at=list(PHILA), move="migrate", via=[DC, BALTIMORE])
    conj(st)

    st.step("redsummer", "The Red Summer of 1919", "Summer – autumn 1919", """As soldiers came home in 1918 many found Black workers in their old jobs, often at lower pay. Through the late summer and autumn of 1919 violence between Black and white Americans swept Washington, Chicago, Omaha, Knoxville and Elaine, Arkansas. Chicago was the worst: 38 people died, 500 were injured and over a thousand lost their homes. The Red Summer showed how tense race relations were in the cities that Black Southerners had chosen.""",
            date=when(1919, 7, end=(1919, 10)), camera={"center": [-86.0, 40.5], "zoom": 4.4},
            entities=[ent("Chicago", "Q1297", role="deadliest riot"), ent("Washington, D.C.", "Q61", role="riot"),
                      ent("Memphis", "Q16563", role="nearest city to Elaine, Arkansas")])
    st.state("chicago", active=True, state="contested")
    st.state("dc", active=True, state="contested")
    st.state("omaha", active=True, state="contested")
    st.state("memphis", active=True)
    st.note(CHICAGO, "Chicago: 38 dead, 500 injured", "death")

    st.step("twenties", "A Black North takes shape", "1920s – 1930", """The pace of leaving, which began with 204,000 in the first decade of the century, quickened with the First World War and carried through the 1920s. By 1930 there were 1.3 million former Southerners living in other regions. Eight cities took two thirds of the first wave: New York and Chicago first, then Philadelphia, St. Louis, Detroit, Kansas City, Pittsburgh and Indianapolis. The Harlem Renaissance of the 1920s is described as the cultural result.""",
            date=when(1920, 1, end=(1930, 12)), camera={"center": [-84.0, 40.0], "zoom": 4.4},
            entities=[ent("Detroit", "Q12439", role="first-wave destination"), ent("Cleveland", "Q37320", role="first-wave destination"),
                      ent("Harlem", "Q189074", role="cultural centre")])
    st.state("firstwave", active=True, area=hull(CHICAGO, DETROIT, CLEVELAND, PITT, PHILA, NYC, STL, km=50))
    for c in ("detroit", "cleveland", "pitt", "stl", "kc", "indy", "harlem"):
        st.state(c, active=True)
    st.put("gala", start=list(BIRM), at=list(DETROIT), move="migrate", via=L_ALA[1:-1])
    conj(st)

    st.step("depression", "The Depression stops the trains", "1930s", """The Great Depression wiped out jobs in the northern industrial belt, hitting Black workers hardest, and migration fell sharply for a time. At the same time the mechanisation of farming was beginning to end the sharecropping that had held landless Black farmers on the land since the Civil War, which stored up pressure for the next wave. Those who still left in these years went mostly to the same cities, so the lines of the first wave stay on the map.""",
            date=when(1931, 1, end=(1939, 12)), camera={"center": [-86.0, 38.5], "zoom": 4.0},
            entities=[ent("Great Depression", "Q8698", role="halts the northward flow")])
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

    st.step("forties", "1.4 million in the 1940s", "1946 – 1949", """Postwar prosperity kept the flow going: about 1.4 million Black Southerners moved north or west in the 1940s. Chain migration steered them, with each newcomer following relatives and neighbours along established paths. The new arrivals crowded into urban districts because exclusionary housing policy kept Black families out of the growing suburbs: in the New York and northern New Jersey suburbs, fewer than 100 of 67,000 GI Bill mortgages went to non-whites.""",
            date=when(1946, 1, end=(1949, 12)), camera={"center": [-86.0, 39.0], "zoom": 4.2},
            entities=[ent(*AL, role="origin state", show=True), ent("Detroit", "Q12439", role="destination")])
    st.state("rala", active=True, line=chain(L_ALA))
    st.state("atlanta", active=True)
    st.hide("gwest")
    st.put("gala", start=list(BIRM), at=list(DETROIT), move="migrate", via=L_ALA[1:-1])
    conj(st)

    st.step("fifties", "1.1 million in the 1950s", "1950 – 1959", """Another 1.1 million left in the 1950s. Mississippi and Chicago remained joined by the oldest pattern, and the migrant streams kept swelling the Black populations of the Great Lakes cities. Racial violence in Chicago and Detroit, the sources note, returned in the 1940s and after, as housing and job discrimination fed new conflicts in Northern cities.""",
            date=when(1950, 1, end=(1959, 12)), camera={"center": [-88.0, 38.0], "zoom": 4.2},
            entities=[ent(*MS, role="origin state", show=True), ent("Chicago", "Q1297", role="destination")])
    st.state("rmiss2", active=True, line=chain(L_MISS2))
    st.state("chicago", active=True)
    st.put("gmiss2", start=list(JACKSON), at=list(CHICAGO), move="migrate", via=L_MISS2[1:-1])
    conj(st)

    st.step("sixties", "2.4 million in the 1960s and early 1970s", "1960 – 1970", """The last and largest decade-block saw about 2.4 million people leave, the 1960s and early 1970s together. The West went on gaining, with Los Angeles taking migrants from Louisiana as well as Texas. By then the migration had changed where Black Americans lived: just over half remained in the South, a little under half now lived in the North and West.""",
            date=when(1960, 1, end=(1970, 12)), camera={"center": [-102.0, 34.5], "zoom": 3.4},
            entities=[ent(*LA_ST, role="origin state", show=True), ent("Los Angeles", "Q65", role="destination")])
    st.state("rla", active=True, line=chain(L_LA))
    st.state("la", active=True)
    st.put("gla", start=list(NEWORL), at=list(LA), move="migrate", via=L_LA[1:-1])
    conj(st)

    st.step("end", "The movement ends", "1970 and after", """By the late 1970s deindustrialisation and the Rust Belt crisis had taken the work out of the northern cities, and the Great Migration came to an end. In total some six million Black Americans had left the rural South, moving into the largest cities of the day, where they built communities of lasting cultural and political weight. Later decades brought a reverse flow back to the South, outside this story.""",
            date=when(1970, 7, end=(1970, 12)), camera={"center": [-95.0, 38.0], "zoom": 3.4},
            entities=[ent("Chicago", "Q1297", role="chief destination"), ent("Detroit", "Q12439", role="destination")])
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
        city("memphis", MEMPHIS, "Memphis", name="Memphis", qid="Q16563"),
        city("la", LA, "Los Angeles", name="Los Angeles", qid="Q65", kind="port"),
        city("sf", SF, "San Francisco", name="San Francisco", qid="Q62", kind="port"),
        city("baltimore", BALTIMORE, "Baltimore"),
        city("omaha", OMAHA, "Omaha"),
        city("pitt", PITT, "Pittsburgh"),
        city("kc", KC, "Kansas City"),
        city("indy", INDY, "Indianapolis"),
        city("oakland", OAKLAND, "Oakland"),
        city("houston", HOUSTON, "Houston"),
        city("atlanta", ATLANTA, "Atlanta"),
        march("rchi", "Mississippi to Chicago", chain(L_CHI), route_kind="migration"),
        march("reast", "Virginia to Philadelphia and New York", chain(L_EAST), route_kind="migration"),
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
        title="The Great Migration of African Americans, 1916-1970", date_label="1916–1970", year=1916,
        period={"start": {"year": 1916}, "end": {"year": 1970}},
        camera={"center": [-92.0, 38.5], "zoom": 3.4},
        intro="Between 1910 and 1970 some six million Black Americans left the rural South for cities of the Northeast, Midwest and West. Pushed by segregation, lynching, sharecropping and failed cotton, and pulled by factory work that opened when European immigration collapsed, they moved along regional pairings: Mississippi to Chicago, Virginia to Philadelphia, Texas and Louisiana to California. Historians distinguish a first wave to about 1940 and a second from the mid-1940s. The story replays both, with the riots they met, the newspaper that urged them on and the Black urban populations they built, until the movement ran out in the 1970s.",
        outcome="Just over half of Black Americans still lived in the South by 1970, a little under half in the North and West; the movement faded in the late 1970s with deindustrialisation.",
        uncertainty="Every migration line and the three shaded areas are conjectural: the sources give origin-destination pairings and decade totals, not paths, and the origin points in Mississippi and Virginia are representative. Dates of waves are approximate, and the Wikipedia account dates the movement from 1910 while the story starts at 1916. East St. Louis is placed at St. Louis. The East St. Louis death toll is given only as a wide range of 40 to 200.",
        legend=[{"swatch": "#b45309", "label": "Migration stream (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Area of origin or settlement (approximate)", "style": "fill"}],
        sources=[{"title": "Great Migration (African American) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Great_Migration_(African_American)", "kind": "web"}],
        sides=[{"id": "m", "name": "Black migrants", "color": "#b45309"}],
        units=[{"id": "gdelta", "side": "m", "kind": "group", "label": "Mississippi migrants"},
               {"id": "gala", "side": "m", "kind": "group", "label": "Alabama migrants"},
               {"id": "geast", "side": "m", "kind": "group", "label": "Virginia migrants"},
               {"id": "gwest", "side": "m", "kind": "group", "label": "Texas migrants"},
               {"id": "gmiss2", "side": "m", "kind": "group", "label": "Mississippi migrants, 1950s"},
               {"id": "gla", "side": "m", "kind": "group", "label": "Louisiana migrants"}],
        features=features,
    )
