"""The Wars of the Roses, 1455-1487 — map story builder (schema 3, war).

Sources: the Wikipedia articles "Wars of the Roses", "First Battle of St Albans", "Battle of Blore Heath",
"Rout of Ludford Bridge", "Battle of Mortimer's Cross", "Second Battle of St Albans", "Battle of Hexham",
"Battle of Stoke Field", "Battle of Wakefield", "Battle of Edgcote", "Battle of Barnet", "Battle of Tewkesbury",
"Battle of Bosworth Field", read through `brief` and `research`.
Anchors: battle sites from each battle's Wikidata P625 (First St Albans has its longitude sign flipped there and is
corrected); towns from `places` (OSM). Reconstructed (conjectural): every march and sea route, Ravenspurn, the
Channel crossing of 1485 and the unit positions between battles. Waypoints named by the sources: Worksop and
Pontefract (1460), York and Coventry (Edward, 1471), Harfleur, Haverfordwest, Aberystwyth and Welshpool (Henry,
1485), Bramham Moor and Doncaster (Lincoln, 1487).

SUPPORT:
st-albans-1455: First Battle of St Albans > lead, Battle, Aftermath; Wars of the Roses > St. Albans
ludford-1459: Wars of the Roses > York's attempt to take the throne; Battle of Blore Heath > lead; Rout of Ludford Bridge > lead, Battle
northampton-1460: Wars of the Roses > York's attempt to take the throne; Wars of the Roses > Death of Richard of York; Battle of Northampton > lead
wakefield-1460: Wars of the Roses > Death of Richard of York, Yorkist triumph (1461); Battle of Wakefield > lead
february-1461: Wars of the Roses > Yorkist triumph (1461); Battle of Mortimer's Cross > lead; Second Battle of St Albans > lead
towton-1461: Wars of the Roses > Yorkist triumph (1461), Coronation of Edward IV and Warwick's apex; Battle of Towton > lead
hexham-1464: Wars of the Roses > Coronation of Edward IV and Warwick's apex; Battle of Hexham > lead, Aftermath
edgcote-1469: Wars of the Roses > Redesdale's rebellion; Battle of Edgcote > lead
readeption-1470: Wars of the Roses > Rebellion by Warwick and Readeption of Henry VI (1470-1471)
barnet-1471: Wars of the Roses > Rebellion by Warwick and Readeption of Henry VI (1470-1471); Battle of Barnet > Prelude, Fighting in the mist
tewkesbury-1471: Wars of the Roses > Defeat of Henry VI by Edward IV; Battle of Tewkesbury > The Tewkesbury campaign, Aftermath of the battle
buckingham-1483: Wars of the Roses > Buckingham's Rebellion
landing-1485: Wars of the Roses > Defeat of Richard III; Battle of Bosworth Field > Crossing the English Channel and through Wales
bosworth-1485: Wars of the Roses > Defeat of Richard III; Battle of Bosworth Field > lead
lincoln-1487: Wars of the Roses > Lincoln's rebellion
stoke-1487: Wars of the Roses > Lincoln's rebellion; Battle of Stoke Field > lead, Yorkist rebellion, Battle
"""

from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

# ── places (lon, lat) ──
LONDON = (-0.128, 51.507)             # OSM
LUDLOW = (-2.719, 52.368)             # OSM
SHREWSBURY = (-2.754, 52.708)         # OSM
YORK = (-1.074, 53.966)               # OSM
CALAIS = (1.854, 50.952)              # OSM
DUBLIN = (-6.261, 53.349)             # OSM
RENNES = (-1.680, 48.111)             # OSM
HARLECH = (-4.107, 52.859)            # OSM
MIDDLEHAM = (-1.81, 54.28)            # approximate (conjectural)
STALB1 = (-0.339, 51.7487)            # P625 with the longitude sign corrected
STALB2 = (-0.336, 51.755)             # Second St Albans P625
BLORE = (-2.4247, 52.9136)            # P625
LUDFORD = (-2.7189, 52.3637)          # P625
NORTHAMPTON = (-0.884, 52.223)        # P625
SANDAL = (-1.491, 53.659)             # Sandal Castle (OSM)
WAKEFIELD = (-1.492, 53.680)          # P625
MORTIMER = (-2.8692, 52.3186)         # P625
TOWTON = (-1.2683, 53.8397)           # P625
HEXHAM = (-2.1, 54.97)                # P625
BAMBURGH = (-1.714, 55.607)           # OSM
EDGCOTE = (-1.2472, 52.1144)          # P625
DARTMOUTH = (-3.584, 50.351)          # OSM
PLYMOUTH = (-4.142, 50.371)           # OSM
SPURN = (0.10, 53.58)                 # Ravenspurn lost to the sea: Spurn Head (conjectural)
BARNET = (-0.1989, 51.6658)           # P625
WEYMOUTH = (-2.454, 50.610)           # OSM
TEWKESBURY = (-2.1614, 51.9864)       # P625
GLOUCESTER = (-2.24, 51.865)          # approximate
HARFLEUR = (0.200, 49.508)            # departure port (Battle of Bosworth Field > Crossing the English Channel)
DALE = (-5.169, 51.708)               # OSM
BOSWORTH = (-1.4103, 52.5911)         # P625
PIEL = (-3.174, 54.064)               # OSM
STOKE = (-0.888, 53.035)              # P625
PONTEFRACT = (-1.304, 53.695)         # Pontefract Castle (OSM)
WORKSOP = (-1.125, 53.304)            # OSM
COVENTRY = (-1.510, 52.408)           # OSM
NOTTINGHAM = (-1.150, 52.953)         # OSM
HAVERFORDWEST = (-4.968, 51.802)      # OSM
ABERYSTWYTH = (-4.082, 52.414)        # OSM
WELSHPOOL = (-3.147, 52.660)          # OSM (Cefn Digoll)
BRAMHAM = (-1.353, 53.851)            # Bramham Moor (OSM)
DONCASTER = (-1.134, 53.523)          # OSM

