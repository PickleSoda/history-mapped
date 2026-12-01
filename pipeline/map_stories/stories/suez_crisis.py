"""Suez Crisis, 1956-57 — map story builder (schema 3, campaign).
Sources: Wikipedia, Suez Crisis (brief, research).
SUPPORT:
planning: Suez Crisis > Military preparations; Suez Crisis > Anglo-French planning
sevres: Suez Crisis > Protocol of Sèvres; Suez Crisis > Franco-Israeli planning
kadesh-opens: Suez Crisis > Operation Kadesh
ultimatum: Suez Crisis > Operation Revise; Suez Crisis > Operation Kadesh
rafah-arish: Suez Crisis > Operation Kadesh > Gaza Strip
gaza: Suez Crisis > Operation Kadesh > Gaza Strip
sharm: Suez Crisis > Operation Kadesh > Sharm el-Sheikh
paras: Suez Crisis > Anglo-French canal invasion > Paratroop attack on Port Said
marines: Suez Crisis > Royal Marines at Port Said; Suez Crisis > Ceasefire
allied-withdrawal: Suez Crisis > Ceasefire
israeli-withdrawal: Suez Crisis > Ceasefire; Suez Crisis > Aftermath > Israel
Anchors: city points from P625 or OSM via places. Reconstructed: Israeli and Egyptian movements in the
Sinai (lines between named places), Abu Ageila, Qusaymah, Ras al-Naqb and al-Cap points, the approach to Gaza City,
sea routes and ports of departure, occupation area."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

PORT_SAID = (32.306, 31.2625)
PORT_FUAD = (32.319, 31.2485)
RASWA = (32.2996, 31.232)
GAZA = (34.458, 31.513)
RAFAH = (34.236, 31.288)
KHAN = (34.297, 31.366)
ARISH = (33.798, 31.124)
SHARM = (34.295, 27.864)
ABU_AGHEILA = (34.17, 30.72)    # approximate
QUSAYMAH = (34.38, 30.68)       # approximate
RAS_NAQB = (34.75, 29.6)        # approximate
QANTARA = (32.325, 30.864)
AL_CAP = (32.31, 30.92)         # approximate: four miles north of al-Qantarah
CAIRO = (31.236, 30.044)
NICOSIA = (33.364, 35.175)
MALTA = (14.395, 35.931)
TOULON = (5.930, 43.126)
SEVRES = (2.21, 48.82)
BORDER_S = (34.9, 29.65)
BORDER_C = (34.4, 30.95)
BORDER_N = (34.3, 31.1)

UK = ("United Kingdom", "Q145")
FR = ("French Fourth Republic", "Q69829")
IL = ("Israel", "Q801")
EG = ("Republic of Egypt", "Q3087763")

SEA_UK = [MALTA, (20.0, 34.6), (27.0, 32.6), (31.8, 31.6), PORT_SAID]
SEA_FR = [TOULON, (6.5, 38.5), (10.0, 37.9), (11.5, 37.6), (13.5, 36.4), (20.0, 34.6), (27.0, 32.6), (31.8, 31.6), PORT_SAID]
L_S = [BORDER_S, RAS_NAQB, (34.4, 28.5), (34.35, 28.0), SHARM]
L_C = [BORDER_C, QUSAYMAH, ABU_AGHEILA]
L_N = [BORDER_N, RAFAH, (34.0, 31.2), ARISH]
GAZA_E = (34.54, 31.49)         # approximate: east of Gaza City, outside the Strip
L_G = [GAZA_E, GAZA]
L_EG = [ABU_AGHEILA, (33.4, 30.8), QANTARA]


def build() -> dict:
    st = Story()
    st.step("planning", "Planning the canal landing", "July – September 1956",
        """On 26 July 1956 Nasser announced the nationalisation of the Suez Canal. Prime Minister Anthony Eden began planning an invasion that month, but the service chiefs rejected his idea of a paratroop seizure of the canal zone and proposed a Royal Marine landing at Port Said instead. On 11 August General Keightley was named commander of Musketeer, with Admiral Barjot as deputy and Beaufre leading the French forces. Musketeer aimed at Alexandria instead of Port Said; in early September Keightley took up Barjot's idea of making Port Said the target again and presented Revise, which the British and French cabinets approved on 8 September. The aim stayed vague: Eden would not tell Keightley whether he wanted to retake the canal, topple Nasser or both, and Beaufre warned that merely capturing the canal zone was a dangerously ambiguous goal.""",
        date=when(1956, 7, end=(1956, 9)), camera={"center": [22.0, 36.0], "zoom": 3.6},
        entities=[ent(*UK, role="planned the landing", show=True), ent(*FR, role="joint planner", show=True),
                  ent(*EG, role="target", show=True), ent("Anthony Eden", "Q128995", role="British prime minister"),
                  ent("Charles Keightley", "Q4115406", role="allied commander"), ent("Pierre Barjot", "Q2385685", role="deputy commander"),
                  ent("André Beaufre", "Q353924", role="French force commander")])
    st.state("port-said", active=True)
    st.put("uk-fleet", at=list(MALTA)); st.put("fr-fleet", at=list(TOULON)); st.put("uk-para", at=list(NICOSIA)); st.put("fr-para", at=list(NICOSIA))

    st.step("sevres", "The secret agreement", "22–24 October 1956",
        """Guy Mollet had decided in late September to attack Egypt with Britain and, if London backed out, with Israel. France and Israel had been planning together since August, and on 5 October the British were told of that alliance. From 22 to 24 October the three governments met at Sèvres, in France, and agreed a secret protocol. Israel would attack Egypt on 29 October. Britain and France would then call on both sides to stop and pull back ten miles from the canal. If either side rejected the demand, which was guaranteed since Israel already knew of it, the Anglo-French forces would attack on 31 October.""",
        date=when(1956, 10, 22, end=(1956, 10, 24)), camera={"center": [10.0, 40.0], "zoom": 3.2},
        entities=[ent(*FR, role="host of the talks", show=True), ent(*UK, role="party", show=True), ent(*IL, role="party", show=True),
                  ent("Guy Mollet", "Q314006", role="French premier"), ent("David Ben-Gurion", "Q37610", role="Israeli prime minister")])
    st.state("sevres", active=True)

    st.step("kadesh-opens", "Israel strikes into the Sinai", "29–30 October 1956",
        """Operation Kadesh opened on 29 October, when Israeli Mustangs attacked Egyptian positions across the Sinai at about 3 pm. Egyptian commander Abdel Hakim Amer first took the reports for a raid and ordered no general alert. That night the 9th Infantry Brigade took Ras al-Naqb, a staging ground for the drive on Sharm el-Sheikh, and the 4th Infantry Brigade stormed al-Qusaymah, a jumping-off point for Abu Ageila. By the time Amer saw his mistake the Israelis had gained much ground. The plan was to encircle the four strongpoints at Sharm el-Sheikh, Arish, Abu Ageila and Gaza in one continuous battle.""",
        date=when(1956, 10, 29, end=(1956, 10, 30)), camera={"center": [34.2, 30.0], "zoom": 6.0},
        entities=[ent(*IL, role="attacker", show=True), ent(*EG, role="defender", show=True), ent("Moshe Dayan", "Q188783", role="Israeli chief of staff"),
                  ent("Abdel Hakim Amer", "Q307226", role="Egyptian commander"), ent("Sinai Peninsula", "Q36755", role="theatre")])
    st.state("abu-ageila", active=True); st.state("front", active=True, area=hull(BORDER_S, RAS_NAQB, QUSAYMAH, ABU_AGHEILA, BORDER_C, km=10))
    for u, p in (("isr-south", BORDER_S), ("isr-centre", BORDER_C), ("isr-north", BORDER_N)):
        st.put(u, start=list(p), at=list(p))
    st.put("isr-south", at=list(RAS_NAQB), move="advance"); st.put("isr-centre", at=list(QUSAYMAH), move="attack")
    st.put("egypt-sinai", start=list(ABU_AGHEILA), at=list(ABU_AGHEILA))
    st.state("route-s", active=True, line=chain(L_S[:2])); st.state("route-c", active=True, line=chain(L_C[:2])); conj(st)

    st.step("ultimatum", "Ultimatum, and the fight for Abu Ageila", "30 October – 1 November 1956",
        """On the morning of 30 October Britain and France sent their ultimatums to Egypt and Israel. Operation Revise was to open with bombing 13 hours later; British night raids were ineffective, and carrier planes began daytime strikes on 1 November. By that night Egypt had lost 200 aircraft. In the Sinai, 3,000 Egyptians of the 17th and 18th battalions of the 3rd Infantry Division held the ridges east of Abu Ageila, which the Israelis called the Hedgehog. From 30 October to 1 November the Israelis assaulted it repeatedly until lack of ammunition and water forced the defenders out. Late on 31 October Nasser had ordered his forces to fall back on the canal zone.""",
        date=when(1956, 10, 30, end=(1956, 11, 1)), camera={"center": [33.8, 30.6], "zoom": 6.0},
        entities=[ent(*UK, role="issued the ultimatum", show=True), ent(*FR, role="issued the ultimatum", show=True), ent(*IL, role="attacker", show=True),
                  ent(*EG, role="defender", show=True), ent("Gamal Abdel Nasser", "Q39524", role="Egyptian president")])
    st.state("route-c", line=chain(L_C)); st.put("isr-centre", at=list(ABU_AGHEILA), move="attack", via=[(34.28, 30.7)])
    st.state("front", area=hull(BORDER_S, RAS_NAQB, QUSAYMAH, ABU_AGHEILA, BORDER_C, BORDER_N, RAFAH, km=10)); conj(st)
    st.put("egypt-sinai", at=list(L_EG[1]), move="retreat"); conj(st)

    st.step("rafah-arish", "Rafah and al-Arish", "1–2 November 1956",
        """Rafah was strategically important to Israel. French warships under the cruiser Georges Leygues gave fire support, and on the morning of 1 November Israeli tanks encircled Rafah. General al-Abd, hearing of the order to withdraw, led his men out through a gap in the Israeli lines that morning, and the Israelis took the town three hours later. Later, on 12 November, during a screening operation, Israeli troops killed 111 people in Rafah, 103 of them refugees; the circumstances are disputed. Meanwhile the 27th Armored Brigade went west and at first met little resistance, since Nasser had told his forces to fall back on the canal. Bar-Lev's men took al-Arish on 2 November.""",
        date=when(1956, 11, 1, end=(1956, 11, 2)), camera={"center": [33.9, 31.1], "zoom": 7.0},
        entities=[ent(*IL, role="attacker", show=True), ent(*EG, role="defender", show=True), ent(*FR, role="naval fire support", show=True)])
    st.state("rafah", active=True, state="captured", by="israel"); st.state("arish", active=True, state="captured", by="israel")
    st.state("route-n", active=True, line=chain(L_N))
    st.put("isr-north", at=list(ARISH), move="attack", via=[RAFAH, (34.0, 31.2)]); conj(st)
    st.put("egypt-sinai", at=list(QANTARA), move="retreat"); conj(st)
    st.state("front", area=hull(BORDER_S, RAS_NAQB, QUSAYMAH, ABU_AGHEILA, ARISH, RAFAH, km=10))

    st.step("gaza", "The Gaza Strip falls", "1–3 November 1956",
        """The IDF attacked the Egyptian defences outside Gaza City late on 1 November. Infantry and armour assaulted the al-Muntar fortress, killing or capturing 3,500 Egyptian National Guard troops. By noon on 2 November there was no Egyptian opposition in the Gaza City area, and by noon on 3 November the Israelis held nearly the whole Strip except a few isolated strongpoints, which were soon taken. The UN estimated that 447 to 550 Palestinian civilians were killed by Israeli troops in the first weeks of the occupation; the manner of their deaths is disputed. A number of Palestinians were killed after Khan Yunis was taken on 3 November: Israel maintains they died in street fighting, while Palestinians said they were unarmed civilians executed by Israeli troops. The UNRWA director later reported lists of 275 people allegedly killed there on 3 November.""",
        date=when(1956, 11, 1, end=(1956, 11, 3)), camera={"center": [34.35, 31.35], "zoom": 8.2},
        entities=[ent(*IL, role="attacker", show=True), ent(*EG, role="held the Strip", show=True)])
    st.state("gaza", active=True, state="captured", by="israel"); st.state("khan", active=True, state="captured", by="israel")
    st.state("route-g", active=True, line=chain(L_G))
    st.hide("isr-north"); st.hide("egypt-sinai"); st.hide("isr-south")
    st.put("isr-gaza", start=list(GAZA_E), at=list(GAZA), move="attack"); conj(st)

    st.step("sharm", "Sharm el-Sheikh", "3–5 November 1956",
        """Sharm el-Sheikh, the last Israeli objective, was one of the most strongly fortified Egyptian positions in the Sinai. The main difficulty for Colonel Abraham Yoffe's 9th Infantry Brigade was logistical: no good roads joined Ras al-Naqb to the port. After skirmishes on the outskirts, Yoffe attacked around midnight on 4 November and pulled back after four hours of heavy fighting. On the morning of 5 November the Israelis opened with an artillery barrage and napalm strikes on the defenders, and at 9:30 am the Egyptian commander, Raouf Mahfouz Zaki, surrendered Sharm el-Sheikh. The Israelis had 10 killed and 32 wounded; the Egyptians lost about 100, with 31 wounded, and another 864 were taken prisoner.""",
        date=when(1956, 11, 3, end=(1956, 11, 5)), camera={"center": [34.5, 28.8], "zoom": 6.4},
        entities=[ent(*IL, role="attacker", show=True), ent(*EG, role="defender", show=True)])
    st.state("sharm", active=True, state="captured", by="israel"); st.state("route-s", line=chain(L_S))
    st.put("isr-south", start=list(RAS_NAQB), at=list(SHARM), move="advance", via=L_S[2:4]); conj(st)

    st.step("paras", "Paratroopers drop on Port Said", "5 November 1956",
        """By 3 November Beaufre had persuaded Keightley and Stockwell to seize the canal zone with airborne landings instead of waiting the planned ten days for the interdiction campaign, and won approval for Operation Telescope. In the early morning of 5 November an advance element of the 3rd Battalion of the Parachute Regiment, under Brigadier Butler, dropped on El Gamil airfield. At the same time Lieutenant Colonel Chateau-Jobert landed with a force of the 2nd RPC at Raswa. The French took the western bridge and the waterworks, then attacked Port Fuad, and the attack became a rout. General Moguy, the Egyptian commander at Port Said, proposed a truce only to buy time for his men to dig in. Since the paratroopers alone could not take the city, Beaufre and Admiral Power urged that the seaborne forces land the next day.""",
        date=when(1956, 11, 5), camera={"center": [32.3, 31.4], "zoom": 8.6},
        entities=[ent(*UK, role="paratroop assault", show=True), ent(*FR, role="paratroop assault", show=True), ent(*EG, role="defender", show=True)])
    st.state("port-fuad", active=True, state="contested")
    st.put("uk-para", start=list(NICOSIA), at=[32.23, 31.27], move="advance", via=[(32.9, 33.3)]); conj(st)
    st.put("fr-para", start=list(NICOSIA), at=list(RASWA), move="advance", via=[(32.9, 33.3)]); conj(st)
    st.put("uk-fleet", start=list(MALTA), at=[28.0, 32.7], move="sail", via=SEA_UK[1:3]); conj(st)
    st.put("fr-fleet", start=list(TOULON), at=[28.5, 32.8], move="sail", via=SEA_FR[1:-3]); conj(st)

    st.step("marines", "Marines land; the ceasefire", "6 November 1956",
        """At first light on 6 November Royal Marines of 40 and 42 Commando stormed the beaches under covering fire from the battle group offshore. Port Said was damaged and seen to be ablaze. Nasser had called it a people's war; most Egyptian soldiers fought in civilian clothes, and snipers slowed 3 Para's attempts to link up with the Marines. In the afternoon 522 French paratroopers dropped near Port Fuad, and 45 Commando went in by helicopter, the first such lift by British forces into a combat zone. Eden announced a ceasefire on 6 November without warning France or Israel. British forces were at al-Cap, a small village four miles north of al-Qantarah, when it took effect at 2 am the next day.""",
        date=when(1956, 11, 6, end=(1956, 11, 7)), camera={"center": [32.3, 31.2], "zoom": 8.8},
        entities=[ent(*UK, role="landing", show=True), ent(*FR, role="landing", show=True), ent(*EG, role="defender", show=True),
                  ent("Port Said", "Q134509", role="landing site"), ent("Suez Canal", "Q899", role="objective")])
    st.state("port-said", state="captured", by="uk"); st.state("port-fuad", state="captured", by="france")
    st.state("route-uk", active=True, line=chain(SEA_UK)); st.state("route-fr", active=True, line=chain(SEA_FR))
    st.put("uk-fleet", at=[32.0, 31.5], move="sail", via=[(30.5, 32.0)]); conj(st)
    st.put("fr-fleet", at=[32.0, 31.6], move="sail", via=[(30.5, 32.1)]); conj(st)
    st.put("uk-marines", start=[32.1, 31.4], at=list(PORT_SAID), move="landing")
    st.put("uk-para", at=[32.285, 31.266], move="advance"); conj(st)
    st.state("al-cap", active=True)
    st.state("held", active=True, area=hull(PORT_SAID, PORT_FUAD, AL_CAP, RASWA, km=4))

    st.step("allied-withdrawal", "The Anglo-French withdrawal", "November – 22 December 1956",
        """Port Said had been overrun, and the military assessment was that the canal could have been taken within 24 hours. Under pressure from the United States, the Soviet Union and the UN, the Anglo-French task force had to finish withdrawing by 22 December 1956, when Danish and Colombian units of the new UN Emergency Force replaced it. The UNEF was drawn from states outside NATO and the Warsaw Pact; Canada, which had spearheaded the idea of a neutral force, sent troops in later years, and its external-affairs minister Lester Pearson received the Nobel Peace Prize for his efforts. The crisis strengthened Nasser's standing and humiliated Britain and France internationally.""",
        date=when(1956, 11, 7, end=(1956, 12, 22)), camera={"center": [32.3, 31.2], "zoom": 8.6},
        entities=[ent(*UK, role="withdrew", show=True), ent(*FR, role="withdrew", show=True), ent("Lester Pearson", "Q128604", role="Canadian external-affairs minister")])
    st.state("held", active=False); st.state("al-cap", active=False)
    st.put("uk-para", at=list(PORT_SAID)); st.put("fr-para", at=list(PORT_FUAD), move="march")
    st.put("uk-fleet", at=[31.0, 31.9], move="sail"); st.put("fr-fleet", at=[31.0, 31.95], move="sail")
    st.hide("uk-marines")

    st.step("israeli-withdrawal", "Israel leaves the Sinai", "March – April 1957",
        """Israel refused to host a UN force on territory it controlled and withdrew from the Sinai and Gaza in March 1957, after a four-month occupation. Before going it destroyed roads, railways, telephone lines and every house in the villages of Abu Ageila and El Quseima, and took Egyptian National Railways equipment for Israel Railways. The Straits of Tiran had been reopened to Israeli shipping, and UN peacekeepers were secured in Sinai. The canal was reopened to shipping by 24 April 1957. The lack of a peace settlement after the war, and rising tensions between Egypt and Israel, laid the groundwork for the Six-Day War of 1967.""",
        date=when(1957, 3, end=(1957, 4)), camera={"center": [33.8, 30.3], "zoom": 5.6},
        entities=[ent(*IL, role="withdrew", show=True), ent(*EG, role="regained the territory", show=True), ent("Suez Canal", "Q899", role="reopened")])
    st.state("front", active=False); st.state("gaza", state="recovered"); st.state("sharm", state="recovered")
    for u in ("isr-south", "isr-centre", "isr-north", "uk-fleet", "fr-fleet", "uk-para", "fr-para"):
        st.hide(u)
    st.hide("isr-gaza")

    features = [
        city("port-said", PORT_SAID, "Port Said", name="Port Said", qid="Q134509", kind="port"),
        city("port-fuad", PORT_FUAD, "Port Fuad", name="Port Fuad", kind="port"),
        city("gaza", GAZA, "Gaza", name="Gaza City", kind="city"),
        city("khan", KHAN, "Khan Yunis", name="Khan Yunis", kind="town"),
        city("rafah", RAFAH, "Rafah", name="Rafah", kind="town"),
        city("arish", ARISH, "al-Arish", name="Arish", kind="town"),
        city("sharm", SHARM, "Sharm el-Sheikh", name="Sharm el-Sheikh", kind="port"),
        site("abu-ageila", ABU_AGHEILA, "Abu Ageila", "Abu Ageila", None, conjectural=True),
        site("sevres", SEVRES, "Sèvres", "Sèvres", None, conjectural=True),
        site("al-cap", AL_CAP, "al-Cap", "al-Cap", None, conjectural=True),
        march("route-s", "Israeli southern drive", chain(L_S), route_kind="campaign"),
        march("route-c", "Israeli central drive", chain(L_C), route_kind="campaign"),
        march("route-n", "Israeli coastal drive", chain(L_N), route_kind="campaign"),
        march("route-g", "Israeli attack on Gaza City", chain(L_G), route_kind="campaign"),
        march("route-uk", "British sea route", sea_chain(SEA_UK), route_kind="voyage"),
        march("route-fr", "French sea route", sea_chain(SEA_FR), route_kind="voyage"),
        region("front", "front", "Israeli advance zone", hull(BORDER_S, RAS_NAQB, QUSAYMAH, ABU_AGHEILA, km=10), side="israel"),
        region("held", "extent", "Zone held around Port Said", hull(PORT_SAID, PORT_FUAD, AL_CAP, km=4), side="uk"),
    ]
    return st.doc(
        schema=3, slug="suez-crisis", kind="campaign",
        entity={"name": "Suez Crisis", "wikidata": "Q49101"},
        title="The Suez Crisis, 1956–57", date_label="1956–1957", year=1956,
        period={"start": {"year": 1956, "month": 7}, "end": {"year": 1957, "month": 4}},
        camera={"center": [30.0, 33.0], "zoom": 4.2},
        intro="""In 1956 Britain, France and Israel invaded Egypt after Nasser nationalised the Suez Canal. Israel struck first, on 29 October, to reopen the Straits of Tiran and the Gulf of Aqaba to its shipping. Britain and France then issued an ultimatum and joined on 31 October in an attempt to overthrow Nasser and regain the canal. By 5 November, when Sharm el-Sheikh surrendered, Israeli forces had taken the Gaza Strip and the Sinai. The Anglo-French force dropped paratroops on Port Said on 5 November and landed Royal Marines on 6 November, but a ceasefire came the same day. Pressure from the United States, the Soviet Union and the UN led all three to withdraw, and showed that Britain and France could no longer act alone.""",
        outcome="Israel won passage through the Straits of Tiran and left the Sinai and Gaza in March 1957; the canal was reopened to shipping by 24 April 1957; Nasser's standing rose and Britain and France were humiliated internationally.",
        uncertainty="""Every movement line in the Sinai and the Gaza Strip is reconstructed between named places, as are the starting positions of the Israeli columns and the line of the Egyptian retreat. Abu Ageila, al-Qusaymah, Ras al-Naqb and al-Cap are approximate points. The fleets' ports of departure (Malta and Toulon), their sea routes and sailing dates, and the paratroops' flight from Cyprus are reconstructed. The outlined areas are drawn around named places. The circumstances of the civilian killings at Rafah and Khan Yunis are disputed. For Rafah, the UNRWA director's report counts 111 dead in the 12 November screening, the Palestinian version 197 killed and 23 missing. For Khan Yunis, the UNRWA director listed 275 people allegedly killed on 3 November; Benny Morris writes that Israeli soldiers shot two hundred Palestinians in Khan Yunis and Rafah. One account has the canal closed from October 1956 to March 1957, another has it reopened to shipping by 24 April 1957.""",
        legend=[{"swatch": "#2563eb", "label": "Israeli advance (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Anglo-French sea route", "style": "line"},
                {"swatch": "#2563eb", "label": "Israeli advance zone", "style": "fill"}],
        sources=[{"title": "Suez Crisis — Wikipedia", "url": "https://en.wikipedia.org/wiki/Suez_Crisis", "kind": "web"}],
        sides=[{"id": "israel", "name": "Israel", "color": "#2563eb", "polity": {"name": IL[0], "wikidata": IL[1]}},
               {"id": "uk", "name": "United Kingdom", "color": "#dc2626", "polity": {"name": UK[0], "wikidata": UK[1]}},
               {"id": "france", "name": "France", "color": "#7c3aed", "polity": {"name": FR[0], "wikidata": FR[1]}},
               {"id": "egypt", "name": "Egypt", "color": "#16a34a", "polity": {"name": EG[0], "wikidata": EG[1]}}],
        units=[{"id": "isr-south", "side": "israel", "kind": "army", "label": "9th Infantry Brigade"},
               {"id": "isr-centre", "side": "israel", "kind": "army", "label": "Israeli central column"},
               {"id": "isr-north", "side": "israel", "kind": "army", "label": "27th Armored Brigade"},
               {"id": "isr-gaza", "side": "israel", "kind": "army", "label": "Israeli force at Gaza"},
               {"id": "egypt-sinai", "side": "egypt", "kind": "army", "label": "Egyptian Sinai forces"},
               {"id": "uk-fleet", "side": "uk", "kind": "fleet", "label": "British task force"},
               {"id": "fr-fleet", "side": "france", "kind": "fleet", "label": "French task force"},
               {"id": "uk-para", "side": "uk", "kind": "army", "label": "3 Para"},
               {"id": "fr-para", "side": "france", "kind": "army", "label": "2nd RPC"},
               {"id": "uk-marines", "side": "uk", "kind": "army", "label": "Royal Marine Commandos"}],
        features=features,
    )
