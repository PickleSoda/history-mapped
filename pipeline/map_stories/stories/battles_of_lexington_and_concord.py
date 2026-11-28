"""Battles of Lexington and Concord, 19 April 1775 - map story builder.

Anchors (places): Lexington Battle Green (-71.23072, 42.44930), Old North Bridge (-71.35062, 42.46904),
Meriam's Corner, Fiske Hill, Brooks Hill, Munroe Tavern, Jason Russell House, Porter Square, Prospect Hill,
Great Bridge, Punkatasset Hill. Sources: Wikipedia article sections (Lexington, Concord, North Bridge,
Concord to Lexington, Percy's rescue, Lexington to Menotomy, Menotomy to Charlestown).
Orientation: at Lexington the British came from the east/south-east facing west, the militia on the Common
faced them (east). At the North Bridge the militia stood on the west bank of the Concord River facing east,
the British on the town (east) side facing west. The retreat runs east along the Battle Road to Charlestown.
Positions of the roads, bodies and the Charlestown end are reconstructed (conjectural).
"""
from pipeline.map_stories.geo import dest, ellipse
from pipeline.map_stories.layout import Story, ent

LEX = [-71.23072, 42.44930]
BUCKMAN = [-71.22973, 42.44930]
NB = [-71.35062, 42.46904]
CONCORD = [-71.34890, 42.46052]
PUNK = [-71.34673, 42.48148]
BARRETT = [-71.38050, 42.47244]
MERIAM = [-71.32441, 42.45945]
BROOKS = [-71.30708, 42.45137]
FISKE = [-71.25871, 42.44802]
MUNROE = [-71.21636, 42.44135]
RUSSELL = [-71.15860, 42.41615]
PORTER = [-71.11915, 42.38825]
GREATBR = [-71.12300, 42.36900]
PROSPECT = [-71.09339, 42.38176]
WINTER = [-71.09894, 42.39593]
CHARLESTOWN = [-71.0735, 42.3815]  # Charlestown Neck, approximate (conjectural)
BOSTON = [-71.0600, 42.3600]  # approximate edge of Boston (conjectural)
# South Bridge: the Main Street crossing of the Sudbury River (South Bridge Boat House, OSM), conjectural
SOUTHBR = [-71.3664, 42.4582]
BROOKS_TAVERN = [-71.30699, 42.45264]  # OSM building
BLOODY = [-71.29795, 42.45538]  # Bloody Angle (OSM attraction)
PARKERS = [-71.27035, 42.45077]  # Parker's Revenge site (OSM battlefield)
HARVARD = [-71.11894, 42.37347]
# Percy's outward route: Boston Neck (Washington Street), Roxbury, Brookline, then north to the
# Great Bridge from the south bank. Waypoints are reconstructed (conjectural).
OUT_ROUTE = [[-71.0625, 42.3520], [-71.0660, 42.3455], [-71.07352, 42.33966], [-71.0800, 42.3340],
             [-71.08506, 42.32889], [-71.0960, 42.3315], [-71.11700, 42.33254], [-71.12130, 42.34216],
             [-71.1290, 42.3540], [-71.1270, 42.3630]]

SUDBURY_RIVER = [[-71.37343, 42.45136], [-71.36779, 42.4524], [-71.36597, 42.46021], [-71.35675, 42.46112], [-71.35796, 42.46539]]
CONCORD_RIVER =[[-71.35796, 42.46539], [-71.35374, 42.46799], [-71.3509, 42.46854], [-71.35108, 42.47115], [-71.3478, 42.47157], [-71.34439, 42.47412], [-71.33747, 42.47685], [-71.33627, 42.47877], [-71.33206, 42.48056], [-71.33326, 42.48188], [-71.33154, 42.48332], [-71.32987, 42.48339], [-71.3275, 42.48186], [-71.32487, 42.48284], [-71.31939, 42.48248]]
CHARLES_RIVER_3 = [[-71.16582, 42.35979], [-71.14794, 42.36127], [-71.12954, 42.37394], [-71.11769, 42.36815], [-71.11409, 42.35345], [-71.08989, 42.35477]]

