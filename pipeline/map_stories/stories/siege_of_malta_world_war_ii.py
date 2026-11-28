"""Siege of Malta (World War II), 1940-1942 — map story builder (schema 3, campaign).
Sources: Wikipedia articles Siege of Malta (World War II), Operation Pedestal, Second Battle of Sirte and the
operation pages in `sources`, read through `brief` and `research`.
Anchors: Malta, Valletta, Sicily airfields, Harpoon and Pedestal sites from Wikidata P625 / places.
Reconstructed: convoy and fleet tracks (waypoints), Axis lane to Libya, air-raid zone, the Excess site
(its P625 lies inland in Sicily), fly-off and turn-back points."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

MALTA = (14.51, 35.90)
VALLETTA = (14.5125, 35.898)
LUQA = (14.489, 35.86)
GIB = (-5.348, 36.129)
ALEX = (29.895, 31.199)
PORT_SAID = (32.305, 31.263)
CATANIA = (15.087, 37.502)
COMISO = (14.607, 36.951)
TARANTO = (17.243, 40.471)
TRIPOLI = (13.178, 32.897)
NAPLES = (14.27, 40.85)
CALABRIA = (17.333, 37.667)
MATAPAN = (22.0, 35.35)
SIRTE = (17.5, 34.0)
HARPOON = (11.633, 36.2)
PEDESTAL = (6.0, 38.0)
HALBERD = (10.767, 37.517)
EXCESS = (13.2, 36.2)
TAQALI = (14.415, 35.894)
GRAND = (14.52, 35.95)

G1 = [GIB, (-3.0, 35.9), (1.0, 37.2), (6.0, 37.9), (8.0, 38.2)]
G2 = [(8.0, 38.2), (9.5, 38.0), (11.3, 37.5), (12.5, 36.1), GRAND]
A_CAL = [ALEX, (26.0, 33.0), (24.0, 34.2), (21.0, 35.8), (18.5, 37.0)]
A_MAT = [ALEX, (26.0, 33.0), (24.0, 34.3), MATAPAN]
A1 = [ALEX, (26.0, 32.8), (23.0, 33.8), (20.0, 34.2), SIRTE]
A2 = [SIRTE, (15.8, 35.0), GRAND]
LANE = [NAPLES, (15.0, 39.0), (15.7, 37.5), (15.5, 35.6), (14.5, 33.5), TRIPOLI]
TARANTO_SIRTE = [TARANTO, (17.5, 39.0), (17.6, 37.0), (17.5, 35.0), SIRTE]

BRIT = ("United Kingdom", "Q145")
ITA = ("Kingdom of Italy", "Q172579")
GER = ("Nazi Germany", "Q7318")
MALTA_C = ("Crown Colony of Malta", "Q6744657")
RAF = ("Royal Air Force", "Q165862")
RN = ("Royal Navy", "Q172771")
LW = ("Luftwaffe", "Q2564009")


def build() -> dict:
    st = Story()
    base = [ent(*BRIT, role="defender", show=True), ent(*MALTA_C, role="the besieged colony", show=True)]

    st.step("first-raids", "Italy attacks Malta", "June 1940", """Italy entered the war on 10 June 1940, and on the 11th bombers and fighters from Sicily hit the three airfields at Luqa, Hal Far and Ta' Qali. The aim was chiefly to shake the population. No RAF airfield on Malta was yet operational, and the fighters were a few old Gladiator biplanes; as no more than three flew at once, they were called Faith, Hope and Charity. Italian planners had drawn up an invasion scheme in 1938, but a lack of supplies, overrated defences and Mussolini's belief that Britain would soon make peace left the island to be bombed instead. Forces based on Malta, between Sicily and Libya, could strike at Axis shipping to North Africa.""",
            date=when(1940, 6, end=(1940, 6)), camera={"center": [14.5, 36.5], "zoom": 5.4},
            entities=base + [ent(*ITA, role="besieger", show=True), ent("Royal Italian Air Force", "Q1517242", role="bomber force")])
    for f in ("valletta", "catania", "comiso", "tripoli"):
        st.state(f, active=True)
    st.state("airzone", active=True, intensity=0.4, area=hull(CATANIA, COMISO, MALTA, km=30))
    st.state("lane", active=True, line=chain(LANE))
    st.put("airit", at=list(COMISO))
    st.put("raf", at=list(LUQA))
    st.note(offset_pt(CATANIA, 0, 80_000), "First raids 11 June: 55 bombers, 21 fighters", "event")

    st.step("calabria", "Convoys and the Argus flights", "July–August 1940", """Admiral Cunningham's Mediterranean Fleet, now based at Alexandria, probed the Italian navy's readiness to fight, and on 9 July the two main fleets met off Calabria, the only time they did so. The battle was inconclusive and both sides returned to base, but it confirmed to the Maltese that the British still controlled the sea. Hurricanes had joined the Gladiators by the start of July, and in August the carrier Argus delivered twelve more, the first of several batches it ferried. That month the island's fighters were organised as No. 261 Squadron.""",
            date=when(1940, 7, end=(1940, 8)), camera={"center": [14.0, 36.0], "zoom": 4.2},
            entities=base + [ent("Action off Calabria", "Q635150", role="9 July 1940", show=False), ent(*RN, role="fleet")])
    st.state("calabria", active=True)
    st.state("routegm", active=True, line=chain(G1))
    st.state("airzone", intensity=0.5)
    st.put("alexfleet", start=list(ALEX), at=[17.6, 37.55], move="sail", via=A_CAL[1:-1]); conj(st)
    st.put("gibforce", start=list(GIB), at=[8.0, 38.2], move="sail", via=G1[1:-1]); conj(st)
    st.state("alex", active=True)
    st.state("gibraltar", active=True)

    st.step("winter-1940", "Hurricanes lost, raids go on", "November–December 1940", """A further ferry flight on 17 November, Operation White, went wrong. The Hurricanes took off too far west because the Italian fleet was about, ran out of fuel, and eight were lost with several pilots. By the end of the year the RAF claimed 45 Italian aircraft shot down, while the Italians admitted 23 bombers and 12 fighters lost and many more damaged, mostly by anti-aircraft fire. After eight weeks the first Hurricane units were grounded for lack of spares. That month Fleet Air Arm Swordfish disabled Italian heavy ships at Taranto, and the Italian fleet's withdrawal to Naples handed naval supremacy to the British for the time being.""",
            date=when(1940, 11, end=(1940, 12)), camera={"center": [4.0, 37.0], "zoom": 3.5},
            entities=base + [ent(*ITA, role="besieger", show=True)])
    st.state("routegm", line=chain(G1))
    st.put("gibforce", at=list(GIB), move="sail", via=list(reversed(G1[1:-1]))); conj(st)
    st.hide("alexfleet")
    st.note((8.2, 37.2), "Operation White, 17 Nov: eight Hurricanes lost", "death")

    st.step("excess", "Excess and the Illustrious blitz", "January 1941", """German dive-bombers of Fliegerkorps X reached Sicily around the new year. In Operation Excess the carrier Illustrious was hit six times on 10 January by Ju 87s, with 126 crew killed, and limped into Grand Harbour. Ultra had reported the German units on Sicily, but the warning did not reach the Admiralty. Next day Ju 87s hunting the carrier hit the cruiser Southampton, which had to be scuttled. Dockyard workers patched Illustrious under bombing and she slipped away on 23 January for Alexandria. The Luftwaffe had not sunk her, yet Malta's airfields and harbours now faced a far more dangerous enemy than Italy alone.""",
            date=when(1941, 1, end=(1941, 1)), camera={"center": [13.5, 36.6], "zoom": 5.4},
            entities=base + [ent("Operation Excess", "Q2389095", role="convoy", show=False), ent("HMS Illustrious", "Q1140782", role="damaged carrier"),
                             ent(*GER, role="besieger", show=True), ent(*LW, role="Fliegerkorps X")])
    st.state("excess", active=True)
    st.state("airzone", intensity=0.8)
    st.hide("gibforce")
    st.put("gibforce", start=list(GIB), at=[12.8, 36.4], move="sail", via=G1[1:] + [(9.5, 38.0), (11.3, 37.5)]); conj(st)
    st.put("alexfleet", start=list(ALEX), at=[14.0, 34.8], move="sail", via=[(26.0, 32.8), (23.0, 33.8), (19.0, 34.2), (16.5, 34.6)]); conj(st)
    st.put("airde", at=list(CATANIA))

    st.step("matapan", "Matapan and the Germans leave", "March–June 1941", """On 27–29 March the Royal Navy sank three heavy cruisers and two destroyers of the Italian fleet at Cape Matapan, again confirming British control of the sea. Soon afterwards Hitler turned to Yugoslavia and Greece, and the heavy losses of his paratroopers on Crete made him wary of airborne landings. By 22 April the small German force left in Sicily had to give up operations, and when Hitler attacked the Soviet Union in June, Fliegerkorps X went east for Operation Barbarossa. Only the Italian air force and night raiders kept up the pressure. The invasion threat faded, leaving a siege by bombing and blockade.""",
            date=when(1941, 3, end=(1941, 6)), camera={"center": [18.0, 36.0], "zoom": 4.0},
            entities=base + [ent("Battle of Cape Matapan", "Q544090", role="27–29 March", show=False)])
    st.state("matapan", active=True)
    st.state("airzone", intensity=0.5)
    st.put("alexfleet", start=list(ALEX), at=list(MATAPAN), move="sail", via=A_MAT[1:-1]); conj(st)
    st.hide("gibforce")
    st.hide("airde")

    st.step("recovery", "Substance and Halberd", "July–September 1941", """With most of the Germans gone, Hugh Lloyd, Malta's air commander from 1 June, rebuilt the defence and began to strike back. Operation Substance from Gibraltar landed about 65,000 tons in July despite heavy damage from Italian ships and aircraft, and Operation Halberd brought 85,000 tons in nine merchant ships in September, losing the freighter Imperial Star, while the battleship Nelson was torpedoed. Reserves of eight to fifteen months were built up, and by early August Malta held 75 fighters and 230 anti-aircraft guns. Blenheims, Wellingtons and Swordfish struck at Axis shipping to Libya.""",
            date=when(1941, 7, end=(1941, 9)), camera={"center": [10.0, 37.2], "zoom": 3.9},
            entities=base + [ent("Operation Substance", "Q2216586", role="July convoy"), ent("Operation Halberd", "Q3062545", role="September convoy", show=False),
                             ent(*RAF, role="Malta air force")])
    st.state("halberd", active=True)
    st.state("routegm", line=chain(G1, G2))
    st.state("airzone", intensity=0.3)
    st.put("gibforce", start=list(GIB), at=list(GRAND), move="sail", via=G1[1:] + G2[:-1]); conj(st)
    st.put("alexfleet", at=list(ALEX), move="sail", via=[(24.0, 34.3), (26.0, 33.0)]); conj(st)

    st.step("kesselring", "The Luftwaffe returns under Kesselring", "December 1941 – January 1942", """Mounting losses of Rommel's supply ships made Berlin send air power back. Albert Kesselring took over as Commander-in-Chief South on 1 December 1941, with Fliegerkorps II arriving in January. German Bf 110s and Ju 88 night fighters quickly eliminated Malta's striking force, which was beyond fighter escort over the open sea. On New Year's Day the 1,175th raid of the war came, and January's 263 raids compared with 169 in December. In January the RAF lost 50 Hurricanes on the ground and eight in the air; of 340 fighters that had passed through, only 28 remained. Fliegerkorps II rose from 118 aircraft in January to about 390 in March.""",
            date=when(1941, 12, end=(1942, 1)), camera={"center": [14.5, 36.5], "zoom": 5.3},
            entities=base + [ent("Albert Kesselring", "Q57134", role="Commander-in-Chief South"), ent(*GER, role="besieger", show=True), ent(*LW, role="Fliegerkorps II")])
    st.state("airzone", intensity=1.0)
    st.put("airde", start=list(CATANIA), at=list(CATANIA))
    st.hide("alexfleet")
    st.note(offset_pt(MALTA, 60_000, -60_000), "Jan 1942: 263 raids", "event")

    st.step("spitfires", "Spitfires and the Sirte convoy", "March 1942", """Spitfires at last came on 7 March, sixteen flown off HMS Eagle in Operation Spotter. On 22 March a convoy of four merchant ships from Alexandria, covered by four light cruisers, an anti-aircraft cruiser and seventeen destroyers, met a stronger Italian squadron of a battleship, two heavy cruisers, a light cruiser and ten destroyers in the Second Battle of Sirte. The escort held it off, but in the following days Axis aircraft sank all four merchant ships, at sea or in harbour, and more than 80 per cent of the supplies were lost. The first Spitfires did not yet change the balance in the air.""",
            date=when(1942, 3, end=(1942, 3)), camera={"center": [17.0, 35.5], "zoom": 4.5},
            entities=base + [ent("Second Battle of Sirte", "Q243709", role="22 March", show=False), ent(*ITA, role="Regia Marina", show=True)])
    st.state("sirte", active=True)
    st.state("routeam", active=True, line=chain(A1))
    st.put("alexfleet", start=list(ALEX), at=list(SIRTE), move="sail", via=A1[1:-1]); conj(st)
    st.put("regia", start=list(TARANTO), at=[17.5, 35.2], move="sail", via=TARANTO_SIRTE[1:-2]); conj(st)

    st.step("peak", "The worst weeks, and a plan for invasion", "April 1942", """The bombing reached its height. Between 20 March and 28 April the Germans flew 11,819 sorties and dropped 6,557 tons of bombs, 3,150 of them on Valletta. On 20 April USS Wasp flew off 48 Spitfires in Operation Calendar and 47 arrived, but many were destroyed on the ground, and on five April days only one Spitfire could fly, on two none. The submarine base on Manoel Island was bombed so hard that boats spent most of their time submerged, and nearly all Axis supplies sent in April reached Africa. On 29 and 30 April Hitler and Mussolini approved an airborne and seaborne plan against Malta, but Hitler, wary since Crete, put it off while Rommel gave Egypt priority.""",
            date=when(1942, 4, end=(1942, 4)), camera={"center": [14.5, 36.0], "zoom": 6.0},
            entities=base + [ent("Operation Calendar", "Q4354040", role="20 April Spitfire flight"), ent("Erwin Rommel", "Q14060", role="Axis commander in Africa")])
    st.state("calendar", active=True)
    st.state("airzone", intensity=1.0)
    st.state("sirte", active=True)
    st.hide("regia")
    st.hide("alexfleet")

    st.step("harpoon", "Harpoon and Vigorous", "June 1942", """In June two convoys set out to supply the island, Harpoon from Gibraltar and Vigorous from Haifa and Port Said, to split the Axis naval forces. Harpoon lost the destroyer Bedouin, three merchant ships and a tanker to Italian cruisers, destroyers and Axis aircraft, and the Polish destroyer Kujawiak went down on mines near Malta. Vigorous turned back after a series of air and sea attacks, losing the cruiser Hermione, three destroyers and two of its eleven merchant ships. Malta's Beauforts torpedoed the heavy cruiser Trento, which was sunk. Only two of the 17 merchant ships delivered their loads, 15,000 to 25,000 tons by different counts.""",
            date=when(1942, 6, end=(1942, 6)), camera={"center": [16.0, 35.5], "zoom": 3.8},
            entities=base + [ent("Operation Harpoon", "Q10130", role="western convoy", show=False), ent("Operation Vigorous", "Q5169434", role="eastern convoy")])
    st.state("harpoon", active=True)
    st.put("gibforce", start=list(GIB), at=list(HARPOON), move="sail", via=G1[1:] + [(9.5, 38.0), (11.3, 37.5)]); conj(st)
    st.put("alexfleet", start=list(PORT_SAID), at=[22.5, 33.8], move="sail", via=[(29.0, 32.5), (25.5, 33.5)]); conj(st)

    st.step("park", "Park's Forward Interception", "July 1942", """Keith Park replaced Hugh Lloyd as air commander on 14 July, arriving by flying boat in the middle of a raid. He had faced Kesselring in the Battle of Britain, and his Forward Interception Plan, issued on 25 July, sent three squadrons to meet raiders before they reached the island. Radar, quicker take-off and better air-sea rescue made this possible, and the Axis gave up daylight raids within six days; the Ju 87s left. Kesselring answered with high fighter sweeps, but the weight of daylight bombing eased as the island faced starvation: rations were cut, and food and water were running out.""",
            date=when(1942, 7, end=(1942, 7)), camera={"center": [14.5, 36.0], "zoom": 6.0},
            entities=base + [ent("Keith Park", "Q963245", role="Air Officer Commanding Malta"), ent(*RAF, role="defender")])
    st.state("airzone", intensity=0.6)
    st.hide("gibforce")
    st.hide("alexfleet")

    st.step("pedestal", "Operation Pedestal sails", "3–13 August 1942", """Pedestal had the largest escort yet: fourteen merchant ships sailed from the Clyde on 3 August, joined battleships, carriers, cruisers and destroyers, and passed Gibraltar on the night of 9/10 August. On 11 August U-73 sank the carrier Eagle. Next day mass air attacks seriously damaged Indomitable, and near the Skerki Bank the heavy ships turned back as planned while the close escort went on. Through the night of 12/13 August Italian submarines, German bombers and German and Italian torpedo boats struck the convoy off Cap Bon. Fliegerkorps II flew 650 sorties against Pedestal from 11 to 14 August, yet Italian aircraft outnumbered German ones in the attacks on the convoy.""",
            date=when(1942, 8, end=(1942, 8)), camera={"center": [8.5, 37.0], "zoom": 4.2},
            entities=base + [ent("Operation Pedestal", "Q1927362", role="August convoy", show=False), ent(*ITA, role="Regia Aeronautica and Regia Marina", show=True), ent(*LW, role="Fliegerkorps II")])
    st.state("pedestal", active=True)
    st.state("routegm", line=chain(G1, G2))
    st.put("gibforce", start=list(GIB), at=[11.3, 37.5], move="sail", via=G1[1:] + [(9.5, 38.0)]); conj(st)

    st.step("ohio", "The Ohio is towed into Grand Harbour", "13–15 August 1942", """Five of the fourteen merchant ships reached Malta, nine having been sunk, along with the carrier Eagle, the cruisers Manchester and Cairo and the destroyer Foresight. The Brisbane Star arrived on 14 August. The oil tanker Ohio, crippled and awash, was towed in by destroyers and the minesweeper Rye and reached Grand Harbour at 09:30 on 15 August, to cheering crowds that fell silent as the ships entered. The cargoes gave the island about ten weeks' more supply, submarines returned to Malta, and in August and October HMS Furious flew in 85 more Spitfires.""",
            date=when(1942, 8, end=(1942, 8)), camera={"center": [13.0, 36.4], "zoom": 5.2},
            entities=base + [ent("SS Ohio", "Q2016430", role="tanker"), ent(*RN, role="escort")])
    st.state("pedestal", active=True)
    st.put("gibforce", at=list(GRAND), move="sail", via=[(12.5, 36.1)]); conj(st)

    st.step("end", "October offensive and the siege lifted", "October–November 1942", """In October Kesselring tried once more, but with Spitfire Mk Vs the defenders destroyed 34 Ju 88s and 12 Bf 109s in 17 days, and on 16 October he called off the offensive. The Luftwaffe was needed at El Alamein. After the British breakthrough there and the Torch landings on 8 November, Operation Stoneage, a convoy from Alexandria, reached Malta on 20 November almost without loss, and is seen as the end of the siege. Another convoy, Operation Portcullis, arrived on 6 December, and the last air raid came on 20 July 1943.""",
            date=when(1942, 10, end=(1942, 11)), camera={"center": [19.0, 35.3], "zoom": 4.3},
            entities=base + [ent("Operation Stoneage", "Q3884018", role="20 November convoy"), ent("Second Battle of El Alamein", "Q153376", role="Allied victory", show=False)])
    st.state("routeam", line=chain(A1, A2))
    st.state("airzone", intensity=0.2)
    st.hide("gibforce")
    st.put("alexfleet", start=list(ALEX), at=list(GRAND), move="sail", via=A1[1:] + [(15.8, 35.0)]); conj(st)

    features = [
        city("valletta", VALLETTA, "Valletta", name="Valletta", qid="Q23800", kind="port"),
        city("catania", CATANIA, "Catania airfields", name="Catania", kind="city"),
        city("comiso", COMISO, "Comiso", name="Comiso", kind="city"),
        city("tripoli", TRIPOLI, "Tripoli", name="Tripoli", kind="port"),
        city("gibraltar", GIB, "Gibraltar", name="Gibraltar", kind="port"),
        city("alex", ALEX, "Alexandria", name="Alexandria", kind="port"),
        site("calabria", CALABRIA, "Action off Calabria, 9 July 1940", "Action off Calabria", "Q635150"),
        site("excess", EXCESS, "Operation Excess, January 1941", "Operation Excess", "Q2389095", conjectural=True),
        site("matapan", MATAPAN, "Cape Matapan, March 1941", "Battle of Cape Matapan", "Q544090"),
        site("halberd", HALBERD, "Operation Halberd, September 1941", "Operation Halberd", "Q3062545"),
        site("sirte", SIRTE, "Second Battle of Sirte, 22 March 1942", "Second Battle of Sirte", "Q243709"),
        site("calendar", TAQALI, "Operation Calendar, 20 April 1942", "Operation Calendar", "Q4354040"),
        site("harpoon", HARPOON, "Operation Harpoon, June 1942", "Operation Harpoon", "Q10130"),
        site("pedestal", PEDESTAL, "Operation Pedestal, August 1942", "Operation Pedestal", "Q1927362"),
        march("routegm", "Gibraltar convoys to Malta (reconstructed)", sea_chain(G1, G2), route_kind="voyage"),
        march("routeam", "Alexandria convoys to Malta (reconstructed)", sea_chain(A1, A2), route_kind="voyage"),
        march("lane", "Axis supply lane to Libya (approximate)", sea_chain(LANE), route_kind="trade"),
        region("airzone", "front", "Axis air-raid zone over Malta", hull(CATANIA, COMISO, MALTA, km=30), side="x"),
    ]
    return st.doc(
        schema=3, slug="siege-of-malta-world-war-ii", kind="campaign",
        entity={"name": "Siege of Malta (World War II)", "wikidata": "Q682452"},
        title="Siege of Malta, 1940–1942", date_label="June 1940 – November 1942", year=1940,
        period={"start": {"year": 1940, "month": 6}, "end": {"year": 1942, "month": 11}},
        camera={"center": [14.5, 36.2], "zoom": 4.4},
        intro="""From 11 June 1940 to 20 November 1942 the island of Malta, a British colony between Sicily and Libya, was bombed and cut off by Italian and German air and naval forces. Italy opened the siege from Sicilian bases; the Luftwaffe came in January 1941, left for the Soviet front, and returned under Kesselring in December 1941. Malta's aircraft, submarines and ships struck at the Axis supply lane to North Africa, so the island mattered far beyond its size. Convoys from Gibraltar and Egypt, among them Substance, Halberd and Pedestal, brought in food and fuel, and carriers flew in Hurricanes and later Spitfires to keep it fighting. The siege ended when Allied victories in Africa put air cover over the whole route.""",
        outcome="Allied victory: the island held, the Axis air offensive failed, and the Stoneage convoy of 20 November 1942 is seen as the end of the siege.",
        uncertainty="""Convoy and fleet tracks, fly-off points, the turn-back point of Vigorous and the Axis lane to Libya are reconstructed from named waypoints and are conjectural. The Operation Excess site is a guess, since its Wikidata point lies inland in Sicily. The air-raid zone is a schematic hull. Sources differ on how far the Italians shared in the air campaign: Sadkovich credits them with a large part of the damage and argues that the RAF preferred to credit its losses to the Germans. Loss tallies vary by author. The articles also disagree on details: the siege article dates Operation Calendar to 13 April and counts 11 merchant ships lost with Vigorous, where the operations' own articles give 20 April and two ships, followed here.""",
        legend=[{"swatch": "#1d4ed8", "label": "Allied convoy route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Axis air-raid zone", "style": "fill"},
                {"swatch": "#a16207", "label": "Axis supply lane", "style": "line"}],
        sources=[{"title": "Siege of Malta (World War II) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Malta_(World_War_II)", "kind": "web"},
                 {"title": "Operation Pedestal — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Pedestal", "kind": "web"},
                 {"title": "Second Battle of Sirte — Wikipedia", "url": "https://en.wikipedia.org/wiki/Second_Battle_of_Sirte", "kind": "web"},
                 {"title": "Operation Calendar — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Calendar", "kind": "web"},
                 {"title": "Operation Vigorous — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Vigorous", "kind": "web"}],
        sides=[{"id": "b", "name": "Britain and Malta", "color": "#1d4ed8", "polity": {"name": BRIT[0], "wikidata": BRIT[1]}},
               {"id": "x", "name": "Italy and Germany", "color": "#b91c1c", "polity": {"name": ITA[0], "wikidata": ITA[1]}}],
        units=[{"id": "raf", "side": "b", "kind": "group", "label": "RAF Malta"},
               {"id": "gibforce", "side": "b", "kind": "fleet", "label": "Gibraltar convoy and escort"},
               {"id": "alexfleet", "side": "b", "kind": "fleet", "label": "Alexandria fleet and convoys"},
               {"id": "airit", "side": "x", "kind": "group", "label": "Italian air force, Sicily"},
               {"id": "airde", "side": "x", "kind": "group", "label": "Luftwaffe, Sicily"},
               {"id": "regia", "side": "x", "kind": "fleet", "label": "Italian fleet"}],
        features=features,
    )


def offset_pt(p, east_m, north_m):
    from pipeline.map_stories.geo import offset
    return offset(p, east=east_m, north=north_m)
