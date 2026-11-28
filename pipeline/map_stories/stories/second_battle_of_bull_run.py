"""Second Battle of Bull Run, 28-30 August 1862 - map story builder.

Anchors: Henry House Hill (Wikidata Q1606863, -77.52267, 38.81482) is the frame origin; Brawner Farm, Groveton, Chinn Ridge and Sudley
Springs come from `places` (OSM points, coarse). Bull Run is the OSM river line. The Warrenton Turnpike is pinned at three OSM points
(Groveton Road junction, Stone House, Stone Bridge) and kept conjectural; the unfinished railroad, Stony Ridge and Dogan Ridge are not in
the data and are drawn conjecturally from the Wikipedia account.
Orientation: 28 Aug the Federal column marched EAST on the turnpike under Jackson's guns north of it. 29 Aug Jackson held the unfinished
railroad north of the pike, facing east and south-east; Sigel attacked from the east. 30 Aug Longstreet's wing stood south of the pike
facing EAST toward Chinn Ridge and Henry House Hill; Porter attacked Jackson's right from the east along the north side of the pike.
Sources: Wikipedia, Second Battle of Bull Run (sections on Brawner's Farm, Stony Ridge, Longstreet's counterattack).
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, deploy_line, local_frame

ANCHOR = (-77.52267, 38.81482)
P = local_frame(ANCHOR)

BULL_RUN = [[-77.50861, 38.84092], [-77.51237, 38.8304], [-77.50352, 38.82518], [-77.50514, 38.81624], [-77.48928, 38.8089],
            [-77.49376, 38.79762]]
PIKE = [P(-5000, -600), P(-3645, -450), P(-2278, -229), P(-294, 442), P(1644, 1060)]  # Groveton Rd junction, Stone House, Stone Bridge (OSM)
RAILROAD = [P(-4000, 250), P(-3000, 800), P(-2000, 1500), P(-1500, 2200)]
STONY = [P(-4100, 450), P(-3200, 1050), P(-2300, 1750), P(-1800, 2400)]
DOGAN = [P(-1100, 900), P(-600, 1000), P(-100, 1100)]


def build() -> dict:
    st = Story()

    # ---- 28 Aug: Brawner's Farm
    st.step("column", "King's column on the turnpike", "28 Aug, late afternoon", """
        Pope's army is converging on Centreville, where Pope supposes Jackson to be. Rufus King's division, with the brigades of Hatch, Gibbon,
        Doubleday and Patrick, marches east along the Warrenton Turnpike past Brawner's farm, its commander laid low by an epileptic
        attack. Jackson's wing, concealed in the woods north of the road, has been waiting for Longstreet, and Jackson now fears Pope may
        be slipping behind Bull Run to join McClellan. He decides to strike and tells his officers to bring out their men.""")
    st.put("u-iron", at=P(-3000, -450), facing=90, width=40, depth=700, shape="column")
    st.put("c-lawton", at=P(-3500, 250), facing=180, width=500, depth=40, conjectural=True)
    st.put("c-stonewall", at=P(-3350, 50), facing=150, width=250, depth=25, conjectural=True)

    st.step("guns", "Shells fall on Gibbon's brigade", "28 Aug, about 6:30 p.m.", """
        Confederate artillery opens on the column, and Gibbon, a former gunner, answers with Battery B, 4th US Artillery. The exchange
        stops King's march. Hatch has already passed and Patrick, at the rear, takes cover, so Gibbon and Doubleday are left to respond.
        Gibbon, believing from Pope's reports that Jackson is at Centreville, takes the guns for Stuart's horse artillery and sends the 2nd Wisconsin, 430 men, up the
        hill through the woods to seize them quietly.""")
    st.fire("c-lawton", P(-3000, -450), "shellfire")
    st.put("u-2wis", at=P(-3200, -350), facing=0, width=200, depth=20, state="ready")
    st.put("u-iron", at=P(-2900, -450), width=500, depth=30, shape="block", facing=0, state="ready")

    st.step("brawner", "A stand-up fight at close range", "28 Aug, 6:30 to 9 p.m.", """
        The 2nd Wisconsin climbs onto Brawner's plateau and meets 800 men of the Stonewall Brigade, who volley its flank from about 150
        yards. Neither side gives way. Jackson feeds in Lawton's and Trimble's brigades and Gibbon answers with the 19th Indiana, the 7th
        and 6th Wisconsin; Doubleday sends the 56th Pennsylvania and 76th New York. The lines stand within about 80 yards, trading mass
        volleys for over two hours. Late on, Pelham's guns fire at under 100 yards.""")
    st.put("u-2wis", at=P(-3350, -170), move="advance", state="engaged")
    st.put("u-iron", at=P(-3050, -230), facing=345, width=550, move="advance", state="engaged")
    st.put("c-stonewall", at=P(-3350, -20), facing=200, width=250, state="engaged", move="advance")
    st.put("c-lawton", at=P(-3650, 20), facing=170, width=500, state="engaged", move="advance")
    st.note(P(-3330, -90), "2nd Wisconsin loses 276 of 430", "clash")
    st.note(P(-3645, -192), "Brawner Farm", "label")

    st.step("night", "Stalemate and a Federal withdrawal", "28 Aug, about 9 p.m.", """
        The fight ends around nine with Gibbon's men backing slowly to the edge of the woods, still firing, and Doubleday's regiments
        returning to the turnpike in order. It is a bloody draw: more than 1,150 Union and 1,250 Confederate casualties. The 2nd
        Wisconsin lost 276 of 430 and the Stonewall Brigade 340 of 800. Jackson has made his presence known and pinned Pope's attention,
        which is what he wanted before Longstreet's arrival.""")
    st.put("u-2wis", at=P(-3050, -400), facing=0, move="retreat", state="wavering")
    st.put("u-iron", at=P(-2700, -470), facing=0, move="retreat", state="wavering")
    st.put("c-stonewall", at=P(-3350, 20), state="ready", facing=170)
    st.put("c-lawton", state="ready")

    # ---- 29 Aug: Jackson on the railroad
    st.step("railroad", "Jackson's line on the unfinished railroad", "29 Aug, morning", """
        Jackson draws up about 20,000 men along a 3,000-yard front on the abandoned railroad grade south of Stony Ridge. A.P. Hill holds
        the left toward Sudley Church in two lines, two brigades of Ewell's division under Lawton the centre, and Starke's depleted division the right,
        with the fresh brigades of Early and Forno beside it. Woods keep artillery out of most of the line. Pope, meanwhile, has lost
        track of his columns and expects to crush a trapped enemy.""", camera=None)
    st.hide("u-2wis")
    st.hide("u-iron")
    # each wing on its stretch of the (bent) railroad grade, left = north-east end
    for left, right, uid in ((P(-1500, 2200), P(-2000, 1500), "c-hill"), (P(-2000, 1500), P(-2450, 1185), "c-lawton"),
                             (P(-2450, 1185), P(-3800, 360), "c-starke")):
        st.place(deploy_line(left, right, [(uid, 1)], depth=40), state="ready", conjectural=True, move="march")
    st.put("c-stonewall", state="hidden")

    st.step("sigel", "Sigel's piecemeal assaults", "29 Aug, from about 7 a.m.", """
        With only Sigel's corps in position, Pope's grand plan becomes a frontal attack. Schurz's two brigades come up the Sudley Road
        and fight Gregg and Thomas in the woods; Milroy's 82nd Ohio slips through an undefended ravine in the embankment known as the
        Dump but is driven back, and the brigade loses 300 men in twenty minutes. Schenck and Reynolds exchange fire and skirmish with Early. A second push around 10 a.m. is also
        broken. Jackson's men take the blows and counterattack, then fall back to the grade.""")
    st.put("u-schurz", at=P(-800, 1750), facing=315, width=700, depth=40, shape="block")
    st.put("u-milroy", at=P(-1650, 900), facing=300, width=350, depth=30)
    st.put("u-schenck", at=P(-2200, 100), facing=285, width=600, depth=40)
    st.put("u-dogan", at=P(-700, 700), facing=270, width=250, depth=20, conjectural=True)
    st.put("u-schurz", at=P(-1500, 1950), move="attack", state="engaged")
    st.put("c-hill", state="engaged")
    st.put("u-milroy", at=P(-2350, 1100), move="attack", state="engaged")
    st.put("c-lawton", state="engaged")
    st.put("u-schenck", at=P(-2700, 50), move="advance", state="ready")
    st.note(P(-2380, 1230), "The Dump", "label", conjectural=True)

    st.step("longstreet-up", "Longstreet's wing comes up", "29 Aug, midday and afternoon", """
        Longstreet's 25,000 men left Thoroughfare Gap at 6 a.m., and Stuart guided the first arrivals into positions Jackson had chosen.
        They extend the Confederate line south of the turnpike, facing east. Reynolds runs into them, but Pope dismisses the report as
        mistaken identity and stays convinced that Jackson is trapped. Federal assaults on the railroad continue without a lasting breakthrough. As night falls Hood's division pulls back from
        an exposed position on Chinn Ridge, which Pope reads as a sign of retreat.""", camera=None)
    st.put("c-longstreet", at=P(-3000, -1500), facing=90, width=2400, depth=60, shape="block", conjectural=True, frame=True)
    st.put("u-schurz", state="wavering", at=P(-1100, 1600), move="retreat")
    st.put("u-milroy", state="wavering", at=P(-1800, 800), move="retreat")
    st.put("u-schenck", state="ready")
    st.put("c-hill", state="ready")
    st.put("c-lawton", state="ready")

    # ---- 30 Aug: Porter's attack
    st.step("pope-orders", "Pope orders a pursuit of a retreating enemy", "30 Aug, morning to noon", """
        Anderson's division reaches the field at 3 a.m. and falls back at dawn when it realises it is too close, which Pope reads as a
        retreat. At an 8 a.m. council of war his subordinates urge caution, and Reynolds and Porter report strong Confederates south of
        the turnpike, but a personal reconnaissance by Heintzelman and McDowell fails to find Jackson's line. Shortly after noon Pope orders Porter, backed by Hatch and Reynolds, west
        along the turnpike while Ricketts, Kearny and Hooker go against the Confederate left. Lee waits and posts 18 guns under Stephen Lee.""")
    st.hide("u-schurz")  # Sigel's corps is held in reserve to the rear on the 30th
    st.hide("u-milroy")
    st.hide("u-schenck")
    st.put("c-slee", at=P(-3400, -100), facing=90, width=300, depth=30, conjectural=True)
    st.put("u-reynolds", at=P(-868, -300), facing=270, width=500, depth=35, conjectural=True)
    st.put("u-butterfield", at=P(-2150, 850), facing=290, width=600, depth=40, conjectural=True)
    st.put("u-hatch", at=P(-2000, 1100), facing=290, width=500, depth=40, conjectural=True)
    st.put("u-dogan", at=P(-700, 800), facing=270, width=250, depth=20)
    st.put("c-longstreet", state="ready")

    st.step("porter-attack", "Porter and Hatch storm the railroad", "30 Aug, afternoon", """
        After about two hours of preparation, Butterfield's division must cross 600 yards of Dogan's pasture, the last 150 uphill, while
        Hatch's four brigades make a difficult right wheel under fire from Stephen Lee's batteries. Hatch is knocked from his horse by a
        shell, yet his men break the line and rout the 48th Virginia. The Stonewall Brigade restores it, and Jackson's men, short of
        cartridges, throw rocks at the 24th New York. Longstreet's guns tear up the reinforcements and the attack falls back in confusion.""")
    st.put("u-butterfield", at=P(-2650, 980), move="attack", state="engaged")
    st.put("u-hatch", at=P(-2250, 1180), move="attack", state="engaged")
    st.put("c-starke", state="engaged")
    st.put("c-lawton", state="engaged")
    st.put("c-slee", state="engaged")
    st.note(P(-2750, 1060), "Rocks thrown at the 24th New York", "clash", conjectural=True)

    st.step("reynolds-leaves", "The Federal left is stripped", "30 Aug, afternoon", """
        Porter's attack falls back. Some of Starke's men pursue but are beaten back by Union reserves on the Groveton-Sudley road, and
        Jackson's command is too depleted to counterattack.
        McDowell, worried for Porter, orders Reynolds's division off Chinn Ridge to the north. Only about 2,200 Union troops are left south
        of the turnpike, Warren's two regiments near Groveton and McLean's brigade on Chinn Ridge, facing ten times their number.
        Lee and Longstreet agree the moment has come for the great assault toward Henry House Hill.""")
    st.put("u-butterfield", at=P(-2150, 800), move="retreat", state="wavering")
    st.put("u-hatch", at=P(-1850, 1050), move="retreat", state="wavering")
    st.put("u-reynolds", at=P(-400, 600), move="march", state="ready")
    st.put("u-warren", at=P(-1750, -300), facing=270, width=220, depth=25, conjectural=True)
    st.put("u-mclean", at=P(-868, -595), facing=270, width=400, depth=30)
    st.put("c-longstreet", state="hidden")
    st.put("c-hood", at=P(-2900, -600), facing=90, width=800, depth=50, conjectural=True)
    st.put("c-jones-kemper", at=P(-2900, -1700), facing=90, width=1200, depth=50, conjectural=True)
    st.put("c-anderson", at=P(-3500, -1300), facing=90, width=700, depth=40, conjectural=True)

    # ---- 30 Aug: Longstreet's counterattack
    st.step("hood", "Hood's Texans crush Warren", "30 Aug, from 4 p.m.", """
        Hood's division, with Evans's South Carolinians in support, advances at four o'clock and overwhelms Warren's regiments. The 5th New
        York, Duryee's Zouaves in bright uniforms, suffers almost 300 casualties among 500 men in ten minutes, 120 of them mortally
        wounded: the largest loss of life of any infantry regiment in a single battle of the war. Pope, behind Dogan Ridge, is absorbed in Halleck's message that more corps are on their way
        and learns of the collapse only late.""")
    st.put("c-hood", at=P(-2000, -450), move="attack", state="engaged")
    st.put("u-warren", state="engaged")
    st.put("c-jones-kemper", at=P(-2300, -1400), move="advance", state="ready")
    st.note(P(-1850, -330), "5th New York: ~300 of 500 down in 10 min", "death")

    st.step("chinn", "The fight for Chinn Ridge", "30 Aug, late afternoon", """
        Colonel Hardin's brigade of Reynolds's division stuns two Texas regiments, but Evans gets into its rear and Hardin falls wounded.
        McLean's Ohioans are then struck from three sides by Law, Wilcox and Evans. Ricketts's brigades under Tower and Webster arrive
        piecemeal and meet Jones's fresh division; Webster is killed and Tower carried off. Schenck sends in Koltes, who is killed, and
        fresh brigades under Armistead, Corse and Hunton roll the Federals back. Meanwhile McDowell builds a new line on Henry House Hill.""")
    st.put("u-ricketts", at=P(-500, 300), facing=250, width=600, depth=40, conjectural=True)
    st.put("u-ricketts", at=P(-700, -1050), facing=230, width=400, move="attack", state="engaged")
    st.put("u-mclean", state="engaged")
    st.put("c-hood", at=P(-1100, -350), move="attack", state="engaged")
    st.put("c-jones-kemper", at=P(-950, -1050), facing=45, width=600, move="attack", state="engaged")
    st.put("u-warren", at=P(-200, 300), move="retreat", state="routed")
    st.put("u-reynolds", at=P(120, -700), facing=250, width=400, move="march", state="ready")

    st.step("henry", "Henry House Hill holds the army together", "30 Aug, about 6 to 7 p.m.", """
        McDowell's line of Sykes's regulars, Meade's and Seymour's brigades of Reynolds's division and Piatt's brigade forms on Henry House
        Hill, the key ground of First Bull Run, and holds off Anderson's fresh division long enough for the army to retreat. At 6 p.m.
        Jackson, under vague orders, attacks north of the turnpike and overruns some units; the historian John Hennessy calls his delay
        one of the battle's great puzzles. By 7 p.m. Pope has a strong
        line linked to the hill, but the Confederates are weary and short of ammunition.""")
    st.put("u-sykes", at=P(-100, -100), facing=250, width=700, depth=40, conjectural=True)
    st.put("u-ricketts", at=P(300, -200), move="retreat", state="routed")
    st.put("u-mclean", at=P(250, 150), move="retreat", state="wavering")
    st.put("c-anderson", at=P(-350, -250), move="attack", state="engaged")
    st.put("c-hood", at=P(-800, -150), move="advance", state="ready")
    st.hide("u-warren")
    st.put("u-hatch", at=P(-1100, 900), move="retreat", state="wavering")
    st.put("u-butterfield", at=P(-1600, 650), move="retreat", state="wavering")
    st.put("c-starke", at=P(-1900, 700), facing=80, width=700, move="attack", state="engaged")
    st.put("u-sykes", state="engaged")

    st.step("retreat", "The quiet retreat to Centreville", "30 Aug, 7 to 8 p.m.", """
        Stuart's cavalry under Robertson, with Rosser's 5th Virginia, tries to get behind the Federals at Lewis Ford but is blocked by
        Buford's horsemen in a ten-minute fight in which Munford and Buford are wounded and Colonel Brodhead is killed. At 8 p.m. Pope orders
        a withdrawal on the turnpike. Unlike the rout of First Bull Run it is orderly, and the Confederates, exhausted and low on
        ammunition, do not pursue in the dark. Lee has a great victory but has not destroyed Pope's army.""")
    st.put("c-stuart", at=P(300, -900), facing=60, width=300, depth=20, conjectural=True)
    st.put("u-buford", at=P(1450, 100), facing=250, width=250, depth=20, conjectural=True)
    st.put("c-stuart", at=P(1200, -100), move="charge", state="engaged")
    st.put("u-buford", state="engaged")
    st.put("u-sykes", at=P(700, 760), facing=70, move="retreat", state="ready")
    st.put("u-reynolds", at=P(350, 640), facing=70, move="retreat", state="ready")
    st.put("c-hood", state="ready")
    st.put("c-anderson", state="ready")

    return st.doc(
        slug="second-battle-of-bull-run", kind="battle",
        entity={"name": "Second Battle of Bull Run", "wikidata": "Q233343"},
        title="Second Battle of Bull Run", date_label="28-30 August 1862", year=1862,
        intro="""In late August 1862 Robert E. Lee sent Stonewall Jackson on a wide march around John Pope's flank. Jackson captured and
        destroyed the Federal supply depot at Manassas Junction, then took a concealed position behind an unfinished railroad grade on the
        old Bull Run ground in northern Virginia to wait for Longstreet's wing. On 28 August Jackson attacked a Union column at Brawner's
        farm. On the 29th Pope's Army of Virginia assaulted the railroad line again and again, and on the 30th he sent Porter's corps
        against it. While Pope believed the Confederates were retreating, Longstreet struck south of the turnpike with five divisions and
        drove the Union left off Chinn Ridge; a line on Henry House Hill held long enough for an orderly retreat.""",
        outcome="Confederate victory: Pope's army withdrew to Centreville after heavy losses, and Pope was relieved of command on 12 September.",
        uncertainty="""Positions come from the road, farm and ridge names in the accounts, and the OSM points used for Brawner Farm, Groveton
        and Chinn Ridge are coarse. The turnpike is pinned at three OSM points (the Groveton Road junction, the Stone House and the Stone
        Bridge) and conjectural between them; the unfinished railroad, Stony Ridge, Dogan Ridge, Lewis Ford and every unit's exact frontage are reconstructed and marked conjectural.
        Unit sizes follow the sources only where a count is given (the 2nd Wisconsin, Stonewall Brigade, Longstreet's wing and the two
        massed batteries); the rest are scaled loosely. Timings are approximate. Totals differ within the source: Union strength engaged is put
        at 62,000 to 70,000, Confederate at 50,000 to 55,000, and Confederate losses at 7,298 or 7,387.""",
        sources=[{"title": "Second Battle of Bull Run - Wikipedia", "url": "https://en.wikipedia.org/wiki/Second_Battle_of_Bull_Run",
                  "kind": "web"}],
        sides=[
            {"id": "u", "name": "Union", "color": "#1d4ed8", "polity": {"name": "United States", "wikidata": "Q30"},
             "commanders": [{"name": "John Pope", "wikidata": "Q465291", "role": "Army of Virginia"},
                            {"name": "Franz Sigel", "wikidata": "Q63190", "role": "I Corps"}],
             "strength": "c. 62,000 engaged (est.)", "losses": "14,462 (1,747 killed; 8,452 wounded; 4,263 captured or missing)"},
            {"id": "c", "name": "Confederacy", "color": "#6b7280", "polity": {"name": "Confederate States", "wikidata": "Q81931"},
             "commanders": [{"name": "Robert E. Lee", "wikidata": "Q165557", "role": "Army of Northern Virginia"}],
             "strength": "c. 50,000", "losses": "7,298 (1,096 killed; 6,202 wounded)"}],
        units=[
            {"id": "u-iron", "side": "u", "kind": "infantry", "label": "King's div: Gibbon, Doubleday"},
            {"id": "u-2wis", "side": "u", "kind": "infantry", "label": "2nd Wisconsin", "strength": "430", "strength_n": 430},
            {"id": "u-schurz", "side": "u", "kind": "infantry", "label": "Schurz's division"},
            {"id": "u-milroy", "side": "u", "kind": "infantry", "label": "Milroy's brigade"},
            {"id": "u-schenck", "side": "u", "kind": "infantry", "label": "Schenck, Reynolds (left)"},
            {"id": "u-dogan", "side": "u", "kind": "artillery", "label": "Dogan Ridge guns", "strength": "28 pieces"},
            {"id": "u-butterfield", "side": "u", "kind": "infantry", "label": "Butterfield's division"},
            {"id": "u-hatch", "side": "u", "kind": "infantry", "label": "Hatch's division"},
            {"id": "u-reynolds", "side": "u", "kind": "infantry", "label": "Reynolds's division"},
            {"id": "u-warren", "side": "u", "kind": "infantry", "label": "Warren's brigade"},
            {"id": "u-mclean", "side": "u", "kind": "infantry", "label": "McLean's brigade"},
            {"id": "u-ricketts", "side": "u", "kind": "infantry", "label": "Ricketts, Schenck reinforce"},
            {"id": "u-sykes", "side": "u", "kind": "infantry", "label": "Sykes, Meade, Piatt"},
            {"id": "u-buford", "side": "u", "kind": "cavalry", "label": "Buford's cavalry"},
            {"id": "c-stonewall", "side": "c", "kind": "infantry", "label": "Stonewall Brigade", "strength": "800", "strength_n": 800},
            {"id": "c-lawton", "side": "c", "kind": "infantry", "label": "Lawton, Trimble (centre)"},
            {"id": "c-hill", "side": "c", "kind": "infantry", "label": "A.P. Hill (left)"},
            {"id": "c-starke", "side": "c", "kind": "infantry", "label": "Starke, Early, Forno (right)"},
            {"id": "c-longstreet", "side": "c", "kind": "infantry", "label": "Longstreet's wing", "strength": "c. 25,000"},
            {"id": "c-slee", "side": "c", "kind": "artillery", "label": "S.D. Lee's guns", "strength": "18 pieces"},
            {"id": "c-hood", "side": "c", "kind": "infantry", "label": "Hood and Evans"},
            {"id": "c-jones-kemper", "side": "c", "kind": "infantry", "label": "Jones and Kemper"},
            {"id": "c-anderson", "side": "c", "kind": "infantry", "label": "Anderson's division"},
            {"id": "c-stuart", "side": "c", "kind": "cavalry", "label": "Robertson, Rosser"},
        ],
        terrain=[
            {"id": "bull-run", "kind": "river", "label": "Bull Run", "line": BULL_RUN},
            {"id": "pike", "kind": "road", "label": "Warrenton Turnpike", "line": PIKE, "conjectural": True},
            {"id": "railroad", "kind": "road", "label": "Unfinished railroad", "line": RAILROAD, "conjectural": True},
            {"id": "stony", "kind": "ridge", "label": "Stony Ridge", "line": STONY, "conjectural": True},
            {"id": "dogan", "kind": "ridge", "label": "Dogan Ridge", "line": DOGAN, "conjectural": True},
            {"id": "chinn", "kind": "hill", "label": "Chinn Ridge", "area": ellipse(P(-868, -595), 350, 250)},
            {"id": "henry", "kind": "hill", "label": "Henry House Hill", "area": ellipse(P(0, 0), 300, 250)},
            {"id": "brawner", "kind": "farm", "label": "Brawner Farm", "at": P(-3645, -192)},
            {"id": "groveton", "kind": "village", "label": "Groveton", "at": P(-2225, -245)},
            {"id": "sudley", "kind": "village", "label": "Sudley Springs", "at": P(-1310, 2930)},
        ],
    )
