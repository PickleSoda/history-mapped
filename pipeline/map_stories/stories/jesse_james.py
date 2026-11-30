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
ST_JOSEPH_LA = (-91.237, 31.918)   # St. Joseph, Louisiana (places tool, OSM)
KEMP = (-91.245, 31.85)   # conjectural: the Kemp Plantation lay "south of St. Joseph, Louisiana"; distance not given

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
SEG_MS = [KILLEN, (-89.5, 33.5), WASHINGTON, FAYETTE, KEMP]
SEG_HOME = [KEMP, (-89.6, 34.0), NASHVILLE, (-88.5, 37.0), STLOUIS, (-92.3, 39.3), ST_JOSEPH]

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

    st.step("liberty", "A bank in Liberty", "February 1866", """The war was over, but Missouri was not at peace. Archie Clement kept his band of former bushwhackers together and harassed the Republican authorities. On 13 February 1866 armed men robbed the Clay County Savings Association in Liberty, the first daylight armed bank robbery in the United States in peacetime, and shot a student, George Wymore, dead in the street as they escaped. Clement's men were the likely culprits. Whether Frank and Jesse James rode with them is unclear: some later observers credited the brothers with leading the raid, while others have argued that Jesse, recovering from a chest wound, was still bedridden and could not have taken part.""",
            date=when(1866, 2), camera={"center": [-93.9, 39.4], "zoom": 7.0},
            entities=[ent(*MO, role="state still split by the war", show=True), ent(*CLEM, role="bushwhacker leader"), ent(*JJ, role="outlaw")])
    st.state("liberty", active=True, state="captured", by="outlaws")
    st.state("kearney", active=True)
    st.state("core", active=True, area=hull(KEARNEY, LIBERTY, LEXINGTON, RICHMOND, GALLATIN, km=20))
    st.state("trailmo", active=True, line=chain(SEG_MO))
    st.put("gang", start=list(KEARNEY), at=list(LIBERTY), move="march")
    conj(st)
    st.note(offset(LIBERTY, east=-6_000, north=5_000), "Liberty bank robbed, 13 Feb 1866", "event")

    st.step("lexington", "Clement's end at Lexington", "Late 1866", """Violence in the state kept rising, and Governor Thomas Fletcher ordered a company of militia into Johnson County against the guerrillas. On election day in November 1866 Clement led some 100 former bushwhackers into Lexington, and their gunfire and intimidation led to the Republicans' defeat in the election. When he returned on 13 December, state militia shot him dead in the town. Jesse wrote bitterly about it a decade later. Clement's band kept robbing after his death, hunted by government troops, and out of it rose Jesse James.""",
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

    st.step("russellville", "Out of state: Russellville", "1868", """In 1868 the brothers allegedly joined Cole Younger in robbing a bank in Russellville, Kentucky. Cole and his brothers would later ride with the James brothers in what came to be known as the James-Younger Gang. Frank James was involved in at least four robberies between 1868 and 1876 that left bank employees or citizens dead.""",
            date=when(1868), camera={"center": [-90.5, 38.2], "zoom": 5.3},
            entities=[ent(*MO, show=True)])
    st.state("russellville", active=True, state="captured", by="outlaws")
    st.state("trailky", active=True, line=chain(SEG_KY))
    st.put("gang", start=list(RICHMOND), at=list(RUSSELLVILLE), move="march", via=SEG_KY[1:-1])
    conj(st)

    st.step("gallatin", "Gallatin and the outlaw's name", "7 December 1869", """Jesse James first became well known on 7 December 1869, when he and most likely Frank robbed the Daviess County Savings Association in Gallatin. The haul was small. Jesse is believed to have shot the cashier, John Sheets, mistaking him for the militia officer who had killed Bloody Bill Anderson. The brothers' escape through the middle of a posse shortly afterwards drew newspaper coverage for the first time; Jesse was publicly called an outlaw, and the governor set a reward for his capture. Six months later editor John Newman Edwards began printing Jesse's letters, which with Edwards's admiring editorials helped make him a symbol of Confederate defiance.""",
            date=when(1869, 12), camera={"center": [-93.8, 39.5], "zoom": 7.0},
            entities=[ent(*MO, role="set a reward", show=True), ent(*JJ, role="named an outlaw")])
    st.state("gallatin", active=True, state="captured", by="outlaws")
    st.state("trailmo", line=chain(SEG_MO, SEG_LEX, SEG_RICH, SEG_GAL))
    st.put("gang", start=list(RUSSELLVILLE), at=list(GALLATIN), move="march", via=[STLOUIS, (-92.3, 39.2)])
    conj(st)

    st.step("adair", "The first train: Adair", "21 July 1873", """By now the brothers rode with Cole Younger and his brothers John, Jim and Bob, Clell Miller and other ex-Confederates: the James-Younger Gang. On 21 July 1873 they derailed a Rock Island Line train west of Adair, Iowa, and took about three thousand dollars, wearing Ku Klux Klan masks. Former rebels often cast the railroads as symbols of a threatening central power. Later train robberies were gentler: the gang held up passengers only twice, otherwise taking only the contents of the express safe. Edwards used that restraint to paint Jesse as a Robin Hood, though nothing shows the money was shared outside the gang.""",
            date=when(1873, 7), camera={"center": [-93.5, 40.6], "zoom": 5.6},
            entities=[ent(*JJ, role="gang figurehead"), ent(*FRANK, role="brother")])
    st.state("adair", active=True, state="captured", by="outlaws")
    st.state("trailia", active=True, line=chain(SEG_IA))
    st.put("gang", start=list(GALLATIN), at=list(ADAIR), move="march", via=SEG_IA[1:-1])
    conj(st)

    st.step("pinkerton", "The Pinkertons and the farm", "1874 - January 1875", """In 1874 the Adams Express Company hired the Pinkerton agency. Missouri's ex-Confederates sheltered the gang, so the detectives fared badly: one infiltrator was found dead, and a second pair clashed with the Youngers on 17 March 1874, in a gunfight that left agent Lull, John Younger and a deputy sheriff, Edwin Daniels, dead. Allan Pinkerton made it a personal vendetta. On the night of 25 January 1875 his men threw an incendiary into the James family house, killing Jesse's young half-brother Archie and blowing off their mother's arm. Many residents were outraged, and the Missouri legislature only narrowly defeated a bill that praised the James and Younger brothers and offered them amnesty.""",
            date=when(1874, 3, end=(1875, 1)), camera={"center": [-94.2, 39.4], "zoom": 8.0},
            entities=[ent(*MO, role="legislature narrowly refused amnesty", show=True), ent(*JJ, role="target of the hunt")])
    st.state("farm", active=True, state="burning")
    st.put("gang", start=list(ADAIR), at=list(KEARNEY), move="march", via=[(-94.7, 41.0), (-94.8, 40.4)])
    conj(st)
    st.put("posse", start=list(LIBERTY), at=[-94.30, 39.40], move="march")
    conj(st)

    st.step("northfield", "Disaster at Northfield", "7 September 1876", """On 7 September 1876 the gang tried the First National Bank of Northfield, Minnesota. Cole and Bob Younger later said they chose it because they believed it was tied to the Republican Adelbert Ames, Reconstruction governor of Mississippi, and to the Union general Benjamin Butler. Three men entered, two guarded the door and three waited near a bridge. Acting cashier Joseph Heywood refused to open the safe. Outside, townspeople raised the alarm, took cover and fired back, killing two of the bandits and wounding the rest. As the robbers inside fled, one of them shot the unarmed Heywood in the head; historians have not agreed on who fired. The gang also killed Nicholas Gustafson, a Swedish immigrant.""",
            date=when(1876, 9), camera={"center": [-93.9, 42.8], "zoom": 4.9},
            entities=[ent(*JJ, role="gang leader"), ent(*FRANK, role="gang member")])
    st.state("northfield", active=True, state="contested")
    st.state("trailmn", active=True, line=chain(SEG_MN))
    st.hide("posse")
    st.put("gang", start=list(KEARNEY), at=list(NORTHFIELD), move="march", via=SEG_MN[1:-1])
    conj(st)
    st.put("posse", at=offset(NORTHFIELD, east=-8_000, north=-2_000))

    st.step("flight", "The manhunt and the break-up", "September 1876", """The gang barely escaped Northfield, leaving two dead companions behind, and a large manhunt followed. The James brothers eventually split from the others and escaped to Missouri. The militia soon found the Youngers and one more bandit, Charlie Pitts; Pitts died in a gunfight and the Youngers were taken prisoner. Only Frank and Jesse remained free. Except for the two of them, the James-Younger Gang was destroyed.""",
            date=when(1876, 9, end=(1876, 10)),
            entities=[ent(*JJ, role="escaped"), ent(*FRANK, role="escaped")])
    st.state("trailmn", line=chain(SEG_MN, SEG_BACK))
    st.state("northfield", state="held")
    st.put("gang", at=list(KEARNEY), move="march", via=SEG_BACK[1:-1])
    conj(st)
    st.put("youngers", start=list(NORTHFIELD), at=offset(NORTHFIELD, east=-60_000, north=-50_000), move="march")
    conj(st)
    st.hide("posse")

    st.step("nashville", "Hiding as Howard and Woodson", "Late 1876 - 1879", """Later in 1876 Jesse and Frank surfaced in the Nashville area of Tennessee, living as Thomas Howard and B. J. Woodson. Frank seemed to settle down, but Jesse stayed restless. Tennessee remained their refuge until, by 1881, local authorities grew suspicious and the brothers returned to Missouri.""",
            date=when(1876, 11, end=(1879, 9)), camera={"center": [-91.0, 37.5], "zoom": 5.2},
            entities=[ent(*TN, role="hiding place", show=True), ent(*JJ, role="as Thomas Howard"), ent(*FRANK, role="as B. J. Woodson")])
    st.state("nashville", active=True)
    st.state("trailtn", active=True, line=chain(SEG_TN))
    st.hide("youngers")
    st.put("gang", start=list(KEARNEY), at=list(NASHVILLE), move="march", via=SEG_TN[1:-1])
    conj(st)

    st.step("glendale", "A new gang at Glendale", "8 October 1879", """In 1879 Jesse recruited a new gang and went back to crime. On 8 October they held up a train at Glendale, Missouri, today part of Independence. Unlike the old guerrillas, the recruits were not battle-hardened; they soon turned on one another or were captured. Jesse grew suspicious, scared one man away, and some believe he killed another.""",
            date=when(1879, 10), camera={"center": [-90.5, 37.5], "zoom": 5.2},
            entities=[ent(*MO, show=True), ent(*JJ, role="leader of a new gang")])
    st.state("glendale", active=True, state="captured", by="outlaws")
    st.state("trailtn", line=chain(SEG_TN, [NASHVILLE, (-88.5, 37.0), STLOUIS, GLENDALE]))
    st.put("gang", start=list(NASHVILLE), at=list(GLENDALE), move="march", via=[(-88.5, 37.0), STLOUIS])
    conj(st)

    st.step("south", "Alabama and Mississippi", "1879 - 1881", """The Glendale hold-up opened a spree: the federal paymaster of a canal project was robbed at Killen, Alabama, and two more trains were held up. In 1879 the gang also robbed two stores in far western Mississippi, at Washington and Fayette, left the second with $2,000 in cash, and sheltered in abandoned cabins on the Kemp Plantation south of St. Joseph, Louisiana. A law enforcement posse attacked there and killed two of the outlaws but failed to capture the whole gang.""",
            date=when(1879, 10, end=(1881, 6)), camera={"center": [-89.5, 34.5], "zoom": 4.9},
            entities=[ent(*MS, role="stores robbed", show=True), ent(*TN, show=True)])
    st.state("killen", active=True, state="captured", by="outlaws")
    st.state("fayette", active=True, state="captured", by="outlaws")
    st.state("washington", active=True, state="captured", by="outlaws")
    st.state("stjosephla", active=True)
    st.state("trailsouth", active=True, line=chain(SEG_AL, SEG_MS))
    st.put("gang", start=list(GLENDALE), at=list(KEMP), move="march", via=[NASHVILLE, KILLEN, WASHINGTON, FAYETTE])
    conj(st)
    st.put("posse", start=offset(KEMP, east=-20_000, north=4_000), at=offset(KEMP, east=-5_000, north=0), move="march")
    conj(st)

    st.step("stjoseph", "Home to St. Joseph", "November 1881", """By 1881 the Tennessee authorities were growing suspicious, and the brothers went back to Missouri, where they felt safer. In November Jesse moved his family to St. Joseph, not far from where he had been born. Frank went east to settle in Virginia. Both meant to give up crime, and the gang was now just the two of them.""",
            date=when(1881, 11), camera={"center": [-92.0, 36.0], "zoom": 4.9},
            entities=[ent(*MO, show=True), ent(*JJ, role="moved his family")])
    st.state("stjoseph", active=True)
    st.state("trailsouth", line=chain(SEG_AL, SEG_MS, SEG_HOME))
    st.hide("posse")
    st.put("gang", at=list(ST_JOSEPH), move="march", via=SEG_HOME[1:-1])
    conj(st)

    st.step("death", "Killed by Robert Ford", "3 April 1882", """With his gang nearly gone, Jesse trusted only Charley and Robert Ford, whom he had asked to move in with him and his family. Robert had already negotiated in secret with Governor Crittenden, who, barred by law from offering a large reward, had turned to the railroad and express companies for a bounty of five thousand dollars for the delivery of each brother and five thousand more for the conviction of either. On 3 April 1882, as Jesse stood on a chair to clean a dusty picture, Robert shot him in the back of the head. Later, in the course of a single day, the Fords were indicted, pleaded guilty, were sentenced to hang and were pardoned by the governor; the quick pardon suggested he knew they meant to kill Jesse rather than capture him. Jesse's death became a national sensation.""",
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
        city("stjosephla", ST_JOSEPH_LA, "St. Joseph (La.)", name="St. Joseph, Louisiana", kind="town"),
        city("stjoseph", ST_JOSEPH, "St. Joseph", name="St. Joseph, Missouri", kind="city"),
        city("farm", offset(KEARNEY, east=-3_000, north=3_000), "James family farm", name="James-Samuel farm", kind="farm"),
        march("trailmo", "Missouri raids, 1866-69", chain(SEG_MO, SEG_LEX, SEG_RICH, SEG_GAL), route_kind="campaign"),
        march("trailky", "Ride to Kentucky, 1868", chain(SEG_KY), route_kind="campaign"),
        march("trailia", "Ride to Iowa, 1873", chain(SEG_IA), route_kind="campaign"),
        march("trailmn", "To Northfield and back, 1876", chain(SEG_MN, SEG_BACK), route_kind="campaign"),
        march("trailtn", "To Tennessee and back, 1876-79", chain(SEG_TN, [NASHVILLE, (-88.5, 37.0), STLOUIS, GLENDALE]), route_kind="campaign"),
        march("trailsouth", "The southern spree, 1879-81", chain(SEG_AL, SEG_MS, SEG_HOME), route_kind="campaign"),
        region("core", "front", "Home ground: Clay County and the early raids", hull(KEARNEY, LIBERTY, LEXINGTON, RICHMOND, GALLATIN, km=20), side="outlaws", conjectural=True),
        region("range", "extent", "Raids and hideouts in this story, 1866-82", hull(NORTHFIELD, ADAIR, RUSSELLVILLE, KILLEN, FAYETTE, ST_JOSEPH, km=40), side="outlaws", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="jesse-james", kind="campaign",
        entity={"name": "Jesse James", "wikidata": "Q213626"},
        title="Jesse James and the James-Younger Gang, 1866-1882", date_label="1866-1882", year=1866,
        period={"start": {"year": 1866, "month": 2}, "end": {"year": 1882, "month": 4}},
        camera={"center": [-91.5, 38.5], "zoom": 4.4},
        intro="Jesse James was a Confederate guerrilla at sixteen and, after the war, a bank and train robber of national fame. Missouri came out of the Civil War deeply divided between Republican Unionists, conservative Unionists and ex-Confederates, and bands of former bushwhackers turned to robbing banks, a fair, stagecoaches and trains. With his brother Frank and the Younger brothers, Jesse robbed from Minnesota to Texas and from Kansas to West Virginia; from 1879 he robbed with a new gang as far afield as Alabama and Mississippi. This story follows the robberies that can be named and placed, from Liberty in 1866 and the failed raid on Northfield in 1876 to his shooting by Robert Ford at St. Joseph in 1882.",
        outcome="Jesse James was shot dead on 3 April 1882 by Robert Ford, who was later indicted, sentenced to hang and pardoned by the governor in the course of a single day.",
        uncertainty="Every riding route and both regions are reconstructed: only the robbery sites are known, not the roads. Whether Jesse and Frank rode with Clement's men at Liberty (1866), Lexington (1866) or Richmond (1867) is unknown, and their part in the Russellville raid (1868) is only alleged. Glendale is now part of Independence; the exact site of the hold-up is approximate, as are the place where the Youngers were caught and the site of the Kemp Plantation. The Killen robbery and the two further train hold-ups are undated, and the Mississippi store robberies are dated only to 1879, so their order here is approximate. Frank James was later tried for two 1881 robberies, an Army Corps of Engineers payroll at Muscle Shoals, Alabama, on 11 March and a Rock Island Line train at Winston, Missouri, on 15 July, and was acquitted of both. Who shot Heywood at Northfield has not been settled. The gang is also believed to have burned 14 Rice County mills soon after the Northfield raid, a claim for which no historian is named. Governor Thomas T. Crittenden is named as the governor who set a reward for Jesse after Gallatin in 1869, though Crittenden governed Missouri from 1881 to 1885.",
        legend=[{"swatch": "#b91c1c", "label": "Riding route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Area of operations (reconstructed)", "style": "fill"}],
        sources=[{"title": "Jesse James - Wikipedia", "url": "https://en.wikipedia.org/wiki/Jesse_James", "kind": "web"},
                 {"title": "Archie Clement - Wikipedia", "url": "https://en.wikipedia.org/wiki/Archie_Clement", "kind": "web"},
                 {"title": "Frank James - Wikipedia", "url": "https://en.wikipedia.org/wiki/Frank_James", "kind": "web"},
                 {"title": "Robert Ford (outlaw) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Robert_Ford_(outlaw)", "kind": "web"},
                 {"title": "Thomas Theodore Crittenden - Wikipedia", "url": "https://en.wikipedia.org/wiki/Thomas_Theodore_Crittenden", "kind": "web"}],
        sides=[{"id": "outlaws", "name": "James-Younger Gang", "color": "#b91c1c"},
               {"id": "law", "name": "Lawmen and Pinkertons", "color": "#1d4ed8"}],
        units=[{"id": "gang", "side": "outlaws", "kind": "group", "label": "The James brothers and gang"},
               {"id": "youngers", "side": "outlaws", "kind": "group", "label": "The Youngers, fleeing"},
               {"id": "posse", "side": "law", "kind": "group", "label": "Posse and detectives"}],
        features=features,
    )