ENGLAND = ("Kingdom of England", "Q179876")
LANC = ("House of Lancaster", "Q105278")
YORKH = ("House of York", "Q105285")
TUDOR = ("House of Tudor", "Q101978")
FRANCE = ("Kingdom of France", "Q70972")
SCOTLAND = ("Kingdom of Scotland", "Q230791")
BRITTANY = ("Duchy of Brittany", "Q71747")
BURGUNDY = ("Burgundian State", "Q7882199")

R_EDWARD71 = [SPURN, (-0.10, 53.72), (-0.34, 53.75), YORK, NOTTINGHAM, COVENTRY, (-0.88, 52.24), LONDON]
R_BARNET = [LONDON, (-0.20, 51.60), BARNET]
R_TEWK_Y = [BARNET, (-0.20, 51.50), (-1.0, 51.6), (-1.97, 51.72), TEWKESBURY]
R_TEWK_L = [WEYMOUTH, (-2.6, 51.1), (-2.6, 51.45), GLOUCESTER, TEWKESBURY]
R_CHANNEL = [HARFLEUR, (-1.3, 50.45), (-4.5, 49.95), (-5.9, 49.9), (-6.0, 50.9), (-5.5, 51.55), (-5.22, 51.66), DALE]
R_WALES = [DALE, HAVERFORDWEST, (-4.5, 52.0), (-4.1, 52.15), ABERYSTWYTH, WELSHPOOL, SHREWSBURY]
R_MIDLANDS = [SHREWSBURY, (-2.0, 52.7), BOSWORTH]
R_IRISH_SEA = [DUBLIN, (-4.8, 53.6), (-3.5, 53.95), (-3.2, 54.04)]
R_PENNINE = [PIEL, (-3.08, 54.19), (-2.72, 54.30), (-2.4, 54.1), (-2.02, 53.96), BRAMHAM, DONCASTER, (-1.07, 53.2), STOKE]
R_MARGARET61 = [WAKEFIELD, (-1.2, 53.3), (-0.9, 53.0), (-0.3, 52.5), STALB2]


