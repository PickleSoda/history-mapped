"""1982 Lebanon War, June-September 1982 - map story builder (schema 3, campaign).
Sources: Wikipedia 1982 Lebanon War (sections Invasion, Advance on Beirut, Battles of the Beirut-Damascus
highway, Siege of Beirut, War crimes), read through `brief` and `research`.
Anchors: Beaufort, Sultan Yacoub, Sabra and Shatila, Tyre, Sidon and others from their P625 or OSM points;
reconstructed: all advance lines, the landing site at the Awali mouth, the extent regions and unit positions."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

ASHDOD = (34.653, 31.798)
METULA = (35.578, 33.280)
BORDER_W = (35.12, 33.09)
BORDER_C = (35.56, 33.12)
BORDER_E = (35.70, 33.20)
TYRE = (35.200, 33.267)
LITANI = (35.244, 33.339)
BEAUFORT = (35.532, 33.325)
NABATIEH = (35.482, 33.381)
SIDON = (35.376, 33.561)
AIN_HILWEH = (35.379, 33.542)
AWALI = (35.40, 33.63)
JEZZINE = (35.584, 33.544)
HASBAYA = (35.681, 33.396)
RACHAIYA = (35.845, 33.501)
SULTAN = (35.853, 33.615)
JOUB = (35.784, 33.626)
AIN_ZHALTA = (35.697, 33.742)
AIN_DARA = (35.717, 33.783)
AIN_AANOUB = (35.533, 33.783)
SOUQ = (35.5625, 33.7925)
DAMOUR = (35.455, 33.731)
KHALDE = (35.486, 33.782)
AIRPORT = (35.491, 33.818)
BAABDA = (35.545, 33.834)
BEIRUT = (35.503, 33.889)
ALEY = (35.606, 33.808)
DAHR = (35.766, 33.811)
CHTAURA = (35.855, 33.812)
SHATILA = (35.498, 33.863)
EAST_BEIRUT = (35.545, 33.895)

W1 = [BORDER_W, (35.17, 33.20), TYRE]
W2 = [TYRE, LITANI, (35.31, 33.45), SIDON]
W3 = [SIDON, AWALI, DAMOUR, KHALDE]
W4 = [KHALDE, AIN_AANOUB, SOUQ, BAABDA]
C1 = [BORDER_C, BEAUFORT, NABATIEH]
C2 = [NABATIEH, JEZZINE]
C3 = [JEZZINE, AIN_ZHALTA, AIN_DARA]
C4 = [AIN_DARA, DAHR]
E1 = [BORDER_E, HASBAYA, RACHAIYA]
E2 = [RACHAIYA, JOUB]
SEA = [ASHDOD, (34.60, 32.70), (34.90, 33.40), AWALI]

ISR = ("Israel", "Q801")
LEB = ("Lebanon", "Q822")
SYR = ("Ba'athist Syria", "Q131404661")
PLO = ("Palestine Liberation Organization", "Q26683")
SLA = ("South Lebanon Army", "Q929554")
LF = ("Lebanese Forces", "Q17007878")


def build() -> dict:
    st = Story()

    st.step("background", "A ceasefire under strain", "Early June 1982", """Violence near the Israel-Lebanon border between Israel and the PLO went back to 1968 and increased after the PLO moved its bases to Lebanon following the civil war in Jordan; attacks and counter-attacks between PLO fighters in southern Lebanon and the Israeli army had caused civilian casualties on both sides. The sides read the ceasefire Philip Habib brokered in July 1981 differently: Israeli leaders counted Palestinian attacks anywhere as breaches, while the PLO and the American envoys said it covered only the Lebanese border. On 3 June 1982 gunmen of the Abu Nidal Organization, a longtime rival of the PLO, shot and seriously wounded the ambassador Shlomo Argov in London; Prime Minister Menachem Begin blamed the PLO and used the attack as grounds to invade. Syrian troops held most of the Bekaa Valley and the north-east.""",
        date=when(1982, 6), camera={"center": [35.6, 33.5], "zoom": 8.0},
        entities=[ent(*ISR, role="invading state", show=True), ent(*LEB, role="country invaded", show=True),
                  ent(*SYR, role="held the Bekaa Valley", show=True), ent(*PLO, role="armed in southern Lebanon"),
                  ent("Menachem Begin", "Q130873", role="Israeli prime minister"),
                  ent("Shlomo Argov", "Q1363874", role="ambassador, target of the shooting")])
    st.put("isr-w", at=list(BORDER_W))
    st.put("isr-c", at=list(BORDER_C))
    st.put("isr-e", at=list(BORDER_E))
    st.put("syr", at=[35.90, 33.72])
    st.put("plo-s", at=list(TYRE))
    st.put("plo-sd", at=list(AIN_HILWEH))
    st.state("tyre", active=True)
    st.state("sidon", active=True)
    st.state("beirut", active=True)
    st.state("beaufort", active=True)

    st.step("invasion", "Operation Peace for Galilee", "6 June 1982", """
        On 6 June Israeli forces under Defense Minister Ariel Sharon crossed the border in three columns, with roughly
        60,000 troops and more than 800 tanks. The stated aim was to push the PLO 40 km north.
        The western column was to follow the coast road towards Tyre and Sidon, the centre to pass either side of
        Beaufort Castle and take Nabatieh, and the largest, eastern column to enter the Bekaa Valley and pin Syrian
        forces. A fourth force sailed from Ashdod to land from the sea.""",
        date=when(1982, 6, 6), entities=[ent("Ariel Sharon", "Q60206", role="Israeli defense minister"),
                                         ent(*ISR, show=True), ent(*LEB, show=True)],
        camera={"center": [35.4, 33.3], "zoom": 8.6})
    st.state("route-w", active=True, line=chain(W1))
    st.state("route-c", active=True, line=chain(C1[:2]))
    st.state("route-e", active=True, line=chain(E1[:2]))
    st.put("isr-w", at=list(TYRE), move="advance", via=W1[1:-1])
    st.put("isr-c", at=list(BEAUFORT), move="advance")
    st.put("isr-e", at=list(HASBAYA), move="advance")
    conj(st)

    st.step("coast-centre", "Tyre, Beaufort and Nabatieh", "6-7 June 1982", """
        The coastal column fell behind schedule on a narrow road, and a lead battalion that took a wrong turn was
        ambushed inside Tyre. By evening it had crossed the Litani and was heading for Sidon. In the centre the plan
        went better: Golani Brigade troops took Beaufort Castle, a PLO stronghold, in hard fighting, though an order to
        postpone the attack arrived too late, and Nabatieh junction was secured by the end of the first day. In the Bekaa,
        the Israeli division halted on the valley floor and the Syrians offered little resistance.""",
        date=when(1982, 6, 6, end=(1982, 6, 7)),
        entities=[ent("Beaufort Castle", "Q476801", role="taken by the Golani Brigade"),
                  ent("Tyre", "Q82070", role="lead battalion ambushed inside"), ent(*PLO, role="defended the camps")],
        camera={"center": [35.35, 33.33], "zoom": 9.2})
    st.state("route-w", line=chain(W1, W2[:2]))
    st.state("route-c", line=chain(C1))
    st.state("beaufort", state="captured", by="isr")
    st.put("isr-w", at=list(LITANI), move="advance", via=[(35.21, 33.30)])
    st.put("isr-c", at=list(NABATIEH), move="advance")

    st.step("landing", "The landing north of Sidon", "6-7 June 1982", """
        While the columns advanced, naval commandos of Shayetet 13 swam and rowed ashore near the mouth of the Awali
        River, probing the defences and securing the beach after a short gunfight. Paratroopers followed in dinghies,
        then three landing craft brought in troops and armour; in all about 2,400 soldiers and 400 tanks and armoured
        carriers were put ashore over the following days. PLO resistance was limited to ineffective mortar fire. The
        beachhead cut off the Palestinian forces around Sidon from the north.""",
        date=when(1982, 6, 6, end=(1982, 6, 10)),
        entities=[ent(*ISR, role="amphibious force", show=True)],
        camera={"center": [35.1, 33.1], "zoom": 7.6})
    st.state("route-sea", active=True, line=chain(SEA))
    st.put("fleet", start=list(ASHDOD), at=list(AWALI), move="sail", via=SEA[1:-1])
    conj(st)
    st.state("landing-site", active=True)

    st.step("sidon", "Sidon and the refugee camps", "7-14 June 1982", """
        Near Tyre, infantry took the Rashidiya, Burj ash-Shamali and al-Bass camps section by section, urging civilians
        by loudspeaker to leave before bombardment and assault; Rashidiya took four days and the other two camps three
        days each. At Sidon the column was held up in the main streets and at Ain al-Hilweh, bypassed the city through
        the hills, and linked up with the landing force. Paratroopers took the Kasbah in three days; Ain al-Hilweh, where
        PLO fighters and Islamic fundamentalists held out, took about eight days and ended with the camp mosque blown up by the IDF.""",
        date=when(1982, 6, 7, end=(1982, 6, 14)),
        entities=[ent("Sidon", "Q163490", role="captured after heavy fighting"), ent(*PLO, role="defenders of the camps")],
        camera={"center": [35.33, 33.45], "zoom": 9.4})
    st.state("route-w", line=chain(W1, W2))
    st.state("sidon", state="captured", by="isr")
    st.put("isr-w", at=list(SIDON), move="advance", via=[(35.31, 33.45)])
    st.put("fleet", at=list(AWALI))
    st.put("plo-s", state="engaged")
    st.put("plo-sd", state="engaged")

    st.step("jezzine-air", "Jezzine and the air battle", "8-11 June 1982", """
        In the centre the Israelis pushed to Jezzine, bypassed it and left a blocking force; a one-day battle followed in
        which two tank battalions defeated a Syrian battalion and held through a night counterattack by Syrian commandos.
        On 9 June the air force launched Operation Mole Cricket 19, shooting down 29 Syrian aircraft and destroying 17
        anti-aircraft missile batteries; its only known losses were a single drone shot down and two fighter jets
        damaged. Further north the central forces, ambushed as they approached Ain Zhalta, took it after a two-day battle
        and then surrounded Ain Dara, above the Beirut-Damascus highway. In the east the Israelis took Joub Jannine; an
        armoured battalion that probed beyond it was ambushed by Syrian forces at Sultan Yacoub on 10-11 June and
        withdrew after six hours, losing 10 tanks and 3 armoured personnel carriers.""",
        date=when(1982, 6, 8, end=(1982, 6, 11)),
        entities=[ent("Battle of Sultan Yacoub", "Q669661", role="Israeli-Syrian clash, 10-11 June"),
                  ent(*SYR, role="lost aircraft and missile batteries", show=True)],
        camera={"center": [35.7, 33.55], "zoom": 9.2})
    st.state("route-c", line=chain(C1, C2, C3))
    st.state("route-e", line=chain(E1, E2))
    st.state("sultan", active=True)
    st.state("jezzine", active=True, state="captured", by="isr")
    st.put("isr-c", at=list(AIN_DARA), move="advance", via=[JEZZINE, AIN_ZHALTA])
    st.put("isr-e", at=list(JOUB), move="advance", via=[RACHAIYA])
    st.note(SULTAN, "Sultan Yacoub, 10-11 June: Israeli battalion ambushed, withdrew", "clash")

    st.step("siege-begins", "Beirut encircled", "13-14 June 1982", """On 13 June, after a ceasefire collapsed, an Israeli armoured column struck north-east to bypass Khalde, where a PLO rearguard was holding up the advance; moving off the road past Shuweifat, it fought a Syrian commando battalion for fourteen hours up through Ain Aanoub and Souq el-Gharb before it entered Baabda, above the airport. Israeli forces completed the encirclement of the city on 13 June, and the siege of Beirut began on 14 June. Israel chose to hold the city under siege rather than accept the casualties of street fighting, bombarding it by land, sea and air, trying to kill Palestinian leaders in airstrikes, and blockading the port with missile boats and patrol boats. The Lebanese Forces under Bachir Gemayel, though secretly allied with Israel, declined to fight the PLO themselves.""",
        date=when(1982, 6, 13, end=(1982, 8)),
        entities=[ent("Bachir Gemayel", "Q315534", role="Lebanese Forces leader"),
                  ent(*LF, role="Christian militia, refused to fight the PLO"), ent(*LEB, show=True)],
        camera={"center": [35.5, 33.8], "zoom": 10.4})
    st.state("route-w", line=chain(W1, W2, W3, W4))
    st.state("israel-zone", active=True)
    st.state("siege-zone", active=True)
    st.state("beirut", state="contested")
    st.put("isr-w", at=list(BAABDA), move="advance", via=W3[1:] + W4[1:-1])
    st.hide("plo-s")
    st.hide("plo-sd")
    st.hide("fleet")
    st.put("plo-b", at=[35.49, 33.89])
    st.put("lf", at=list(EAST_BEIRUT))

    st.step("highway", "The Beirut-Damascus highway", "22-25 June 1982", """
        On 22 June the IDF attacked to drive the Syrians off the Beirut-Damascus highway. Air and artillery supported
        armour; Israel accepted a US ceasefire request that evening, but it collapsed the next day. A large Syrian force
        was trapped and, for the first time in the war, Syrian troops broke. At Aley, Iranian volunteers fought hard. The
        Israelis reached Dahr el-Baidar and shelled Chtaura, the Syrian headquarters, until the Syrians withdrew on
        25 June and a ceasefire was announced; the Israelis stopped where they stood.""",
        date=when(1982, 6, 22, end=(1982, 6, 25)),
        entities=[ent(*SYR, role="pushed back to the Bekaa edge", show=True), ent(*ISR, show=True)],
        camera={"center": [35.7, 33.75], "zoom": 9.8})
    st.state("route-c", line=chain(C1, C2, C3, C4))
    st.state("highway-front", active=True)
    st.put("isr-c", at=list(DAHR), move="advance")
    st.put("syr", at=[35.92, 33.80], move="retreat")

    st.step("evacuation", "The PLO leaves Beirut", "August-September 1982", """After weeks of siege and negotiation, an agreement was reached in August. By late August Lebanese sources put the dead in Beirut at 6,776, about 80 percent of them civilians by police and doctors' estimates; Richard Gabriel gives 4,000 to 5,000 civilian deaths in the siege from all sides' fire. More than 14,000 PLO fighters left in August and September under the Multinational Force, with troops from the United States, the United Kingdom, France and Italy; about 6,500 Fatah fighters went to Jordan, Syria, Iraq, Sudan, the Yemens, Greece and Tunisia, the new PLO headquarters. The US envoy Philip Habib gave an assurance that Palestinian civilians in the camps would not be harmed.""",
        date=when(1982, 8, end=(1982, 9)),
        entities=[ent("Philip Habib", "Q972052", role="US envoy"), ent(*PLO, role="evacuated its fighters"),
                  ent("Yasser Arafat", "Q34211", role="PLO chairman")],
        camera={"center": [35.5, 33.85], "zoom": 10.8})
    st.state("siege-zone", active=True)
    st.state("highway-front", active=False)
    st.put("plo-b", at=[35.51, 33.90], move="sail")
    st.hide("plo-b")

    st.step("sabra", "Sabra and Shatila", "16-18 September 1982", """After President-elect Bachir Gemayel was assassinated on 14 September, Israeli forces occupied West Beirut. On 16 September the Israeli command let Phalangist militiamen into Sabra and the Shatila camp, which Israeli troops surrounded; a first unit of 150 entered at sunset, and between 300 and 400 militiamen took part in all. Over about two days the Phalangists massacred civilians, mostly Palestinians and Lebanese Shias. Counts run from 460 (Lebanese army prosecutor) and 700-800 (Israeli intelligence) to over 2,000 (Palestinian Red Crescent) and an estimate of 3,500 (Bayan Nuwayhed al-Hout, who names 1,300 victims). Israel's Kahan Commission found the Phalangists directly and Israel indirectly responsible; the MacBride commission held Israel directly or indirectly responsible. A UN General Assembly resolution called it genocide, with 22 abstentions; some delegates disputed the term.""",
        date=when(1982, 9, 16, end=(1982, 9, 18)),
        entities=[ent("Sabra and Shatila massacre", "Q208199", role="killings in the camps"),
                  ent(*LF, role="militia that entered the camps"), ent(*ISR, role="held indirectly responsible", show=True)],
        camera={"center": [35.5, 33.87], "zoom": 11.6})
    st.state("shatila", active=True, state="destroyed")
    st.put("lf", start=list(AIRPORT), at=list(SHATILA), move="advance")
    st.note(offset(SHATILA, east=1_500, north=-600), "Sabra and Shatila, 460-3,500 killed by source", "death")

    st.step("withdrawal", "End of Operation Peace for Galilee", "29 September 1982", """Israel withdrew from West Beirut on 29 September, officially ending the operation. Its troops stayed in southern Lebanon with the South Lebanon Army, and the war went on as an occupation and guerrilla conflict until the withdrawal to a security zone in 1985; Hezbollah emerged during those years of occupation, which are outside this story. The result was inconclusive: Israeli tactical victories, strategic failures, and the PLO's withdrawal from Lebanon.""",
        date=when(1982, 9, 29),
        entities=[ent(*SLA, role="Israeli-allied militia in the south"), ent(*ISR, show=True), ent(*LEB, show=True)],
        camera={"center": [35.5, 33.6], "zoom": 8.6})
    st.state("siege-zone", active=False)
    st.state("beirut", state="held")
    st.hide("lf")

    zone = hull(BORDER_W, METULA, HASBAYA, RACHAIYA, JOUB, JEZZINE, SIDON, TYRE, km=4)
    siege = hull(DAMOUR, KHALDE, AIRPORT, BAABDA, BEIRUT, SOUQ, km=3)
    front = hull(ALEY, AIN_DARA, DAHR, CHTAURA, km=6)
    features = [
        city("tyre", TYRE, "Tyre", name="Tyre", qid="Q82070", kind="port"),
        city("sidon", SIDON, "Sidon", name="Sidon", qid="Q163490", kind="port"),
        city("beirut", BEIRUT, "Beirut", name="Beirut", kind="port"),
        city("jezzine", JEZZINE, "Jezzine", name="Jezzine", kind="town"),
        site("beaufort", BEAUFORT, "Beaufort Castle", "Beaufort Castle", "Q476801"),
        site("sultan", SULTAN, "Sultan Yacoub", "Battle of Sultan Yacoub", "Q669661"),
        site("shatila", SHATILA, "Sabra and Shatila", "Sabra and Shatila massacre", "Q208199"),
        city("landing-site", AWALI, "Landing area (approximate)", kind="site", conjectural=True),
        region("israel-zone", "extent", "Area under Israeli control, June", zone, side="isr"),
        region("siege-zone", "front", "Beirut siege area", siege, side="isr"),
        region("highway-front", "front", "Highway fighting, 22-25 June", front, side="syr"),
        march("route-w", "Coastal column", chain(W1, W2, W3, W4), route_kind="campaign"),
        march("route-c", "Central column", chain(C1, C2, C3, C4), route_kind="campaign"),
        march("route-e", "Bekaa column", chain(E1, E2), route_kind="campaign"),
        march("route-sea", "Amphibious landing", sea_chain(SEA), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="1982-lebanon-war", kind="campaign",
        entity={"name": "1982 Lebanon War", "wikidata": "Q49103"},
        title="1982 Lebanon War: invasion to the siege of Beirut", date_label="June-September 1982", year=1982,
        period={"start": {"year": 1982, "month": 6}, "end": {"year": 1982, "month": 9}},
        camera={"center": [35.5, 33.5], "zoom": 8.2},
        intro="""On 6 June 1982 Israel invaded southern Lebanon in Operation Peace for Galilee, after years of attacks and counter-attacks across the border with PLO forces. The trigger was an attempt by the Abu Nidal Organization, a rival of the PLO, on the life of Israel's ambassador in London, which Prime Minister Menachem Begin blamed on the PLO. Israel stated its aim as pushing the PLO 40 km back from the border; it also sought to destroy the PLO in Lebanon and install a pro-Israel Maronite government. Three columns and an amphibious landing carried the army up the coast and through the mountains to Beirut in a week, while fighting with Syrian forces in the Bekaa Valley and on the Beirut-Damascus highway drew in the Syrian army. The siege of West Beirut ended with the PLO's evacuation, and the story closes after the Sabra and Shatila massacre and Israel's withdrawal from West Beirut on 29 September.""",
        outcome="""PLO fighters left Lebanon; Israel stayed in the south, where a long guerrilla conflict followed. Lebanese authorities counted 19,085 killed and 30,000 wounded, the civilian share disputed, and Israel lost 654 killed in 1982-85. The result was inconclusive.""",
        uncertainty="""All advance lines, the landing beach at the Awali mouth, the area regions and the unit positions are reconstructed and conjectural. Israeli strength is given as roughly 60,000 troops and more than 800 tanks crossing the border on 6 June, and as 78,000 men, 1,240 tanks and 1,500 armoured personnel carriers for the IDF's forces as a whole. The Lebanese Forces are described both as refusing to join the war against the PLO and as taking a small role in the fighting. Casualty estimates vary widely: Lebanese authorities give 19,085 killed, Richard Gabriel 5,000-8,000 civilian dead, and the Israeli government about 1,000 Palestinian fighters and 800 Lebanese civilians outside Beirut; PLO losses run from 1,000 to 2,400. The Sabra and Shatila toll ranges from 460 to 3,500 by source. The militia force is given as 1,500 militiamen assembled at the Israeli-held Beirut airport, a first unit of 150 that entered the camps at sunset on 16 September, and between 300 and 400 militiamen involved in the massacre in all. The causes of the war and the ceasefire terms are contested; Israeli and PLO or American accounts differ. The war's end is dated either to 29 September 1982 or to the 1985 withdrawal.""",
        legend=[{"swatch": "#1d4ed8", "label": "Israeli advance (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Area under Israeli control", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Syrian front", "style": "fill"}],
        sources=[{"title": "1982 Lebanon War - Wikipedia", "url": "https://en.wikipedia.org/wiki/1982_Lebanon_War", "kind": "web"}],
        sides=[{"id": "isr", "name": "Israel", "color": "#1d4ed8", "polity": {"name": ISR[0], "wikidata": ISR[1]}},
               {"id": "plo", "name": "PLO", "color": "#15803d", "polity": {"name": PLO[0], "wikidata": PLO[1]}},
               {"id": "syr", "name": "Syria", "color": "#b91c1c", "polity": {"name": SYR[0], "wikidata": SYR[1]}},
               {"id": "lf", "name": "Lebanese Forces", "color": "#a16207", "polity": {"name": LF[0], "wikidata": LF[1]}}],
        units=[{"id": "isr-w", "side": "isr", "kind": "army", "label": "Israeli coastal column"},
               {"id": "isr-c", "side": "isr", "kind": "army", "label": "Israeli central column"},
               {"id": "isr-e", "side": "isr", "kind": "army", "label": "Israeli Bekaa column"},
               {"id": "fleet", "side": "isr", "kind": "fleet", "label": "Landing force"},
               {"id": "syr", "side": "syr", "kind": "army", "label": "Syrian forces"},
               {"id": "plo-s", "side": "plo", "kind": "group", "label": "PLO forces, Tyre"},
               {"id": "plo-sd", "side": "plo", "kind": "group", "label": "PLO forces, Sidon"},
               {"id": "plo-b", "side": "plo", "kind": "group", "label": "PLO forces, Beirut"},
               {"id": "lf", "side": "lf", "kind": "group", "label": "Phalangist militia"}],
        features=features,
    )
