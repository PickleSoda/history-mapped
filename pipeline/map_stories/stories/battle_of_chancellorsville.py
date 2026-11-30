"""Battle of Chancellorsville, 30 April - 6 May 1863 - map story builder.

Anchors: Chancellorsville locality (OSM, -77.63443 38.30846); Hazel Grove, Fairview, Catharine Furnace, Zoan
Church, Salem Church, Wilderness Church (OSM place-of-worship at -77.67074 38.3117), Marye's Heights and the
Rappahannock line from `places`. Woods and breastworks are hand-drawn (conjectural) from the research text; the
roads are traced from OSM fragments (see TURNPIKE_LL and the notes above it).
Orientation: Union army entrenched round the Chancellor house facing east, south and, on 2 May evening, west; the
XI Corps stood along the Orange Turnpike (Route 3) west of Wilderness Church, its line running east-west, and
Jackson struck it from the west-north-west down the Turnpike. Fredericksburg and Marye's Heights lie about 15 km east; Confederates there face east.
Sources: Wikipedia, Battle of Chancellorsville (Background, Opposing forces, Battle sections).
"""
import math

from pipeline.map_stories.geo import ellipse, local
from pipeline.map_stories.layout import Story, facing_off, local_frame

ANCHOR = (-77.63443, 38.30846)
P = local_frame(ANCHOR)


def W(ll):
    return P(*local(ll, ANCHOR))


RAPP = [[-77.60234, 38.3493], [-77.60319, 38.33356], [-77.57112, 38.34827], [-77.56824, 38.33642],
        [-77.53511, 38.31089], [-77.50553, 38.32679], [-77.46584, 38.31871]]

# Road courses from OSM fragments (`places … --geometry road`): the Turnpike on modern Route 3 (Zoan Church
# sits on it), the Plank Road east on the Old Plank Road (past the McLaws Drive junction and Tabernacle
# Church) and west on the Orange Plank Road from the Brock Road to Wilderness Church. Gaps are straight.
ZOAN = (-77.57312, 38.29116)
TABERNACLE = (-77.58721, 38.28652)
SALEM = (-77.53103, 38.28879)          # Old Salem Church
BIVOUAC = (-77.62494, 38.29486)        # Old Plank Road at McLaws Drive (stand-in for the Furnace Road junction)
FURNACE = (-77.6484, 38.2887)
MERGE = (-77.5481, 38.2902)            # Old Plank Road meets Route 3
TURNPIKE_LL = [(-77.71135, 38.32327), (-77.70443, 38.32215), (-77.69618, 38.31998), (-77.6907, 38.31853),
               (-77.68135, 38.3123), (-77.67074, 38.3117), ANCHOR, (-77.63293, 38.30767), (-77.62596, 38.30568),
               (-77.60839, 38.29822), (-77.59458, 38.29528), (-77.58742, 38.29363), (-77.56782, 38.29136),
               (-77.5626, 38.29077), MERGE]
PLANK_E_LL = [ANCHOR, BIVOUAC, (-77.62145, 38.29145), (-77.61852, 38.28908), (-77.60052, 38.28415),
              (-77.58708, 38.28691), (-77.57609, 38.28655), (-77.56987, 38.2874), (-77.56177, 38.28757),
              (-77.55349, 38.28983), MERGE, (-77.5317, 38.28946), (-77.4971, 38.2914)]
PLANK_W_LL = [(-77.72799, 38.28741), (-77.72117, 38.29245), (-77.7146, 38.298), (-77.70887, 38.30118),
              (-77.70601, 38.30249), (-77.69722, 38.30368), (-77.68357, 38.30561), (-77.67945, 38.30642),
              (-77.67364, 38.30917), (-77.67074, 38.3117), ANCHOR]
# Jackson's flank march: Furnace Road, Jackson Trail East and West, Brock Road north to the Turnpike.
MARCH_LL = [BIVOUAC, FURNACE, (-77.64692, 38.28227), (-77.65221, 38.27443), (-77.6745, 38.26713),
            (-77.67541, 38.26312), (-77.68815, 38.27384), (-77.69696, 38.28834), (-77.70274, 38.29355),
            (-77.70887, 38.30118), (-77.70843, 38.3135), (-77.70708, 38.3165), (-77.70912, 38.32293)]


def cam(e, n, z):
    c = P(e, n)
    return {"center": [round(c[0], 5), round(c[1], 5)], "zoom": z}


