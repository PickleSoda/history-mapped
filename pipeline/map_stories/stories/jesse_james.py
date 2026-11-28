"""Jesse James and the James-Younger Gang, 1866-1882 - map story builder (schema 3, campaign).
Sources: the Wikipedia article on Jesse James, read through `brief` and `research`.
Anchors: town points from OSM/Wikidata administrative centres (places tool); Glendale (Independence area) is conjectural.
Reconstructed: every riding route (the sources name places, not roads) and the regions."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

KEARNEY = (-94.362, 39.373)
LIBERTY = (-94.419, 39.246)
LEXINGTON = (-93.883, 39.185)
RICHMOND = (-93.977, 39.279)
GALLATIN = (-93.962, 39.915)
RUSSELLVILLE = (-86.887, 36.845)
ADAIR = (-94.644, 41.501)
NORTHFIELD = (-93.161, 44.458)
GLENDALE = (-94.382, 39.066)   # conjectural: several Glendales match; the robbery was at today's Independence
ST_JOSEPH = (-94.847, 39.769)
NASHVILLE = (-86.774, 36.162)
KILLEN = (-87.538, 34.863)
FAYETTE = (-91.061, 31.712)
WASHINGTON = (-91.299, 31.579)
STLOUIS = (-90.2, 38.63)

SEG_MO = [KEARNEY, LIBERTY]
SEG_LEX = [LIBERTY, (-94.1, 39.2), LEXINGTON]
SEG_RICH = [LEXINGTON, RICHMOND]
SEG_GAL = [RICHMOND, (-94.0, 39.6), GALLATIN]
SEG_KY = [KEARNEY, (-92.3, 38.9), STLOUIS, (-88.0, 37.5), RUSSELLVILLE]
SEG_IA = [KEARNEY, (-94.8, 40.4), (-94.7, 41.0), ADAIR]
SEG_MN = [KEARNEY, (-94.0, 40.8), (-93.7, 41.9), (-93.4, 43.1), NORTHFIELD]
SEG_BACK = [NORTHFIELD, (-94.3, 43.4), (-94.6, 41.9), (-94.6, 40.5), KEARNEY]
SEG_TN = [KEARNEY, (-92.3, 38.9), STLOUIS, (-88.5, 37.0), NASHVILLE]
SEG_AL = [NASHVILLE, (-87.2, 35.5), KILLEN]
SEG_MS = [KILLEN, (-89.5, 33.5), WASHINGTON, FAYETTE]
SEG_HOME = [FAYETTE, (-89.5, 34.5), (-91.5, 36.5), (-93.5, 38.5), ST_JOSEPH]

MO = ("Missouri", "Q1581")
TN = ("Tennessee", "Q1509")
MS = ("Mississippi", "Q1494")
JJ = ("Jesse James", "Q213626")
FRANK = ("Frank James", "Q711243")
FORD = ("Robert Ford", "Q918943")
GOV = ("Thomas T. Crittenden", "Q183059")
CLEM = ("Archie Clement", "Q4786652")


def build() -> dict:
    st = Story()

    st.step("liberty", "A bank in Liberty", "February 1866", """The war was over, but Missouri was not at peace. In Clay County, a band of former bushwhackers under Archie Clement stayed together and harassed the Republican authorities. On 13 February 1866 armed men took the Clay County Savings Association in Liberty, widely called the first daylight armed bank robbery in the United States in peacetime, and shot a student dead in the street. Whether Frank and Jesse James rode in it is unknown: Jesse was recovering from a chest wound at Harlem, and later admirers simply credited the brothers.""",
            date=when(1866, 2), camera={"center": [-93.9, 39.4], "zoom": 7.0},
            entities=[ent(*MO, role="state still split by the war", show=True), ent(*CLEM, role="bushwhacker leader"), ent(*JJ, role="outlaw")])
    st.state("liberty", active=True, state="captured", by="outlaws")
    st.state("kearney", active=True)
    st.state("core", active=True, area=hull(KEARNEY, LIBERTY, LEXINGTON, RICHMOND, GALLATIN, km=20))
    st.state("trailmo", active=True, line=chain(SEG_MO))
    st.put("gang", start=list(KEARNEY), at=list(LIBERTY), move="march")
    conj(st)
    st.note(offset(LIBERTY, east=-30_000, north=40_000), "Liberty bank robbed, 13 Feb 1866", "event")

    st.step("lexington", "Clement's end at Lexington", "Late 1866", """Violence in the state kept rising, and the governor sent militia into Johnson County against the guerrillas. Clement carried the provocation to Lexington, which his men occupied on election day in 1866. Soon afterwards state militia shot him dead; the exact date is not given here. Jesse wrote bitterly about it a decade later. With Clement gone, the survivors drifted into small robberies, and the James brothers emerge from the record as the best known of them.""",
            date=when(1866, 11, end=(1866, 12)),
            entities=[ent(*MO, role="militia against the guerrillas", show=True), ent(*CLEM, role="killed by militia")])
    st.state("lexington", active=True, state="contested")
    st.state("trailmo", line=chain(SEG_MO, SEG_LEX))
    st.put("gang", at=list(LEXINGTON), move="march", via=[(-94.1, 39.2)])
    conj(st)

    st.step("richmond", "Killing in Richmond", "May 1867", """On 23 May 1867 the survivors of Clement's gang robbed a bank in Richmond, Missouri, and killed the mayor and two other men. Their numbers were shrinking through arrests, gunfights and lynchings. Whether Jesse or Frank was among the robbers is uncertain, although an eyewitness who knew them told a newspaper seven years afterwards that he recognised both. Most of the banks hit in these years were small and local, and the robberies cost the very neighbours the raiders claimed to defend.""",
            date=when(1867, 5), entities=[ent(*MO, show=True)])
    st.state("richmond", active=True, state="captured", by="outlaws")
    st.state("trailmo", line=chain(SEG_MO, SEG_LEX, SEG_RICH))
    st.put("gang", at=list(RICHMOND), move="march")
    conj(st)

    st.step("russellville", "Out of state: Russellville", "1868", """In 1868 the brothers allegedly joined Cole Younger in robbing a bank in Russellville, Kentucky. It was the first raid outside Missouri attributed to them, and the first sign of the loose alliance with the Younger family that would become the James-Younger Gang. The source gives only the year and says 'allegedly', so the ride from Clay County, which must have crossed the Mississippi near St. Louis, is a plain reconstruction.""",
            date=when(1868), camera={"center": [-90.5, 38.2], "zoom": 5.3},
            entities=[ent(*MO, show=True)])
    st.state("russellville", active=True, state="captured", by="outlaws")
    st.state("trailky", active=True, line=chain(SEG_KY))
    st.put("gang", start=list(RICHMOND), at=list(RUSSELLVILLE), move="march", via=SEG_KY[1:-1])
    conj(st)

    st.step("gallatin", "Gallatin and the outlaw's name", "7 December 1869", """Jesse's name reached the newspapers on 7 December 1869, when he and most likely Frank robbed the Daviess County Savings Association in Gallatin. The haul was small. Jesse is believed to have shot the cashier, John Sheets, mistaking him for the militia officer who had killed Bloody Bill Anderson. Their escape through the middle of a posse made the papers, and the governor set a reward. Editor John Newman Edwards then began printing Jesse's letters, turning a killer into a symbol of Confederate defiance.""",
            date=when(1869, 12), camera={"center": [-93.8, 39.5], "zoom": 7.0},
            entities=[ent(*MO, role="set a reward", show=True), ent(*JJ, role="named an outlaw")])
    st.state("gallatin", active=True, state="captured", by="outlaws")
    st.state("trailmo", line=chain(SEG_MO, SEG_LEX, SEG_RICH, SEG_GAL))
    st.put("gang", start=list(RUSSELLVILLE), at=list(GALLATIN), move="march", via=[STLOUIS, (-92.3, 39.2)])
    conj(st)

    st.step("adair", "The first train: Adair", "21 July 1873", """By now the brothers rode with the Younger brothers John, Jim and Bob, Clell Miller and other ex-Confederates: the James-Younger Gang. On 21 July 1873 they derailed a Rock Island Line train west of Adair, Iowa, and took about three thousand dollars, wearing Ku Klux Klan masks. Former rebels often cast the railroads as symbols of a threatening central power. Later train robberies were gentler: the gang took the express safe and held up passengers only twice. Edwards used that restraint to paint Jesse as a Robin Hood, though nothing shows the money was shared outside the gang.""",
            date=when(1873, 7), camera={"center": [-93.5, 40.6], "zoom": 5.6},
            entities=[ent(*JJ, role="gang figurehead"), ent(*FRANK, role="brother")])
    st.state("adair", active=True, state="captured", by="outlaws")
    st.state("trailia", active=True, line=chain(SEG_IA))
    st.put("gang", start=list(GALLATIN), at=list(ADAIR), move="march", via=SEG_IA[1:-1])
    conj(st)

    st.step("pinkerton", "The Pinkertons and the farm", "1874 - January 1875", """In 1874 the Adams Express Company hired the Pinkerton agency. Missouri's ex-Confederates sheltered the gang, so the detectives fared badly: one infiltrator was found dead, and a second pair clashed with the Youngers on 17 March 1874, leaving agent Lull and John Younger dead. Allan Pinkerton made it a personal vendetta. On the night of 25 January 1875 his men threw an incendiary into the James family house, killing Jesse's young half-brother Archie and blowing off their mother's arm. Public anger was fierce, and the legislature came close to praising the outlaws.""",
            date=when(1874, 3, end=(1875, 4)), camera={"center": [-94.2, 39.4], "zoom": 8.0},
            entities=[ent(*MO, role="legislature narrowly refused amnesty", show=True), ent(*JJ, role="target of the hunt")])
    st.state("farm", active=True, state="burning")
    st.put("gang", start=list(ADAIR), at=list(KEARNEY), move="march", via=[(-94.7, 41.0), (-94.8, 40.4)])
    conj(st)
    st.put("posse", start=list(LIBERTY), at=[-94.30, 39.40], move="march")
    conj(st)

    st.step("northfield", "Disaster at Northfield", "7 September 1876", """On 7 September 1876 eight men tried the First National Bank of Northfield, Minnesota, a bank the Youngers linked to Republican leaders of Reconstruction. Three entered, two guarded the door and three waited near the bridge. Acting cashier Joseph Heywood refused to open the safe and was shot dead; townspeople took cover and fired back, killing two of the bandits and wounding the rest. A bystander, Nicholas Gustafson, also died. Who fired the shot at Heywood has never been settled.""",
            date=when(1876, 9), camera={"center": [-93.9, 42.8], "zoom": 4.9},
            entities=[ent(*JJ, role="gang leader"), ent(*FRANK, role="gang member")])
    st.state("northfield", active=True, state="contested")
    st.state("trailmn", active=True, line=chain(SEG_MN))
    st.hide("posse")
    st.put("gang", start=list(KEARNEY), at=list(NORTHFIELD), move="march", via=SEG_MN[1:-1])
    conj(st)
    st.put("posse", at=offset(NORTHFIELD, east=-8_000, north=-2_000))

    st.step("flight", "The manhunt and the break-up", "September 1876", """A manhunt closed in across southern Minnesota, and the sources say the gang is believed to have burned fourteen Rice County mills in the aftermath. The brothers split from the rest and slipped back to Missouri. Militia caught up with the Youngers and one more man; Charlie Pitts died in a gunfight and the Youngers were taken prisoner. Only Frank and Jesse remained free. The James-Younger Gang, as a force, was finished. The brothers' line of retreat is reconstructed, since the source gives only the outcome.""",
            date=when(1876, 9, end=(1876, 10)),
            entities=[ent(*JJ, role="escaped"), ent(*FRANK, role="escaped")])
    st.state("trailmn", line=chain(SEG_MN, SEG_BACK))
    st.state("northfield", state="held")
    st.put("gang", at=list(KEARNEY), move="march", via=SEG_BACK[1:-1])
    conj(st)
    st.put("youngers", start=list(NORTHFIELD), at=offset(NORTHFIELD, east=-60_000, north=-50_000), move="march")
    conj(st)
    st.hide("posse")

    st.step("nashville", "Hiding as Howard and Woodson", "Late 1876 - 1879", """Later in 1876 Jesse and Frank surfaced near Nashville, Tennessee, living as Thomas Howard and B. J. Woodson. Frank seemed to settle into a quiet life, but Jesse stayed restless. Over the next years Tennessee became their home base, until local authorities grew suspicious and the brothers returned to Missouri in 1881. The route south is conjectural, and the source does not give the dates of the move.""",
            date=when(1876, 11, end=(1879, 9)), camera={"center": [-91.0, 37.5], "zoom": 5.2},
            entities=[ent(*TN, role="hiding place", show=True), ent(*JJ, role="as Thomas Howard"), ent(*FRANK, role="as B. J. Woodson")])
    st.state("nashville", active=True)
    st.state("trailtn", active=True, line=chain(SEG_TN))
    st.hide("youngers")
    st.put("gang", start=list(KEARNEY), at=list(NASHVILLE), move="march", via=SEG_TN[1:-1])
    conj(st)

    st.step("glendale", "A new gang at Glendale", "8 October 1879", """In 1879 Jesse recruited a new gang and went back to crime. On 8 October they held up a train at Glendale, Missouri, today part of Independence. Unlike the old guerrillas, the recruits were not battle-hardened; they soon turned on one another or were captured. Jesse grew suspicious, scared one man away, and some believe he killed another. The Glendale point is a best guess, because several places carry the name and the article does not give coordinates.""",
            date=when(1879, 10), camera={"center": [-90.5, 37.5], "zoom": 5.2},
            entities=[ent(*MO, show=True), ent(*JJ, role="leader of a new gang")])
    st.state("glendale", active=True, state="captured", by="outlaws")
    st.state("trailtn", line=chain(SEG_TN, [NASHVILLE, (-88.5, 37.0), STLOUIS, GLENDALE]))
    st.put("gang", start=list(NASHVILLE), at=list(GLENDALE), move="march", via=[(-88.5, 37.0), STLOUIS])
    conj(st)

    st.step("south", "Alabama and Mississippi", "1879 - 1881", """The Glendale hold-up opened a spree: the federal paymaster of a canal project was robbed at Killen, Alabama, and two more trains were held up. In 1879 the gang also robbed stores at Washington and Fayette in far western Mississippi and sheltered in abandoned cabins on a plantation near St. Joseph, Louisiana. A posse attacked there, killing two outlaws, though the rest got away. The scattered dates are as the source gives them, so this step spans the later robberies as one move south.""",
            date=when(1879, 10, end=(1881, 6)), camera={"center": [-89.5, 34.5], "zoom": 4.9},
            entities=[ent(*MS, role="stores robbed", show=True), ent(*TN, show=True)])
    st.state("killen", active=True, state="captured", by="outlaws")
    st.state("fayette", active=True, state="captured", by="outlaws")
    st.state("washington", active=True, state="captured", by="outlaws")
    st.state("trailsouth", active=True, line=chain(SEG_AL, SEG_MS))
    st.put("gang", start=list(GLENDALE), at=list(FAYETTE), move="march", via=[NASHVILLE, KILLEN, WASHINGTON])
    conj(st)
    st.put("posse", start=offset(FAYETTE, east=-30_000, north=-40_000), at=offset(FAYETTE, east=-20_000, north=-35_000), move="march")

    st.step("stjoseph", "Home to St. Joseph", "November 1881", """By 1881 the Tennessee authorities were growing suspicious, and the brothers went back to Missouri, where they felt safer. In November Jesse moved his family to St. Joseph, not far from where he had been born. Frank went east to settle in Virginia. Both meant to give up crime, and the gang was now just the two of them. For Jesse, who trusted few men by then, that left an opening for anyone he let into the house.""",
            date=when(1881, 11), camera={"center": [-92.0, 36.0], "zoom": 4.9},
            entities=[ent(*MO, show=True), ent(*JJ, role="moved his family")])
    st.state("stjoseph", active=True)
    st.state("trailsouth", line=chain(SEG_AL, SEG_MS, SEG_HOME))
    st.hide("posse")
    st.put("gang", at=list(ST_JOSEPH), move="march", via=SEG_HOME[1:-1])
    conj(st)

    st.step("death", "Killed by Robert Ford", "3 April 1882", """With his gang nearly gone, Jesse trusted only Charley and Robert Ford, who lived with his family. Robert had already bargained with Governor Crittenden, who had turned to the railroads and express companies for a bounty of five thousand dollars on each brother. On 3 April 1882, as Jesse stood on a chair to straighten a picture, Robert shot him in the back of the head. The Fords were sentenced to hang and pardoned the same day, which hinted that the governor knew a killing was planned. Jesse's death became a national sensation.""",
            date=when(1882, 4), camera={"center": [-94.5, 39.6], "zoom": 7.0},
            entities=[ent(*GOV, role="offered the bounty", show=False), ent(*FORD, role="killed Jesse James"), ent(*MO, role="state", show=True)])
    st.state("stjoseph", state="held")
    st.put("gang", state="killed")
    st.state("range", active=True, area=hull(NORTHFIELD, ADAIR, RUSSELLVILLE, KILLEN, FAYETTE, ST_JOSEPH, km=40))

    features = [
        city("liberty", LIBERTY, "Liberty", name="Liberty, Missouri", kind="town"),
        city("kearney", KEARNEY, "Kearney", name="Kearney, Missouri", kind="town"),
        city("lexington", LEXINGTON, "Lexington", name="Lexington, Missouri", kind="town"),
        city("richmond", RICHMOND, "Richmond", name="Richmond, Missouri", kind="town"),
        city("russellville", RUSSELLVILLE, "Russellville", name="Russellville, Kentucky", kind="town"),
        city("gallatin", GALLATIN, "Gallatin", name="Gallatin, Missouri", kind="town"),
        city("adair", ADAIR, "Adair", name="Adair, Iowa", kind="town"),
        city("northfield", NORTHFIELD, "Northfield", name="Northfield, Minnesota", kind="town"),
        city("nashville", NASHVILLE, "Nashville", name="Nashville, Tennessee", kind="city"),
        city("glendale", GLENDALE, "Glendale (Independence)", name="Glendale, Missouri", kind="town"),
        city("killen", KILLEN, "Killen", name="Killen, Alabama", kind="town"),
        city("washington", WASHINGTON, "Washington", name="Washington, Mississippi", kind="village"),
        city("fayette", FAYETTE, "Fayette", name="Fayette, Mississippi", kind="town"),
        city("stjoseph", ST_JOSEPH, "St. Joseph", name="St. Joseph, Missouri", kind="city"),
        city("farm", offset(KEARNEY, east=-3_000, north=3_000), "James family farm", name="James-Samuel farm", kind="farm"),
        march("trailmo", "Missouri raids, 1866-69", chain(SEG_MO, SEG_LEX, SEG_RICH, SEG_GAL), route_kind="campaign"),
        march("trailky", "Ride to Kentucky, 1868", chain(SEG_KY), route_kind="campaign"),
        march("trailia", "Ride to Iowa, 1873", chain(SEG_IA), route_kind="campaign"),
        march("trailmn", "To Northfield and back, 1876", chain(SEG_MN, SEG_BACK), route_kind="campaign"),
        march("trailtn", "To Tennessee and back, 1876-79", chain(SEG_TN, [NASHVILLE, (-88.5, 37.0), STLOUIS, GLENDALE]), route_kind="campaign"),
        march("trailsouth", "The southern spree, 1879-81", chain(SEG_AL, SEG_MS, SEG_HOME), route_kind="campaign"),
        region("core", "front", "Home ground: Clay, Jackson and Ray counties", hull(KEARNEY, LIBERTY, LEXINGTON, RICHMOND, GALLATIN, km=20), side="outlaws", conjectural=True),
        region("range", "extent", "Range of the robberies, 1866-81", hull(NORTHFIELD, ADAIR, RUSSELLVILLE, KILLEN, FAYETTE, ST_JOSEPH, km=40), side="outlaws", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="jesse-james", kind="campaign",
        entity={"name": "Jesse James", "wikidata": "Q213626"},
        title="Jesse James and the James-Younger Gang, 1866-1882", date_label="1866-1882", year=1866,
        period={"start": {"year": 1866, "month": 2}, "end": {"year": 1882, "month": 4}},
        camera={"center": [-91.5, 38.5], "zoom": 4.4},
        intro="Jesse James was a Confederate guerrilla at sixteen and, for the next sixteen years, the most famous robber in America. After the Civil War, Missouri stayed split between Unionists and ex-secessionists, and bands of former bushwhackers turned to robbing banks, a fair, stagecoaches and trains. With his brother Frank and the Younger brothers, he ranged from Minnesota to Alabama, though his heartland remained the counties along the Missouri River. This story follows the robberies the sources can name, from Liberty in 1866 and the failed raid on Northfield in 1876 to his shooting by Robert Ford at St. Joseph in 1882.",
        outcome="Jesse James was shot dead on 3 April 1882 by Robert Ford, who was pardoned the same day.",
        uncertainty="Every riding route and both regions are reconstructed: the sources name robberies, not roads. Whether Jesse and Frank took part in the Liberty (1866) and Richmond (1867) robberies is unknown, and Russellville (1868) is only 'allegedly'. The Glendale point is a guess among several places of that name. The 1879-81 southern robberies are given loosely in the source, so their order and dates are approximate. Who shot Heywood at Northfield is not settled.",
        legend=[{"swatch": "#b91c1c", "label": "Riding route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Area of operations (reconstructed)", "style": "fill"}],
        sources=[{"title": "Jesse James - Wikipedia", "url": "https://en.wikipedia.org/wiki/Jesse_James", "kind": "web"}],
        sides=[{"id": "outlaws", "name": "James-Younger Gang", "color": "#b91c1c"},
               {"id": "law", "name": "Lawmen and Pinkertons", "color": "#1d4ed8"}],
        units=[{"id": "gang", "side": "outlaws", "kind": "group", "label": "The James brothers and gang"},
               {"id": "youngers", "side": "outlaws", "kind": "group", "label": "The Youngers, fleeing"},
               {"id": "posse", "side": "law", "kind": "group", "label": "Posse and detectives"}],
        features=features,
    )
