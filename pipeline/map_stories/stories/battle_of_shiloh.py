"""Battle of Shiloh, 6-7 April 1862 - map story builder.

Anchors: Peach Orchard (OSM landuse=orchard) as origin; Shiloh Church, Pittsburg Landing, Fraley, Seay,
Duncan, Wicker and Jones Fields, Bloody Pond, Water Oaks Pond, Sunken Road track from `places`; Owl Creek,
Lick Creek, Hamburg-Purdy and Hamburg-Savannah road lines from OSM. The Tennessee River is left to the base map.
Orientation: Confederates attacked from the south-west (Corinth) facing north-north-east; the Union camps
faced south with the river and Pittsburg Landing at their back (north-east). On 6 April evening the Union Last
Line ran west from the landing to the Hamburg-Savannah Road (facing south), then north along it (facing west). On 7 April the Union attacked south-west and the Confederates
withdrew toward Corinth. Sources: Wikipedia, Battle of Shiloh (sections on opposing forces and the two days).
Unit positions inside the camps and lines are reconstructions from the narrative, hence conjectural.
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, ent, local_frame

ANCHOR = (-88.33201, 35.13192)  # Peach Orchard
P = local_frame(ANCHOR)

LANDING = [-88.32305, 35.15032]
CHURCH = [-88.35499, 35.13368]
FRALEY = (-88.36017, 35.12222)
SEAY = (-88.35570, 35.11977)
DUNCAN = (-88.34074, 35.13730)
WICKER = (-88.33236, 35.13549)
BLOODY = (-88.33208, 35.13341)
WATER_OAKS = (-88.35046, 35.13839)
JONES = (-88.34758, 35.14832)
SUNKEN = (-88.33660, 35.13395)

OWL_CREEK = [[-88.34571, 35.1631], [-88.34731, 35.16264], [-88.34845, 35.16016], [-88.3512, 35.1586], [-88.35641, 35.15498],
             [-88.35608, 35.1529], [-88.37073, 35.14116], [-88.38814, 35.13553], [-88.39328, 35.13244], [-88.40252, 35.12515],
             [-88.41076, 35.12004]]
HAMBURG_PURDY_ROAD = [[-88.32807, 35.12848], [-88.33316, 35.12826], [-88.3351, 35.12857], [-88.33731, 35.1294],
                      [-88.34009, 35.13115], [-88.34808, 35.1349], [-88.3539, 35.13812], [-88.35802, 35.13875],
                      [-88.36053, 35.13817]]
HAMBURG_SAVANNAH_ROAD = [[-88.32807, 35.12848], [-88.32916, 35.12888], [-88.32956, 35.12925], [-88.33077, 35.13114],
                         [-88.33161, 35.13363], [-88.33169, 35.1345], [-88.3312, 35.13665], [-88.33278, 35.14383],
                         [-88.33307, 35.14574], [-88.33295, 35.14633], [-88.33376, 35.1486], [-88.33658, 35.15384]]
LICK_CREEK = [[-88.31515, 35.12137], [-88.31521, 35.12262], [-88.31409, 35.12308], [-88.31299, 35.1228], [-88.31211, 35.12296],
              [-88.31036, 35.12278], [-88.30936, 35.12152], [-88.31079, 35.1218], [-88.3119, 35.12126], [-88.30936, 35.12035],
              [-88.30607, 35.11975], [-88.30145, 35.12018], [-88.29975, 35.12116]]

def build() -> dict:
    st = Story()

    def u(uid, at, facing, width, depth=40, **kw):
        st.put(uid, at=at, facing=facing, width=width, depth=depth, **kw)

    # ---- 1 camps
    st.step("camps", "Unwatched camps", "Before dawn, 6 April", """
        Grant's army lies in loose camps around Shiloh, a log church three miles inland from Pittsburg Landing.
        Sherman and Prentiss, with the greenest troops, are the farthest forward; McClernand, Hurlbut and W.H.L. Wallace
        sit behind them, and Stuart's brigade is out on the left near Lick Creek. There are no entrenchments and few pickets.
        South of the camps the Confederate army from Corinth has been in position since the afternoon of 5 April. Around midnight
        Colonel Peabody of Prentiss's division sends a patrol out to Seay Field after reports of enemy sightings.""",
        entities=[ent("Ulysses S. Grant", "Q34836", role="Union commander, at Savannah", show=False),
                  ent("Albert Sidney Johnston", "Q361140", role="Confederate commander")])
    u("sherman", P(-2100, 150), 195, 1500, conjectural=True)
    u("prentiss", P(-1300, -600), 195, 1300, conjectural=True)
    u("mcclernand", P(-1000, 1000), 195, 1400, conjectural=True)
    u("hurlbut", P(300, 1300), 195, 1200, conjectural=True)
    u("w-wallace", P(500, 1800), 195, 1000, conjectural=True)
    u("stuart", P(1150, -450), 195, 600, conjectural=True)
    u("hardee", P(-3100, -2100), 15, 2200, 60, conjectural=True)
    u("bragg", P(-3200, -2700), 15, 2000, 60, conjectural=True)
    u("polk", P(-3600, -3300), 15, 1400, 60, frame=False, conjectural=True)
    u("breckinridge", P(-2500, -3500), 15, 1200, 60, frame=False, conjectural=True)
    u("hardcastle", P(-2400, -1250), 15, 220, 20, conjectural=True)
    u("powell", P(-1500, -700), 215, 130, 20, conjectural=True)
    st.state("camp-prentiss", state="held")
    st.state("camp-sherman", state="held")

    # ---- 2 Fraley
    st.step("fraley", "Shots at Fraley Field", "About 5:00 am", """
        Major Powell's five companies walk down a farm road toward Seay Field and meet Major Hardcastle's Mississippi
        skirmishers in the corner of Fraley's cotton field. The firefight lasts for over an hour. At about 5:30 Johnston
        hears it and orders a general attack, leaving Beauregard to direct men and supplies from the rear. Powell's fight
        partly spoils the surprise, giving thousands of Union soldiers a short warning, though Sherman is not convinced of a
        real attack until, on a ride toward Rea Field after 7:00, he is slightly wounded and an orderly is shot dead.""",
        entities=[ent("P. G. T. Beauregard", "Q313976", role="Confederate second in command")])
    st.put("powell", at=P(-2330, -960), facing=215, move="advance", state="engaged")
    st.put("hardcastle", state="engaged")
    st.put("hardee", at=P(-2900, -1700), move="advance")
    st.put("bragg", at=P(-3000, -2200), move="advance")
    st.note(P(-2450, -1060), "First shots, about 5:00", "clash")

    # ---- 3 line extended
    st.step("line", "A three-mile wave", "Around 7:30 am", """
        It takes about an hour to ready all the Confederate brigades. Hardee and Bragg begin the advance with their divisions
        in a single line almost three miles wide. At about 7:30 Beauregard orders Polk and Breckinridge in on the left and
        right, but this only lengthens the line. Corps are intermingled, so each corps commander takes a sector rather than
        his own men. The attack is a plain frontal push, and it carries no extra weight on the east side, which was the
        flank the Confederates meant to turn.""")
    st.put("polk", at=P(-3600, -1000), move="advance", frame=True)
    st.put("hardee", at=P(-2400, -850), width=1400, move="advance")
    st.put("bragg", at=P(-1000, -900), width=1300, move="advance")
    st.put("breckinridge", at=P(200, -800), width=1000, move="advance", frame=True)
    st.put("powell", at=P(-2000, -400), move="retreat", state="wavering")
    st.put("hardcastle", at=P(-2300, -400), move="advance", state="ready")

    # ---- 4 camps overrun
    st.step("camps-overrun", "The camps fall", "8:30 - 9:30 am", """
        Sherman's raw regiments face a frontal assault by Hardee, Bragg and Polk; some break, but he slowly falls back to a
        position behind Shiloh Church. Peabody is killed, and by 8:30 his brigade is pushed north; Prentiss's remaining
        brigade holds a little longer against Gladden and Chalmers and loses its camp near 9:00. The Confederates stop to
        loot the tents, which gives Prentiss time to withdraw northward. Hurlbut, meeting fleeing men on the Hamburg-Savannah
        road near Wicker Field, settles his brigades farther south near a peach orchard.""")
    st.put("hardee", at=P(-2300, 0), facing=15, move="attack", state="engaged", width=1100)
    st.put("bragg", at=P(-1100, -250), move="attack", state="engaged")
    st.put("polk", at=P(-3500, -200), move="attack", state="engaged", width=1100)
    st.put("sherman", at=P(-2000, 700), move="retreat", state="engaged")
    st.put("prentiss", at=P(-700, 0), move="retreat", state="wavering", width=900)
    st.hide("hardcastle")
    st.put("mcclernand", at=P(-1500, 750), move="advance")
    st.put("hurlbut", at=P(100, 200), move="advance", width=800)
    st.put("powell", at=P(-1300, 100), state="wavering")
    st.state("camp-prentiss", state="captured")
    st.state("camp-sherman", state="captured")
    st.note(P(-1800, -150), "Camps looted", "event")

    # ---- 5 Grant & left
    st.step("left", "Grant lands; the left is pressed", "9:00 - 10:30 am", """
        Grant, on crutches after a fall from his horse, hears the guns at Savannah, orders Nelson up the east bank, tells Lew
        Wallace to be ready at Crump's Landing, and reaches the landing about 9:00 to find stragglers piling up. W.H.L. Wallace's
        brigades take positions near Duncan Field and the Sunken Road, where the early fight is mostly artillery. At 9:30
        Johnston hears of Union troops on his right flank, sends two of Bragg's brigades there and calls up Breckinridge's
        reserve. What his scouts had found was Stuart's camp near Lick Creek, now attacked by Chalmers and Jackson.""",
        entities=[ent("Ulysses S. Grant", "Q34836", role="Union commander", show=True)])
    u("grant", LANDING, 195, 10, 10)
    u("w-wallace", P(-450, 350), 205, 700, 40, move="advance", state="ready", conjectural=True)
    u("mcarthur", P(700, -200), 195, 500, 30, conjectural=True)
    u("chalmers-jackson", P(1050, -1300), 15, 900, 50, conjectural=True)
    st.put("stuart", at=P(1150, -550), state="engaged")
    st.put("chalmers-jackson", at=P(1100, -1000), move="attack", state="engaged")
    st.put("breckinridge", at=P(600, -1100), move="march")

    # ---- 6 crossroads
    st.step("crossroads", "A continuous Union front", "10:00 - 11:30 am", """
        By shortly after 10:00 the broken Sherman has re-formed north of the church near the crossroads of the Hamburg-Purdy
        and Pittsburg-Corinth roads, and for the first time the Union has an unbroken line, from Sherman and McClernand across
        Wallace and Prentiss at the Sunken Road to Hurlbut at the Peach Orchard, McArthur and Stuart. At 11:00 the Confederates
        attack Sherman and McClernand again with parts of seven brigades and hold the Hamburg-Purdy Road by 11:20; Sherman
        and McClernand fall back about 200 yards north of the crossroads. On the far left most of the 71st Ohio flees from Stuart's brigade, and Stuart is
        wounded.""")
    st.put("sherman", at=P(-2000, 950), state="engaged", width=900)
    st.put("mcclernand", at=P(-1250, 900), width=900, state="engaged")
    st.put("w-wallace", at=P(-650, 520), width=700, state="engaged")
    st.put("prentiss", at=P(-300, 270), width=500, state="engaged", move="retreat")
    st.put("hurlbut", at=P(150, 100), width=900, state="engaged")
    st.put("hardee", at=P(-2300, 350), move="attack")
    st.put("bragg", at=P(-1250, 450), move="attack")
    st.put("polk", at=P(-3500, 500), move="attack")
    st.put("powell", at=P(-1500, 1100), move="retreat")
    st.put("stuart", at=P(1250, -400), state="wavering", move="retreat")
    st.note(P(-1800, 560), "Crossroads held, then lost", "clash")

    # ---- 7 Johnston
    st.step("johnston", "Johnston is killed", "About 2:30 pm", """
        At the Sunken Road the Confederates attack across open ground against Union troops sheltered by hickory and oak
        trees, and Prentiss beats off three tries by Gibson's brigade. Farther east, Johnston rides ahead of Breckinridge's
        line, is hit in the leg, and bleeds to death from a torn artery about 100 yards south of the Bell farm at 2:30; his
        personal physician had been sent elsewhere. Beauregard takes formal command. On the far left Stuart's brigade is done
        by 2:30 and McArthur falls back north of the Peach Orchard. The Confederate drive there stalls, more from exhaustion
        and disorder than grief, and many men drink from what is later called Bloody Pond.""",
        entities=[ent("Albert Sidney Johnston", "Q361140", role="killed south of the Bell farm", show=False)])
    u("johnston", P(250, -250), 15, 10, 10)
    st.put("breckinridge", at=P(300, -300), width=1000, move="attack", state="engaged", facing=15)
    st.put("hurlbut", state="engaged")
    st.put("johnston", state="killed")
    st.put("mcarthur", at=P(650, 280), move="retreat", state="wavering")
    st.put("stuart", at=P(950, 450), width=450, move="retreat", state="wavering")
    st.put("chalmers-jackson", at=P(1050, -100), move="attack")
    st.hide("powell")
    st.note(P(-10, 160), "Bloody Pond", "label")
    st.note(P(250, -250), "Johnston dies, 2:30", "death")

    # ---- 8 Hornet's Nest
    st.step("hornets-nest", "The Hornet's Nest falls", "3:30 - 5:30 pm", """
        The Confederates assemble Ruggles's battery, more than fifty guns, around Duncan Field, the largest concentration of
        field artillery yet seen in North America, and by 4:30 all are firing. Hurlbut leaves the east side and McClernand
        falls back half a mile on the west. W.H.L. Wallace leads his division north and is mortally wounded at about 4:15,
        and over a thousand Union men are captured in Hell's Hollow. Around 5:30 Prentiss and roughly 2,200 men surrender,
        after the stand has bought Grant time for a last line.""")
    u("ruggles", P(-900, 130), 20, 700, 25, state="engaged", conjectural=True)
    st.fire("ruggles", P(-450, 350))
    st.put("w-wallace", at=P(-300, 1250), facing=205, move="retreat", state="wavering")
    st.put("prentiss", state="captured", by="confed", width=700)
    st.put("hurlbut", at=P(700, 1450), move="retreat", state="ready", width=700)
    st.put("mcclernand", at=P(-1100, 1450), move="retreat", state="ready")
    st.put("sherman", at=P(-1900, 1500), move="retreat", state="ready")
    st.put("hardee", at=P(-2100, 850), move="attack")
    st.put("bragg", at=P(-1000, 600), move="attack", width=1000)
    st.put("breckinridge", at=P(400, 400), move="attack")
    st.put("polk", at=P(-2900, 900), move="attack")
    st.hide("stuart")
    st.hide("mcarthur")
    st.hide("chalmers-jackson")
    st.hide("johnston")
    st.note(P(-100, 900), "Hell's Hollow", "capture", conjectural=True)

    # ---- 9 last line
    st.step("last-line", "Grant's last line", "5:30 - 6:30 pm", """
        With the Hornet's Nest gone, Grant's men hold a line from Pittsburg Landing to the Hamburg-Savannah Road and on to
        the north, stiffened by about 50 guns gathered by Colonel Webster and two gunboats. At the landing crowd 10,000 to
        15,000 stragglers and noncombatants. Nelson's leading troops arrive from about 5:00 and the 36th Indiana takes the
        east end of the line; the gunboat Lexington puts 32 rounds into the attackers in ten minutes. The last attack is
        beaten off and shortly after 6:00 Beauregard calls it off. Critics long said he threw away a victory; modern
        historians such as Cunningham and Daniel reply that his army was disorganized, exhausted and short of ammunition.""")
    u("gunboats", P(1450, 1900), 200, 120, 40, state="engaged", conjectural=True)
    u("nelson", P(800, 1850), 195, 350, 30, conjectural=True)
    st.put("sherman", at=P(-600, 2800), width=700, facing=260, move="retreat")
    st.put("mcclernand", at=P(-350, 2200), width=500, facing=250, move="retreat")
    st.put("w-wallace", at=P(-50, 1900), width=300, facing=195, state="ready")
    st.put("hurlbut", at=P(350, 1900), width=500, facing=195)
    st.put("bragg", at=P(-400, 1250), move="attack", state="engaged")
    st.put("breckinridge", at=P(500, 1300), move="attack", state="wavering")
    st.put("hardee", at=P(-1250, 1950), facing=70, move="advance", state="ready")
    st.put("polk", at=P(-2900, 1000), state="ready")
    st.put("ruggles", at=P(-850, 700))
    st.put("grant", at=P(200, 2050))
    st.note(P(1430, 2350), "Gunboats in the river", "event", conjectural=True)

    # ---- 10 night
    st.step("night", "Reinforcements in the rain", "Evening, 6 April", """
        At 7:15 pm Lew Wallace's fresh 5,800 arrive and form beside Sherman; Crittenden's division of Buell's army lands at
        the landing from 9:00, and in all Buell will bring nearly 18,000 men to the battle. Most Confederates fall back into
        the captured Union camps, and Beauregard spends the evening in Sherman's tent near the church. Rain begins at 10:00
        and becomes a storm at midnight, while gunboat shells fall all night. Told by telegram that Buell is in Alabama,
        Beauregard expects to finish Grant the next day; with the army exhausted, no plans or orders are made for it.""",
        entities=[ent("Don Carlos Buell", "Q724339", role="Union commander, Army of the Ohio", show=False),
                  ent("P. G. T. Beauregard", "Q313976", role="Confederate commander after Johnston")])
    u("lew-wallace", P(-800, 3650), 265, 900, 40, strength_n=5800, conjectural=True)
    u("crittenden", P(600, 2150), 195, 600, 40, conjectural=True)
    u("beauregard", P(-2100, 150), 15, 10, 10)
    st.put("hardee", at=P(-2100, 200), facing=15, state="ready", move="retreat")
    st.put("bragg", at=P(-1400, -100), state="ready", move="retreat")
    st.put("breckinridge", at=P(-300, 500), state="ready", move="retreat")
    st.put("polk", at=P(-3300, 200), state="ready", move="retreat")
    st.put("ruggles", at=P(-1200, 300))
    st.hide("prentiss")
    st.note(P(-2100, 300), "Beauregard in Sherman's tent", "label")

    # ---- 11 April 7 counterattack
    st.step("counter", "The Union counterattack", "7 April, morning", """
        Reinforced overnight, the Union attacks an army that had about 8,000 casualties the day before. Nelson opens Buell's
        attack at 5:00, and Crittenden and then McCook come up on his right. Lew Wallace drives Pond's exhausted brigade from
        Jones Field, Sherman and then McClernand and Hurlbut join him, and at 10:30 Grant's four divisions advance together;
        Cleburne's 800 men take heavy losses in a failed assault on them. Hazen's brigade suffers more than half
        of Nelson's losses at the Davis Wheat Field, and Hardee, slightly wounded, counterattacks. After three hours the fight
        near Sara Bell Field stalls and Nelson falls back to Wicker Field, but by noon Buell's men hold the Hornet's Nest.""")
    u("mccook", P(-600, 650), 195, 350, 40, state="engaged", conjectural=True)
    st.put("nelson", at=P(150, 380), move="advance", state="engaged", facing=195)
    st.put("crittenden", at=P(-250, 550), move="advance", state="engaged", facing=195, width=400)
    st.put("lew-wallace", at=P(-2450, 1250), facing=195, move="advance", via=(P(-1420, 1820),), state="engaged")
    st.put("sherman", at=P(-1750, 900), facing=195, move="advance", state="engaged", width=450)
    st.put("mcclernand", at=P(-1300, 900), facing=195, move="advance", state="engaged", width=400)
    st.put("hurlbut", at=P(-900, 850), facing=195, move="advance", state="engaged", width=350)
    st.put("w-wallace", at=P(-200, 1850), width=400, state="ready")
    st.put("hardee", at=P(150, -150), move="attack", state="engaged", facing=15, width=1100)
    st.put("bragg", at=P(-1800, 450), move="attack", state="engaged", facing=15)
    st.put("breckinridge", at=P(-1000, -50), state="engaged", facing=15, width=800)
    st.put("polk", at=P(-3000, 650), move="attack", state="engaged", facing=15)
    st.put("beauregard", at=P(-1500, 150))
    st.put("ruggles", at=P(-1500, -300))
    st.note(P(-570, -110), "Davis Wheat Field", "clash")

    # ---- 12 withdrawal
    st.step("withdrawal", "Beauregard withdraws", "7 April, afternoon", """
        Buell attacks again shortly after noon and Nelson and Crittenden reach the Hamburg-Purdy Road within two hours. From
        1:30 McCook swings west, so Bragg has Lew Wallace, Sherman and McClernand in front and McCook on his flank. Union
        troops cross the road at 2:30. Van Dorn's 20,000 men are still far away, so from about 1:00 Beauregard prepares to
        retreat, and Breckinridge forms a rear guard near the church. The last guns leave for Corinth around 3:30. Grant and
        Buell do not pursue, and that evening the rain turns to hail.""")
    st.put("nelson", at=P(300, -450), move="advance", state="ready")
    st.put("crittenden", at=P(-350, -420), move="advance", state="ready")
    st.put("mccook", at=P(-1350, 650), facing=265, move="advance", state="ready")
    st.put("lew-wallace", at=P(-2900, 650), move="advance", state="ready")
    st.put("sherman", at=P(-2250, 750), move="advance", state="ready", width=600)
    st.put("mcclernand", at=P(-1850, 350), move="advance", state="ready")
    st.put("hurlbut", at=P(-1050, 150), move="advance", state="ready")
    st.put("hardee", at=P(-1500, -700), facing=15, move="retreat", state="ready")
    st.put("bragg", at=P(-2300, -1300), move="retreat", state="ready")
    st.put("polk", at=P(-3000, -1500), move="retreat", state="ready")
    st.put("ruggles", at=P(-2700, -1800), move="retreat", state="ready")
    st.put("breckinridge", at=P(-2100, -50), facing=15, state="ready", move="retreat", width=900)
    st.put("beauregard", at=P(-2400, -900), move="retreat")
    st.note(P(-2150, 250), "Rear guard at Shiloh Church", "event")

    return st.doc(
        slug="battle-of-shiloh", kind="battle", entity={"name": "Battle of Shiloh", "wikidata": "Q943277"},
        title="Battle of Shiloh", date_label="6-7 April 1862", year=1862,
        intro="""In April 1862 General Albert Sidney Johnston's Army of Mississippi, which had 44,699 men present for duty at the
        battle, marched north from Corinth, Mississippi, to defeat Ulysses S. Grant's Army of the Tennessee at Pittsburg Landing before Don Carlos Buell's Army of the Ohio could join it.
        Grant's camps near Shiloh Church had no entrenchments and few pickets, and a dawn attack on 6 April drove his divisions back
        toward the river. Johnston was killed at about 2:30, and the stand of Prentiss and W.H.L. Wallace in the Hornet's Nest
        and a last line of artillery and gunboats at the landing kept Grant's army alive. That evening and night Lew Wallace's
        division marched in from Crump's Landing and Buell's troops were ferried across the river, and on 7 April the Union
        counterattacked and forced the Confederates back to Corinth.""",
        outcome="Union victory: the Confederates withdrew to Corinth, Johnston was dead, and the two sides together had nearly 24,000 casualties.",
        uncertainty="""Regiment-level positions are reconstructions from the narrative timings and the park's named fields; every
        block's exact centre and frontage is conjectural, as is the course of the roads drawn and the woods. Strengths are given
        only where sources state them. Some historians doubt that the Sunken Road was actually sunken, and counts of Confederate
        charges at the Hornet's Nest range from eight to fourteen. At least one historian thinks the effect of Ruggles's
        batteries has been exaggerated. The casualty totals may be understated: one historian puts the Union's nearer
        14,500, and one the Confederates' nearer 12,000.""",
        sources=[{"title": "Battle of Shiloh - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Shiloh", "kind": "web"}],
        sides=[
            {"id": "union", "name": "Union", "color": "#1d4ed8", "polity": {"name": "Union", "wikidata": "Q214102"},
             "commanders": [{"name": "Ulysses S. Grant", "wikidata": "Q34836", "role": "Army of the Tennessee"},
                            {"name": "Don Carlos Buell", "wikidata": "Q724339", "role": "Army of the Ohio"}],
             "strength": "66,812 (Army of the Tennessee 48,894)", "losses": "13,047 (1,754 killed)"},
            {"id": "confed", "name": "Confederate", "color": "#b91c1c", "polity": {"name": "Confederate States", "wikidata": "Q81931"},
             "commanders": [{"name": "Albert Sidney Johnston", "wikidata": "Q361140", "role": "killed 6 April"},
                            {"name": "P. G. T. Beauregard", "wikidata": "Q313976", "role": "took command"}],
             "strength": "44,699", "losses": "10,699 (1,728 killed)"},
        ],
        units=[
            {"id": "sherman", "side": "union", "kind": "infantry", "label": "Sherman's division"},
            {"id": "prentiss", "side": "union", "kind": "infantry", "label": "Prentiss's division", "strength": "7,545 at dawn"},
            {"id": "mcclernand", "side": "union", "kind": "infantry", "label": "McClernand's division"},
            {"id": "hurlbut", "side": "union", "kind": "infantry", "label": "Hurlbut's division"},
            {"id": "w-wallace", "side": "union", "kind": "infantry", "label": "W.H.L. Wallace's division"},
            {"id": "stuart", "side": "union", "kind": "infantry", "label": "Stuart's brigade"},
            {"id": "mcarthur", "side": "union", "kind": "infantry", "label": "McArthur's brigade"},
            {"id": "powell", "side": "union", "kind": "infantry", "label": "Powell's patrol"},
            {"id": "lew-wallace", "side": "union", "kind": "infantry", "label": "Lew Wallace's division", "strength": "5,800"},
            {"id": "nelson", "side": "union", "kind": "infantry", "label": "Nelson's division"},
            {"id": "crittenden", "side": "union", "kind": "infantry", "label": "Crittenden's division"},
            {"id": "mccook", "side": "union", "kind": "infantry", "label": "McCook's division"},
            {"id": "gunboats", "side": "union", "kind": "group", "label": "Two gunboats"},
            {"id": "grant", "side": "union", "kind": "commander", "label": "Grant"},
            {"id": "hardee", "side": "confed", "kind": "infantry", "label": "Hardee's corps"},
            {"id": "bragg", "side": "confed", "kind": "infantry", "label": "Bragg's corps"},
            {"id": "polk", "side": "confed", "kind": "infantry", "label": "Polk's corps"},
            {"id": "breckinridge", "side": "confed", "kind": "infantry", "label": "Breckinridge's reserve"},
            {"id": "hardcastle", "side": "confed", "kind": "light_infantry", "label": "Hardcastle's skirmishers", "strength": "280"},
            {"id": "chalmers-jackson", "side": "confed", "kind": "infantry", "label": "Chalmers and Jackson"},
            {"id": "ruggles", "side": "confed", "kind": "artillery", "label": "Ruggles's battery", "strength": "50+ guns"},
            {"id": "johnston", "side": "confed", "kind": "commander", "label": "Johnston"},
            {"id": "beauregard", "side": "confed", "kind": "commander", "label": "Beauregard"},
        ],
        terrain=[
            {"id": "owl-creek", "kind": "stream", "label": "Owl Creek", "line": OWL_CREEK},
            {"id": "lick-creek", "kind": "river", "label": "Lick Creek", "line": LICK_CREEK},
            {"id": "landing", "kind": "port", "label": "Pittsburg Landing", "at": LANDING},
            {"id": "church", "kind": "building", "label": "Shiloh Church", "at": CHURCH},
            {"id": "fraley", "kind": "field", "label": "Fraley Field", "area": ellipse(FRALEY, 280, 280)},
            {"id": "seay", "kind": "field", "label": "Seay Field", "area": ellipse(SEAY, 250, 200)},
            {"id": "duncan", "kind": "field", "label": "Duncan Field", "area": ellipse(DUNCAN, 350, 250)},
            {"id": "wicker", "kind": "field", "label": "Wicker Field", "area": ellipse(WICKER, 250, 180)},
            {"id": "peach", "kind": "field", "label": "Peach Orchard", "area": ellipse(ANCHOR, 200, 150)},
            {"id": "bloody-pond", "kind": "lake", "label": "Bloody Pond", "area": ellipse(BLOODY, 70, 60)},
            {"id": "water-oaks", "kind": "lake", "label": "Water Oaks Pond", "area": ellipse(WATER_OAKS, 100, 80)},
            {"id": "hamburg-purdy-road", "kind": "road", "label": "Hamburg-Purdy Road", "line": HAMBURG_PURDY_ROAD},
            {"id": "sunken-road", "kind": "road", "label": "Sunken Road", "line": [list(DUNCAN), list(SUNKEN), list(ANCHOR)],
             "conjectural": True},
            {"id": "corinth-road", "kind": "road", "label": "Pittsburg-Corinth Road",
             "line": [list(SEAY), list(CHURCH), [-88.3470, 35.1430], list(LANDING)], "conjectural": True},
            {"id": "hamburg-savannah-road", "kind": "road", "label": "Hamburg-Savannah Road", "line": HAMBURG_SAVANNAH_ROAD},
            {"id": "jones", "kind": "field", "label": "Jones Field", "area": ellipse(JONES, 250, 200)},
            {"id": "woods", "kind": "woods", "label": "Wooded ground", "area": ellipse((-88.3450, 35.1340), 1800, 900, 20),
             "conjectural": True},
            {"id": "camp-prentiss", "kind": "camp", "label": "Prentiss's camp", "area": ellipse((-88.3485, 35.1260), 450, 250),
             "conjectural": True},
            {"id": "camp-sherman", "kind": "camp", "label": "Sherman's camp", "area": ellipse((-88.3535, 35.1340), 450, 250),
             "conjectural": True},
        ],
    )
