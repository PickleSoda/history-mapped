"""Gulf War, 1990-1991 — map story builder (schema 3, war).
Sources: Wikipedia "Gulf War" (Background, Invasion of Kuwait, Run-up, Early battles, Breach, Ground campaign,
End of active hostilities, Aftermath) read through `brief` and `research`.
Anchors: cities, Khafji, Al Jahra, Safwan, Basra, Kuwait airport from OSM/Wikidata points (places); Medina Ridge P625.
Reconstructed: all unit moves and routes, the Highway of Death stretch, the VII Corps approach, staging areas, uprising region.

SUPPORT:
invasion: Gulf War > Background; Gulf War > Invasion of Kuwait
occupation: Gulf War > Invasion of Kuwait
shield: Gulf War > Creating a coalition; Gulf War > Run-up to the war
air: Gulf War > Early battles > Air campaign
scuds: Gulf War > Early battles > Iraqi Scud missile strikes on Israel and Saudi Arabia
khafji: Gulf War > Early battles > Iraqi invasion of Saudi Arabia (Battle of Khafji)
prep: Gulf War > Breach; Gulf War > Ground campaign
offensive: Gulf War > Ground campaign > Liberation of Kuwait; Gulf War > Ground campaign
liberation: Gulf War > Ground campaign > Liberation of Kuwait; Gulf War > Aftermath > Highway of Death
tanks: Gulf War > Ground campaign
ceasefire: Gulf War > End of active hostilities
aftermath: Gulf War > End of active hostilities; Gulf War > Aftermath > Kuwaiti oil fires
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

KUWAIT_CITY = (47.973, 29.380)
BASRA = (47.809, 30.495)
SAFWAN = (47.716, 30.116)
JAHRA = (47.672, 29.347)
BAGHDAD = (44.387, 33.306)
RIYADH = (46.716, 24.639)
DHAHRAN = (50.120, 26.297)
KHAFJI = (48.492, 28.423)
HAFAR = (45.963, 28.433)
RAMAT_GAN = (34.824, 32.070)
KW_AIRPORT = (47.955, 29.220)
MEDINA = (46.935, 30.174)
BUSAYYAH = (46.109, 30.113)
NASIRIYAH = (46.240, 31.044)
NAJAF = (44.33, 32.00)
KARBALA = (44.02, 32.62)
SAUDI_BORDER_W = (46.2, 29.1)
SAUDI_BORDER_E = (48.0, 28.42)
HWY_N = (47.62, 29.90)

IRAQ = ("Ba'athist Iraq", "Q3108185")
KUWAIT = ("Kuwait", "Q817")
SAUDI = ("Saudi Arabia", "Q851")
USA = ("United States", "Q30")
UK = ("United Kingdom", "Q145")
EGYPT = ("Egypt", "Q79")
FRANCE = ("France", "Q142")

INV = [BASRA, SAFWAN, (47.8, 29.75), KUWAIT_CITY]
VII = [SAUDI_BORDER_W, (46.1, 29.9), BUSAYYAH, MEDINA, (47.45, 29.75)]
HWY = [JAHRA, (47.65, 29.6), HWY_N]
KUWAIT_AREA = hull(KUWAIT_CITY, JAHRA, (46.6, 29.1), (47.7, 30.05), (48.0, 29.95), (48.35, 28.6), (47.7, 28.6), km=8)


def build() -> dict:
    st = Story()

    st.step("invasion", "The invasion of Kuwait", "2 August 1990", """Iraq came out of the war with Iran in 1988 heavily in debt, much of it owed to Saudi Arabia and Kuwait, and it pressed both to forgive it. It also accused Kuwait of overproducing oil and so depressing the price. After the Jeddah talks left a gap between Iraq's demand for ten billion dollars and Kuwait's offer of five hundred million, Saddam Hussein ordered the attack. It began on 2 August 1990 with bombing of Kuwait City. Commandos crossed the border first, a main force drove down the highway to the capital, and a second force swung east to cut the city off from the south.""",
            date=when(1990, 8), camera={"center": [47.6, 29.8], "zoom": 6.3},
            entities=[ent(*IRAQ, role="invader", show=True), ent(*KUWAIT, role="invaded", show=True),
                      ent("Saddam Hussein", "Q1316", role="Iraqi president"),
                      ent("Iraqi invasion of Kuwait", "Q856650", role="opening operation")])
    st.state("route-inv", active=True, line=chain(INV))
    st.state("kuwait-city", active=True, state="captured", by="iraq")
    st.put("iraq-army", start=list(BASRA), at=list(KUWAIT_CITY), move="advance", via=INV[1:-1])
    conj(st)
    st.put("kuwait-army", start=list(KUWAIT_CITY), at=list(JAHRA), move="march")
    st.note(JAHRA, "Kuwaiti armour defends near Al Jahra", "clash")

    st.step("occupation", "Kuwait overrun", "2 to 8 August 1990", """Within twelve hours most resistance had ended and the royal family had fled. After two days of intense combat most of the Kuwaiti army had either been overrun or escaped to Saudi Arabia, and the emir and key ministers drove south along the highway to refuge there. Iraqi forces consolidated Kuwait City, then redeployed along the Saudi border. Saddam first set up a short-lived puppet government and on 8 August named his cousin Ali Hassan al-Majid as governor. Kuwaitis also founded an armed resistance, whose casualty rate far exceeded that of the coalition forces and Western hostages.""",
            date=when(1990, 8, end=(1990, 8)), camera={"center": [47.9, 29.0], "zoom": 6.6},
            entities=[ent(*IRAQ, show=True), ent(*KUWAIT, show=True),
                      ent("Republic of Kuwait", "Q868942", role="Iraqi puppet state"),
                      ent("Jaber al-Ahmad al-Sabah", "Q217194", role="emir, fled to Saudi Arabia")])
    st.put("iraq-army", at=[47.95, 28.75], move="march", via=[KUWAIT_CITY])
    st.put("kuwait-army", at=[48.25, 28.3], move="retreat", via=[(48.0, 29.0)])
    conj(st)
    st.state("kuwait-zone", active=True, area=KUWAIT_AREA)

    st.step("shield", "Operation Desert Shield", "August 1990 to January 1991", """The Security Council demanded withdrawal on the day of the invasion and authorized an embargo four days later. US forces built up in Saudi Arabia, and a coalition of forces from 42 countries was assembled, the broadest alliance since the Second World War. Its largest contributors were the United States, Saudi Arabia, the United Kingdom and Egypt. Norman Schwarzkopf commanded. On 29 November the Council authorized all necessary means if Iraq had not left Kuwait by 15 January 1991. Iraq held on, with several hundred thousand troops in Kuwait.""",
            date=when(1990, 8, end=(1991, 1)), camera={"center": [47.5, 27.5], "zoom": 5.2},
            entities=[ent(*USA, role="leading contributor", show=True), ent(*SAUDI, role="host of the buildup", show=True),
                      ent(*UK, role="contributor"), ent(*EGYPT, role="contributor"), ent(*FRANCE, role="contributor"),
                      ent("Norman Schwarzkopf Jr.", "Q310188", role="coalition commander"),
                      ent("George H. W. Bush", "Q23505", role="US president")])
    st.state("riyadh", active=True)
    st.state("dhahran", active=True)
    st.put("coalition", start=list(RIYADH), at=list(HAFAR), move="march", via=[(46.2, 26.5)])
    conj(st)
    st.note(DHAHRAN, "US supplies landed at Dhahran and Dammam", "label")

    st.step("air", "Desert Storm opens: the air campaign", "17 January 1991", """After the deadline passed, the coalition began an aerial and naval bombardment of Iraq and Iraqi-occupied Kuwait. It went on for 42 days and nights, in one of the most intensive air bombardments in military history: over 100,000 sorties and 88,500 tonnes of bombs, which destroyed military and civilian infrastructure alike. Its first targets were Iraqi command and control bunkers, Scud launch sites, telecommunications and airfields. Iraqi air defences proved surprisingly ineffective, and the coalition lost only 75 aircraft.""",
            date=when(1991, 1, end=(1991, 2)), camera={"center": [45.5, 31.0], "zoom": 5.4},
            entities=[ent(*USA, show=True), ent(*IRAQ, show=True),
                      ent("Gulf War air campaign", "Q8256467", role="air phase"),
                      ent("Chuck Horner", "Q5115534", role="air commander")])
    st.fire("coalition", BAGHDAD, "Air and naval strikes on Iraq")
    conj(st)
    st.state("baghdad", active=True)

    st.step("scuds", "Scud missiles on Israel and Saudi Arabia", "January to February 1991", """Iraq had said openly that it would attack Israel if invaded, and after the bombing began it fired eight missiles the next day. In all it fired 88 Scuds during the war. Iraq hoped to provoke an Israeli response, so that Arab states would leave the coalition rather than fight beside Israel. Bush pressed Prime Minister Shamir not to retaliate, and the coalition promised Patriot missiles for Israel's defence. Fired at extreme range, the Scuds were inaccurate, and two Israeli civilians died as a direct result. Iraq fired 47 Scuds into Saudi Arabia, and on 25 February one hit a US Army barracks in Dhahran, killing 28 soldiers.""",
            date=when(1991, 1, end=(1991, 2)), camera={"center": [42.0, 30.0], "zoom": 4.4},
            entities=[ent(*IRAQ, show=True), ent(*SAUDI, show=True), ent("Tariq Aziz", "Q315214", role="Iraqi foreign minister")])
    st.state("ramat-gan", active=True)
    st.note(RAMAT_GAN, "Scud strikes on Israel", "event")
    st.note(DHAHRAN, "Scud strikes on Saudi Arabia", "event")

    st.step("khafji", "Battle of Khafji", "29 January 1991 and after", """On 29 January Iraqi tanks and infantry attacked and occupied the lightly defended Saudi town of Khafji. Two days later the Iraqis were driven out by the Saudi Arabian National Guard, supported by Qatari forces and US Marines, with extensive artillery. Coalition air power meanwhile hit the advancing columns: 140 aircraft were diverted against two armoured divisions and Iraqi losses included 357 tanks. Allied dead included 11 Americans killed in two friendly-fire incidents and 14 airmen in a downed gunship. Iraqi dead are put at 60 to 300, with 400 captured.""",
            date=when(1991, 1, end=(1991, 1)), camera={"center": [47.4, 28.6], "zoom": 6.2},
            entities=[ent(*IRAQ, show=True), ent(*SAUDI, role="defender", show=True), ent(*USA, role="Marines in support")])
    st.put("iraq-army", start=[47.95, 28.75], at=list(KHAFJI), move="attack")
    st.state("khafji-town", active=True, state="captured", by="iraq")
    st.put("saudi-force", start=[48.6, 27.7], at=[48.5, 28.3], move="attack")
    conj(st)

    st.step("prep", "Artillery and the breach", "15 to 23 February 1991", """Ground operations began before the main assault. On 15 February Task Force 1-41 Infantry was the first coalition force across the Saudi border, and on 17 February it fought direct and indirect fire fights with the enemy. A massive artillery preparation, about 300 guns from several countries, fired over 14,000 rounds, with 4,900 rockets added. Iraq lost close to 22 artillery battalions in the opening stage. Engineers marked and proofed assault lanes through the Iraqi defences so that the 1st Infantry and 1st Armoured Divisions could pass forward.""",
            date=when(1991, 2, end=(1991, 2)), camera={"center": [46.8, 29.2], "zoom": 6.8},
            entities=[ent(*USA, show=True), ent(*UK, role="1st Armoured Division", show=True), ent(*IRAQ, show=True)])
    st.put("iraq-army", start=list(KHAFJI), at=[47.9, 29.0], move="retreat")
    st.state("khafji-town", state="held", by="coalition")
    st.put("iraq-rg", start=list(MEDINA), at=list(MEDINA), move="march")
    st.put("coalition", at=list(SAUDI_BORDER_W), move="advance", via=[(46.0, 28.8)])
    st.put("marines", start=list(SAUDI_BORDER_E), at=list(SAUDI_BORDER_E), move="march")
    conj(st)

    st.step("offensive", "The ground offensive begins", "24 February 1991", """The main attack began on 24 February after a 90,000-round artillery preparation. The 1st and 2nd Marine Divisions and the 1st Light Armored Infantry Battalion crossed into Kuwait toward Kuwait City, meeting trenches, wire and minefields that were poorly defended and overrun in hours. Arab forces advanced from the east against little resistance. Fearing the Republican Guard might escape, commanders sent British armour in 15 hours ahead of schedule and ordered US forces after the Guard. About 150,000 troops and 1,500 tanks advanced, and Iraqi counterattacks were repulsed.""",
            date=when(1991, 2, end=(1991, 2)), camera={"center": [47.2, 29.7], "zoom": 6.5},
            entities=[ent(*USA, role="VII Corps and Marines", show=True), ent(*UK, role="1st Armoured Division"),
                      ent(*IRAQ, show=True),
                      ent("Liberation of Kuwait Campaign", "Q6541036", role="ground campaign")])
    st.state("route-vii", active=True, line=chain(VII[:2]))
    st.put("coalition", at=list(VII[1]), move="advance")
    st.put("marines", at=[47.9, 29.05], move="advance")
    st.put("arab-force", start=[48.4, 28.3], at=[48.2, 29.0], move="advance")
    conj(st)

    st.step("tanks", "The tank battles", "26 to 27 February 1991", """Coalition armour turned east against the Republican Guard. Medina Ridge, fought on 27 February, is considered by some the largest tank battle of the war, while others give that place to the Battle of Norfolk, the second largest in American history after the Bulge. VII Corps had 1,487 tanks and 146,321 troops. By the end of operations it had driven 260 kilometres, taken 22,000 prisoners and destroyed 1,350 Iraqi tanks. Tawakalna Division, Iraq's strongest, had about 220 T-72s. The Marines fought their biggest tank action at Kuwait airport.""",
            date=when(1991, 2, end=(1991, 2)), camera={"center": [47.6, 29.4], "zoom": 6.2},
            entities=[ent(*USA, show=True), ent(*IRAQ, show=True),
                      ent("Battle of Medina Ridge", "Q1634629", role="armoured battle"),
                      ent("Battle of Norfolk", "Q3636553", role="armoured battle")])
    st.state("route-vii", line=chain(VII))
    st.put("coalition", at=list(MEDINA), move="attack", via=[BUSAYYAH, (46.55, 30.2)])
    st.put("iraq-rg", state="routed")
    st.put("marines", at=list(KW_AIRPORT), move="advance")
    conj(st)
    st.state("medina-site", active=True)
    st.state("kuwait-airport", active=True, state="captured", by="coalition")

    st.step("liberation", "Liberation and the Highway of Death", "26 to 27 February 1991", """Kuwaiti forces were given the task of retaking their capital, and the Iraqis offered only light resistance. On 27 February Saddam ordered a retreat and President Bush declared Kuwait liberated. In the night of 26 to 27 February a column of about 1,400 vehicles had begun leaving on the main road north of Al Jahra. Spotted by a Joint STARS aircraft, it was attacked by two A-10s, which left a 60-kilometre stretch of wreckage. Chuck Horner wrote that there were many dead vehicles but fewer dead Iraqis, as men scattered into the desert.""",
            date=when(1991, 2, end=(1991, 2)), camera={"center": [47.9, 29.2], "zoom": 6.6},
            entities=[ent(*KUWAIT, role="liberated", show=True), ent(*IRAQ, show=True), ent(*USA, role="air power")])
    st.state("route-hwy", active=True, line=chain(HWY))
    st.state("kuwait-city", state="held", by="coalition")
    st.state("kuwait-zone", active=False)
    st.put("iraq-army", start=[47.9, 29.0], at=list(HWY_N), move="retreat", via=HWY[:2])
    conj(st)
    st.put("kuwait-army", start=[48.25, 28.3], at=list(KUWAIT_CITY), move="advance")
    st.note(HWY[1], "Highway of Death", "clash")

    st.step("ceasefire", "Ceasefire", "28 February to 3 March 1991", """The coalition halted its offensive on 28 February. Horner recalled that by 27 February talk had turned to ending hostilities, since Kuwait was free and the coalition did not want to govern Iraq. On 3 March a ceasefire agreement was negotiated and signed at a conference in coalition-occupied Iraqi territory, which allowed Iraq to fly armed helicopters on its side of the temporary border. Bush and Brent Scowcroft later argued that marching on to Baghdad would have fractured the alliance and brought heavy costs, and Dick Cheney made the same case in 1992. Coalition deaths were much lower than expected.""",
            date=when(1991, 2, end=(1991, 3)), camera={"center": [46.5, 30.4], "zoom": 5.9},
            entities=[ent(*USA, show=True), ent(*IRAQ, show=True), ent(*KUWAIT, show=True),
                      ent("Brent Scowcroft", "Q656511", role="national security adviser")])
    st.put("coalition", at=[46.4, 30.3], move="march")
    conj(st)

    st.step("aftermath", "Uprisings and burning oil", "March to November 1991", """On 1 March a revolt broke out in Basra and within days spread to the largest Shia cities of the south, including Najaf, Karbala, Nasiriyah and Samawah. Kurds rose in the north. Neither received the American support they had been led to expect, and the Iraqi army, using helicopters, crushed both by 5 April, killing an estimated 25,000 to 100,000 people. Retreating Iraqi troops had also set fire to hundreds of Kuwaiti oil wells, which lost around 6 million barrels a day and burned until November. In Kuwait the emir returned, and over 400,000 people, many Palestinians, were expelled.""",
            date=when(1991, 3, end=(1991, 11)), camera={"center": [46.0, 31.0], "zoom": 5.7},
            entities=[ent(*IRAQ, show=True), ent(*KUWAIT, show=True),
                      ent("1991 Iraqi uprisings", "Q760002", role="rebellion"),
                      ent("Kuwaiti oil fires", "Q4115156", role="scorched earth")])
    st.state("uprising", active=True, state="infected", area=hull(BASRA, NASIRIYAH, NAJAF, KARBALA, km=40))
    st.state("oil-fires", active=True, state="burning")
    st.put("iraq-army", start=list(HWY_N), at=list(BASRA), move="march")
    conj(st)

    features = [
        city("kuwait-city", KUWAIT_CITY, "Kuwait City", name="Kuwait City", qid="Q35178", kind="city"),
        city("baghdad", BAGHDAD, "Baghdad", name="Baghdad", qid="Q1530", kind="city"),
        city("riyadh", RIYADH, "Riyadh", name="Riyadh", qid="Q3692", kind="city"),
        city("dhahran", DHAHRAN, "Dhahran", name="Dhahran", qid="Q268915", kind="city"),
        city("ramat-gan", RAMAT_GAN, "Ramat Gan", name="Ramat Gan", qid="Q192807", kind="city"),
        city("khafji-town", KHAFJI, "Khafji", name="Khafji", kind="town"),
        city("kuwait-airport", KW_AIRPORT, "Kuwait International Airport", name="Kuwait International Airport", kind="site"),
        site("medina-site", MEDINA, "Battle of Medina Ridge, 27 February 1991", "Battle of Medina Ridge", "Q1634629"),
        site("oil-fires", (47.7, 29.1), "Kuwaiti oil fires, 1991", "Kuwaiti oil fires", "Q4115156"),
        march("route-inv", "Iraqi invasion, 2 August 1990", chain(INV), route_kind="campaign"),
        march("route-vii", "VII Corps advance, February 1991", chain(VII), route_kind="campaign"),
        march("route-hwy", "Highway of Death stretch", chain(HWY), route_kind="road"),
        region("kuwait-zone", "extent", "Occupied Kuwait", KUWAIT_AREA, side="iraq"),
        region("uprising", "affected", "Southern uprising area", hull(BASRA, NASIRIYAH, NAJAF, KARBALA, km=40), side="iraq"),
    ]
    return st.doc(
        schema=3, slug="gulf-war", kind="war",
        entity={"name": "Gulf War", "wikidata": "Q37643"},
        title="Gulf War, 1990-1991", date_label="1990-1991", year=1990,
        period={"start": {"year": 1990, "month": 8}, "end": {"year": 1991, "month": 11}},
        camera={"center": [46.5, 29.5], "zoom": 5.4},
        intro="""On 2 August 1990 Iraq invaded and overran Kuwait, a neighbour it had pressed to forgive its war debts and accused of overproducing oil. The Security Council demanded withdrawal at once, and the United States built a 42-country coalition around bases in Saudi Arabia, Operation Desert Shield. After the 15 January 1991 deadline, Operation Desert Storm began with five weeks of bombing and then, on 24 February, a ground offensive that freed Kuwait in about four days. Iraq's army was driven out with heavy losses, but Saddam Hussein stayed in power and crushed uprisings in the south and north, while retreating troops left Kuwait's oil wells burning.""",
        outcome="Coalition victory: Kuwait was liberated by 28 February 1991 and its emir restored, while Saddam Hussein remained in power.",
        uncertainty="""Every unit move, staging area and the routes of the invasion, VII Corps and the Highway of Death stretch are reconstructed. The Iraqi Republican Guard position, the Arab force's approach and the uprising region are conjectural. The air campaign's start is given as 16 or 17 January; it is described as lasting 42 days and nights, or as running from 17 January to 23 February. Of the 75 coalition aircraft lost, 44 or 42 are attributed to Iraqi action. Iraqi troops in Kuwait are put at about 600,000, or at 500,000 when the coalition swept into Kuwait. Both Medina Ridge and Norfolk are called the largest tank battle of the war. The Highway of Death bombing is said to have killed thousands of Iraqi troops, while Chuck Horner wrote that there were not so many dead Iraqis. Coalition deaths are given as 292, 147 of them killed by enemy action, or as 358 or 379, of whom 190 were killed by Iraqi fire. Estimates of Iraqi military dead vary widely: 20,000 to 50,000 killed in combat; 20,000 to 35,000 by some estimates; 20,000 to 26,000 in a Project on Defense Alternatives study; 10,000 to 12,000 combat deaths in the air campaign and as many as 10,000 casualties in the ground war in a report commissioned by the US Air Force; at least 65,000 according to Les Aspin, chairman of the House Armed Services Committee; and 100,000 to 120,000 military deaths in a 2022 Medact report. The number of Kuwaiti oil wells set alight is given as over 600, 605 to 732, nearly 700, 700 and 737.""",
        legend=[{"swatch": "#1d4ed8", "label": "Coalition", "style": "dot"},
                {"swatch": "#b91c1c", "label": "Iraq", "style": "dot"},
                {"swatch": "#b91c1c", "label": "Routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Gulf War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Gulf_War", "kind": "web"}],
        sides=[{"id": "coalition", "name": "Coalition", "color": "#1d4ed8", "polity": {"name": USA[0], "wikidata": USA[1]}},
               {"id": "iraq", "name": "Iraq", "color": "#b91c1c", "polity": {"name": IRAQ[0], "wikidata": IRAQ[1]}}],
        units=[{"id": "iraq-army", "side": "iraq", "kind": "army", "label": "Iraqi army"},
               {"id": "iraq-rg", "side": "iraq", "kind": "army", "label": "Republican Guard"},
               {"id": "kuwait-army", "side": "coalition", "kind": "army", "label": "Kuwaiti army"},
               {"id": "coalition", "side": "coalition", "kind": "army", "label": "US-led coalition"},
               {"id": "marines", "side": "coalition", "kind": "army", "label": "Marine divisions"},
               {"id": "saudi-force", "side": "coalition", "kind": "army", "label": "Saudi and Qatari forces"},
               {"id": "arab-force", "side": "coalition", "kind": "army", "label": "Arab forces"}],
        features=features,
    )
