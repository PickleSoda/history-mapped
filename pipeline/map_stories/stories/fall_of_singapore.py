"""Fall of Singapore, December 1941 - February 1942: the Malayan campaign and the battle for the island (schema 3, campaign).
Sources: Wikipedia 'Fall of Singapore' and 'Malayan campaign', read through `brief` and `research`.
Anchors: Kota Bharu, Singora, Pattani, Jitra, Penang, Ipoh, Slim River, Kuala Lumpur, Muar, Johor Bahru, Kranji, Tengah,
Alexandra Hospital, Changi from OSM/Wikidata points via `places`; the sinking site and the battle point from Wikidata P625.
Reconstructed: the unit positions between those anchors, the Japanese advance line, the shaded areas held by each step,
the landing beaches on the north-west coast of the island, Yong Peng, Endau, Gemas, Pasir Panjang and Fort Canning."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

KOTA_BHARU = (102.238, 6.125)
SINGORA = (100.593, 7.197)
PATTANI = (101.250, 6.868)
JITRA = (100.420, 6.267)
PENANG = (100.329, 5.414)
SUNGAI_PETANI = (100.49, 5.65)
IPOH = (101.090, 4.599)
SLIM = (101.402, 3.827)
KL = (101.694, 3.152)
SEREMBAN = (101.94, 2.72)
GEMAS = (102.61, 2.58)
GEMAS_ROAD = (102.48, 2.66)
MUAR = (102.567, 2.050)
BATU_PAHAT = (102.935, 1.847)
YONG_PENG = (103.06, 2.01)
ENDAU = (103.62, 2.65)
KUANTAN = (103.322, 3.797)
JOHOR_BAHRU = (103.765, 1.458)
CAUSEWAY = (103.768, 1.462)
KRANJI = (103.762, 1.425)
SEMBAWANG = (103.82, 1.45)
TENGAH = (103.709, 1.387)
SARIMBUN = (103.699, 1.435)
BULOH = (103.726, 1.444)
MURAI = (103.672, 1.410)
BUKIT_PANJANG = (103.77, 1.38)
BUKIT_TIMAH = (103.794, 1.328)
PASIR_PANJANG = (103.79, 1.28)
ALEXANDRA = (103.801, 1.287)
CITY = (103.85, 1.29)
FORD = (103.769, 1.3525)
CHANGI = (103.99, 1.389)
FARRER = (103.807, 1.317)
BRADDELL = (103.845, 1.345)
SINGAPORE = (103.85, 1.26)
FORCE_Z_SITE = (104.478, 3.56)

JAPAN = ("Empire of Japan", "Q188712")
UK = ("United Kingdom", "Q145")
RAJ = ("British Raj", "Q129286")
MALAYA = ("British Malaya", "Q871091")
AUS = ("Australia", "Q408")
STRAITS = ("Straits Settlements", "Q376178")

ADV1 = [SINGORA, JITRA]
ADV2 = [JITRA, SUNGAI_PETANI, IPOH, SLIM, KL]
ADV3 = [KL, SEREMBAN, GEMAS, YONG_PENG]
ADV4 = [YONG_PENG, JOHOR_BAHRU]


def build() -> dict:
    st = Story()

    st.step("landings", "Landings in Malaya and Thailand", "8 December 1941",
            """In the first hours of the Pacific War the Japanese 25th Army, under Tomoyuki Yamashita, landed at Kota Bharu on the north-east coast of Malaya and, with the 5th Division, at Singora and Pattani in Thailand. Thai troops resisted for some hours before agreeing a ceasefire. At about 04:00 seventeen bombers made the first raid on Singapore. Facing them was III Indian Corps, with no tanks and few modern fighters, convinced that the jungle was a barrier. From the first day the Japanese used air cover, light tanks and requisitioned bicycles to move faster than the defenders could form lines.""",
            date=when(1941, 12, end=(1941, 12)),
            camera={"center": [102.0, 5.2], "zoom": 5.6},
            entities=[ent(*JAPAN, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent(*MALAYA, role="colony defended", show=True),
                      ent("Tomoyuki Yamashita", "Q254004", role="commander of the 25th Army"),
                      ent("Malayan campaign", "Q696664", role="the campaign of which this was the opening")])
    st.put("jp5", at=list(SINGORA))
    st.put("jpeast", at=list(KOTA_BHARU))
    st.put("britn", at=list(JITRA))
    st.put("forcez", at=list(SINGAPORE))
    st.state("kotabharu", active=True)
    st.state("singora", active=True)
    st.state("singapore", active=True)
    st.state("jproute", active=True, line=chain(ADV1))
    st.state("held", active=True, area=hull(KOTA_BHARU, PATTANI, SINGORA, km=25))
    st.note(offset_n(KOTA_BHARU, 60), "Amphibious landing, 8 Dec", "event")

    st.step("forcez", "Prince of Wales and Repulse sunk", "10 December 1941",
            """Admiral Tom Phillips took the battleship Prince of Wales, the battlecruiser Repulse and four destroyers north from Singapore on 8 December to break up the expected landings. With no fighter cover they were found by Japanese land-based aircraft from Indochina, and both capital ships were sunk on 10 December off the east coast. The loss left the Malayan coast open to the invaders, who continued landing, while the British lost the only force that could have contested the sea around the peninsula.""",
            date=when(1941, 12, end=(1941, 12)),
            camera={"center": [103.0, 4.0], "zoom": 5.6},
            entities=[ent("Sinking of HMS Prince of Wales and HMS Repulse", "Q700569", role="naval battle", show=False),
                      ent(*JAPAN, role="attacker", show=True), ent(*UK, role="defender", show=True)])
    st.put("forcez", start=list(SINGAPORE), at=list(FORCE_Z_SITE), move="sail",
           via=[(104.0, 1.24), (104.25, 1.29), (104.45, 1.42), (104.42, 1.9), (104.3, 2.4)])
    conj(st)
    st.put("jpeast", at=list(KOTA_BHARU))

    st.step("jitra", "Jitra and Penang", "11-17 December 1941",
            """The Japanese drove south from Thailand with tanks and beat the Allied defenders at Jitra on 11 December, while the force at Kota Bharu pushed inland. The British were repeatedly outflanked on roads and coastal tracks and fell back down the west coast. Penang, bombed daily from 8 December, was abandoned on 17 December with its stores, boats and radio station left to the enemy. The evacuation of Europeans alone damaged British standing among the island's people, and some historians count it as the real moral collapse of British rule in the region.""",
            date=when(1941, 12, end=(1941, 12)),
            camera={"center": [101.0, 5.8], "zoom": 6.4},
            entities=[ent(*JAPAN, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent(*RAJ, role="supplied III Indian Corps", show=True)])
    st.hide("forcez")
    st.hide("jpeast")
    st.put("jp5", start=list(SINGORA), at=list(JITRA), move="advance")
    st.put("britn", start=list(JITRA), at=list(SUNGAI_PETANI), move="retreat")
    conj(st)
    st.state("jproute", line=chain(ADV1, [JITRA, PENANG]))
    st.state("penang", active=True, state="captured", by="japan")
    st.state("jitra", active=True)
    st.state("held", area=hull(KOTA_BHARU, PATTANI, SINGORA, JITRA, PENANG, km=25))

    st.step("slimriver", "Slim River and Kuala Lumpur", "January 1942",
            """Down the west coast the Japanese met Allied positions one after another and passed round each. At Slim River in early January a night attack with tanks wiped out most of two Indian brigades and cleared the road to Kuala Lumpur. Kuala Lumpur was entered without opposition on 11 January. Percival replaced the worn 11th Indian Division with the 8th Australian Division as the front moved toward Johor. Singapore island now lay less than 320 kilometres from the Japanese vanguard.""",
            date=when(1942, 1, end=(1942, 1)),
            camera={"center": [101.4, 4.0], "zoom": 6.2},
            entities=[ent(*JAPAN, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent("Arthur Percival", "Q19175", role="Malaya Command")])
    st.put("jp5", at=list(KL), move="advance", via=[IPOH, SLIM])
    st.put("britn", at=list(SEREMBAN), move="retreat", via=[IPOH, SLIM, KL], state="wavering")
    conj(st)
    st.state("jproute", line=chain(ADV1, ADV2))
    st.state("slim", active=True, state="contested")
    st.state("kl", active=True, state="captured", by="japan")
    st.state("held", area=hull(KOTA_BHARU, KUANTAN, KL, IPOH, PENANG, km=25))

    st.step("muar", "Gemas and Muar", "14-22 January 1942",
            """In Johor the Japanese met the Australians for the first time. At Gemas on 14 January an ambush at the Gemencheh bridge cost the Japanese 5th Division heavy losses, though the bridge was repaired within six hours. Next day the fight shifted to the Muar River on the west coast, where Takuma Nishimura's Imperial Guards, landing from the sea, outflanked the half-trained 45th Indian Brigade and destroyed it. Two Australian battalions sent to help were cut off near Bakri, and the survivors under Charles Anderson fought a four-day withdrawal. The wounded left at Parit Sulong were killed. Muar cost the Allies an estimated 3,000 casualties.""",
            date=when(1942, 1, end=(1942, 1)),
            camera={"center": [102.7, 2.4], "zoom": 7.2},
            entities=[ent(*JAPAN, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent(*AUS, role="8th Division at Gemas and Muar", show=True),
                      ent("Gordon Bennett", "Q1273653", role="commander of the 8th Australian Division")])
    st.put("aus8", at=list(GEMAS))
    st.put("jp5", at=list(GEMAS_ROAD), move="advance", via=[SEREMBAN])
    conj(st)
    st.put("jpguard", start=list(KL), at=list(MUAR), move="advance", via=[(101.95, 2.55), (102.25, 2.22)])
    conj(st)
    st.put("britn", at=list(YONG_PENG), move="retreat", via=[GEMAS])
    conj(st)
    st.state("jproute", line=chain(ADV1, ADV2, [KL, SEREMBAN, GEMAS]))
    st.state("muar", active=True, state="contested")
    st.state("gemas", active=True, state="contested")
    st.state("held", area=hull(KOTA_BHARU, KUANTAN, KL, MUAR, IPOH, PENANG, km=22))

    st.step("johor", "Withdrawal across the strait", "Late January 1942",
            """Late in January further landings at Endau on the east coast threatened the last defensive line in Johor, from Batu Pahat to Kluang and Mersing, and it was attacked along its whole length. On 27 January Percival won Wavell's permission to retreat to the island. The last organised forces crossed on 31 January, and engineers blew a gap about 21 metres wide in the causeway between Johor Bahru and Singapore. Fewer than two months after the first landings, the whole peninsula had been lost and the defenders were penned in the island fortress.""",
            date=when(1942, 1, end=(1942, 1)),
            camera={"center": [103.4, 2.0], "zoom": 7.8},
            entities=[ent(*JAPAN, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent("Archibald Wavell", "Q315540", role="Allied supreme commander in the theatre")])
    st.put("jp5", at=list(JOHOR_BAHRU), move="advance", via=[YONG_PENG])
    conj(st)
    st.put("jpguard", at=[103.79, 1.51], move="advance", via=[BATU_PAHAT])
    conj(st)
    st.put("britn", at=list(SEMBAWANG), move="retreat", via=[JOHOR_BAHRU])
    conj(st)
    st.put("aus8", at=list(TENGAH), move="retreat", via=[YONG_PENG, JOHOR_BAHRU])
    conj(st)
    st.state("jproute", line=chain(ADV1, ADV2, ADV3, ADV4))
    st.state("causeway", active=True, state="destroyed")
    st.state("johorbahru", active=True, state="captured", by="japan")
    st.state("held", area=hull(KOTA_BHARU, KUANTAN, KL, JOHOR_BAHRU, IPOH, PENANG, ENDAU, km=22))

    st.step("bombardment", "The island braced", "3-8 February 1942",
            """From 3 February Japanese guns and aircraft hit the island, badly disrupting communications between units and their commanders. Yamashita planned the attack from the Sultan of Johor's palace and the state secretariat, sure the British would not shell the palace, and Gordon Bennett did refuse permission to fire on it. Percival had put the 8th Australian Division's two brigades in the north-west, in swamp and creek country, and the fresh but raw 18th Division in the north-east. He expected the landing in the north-east, and Japanese feints encouraged that belief. A final bombardment of some 88,000 shells along the strait cut telephone lines and isolated the Australian forward posts.""",
            date=when(1942, 2, end=(1942, 2)),
            camera={"center": [103.78, 1.4], "zoom": 10.4},
            entities=[ent(*JAPAN, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent(*STRAITS, role="colony", show=True),
                      ent("Merton Beckwith-Smith", "Q3544837", role="commander of the 18th Division")])
    st.put("jp18", at=[103.68, 1.50])
    st.state("held", active=False)
    st.put("brit18", at=[103.87, 1.405])
    st.put("britn", at=list(SEMBAWANG))

    st.step("crossing", "Crossing the Johor Strait", "8-9 February 1942",
            """Shortly before 20:30 on 8 February the first waves of the 5th and 18th Divisions crossed in barges and collapsible boats. About 13,000 men struck the thin 22nd Australian Brigade near the Buloh and Murai rivers, with a further 10,000 landing after first light. The defenders numbered about 3,000, spread over creeks and mangrove, with no reserve. The British searchlights had been damaged or were not switched on. By 01:00 the Japanese were established, and the Australians were pulled back toward Tengah airfield and Ama Keng. The beaches are placed here from the described river mouths.""",
            date=when(1942, 2, end=(1942, 2)),
            camera={"center": [103.76, 1.43], "zoom": 11.1},
            entities=[ent(*JAPAN, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent(*AUS, role="22nd Brigade at the landing", show=True),
                      ent("Fall of Singapore", "Q296754", role="the battle")])
    st.put("jp5", start=list(JOHOR_BAHRU), at=list(BULOH), move="landing")
    conj(st)
    st.put("jp18", start=[103.68, 1.50], at=list(MURAI), move="landing")
    conj(st)
    st.put("aus8", at=list(TENGAH), state="engaged")
    st.state("front", active=True, area=hull(BULOH, SARIMBUN, MURAI, TENGAH, km=2.5))
    st.state("tengah", active=True, state="contested")

    st.step("kranji", "Kranji and the Jurong line", "10-11 February 1942",
            """A gap near Kranji let the Imperial Guards land armour and guns unopposed. On 10 February the Jurong line collapsed through withdrawals made on misread orders. Churchill cabled Wavell that commanders should die with their troops. A hastily raised X Battalion of Australian replacements was camped near Bukit Timah when the Japanese struck in the early hours of 11 February, and two thirds were lost. That day the Japanese took Bukit Timah, with the garrison's main food and fuel depots. Yamashita, short of supplies, bluffed Percival with a call to end his resistance.""",
            date=when(1942, 2, end=(1942, 2)),
            camera={"center": [103.77, 1.37], "zoom": 11.8},
            entities=[ent(*JAPAN, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent("Imperial Guard", "Q707181", role="landed at Kranji"),
                      ent("Winston Churchill", "Q8016", role="ordered a fight to the end")])
    st.put("jpguard", start=[103.79, 1.51], at=list(KRANJI), move="landing", via=[(103.765, 1.47)])
    conj(st)
    st.put("jp18", at=list(BUKIT_TIMAH), move="advance", via=[TENGAH])
    conj(st)
    st.put("jp5", at=list(BUKIT_PANJANG), move="advance")
    st.put("aus8", at=[103.80, 1.36], move="retreat", state="wavering")
    st.put("britn", at=[103.85, 1.39])
    st.put("brit18", at=[103.82, 1.40])
    st.state("front", area=hull(MURAI, SARIMBUN, BULOH, KRANJI, BUKIT_PANJANG, BUKIT_TIMAH, km=2.5))
    st.state("bukittimah", active=True, state="captured", by="japan")
    st.state("tengah", state="captured", by="japan")

    st.step("perimeter", "The last perimeter", "12-14 February 1942",
            """On the night of 12 to 13 February the defenders drew a perimeter of about 45 kilometres around the city at the eastern end of the island. Water was failing, the reservoirs were threatened, petrol and ammunition were short, and air raids hit a crowded city with few shelters. On 14 February the Malay Regiment fought the last battle before the surrender at Bukit Candu, and Japanese troops entered Alexandra Hospital, where patients and staff were killed. The Japanese too were near the end of their supplies.""",
            date=when(1942, 2, end=(1942, 2)),
            camera={"center": [103.82, 1.32], "zoom": 11.8},
            entities=[ent(*JAPAN, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent("Lewis Heath", "Q2915988", role="commander of III Indian Corps")])
    st.hide("jpguard")
    st.put("brit18", at=[103.84, 1.34])
    st.put("jp18", at=list(PASIR_PANJANG), move="advance", via=[(103.78, 1.31)])
    conj(st)
    st.put("jp5", at=[103.825, 1.362], move="advance")
    conj(st)
    st.put("britn", at=list(CITY), move="retreat", via=[(103.83, 1.38)])
    conj(st)
    st.put("aus8", at=[103.814, 1.306], move="retreat")
    st.state("front", area=hull(MURAI, KRANJI, (103.85, 1.39), BRADDELL, FARRER, PASIR_PANJANG, (103.72, 1.31), km=1.5))
    st.state("alexandra", active=True, state="burning")

    st.step("surrender", "The surrender", "15 February 1942",
            """At 09:30 on 15 February Percival met his senior commanders at Fort Canning and offered two courses: counter-attack for the reservoirs and depots, or surrender. All agreed that no counter-attack was possible, though post-war analysis suggests it might have succeeded. A delegation went under a white flag, and Percival was summoned to the Ford Motor Factory, where he formally surrendered shortly after 17:15. Fighting stopped at 20:30. About 80,000 of the garrison became prisoners, on top of some 50,000 taken in Malaya. Churchill called it the worst disaster and largest capitulation in British history.""",
            date=when(1942, 2, end=(1942, 2)),
            camera={"center": [103.82, 1.32], "zoom": 11.8},
            entities=[ent(*JAPAN, role="victor", show=True), ent(*UK, role="surrendered", show=True),
                      ent("Arthur Percival", "Q19175", role="surrendered the garrison"),
                      ent("Tomoyuki Yamashita", "Q254004", role="accepted the surrender")])
    st.put("britn", at=list(CITY), state="captured", by="japan")
    st.put("aus8", at=[103.814, 1.306], state="captured", by="japan")
    st.put("brit18", at=[103.84, 1.34], state="captured", by="japan")
    st.state("front", active=False)
    st.state("ford", active=True, state="held")
    st.state("singapore", state="captured", by="japan")

    st.step("sookching", "Occupation and Sook Ching", "18 February - 4 March 1942",
            """From 18 February the Japanese rounded up and screened Chinese men under arbitrary criteria. Those not cleared were killed in the Sook Ching, a purge carried out by Kempeitai and army detachments on Singapore's north-eastern beaches. Estimates of the civilian dead in the battle and the massacre run from 31,000 to 57,000, and for the whole campaign 20,000 to 83,000. Many prisoners were held at Changi, and thousands were shipped away as forced labour. Singapore stayed under Japanese rule until 1945, and Alan Warren writes that its fall shattered the British Empire's illusion of permanence.""",
            date=when(1942, 2, end=(1942, 3)),
            camera={"center": [103.9, 1.34], "zoom": 10.8},
            entities=[ent("Sook Ching massacre", "Q716144", role="mass killing"),
                      ent(*JAPAN, role="occupier", show=True), ent(*STRAITS, role="occupied colony", show=True)])
    st.state("sook", active=True, state="peak")

    features = [
        city("kotabharu", KOTA_BHARU, "Kota Bharu", name="Kota Bharu", kind="town"),
        city("singora", SINGORA, "Singora", name="Songkhla", kind="town"),
        city("jitra", JITRA, "Jitra", name="Jitra", kind="town"),
        city("penang", PENANG, "Penang", name="Penang", kind="port"),
        city("slim", SLIM, "Slim River", name="Slim River", kind="town"),
        city("kl", KL, "Kuala Lumpur", name="Kuala Lumpur", kind="city"),
        city("gemas", GEMAS, "Gemas", name="Gemas", kind="town"),
        city("muar", MUAR, "Muar", name="Muar", kind="town"),
        city("johorbahru", JOHOR_BAHRU, "Johor Bahru", name="Johor Bahru", kind="city"),
        city("singapore", CITY, "Singapore", name="Singapore", kind="port"),
        city("causeway", CAUSEWAY, "Johor-Singapore Causeway", kind="site"),
        city("tengah", TENGAH, "Tengah airfield", kind="site"),
        city("bukittimah", BUKIT_TIMAH, "Bukit Timah", kind="site"),
        city("alexandra", ALEXANDRA, "Alexandra Hospital", kind="site"),
        site("ford", FORD, "Ford factory, surrender, 15 Feb 1942", "Fall of Singapore", "Q296754"),
        site("sook", CHANGI, "Sook Ching killings", "Sook Ching massacre", "Q716144", conjectural=True),
        march("jproute", "Japanese advance, Dec 1941 - Jan 1942", chain(ADV1, ADV2, ADV3, ADV4), route_kind="campaign"),
        region("held", "extent", "Taken by the Japanese", hull(KOTA_BHARU, PATTANI, km=25), side="japan"),
        region("front", "front", "Fighting on the island", hull(BULOH, SARIMBUN, MURAI, TENGAH, km=2.5), side="japan"),
    ]
    return st.doc(
        schema=3, slug="fall-of-singapore", kind="campaign",
        entity={"name": "Fall of Singapore", "wikidata": "Q296754"},
        title="Fall of Singapore, 1941-1942", date_label="December 1941 - March 1942", year=1941,
        period={"start": {"year": 1941, "month": 12}, "end": {"year": 1942, "month": 3}},
        camera={"center": [102.5, 4.0], "zoom": 5.4},
        intro="""On 8 December 1941 the Japanese 25th Army under Tomoyuki Yamashita landed in Thailand and northern Malaya from bases in Indochina. Some 30,000 of its men then pushed down a peninsula that British planners had called impassable jungle, using tanks, aircraft, infiltration and bicycles. The sinking of the Prince of Wales and the Repulse on 10 December took the sea from the defenders, and Allied units were beaten one by one until the last of them crossed to Singapore, the main British base in the region, on 31 January. On 8 February the Japanese followed, and on 15 February Arthur Percival surrendered a garrison of about 85,000 men, the largest capitulation in British history. From Singora to the island's south coast the Japanese had advanced about 1,050 kilometres.""",
        outcome="Singapore's garrison of some 85,000 surrendered on 15 February 1942 and about 80,000 became prisoners. Japan held the island until 1945, and British prestige in Asia was severely undermined.",
        uncertainty="""The Japanese advance line, the shaded areas and every unit position between the named towns are reconstructed. The sources do not say which Japanese division landed on which beach; the Imperial Guards at Muar and the 18th Division at Pasir Panjang follow the commanders named in those battles' articles. Sungai Petani, Seremban, Yong Peng, Endau, Gemas and Pasir Panjang are placed from general knowledge, the landing beaches near the Buloh and Murai rivers are approximate, and the Sook Ching point stands for the north-eastern beaches. One passage dates the Endau landings to 20 January, another has the invasion fleet there attacked on 26 January. Prisoners taken at Singapore are given as about 80,000 in one place and nearly 85,000 in another. Japanese losses on the island were 1,713 to 1,714 killed and 2,772 to 3,378 wounded, and civilian deaths in the battle and the Sook Ching are put at 31,000 to 57,000. A wartime report by Wavell, released in 1992, blamed the Australians; John Coates judged that it lacked substance.""",
        legend=[{"swatch": "#dc2626", "label": "Japanese advance (reconstructed)", "style": "line"},
                {"swatch": "#fca5a5", "label": "Area taken by the Japanese", "style": "fill"}],
        sources=[{"title": "Fall of Singapore - Wikipedia", "url": "https://en.wikipedia.org/wiki/Fall_of_Singapore", "kind": "web"},
                 {"title": "Malayan campaign - Wikipedia", "url": "https://en.wikipedia.org/wiki/Malayan_campaign", "kind": "web"},
                 {"title": "Battle of Muar - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Muar", "kind": "web"},
                 {"title": "Battle of Pasir Panjang - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Pasir_Panjang", "kind": "web"},
                 {"title": "Sook Ching - Wikipedia", "url": "https://en.wikipedia.org/wiki/Sook_Ching", "kind": "web"}],
        sides=[{"id": "japan", "name": "Empire of Japan", "color": "#dc2626", "polity": {"name": JAPAN[0], "wikidata": JAPAN[1]}},
               {"id": "allies", "name": "British Empire and Commonwealth", "color": "#1d4ed8", "polity": {"name": UK[0], "wikidata": UK[1]}}],
        units=[{"id": "jp5", "side": "japan", "kind": "army", "label": "Japanese 5th Division"},
               {"id": "jpeast", "side": "japan", "kind": "army", "label": "Japanese landing force, Kota Bharu"},
               {"id": "jp18", "side": "japan", "kind": "army", "label": "Japanese 18th Division"},
               {"id": "jpguard", "side": "japan", "kind": "army", "label": "Imperial Guards"},
               {"id": "britn", "side": "allies", "kind": "army", "label": "III Indian Corps"},
               {"id": "aus8", "side": "allies", "kind": "army", "label": "8th Australian Division"},
               {"id": "brit18", "side": "allies", "kind": "army", "label": "British 18th Division"},
               {"id": "forcez", "side": "allies", "kind": "fleet", "label": "Force Z"}],
        features=features,
    )


def offset_n(pt, km):
    return (pt[0], pt[1] + km / 111.0)
