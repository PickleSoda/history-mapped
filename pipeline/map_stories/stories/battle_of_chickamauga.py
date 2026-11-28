"""Battle of Chickamauga, 18-20 September 1863 - map story builder.

Anchors: Reed's Bridge, Alexander's Bridge and Snodgrass Hill from OSM (places); West Chickamauga Creek line from OSM.
ANCHOR is about 150 m from the OSM end of Brotherton Road at the LaFayette Road. Kelly House, the Jays Mill Road /
Reeds Bridge Road junction, the Brotherton and Glenn-Viniard road ends (OSM) and Lee and Gordon's Mill (Wikidata) key the
farms; field outlines and McFarland's Gap are conjectural (sources name them relative to the LaFayette Road).
Orientation: Union west of the LaFayette Road facing east; Confederates east of it facing west, the creek behind them.
Day one fights in the north (Jay's Mill to Kelly field), day two moves south to the Brotherton gap and back north to
Horseshoe Ridge. Union retreat runs north-west towards Rossville and Chattanooga. Source: Wikipedia, Battle of Chickamauga.
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (-85.2590, 34.9190)
P = local_frame(ANCHOR)

# OSM West Chickamauga Creek, both parts joined (passes through both bridges and Lee and Gordon's Mill).
CREEK = [[-85.2762, 34.86848], [-85.27422, 34.87216], [-85.26931, 34.86801], [-85.26807, 34.87478], [-85.26247, 34.87655],
         [-85.26366, 34.88032], [-85.26882, 34.8805], [-85.26628, 34.88292], [-85.2668, 34.88748], [-85.26425, 34.8856],
         [-85.26166, 34.89018], [-85.25549, 34.88981], [-85.25286, 34.89611], [-85.25165, 34.89181], [-85.24686, 34.88928],
         [-85.24005, 34.88837], [-85.2345, 34.89378], [-85.2357, 34.89561], [-85.23887, 34.89894], [-85.23232, 34.90272],
         [-85.23563, 34.90337], [-85.2375, 34.90178], [-85.24146, 34.90572], [-85.24097, 34.90773], [-85.22941, 34.90681],
         [-85.21153, 34.91641], [-85.21387, 34.9215], [-85.22587, 34.92706], [-85.21756, 34.9301], [-85.2192, 34.93574],
         [-85.22457, 34.93918], [-85.22384, 34.94129], [-85.22116, 34.94033], [-85.21863, 34.94281], [-85.22115, 34.94516],
         [-85.21454, 34.9445], [-85.21208, 34.9394], [-85.20915, 34.93951], [-85.21244, 34.94331], [-85.21031, 34.94515],
         [-85.21269, 34.95046], [-85.20984, 34.95043], [-85.20935, 34.95367], [-85.21167, 34.95573], [-85.20532, 34.95784],
         [-85.20619, 34.96248], [-85.20933, 34.96312], [-85.20932, 34.96575]]
SNODGRASS = (-85.27051, 34.92785)
REED = (-85.21776, 34.92983)
ALEX = (-85.22965, 34.90679)
ROSSVILLE = (-85.28603, 34.98338)
# Park landmarks from OSM / Wikidata (local metres from ANCHOR in comments).
KELLY = (-85.25936, 34.92852)       # OSM Kelly House, P(-33, 1059)
JAYS = (-85.22875, 34.93079)        # OSM Jays Mill Road meets Reeds Bridge Road, P(2758, 1311)
BROTHERTON = (-85.26064, 34.91766)  # OSM Brotherton Road meets the LaFayette Road, P(-150, -149)
VINIARD = (-85.26176, 34.9011)      # OSM Glenn-Viniard Road meets the LaFayette Road, P(-252, -1990)
GLENN = (-85.27102, 34.90508)       # OSM west end of Glenn-Viniard Road, P(-1096, -1548)
LGM = (-85.26694, 34.88361)         # Wikidata Q29093028 Lee and Gordon's Mill, P(-724, -3935)

# LaFayette Road through the junctions of the park roads that meet it (Reeds Bridge, Alexander Bridge, Brotherton, Viniard).
ROAD = [list(LGM), list(VINIARD), list(BROTHERTON), [-85.25942, 34.93616], [-85.25878, 34.94161], [-85.25892, 34.94818]]
RIDGE = ellipse(offset(SNODGRASS, 0, 0), 520, 250, rotate=90)


def fld(cx, cy, rx, ry):
    return ellipse(P(cx, cy), rx, ry)


def build() -> dict:
    st = Story()
    US, CS = "us", "cs"

    # ---- 1 : 18 September, the bridges
    st.step("bridges", "The race for the bridges", "18 September",
            """Bragg swings his army north to turn the Union left, ordering crossings of West Chickamauga Creek at Reed's Bridge,
            Alexander's Bridge and two fords farther south. At Reed's Bridge Minty's troopers, outnumbered five to one and pressed by
            Forrest's cavalry, fall back across the creek but cannot destroy the bridge, and Bushrod Johnson's division crosses. At
            Alexander's Bridge, Wilder's mounted infantry with Spencer repeating rifles hold off a brigade of Liddell's division until
            Walker simply goes a mile downstream and crosses at Lambert's Ford late in the afternoon.""",
            date=dict(year=1863, month=9, day=18))
    # The creek runs east-north-east at Alexander's Bridge: the Union bank is the north one there.
    st.put("us-wilder", at=P(2600, -1000), facing=170, width=320, depth=25, state="engaged")
    st.put("cs-walker", at=P(2900, -1800), facing=350, width=500, depth=30, state="engaged")
    st.put("cs-bjohnson", at=P(4500, 1100), facing=270, width=500, depth=30)
    st.put("cs-forrest", at=P(4400, 1900), facing=270, width=450, depth=25)
    st.put("us-palmer", at=P(-1150, -3800), facing=90, width=600, depth=35)
    st.note(offset(ALEX, 0, 60), "Alexander's Bridge held", "clash")
    st.note(offset(REED, 0, 60), "Reed's Bridge crossed", "event")

    # ---- 2 : evening
    st.step("night-18", "Dark falls on a half-crossed creek", "Evening, 18 September",
            """Johnson's column reaches Jay's Mill late in the afternoon, where Hood arrives to take command of it, and by dark it has
            halted in front of Wilder. Walker is across at Lambert's Ford, but his men are strung out along the road behind Johnson.
            Wilder, worried about his left after Minty's loss of Reed's Bridge, has fallen back to a new blocking position near the
            Viniard farm. Rosecrans has read the dust clouds rightly and sends Thomas's corps marching through the night behind
            Crittenden, so that at dawn the Union left is far further north than Bragg believes.""",
            date=dict(year=1863, month=9, day=18))
    st.put("us-wilder", at=P(-50, -1950), facing=80, width=320, depth=25, move="retreat", state="ready")
    st.put("cs-walker", at=P(2300, -300), facing=290, width=500, depth=30, move="advance", state="ready")
    st.put("cs-bjohnson", at=P(700, -1700), facing=250, width=500, depth=30, move="advance", via=[offset(JAYS, -150, -250)])
    st.put("cs-forrest", at=P(2650, 1000), facing=290, width=450, depth=25, move="advance")
    st.put("us-baird", at=P(200, 1300), facing=90, width=550, depth=35, move="march", start=P(-700, -1500))
    st.put("us-brannan", at=P(-100, 2350), facing=90, width=550, depth=35, move="march", start=P(-900, -1000))
    st.note(offset(JAYS, 0, 80), "Jay's Mill (position conj.)", "label", conjectural=True)

    # ---- 3 : Jay's Mill
    st.step("jays-mill", "Fighting begins at Jay's Mill", "Morning, 19 September",
            """The battle starts almost by accident when Union pickets seeking water meet Forrest's troopers near Jay's Mill. Thomas
            orders Brannan to destroy what he is told is a single stranded Confederate brigade. Croxton drives back the leading
            cavalry, but Forrest forms a line of dismounted troopers and calls for help. Walker sends Wilson's brigade against
            Croxton's right, while Forrest throws his own Dibrell, and then Ector's brigade without Walker's knowledge, against Van
            Derveer. A small action becomes a standing fight that draws in both armies a division at a time, well to the north of
            where Bragg had meant to fight.""",
            date=dict(year=1863, month=9, day=19))
    st.put("us-brannan", at=P(1500, 2000), facing=125, width=700, depth=40, move="attack", state="engaged")
    st.put("cs-forrest", at=P(2150, 1600), facing=305, width=600, depth=30, state="engaged")
    st.put("cs-walker", at=P(1700, 1300), facing=330, width=450, depth=35, move="attack", state="engaged")
    st.put("us-baird", at=P(800, 1650), facing=100, width=550, depth=35, move="advance")
    st.note(P(1850, 1850), "Forrest dismounts to hold", "clash")

    # ---- 4 : Liddell vs Baird
    st.step("liddell", "Liddell breaks Baird's flank", "Mid-morning, 19 September",
            """Baird's division goes in and begins to push Wilson and Ector back, but Bragg answers with Liddell's division, whose
            brigades under Govan and Walthall smash Baird's exposed right. Scribner's and Starkweather's men break, and even the
            regulars of King's brigade run through Van Derveer's line. Van Derveer stops the pursuit with a close volley and Croxton
            returns to throw Liddell's tired men back beyond the Winfrey field. Neither side has yet found a way to win outright.""")
    # Liddell comes up the Alexander's Bridge Road from the south-east.
    st.put("cs-liddell", at=P(1150, 1250), facing=320, width=500, depth=30, move="attack", state="engaged", start=P(1800, 400))
    st.put("cs-walker", at=P(1950, 1550), facing=300, width=380, depth=30, state="ready")
    st.put("us-baird", at=P(550, 1650), facing=110, width=550, depth=35, move="retreat", state="wavering")
    st.put("us-brannan", at=P(1300, 2100), facing=125, width=650, depth=40, state="engaged")

    # ---- 5 : Cheatham & Johnson
    st.step("cheatham", "Bragg feeds in division after division", "From 11:00 a.m., 19 September",
            """Believing Rosecrans is shifting the fight north, Bragg sends Cheatham's five-brigade division in on Liddell's left. Its
            line overlaps Croxton and drives him back, but Johnson's division of McCook's corps takes his place along the LaFayette
            Road, and Palmer and Van Cleve arrive from Lee and Gordon's Mill to meet the southern end of the Confederate advance.
            Brigade by brigade, Cheatham's men run out of ammunition and are relieved, then forced back by fresher Union troops.""")
    st.put("cs-cheatham", at=P(950, 950), facing=270, width=1100, depth=40, move="attack", state="engaged", start=P(1900, 700))
    st.put("us-johnson", at=P(400, 1300), facing=90, width=600, depth=35, move="advance", state="engaged", start=P(-500, -400))
    st.put("us-palmer", at=P(350, 600), facing=90, width=700, depth=35, move="advance", state="engaged")
    st.put("cs-liddell", at=P(1500, 1500), facing=300, width=450, depth=30, state="ready")
    st.put("us-baird", at=P(400, 1850), facing=90, width=500, depth=35, state="ready")

    # ---- 6 : Afternoon
    st.step("afternoon-19", "Stewart pierces the line at Brotherton Farm", "Noon to dusk, 19 September",
            """Stewart, brought up from Thedford Ford, attacks on his own authority and punches into the Brotherton and Dyer fields,
            routing Van Cleve's division before his own thin line is forced back east of the road. Around two o'clock Bushrod
            Johnson's division meets Davis's coming up from Crawfish Springs; Fulton's brigade breaks through to the Brotherton field,
            but Gregg's is stopped by Wilder's brigade at the Viniard farm. At sunset Cleburne's fresh division strikes Thomas's line
            in the north in confused twilight fighting and keeps the Winfrey field, while Longstreet is on his way.""")
    st.put("cs-stewart", at=P(50, 50), facing=270, width=800, depth=40, move="attack", state="engaged", start=P(1800, 100))
    st.put("cs-bjohnson", at=P(250, -1550), facing=270, width=600, depth=35, move="attack", state="engaged")
    st.put("us-davis", at=P(-250, -1350), facing=90, width=500, depth=30, move="advance", state="engaged", start=P(-1500, -3800))
    st.put("us-wilder", at=P(-450, -2050), facing=90, width=320, depth=25, state="engaged")
    st.put("us-palmer", at=P(-400, 350), facing=90, width=700, depth=35, state="wavering")
    st.put("cs-cheatham", at=P(1400, 900), facing=270, width=900, depth=40, state="ready")
    st.put("cs-cleburne", at=P(950, 1400), facing=270, width=600, depth=35, move="attack", state="engaged", start=P(1900, 1300))
    st.note(offset(BROTHERTON, 120, 60), "Brotherton Farm", "clash")
    st.note(offset(VINIARD, 0, 60), "Viniard farm", "label")

    # ---- 7 : Breastworks and Breckinridge
    st.step("breastworks", "Thomas's breastworks and the late attack", "9:30 a.m., 20 September",
            """Bragg meant the right wing to open at dawn a chain of attacks rippling leftward along the Confederate line, to drive
            the Union army south, away from its roads out through Rossville Gap and McFarland's Gap. The orders went astray and the
            assault comes about four hours late; in that time Thomas's men have felled trees and built log breastworks around Kelly
            field. Breckinridge reaches the end of the line and swings south across the LaFayette Road, while Cleburne's division
            breaks itself against the barricades. Helm falls mortally wounded, and Van Derveer's counterattack stops Stovall.""",
            date=dict(year=1863, month=9, day=20))
    # Thomas's salient wraps Kelly field east of the LaFayette Road; the line then runs south past Poe and Brotherton.
    st.put("us-baird", at=P(250, 1800), facing=60, width=420, depth=35, state="engaged")
    st.put("us-johnson", at=P(520, 1350), facing=90, width=420, depth=35, state="engaged")
    st.put("us-palmer", at=P(480, 900), facing=100, width=420, depth=35, state="ready", move="march")
    st.put("us-reynolds", at=P(80, 800), facing=135, width=380, depth=35)
    st.put("us-brannan", at=P(-330, 420), facing=90, width=420, depth=35, move="march")
    st.put("us-wood", at=P(-260, -150), facing=90, width=420, depth=35)
    st.put("us-davis", at=P(-330, -650), facing=90, width=420, depth=30, move="march")
    st.put("us-sheridan", at=P(-500, -1150), facing=90, width=420, depth=30)
    st.put("us-wilder", at=P(-950, -1450), facing=90, width=300, depth=25, state="ready")
    st.put("cs-breckinridge", at=P(50, 2150), facing=190, width=500, depth=30, move="attack", state="engaged", start=P(1200, 2400))
    st.put("cs-cleburne", at=P(850, 1350), facing=270, width=600, depth=35, move="attack", state="engaged")
    st.put("cs-cheatham", at=P(1600, 900), facing=270, width=700, depth=40, state="ready")
    st.put("cs-stewart", at=P(850, 450), facing=270, width=600, depth=40, state="ready")
    st.put("cs-hindman", at=P(1100, -1000), facing=270, width=600, depth=35, state="ready", frame=True)
    st.put("cs-bjohnson", at=P(1200, -150), facing=270, width=500, depth=35, state="ready", move="march")
    st.put("cs-walker", at=P(1500, 1900), facing=270, width=400, depth=30, state="ready", move="march")
    st.pin("us-thomas", "us-baird")
    st.note(P(700, 1150), "Log breastworks, Kelly field", "label")

    # ---- 8 : The order
    st.step("wood-order", "A garbled order opens a gap", "Late morning, 20 September",
            """Stewart, answering Bragg's order for a general advance without waiting for Longstreet, charges across Poe field and
            briefly shoves in Brannan's right before being driven back. At the same hour Rosecrans, believing Brannan has already
            left the line, has an aide order Wood to close up on Reynolds and support him. Wood cannot close up with Brannan in the
            way, so he obeys the second half and marches his division out of the line, leaving a division-wide hole at Brotherton.""")
    st.put("cs-stewart", at=P(200, 330), facing=285, width=500, depth=40, move="attack", state="engaged")
    st.put("cs-breckinridge", at=P(900, 2400), facing=250, width=450, depth=30, move="retreat", state="wavering")
    st.put("us-wood", at=P(-700, 650), facing=0, width=420, depth=35, move="march", via=[P(-650, 0)])
    st.put("us-brannan", at=P(-330, 420), facing=90, width=420, depth=35, state="engaged")
    st.note(P(-200, -150), "Gap where Wood stood", "event", conjectural=True)

    # ---- 9 : Longstreet
    st.step("longstreet", "Longstreet's column drives through", "11:10 a.m., 20 September",
            """Longstreet has packed three divisions, about ten thousand men, into a narrow column of five lines under Hood, with
            Bushrod Johnson's division in front on the Brotherton road. At 11:10 it steps off and by coincidence hits precisely where
            Wood's division is pulling out. Fulton's brigade pours through the gap while McNair's pushes past Connell. Hindman's
            division attacks the Union line to the south, where Davis and Sheridan resist harder. Historians differ on the column:
            Harold Knudsen and Jeffry Wert see deliberate design, while William Glenn Robertson calls it happenstance.""")
    st.put("cs-hood-column", at=P(1300, -150), facing=270, width=650, depth=150, strength_n=10000, state="ready", frame=True)
    st.put("cs-hood-column", at=P(-250, -120), facing=270, move="attack", state="engaged")
    st.put("cs-hindman", at=P(0, -950), facing=270, move="attack", state="engaged")
    st.put("us-davis", at=P(-400, -700), facing=90, width=420, depth=30, state="wavering")
    st.put("us-wood", at=P(-700, 700), facing=0, width=420, depth=35, state="ready")
    st.pin("cs-longstreet", "cs-hood-column")
    st.note(P(-820, 120), "Dyer field batteries taken", "capture")

    # ---- 10 : Collapse
    st.step("collapse", "The Union right collapses", "Midday, 20 September",
            """With the line breached, Davis's and Sheridan's divisions and parts of Negley's and Van Cleve's give way. Lytle is killed
            holding a ridge near the Widow Glenn house, and Wilder, about to strike Hood's flank with his Spencers, is delayed by
            an excited Assistant Secretary of War who demands an escort to Chattanooga. Rosecrans, Crittenden and McCook are swept
            along the road to McFarland's Gap and Chattanooga. Hood falls with a ruinous thigh wound, but the army's right has
            ceased to exist.""")
    st.put("us-davis", at=P(-2300, -400), facing=270, move="rout", state="routed", frame=False)
    st.put("us-sheridan", at=P(-2200, -1300), facing=270, move="rout", state="routed", frame=False)
    st.put("us-wilder", at=P(-1900, -1700), facing=270, move="retreat", state="ready")
    st.put("us-wood", at=P(-1050, 650), facing=0, move="retreat", state="ready")
    st.put("cs-hindman", at=P(-700, -1100), facing=270, move="pursuit", state="engaged")
    st.put("cs-hood-column", at=P(-750, 60), facing=270, move="pursuit", state="engaged")
    st.note(P(-3800, 900), "To McFarland's Gap (conj.)", "label", conjectural=True)
    st.note(P(-950, -950), "Lytle killed", "death")

    # ---- 11 : Horseshoe Ridge
    st.step("snodgrass", "Thomas makes a stand on Horseshoe Ridge", "From 1:00 p.m., 20 September",
            """Harker's brigade falls back to Snodgrass Hill and finds good ground. Brannan arrives about noon and rallies men round
            the 82nd Indiana, and the 21st Ohio with its five-shot Colt rifles saves the right of the line from Kershaw's South
            Carolinians. Scattered regiments make breastworks of fallen timber and beat off repeated attacks by Kershaw and
            Humphreys. Meanwhile Thomas still holds Kelly field to the north-east, so two Union positions stand while the rest
            of the army runs.""")
    st.put("us-horseshoe", at=P(-950, 950), facing=160, width=550, depth=40, state="engaged")
    st.pin("us-thomas", "us-horseshoe")
    st.put("cs-hood-column", at=P(-600, 350), facing=330, width=550, depth=80, move="attack", state="engaged")
    st.put("cs-bjohnson", at=P(-1250, 100), facing=10, width=500, depth=35, move="advance", state="ready")
    st.put("us-brannan", at=P(-900, 1400), facing=160, width=420, depth=35, move="retreat", state="ready")
    st.put("us-wood", at=P(-1300, 1500), facing=160, width=420, depth=35, state="ready")
    st.note(P(-1050, 985), "Snodgrass Hill", "label")
    st.note(P(-900, 1260), "21st Ohio fires 43,550 rounds", "event")

    # ---- 12 : Granger & Preston
    st.step("steedman", "Granger sends Steedman; Preston is committed", "Afternoon, 20 September",
            """Granger, impatient at McAfee's Church, sends Steedman's two brigades south without orders. Harassed by Forrest's
            dismounted cavalry on the way, they arrive just as Bushrod Johnson attacks the western end of the ridge; Steedman is
            thrown into Johnson's path on the run, and Van Derveer shifts across from Kelly field to help. Longstreet asks Bragg for
            troops from the stalled right wing, but Bragg refuses, saying there is not a man there with any fight in him. Longstreet
            at last commits his own reserve, Preston's division, which assaults the ridge from about 4:30 p.m.""")
    st.put("us-steedman", at=P(-1700, 4600), facing=180, width=450, depth=35, state="ready", frame=False)
    st.put("us-steedman", at=P(-1450, 1000), facing=170, move="march", via=[P(-1900, 3000)], state="engaged", frame=True)
    st.put("cs-bjohnson", at=P(-1450, 600), facing=0, move="attack", state="engaged")
    st.put("cs-preston", at=P(500, -200), facing=300, width=500, depth=35, state="ready", frame=False)
    st.put("cs-preston", at=P(-350, 450), facing=320, move="attack", state="engaged", frame=True)
    st.put("us-horseshoe", at=P(-950, 950), facing=160, state="engaged")
    st.note(P(-1500, 3300), "Steedman marches south", "event")

    # ---- 13 : withdrawal
    st.step("withdrawal", "Night withdrawal to Rossville", "Late afternoon and night, 20 September",
            """Ordered by Rosecrans to take command of the army and fall back, Thomas begins a general retreat. Reynolds and Palmer
            leave Kelly field first; as the Confederates press forward again, Johnson's division gets away relatively unscathed, but
            Baird loses many men as prisoners. Granger leaves the ridge soon after Thomas, so no one coordinates the retirement there;
            Steedman, Brannan and Wood slip away north. The 22nd Michigan, 89th Ohio and 21st Ohio, short of ammunition and ordered
            to use the bayonet, are surrounded by Preston and surrender. After dark Thomas reaches Rossville Gap, while the
            Confederates camp on the field, unaware that the Union army has slipped from their grasp.""")
    for uid, e, n in (("us-reynolds", -1600, 2800), ("us-palmer", -1900, 2450), ("us-johnson", -1400, 3200),
                      ("us-baird", -1000, 3600)):
        st.put(uid, at=P(e, n), facing=0, move="retreat", state="ready")
    st.put("us-steedman", at=P(-2200, 2600), facing=0, move="retreat", state="ready")
    st.put("us-brannan", at=P(-2300, 1900), facing=0, move="retreat", state="ready")
    st.put("us-wood", at=P(-2600, 1700), facing=0, move="retreat", state="ready")
    st.put("us-horseshoe", at=P(-950, 950), facing=160, state="captured", by=CS)
    st.put("cs-preston", at=P(-800, 600), facing=320, state="engaged")
    st.note(P(-2400, 7000), "Rossville Gap, on to Chattanooga", "label")

    return st.doc(
        slug="battle-of-chickamauga", kind="battle", schema=3,
        entity={"name": "Battle of Chickamauga", "wikidata": "Q1327790"},
        title="Battle of Chickamauga", date_label="18-20 September 1863", year=1863,
        intro="""In northern Georgia, south of Chattanooga, the Army of Tennessee under Braxton Bragg met William Rosecrans's Army of the
        Cumberland along West Chickamauga Creek. Bragg, reinforced by two of Longstreet's divisions brought by rail from Virginia, tried
        to cross the creek beyond the Union left and drive Rosecrans away from Chattanooga. The first day was a confused brawl in thick
        woods in which each side fed in brigades piecemeal. The second turned on a misunderstood order that opened a gap in the Union line
        just as Longstreet attacked it. About a third of the Union army, Rosecrans with it, was driven from the field, but George
        Thomas held Kelly field and Horseshoe Ridge (Snodgrass Hill) until twilight. It was the most significant Union defeat in
        the Western Theater, and its losses were the highest of any battle there.""",
        outcome="Confederate victory: the Union right broke, but Thomas covered the retreat into Chattanooga, and Bragg did not exploit it.",
        uncertainty="""The creek, the two bridges, Snodgrass Hill and Lee and Gordon's Mill come from mapped data. Jay's Mill, the Kelly,
        Brotherton and Viniard farms and the Widow Glenn house are keyed to modern park roads and buildings of those names and
        marked conjectural; the outlines of the Kelly, Poe, Dyer and Brotherton fields, the LaFayette Road between the park-road
        junctions, the ridge outline and McFarland's Gap are drawn from the usual reconstruction. Unit blocks give approximate
        frontage for divisions, not exact brigade positions, which shifted constantly in the woods. The timing of several attacks
        on both days is approximate, and historians differ on whether Longstreet's column was deliberate design or happenstance.""",
        sources=[{"title": "Battle of Chickamauga - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Chickamauga",
                  "kind": "web"}],
        sides=[
            {"id": US, "name": "Union (Army of the Cumberland)", "color": "#1d4ed8",
             "polity": {"name": "United States", "wikidata": "Q30"},
             "commanders": [{"name": "William Rosecrans", "wikidata": "Q541708", "role": "army commander"},
                            {"name": "George H. Thomas", "wikidata": "Q740330", "role": "XIV Corps"},
                            {"name": "Thomas L. Crittenden", "wikidata": "Q175546", "role": "XXI Corps"},
                            {"name": "Alexander McCook", "wikidata": "Q4383537", "role": "XX Corps"},
                            {"name": "Gordon Granger", "wikidata": "Q2895184", "role": "Reserve Corps"}],
             "strength": "c. 60,000", "losses": "16,170 (1,657 killed, 9,756 wounded, 4,757 captured or missing)"},
            {"id": CS, "name": "Confederate (Army of Tennessee)", "color": "#6b7280",
             "polity": {"name": "Confederate States of America", "wikidata": "Q81931"},
             "commanders": [{"name": "Braxton Bragg", "wikidata": "Q380562", "role": "army commander"},
                            {"name": "James Longstreet", "wikidata": "Q311514", "role": "left wing"},
                            {"name": "Leonidas Polk", "wikidata": "Q1368292", "role": "right wing"}],
             "strength": "c. 65,000", "losses": "18,454 (2,312 killed, 14,674 wounded, 1,468 captured or missing)"},
        ],
        units=[
            {"id": "us-wilder", "side": US, "kind": "cavalry", "label": "Wilder's mounted infantry"},
            {"id": "us-palmer", "side": US, "kind": "infantry", "label": "Palmer / Van Cleve"},
            {"id": "us-baird", "side": US, "kind": "infantry", "label": "Baird's division"},
            {"id": "us-brannan", "side": US, "kind": "infantry", "label": "Brannan's division"},
            {"id": "us-johnson", "side": US, "kind": "infantry", "label": "R. Johnson's division"},
            {"id": "us-reynolds", "side": US, "kind": "infantry", "label": "Reynolds's division"},
            {"id": "us-wood", "side": US, "kind": "infantry", "label": "Wood's division"},
            {"id": "us-davis", "side": US, "kind": "infantry", "label": "J. C. Davis's division"},
            {"id": "us-sheridan", "side": US, "kind": "infantry", "label": "Sheridan's division"},
            {"id": "us-horseshoe", "side": US, "kind": "infantry", "label": "Horseshoe Ridge defenders"},
            {"id": "us-steedman", "side": US, "kind": "infantry", "label": "Steedman (Reserve Corps)"},
            {"id": "us-thomas", "side": US, "kind": "commander", "label": "George H. Thomas"},
            {"id": "cs-walker", "side": CS, "kind": "infantry", "label": "Walker's Reserve Corps"},
            {"id": "cs-liddell", "side": CS, "kind": "infantry", "label": "Liddell's division"},
            {"id": "cs-bjohnson", "side": CS, "kind": "infantry", "label": "B. R. Johnson's division"},
            {"id": "cs-forrest", "side": CS, "kind": "cavalry", "label": "Forrest's cavalry"},
            {"id": "cs-cheatham", "side": CS, "kind": "infantry", "label": "Cheatham's division"},
            {"id": "cs-stewart", "side": CS, "kind": "infantry", "label": "Stewart's division"},
            {"id": "cs-breckinridge", "side": CS, "kind": "infantry", "label": "Breckinridge's division"},
            {"id": "cs-cleburne", "side": CS, "kind": "infantry", "label": "Cleburne's division"},
            {"id": "cs-hindman", "side": CS, "kind": "infantry", "label": "Hindman's division"},
            {"id": "cs-hood-column", "side": CS, "kind": "infantry", "label": "Hood's assault column",
             "strength": "c. 10,000"},
            {"id": "cs-preston", "side": CS, "kind": "infantry", "label": "Preston's division"},
            {"id": "cs-longstreet", "side": CS, "kind": "commander", "label": "James Longstreet"},
        ],
        terrain=[
            {"id": "creek", "kind": "river", "label": "West Chickamauga Creek", "line": CREEK},
            {"id": "lafayette-road", "kind": "road", "label": "LaFayette Road", "line": ROAD, "conjectural": True},
            {"id": "horseshoe", "kind": "hill", "label": "Horseshoe Ridge", "area": RIDGE, "conjectural": True},
            {"id": "reed", "kind": "bridge", "label": "Reed's Bridge", "at": list(REED)},
            {"id": "alexander", "kind": "bridge", "label": "Alexander's Bridge", "at": list(ALEX)},
            {"id": "rossville", "kind": "town", "label": "Rossville", "at": list(ROSSVILLE)},
            {"id": "kelly", "kind": "field", "label": "Kelly field", "area": fld(230, 1250, 280, 380), "conjectural": True},
            {"id": "poe", "kind": "field", "label": "Poe field", "area": fld(-50, 470, 230, 190), "conjectural": True},
            {"id": "brotherton", "kind": "field", "label": "Brotherton field", "area": fld(80, -170, 230, 190),
             "conjectural": True},
            {"id": "dyer", "kind": "field", "label": "Dyer field", "area": fld(-560, 0, 300, 250), "conjectural": True},
            {"id": "viniard", "kind": "farm", "label": "Viniard farm", "at": list(VINIARD), "conjectural": True},
            {"id": "jays", "kind": "building", "label": "Jay's Mill", "at": list(JAYS), "conjectural": True},
            {"id": "glenn", "kind": "building", "label": "Widow Glenn house", "at": list(GLENN), "conjectural": True},
            {"id": "lgm", "kind": "building", "label": "Lee and Gordon's Mill", "at": list(LGM)},
        ],
    )
