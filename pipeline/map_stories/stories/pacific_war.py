"""The Pacific War, 1941-1945 — map story builder (schema 3, war).
Sources: the Wikipedia articles Pacific War and its battle articles, read through `brief` and `research`.
Anchors: battle sites and towns from their P625 or OSM points (brief, places); Midway uses the atoll point, not the
Wikidata region point. Reconstructed: every fleet and army track, the Japanese-held zone and the Allied front areas."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

PEARL = (-157.97, 21.36)
HONOLULU_AREA = PEARL
MANILA = (120.98, 14.59)
LINGAYEN = (120.23, 16.21)
BATAAN = (120.42, 14.67)
CORREGIDOR = (120.57, 14.38)
HONGKONG = (114.16, 22.28)
KOTA_BHARU = (102.24, 6.12)
KL = (101.69, 3.15)
SINGAPORE = (103.85, 1.29)
BATAVIA = (106.84, -6.18)
RANGOON = (96.16, 16.80)
RABAUL = (152.17, -4.20)
MORESBY = (147.16, -9.47)
# Coral Sea: between the carrier forces' 7-8 May positions in the battle article (Japanese ~100 nmi east of
# Rossel Island, TF 17 ~180 nmi south-east of the Louisiades); the stored P625 (16°16'S 162°20'E) is the 1 May
# rendezvous of TF 17 and TF 11, ~700 km from the fighting.
CORAL = (156.0, -12.2)
JP_CS = (155.6, -10.6)
US_CS = (156.4, -13.7)
TOROKINA = (155.04, -6.25)
MUNDA = (157.25, -8.33)
LAE = (146.99, -6.73)
CAPE_GLOUCESTER = (148.42, -5.44)
MOULMEIN = (97.63, 16.49)
THATON = (97.37, 16.91)
SITTANG = (97.0, 17.38)
PEGU = (96.48, 17.33)
TOUNGOO = (96.43, 18.94)
TAUNGGYI = (97.03, 20.78)
LASHIO = (97.75, 22.94)
SAN_FERNANDO = (120.69, 15.03)
DINALUPIHAN = (120.46, 14.87)
TAMU = (94.39, 24.19)
HOMALIN = (94.92, 24.87)
UKHRUL = (94.36, 25.10)
SAN_BERNARDINO = (124.24, 12.62)
OFF_SAMAR = (126.1, 11.7)
TULAGI = (160.15, -9.10)
HENDERSON = (160.05, -9.43)
SAVO = (159.82, -9.13)
MIDWAY = (-177.37, 28.23)
TARAWA = (172.98, 1.43)
KWAJALEIN = (167.48, 9.40)
SAIPAN = (145.75, 15.18)
GUAM = (144.77, 13.45)
TRUK = (151.78, 7.42)
LEYTE_GULF = (125.36, 10.37)
IWO = (141.32, 24.78)
OKINAWA = (127.9, 26.5)
HAGUSHI = (127.72, 26.35)
HIROSHIMA = (132.45, 34.39)
NAGASAKI = (129.88, 32.75)
TOKYO_BAY = (139.85, 35.47)
IMPHAL = (93.95, 24.82)
KOHIMA = (94.10, 25.66)
DARWIN = (130.84, -12.46)
TARAKAN = (117.63, 3.30)
BALIKPAPAN = (116.83, -1.27)
SHENYANG = (123.43, 41.80)
WAKE = (166.62, 19.29)
CHONGQING = (106.55, 29.57)
COLOMBO = (79.85, 6.94)
TOKYO = (139.75, 35.68)
JAPAN_SEAS = (137.0, 33.0)

JP = ("Empire of Japan", "Q188712")
US = ("United States", "Q30")
UK = ("United Kingdom", "Q145")
AUS = ("Australia", "Q408")
NL = ("Netherlands", "Q55")
ROC = ("Republic of China", "Q13426199")
USSR = ("Soviet Union", "Q15180")
THAI = ("Thailand", "Q869")


def build() -> dict:
    st = Story()

    # 1 ── Pearl Harbor
    # Kido Butai departed Hitokappu Bay on Etorofu in the Kuril Islands (Pearl Harbor article); the start is placed
    # off Etorofu's Pacific coast from the coastline data, not from a stored point.
    L_PEARL = [(147.72, 44.96), (170.0, 41.0), (-175.0, 36.0), (-165.0, 27.0), (-158.0, 22.5)]
    st.step("pearl-harbor", "Strike on Pearl Harbor", "7 December 1941",
            """In the early hours of 7 December 1941, Hawaiian time, Japanese carrier aircraft hit the US Pacific Fleet's anchorage at Pearl Harbor. Eight American battleships were put out of action, 188 aircraft were destroyed and 2,403 Americans died. Tokyo hoped the shock would push Washington towards a negotiated settlement. It did the opposite: opposition to war in the United States vanished, and on 8 December the United States, Britain, Canada and the Netherlands declared war on Japan, with Australia following the next day. The three American carriers were at sea, and vital naval infrastructure, the submarine base and the signals intelligence units were unscathed.""",
            date=when(1941, 12), camera={"center": [175.0, 28.0], "zoom": 2.6},
            entities=[ent("Attack on Pearl Harbor", "Q52418", role="opening blow", show=False),
                      ent(*JP, role="attacker", show=True), ent(*US, role="defender", show=True)])
    st.state("r-pearl", active=True, line=chain(L_PEARL))
    st.state("pearl", active=True, state="burning")
    st.put("jp-carriers", start=list(L_PEARL[0]), at=[-158.5, 22.8], move="sail", via=L_PEARL[1:-1])
    conj(st)

    # 2 ── The same day: Southeast Asia and the western Pacific
    L_MALAYA = [(103.8, 9.0), (102.6, 7.2), KOTA_BHARU]
    L_HK = [(113.0, 23.5), HONGKONG]
    st.step("first-wave", "Simultaneous attacks across the region", "7-25 December 1941",
            """Within hours the attacks spread across the western Pacific. Japanese bombers struck Luzon on 8 December and destroyed 103 American aircraft, more than half the US air strength in the Philippines. Japan invaded Thailand, which surrendered within hours and formally allied with Japan on 21 December. Penang fell on 19 December, Hong Kong on 25 December, and Guam and Wake were seized at about the same time. Off Malaya on 10 December air attack sank the British battleship Prince of Wales and the battlecruiser Repulse. Britain, Australia and the Dutch, already stretched by war with Germany, could offer little more than token resistance.""",
            date=when(1941, 12, end=(1941, 12)), camera={"center": [118.0, 15.0], "zoom": 3.4},
            entities=[ent(*JP, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent(*THAI, role="overrun, then allied to Japan", show=True),
                      ent("Battle of Wake Island", "Q1141380", role="Japanese landing"),
                      ent("Battle of Hong Kong", "Q697059", role="fell 25 December")])
    st.hide("jp-carriers")
    st.state("r-malaya", active=True, line=sea_chain(L_MALAYA))
    st.state("r-hk", active=True, line=chain(L_HK))
    st.state("hongkong", active=True, state="captured", held_by="j")
    st.state("wake", active=True, state="captured", held_by="j")
    st.state("guam", active=True, state="captured", held_by="j")
    st.state("manila", active=True, state="contested")
    st.put("jp-malaya", start=list(L_MALAYA[0]), at=list(KOTA_BHARU), move="landing", via=L_MALAYA[1:-1])
    conj(st)

    # 3 ── Philippines
    L_LUZON = [LINGAYEN, (120.6, 15.6), SAN_FERNANDO, DINALUPIHAN, BATAAN]
    st.step("philippines", "The Philippines: Luzon, Bataan, Corregidor", "December 1941 - May 1942",
            """The main Japanese landings on Luzon came on 22 and 24 December 1941, and Japanese troops entered Manila unopposed on 2 January 1942. The American and Filipino defenders pulled back to the Bataan peninsula and the fortress island of Corregidor, where they held out for months. The Battle of Bataan lasted from January to April 1942, and Japanese operations in the Philippines concluded in early May with the fall of Corregidor. The campaign took the Japanese far longer than planned and bought the Allies time, though the defenders were cut off from resupply. The islands remained occupied until the American return in late 1944.""",
            date=when(1941, 12, 22, end=(1942, 5)), camera={"center": [121.0, 14.8], "zoom": 6.0},
            entities=[ent("Philippines campaign", "Q696462", role="campaign", show=False),
                      ent("Battle of Bataan", "Q703482", role="peninsula defence"),
                      ent(*JP, role="attacker", show=True), ent(*US, role="defender", show=True)])
    st.state("r-luzon", active=True, line=chain(L_LUZON))
    st.state("manila", active=True, state="captured", held_by="j")
    st.state("bataan", active=True, state="captured", held_by="j")
    st.hide("jp-malaya")
    st.put("jp-luzon", start=list(LINGAYEN), at=list(BATAAN), move="advance", via=L_LUZON[1:-1])
    conj(st)

    # 5 ── Burma and Indian Ocean
    L_BURMA = [MOULMEIN, THATON, SITTANG, PEGU, RANGOON]
    L_LASHIO = [PEGU, TOUNGOO, TAUNGGYI, LASHIO]
    st.step("burma-ceylon", "Burma overrun; raid into the Indian Ocean", "January-May 1942",
            """In Burma the Japanese captured Moulmein on 31 January and occupied Rangoon on 8 March. The Burma Road, the Western Allies' supply line to Chinese Nationalist forces, was cut when they took Lashio. A Chinese division rescued 7,000 encircled British soldiers at Yenangyaung in April, but the Allies still had to fall back, the British to Imphal, which they reached in May as the monsoon halted operations. In March and April a Japanese carrier force raided the Indian Ocean, striking British bases in Ceylon and sinking the carrier Hermes, which forced the Royal Navy to withdraw to the western part of the ocean.""",
            date=when(1942, 1, end=(1942, 5)), camera={"center": [92.0, 16.0], "zoom": 4.4},
            entities=[ent("Burma campaign", "Q221519", role="campaign", show=False),
                      ent(*JP, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent(*ROC, role="ally in Burma", show=True)])
    st.hide("jp-luzon")
    st.state("r-burma", active=True, line=chain(L_BURMA))
    st.state("r-lashio", active=True, line=chain(L_LASHIO))
    st.state("rangoon", active=True, state="captured", held_by="j")
    st.put("jp-burma", start=list(MOULMEIN), at=list(LASHIO), move="advance", via=L_BURMA[1:-2] + L_LASHIO[:-1])
    st.state("zone", area=hull(HONGKONG, MANILA, BATAVIA, SINGAPORE, RANGOON, (96.1, 21.0), km=120))
    conj(st)

    # 4 ── Singapore, Java
    L_PEN = [KOTA_BHARU, (102.5, 4.0), KL, (103.3, 1.9), (103.77, 1.4)]
    L_JAVA = [(109.5, 4.5), (108.5, 0.3), (109.35, -1.5), (109.2, -2.6), (108.4, -4.8), (106.95, -5.85), BATAVIA]
    st.step("singapore-java", "Singapore falls; the Dutch East Indies collapse", "February-March 1942",
            """The Japanese drove down the Malay peninsula, took Kuala Lumpur in January and attacked Singapore. On 15 February 1942 the garrison surrendered, and about 130,000 Indian, British, Australian and Dutch personnel became prisoners. Bali and Timor fell that month, Darwin was bombed on 19 February with at least 243 killed, and in the Battle of the Java Sea the Japanese navy defeated the main Allied naval force under Karel Doorman. The campaign in the Dutch East Indies ended with the surrender of Allied forces on Java and Sumatra in March, giving Japan the islands it had targeted for their oil.""",
            date=when(1942, 2, end=(1942, 3)), camera={"center": [110.0, -1.0], "zoom": 4.4},
            entities=[ent("Fall of Singapore", "Q296754", role="surrender 15 February"),
                      ent("Dutch East Indies campaign", "Q698226", role="campaign", show=False),
                      ent(*JP, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent(*NL, role="defender", show=True)])
    st.hide("jp-burma")
    st.state("r-pen", active=True, line=chain(L_PEN))
    st.state("r-java", active=True, line=sea_chain(L_JAVA))
    st.state("singapore", active=True, state="captured", held_by="j")
    st.state("batavia", active=True, state="captured", held_by="j")
    st.state("darwin", active=True, state="burning")
    st.put("jp-malaya", start=list(KOTA_BHARU), at=[103.77, 1.4], move="advance", via=L_PEN[1:-1])
    conj(st)
    st.put("jp-java", start=list(L_JAVA[0]), at=list(BATAVIA), move="sail", via=L_JAVA[1:-1])
    st.state("zone", active=True, area=hull(HONGKONG, MANILA, BATAVIA, SINGAPORE, RANGOON, km=120))
    conj(st)

    # 6 ── Coral Sea
    # The Carrier Strike Force: from Truk down the east side of the Solomons, south of San Cristobal, into the
    # Coral Sea between Guadalcanal and Rennell Island (battle article, Prelude).
    L_MO = [TRUK, (156.9, -4.5), (159.7, -7.3), (161.9, -8.6), (162.7, -10.9), (161.0, -11.1), (158.0, -11.0), JP_CS]
    st.step("coral-sea", "Coral Sea: Port Moresby stopped", "May 1942",
            """Japan's MO Operation aimed to seize Tulagi on 3 May and land at Port Moresby on 10 May, with about 60 vessels, two carriers and 250 aircraft. Codebreaking had given away the plan. In the first carrier battle in history, American aircraft sank the light carrier Shoho; on 8 May the main carrier forces traded blows, the Japanese sinking the carrier Lexington and damaging Yorktown, the Americans damaging Shokaku while Zuikaku lost many aircraft and men. The invasion was cancelled and the bid to isolate Australia ended. All three Japanese carriers engaged were unavailable for Midway, and Yorktown would still sail for it.""",
            date=when(1942, 5), camera={"center": [154.0, -10.0], "zoom": 4.6},
            entities=[ent("Battle of the Coral Sea", "Q207165", role="first carrier battle"),
                      ent(*JP, role="attacker", show=True), ent(*US, role="defender", show=True),
                      ent(*AUS, role="threatened", show=True)])
    st.state("r-mo", active=True, line=sea_chain(L_MO))
    st.state("moresby", active=True, state="held")
    st.state("darwin", state="held")
    st.state("coralsea", active=True)
    st.hide("jp-java")
    st.put("jp-mo", start=list(TRUK), at=list(JP_CS), move="sail", via=L_MO[1:-1])
    conj(st)
    st.put("us-cs", start=[160.0, -15.0], at=list(US_CS), move="sail")
    conj(st)

    # 7 ── Midway
    L_MID = [(135.0, 33.0), (160.0, 33.0), (178.0, 31.0), (-179.0, 30.0), (-178.0, 29.2)]
    st.step("midway", "Midway: four carriers lost", "3-7 June 1942",
            """Admiral Yamamoto saw Midway as a chance to destroy American strategic power in the Pacific, landing 5,000 troops on the atoll and luring the American fleet into a trap. In May American codebreakers learned of the plan, and the complex scheme had no contingency if his fleet was found sooner than expected. On 3 June aircraft from Midway spotted and attacked the Japanese transports 700 miles to the west. In the carrier fighting that followed, the Japanese lost all four fleet carriers, Soryu, Kaga, Akagi and Hiryu, against one American carrier, Yorktown. Japan's offensive naval power was significantly blunted, and the battle is considered a key turning point of the war.""",
            date=when(1942, 6), camera={"center": [-178.0, 30.0], "zoom": 3.8},
            entities=[ent("Battle of Midway", "Q173034", role="decisive carrier battle"),
                      ent(*JP, role="attacker", show=True), ent(*US, role="defender", show=True)])
    st.hide("jp-mo"); st.hide("us-cs")
    st.state("r-midway", active=True, line=sea_chain(L_MID))
    st.state("midway", active=True, state="held")
    st.put("jp-mid", start=list(L_MID[0]), at=[-178.2, 29.5], move="sail", via=L_MID[1:-1])
    conj(st)
    st.put("us-mid", start=[-157.0, 21.5], at=[-176.5, 29.5], move="sail", via=[(-167.0, 26.0)])
    conj(st)

    # 8 ── Guadalcanal
    L_GC = [(165.0, -12.0), (162.5, -10.5), TULAGI, HENDERSON]
    st.step("guadalcanal", "Guadalcanal: the first counteroffensive", "August 1942 - February 1943",
            """Coastwatchers reported a Japanese airfield being built on Guadalcanal, and on 7 August 1942 some 16,000 US Marines landed there and on Tulagi. On the night of 8-9 August Admiral Mikawa's cruisers sank four Allied heavy cruisers off Savo Island, one of the worst Allied naval defeats of the war. For six months both sides fed in men and ships. American aircraft at Henderson Field ruled the daylight sea, while the Japanese navy's night-fighting held the dark. The Japanese evacuated their last troops in February 1943, having lost transports and experienced aircrew they could not easily replace.""",
            date=when(1942, 8, end=(1943, 2)), camera={"center": [158.0, -8.0], "zoom": 5.4},
            entities=[ent("Guadalcanal campaign", "Q217145", role="campaign"),
                      ent("Battle of Savo Island", "Q700032", role="Japanese night victory"),
                      ent(*US, role="attacker", show=True), ent(*JP, role="defender", show=True)])
    st.hide("jp-mid"); st.hide("us-mid")
    st.state("r-gc", active=True, line=sea_chain(L_GC))
    st.state("henderson", active=True, state="contested")
    st.state("rabaul", active=True, state="held")
    st.put("us-gc", start=list(L_GC[0]), at=list(HENDERSON), move="landing", via=L_GC[1:-1])
    conj(st)
    st.put("jp-gc", start=list(RABAUL), at=[159.7, -9.05], move="sail",
           # Savo Island article: rendezvous near Cape St George, north of Buka, down Bougainville's east coast
           # (pause east of Kieta), south through Bougainville Strait, then down the Slot.
           via=[(152.45, -4.45), (152.75, -5.05), (153.8, -5.0), (154.7, -4.85), (155.35, -5.4), (155.95, -6.2),
                (156.2, -6.75), (156.9, -7.45), (157.4, -7.7), (158.6, -8.35)])
    conj(st)

    # 9 ── Cartwheel / New Guinea
    L_CW = [HENDERSON, (159.9, -9.2), (158.6, -8.35), (157.4, -7.7), (156.3, -7.35), (155.4, -7.15), (154.9, -6.6), TOROKINA]
    L_CW_NG = [LAE, (147.5, -7.0), (148.15, -6.75), (148.15, -6.0), (148.22, -5.55), CAPE_GLOUCESTER]
    st.step("cartwheel", "Operation Cartwheel isolates Rabaul", "June 1943 - early 1944",
            """In June 1943 the Allies began Operation Cartwheel, a series of amphibious landings meant to retake the Solomons and New Guinea and cut off the main Japanese forward base at Rabaul. The Salamaua-Lae fighting in northern New Guinea opened in April, and from June to October the New Georgia campaign took the airfield at Munda. Landings from September to December secured the Treasury Islands and put troops ashore on Choiseul, Bougainville and Cape Gloucester. Rabaul was neutralized by air attack and bypassed rather than stormed, the pattern of the island-hopping advance that Nimitz's forces would then carry across the central Pacific.""",
            date=when(1943, 6, end=(1944, 2)), camera={"center": [152.0, -6.0], "zoom": 5.2},
            entities=[ent("New Guinea campaign", "Q2276692", role="campaign", show=False),
                      ent(*US, role="advance", show=True), ent(*AUS, role="New Guinea front", show=True),
                      ent(*JP, role="defender", show=True)])
    st.hide("jp-gc")
    st.state("r-cw", active=True, line=sea_chain(L_CW))
    st.state("r-cw-ng", active=True, line=sea_chain(L_CW_NG))
    st.state("rabaul", active=True, state="contested")
    st.state("henderson", state="captured", held_by="a")
    st.put("us-gc", start=list(HENDERSON), at=list(TOROKINA), move="landing", via=L_CW[1:-1])
    st.state("front-south", active=True, area=hull(HENDERSON, MUNDA, TOROKINA, TULAGI, km=90))
    conj(st)

    # 10 ── Gilberts, Marshalls
    L_GIL = [(-157.0, 21.0), (-170.0, 12.0), (-178.0, 6.0), (175.0, 3.0), TARAWA]
    L_MAR = [TARAWA, (170.0, 6.0), KWAJALEIN]
    st.step("gilberts-marshalls", "Central Pacific: Tarawa and the Marshalls", "November 1943 - February 1944",
            """In November 1943 US Marines overwhelmed the 4,500-strong Japanese garrison on Tarawa Atoll at heavy cost. The lessons shaped everything afterwards: more preliminary bombing and shore bombardment, closer planning around tides and landing schedules, better unit coordination. The same month Roosevelt, Churchill and Chiang Kai-shek met in Cairo to set strategy against Japan. Less costly landings on the Marshall Islands followed in late January and mid-February 1944. Japanese strongholds such as Truk were cut off, left to be supplied by submarine, as Nimitz's island-hopping drive opened a second road across the ocean towards Japan.""",
            date=when(1943, 11, end=(1944, 2)), camera={"center": [175.0, 8.0], "zoom": 3.8},
            entities=[ent("Battle of Tarawa", "Q250309", role="costly landing"),
                      ent(*US, role="advance", show=True), ent(*JP, role="defender", show=True)])
    st.hide("us-gc")
    st.state("r-gil", active=True, line=sea_chain(L_GIL, L_MAR[1:]))
    st.state("tarawa", active=True, state="captured", held_by="a")
    st.state("kwajalein", active=True, state="captured", held_by="a")
    st.put("us-gil", start=list(L_GIL[0]), at=list(KWAJALEIN), move="landing", via=L_GIL[1:]+[(170.0, 6.0)])
    conj(st)

    # 11 ── India and China 1944
    L_IMPH = [(96.0, 22.0), (94.6, 23.8), TAMU, (94.05, 24.65)]
    L_KOH = [HOMALIN, UKHRUL, KOHIMA]
    st.step("imphal-ichigo", "Japanese offensives in India and China", "March-December 1944",
            """While the Americans advanced across the ocean, Japan struck on the continent. In mid-March 1944 it launched an offensive into India. One division cut the road at Kohima but could not break through, attacks on Imphal failed in April, the siege was broken on 22 June and the operation was called off on 3 July, after Japan had lost over 50,000 men, mainly to starvation and disease. In China, Operation Ichi-Go, from April to December 1944, sent over 500,000 troops to link Japanese-held China with Indochina and seize the airbases of American bombers. It gained significant territory but no significant strategic advantage.""",
            date=when(1944, 3, end=(1944, 12)), camera={"center": [102.0, 26.0], "zoom": 4.2},
            entities=[ent("Battle of Imphal", "Q707238", role="Japanese attack on India"),
                      ent("Operation Ichi-Go", "Q696448", role="Japanese offensive in China"),
                      ent(*JP, role="attacker", show=True), ent(*UK, role="defender", show=True),
                      ent(*ROC, role="defender", show=True)])
    st.hide("us-gil")
    st.state("r-imphal", active=True, line=chain(L_IMPH))
    st.state("r-kohima", active=True, line=chain(L_KOH))
    st.state("imphal", active=True, state="contested")
    st.state("kohima", active=True, state="contested")
    st.put("jp-imphal", start=list(L_IMPH[0]), at=list(L_IMPH[-1]), move="attack", via=L_IMPH[1:-1])
    conj(st)

    # 12 ── Marianas, Philippine Sea
    L_MAR2 = [(167.0, 9.0), (157.0, 12.0), SAIPAN]
    st.step("marianas", "Marianas and the Philippine Sea", "June-July 1944",
            """The Americans landed on Saipan on 15 June 1944, and Japan, treating the island as imperative to hold, committed its largest carrier force of the war, nine carriers under Ozawa plus 500 land-based aircraft, against Spruance's Fifth Fleet of 15 fleet carriers and 956 aircraft. On 19 June the Japanese air strikes were shattered in what Americans called the Great Marianas Turkey Shoot, and the clash was the largest carrier battle in history. The fighting for Saipan ended on 9 July. With the Marianas secure, American bases put the Japanese home islands within reach of the B-29 bomber.""",
            date=when(1944, 6, end=(1944, 7)), camera={"center": [145.0, 17.0], "zoom": 4.4},
            entities=[ent("Battle of the Philippine Sea", "Q504347", role="largest carrier battle"),
                      ent("Battle of Saipan", "Q700705", role="landing 15 June"),
                      ent(*US, role="attacker", show=True), ent(*JP, role="defender", show=True)])
    st.hide("jp-imphal")
    st.state("r-mar", active=True, line=sea_chain(L_MAR2))
    st.state("saipan", active=True, state="captured", held_by="a")
    st.state("guam", state="contested")
    st.put("us-mar", start=list(KWAJALEIN), at=list(SAIPAN), move="landing", via=L_MAR2[1:-1])
    conj(st)
    st.put("jp-mobile", start=[128.0, 12.0], at=[137.0, 16.0], move="sail", via=[(132.0, 14.0)])
    conj(st)

    # 13 ── Leyte Gulf
    # Center Force: Sibuyan Sea, Burias and Ticao passes, San Bernardino Strait, down the coast of Samar.
    L_CENTER = [(121.8, 12.75), (122.5, 12.95), (122.9, 13.28), (123.18, 13.12), (123.3, 12.92), (123.62, 12.76),
                (123.85, 12.6), (124.05, 12.48), SAN_BERNARDINO, (124.6, 12.75), (125.4, 12.8), OFF_SAMAR]
    st.step("leyte-gulf", "Leyte Gulf and the return to the Philippines", "October-December 1944",
            """After the Philippine Sea loss, and with the US Sixth Army landing on Leyte on 20 October 1944, Japan staked its remaining heavy ships against the American beachhead: four carriers, nine battleships, 14 heavy cruisers, seven light cruisers and 35 destroyers in three formations. Ozawa's largely planeless carriers drew the American carriers north and were all sunk; Nishimura's battleships were destroyed in Surigao Strait. Kurita's Center Force, with Yamato and Musashi, was to come through San Bernardino Strait; off Samar on 25 October it fell on American escort carriers, then broke off. The battle, 23-26 October, was the largest naval battle of the war, and the Japanese navy never again sailed in comparable force.""",
            date=when(1944, 10, end=(1944, 12)), camera={"center": [125.0, 11.0], "zoom": 5.4},
            entities=[ent("Battle of Leyte Gulf", "Q308999", role="largest naval battle"),
                      ent(*US, role="landing", show=True), ent(*JP, role="defender", show=True)])
    st.hide("us-mar"); st.hide("jp-mobile")
    st.state("r-leyte", active=True, line=sea_chain(L_CENTER))
    st.state("leyte", active=True, state="contested")
    st.state("guam", state="captured", held_by="a")
    st.state("imphal", state="held", held_by="a")
    st.state("kohima", state="held", held_by="a")
    st.put("jp-leyte", start=list(L_CENTER[0]), at=list(OFF_SAMAR), move="attack", via=L_CENTER[1:-1])
    conj(st)
    st.put("us-leyte", start=[127.0, 9.0], at=[125.2, 10.9], move="landing")
    conj(st)

    # 14 ── Iwo Jima
    L_IWO = [SAIPAN, (143.5, 20.0), IWO]
    st.step("iwo-jima", "Iwo Jima", "February-March 1945",
            """With the Marianas secure, B-29 crews flying 1,200 miles to Japan were ditching at sea when damaged. Iwo Jima, about halfway, was a Japanese early-warning station whose aircraft could attack the bombers and even the Marianas. Lieutenant General Kuribayashi, who took command in May 1944, turned the island into a network of bunkers, hidden guns and tunnels. US Marines landed on 19 February 1945, and the island was not secured until 26 March. The prize was emergency landing fields for B-29s, a base for P-51 escorts and air support for fleets near the home islands.""",
            date=when(1945, 2, end=(1945, 3)), camera={"center": [141.0, 24.0], "zoom": 5.0},
            entities=[ent("Battle of Iwo Jima", "Q180182", role="costly assault"),
                      ent(*US, role="attacker", show=True), ent(*JP, role="defender", show=True)])
    st.hide("us-leyte"); st.hide("jp-leyte")
    st.state("r-iwo", active=True, line=sea_chain(L_IWO))
    st.state("iwo", active=True, state="captured", held_by="a")
    st.state("manila", state="contested")
    st.state("leyte", state="captured", held_by="a")
    st.state("zone", active=False)
    st.put("us-iwo", start=list(SAIPAN), at=list(IWO), move="landing", via=L_IWO[1:-1])
    conj(st)

    # 15 ── Okinawa and Borneo
    L_OKI = [(135.0, 18.0), (130.0, 22.0), (128.0, 25.0), (127.45, 25.95), (127.55, 26.35), HAGUSHI]
    L_BOR = [TARAKAN, (118.4, 3.0), (119.4, 1.8), (119.3, 0.6), (118.0, -1.0), (117.0, -1.5), BALIKPAPAN]
    st.step("okinawa-borneo", "Okinawa and Borneo", "April-July 1945",
            """Okinawa, 340 miles from Kyushu, was to be the last step before an invasion of Japan, giving air bases and a staging area. The US Tenth Army had 183,000 troops; after a seven-day bombardment about 60,000 landed on the Hagushi beaches on 1 April 1945, meeting little resistance because General Ushijima's 75,000 to 100,000 defenders waited inland. It became the largest and bloodiest battle the Americans fought against Japan. Meanwhile Australian forces carried out the Borneo campaign from May to July, from Tarakan on 1 May to the last major amphibious assault of the war at Balikpapan on 1 July.""",
            date=when(1945, 4, end=(1945, 7)), camera={"center": [122.0, 13.0], "zoom": 3.2},
            entities=[ent("Battle of Okinawa", "Q192660", role="largest US battle against Japan"),
                      ent(*US, role="attacker", show=True), ent(*AUS, role="Borneo landings", show=True),
                      ent(*JP, role="defender", show=True)])
    st.hide("us-iwo")
    st.state("r-oki", active=True, line=sea_chain(L_OKI))
    st.state("okinawa", active=True, state="contested")
    st.state("manila", state="captured", held_by="a")
    st.state("bataan", state="captured", held_by="a")
    st.state("rangoon", state="captured", held_by="a")
    st.state("r-borneo", active=True, line=sea_chain(L_BOR))
    st.put("us-oki", start=list(L_OKI[0]), at=list(HAGUSHI), move="landing", via=L_OKI[1:-1])
    conj(st)
    st.put("aus-borneo", start=list(TARAKAN), at=list(BALIKPAPAN), move="landing", via=L_BOR[1:-1])
    conj(st)

    # 16 ── Bombs and Soviet entry
    L_SOV = [(131.0, 43.0), (127.0, 45.0), (125.3, 43.9), SHENYANG]
    st.step("bombs-manchuria", "Atomic bombs and the Soviet invasion", "6-9 August 1945",
            """On 6 August 1945 the United States dropped an atomic bomb on Hiroshima, the first nuclear attack in history, and on 9 August a second on Nagasaki. Estimates of the direct death toll from the two bombings run from 140,000 to 240,000 or more. The same day, 9 August, the Soviet Union invaded Manchuria, ending its neutrality. Together with months of air and naval attack, the shocks transformed Japanese decision-making. The necessity of the bombs has long been debated: critics argue that blockade and incendiary bombing had already made an invasion, and so the bombs, unnecessary; other scholars that the bombs shocked the government into surrender and spared Japan a far costlier end.""",
            date=when(1945, 8, end=(1945, 8)), camera={"center": [130.0, 38.0], "zoom": 4.6},
            entities=[ent("Soviet invasion of Manchuria", "Q6165880", role="9 August onwards"),
                      ent(*US, role="bombing", show=True), ent(*USSR, role="invader", show=True),
                      ent(*JP, role="target", show=True)])
    st.hide("us-oki"); st.hide("aus-borneo")
    st.state("okinawa", state="captured", held_by="a")
    st.state("hiroshima", active=True, state="destroyed")
    st.state("nagasaki", active=True, state="destroyed")
    st.state("r-sov", active=True, line=chain(L_SOV))
    st.put("sov-army", start=list(L_SOV[0]), at=list(SHENYANG), move="advance", via=L_SOV[1:-1])
    conj(st)

    # 17 ── Surrender
    st.step("surrender", "Surrender in Tokyo Bay", "15 August - 2 September 1945",
            """On 10 August Prime Minister Suzuki's cabinet decided to accept the Potsdam terms on one condition, the Emperor's prerogative. After an intentionally ambiguous American reply, Hirohito broadcast the rescript of surrender at noon on 15 August, which English-speaking countries mark as V-J Day. The formal Instrument of Surrender was signed on 2 September 1945, and MacArthur accepted it as Supreme Commander for the Allied Powers. He then oversaw the occupation of Japan, which lasted until the Treaty of San Francisco took effect in April 1952. Japan lost its empire: the Allies took back its conquests, and Korea and Taiwan were detached.""",
            date=when(1945, 8, 15, end=(1945, 9, 2)), camera={"center": [140.0, 35.0], "zoom": 5.4},
            entities=[ent("Occupation of Japan", "Q696251", role="what followed", show=False),
                      ent("Hirohito", "Q34479", role="broadcast the surrender"),
                      ent(*JP, role="surrendered", show=True), ent(*US, role="occupier", show=True)])
    st.hide("sov-army")
    st.state("tokyo", active=True, state="held")
    st.put("us-tokyo", start=[150.0, 33.0], at=list(TOKYO_BAY), move="sail", via=[(145.0, 34.0), (140.0, 34.75), (139.75, 35.15)])
    conj(st)

    features = [
        city("pearl", PEARL, "Pearl Harbor", name="Pearl Harbor", kind="port"),
        city("hongkong", HONGKONG, "Hong Kong", name="Hong Kong", kind="port"),
        city("manila", MANILA, "Manila", name="Manila", kind="city"),
        site("bataan", BATAAN, "Bataan and Corregidor", "Battle of Bataan", "Q703482"),
        city("singapore", SINGAPORE, "Singapore", name="Singapore", kind="port"),
        city("batavia", BATAVIA, "Batavia", name="Batavia", kind="port"),
        city("darwin", DARWIN, "Darwin", name="Darwin", kind="port"),
        city("rangoon", RANGOON, "Rangoon", name="Rangoon", kind="port"),
        site("wake", WAKE, "Wake Island", "Battle of Wake Island", "Q1141380"),
        city("guam", GUAM, "Guam", name="Guam", kind="port"),
        city("rabaul", RABAUL, "Rabaul", name="Rabaul", qid="Q218768", kind="port"),
        city("moresby", MORESBY, "Port Moresby", name="Port Moresby", kind="port"),
        site("coralsea", CORAL, "Coral Sea, May 1942", "Battle of the Coral Sea", "Q207165"),
        site("midway", MIDWAY, "Midway, June 1942", "Battle of Midway", "Q173034"),
        site("henderson", HENDERSON, "Henderson Field, Guadalcanal", "Guadalcanal campaign", "Q217145"),
        site("tarawa", TARAWA, "Tarawa", "Battle of Tarawa", "Q250309"),
        city("kwajalein", KWAJALEIN, "Kwajalein", name="Kwajalein", kind="port"),
        site("imphal", IMPHAL, "Imphal", "Battle of Imphal", "Q707238"),
        city("kohima", KOHIMA, "Kohima", name="Kohima", kind="city"),
        site("saipan", SAIPAN, "Saipan", "Battle of Saipan", "Q700705"),
        site("leyte", LEYTE_GULF, "Leyte Gulf", "Battle of Leyte Gulf", "Q308999"),
        site("iwo", IWO, "Iwo Jima", "Battle of Iwo Jima", "Q180182"),
        site("okinawa", OKINAWA, "Okinawa", "Battle of Okinawa", "Q192660"),
        city("hiroshima", HIROSHIMA, "Hiroshima", name="Hiroshima", kind="city"),
        city("nagasaki", NAGASAKI, "Nagasaki", name="Nagasaki", kind="city"),
        city("tokyo", TOKYO, "Tokyo", name="Tokyo", kind="city"),
        march("r-pearl", "Japanese carrier force to Hawaii", sea_chain(L_PEARL), route_kind="voyage"),
        march("r-malaya", "Japanese landing in Malaya", sea_chain(L_MALAYA), route_kind="voyage"),
        march("r-hk", "Japanese advance on Hong Kong", chain(L_HK), route_kind="campaign"),
        march("r-luzon", "Japanese advance on Luzon", chain(L_LUZON), route_kind="campaign"),
        march("r-pen", "Japanese drive down Malaya", chain(L_PEN), route_kind="campaign"),
        march("r-java", "Japanese invasion fleet to Java", sea_chain(L_JAVA), route_kind="voyage"),
        march("r-burma", "Japanese advance on Rangoon", chain(L_BURMA), route_kind="campaign"),
        march("r-lashio", "Japanese drive to Lashio", chain(L_LASHIO), route_kind="campaign"),
        march("r-mo", "Japanese Carrier Strike Force (MO Operation)", sea_chain(L_MO), route_kind="voyage"),
        march("r-midway", "Japanese Midway force", sea_chain(L_MID), route_kind="voyage"),
        march("r-gc", "American landing force to Guadalcanal", sea_chain(L_GC), route_kind="voyage"),
        march("r-cw", "Cartwheel landings up the Solomons", sea_chain(L_CW), route_kind="voyage"),
        march("r-cw-ng", "Cartwheel landings: Lae to Cape Gloucester", sea_chain(L_CW_NG), route_kind="voyage"),
        march("r-gil", "Central Pacific advance", sea_chain(L_GIL, L_MAR[1:]), route_kind="voyage"),
        march("r-imphal", "Japanese advance on Imphal", chain(L_IMPH), route_kind="campaign"),
        march("r-kohima", "Japanese advance on Kohima", chain(L_KOH), route_kind="campaign"),
        march("r-mar", "Advance to the Marianas", sea_chain(L_MAR2), route_kind="voyage"),
        march("r-leyte", "Japanese Center Force", sea_chain(L_CENTER), route_kind="voyage"),
        march("r-iwo", "Advance on Iwo Jima", sea_chain(L_IWO), route_kind="voyage"),
        march("r-oki", "Approach to Okinawa", sea_chain(L_OKI), route_kind="voyage"),
        march("r-borneo", "Australian Borneo landings", sea_chain(L_BOR), route_kind="voyage"),
        march("r-sov", "Soviet advance into Manchuria", chain(L_SOV), route_kind="campaign"),
        region("zone", "extent", "Japanese-held zone (reconstructed)", hull(HONGKONG, MANILA, BATAVIA, SINGAPORE, RANGOON, km=120), side="j"),
        region("front-south", "front", "Allied advance in the Solomons (reconstructed)", hull(HENDERSON, MUNDA, TOROKINA, TULAGI, km=90), side="a"),
    ]
    return st.doc(
        schema=3, slug="pacific-war", kind="war",
        entity={"name": "Pacific War", "wikidata": "Q184425"},
        title="The Pacific War, 1941-1945", date_label="1941-1945", year=1941,
        period={"start": {"year": 1941, "month": 12}, "end": {"year": 1945, "month": 9}},
        camera={"center": [150.0, 15.0], "zoom": 2.3},
        intro="""On 7 and 8 December 1941 Japan struck simultaneously at Pearl Harbor, the Philippines, Guam, Wake Island, Malaya, Hong Kong and Thailand. Within six months it held a vast arc from Burma to the Solomons, taking Singapore, the Philippines and the Dutch East Indies and threatening Australia. The Pacific War was geographically the largest theater of the Second World War, joined to the older war in China begun in 1937. Carrier battles at Coral Sea and Midway checked the advance in 1942. The Allies then fought up the Solomons and New Guinea and across the central Pacific, bypassing strongholds, to bring bombers within range of Japan. Two atomic bombs and the Soviet invasion of Manchuria preceded the surrender announced on 15 August 1945.""",
        outcome="Allied victory: Japan surrendered on 2 September 1945, lost its conquests and empire, and was occupied until 1952.",
        uncertainty="""Every fleet and army track is a reconstruction from the engagements' accounts, not a surveyed path, and the Japanese-held zone and the Allied front area are conjectural hulls drawn around named places, not frontlines. The Midway marker uses the atoll, not the broad point stored for the battle. The Coral Sea marker sits between the two carrier forces' 7-8 May positions in the battle's account, not at the stored point, which is the American carriers' rendezvous of 1 May. The Philippine Sea fight is a broad area. The Pearl Harbor approach, the Java invasion route, the Center Force's track to Samar and the Soviet axis are schematic. Casualty figures for the atomic bombings are given as the range the sources offer, and the necessity of the bombings remains contested.""",
        legend=[{"swatch": "#b91c1c", "label": "Japanese forces and zone", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Allied forces and advance", "style": "fill"},
                {"swatch": "#6b7280", "label": "Routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Pacific War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Pacific_War", "kind": "web"},
                 {"title": "Battle of the Coral Sea — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Coral_Sea", "kind": "web"},
                 {"title": "Battle of Leyte Gulf — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Leyte_Gulf", "kind": "web"},
                 {"title": "Operation Cartwheel — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Cartwheel", "kind": "web"},
                 {"title": "Philippines campaign (1941–1942) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Philippines_campaign_(1941%E2%80%931942)", "kind": "web"}],
        sides=[{"id": "j", "name": "Empire of Japan", "color": "#b91c1c", "polity": {"name": JP[0], "wikidata": JP[1]}},
               {"id": "a", "name": "Allies", "color": "#1d4ed8", "polity": {"name": US[0], "wikidata": US[1]}}],
        units=[
            {"id": "jp-carriers", "side": "j", "kind": "fleet", "label": "Japanese carrier force"},
            {"id": "jp-malaya", "side": "j", "kind": "army", "label": "Japanese army in Malaya"},
            {"id": "jp-luzon", "side": "j", "kind": "army", "label": "Japanese army on Luzon"},
            {"id": "jp-java", "side": "j", "kind": "fleet", "label": "Java invasion fleet"},
            {"id": "jp-burma", "side": "j", "kind": "army", "label": "Japanese army in Burma"},
            {"id": "jp-mo", "side": "j", "kind": "fleet", "label": "Japanese Carrier Strike Force"},
            {"id": "us-cs", "side": "a", "kind": "fleet", "label": "American carrier task force"},
            {"id": "jp-mid", "side": "j", "kind": "fleet", "label": "Japanese Midway fleet"},
            {"id": "us-mid", "side": "a", "kind": "fleet", "label": "American carriers at Midway"},
            {"id": "us-gc", "side": "a", "kind": "army", "label": "US Marines and landing forces"},
            {"id": "jp-gc", "side": "j", "kind": "fleet", "label": "Eighth Fleet from Rabaul"},
            {"id": "us-gil", "side": "a", "kind": "army", "label": "US Marines, central Pacific"},
            {"id": "jp-imphal", "side": "j", "kind": "army", "label": "Japanese offensive in India"},
            {"id": "us-mar", "side": "a", "kind": "fleet", "label": "US Fifth Fleet"},
            {"id": "jp-mobile", "side": "j", "kind": "fleet", "label": "Ozawa's Mobile Fleet"},
            {"id": "jp-leyte", "side": "j", "kind": "fleet", "label": "Center Force"},
            {"id": "us-leyte", "side": "a", "kind": "fleet", "label": "American landing fleet"},
            {"id": "us-iwo", "side": "a", "kind": "fleet", "label": "Iwo Jima landing force"},
            {"id": "us-oki", "side": "a", "kind": "army", "label": "US Tenth Army"},
            {"id": "aus-borneo", "side": "a", "kind": "army", "label": "Australian I Corps"},
            {"id": "sov-army", "side": "a", "kind": "army", "label": "Soviet armies"},
            {"id": "us-tokyo", "side": "a", "kind": "fleet", "label": "Allied fleet in Tokyo Bay"},
        ],
        features=features,
    )
