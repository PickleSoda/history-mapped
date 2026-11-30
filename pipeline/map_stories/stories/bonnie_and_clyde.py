"""Bonnie and Clyde, 1932-1934: the Barrow gang's robberies and flight across the central US (schema 3, campaign).
Sources: the Wikipedia article "Bonnie and Clyde", read through brief and research.
Anchors: towns from OSM/Wikidata points via places; the ambush spot south of Gibsland is conjectural.
Reconstructed: every route line (the gang's zigzags are joined town to town in the order the article gives)
and the circuit region. No trans-Pacific or antimeridian legs are involved."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

DALLAS = (-96.809, 32.779)
HILLSBORO = (-97.130, 32.011)
STRINGTOWN = (-96.053, 34.467)
SHERMAN = (-96.609, 33.640)
TEMPLE = (-97.343, 31.098)
JOPLIN = (-94.513, 37.084)
OKABENA = (-95.316, 43.739)
LUCERNE = (-86.403, 40.866)
RUSTON = (-92.639, 32.529)
WELLINGTON = (-100.214, 34.856)
FORT_SMITH = (-94.427, 35.388)
ALMA = (-94.222, 35.478)
PLATTE = (-94.780, 39.367)
DEXTER = (-94.228, 41.517)
PLATTVILLE = (-88.381, 41.532)
SOWERS = (-96.988, 32.829)
EASTHAM = (-95.632, 30.977)
GRAPEVINE = (-97.079, 32.934)
COMMERCE = (-94.877, 36.933)
GIBSLAND = (-93.053, 32.544)
AMBUSH = (-93.04, 32.50)   # conjectural: Highway 154 south of Gibsland

L1 = [DALLAS, HILLSBORO, DALLAS, STRINGTOWN, SHERMAN]
L2 = [SHERMAN, DALLAS, TEMPLE]
L3 = [TEMPLE, DALLAS, (-95.5, 36.0), JOPLIN]
L4 = [JOPLIN, (-93.5, 35.0), RUSTON, (-90.0, 37.0), LUCERNE, (-90.0, 42.5), OKABENA]   # Ruston late April, banks in May
L5 = [OKABENA, (-98.5, 39.0), WELLINGTON, (-97.5, 35.2), FORT_SMITH, ALMA]
L6 = [ALMA, (-94.6, 37.2), PLATTE]
L7 = [PLATTE, DEXTER]
L8 = [DEXTER, PLATTVILLE, (-92.0, 38.0), DALLAS, SOWERS]
L9 = [SOWERS, EASTHAM]
L10 = [EASTHAM, DALLAS, GRAPEVINE, COMMERCE]
L11 = [COMMERCE, (-93.0, 34.5), GIBSLAND, AMBUSH]

TX = ("Texas", "Q1439")
OK = ("Oklahoma", "Q1649")
AR = ("Arkansas", "Q1612")
CLYDE = ("Clyde Barrow", "Q3320282")
HAMER = ("Frank Hamer", "Q5487077")


def build() -> dict:
    st = Story()

    st.step("freed", "Out of Eastham, into Dallas", "February-April 1932",
            """Clyde Barrow was paroled from Eastham on February 2, 1932 and began robbing stores and gas stations with a fellow inmate, Ralph Fults, to raise money and guns for a raid on the Eastham prison farm. On April 19 Bonnie Parker and Fults were caught in a failed hardware-store burglary at Kaufman. Fults was convicted and never rejoined; Parker was held for a few months until a grand jury failed to indict her, and rejoined Barrow within weeks of her release. On April 30 Barrow drove the getaway car in a robbery at Hillsboro, where the storekeeper J. N. Bucher was shot dead. Barrow's family lived in the West Dallas slum, and family visits would shape the gang's movements.""",
            date=when(1932, 2, end=(1932, 4)), camera={"center": [-96.8, 32.6], "zoom": 6.4},
            entities=[ent(*CLYDE, role="gang leader"), ent(*TX, role="home ground", show=True)])
    st.state("route", active=True, line=chain([DALLAS, HILLSBORO]))
    st.state("dallas", active=True)
    st.state("hillsboro", active=True)
    st.put("gang", start=list(DALLAS), at=list(HILLSBORO), move="march", via=[(-97.0, 32.4)])
    conj(st)

    st.step("stringtown", "First officer killed", "August-October 1932",
            """On August 5 Barrow, Raymond Hamilton and Ross Dyer were drinking at a country dance at Stringtown, Oklahoma, when the sheriff and a deputy approached them. Barrow and Hamilton opened fire, killing Deputy Eugene Moore and gravely wounding Sheriff C. G. Maxwell. Moore was the first of the nine officers the gang would eventually kill. On October 11 a storekeeper named Howard Hall was killed in a robbery at Sherman, Texas, a crime some historians doubt the gang committed. Most of the gang's raids were small hold-ups of shops and filling stations.""",
            date=when(1932, 8, end=(1932, 10)), camera={"center": [-96.6, 33.6], "zoom": 6.4},
            entities=[ent(*OK, role="Stringtown killing", show=True), ent(*TX, show=True)])
    st.state("route", line=chain(L1))
    st.state("stringtown", active=True)
    st.state("sherman", active=True)
    st.put("gang", at=list(SHERMAN), move="march", via=[DALLAS, STRINGTOWN])
    conj(st)

    st.step("christmas", "A teenager joins", "December 1932-January 1933",
            """W. D. Jones, a boyhood friend of the Barrow family, joined Parker and Barrow on Christmas Eve 1932, aged sixteen, and the three left Dallas that night. The next day Jones and Barrow killed Doyle Johnson while stealing his car at Temple, Texas. On January 6, 1933, Barrow killed Tarrant County Deputy Malcolm Davis when Parker, Jones and he wandered into a police trap set for another criminal. By then the gang had murdered five people since April.""",
            date=when(1932, 12, end=(1933, 1)), camera={"center": [-96.9, 32.1], "zoom": 6.4},
            entities=[ent(*CLYDE, role="gang leader"), ent(*TX, show=True)])
    st.state("route", line=chain(L1, L2))
    st.state("temple", active=True)
    st.put("gang", at=list(TEMPLE), move="march", via=[DALLAS])
    conj(st)

    st.step("joplin", "Shootout at Joplin", "March-April 1933",
            """Clyde's brother Buck was pardoned on March 22, 1933, and he and his wife Blanche joined the gang in a rented apartment in Joplin, Missouri. Noisy card games and a BAR fired by accident drew a neighbour's suspicion. On April 13 five officers came to the address expecting bootleggers. The gang opened fire, killing Detective Harry McGinnis and fatally wounding Constable J. W. Harryman, and escaped, leaving behind weapons, a poem and undeveloped film. Newspapers printed the photographs, including Parker with a cigar, and the gang became front-page news across the country.""",
            date=when(1933, 3, end=(1933, 4)), camera={"center": [-95.5, 35.5], "zoom": 5.2},
            entities=[ent("Missouri", "Q1581", role="Joplin shootout", show=True), ent(*CLYDE, role="gang leader")])
    st.state("route", line=chain(L1, L2, L3))
    st.state("joplin", active=True, state="contested")
    st.put("gang", at=list(JOPLIN), move="march", via=[DALLAS, (-95.5, 36.0)])
    conj(st)

    st.step("midwest", "South to Louisiana, north to Minnesota", "April-May 1933",
            """The gang ranged from Texas as far north as Minnesota over the next three months. In late April, at Ruston, Louisiana, they kidnapped Dillard Darby and Sophia Stone while stealing Darby's car, one of several kidnappings of officers and victims whom they usually released far from home, sometimes with money for the journey. Jones drove off in that car and stayed away until June 8. In May the others tried to rob a bank at Lucerne, Indiana, and robbed the bank at Okabena, Minnesota. Life on the road meant campfire cooking, cold-stream baths and bickering in a crowded car. The line between the towns is a reconstruction.""",
            date=when(1933, 4, end=(1933, 5)), camera={"center": [-91.5, 38.5], "zoom": 4.0},
            entities=[ent(*CLYDE, role="gang leader")])
    st.state("route", line=chain(L1, L2, L3, L4))
    st.state("okabena", active=True)
    st.state("lucerne", active=True)
    st.state("ruston", active=True)
    st.put("gang", at=list(OKABENA), move="march", via=L4[1:-1])
    conj(st)

    st.step("wellington", "The Wellington crash", "June 1933",
            """On June 10, 1933 Barrow missed the warning signs at a bridge under construction near Wellington, Texas, and the car left the road into a ravine. Parker's right leg was burned so badly that she could barely walk afterwards; sources disagree whether a gasoline fire or battery acid caused it. The gang took help from a farm family, kidnapped a sheriff and a marshal and left them handcuffed to a tree near Erick, Oklahoma, then met Buck and Blanche at a tourist court near Fort Smith, Arkansas. Buck and Jones killed Town Marshal Henry Humphrey at Alma, forcing a hasty flight.""",
            date=when(1933, 6), camera={"center": [-97.0, 34.6], "zoom": 5.4},
            entities=[ent(*AR, role="Fort Smith and Alma", show=True), ent(*TX, show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("wellington", active=True)
    st.state("fortsmith", active=True)
    st.state("alma", active=True)
    st.put("gang", at=list(ALMA), move="march", via=[(-98.5, 39.0), WELLINGTON, (-97.5, 35.2), FORT_SMITH])
    conj(st)

    st.step("platte", "Red Crown Tourist Court", "July 1933",
            """In July the gang rented two cabins at the Red Crown Tourist Court near Platte City, Missouri, close to a tavern popular with Highway Patrolmen. Taped-over windows, meals paid for in coins and Blanche's riding breeches drew attention, and a druggist reported the purchase of bandages and atropine sulfate for Parker's leg. At 11 p.m. on July 20 Sheriff Holt Coffey led officers with Thompson guns against the cabins. Barrow's stolen BAR outgunned them, and the gang escaped when a bullet disabled the armored car's horn and officers took the noise for a cease-fire signal. Buck had a terrible head wound.""",
            date=when(1933, 7, end=(1933, 7)), camera={"center": [-94.6, 38.0], "zoom": 5.6},
            entities=[ent("Holt Coffey", "Q5884536", role="sheriff who led the raid"), ent(*CLYDE, role="gang leader")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6))
    st.state("platte", active=True, state="contested")
    st.put("gang", at=list(PLATTE), move="march", via=[(-94.6, 37.2)])
    conj(st)

    st.step("dexter", "Dexfield Park", "24 July 1933",
            """Four days later the gang camped at Dexfield Park, an abandoned amusement park near Dexter, Iowa. Buck was semiconscious and Barrow and Jones dug a grave for him. Residents noticed the bloody bandages, and police and about a hundred onlookers surrounded the camp. In the gunfire Barrow, Parker and Jones escaped on foot, while Buck, shot in the back, and Blanche were captured. Buck died five days later of his head wound and pneumonia after surgery at Perry. Of the five who had checked into the Red Crown, only Barrow, Parker and Jones were still free.""",
            date=when(1933, 7, end=(1933, 7)), camera={"center": [-94.3, 40.5], "zoom": 6.0},
            entities=[ent(*CLYDE, role="gang leader")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7))
    st.state("dexter", active=True, state="contested")
    st.put("gang", at=list(DEXTER), move="march", via=[(-94.7, 40.0)])
    conj(st)

    st.step("circuit", "A six-week run, then Dallas", "August-November 1933",
            """For six weeks the remaining three ranged far afield, west to Colorado, north to Minnesota and southeast to Mississippi, still committing armed robberies. On August 20 Barrow and Jones raided an armory at Plattville, Illinois, taking three BARs and much ammunition. In early September they risked a run to Dallas to see their families, and Jones left them, was arrested in Houston on November 16. On November 22 Barrow and Parker drove into a trap near Sowers, Texas, set by Sheriff Smoot Schmid, and a BAR bullet struck both of them in the legs before they escaped. Six days later Dallas indicted them for Deputy Davis's death.""",
            date=when(1933, 8, end=(1933, 11)), camera={"center": [-92.5, 36.0], "zoom": 4.2},
            entities=[ent(*TX, show=True), ent(*CLYDE, role="gang leader")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8))
    st.state("plattville", active=True)
    st.state("sowers", active=True, state="contested")
    st.put("gang", at=list(SOWERS), move="march", via=[PLATTVILLE, (-92.0, 38.0), DALLAS])
    conj(st)
    region_area = hull(DALLAS, JOPLIN, FORT_SMITH, WELLINGTON, TEMPLE, RUSTON, km=90)
    st.state("homerange", active=True, area=region_area)

    st.step("eastham", "The Eastham breakout", "16 January 1934",
            """On January 16, 1934 Barrow arranged the escape of Raymond Hamilton, Henry Methvin and others from the Eastham prison farm, the raid he had planned since 1932. Gang member Joe Palmer shot Major Joe Crowson, who died days later. The raid brought Texas bad publicity, and the attack on a guard brought the full power of state and federal authorities onto the trail. Prison chief Lee Simmons reportedly vowed to Crowson that everyone involved would be hunted down. Texas then recruited retired Ranger Frank Hamer, who from February 10 trailed Barrow and Parker a town or two behind.""",
            date=when(1934, 1, end=(1934, 2)), camera={"center": [-96.2, 31.8], "zoom": 6.0},
            entities=[ent(*HAMER, role="hired to hunt the gang"), ent(*TX, show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9))
    st.state("eastham", active=True, state="contested")
    st.put("gang", at=list(EASTHAM), move="march", via=[(-96.5, 31.5)])
    st.put("posse", start=list(DALLAS), at=list(DALLAS))
    conj(st)

    st.step("grapevine", "Grapevine and Commerce", "April 1934",
            """On Easter Sunday, April 1, 1934, two motorcycle patrolmen, H. D. Murphy and Edward Wheeler, stopped near Grapevine, Texas, and were shot dead; Barrow and either Methvin or Parker fired, and accounts differ. A farmer's lurid story that Parker had laughed was later discredited but the press ran it, and rewards were posted. Five days later Barrow and Methvin killed Constable Cal Campbell near Commerce, Oklahoma, and kidnapped Chief Percy Boyd, who was freed in Kansas with a message from Parker that she did not smoke cigars.""",
            date=when(1934, 4), camera={"center": [-96.0, 34.5], "zoom": 5.4},
            entities=[ent(*TX, show=True), ent(*OK, show=True), ent(*CLYDE, role="gang leader")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10))
    st.state("grapevine", active=True)
    st.state("commerce", active=True)
    st.put("gang", at=list(COMMERCE), move="march", via=[DALLAS, GRAPEVINE, (-95.8, 35.5)])
    st.put("posse", at=list(GRAPEVINE))
    conj(st)

    st.step("ambush", "The ambush on Highway 154", "21-23 May 1934",
            """Hamer had charted the gang's looping route along the edges of several states, which let them dodge officers who could not cross state lines, and predicted visits to families. A posse of six, Texans Hamer, Ted Hinton, Bob Alcorn and Maney Gault and Louisianans Henderson Jordan and Prentiss Oakley, set up on Highway 154 south of Gibsland, Louisiana, after learning they would visit Methvin's father. About 9:15 a.m. on May 23 the Ford approached, slowed beside Methvin's truck, and the lawmen fired about 130 rounds. Oakley's first bullet killed Barrow instantly; Hinton said he heard Parker scream. Crowds seized souvenirs from the car and bodies.""",
            date=when(1934, 5, end=(1934, 5)), camera={"center": [-93.5, 33.0], "zoom": 5.8},
            entities=[ent(*HAMER, role="posse leader"), ent("Louisiana", "Q1588", role="ambush site", show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11))
    st.state("ambush", active=True, state="destroyed")
    st.state("gibsland", active=True)
    st.put("gang", at=list(AMBUSH), move="march", via=[(-93.0, 34.5)])
    st.put("posse", at=list(AMBUSH), move="march", via=[(-95.0, 32.8)])
    conj(st)

    features = [
        city("dallas", DALLAS, "Dallas", name="Dallas", qid="Q16557", kind="city"),
        city("hillsboro", HILLSBORO, "Hillsboro", name="Hillsboro", kind="town"),
        city("stringtown", STRINGTOWN, "Stringtown", name="Stringtown", kind="town"),
        city("sherman", SHERMAN, "Sherman", name="Sherman", kind="town"),
        city("temple", TEMPLE, "Temple", name="Temple", kind="town"),
        city("joplin", JOPLIN, "Joplin", name="Joplin", kind="city"),
        city("okabena", OKABENA, "Okabena", name="Okabena", kind="village"),
        city("lucerne", LUCERNE, "Lucerne", name="Lucerne", kind="village"),
        city("ruston", RUSTON, "Ruston", name="Ruston", qid="Q2271328", kind="town"),
        city("wellington", WELLINGTON, "Wellington", name="Wellington", kind="town"),
        city("fortsmith", FORT_SMITH, "Fort Smith", name="Fort Smith", kind="city"),
        city("alma", ALMA, "Alma", name="Alma", kind="town"),
        city("platte", PLATTE, "Platte City", name="Platte City", kind="town"),
        city("dexter", DEXTER, "Dexter", name="Dexter", kind="town"),
        city("plattville", PLATTVILLE, "Plattville", name="Plattville", kind="village"),
        city("sowers", SOWERS, "Sowers", name="Sowers", kind="village"),
        city("eastham", EASTHAM, "Eastham prison farm", name="Eastham Unit", kind="site"),
        city("grapevine", GRAPEVINE, "Grapevine", name="Grapevine", kind="town"),
        city("commerce", COMMERCE, "Commerce", name="Commerce", kind="town"),
        city("gibsland", GIBSLAND, "Gibsland", name="Gibsland", kind="village"),
        site("ambush", AMBUSH, "Ambush site, 23 May 1934", "Highway 154 ambush", None, conjectural=True),
        march("route", "The gang's route, 1932-34 (reconstructed)", chain(L1), route_kind="campaign"),
        region("homerange", "spread", "The gang's home range", hull(DALLAS, JOPLIN, FORT_SMITH, km=60), side="gang"),
    ]
    return st.doc(
        schema=3, slug="bonnie-and-clyde", kind="campaign",
        entity={"name": "Clyde Barrow", "wikidata": "Q3320282"},
        title="Bonnie and Clyde", date_label="1932-1934", year=1932,
        period={"start": {"year": 1932, "month": 2}, "end": {"year": 1934, "month": 5}},
        camera={"center": [-95.0, 36.0], "zoom": 4.4},
        intro="""Between 1932 and 1934 Clyde Barrow, Bonnie Parker and a shifting gang of relatives and friends roamed the central United States in stolen cars, robbing small stores, filling stations and a few banks during the Great Depression. They are believed to have killed at least nine law officers and three civilians. They ranged from Texas as far north as Minnesota, skirting the edges of states so that officers could not follow them across state lines, and their movements centred on visits to their families around Dallas. Newspaper photographs after the Joplin shootout made them famous. This story follows their flight step by step until a posse led by the former Ranger Frank Hamer ambushed them in Louisiana on 23 May 1934.""",
        outcome="Barrow and Parker were killed on Louisiana Highway 154 on May 23, 1934, ending the gang's run.",
        uncertainty="""Every route line is a reconstruction that joins the named towns in their recorded order; no road paths are recorded. The gang's home range is an approximate outline around named towns. The ambush point south of Gibsland is approximate. Sources disagree on whether Parker or Methvin fired at Grapevine, on the cause of Parker's leg burns, on whether the Sherman killing was theirs, and on whether the posse waited one or two days. The start of Hamer's pursuit is dated both to February 10, 1934, when he began shadowing Barrow and Parker, and to February 12, when he began tracking the gang. Dates of the August-November 1933 wandering are loose.""",
        legend=[{"swatch": "#b91c1c", "label": "Gang's route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Home range", "style": "fill"}],
        sources=[{"title": "Bonnie and Clyde - Wikipedia", "url": "https://en.wikipedia.org/wiki/Bonnie_and_Clyde", "kind": "web"}],
        sides=[{"id": "gang", "name": "Barrow gang", "color": "#b91c1c"},
               {"id": "law", "name": "Law enforcement", "color": "#1d4ed8"}],
        units=[{"id": "gang", "side": "gang", "kind": "group", "label": "Barrow gang"},
               {"id": "posse", "side": "law", "kind": "group", "label": "Hamer's posse"}],
        features=features,
    )