# The Battle Road, reconstructed from the named waypoints
BATTLE_ROAD = [CONCORD, MERIAM, BROOKS_TAVERN, BLOODY, PARKERS, FISKE, LEX, MUNROE, RUSSELL, PORTER, PROSPECT, CHARLESTOWN]
BOSTON_ROAD = [BOSTON, *OUT_ROUTE, GREATBR, HARVARD, PORTER, RUSSELL, MUNROE, LEX]


def build() -> dict:
    st = Story()

    # ---- 1 Lexington dawn
    st.step("lexington-common", "The militia form on Lexington Common", "Dawn, 19 April",
        """About eighty men of the Lexington training band stood in ranks on the Common, in plain sight but not
        across the road to Concord, as Major Pitcairn's advance guard came in from the east. Captain Parker had
        no intention of blocking the march or of throwing his men away; he is recalled as telling them not to
        fire unless fired upon. Between forty and a hundred spectators watched from the road. Behind the van
        the rest of Colonel Smith's column was still strung out along the road.""")
    st.put("lex-militia", at=LEX, facing=90, width=45, depth=8, shape="block", state="ready", strength_n=77, conjectural=True)
    st.put("br-van", at=dest(LEX, 100, 330), facing=270, width=14, depth=120, shape="column", state="ready", conjectural=True)
    st.put("br-main", at=dest(LEX, 105, 1200), facing=270, width=14, depth=250, shape="column", state="ready", conjectural=True)
    st.put("parker", at=dest(LEX, 270, 25))
    st.put("pitcairn", at=dest(LEX, 100, 300))
    st.put("smith", at=dest(LEX, 105, 1000))
    st.pin("parker", "lex-militia")
    st.pin("smith", "br-main")
    st.pin("pitcairn", "br-van")
    st.note(BUCKMAN, "Buckman Tavern", "label")

    # ---- 2 first shots
    st.step("first-shots", "Shots on the Common", "About 5:00 a.m.",
        """Lieutenant Adair turned the advance companies onto the Common in a confused effort to surround and
        disarm the militia, and Pitcairn came up and led his three companies to the left. Parker ordered his
        men to disperse, though some did not hear him. A shot rang out from a source nobody has settled, the
        Regulars opened fire and charged with bayonets, and few if any militiamen managed to load and fire
        back. Eight Lexington men died and ten were wounded, against one British soldier hurt in the thigh.
        Smith rode up and had a drummer beat assembly to rein the companies in.""")
    st.put("br-van", at=dest(LEX, 90, 70), facing=270, width=90, depth=12, shape="line", state="engaged", move="charge")
    st.put("lex-militia", state="wavering", at=dest(LEX, 270, 30), move="rout", mlabel="scatter")
    st.put("br-main", at=dest(LEX, 100, 450), facing=270, move="advance")
    st.note(LEX, "8 Lexington men killed, 10 wounded", "death")

    # ---- 3 march to Concord
    st.step("to-concord", "The column marches on Concord", "After 5:00 a.m.",
        """Once order returned, the column re-formed and went on west. Alarm riders had already spread the
        news, and companies from Acton, Concord and Lincoln mustered at Concord. A body of about 250 militia
        went out about a mile and a half toward Lexington, saw roughly 700 Regulars approaching, and fell back to the
        town about 500 yards ahead of them. Colonel Barrett then led his men across the Old North Bridge to a
        hill about a mile to the north, where their ranks could grow before any clash.""")
    st.put("lex-militia", at=dest(LEX, 270, 60), state="ready", facing=90, frame=False)
    st.put("parker", frame=False)
    st.put("br-van", at=dest(CONCORD, 90, 900), facing=270, width=14, depth=140, shape="column", state="ready", move="march", conjectural=True)
    st.put("br-main", at=dest(CONCORD, 90, 1250), facing=270, width=14, depth=260, shape="column", state="ready", move="march", conjectural=True)
    st.put("br-van", state="ready")
    st.put("concord-militia", at=dest(CONCORD, 80, 400), facing=90, width=60, depth=12, shape="block", state="ready", strength_n=250, conjectural=True)
    st.put("concord-militia", at=PUNK, facing=135, move="retreat", mlabel="fall back", conjectural=True)

    # ---- 4 search of Concord
    st.step("search-concord", "The Regulars search Concord", "Mid-morning",
        """Smith split his force to carry out Gage's orders. Captain Pole's grenadier company of the 10th held
        the South Bridge, about a hundred light infantry from seven companies under Captain Parsons took the
        North Bridge, and four companies went on to Barrett's farm to hunt for stores. In the town the troops
        burned gun carriages, and the smoke was visible to the militia, whose numbers kept growing on the hill
        as companies from the west arrived. Only a few light infantry stood directly below them.""")
    st.put("br-van", at=dest(CONCORD, 20, 100), facing=0, width=40, depth=40, shape="block", state="ready", move="march")
    st.put("br-main", at=dest(CONCORD, 270, 30), width=40, depth=40, shape="block", facing=0, state="ready", move="march")
    st.put("br-laurie", at=dest(NB, 90, 120), facing=270, width=40, depth=12, shape="block", state="ready", strength_n=92, conjectural=True)
    st.put("br-pole", at=dest(SOUTHBR, 80, 60), facing=260, width=30, depth=10, shape="block", state="ready", conjectural=True)
    st.put("br-barrett", at=BARRETT, facing=270, width=60, depth=20, shape="block", state="ready", conjectural=True)
    st.put("concord-militia", at=dest(PUNK, 270, 60), facing=135, width=90, depth=15, strength_n=400, state="ready", conjectural=True)
    st.put("acton", at=dest(PUNK, 250, 400), facing=135, width=40, depth=10, shape="block", state="ready", conjectural=True)
    st.note(CONCORD, "Gun carriages burned in the square", "event")
    st.note(BARRETT, "Barrett's farm searched", "label")

    # ---- 5 Percy marches out
    st.step("percy-marches", "Percy's brigade leaves Boston", "About 8:45 a.m.",
        """Smith had realised the surprise was gone and sent a rider back for help, who reached Boston about
        5 a.m. Gage's orders for the relief then went astray, with one copy sent to each commander, and the
        Marines' copy ended on Pitcairn's desk while he was already at Lexington. Brigadier Hugh Percy's
        brigade of about 1,000 men with two six-pounders finally marched about 8:45 by Boston Neck and the
        Great Bridge, which colonists had stripped of planking. Percy took no spare ammunition and only 36
        rounds a man.""")
    for u in ("br-van", "br-main", "br-laurie", "br-pole", "br-barrett", "concord-militia", "acton", "smith", "pitcairn"):
        st.put(u, frame=False)
    st.put("percy-guns", at=dest(BOSTON, 270, 200), facing=270, width=10, depth=30, shape="column", state="ready", frame=True)
    st.put("percy-brigade", at=dest(BOSTON, 270, 400), facing=270, width=14, depth=220, shape="column", state="ready", strength_n=1000, frame=True)
    # out by Boston Neck, Roxbury and Brookline, reaching the Great Bridge from the south bank
    st.put("percy-brigade", at=dest(GREATBR, 200, 450), facing=15, move="march", via=OUT_ROUTE[:-1], conjectural=True)
    st.put("percy-guns", at=dest(GREATBR, 200, 250), facing=15, move="march", via=OUT_ROUTE, conjectural=True)
    st.note(GREATBR, "Great Bridge planking stripped", "event")

    # ---- 6 North Bridge
    st.step("north-bridge", "The fight at the North Bridge", "Late morning",
        """Seeing smoke, Barrett marched the militia down to a flat hilltop about 300 yards from the bridge.
        At least 400 Patriots faced Captain Laurie's roughly 90 to 95 light infantry, who withdrew across the
        bridge. The Acton minutemen under Isaac Davis, the only ones with bayonets, led the column two by two
        down the road, which the spring floodwaters of the river hemmed in. A shot rang out, by Laurie's later
        report probably a warning shot from a panicked British soldier, and a ragged British volley followed
        that killed Davis and another Acton man. Buttrick shouted for the militia to fire, and their return
        volley wounded four of the eight British officers and sergeants at the front.""")
    for u in ("br-van", "br-main", "br-laurie", "br-pole", "br-barrett", "concord-militia", "acton", "smith", "pitcairn"):
        st.put(u, frame=True)
    st.put("percy-brigade", frame=False)
    st.put("percy-guns", frame=False)
    st.put("concord-militia", at=dest(NB, 290, 400), facing=110, width=70, depth=14, strength_n=400, state="ready", move="advance", conjectural=True)
    st.put("br-laurie", at=dest(NB, 80, 40), facing=270, width=14, depth=60, shape="column", state="engaged", conjectural=True)
    st.put("acton", at=dest(NB, 275, 60), facing=90, width=10, depth=60, shape="column", state="engaged", move="charge", conjectural=True)
    st.put("davis", at=dest(NB, 270, 40))
    st.pin("davis", "acton")
    st.note(NB, "Old North Bridge, about 50 yards between the lines", "clash")

    # ---- 7 after the bridge
    st.step("after-bridge", "Stalemate after the bridge", "11:00 a.m. to noon",
        """The shattered light companies fled to the grenadiers Smith was bringing up from the town. Barrett
        recovered control, moved some men back to the hilltop and sent Buttrick with others over the bridge to
        a stone wall on a hill. Smith, worried for the four companies at Barrett's farm, saw minutemen behind
        a wall and went forward with only his officers; the militia had no orders to fire and did not. The
        searchers returned across the bridge by 11:30, and the Regulars destroyed the few stores they found,
        ate and left after noon, which gave outlying companies time to reach the road to Boston ahead of them.""")
    st.put("br-laurie", at=dest(CONCORD, 200, 120), state="wavering", move="retreat", width=40, depth=12, shape="block", facing=180)
    st.put("br-barrett", at=dest(NB, 100, 250), facing=90, move="march", state="ready")
    st.put("acton", at=dest(NB, 270, 80), facing=90, width=40, depth=14, shape="block", state="ready", move="retreat")
    st.put("concord-militia", at=dest(NB, 295, 350), facing=100, state="ready")
    st.put("br-pole", at=dest(CONCORD, 235, 250), move="march")
    st.note(dest(CONCORD, 20, 400), "After noon: the column leaves Concord", "event")

    # ---- 8 Meriam's Corner and the Battle Road
    st.step("meriams-corner", "Meriam's Corner and Brooks Hill", "Early afternoon",
        """About 1,000 militia now converged on the road. At Meriam's Corner the British had to pull their
        flankers into the column to cross the narrow Elm Brook bridge three abreast, and as the last men
        crossed their rear guard turned and fired. The militia, closing to musket range, returned a deadly
        volley that killed two Regulars and wounded perhaps six. Nearly 500 militia lined Brooks Hill south of
        the road; Smith's leading companies charged it and took heavy losses, then fell back to the column.""",
        camera={"center": [-71.3160, 42.4560], "zoom": 14})
    for u in ("br-laurie", "br-pole", "br-barrett", "acton", "davis"):
        st.hide(u)
    st.put("br-main", at=dest(MERIAM, 90, 200), facing=90, width=14, depth=260, shape="column", state="engaged", move="retreat", conjectural=True)
    st.put("br-van", at=dest(BROOKS_TAVERN, 250, 200), facing=150, width=14, depth=140, shape="column", state="engaged", move="march", via=(MERIAM,), conjectural=True)
    # Brooks Hill lies south of the road (OSM peak ~130 m south of Brooks Tavern)
    st.put("road-militia", at=dest(BROOKS, 200, 30), facing=15, width=250, depth=20, shape="line", state="engaged", strength_n=500, conjectural=True)
    st.put("concord-militia", at=dest(MERIAM, 0, 150), facing=180, width=100, depth=20, state="engaged", move="march", conjectural=True)
    st.note(MERIAM, "Meriam's Corner: volleys at the Elm Brook bridge", "clash")
    st.note(BROOKS, "Brooks Hill", "label")

    # ---- 9 Bloody Angle to Fiske Hill
    st.step("bloody-angle", "The Bloody Angle and Fiske Hill", "Early afternoon",
        """East of Brooks Tavern the road rises and bends sharply through light woods. Woburn men on the
        south-east side, and militia who had moved parallel to the road from Meriam's Corner on the north-west
        side, caught the British in a crossfire at the Bloody Angle, and again at a second bend 500 yards on.
        About thirty British soldiers were killed or wounded at the two bends and four militiamen were killed;
        the column escaped only by breaking into a trot. Militia numbers rose toward 2,000, and the British were
        running out of ammunition. Near the Lexington line Parker's men, some bandaged from the morning, struck
        from a hill and Smith was shot in the thigh; as light infantry cleared the Bluff and Fiske Hill,
        Pitcairn was thrown from his bolting horse.""")
    st.put("br-main", at=dest(FISKE, 270, 500), facing=90, state="engaged", move="march", via=(BROOKS_TAVERN, BLOODY, PARKERS))
    st.put("br-van", at=dest(FISKE, 90, 100), facing=90, state="engaged", move="march", via=(BROOKS_TAVERN, BLOODY, PARKERS))
    st.put("road-militia", at=dest(FISKE, 0, 200), facing=180, width=400, depth=30, strength_n=2000, state="engaged", move="march")
    st.put("concord-militia", at=dest(BLOODY, 315, 150), facing=135, width=120, state="engaged", move="march")
    # Parker's Revenge: a hill above the road near the Lincoln-Lexington line, about 1 km west of Fiske Hill
    st.put("lex-militia", at=dest(PARKERS, 10, 120), facing=190, width=60, depth=10, state="engaged", frame=True, move="march", conjectural=True)
    st.put("parker", frame=True)
    st.note(BLOODY, "Bloody Angle: crossfire at two bends", "clash")
    st.note(PARKERS, "Parker's ambush: Smith wounded", "clash")
    st.note(FISKE, "Fiske Hill: Pitcairn thrown from his horse", "event")

    # ---- 10 relief at Lexington
    st.step("percy-arrives", "Percy's guns save the column", "About 2:00 to 2:30 p.m.",
        """Percy's brigade reached Lexington about 2 p.m., heard firing, and posted its guns and lines on high
        ground overlooking the town. Smith's men came in like a fleeing mob, with militia in close order behind
        them, and Percy ordered the guns to open fire at extreme range, which dispersed the pursuers. The
        exhausted Concord column, on the march since 2 a.m., collapsed behind his lines. The British now had
        about 1,700 men in one body, with Menotomy and Cambridge still between them and Charlestown.""",
        camera={"center": dest(LEX, 90, 150), "zoom": 14})
    # Percy came up the road from the Great Bridge through Cambridge and Menotomy; the camera stays on
    # Lexington so the long approach arrow does not pull the frame out to Cambridge
    st.put("percy-brigade", at=dest(LEX, 90, 450), facing=270, width=200, depth=15, shape="line", state="ready", frame=True, move="march", via=(GREATBR, HARVARD, PORTER, RUSSELL, MUNROE), conjectural=True)
    st.put("percy-guns", at=dest(LEX, 95, 400), facing=270, width=20, depth=15, shape="block", state="engaged", frame=True, move="march", via=(GREATBR, HARVARD, PORTER, RUSSELL, MUNROE), conjectural=True)
    # Smith's men collapse behind (east of) Percy's line
    st.put("br-van", at=dest(LEX, 92, 650), facing=90, width=40, depth=30, shape="block", state="wavering", move="march")
    st.put("br-main", at=dest(LEX, 97, 850), facing=90, width=60, depth=40, shape="block", state="wavering", move="march")
    st.put("road-militia", at=dest(LEX, 280, 700), facing=90, width=300, depth=30, state="ready", move="retreat", mlabel="dispersed")
    st.put("concord-militia", at=dest(LEX, 280, 1100), facing=90, width=120, state="ready", move="retreat")
    st.put("lex-militia", at=dest(LEX, 285, 400), state="ready", move="march")
    st.note(dest(LEX, 95, 400), "Percy's two six-pounders open fire", "event")

    # ---- 11 Lexington to Menotomy
    st.step("percy-withdraws", "The brigade fights its way east", "About 3:30 p.m.",
        """After a rest at the Munroe Tavern, Percy left about 3:30 with a column built for defence: Marines as
        vanguard, Smith's tired men in the middle, the 23rd Regiment as rear guard rotated about every mile,
        and flanking companies out on both sides. Heath and Joseph Warren, arrived from Watertown, told
        the militia to keep out of close formations that drew the guns and to ring the column with skirmishers,
        firing from distance and moving ahead to fire again. The historian David Hackett Fischer judged that
        effective leadership probably did more than anything else for the Patriots' tactical success.""")
    st.hide("lex-militia")
    st.hide("parker")
    st.hide("concord-militia")
    # column order: Marines in the van, Smith's men in the middle, Percy's brigade (23rd as rear guard) behind
    st.put("br-marines", at=dest(MUNROE, 120, 900), facing=120, width=14, depth=120, shape="column", state="engaged", move="march", start=dest(LEX, 90, 450), conjectural=True)
    st.put("percy-guns", at=dest(MUNROE, 120, 720), facing=120, width=14, depth=30, shape="column", state="engaged", move="march", conjectural=True)
    st.put("br-van", at=dest(MUNROE, 120, 560), facing=120, width=14, depth=100, shape="column", state="engaged", move="march", conjectural=True)
    st.put("br-main", at=dest(MUNROE, 120, 330), facing=120, width=14, depth=200, shape="column", state="engaged", move="march", conjectural=True)
    st.put("percy-brigade", at=dest(MUNROE, 300, 50), facing=120, width=14, depth=250, shape="column", state="engaged", move="march", conjectural=True)
    st.put("road-militia", at=dest(MUNROE, 0, 400), facing=180, width=500, depth=40, shape="line", state="engaged", move="march", strength_n=2000, conjectural=True)
    st.put("heath", at=dest(MUNROE, 20, 500))
    st.put("warren", at=dest(MUNROE, 25, 450))
    st.pin("heath", "road-militia")
    st.pin("warren", "road-militia")
    st.note(MUNROE, "Munroe Tavern: Percy's field headquarters", "label")

    # ---- 12 Menotomy
    st.step("menotomy", "Menotomy: the bloodiest ground", "Late afternoon",
        """Fresh militia from further out waited at Menotomy, and householders fought from their own property. The
        largest fight of the day took place on Jason Russell's farm at the centre of the village, where eleven
        colonists, including Russell, and two Regulars died in or beside his house. British flank parties
        cleared houses one by one, and exhausted, furious soldiers killed people inside; taverns were ransacked.
        Menotomy and Cambridge together cost the colonists 25 killed and the British 40, about half the day's
        deaths on each side.""")
    st.put("br-marines", at=dest(RUSSELL, 134, 800), facing=134, state="engaged", move="march")
    st.put("percy-guns", at=dest(RUSSELL, 134, 620), facing=134, state="engaged", move="march")
    st.put("br-van", at=dest(RUSSELL, 134, 460), facing=134, state="engaged", move="march")
    st.put("br-main", at=dest(RUSSELL, 134, 230), facing=134, state="engaged", move="march")
    st.put("percy-brigade", at=dest(RUSSELL, 314, 100), facing=134, state="engaged", move="march")
    st.put("road-militia", at=dest(RUSSELL, 0, 250), facing=180, width=300, depth=30, state="engaged", move="march")
    st.put("menotomy-militia", at=dest(RUSSELL, 180, 200), facing=0, width=200, depth=25, shape="line", state="engaged", conjectural=True)
    st.note(RUSSELL, "Jason Russell House: 11 colonists, 2 Regulars killed", "death")

    # ---- 13 Cambridge to Charlestown
    st.step("to-charlestown", "Percy turns off the road to Charlestown", "Evening",
        """In Cambridge the fight at Watson's Corner stayed hot, where fresh militia arriving in close order
        were raked by the guns and flankers. Heath had had the Great Bridge dismantled, and Percy, about to
        meet a broken bridge and a bank full of militia, turned down a narrow track near today's Porter Square
        onto the Charlestown road. The circle of fire broke; some 4,000 militia were caught unprepared. Percy
        ran his guns forward and used his last rounds to scatter men moving onto Prospect Hill. A large
        Salem and Marblehead force halted on Winter Hill, and the British reached Charlestown at dusk.""")
    st.put("br-marines", at=dest(CHARLESTOWN, 270, 400), facing=90, state="ready", move="march", via=(PORTER, PROSPECT))
    st.put("percy-guns", at=dest(PROSPECT, 270, 200), facing=100, state="engaged", move="march", via=(PORTER,))
    st.put("br-van", at=dest(PROSPECT, 270, 500), facing=100, state="engaged", move="march", via=(PORTER,))
    st.put("br-main", at=dest(PROSPECT, 270, 900), facing=100, state="engaged", move="march", via=(PORTER,))
    st.put("percy-brigade", at=dest(PORTER, 90, 300), facing=100, state="engaged", move="march", via=(PORTER,))
    st.put("road-militia", at=dest(PORTER, 330, 300), facing=135, width=400, depth=40, strength_n=4000, state="engaged", move="march", conjectural=True)
    st.hide("menotomy-militia")
    st.put("salem-militia", at=WINTER, facing=200, width=150, depth=20, shape="block", state="ready", move="march", mlabel="halts", start=dest(WINTER, 45, 1500), conjectural=True)
    st.note(PORTER, "Percy leaves the road near Porter Square", "event")

    A = "#2563eb"
    B = "#b91c1c"
    return st.doc(
        slug="battles-of-lexington-and-concord", kind="battle",
        entity={"name": "Battles of Lexington and Concord", "wikidata": "Q778010"},
        title="Battles of Lexington and Concord", date_label="19 April 1775", year=1775,
        intro="""On the night of 18 April 1775 about 700 British regulars left Boston by boat to seize military
        stores at Concord, and the next day's fighting opened the American Revolutionary War. At Lexington, at
        sunrise on 19 April, a small militia company was swept from the Common in a brief and confused exchange
        of fire. At Concord the Regulars searched the town while militia gathered on the heights, and at the Old
        North Bridge militia companies advancing in column returned the Regulars' fire. The longest fighting
        came on the road home, where thousands of militia from many towns harried the column all the way to
        Charlestown, and Brigadier Percy's relief brigade reached it at Lexington at a crucial moment.""",
        outcome="""The British reached Charlestown with heavy losses (73 killed, 174 wounded, 53 missing) against 49
        Patriot dead, 39 wounded and 5 missing, and the militia then besieged Boston.""",
        uncertainty="""Who fired the first shot at Lexington is unknown and disputed. The militia on the Common are
        given as 77 and as about 80, while one British officer, Lieutenant John Barker, put them at 200 to 300.
        Positions on the Common, at the North Bridge and along the Battle Road are reconstructed from narrative
        descriptions and marked conjectural, as are Percy's route out by Boston Neck, the South Bridge on the
        Sudbury River, the Charlestown Neck and Boston end points, and the size and place of the roving militia
        bodies. British strength is given as about 1,700 when Percy joined Smith and about 1,500 at the end of
        the day.""",
        sources=[{"title": "Battles of Lexington and Concord - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battles_of_Lexington_and_Concord", "kind": "web"}],
        sides=[
            {"id": "a", "name": "Massachusetts militia", "color": A,
             "polity": {"name": "Thirteen Colonies", "wikidata": "Q179997"},
             "commanders": [
                 {"name": "John Parker", "wikidata": "Q81148", "role": "Lexington captain"},
                 {"name": "James Barrett", "wikidata": "Q47541994", "role": "Concord colonel"},
                 {"name": "John Buttrick", "wikidata": "Q16230283", "role": "major"},
                 {"name": "Isaac Davis", "wikidata": "Q6076228", "role": "Acton captain, killed"},
                 {"name": "William Heath", "wikidata": "Q323758", "role": "militia general"},
                 {"name": "Joseph Warren", "wikidata": "Q590644", "role": "Committee of Safety"}],
             "strength": "77 at Lexington, 400 at Concord, about 3,960 by the end", "losses": "49 killed, 39 wounded, 5 missing"},
            {"id": "b", "name": "British Army", "color": B,
             "polity": {"name": "Kingdom of Great Britain", "wikidata": "Q161885"},
             "commanders": [
                 {"name": "Francis Smith", "wikidata": "Q13580939", "role": "expedition colonel"},
                 {"name": "John Pitcairn", "wikidata": "Q321756", "role": "Marine major"},
                 {"name": "Hugh Percy", "wikidata": "Q335502", "role": "relief brigadier"}],
             "strength": "about 700 leaving Boston, about 1,500 at the end", "losses": "73 killed, 174 wounded, 53 missing"},
        ],
        units=[
            {"id": "lex-militia", "side": "a", "kind": "infantry", "label": "Lexington training band", "strength": "77"},
            {"id": "parker", "side": "a", "kind": "commander", "label": "Capt. Parker"},
            {"id": "br-van", "side": "b", "kind": "light_infantry", "label": "Light infantry companies"},
            {"id": "br-main", "side": "b", "kind": "infantry", "label": "Smith's main column"},
            {"id": "smith", "side": "b", "kind": "commander", "label": "Col. Smith"},
            {"id": "pitcairn", "side": "b", "kind": "commander", "label": "Maj. Pitcairn"},
            {"id": "concord-militia", "side": "a", "kind": "infantry", "label": "Concord-area militia", "strength": "250 to 400+"},
            {"id": "acton", "side": "a", "kind": "infantry", "label": "Acton minutemen"},
            {"id": "davis", "side": "a", "kind": "commander", "label": "Capt. Davis"},
            {"id": "br-laurie", "side": "b", "kind": "light_infantry", "label": "Laurie's companies", "strength": "90 to 95"},
            {"id": "br-pole", "side": "b", "kind": "heavy_infantry", "label": "Pole's grenadiers"},
            {"id": "br-barrett", "side": "b", "kind": "infantry", "label": "Barrett's farm detachment"},
            {"id": "percy-brigade", "side": "b", "kind": "infantry", "label": "Percy's 1st Brigade", "strength": "about 1,000"},
            {"id": "percy-guns", "side": "b", "kind": "artillery", "label": "Two 6-pounders"},
            {"id": "road-militia", "side": "a", "kind": "infantry", "label": "Militia of the road", "strength": "500 to 4,000"},
            {"id": "br-marines", "side": "b", "kind": "infantry", "label": "Marines (vanguard)"},
            {"id": "menotomy-militia", "side": "a", "kind": "infantry", "label": "Militia at Menotomy"},
            {"id": "salem-militia", "side": "a", "kind": "infantry", "label": "Salem and Marblehead men"},
            {"id": "heath", "side": "a", "kind": "commander", "label": "Gen. Heath"},
            {"id": "warren", "side": "a", "kind": "commander", "label": "Dr. Warren"},
        ],
        terrain=[
            {"id": "concord-river", "kind": "river", "label": "Concord River", "line": CONCORD_RIVER},
            {"id": "sudbury-river", "kind": "river", "label": "Sudbury River", "line": SUDBURY_RIVER},
            {"id": "south-bridge", "kind": "bridge", "label": "South Bridge", "at": list(SOUTHBR), "conjectural": True},
            {"id": "charles-river", "kind": "river", "label": "Charles River", "line": CHARLES_RIVER_3},
            {"id": "battle-road", "kind": "road", "label": "Road to Concord (Battle Road)", "line": [list(p) for p in BATTLE_ROAD], "conjectural": True},
            {"id": "boston-road", "kind": "road", "label": "Road from Boston", "line": [list(p) for p in BOSTON_ROAD], "conjectural": True},
            {"id": "common", "kind": "field", "label": "Lexington Common", "area": ellipse(LEX, 90, 60), "conjectural": True},
            {"id": "punkatasset", "kind": "hill", "label": "Punkatasset Hill", "area": ellipse(PUNK, 250, 180)},
            {"id": "brooks-hill", "kind": "hill", "label": "Brooks Hill", "area": ellipse(BROOKS, 300, 200)},
            {"id": "fiske-hill", "kind": "hill", "label": "Fiske Hill", "area": ellipse(FISKE, 250, 180)},
            {"id": "north-bridge", "kind": "bridge", "label": "Old North Bridge", "at": list(NB)},
            {"id": "concord", "kind": "town", "label": "Concord", "at": list(CONCORD)},
            {"id": "meriam", "kind": "village", "label": "Meriam's Corner", "at": list(MERIAM)},
            {"id": "munroe", "kind": "building", "label": "Munroe Tavern", "at": list(MUNROE)},
            {"id": "russell", "kind": "building", "label": "Jason Russell House", "at": list(RUSSELL)},
            {"id": "great-bridge", "kind": "bridge", "label": "Great Bridge", "at": list(GREATBR)},
            {"id": "prospect", "kind": "hill", "label": "Prospect Hill", "area": ellipse(PROSPECT, 250, 200)},
        ],
    )
