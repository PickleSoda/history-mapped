"""Vietnam War, 1955-1975 — map story builder (schema 3, war).
Sources: the Wikipedia article 'Vietnam War' (sections on the Diem era, escalation, Tet, Vietnamization,
the 1973-75 campaigns, aftermath), read through `brief` and `research`.
Anchors: town points from OSM/Wikidata via `places` (Hanoi, Haiphong, Saigon, Da Nang, Hue, Khe Sanh, Ban Ma Thuot,
Xuan Loc, Phnom Penh, Tchepone, Sihanoukville, An Loc, Quang Tri, Vinh, Pleiku, Kon Tum, Vientiane); Xuan Loc,
Dak To, the DMZ, Parrot's Beak, Fishhook, Quy Nhon, Nha Trang and Cam Ranh from Wikidata P625 via `research`.
Reconstructed: the Ho Chi Minh Trail line, the Tonkin Gulf ship position, Tay Ninh point, every unit move, and the
shaded fronts (all conjectural)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

HANOI = (105.854, 21.028)
HAIPHONG = (106.679, 20.883)
SAIGON = (106.700, 10.779)
DANANG = (108.224, 16.069)
HUE = (107.586, 16.464)
KHE_SANH = (106.738, 16.627)
BMT = (108.048, 12.680)
XUAN_LOC = (107.239, 10.923)    # Battle of Xuan Loc P625 (the 1975 town, now Long Khanh)
PHNOM = (104.920, 11.568)
TCHEPONE = (106.237, 16.682)
SIHANOUK = (103.522, 10.622)
AN_LOC = (106.602, 11.653)
QUANG_TRI = (107.186, 16.754)
VINH = (105.691, 18.736)
PLEIKU = (108.000, 13.977)
KON_TUM = (108.000, 14.348)
VIENTIANE = (102.613, 17.964)
TAY_NINH = (106.10, 11.31)      # approximate, conjectural
TONKIN = (107.6, 19.3)          # Gulf of Tonkin patrol position, conjectural
MU_GIA = (105.78, 17.67)        # approximate pass, conjectural
DAK_TO = (107.799, 14.651)      # Battle of Dak To P625
DMZ = (107.036, 16.988)         # Vietnamese Demilitarized Zone P625
PARROT = (106.010, 11.038)      # Parrot's Beak, Cambodia P625
FISHHOOK = (106.25, 11.75)      # Fishhook (Cambodia) P625
QUY_NHON = (109.232, 13.770)
NHA_TRANG = (109.191, 12.241)
CAM_RANH = (109.137, 11.914)

TRAIL1 = [VINH, MU_GIA, TCHEPONE]
TRAIL2 = [TCHEPONE, (106.75, 15.3), (106.9, 14.0)]
TRAIL3 = [(106.9, 14.0), (107.0, 12.6), (106.6, 11.9), TAY_NINH]

US = ("United States", "Q30")
DRV = ("Democratic Republic of Vietnam", "Q172640")
RVN = ("Republic of Vietnam", "Q180573")
NLF = ("National Liberation Front of South Vietnam", "Q174423")


def build() -> dict:
    st = Story()

    st.step("partition", "Two Vietnams", "1955 to 1957", """After the French defeat the 1954 Geneva settlement split Vietnam at the 17th parallel. In the north Ho Chi Minh's communists ruled from Hanoi; in the south Ngo Dinh Diem, backed by the United States, took control, and the Republic of Vietnam dates from October 1955. Le Duan's 1956 plan to revive armed struggle was rejected, as China and the Soviet Union opposed armed confrontation, yet tentative measures began that December. From 1957 the Viet Cong stepped up guerrilla warfare in the South, so civil war was part of the conflict from its first days.""",
            date=when(1955, 11, end=(1957, 12)), camera={"center": [106.5, 16.0], "zoom": 5.0},
            entities=[ent(*DRV, role="communist north", show=True), ent(*RVN, role="US-backed south", show=True),
                      ent("Ho Chi Minh", "Q36014", role="leader of the north"),
                      ent("Ngo Dinh Diem", "Q192502", role="ruler of the south"),
                      ent("Le Duan", "Q466001", role="southern communist leader")])
    st.state("hanoi", active=True)
    st.state("saigon", active=True)
    st.put("vc", start=list(TAY_NINH), at=list(TAY_NINH))
    st.note(DMZ, "17th parallel", "label")

    st.step("trail", "The road south", "May 1959", """In January 1959 the Vietnamese Workers' Party approved a people's war in the South. In May it set up Group 559 to upgrade the Ho Chi Minh Trail, then a six-month mountain trek through Laos. About 500 men regrouped in 1954 went south along it in its first year, and the first arms delivery was completed in August. On 28 July North Vietnamese and Pathet Lao forces invaded Laos, fighting the Royal Lao Army along the border. The trail line here is a schematic reconstruction of a network of tracks, not a surveyed road.""",
            date=when(1959, 5, end=(1959, 8)),
            entities=[ent(*DRV, role="built the trail"), ent("Pathet Lao", "Q858887", role="Lao allies"),
                      ent("Kingdom of Laos", "Q870055", role="trail ran through it", show=True)])
    st.state("trail", active=True, line=chain(TRAIL1, TRAIL2, TRAIL3))
    st.state("tchepone", active=True)
    st.state("vientiane", active=True)
    st.put("convoy", start=list(VINH), at=list(TAY_NINH), move="march", via=TRAIL1[1:] + TRAIL2[1:] + TRAIL3[1:-1])
    conj(st)

    st.step("nlf", "The Front is formed", "September to December 1960", """At its Third Party Congress in September 1960 the northern party authorised a National Liberation Front for South Vietnam, set up on 20 December in the borderlands of Tay Ninh. It called on every anti-government insurgent, communist or not, to fight under one banner, while Hanoi hid its control. Its activities were directed through COSVN. The Front demanded the withdrawal of American personnel and a non-aligned foreign policy, and its leaders were often kept secret. The Tay Ninh point is approximate.""",
            date=when(1960, 9, end=(1960, 12)), camera={"center": [106.4, 13.0], "zoom": 5.2},
            entities=[ent(*NLF, role="insurgent front", show=False), ent(*DRV, role="directed it")])
    st.state("tayninh", active=True)
    st.hide("convoy")

    st.step("tonkin", "The Gulf of Tonkin", "August 1964", """In early 1964 South Vietnamese commandos began US-backed raids on the northern coast. On 2 August the destroyer USS Maddox, on a patrol supporting them, fired on approaching torpedo boats. A second attack reported on 4 August is now known not to have happened, and the intelligence had been skewed. The incident led the United States to strike Vietnamese gunboats, and on 7 August Congress passed the Gulf of Tonkin Resolution, which Johnson used as authority to widen the war. The ship's position on the map is only indicative.""",
            date=when(1964, 8, end=(1964, 8)), camera={"center": [107.5, 18.3], "zoom": 5.6},
            entities=[ent(*US, role="struck gunboats", show=True), ent(*DRV, role="accused of the attacks"),
                      ent("Lyndon B. Johnson", "Q9640", role="president")])
    st.state("tonkin", active=True)
    st.hide("vc")
    st.state("haiphong", active=True)
    st.put("ship", start=[107.9, 18.9], at=list(TONKIN), move="sail")
    conj(st)

    st.step("landing", "Rolling Thunder and the Marines", "March 1965", """After an attack on a US base in February 1965 air strikes began, and Operation Rolling Thunder went on for three years, dropping about a million tons of ordnance on the North to force it to stop supporting the Viet Cong. On 8 March 3,500 Marines landed near Da Nang to guard the air base. It was the start of the American ground war, and by December the force had grown to nearly 200,000. Public opinion at home overwhelmingly backed the deployment.""",
            date=when(1965, 3), camera={"center": [106.9, 17.0], "zoom": 5.4},
            entities=[ent(*US, role="entered the ground war", show=True), ent("Operation Rolling Thunder", "Q547247", role="air campaign"),
                      ent(*DRV, role="bombed")])
    st.hide("ship")
    st.state("danang", active=True)
    st.put("us", start=[108.6, 16.1], at=list(DANANG), move="landing")

    st.step("buildup", "Westmoreland's war", "1965 to 1967", """General William Westmoreland judged that American troops could defeat the Viet Cong and pressed for an aggressive offensive posture, sidelining the South Vietnamese army. His three-phase plan aimed to halt the losing trend by the end of 1965, then seize the initiative, and the commitment became open-ended. American forces in the country would peak at 543,400 in April 1969, while allied contingents including South Korea and Australia also joined. Hanoi sent its own regulars south along the trail to meet them.""",
            date=when(1965, 7, end=(1967, 12)),
            entities=[ent("William Westmoreland", "Q298793", role="US commander", show=False), ent(*US, role="main intervenor", show=True),
                      ent(*DRV, role="sent regulars south")])
    st.put("pavn", start=list(VINH), at=list(PLEIKU), move="march", via=TRAIL1[1:] + [TRAIL2[1], (107.3, 14.6)])
    conj(st)
    st.put("us", at=list(HUE), move="advance")
    st.state("hue", active=True)
    st.state("pleiku", active=True)

    st.step("khesanh", "Lured to the hinterland", "Late 1967", """In late 1967 North Vietnamese regulars lured American forces into the hinterlands at Dak To and at the Marine base of Khe Sanh, where the Hill Fights were fought. These were diversions, meant to draw US strength toward the Central Highlands and the border while preparations for a far larger blow went on. Le Duan led the militant line in Hanoi and wanted a decisive victory through a general uprising in the cities. In November Westmoreland had told Americans that the end 'comes into view'.""",
            date=when(1967, 10, end=(1967, 12)), camera={"center": [107.2, 15.5], "zoom": 6.0},
            entities=[ent(*DRV, role="planned the offensive"), ent("Le Duan", "Q466001", role="militant line"),
                      ent("William Westmoreland", "Q298793", role="optimistic public claims")])
    st.state("khesanh", active=True)
    st.put("us", at=list(KHE_SANH), move="advance")
    st.put("pavn", at=list(DAK_TO), move="march")
    st.state("dakto", active=True)
    st.state("kontum", active=True)

    st.step("tet", "The Tet Offensive", "January to February 1968", """In late January 1968 more than 85,000 Viet Cong and North Vietnamese troops attacked over 100 cities and bases, including the US Embassy in Saigon. Most places were retaken within weeks, but the former imperial capital Hue was held for 26 days, and about 2,800 civilians and prisoners were executed there. American firepower left 80 percent of the city in ruins. The hoped-for uprising and ARVN defections never came, so the offensive failed militarily, yet it shocked the American public, whose approval of the war fell from 40 to 26 percent.""",
            date=when(1968, 1, end=(1968, 2)), camera={"center": [107.4, 13.8], "zoom": 5.3},
            entities=[ent("Tet Offensive", "Q82542", role="the offensive", show=False), ent(*NLF, role="main attackers"),
                      ent(*DRV, role="planned it"), ent(*RVN, role="attacked", show=True)])
    st.state("saigon", active=True, state="contested")
    st.state("hue", active=True, state="captured", by="n")
    st.state("quangtri", active=True)
    st.put("pavn", start=list(DAK_TO), at=list(HUE), move="attack", via=[(107.2, 15.2)])
    conj(st)
    st.put("vc", start=list(TAY_NINH), at=list(SAIGON), move="attack")
    st.put("us", at=list(HUE), move="advance")

    st.step("aftertet", "Talks begin", "March to October 1968", """Westmoreland and General Earle Wheeler, chairman of the Joint Chiefs, asked for more than 200,000 extra troops; the request leaked, and Westmoreland was replaced by his deputy Creighton Abrams in March 1968. Johnson declined to seek re-election, and on 10 May peace talks opened in Paris. They stalled for five months until Johnson halted the bombing of the North. Hanoi had grasped that total victory was out of reach and settled on the formula of talking while fighting, so the May Offensive, and another offensive two months later, ran alongside the negotiations.""",
            date=when(1968, 3, end=(1968, 10)), camera={"center": [106.9, 16.0], "zoom": 5.0},
            entities=[ent("Lyndon B. Johnson", "Q9640", role="stood down"), ent(*US, role="began talks", show=True),
                      ent(*DRV, role="talking while fighting")])
    st.state("hue", active=True, state="held")
    st.state("saigon", active=True, state="held")
    st.hide("pavn")
    st.hide("us")
    st.hide("vc")

    st.step("menu", "Secret bombing of Cambodia", "March 1969", """Cambodia had been neutral since 1955 under Prince Sihanouk, who allowed the North Vietnamese and Viet Cong to use the port of Sihanoukville and the Sihanouk Trail. In March 1969 President Nixon opened a secret bombing campaign, Operation Menu, against communist sanctuaries along the Cambodian border with Vietnam. Only five congressional officials were told. The raids went on until 26 May 1970. The shaded strip marks the border sanctuaries only roughly.""",
            date=when(1969, 3), camera={"center": [105.5, 11.8], "zoom": 6.0},
            entities=[ent("Richard Nixon", "Q9588", role="ordered the bombing"), ent(*US, role="bombing", show=True),
                      ent("Kingdom of Cambodia", "Q2638486", role="neutral kingdom")])
    st.state("sihanouk", active=True)
    st.state("sanct", active=True, area=hull(PARROT, FISHHOOK, km=20))

    st.step("cambodia", "Into Cambodia", "1970 to 1971", """In March 1970 Sihanouk was deposed by his prime minister Lon Nol, who demanded that North Vietnamese troops leave. In April and May North Vietnam invaded Cambodia at the request of the Khmer Rouge, and US and ARVN forces launched the Cambodian campaign in May against the bases. The incursion set off protests at home; National Guardsmen killed students at Kent State. A 1971 PAVN counter-offensive recaptured most of the border areas and mauled Lon Nol's army, while the American bombing went on under Operation Freedom Deal.""",
            date=when(1970, 3, end=(1971, 12)), camera={"center": [105.3, 11.8], "zoom": 6.0},
            entities=[ent("Khmer Republic", "Q1054184", role="Lon Nol regime", show=True),
                      ent("Khmer Rouge", "Q191764", role="insurgents"), ent(*DRV, role="invaded"),
                      ent(*US, role="struck the border bases", show=True)])
    st.state("phnom", active=True)
    st.put("us", start=list(AN_LOC), at=list(FISHHOOK), move="attack")
    st.put("arvn", start=list(SAIGON), at=list(PARROT), move="attack")
    conj(st)

    st.step("lamson", "Lam Son 719", "February 1971", """In February 1971 the ARVN, by now with American air support but no American ground troops, launched Operation Lam Son 719, the first big ground attempt to cut the Ho Chi Minh Trail. It was to test Vietnamization. After a good start it slowed against fierce resistance, and Thieu halted the advance. He then sent air assault troops to take the Tchepone crossroads and withdraw, though they faced four times their number. The retreat became a rout; by some estimates half the ARVN troops were killed or captured and half the helicopters downed. Nixon and Thieu called it an operational success, but it showed the army's limits.""",
            date=when(1971, 2, end=(1971, 3)), camera={"center": [106.4, 16.4], "zoom": 7.0},
            entities=[ent(*RVN, role="attacked with US air cover", show=True), ent("Nguyen Van Thieu", "Q313707", role="halted the advance"),
                      ent("Kingdom of Laos", "Q870055", role="battleground", show=True)])
    st.state("tchepone", active=True)
    st.state("sanct", active=False)
    st.hide("arvn")
    st.hide("us")
    st.put("arvnn", start=list(KHE_SANH), at=list(TCHEPONE), move="attack")
    st.put("pavn", start=list(VINH), at=list(TCHEPONE), move="march", via=[MU_GIA])
    conj(st)

    st.step("easter", "The Easter Offensive", "March to October 1972", """In 1972 North Vietnam attacked conventionally with 300,000 men and hundreds of tanks. The PAVN overran the northern provinces and attacked toward Saigon from Cambodia, threatening to cut the country in two. The worst fighting came at An Loc and Kontum. With US ground troops leaving, American air power, under Operation Linebacker, carried the ARVN's defence, and the offensive was halted with heavy losses, estimated at over 200,000 soldiers and civilians on both sides. In May the US Navy mined Haiphong harbour from the air to stop Soviet and Chinese supplies.""",
            date=when(1972, 3, end=(1972, 10)), camera={"center": [107.3, 14.2], "zoom": 5.4},
            entities=[ent(*DRV, role="attacked conventionally"), ent(*RVN, role="held with air support", show=True),
                      ent(*US, role="air power and mining", show=True)])
    st.state("anloc", active=True)
    st.hide("arvnn")
    st.state("front", active=True, area=hull(QUANG_TRI, KHE_SANH, km=15))
    st.put("arvn", start=list(SAIGON), at=list(AN_LOC), move="advance")
    st.hide("pavn")
    st.put("pavn", start=list(HANOI), at=list(QUANG_TRI), move="attack", via=[VINH, (106.8, 17.4)])
    conj(st)

    st.step("accords", "Linebacker II and the Paris Accords", "December 1972 to January 1973", """After secret talks between Kissinger and Le Duc Tho reached a draft in October, Thieu objected, and Hanoi publicised the terms. To bring Hanoi back and show support for Saigon, Nixon ordered Operation Linebacker II, a bombing of Hanoi and Haiphong in December. All US combat activity stopped on 15 January 1973, and on 27 January the Paris Peace Accords were signed. They ended direct US involvement, set a ceasefire, and let 200,000 communist troops remain in the South, so the war was suspended, not settled.""",
            date=when(1972, 12, end=(1973, 1)), camera={"center": [106.5, 19.5], "zoom": 5.8},
            entities=[ent("Richard Nixon", "Q9588", role="ordered Linebacker II"), ent(*US, role="withdrew", show=True),
                      ent(*DRV, role="signed"), ent(*RVN, role="reluctantly signed", show=True)])
    st.state("hanoi", active=True)
    st.hide("arvn")
    st.hide("arvnn")
    st.hide("pavn")

    st.step("bmt", "Campaign 275", "March 1975", """On 10 March 1975 General Van Tien Dung opened Campaign 275, a limited offensive into the Central Highlands with tanks and heavy artillery. The target was Ban Me Thuot, whose capture would expose Pleiku and the coastal route for a campaign planned for 1976. The ARVN collapsed, to Hanoi's surprise. Thieu ordered the Highlands abandoned in a rushed policy of being 'light at the top, heavy at the bottom', and the retreat from Pleiku and Kon Tum toward the coast, the convoy of tears, turned into disaster.""",
            date=when(1975, 3, end=(1975, 3)), camera={"center": [108.4, 13.7], "zoom": 6.2},
            entities=[ent(*DRV, role="offensive"), ent(*RVN, role="collapsed in the Highlands", show=True),
                      ent("Nguyen Van Thieu", "Q313707", role="ordered the withdrawal")])
    st.state("bmt", active=True, state="captured", by="n")
    st.put("pavn", start=[107.2, 13.0], at=list(BMT), move="attack")
    st.put("arvn", start=list(PLEIKU), at=[108.9, 13.2], move="retreat")
    conj(st)

    st.step("collapse", "Hue and Da Nang fall", "22 to 30 March 1975", """On 20 March Thieu reversed himself and ordered Hue, the third-largest city, held at all costs, then changed policy again. PAVN attacked Hue on 22 March; panic spread and resistance withered. By 30 March 100,000 leaderless ARVN troops had surrendered as the PAVN marched through Da Nang. The fall of that city ended the defence of the Central Highlands and the northern provinces. With the northern half of the country under its control, the Politburo ordered the final drive on Saigon.""",
            date=when(1975, 3, end=(1975, 3)), camera={"center": [108.0, 14.5], "zoom": 5.4},
            entities=[ent(*DRV, role="advanced"), ent(*RVN, role="losing the north", show=True)])
    st.state("hue", active=True, state="captured", by="n")
    st.state("danang", active=True, state="captured", by="n")
    st.state("front", active=False)
    st.state("north75", active=True, area=hull(DANANG, BMT, QUANG_TRI, km=10))
    st.hide("pavn")
    st.put("pavn", start=list(QUANG_TRI), at=list(DANANG), move="attack", via=[HUE])
    conj(st)
    st.hide("arvn")

    st.step("fallsaigon", "The fall of Saigon", "April 1975", """On 7 April three PAVN divisions attacked Xuan Loc, 64 km northeast of Saigon, where ARVN troops made a last stand until ordered to withdraw on 21 April. Thieu resigned that day, declared that America had betrayed the South, and left for Taiwan. The Ho Chi Minh Campaign aimed to take Saigon before 1 May, to beat the monsoon and prevent redeployment. Saigon fell on 30 April 1975. In Phnom Penh the Khmer Republic had ended a fortnight earlier, on 17 April, when the Khmer Rouge took the capital.""",
            date=when(1975, 4, end=(1975, 4)), camera={"center": [107.0, 12.5], "zoom": 5.6},
            entities=[ent(*DRV, role="victor"), ent(*RVN, role="ended 30 April 1975", show=True),
                      ent("Khmer Rouge", "Q191764", role="took Phnom Penh"), ent("Khmer Republic", "Q1054184", role="fell 17 April", show=True)])
    st.state("xuanloc", active=True, state="captured", by="n")
    st.state("saigon", active=True, state="captured", by="n")
    st.state("phnom", active=True, state="captured", by="n")
    st.state("north75", area=hull(QUANG_TRI, DANANG, QUY_NHON, NHA_TRANG, CAM_RANH, XUAN_LOC, SAIGON, BMT, km=10))
    st.hide("pavn")
    st.put("pavn", start=list(BMT), at=list(XUAN_LOC), move="attack", via=[(107.9, 11.9)])
    st.put("pavn", at=list(SAIGON), move="attack")

    st.step("aftermath", "Reunification and exodus", "1975 to 1976", """Vietnam was formally reunified as the Socialist Republic of Vietnam in 1976, and the Kingdom of Laos ended in December 1975 under the Pathet Lao. In Cambodia Hanoi had lost its hold on the Khmer Rouge, who under Pol Pot would kill between one and three million Cambodians. More than 3 million people left Vietnam, Laos and Cambodia in the refugee crisis after 1975, many by boat. Between 1975 and 1998 about 1.2 million resettled in the United States; the UNHCR and the author Nghia M. Vo put the boat people who died at sea at 200,000 to 250,000.""",
            date=when(1975, 5, end=(1976, 7)), camera={"center": [105.5, 14.5], "zoom": 4.8},
            entities=[ent(*DRV, role="reunified the country"), ent("Pathet Lao", "Q858887", role="took power in Laos"),
                      ent("Kingdom of Laos", "Q870055", role="abolished 1975", show=True)])
    st.state("vientiane", active=True, state="captured", by="n")
    st.hide("vc")
    st.hide("convoy")

    features = [
        city("hanoi", HANOI, "Hanoi", name="Hanoi", kind="city"),
        city("haiphong", HAIPHONG, "Haiphong", kind="port"),
        city("saigon", SAIGON, "Saigon", kind="city"),
        city("danang", DANANG, "Da Nang", kind="port"),
        city("hue", HUE, "Hue", kind="city"),
        city("khesanh", KHE_SANH, "Khe Sanh", kind="site"),
        city("bmt", BMT, "Ban Me Thuot", kind="city"),
        city("pleiku", PLEIKU, "Pleiku", kind="city"),
        city("kontum", KON_TUM, "Kon Tum", kind="city"),
        city("dakto", DAK_TO, "Dak To", kind="site"),
        city("xuanloc", XUAN_LOC, "Xuan Loc", kind="city"),
        city("anloc", AN_LOC, "An Loc", kind="city"),
        city("quangtri", QUANG_TRI, "Quang Tri", kind="city"),
        city("tchepone", TCHEPONE, "Tchepone", kind="site"),
        city("phnom", PHNOM, "Phnom Penh", kind="city"),
        city("sihanouk", SIHANOUK, "Sihanoukville", kind="port"),
        city("vientiane", VIENTIANE, "Vientiane", kind="city"),
        city("tayninh", TAY_NINH, "Tay Ninh (approx.)", kind="site"),
        city("tonkin", TONKIN, "Gulf of Tonkin (approx.)", kind="site"),
        march("trail", "Ho Chi Minh Trail (schematic)", chain(TRAIL1, TRAIL2, TRAIL3), side="n", route_kind="road"),
        region("sanct", "affected", "Border sanctuaries struck, 1969-70", hull(PARROT, FISHHOOK, km=20), side="us"),
        region("front", "front", "Northern provinces overrun, 1972", hull(QUANG_TRI, KHE_SANH, km=15), side="n"),
        region("north75", "extent", "Territory taken by PAVN, March-April 1975", hull(DANANG, BMT, QUANG_TRI, km=10), side="n"),
    ]
    return st.doc(
        schema=3, slug="vietnam-war", kind="war",
        entity={"name": "Vietnam War", "wikidata": "Q8740"},
        title="Vietnam War, 1955-1975", date_label="1955-1975", year=1955,
        period={"start": {"year": 1955, "month": 11}, "end": {"year": 1976, "month": 7}},
        camera={"center": [106.5, 15.5], "zoom": 4.9},
        intro="""The Vietnam War, fought from about 1955 to 30 April 1975, was a colonial aftermath, a civil war and a Cold War theatre at once. After the 1954 partition North Vietnam, aided by China and the Soviet Union, backed an insurgency in the South, whose government depended on the United States. American forces entered in strength from 1965. The Tet Offensive of 1968 was a tactical defeat for the communists but fed growing opposition to the war in the United States, and from 1969 the United States handed the fighting to the South Vietnamese army, while allied ground attacks crossed into Cambodia in 1970 and Laos in 1971. The 1973 Paris Accords ended direct US involvement; in 1975 a final northern offensive took Saigon.""",
        outcome="North Vietnamese victory: Saigon fell on 30 April 1975 and Vietnam was reunified in 1976, with Laos and Cambodia also under communist rule.",
        uncertainty="""The Ho Chi Minh Trail is a schematic line through Laos and the Cambodian border, not a surveyed road. The Gulf of Tonkin ship position, the Tay Ninh point, the shaded border-sanctuary, northern-provinces and 1975 territorial areas, and every unit move are reconstructions. Casualty estimates differ widely: Vietnamese dead range from about 966,000 to over 3 million in the sources, and the account of the 4 August 1964 incident was revised by a document declassified in 2005. Unit markers stand for forces, not exact deployments.""",
        legend=[{"swatch": "#b91c1c", "label": "North Vietnam and allies", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "United States and South Vietnam", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Ho Chi Minh Trail (schematic)", "style": "line"}],
        sources=[{"title": "Vietnam War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Vietnam_War", "kind": "web"},
                 {"title": "Viet Cong - Wikipedia", "url": "https://en.wikipedia.org/wiki/Viet_Cong", "kind": "web"},
                 {"title": "Operation Menu - Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Menu", "kind": "web"},
                 {"title": "Operation Lam Son 719 - Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Lam_Son_719", "kind": "web"},
                 {"title": "Easter Offensive - Wikipedia", "url": "https://en.wikipedia.org/wiki/Easter_Offensive", "kind": "web"},
                 {"title": "Khmer Republic - Wikipedia", "url": "https://en.wikipedia.org/wiki/Khmer_Republic", "kind": "web"},
                 {"title": "Kingdom of Laos - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kingdom_of_Laos", "kind": "web"}],
        sides=[{"id": "n", "name": "North Vietnam and allies", "color": "#b91c1c", "polity": {"name": DRV[0], "wikidata": DRV[1]}},
               {"id": "s", "name": "South Vietnam", "color": "#2563eb", "polity": {"name": RVN[0], "wikidata": RVN[1]}},
               {"id": "us", "name": "United States", "color": "#0ea5e9", "polity": {"name": US[0], "wikidata": US[1]}}],
        units=[{"id": "vc", "side": "n", "kind": "group", "label": "Viet Cong"},
               {"id": "convoy", "side": "n", "kind": "caravan", "label": "Trail convoy"},
               {"id": "pavn", "side": "n", "kind": "army", "label": "PAVN main force"},
               {"id": "us", "side": "us", "kind": "army", "label": "US ground forces"},
               {"id": "arvn", "side": "s", "kind": "army", "label": "ARVN"},
               {"id": "arvnn", "side": "s", "kind": "army", "label": "ARVN northern forces"},
               {"id": "ship", "side": "us", "kind": "ship", "label": "USS Maddox"}],
        features=features,
    )
