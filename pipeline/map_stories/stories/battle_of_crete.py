"""Battle of Crete, May 1941 — map story builder (schema 3, campaign).
Sources: Wikipedia, Battle of Crete (lead, Battle sectors, Retreat, Evacuation), read through `brief` and `research`.
Anchors: Maleme, Chania, Rethymno, Heraklion, Sfakia from OSM/Wikidata points via `places`; Crete P625.
Reconstructed: air approach lines from Greece, the retreat road to Sfakia, evacuation sea lanes, the German-held strips."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

MALEME = (23.847, 35.522)
CHANIA = (24.019, 35.512)
GALATAS = (23.963, 35.498)
SOUDA = (24.096, 35.496)
RETHYMNO = (24.474, 35.368)
HERAKLION = (25.133, 35.339)
SFAKIA = (24.136, 35.201)
SITIA = (26.112, 35.212)
KASTELLI = (23.659, 35.493)
ALIKIANOS = (23.91, 35.454)
STYLOS = (24.124, 35.432)
AGIOI_PANTES = (24.153, 35.401)
VRYSES = (24.2, 35.372)
ASKYFOU = (24.186, 35.297)
IMBROS = (24.17, 35.254)
ATHENS = (23.72, 37.95)
TATOI = (23.78, 38.1)
CORINTH = (22.95, 37.9)
RHODES = (28.22, 36.43)
ALEXANDRIA = (29.9, 31.2)

AIR_W = [ATHENS, (23.9, 36.7), (23.85, 35.8)]
AIR_R = [CORINTH, (23.6, 36.7), (24.4, 35.8), RETHYMNO]
AIR_H = [TATOI, (24.8, 36.8), (25.1, 35.8), HERAKLION]
ROAD = [CHANIA, SOUDA, STYLOS, AGIOI_PANTES, VRYSES, ASKYFOU, IMBROS, SFAKIA]
SEA_SF = [(24.14, 34.9), (25.5, 33.8), (27.8, 32.4), ALEXANDRIA]
SEA_HER = [(25.4, 35.7), (26.9, 35.3), (28.3, 33.8), ALEXANDRIA]
OCCUPIED_PTS = [(23.52, 35.28), (23.57, 35.63), (23.74, 35.7), (24.17, 35.6), (26.32, 35.32), (26.27, 35.0), (26.15, 34.96), (24.72, 34.9)]

DE = ("Nazi Germany", "Q7318")
UK = ("United Kingdom", "Q145")
NZ = ("Dominion of New Zealand", "Q2594990")
AU = ("Australia", "Q408")
IT = ("Kingdom of Italy", "Q172579")
CRETE = ("Crete", "Q34374")
STUDENT = ("Kurt Student", "Q76544")
FREYBERG = ("Bernard Freyberg", "Q334990")
LAYCOCK = ("Robert Laycock", "Q3099865")
KOCH = ("Walter Koch", "Q7965372")
MIMBELLI = ("Francesco Mimbelli", "Q1441142")


def build() -> dict:
    st = Story()
    st.step("garrison", "An island held after Greece", "May 1941", """After the fall of mainland Greece in April, about 42,000 British, Commonwealth and Greek troops, many of them evacuated without their heavy equipment, were gathered on Crete under the New Zealander Bernard Freyberg. Decrypted German signals revealed the plan, with landings near Maleme and Chania, Rethymno and Heraklion, though Freyberg also expected a landing from the sea and kept men on the coast. The defenders held the airfields at Maleme and Heraklion, the landing strip at Rethymno and the town of Chania. Around Athens the German 11th Air Corps under Kurt Student prepared to take the island by parachute and glider.""",
            date=when(1941, 5), camera={"center": [24.8, 36.2], "zoom": 6.2},
            entities=[ent(*UK, role="main defender", show=True), ent(*DE, role="attacker", show=True),
                      ent(*CRETE, role="the island"), ent(*FREYBERG, role="Allied commander"), ent(*STUDENT, role="German airborne commander")])
    for fid in ("maleme", "chania", "rethymno", "heraklion"):
        st.state(fid, active=True)
    st.put("nz-west", at=list(MALEME))
    st.put("all-reth", at=list(RETHYMNO))
    st.put("all-her", at=list(HERAKLION))
    st.put("ger-west", at=list(ATHENS))
    st.put("ger-reth", at=list(CORINTH))
    st.put("ger-her", at=list(TATOI))
    for u, p in (("ger-mtn", [23.85, 35.8]), ("convoy", [23.7, 37.1]), ("rn-force", [24.4, 36.9]), ("ital", list(RHODES)), ("rn-evac", list(HERAKLION))):
        st.put(u, at=p)
        st.hide(u)

    st.step("west-drop", "Parachutes over Maleme and Chania", "20 May 1941, morning", """At eight in the morning transport aircraft dropped paratroopers and towed gliders around Maleme airfield and the Chania area. The New Zealand battalions holding the airfield and Greek troops near Chania met them with heavy fire; one German battalion lost 400 of its 600 men killed on the first day, and many gliders were hit by mortar fire as they landed. Some Germans came down wide, west of Maleme and in Prison Valley near Chania; they were contained, but the defenders had to turn to face them. At Kastelli Greek troops and armed civilians routed a detachment. Towards evening the Germans pushed the New Zealanders back from Hill 107, which overlooks the airfield.""",
            date=when(1941, 5), camera={"center": [23.9, 35.6], "zoom": 8.6},
            entities=[ent(*DE, show=True), ent(*NZ, role="defended Maleme"), ent(*KOCH, role="led a glider battalion against Maleme")])
    st.state("air-west", active=True, line=chain(AIR_W + [MALEME]))
    st.put("ger-west", at=[23.88, 35.51], move="spread", via=AIR_W[1:]); conj(st)
    st.state("kastelli", active=True)

    st.step("east-drop", "Rethymno and Heraklion", "20 May 1941, afternoon", """In the afternoon a second wave of aircraft brought paratroopers to Rethymno at 16:15 and Heraklion at 17:30. The sector was held by the British 14th Brigade, the 2/4th Australian Battalion and Greek battalions, and at Heraklion the defenders were waiting. The Germans broke into Heraklion, taking the Greek barracks and the docks, but Greek counter-attacks won both back. At nightfall no German objective was secure. The plan to strike at four points for surprise, not at one in strength, seemed to have failed, though the Germans did not yet know why.""",
            date=when(1941, 5), camera={"center": [24.8, 35.5], "zoom": 8.0},
            entities=[ent(*UK, show=True), ent(*AU, role="2/4th Battalion, Rethymno–Heraklion sector"), ent(*DE, show=True)])
    st.state("air-reth", active=True, line=chain(AIR_R))
    st.state("air-her", active=True, line=chain(AIR_H))
    st.put("ger-reth", at=[24.5, 35.36], move="spread", via=AIR_R[1:-1]); conj(st)
    st.put("ger-her", at=[25.1, 35.33], move="spread", via=AIR_H[1:-1]); conj(st)
    st.state("reth-front", active=True, area=hull((24.4, 35.38), (24.55, 35.38), (24.5, 35.33), km=3))
    st.state("her-front", active=True, area=hull((25.05, 35.34), (25.2, 35.35), (25.12, 35.32), km=3))

    st.step("maleme-falls", "Maleme airfield is lost", "21 May 1941", """During the night the 22nd New Zealand Battalion pulled back from Hill 107 after broken communications led its commander to think his western companies were overrun. Its westernmost company learned of this only in the morning and withdrew too, leaving the airfield undefended. In Athens Student decided to concentrate on Maleme, where most progress had been made, and Ju 52 transports began flying in units of the 5th Mountain Division while the Allies kept shelling the area. A counter-attack ordered for that night started hours late and failed in daylight under German air attack. Holding this one airstrip let the attackers reinforce the island.""",
            date=when(1941, 5), camera={"center": [23.95, 35.55], "zoom": 9.5},
            entities=[ent(*NZ, role="lost Hill 107"), ent(*DE, show=True), ent(*STUDENT, role="decided to concentrate on Maleme")])
    st.state("maleme", state="captured", by="ger")
    st.state("hold-west", active=True, area=hull(MALEME, (23.9, 35.55), (23.93, 35.51), km=5))
    st.put("nz-west", at=[23.98, 35.5], move="retreat")
    st.put("ger-mtn", start=[23.85, 35.8], at=[23.85, 35.515], move="landing"); conj(st)
    st.put("ger-west", at=[23.9, 35.51], move="advance")

    st.step("sea-night", "The Royal Navy turns back the sea convoy", "21 May 1941, night", """A flotilla of about twenty caiques carrying German reinforcements, escorted by the Italian torpedo boat Lupo, sailed for the coast near Maleme. Before midnight Rear-Admiral Glennie's Force D, three light cruisers and four destroyers, intercepted it. The convoy turned back after losing more than half its boats, though Francesco Mimbelli's escort saved about two thirds of the more than two thousand men. Only a caique and a cutter reached the island. The next morning a second convoy was also forced to abort its landing, leaving the Germans to depend on the airlift to Maleme.""",
            date=when(1941, 5), camera={"center": [23.9, 36.2], "zoom": 7.4},
            entities=[ent(*UK, role="Royal Navy Force D", show=True), ent(*IT, role="escorted the convoy", show=True), ent(*MIMBELLI, role="Italian escort commander")])
    st.put("convoy", start=[23.7, 37.1], at=[23.8, 35.95], move="sail", via=[(23.6, 36.6)]); conj(st)
    st.put("rn-force", start=[24.4, 36.9], at=[23.9, 36.05], move="attack", via=[(24.1, 36.5)]); conj(st)
    st.state("sea-lane", active=True, line=sea_chain([(23.7, 37.1), (23.6, 36.6), (23.8, 35.95)]))

    st.step("air-losses", "Ships against aircraft", "22 May – 23 May 1941", """On 22 May German bombers sank the cruisers Gloucester and Fiji and the destroyer Greyhound, and hit the battleships Warspite and Valiant, while the fleet hunted the invasion convoys. On the night of 22/23 May Mountbatten's destroyers attacked a German convoy off Cape Spatha, but rounding the western end of the island Kelly and Kashmir were sunk by Stukas. The navy had stopped a seaborne landing, but the losses were so heavy that on 23 May Admiral Cunningham signalled that daylight operations could no longer continue; the Chiefs of Staff demurred.""",
            date=when(1941, 5), camera={"center": [23.4, 35.9], "zoom": 7.6},
            entities=[ent(*UK, role="Mediterranean Fleet", show=True), ent(*DE, role="Luftwaffe air attack", show=True)])
    st.put("rn-force", at=[23.2, 35.7], move="retreat", via=[(23.6, 36.1)]); conj(st)
    st.hide("convoy")

    st.step("galatas", "The western line gives way", "23 May – 26 May 1941", """After the failed counter-attack of 22 May the defenders around Maleme fell back eastward to avoid being outflanked, and fresh German mountain troops pressed on towards Chania. In the far west, after air attacks on 24 May, a German mountain engineer battalion advanced on Kastelli, where the 1st Greek Regiment, with 600 rifles for 1,000 ill-trained men, fought on until 26 May. Near Alikianos the 8th Greek Regiment and local volunteers held out until 27 May. Rethymno and Heraklion stayed in Allied hands. Two German light tanks shipped from Piraeus were landed in the Gulf of Kissamos only on 28 May and played no decisive part.""",
            date=when(1941, 5), camera={"center": [23.9, 35.5], "zoom": 9.0},
            entities=[ent(*DE, show=True), ent(*NZ, role="fell back from Maleme")])
    st.state("kastelli", state="captured", by="ger")
    st.state("alikianos", active=True)
    st.state("hold-west", area=hull(MALEME, GALATAS, KASTELLI, (23.95, 35.58), km=6))
    st.put("ger-mtn", at=[23.96, 35.5], move="advance"); conj(st)
    st.put("ger-west", at=[23.93, 35.505], move="advance")
    st.put("nz-west", at=[24.05, 35.47], move="retreat")

    st.step("layforce", "Layforce and 42nd Street", "26 May – 27 May 1941", """On the night of 26/27 May about 800 commandos of Layforce under Robert Laycock landed at Souda Bay to fight rearguard actions while the garrison was evacuated. German mountain troops had blocked the road between Souda and Chania; on the morning of the 27th the Maori Battalion and two Australian battalions cleared it in a bayonet charge, afterwards called the Battle of 42nd Street. At 8:42 that morning General Wavell told the Prime Minister that the battle was lost, and Freyberg ordered his troops to withdraw to the south coast to be taken off. The garrisons at Souda and Beritania began to fall back along the road towards Sfakia.""",
            date=when(1941, 5), camera={"center": [24.1, 35.45], "zoom": 9.6},
            entities=[ent(*LAYCOCK, role="led Layforce"), ent(*NZ, role="Maori Battalion cleared the road"), ent(*AU, role="Australian battalions in the charge"), ent(*FREYBERG, role="ordered the retreat")])
    st.state("souda", active=True)
    st.put("nz-west", at=list(SOUDA), move="retreat")
    st.state("retreat-road", active=True, line=chain(ROAD[:3]))
    conj(st)

    st.step("sfakia-road", "The road to Sfakia", "27 May – 28 May 1941", """Under air and artillery attack, the retreating columns climbed past Askyfou, where troops ringed a crater called the Saucer against a parachute drop, and on towards the Imbros Gorge. On 28 May at Stylos the 5th New Zealand Brigade fought a rearguard action, covered by two companies of the Maori Battalion. Laycock's detachment of Layforce was cut off near Babali Khani (Agioi Pantes); Laycock escaped in a tank, but most of his men were killed or captured. The same day about 3,000 Italian troops from Rhodes landed at Sitia in the east, when the campaign was already decided, and advanced west mostly unopposed.""",
            date=when(1941, 5), camera={"center": [24.6, 35.35], "zoom": 8.3},
            entities=[ent(*IT, role="landed at Sitia", show=True), ent(*DE, show=True)])
    st.state("sitia", active=True, state="captured", by="ita")
    st.state("retreat-road", line=chain(ROAD))
    st.put("nz-west", at=list(IMBROS), move="retreat", via=ROAD[2:6]); conj(st)
    st.put("ger-mtn", at=[24.11, 35.44], move="advance", via=[SOUDA]); conj(st)
    st.put("ger-west", at=list(CHANIA), move="advance")
    st.put("ital", start=list(RHODES), at=list(SITIA), move="landing", via=[(27.2, 35.9)]); conj(st)

    st.step("heraklion-evac", "The Heraklion garrison embarks", "28 May – 29 May 1941", """On the night of 28/29 May more than 4,000 troops were taken off at Heraklion by ships of the Royal Navy. On the voyage back to Egypt the force was attacked for hours by dive bombers, with ships sunk and damaged and many sailors and soldiers killed. Italian bombers had damaged the destroyer Imperial beyond repair on 28 May, and Stukas sank the destroyer Hereward on the 29th. The same night four destroyers took 1,100 soldiers from Sfakia on the south coast.""",
            date=when(1941, 5), camera={"center": [25.4, 35.3], "zoom": 7.4},
            entities=[ent(*UK, role="Royal Navy evacuation", show=True), ent(*AU, role="2/4th Battalion, Heraklion sector")])
    st.state("sea-her", active=True, line=sea_chain([HERAKLION] + SEA_HER))
    st.hide("all-her")
    st.put("rn-evac", start=list(HERAKLION), at=[26.0, 35.54], move="sail", via=[(25.4, 35.7)]); conj(st)

    st.step("sfakia-evac", "Embarking from Sfakia", "29 May – 31 May 1941", """Most of the troops were embarked at Sfakia on the south coast. About 6,000 men were taken off by cruisers and destroyers on the night of 29 May, and two destroyers carried another 1,400 on the night of 30/31 May. On the night of 31 May Cunningham sent the cruiser Phoebe with four smaller vessels to bring more than 3,500 troops to Alexandria. At Rethymno, Colonel Campbell was forced to surrender his contingent, and on the night of 30 May German motorcycle troops linked up with the Italians who had landed at Sitia. Thousands of men were still waiting at Sfakia.""",
            date=when(1941, 5), camera={"center": [24.6, 35.0], "zoom": 7.4},
            entities=[ent(*UK, role="Royal Navy", show=True), ent(*NZ, role="New Zealand troops on the retreat to Sfakia")])
    st.state("rethymno", state="captured", by="ger")
    st.state("heraklion", state="captured", by="ger")
    st.put("ger-her", at=[25.12, 35.34], move="advance")
    st.state("sea-sf", active=True, line=sea_chain([SFAKIA] + SEA_SF))
    st.hide("rn-evac")
    st.put("rn-evac", start=list(SFAKIA), at=[24.14, 34.85], move="sail"); conj(st)
    st.hide("all-reth")

    st.step("surrender", "Surrender and occupation", "1 June 1941", """On 1 June the remaining 5,000 defenders at Sfakia surrendered. About 18,600 of the 32,000 British and Commonwealth troops had been evacuated, but some 12,000 of them and over 5,000 Greeks were captured. The British official historians put German killed, wounded and missing at 6,116, and the US Army Center of Military History concluded that military historians accept 6,000 to 7,000; the official historians counted 284 German aircraft lost. Hitler concluded that the days of the airborne corps were over and afterwards used paratroopers as ground troops. Crete became Fortress Crete, and a long occupation followed, with Cretan resistance and reprisals against civilians.""",
            date=when(1941, 6), camera={"center": [24.9, 35.3], "zoom": 7.4},
            entities=[ent(*DE, role="occupied Crete", show=True), ent(*CRETE, role="the island"), ent(*IT, role="held the east with Germany", show=True)])
    st.state("sfakia", active=True, state="captured", by="ger")
    st.state("occupied", active=True, area=hull(*OCCUPIED_PTS, km=5))
    st.put("ger-mtn", at=[24.15, 35.22], move="advance"); conj(st)
    st.put("ger-west", at=[24.5, 35.36], move="march", via=[(24.26, 35.36)]); conj(st)
    st.hide("nz-west")

    features = [
        city("maleme", MALEME, "Maleme", name="Maleme", kind="town"),
        city("chania", CHANIA, "Chania", name="Chania", kind="port"),
        city("rethymno", RETHYMNO, "Rethymno", name="Rethymno", kind="port"),
        city("heraklion", HERAKLION, "Heraklion", name="Heraklion", kind="port"),
        city("sfakia", SFAKIA, "Sfakia", name="Sfakia", kind="port"),
        city("sitia", SITIA, "Sitia", name="Sitia", kind="port"),
        city("kastelli", KASTELLI, "Kastelli", name="Kastelli", kind="town"),
        city("alikianos", ALIKIANOS, "Alikianos", name="Alikianos", kind="site"),
        city("souda", SOUDA, "Souda Bay", name="Souda Bay", kind="port"),
        march("air-west", "Airlift to Maleme (reconstructed)", chain(AIR_W + [MALEME]), route_kind="campaign"),
        march("air-reth", "Airlift to Rethymno (reconstructed)", chain(AIR_R), route_kind="campaign"),
        march("air-her", "Airlift to Heraklion (reconstructed)", chain(AIR_H), route_kind="campaign"),
        march("sea-lane", "Caique convoy and Force D (reconstructed)", sea_chain([(23.7, 37.1), (23.6, 36.6), (23.8, 35.95)]), route_kind="voyage"),
        march("retreat-road", "Retreat to Sfakia (reconstructed)", chain(ROAD), route_kind="campaign"),
        march("sea-her", "Heraklion evacuation lane (reconstructed)", sea_chain([HERAKLION] + SEA_HER), route_kind="voyage"),
        march("sea-sf", "Sfakia evacuation lane (reconstructed)", sea_chain([SFAKIA] + SEA_SF), route_kind="voyage"),
        region("hold-west", "front", "Fighting at Maleme and Chania (approximate)", hull(MALEME, GALATAS, km=4), side="ger"),
        region("reth-front", "front", "Rethymno airstrip fighting", hull((24.45, 35.37), (24.5, 35.37), km=3), side="ger"),
        region("her-front", "front", "Heraklion fighting", hull((25.1, 35.34), (25.17, 35.34), km=3), side="ger"),
        region("occupied", "extent", "Axis-held Crete after 1 June (approximate)", hull(*OCCUPIED_PTS, km=5), side="ger"),
    ]
    return st.doc(
        schema=3, slug="battle-of-crete", kind="campaign",
        entity={"name": "Battle of Crete", "wikidata": "Q153316"},
        title="The Battle of Crete, May 1941", date_label="20 May – 1 June 1941", year=1941,
        period={"start": {"year": 1941, "month": 5}, "end": {"year": 1941, "month": 6}},
        camera={"center": [24.8, 36.0], "zoom": 6.4},
        intro="""In May 1941, soon after taking mainland Greece, Germany tried to capture an island from the air. Operation Mercury sent parachutists and glider troops from airfields around Athens and in southern Greece against Crete, defended by about 42,000 British, Commonwealth and Greek troops, with Cretan civilians. The first day went badly for the attackers, who suffered heavy casualties and secured none of their objectives at Maleme, Chania, Rethymno and Heraklion. Then a misread situation on Hill 107 let them seize Maleme airfield and bring in mountain troops. The Royal Navy stopped a sea landing but lost many ships to air attack. Within a week the defenders were retreating to Sfakia, and by 1 June the island was lost.""",
        outcome="Germany took Crete at heavy cost; the Royal Navy evacuated about 18,600 of the 32,000 British and Commonwealth troops from Heraklion and Sfakia, and the rest surrendered or joined the Cretan resistance.",
        uncertainty="The air approach lines, the retreat road to Sfakia, the evacuation sea lanes and the German-held areas are reconstructions; unit positions are approximate. German killed, wounded and missing are put at 6,116 by the British official historians (Playfair, 1956) and at 6,698 by Davin; the US Army Center of Military History concluded that military historians accept 6,000 to 7,000. A total of 5,894 is also given, without a named source, and higher figures published after the battle, up to Buckley's 16,800, are regarded as exaggerated. Greek strength is put at about 9,000 by May and 10,200 on 17 May. Who was to blame for the loss of Maleme is disputed; Brigadiers Hargest and Vasey and Lieutenant-Colonel Cremor criticised Freyberg. Layforce is described as landing at Souda Bay on the night of 26/27 May, but also as having been sent to Crete by way of Sfakia.",
        legend=[{"swatch": "#dc2626", "label": "German advance or airlift", "style": "line"},
                {"swatch": "#2563eb", "label": "Allied retreat and evacuation (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Fighting or German-held area", "style": "fill"}],
        sources=[{"title": "Battle of Crete — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Crete", "kind": "web"}],
        sides=[{"id": "ger", "name": "Germany", "color": "#dc2626", "polity": {"name": DE[0], "wikidata": DE[1]}},
               {"id": "allied", "name": "Allied defenders", "color": "#2563eb", "polity": {"name": UK[0], "wikidata": UK[1]}},
               {"id": "ita", "name": "Italy", "color": "#16a34a", "polity": {"name": IT[0], "wikidata": IT[1]}}],
        units=[{"id": "ger-west", "side": "ger", "kind": "army", "label": "German paratroopers, Maleme and Chania"},
               {"id": "ger-reth", "side": "ger", "kind": "army", "label": "German paratroopers, Rethymno"},
               {"id": "ger-her", "side": "ger", "kind": "army", "label": "German paratroopers, Heraklion"},
               {"id": "ger-mtn", "side": "ger", "kind": "army", "label": "German mountain troops"},
               {"id": "convoy", "side": "ger", "kind": "fleet", "label": "Caique convoy"},
               {"id": "nz-west", "side": "allied", "kind": "army", "label": "New Zealand and Australian troops"},
               {"id": "all-reth", "side": "allied", "kind": "army", "label": "Rethymno garrison"},
               {"id": "all-her", "side": "allied", "kind": "army", "label": "Heraklion garrison"},
               {"id": "rn-force", "side": "allied", "kind": "fleet", "label": "Royal Navy squadron"},
               {"id": "rn-evac", "side": "allied", "kind": "fleet", "label": "Royal Navy evacuation ships"},
               {"id": "ital", "side": "ita", "kind": "army", "label": "Italian landing force"}],
        features=features,
    )