def build() -> dict:
    st = Story()

    # 1 ──
    st.step("st-albans-1455", "First blood at St Albans", "22 May 1455", """
        The war opens as a short street fight. Richard, Duke of York, marched south with a force of about 3,000 to
        7,000 men and met Henry VI's smaller royal army of 2,000 at St Albans. The fighting lasted no more than half
        an hour. Casualties on both sides together were fewer than 160, and fewer than sixty men were killed, but the
        dead included Edmund Beaufort, Duke of Somerset, the Earl of Northumberland and Lord Clifford, the most
        influential foes of York and the Nevilles. The king himself was found hiding in a tanner's shop and taken into
        York's keeping. Parliament again named York Lord Protector, and the Yorkist faction regained its influence.""",
            date=when(1455, 5, 22), camera={"center": [-1.0, 52.6], "zoom": 5.4},
            entities=[ent(*ENGLAND, role="the realm", show=True), ent(*YORKH, role="York's party"),
                      ent(*LANC, role="the king's party"), ent("Battle of St Albans", "Q842796", role="first battle"),
                      ent("Richard of York, 3rd Duke of York", "Q312137", role="Yorkist leader"),
                      ent("Henry VI of England", "Q160337", role="king"),
                      ent("Edmund Beaufort, 2nd Duke of Somerset", "Q459947", role="killed")])
    st.state("st-albans-1", active=True, state="contested")
    st.state("london", active=True)
    st.put("ymain", at=offset(STALB1, east=-1500, north=500))
    st.put("lmain", at=offset(STALB1, east=800, north=-300))
    st.note(offset(STALB1, east=-10_000, north=4_000), "Henry VI taken by York's men", "capture")

    # 2 ──
    st.step("ludford-1459", "Blore Heath and Ludford Bridge", "September-October 1459", """
        Margaret of Anjou raised armed support for the king while York gathered the Nevilles at Ludlow. Before Warwick
        could join them, Salisbury's Yorkist army of 5,000 was ambushed at Blore Heath on 23 September by a
        Lancastrian force twice its size under Lord Audley, but the Lancastrians were beaten and Audley was killed.
        Warwick crossed from Calais and reached Ludlow, but on 12 October, at nearby Ludford Bridge, the Yorkists were
        scattered when Warwick's Calais men under Andrew Trollope went over to the king. York fled to Ireland with Rutland,
        while Warwick, Salisbury and Edward, Earl of March, sailed to Calais, whose garrison stayed loyal to them.""",
            date=when(1459, 9, end=(1459, 10)), camera={"center": [-1.0, 52.3], "zoom": 5.0},
            entities=[ent(*ENGLAND, show=True), ent(*YORKH), ent(*LANC),
                      ent("Battle of Blore Heath", "Q581401", role="Yorkist victory"),
                      ent("Rout of Ludford Bridge", "Q281089", role="Lancastrian victory"),
                      ent("Margaret of Anjou", "Q231145", role="raised the Lancastrian forces"),
                      ent("Richard Neville, Earl of Warwick", "Q437571", role="Captain of Calais")])
    st.state("blore", active=True, state="contested")
    st.state("ludford", active=True, state="contested")
    st.state("ludlow", active=True)
    st.state("calais", active=True)
    st.state("dublin", active=True)
    st.put("ymain", start=list(BLORE), at=offset(LUDFORD, east=-800), move="march", via=[(-2.6, 52.65)])
    conj(st)
    st.put("ymain", state="routed")
    st.hide("lmain")
    st.put("lroyal", at=offset(LUDFORD, east=1200, north=300))
    st.note(offset(CALAIS, east=8_000, north=-10_000), "Warwick, Salisbury and March flee to Calais", "event")

    # 3 ──
    st.step("northampton-1460", "The exiles return", "July 1460", """
        The Calais lords did not stay abroad. They came back, and on 10 July 1460 their army defeated the royal host
        at Northampton, which again left Henry VI in Yorkist hands. Margaret and her young son fled to Harlech in
        Wales, where Jasper Tudor and the Duke of Exeter were raising troops, and then went north to Scotland to win
        help from the Queen Regent in return for Berwick. The French court likewise granted aid for Jersey. The
        Lancastrians gathered in the north of England under the Percys, with Somerset and the Earl of Devon.""",
            date=when(1460, 7, 10), camera={"center": [-2.0, 53.0], "zoom": 5.0},
            entities=[ent(*ENGLAND, show=True), ent(*YORKH), ent(*LANC), ent(*SCOTLAND, role="gave Margaret help"),
                      ent("Battle of Northampton", "Q916295", role="Yorkist victory"),
                      ent("Margaret of Anjou", "Q231145", role="fled to Harlech and Scotland")])
    st.state("northampton", active=True, state="contested")
    st.state("harlech", active=True)
    st.put("ymain", start=list(CALAIS), at=offset(NORTHAMPTON, east=-1500), move="march",
           via=[(0.6, 51.3), (-0.2, 51.5)], state="ready")
    conj(st)
    st.hide("lroyal")
    st.put("lmain", at=offset(NORTHAMPTON, east=1200), state="ready")
    st.note(offset(HARLECH, east=10_000, north=5_000), "Margaret and her son flee to Harlech", "event")

    # 4 ──
    st.step("wakefield-1460", "Death of the Duke of York", "December 1460", """
        York, his son Rutland and Salisbury left London to contain the Lancastrians in the north. On 16 December
        York's vanguard was beaten at Worksop by Somerset's men. On 21 December York reached his fortress of Sandal
        Castle, with the Lancastrians, who held Pontefract Castle, encamped only about 14 km away. For reasons that
        remain unclear, he led a sortie out of the castle on 30 December. In the Battle of Wakefield that followed,
        York, Rutland and Warwick's brother Thomas Neville were killed, and Salisbury was captured the following night
        and executed. York's 18-year-old son Edward, Earl of March, was now heir to the dukedom and to his father's
        claim to the throne.""",
            date=when(1460, 12, 30), camera={"center": [-1.5, 53.6], "zoom": 6.4},
            entities=[ent(*ENGLAND, show=True), ent(*YORKH), ent(*LANC),
                      ent("Battle of Wakefield", "Q906912", role="Lancastrian victory"),
                      ent("Richard of York, 3rd Duke of York", "Q312137", role="killed"),
                      ent("Edward IV", "Q160341", role="heir, Earl of March")])
    st.state("wakefield", active=True, state="contested")
    st.state("york", active=True)
    st.put("ymain", start=list(LONDON), at=offset(SANDAL, east=-600), move="march", via=[(-0.75, 52.4), WORKSOP])
    conj(st)
    st.put("lmain", start=list(PONTEFRACT), at=offset(WAKEFIELD, east=1500), move="march")
    conj(st)

    # 5 ──
    st.step("february-1461", "Mortimer's Cross and the second St Albans", "February 1461", """
        Edward of March first stopped the Lancastrians gathering in Wales and the West from joining their main
        army, beating them at Mortimer's Cross on 2 February; Owen Tudor was captured and executed. Meanwhile
        Margaret's northern army marched south. Warwick, with the captive king, stood across Watling Street at St
        Albans but was defeated on 17 February. Henry was freed and knighted his son. London refused entry to
        Margaret's troops, and Edward and Warwick marched rapidly there, where an assembly proclaimed Edward king.""",
            date=when(1461, 2, end=(1461, 2)), camera={"center": [-1.5, 52.2], "zoom": 5.5},
            entities=[ent(*ENGLAND, show=True), ent(*YORKH), ent(*LANC),
                      ent("Battle of Mortimer's Cross", "Q620585", role="Yorkist victory"),
                      ent("Second Battle of St Albans", "Q233416", role="Lancastrian victory"),
                      ent("Edward IV", "Q160341", role="proclaimed king"),
                      ent("Edward of Westminster", "Q313262", role="knighted by his father")])
    st.state("mortimer", active=True, state="contested")
    st.state("st-albans-2", active=True, state="contested")
    st.state("route-margaret61", active=True)
    st.hide("ymain")
    st.put("yedward", at=offset(MORTIMER, east=-800))
    st.put("ywarwick", at=offset(STALB2, east=-1500))
    st.put("lmain", at=offset(STALB2, east=1500, north=1000), move="march", via=R_MARGARET61[1:-1])
    conj(st)

    # 6 ──
    st.step("towton-1461", "Towton", "March 1461", """
        Edward and Warwick moved north to confront the Lancastrians. Warwick's vanguard clashed with them at
        Ferrybridge on 28 March, where he was wounded and Lords Clifford and Neville were killed. The main armies
        met next day near Towton in Yorkshire, in probably the largest and bloodiest battle fought on English soil.
        Edward won decisively. Henry Percy, Earl of Northumberland, and Andrew Trollope were killed, and
        Henry, Margaret and their son fled to Scotland. Edward was crowned on 28 June.""",
            date=when(1461, 3, 29), camera={"center": [-1.5, 53.6], "zoom": 5.8},
            entities=[ent(*ENGLAND, show=True), ent(*YORKH), ent(*LANC), ent(*SCOTLAND, role="refuge of the Lancastrian court"),
                      ent("Battle of Towton", "Q634629", role="decisive Yorkist victory"),
                      ent("Edward IV", "Q160341", role="king")])
    st.state("towton", active=True, state="contested")
    st.state("route-margaret61", active=False)
    st.hide("ywarwick")
    st.put("yedward", at=offset(TOWTON, east=-1500), move="march", via=[(-1.5, 51.9), LONDON, (-0.7, 52.4), (-1.1, 53.2)])
    conj(st)
    st.put("lmain", at=offset(TOWTON, east=1500), move="march", via=[(-0.4, 52.4), (-0.9, 53.0)])
    conj(st)

    # 7 ──
    st.step("hexham-1464", "The north is broken", "1462-1464", """
        Resistance went on for three more years. In October 1462 Margaret landed with French troops and took Alnwick
        and Bamburgh, which were back in Yorkist hands within three months. The north rose again in 1463, but truces
        with Scotland and France let Warwick recover much of the lost ground. The main Lancastrian army moved south
        through Northumberland and was destroyed by John Neville at Hexham on 15 May 1464. Its three commanders were
        captured and executed. Henry VI, kept away from the battle, escaped to the north; in July 1465 Yorkist troops
        captured him in woods near the River Ribble, and he was held in the Tower. Margaret went to France.""",
            date=when(1462, 10, end=(1464, 5)), camera={"center": [-2.0, 54.7], "zoom": 5.6},
            entities=[ent(*ENGLAND, show=True), ent(*LANC), ent(*YORKH), ent(*FRANCE, role="sheltered Margaret"),
                      ent("Battle of Hexham", "Q1635231", role="Yorkist victory"),
                      ent("Henry VI of England", "Q160337", role="escaped; captured in 1465")])
    st.state("hexham", active=True, state="contested")
    st.state("route-margaret61", active=False)
    st.state("bamburgh", active=True)
    st.hide("yedward")
    st.put("ymain", start=list(TOWTON), at=offset(HEXHAM, east=-1500), move="march", via=[(-1.5, 54.4)],
           state="ready")
    conj(st)
    st.put("lmain", start=list(BAMBURGH), at=offset(HEXHAM, east=1500), move="march", via=[(-1.9, 55.2)])
    conj(st)

    # 8 ──
    st.step("edgcote-1469", "Warwick turns on the king", "April-July 1469", """
        Warwick fell out with Edward. In April 1469 a rising began in Yorkshire under a leader known as Robin of
        Redesdale. Warwick and the king's brother Clarence, newly married to Warwick's daughter Isabel at Calais,
        brought troops to join it. On 24 or 26 July the rebels defeated royal troops at Edgcote. Two royal commanders,
        the Earls of Pembroke and Devon, were captured and executed, and the queen's father, Lord Rivers, and her
        brother Sir John Woodville were seized and murdered. Edward was taken by George Neville and held at Middleham
        Castle.""",
            date=when(1469, 4, end=(1469, 7)), camera={"center": [-1.5, 53.0], "zoom": 5.3},
            entities=[ent(*ENGLAND, show=True), ent(*YORKH),
                      ent("Battle of Edgcote", "Q1849818", role="rebel victory"),
                      ent("Richard Neville, Earl of Warwick", "Q437571", role="rebelled against Edward IV"),
                      ent("Edward IV", "Q160341", role="captured")])
    st.state("edgcote", active=True, state="contested")
    st.state("middleham", active=True)
    st.hide("lmain")
    st.hide("ymain")
    st.put("yroyal", at=offset(EDGCOTE, east=-1500))
    st.put("ywarwick", at=offset(EDGCOTE, east=1500, north=1000), state="ready")
    st.note(offset(MIDDLEHAM, east=-12_000, north=8_000), "Edward held at Middleham", "capture")

    # 9 ──
    st.step("readeption-1470", "The Readeption", "September-October 1470", """
        Louis XI of France reconciled Warwick with his old enemy Margaret of Anjou, and Warwick agreed to marry his
        daughter Anne to Margaret's son. On 13 September 1470 Warwick and Clarence invaded at Dartmouth and Plymouth,
        while his brother Montagu advanced from the north. Surrounded, Edward IV and his brother Richard fled to
        Flanders on 2 October, and Henry VI was restored. Edward was attainted in November. Charles the Bold of
        Burgundy, his brother-in-law, gave him little help.""",
            date=when(1470, 9, end=(1470, 10)), camera={"center": [-1.5, 51.0], "zoom": 5.6},
            entities=[ent(*ENGLAND, show=True), ent(*LANC), ent(*FRANCE, role="Louis XI arranged the alliance"),
                      ent(*BURGUNDY, role="Edward's refuge in Flanders"),
                      ent("Richard Neville, Earl of Warwick", "Q437571", role="invaded and restored Henry VI"),
                      ent("Henry VI of England", "Q160337", role="restored")])
    st.state("route-readeption", active=True, line=chain([DARTMOUTH, (-3.5, 50.7), (-2.7, 51.0)]))
    st.hide("yroyal")
    st.hide("ywarwick")
    st.put("linvasion", at=list(DARTMOUTH))
    st.put("linvasion", at=[-2.7, 51.0], move="march", via=[(-3.5, 50.7)])
    conj(st)
    st.note(offset(PLYMOUTH, east=-10_000, north=8_000), "Second landing at Plymouth", "event")

    # 10 ──
    st.step("barnet-1471", "Edward returns: Barnet", "March-April 1471", """
        With Flemish merchants' backing, Edward landed at Ravenspurn in Yorkshire on 14 March 1471, supported by the
        Earl of Northumberland and soon joined by troops under Parr and Harrington. Clarence deserted Warwick and
        rejoined his brother. Edward's army made rapidly for London, took Henry VI and sent him to the Tower. Warwick,
        who had refused battle at Coventry, followed with a larger army. On 14 April, in thick mist at Barnet,
        Montagu's men mistook the Earl of Oxford's star badge for Edward's sun and shot at their own side, and the
        Lancastrian line broke. Warwick's army was destroyed, and Warwick and Montagu were killed.""",
            date=when(1471, 3, 14, end=(1471, 4, 14)), camera={"center": [-0.9, 52.7], "zoom": 5.7},
            entities=[ent(*ENGLAND, show=True), ent(*YORKH), ent(*LANC),
                      ent("Battle of Barnet", "Q1428169", role="Yorkist victory"),
                      ent("Edward IV", "Q160341", role="returned from exile"),
                      ent("Richard Neville, Earl of Warwick", "Q437571", role="killed")])
    st.state("route-edward71", active=True, line=chain(R_EDWARD71, R_BARNET))
    st.state("barnet", active=True, state="contested")
    st.state("route-readeption", active=False)
    st.hide("linvasion")
    st.put("ymain", start=list(SPURN), at=list(LONDON), move="march", via=R_EDWARD71[1:-1], state="ready")
    conj(st)
    st.put("ymain", at=offset(BARNET, north=-1200), move="march", via=[(-0.2, 51.6)])
    st.put("lwarwick", start=list(COVENTRY), at=offset(BARNET, north=1500), move="march",
           via=[(-0.88, 52.24), (-0.35, 51.85)])
    conj(st)
    st.note(offset(SPURN, east=-12_000, north=10_000), "Edward lands at Ravenspurn", "event")

    # 11 ──
    st.step("tewkesbury-1471", "Tewkesbury", "May 1471", """
        On the day of Barnet, Margaret landed her forces at Weymouth and gathered recruits from the Welsh
        Marches. Edward moved to cut her off as she tried to cross the Severn into Wales. Sir Richard Beauchamp,
        governor of Gloucester, barred the gates to her, and on 4 May Edward caught and defeated her army at
        Tewkesbury. Her son Edward of Westminster was killed in the retreat, and the Duke of Somerset was put to death
        two days later. Edward entered London on 21 May, and Henry VI died that night or soon after, perhaps on
        Edward's orders. Lancaster's male line had ended.""",
            date=when(1471, 5, 4), camera={"center": [-1.8, 51.5], "zoom": 5.8},
            entities=[ent(*ENGLAND, show=True), ent(*YORKH), ent(*LANC),
                      ent("Battle of Tewkesbury", "Q1337059", role="Yorkist victory"),
                      ent("Edward of Westminster", "Q313262", role="killed"),
                      ent("Margaret of Anjou", "Q231145", role="army defeated")])
    st.state("route-edward71", line=chain(R_EDWARD71, R_BARNET, R_TEWK_Y[1:]))
    st.state("route-margaret71", active=True, line=chain(R_TEWK_L))
    st.state("barnet", state="held")
    st.state("tewkesbury", active=True, state="contested")
    st.hide("lwarwick")
    st.put("ymain", start=list(BARNET), at=offset(TEWKESBURY, east=-1000), move="march", via=R_TEWK_Y[1:-1])
    conj(st)
    st.put("lmain", start=list(WEYMOUTH), at=offset(TEWKESBURY, east=1000), move="march", via=R_TEWK_L[1:-1],
           state="ready")
    conj(st)

    # 12 ──
    st.step("buckingham-1483", "Henry Tudor and Buckingham's rising", "October 1483", """
        Since 1471 Henry Tudor had lived in Brittany, half guest and half prisoner of Duke Francis II, who would not
        give him up. With Henry Stafford, Duke of Buckingham, in revolt against Richard III, Francis supplied Henry
        with money, men and ships, but a storm scattered the fleet and he turned back. Buckingham had risen on 18
        October with troops raised on his Welsh estates, and without Henry's force Richard easily defeated him.
        Buckingham was executed at Salisbury on 2 November. About 500 Englishmen then fled to Rennes to join Henry.""",
            date=when(1483, 10, 18), camera={"center": [-2.0, 50.8], "zoom": 5.0},
            entities=[ent(*ENGLAND, show=True), ent(*BRITTANY, role="Henry's refuge", show=True), ent(*YORKH), ent(*TUDOR),
                      ent("Richard III of England", "Q133028", role="king"),
                      ent("Henry VII of England", "Q675493", role="exiled claimant")])
    st.state("rennes", active=True)
    st.state("route-edward71", active=False)
    st.state("route-margaret71", active=False)
    st.hide("ymain")
    st.hide("lmain")
    st.put("tudor", at=list(RENNES))
    st.note(offset(RENNES, east=-30_000, north=90_000), "Storm scatters the invasion fleet", "event")

    # 13 ──
    st.step("landing-1485", "Henry lands at Dale", "August 1485", """
        Queen Anne died on 16 March 1485, and rumours that she had been murdered so that Richard III could marry his
        niece Elizabeth of York alienated his northern supporters. Henry, who had escaped to France in 1484, won the
        backing of the French regent Anne of Beaujeu, who gave him 2,000 troops. He sailed from Harfleur on 1 August
        with his English and Welsh exiles and French troops, and by some accounts Scots, and landed near Dale in
        Pembrokeshire on 7 August. Richard's lieutenant in Wales, Sir Walter Herbert, failed to move against him, and
        Rhys ap Thomas, lieutenant in West Wales, defected. Henry gathered an army of about 5,000, and by mid-August
        he had crossed into England, making for Shrewsbury.""",
            date=when(1485, 8, 1, end=(1485, 8)), camera={"center": [-3.3, 51.6], "zoom": 5.5},
            entities=[ent(*ENGLAND, show=True), ent(*FRANCE, role="supplied Henry", show=True), ent(*TUDOR),
                      ent(*SCOTLAND, role="Scots reported in Henry's force", show=False),
                      ent("Henry VII of England", "Q675493", role="invader"),
                      ent("Richard III of England", "Q133028", role="king")])
    st.state("route-henry85", active=True, line=chain(sea_chain(R_CHANNEL), R_WALES))
    st.state("dale", active=True, state="captured", by="t")
    st.state("shrewsbury", active=True)
    st.state("rennes", active=False)
    st.put("tudor", start=list(HARFLEUR), at=list(DALE), move="sail", via=R_CHANNEL[1:-1])
    conj(st)

    # 14 ──
    st.step("bosworth-1485", "Bosworth", "22 August 1485", """
        Richard, who knew of Henry's movements, ordered a mobilisation. The Stanleys also assembled their men.
        They had been in friendly contact with Henry but held back until a decisive moment in the battle. On 22
        August 1485 Henry's outnumbered army met Richard's at Bosworth Field, and the Stanleys' intervention for Henry
        decided it. Polydore Vergil records Richard killed fighting in the thickest press, the last English king to
        die in battle. The Duke of Norfolk was killed, and Northumberland, who took no action when signalled to help
        Richard, fled. Henry took the crown by right of conquest.""",
            date=when(1485, 8, 22), camera={"center": [-2.0, 52.7], "zoom": 6.4},
            entities=[ent(*ENGLAND, show=True), ent(*YORKH), ent(*TUDOR),
                      ent("Battle of Bosworth Field", "Q222013", role="Tudor victory"),
                      ent("Richard III of England", "Q133028", role="killed"),
                      ent("Henry VII of England", "Q675493", role="victor")])
    st.state("route-henry85", line=chain(sea_chain(R_CHANNEL), R_WALES, R_MIDLANDS[1:]))
    st.state("bosworth", active=True, state="contested")
    st.put("tudor", at=offset(BOSWORTH, east=-1500), move="march", via=R_WALES[1:] + R_MIDLANDS[1:-1])
    conj(st)
    st.put("ymain", at=offset(BOSWORTH, east=1500, north=500), state="ready")

    # 15 ──
    st.step("lincoln-1487", "The Earl of Lincoln and Lambert Simnel", "March-June 1487", """
        Richard III's nephew John de la Pole, Earl of Lincoln, left the court on 19 March 1487 for Burgundy, where
        his aunt Margaret supplied money and troops. The Yorkist exiles sailed to Ireland, and in Dublin a boy,
        Lambert Simnel, was proclaimed King Edward VI. Lincoln meant to move on England, and with Simnel, 2,000 German
        mercenaries and a large host of Irish he landed on Piel Island in Lancashire and marched toward York. Tudor
        cavalry under Sir Edward Woodville harassed the column.""",
            date=when(1487, 3, 19, end=(1487, 6)), camera={"center": [-3.8, 53.9], "zoom": 5.6},
            entities=[ent(*ENGLAND, show=True), ent(*BURGUNDY, role="Margaret's court", show=True), ent(*YORKH),
                      ent("Lordship of Ireland", "Q844250", role="Simnel proclaimed king in Dublin", show=True)])
    st.state("route-lincoln", active=True, line=sea_chain(R_IRISH_SEA))
    st.state("route-henry85", active=False)
    st.state("dublin", active=True)
    st.hide("tudor")
    st.hide("ymain")
    st.put("lincoln", at=list(DUBLIN))
    st.put("lincoln", at=[-3.2, 54.04], move="sail", via=R_IRISH_SEA[1:-1])
    conj(st)

    # 16 ──
    st.step("stoke-1487", "Stoke Field", "16 June 1487", """
        Lincoln's march avoided Henry's main army, but the two met at Stoke Field on 16 June 1487. Henry VII's army was
        far better equipped, and Jasper Tudor and the Earl of Oxford were more experienced than any Yorkist
        leader. The Yorkist force was destroyed, Lincoln was killed, and Lord Lovell vanished, probably to Scotland.
        Henry pardoned Simnel and put him to work in the royal kitchens. Stoke Field was the last military
        engagement of the Wars of the Roses, and the Tudor dynasty held England.""",
            date=when(1487, 6, 16), camera={"center": [-1.8, 53.3], "zoom": 6.2},
            entities=[ent(*ENGLAND, show=True), ent(*TUDOR), ent(*YORKH),
                      ent("Battle of Stoke Field", "Q1495481", role="Tudor victory"),
                      ent("Henry VII of England", "Q675493", role="king")])
    st.state("route-lincoln", line=chain(sea_chain(R_IRISH_SEA), R_PENNINE))
    st.state("stoke", active=True, state="contested")
    st.put("lincoln", start=[-3.2, 54.04], at=offset(STOKE, east=-1200, north=-300), move="march", via=R_PENNINE[1:-1])
    conj(st)
    st.put("tudor", at=offset(STOKE, east=1500, north=500), state="ready")

    features = [
        city("london", LONDON, "London", name="London", kind="city"),
        city("ludlow", LUDLOW, "Ludlow", name="Ludlow", kind="town"),
        city("calais", CALAIS, "Calais", name="Calais", kind="port"),
        city("dublin", DUBLIN, "Dublin", name="Dublin", kind="port"),
        city("rennes", RENNES, "Rennes", name="Rennes", kind="city"),
        city("harlech", HARLECH, "Harlech", name="Harlech", kind="town"),
        city("york", YORK, "York", name="York", kind="city"),
        city("middleham", MIDDLEHAM, "Middleham", name="Middleham", kind="town", conjectural=True),
        city("bamburgh", BAMBURGH, "Bamburgh", name="Bamburgh", kind="town"),
        city("dale", DALE, "Dale", name="Dale", kind="port"),
        city("shrewsbury", SHREWSBURY, "Shrewsbury", name="Shrewsbury", kind="town"),
        site("st-albans-1", STALB1, "First St Albans, 1455", "First Battle of St Albans", "Q842796"),
        site("blore", BLORE, "Blore Heath, 1459", "Battle of Blore Heath", "Q581401"),
        site("ludford", LUDFORD, "Ludford Bridge, 1459", "Rout of Ludford Bridge", "Q281089"),
        site("northampton", NORTHAMPTON, "Northampton, 1460", "Battle of Northampton", "Q916295"),
        site("wakefield", WAKEFIELD, "Wakefield, 1460", "Battle of Wakefield", "Q906912"),
        site("mortimer", MORTIMER, "Mortimer's Cross, 1461", "Battle of Mortimer's Cross", "Q620585"),
        site("st-albans-2", STALB2, "Second St Albans, 1461", "Second Battle of St Albans", "Q233416"),
        site("towton", TOWTON, "Towton, 1461", "Battle of Towton", "Q634629"),
        site("hexham", HEXHAM, "Hexham, 1464", "Battle of Hexham", "Q1635231"),
        site("edgcote", EDGCOTE, "Edgcote, 1469", "Battle of Edgcote", "Q1849818"),
        site("barnet", BARNET, "Barnet, 1471", "Battle of Barnet", "Q1428169"),
        site("tewkesbury", TEWKESBURY, "Tewkesbury, 1471", "Battle of Tewkesbury", "Q1337059"),
        site("bosworth", BOSWORTH, "Bosworth, 1485", "Battle of Bosworth Field", "Q222013"),
        site("stoke", STOKE, "Stoke Field, 1487", "Battle of Stoke Field", "Q1495481"),
        march("route-margaret61", "Margaret's march south, 1461", chain(R_MARGARET61), side="l"),
        march("route-readeption", "Warwick's landing, 1470", chain([DARTMOUTH, (-3.5, 50.7), (-2.7, 51.0)]), side="l"),
        march("route-edward71", "Edward's return, 1471", chain(R_EDWARD71, R_BARNET, R_TEWK_Y[1:]), side="y"),
        march("route-margaret71", "Margaret's march to Tewkesbury, 1471", chain(R_TEWK_L), side="l"),
        march("route-henry85", "Henry Tudor's route, 1485", chain(sea_chain(R_CHANNEL), R_WALES, R_MIDLANDS[1:]), side="t"),
        march("route-lincoln", "Lincoln's route, 1487", chain(sea_chain(R_IRISH_SEA), R_PENNINE), side="y"),
    ]

    return st.doc(
        schema=3, slug="wars-of-the-roses", kind="war",
        entity={"name": "Wars of the Roses", "wikidata": "Q127751"},
        title="The Wars of the Roses, 1455-1487", date_label="1455-1487", year=1455,
        period={"start": {"year": 1455, "month": 5}, "end": {"year": 1487, "month": 6}},
        camera={"center": [-1.8, 52.7], "zoom": 5.2},
        intro="""Between 1455 and 1487 two branches of the Plantagenet family, York and Lancaster, fought for the English
            crown. The troubles behind it were the strains of the Hundred Years' War, powerful nobles with private
            retinues, and the mental instability of Henry VI of Lancaster, which revived the interest of his cousin
            Richard, Duke of York, in a claim to the throne. Fighting began at St Albans in 1455. It then ran through a
            Yorkist triumph at Towton, Warwick's rebellion and the brief restoration of Henry in 1470, and Edward IV's
            recovery of the throne at Barnet and Tewkesbury. It ended after Richard III's death at Bosworth and the
            defeat of a Yorkist pretender at Stoke Field.""",
        outcome="""The Tudors won. Henry VII took the throne at Bosworth in 1485, united the rival houses by marrying
            Elizabeth of York, and in 1487 defeated the remaining Yorkist opposition at Stoke Field.""",
        uncertainty="""Army routes, the positions of units between battles, Ravenspurn (placed at Spurn Head, since its
            site is lost to the sea), Middleham and the Channel and Irish Sea crossings are reconstructions. York's
            army at the first St Albans is put at 3,000 to 7,000, and also at 3,000. Mortimer's Cross is dated
            2 February 1461, though some sources give 3 February. Recent research holds that Wakefield was a
            small-scale skirmish rather than a battle, ending in the capture and then the deaths of York, Rutland and
            Salisbury. Edgcote is dated 26 July 1469 in one account and 24 July in another. The order that shut
            Gloucester's gates to Margaret is credited to letters from Henry VI in one account and to messages from
            Edward IV in another. How Henry VI died is uncertain: a chronicle favourable to Edward IV blamed melancholy
            at his son's death, but it is widely suspected that Edward ordered his murder. One account puts a large
            Scottish contingent in Henry Tudor's force; another traces the Scots to John Major's history of 1521 and
            notes that later English historians do not mention them. At Stoke, one account has Henry's army
            outnumbered; another has it outnumbering the Yorkists, 12,000 to 8,000, after reinforcements arrived.
            Stoke counts as the end of the wars, though Henry VII later faced Perkin Warbeck's rebellion in the 1490s.""",
        legend=[{"swatch": "#b91c1c", "label": "Lancastrian forces and routes", "style": "line"},
                {"swatch": "#64748b", "label": "Yorkist forces and routes", "style": "line"},
                {"swatch": "#15803d", "label": "Tudor forces and routes", "style": "line"}],
        sources=[{"title": "Wars of the Roses - Wikipedia", "url": "https://en.wikipedia.org/wiki/Wars_of_the_Roses", "kind": "web"},
                 {"title": "First Battle of St Albans - Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Battle_of_St_Albans", "kind": "web"},
                 {"title": "Battle of Barnet - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Barnet", "kind": "web"},
                 {"title": "Battle of Tewkesbury - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Tewkesbury", "kind": "web"},
                 {"title": "Battle of Bosworth Field - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Bosworth_Field", "kind": "web"},
                 {"title": "Battle of Stoke Field - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Stoke_Field", "kind": "web"}],
        sides=[{"id": "y", "name": "House of York", "color": "#64748b", "polity": {"name": YORKH[0], "wikidata": YORKH[1]}},
               {"id": "l", "name": "House of Lancaster", "color": "#b91c1c", "polity": {"name": LANC[0], "wikidata": LANC[1]}},
               {"id": "t", "name": "House of Tudor", "color": "#15803d", "polity": {"name": TUDOR[0], "wikidata": TUDOR[1]}}],
        units=[{"id": "ymain", "side": "y", "kind": "army", "label": "Yorkist army"},
               {"id": "ywarwick", "side": "y", "kind": "army", "label": "Warwick's army"},
               {"id": "yedward", "side": "y", "kind": "army", "label": "Edward's army, 1461"},
               {"id": "yroyal", "side": "y", "kind": "army", "label": "Royal army, 1469"},
               {"id": "lmain", "side": "l", "kind": "army", "label": "Lancastrian army"},
               {"id": "lroyal", "side": "l", "kind": "army", "label": "Royal army, 1459"},
               {"id": "linvasion", "side": "l", "kind": "army", "label": "Warwick and Clarence"},
               {"id": "lwarwick", "side": "l", "kind": "army", "label": "Warwick's army, 1471"},
               {"id": "tudor", "side": "t", "kind": "army", "label": "Henry Tudor's army"},
               {"id": "lincoln", "side": "y", "kind": "army", "label": "Lincoln's army"}],
        features=features,
    )