def fit(st, e, n, z, units):
    """Keep units far outside the camera from stretching the frame."""
    mpp = 78271 * math.cos(math.radians(38.3)) / 2 ** z
    for u in units:
        try:
            ue, un = local(st.pl(u)["at"], ANCHOR)
        except Exception:
            continue
        inside = abs(ue - e) < 470 * mpp and abs(un - n) < 260 * mpp
        st.put(u, frame=inside)


ALL = ["u-hooker", "u-xii", "u-sykes", "u-meade", "u-ii", "u-iii", "u-birney", "u-i", "u-xi-devens", "u-xi-schurz",
       "u-xi-steinwehr", "u-art", "u-vi", "c-lee", "c-jackson", "c-stuart", "c-anderson", "c-mclaws", "c-rodes",
       "c-colston", "c-hill", "c-early", "c-art", "c-wilcox"]


def line(*pts):
    return [list(P(e, n)) for e, n in pts]


def LL(lls):
    return [list(W(ll)) for ll in lls]


def E(ll, de=0, dn=0):
    """A lon/lat point, optionally nudged by metres, in the local frame's output."""
    e, n = local(ll, ANCHOR)
    return P(e + de, n + dn)


def B(st, uid, e, n, f, w, d, **kw):
    st.put(uid, at=P(e, n), facing=f, width=w, depth=d, **kw)


