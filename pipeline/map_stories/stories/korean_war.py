"""Korean War, 1950-1953: map story builder (schema 3, war).
Sources: the Wikipedia article "Korean War" (sections on the invasion, the drive south, Incheon, the
breakout, the invasion of the North, Chinese intervention, the 38th-parallel fighting, the stalemate
and the armistice), read through `brief` and `research`; "Battle of Inchon" for where the landing
force gathered.
Anchors: Seoul, Pyongyang, Suwon, Kaesong, Chosin Reservoir, Unsan and the armistice site from their
P625; the front and DMZ band through the P625 of the DMZ and of the 1951-53 ridge battles (Old Baldy,
White Horse, Triangle Hill, Bloody Ridge) and the Odusan and Goseong observatories (`places`); other
towns from OSM-derived `places` hits. Reconstructed: every march and sail line, the shaded areas
(held ground, the Pusan Perimeter, the front band) and the unit positions between named places."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
SEOUL = (126.99, 37.56)            # P625 (brief)
PYONGYANG = (125.7475, 39.0167)    # P625
SUWON = (127.01, 37.286)           # P625
KAESONG = (126.553, 37.972)        # P625
CHOSIN = (127.26, 40.37)           # Battle of Changjin Reservoir P625
PANMUNJOM = (126.664, 37.961)      # Korean Armistice Agreement P625
DMZ_PT = (127.2, 38.32)            # Korean Demilitarized Zone P625
BUSAN = (129.075, 35.18)           # places
DAEGU = (128.602, 35.871)          # places
DAEJEON = (127.385, 36.350)        # places
OSAN = (127.077, 37.150)           # places
WONJU = (127.92, 37.34)            # places
INCHEON = (126.705, 37.456)        # places
HUNGNAM = (127.636, 39.843)        # places
WONSAN = (127.428, 39.173)         # places
ANJU = (125.661, 39.617)           # places
DANDONG = (124.382, 40.124)        # places (Antung of the sources)
SINUIJU = (124.398, 40.094)        # places
CHUNCHEON = (127.73, 37.881)       # places
UNSAN = (125.803, 39.9722)         # Battle of Unsan P625
HANGANG_BRIDGE = (126.957, 37.515) # places (Hangang Bridge)
GANGNEUNG = (128.876, 37.753)      # places
SAMCHEOK = (129.165, 37.450)       # places
YEONGDEOK = (129.366, 36.415)      # places
MOKPO = (126.385, 34.790)          # places
SUNCHEON = (127.487, 34.951)       # places
JINJU = (128.108, 35.180)          # places
# the 1953 line (DMZ) and the 1951-53 battle line along it
ODUSAN = (126.677, 37.773)         # places (Odusan observatory, Han-Imjin confluence)
OLD_BALDY = (127.0036, 38.2286)    # Battle of Old Baldy P625
WHITE_HORSE = (127.15, 38.29)      # Battle of White Horse Hill P625
TRIANGLE_HILL = (127.464, 38.32)   # Battle of Triangle Hill P625
BLOODY_RIDGE = (128.038, 38.255)   # Battle of Bloody Ridge P625
GOSEONG_OBS = (128.375, 38.587)    # places (Goseong Unification Observatory, east-coast end)
MDL = [ODUSAN, PANMUNJOM, OLD_BALDY, WHITE_HORSE, DMZ_PT, TRIANGLE_HILL, BLOODY_RIDGE, GOSEONG_OBS]
CHIPYONG = (127.637, 37.475)       # Battle of Chipyong-ni P625
POHANG = (129.37, 36.03)           # general knowledge, conjectural
MASAN = (128.58, 35.20)            # conjectural
GWANGJU = (126.85, 35.16)          # conjectural
ANDONG = (128.73, 36.57)           # conjectural
SARIWON = (125.75, 38.51)          # conjectural
UIJEONGBU = (127.05, 37.74)        # conjectural


def _band(line: list, km: float) -> list:
    """A strip `km` either side of a polyline: pairwise hulls joined."""
    return merge_rings(*[hull(a, b, km=km) for a, b in zip(line, line[1:])])

# Waypoint segments
KPA1 = [KAESONG, UIJEONGBU, SEOUL]
KPA2 = [SEOUL, (127.0, 37.0), (127.15, 36.8), DAEJEON]
KPA3 = [DAEJEON, (127.78, 36.17), (128.15, 36.14), (128.35, 36.0)]
US1 = [OSAN, (127.1, 36.99), (127.15, 36.8), DAEJEON]
US2 = [DAEJEON, (127.78, 36.17), (128.45, 35.9)]
SAIL = [(139.75, 35.3), (139.4, 34.4), (136.0, 33.4), (133.0, 32.4), (131.4, 30.95), (130.8, 30.9),
        (130.3, 30.85), (129.9, 31.1), (129.3, 31.7), (128.3, 32.4), (126.3, 32.9), (125.9, 33.3),
        (125.6, 35.6), (125.9, 37.0), (126.4, 37.4)]
US3 = [(128.45, 35.9), DAEJEON, (127.15, 36.8), OSAN]
US4 = [OSAN, KAESONG, SARIWON, PYONGYANG]
PVA1 = [DANDONG, (124.9, 40.15), UNSAN]
PVA2 = [UNSAN, PYONGYANG, SARIWON, KAESONG, SEOUL]
US5 = [PYONGYANG, SARIWON, (126.7, 38.1)]
US6 = [(126.7, 38.1), SUWON]
US7 = [SUWON, SEOUL]
KPA_RET = [(128.35, 36.0), DAEJEON, OSAN, UIJEONGBU]
KPA_RET2 = [UIJEONGBU, KAESONG, SARIWON, PYONGYANG]
XSAIL = [HUNGNAM, (128.4, 39.0), (129.2, 38.0), (129.8, 36.5), (129.55, 35.1)]

SIDE_N = "n"
SIDE_U = "u"


def build() -> dict:
    st = Story()
    NK = ("North Korea", "Q423")
    SK = ("South Korea", "Q884")
    US = ("United States", "Q30")
    CN = ("People's Republic of China", "Q148")
    UN = ("United Nations", "Q1065")

    # 1 ── invasion
    st.step("invasion", "The invasion and the fall of Seoul", "25-28 June 1950",
            """Before dawn on 25 June 1950 the North Korean army crossed the 38th parallel on a broad front behind
            artillery, with tanks the South could not stop. The Republic of Korea had no tanks, no anti-tank
            weapons and no heavy guns, and its units were committed piecemeal. President Rhee left Seoul on 27 June;
            the next day the Han River bridge was blown while thousands of refugees were crossing it, trapping
            troops on the north bank, and the capital fell the same day. In five days the southern army fell from
            about 95,000 men to under 22,000.""",
            date=when(1950, 6, 25, end=(1950, 6, 28)),
            camera={"center": [127.4, 37.4], "zoom": 6.0},
            entities=[ent(*NK, role="attacker", show=True), ent(*SK, role="defender", show=True),
                      ent("Kim Il-sung", "Q41117", role="North Korean leader"),
                      ent("Syngman Rhee", "Q171684", role="South Korean president")])
    st.state("route-kpa", active=True, line=chain(KPA1))
    st.state("kaesong", active=True)
    st.state("seoul", active=True, state="captured", by=SIDE_N)
    st.put("kpa", start=list(KAESONG), at=list(SEOUL), move="advance", via=[UIJEONGBU])
    conj(st)
    st.note(list(HANGANG_BRIDGE), "Han bridge blown, 28 June", "event")

    # 2 ── Osan, Taejon
    st.step("osan-taejon", "Task Force Smith and the retreat to Taejon", "July 1950",
            """The first American ground troops came from Japan. Task Force Smith, about 540 men of the 24th
            Division, met the North Korean tanks at Osan on 5 July with no weapons able to stop them and
            suffered 180 casualties. The 24th Division fell back through Pyongtaek, Chonan and Chochiwon to Taejon, which
            the northerners took; the division lost 3,602 dead or wounded and 2,962 captured, its commander
            Major General Dean among them. By early July the shattered southern army had been placed under US
            operational command.""",
            date=when(1950, 7, end=(1950, 7, 31)),
            camera={"center": [127.4, 36.9], "zoom": 6.4},
            entities=[ent(*US, role="intervening power", show=True), ent(*UN, role="command authority")])
    st.state("route-kpa", line=chain(KPA1, KPA2))
    st.state("route-un", active=True, line=chain(US1))
    st.state("osan", active=True)
    st.state("daejeon", active=True, state="captured", by=SIDE_N)
    st.put("kpa", at=list(DAEJEON), move="advance", via=KPA2[1:-1])
    st.put("un", start=list(OSAN), at=list(DAEJEON), move="retreat", via=US1[1:-1])

    # 3 ── Pusan Perimeter
    st.step("perimeter", "Cornered at the Pusan Perimeter", "August - mid-September 1950",
            """Through August the northern army pushed the southern troops and the US Eighth Army down the
            peninsula, and by September the UN forces were hemmed into the south-east corner around Pusan. The
            Americans, short of anti-tank weapons, artillery and armour after extensive defence cuts, fought
            costly rearguard actions. The perimeter around Taegu and Pusan held, and behind it new
            troops and supplies began to arrive, while the northern army, stretched and short of supplies, had
            no air or naval support.""",
            date=when(1950, 8, 4, end=(1950, 9, 18)),
            camera={"center": [128.3, 36.0], "zoom": 6.8},
            entities=[ent("Battle of the Pusan Perimeter", "Q482979", role="defensive battle")])
    st.state("route-kpa", line=chain(KPA1, KPA2, KPA3))
    st.state("route-un", line=chain(US1, US2))
    st.state("kpa-south", active=True)
    st.state("perimeter-front", active=True)
    st.state("busan", active=True)
    st.state("daegu", active=True)
    st.put("kpa", at=list(KPA3[-1]), move="advance", via=KPA3[1:-1])
    st.put("un", at=[128.6, 35.75], move="retreat", via=[(127.78, 36.17), (128.2, 35.85)])
    conj(st)

    # 4 ── Incheon
    st.step("incheon", "The Incheon landing", "15 September 1950",
            """MacArthur's answer was an amphibious landing at Incheon, well over 160 kilometres behind the northern
            lines and close to Seoul. X Corps, about 40,000 men of the 1st Marine Division, the 7th Infantry
            Division and some 8,600 South Korean soldiers, gathered with its ships at Pusan and in Japanese
            ports. On 15 September it faced few defenders: intelligence work, psychological warfare, guerrilla
            reconnaissance and a long bombardment made it a light battle, although the bombardment destroyed
            most of Incheon.""",
            date=when(1950, 9, 15),
            camera={"center": [131.0, 35.6], "zoom": 4.4},
            entities=[ent("Douglas MacArthur", "Q127417", role="UN commander"),
                      ent("1st Marine Division", "Q163669", role="landing force")])
    st.state("route-sail", active=True, line=sea_chain(SAIL))
    st.state("incheon", active=True)
    st.put("fleet", start=list(SAIL[0]), at=list(SAIL[-1]), move="sail", via=SAIL[1:-1])
    conj(st)

    # 5 ── Breakout, Seoul retaken
    st.step("breakout", "Breakout and the recapture of Seoul", "16-27 September 1950",
            """On 16 September the Eighth Army began its breakout from the perimeter. Task Force Lynch drove 171
            kilometres through enemy territory to join the 7th Infantry Division at Osan on 27 September, while
            X Corps beat the defenders around Seoul and threatened to trap the main northern force. The UN
            recaptured Seoul on 25 September. American air raids destroyed most northern tanks and guns, and
            the army in the south disintegrated: only 25,000 to 30,000 soldiers are said to have reached their
            own lines.""",
            date=when(1950, 9, 16, end=(1950, 9, 27)),
            camera={"center": [127.6, 36.6], "zoom": 6.2},
            entities=[ent(*SK, role="liberated", show=True)])
    st.state("route-un", line=chain(US1, US2, US3))
    st.state("kpa-south", active=False)
    st.state("perimeter-front", active=False)
    st.state("seoul", state="captured", by=SIDE_U)
    st.hide("fleet")
    st.put("xcorps", start=list(INCHEON), at=list(SEOUL), move="advance")
    st.put("un", at=list(OSAN), move="advance", via=US3[1:-1])
    conj(st)
    st.put("kpa", at=list(UIJEONGBU), move="retreat", via=KPA_RET[1:-1])
    conj(st)

    # 6 ── Crossing the 38th parallel
    st.step("north", "Into North Korea", "October 1950",
            """ROK troops pursued the beaten army north, and on 7 October, with UN authorization, UN Command
            forces followed. The Eighth Army drove up the west and took Pyongyang on 19 October; next day the 187th
            Airborne Regiment jumped at Sunchon and Sukchon to cut the road to China and trap fleeing leaders.
            By the end of the month the UN held 135,000 prisoners and the northern army had lost some 313 tanks.
            Truman had warned MacArthur to halt if China or the USSR entered, and told him to be cautious on the
            Chinese border.""",
            date=when(1950, 10, end=(1950, 10, 31)),
            camera={"center": [126.8, 38.8], "zoom": 5.8},
            entities=[ent("Harry S. Truman", "Q11613", role="US president"),
                      ent(*NK, role="invaded", show=True)])
    st.state("route-un", line=chain(US1, US2, US3, US4))
    st.state("un-north", active=True)
    st.state("daejeon", state="captured", by=SIDE_U)
    st.state("pyongyang", active=True, state="captured", by=SIDE_U)
    st.hide("xcorps")
    st.put("un", at=list(PYONGYANG), move="advance", via=US4[1:-1])
    st.put("kpa", at=[125.2, 39.6], move="retreat", via=KPA_RET2[1:-1])
    conj(st)

    # 7 ── PVA crosses the Yalu
    st.step("yalu", "China crosses the Yalu", "19 October - 1 November 1950",
            """Beijing's leaders decided on 13 October to intervene even without Soviet air cover. About 200,000
            Chinese People's Volunteers crossed the Yalu and marched dark-to-dark, hiding from aircraft; three
            divisions covered 460 kilometres from Antung in 19 days. After secretly crossing on 19 October the
            13th Army Group opened its First Phase Offensive on 25 October, and on 1 November the PVA 39th Army
            encircled the US 8th Cavalry Regiment at Unsan, the first clash between Chinese and American troops.""",
            date=when(1950, 10, 19, end=(1950, 11, 1)),
            camera={"center": [126.2, 39.8], "zoom": 6.4},
            entities=[ent(*CN, role="intervened", show=True),
                      ent("Peng Dehuai", "Q381823", role="field commander"),
                      ent("Mao Zedong", "Q5816", role="decided to intervene")])
    st.state("route-pva", active=True, line=chain(PVA1))
    st.state("dandong", active=True)
    st.state("unsan", active=True)
    st.hide("kpa")
    st.put("pva", start=list(DANDONG), at=list(UNSAN), move="advance", via=PVA1[1:-1])
    conj(st)
    st.put("un", at=list(ANJU), move="advance")
    conj(st)
    st.put("xcorps", at=list(HUNGNAM))

    # 8 ── Chongchon and Chosin
    st.step("chongchon", "Ch'ongch'on River and Chosin Reservoir", "25 November - 11 December 1950",
            """On 25 November the Chinese 13th Army Group overran the ROK II Corps at the Ch'ongch'on River and
            mauled the US 2nd Infantry Division, and the Eighth Army began a retreat that crossed the 38th
            parallel in mid-December; in early December UN forces left Pyongyang along with refugees. In the
            east the 9th Army Group opened the Chosin Reservoir battle on 27 November. There X Corps was nearly
            encircled but broke out and withdrew in good order to a perimeter at Hungnam. China rejected a UN
            ceasefire proposal after its victory at the Ch'ongch'on.""",
            date=when(1950, 11, 25, end=(1950, 12, 11)),
            camera={"center": [126.8, 39.3], "zoom": 5.7},
            entities=[ent("Battle of Chosin Reservoir", "Q277337", role="east front")])
    st.state("chosin", active=True)
    st.state("un-north", active=False)
    st.state("pyongyang", state="captured", by=SIDE_N)
    st.put("pva", at=[125.7, 39.5], move="attack")
    st.put("un", start=list(ANJU), at=[126.7, 38.1], move="retreat", via=US5[:-1])
    st.put("pva9", at=list(CHOSIN))
    st.put("xcorps", at=list(CHOSIN), move="advance")
    conj(st)

    # 9 ── Hungnam evacuation
    st.step("hungnam", "Evacuation from Hungnam", "11-24 December 1950",
            """X Corps held a perimeter at the port of Hungnam from 11 December and left by 24 December. About 193
            shiploads carried roughly 105,000 soldiers, 98,000 civilians, 17,500 vehicles and 350,000 tons of
            supplies to Pusan; the freighter Meredith Victory alone took 14,000 refugees on a ship built for 12
            passengers. Before leaving, the UN troops razed most of Hungnam, the port above all. An estimated
            4.5 million North Koreans fled south or abroad.""",
            date=when(1950, 12, 11, end=(1950, 12, 24)),
            camera={"center": [128.6, 37.4], "zoom": 5.3},
            entities=[ent(*SK, role="refuge", show=True)])
    st.state("route-evac", active=True, line=sea_chain(XSAIL))
    st.state("hungnam", active=True)
    st.hide("xcorps")
    st.hide("pva9")
    st.put("fleet", start=list(HUNGNAM), at=list(XSAIL[-1]), move="sail", via=XSAIL[1:-1])
    conj(st)

    # 10 ── Third Battle of Seoul
    st.step("third-seoul", "Third Battle of Seoul", "31 December 1950 - January 1951",
            """Ridgway took over the Eighth Army on 26 December after General Walker's death. On New Year's Eve the
            Chinese and North Koreans opened the Third Phase Offensive with night attacks, encircling positions
            to the sound of trumpets and gongs that the UN troops had never met, and some panicked and abandoned
            their weapons. Seoul fell for the second time on 4 January 1951. The front steadied at Suwon in the
            west, Wonju in the centre and north of Samcheok in the east. Chinese supplies came on foot and by
            bicycle from the Yalu.""",
            date=when(1950, 12, 31, end=(1951, 1, 24)),
            camera={"center": [127.4, 37.5], "zoom": 6.3},
            entities=[ent("Third Battle of Seoul", "Q493922", role="Chinese and North Korean victory"),
                      ent("Matthew Ridgway", "Q494930", role="Eighth Army commander")])
    st.state("route-pva", line=chain(PVA1, PVA2))
    st.state("seoul", state="captured", by=SIDE_N)
    st.state("suwon", active=True)
    st.state("wonju", active=True)
    st.state("pva-jan", active=True)
    st.hide("fleet")
    st.put("pva", at=list(SEOUL), move="advance", via=PVA2[1:-1])
    st.put("un", start=[126.7, 38.1], at=list(SUWON), move="retreat", via=[(126.8, 37.7)])
    conj(st)

    # 11 ── Thunderbolt to Ripper
    st.step("ripper", "Thunderbolt, Chipyong-ni and the return to Seoul", "25 January - 14 March 1951",
            """Finding the Chinese lines abandoned, Ridgway ordered Operation Thunderbolt on 25 January and
            reached the Han. In mid-February the Fourth Phase Offensive won at Hoengseong but was blunted at
            Chipyong-ni, where the US 23rd Regiment and a French battalion, some 5,600 men, stood against about
            25,000 Chinese. Operation Killer followed, then Operation Ripper on 7 March; on 14 March the Eighth
            Army retook Seoul, the fourth time the city had changed hands in a year. Once home to 1.5 million
            people, it held about 200,000.""",
            date=when(1951, 1, 25, end=(1951, 3, 14)),
            camera={"center": [127.4, 37.6], "zoom": 6.5},
            entities=[ent("Matthew Ridgway", "Q494930", role="Eighth Army commander")])
    st.state("chipyong", active=True)
    st.state("seoul", state="captured", by=SIDE_U)
    st.state("pva-jan", active=False)
    st.put("un", at=list(SEOUL), move="advance", via=[(127.0, 37.4)])
    st.put("pva", at=[127.1, 38.3], move="retreat", via=[(127.05, 37.75)])
    conj(st)

    # 12 ── MacArthur dismissed, front stabilises
    st.step("front", "MacArthur dismissed, the front settles", "April - June 1951",
            """On 11 April Truman relieved MacArthur, who had threatened China and held that atomic weapons were his
            call. Ridgway succeeded him and James Van Fleet took the Eighth Army. In Washington the aim was no
            longer total victory but a ceasefire and negotiation, and MacArthur himself had predicted a
            stalemate. The Chinese had outrun their supplies; from 31 January to 21 April they suffered 53,000
            casualties. Their spring offensive of April and May was halted north of Seoul and repulsed in the
            east, and the UN counteroffensive that followed stopped at the Kansas Line, north of the 38th
            parallel.""",
            date=when(1951, 4, 11, end=(1951, 6, 30)),
            camera={"center": [127.6, 38.0], "zoom": 6.4},
            entities=[ent("Douglas MacArthur", "Q127417", role="dismissed"),
                      ent("Harry S. Truman", "Q11613", role="dismissed him")])
    st.state("front", active=True)
    st.state("chuncheon", active=True)
    st.put("un", at=[127.2, 38.0], move="advance")
    conj(st)

    # 13 ── Kaesong talks, limited offensives
    st.step("talks", "Talks and the battles for the ridges", "July - November 1951",
            """Armistice talks began on 10 July 1951 at Kaesong, with Li Kenong and Qiao Guanghua leading the Chinese
            team, yet the fighting went on. From 31 August to 12 November the UN mounted a limited offensive to
            straighten the line and win better ground, with fierce battles at Bloody Ridge, the Punchbowl and
            Heartbreak Ridge. It cost about 60,000 casualties, 22,000 of them American; the Chinese and
            North Koreans lost an estimated 100,000 to 150,000 men without being broken. By November major UN offensives had ended.""",
            date=when(1951, 7, 10, end=(1951, 11, 12)),
            camera={"center": [127.6, 38.2], "zoom": 6.6},
            entities=[ent(*CN, role="negotiated and fought", show=True)])
    st.state("kaesong", state="captured", by=SIDE_N)
    st.put("pva", at=[127.4, 38.4], move="march", via=[(127.25, 38.35)])
    conj(st)

    # 14 ── armistice
    st.step("armistice", "Panmunjom and the armistice", "1952 - 27 July 1953",
            """Talks moved to Panmunjom and lasted over two years, the longest armistice negotiation in history.
            The sticking point was repatriation of prisoners, many of whom refused to go home; in December 1952 the
            UN General Assembly accepted India's proposal and set up a commission to supervise it. Stalin died on
            5 March 1953, and his successors wanted the war ended. The armistice was signed on 27 July 1953 by
            the Korean People's Army, the Chinese volunteers and the UN Command. Rhee refused to sign. A
            demilitarized zone followed the line roughly along the 38th parallel.""",
            date=when(1953, 7, 27),
            camera={"center": [127.6, 38.0], "zoom": 6.4},
            entities=[ent("Korean Armistice Agreement", "Q2862267", role="ended the fighting"),
                      ent("Korean Demilitarized Zone", "Q331990", role="new boundary"),
                      ent(*NK, show=True), ent(*SK, show=True), ent(*UN, show=True)])
    st.state("front", active=False)
    st.state("dmz", active=True)
    st.state("panmunjom", active=True)

    features = [
        city("seoul", SEOUL, "Seoul", name="Seoul", qid="Q8684"),
        city("pyongyang", PYONGYANG, "Pyongyang", name="Pyongyang", qid="Q18808"),
        city("suwon", SUWON, "Suwon", name="Suwon", qid="Q20714"),
        city("kaesong", KAESONG, "Kaesong", name="Kaesong", qid="Q109079"),
        city("busan", BUSAN, "Pusan", kind="port"),
        city("daegu", DAEGU, "Taegu"),
        city("daejeon", DAEJEON, "Taejon"),
        city("osan", OSAN, "Osan", kind="site"),
        city("wonju", WONJU, "Wonju"),
        city("incheon", INCHEON, "Incheon", kind="port"),
        city("hungnam", HUNGNAM, "Hungnam", kind="port"),
        city("dandong", DANDONG, "Antung (Dandong)"),
        city("unsan", UNSAN, "Unsan", kind="site"),
        city("chipyong", CHIPYONG, "Chipyong-ni", kind="site"),
        city("chuncheon", CHUNCHEON, "Chuncheon"),
        site("chosin", CHOSIN, "Chosin Reservoir", "Battle of Chosin Reservoir", "Q277337"),
        site("panmunjom", PANMUNJOM, "Panmunjom", "Korean Armistice Agreement", "Q2862267"),
        march("route-kpa", "North Korean advance, 1950", chain(KPA1, KPA2, KPA3), side=SIDE_N),
        march("route-un", "UN retreat and advance, 1950", chain(US1, US2, US3, US4), side=SIDE_U),
        march("route-sail", "Incheon landing force", sea_chain(SAIL), side=SIDE_U, route_kind="voyage"),
        march("route-pva", "Chinese advance, 1950-51", chain(PVA1, PVA2), side=SIDE_N),
        march("route-evac", "Hungnam evacuation", sea_chain(XSAIL), side=SIDE_U, route_kind="voyage"),
        region("kpa-south", "extent", "Area taken by North Korea, summer 1950",
               merge_rings(hull(SEOUL, DAEJEON, MOKPO, GWANGJU, ANDONG, km=30),
                           hull(KAESONG, SEOUL, CHUNCHEON, GANGNEUNG, SAMCHEOK, YEONGDEOK, ANDONG, km=15),
                           hull(GWANGJU, SUNCHEON, JINJU, km=15)), side=SIDE_N),
        region("perimeter-front", "front", "Pusan Perimeter",
               hull(BUSAN, POHANG, DAEGU, MASAN, km=15), side=SIDE_U),
        region("un-north", "extent", "UN-held North Korea, October 1950",
               hull(PYONGYANG, ANJU, WONSAN, HUNGNAM, SARIWON, (125.9, 38.2), (127.3, 38.25), (128.5, 38.25),
                    km=20), side=SIDE_U),
        region("pva-jan", "extent", "Chinese-North Korean advance, January 1951",
               hull(SEOUL, WONJU, CHUNCHEON, km=25), side=SIDE_N),
        region("front", "front", "Battle line, mid-1951 to 1953",
               _band(MDL, 8)),
        region("dmz", "extent", "Demilitarized Zone, 1953",
               _band(MDL, 3)),
    ]
    return st.doc(
        schema=3, slug="korean-war", kind="war",
        entity={"name": "Korean War", "wikidata": "Q8663"},
        title="The Korean War, 1950-1953", date_label="1950-1953", year=1950,
        period={"start": {"year": 1950, "month": 6}, "end": {"year": 1953, "month": 7}},
        camera={"center": [127.8, 37.8], "zoom": 5.8},
        intro="""On 25 June 1950 North Korea invaded the South. The two states had grown out of the zones into which
        the United States and the Soviet Union divided Korea at the 38th parallel in 1945, and each formed its
        own government in 1948. By early August the northern army held the whole South except a perimeter
        around Pusan; MacArthur's landing at Incheon in September then reversed the war, and UN forces advanced
        towards the Chinese border. In October Chinese volunteers crossed the Yalu, and by January 1951 they had
        driven the UN forces back below Seoul. By mid-1951 the line had settled near the 38th parallel and for
        two more years the two sides traded costly local attacks while negotiating. The armistice of 27 July 1953 stopped the
        fighting but brought no peace treaty.""",
        outcome="Ceasefire, no peace treaty: the border settled near the 38th parallel as a Demilitarized Zone, Korea stayed divided.",
        uncertainty="""Every march and sail line, the unit positions between named places and the shaded areas
        (North Korean ground in summer 1950, the Pusan Perimeter, UN-held North Korea, the January 1951 advance, the
        front line and the DMZ) are reconstructed. The front and the DMZ are drawn as one band along the 1953
        line through ridge battle sites, not traced from a map, and the front of mid-1951 lay somewhat
        differently. Pohang, Masan, Gwangju, Andong, Sariwon and Uijeongbu are approximate points.
        The sources say only that the Incheon force gathered at Pusan and in Japanese ports, so its route from
        Tokyo Bay is illustrative. The routes of X Corps by sea to Hungnam and of the Chinese 9th Army Group
        are not traced in the sources used. The sources disagree on who fired first at Ongjin, and the strength
        and casualty figures differ between sides.""",
        legend=[{"swatch": "#dc2626", "label": "North Korea and China", "style": "fill"},
                {"swatch": "#2563eb", "label": "UN Command and South Korea", "style": "fill"},
                {"swatch": "#6b7280", "label": "Battle line", "style": "line"}],
        sources=[{"title": "Korean War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Korean_War", "kind": "web"},
                 {"title": "Battle of Inchon - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Inchon",
                  "kind": "web"}],
        sides=[{"id": SIDE_N, "name": "North Korea and China", "color": "#dc2626",
                "polity": {"name": NK[0], "wikidata": NK[1]}},
               {"id": SIDE_U, "name": "UN Command and South Korea", "color": "#2563eb",
                "polity": {"name": SK[0], "wikidata": SK[1]}}],
        units=[{"id": "kpa", "side": SIDE_N, "kind": "army", "label": "Korean People's Army"},
               {"id": "pva", "side": SIDE_N, "kind": "army", "label": "Chinese People's Volunteers"},
               {"id": "pva9", "side": SIDE_N, "kind": "army", "label": "PVA 9th Army Group"},
               {"id": "un", "side": SIDE_U, "kind": "army", "label": "US Eighth Army and ROK"},
               {"id": "xcorps", "side": SIDE_U, "kind": "army", "label": "X Corps"},
               {"id": "fleet", "side": SIDE_U, "kind": "fleet", "label": "UN amphibious fleet"}],
        features=features,
    )
