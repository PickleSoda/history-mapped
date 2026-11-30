"""Battle of Jutland, 31 May-1 June 1916 — map story builder (schema 3, campaign).
Sources: Wikipedia, Battle of Jutland (Q156554), read through `brief` and `research`
(planning, contact, run to the south, deployment, crossing the T, death ride, night action).
Anchors: Wilhelmshaven, Scapa Flow, Rosyth from OSM/Wikidata points; the battle area (P625 5.9E 56.7N);
the wreck sites of Indefatigable, Queen Mary, Defence, Invincible, Pommern and Hampshire and the Horns Rev
reef from their Wikidata P625 points. Reconstructed: every ship position and track, threaded through the
wreck sites and the article's times, bearings and distances (Beatty 260 mi east of Britain at 14:00, the
lines 14 km apart at 15:48, Scheer 46 mi south-east of Hipper at 15:45 and 12 mi from Beatty at 16:40,
the German fleet crossing astern of the British at night), and the battle-area region."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import city, conj, hull, march, region, sea_chain, site

SCAPA = (-3.076, 58.895)
ROSYTH = (-3.42, 56.03)
WILHELMSHAVEN = (8.106, 53.529)
HELI_W = (7.7, 54.2)          # passing west of Heligoland, as the article has it
HORNS_REEF = (7.906, 55.53)   # Horns Rev, Wikidata P625
HORNS = (7.5, 55.5)           # the fleet's point, seaward of the reef
JADE = (8.0, 53.75)
# Wreck sites, Wikidata P625 (approximate; Queen Mary's is given only to 0.1 degree)
INDEF = (5.65, 56.85)
QMARY = (5.9, 56.7)
DEFENCE = (5.83, 56.967)
INVINCIBLE = (6.121, 57.044)
POMMERN = (6.616, 55.737)
HAMPSHIRE = (-3.396, 59.117)

UK = ("United Kingdom of Great Britain and Ireland", "Q174193")
DE = ("German Empire", "Q43287")
GFLT = ("Grand Fleet", "Q644266")
HSF = ("High Seas Fleet", "Q275599")

# Reconstructed tracks, one list per unit, point by point
# GF: Scapa, out, 14:00, 18:00, 18:15 deployment, 20:35, 21:00-22:00 (crossed later by Scheer), 03:10
GF = [SCAPA, (0.5, 58.2), (3.9, 57.55), (5.45, 57.3), (5.75, 57.15), (5.97, 56.68), (5.9, 56.2), (6.15, 55.4)]
# BCF: Rosyth, out, 14:00 (260 mi east), 15:48, 16:40 turn north (through both wrecks), 18:00, 18:15-18:30, 03:10
BCF = [ROSYTH, (0.0, 56.3), (4.2, 56.7), (5.55, 56.92), (6.0, 56.63), (5.95, 57.02), (6.2, 57.1), (5.75, 55.45)]
# HSF: Wilhelmshaven, west of Heligoland, west of Horns Reef, 14:00, 16:40, 18:30, 20:35, Pommern 03:10, Horns Reef
HSF_T = [WILHELMSHAVEN, HELI_W, (6.9, 55.3), (6.45, 55.95), (6.18, 56.52), (6.02, 56.86), (5.5, 56.72), POMMERN, HORNS]
SHG = [WILHELMSHAVEN, HELI_W, (6.6, 55.55), (6.0, 56.6), (5.68, 57.0), (6.22, 56.68), (6.05, 56.97), (6.75, 55.68), HORNS]


def _p(pts, a, b=None):
    """Track from index a to b (inclusive)."""
    return pts[a:(b + 1) if b is not None else None]


def build() -> dict:
    st = Story()
    gf_ent = ent(*GFLT, role="Jellicoe's battle fleet", show=False)

    # 1 ── plan
    st.step("plan", "Scheer's trap", "May 1916", """Vice-Admiral Reinhard Scheer took over the High Seas Fleet in January 1916 and wanted to use it offensively. Outnumbered in dreadnoughts, sixteen to twenty-eight, he meant to tempt part of the British fleet into a fight on German terms. Franz Hipper's battlecruisers would act as bait, and submarines waiting in the Pentland Firth off Scapa Flow and off the Firth of Forth would thin the pursuers before the main German body struck. Condenser trouble in a battleship squadron, the slow repair of the battlecruiser Seydlitz and winds too strong for the Zeppelins delayed the sortie from 17 May to 31 May, and the planned raid on Sunderland became a sweep towards the Skagerrak.""",
            date=when(1916, 5, end=(1916, 5, 30)), camera={"center": [2.0, 56.8], "zoom": 4.4},
            entities=[ent(*DE, role="Scheer's navy", show=True), ent(*UK, role="blockading power", show=True),
                      ent("Reinhard Scheer", "Q57612", role="commanded the High Seas Fleet"),
                      ent("Franz von Hipper", "Q57587", role="led the scouting battlecruisers")])
    st.state("scapa", active=True)
    st.state("rosyth", active=True)
    st.state("wilhelmshaven", active=True)
    st.put("gf", start=list(SCAPA), at=list(SCAPA))
    st.put("bcf", start=[ROSYTH[0] + 0.15, ROSYTH[1]], at=[ROSYTH[0] + 0.15, ROSYTH[1]])
    st.put("bs5", start=[ROSYTH[0] + 0.3, ROSYTH[1] - 0.05], at=[ROSYTH[0] + 0.3, ROSYTH[1] - 0.05])
    st.put("hsf", start=list(WILHELMSHAVEN), at=list(WILHELMSHAVEN))
    st.put("shg", start=[WILHELMSHAVEN[0] + 0.1, WILHELMSHAVEN[1] + 0.12], at=[WILHELMSHAVEN[0] + 0.1, WILHELMSHAVEN[1] + 0.12])

    # 2 ── sortie
    st.step("sortie", "Both fleets put to sea", "30-31 May 1916", """Room 40, the Admiralty's codebreakers, read enough German signals for Jellicoe to be warned that the High Seas Fleet seemed ready to sail, so the Grand Fleet left Scapa Flow at 22:30 on 30 May and Beatty's battlecruisers left the Firth of Forth at about the same time. Hipper left the Jade at 01:00 on 31 May and Scheer followed at 02:30. A misread query about Scheer's call sign then told Jellicoe that the German fleet was still in port. At about 14:00 Beatty reached the end of his patrol line, 260 miles east of Britain, with Jellicoe to the north and Scheer some 50 miles behind Hipper.""",
            date=when(1916, 5, 30, end=(1916, 5, 31)), camera={"center": [3.5, 56.6], "zoom": 4.6},
            entities=[ent(*GFLT, role="sailed from Scapa Flow", show=False), ent(*HSF, role="sailed from the Jade", show=False),
                      ent("Room 40", "Q1141109", role="British codebreakers"),
                      ent("John Jellicoe", "Q335028", role="commanded the Grand Fleet"),
                      ent("David Beatty", "Q335013", role="commanded the battlecruisers")])
    st.state("gf-route", active=True, line=sea_chain(_p(GF, 0, 2)))
    st.state("bcf-route", active=True, line=sea_chain(_p(BCF, 0, 2)))
    st.state("hsf-route", active=True, line=sea_chain(_p(HSF_T, 0, 3)))
    st.put("gf", start=list(SCAPA), at=list(GF[2]), move="sail", via=[list(p) for p in GF[1:2]])
    st.put("bcf", start=[ROSYTH[0] + 0.15, ROSYTH[1]], at=list(BCF[2]), move="sail", via=[list(p) for p in BCF[1:2]])
    st.put("bs5", start=[ROSYTH[0] + 0.3, ROSYTH[1] - 0.05], at=[4.1, 56.75], move="sail", via=[[0.0, 56.35]])
    st.put("hsf", start=list(WILHELMSHAVEN), at=list(HSF_T[3]), move="sail", via=[list(p) for p in HSF_T[1:3]])
    st.put("shg", start=[WILHELMSHAVEN[0] + 0.1, WILHELMSHAVEN[1] + 0.12], at=list(SHG[3]), move="sail", via=[list(p) for p in SHG[1:3]])
    conj(st)

    # 3 ── contact
    st.step("contact", "Contact off the Danish steamer", "31 May, 14:20-15:45", """Beatty turned north towards Jellicoe at about 14:00. Minutes later British light cruisers, sent to look at a stopped Danish steamer, found German torpedo boats on the same errand, and the first shots were fired at 14:28. A seaplane from Engadine made the first scouting flight from a ship in a naval battle. Beatty's signal to turn south-east did not reach Evan-Thomas's four fast battleships, which fell about ten miles behind. At 15:22 Hipper sighted Beatty and, at 15:45, turned south-east to draw the British on to Scheer, some forty nautical miles away.""",
            date=when(1916, 5, 31), camera={"center": [5.3, 56.8], "zoom": 5.6},
            entities=[ent(*HSF, role="Scheer's main body", show=False), ent("Franz von Hipper", "Q57587", role="turned to lure Beatty")])
    st.state("gf-route", line=sea_chain(_p(GF, 0, 2)))
    st.state("zone", active=True)
    st.put("bcf", at=list(BCF[3]), move="sail")
    st.put("bs5", at=[5.33, 57.01], move="sail")
    st.put("shg", at=list(SHG[4]), move="sail")
    st.put("hsf", at=[6.2, 56.38], move="sail")
    st.put("gf", at=[4.6, 57.45], move="sail")
    conj(st)
    st.note([5.25, 56.7], "First shots, 14:28", "clash")

    # 4 ── run to the south
    st.step("run-south", "The run to the south", "31 May, 15:48-16:40", """At 15:48 the battlecruisers opened fire on a roughly parallel course at about fourteen kilometres. Visibility favoured the Germans, whose rangefinding was better, and they scored first. At 16:02 Indefatigable blew up with two survivors from 1,019 men, and at about 16:26 Queen Mary was torn apart, with nine survivors from 1,275. Barham and the 5th Battle Squadron came into range from 16:08 and hit Hipper's ships. At about 16:30 the light cruiser Southampton sighted Scheer's battleships, the first news that they were at sea, and at 16:40, seeing them himself, Beatty turned north.""",
            date=when(1916, 5, 31), camera={"center": [5.9, 56.75], "zoom": 6.0},
            entities=[ent("David Beatty", "Q335013", role="chased Hipper south"),
                      ent("5th Battle Squadron", "Q4641249", role="four Queen Elizabeth-class battleships")])
    st.put("bcf", at=list(BCF[4]), move="sail")
    st.put("bs5", at=[5.85, 56.74], move="sail")
    st.put("shg", at=list(SHG[5]), move="sail")
    st.put("hsf", at=list(HSF_T[4]), move="sail")
    st.put("gf", at=[5.0, 57.4], move="sail")
    conj(st)
    st.state("hsf-route", line=sea_chain(_p(HSF_T, 0, 4)))
    st.state("bcf-route", line=sea_chain(_p(BCF, 0, 4)))
    st.state("indef", active=True, state="destroyed")
    st.state("qmary", active=True, state="destroyed")

    # 5 ── run to the north
    st.step("run-north", "The run to the north", "31 May, 16:40-18:00", """Beatty swung north, and the 5th Battle Squadron, passing him on the opposite course before it turned, became his rearguard, under fire from Hipper's battlecruisers and Scheer's leading battleships. The roles reversed: now Beatty drew the Germans towards Jellicoe, whose fleet was steaming south-east in six columns of four ships. At 17:33 the armoured cruiser Black Prince, on the flank of Jellicoe's force, sighted Falmouth, the first visual link between the converging British forces. Jellicoe asked Beatty twice for the German position and got no answer until 18:14, which left him to decide how to deploy with little information.""",
            date=when(1916, 5, 31), camera={"center": [5.8, 57.0], "zoom": 5.8},
            entities=[ent("John Jellicoe", "Q335028", role="needed Scheer's position"),
                      ent(*GFLT, role="steaming south-east", show=False)])
    st.put("bcf", at=list(BCF[5]), move="sail")
    st.put("bs5", at=[5.85, 56.92], move="sail")
    st.put("shg", at=[6.1, 56.9], move="sail")
    st.put("hsf", at=[6.15, 56.75], move="sail")
    st.put("gf", at=list(GF[3]), move="sail", via=[[5.2, 57.38]])
    conj(st)
    st.state("gf-route", line=sea_chain(_p(GF, 0, 3)))
    st.state("bcf-route", line=sea_chain(_p(BCF, 0, 5)))

    # 6 ── deployment
    st.step("deployment", "Jellicoe deploys", "31 May, 18:15", """Jellicoe had to form his cruising columns into a single battle line on either the westernmost or the easternmost column. Going west would bring him nearer Scheer but risked meeting the Germans before the manoeuvre was done. Going east took him away from Scheer but might let him cross Scheer's T, with the Germans silhouetted against the setting sun and his own ships hard to see against the darker sky to the north and east. At 18:15 he ordered deployment to the east. It took about twenty minutes, while Beatty's battlecruisers crossed ahead of the British van to join Hood's three battlecruisers.""",
            date=when(1916, 5, 31), camera={"center": [5.95, 57.0], "zoom": 6.2},
            entities=[ent("John Jellicoe", "Q335028", role="ordered the deployment"), ent(*GFLT, role="deployed into line", show=False)])
    st.put("gf", at=list(GF[4]), move="sail")
    st.put("bcf", at=list(BCF[6]), move="sail")
    st.put("bs5", at=[5.8, 57.0], move="sail")
    st.put("shg", at=[6.08, 56.93], move="sail")
    st.put("hsf", at=[6.05, 56.78], move="sail")
    conj(st)
    st.state("gf-route", line=sea_chain(_p(GF, 0, 4)))
    st.state("bcf-route", line=sea_chain(_p(BCF, 0, 6)))

    # 7 ── windy corner, crossing the T
    st.step("crossing-t", "Windy Corner and the crossing of the T", "31 May, 18:19-18:35", """Where the British forces merged, light cruisers and destroyers crossed each other's courses in what became known as Windy Corner. The armoured cruiser Defence, closing on the crippled Wiesbaden, blundered into German fire and blew up with all 903 hands. Warspite, her steering jammed, circled under fire and took thirteen hits, drawing the German guns away from the damaged Warrior. At 18:30 Invincible, flagship of Rear-Admiral Hood, was sunk by Lutzow and Derfflinger in about ninety seconds, with six survivors. The same minutes found Scheer facing the whole British line, and at 18:33 he ordered a 180-degree turn away.""",
            date=when(1916, 5, 31), camera={"center": [6.0, 57.0], "zoom": 6.4},
            entities=[ent("Reinhard Scheer", "Q57612", role="ordered the battle turn"), ent(*HSF, role="turned away under fire", show=False)])
    st.put("hsf", at=list(HSF_T[5]), move="sail")
    st.put("shg", at=list(SHG[6]), move="sail")
    st.put("gf", at=[5.98, 57.06], move="sail")
    st.put("bcf", at=[6.35, 57.05], move="sail")
    st.state("defence", active=True, state="destroyed")
    st.state("invincible", active=True, state="destroyed")
    conj(st)

    # 8 ── death ride
    st.step("death-ride", "The second turn and the death ride", "31 May, 19:05-20:35", """Scheer came back eastward and at about 19:15 found himself crossed again, this time under tighter fire. He turned away once more, sending his destroyers to attack and ordering the four remaining battlecruisers, with Hipper still on a torpedo boat, to charge at the British line. In this death ride every battlecruiser but Moltke was hit; from 19:05 to 19:30 the Germans took 37 heavy hits and gave two. Jellicoe turned his fleet away from the torpedo attacks, which cost him range and time, and the last capital-ship exchanges came after sunset, about 20:19 to 20:35.""",
            date=when(1916, 5, 31), camera={"center": [5.8, 56.8], "zoom": 6.0},
            entities=[ent("Franz von Hipper", "Q57587", role="absent in a torpedo boat"), ent(*HSF, role="broke off behind smoke", show=False)])
    st.put("hsf", at=list(HSF_T[6]), move="sail", via=[[5.65, 56.85], [5.85, 56.8]])
    st.put("shg", at=[5.6, 56.66], move="sail")
    st.put("gf", at=list(GF[5]), move="sail")
    st.put("bs5", at=[5.9, 56.75], move="sail")
    st.put("bcf", at=[5.75, 56.55], move="sail")
    conj(st)
    st.state("hsf-route", line=sea_chain(_p(HSF_T, 0, 6)))
    st.state("gf-route", line=sea_chain(_p(GF, 0, 5)))

    # 9 ── night
    st.step("night", "The night action", "31 May, 21:00 - 1 June, 03:10", """Doubting his fleet's night fighting, Jellicoe at 21:00 steered south to bar Scheer's route home and wait for daylight. Scheer instead crossed behind the British fleet and made for Horns Reef. At 22:23 the light cruiser Frauenlob, torpedoed by Southampton, went down. From 23:20 British destroyers attacked in a series of chaotic clashes at very short range and lost five of their number, but torpedoed the light cruiser Rostock and the pre-dreadnought Pommern, which blew up with all 839 men at 03:10. Most contacts were never reported to Jellicoe, who took the gunfire astern for destroyer skirmishes.""",
            date=when(1916, 5, 31, end=(1916, 6, 1)), camera={"center": [6.1, 56.05], "zoom": 5.9},
            entities=[ent("John Jellicoe", "Q335028", role="held south, avoided a night fight"), ent(*HSF, role="slipped astern of the Grand Fleet", show=False)])
    st.put("hsf", at=list(HSF_T[7]), move="sail", via=[[5.9, 56.35]])
    st.put("shg", at=list(SHG[7]), move="sail", via=[[5.95, 56.4]])
    st.put("gf", at=list(GF[7]), move="sail", via=[list(GF[6])])
    st.put("bcf", at=list(BCF[7]), move="sail", via=[[5.65, 56.2]])
    st.put("bs5", at=[6.1, 55.6], move="sail", via=[[5.85, 56.3]])
    conj(st)
    st.state("pommern", active=True, state="destroyed")
    st.state("hsf-route", line=sea_chain(_p(HSF_T, 0, 7)))
    st.state("gf-route", line=sea_chain(_p(GF, 0, 7)))

    # 10 ── dawn
    st.step("dawn", "Dawn at Horns Reef", "1 June, 04:15-05:20", """By dawn Scheer's fleet had passed astern of the British and was heading home by way of Horns Reef, off the Danish coast. Jellicoe learned where Scheer was only at 04:15, when the German fleet was too far away to catch, and it was clear that the battle could not be resumed. The badly hit Lutzow had been sunk by a German torpedo at 01:45 after her crew of 1,150 was taken off, and the cruiser Elbing, rammed by mistake by the dreadnought Posen in the night, had been abandoned. At 05:20 the battleship Ostfriesland struck a British mine but reached port.""",
            date=when(1916, 6, 1), camera={"center": [6.7, 55.65], "zoom": 5.9},
            entities=[ent(*HSF, role="headed home by Horns Reef", show=False), ent(*GFLT, role="too far off to catch Scheer", show=False)])
    st.put("gf", at=list(GF[7]))
    st.put("bcf", at=list(BCF[7]))
    st.put("hsf", at=list(HORNS), move="sail")
    st.put("shg", at=[7.45, 55.42], move="sail")
    conj(st)
    st.state("hsf-route", line=sea_chain(_p(HSF_T, 0, 8)))
    st.state("horns", active=True)

    # 11 ── home
    st.step("home", "Both fleets go home", "1-2 June 1916", """The German ships made their way home; Seydlitz, very nearly sinking, ran aground on the evening of 1 June and did not anchor until 07:30 on 2 June. The British ships returned to port, while the sinking armoured cruiser Warrior, towed through the night by Engadine, was abandoned at 08:25 on 1 June. At midday on 2 June Germany announced a victory, withholding the loss of Lutzow, Elbing and Rostock; the Admiralty's bare statement of losses followed at 19:00, and the next day British newspapers reported a German victory. The British had lost more ships and men, but they still held the North Sea and the blockade of Germany stood.""",
            date=when(1916, 6, 1, end=(1916, 6, 2)), camera={"center": [2.5, 56.8], "zoom": 4.5},
            entities=[ent(*DE, role="proclaimed a victory", show=True), ent(*UK, role="kept command of the sea", show=True)])
    st.put("hsf", at=list(JADE), move="sail", via=[[7.0, 54.6], [7.7, 54.0]])
    st.put("shg", at=[8.05, 53.7], move="sail", via=[[7.0, 54.6], [7.7, 54.0]])
    st.put("gf", at=list(SCAPA), move="sail", via=[[3.0, 57.4], [0.5, 58.3]])
    st.put("bcf", at=[ROSYTH[0] + 0.15, ROSYTH[1]], move="sail", via=[[3.5, 56.3], [0.0, 56.3]])
    st.put("bs5", at=[ROSYTH[0] + 0.3, ROSYTH[1] - 0.05], move="sail", via=[[3.5, 56.3], [0.0, 56.3]])
    conj(st)
    st.state("hsf-route", line=sea_chain(_p(HSF_T, 0, 8), [HORNS, (7.0, 54.6), (7.7, 54.0), JADE]))
    st.state("gf-route", line=sea_chain(_p(GF, 0, 7), [GF[7], (3.0, 57.4), (0.5, 58.3), SCAPA]))
    st.state("bcf-route", line=sea_chain(_p(BCF, 0, 7), [BCF[7], (3.5, 56.3), (0.0, 56.3), ROSYTH]))

    # 12 ── reckoning
    st.step("reckoning", "The reckoning", "June 1916", """Britain lost three battlecruisers, three armoured cruisers and eight destroyers, 6,094 dead; Germany lost one battlecruiser, one pre-dreadnought, four light cruisers and five torpedo boats, 2,551 dead. Some historians accept the German claim of victory on the losses inflicted; others see a British strategic success, since the German fleet went back to harbour and the blockade held. The High Seas Fleet made only three more brief sorties into the North Sea, and Germany turned back to unrestricted submarine warfare. On 5 June the cruiser Hampshire, taking Lord Kitchener to Russia, struck a mine laid west of Orkney by U-75, one of the Jutland plan's submarines.""",
            date=when(1916, 6, 1, end=(1916, 6, 5)), camera={"center": [2.0, 57.0], "zoom": 4.4},
            entities=[ent("Horatio Herbert Kitchener", "Q216129", role="died when Hampshire struck a mine"),
                      ent(*UK, role="held the blockade", show=True), ent(*DE, role="avoided another fleet battle", show=True)])
    st.state("kitchener", active=True)

    features = [
        city("scapa", SCAPA, "Scapa Flow", side="gb", name="Scapa Flow", kind="port"),
        city("rosyth", ROSYTH, "Rosyth", side="gb", name="Rosyth", kind="port"),
        city("wilhelmshaven", WILHELMSHAVEN, "Wilhelmshaven", side="de", name="Wilhelmshaven", qid="Q3857", kind="port"),
        site("indef", INDEF, "Indefatigable sinks, 16:02", "HMS Indefatigable", None, conjectural=True),
        site("qmary", QMARY, "Queen Mary sinks, 16:26", "HMS Queen Mary", None, conjectural=True),
        site("defence", DEFENCE, "Defence blows up, c. 18:20", "HMS Defence", None, conjectural=True),
        site("invincible", INVINCIBLE, "Invincible sinks, 18:30", "HMS Invincible", None, conjectural=True),
        site("pommern", POMMERN, "Pommern sinks, 03:10", "SMS Pommern", None, conjectural=True),
        site("horns", HORNS_REEF, "Horns Reef", "Horns Reef", None, conjectural=True),
        site("kitchener", HAMPSHIRE, "Hampshire mined, 5 June", "HMS Hampshire", None, conjectural=True),
        march("gf-route", "Grand Fleet track (reconstructed)", sea_chain(GF), side="gb", route_kind="campaign", conjectural=True),
        march("bcf-route", "Beatty's battlecruisers (reconstructed)", sea_chain(BCF), side="gb", route_kind="campaign", conjectural=True),
        march("hsf-route", "High Seas Fleet track (reconstructed)", sea_chain(HSF_T), side="de", route_kind="campaign", conjectural=True),
        region("zone", "front", "Area of the fleet actions (approximate)",
               hull((5.3, 57.1), (6.4, 57.15), (6.75, 55.7), (5.85, 56.3), km=20), conjectural=True),
    ]
    return st.doc(
        schema=3, slug="battle-of-jutland", kind="campaign",
        entity={"name": "Battle of Jutland", "wikidata": "Q156554"},
        title="Battle of Jutland, 31 May-1 June 1916", date_label="31 May-1 June 1916", year=1916,
        period={"start": {"year": 1916, "month": 5}, "end": {"year": 1916, "month": 6, "day": 5}},
        camera={"center": [3.0, 56.8], "zoom": 4.6},
        intro="""In the North Sea on 31 May and 1 June 1916 the Royal Navy's Grand Fleet under Admiral Sir John Jellicoe met Vice-Admiral Reinhard Scheer's High Seas Fleet in the largest naval battle of the First World War and the only full-scale clash of battleships in it. Scheer meant to lure out, trap and destroy a part of the British fleet, using Franz Hipper's battlecruisers as bait and submarines lying in wait off the British bases. Beatty's battlecruisers made first contact; the main fleets met in the evening, and the High Seas Fleet escaped through the night. This story follows the three phases, the battlecruiser action, the fleet action and the night, as the fleets manoeuvred off the North Sea coast of Denmark's Jutland peninsula.""",
        outcome="Inconclusive: Britain lost more ships and men, but the High Seas Fleet never sought another fleet battle and the blockade held.",
        uncertainty="""Ship positions and tracks are reconstructed from reported times, bearings and distances, not from charted courses; the wreck sites follow their recorded coordinates, which are approximate. The extent of the battle area is approximate, not a charted line. Who won is disputed: Germany claimed a victory and some historians accept it on the losses inflicted, others see a British strategic victory because the German fleet was contained and the blockade held, and many have called the battle indecisive. Figures for the dead differ: one count gives 6,094 British and 2,551 German seamen killed, another gives a total loss of life of 6,784 British and 3,039 German. Exact timings differ by a few minutes between accounts.""",
        legend=[{"swatch": "#1d4ed8", "label": "Royal Navy track (reconstructed)", "style": "line"},
                {"swatch": "#475569", "label": "High Seas Fleet track (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Ship lost (approximate site)", "style": "dot"}],
        sources=[{"title": "Battle of Jutland — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Jutland", "kind": "web"}],
        sides=[{"id": "gb", "name": "Royal Navy", "color": "#1d4ed8", "polity": {"name": UK[0], "wikidata": UK[1]}},
               {"id": "de", "name": "Imperial German Navy", "color": "#475569", "polity": {"name": DE[0], "wikidata": DE[1]}}],
        units=[{"id": "gf", "side": "gb", "kind": "fleet", "label": "Grand Fleet (Jellicoe)"},
               {"id": "bcf", "side": "gb", "kind": "fleet", "label": "Battlecruiser Fleet (Beatty)"},
               {"id": "bs5", "side": "gb", "kind": "fleet", "label": "5th Battle Squadron"},
               {"id": "hsf", "side": "de", "kind": "fleet", "label": "High Seas Fleet (Scheer)"},
               {"id": "shg", "side": "de", "kind": "fleet", "label": "Scouting Group (Hipper)"}],
        features=features,
    )
