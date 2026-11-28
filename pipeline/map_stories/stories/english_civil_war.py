"""English Civil War, 1642-1651 — map story builder (schema 3, war).
Sources: the Wikipedia articles on the war and on its battles and sieges (Edgehill, Marston Moor, Naseby,
Preston, Dunbar, Worcester and others), read through `brief` and `research`.
Anchors: battle sites and towns from their P625 or the town's own OSM point; reconstructed: the army marches
between sites (the sources give only the endpoints and a few waypoints), the Royalist and Scottish-occupation
regions, and a few sites marked conjectural (Turnham Green, Powick Bridge, Adwalton Moor, Roundway Down, Langport)."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) ──
NOTTINGHAM = (-1.150, 52.953)
SHREWSBURY = (-2.754, 52.708)
STAFFORD = (-2.117, 52.805)
NORTHAMPTON = (-0.900, 52.240)
WORCESTER = (-2.221, 52.189)        # Battle of Worcester P625
EDGEHILL = (-1.484, 52.140)         # P625
BANBURY = (-1.340, 52.060)
TURNHAM = (-0.254, 51.493)          # conjectural: the green in west London
OXFORD = (-1.258, 51.752)
LONDON = (-0.128, 51.507)
HULL = (-0.339, 53.744)
BRISTOL = (-2.597, 51.454)
GLOUCESTER = (-2.244, 51.864)       # siege P625
AYLESBURY = (-0.812, 51.817)
NEWBURY = (-1.335, 51.414)          # Second Newbury P625
YORK = (-1.074, 53.966)
MARSTON = (-1.254, 53.962)          # P625
EXETER = (-3.527, 50.726)
LOSTWITHIEL = (-4.667, 50.408)      # P625
LEICESTER = (-1.133, 52.636)
NASEBY = (-0.995, 52.416)           # P625
TAUNTON = (-3.103, 51.015)
LANGPORT = (-2.828, 51.038)
SOUTHWELL = (-0.955, 53.078)
NEWARK = (-0.809, 53.076)
MAIDSTONE = (0.523, 51.275)
COLCHESTER = (0.899, 51.890)
PEMBROKE = (-4.909, 51.674)
CARLISLE = (-2.936, 54.895)
PRESTON = (-2.679, 53.753)          # P625
KENDAL = (-2.745, 54.330)
DUBLIN = (-6.261, 53.349)
DROGHEDA = (-6.352, 53.715)
RATHMINES = (-6.265, 53.322)        # Rathmines, south Dublin
EDINBURGH = (-3.188, 55.953)
BERWICK = (-2.000, 55.770)
DUNBAR = (-2.484, 55.984)           # P625
STIRLING = (-3.936, 56.118)
INVERKEITHING = (-3.398, 56.031)
PERTH = (-3.430, 56.396)
ADWALTON = (-1.700, 53.750)         # conjectural
ROUNDWAY = (-1.970, 51.370)         # conjectural, near Devizes
POWICK = (-2.215, 52.165)           # conjectural, Teme crossing south of Worcester
ENG = ("Kingdom of England", "Q179876")
PARL = ("Parliament of England", "Q1130737")
COMMON = ("Commonwealth of England", "Q330362")
COV = ("Covenanters", "Q1138040")
NMA = ("New Model Army", "Q1432954")

# ── routes grow by joining segments ──
R1 = [NOTTINGHAM, STAFFORD, SHREWSBURY]
R2 = [SHREWSBURY, (-2.0, 52.45), EDGEHILL, BANBURY, TURNHAM, OXFORD]
R3 = [OXFORD, BRISTOL, GLOUCESTER, NEWBURY]
R4 = [NEWBURY, OXFORD, LEICESTER, NASEBY]
R5 = [NASEBY, OXFORD, SOUTHWELL]
C1 = [PEMBROKE, (-1.5, 52.6), (-1.5, 54.0), PRESTON]
C2 = [DUBLIN, DROGHEDA]
C3 = [BERWICK, EDINBURGH, DUNBAR]
C4 = [DUNBAR, INVERKEITHING, PERTH]
S1 = [STIRLING, (-3.5, 55.6), CARLISLE, KENDAL, PRESTON, WORCESTER]


def build() -> dict:
    st = Story()

    # 1 ── the standard and the first skirmish
    st.step("standard", "The standard at Nottingham", "August-September 1642", """In January 1642 Charles left London, and a summer of failed
        letters followed. At Hull the governor, John Hotham, shut the gates on the king and held the magazine for
        Parliament. On 22 August Charles raised his standard at Nottingham with some 2,000 horse and a few Yorkshire
        foot, then went west to Shrewsbury, where support in the Severn valley and North Wales seemed strongest.
        Parliament had named the Earl of Essex its general in June, and in September his army moved west towards
        Worcester. There Prince Rupert's horse beat a Parliamentary detachment at Powick Bridge, the war's first
        major skirmish.""",
            date=when(1642, 8, end=(1642, 9)), camera={"center": [-1.8, 52.7], "zoom": 6.0},
            entities=[ent(*ENG, role="the kingdom at war", show=True),
                      ent("Charles I of England", "Q81506", role="king"),
                      ent("Robert Devereux, 3rd Earl of Essex", "Q2701696", role="Parliament's general"),
                      ent("Prince Rupert of the Rhine", "Q76930", role="Royalist cavalry commander"),
                      ent("Battle of Powick Bridge", "Q586189", role="first cavalry clash")])
    st.state("route-royal", active=True, line=chain(R1))
    for f in ("nottingham", "shrewsbury", "hull", "worcester", "powick"):
        st.state(f, active=True)
    st.put("royal", start=list(NOTTINGHAM), at=list(SHREWSBURY), move="march", via=[STAFFORD])
    conj(st)
    st.put("essex", start=list(NORTHAMPTON), at=list(WORCESTER), move="march", via=[(-1.5, 52.4)])
    conj(st)
    st.note(offset(HULL, east=-12_000, north=-4_000), "Hull refuses the king", "event")

    # 2 ── Edgehill and Turnham Green
    st.step("edgehill", "Edgehill and the road to London", "October-November 1642", """Late on 22 October the two armies found each other close by, and
        the next day they fought below Edge Hill in Warwickshire. The Royalists came down the slope, Parliament's
        guns opened fire, and the Royalists attacked; both sides were raw, many men fled or fell to looting the
        baggage, and neither gained the day. The king pressed on towards London, but Essex's army reinforced the
        city militia first. On 13 November the two forces faced
        each other at Turnham Green, and Charles, outnumbered, drew back to Oxford for the winter. It became his war
        capital, and the quick victory that either side had hoped for was gone.""",
            date=when(1642, 10, end=(1642, 11)), camera={"center": [-1.3, 52.0], "zoom": 6.4},
            entities=[ent("Battle of Edgehill", "Q1478525", role="inconclusive pitched battle"),
                      ent("Battle of Turnham Green", "Q4872612", role="stand-off before London"),
                      ent(*PARL, role="held London", show=True)])
    st.state("route-royal", line=chain(R1, R2))
    for f in ("edgehill", "turnham", "oxford", "london"):
        st.state(f, active=True)
    st.put("royal", at=list(OXFORD), move="march", via=[(-2.0, 52.45), EDGEHILL, BANBURY, TURNHAM])
    conj(st)
    st.put("essex", at=list(LONDON), move="march", via=[EDGEHILL, AYLESBURY])
    conj(st)

    # 3 ── the Royalist summer of 1643
    st.step("summer1643", "A Royalist summer", "June-July 1643", """The early part of the war went well for the king. In Yorkshire the Earl of
        Newcastle won at Adwalton Moor on 30 June and took most of the county. In the west, Royalist victories at
        Lansdowne and then Roundway Down on 13 July, where Wilmot's horse smashed Waller's army, secured the
        south-west, and Rupert stormed Bristol on 26 July. John Hampden had died of wounds from Chalgrove Field in
        June, and Cromwell, with his new troop of Ironsides, won at Gainsborough in July. Royalist territory around
        Oxford, Bristol and the north now looked strong, and the port of Bristol gave the king links with his
        supporters in Ireland.""",
            date=when(1643, 6, end=(1643, 7)), camera={"center": [-2.2, 52.6], "zoom": 5.6},
            entities=[ent("Battle of Roundway Down", "Q1406897", role="decisive Royalist cavalry victory"),
                      ent("Battle of Adwalton Moor", "Q2475657", role="Royalists take most of Yorkshire"),
                      ent(*ENG, role="Royalist and Parliamentary halves", show=True)])
    st.state("route-royal", line=chain(R1, R2, [OXFORD, BRISTOL]))
    for f in ("adwalton", "roundway", "bristol", "royal-core"):
        st.state(f, active=True)
    st.put("royal", at=list(BRISTOL), move="march")
    conj(st)

    # 4 ── Gloucester and First Newbury
    st.step("gloucester", "Gloucester and Newbury", "August-September 1643", """After Bristol Charles besieged Gloucester from 10 August, hoping to take
        control of the Severn valley. Edward Massey held out, raiding the besiegers; the royal guns proved too weak,
        and the Royalist miners were nearing the east gate, with the defenders almost out of powder, when Essex's
        relief army arrived from London and forced the siege to be lifted on 5 September.
        On the way home he found the king across his road at Newbury, and on 20 September fought his way through
        and returned to London in triumph. It was the turning point of that year: the Royalist advance was
        checked, and Parliament turned to Scotland for help.""",
            date=when(1643, 8, end=(1643, 9)), camera={"center": [-1.8, 51.7], "zoom": 6.6},
            entities=[ent("Siege of Gloucester", "Q7510051", role="Royalists fail to take the city"),
                      ent("First Battle of Newbury", "Q2058454", role="Essex forces his way home")])
    st.state("route-royal", line=chain(R1, R2, R3))
    for f in ("gloucester", "newbury1"):
        st.state(f, active=True)
    st.put("royal", at=list(NEWBURY), move="march", via=[GLOUCESTER])
    conj(st)
    st.put("essex", at=list(NEWBURY), move="march", via=[AYLESBURY, GLOUCESTER])
    conj(st)

    # 5 ── Marston Moor
    st.step("marston", "Marston Moor", "July 1644", """In 1644 the Covenanters of Scotland joined Parliament, and an allied army of Fairfax,
        Manchester and the Earl of Leven besieged York, held for the king by the Marquess of Newcastle. Prince Rupert marched
        through the north-west and across the Pennines to relieve it, and on 1 July outmanoeuvred the besiegers. The next
        day he chose to fight at Marston Moor, outnumbered. Towards evening the allies struck first; Cromwell's
        cavalry broke the Royalist horse and Leven's infantry destroyed what was left. It was the largest battle of
        the war, and the north of England was lost to the king.""",
            date=when(1644, 7), camera={"center": [-1.8, 53.6], "zoom": 6.4},
            entities=[ent("Battle of Marston Moor", "Q326417", role="the largest battle of the war"),
                      ent("Alexander Leslie, 1st Earl of Leven", "Q1376604", role="Scottish commander"),
                      ent("Oliver Cromwell", "Q44279", role="cavalry commander"),
                      ent(*COV, role="Scottish allies of Parliament", show=True)])
    st.state("route-royal", line=chain(R1, R2, R3))
    for f in ("york", "marston", "north-gain"):
        st.state(f, active=True)
    st.hide("royal")
    st.hide("essex")
    st.put("eastern", at=offset(YORK, east=-8_000, north=-6_000))
    st.put("scots", at=offset(YORK, east=6_000, north=-7_000))
    st.put("rupert", start=list(SHREWSBURY), at=list(MARSTON), move="march", via=[(-2.7, 53.5), (-2.2, 53.95)])
    conj(st)

    # 6 ── Lostwithiel
    st.step("lostwithiel", "Lostwithiel", "August-September 1644", """While the north fell, the king turned on Essex in the south-west. Essex
        had marched into Cornwall, and the Royalists boxed him into the Fowey valley around Lostwithiel through thirteen
        days of fighting from 21 August. Most of the cavalry broke out and Essex escaped by fishing boat to
        Plymouth, but between five and six thousand foot had to surrender, and were sent off without arms. It is
        counted among Parliament's worst defeats of the whole war. It left the south-west in the king's hands until
        early 1646, and with Second Newbury it pushed Parliament towards the Self-denying Ordinance and a new army.""",
            date=when(1644, 8, end=(1644, 9)), camera={"center": [-3.2, 51.0], "zoom": 6.6},
            entities=[ent("Battle of Lostwithiel", "Q4871603", role="a Parliamentary army surrenders")])
    st.state("route-royal", line=chain(R1, R2, R3, [OXFORD, EXETER, LOSTWITHIEL]))
    for f in ("lostwithiel", "exeter"):
        st.state(f, active=True)
    st.hide("rupert")
    st.hide("scots")
    st.hide("eastern")
    st.put("royal", start=list(OXFORD), at=offset(LOSTWITHIEL, east=-4_000, north=8_000), move="march", via=[EXETER])
    conj(st)
    st.put("essex", at=offset(LOSTWITHIEL, east=5_000, north=-6_000), start=list(LONDON), move="march", via=[(-1.8, 51.0), EXETER])
    conj(st)

    # 7 ── Second Newbury and the road to the New Model
    st.step("newbury2", "Second Newbury", "October 1644", """On 27 October Waller and Manchester tried to catch the king at Newbury in a pincer, attacking
        from both sides at once. The attacks were badly timed, the Royalists beat them off, and the king slipped away
        by night towards Oxford with the Parliamentary army too tired to cut him off. The fight was indecisive, but
        the quarrels among Parliament's generals that followed led, over the winter, to the Self-denying Ordinance, in
        which members of both Houses gave up their commands, and to the creation of a new, professional army
        under Fairfax.""",
            date=when(1644, 10), camera={"center": [-1.5, 51.6], "zoom": 7.0},
            entities=[ent("Second Battle of Newbury", "Q2031282", role="indecisive; led to army reform"),
                      ent("Edward Montagu, 2nd Earl of Manchester", "Q2702018", role="Parliamentary commander"),
                      ent("William Waller", "Q333673", role="Parliamentary commander")])
    st.state("route-royal", line=chain(R1, R2, R3, [OXFORD, EXETER, LOSTWITHIEL], [LOSTWITHIEL, EXETER, NEWBURY, OXFORD]))
    st.state("newbury2", active=True)
    st.hide("essex")
    st.put("royal", at=list(OXFORD), start=list(LOSTWITHIEL), move="march", via=[EXETER, NEWBURY])
    conj(st)
    st.put("waller", at=offset(NEWBURY, east=-4_000, north=1_000))

    # 8 ── the New Model Army
    st.step("nma", "The New Model Army", "April-May 1645", """Parliament reorganised its forces in 1645 into the New Model Army, with
        Fairfax in command and Cromwell leading the horse. It marched west to relieve Taunton, was recalled to besiege
        Oxford, and then told to find the king's army instead. On 31 May the Royalists stormed Leicester, a town
        between the king's strongholds at Oxford and Newark. Though heavily outnumbered, Charles and Lord Digby
        dismissed the New Model and were eager for battle, against Rupert's advice. The two armies were closing on
        each other across the Midlands.""",
            date=when(1645, 4, end=(1645, 5)), camera={"center": [-1.4, 52.2], "zoom": 6.4},
            entities=[ent(*NMA, role="Parliament's new field army", show=True),
                      ent("Thomas Fairfax", "Q550612", role="commander of the New Model Army")])
    st.state("route-royal", line=chain(R1, R2, R3, [OXFORD, EXETER, LOSTWITHIEL], [LOSTWITHIEL, EXETER, NEWBURY, OXFORD], [OXFORD, LEICESTER]))
    for f in ("leicester", "taunton", "newark"):
        st.state(f, active=True)
    st.hide("waller")
    st.put("royal", at=list(LEICESTER), move="march")
    conj(st)
    st.put("nma", start=list(LONDON), at=list(OXFORD), move="march", via=[NEWBURY, TAUNTON])
    conj(st)

    # 9 ── Naseby
    st.step("naseby", "Naseby", "14 June 1645", """On 14 June the Royalists, heavily outnumbered, chose to stand at Naseby in
        Northamptonshire. Their foot drove back Skippon's infantry, and Rupert's horse swept the Parliamentary left
        but chased off the field. On the other wing Cromwell routed the northern horse and turned his reserves on
        the flank and rear of the king's foot. The Royalist army collapsed:
        over four and a half thousand foot were captured and marched through London. The king also lost his guns,
        baggage and private papers, which showed his dealings with Irish Catholics and foreign soldiers; Parliament
        published them as The King's Cabinet Opened.""",
            date=when(1645, 6), camera={"center": [-1.0, 52.4], "zoom": 8.0},
            entities=[ent("Battle of Naseby", "Q949724", role="the king's army destroyed"),
                      ent("Oliver Cromwell", "Q44279", role="commanded the horse"),
                      ent(*NMA, role="victors", show=True)])
    st.state("route-royal", line=chain(R1, R2, R3, [OXFORD, EXETER, LOSTWITHIEL], [LOSTWITHIEL, EXETER, NEWBURY, OXFORD], R4))
    st.state("naseby", active=True)
    st.put("royal", at=offset(NASEBY, east=-3_000, north=3_000), move="march")
    st.put("nma", at=offset(NASEBY, east=3_000, north=-3_000), move="march", via=[(-1.2, 52.1)])
    conj(st)

    # 10 ── Langport and the end of the first war
    st.step("langport", "Langport and the king's surrender", "July 1645-June 1646","""The New Model followed up at once. On 10 July at Langport in Somerset it
        destroyed Goring's army, the last Royalist field force, and Bristol, with Prince Rupert inside, surrendered
        in September. Charles tried to hold an axis between Oxford and Newark, but his strength was gone. In May 1646
        he gave himself up to the Scottish army at Southwell in Nottinghamshire, and the Scots later handed him to
        Parliament. That ended the First Civil War; Oxford, which had held out under siege, was given up in June.""",
            date=when(1645, 7, end=(1646, 6)), camera={"center": [-1.8, 52.3], "zoom": 5.8},
            entities=[ent("Battle of Langport", "Q689433", role="last Royalist field army destroyed"),
                      ent("George Goring, Lord Goring", "Q5539827", role="Royalist commander"),
                      ent("Siege of Oxford", "Q7510289", role="the war capital falls"),
                      ent("First English Civil War", "Q3142505", role="ends 1646")])
    st.state("route-royal", line=chain(R1, R2, R3, [OXFORD, EXETER, LOSTWITHIEL], [LOSTWITHIEL, EXETER, NEWBURY, OXFORD], R4, R5))
    for f in ("langport", "southwell"):
        st.state(f, active=True)
    st.state("oxford", state="captured", by="p")
    st.state("royal-core", active=False)
    st.put("goring", at=list(LANGPORT))
    st.put("nma", at=offset(LANGPORT, east=5_000, north=3_000), move="march", via=[OXFORD, (-2.4, 51.3)])
    conj(st)
    st.put("royal", at=list(SOUTHWELL), move="march", via=[OXFORD, (-1.1, 52.4)])
    conj(st)

    # 11 ── 1648
    st.step("second-war", "The Second Civil War", "May-July 1648", """Charles made a secret Engagement with the Scots in December 1647, promising them
        church reform if they invaded on his behalf. The next summer risings broke out in Kent, Essex, Cumberland
        and Wales, where unpaid Parliamentary troops changed sides. Fairfax beat the Kentish rebels at Maidstone on 1 June
        and shut the Essex Royalists in Colchester, which held for eleven weeks. In Wales Horton won at St Fagans on
        8 May, and Cromwell took Pembroke, where the leaders surrendered on 11 July.""",
            date=when(1648, 5, end=(1648, 7)), camera={"center": [-2.0, 52.0], "zoom": 5.8},
            entities=[ent("Battle of Maidstone", "Q4871639", role="Kentish rising crushed"),
                      ent("Siege of Colchester", "Q4924393", role="eleven-week siege"),
                      ent(*PARL, role="held the south", show=True)])
    st.state("royal-core", active=False)
    st.state("north-gain", active=False)
    for f in ("maidstone", "colchester", "pembroke"):
        st.state(f, active=True)
    st.hide("royal")
    st.hide("nma")
    st.hide("goring")
    st.put("fairfax", start=list(MAIDSTONE), at=offset(COLCHESTER, east=-4_000, north=-4_000), move="march", via=[(0.2, 51.6)])
    conj(st)
    st.put("cromwell", at=offset(PEMBROKE, east=4_000, north=3_000))

    # 12 ── Preston
    st.step("preston", "Preston", "August 1648", """The Scottish army under the Duke of Hamilton crossed at Carlisle on 8 July and
        moved south down the west coast, perhaps 24,000 men with English Royalists, while small Parliamentary forces
        fell back. Cromwell, free after Pembroke, brought some 9,000 across the Pennines from north Yorkshire and
        struck the long, strung-out Royalist column at Preston on 17 August. Several days of running fighting,
        mostly at Walton-le-Dale, broke Hamilton's army, and Colchester surrendered soon after. This ended the Second
        Civil War; the king's fate was now in the army's hands.""",
            date=when(1648, 8), camera={"center": [-2.4, 54.0], "zoom": 6.6},
            entities=[ent("Battle of Preston", "Q510943", role="Cromwell destroys the Scottish army"),
                      ent("Oliver Cromwell", "Q44279", role="Parliamentary lieutenant-general"),
                      ent(*COV, role="Engager army under Hamilton", show=True)])
    st.state("route-cromwell", active=True, line=chain(C1))
    for f in ("preston", "carlisle"):
        st.state(f, active=True)
    st.state("colchester", state="captured", by="p")
    st.put("hamilton", start=list(CARLISLE), at=offset(PRESTON, east=1_000, north=-3_000), move="march", via=[KENDAL])
    conj(st)
    st.put("cromwell", at=offset(PRESTON, east=5_000, north=3_000), move="march", via=[(-1.5, 52.6), (-1.5, 54.0)])
    conj(st)
    st.hide("fairfax")

    # 13 ── 1649 Ireland
    st.step("ireland", "The king's execution and Ireland", "January-September 1649", """Parliament tried Charles for treason and he was executed on 30 January 1649;
        England became a Commonwealth. In Ireland the Confederates allied with the English Royalists under Ormonde,
        who besieged Dublin but were routed at Rathmines on 2 August. Cromwell landed at Dublin on 15 August with an
        army and in September stormed Drogheda. Hugh Peters, a chaplain on Cromwell's council of war, put the dead
        at 3,552, about 2,800 of them soldiers; Royalist and later Irish accounts claimed far more civilians. The
        massacre is still remembered in Ireland, and the conquest, followed by large land confiscations, dragged
        on until 1653.""",
            date=when(1649, 1, end=(1649, 9)), camera={"center": [-6.2, 53.5], "zoom": 7.4},
            entities=[ent(*COMMON, role="the republic", show=True),
                      ent("Siege of Drogheda", "Q815234", role="storming and massacre"),
                      ent("Oliver Cromwell", "Q44279", role="commander in Ireland")])
    st.state("route-ireland", active=True)
    for f in ("dublin", "drogheda"):
        st.state(f, active=True)
    st.hide("hamilton")
    st.hide("cromwell")
    st.put("nma-ire", at=list(DUBLIN))
    st.put("nma-ire", at=list(DROGHEDA), move="march")
    st.note(RATHMINES, "Rathmines, 2 Aug 1649", "clash")

    # 14 ── Dunbar
    st.step("dunbar", "Dunbar", "June-September 1650", """The Scots proclaimed Charles II king, and Cromwell returned from Ireland and crossed
        into Scotland on 22 July 1650 with over 16,000 men. David Leslie's Scots refused battle at Edinburgh, stripping the
        land of food, and disease and hunger wore the English down until they fell back on the port of Dunbar. Leslie
        followed and held Doon Hill above the town. Before dawn on 3 September Cromwell struck the Scots' north-eastern
        flank: the horse broke, the foot suffered heavily, and at least 6,000 prisoners were taken. The English entered
        Edinburgh and held much of southern Scotland by year's end.""",
            date=when(1650, 6, end=(1650, 9)), camera={"center": [-3.0, 56.0], "zoom": 7.6},
            entities=[ent("Battle of Dunbar", "Q2605977", role="decisive English victory"),
                      ent("David Leslie, 1st Lord Newark", "Q4259456", role="Scottish commander"),
                      ent("Charles II of England", "Q122553", role="king recognised by the Scots"),
                      ent(*COV, role="Scottish government", show=True),
                      ent(*COMMON, role="invaders", show=True)])
    st.state("route-scotland", active=True)
    for f in ("edinburgh", "dunbar", "scot-occ"):
        st.state(f, active=True)
    st.hide("nma-ire")
    st.put("nma-sco", start=list(BERWICK), at=list(DUNBAR), move="march", via=[EDINBURGH])
    conj(st)
    st.put("leslie", start=list(EDINBURGH), at=offset(DUNBAR, east=-4_000, north=-5_000), move="march")
    conj(st)

    # 15 ── 1651 campaign
    st.step("inverkeithing", "Inverkeithing and the march south", "July-August 1651", """For almost a year the Scots held the choke point at Stirling. On
        17 July 1651 about 1,600 English soldiers crossed the Forth in flat-bottomed boats and landed at
        North Queensferry; on 20 July Lambert beat the Scots under Holborne at Inverkeithing. Cromwell shipped most
        of his army across and marched on Perth, threatening the Scottish army's supplies. Charles II and Leslie
        took the Scottish army south into England, hoping to raise the Royalists. Cromwell followed, leaving
        George Monck to finish the conquest of Scotland; Stirling fell on 14 August.""",
            date=when(1651, 7, end=(1651, 8)), camera={"center": [-3.2, 55.6], "zoom": 6.6},
            entities=[ent("Battle of Inverkeithing", "Q2887993", role="the English outflank Stirling"),
                      ent("Charles II of England", "Q122553", role="leads the Scots into England")])
    st.state("route-charles2", active=True, line=chain(S1[:3]))
    for f in ("inverkeithing", "stirling"):
        st.state(f, active=True)
    # deliberate arrow-start lint: after Dunbar the English held Edinburgh and Leslie held Stirling for a year
    st.put("nma-sco", start=list(EDINBURGH), at=list(PERTH), move="march", via=[INVERKEITHING])
    conj(st)
    st.put("leslie", start=list(STIRLING), at=list(CARLISLE), move="march", via=[(-3.5, 55.6)])
    conj(st)

    # 16 ── Worcester
    st.step("worcester", "Worcester", "August-September 1651", """The Scottish army marched by the west coast road through Lancashire to the
        Severn, but English Royalists joined in far smaller numbers than Charles had hoped. At Worcester, on 3
        September 1651, the anniversary of Dunbar, Cromwell, with about 28,000 men against some 16,000, attacked from
        east and south-west across the Severn and Teme. After fierce fighting at the crossings and a storm of the
        great redoubt east of the city, the Royalist army collapsed. Charles escaped and reached France by way of
        safe houses and an oak tree; Parliament was left in control of England.""",
            date=when(1651, 8, end=(1651, 9)), camera={"center": [-2.5, 53.7], "zoom": 5.8},
            entities=[ent("Battle of Worcester", "Q1116626", role="the last major battle"),
                      ent("Charles II of England", "Q122553", role="defeated, escapes to France"),
                      ent(*COMMON, role="victors", show=True)])
    st.state("route-charles2", line=chain(S1))
    for f in ("worcester", "worcester-battle", "preston"):
        st.state(f, active=True)
    st.put("leslie", at=offset(WORCESTER, east=-3_000, north=2_000), move="march", via=[KENDAL, PRESTON])
    conj(st)
    st.put("nma-sco", at=offset(WORCESTER, east=6_000, north=1_000), move="march", via=[BERWICK, YORK])
    conj(st)

    features = [
        city("london", LONDON, "London", name="London", kind="city"),
        city("oxford", OXFORD, "Oxford", name="Oxford", qid="Q34217", kind="city"),
        city("nottingham", NOTTINGHAM, "Nottingham", name="Nottingham", kind="city"),
        city("shrewsbury", SHREWSBURY, "Shrewsbury", name="Shrewsbury", kind="city"),
        city("hull", HULL, "Hull", name="Kingston upon Hull", kind="port"),
        city("worcester", WORCESTER, "Worcester", name="Worcester", qid="Q1646181", kind="city"),
        city("bristol", BRISTOL, "Bristol", name="Bristol", kind="port"),
        city("york", YORK, "York", name="York", qid="Q42462", kind="city"),
        city("exeter", EXETER, "Exeter", name="Exeter", kind="city"),
        city("leicester", LEICESTER, "Leicester", name="Leicester", kind="city"),
        city("taunton", TAUNTON, "Taunton", name="Taunton", kind="town"),
        city("newark", NEWARK, "Newark", name="Newark-on-Trent", kind="town"),
        city("southwell", SOUTHWELL, "Southwell", name="Southwell", kind="town"),
        city("maidstone", MAIDSTONE, "Maidstone", name="Maidstone", kind="town"),
        city("colchester", COLCHESTER, "Colchester", name="Colchester", kind="town"),
        city("pembroke", PEMBROKE, "Pembroke", name="Pembroke", kind="town"),
        city("carlisle", CARLISLE, "Carlisle", name="Carlisle", kind="city"),
        city("dublin", DUBLIN, "Dublin", name="Dublin", kind="port"),
        city("drogheda", DROGHEDA, "Drogheda", name="Drogheda", kind="port"),
        city("edinburgh", EDINBURGH, "Edinburgh", name="Edinburgh", kind="city"),
        city("stirling", STIRLING, "Stirling", name="Stirling", kind="town"),
        site("powick", POWICK, "Powick Bridge, Sept 1642", "Battle of Powick Bridge", "Q586189", conjectural=True),
        site("edgehill", EDGEHILL, "Edgehill, 23 Oct 1642", "Battle of Edgehill", "Q1478525"),
        site("turnham", TURNHAM, "Turnham Green, 13 Nov 1642", "Battle of Turnham Green", "Q4872612", conjectural=True),
        site("adwalton", ADWALTON, "Adwalton Moor, 30 June 1643", "Battle of Adwalton Moor", "Q2475657", conjectural=True),
        site("roundway", ROUNDWAY, "Roundway Down, 13 July 1643", "Battle of Roundway Down", "Q1406897", conjectural=True),
        site("gloucester", GLOUCESTER, "Gloucester, siege Aug-Sept 1643", "Siege of Gloucester", "Q7510051"),
        site("newbury1", offset(NEWBURY, east=-1_000, north=-2_000), "First Newbury, 20 Sept 1643", "First Battle of Newbury", "Q2058454", conjectural=True),
        site("marston", MARSTON, "Marston Moor, 2 July 1644", "Battle of Marston Moor", "Q326417"),
        site("lostwithiel", LOSTWITHIEL, "Lostwithiel, Aug-Sept 1644", "Battle of Lostwithiel", "Q4871603"),
        site("newbury2", NEWBURY, "Second Newbury, 27 Oct 1644", "Second Battle of Newbury", "Q2031282"),
        site("naseby", NASEBY, "Naseby, 14 June 1645", "Battle of Naseby", "Q949724"),
        site("langport", LANGPORT, "Langport, 10 July 1645", "Battle of Langport", "Q689433", conjectural=True),
        site("preston", PRESTON, "Preston, 17-19 Aug 1648", "Battle of Preston", "Q510943"),
        site("dunbar", DUNBAR, "Dunbar, 3 Sept 1650", "Battle of Dunbar", "Q2605977"),
        site("inverkeithing", INVERKEITHING, "Inverkeithing, 20 July 1651", "Battle of Inverkeithing", "Q2887993"),
        site("worcester-battle", offset(WORCESTER, east=1_500, north=1_000), "Worcester, 3 Sept 1651", "Battle of Worcester", "Q1116626"),
        march("route-royal", "King Charles's marches, 1642-46", chain(R1, R2, R3, [OXFORD, EXETER, LOSTWITHIEL], [LOSTWITHIEL, EXETER, NEWBURY, OXFORD], R4, R5), route_kind="campaign"),
        march("route-cromwell", "Cromwell's march to Preston, 1648", chain(C1), route_kind="campaign"),
        march("route-ireland", "Cromwell in Ireland, 1649", chain(C2), route_kind="campaign"),
        march("route-scotland", "Cromwell's invasion of Scotland, 1650", chain(C3), route_kind="campaign"),
        march("route-charles2", "Charles II's march to Worcester, 1651", chain(S1), route_kind="campaign"),
        region("royal-core", "extent", "Royalist-held lands, 1643", hull(OXFORD, BRISTOL, SHREWSBURY, EXETER, NEWARK, km=25), side="r", conjectural=True),
        region("north-gain", "front", "Parliament's gains in the north, 1644", hull(YORK, HULL, MARSTON, PRESTON, km=25), side="p", conjectural=True),
        region("scot-occ", "extent", "English-held south Scotland, 1650", hull(EDINBURGH, DUNBAR, (-3.2, 55.5), (-2.6, 55.65), km=12), side="p", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="english-civil-war", kind="war",
        entity={"name": "English Civil War", "wikidata": "Q80330"},
        title="The English Civil War, 1642-1651", date_label="1642-1651", year=1642,
        period={"start": {"year": 1642, "month": 8}, "end": {"year": 1651, "month": 9}},
        camera={"center": [-2.5, 53.0], "zoom": 5.4},
        intro="""Between 1642 and 1651 the king of England and his Parliament, and then the Scots, the Irish and the
            Commonwealth, fought out the question of who governed the British kingdoms. The First Civil War ran from
            Charles I's raising of his standard at Nottingham to his surrender in 1646. A second war in 1648 followed his
            deal with the Scots. After his execution in January 1649 came Cromwell's Irish campaign and the war against
            his son Charles II, ended at Worcester on 3 September 1651. This replay follows the Royalist and
            Parliamentary armies from Edgehill to Naseby, then Preston, Dunbar and Worcester. The marches between the battles are reconstructed.""",
        outcome="Parliament won and the monarchy fell; the Commonwealth ruled England, and Scotland and Ireland were conquered.",
        uncertainty="""The sources name battles and endpoints but rarely routes: every army march (Charles's marches, Rupert's march to
            York, the Parliamentary march to Gloucester, the New Model Army's march west and back, Cromwell's march to Preston, the
            Scottish march south in 1651) is a reconstruction through plausible towns. The Royalist-held lands of 1643, the northern gains
            of 1644 and the English-held south of Scotland in 1650 are rough hulls, not boundaries. The sites of Turnham Green, Powick
            Bridge, Adwalton Moor, Roundway Down, First Newbury and Langport are approximate. Casualty and army figures differ between
            accounts, and the death toll at Drogheda is disputed: a chaplain's count of 3,552 against Royalist and Irish
            claims of thousands of civilian dead.""",
        legend=[{"swatch": "#b91c1c", "label": "Royalists", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Parliament and the Commonwealth", "style": "fill"},
                {"swatch": "#15803d", "label": "Scots and Covenanters", "style": "fill"},
                {"swatch": "#475569", "label": "Marches (reconstructed)", "style": "line"}],
        sources=[{"title": "English Civil War - Wikipedia", "url": "https://en.wikipedia.org/wiki/English_Civil_War", "kind": "web"}],
        sides=[{"id": "r", "name": "Royalists", "color": "#b91c1c", "polity": {"name": ENG[0], "wikidata": ENG[1]}},
               {"id": "p", "name": "Parliament and the Commonwealth", "color": "#1d4ed8", "polity": {"name": PARL[0], "wikidata": PARL[1]}},
               {"id": "s", "name": "Scots and Covenanters", "color": "#15803d", "polity": {"name": COV[0], "wikidata": COV[1]}}],
        units=[{"id": "royal", "side": "r", "kind": "army", "label": "The king's army"},
               {"id": "essex", "side": "p", "kind": "army", "label": "Essex's army"},
               {"id": "rupert", "side": "r", "kind": "army", "label": "Rupert's army"},
               {"id": "eastern", "side": "p", "kind": "army", "label": "Fairfax and Manchester"},
               {"id": "scots", "side": "s", "kind": "army", "label": "Leven's Scots"},
               {"id": "waller", "side": "p", "kind": "army", "label": "Waller and Manchester"},
               {"id": "nma", "side": "p", "kind": "army", "label": "New Model Army"},
               {"id": "goring", "side": "r", "kind": "army", "label": "Goring's army"},
               {"id": "fairfax", "side": "p", "kind": "army", "label": "Fairfax in Kent and Essex"},
               {"id": "cromwell", "side": "p", "kind": "army", "label": "Cromwell, Wales and Preston"},
               {"id": "hamilton", "side": "s", "kind": "army", "label": "Hamilton's Scots"},
               {"id": "nma-ire", "side": "p", "kind": "army", "label": "Cromwell in Ireland"},
               {"id": "nma-sco", "side": "p", "kind": "army", "label": "New Model Army in Scotland"},
               {"id": "leslie", "side": "s", "kind": "army", "label": "Scottish army (Leslie, Charles II)"}],
        features=features,
    )