def build() -> dict:
    st = Story()
    # ---------------------------------------------------------------- 1
    st.step("crossing", "Hooker's army closes on Chancellorsville", "30 April",
            """Hooker marches most of the Army of the Potomac up the Rappahannock and over the Rapidan,
            then down onto the Wilderness. By 30 April his columns gather at the Chancellor house, a brick
            mansion at the crossing of the Orange Turnpike and the Plank Road. Further east Sedgwick's VI Corps
            bridges the river below Fredericksburg to pin the Confederates there. Lee, with about 60,000 men
            against a far larger host, does something risky: he leaves Early with some 11,000 men on the heights
            at Fredericksburg and sends the rest west, with Anderson already digging in between Zoan and
            Tabernacle churches.""")
    B(st, "u-xii", -200, -700, 90, 800, 60)
    B(st, "u-sykes", 900, 300, 90, 600, 50)
    B(st, "u-meade", 1700, 1500, 90, 700, 50)
    B(st, "u-ii", 1100, 2400, 180, 800, 60)
    st.put("u-hooker", at=P(60, 70))
    B(st, "u-vi", 16200, -3500, 270, 1200, 60, frame=False)
    B(st, "c-early", 14200, -3000, 90, 1400, 60, frame=False)
    B(st, "c-anderson", 4735, -2180, 270, 1000, 50)
    B(st, "c-mclaws", 12500, -1500, 270, 800, 50, frame=False)
    B(st, "c-rodes", 13300, -1100, 270, 600, 50, frame=False)
    B(st, "c-colston", 13700, -1500, 270, 600, 50, frame=False)
    B(st, "c-hill", 14200, -1800, 270, 600, 50, frame=False)
    st.put("c-lee", at=P(14800, -1700), frame=False)
    st.put("c-jackson", at=P(14000, -1300), frame=False)
    st.side_move("u", "march", line((-8500, 5500), (-4000, 2500), (-1200, 500), (-200, 80)),
                 "Union march via the fords", conjectural=True)
    st.note(P(60, 250), "Chancellor house: Hooker's HQ", "label")

    # ---------------------------------------------------------------- 2
    st.step("may1-clash", "1 May: Jackson hits the Union advance", "1 May, 11:20",
            """Jackson meets Anderson near Zoan Church at 8 a.m., finds McLaws already there, and orders an
            advance at 11 a.m. along the Turnpike and the Plank Road. Hooker moves at the same hour, sending
            two of Meade's V Corps divisions down the River Road toward Banks's Ford, Sykes along the Turnpike and Slocum's XII
            Corps along the Plank Road. The armies collide at 11:20. McLaws pushes Sykes back, Sykes counterattacks
            and regains the ground, while Wright's brigade slips round Slocum's flank along the unfinished
            railroad.""", camera=cam(3100, -500, 12.7))
    st.put("c-rodes", at=P(4400, -2380), move="march", frame=True)
    st.put("c-colston", at=P(5300, -2400), move="march", frame=True)
    st.put("c-hill", at=P(6200, -2330), move="march", frame=True)
    st.put("c-jackson", at=P(2700, -2900), move="march", frame=True)
    st.put("u-sykes", at=P(3000, -1340), move="advance", facing=105, state="engaged")
    st.put("c-mclaws", facing_off(st.pl("u-sykes"), depth=50, gap=6, width=700), move="march", state="engaged", frame=True)
    st.put("u-xii", at=P(1900, -2330), move="advance", facing=110)
    st.put("c-anderson", facing_off(st.pl("u-xii"), depth=50, gap=6, width=900), move="attack", state="engaged")
    st.put("u-xii", state="engaged")
    st.put("u-meade", at=P(3300, 1700), move="advance")
    st.put("u-ii", at=P(500, 400), facing=90, move="advance")
    st.put("c-lee", at=P(4800, -1900), move="march", frame=True)
    st.note(P(3000, -950), "First shots, 11:20 a.m.", "clash")

    fit(st, 3100, -500, 12.7, ALL)

    # ---------------------------------------------------------------- 3
    st.step("may1-withdraw", "1 May: Hooker halts and falls back", "1 May, afternoon",
            """With Meade's divisions nearing Banks's Ford and his officers sure the high ground at Zoan
            Church was within reach, Hooker stops the advance. He had resolved before the campaign to fight
            defensively and to dare Lee to attack him, so he orders the corps back into the thickets round
            Chancellorsville. Meade is said to have protested bitterly. That night the Federals cut log
            breastworks and abatis, while the XI Corps camps on the Turnpike beyond Wilderness Church.""",
            camera=cam(-800, -300, 12.7))
    st.put("u-sykes", at=P(750, 250), move="retreat", state="ready", facing=90)
    st.put("u-xii", at=P(300, -900), move="retreat", state="ready", facing=135)
    st.put("u-meade", at=P(1700, 1500), move="retreat")
    st.put("u-ii", at=P(1300, 200), move="advance")
    st.put("c-mclaws", at=P(2300, -1150), move="advance", state="ready", facing=285)
    st.put("c-anderson", at=P(2200, -2450), move="advance", state="ready", facing=290)
    B(st, "u-iii", -1200, -900, 180, 600, 50, conjectural=True)
    B(st, "u-birney", -2000, -500, 200, 500, 50, conjectural=True)
    B(st, "u-xi-devens", -4500, 770, 220, 900, 40)
    B(st, "u-xi-schurz", -3650, 400, 180, 900, 40)
    B(st, "u-xi-steinwehr", -2500, 300, 180, 700, 40)

    fit(st, -800, -300, 12.7, ALL)

    # ---------------------------------------------------------------- 4
    st.step("council", "1 May night: Lee and Jackson plan the flank march", "1 May, night",
            """Lee and Jackson meet where the Furnace Road leaves the Plank Road. Jackson expects Hooker
            to retreat across the river; Lee judges that he will not, and wants to attack. Stuart rides in with
            word from Fitzhugh Lee that Hooker's right flank is in the air: the XI Corps, camped on the
            Turnpike past Wilderness Church, has nothing to anchor it. Charles Wellford of Catharine Furnace shows
            Jackson's mapmaker Hotchkiss a newly cut road through the woods that will hide a march. Lee tells
            Jackson to go.""", camera=cam(-1100, -600, 12.7))
    st.put("c-lee", at=E(BIVOUAC, 200, 80), move="march")
    st.put("c-jackson", at=E(BIVOUAC, -150, -120), move="march")
    st.put("c-stuart", at=E(BIVOUAC, 500, 300))
    st.note(P(-4500, 1550), "XI Corps flank 'in the air'", "event")
    st.note(P(-1250, -2900), "Wellford shows a hidden road", "label")

    fit(st, -1100, -600, 12.7, ALL)

    # ---------------------------------------------------------------- 5
    st.step("may2-march", "2 May: Jackson's twelve-mile march", "2 May, 7-8 a.m. to mid-afternoon",
            """Leaving Lee only two divisions, about 13,000 men and 24 guns, to face some 70,000 Federals,
            Jackson takes his 28,000 Second Corps round the Union right by roundabout roads. Stuart's cavalry
            screens the column; Sickles later reported that his men watched it pass for over three hours.
            Sickles sends Birney and Berdan's sharpshooters to cut it at Catharine Furnace, but the 23rd
            Georgia resists there and on the unfinished railroad until it is overwhelmed by 5 p.m., most of
            its men captured. A. P. Hill turns two brigades back. Hooker at 9:30 warns Howard to watch his
            right; Howard answers that he is taking measures.""", camera=cam(-3500, -2000, 12.35))
    route = [W(ll) for ll in MARCH_LL]
    st.put("c-rodes", at=route[11], move="march", facing=0, via=route[:11], conjectural=True, width=350)
    st.put("c-colston", at=route[9], move="march", facing=0, via=route[:9], conjectural=True, width=350)
    st.put("c-hill", at=route[6], move="march", facing=330, via=route[:6], conjectural=True, width=350)
    st.put("c-jackson", at=E(MARCH_LL[11], 250, -150), move="march", via=route[:11], conjectural=True)
    st.put("c-stuart", at=P(-4800, -1300), move="march", conjectural=True)
    st.put("u-birney", at=P(-1250, -1900), move="attack", facing=180, state="engaged")
    st.note(P(-1250, -2750), "23rd Georgia rear guard, to c. 5 p.m.", "clash")
    st.note(P(-1650, -300), "Sickles watches the column pass", "event")

    fit(st, -3500, -2000, 12.35, ALL)

    # ---------------------------------------------------------------- 6
    st.step("may2-attack", "2 May: the XI Corps is struck in flank", "2 May, 5:30 p.m.",
            """Jackson turns onto the Turnpike and forms two lines stretching almost a mile on either side of
            it: Rodes's division in front, Colston's 200 yards behind, with A. P. Hill's division following.
            Most of Howard's men are at supper, rifles unloaded and stacked. Rodes goes forward at 5:30 after a
            nod. Rabbits and foxes bolt out of the western woods before the rebel yell. Two regiments of von Gilsa's
            brigade, the 153rd Pennsylvania and 54th New York, are swept away, the two guns at the end of the line
            are captured and turned round, and Devens's division is shattered in minutes.""", camera=cam(-4300, 700, 12.8))
    st.put("u-birney", state="ready")
    st.put("c-colston", at=P(-5170, 1210), move="march", via=route[10:13], facing=110, width=3000, depth=50)
    st.put("c-hill", at=P(-5550, 1350), move="march", via=route[7:13], facing=110, width=1500, depth=40)
    st.put("c-rodes", at=P(-5000, 1150), move="attack", via=route[12:13], facing=110, width=3000, depth=50, state="engaged")
    st.put("u-xi-devens", state="engaged")
    st.put("c-jackson", at=P(-5350, 950), move="march")
    st.put("c-stuart", at=P(-6000, -1800), move="march")
    st.note(P(-3700, 1350), "Devens's division collapses", "clash")

    fit(st, -4300, 700, 12.8, ALL)

    # ---------------------------------------------------------------- 7
    st.step("may2-night", "2 May night: Jackson shot by his own men", "2 May, dusk and night",
            """Schurz swings his division from east-west to north-south with remarkable speed and holds
            for about twenty minutes, and Dilger's guns briefly drive the Confederates from the Turnpike, but
            the weight of the attack breaks them too. Buschbeck makes a last stand and retires in order.
            Panicked men pour into the Chancellorsville clearing as Hooker rushes Berry's division forward and
            Fairview gunners unlimber. By dark Jackson's corps has gained more than a mile and a quarter, but
            is almost as disordered as the beaten Federals. Riding back from beyond his lines on the Plank
            Road, Jackson is shot by men of the 18th North Carolina.""", camera=cam(-2300, 300, 13.3))
    st.put("u-xi-devens", at=P(-900, 1250), move="rout", state="routed", facing=0, width=700)
    st.put("u-xi-schurz", at=P(-3650, 400), facing=270, width=700, state="wavering")
    st.put("u-xi-schurz", at=P(-1000, 700), move="rout", state="routed")
    st.put("u-xi-steinwehr", at=P(-1800, 300), facing=270, state="wavering", move="retreat")
    st.put("c-rodes", at=P(-2500, 280), move="advance", state="ready", facing=95)
    st.put("c-colston", at=P(-3200, 370), move="advance", state="ready", facing=95)
    st.put("c-hill", at=P(-3900, 420), move="advance", facing=95)
    st.put("u-birney", at=P(-1700, -650), move="retreat", facing=270)
    B(st, "u-art", -760, -140, 270, 450, 30)
    st.put("c-jackson", at=P(-2100, 150), move="advance", state="wounded")
    st.note(P(-2100, 400), "Jackson wounded by friendly fire", "event")

    fit(st, -2300, 300, 13.3, ALL)

    # ---------------------------------------------------------------- 8
    st.step("may3-hazel", "3 May dawn: Hazel Grove is given up", "3 May, early",
            """The two halves of Lee's army are still divided, with Sickles's III Corps on the high ground
            at Hazel Grove between them. Reynolds's I Corps has arrived overnight to replace the XI Corps'
            losses. Hooker, however, orders Sickles to leave Hazel Grove for a new position on the Plank Road.
            Archer's brigade falls on the rear of the withdrawing men and takes about 100 prisoners and four
            guns. Colonel Porter Alexander quickly turns the hill into an artillery platform of 30 guns. Hill,
            wounded, has called in Stuart, who takes command of the Second Corps.""", camera=cam(-1500, 500, 13.3))
    st.put("u-iii", at=P(-450, 50), move="retreat", facing=270, width=600)
    st.put("u-birney", at=P(-750, -900), move="retreat", facing=270)
    B(st, "u-i", -800, 2100, 270, 800, 50, conjectural=True)
    B(st, "c-art", -1650, -700, 90, 350, 30)
    st.put("c-hill", at=P(-1900, -250), move="attack", facing=90, width=800, state="ready")
    st.put("c-stuart", at=P(-3000, 250), move="march")
    st.note(P(-1650, -1100), "Archer takes 4 guns and c. 100 men", "capture")

    fit(st, -1500, 500, 13.3, ALL)

    # ---------------------------------------------------------------- 9
    st.step("may3-assault", "3 May: the Confederates assault the salient", "3 May, 5:30 - 10 a.m.",
            """At about 5:30 Stuart sends in the divisions of Heth, Colston and Rodes astride the Plank
            Road, while Anderson and McLaws attack from the south and southeast. The Federals fight from earthworks
            and the day becomes the hardest of the campaign. Heth and Colston gain a little and are thrown
            back; Rodes's late push, with the Hazel Grove guns joined by twenty more on the Plank Road,
            carries the morning. The Confederate gunners outshoot the Fairview batteries until the Federals'
            ammunition runs short. At 9:15 a cannonball strikes the wooden pillar Hooker is leaning against,
            probably concussing him.""", camera=cam(-500, 200, 13.0))
    st.put("c-hill", facing_off(st.pl("u-art"), depth=40, gap=6, width=800), move="attack", state="engaged")
    st.put("u-art", state="engaged")
    st.put("c-colston", at=P(-1650, 300), move="advance", facing=90, width=700)
    st.put("c-rodes", at=P(-2900, 300), move="advance", width=900)
    st.fire("c-art", st.at("u-art"), "Hazel Grove guns")
    B(st, "u-ii", 1050, -450, 120, 900, 50)
    B(st, "u-xii", 300, -900, 180, 900, 50, state="ready")
    st.put("c-anderson", at=P(300, -1650), move="attack", facing=0, width=900, state="engaged")
    st.put("u-xii", state="engaged")
    st.put("c-mclaws", facing_off(st.pl("u-ii"), depth=50, gap=6, width=900), move="attack", state="engaged")
    st.put("u-ii", state="engaged")
    st.put("u-hooker", state="wounded")
    st.put("u-xi-devens", at=P(500, 1500), move="retreat")
    st.note(P(60, 250), "Hooker stunned, 9:15 a.m.", "event")

    fit(st, -500, 200, 13.0, ALL)

    # ---------------------------------------------------------------- 10
    st.step("may3-fairview", "3 May: Fairview lost, the two wings join", "3 May, 10 a.m.",
            """Fairview is evacuated at 9:30, briefly retaken, and by 10 Hooker orders it abandoned for
            good. Its loss dooms the Union position at the crossroads, and the Army of the Potomac begins a
            fighting retreat toward the positions circling United States Ford. Soon after 10 a.m. the two
            halves of Lee's army come together before the Chancellor mansion and Lee rides in to
            roaring cheers. About 76,000 Federals had faced some 43,000 Confederates on this front, yet the
            Federals now give up the clearing. Fighting that day cost both armies together 21,357 men
            across three battles.""", camera=cam(0, 1200, 12.8))
    st.put("u-art", at=P(1100, 1500), move="retreat", state="ready", facing=225)
    st.put("c-hill", at=P(-700, -140), move="advance", facing=90, state="ready")
    st.put("c-colston", at=P(-500, 500), move="advance", state="ready")
    st.put("c-rodes", at=P(-700, 1100), move="advance", state="ready", width=500)
    st.put("c-lee", at=P(100, -150), move="march")
    st.put("c-anderson", at=P(300, -500), move="advance", state="ready", facing=0)
    st.put("c-mclaws", at=P(1300, 100), move="advance", state="ready")
    st.put("u-xii", at=P(2300, 3100), move="retreat", facing=225, state="ready")
    st.put("u-ii", at=P(1000, 2400), move="retreat", facing=225, state="ready")
    st.put("u-iii", at=P(2900, 2300), move="retreat", facing=225, state="ready")
    st.put("u-hooker", at=P(1100, 2000), move="retreat", state="ready")
    st.note(P(60, -300), "Lee greeted before the Chancellor house", "event")

    fit(st, 0, 1200, 12.8, ALL)

    # ---------------------------------------------------------------- 11
    st.step("may3-fredericksburg", "3 May: Sedgwick storms Marye's Heights", "3 May, from 7 a.m.",
            """Far to the east Early faces four Federal divisions: Gibbon north of the town and three of
            Sedgwick's VI Corps in line from the town to Deep Run. Barksdale's Mississippians hold Marye's
            Heights, with Hays's Louisianans brought up on their left. Two attacks on the stone wall fail. A flag
            of truce lets the Federals see how thinly it is held, and a third assault overruns the heights.
            Early falls back in good order, and the road to Chancellorsville lies open, but Sedgwick wastes time
            forming a marching column.""", camera=cam(14000, -1200, 13.4))
    st.put("c-early", at=P(14300, -1100), move="march", facing=90, width=1200, state="engaged", frame=True)
    st.put("u-vi", facing_off(st.pl("c-early"), depth=50, gap=6, width=1200), move="attack", state="engaged", frame=True)
    st.put("c-early", state="wavering")
    B(st, "c-wilcox", 12500, -1500, 90, 800, 50, frame=True)
    st.note(P(14500, -500), "Third assault overruns the stone wall", "clash")

    fit(st, 14000, -1200, 13.4, ALL)

    # ---------------------------------------------------------------- 12
    st.step("may3-salem", "3 May evening: Salem Church stops Sedgwick", "3 May, 5:30 p.m.",
            """Sedgwick's column, led by Brooks, then Newton and Howe, is delayed for hours by Wilcox's
            Alabama brigade, which retires step by step to the ridge at Salem Church. There three brigades of
            McLaws's division and one of Anderson's join him, bringing the Confederates to about 10,000. At
            5:30 two of Brooks's brigades attack on both sides of the Plank Road. The advance south of the road
            reaches the churchyard but is thrown out, and the attack north of it cannot break the line. Wilcox
            calls it a bloody repulse. Hooker blames Sedgwick for not moving with enough drive.""", camera=cam(10500, -2000, 12.8))
    st.put("c-early", at=P(13000, -1500), state="ready", move="retreat")
    st.put("c-wilcox", at=E(SALEM, -80, 30), move="retreat", width=700, state="engaged")
    st.put("c-mclaws", at=E(SALEM, -110, 680), move="march", facing=90, width=700, state="engaged")
    st.put("u-vi", at=E(SALEM, 300, 150), move="advance", facing=270, width=2000, state="engaged")
    st.note(E(SALEM, 0, -350), "Attack reaches the churchyard, is thrown back", "clash")

    fit(st, 10500, -2000, 12.8, ALL)

    # ---------------------------------------------------------------- 13
    st.step("withdrawals", "4-6 May: both Union wings recross the river", "4 - 6 May",
            """Seeing that Hooker threatens nothing, Lee sends Anderson to join McLaws against Sedgwick, who
            has formed a strong three-sided line with its flanks on the Rappahannock. Early retakes Marye's
            Heights on the morning of 4 May. The attack, delayed by McLaws's passivity, begins about
            6 p.m. and pushes Sedgwick's left-centre back. Sedgwick crosses at Banks's Ford before dawn on 5
            May. Hooker puts the question to a council, which votes to fight, then overrules it and withdraws
            across United States Ford on the night of 5-6 May, the V Corps serving as rear guard.""")
    st.put("c-early", at=P(11000, -1700), move="attack", facing=270, width=1200)
    st.put("c-anderson", at=P(7000, -1300), move="march", facing=90, state="ready")
    st.put("c-lee", at=P(6500, -1300), move="march")
    st.put("u-vi", at=P(8800, 600), move="retreat", facing=0, width=1200, state="ready")
    st.put("u-xii", at=P(2900, 4300), move="retreat", state="ready")
    st.put("u-ii", at=P(2200, 3900), move="retreat")
    st.put("u-iii", at=P(3400, 3700), move="retreat")
    st.put("u-hooker", at=P(2600, 4200), move="retreat")
    st.note(P(8650, 800), "Banks's Ford: Sedgwick crosses 5 May", "event")
    st.note(P(2800, 4700), "U.S. Ford: Hooker crosses 5-6 May", "event")

    # ------------------------------------------------------------ document
    terrain = [
        {"id": "rappahannock", "kind": "river", "label": "Rappahannock River", "line": RAPP},
        {"id": "turnpike", "kind": "road", "label": "Orange Turnpike", "conjectural": True,
         "line": LL(TURNPIKE_LL)},
        {"id": "plank-road", "kind": "road", "label": "Orange Plank Road", "conjectural": True,
         "line": LL(PLANK_E_LL)},
        {"id": "plank-road-west", "kind": "road", "label": "Orange Plank Road", "conjectural": True,
         "line": LL(PLANK_W_LL)},
        {"id": "wilderness", "kind": "woods", "label": "The Wilderness", "conjectural": True,
         "area": [list(p) for p in ellipse(ANCHOR, 6500, 3000, 0)]},
        {"id": "chancellorsville", "kind": "building", "label": "Chancellor house", "at": list(P(0, 0))},
        {"id": "hazel-grove", "kind": "hill", "label": "Hazel Grove",
         "area": [list(p) for p in ellipse(W((-77.65332, 38.30291)), 350, 250, 0)]},
        {"id": "fairview", "kind": "hill", "label": "Fairview",
         "area": [list(p) for p in ellipse(W((-77.64309, 38.30722)), 250, 200, 0)]},
        {"id": "wilderness-church", "kind": "building", "label": "Wilderness Church",
         "at": list(W((-77.67074, 38.3117)))},
        {"id": "catharine-furnace", "kind": "building", "label": "Catharine Furnace",
         "at": list(W((-77.6484, 38.2887)))},
        {"id": "zoan-church", "kind": "building", "label": "Zoan Church", "at": list(W(ZOAN))},
        {"id": "tabernacle-church", "kind": "building", "label": "Tabernacle Church", "at": list(W(TABERNACLE))},
        {"id": "salem-church", "kind": "building", "label": "Salem Church", "at": list(W(SALEM))},
        {"id": "marye", "kind": "hill", "label": "Marye's Heights",
         "area": [list(p) for p in ellipse(W((-77.46766, 38.29872)), 450, 350, 0)]},
        {"id": "breastworks", "kind": "wall", "label": "Union breastworks (approx.)", "conjectural": True,
         "line": line((2000, 2000), (1700, 800), (1500, 0), (1300, -900), (700, -1300))},
        {"id": "us-ford", "kind": "pass", "label": "U.S. Ford (approx.)", "conjectural": True,
         "at": list(W((-77.60234, 38.3493)))},
        {"id": "banks-ford", "kind": "pass", "label": "Banks's Ford (approx.)", "conjectural": True,
         "at": list(W((-77.53511, 38.31089)))},
    ]
    units = [
        {"id": "u-hooker", "side": "u", "kind": "commander", "label": "Hooker"},
        {"id": "u-xii", "side": "u", "kind": "infantry", "label": "XII Corps (Slocum)"},
        {"id": "u-sykes", "side": "u", "kind": "infantry", "label": "Sykes's division, V Corps"},
        {"id": "u-meade", "side": "u", "kind": "infantry", "label": "V Corps (Meade)"},
        {"id": "u-ii", "side": "u", "kind": "infantry", "label": "II Corps (Couch)"},
        {"id": "u-iii", "side": "u", "kind": "infantry", "label": "III Corps (Sickles)"},
        {"id": "u-birney", "side": "u", "kind": "infantry", "label": "Birney and Berdan"},
        {"id": "u-i", "side": "u", "kind": "infantry", "label": "I Corps (Reynolds)"},
        {"id": "u-xi-devens", "side": "u", "kind": "infantry", "label": "XI Corps: Devens"},
        {"id": "u-xi-schurz", "side": "u", "kind": "infantry", "label": "XI Corps: Schurz"},
        {"id": "u-xi-steinwehr", "side": "u", "kind": "infantry", "label": "XI Corps: Steinwehr"},
        {"id": "u-art", "side": "u", "kind": "artillery", "label": "Fairview batteries"},
        {"id": "u-vi", "side": "u", "kind": "infantry", "label": "VI Corps (Sedgwick)"},
        {"id": "c-lee", "side": "c", "kind": "commander", "label": "Lee"},
        {"id": "c-jackson", "side": "c", "kind": "commander", "label": "Jackson"},
        {"id": "c-stuart", "side": "c", "kind": "commander", "label": "Stuart"},
        {"id": "c-anderson", "side": "c", "kind": "infantry", "label": "Anderson's division"},
        {"id": "c-mclaws", "side": "c", "kind": "infantry", "label": "McLaws's division"},
        {"id": "c-rodes", "side": "c", "kind": "infantry", "label": "Rodes's division"},
        {"id": "c-colston", "side": "c", "kind": "infantry", "label": "Colston's division"},
        {"id": "c-hill", "side": "c", "kind": "infantry", "label": "A. P. Hill's division"},
        {"id": "c-early", "side": "c", "kind": "infantry", "label": "Early's division"},
        {"id": "c-art", "side": "c", "kind": "artillery", "label": "Alexander's guns"},
        {"id": "c-wilcox", "side": "c", "kind": "infantry", "label": "Wilcox's brigade"},
    ]
    return st.doc(
        schema=2, slug="battle-of-chancellorsville", kind="battle",
        entity={"name": "Battle of Chancellorsville", "wikidata": "Q745979"},
        title="Battle of Chancellorsville", date_label="30 April - 6 May 1863", year=1863,
        intro="""In the spring of 1863 Joseph Hooker led the Army of the Potomac, well over twice the size of
        Lee's Army of Northern Virginia, across the Rappahannock and Rapidan to take Lee in the rear. He
        stopped in the Wilderness of Spotsylvania at the Chancellor house. Lee answered by dividing his small
        army twice. He left Early at Fredericksburg, then sent Jackson with his Second Corps on a twelve-mile
        march round the Union right while he himself held the front with two divisions. At dusk on 2 May
        Jackson crushed the XI Corps, and on 3 May the reunited Confederates drove Hooker from the crossroads.
        Sedgwick's attempt to relieve him was stopped at Salem Church, and Hooker recrossed the river on
        5-6 May. Some historians call it Lee's "perfect battle", and it cost him Jackson.""",
        outcome="Confederate victory: Hooker recrossed the Rappahannock on 5-6 May; Jackson, wounded on 2 May, died on 10 May.",
        uncertainty="""The exact positions of the lines are reconstructed from written accounts and are
        conjectural: the Wilderness woods, the Turnpike and Plank Road courses (reconstructed on the assumption
        that modern Route 3 keeps the Turnpike's line and the Old and Orange Plank roads the Plank Road's,
        with straight gaps), the Union breastworks, the
        route of Jackson's march, the sites of Banks's and U.S. Fords, and the arrangement of the Union corps
        in the horseshoe on 3 May. Division and brigade frontages are schematic. Several of the clock
        times are recorded only as approximate. Loss figures differ: one count gives 17,287 Union
        casualties for the campaign and 12,764 Confederate; another gives 17,197 Union and 13,303
        Confederate.""",
        sources=[{"title": "Battle of Chancellorsville - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_Chancellorsville", "kind": "web"}],
        sides=[
            {"id": "u", "name": "Union (Army of the Potomac)", "color": "#1d4ed8",
             "polity": {"name": "Union (1861-1865)", "wikidata": "Q214102"},
             "commanders": [{"name": "Joseph Hooker", "wikidata": "Q315597", "role": "army commander"}],
             "strength": "c. 133,868 in the campaign; c. 106,000 at Chancellorsville",
             "losses": "17,287 in the campaign (12,145 at Chancellorsville)"},
            {"id": "c", "name": "Confederate (Army of Northern Virginia)", "color": "#9ca3af",
             "polity": {"name": "Confederate States of America", "wikidata": "Q81931"},
             "commanders": [{"name": "Robert E. Lee", "wikidata": "Q165557", "role": "army commander"}],
             "strength": "60,298", "losses": "12,764"},
        ],
        units=units, terrain=terrain,
    )
