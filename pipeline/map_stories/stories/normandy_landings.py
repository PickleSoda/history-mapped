"""The Normandy landings and the lodgement, 6 June – 31 July 1944 — map story builder (schema 3, campaign).

Anchors: beach, battle and town points from each article's Wikidata P625 read
through `research` (Utah, Omaha, Gold, Juno, Sword, Pointe du Hoc, Carentan,
Merville battery, Pegasus Bridge, Operation Charnwood, Goodwood, Cobra), else
from `places` (OSM) for towns and villages. The Wikidata point for Operation
Epsom lies on the coast near Sword, so the Epsom site is moved to Cheux and
marked conjectural. Facts from the Wikipedia articles "Normandy landings",
"Operation Overlord", "Mulberry harbours", "Battle for Caen", "Battle of
Cherbourg" and "Operation Cobra", read through `research`. The sea lanes, the
air corridors, the drop-zone areas, the beachheads' extent and every advance
line are reconstructions (`conjectural`).
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
UTAH = (-1.17474, 49.41583)             # Utah Beach P625
OMAHA = (-0.86861, 49.36889)            # Omaha Beach P625
GOLD = (-0.56736, 49.34344)             # Gold Beach P625
JUNO = (-0.45251, 49.33583)             # Juno Beach P625
SWORD = (-0.32111, 49.30639)            # Sword Beach P625
POINTE_DU_HOC = (-0.98939, 49.39786)    # P625
SAINTE_MERE = (-1.31778, 49.40889)      # Sainte-Mère-Église P625
PICAUVILLE = (-1.39215, 49.38005)       # OSM
SAINTE_MARIE = (-1.22548, 49.37884)     # Sainte-Marie-du-Mont (OSM)
LA_FIERE = (-1.36445, 49.40049)         # OSM hamlet, the Merderet bridge
CARENTAN = (-1.24944, 49.305)           # Battle of Carentan P625
ISIGNY = (-1.09922, 49.30547)           # OSM
BAYEUX = (-0.70247, 49.27646)           # OSM
PORT_EN_BESSIN = (-0.75266, 49.34585)   # OSM
LONGUES = (-0.69423, 49.3434)           # Longues-sur-Mer battery (OSM, wd:Q324642)
ARROMANCHES = (-0.62213, 49.33696)      # OSM
COURSEULLES = (-0.45669, 49.32989)      # OSM
OUISTREHAM = (-0.25848, 49.27612)       # OSM
PEGASUS = (-0.27419, 49.24239)          # Pegasus Bridge P625
RANVILLE = (-0.25653, 49.23234)         # OSM
MERVILLE = (-0.19639, 49.27)            # Battle of Merville Gun Battery P625
VARAVILLE = (-0.15827, 49.25339)        # OSM
TROARN = (-0.18206, 49.18194)           # OSM
CAEN = (-0.36356, 49.18134)             # OSM
CARPIQUET = (-0.44175, 49.18415)        # OSM
TILLY = (-0.62512, 49.17594)            # Tilly-sur-Seulles (OSM)
VILLERS_BOCAGE = (-0.65611, 49.08056)   # Battle of Villers-Bocage P625
CHEUX = (-0.52439, 49.16606)            # OSM; used for Operation Epsom (Wikidata point is misplaced)
VERRIERES = (-0.33338, 49.11006)        # OSM hamlet, on the ridge south of Caen
HERMANVILLE = (-0.31435, 49.28702)      # OSM
CHERBOURG = (-1.62496, 49.64253)        # OSM
BARNEVILLE = (-1.75283, 49.38153)       # Barneville-Carteret (OSM)
VALOGNES = (-1.47062, 49.50907)         # OSM
MONTEBOURG = (-1.38594, 49.4989)        # OSM
QUINEVILLE = (-1.29758, 49.51205)       # OSM
SAINT_LO = (-1.09, 49.12)               # Battle of Saint-Lô P625
MARIGNY = (-1.24242, 49.09878)          # OSM
COUTANCES = (-1.44549, 49.04779)        # OSM
AVRANCHES = (-1.35795, 48.68621)        # OSM
FALAISE = (-0.19991, 48.89647)          # OSM
# southern England (general positions of the assembly area, conjectural)
KENT = (0.9, 51.15)                     # the "First United States Army Group" of Fortitude South

# ── routes: waypoints in order of travel ─────────────────────────────────────
# Sea lanes from the assembly area off the Isle of Wight to each beach (conjectural; the sources give no tracks).
LANE_UTAH = [(-2.0, 50.45), (-1.6, 50.1), (-1.2, 49.9), (-1.0, 49.7), (-1.05, 49.52), (-1.12, 49.46)]
LANE_OMAHA = [(-1.7, 50.4), (-1.2, 50.0), (-1.0, 49.7), (-0.92, 49.45)]
LANE_GOLD = [(-0.95, 50.6), (-0.75, 50.1), (-0.65, 49.7), (-0.6, 49.42)]
LANE_JUNO = [(-0.85, 50.6), (-0.6, 50.1), (-0.5, 49.7), (-0.46, 49.42)]
LANE_SWORD = [(-0.8, 50.62), (-0.4, 50.1), (-0.35, 49.7), (-0.3, 49.4)]
# Mulberry tows (conjectural lanes)
TOW_A = [(-1.0, 50.6), (-0.95, 50.1), (-0.95, 49.6), (-0.92, 49.43)]
TOW_B = [(-0.9, 50.6), (-0.7, 50.1), (-0.65, 49.7), (-0.63, 49.39)]
# The troop-carrier stream came in from the west over the Cotentin and left over Utah Beach.
AIR_US = [(-3.0, 49.3), (-2.2, 49.35), BARNEVILLE, PICAUVILLE, SAINTE_MERE, (-1.2, 49.42), (-1.0, 49.5)]
AIR_UK = [(-0.5, 49.75), (-0.3, 49.45), (-0.27, 49.3), PEGASUS]
# Land advances (schematic lines through places the sources name)
COTENTIN_CUT = [UTAH, SAINTE_MERE, PICAUVILLE, (-1.55, 49.37), BARNEVILLE]
COTENTIN_N = [BARNEVILLE, (-1.7, 49.45), (-1.72, 49.55), (-1.65, 49.6), CHERBOURG]
PERCH = [BAYEUX, (-0.66, 49.22), TILLY, (-0.66, 49.12), VILLERS_BOCAGE]
EPSOM = [(-0.55, 49.24), CHEUX, (-0.5, 49.13)]
CHARNWOOD = [HERMANVILLE, (-0.33, 49.24), CAEN]
GOODWOOD = [RANVILLE, (-0.25, 49.19), (-0.28, 49.14), VERRIERES]
COBRA = [(-1.2, 49.13), MARIGNY, COUTANCES, (-1.45, 48.9), (-1.4, 48.78), AVRANCHES]


def _line(*segments: list) -> list:
    """Join waypoint segments (each starting where the last ended) into one route line."""
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts)


def _sea(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts, sea=True)


def _hull(*pts, km: float = 3) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── regions (schematic hulls around places the sources name) ─────────────────
DZ_101 = _hull(SAINTE_MARIE, (-1.3, 49.33), (-1.2, 49.34), (-1.27, 49.4), km=4)
DZ_82 = _hull(SAINTE_MERE, PICAUVILLE, LA_FIERE, (-1.41, 49.34), km=4)
DZ_6AB = _hull(RANVILLE, VARAVILLE, TROARN, MERVILLE, PEGASUS, km=2.5)
BEACH_UTAH = _hull((-1.18, 49.39), (-1.17, 49.45), km=1.8)
BEACH_OMAHA = _hull((-0.935, 49.375), (-0.80, 49.355), km=1.5)
BEACH_GOLD = _hull((-0.62, 49.345), (-0.51, 49.34), km=1.5)
BEACH_JUNO = _hull((-0.50, 49.335), (-0.385, 49.33), km=1.5)
BEACH_SWORD = _hull((-0.34, 49.31), (-0.25, 49.285), km=1.5)
# Holdings on the night of 6 June
HOLD_UTAH = _hull((-1.17, 49.42), SAINTE_MERE, (-1.27, 49.34), km=3)
HOLD_OMAHA = _hull((-0.935, 49.375), (-0.80, 49.355), (-0.88, 49.33), km=2)
# Gold and Juno joined: 19 km wide and 10 km deep
HOLD_GOLDJUNO = _hull((-0.64, 49.34), (-0.37, 49.33), (-0.52, 49.25), (-0.45, 49.25), km=2)
HOLD_SWORD = _hull((-0.34, 49.31), OUISTREHAM, (-0.30, 49.24), PEGASUS, RANVILLE, km=2.5)
# the continuous front on 12 June: some 97 km long and 24 km deep
LODGEMENT_12JUN = _hull((-1.17, 49.42), SAINTE_MERE, CARENTAN, ISIGNY, BAYEUX, TILLY, CARPIQUET, RANVILLE, OUISTREHAM,
                        (-0.6, 49.34), km=3)
COTENTIN_POCKET = _hull(BARNEVILLE, MONTEBOURG, QUINEVILLE, VALOGNES, CHERBOURG, (-1.3, 49.58), km=5)
BREAKOUT = _hull(SAINT_LO, MARIGNY, COUTANCES, AVRANCHES, km=7)

UK = ("United Kingdom", "Q145")
USA = ("United States", "Q30")
CANADA = ("Dominion of Canada", "Q16")
GERMANY = ("Nazi Germany", "Q7318")


def polities(uk: str | None = None, usa: str | None = None, ger: str | None = None, canada: str | None = None) -> list[dict]:
    out = [ent(*UK, role=uk, show=True), ent(*USA, role=usa), ent(*GERMANY, role=ger, show=True)]
    if canada:
        out.insert(2, ent(*CANADA, role=canada))
    return out


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    # 1 ── May – 5 June
    st.step("assembly", "Deception and the sailing", "May – 5 June 1944", """
        Planning for the landings had begun in 1943, and the months before them were given to deceiving the
        Germans about the place and the date. Operation Fortitude South invented a First United States Army
        Group under Patton in Kent and Sussex, to suggest that the blow would fall at Calais; genuine radio
        messages from the 21st Army Group were routed to Kent and broadcast from there, and Patton stayed in
        England until 6 July. Allied bombers wrecked the radar stations and the rail and road links behind the
        coast. Eisenhower's first choice of day was put off twenty-four hours by bad weather, since the tides and
        the moon allowed only a few days in each month, and he decided to go ahead on 6 June.""",
        date=when(1944, 5, end=(1944, 6, 5)), camera={"center": [-0.4, 50.4], "zoom": 6.3},
        entities=polities("Britain: the base of the assault", "American First Army", "occupied France: the Atlantic Wall")
        + [ent("Operation Overlord", "Q8641370", role="the campaign in Normandy"),
           ent("Dwight D. Eisenhower", "Q9916", role="Supreme Commander"),
           ent("Bernard Montgomery", "Q152025", role="21st Army Group"),
           ent("Bertram Ramsay", "Q710439", role="naval commander"),
           ent("Erwin Rommel", "Q14060", role="commanded the coast defences")])
    st.put("fusag", at=list(KENT))
    st.put("fleet-west", at=[-2.0, 50.45])
    st.put("fleet-east", at=[-0.9, 50.6])
    st.note(offset(KENT, east=10_000, north=-40_000), "Fortitude South: a phantom army aimed at Calais", "event")

    # 2 ── 6 June, 00:15 – dawn: the American airborne
    st.step("airborne-us", "The American paratroopers", "6 June 1944, from 00:15", """
        The invasion began in the dark with the airborne landings on both flanks. The US 82nd and 101st
        Airborne Divisions, over 13,000 men in C-47s, came in from the west across the Cotentin, with
        pathfinders going down at 00:15; they were to take the causeways behind Utah Beach and the bridges over
        the Merderet, destroy the bridges over the Douve, and seize the crossroads at Sainte-Mère-Église. Cloud
        and flak scattered the
        planes, and only one of five drop zones was marked accurately. Many men fell in flooded fields; after
        a day only a third of the force was under its own divisions' command. The scatter confused the Germans,
        and within two hours of landing the 82nd had taken Sainte-Mère-Église, the first town liberated.""",
        date=when(1944, 6, 6), camera={"center": [-1.3, 49.43], "zoom": 8.6},
        entities=polities(ger="91st Division and static units on the Cotentin")
        + [ent("American airborne landings in Normandy", "Q29009", role="82nd and 101st Airborne Divisions"),
           ent("Sainte-Mère-Église", "Q28464386", role="first town liberated")])
    st.state("air-us", active=True, line=_line(AIR_US))
    st.state("dz-101", active=True)
    st.state("dz-82", active=True)
    st.state("sainte-mere", active=True, state="captured", by="allies")
    st.put("us-101", at=offset(SAINTE_MARIE, east=-1_000, north=-3_000), move="landing", mlabel="from 01:30",
           start=[-2.4, 49.33], via=[(-1.75, 49.36)])
    conj()
    st.put("us-82", at=offset(SAINTE_MERE, east=-3_000, north=-1_500), move="landing", mlabel="from 02:30",
           start=[-2.4, 49.33], via=[(-1.75, 49.36)])
    conj()
    st.hide("fusag")
    st.hide("fleet-west")
    st.hide("fleet-east")
    st.note(offset(PICAUVILLE, east=-8_000, north=-4_000), "West of the Merderet only 4% landed on target", "event")

    # 3 ── 6 June, 00:16
    st.step("airborne-uk", "Pegasus Bridge and the Merville battery", "6 June 1944, from 00:16", """
        On the eastern flank the first Allied action of D-Day was a glider landing at 00:16 on the bridges over
        the Caen canal and the Orne, taken intact by men of the Oxfordshire and Buckinghamshire Light Infantry;
        they were later called Pegasus Bridge and Horsa Bridge. The 3rd Parachute Brigade blew the five
        bridges over the Dives. Pathfinders and many paratroopers were blown too far east. Of 600 men meant
        for the Merville battery, 160 reached the rendezvous, but Lieutenant Colonel Otway attacked anyway and
        silenced the guns for 75 casualties, finding 75 mm pieces where heavy coast guns were expected. The
        6th Airborne Division now covered the flank of Sword Beach.""",
        date=when(1944, 6, 6), camera={"center": [-0.25, 49.27], "zoom": 10.0},
        entities=polities(ger="716th Division; 21st Panzer in reserve")
        + [ent("Operation Tonga", "Q1756029", role="British 6th Airborne Division, 5–7 June"),
           ent("Pegasus Bridge", "Q594779", role="captured intact, 00:16"),
           ent("Battle of Merville Gun Battery", "Q4871715", role="guns disabled, 75 casualties")])
    st.state("air-uk", active=True, line=_line(AIR_UK))
    st.state("dz-6ab", active=True)
    st.state("pegasus", active=True, state="captured", by="allies")
    st.state("merville", active=True, state="captured", by="allies")
    st.put("uk-6ab", at=offset(RANVILLE, east=-1_500, north=2_000), move="landing", start=[-0.4, 49.5], via=[(-0.3, 49.4)],
           mlabel="gliders and paratroops")
    conj()
    st.hide("us-101")
    st.hide("us-82")
    st.note(offset(MERVILLE, east=3_000, north=3_000), "Merville battery: 75 mm guns, not heavy ones", "clash")

    # 4 ── 6 June, 05:00–06:30
    st.step("bombardment", "Bombardment and the assault fleets", "6 June 1944, midnight–06:30", """
        More than 2,200 bombers had hit the coast since midnight, though low cloud made them largely ineffective
        at Omaha.
        Minesweepers swept channels through the night, and the invasion fleet of 6,939 vessels, drawn from
        eight navies, arrived off the beaches: the Western Task Force under Kirk for the American beaches and
        the Eastern Task Force under Vian for the British and Canadian ones. Naval bombardment began at 05:45.
        At 05:10 German torpedo boats sank the Norwegian destroyer Svenner off Sword, and mines took two more
        American ships. The Americans, due ashore at 06:30, got only about forty minutes of fire.""",
        date=when(1944, 6, 6), camera={"center": [-0.8, 49.7], "zoom": 7.9},
        entities=polities("Eastern Naval Task Force", "Western Naval Task Force", "570 aircraft in Normandy and the Low Countries")
        + [ent("Normandy landings", "Q16470", role="Operation Neptune, 6 June"),
           ent("Bertram Ramsay", "Q710439", role="Allied Naval Commander")])
    st.state("lane-utah", active=True, line=_sea(LANE_UTAH))
    st.state("lane-omaha", active=True, line=_sea(LANE_OMAHA))
    st.state("lane-gold", active=True, line=_sea(LANE_GOLD))
    st.state("lane-juno", active=True, line=_sea(LANE_JUNO))
    st.state("lane-sword", active=True, line=_sea(LANE_SWORD))
    st.put("fleet-west", at=[-1.0, 49.52], move="sail", via=LANE_UTAH[1:-1], mlabel="Western Task Force: Utah and Omaha")
    conj()
    st.put("fleet-east", at=[-0.5, 49.6], move="sail", via=[(-0.7, 50.1), (-0.6, 49.8)],
           mlabel="Eastern Task Force: Gold, Juno, Sword")
    conj()
    st.note((-0.28, 49.42), "05:10: destroyer Svenner torpedoed", "death")

    # 5 ── 6 June, 06:30–noon: Utah and Pointe du Hoc
    st.step("utah", "Utah Beach and Pointe du Hoc", "6 June 1944, 06:30–noon", """
        The 8th Infantry Regiment of the US 4th Division came ashore at Utah at 06:30, pushed by the current
        about 1,800 metres south of the planned place, where there was one strongpoint, not two, and the
        bombers had hit hard. Brigadier General Theodore Roosevelt Jr. ordered everything to land there. By
        noon the main strongpoints were out and troops waded through flooded fields to meet the paratroopers;
        21,000 men landed for 197 casualties. Between Utah and Omaha, about 200 men of the 2nd Ranger Battalion
        climbed the 30-metre cliffs of Pointe du Hoc, only to find the guns gone. They found and wrecked them
        in an orchard, and held out until relieved on 8 June.""",
        date=when(1944, 6, 6), camera={"center": [-1.12, 49.4], "zoom": 9.4},
        entities=polities(usa="4th Infantry Division; Rangers", ger="919th Grenadier Regiment")
        + [ent("Utah Beach", "Q757273", role="code name, western beach"),
           ent("Pointe du Hoc", "Q284649", role="cliffs scaled by Rangers")])
    st.state("beach-utah", active=True, state="contested")
    st.state("pointe-du-hoc", active=True, state="contested")
    st.state("utah", active=True, state="contested")
    st.put("us-4th", at=offset(UTAH, east=-1_000, north=-1_800), move="landing", start=offset(UTAH, east=7_000, north=1_000), mlabel="06:30, 1,800 m south of plan")
    conj()
    st.put("rangers", at=offset(POINTE_DU_HOC, east=0, north=-300), move="landing", start=offset(POINTE_DU_HOC, east=500, north=3_500),
           mlabel="2nd Ranger Battalion")
    conj()
    st.put("g-919", at=offset(UTAH, east=-6_000, north=-3_000))
    st.hide("fleet-west")
    st.hide("uk-6ab")
    st.note(offset(POINTE_DU_HOC, east=-9_000, north=-4_000), "Pointe du Hoc: guns found in an orchard", "event")

    # 6 ── 6 June, 06:30–: Omaha
    st.step("omaha", "Omaha Beach", "6 June 1944, from 06:30", """
        Omaha was the hardest beach. The US 1st and 29th Divisions, ashore under the high cliffs, met the
        352nd Division where the planners expected a single regiment. Most of the bombing fell inland, so the
        obstacles were untouched, landing craft grounded on sandbars and men waded in to their necks. Of 32
        amphibious tanks launched far from shore, 27 sank. Casualties reached about 2,000, and by late morning
        barely 600 men were on the heights; the beachmaster halted vehicle landings at 08:30 until destroyers
        came in to fire. By noon the defenders were running low on ammunition, lanes were opening on the beach
        and the gullies were being cleared; the D-Day objectives here were not met until 9 June.""",
        date=when(1944, 6, 6), camera={"center": [-0.9, 49.4], "zoom": 10.1},
        entities=polities(usa="1st and 29th Infantry Divisions", ger="352nd Infantry Division")
        + [ent("Omaha Beach", "Q464257", role="code name, the costliest beach")])
    st.state("beach-omaha", active=True, state="contested")
    st.state("omaha", active=True, state="contested")
    st.put("us-omaha", at=offset(OMAHA, east=500, north=-300), move="landing", start=offset(OMAHA, east=-2_000, north=7_000),
           state="engaged", mlabel="~2,000 casualties")
    conj()
    st.put("g-352", at=offset(OMAHA, east=1_000, north=-3_500), state="engaged")
    st.put("fleet-west", at=offset(OMAHA, east=-2_000, north=8_000))
    st.hide("g-919")
    st.note(offset(OMAHA, east=-3_000, north=5_000), "27 of 32 amphibious tanks sank", "death")

    # 7 ── 6 June, 07:25–: Gold and Juno
    st.step("gold-juno", "Gold and Juno", "6 June 1944, 07:25–evening", """
        The British landed at Gold from 07:25, a little later than the Americans because of the tide. In high
        winds the amphibious tanks were let go near the shore. Cruisers Ajax and Argonaut silenced three of the
        four guns at Longues-sur-Mer, and the strongpoint at Le Hamel fell at 16:00 to a demolition tank.
        No. 47 Royal Marine Commando moved on Port-en-Bessin and Hampshire men took Arromanches. At Juno,
        delayed by choppy seas, Canadian infantry landed ahead of their armour, taking many casualties as they
        came ashore, and cleared Courseulles, Bernières and Saint-Aubin house by house. By dark the two beachheads had joined
        into one 19 kilometres wide and 10 deep, short of Bayeux and of Carpiquet airfield.""",
        date=when(1944, 6, 6), camera={"center": [-0.55, 49.33], "zoom": 10.0},
        entities=polities("British 50th Division at Gold", canada="3rd Canadian Division at Juno")
        + [ent("Gold Beach", "Q745883", role="British beach"), ent("Juno Beach", "Q832409", role="Canadian beach"),
           ent("Miles Dempsey", "Q540593", role="British Second Army")])
    st.state("beach-gold", active=True, state="contested")
    st.state("beach-juno", active=True, state="contested")
    st.state("gold", active=True, state="contested")
    st.state("juno", active=True, state="contested")
    st.state("longues", active=True, state="captured", by="allies")
    st.put("uk-gold", at=offset(GOLD, east=-1_000, north=-2_500), move="landing", start=offset(GOLD, east=0, north=8_000), mlabel="from 07:25")
    conj()
    st.put("ca-juno", at=offset(JUNO, east=500, north=-3_000), move="landing", start=offset(JUNO, east=0, north=8_000), mlabel="delayed by the sea")
    conj()
    st.put("fleet-east", at=offset(GOLD, east=8_000, north=8_000))
    st.hide("us-4th")
    st.hide("rangers")
    st.note(offset(LONGUES, east=-9_000, north=6_000), "Longues battery: three of four guns hit by cruisers", "clash")

    # 8 ── 6 June, 07:30–evening: Sword
    st.step("sword", "Sword Beach and the panzer counter-attack", "6 June 1944, 07:30–evening", """
        At Sword, 21 of the 25 amphibious tanks of the first wave reached the shore and the infantry of the
        British 3rd Division began to land at 07:30. The beach was mined, jammed with vehicles and swept by a
        quick-rising tide. Lord Lovat's commandos came ashore in the second wave, piped in by their piper; French troops
        under Kieffer took the casino strongpoint at Riva Bella. The Hillman
        strongpoint held until 20:15. An attempt on Caen failed, and at 16:00 the 21st Panzer Division
        counter-attacked between Sword and Juno and nearly reached the sea; it met stiff resistance from the
        3rd Division and was soon recalled. Caen was not taken.""",
        date=when(1944, 6, 6), camera={"center": [-0.32, 49.27], "zoom": 10.0},
        entities=polities("British 3rd Division at Sword", ger="21st Panzer Division")
        + [ent("Sword Beach", "Q1138519", role="British beach, easternmost")])
    st.state("beach-sword", active=True, state="contested")
    st.state("sword", active=True, state="contested")
    st.state("caen", active=True, state="held", held_by="germany")
    st.put("uk-sword", at=offset(SWORD, east=-500, north=-2_000), move="landing", start=offset(SWORD, east=500, north=8_000),
           mlabel="3rd Division, 07:30")
    conj()
    st.put("g-21pz", at=offset(CAEN, east=-1_000, north=6_000), move="attack", start=offset(CAEN, east=4_000, north=-6_000),
           via=[(-0.3, 49.24)], mlabel="16:00: counter-attack towards the sea")
    conj()
    st.hide("fleet-east")
    st.hide("us-omaha")
    st.hide("g-352")
    st.note(offset(CAEN, east=3_000, north=20_000), "Panzers stopped short of the sea", "clash")

    # 9 ── night of 6 June
    st.step("nightfall", "The first night", "6 June 1944, night", """
        By nightfall the Allies were ashore at all five beaches, with nearly 160,000 troops across the Channel in
        the first day. Utah had linked up with the paratroopers; Omaha was a thin foothold; Gold and Juno formed one
        beachhead; Sword was joined to the airborne bridgehead on the Orne. But the plan's first-day objectives
        were not met: Carentan, Saint-Lô, Bayeux and Caen were all in German hands, and only Gold and Juno were
        linked. Allied casualties were at least 10,000, 4,414 of them confirmed dead; German losses are put at
        4,000 to 9,000. Civilian casualties on D-Day and the day after are estimated at 3,000.""",
        date=when(1944, 6, 6), camera={"center": [-0.7, 49.4], "zoom": 8.4},
        entities=polities(ger="still held Carentan, Saint-Lô, Bayeux and Caen")
        + [ent("Normandy landings", "Q16470", role="five beachheads in one day"), ent("Omar Bradley", "Q207955", role="US First Army")])
    for fid in ("beach-utah", "beach-omaha", "beach-gold", "beach-juno", "beach-sword", "dz-101", "dz-82", "dz-6ab",
                "lane-utah", "lane-omaha", "lane-gold", "lane-juno", "lane-sword", "air-us", "air-uk"):
        st.state(fid, active=False)
    for fid in ("utah", "omaha", "gold", "juno", "sword"):
        st.state(fid, state="held")
    st.state("hold-utah", active=True)
    st.state("hold-omaha", active=True)
    st.state("hold-goldjuno", active=True)
    st.state("hold-sword", active=True)
    st.state("bayeux", active=True, state="held", held_by="germany")
    st.state("carentan", active=True, state="held", held_by="germany")
    st.put("g-21pz", at=offset(CAEN, east=-2_000, north=5_000), state="ready")
    st.hide("g-919")
    st.note(offset(CAEN, east=-5_000, north=12_000), "Caen still German at nightfall", "label")

    # 10 ── 7–14 June
    st.step("link-up", "Linking the beachheads", "7–14 June 1944", """
        The days after D-Day went to joining the five footholds into one front. Port-en-Bessin fell to the
        commandos on 7 June, Longues-sur-Mer's last gun surrendered the same day, and the surviving Rangers
        on Pointe du Hoc were relieved on 8 June. The Americans fought the Battle of Carentan from
        10 to 14 June, to join Utah to Omaha. By 12 June the five beachheads were continuous, a front of about
        97 kilometres, 24 deep. The plan was to hold all the ground north of the Avranches–Falaise line within
        the first three weeks.""",
        date=when(1944, 6, 7, end=(1944, 6, 14)), camera={"center": [-0.9, 49.33], "zoom": 8.7},
        entities=polities(usa="V and VII Corps", ger="352nd Division, falling back")
        + [ent("Battle of Carentan", "Q576774", role="10–14 June, joined Utah to Omaha"),
           ent("Operation Perch", "Q2643015", role="7–14 June: flanking move on Caen")])
    for fid in ("hold-utah", "hold-omaha", "hold-goldjuno", "hold-sword"):
        st.state(fid, active=False)
    st.state("lodgement-12jun", active=True)
    st.state("carentan", state="captured", held_by="allies", label="Carentan (taken 10–14 June)")
    st.state("carentan-battle", active=True)
    st.state("port-en-bessin", active=True, state="captured", by="allies", held_by="allies")
    st.put("us-101", at=offset(CARENTAN, east=1_000, north=2_500), move="advance", mlabel="Carentan, 10–14 June")
    st.put("us-omaha", at=offset(ISIGNY, east=-4_000, north=-3_000), move="advance", mlabel="Omaha troops towards Carentan")
    conj()
    st.hide("rangers")
    st.hide("us-4th")
    st.hide("us-82")
    st.hide("uk-6ab")
    st.hide("uk-gold")
    st.hide("ca-juno")
    st.hide("uk-sword")
    st.hide("g-352")
    st.note(offset(PORT_EN_BESSIN, east=-6_000, north=6_000), "7 June: Port-en-Bessin taken by 47 Commando", "capture")

    # 11 ── 7–23 June
    st.step("mulberry", "The Mulberry harbours", "From 7 June 1944, storm 19–22 June", """
        With no port in hand, the Allies had brought their own: two portable Mulberry harbours, designed in
        1942 and built in secret in under a year, of floating breakwaters, pontoons, piers and roadways,
        sheltered by old ships sunk as breakwaters. Within hours of the first landings, sections were towed
        across the Channel to Omaha (Mulberry A) and Gold (Mulberry B, at Arromanches). On 19 June a violent
        storm from the north-east struck before the pontoons of the American harbour were firmly anchored; after
        three days it was found too damaged to repair, and the Americans fell back on the open beaches. The
        British harbour at Arromanches was used for ten months and landed millions of men, four million tons
        of supplies and half a million vehicles.""",
        date=when(1944, 6, 7, end=(1944, 6, 23)), camera={"center": [-0.85, 49.6], "zoom": 8.0},
        entities=polities(uk="Mulberry B at Arromanches", usa="Mulberry A at Omaha")
        + [ent("Mulberry harbour", "Q426875", role="two portable harbours")])
    st.state("lodgement-12jun", active=False)
    st.state("tow-a", active=True, line=_sea(TOW_A))
    st.state("tow-b", active=True, line=_sea(TOW_B))
    st.state("mulberry-b", active=True, state="founded")
    st.state("mulberry-a", active=True, state="destroyed", label="Mulberry A (wrecked by the storm, 19–22 June)")
    st.put("mulberry-convoy-a", at=[-0.92, 49.42], move="sail", start=[-1.0, 50.6], via=TOW_A[1:-1], mlabel="Mulberry A to Omaha")
    conj()
    st.put("mulberry-convoy-b", at=[-0.63, 49.39], move="sail", start=[-0.9, 50.6], via=TOW_B[1:-1], mlabel="Mulberry B to Arromanches")
    conj()
    st.hide("us-omaha")
    st.hide("us-101")
    st.note((-0.9, 49.47), "19 June: storm wrecks Mulberry A", "event")

    # 12 ── 9–26 June: Cherbourg
    st.step("cherbourg", "Cutting off the Cotentin; Cherbourg", "9–26 June 1944", """
        The Americans wanted Cherbourg for a deep-water harbour. By the third day it was clear it would not fall
        quickly, so they chose to seal the peninsula first. After failures by the green 90th Division, General
        Collins gave the task to the veteran 9th, which reached the west coast on 17 June and cut Cherbourg
        off. With the 4th and 79th Divisions it then swept the peninsula in hard fighting through the hedgerows
        from 19 June, and the port was captured on 26 June. The Germans had wrecked its facilities
        so thoroughly that they were not fully working again until September.""",
        date=when(1944, 6, 9, end=(1944, 6, 26)), camera={"center": [-1.45, 49.5], "zoom": 8.9},
        entities=polities(usa="VII Corps under Collins", ger="91st Division and static divisions")
        + [ent("Battle of Cherbourg", "Q516202", role="port taken 26 June")])
    st.state("tow-a", active=False)
    st.state("tow-b", active=False)
    st.state("cotentin-pocket", active=True)
    st.state("us-cotentin", active=True, line=_line(COTENTIN_CUT, COTENTIN_N))
    st.state("cherbourg", active=True, state="captured", by="allies", held_by="allies", label="Cherbourg (taken 26 June, port wrecked)")
    st.put("us-vii", at=offset(CHERBOURG, east=-2_000, north=-5_000), move="advance", start=offset(UTAH, east=-5_000, north=-1_000),
           via=COTENTIN_CUT[1:] + COTENTIN_N[1:-1], mlabel="17 June to the west coast; 19–26 June north")
    conj()
    st.hide("g-21pz")
    st.hide("mulberry-convoy-b")
    st.hide("mulberry-convoy-a")
    st.put("g-cherbourg", at=offset(CHERBOURG, east=-1_500, north=-3_500), state="routed")
    st.note(offset(BARNEVILLE, east=-12_000, north=6_000), "17 June: 9th Division reaches the west coast", "event")

    # 13 ── 7 June – 30 June: Caen
    st.step("caen-june", "Stalemate before Caen: Perch and Epsom", "June 1944", """
        The British plan to take Caen on D-Day had failed, and the fighting against the 21st Panzer, the
        12th SS Hitlerjugend and other units hardened into stalemate. In Operation Perch (7–14 June) XXX
        Corps tried to encircle the city from the west, briefly entering Villers-Bocage, where an ambush forced
        the British to withdraw on 14 June. After storms from 17 to 23 June, Operation Epsom began on 26 June: VIII Corps
        swung out south-west of Caen to cross the Odon. It missed its goals, but the Germans lost many tanks
        committing every panzer unit they had. Rundstedt was dismissed on 1 July, replaced by Kluge.""",
        date=when(1944, 6, 12, end=(1944, 6, 30)), camera={"center": [-0.5, 49.2], "zoom": 9.2},
        entities=polities(uk="XXX and VIII Corps", ger="Panzer Group West", canada="3rd Canadian Division; Carpiquet still German")
        + [ent("Operation Perch", "Q2643015", role="7–14 June, failed to encircle Caen"),
           ent("Battle of Villers-Bocage", "Q700710", role="13 June, British ambushed"),
           ent("Operation Epsom", "Q2348027", role="26–30 June, Odon crossing"),
           ent("Gerd von Rundstedt", "Q70527", role="dismissed 1 July"), ent("Günther von Kluge", "Q57141", role="replaced him as OB West")])
    st.state("cotentin-pocket", active=False)
    st.state("villers-bocage", active=True, state="contested")
    st.state("epsom", active=True, state="contested")
    st.state("perch", active=True, line=_line(PERCH))
    st.state("epsom-line", active=True, line=_line(EPSOM))
    st.put("uk-xxx", at=offset(VILLERS_BOCAGE, east=3_000, north=3_000), move="advance", start=offset(BAYEUX, east=2_000, north=-1_000),
           via=PERCH[1:-1], mlabel="Perch, 7–14 June")
    conj()
    st.put("uk-viii", at=offset(CHEUX, east=0, north=-6_000), move="advance", start=offset(CHEUX, east=3_000, north=9_000),
           via=[CHEUX], mlabel="Epsom, 26 June")
    conj()
    st.put("g-12ss", at=offset(CAEN, east=-4_000, north=-1_000), state="engaged")
    st.hide("g-21pz")
    st.hide("us-vii")
    st.hide("g-cherbourg")
    st.note(offset(CHEUX, east=-12_000, north=-3_000), "Villers-Bocage: advance ambushed, 13 June", "clash")

    # 14 ── 8–21 July: Caen falls
    st.step("caen-july", "Caen taken: Charnwood, Atlantic and Goodwood", "8–21 July 1944", """
        The northern suburbs of Caen were bombed on the evening of 7 July and cleared as far as the Orne in
        Operation Charnwood on 8 and 9 July. Operations Atlantic and Goodwood, 18 to 21 July, took the rest of
        the city and the high ground to the south, by which time Caen was almost destroyed. The Anglo-Canadian
        attacks drew most of the German armour into the east while the Americans prepared in the west, and the
        fighting cost Germany the means to reinforce there. The First Army took Saint-Lô on 19 July; and on the
        20th Hitler survived an assassination attempt.""",
        date=when(1944, 7, 8, end=(1944, 7, 21)), camera={"center": [-0.5, 49.18], "zoom": 9.2},
        entities=polities(uk="British Second Army", ger="Panzer Group West", canada="II Canadian Corps")
        + [ent("Operation Charnwood", "Q579936", role="8–9 July, Caen north of the Orne"),
           ent("Operation Atlantic", "Q2165196", role="18–21 July, Caen south of the Orne"),
           ent("Operation Goodwood", "Q2427503", role="18–20 July, high ground south"),
           ent("Battle for Caen", "Q696823", role="June–August"),
           ent("Battle of Saint-Lô", "Q2237217", role="Saint-Lô taken 19 July")])
    st.state("villers-bocage", state=None)
    st.state("epsom", state=None)
    st.state("perch", active=False)
    st.state("epsom-line", active=False)
    st.state("caen", state="captured", held_by="allies", label="Caen (north 8–9 July; all by 21 July)")
    st.state("charnwood-line", active=True, line=_line(CHARNWOOD))
    st.state("goodwood-line", active=True, line=_line(GOODWOOD))
    st.state("saint-lo", active=True, state="captured", by="allies", held_by="allies", label="Saint-Lô (19 July)")
    st.hide("uk-xxx")
    st.put("uk-charnwood", at=offset(CAEN, east=-3_000, north=5_000), move="advance", start=offset(HERMANVILLE, east=0, north=-1_000), via=CHARNWOOD[1:-1],
           mlabel="Charnwood, 8–9 July")
    conj()
    st.hide("uk-viii")
    st.put("uk-goodwood", at=offset(VERRIERES, east=-2_000, north=2_000), move="advance", start=offset(RANVILLE, east=0, north=1_000), via=GOODWOOD[1:-1],
           mlabel="Goodwood, 18–20 July")
    conj()
    st.hide("g-12ss")
    st.note(offset(CAEN, east=-2_000, north=-9_000), "20 July: Hitler survives the bomb plot", "event")

    # 15 ── 25–31 July: Cobra
    st.step("cobra", "Operation Cobra: the breakout", "25–31 July 1944", """
        Seven weeks after D-Day the First US Army struck. Cobra opened on 25 July with a huge bombardment from
        the air that killed some of the Americans too, among them Lieutenant General McNair. Progress was
        slow on the first day. But the German armour was fixed around Caen, there were no second lines, and
        once the crust broke resistance crumbled. By 27 July the organised defence was largely overcome and VII
        and VIII Corps were isolating the Cotentin. VIII Corps, advancing south along the coast, seized Avranches,
        and by 31 July XIX Corps had thrown back the last German counter-attacks. The First Army was now free of
        the bocage, and Patton's Third Army was activated on 1 August.""",
        date=when(1944, 7, 25, end=(1944, 7, 31)), camera={"center": [-1.0, 48.95], "zoom": 8.3},
        entities=polities(usa="First Army under Bradley", ger="German forces west of Saint-Lô")
        + [ent("Operation Cobra", "Q700674", role="US breakout, from 25 July"),
           ent("Omar Bradley", "Q207955", role="First Army"),
           ent("Operation Overlord", "Q8641370", role="Allied victory in Normandy")])
    st.state("charnwood-line", active=False)
    st.state("goodwood-line", active=False)
    st.state("breakout", active=True)
    st.state("cobra-line", active=True, line=_line(COBRA))
    st.state("avranches", active=True, state="captured", by="allies", held_by="allies", label="Avranches (by 31 July)")
    st.put("us-first", at=offset(AVRANCHES, east=0, north=6_000), move="advance", start=offset(SAINT_LO, east=-5_000, north=4_000), via=COBRA[1:-1],
           mlabel="Cobra: 25–31 July")
    conj()
    st.put("g-seventh", at=offset(MARIGNY, east=3_000, north=-1_000), state="routed")
    st.hide("uk-xxx")
    st.hide("uk-goodwood")
    st.hide("g-12ss")
    st.note(offset(SAINT_LO, east=6_000, north=-6_000), "25 July: bombers strike, some bombs fall on US troops", "event")

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "side": side, "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str, qid: str | None, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("sainte-mere", SAINTE_MERE, "Sainte-Mère-Église", "germany", "Sainte-Mère-Église", "Q28464386"),
        city("carentan", CARENTAN, "Carentan", "germany", "Carentan"),
        city("bayeux", BAYEUX, "Bayeux", "germany", "Bayeux"),
        city("caen", CAEN, "Caen", "germany", "Caen"),
        city("cherbourg", CHERBOURG, "Cherbourg", "germany", "Cherbourg"),
        city("saint-lo", SAINT_LO, "Saint-Lô", "germany", "Saint-Lô"),
        city("avranches", AVRANCHES, "Avranches", "germany", "Avranches"),
        {"id": "port-en-bessin", "kind": "port", "label": "Port-en-Bessin", "at": list(PORT_EN_BESSIN), "side": "germany",
         "entity": ent("Port-en-Bessin"), "active": False},
        {"id": "mulberry-b", "kind": "port", "label": "Mulberry B, Arromanches", "at": list(ARROMANCHES), "side": "allies",
         "entity": ent("Mulberry harbour", "Q426875"), "active": False},
        {"id": "mulberry-a", "kind": "port", "label": "Mulberry A, Omaha", "at": [-0.92, 49.385], "side": "allies",
         "active": False, "conjectural": True},
        site("utah", UTAH, "Utah Beach", "Utah Beach", "Q757273"),
        site("omaha", OMAHA, "Omaha Beach", "Omaha Beach", "Q464257"),
        site("gold", GOLD, "Gold Beach", "Gold Beach", "Q745883"),
        site("juno", JUNO, "Juno Beach", "Juno Beach", "Q832409"),
        site("sword", SWORD, "Sword Beach", "Sword Beach", "Q1138519"),
        site("pointe-du-hoc", POINTE_DU_HOC, "Pointe du Hoc", "Pointe du Hoc", "Q284649"),
        site("pegasus", PEGASUS, "Pegasus Bridge", "Pegasus Bridge", "Q594779"),
        site("merville", MERVILLE, "Merville battery", "Battle of Merville Gun Battery", "Q4871715"),
        site("longues", LONGUES, "Longues-sur-Mer battery", "Longues-sur-Mer battery", None),
        site("carentan-battle", CARENTAN, "Carentan, 10–14 June", "Battle of Carentan", "Q576774"),
        site("villers-bocage", VILLERS_BOCAGE, "Villers-Bocage, 13 June", "Battle of Villers-Bocage", "Q700710"),
        site("epsom", CHEUX, "Epsom, 26–30 June (site approximate)", "Operation Epsom", "Q2348027", conjectural=True),
        region("dz-101", "affected", "101st Airborne drop zones (approximate)", "allies", DZ_101),
        region("dz-82", "affected", "82nd Airborne drop zones (approximate)", "allies", DZ_82),
        region("dz-6ab", "affected", "British 6th Airborne landing zones", "allies", DZ_6AB),
        region("beach-utah", "front", "Utah", "allies", BEACH_UTAH),
        region("beach-omaha", "front", "Omaha", "allies", BEACH_OMAHA),
        region("beach-gold", "front", "Gold", "allies", BEACH_GOLD),
        region("beach-juno", "front", "Juno", "allies", BEACH_JUNO),
        region("beach-sword", "front", "Sword", "allies", BEACH_SWORD),
        region("hold-utah", "extent", "Utah beachhead, night of 6 June", "allies", HOLD_UTAH),
        region("hold-omaha", "extent", "Omaha foothold, night of 6 June", "allies", HOLD_OMAHA),
        region("hold-goldjuno", "extent", "Gold and Juno beachhead: 19 by 10 km", "allies", HOLD_GOLDJUNO),
        region("hold-sword", "extent", "Sword and the Orne bridgehead", "allies", HOLD_SWORD),
        region("lodgement-12jun", "extent", "Linked front, 12 June (about 97 by 24 km)", "allies", LODGEMENT_12JUN),
        region("cotentin-pocket", "front", "Cherbourg pocket", "germany", COTENTIN_POCKET),
        region("breakout", "spread", "The Cobra breakout area", "allies", BREAKOUT),
        march("lane-utah", "Lane to Utah", "allies", _sea(LANE_UTAH), kind="voyage"),
        march("lane-omaha", "Lane to Omaha", "allies", _sea(LANE_OMAHA), kind="voyage"),
        march("lane-gold", "Lane to Gold", "allies", _sea(LANE_GOLD), kind="voyage"),
        march("lane-juno", "Lane to Juno", "allies", _sea(LANE_JUNO), kind="voyage"),
        march("lane-sword", "Lane to Sword", "allies", _sea(LANE_SWORD), kind="voyage"),
        march("air-us", "US troop-carrier stream", "allies", _line(AIR_US)),
        march("air-uk", "British glider and paratroop approach", "allies", _line(AIR_UK)),
        march("tow-a", "Tow of Mulberry A", "allies", _sea(TOW_A), kind="voyage"),
        march("tow-b", "Tow of Mulberry B", "allies", _sea(TOW_B), kind="voyage"),
        march("us-cotentin", "VII Corps across and up the Cotentin", "allies", _line(COTENTIN_CUT, COTENTIN_N)),
        march("perch", "Operation Perch", "allies", _line(PERCH)),
        march("epsom-line", "Operation Epsom", "allies", _line(EPSOM)),
        march("charnwood-line", "Operation Charnwood", "allies", _line(CHARNWOOD)),
        march("goodwood-line", "Operation Goodwood", "allies", _line(GOODWOOD)),
        march("cobra-line", "Operation Cobra", "allies", _line(COBRA)),
    ]

    return st.doc(
        schema=3,
        slug="normandy-landings",
        kind="campaign",
        entity={"name": "Normandy landings", "wikidata": "Q16470"},
        title="D-Day and the Normandy lodgement, June–July 1944",
        date_label="6 June – 31 July 1944",
        year=1944,
        period={"start": {"year": 1944, "month": 5}, "end": {"year": 1944, "month": 7, "day": 31}},
        camera={"center": [-0.9, 49.6], "zoom": 7.6},
        intro=(
            "The Normandy landings of 6 June 1944 were the largest seaborne invasion in history. Under Eisenhower, "
            "Montgomery and Admiral Ramsay, nearly 5,000 landing and assault craft crossed the Channel to open the "
            "liberation of France and a second front against Germany. After a night of airborne drops on both flanks "
            "and a naval and air bombardment, American, British and Canadian troops landed on five beaches, Utah, "
            "Omaha, Gold, Juno and Sword, and took Pointe du Hoc in between. The account follows the day beach by beach, "
            "then the seven weeks of fighting that turned the footholds into a lodgement: the link-up of the beachheads, "
            "the Mulberry harbours, the capture of Cherbourg, the long struggle for Caen and the American breakout "
            "of Operation Cobra. Routes, drop zones and the shaded areas are reconstructions."
        ),
        outcome="Allied victory: five beachheads on the first day, joined by 12 June. Cherbourg fell on 26 June and Caen on 21 July, and Cobra broke through the German line and reached Avranches by 31 July.",
        uncertainty=(
            "The sea lanes, the fleet's assembly areas, the air corridors and the tows of the Mulberry harbours are "
            "schematic: times and places are recorded, but not tracks. The drop zones are hulls around named villages, "
            "not the zones themselves, since many paratroopers landed far from them. The beach strips are schematic; "
            "the Gold–Juno beachhead on the night of D-Day (19 by 10 km) and the 12 June front (about 97 by 24 km) "
            "are approximated around named places. The advances to Cherbourg, Villers-Bocage, Epsom, Charnwood, "
            "Goodwood and Cobra are straight lines through named towns. The recorded point for Operation Epsom lies "
            "near Sword Beach, so the site is moved to Cheux. Dates for the June storm vary: it struck on 19 June and "
            "abated three days later in two accounts, while a third gives storms from 17 to 23 June, which delayed "
            "Operation Epsom. Operation Perch is dated 7 to 14 June in one account and 10 to 14 June in another. "
            "After Villers-Bocage the British fell back to Tilly-sur-Seulles by one account and towards Caumont by "
            "another. Counts of the men landed at Arromanches differ: over two million in one, almost three million "
            "in another. Casualties are minimum figures and the German estimate is a wide range."
        ),
        legend=[
            {"swatch": "#1d4ed8", "label": "Allied route or advance (reconstructed)", "style": "line"},
            {"swatch": "#1d4ed8", "label": "Allied-held area (schematic)", "style": "fill"},
            {"swatch": "#4b5563", "label": "German-held ground", "style": "fill"},
        ],
        sources=[
            {"title": "Normandy landings — Wikipedia", "url": "https://en.wikipedia.org/wiki/Normandy_landings", "kind": "web"},
            {"title": "Operation Overlord — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Overlord", "kind": "web"},
            {"title": "Mulberry harbours — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mulberry_harbours", "kind": "web"},
            {"title": "Battle for Caen — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_for_Caen", "kind": "web"},
            {"title": "Battle of Cherbourg — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Cherbourg", "kind": "web"},
            {"title": "Operation Cobra — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Cobra", "kind": "web"},
        ],
        sides=[
            {"id": "allies", "name": "Allies", "color": "#1d4ed8", "polity": {"name": "United Kingdom", "wikidata": "Q145"},
             "commanders": [{"name": "Dwight D. Eisenhower", "wikidata": "Q9916", "role": "Supreme Commander"},
                            {"name": "Bernard Montgomery", "wikidata": "Q152025", "role": "21st Army Group"},
                            {"name": "Omar Bradley", "wikidata": "Q207955", "role": "US First Army"},
                            {"name": "Miles Dempsey", "wikidata": "Q540593", "role": "British Second Army"},
                            {"name": "Bertram Ramsay", "wikidata": "Q710439", "role": "naval commander"}],
             "strength": "156,115 landed on 6 June; ~5,000 landing craft", "losses": "10,000+ on D-Day, 4,414 confirmed dead"},
            {"id": "germany", "name": "Germany", "color": "#4b5563", "polity": {"name": "Nazi Germany", "wikidata": "Q7318"},
             "commanders": [{"name": "Gerd von Rundstedt", "wikidata": "Q70527", "role": "OB West; dismissed 1 July"},
                            {"name": "Erwin Rommel", "wikidata": "Q14060", "role": "Army Group B"},
                            {"name": "Günther von Kluge", "wikidata": "Q57141", "role": "OB West from 1 July"}],
             "strength": "50,350+ on 6 June; 170 coastal artillery guns", "losses": "4,000–9,000 on D-Day"},
        ],
        units=[
            {"id": "fusag", "side": "allies", "kind": "group", "label": "Phantom First US Army Group"},
            {"id": "fleet-west", "side": "allies", "kind": "fleet", "label": "Western Naval Task Force"},
            {"id": "fleet-east", "side": "allies", "kind": "fleet", "label": "Eastern Naval Task Force"},
            {"id": "us-101", "side": "allies", "kind": "army", "label": "101st Airborne Division"},
            {"id": "us-82", "side": "allies", "kind": "army", "label": "82nd Airborne Division"},
            {"id": "uk-6ab", "side": "allies", "kind": "army", "label": "British 6th Airborne Division"},
            {"id": "us-4th", "side": "allies", "kind": "army", "label": "US 4th Infantry Division"},
            {"id": "rangers", "side": "allies", "kind": "group", "label": "2nd Ranger Battalion"},
            {"id": "us-omaha", "side": "allies", "kind": "army", "label": "US 1st and 29th Divisions"},
            {"id": "uk-gold", "side": "allies", "kind": "army", "label": "British landing force, Gold"},
            {"id": "ca-juno", "side": "allies", "kind": "army", "label": "Canadian landing force, Juno"},
            {"id": "uk-sword", "side": "allies", "kind": "army", "label": "British 3rd Division, Sword"},
            {"id": "mulberry-convoy-a", "side": "allies", "kind": "fleet", "label": "Mulberry A tow"},
            {"id": "mulberry-convoy-b", "side": "allies", "kind": "fleet", "label": "Mulberry B tow"},
            {"id": "us-vii", "side": "allies", "kind": "army", "label": "US VII Corps"},
            {"id": "uk-xxx", "side": "allies", "kind": "army", "label": "British XXX Corps"},
            {"id": "uk-charnwood", "side": "allies", "kind": "army", "label": "British and Canadian I Corps, Charnwood"},
            {"id": "uk-viii", "side": "allies", "kind": "army", "label": "British VIII Corps"},
            {"id": "uk-goodwood", "side": "allies", "kind": "army", "label": "British armour, Goodwood"},
            {"id": "us-first", "side": "allies", "kind": "army", "label": "US First Army"},
            {"id": "g-919", "side": "germany", "kind": "army", "label": "919th Grenadier Regiment"},
            {"id": "g-352", "side": "germany", "kind": "army", "label": "352nd Infantry Division"},
            {"id": "g-21pz", "side": "germany", "kind": "army", "label": "21st Panzer Division"},
            {"id": "g-12ss", "side": "germany", "kind": "army", "label": "12th SS Panzer Division"},
            {"id": "g-cherbourg", "side": "germany", "kind": "army", "label": "Cherbourg garrison"},
            {"id": "g-seventh", "side": "germany", "kind": "army", "label": "German forces west of Saint-Lô"},
        ],
        features=features,
    )
