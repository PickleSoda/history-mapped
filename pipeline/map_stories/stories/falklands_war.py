"""Falklands War, 1982 — map story builder (schema 3, war).

Sources: Falklands War (Q48249) and the sub-articles for Goose Green, Mount Longdon, Two Sisters, Mount Tumbledown
and the Bluff Cove air attacks, read through `brief` and `research`.
Anchors: Stanley, Goose Green, San Carlos, battle sites and Grytviken from their P625 or OSM points; ship positions
of the Belgrano and Sheffield from Wikidata wreck points.
Reconstructed: all sea routes (waypoints of the task force), the Black Buck line, the TEZ circle, the beachhead and
the front around Stanley; unit positions in the Falklands are approximate.

SUPPORT:
invasion: Falklands War > Argentine invasion; Falklands War > Argentine occupation; Falklands War > Failed diplomacy
task-force: Falklands War > Argentine invasion > Initial British response; Falklands War > Shuttle diplomacy
south-georgia: Falklands War > British task force > Recapture of South Georgia and the attack on Santa Fe
black-buck: Falklands War > British task force > Black Buck raids; Falklands War > British task force > Escalation of the air war
belgrano: Falklands War > British task force > Sinking of ARA General Belgrano
sheffield: Falklands War > British task force > Sinking of HMS Sheffield
pebble-island: Falklands War > British task force > Special forces operations
san-carlos: Falklands War > Land battles > San Carlos - "Bomb Alley"
goose-green: Falklands War > Land battles > Goose Green; Battle of Goose Green
bluff-cove: Falklands War > Land battles > Bluff Cove and Fitzroy; Bluff Cove air attacks
stanley-ring: Falklands War > Land battles > Fall of Stanley; Battle of Mount Longdon; Battle of Two Sisters
surrender: Falklands War > Land battles > Fall of Stanley; Falklands War > Surrender and end of hostilities
aftermath: Falklands War > Surrender and end of hostilities; Falklands War > Aftermath > "Fortress Falklands"; Falklands War > Casualties
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

STANLEY = (-57.8496, -51.6939)       # P625 Stanley
MOODY = (-57.93, -51.69)             # Moody Brook, approximate (conjectural)
GOOSE = (-58.9728, -51.8277)         # OSM Goose Green
SANCARLOS = (-59.0324, -51.5747)     # OSM San Carlos settlement
BLUFF = (-58.1634, -51.7448)         # OSM Bluff Cove
FITZROY = (-58.2307, -51.7869)       # OSM Fitzroy
LONGDON = (-57.9808, -51.67)         # Q4871802 P625
SISTERS = (-58.0236, -51.6867)       # Q4872617 P625
TUMBLEDOWN = (-57.9675, -51.6964)    # Q4582489 P625
PEBBLE = (-59.5081, -51.2995)        # OSM Pebble Island
GRYTVIKEN = (-36.5098, -54.2806)     # OSM Grytviken
ASCENSION = (-14.35, -7.95)          # Q46197 P625
PORTSMOUTH = (-1.10, 50.80)          # approximate departure port (conjectural)
BELGRANO_SITE = (-61.5333, -55.4)    # Q540580 P625
SHEFFIELD_SITE = (-56.9333, -53.0667)  # Q547824 P625
SOUTH_SOUND = (-59.1, -51.2)
AIRPORT = (-57.7783, -51.686)       # OSM Stanley Airport
WIRELESS = (-57.9369, -51.6791)     # OSM Wireless Ridge
FLEET = (-55.0, -51.0)              # carrier group inside the TEZ (conjectural)
SCW = (-59.065, -51.54)             # San Carlos Water, off the beaches

UK = ("United Kingdom", "Q145")
AR = ("Argentina", "Q414")
FALK = ("Falkland Islands", "Q9648")
SGEO = ("South Georgia", "Q1137202")

L_OUT = [PORTSMOUTH, (-1.2, 50.5), (-3.5, 50.0), (-5.6, 49.4), (-6.2, 48.2), (-10.5, 42.5), (-17.0, 30.0), (-18.0, 12.0), ASCENSION]
L_SG = [ASCENSION, (-24.0, -22.0), (-30.0, -40.0), (-32.0, -52.0), (-35.0, -54.0)]
L_FALK = [ASCENSION, (-28.0, -22.0), (-42.0, -38.0), (-50.0, -47.0), FLEET]
L_SUTTON = [FLEET, (-57.0, -50.4), (-58.8, -51.0)]
# into San Carlos Water through the northern entrance of Falkland Sound, west of Fanning Head
L_SOUND = [(-59.1, -51.3), (-59.1, -51.39), (-59.18, -51.445), (-59.15, -51.485), (-59.07, -51.505)]
# San Carlos Water to Port Pleasant / Bluff Cove by sea (route conjectural)
L_5BDE = [(-59.07, -51.505), (-59.15, -51.485), (-59.25, -51.55), (-59.35, -51.72), (-59.5, -51.8), (-59.65, -51.9),
          (-59.72, -52.0), (-59.8, -52.15), (-59.65, -52.42), (-59.0, -52.42), (-58.6, -52.15), (-58.2, -51.95),
          (-58.12, -51.85), (-58.1, -51.79), (-58.17, -51.77)]
BUCK = [ASCENSION, (-35.0, -25.0), (-52.0, -45.0), AIRPORT]


def build() -> dict:
    st = Story()
    tez = hull(*[offset((-59.0, -51.7), east=e, north=n) for e, n in
                 [(370000, 0), (260000, 260000), (0, 370000), (-260000, 260000),
                  (-370000, 0), (-260000, -260000), (0, -370000), (260000, -260000)]], km=5)

    st.step("invasion", "Argentina seizes the islands", "2 April 1982",
            """On 2 April 1982 Argentine forces landed from the sea in what they called Operation Rosario. Governor Rex Hunt organised a short, fierce defence, with Major Mike Norman commanding 68 Royal Marines and 11 naval hydrographers, helped by 23 volunteers of the Falkland Islands Defence Force. Amphibious commandos attacked the empty Moody Brook barracks and moved on Government House in Stanley. When the 2nd Marine Infantry Battalion arrived with amphibious vehicles, the governor ordered a ceasefire and surrendered. He and the British garrison were flown to Montevideo that afternoon. South Georgia was taken the next day. Post-war research places the junta's final decision at a meeting in Buenos Aires on 23 March.""",
            date=when(1982, 4, 2, end=(1982, 4, 3)),
            camera={"center": [-58.2, -51.7], "zoom": 7.0},
            entities=[ent(*AR, role="invader, held the islands until June", show=True),
                      ent(*FALK, role="the territory seized", show=True),
                      ent("Leopoldo Galtieri", "Q124993", role="de facto president, leader of the junta"),
                      ent("Operation Rosary", "Q2992361", role="the landing at Stanley")])
    st.state("stanley", active=True, state="captured", by="ar")
    st.put("uk-garrison", at=list(STANLEY), state="engaged")
    st.put("ar-landing", start=[-57.60, -51.60], at=list(MOODY), move="landing")
    conj(st)

    st.step("task-force", "The task force is ordered south", "5 April 1982",
            """Britain had already begun to react. On 29 March ministers had decided to send the supply ship Fort Austin and the submarine Spartan, and Admiral Sir Henry Leach had told Margaret Thatcher that Britain could and should send a task force if the islands were invaded. Following the invasion on 2 April an emergency cabinet meeting approved one, the Commons backed it the next day, and on 5 April the ships were dispatched under Admiral Sir John Fieldhouse as Operation Corporate. The ships staged through Ascension Island. Argentina flew its occupation force, the 25th Infantry Regiment of about 681 men, into Port Stanley Airport. US Secretary of State Alexander Haig began shuttle diplomacy on 8 April, but the junta insisted that Argentine sovereignty be a pre-condition of any talks, and the talks made little progress.""",
            date=when(1982, 4, 5, end=(1982, 4, 20)),
            camera={"center": [-8.0, 22.0], "zoom": 2.5},
            entities=[ent(*UK, role="sent the task force", show=True),
                      ent("Margaret Thatcher", "Q7416", role="prime minister"),
                      ent("John Fieldhouse, Baron Fieldhouse", "Q3809259", role="task force commander"),
                      ent("Ascension Island", "Q46197", role="staging base")])
    st.hide("uk-garrison")
    st.hide("ar-landing")
    st.state("route-out", active=True, line=chain(L_OUT))
    st.state("ascension", active=True)
    st.put("uk-fleet", start=list(PORTSMOUTH), at=list(ASCENSION), move="sail", via=L_OUT[1:-1])
    conj(st)

    st.step("south-georgia", "South Georgia retaken", "21-25 April 1982",
            """The first British blow fell on South Georgia, which Argentina had invaded on 3 April. Operation Paraquet put 240 men of Royal Marines, SAS and SBS aboard the Tidespring. Landings began on 21 April, and an SAS party on the Fortuna Glacier had to be pulled out after two helicopters crashed in fog. On 25 April helicopters from the British warships disabled the Argentine submarine Santa Fe, whose crew abandoned her at King Edward Point. Major Guy Sheridan then gathered 76 men and, with a naval bombardment demonstration by Antrim and Plymouth, advanced. The 190 Argentines there surrendered without resistance.""",
            date=when(1982, 4, 21, end=(1982, 4, 25)),
            camera={"center": [-34.0, -48.0], "zoom": 4.2},
            entities=[ent(*SGEO, role="island retaken", show=True),
                      ent(*UK, role="recaptured it", show=True)])
    st.state("route-sg", active=True, line=chain(L_SG))
    st.hide("uk-fleet")
    st.state("grytviken", active=True, state="captured", by="uk")
    st.put("uk-sg", start=list(ASCENSION), at=[-35.2, -54.0], move="sail", via=L_SG[1:-1])
    conj(st)

    st.step("black-buck", "The exclusion zone and Black Buck", "30 April - 1 May 1982",
            """On 30 April Britain declared a 200-nautical-mile Total Exclusion Zone, and on 1 May Admiral Sandy Woodward's carrier group entered it. That day the first of the Black Buck raids, five of which completed attacks, sent a Vulcan bomber from Ascension, with repeated air refuelling, on a round trip to bomb Stanley airfield. Only one of its 21 bombs hit the runway, at the edge. Historian Lawrence Freedman notes the raids' significance remains disputed. The first large Argentine air strike, 36 aircraft, was sent the same day, and only a section of Dagger aircraft found ships. By early May the Argentine garrison numbered around 13,000.""",
            date=when(1982, 4, 30, end=(1982, 5, 1)),
            camera={"center": [-45.0, -35.0], "zoom": 3.3},
            entities=[ent(*UK, role="declared the exclusion zone", show=True),
                      ent(*AR, role="garrison of about 13,000", show=True),
                      ent("Sandy Woodward", "Q2564270", role="carrier group commander"),
                      ent("Operation Black Buck", "Q1968528", role="long-range bombing raids")])
    st.state("route-sg", active=False)
    st.hide("uk-sg")
    st.state("tez", active=True, area=tez)
    st.state("route-falk", active=True, line=chain(L_FALK))
    st.state("route-buck", active=True, line=chain(BUCK))
    st.put("uk-fleet", start=list(ASCENSION), at=list(FLEET), move="sail", via=L_FALK[1:-1])
    st.put("ar-garrison", start=list(MOODY), at=list(STANLEY), move="march")
    st.put("ar-landing", state="hidden")
    conj(st)

    st.step("belgrano", "The General Belgrano is sunk", "2 May 1982",
            """Admiral Anaya had split his warships into three groups: two approaching from the north, one centred on the carrier Veinticinco de Mayo and one of three modern frigates, and a third from the south led by the Second World War-vintage light cruiser General Belgrano. The submarine Conqueror, one of three patrolling the zone, found the Belgrano group on 1 May and followed it. Woodward feared a pincer movement and ordered the cruiser attacked, and the War Cabinet confirmed the order. Two torpedoes hit at 4 pm local time on 2 May, and she sank an hour later. 321 of her crew and two civilians died, while more than 700 were rescued. The rest of the Argentine fleet except one submarine went back to port and stayed there.""",
            date=when(1982, 5, 2),
            camera={"center": [-58.0, -53.0], "zoom": 4.6},
            entities=[ent("ARA General Belgrano", "Q540580", role="cruiser sunk by HMS Conqueror"),
                      ent(*AR, role="lost the cruiser and kept its fleet in port", show=True)])
    st.put("ar-belgrano", at=list(BELGRANO_SITE), state="sunk")
    st.state("belgrano-site", active=True)
    st.state("route-buck", active=False)
    st.note(offset(BELGRANO_SITE, north=-40000), "321 crew and two civilians died", "death")

    st.step("sheffield", "HMS Sheffield is lost", "4-10 May 1982",
            """Two days later, on 4 May, an Exocet missile fired by the Argentine 2nd Naval Air Fighter/Attack Squadron struck the destroyer Sheffield amidships. She had been sent forward with two other Type 42s as a radar and missile picket. Twenty crew died and 24 were severely injured, and the burned ship was abandoned after several hours. She was kept afloat for four days, then taken in tow by HMS Yarmouth toward Ascension, but she sank east of the Falklands on 10 May. She was the first Royal Navy ship lost in action since the Second World War, and her loss brought home to the War Cabinet and the British public that this was a shooting war.""",
            date=when(1982, 5, 4, end=(1982, 5, 10)),
            camera={"center": [-57.0, -52.5], "zoom": 5.0},
            entities=[ent("HMS Sheffield (D80)", "Q547824", role="destroyer lost to an Exocet"),
                      ent(*UK, role="lost its first ship in action since 1945", show=True)])
    st.put("uk-sheffield", at=list(SHEFFIELD_SITE), state="sunk")
    st.state("sheffield-site", active=True)
    st.hide("ar-belgrano")
    st.state("belgrano-site", active=False)

    st.step("pebble-island", "Raids and reconnaissance", "14-20 May 1982",
            """Before the main landing, special forces prepared the ground. On 14 May the SAS raided Pebble Island, where the Argentine Navy had taken over a grass airstrip for Pucara ground-attack aircraft and T-34 trainers, and destroyed several aircraft. On 15 May SBS teams went ashore from HMS Brilliant at Grantham Sound to watch the San Carlos beaches. A plan to attack the Etendard base at Rio Grande, Operation Mikado, was dropped. A Sea King carrying an SAS reconnaissance team took off on the night of 17 May, but bad weather forced it down short of its target; it flew on to Chile, where its crew destroyed it. The team crossed into Argentina but withdrew when about 2,000 Argentine troops were put out to search.""",
            date=when(1982, 5, 14, end=(1982, 5, 20)),
            camera={"center": [-58.8, -51.5], "zoom": 7.2},
            entities=[ent(*UK, role="special forces raids", show=True),
                      ent(*FALK, show=True)])
    st.state("pebble", active=True, state="contested")
    st.hide("uk-fleet")
    st.hide("uk-sheffield")
    st.state("tez", active=False)
    st.note(offset(PEBBLE, north=6000), "SAS raid, 14 May", "clash")

    st.step("san-carlos", "Landing at San Carlos", "21 May 1982",
            """In the night of 21 May the British Amphibious Task Group under Commodore Michael Clapp carried out Operation Sutton at San Carlos Water, on the north-west coast of East Falkland. About 4,000 men of 3 Commando Brigade went ashore: 2 PARA and 40 Commando at San Carlos, 3 PARA at Port San Carlos and 45 Commando at Ajax Bay, with 42 Commando held back as a reserve. By dawn they held a secure beachhead and Brigadier Julian Thompson had set up his headquarters near San Carlos Settlement. The bay soon became known as Bomb Alley because low-flying Argentine jets attacked it again and again.""",
            date=when(1982, 5, 21),
            camera={"center": [-58.9, -51.6], "zoom": 8.0},
            entities=[ent("Operation Sutton", "Q537052", role="the amphibious landing"),
                      ent("Julian Thompson (Royal Marines officer)", "Q3799170", role="brigade commander"),
                      ent(*UK, role="landed at San Carlos", show=True)])
    st.state("route-sutton", active=True, line=chain(L_SUTTON))
    st.state("sancarlos", active=True, state="held")
    st.put("uk-amph", start=list(FLEET), at=list(SCW), move="sail", via=L_SUTTON[1:] + L_SOUND)
    conj(st)
    st.put("uk-3cdo", at=list(SANCARLOS), start=list(SCW), move="landing")
    conj(st)

    st.step("goose-green", "Goose Green", "27-28 May 1982",
            """From early on 27 May until 28 May the 700 men of 2 PARA advanced on and attacked Goose Green and Darwin, held by the Argentine 12th Infantry Regiment. They had naval gunfire from HMS Arrow and artillery from 8 Commando Battery. After a long, hard fight through the night and into the next day the British won. 18 British and about 50 Argentine soldiers were killed, and 961 Argentines, 202 of them air force personnel from Condor airfield, were taken prisoner. Lieutenant Colonel H. Jones, commanding 2 PARA, was killed leading an assault and won the Victoria Cross after death. The victory let the British break out of the beachhead.""",
            date=when(1982, 5, 27, end=(1982, 5, 28)),
            camera={"center": [-58.7, -51.7], "zoom": 8.0},
            entities=[ent("Battle of Goose Green", "Q2641750", role="2 PARA's victory"),
                      ent(*AR, role="12th Infantry Regiment defended", show=True)])
    st.state("goosegreen", active=True, state="captured", by="uk")
    st.state("beachhead", active=True, area=hull(SANCARLOS, GOOSE, km=8))
    st.put("ar-goose", start=list(GOOSE), at=list(GOOSE), state="captured", by="uk")
    st.put("uk-2para", start=list(SANCARLOS), at=list(GOOSE), move="march", via=[(-59.0, -51.7)])
    conj(st)

    st.step("bluff-cove", "Bluff Cove and Fitzroy", "2-8 June 1982",
            """With 5,000 more troops of 5th Infantry Brigade ashore by 1 June, Major General Jeremy Moore could plan the attack on Stanley. On 2 June an advance party of 2 PARA moved by helicopter to Fitzroy and Bluff Cove, exceeding its orders and leaving a long, thin southern flank that had to be supplied by sea. On 8 June Argentine Skyhawks bombed the landing ships Sir Galahad and Sir Tristram in Port Pleasant, off Fitzroy, while troops were being transferred to Bluff Cove. 32 Welsh Guardsmen were among the dead, and according to Surgeon-Commander Rick Jolly more than 150 men suffered burns and injuries of some kind. The air strike delayed the ground attack on Stanley by two days.""",
            date=when(1982, 6, 2, end=(1982, 6, 8)),
            camera={"center": [-58.3, -51.7], "zoom": 8.0},
            entities=[ent("Bluff Cove Air Attacks", "Q4930640", role="Argentine air strike on 8 June"),
                      ent("Jeremy Moore", "Q581963", role="British land commander"),
                      ent(*UK, role="advanced on the southern flank", show=True)])
    st.state("fitzroy", active=True, state="contested")
    st.hide("ar-goose")
    st.state("beachhead", active=False)
    st.put("uk-2para", start=list(GOOSE), at=list(FITZROY), move="landing", via=[(-58.7, -51.76)])
    st.put("uk-5bde", start=list(SCW), at=list(BLUFF), move="landing", via=L_5BDE)
    conj(st)
    st.put("uk-3cdo", at=[-58.3, -51.62], move="march", via=[(-58.7, -51.6)])
    conj(st)

    st.step("stanley-ring", "The night attack on the ring of hills", "11-12 June 1982",
            """On the night of 11 June British forces made a brigade-sized night attack on the ring of high ground around Stanley, with naval gunfire support, at Mount Harriet, Two Sisters and Mount Longdon. Mount Harriet fell at a cost of 2 British and 18 Argentine soldiers. At Two Sisters the British faced resistance and friendly fire but took their objectives. Mount Longdon was the hardest fight, with the attackers pinned by rifle, mortar, machine-gun, artillery and sniper fire; Sergeant Ian McKay of 3 PARA died in a grenade attack on a bunker and received the Victoria Cross. Fourteen men died when HMS Glamorgan was struck by an Exocet missile from an improvised trailer-based launcher on shore.""",
            date=when(1982, 6, 11, end=(1982, 6, 12)),
            camera={"center": [-58.0, -51.68], "zoom": 9.5},
            entities=[ent("Battle of Mount Longdon", "Q4871802", role="the hardest fight"),
                      ent("Battle of Two Sisters", "Q4872617", role="taken in the same attack"),
                      ent(*UK, show=True)])
    st.hide("uk-amph")
    st.state("front", active=True, area=hull(LONGDON, SISTERS, (-58.0, -51.72), km=3))
    st.state("longdon", active=True, state="captured", by="uk")
    st.state("sisters", active=True, state="captured", by="uk")
    st.put("uk-3cdo", at=[-58.05, -51.68], move="march", via=[(-58.2, -51.65)], state="engaged")
    st.put("ar-garrison", state="engaged")
    conj(st)

    st.step("surrender", "Tumbledown and surrender", "13-14 June 1982",
            """The second phase began on the night of 13 June. 2 PARA with light armour captured Wireless Ridge, at a cost of 3 British and 25 Argentine lives, and the 2nd Battalion Scots Guards took Mount Tumbledown, where 10 British and 30 Argentines died. The Argentine defence of the town then began to falter, and a daylight Gurkha attack on Mount William found the positions deserted. A ceasefire was declared on 14 June and Brigadier General Mario Menendez, commander of the Argentine garrison, surrendered to Major General Jeremy Moore the same day. The 74-day war had ended in a British victory.""",
            date=when(1982, 6, 13, end=(1982, 6, 14)),
            camera={"center": [-57.95, -51.7], "zoom": 10.0},
            entities=[ent("Battle of Mount Tumbledown", "Q4582489", role="taken by the Scots Guards"),
                      ent("Mario Benjamin Menendez", "Q196263", role="surrendered the garrison"),
                      ent("Jeremy Moore", "Q581963", role="accepted the surrender"),
                      ent(*UK, show=True)])
    st.state("tumbledown", active=True, state="captured", by="uk")
    st.state("stanley", state="captured", by="uk")
    st.state("front", active=False)
    st.put("uk-3cdo", state="ready")
    st.put("uk-2para", start=list(FITZROY), at=list(WIRELESS), move="march", via=[SISTERS, LONGDON], state="engaged")
    conj(st)
    st.put("uk-5bde", start=list(BLUFF), at=list(TUMBLEDOWN), move="march", state="engaged")
    conj(st)
    st.put("ar-garrison", state="captured", by="uk")
    conj(st)

    st.step("aftermath", "Fortress Falklands", "20 June 1982 and after",
            """On 20 June the British retook the South Sandwich Islands, accepting the surrender of the Argentine garrison at the Corbeta Uruguay base on Southern Thule and declaring hostilities over. In all, 907 people died in the 74 days: 649 Argentine and 255 British servicemen, and three islanders killed by British shelling. Britain then adopted a long-term policy known as Fortress Falklands. An aircraft carrier stayed in the area until the Stanley runway could take conventional fighters, and RAF Mount Pleasant, with a deep-water port at Mare Harbour, opened in 1985.""",
            date=when(1982, 6, 20, end=(1985, 12)),
            camera={"center": [-58.0, -51.7], "zoom": 6.0},
            entities=[ent(*UK, role="kept a permanent garrison", show=True),
                      ent(*FALK, show=True),
                      ent(*AR, role="maintains its sovereignty claim", show=True)])
    st.state("mp", active=True, state="founded")

    features = [
        city("stanley", STANLEY, "Stanley", name="Port Stanley", qid="Q12245", kind="city"),
        city("ascension", ASCENSION, "Ascension Island", name="Ascension Island", qid="Q46197", kind="port"),
        city("grytviken", GRYTVIKEN, "Grytviken", name="Grytviken", kind="port"),
        city("sancarlos", SANCARLOS, "San Carlos", name="San Carlos", kind="town"),
        city("fitzroy", FITZROY, "Fitzroy", name="Fitzroy", kind="village"),
        city("pebble", PEBBLE, "Pebble Island", name="Pebble Island", kind="site"),
        site("goosegreen", GOOSE, "Battle of Goose Green, 27-28 May", "Battle of Goose Green", "Q2641750"),
        site("longdon", LONGDON, "Mount Longdon", "Battle of Mount Longdon", "Q4871802"),
        site("sisters", SISTERS, "Two Sisters", "Battle of Two Sisters", "Q4872617"),
        site("tumbledown", TUMBLEDOWN, "Mount Tumbledown", "Battle of Mount Tumbledown", "Q4582489"),
        site("belgrano-site", BELGRANO_SITE, "General Belgrano sunk, 2 May", "ARA General Belgrano", "Q540580"),
        site("sheffield-site", SHEFFIELD_SITE, "HMS Sheffield sank, 10 May", "HMS Sheffield (D80)", "Q547824"),
        city("mp", (-58.45, -51.82), "RAF Mount Pleasant, opened 1985", name="RAF Mount Pleasant", kind="site"),
        march("route-out", "Task force to Ascension", sea_chain(L_OUT), route_kind="voyage"),
        march("route-sg", "Force to South Georgia", sea_chain(L_SG), route_kind="voyage"),
        march("route-falk", "Task force to the exclusion zone", sea_chain(L_FALK), route_kind="voyage"),
        march("route-sutton", "Amphibious group to San Carlos", sea_chain(L_SUTTON), route_kind="voyage"),
        march("route-buck", "Black Buck 1 flight path", chain(BUCK), route_kind="campaign"),
        region("tez", "extent", "Total Exclusion Zone, 200 nautical miles", tez, side="uk"),
        region("beachhead", "front", "British-held ground after Goose Green", hull(SANCARLOS, GOOSE, km=8), side="uk"),
        region("front", "front", "Ring of hills around Stanley", hull(LONGDON, SISTERS, (-58.0, -51.72), km=3), side="uk"),
    ]
    return st.doc(
        schema=3, slug="falklands-war", kind="war",
        entity={"name": "Falklands War", "wikidata": "Q48249"},
        title="Falklands War, 1982", date_label="2 April 1982 - 1985", year=1982,
        period={"start": {"year": 1982, "month": 4, "day": 2}, "end": {"year": 1985, "month": 12}},
        camera={"center": [-45.0, -35.0], "zoom": 3.0},
        intro="""The Falklands War was a ten-week conflict in the South Atlantic between Argentina and the United Kingdom over the Falkland Islands and their dependencies, South Georgia and the South Sandwich Islands. Argentina invaded the islands on 2 April 1982 and South Georgia the next day, describing its action as reclaiming its own territory; Britain, which had held the islands as a Crown colony since 1841, treated it as an invasion. A British naval task force sailed on 5 April, retook South Georgia, fought a sea and air campaign in which it sank the General Belgrano and lost HMS Sheffield, landed at San Carlos on 21 May and fought its way across East Falkland to Stanley. Argentina surrendered on 14 June, after 74 days.""",
        outcome="British victory: Argentine forces surrendered at Stanley on 14 June 1982; 649 Argentine and 255 British servicemen and 3 islanders died.",
        uncertainty="""All sea routes, the Black Buck flight path, the unit positions on the islands, the Total Exclusion Zone circle and the shaded British-held areas are reconstructed, including the 5th Infantry Brigade's passage by sea from San Carlos Water. Moody Brook, the staging at Ascension and the departure port are approximate. The Belgrano and Sheffield are placed at their recorded wreck sites. Goose Green is dated two ways: 2 PARA advancing and attacking from early on 27 May until 28 May, or the attack beginning in the early hours of 28 May and the garrison surrendering the following morning. The Black Buck round trip is given both as 8,000 nautical miles and as almost 6,600 nautical miles. At Goose Green 2 PARA is given as 700 men or as 690, and the Argentine dead as about 50 or as between 45 and 55, with Major Alberto Frontera, second-in-command of the 12th Regiment, giving 57. HMS Glamorgan's dead are given as 14 and, in the Royal Navy's casualty list, as 13. British losses to the air attacks of 8 June are given as 56 killed and more than 150 wounded, or as 48 killed and 115 wounded, with 56 killed by Argentine air assaults on British naval forces during the build-up for the attack on Stanley. The sinking of the Belgrano generated controversy, including disagreement about the exact nature of the exclusion zone and whether she was returning to port; in 2003 her captain, Hector Bonzo, said she had been manoeuvring, not sailing away from the zone.""",
        legend=[{"swatch": "#dc2626", "label": "British forces and routes (reconstructed)", "style": "line"},
                {"swatch": "#38bdf8", "label": "Argentine forces", "style": "dot"},
                {"swatch": "#dc2626", "label": "British-held ground and exclusion zone", "style": "fill"}],
        sources=[{"title": "Falklands War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Falklands_War", "kind": "web"}],
        sides=[{"id": "uk", "name": "United Kingdom", "color": "#dc2626", "polity": {"name": UK[0], "wikidata": UK[1]}},
               {"id": "ar", "name": "Argentina", "color": "#38bdf8", "polity": {"name": AR[0], "wikidata": AR[1]}}],
        units=[
            {"id": "uk-garrison", "side": "uk", "kind": "army", "label": "Royal Marines garrison"},
            {"id": "ar-landing", "side": "ar", "kind": "army", "label": "Argentine landing force"},
            {"id": "ar-garrison", "side": "ar", "kind": "army", "label": "Argentine garrison"},
            {"id": "ar-goose", "side": "ar", "kind": "army", "label": "12th Infantry Regiment"},
            {"id": "ar-belgrano", "side": "ar", "kind": "ship", "label": "General Belgrano"},
            {"id": "uk-fleet", "side": "uk", "kind": "fleet", "label": "Carrier battle group"},
            {"id": "uk-sg", "side": "uk", "kind": "fleet", "label": "South Georgia force"},
            {"id": "uk-sheffield", "side": "uk", "kind": "ship", "label": "HMS Sheffield"},
            {"id": "uk-amph", "side": "uk", "kind": "fleet", "label": "Amphibious group"},
            {"id": "uk-3cdo", "side": "uk", "kind": "army", "label": "3 Commando Brigade"},
            {"id": "uk-2para", "side": "uk", "kind": "army", "label": "2 PARA"},
            {"id": "uk-5bde", "side": "uk", "kind": "army", "label": "5th Infantry Brigade"},
        ],
        features=features,
    )
