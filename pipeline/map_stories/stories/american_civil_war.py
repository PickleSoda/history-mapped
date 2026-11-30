"""The American Civil War, 1861-1865 - map story builder (schema 3, war).

Whole-war scale: the Union and the Confederacy are linked as step entities
(show=True) so the player outlines them from OpenHistoricalMap at each step's
date; the hand-made regions show only what changed inside them (the growing
Union-held ground, Sherman's swaths, the siege lines). Facts from the Wikipedia
articles "American Civil War", "Union blockade", "Siege of Vicksburg",
"Chattanooga campaign", "Battle of Chickamauga", "Gettysburg campaign",
"Atlanta campaign", "Siege of Petersburg", "Peninsula campaign", "Capture of New
Orleans" and "Battle of Antietam", read through `research`. Battle sites are the
battles' own Wikidata P625; towns are their own P625. Gettysburg and Antietam
use the points of their own battle stories. Every army route, every sea passage,
the blockade cordon and every shaded region are reconstructions (`conjectural`);
the waypoints between named places are schematic.
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
SUMTER = (-79.87496, 32.75241)         # Battle of Fort Sumter P625
CHARLESTON = (-79.93194, 32.78333)
MONTGOMERY = (-86.3, 32.3675)
RICHMOND = (-77.43667, 37.54083)
WASHINGTON = (-77.03667, 38.895)
BULL_RUN = (-77.5225, 38.815)          # First Battle of Bull Run P625
MANASSAS = (-77.4764, 38.75142)
BULL_RUN_2 = (-77.52131, 38.81246)     # Second Battle of Bull Run P625
WINCHESTER = (-78.1667, 39.1783)
WILSONS_CREEK = (-93.4075, 37.1)
CAIRO = (-89.18028, 37.01306)
COLUMBUS_KY = (-89.1028, 36.7603)
FORT_HENRY = (-88.0391, 36.5186)
FORT_DONELSON = (-87.85611, 36.49306)
NASHVILLE = (-86.77444, 36.16222)
SHILOH = (-88.32183, 35.15068)
CORINTH = (-88.51528, 34.93722)
MEMPHIS = (-90.05194, 35.14611)
NEW_ORLEANS = (-90.06306, 29.9575)     # Capture of New Orleans P625
BATON_ROUGE = (-91.17861, 30.4475)
FORT_MONROE = (-76.3075, 37.00361)
YORKTOWN = (-76.5097, 37.2344)
ANTIETAM = (-77.74472, 39.47333)       # battle-of-antietam story / P625
HARPERS_FERRY = (-77.7436, 39.3254)
FREDERICKSBURG = (-77.47, 38.295)      # Battle of Fredericksburg P625
CHANCELLORSVILLE = (-77.6484, 38.3105)
VICKSBURG = (-90.85111, 32.34361)      # Siege of Vicksburg P625
GETTYSBURG = (-77.22583, 39.81139)     # battle-of-gettysburg story / P625
PERRYVILLE = (-84.9711, 37.6752)
FRANKFORT = (-84.863, 38.197)
STONES_RIVER = (-86.43056, 35.86847)
TULLAHOMA = (-86.20943, 35.36202)
CHICKAMAUGA = (-85.26056, 34.91778)
CHATTANOOGA = (-85.26722, 35.04556)
SPOTSYLVANIA = (-77.59806, 38.22417)
COLD_HARBOR = (-77.285, 37.59)
PETERSBURG = (-77.40042, 37.21295)
APPOMATTOX = (-78.79611, 37.3775)      # Battle of Appomattox Court House P625
ATLANTA = (-84.38972, 33.75444)
SAVANNAH = (-81.10389, 32.05083)
COLUMBIA = (-81.04417, 34.00056)
RALEIGH = (-78.64, 35.78)
DURHAM = (-78.89861, 35.99417)         # Bennett Place lies near Durham
FRANKLIN = (-86.8575, 35.92917)
NASHVILLE_BATTLE = (-86.8098, 36.0881)
OPEQUON = (-78.1325, 39.1956)
LOUISVILLE = (-85.75139, 38.25611)

# ── routes: waypoints in marching order (schematic between the named places) ─
BLOCK_ATL = [(-75.9, 36.85), (-75.3, 36.1), (-75.2, 35.2), (-76.3, 34.4), (-77.6, 33.5), (-79.4, 32.5), (-80.5, 31.8),
             (-80.9, 30.4), (-80.1, 28.4), (-79.8, 26.7), (-79.9, 25.3), (-80.4, 24.5), (-81.8, 24.3)]
BLOCK_GULF = [(-82.9, 24.4), (-83.3, 26.5), (-83.4, 28.0), (-83.7, 29.2), (-85.5, 29.3), (-87.2, 30.0), (-88.1, 30.0),
              (-89.2, 28.6), (-91.0, 28.7), (-94.5, 29.0)]
FARRAGUT = [(-89.1, 28.6), (-89.42, 28.93), (-89.32, 29.04), (-89.25, 29.15), (-89.36, 29.28), (-89.455, 29.357), (-89.76, 29.535),
            (-89.85, 29.61), (-89.94, 29.646), (-89.98, 29.69), (-90.025, 29.748), (-90.0, 29.807), (-89.964, 29.878), (-89.97, 29.935),
            NEW_ORLEANS]   # up the river past Forts Jackson and St Philip
GRANT_1862 = [CAIRO, FORT_HENRY, FORT_DONELSON, (-88.1, 36.0), SHILOH]
POTOMAC_SAIL = [(-77.04, 38.8), (-77.09, 38.7), (-77.28, 38.5), (-76.98, 38.25), (-76.5, 38.0), (-76.2, 37.6), (-76.25, 37.2), FORT_MONROE]
PENINSULA = [FORT_MONROE, YORKTOWN, (-77.0, 37.45), (-77.25, 37.52)]
LEE_1862 = [BULL_RUN_2, (-77.55, 39.1), (-77.41, 39.41), (-77.62, 39.45), ANTIETAM]
LEE_1863 = [FREDERICKSBURG, (-77.99, 38.47), (-78.19, 38.92), WINCHESTER, (-77.82, 39.6), (-77.66, 39.94), GETTYSBURG]
MEADE_1863 = [(-77.41, 39.41), (-77.2, 39.6), GETTYSBURG]
GRANT_VICKSBURG = [MEMPHIS, (-90.59, 34.53), (-91.06, 33.41), (-91.12, 32.45), (-91.2, 32.05), (-91.157, 31.942), (-90.984, 31.961),
                   (-90.423, 32.259), (-90.183, 32.3), (-90.56, 32.32), (-90.71, 32.35), VICKSBURG]  # Bruinsburg, Port Gibson, Raymond, Jackson
SHERMAN_ATLANTA = [CHATTANOOGA, (-84.97, 34.77), (-84.95, 34.57), (-84.8, 34.17), (-84.55, 33.95), ATLANTA]
HOOD_TN = [ATLANTA, (-85.3, 34.3), (-86.5, 34.6), (-87.68, 34.8), (-87.4, 35.5), FRANKLIN, NASHVILLE_BATTLE]
MARCH_SEA = [ATLANTA, (-83.23, 33.08), (-81.95, 32.8), SAVANNAH]
CAROLINAS = [SAVANNAH, (-81.2, 33.1), COLUMBIA, (-79.9, 34.7), (-78.88, 35.05), RALEIGH, DURHAM]
OVERLAND = [(-77.99, 38.47), (-77.75, 38.33), SPOTSYLVANIA, (-77.5, 37.95), COLD_HARBOR, (-77.3, 37.3), PETERSBURG]
LEE_RETREAT = [PETERSBURG, (-77.98, 37.34), (-78.39, 37.3), APPOMATTOX]


CHRONICLE = "us-civil-war-and-reconstruction-c-1860-1890-ce"
CHRONICLE_ENTRIES = {
    "sumter": 3, "blockade": 4, "tennessee": 11, "peninsula": 20, "new-orleans": 15,
    "antietam": 24, "emancipation": 25, "chancellorsville": 31, "vicksburg": 33,
    "gettysburg": 35, "chattanooga": 39, "overland": 45, "atlanta": 53, "petersburg": 48,
    "march-to-sea": 57, "appomattox": 65,
}


def _line(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts)


def _sea(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts, sea=True)


def _hull(*pts, km: float = 30) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── regions: Union-held ground, growing (schematic hulls around named places) ─
U_1862 = _hull(COLUMBUS_KY, FORT_HENRY, FORT_DONELSON, NASHVILLE, km=30)
U_RIVER_62 = merge_rings(U_1862, _hull(COLUMBUS_KY, MEMPHIS, km=30), _hull(NEW_ORLEANS, BATON_ROUGE, km=28))
U_RIVER_63 = merge_rings(
    U_RIVER_62,
    _hull(MEMPHIS, (-90.59, 34.53), (-91.06, 33.41), VICKSBURG, km=25),
    _hull(VICKSBURG, (-91.4, 31.56), (-91.28, 30.66), BATON_ROUGE, km=25),
)
U_TENN_63 = merge_rings(U_RIVER_63, _hull(NASHVILLE, TULLAHOMA, CHATTANOOGA, km=30))
U_GEORGIA_64 = merge_rings(U_TENN_63, _hull(CHATTANOOGA, (-84.97, 34.77), (-84.55, 33.95), ATLANTA, km=35))
U_SAVANNAH_64 = merge_rings(U_GEORGIA_64, _hull(SAVANNAH, (-81.0, 32.4), km=22))
U_CAROLINAS_65 = merge_rings(U_SAVANNAH_64, _hull(SAVANNAH, COLUMBIA, (-79.9, 34.7), (-78.88, 35.05), RALEIGH, km=35))
PENINSULA_FRONT = _hull(FORT_MONROE, YORKTOWN, (-77.25, 37.52), km=12)
PETERSBURG_LINES = _hull(PETERSBURG, (-77.15, 37.25), (-77.3, 37.5), km=7)
SWATH_GEORGIA = _hull(ATLANTA, (-83.23, 33.08), (-81.95, 32.8), SAVANNAH, km=30)
SWATH_CAROLINAS = _hull(SAVANNAH, (-81.2, 33.1), COLUMBIA, (-79.9, 34.7), (-78.88, 35.05), RALEIGH, km=30)
VALLEY = _hull(WINCHESTER, (-78.5, 38.6), (-78.9, 38.2), km=20)

UNION = ("Union", "Q214102")
CSA = ("Confederate States of America", "Q81931")


def polities(union_role: str | None = None, csa_role: str | None = None) -> list[dict]:
    return [ent(*UNION, role=union_role, show=True), ent(*CSA, role=csa_role, show=True)]


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    # 1 ── Feb–Apr 1861
    st.step("sumter", "Secession and Fort Sumter", "February – April 1861", """
        South Carolina left the Union on 20 December 1860, and six cotton states followed in January and
        February. In February 1861 they formed the Confederate States of America and began seizing federal
        forts. Fort Sumter in Charleston harbour, held by Major Robert Anderson's garrison, was the test.
        Lincoln chose to send food and no ammunition, and Jefferson Davis ordered Beauregard to take the fort
        first. The first of some 4,000 shells fell at 4:30 on 12 April, and the fort surrendered the next day.
        Lincoln called for 75,000 militia on 15 April; four slave-holding border states stayed in the Union.""",
        date=when(1861, 2, end=(1861, 4)), camera={"center": [-84.0, 34.5], "zoom": 4.4},
        entities=polities("blockade and mobilisation to follow", "formed February 1861; first capital Montgomery")
        + [ent("Battle of Fort Sumter", "Q543165", role="12-13 April 1861"), ent("Abraham Lincoln", "Q91", role="president, from March 1861"),
           ent("Jefferson Davis", "Q162269", role="president of the Confederacy"), ent("P. G. T. Beauregard", "Q313976", role="ordered to take the fort"),
           ent("Montgomery", "Q29364", role="first Confederate capital")])
    for fid in ("charleston", "montgomery", "richmond", "washington"):
        st.state(fid, active=True)
    st.state("sumter", active=True, state="contested")
    st.note(offset(SUMTER, east=60_000, north=-35_000), "4,000 shells; the fort falls on 13 April", "clash")

    # 2 ── Apr 1861 – spring 1862
    st.step("blockade", "The Anaconda Plan and the blockade", "April 1861 onward", """
        General Winfield Scott's Anaconda Plan proposed to smother the South by blockade. Lincoln took up parts
        of it and in April 1861 announced a blockade of every Southern port, which made ordinary shipping
        uninsurable. By June warships stood off the main ports, and a year on nearly 300 ships were in service.
        The South had already embargoed its own cotton, and the blockade closed the ten seaports with railheads
        that carried most of it, so that less than a tenth of the crop could be sold abroad. Runners slipped
        through with foreign arms, but the grip tightened steadily until the end of the war.""",
        date=when(1861, 4, end=(1862, 4)), camera={"center": [-82.0, 29.5], "zoom": 4.6},
        entities=polities() + [ent("Anaconda Plan", "Q761085", role="Winfield Scott's strategy"), ent("Union blockade", "Q2493703", role="all Southern ports, from April 1861")])
    st.state("blockade-atlantic", active=True, line=_sea(BLOCK_ATL))
    st.state("blockade-gulf", active=True, line=_sea(BLOCK_GULF))
    st.put("blockade-atl", at=offset(CHARLESTON, east=60_000, north=-30_000), mlabel="off the Atlantic ports")
    st.put("blockade-gulf", at=offset((-88.1, 30.0), east=0, north=-20_000), mlabel="off the Gulf ports")
    st.note((-79.0, 29.5), "By June 1861 warships off the main ports", "event")

    # 3 ── Jul–Aug 1861
    st.step("bull-run", "First Bull Run", "July – August 1861", """
        In the first big clash, on 21 July, Irvin McDowell's Union army marched out of Washington against
        Beauregard's Confederates near Bull Run. The Union seemed to be winning until Joseph Johnston's men
        arrived from the Shenandoah Valley by railway and a Virginia brigade under Thomas Jackson stood firm,
        earning him the name Stonewall. The Union army fled back to the capital. In the border states Maryland
        was held by martial law, and west of the Mississippi the first major battle came at Wilson's Creek in
        Missouri in August. Lincoln pressed for more offensives; the war would not be short.""",
        date=when(1861, 7, end=(1861, 8)), camera={"center": [-80.0, 38.0], "zoom": 5.4},
        entities=polities() + [ent("First Battle of Bull Run", "Q221469", role="Confederate victory, 21 July 1861"), ent("Irvin McDowell", "Q707558", role="Union commander"),
                               ent("P. G. T. Beauregard", "Q313976", role="Confederate commander"), ent("Joseph E. Johnston", "Q439669", role="brought the Valley army by rail"),
                               ent("Stonewall Jackson", "Q216124", role="held the line"), ent("Battle of Wilson's Creek", "Q180659", role="Missouri, 10 August 1861")])
    st.state("bull-run", active=True, state="contested")
    st.state("wilsons-creek", active=True)
    st.state("blockade-atlantic", active=False)
    st.state("blockade-gulf", active=False)
    st.hide("blockade-atl")
    st.hide("blockade-gulf")
    st.put("army-potomac", start=offset(WASHINGTON, east=-5_000, north=-3_000), move="advance", via=[(-77.3, 38.85)], at=offset(BULL_RUN, east=-4_000, north=2_000))
    conj()
    st.put("confed-va", start=offset(WINCHESTER, east=5_000, north=-6_000), move="march", via=[(-77.9, 39.0), (-77.7, 38.9)], at=offset(BULL_RUN, east=6_000, north=-5_000),
           mlabel="Johnston by rail from the Valley")
    conj()
    st.note(offset(BULL_RUN, east=-30_000, north=40_000), "Union rout back to Washington", "clash")

    # 4 ── Feb–Apr 1862
    st.step("tennessee", "Forts Henry and Donelson, and Shiloh", "February – April 1862", """
        Ulysses Grant and the river gunboats won the Union's first important victories in the West. Fort Henry on
        the Tennessee fell on 6 February 1862 and Fort Donelson on the Cumberland, after a battle from 11 February,
        surrendered on 16 February, earning Grant the
        name Unconditional Surrender. Nashville and central Tennessee fell to the Union and the Confederates
        gave up Columbus, Kentucky, the Gibraltar of the West. On 6 April Albert Sidney Johnston surprised
        Grant's camp near Shiloh and drove him back to the river; reinforced overnight, Grant counterattacked
        and won. Johnston was killed, and the battle's nearly 24,000 casualties made it the costliest of the
        war to that point.""",
        date=when(1862, 2, end=(1862, 4)), camera={"center": [-88.0, 36.0], "zoom": 6.0},
        entities=polities() + [ent("Ulysses S. Grant", "Q34836", role="Union commander in the West"), ent("Battle of Fort Henry", "Q1366089", role="6 February 1862"),
                               ent("Battle of Fort Donelson", "Q601359", role="11-16 February 1862"), ent("Battle of Shiloh", "Q943277", role="6-7 April 1862"),
                               ent("Albert Sidney Johnston", "Q361140", role="Confederate commander; killed at Shiloh")])
    st.state("fort-henry", active=True, state="captured", held_by="union")
    st.state("fort-donelson", active=True, state="captured", held_by="union")
    st.state("shiloh", active=True, state="contested")
    st.state("nashville", active=True, state="captured", held_by="union", label="Nashville (fell to the Union, February 1862)")
    st.state("bull-run", state=None)
    st.state("wilsons-creek", state=None)
    st.state("grant-1862", active=True, line=_line(GRANT_1862))
    st.state("union-held", active=True, area=U_1862)
    st.hide("army-potomac")
    st.hide("confed-va")
    st.put("union-west", start=offset(CAIRO, east=-4_000, north=-3_000), move="advance", via=GRANT_1862[1:-1], at=offset(SHILOH, east=-6_000, north=3_000),
           mlabel="Cairo, Fort Henry, Donelson, Shiloh")
    conj()
    st.put("confed-west", start=offset(COLUMBUS_KY, east=4_000, north=4_000), move="retreat", via=[(-88.8, 36.0)], at=offset(CORINTH, east=4_000, north=-4_000),
           mlabel="to Corinth, then Shiloh")
    conj()
    st.note(offset(FORT_DONELSON, east=40_000, north=45_000), "Donelson: 'Unconditional Surrender' Grant", "capture")

    # 5 ── Mar–Jul 1862
    st.step("peninsula", "The Peninsula campaign", "March – July 1862", """
        In March 1862 McClellan shipped the Army of the Potomac down the Chesapeake to Fort Monroe and moved up
        the peninsula against Richmond. Johnston withdrew from Yorktown and halted him at Seven Pines, where he
        was wounded and Robert E. Lee took command. Meanwhile Stonewall Jackson's Valley campaign marched 646
        miles in 48 days and kept three Union armies away from Richmond. In the Seven Days Battles, from
        25 June to 1 July, Lee and his subordinates drove McClellan back from the gates of the Confederate
        capital, ending the first great Union offensive in Virginia.""",
        date=when(1862, 3, end=(1862, 7)), camera={"center": [-77.2, 37.9], "zoom": 6.4},
        entities=polities() + [ent("Peninsula campaign", "Q1154050", role="March to July 1862"), ent("Seven Days Battles", "Q492324", role="25 June - 1 July 1862"),
                               ent("George B. McClellan", "Q310192", role="Union commander"), ent("Robert E. Lee", "Q165557", role="took command, June 1862"),
                               ent("Stonewall Jackson", "Q216124", role="Valley campaign"), ent("Fort Monroe", "Q1438639", role="Union landing, March 1862")])
    st.state("peninsula-front", active=True, area=PENINSULA_FRONT)
    st.hide("union-west")
    st.hide("confed-west")
    st.state("army-potomac-route", active=True, line=_line(POTOMAC_SAIL, PENINSULA))
    st.put("army-potomac", start=offset(WASHINGTON, east=-3_000, north=-6_000), move="sail", via=POTOMAC_SAIL[1:-1], at=offset(FORT_MONROE, east=-6_000, north=6_000),
           mlabel="by water to Fort Monroe")
    conj()
    st.put("army-potomac", move="advance", via=PENINSULA[1:-1], at=offset(RICHMOND, east=18_000, north=-4_000), mlabel="up the peninsula")
    conj()
    st.put("confed-va", start=offset(MANASSAS, east=-5_000, north=0), move="march", via=[(-77.5, 38.1)], at=offset(RICHMOND, east=-4_000, north=2_000),
           mlabel="Johnston, then Lee")
    conj()
    st.note(offset(RICHMOND, east=-60_000, north=60_000), "Jackson's Valley campaign: 646 miles in 48 days", "event")

    # 6 ── Apr–Jun 1862
    st.step("new-orleans", "New Orleans and the Mississippi", "April – June 1862", """
        The Anaconda Plan needed the Mississippi. From 18 April 1862 David Farragut's squadron bombarded and
        then fought its way past Forts Jackson and St Philip below New Orleans, getting thirteen ships upriver on
        24 April. The Confederates abandoned the South's largest city, and between 25 April and 1 May the Union
        took it unopposed; many Confederate generals had expected an attack from the north. Upriver the Union took
        Island No. 10 and New Madrid, and Memphis fell on 6 June, opening the river to Union traffic down to the
        southern border of Tennessee. Confederate-held Vicksburg, Mississippi, was still enough to keep the
        Union from controlling the whole river.""",
        date=when(1862, 4, end=(1862, 6)), camera={"center": [-90.0, 32.5], "zoom": 5.6},
        entities=polities() + [ent("Capture of New Orleans", "Q2700708", role="25 April - 1 May 1862"), ent("David Farragut", "Q315607", role="Union admiral"),
                               ent("New Orleans", "Q34404", role="largest Confederate city"), ent("Memphis", "Q16563", role="fell 6 June 1862")])
    st.state("farragut-1862", active=True, line=_sea(FARRAGUT))
    st.state("new-orleans", active=True, state="captured", held_by="union")
    st.state("memphis", active=True, state="captured", held_by="union")
    st.state("fort-henry", state=None)
    st.state("fort-donelson", state=None)
    st.state("shiloh", state=None)
    st.state("peninsula-front", active=False)
    st.state("army-potomac-route", active=False)
    st.state("union-held", area=U_RIVER_62)
    st.state("grant-1862", active=False)
    st.put("farragut", start=offset((-89.1, 28.6), east=0, north=-8_000), move="sail", via=FARRAGUT[1:-1], at=offset(NEW_ORLEANS, east=-6_000, north=-5_000),
           mlabel="past the forts, 24 April")
    conj()
    st.hide("army-potomac")
    st.hide("confed-va")
    st.note(offset(MEMPHIS, east=40_000, north=-30_000), "Memphis falls to Union forces, 6 June", "capture")

    # 7 ── Aug–Sep 1862
    st.step("antietam", "Second Bull Run and Antietam", "August – September 1862", """
        Lee beat John Pope's Union Army of Virginia at the Second Battle of Bull Run on 28-30 August, and on
        5 September he led about 45,000 men across the Potomac into Maryland, the first Confederate invasion
        of the North. Lincoln gave McClellan back the command. On 17 September the two armies fought at
        Antietam Creek near Sharpsburg, the bloodiest single day in American history, with 22,726 dead,
        wounded or missing. Lee's army held the field but retreated to Virginia, and McClellan did not pursue
        it. The halt gave Lincoln the victory he needed to issue his Emancipation Proclamation.""",
        date=when(1862, 8, end=(1862, 9)), camera={"center": [-77.6, 39.0], "zoom": 6.7},
        entities=polities() + [ent("Second Battle of Bull Run", "Q233343", role="28-30 August 1862"), ent("Maryland campaign", "Q2342042", role="4-20 September 1862"),
                               ent("Battle of Antietam", "Q719252", role="17 September 1862"), ent("Robert E. Lee", "Q165557", role="invaded Maryland"),
                               ent("George B. McClellan", "Q310192", role="Union commander at Antietam")])
    st.state("second-bull-run", active=True)
    st.state("antietam", active=True, state="contested")
    st.state("lee-1862", active=True, line=_line(LEE_1862))
    st.state("union-held", area=U_RIVER_62)
    st.hide("farragut")
    st.put("confed-va", start=offset(RICHMOND, east=-4_000, north=2_000), move="march", via=[(-77.6, 38.2), BULL_RUN_2] + LEE_1862[1:-1], at=offset(ANTIETAM, east=-8_000, north=-4_000),
           mlabel="across the Potomac into Maryland")
    conj()
    st.put("army-potomac", start=offset(WASHINGTON, east=-3_000, north=-6_000), move="advance", via=[(-77.1, 39.2), (-77.41, 39.41)], at=offset(ANTIETAM, east=12_000, north=6_000),
           mlabel="McClellan restored to command")
    conj()
    st.note(offset(ANTIETAM, east=-35_000, north=30_000), "17 September: 22,726 dead, wounded or missing", "death")

    # 8 ── Sep 1862 – Jan 1863
    st.step("emancipation", "Emancipation, Perryville and Fredericksburg", "September 1862 – January 1863", """
        Five days after Antietam Lincoln issued the preliminary Emancipation Proclamation, and it took effect
        on 1 January 1863, making the war a war against slavery. In the West, Braxton Bragg's second invasion
        of Kentucky took Frankfort and ended at Perryville on 8 October, and he was narrowly beaten at Stones
        River over the new year. In Virginia Ambrose Burnside, who replaced McClellan, had over 12,000 men killed
        or wounded in futile frontal assaults on Marye's Heights at Fredericksburg on 13 December. Joseph Hooker took
        over the Army of the Potomac.""",
        date=when(1862, 9, end=(1863, 1)), camera={"center": [-82.0, 37.5], "zoom": 5.4},
        entities=polities() + [ent("Emancipation Proclamation", "Q391358", role="22 September 1862; in force 1 January 1863"), ent("Battle of Perryville", "Q1631029", role="8 October 1862"),
                               ent("Battle of Stones River", "Q1272132", role="31 December 1862 - 2 January 1863"), ent("Battle of Fredericksburg", "Q751186", role="13 December 1862"),
                               ent("Ambrose Burnside", "Q355444", role="replaced McClellan"), ent("Braxton Bragg", "Q380562", role="invaded Kentucky")])
    st.state("antietam", state=None)
    st.state("second-bull-run", state=None)
    st.state("lee-1862", active=False)
    st.state("perryville", active=True)
    st.state("stones-river", active=True)
    st.state("fredericksburg", active=True, state="contested")
    st.put("army-potomac", move="march", via=[(-77.5, 39.0), (-77.4, 38.6)], at=offset(FREDERICKSBURG, east=10_000, north=12_000), mlabel="Burnside on the Rappahannock")
    conj()
    st.put("confed-va", move="march", via=[(-77.8, 38.6)], at=offset(FREDERICKSBURG, east=-10_000, north=-6_000), mlabel="Lee on Marye's Heights")
    conj()
    st.put("confed-west", start=offset(CHATTANOOGA, east=-3_000, north=3_000), move="march", via=[(-85.2, 36.0), FRANKFORT, PERRYVILLE, (-85.0, 36.6)], at=offset(STONES_RIVER, east=3_000, north=-4_000),
           mlabel="Bragg: Kentucky, then Stones River")
    conj()
    st.put("army-cumberland", start=offset(LOUISVILLE, east=0, north=-5_000), move="march", via=[(-85.6, 37.4), PERRYVILLE, NASHVILLE], at=offset(STONES_RIVER, east=-6_000, north=5_000),
           mlabel="Buell, then Rosecrans")
    conj()
    st.hide("union-west")
    st.note(offset(FREDERICKSBURG, east=60_000, north=30_000), "Over 12,000 Union casualties at Marye's Heights", "death")

    # 9 ── Apr–May 1863
    st.step("chancellorsville", "Chancellorsville", "30 April – 6 May 1863", """
        Joseph Hooker, with more than twice Lee's strength, crossed the Rappahannock in the spring of 1863 but
        was outfought at Chancellorsville. Lee took the risk of dividing his army, and Stonewall Jackson's flank
        march routed the Union XI Corps. On 3 May the fiercest fighting, the second bloodiest day of the war,
        forced the Union back. Jackson was shot by his own men and died of pneumonia; Lee said that he had
        lost his right arm. John Sedgwick took Marye's Heights in the Second Battle of Fredericksburg but was
        delayed at Salem Church. Flush with victory, Lee reorganized his army and a month later began the
        Gettysburg campaign.""",
        date=when(1863, 4, 30, end=(1863, 5, 6)), camera={"center": [-77.5, 38.3], "zoom": 7.6},
        entities=polities() + [ent("Battle of Chancellorsville", "Q745979", role="30 April - 6 May 1863"), ent("Joseph Hooker", "Q315597", role="Union commander"),
                               ent("Stonewall Jackson", "Q216124", role="mortally wounded by friendly fire"), ent("Robert E. Lee", "Q165557", role="divided his army and won")])
    st.state("fredericksburg", state=None)
    st.state("perryville", state=None)
    st.state("stones-river", state=None)
    st.state("chancellorsville", active=True, state="contested")
    st.put("army-potomac", move="advance", via=[(-77.3, 38.2)], at=offset(CHANCELLORSVILLE, east=6_000, north=2_000), state="engaged")
    st.put("confed-va", move="march", via=[(-77.5, 38.2)], at=offset(CHANCELLORSVILLE, east=-6_000, north=-3_000), state="engaged", mlabel="Lee divides his army")
    st.hide("confed-west")
    st.hide("army-cumberland")
    st.note(offset(CHANCELLORSVILLE, east=-18_000, north=22_000), "Jackson shot by his own men; dies 10 May", "death")

    # 10 ── May–Jul 1863
    st.step("vicksburg", "Vicksburg and the Mississippi", "May – July 1863", """
        Grant crossed the Mississippi below Vicksburg and drove John Pemberton's army into the city's lines.
        Assaults on 19 and 22 May failed with heavy losses, so Grant began a siege on 25 May. After more
        than forty days, with supplies nearly gone, Pemberton surrendered on 4 July. Port Hudson, downriver,
        gave up to Nathaniel Banks on 9 July. The Union now held the whole Mississippi for the rest of the war,
        completing a main part of the Anaconda Plan, and Jefferson Davis told the commander west of the river
        that he could expect no further help from the East.""",
        date=when(1863, 5, end=(1863, 7)), camera={"center": [-90.5, 33.5], "zoom": 5.6},
        entities=polities() + [ent("Siege of Vicksburg", "Q1066253", role="18 May - 4 July 1863"), ent("Ulysses S. Grant", "Q34836", role="Union commander"),
                               ent("John C. Pemberton", "Q731456", role="surrendered 4 July"), ent("Vicksburg", "Q493787", role="last Confederate fortress on the river")])
    st.state("chancellorsville", state=None)
    st.state("vicksburg", active=True, state="captured", held_by="union", label="Vicksburg (surrendered 4 July 1863)")
    st.state("vicksburg-siege", active=True, state="contested")
    st.state("union-held", area=U_RIVER_63)
    st.state("grant-vicksburg", active=True, line=_line(GRANT_VICKSBURG))
    st.hide("army-potomac")
    st.hide("confed-va")
    st.put("union-west", start=offset(MEMPHIS, east=0, north=-6_000), move="advance", via=GRANT_VICKSBURG[1:-1], at=offset(VICKSBURG, east=6_000, north=-4_000), mlabel="Grant to Vicksburg")
    conj()
    st.put("pemberton", at=offset(VICKSBURG, east=-3_000, north=3_000), state="captured", by="union")
    st.note(offset(VICKSBURG, east=-45_000, north=-40_000), "Port Hudson surrenders, 9 July", "capture")

    # 11 ── Jun–Jul 1863
    st.step("gettysburg", "Gettysburg", "June – July 1863", """
        After Chancellorsville Lee slipped away from Fredericksburg on 3 June and marched north up the Shenandoah
        Valley, beat the Union garrison at Winchester, crossed the Potomac and reached the Susquehanna. It was
        the Confederacy's second invasion of the North. George Meade replaced Hooker on 28 June, and the two
        armies met at Gettysburg on 1-3 July. Pickett's Charge on the third day failed, and the battle cost
        about 28,000 Confederate and 23,000 Union casualties. Lee retreated into Virginia with most of his
        army, but the high-water mark of the Confederacy had passed.""",
        date=when(1863, 6, 3, end=(1863, 7, 24)), camera={"center": [-77.7, 39.2], "zoom": 7.0},
        entities=polities() + [ent("Gettysburg campaign", "Q1377639", role="3 June - 24 July 1863"), ent("Battle of Gettysburg", "Q33132", role="1-3 July 1863"),
                               ent("George Meade", "Q297121", role="Union commander from 28 June"), ent("Robert E. Lee", "Q165557", role="second invasion of the North")])
    st.state("vicksburg-siege", state=None)
    st.state("grant-vicksburg", active=False)
    st.state("gettysburg", active=True, state="contested")
    st.state("lee-1863", active=True, line=_line(LEE_1863))
    st.state("meade-1863", active=True, line=_line(MEADE_1863))
    st.put("confed-va", start=offset(FREDERICKSBURG, east=-5_000, north=-3_000), move="march", via=LEE_1863[1:-1], at=offset(GETTYSBURG, east=-6_000, north=4_000), state="engaged",
           mlabel="Lee's second invasion")
    conj()
    st.put("army-potomac", start=offset(FREDERICKSBURG, east=8_000, north=6_000), move="march", via=[(-77.4, 38.9)] + MEADE_1863[:-1], at=offset(GETTYSBURG, east=5_000, north=-5_000), state="engaged",
           mlabel="Hooker, then Meade")
    conj()
    st.hide("pemberton")
    st.note(offset(GETTYSBURG, east=40_000, north=20_000), "Pickett's Charge fails, 3 July", "clash")

    # 12 ── Sep–Nov 1863
    st.step("chattanooga", "Chickamauga and Chattanooga", "September – November 1863", """
        William Rosecrans manoeuvred Bragg out of Chattanooga in early September, but at Chickamauga on
        19-20 September the Confederates inflicted the most significant Union defeat in the West and besieged the army in the
        town. Grant was given the whole western command, replaced Rosecrans with George Thomas and opened
        a supply line, and reinforcements came east from Mississippi and west from Virginia. On 23 November
        the Army of the Cumberland seized Orchard Knob while Sherman's troops moved against Missionary Ridge.
        By 25 November Bragg's army had been driven from the heights above Chattanooga.""",
        date=when(1863, 9, end=(1863, 11)), camera={"center": [-86.0, 35.2], "zoom": 6.8},
        entities=polities() + [ent("Battle of Chickamauga", "Q1327790", role="19-20 September 1863"), ent("Chattanooga campaign", "Q1477050", role="October - 25 November 1863"),
                               ent("Ulysses S. Grant", "Q34836", role="given command in the West"), ent("Chattanooga", "Q186702", role="besieged and relieved"),
                               ent("Braxton Bragg", "Q380562", role="Confederate commander")])
    st.state("gettysburg", state=None)
    st.state("lee-1863", active=False)
    st.state("meade-1863", active=False)
    st.state("vicksburg", state=None)
    st.state("chickamauga", active=True, state="contested")
    st.state("chattanooga", active=True, state="captured", held_by="union")
    st.state("union-held", area=U_TENN_63)
    st.hide("army-potomac")
    st.hide("confed-va")
    st.hide("pemberton")
    st.put("army-cumberland", start=offset(TULLAHOMA, east=0, north=4_000), move="advance", via=[(-85.7, 35.15)], at=offset(CHATTANOOGA, east=-6_000, north=2_000),
           mlabel="Rosecrans, then Thomas")
    conj()
    st.put("confed-west", start=offset(CHICKAMAUGA, east=8_000, north=-8_000), move="advance", via=[(-85.0, 34.8)], at=offset(CHATTANOOGA, east=10_000, north=-6_000), mlabel="Bragg on the heights")
    conj()
    st.put("union-west", start=offset(VICKSBURG, east=6_000, north=-4_000), move="march", via=[MEMPHIS, CORINTH, (-86.0, 35.1)], at=offset(CHATTANOOGA, east=0, north=-12_000),
           mlabel="Grant and Sherman from the Mississippi")
    conj()

    # 13 ── May–Jun 1864
    st.step("overland", "Grant's Overland campaign", "May – June 1864", """
        At the start of 1864 Lincoln made Grant general-in-chief, and Grant planned a coordinated strike from
        every direction: Meade and Butler against Lee near Richmond, Sigel in the Shenandoah Valley, Sherman
        on Atlanta. With the Army of the Potomac he crossed the Rapidan in May and fought Lee at the
        Wilderness, Spotsylvania and Cold Harbor, with heavy losses on both sides. Unlike earlier Union
        commanders he did not retreat after each battle but slid around Lee's flank. In mid-June he turned
        south over the James River and aimed at Petersburg, the railway hub that fed Richmond.""",
        date=when(1864, 5, 4, end=(1864, 6, 24)), camera={"center": [-77.5, 37.9], "zoom": 7.2},
        entities=polities() + [ent("Overland Campaign", "Q739644", role="May - June 1864"), ent("Battle of Spotsylvania Court House", "Q1538874", role="May 1864"),
                               ent("Battle of Cold Harbor", "Q497797", role="31 May - 12 June 1864"), ent("Ulysses S. Grant", "Q34836", role="general-in-chief from 1864"),
                               ent("Robert E. Lee", "Q165557", role="Confederate commander")])
    st.state("chickamauga", state=None)
    st.state("overland-route", active=True, line=_line(OVERLAND))
    st.state("spotsylvania", active=True)
    st.state("cold-harbor", active=True)
    st.state("blockade-atlantic", active=False)
    st.hide("army-cumberland")
    st.hide("confed-west")
    st.put("army-potomac", start=offset((-77.99, 38.47), east=0, north=0), move="advance", via=OVERLAND[1:-1], at=offset(PETERSBURG, east=12_000, north=6_000), mlabel="Grant: Wilderness to the James")
    conj()
    st.put("confed-va", start=offset((-77.9, 38.3), east=-3_000, north=0), move="march", via=[(-77.7, 38.0), (-77.55, 37.8), (-77.4, 37.6)], at=offset(PETERSBURG, east=-6_000, north=6_000), mlabel="Lee keeps between Grant and Richmond")
    conj()
    st.note(offset(COLD_HARBOR, east=30_000, north=15_000), "Wilderness, Spotsylvania, Cold Harbor: heavy losses", "clash")

    # 14 ── May–Sep 1864
    st.step("atlanta", "Sherman takes Atlanta", "May – September 1864", """
        Sherman set out from Chattanooga in May under Grant's plan, with the mission of defeating Joseph
        Johnston's army and capturing Atlanta. Johnston fell back toward Atlanta before successive flanking moves, and in July
        Jefferson Davis, impatient, replaced him with the more aggressive John Bell Hood. Hood attacked
        Sherman's army several times in costly frontal assaults, and was eventually besieged in Atlanta,
        which fell on 2 September 1864. The capture lifted Union morale and helped assure Lincoln's
        re-election over McClellan later that year.""",
        date=when(1864, 5, 7, end=(1864, 9, 2)), camera={"center": [-84.8, 34.3], "zoom": 6.8},
        entities=polities() + [ent("Atlanta campaign", "Q756118", role="7 May - 2 September 1864"), ent("William Tecumseh Sherman", "Q188936", role="Union commander"),
                               ent("Joseph E. Johnston", "Q439669", role="replaced in July"), ent("John Bell Hood", "Q553533", role="Confederate commander at Atlanta"),
                               ent("Atlanta", "Q23556", role="fell 2 September 1864")])
    st.state("overland-route", active=False)
    st.state("spotsylvania", state=None)
    st.state("cold-harbor", state=None)
    st.state("atlanta", active=True, state="captured", held_by="union", label="Atlanta (fell 2 September 1864)")
    st.state("sherman-atlanta", active=True, line=_line(SHERMAN_ATLANTA))
    st.state("union-held", area=U_GEORGIA_64)
    st.put("union-west", start=offset(CHATTANOOGA, east=0, north=-12_000), move="advance", via=SHERMAN_ATLANTA[1:-1], at=offset(ATLANTA, east=-8_000, north=4_000), mlabel="Sherman: Chattanooga to Atlanta")
    conj()
    st.put("confed-west", start=offset(CHATTANOOGA, east=10_000, north=-6_000), move="retreat", via=[(-85.0, 34.8), (-84.9, 34.4), (-84.6, 34.0)], at=offset(ATLANTA, east=6_000, north=-6_000), mlabel="Johnston, then Hood")
    conj()
    st.note(offset(ATLANTA, east=45_000, north=30_000), "Johnston replaced by Hood in July", "event")

    # 15 ── Jun 1864 – Mar 1865
    st.step("petersburg", "Petersburg and the Valley", "June 1864 – March 1865", """
        The campaign for Petersburg opened on 9 June. Once across the James, Grant assaulted the city without
        success and then dug in, and for nine months the armies faced one another across trenches that grew to
        over thirty miles, from the east of Richmond round to the south of Petersburg. It foreshadowed the First World War. Meanwhile in the Shenandoah Valley, Franz Sigel was
        beaten at New Market in May, then Philip Sheridan beat Jubal Early at Winchester on 19 September
        and again, decisively, at Cedar Creek, and destroyed the Valley's farms that winter. Lee's army, thinned
        by desertion and casualties, became much smaller than Grant's.""",
        date=when(1864, 6, 9, end=(1865, 3, 25)), camera={"center": [-77.8, 38.3], "zoom": 6.8},
        entities=polities() + [ent("Siege of Petersburg", "Q815195", role="9 June 1864 - 25 March 1865"), ent("Petersburg", "Q511964", role="rail hub supplying Richmond"),
                               ent("Philip Sheridan", "Q355452", role="Valley campaign"), ent("Battle of Opequon", "Q1626179", role="Third Winchester, 19 September 1864")])
    st.state("petersburg", active=True, state="contested")
    st.state("petersburg-lines", active=True, area=PETERSBURG_LINES)
    st.state("valley", active=True, area=VALLEY)
    st.state("opequon", active=True)
    st.state("atlanta", state=None)
    st.state("sherman-atlanta", active=False)
    st.hide("confed-west")
    st.put("army-potomac", at=offset(PETERSBURG, east=12_000, north=6_000), state="engaged")
    st.put("confed-va", at=offset(PETERSBURG, east=-6_000, north=6_000), state="engaged")
    st.put("sheridan", start=offset(WASHINGTON, east=-30_000, north=0), move="advance", via=[(-77.7, 39.0)], at=offset(WINCHESTER, east=0, north=8_000), mlabel="Sheridan in the Valley")
    conj()
    st.put("early", at=offset(WINCHESTER, east=-2_000, north=-8_000), state="routed", mlabel="Early")
    st.note(offset(OPEQUON, east=45_000, north=25_000), "Cedar Creek: Early decisively beaten", "clash")

    # 16 ── Nov 1864 – Apr 1865
    st.step("march-to-sea", "The March to the Sea and the Carolinas", "November 1864 – April 1865", """
        Sherman left Atlanta and his own supply line on 15 November and marched toward the Atlantic, laying waste
        about a fifth of Georgia's farms and meeting no major battle; thousands of freed slaves followed him. He
        reached Savannah in December, then turned north through the Carolinas. Meanwhile Hood marched into
        Tennessee, was beaten by John Schofield at Franklin and wrecked by George Thomas at Nashville on
        15-16 December, ending large-scale fighting west of the coastal states. Sherman's turn north through
        the Carolinas brought him toward Lee's Virginia lines from the south.""",
        date=when(1864, 11, 15, end=(1865, 4, 26)), camera={"center": [-83.0, 34.5], "zoom": 5.6},
        entities=polities() + [ent("Sherman's March to the Sea", "Q1052780", role="15 November - 21 December 1864"), ent("Carolinas Campaign", "Q886842", role="January - April 1865"),
                               ent("Battle of Nashville", "Q1752689", role="15-16 December 1864"), ent("Savannah", "Q83813", role="reached December 1864"),
                               ent("William Tecumseh Sherman", "Q188936", role="Union commander")])
    st.state("petersburg", state=None)
    st.state("opequon", state=None)
    st.state("savannah", active=True, state="captured", held_by="union", label="Savannah (December 1864)")
    st.state("nashville-battle", active=True, state="contested")
    st.state("swath-georgia", active=True, area=SWATH_GEORGIA)
    st.state("swath-carolinas", active=True, area=SWATH_CAROLINAS)
    st.state("march-sea", active=True, line=_line(MARCH_SEA, CAROLINAS))
    st.state("hood-tn", active=True, line=_line(HOOD_TN))
    st.state("union-held", area=U_SAVANNAH_64)
    st.hide("sheridan")
    st.hide("early")
    st.put("union-west", start=offset(ATLANTA, east=-8_000, north=4_000), move="march", via=MARCH_SEA[1:-1] + [(-81.2, 33.1), COLUMBIA, (-79.9, 34.7), (-78.88, 35.05)], at=offset(RALEIGH, east=-8_000, north=-6_000),
           mlabel="to Savannah, then the Carolinas")
    conj()
    st.put("confed-west", start=offset(ATLANTA, east=6_000, north=-6_000), move="march", via=HOOD_TN[1:-1], at=offset(NASHVILLE_BATTLE, east=-6_000, north=-5_000), state="destroyed", mlabel="Hood into Tennessee")
    conj()
    st.put("army-cumberland", start=offset(NASHVILLE, east=0, north=-4_000), at=offset(NASHVILLE, east=6_000, north=5_000), state="engaged", mlabel="Thomas at Nashville")
    st.note(offset(SAVANNAH, east=70_000, north=40_000), "No major battle on the march", "event")

    # 17 ── Apr–Jun 1865
    st.step("appomattox", "Appomattox and the end of the war", "April – June 1865", """
        The Confederates were beaten at Five Forks on 1 April and the Union broke through at Petersburg the next
        day; that night Lee pulled out of Petersburg and Richmond and tried to reach supplies at Appomattox Station. Grant got in front of him, and on 9 April Lee
        surrendered the Army of Northern Virginia at the McLean House. Lincoln was shot on 14 April and died
        next morning. On 26 April Johnston surrendered nearly 90,000 men near Durham, the war's largest
        surrender, and the Trans-Mississippi command gave up on 26 May, which is often cited as the effective
        end. Davis was captured on 10 May; the last land battle was fought in Texas on 13 May.""",
        date=when(1865, 4, 1, end=(1865, 6, 23)), camera={"center": [-80.0, 35.5], "zoom": 5.4},
        entities=polities("victorious; slavery ended, reintegration of the South", "dissolved; armies surrendered April - June 1865")
        + [ent("Battle of Appomattox Court House", "Q1355391", role="Lee surrendered 9 April 1865"), ent("Robert E. Lee", "Q165557", role="surrendered the Army of Northern Virginia"),
           ent("Ulysses S. Grant", "Q34836", role="accepted the surrender"), ent("Joseph E. Johnston", "Q439669", role="surrendered 26 April"),
           ent("Abraham Lincoln", "Q91", role="assassinated 14 April 1865"), ent("Appomattox", "Q1375723", role="where the war's end began")])
    st.state("nashville-battle", state=None)
    st.state("swath-georgia", active=False)
    st.state("swath-carolinas", active=False)
    st.state("march-sea", active=False)
    st.state("hood-tn", active=False)
    st.state("petersburg-lines", active=False)
    st.state("valley", active=False)
    st.state("union-held", area=U_CAROLINAS_65)
    st.state("appomattox", active=True, state="captured", held_by="union")
    st.state("lee-retreat", active=True, line=_line(LEE_RETREAT))
    st.state("raleigh", active=True)
    st.hide("army-cumberland")
    st.hide("confed-west")
    st.put("confed-va", move="retreat", via=LEE_RETREAT[1:-1], at=offset(APPOMATTOX, east=-5_000, north=-3_000), state="captured", by="union", mlabel="Lee's retreat, 2-9 April")
    conj()
    st.put("army-potomac", move="pursuit", via=[(-77.7, 37.2), (-78.2, 37.2), (-78.6, 37.3)], at=offset(APPOMATTOX, east=8_000, north=-6_000), state="ready", mlabel="Grant in pursuit")
    conj()
    st.put("johnston-1865", at=offset(DURHAM, east=-3_000, north=3_000), state="captured", by="union", mlabel="Johnston surrenders to Sherman, 26 April")
    st.note(offset(APPOMATTOX, east=40_000, north=40_000), "9 April: Lee surrenders at McLean House", "capture")

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "side": side, "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("charleston", CHARLESTON, "Charleston", "csa", "Charleston", "Q47716"),
        city("montgomery", MONTGOMERY, "Montgomery", "csa", "Montgomery", "Q29364"),
        city("richmond", RICHMOND, "Richmond (Confederate capital)", "csa", "Richmond", "Q43421"),
        city("washington", WASHINGTON, "Washington", "union", "Washington, D.C.", "Q61"),
        city("nashville", NASHVILLE, "Nashville", "csa", "Nashville", "Q23197"),
        city("new-orleans", NEW_ORLEANS, "New Orleans", "csa", "New Orleans", "Q34404"),
        city("memphis", MEMPHIS, "Memphis", "csa", "Memphis", "Q16563"),
        city("vicksburg", VICKSBURG, "Vicksburg", "csa", "Vicksburg", "Q493787"),
        city("chattanooga", CHATTANOOGA, "Chattanooga", "csa", "Chattanooga", "Q186702"),
        city("atlanta", ATLANTA, "Atlanta", "csa", "Atlanta", "Q23556"),
        city("savannah", SAVANNAH, "Savannah", "csa", "Savannah", "Q83813"),
        city("petersburg", PETERSBURG, "Petersburg", "csa", "Petersburg", "Q511964"),
        city("raleigh", RALEIGH, "Raleigh", "csa"),
        site("sumter", SUMTER, "Fort Sumter, 12 April 1861", "Battle of Fort Sumter", "Q543165"),
        site("bull-run", BULL_RUN, "First Bull Run, 21 July 1861", "First Battle of Bull Run", "Q221469"),
        site("wilsons-creek", WILSONS_CREEK, "Wilson's Creek, 10 August 1861", "Battle of Wilson's Creek", "Q180659"),
        site("fort-henry", FORT_HENRY, "Fort Henry, 6 February 1862", "Battle of Fort Henry", "Q1366089"),
        site("fort-donelson", FORT_DONELSON, "Fort Donelson, 1862", "Battle of Fort Donelson", "Q601359"),
        site("shiloh", SHILOH, "Shiloh, 6-7 April 1862", "Battle of Shiloh", "Q943277"),
        site("second-bull-run", BULL_RUN_2, "Second Bull Run, August 1862", "Second Battle of Bull Run", "Q233343"),
        site("antietam", ANTIETAM, "Antietam, 17 September 1862", "Battle of Antietam", "Q719252"),
        site("perryville", PERRYVILLE, "Perryville, 8 October 1862", "Battle of Perryville", "Q1631029"),
        site("stones-river", STONES_RIVER, "Stones River, 1862-63", "Battle of Stones River", "Q1272132"),
        site("fredericksburg", FREDERICKSBURG, "Fredericksburg, 13 December 1862", "Battle of Fredericksburg", "Q751186"),
        site("chancellorsville", CHANCELLORSVILLE, "Chancellorsville, May 1863", "Battle of Chancellorsville", "Q745979"),
        site("vicksburg-siege", VICKSBURG, "Siege of Vicksburg", "Siege of Vicksburg", "Q1066253"),
        site("gettysburg", GETTYSBURG, "Gettysburg, 1-3 July 1863", "Battle of Gettysburg", "Q33132"),
        site("chickamauga", CHICKAMAUGA, "Chickamauga, 19-20 September 1863", "Battle of Chickamauga", "Q1327790"),
        site("spotsylvania", SPOTSYLVANIA, "Spotsylvania, May 1864", "Battle of Spotsylvania Court House", "Q1538874"),
        site("cold-harbor", COLD_HARBOR, "Cold Harbor, June 1864", "Battle of Cold Harbor", "Q497797"),
        site("opequon", OPEQUON, "Third Winchester, 19 September 1864", "Battle of Opequon", "Q1626179"),
        site("nashville-battle", NASHVILLE_BATTLE, "Nashville, 15-16 December 1864", "Battle of Nashville", "Q1752689"),
        site("appomattox", APPOMATTOX, "Appomattox Court House, 9 April 1865", "Battle of Appomattox Court House", "Q1355391"),
        region("union-held", "front", "Union-held ground in the Confederacy (schematic)", "union", U_1862),
        region("peninsula-front", "front", "McClellan's advance up the peninsula", "union", PENINSULA_FRONT),
        region("petersburg-lines", "front", "Trench lines at Petersburg", "union", PETERSBURG_LINES),
        region("valley", "front", "Sheridan's Valley campaign", "union", VALLEY),
        region("swath-georgia", "affected", "Sherman's march across Georgia", "union", SWATH_GEORGIA),
        region("swath-carolinas", "affected", "Sherman's march through the Carolinas", "union", SWATH_CAROLINAS),
        march("blockade-atlantic", "Atlantic blockade (schematic)", "union", _sea(BLOCK_ATL), kind="voyage"),
        march("blockade-gulf", "Gulf blockade (schematic)", "union", _sea(BLOCK_GULF), kind="voyage"),
        march("grant-1862", "Grant in Tennessee, 1862", "union", _line(GRANT_1862)),
        march("farragut-1862", "Farragut to New Orleans, 1862", "union", _sea(FARRAGUT), kind="voyage"),
        march("army-potomac-route", "McClellan to Richmond, 1862", "union", _line(POTOMAC_SAIL, PENINSULA)),
        march("lee-1862", "Lee into Maryland, 1862", "csa", _line(LEE_1862)),
        march("grant-vicksburg", "Grant to Vicksburg, 1863", "union", _line(GRANT_VICKSBURG)),
        march("lee-1863", "Lee's second invasion, 1863", "csa", _line(LEE_1863)),
        march("meade-1863", "Meade to Gettysburg, 1863", "union", _line(MEADE_1863)),
        march("overland-route", "Grant's Overland campaign, 1864", "union", _line(OVERLAND)),
        march("sherman-atlanta", "Sherman to Atlanta, 1864", "union", _line(SHERMAN_ATLANTA)),
        march("march-sea", "Sherman's march, 1864-65", "union", _line(MARCH_SEA, CAROLINAS)),
        march("hood-tn", "Hood into Tennessee, 1864", "csa", _line(HOOD_TN)),
        march("lee-retreat", "Lee's retreat, April 1865", "csa", _line(LEE_RETREAT)),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        slug="american-civil-war",
        kind="war",
        entity={"name": "American Civil War", "wikidata": "Q8676"},
        chronicle={"slug": CHRONICLE},
        title="The American Civil War, 1861–1865",
        date_label="1861-1865",
        year=1861,
        period={"start": {"year": 1861, "month": 2}, "end": {"year": 1865, "month": 6}},
        camera={"center": [-84.0, 35.5], "zoom": 4.4},
        intro=(
            "The American Civil War began in April 1861, when Confederate guns opened on Fort Sumter, and ended in the spring "
            "of 1865, after Lee's surrender at Appomattox. Eleven Southern states had left the Union to defend a society built on "
            "slavery and had formed the Confederate States of America; the Union fought to bring them back, and from 1863 also to "
            "end slavery. Strategy was a mix of blockade, river war and set-piece battles. The Union closed the ports, took the "
            "Mississippi and so split the Confederacy in two, broke through at Chattanooga into Georgia, and under Grant wore down "
            "Lee in Virginia. This map "
            "follows the war in seventeen steps: the armies' marches, the great battles, the blockade, and the Union-held ground "
            "spreading across the South. An estimated 698,000 soldiers died, by a 2024 recalculation from census records, making it "
            "the deadliest war in American history. The routes and shaded areas are reconstructions."
        ),
        outcome="The Union won. The Confederacy dissolved, slavery was ended and the seceded states returned to the United States; an estimated 698,000 soldiers died.",
        uncertainty=(
            "Army routes, the blockade cordon and the water routes of Farragut and McClellan are schematic between named "
            "places. The shaded Union-held ground and Sherman's and Sheridan's swaths are hulls drawn round named towns, not "
            "borders; in practice the line was ragged, and guerrilla war went on behind it in Missouri. The Seven Days, "
            "Wilderness and the Valley battles have no single point and are shown by routes only. Soldier deaths were "
            "estimated at 620,000 in the 19th century, at about 750,000 and possibly as high as 850,000 from a 1% census "
            "sample in 2011, and at 698,000 in 2024 from the full census records. Neither side counted civilian deaths; "
            "Jim Downs states that tens of thousands to hundreds of thousands of slaves died during the war from "
            "disease, starvation or exposure, and that counting them would take the toll above 1 million. Strength figures "
            "are given as 698,000 Union troops at peak and 2,200,000 in all, against 360,000 at peak and 750,000-1,000,000 in "
            "all for the Confederacy. The Confederacy is dated both to 4 February 1861, when the seceded states agreed to form "
            "it, and to 8 February. Unit positions are placed by the narrative, not by order of battle. Lee's surrender on "
            "9 April 1865 set the end in motion, but 26 May, when the Trans-Mississippi forces surrendered, is often cited by "
            "contemporaries and historians as the effective end; legally the war ended on 20 August 1866."
        ),
        legend=[
            {"swatch": "#1d4ed8", "label": "Union route or force", "style": "line"},
            {"swatch": "#6b7280", "label": "Confederate route or force", "style": "line"},
            {"swatch": "#93c5fd", "label": "Union-held ground (schematic)", "style": "fill"},
        ],
        sources=[
            {"title": "American Civil War - Wikipedia", "url": "https://en.wikipedia.org/wiki/American_Civil_War", "kind": "web"},
            {"title": "Union blockade - Wikipedia", "url": "https://en.wikipedia.org/wiki/Union_blockade", "kind": "web"},
            {"title": "Siege of Vicksburg - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Vicksburg", "kind": "web"},
            {"title": "Gettysburg campaign - Wikipedia", "url": "https://en.wikipedia.org/wiki/Gettysburg_campaign", "kind": "web"},
            {"title": "Atlanta campaign - Wikipedia", "url": "https://en.wikipedia.org/wiki/Atlanta_campaign", "kind": "web"},
            {"title": "Siege of Petersburg - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Petersburg", "kind": "web"},
        ],
        sides=[
            {"id": "union", "name": "The Union", "color": "#1d4ed8", "polity": {"name": "Union", "wikidata": "Q214102"},
             "commanders": [{"name": "Abraham Lincoln", "wikidata": "Q91", "role": "president"},
                            {"name": "Ulysses S. Grant", "wikidata": "Q34836", "role": "general-in-chief, 1864"},
                            {"name": "William Tecumseh Sherman", "wikidata": "Q188936", "role": "western armies"},
                            {"name": "George Meade", "wikidata": "Q297121", "role": "Army of the Potomac"}]},
            {"id": "csa", "name": "The Confederacy", "color": "#6b7280", "polity": {"name": "Confederate States of America", "wikidata": "Q81931"},
             "commanders": [{"name": "Jefferson Davis", "wikidata": "Q162269", "role": "president"},
                            {"name": "Robert E. Lee", "wikidata": "Q165557", "role": "Army of Northern Virginia"},
                            {"name": "Stonewall Jackson", "wikidata": "Q216124", "role": "corps commander; died 1863"},
                            {"name": "John Bell Hood", "wikidata": "Q553533", "role": "Army of Tennessee"}]},
        ],
        units=[
            {"id": "army-potomac", "side": "union", "kind": "army", "label": "Army of the Potomac"},
            {"id": "union-west", "side": "union", "kind": "army", "label": "Grant's, then Sherman's armies"},
            {"id": "army-cumberland", "side": "union", "kind": "army", "label": "Army of the Cumberland"},
            {"id": "farragut", "side": "union", "kind": "fleet", "label": "Farragut's squadron"},
            {"id": "blockade-atl", "side": "union", "kind": "fleet", "label": "Atlantic Blockading Squadron"},
            {"id": "blockade-gulf", "side": "union", "kind": "fleet", "label": "Gulf Blockading Squadron"},
            {"id": "sheridan", "side": "union", "kind": "army", "label": "Sheridan's Valley army"},
            {"id": "confed-va", "side": "csa", "kind": "army", "label": "Army of Northern Virginia"},
            {"id": "confed-west", "side": "csa", "kind": "army", "label": "Confederate army in the West"},
            {"id": "pemberton", "side": "csa", "kind": "army", "label": "Pemberton's garrison"},
            {"id": "early", "side": "csa", "kind": "army", "label": "Early's Valley army"},
            {"id": "johnston-1865", "side": "csa", "kind": "army", "label": "Johnston's army in North Carolina"},
        ],
        features=features,
    )
