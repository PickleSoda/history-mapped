"""Yom Kippur War, October 1973 — map story builder (schema 3, war).

Sources: Wikipedia "Yom Kippur War" (read through brief and research).
Anchors: cities from OSM/Wikidata points (places); Suez Canal and Golan features follow those points.
Reconstructed: unit positions, the crossing and advance routes, the bridgehead, east-bank and Bashan areas.

SUPPORT:
opening-sinai: Yom Kippur War > Egyptian attack
opening-golan: Yom Kippur War > Initial Syrian attacks
golan-crisis: Yom Kippur War > Israeli strategic response; Yom Kippur War > Defense of the Quneitra Gap
sinai-counterattack: Yom Kippur War > Failed Israeli counter-attack
golan-retaken: Yom Kippur War > Defense of the Quneitra Gap; Yom Kippur War > Israel retakes the southern Golan
into-syria: Yom Kippur War > Israeli advance towards Damascus
sinai-armor-battle: Yom Kippur War > Battle of the Sinai
suez-crossing: Yom Kippur War > Israeli breakthrough and crossing of the Suez Canal; Yom Kippur War > Egyptian response to the Israeli crossing
arab-intervention: Yom Kippur War > Arab military intervention
ceasefire-22: Yom Kippur War > The ceasefire and further battles; Yom Kippur War > Arab military intervention
third-army: Yom Kippur War > The ceasefire and further battles; Yom Kippur War > Egypt's trapped Third Army; Yom Kippur War > Final situation on the Egyptian front
disengagement: Yom Kippur War > UN-backed ceasefire; Yom Kippur War > Disengagement; Yom Kippur War > Casualties
peace: Yom Kippur War > Egyptian–Israeli Camp David Accords
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

CAIRO = (31.236, 30.044)
ISMAILIA = (32.277, 30.604)
SUEZ = (32.537, 29.975)
PORT_SAID = (32.306, 31.263)
DEVERSOIR = (32.335, 30.423)
ADABIYA = (32.457, 29.901)
QUNEITRA = (35.823, 33.124)
HERMON = (35.798, 33.305)   # Wikidata P625 of the First/Third Battles of Mount Hermon (Q2917337, Q2904647): the outpost on the southern slope, not the summit
SASA = (36.023, 33.284)
DAMASCUS = (36.292, 33.513)
SAFED = (35.502, 32.965)
NAFAH = (35.736, 33.058)
TEL_AVIV = (34.782, 32.085)
VALLEY = (35.8017, 33.1772)   # Wikidata P625 of Valley of Tears (Q2907870), in the Quneitra Gap south of Hermonit

ISR = ("Israel", "Q801")
EGY = ("Egypt", "Q79")
SYR = ("Ba'athist Syria", "Q131404661")
USA = ("United States", "Q30")

CROSS_ROUTE = [(32.62, 30.45), (32.50, 30.44), DEVERSOIR, (32.27, 30.40)]
SOUTH_DRIVE = [(32.27, 30.40), (32.22, 30.22), (32.30, 30.08), (32.45, 30.00), (32.46, 29.93)]
GOLAN_END = (36.07, 33.32)   # about 30 km from Damascus
GOLAN_ADV = [NAFAH, QUNEITRA, SASA, GOLAN_END]
SYR_SOUTH = [(35.98, 32.95), (35.80, 32.92), (35.70, 32.90)]   # Syrians stopped on the plateau, short of the Jordan


def build() -> dict:
    st = Story()

    st.step("opening-sinai", "The crossing of the canal", "6 October 1973", """On Yom Kippur, which fell on the tenth day of Ramadan, Egypt opened Operation Badr at 2:00 pm with an air strike by more than 200 aircraft and a barrage by over 2,000 guns lasting 53 minutes against the Bar Lev Line. Between 14:05 and 17:30 an assault force of 32,000 infantry crossed the Suez Canal in twelve waves at five crossing areas. Engineers breached the sand walls with high-pressure water cannon, tested beforehand, using water from the canal, and each infantry division carried anti-tank rockets and guided missiles because armour would not follow for about twelve hours. The Second Army attacked in the north and the Third Army in the south.""",
            date=when(1973, 10, 6), camera={"center": [32.6, 30.5], "zoom": 7.2},
            entities=[ent(*EGY, role="attacked across the Suez Canal", show=True), ent(*ISR, role="held the Bar Lev Line", show=True),
                      ent("Anwar Sadat", "Q42013", role="Egyptian president"), ent("Operation Badr", "Q2704666", role="Egyptian crossing plan")])
    for f in ("cairo", "ismailia", "suez", "portsaid"):
        st.state(f, active=True)
    st.state("crossing", active=True, line=chain([(32.22, 30.60), (32.42, 30.60)]))
    st.put("eg2", start=[32.22, 30.60], at=[32.42, 30.60], move="march")
    st.put("eg3", start=[32.30, 30.10], at=[32.62, 30.08], move="march")
    st.put("ilsinai", start=[32.80, 30.45], at=[32.80, 30.45])
    conj(st)

    st.step("opening-golan", "The Syrian attack on the Golan", "6 October 1973", """At 14:00 Syria opened with an air strike and a fifty-minute barrage, then sent three infantry divisions, with tank and engineering support, over the ceasefire line; two armoured divisions followed from the second day. Facing them were two Israeli armoured brigades, an infantry brigade and other units: about 3,000 troops and 180 tanks, against 28,000 Syrian troops and 800 tanks. At 14:45 Syrian paratroopers came down Mount Hermon and around 17:00 took the Israeli observation post there. The Israeli defence rested on the Purple Line, a tank ditch and minefields, with tank ramps behind it.""",
            date=when(1973, 10, 6), camera={"center": [35.85, 33.1], "zoom": 8.4},
            entities=[ent(*SYR, role="attacked in the Golan Heights", show=True), ent(*ISR, show=True),
                      ent("Hafez al-Assad", "Q118725", role="Syrian president"), ent("Mustafa Tlass", "Q403707", role="Syrian defence minister")])
    for f in ("quneitra", "damascus", "hermon", "safed"):
        st.state(f, active=True)
    st.hide("eg2"); st.hide("eg3"); st.hide("ilsinai")
    st.put("syn", start=[36.05, 33.17], at=[35.83, 33.17], move="attack")
    st.put("sys", start=[36.10, 32.97], at=list(SYR_SOUTH[0]), move="attack")
    st.put("ilgolan", start=list(NAFAH), at=list(NAFAH))
    conj(st)

    st.step("golan-crisis", "Breakthrough in the south", "7 October 1973", """In the southern Golan the Syrians broke through, and around midnight Northern Command's Yitzhak Hofi warned that the whole plateau might be lost. Moshe Dayan ordered the Jordan bridges prepared for demolition. Chief of staff David Elazar nonetheless gave priority to the north, because of its nearness to Israeli towns, and ordered the 146th division, once mobilised, to retake the southern Golan. In the northern sector, at the Quneitra Gap, the 7th Armoured Brigade under Avigdor Ben-Gal held the rocky hill line covering the northern flank of the Nafah headquarters for four days. The Israeli attempt to destroy the Syrian missile belt on 7 October cost six Phantoms for one battery.""",
            date=when(1973, 10, 7), camera={"center": [35.75, 33.0], "zoom": 8.6},
            entities=[ent(*SYR, show=True), ent(*ISR, show=True), ent("Yitzhak Hofi", "Q946803", role="Northern Command"),
                      ent("Moshe Dayan", "Q188783", role="Israeli defence minister"), ent("David Elazar", "Q467177", role="Israeli chief of staff")])
    st.state("syrsouth", active=True, line=chain(SYR_SOUTH))
    st.put("sys", at=list(SYR_SOUTH[-1]), move="attack", via=[list(SYR_SOUTH[1])])
    st.put("ilres", start=list(SAFED), at=list(SAFED))
    conj(st)

    st.step("sinai-counterattack", "The failed Israeli counter-attack", "8 October 1973", """On 8 October Avraham Adan's 162nd Armoured Division, 183 tanks in three brigades with one brigade still arriving, counter-attacked toward the Bar Lev strongpoints opposite Ismailia. Southern Command's Shmuel Gonen had changed the cautious plan after optimistic field reports. The ill-coordinated assaults met Egyptian tanks, artillery and infantry with anti-tank rockets. A first force of about 25 tanks came within 800 metres of the canal and lost 18 tanks within minutes. Over 50 Israeli tanks were destroyed and eight captured. That evening Ariel Sharon's 143rd Division repulsed an Egyptian counter-attack, which lost 50 tanks.""",
            date=when(1973, 10, 8), camera={"center": [32.7, 30.5], "zoom": 8.0},
            entities=[ent(*ISR, show=True), ent(*EGY, show=True), ent("Shmuel Gonen", "Q2915878", role="commanded Southern Command"),
                      ent("Ariel Sharon", "Q60206", role="commanded the 143rd Division")])
    st.put("eg2", start=[32.42, 30.60], at=[32.45, 30.60]); st.put("eg3", start=[32.62, 30.08], at=[32.64, 30.08])
    st.put("iladan", start=[32.85, 30.50], at=[32.46, 30.56], move="attack")
    st.put("ilsharon", start=[32.85, 30.35], at=[32.80, 30.38])
    for u in ("syn", "sys", "ilgolan", "ilres"):
        st.hide(u)
    conj(st)

    st.step("golan-retaken", "The Golan is cleared", "8–10 October 1973", """From 8 October arriving reserves pushed the Syrians back. In the Quneitra Gap the Syrian independent 81st Armoured Brigade attacked on the night of 7/8 October and was beaten off; the Israeli brigade came to call the gap the Valley of Tears. On 9 October the Syrian Republican Guard's 70th Armoured Brigade attacked, and a force of thirteen tanks assembled by Yossi Ben-Hanan restored the position. The Syrians lost some 260 tanks in the gap since 6 October. By 10 October the last Syrian unit in the central sector had been pushed back across the Purple Line. After Syrian FROG-7 rockets struck the Ramat David air base and civilian settlements, seven Israeli Phantoms struck the Syrian General Staff headquarters in Damascus in retaliation.""",
            date=when(1973, 10, 8, end=(1973, 10, 10)), camera={"center": [35.85, 33.05], "zoom": 8.6},
            entities=[ent(*ISR, show=True), ent(*SYR, show=True), ent("Israel Tal", "Q371935", role="Israeli deputy chief of staff")])
    st.hide("iladan"); st.hide("ilsharon")
    st.state("valley", active=True)
    st.put("syn", start=[35.83, 33.17], at=[36.02, 33.15], move="retreat")
    st.put("sys", start=list(SYR_SOUTH[-1]), at=[35.98, 32.97], move="retreat", via=[[35.80, 32.92]])
    st.put("ilres", at=[35.72, 32.93], move="attack")
    st.put("ilgolan", start=list(NAFAH), at=[35.74, 33.04])
    conj(st)

    st.step("into-syria", "Israel crosses the Purple Line", "11–14 October 1973", """After a day of debate Prime Minister Golda Meir decided the attack into Syria should go ahead on 11 October. Her reasoning was that shifting a division to Sinai would take four days and a war ending then would leave Israel with a loss in the south and no gain in the north. Three Israeli divisions broke the first and second Syrian defensive lines near Sasa and took a further 50 square kilometres in the Bashan salient. The advance reached within 30 km of Damascus, whose outskirts were shelled, and met stiff resistance from Syrian reservists in prepared positions.""",
            date=when(1973, 10, 11, end=(1973, 10, 14)), camera={"center": [35.95, 33.2], "zoom": 8.6},
            entities=[ent(*ISR, show=True), ent(*SYR, show=True), ent("Golda Meir", "Q42992", role="Israeli prime minister")])
    st.state("bashan", active=True, area=hull(SASA, GOLAN_END, (35.95, 33.18), (35.93, 33.08), km=6))
    st.state("advgolan", active=True, line=chain(GOLAN_ADV))
    st.hide("sys"); st.hide("ilres")
    st.put("ilgolan", start=[35.74, 33.04], at=list(GOLAN_END), move="advance", via=[list(QUNEITRA), list(SASA)])
    st.put("syn", at=[36.22, 33.30], move="retreat")
    conj(st)

    st.step("sinai-armor-battle", "The Egyptian thrust eastward", "14 October 1973", """On 14 October Egypt attacked eastward with armoured and mechanised units toward the Mitla and Gidi passes; Ahmad Ismail Ali and Sadat had overruled Chief of Staff Saad el-Shazly, who opposed an advance that would leave the armour without adequate air cover. The attack was made over a broad front by 800 to 1,000 tanks against 700 to 750 Israeli tanks. It failed: at least 250 Egyptian tanks and about 200 armoured vehicles were destroyed, Egyptian casualties exceeded 1,000, and fewer than 40 Israeli tanks were hit, most returned to service. Israeli casualties were 665. Kenneth Pollack credits an Israeli commando raid early that day on an Egyptian signals-intercept site at Jebel Ataqah with seriously disrupting Egyptian command and control.""",
            date=when(1973, 10, 14), camera={"center": [32.9, 30.45], "zoom": 8.0},
            entities=[ent(*EGY, show=True), ent(*ISR, show=True), ent("Saad el-Shazly", "Q926452", role="Egyptian chief of staff")])
    st.hide("ilgolan"); st.hide("syn")
    st.state("bashan", active=True)
    st.put("ilsinai", start=[32.80, 30.45], at=[32.85, 30.45])
    st.put("eg2", start=[32.45, 30.60], at=[32.70, 30.52], move="attack")
    st.put("eg3", start=[32.64, 30.08], at=[32.78, 30.12], move="attack")
    conj(st)

    st.step("suez-crossing", "Israel crosses at Deversoir", "15–17 October 1973", """On 9 October an Israeli reconnaissance force had detected a gap between the Egyptian Second and Third Armies near Deversoir, at the northern edge of the Great Bitter Lake. On the night of 15 October 750 paratroopers of Danny Matt's brigade crossed in rubber dinghies, followed by tanks on rafts; Haim Erez's 20 tanks and seven armoured carriers pushed 12 km into Egypt and attacked missile sites, which opened the way for stronger air attacks. On 16 October Shazly ordered the 21st Armoured Division and the 25th Independent Armoured Brigade to attack in a pincer against the perceived threat to the Second Army; their attacks were uncoordinated, and Adan's division destroyed 50 to 60 tanks of the first and 86 of 96 of the second. Egyptian fire and air raids damaged the bridge on 17 October.""",
            date=when(1973, 10, 15, end=(1973, 10, 17)), camera={"center": [32.45, 30.4], "zoom": 8.6},
            entities=[ent(*ISR, show=True), ent(*EGY, show=True), ent("Ariel Sharon", "Q60206", role="led the crossing division")])
    st.state("deversoir", active=True)
    st.state("crossroute", active=True, line=chain(CROSS_ROUTE))
    st.put("ilsinai", at=[32.85, 30.45])
    st.put("ilsharon", start=[32.80, 30.38], at=[32.27, 30.40], move="march", via=[list(CROSS_ROUTE[1]), list(DEVERSOIR)])
    st.put("iladan", start=[32.85, 30.50], at=[32.48, 30.37], move="attack", via=[[32.62, 30.42]])
    st.put("eg2", at=[32.55, 30.55], move="retreat"); st.put("eg3", at=[32.62, 30.10], move="retreat")
    conj(st)

    st.step("arab-intervention", "Iraqi and Jordanian forces in Syria", "16–20 October 1973", """As the Syrian position worsened, Jordan sent an expeditionary force and Iraq sent the 3rd and 6th Armoured Divisions, some 30,000 men, with 250 to 500 tanks, into Syria. Jordanian troops deployed to the Jordanian-Syrian frontier on the night of 12–13 October and joined Syrian and Iraqi assaults on 16 and 19 October. The Iraqis, unexpected by Israeli intelligence, struck the exposed southern flank of the Israeli advance and forced its leading units back a few kilometres. Syrian, Iraqi and Jordanian counter-attacks stopped further Israeli gains but could not dislodge Israel from the Bashan salient, and Arab forces lost 120 tanks in the most effective attack, on 20 October.""",
            date=when(1973, 10, 16, end=(1973, 10, 20)), camera={"center": [36.0, 33.15], "zoom": 8.4},
            entities=[ent(*SYR, show=True), ent(*ISR, show=True)])
    st.hide("ilsharon"); st.hide("iladan"); st.hide("ilsinai"); st.hide("eg2"); st.hide("eg3")
    st.put("ilgolan", start=list(GOLAN_END), at=[36.05, 33.30])
    st.put("arabexp", start=[36.90, 33.05], at=[36.20, 33.15], move="march", via=[[36.55, 33.10]])
    conj(st)

    st.step("ceasefire-22", "Resolution 338 and the Hermon", "22 October 1973", """On 22 October the UN Security Council passed Resolution 338, 14 to 0, a ceasefire negotiated largely between the United States and the Soviet Union, to take effect at 6:52 pm Israeli time. Minutes before, three Scud missiles were fired at Israeli targets by Egyptian forces or Soviet personnel in Egypt; one hit a supply convoy and killed seven soldiers. Sharon's division had not taken Ismailia, and Israeli units were a few hundred metres from the last road linking Cairo and Suez. Firefights broke out as units regrouped, and Israel resumed its drive south. On the Golan, the Golani Brigade and Sayeret Matkal retook the Hermon outpost the same day.""",
            date=when(1973, 10, 22), camera={"center": [34.4, 32.2], "zoom": 5.4},
            entities=[ent("United Nations Security Council", "Q37470", role="passed Resolution 338", show=False), ent(*ISR, show=True), ent(*EGY, show=True),
                      ent("Leonid Brezhnev", "Q765165", role="Soviet leader")])
    st.hide("ilgolan"); st.hide("arabexp")
    st.state("hermon", active=True, state="captured", by="il")
    st.put("iladan", start=[32.48, 30.37], at=[32.22, 30.22], move="advance", via=[list(DEVERSOIR), [32.30, 30.35]])
    st.put("ilsharon", start=[32.27, 30.40], at=[32.27, 30.40])
    st.put("eg2", start=[32.42, 30.68], at=[32.42, 30.68]); st.put("eg3", start=[32.62, 30.10], at=[32.62, 30.10])
    conj(st)

    st.step("third-army", "The Third Army encircled", "23–25 October 1973", """Adan resumed his attack on 23 October. Israeli troops completed the drive south, captured the last road south of Suez and encircled the Egyptian Third Army on the east bank. An Israeli tank battalion took Adabiya with naval support shortly before the ceasefire took hold, and about 1,500 Egyptian prisoners were taken. In Suez the Israelis failed to break into the centre; the city was divided, with the Egyptians holding the centre. By the end of the war Israeli forces stood some 101 km from Cairo and held 1,600 square kilometres west of the canal, while Egypt held about 1,200 on the east bank. Kissinger pressed Israel not to destroy the trapped army; Dupuy, Herzog and Seale disagree on how close to collapse it was.""",
            date=when(1973, 10, 23, end=(1973, 10, 25)), camera={"center": [32.4, 30.2], "zoom": 8.4},
            entities=[ent(*ISR, show=True), ent(*EGY, show=True), ent(*USA, role="pressed Israel to spare the Third Army", show=True)])
    st.state("southdrive", active=True, line=chain(SOUTH_DRIVE))
    st.state("bridgehead", active=True)
    st.state("eastbank2", active=True)
    st.state("eastbank3", active=True)
    st.state("suez", state="contested")
    st.put("iladan", start=[32.22, 30.22], at=[32.45, 30.00], move="advance", via=[[32.30, 30.08]])
    st.put("eg3", at=[32.62, 30.05])
    conj(st)

    st.step("disengagement", "Ceasefire lines and talks", "24 October 1973 – 31 May 1974", """The Security Council repeated its call on 24 October in Resolution 339, and most heavy fighting on the Egyptian front ended by 26 October. Israeli-Egyptian talks at Kilometre 101 on 28 October between Aharon Yariv and Mohamed el-Gamasy let non-military supplies reach the Third Army and arranged an exchange of prisoners. Kissinger's shuttle diplomacy produced the Sinai separation agreement of 18 January 1974 and an Israeli-Syrian disengagement agreement of 31 May 1974, setting up a UN buffer zone and the UNDOF force. Israel suffered 2,521 to 2,800 killed; Egyptian and Syrian dead are put between 8,000 and 18,500, as Egypt and Syria never published official figures.""",
            date=when(1973, 10, 24, end=(1974, 5, 31)), camera={"center": [34.3, 31.5], "zoom": 5.2},
            entities=[ent(*ISR, show=True), ent(*EGY, show=True), ent(*SYR, show=True), ent("Mohamed el-Gamasy", "Q2468387", role="Egyptian negotiator")])
    st.state("hermon", state="held")
    for u in ("iladan", "ilsharon", "eg2", "eg3"):
        st.hide(u)

    st.step("peace", "From war to the peace treaty", "1978–1982", """The war was a direct antecedent of the Camp David Accords. At the summit of 5 to 17 September 1978, hosted by Jimmy Carter, Sadat and Menachem Begin negotiated terms that led to the Egypt-Israel peace treaty of 1979, the first treaty between Israel and an Arab state. Israel withdrew its troops and settlers from the Sinai in exchange for normal relations, the last leaving on 26 April 1982. Many in the Arab world were angered, and Egypt was suspended from the Arab League until 1989. George Friedman argues that both sides drew the lesson that a negotiated settlement made sense.""",
            date=when(1978, 9, 5, end=(1982, 4, 26)), camera={"center": [33.5, 30.8], "zoom": 5.8},
            entities=[ent("Camp David Accords", "Q309204", role="1978 summit"), ent("Egypt–Israel peace treaty", "Q1129412", role="1979 treaty"),
                      ent("Jimmy Carter", "Q23685", role="US president"), ent(*EGY, show=True), ent(*ISR, show=True)])

    features = [
        city("cairo", CAIRO, "Cairo", name="Cairo", qid="Q85", kind="city"),
        city("ismailia", ISMAILIA, "Ismailia", name="Ismailia", qid="Q217156", kind="city"),
        city("suez", SUEZ, "Suez", name="Suez", qid="Q134514", kind="port"),
        city("portsaid", PORT_SAID, "Port Said", name="Port Said", qid="Q134509", kind="port"),
        city("quneitra", QUNEITRA, "Quneitra", name="Quneitra", qid="Q576368", kind="city"),
        city("damascus", DAMASCUS, "Damascus", name="Damascus", qid="Q3766", kind="city"),
        city("safed", SAFED, "Safed", name="Safed", qid="Q188336", kind="city"),
        site("hermon", HERMON, "Mount Hermon outpost", "Mount Hermon outpost", None),
        site("deversoir", DEVERSOIR, "Deversoir crossing point", "Deversoir crossing point", None),
        site("valley", VALLEY, "Valley of Tears (Quneitra Gap)", "Valley of Tears", "Q2907870"),
        march("crossing", "Egyptian crossing, 6 October", chain([(32.22, 30.60), (32.42, 30.60)]), route_kind="campaign"),
        march("syrsouth", "Syrian thrust in the southern Golan", chain(SYR_SOUTH), route_kind="campaign"),
        march("advgolan", "Israeli advance toward Damascus", chain(GOLAN_ADV), route_kind="campaign"),
        march("crossroute", "Israeli crossing at Deversoir", chain(CROSS_ROUTE), route_kind="campaign"),
        march("southdrive", "Israeli drive south on the west bank", chain(SOUTH_DRIVE), route_kind="campaign"),
        region("bashan", "extent", "Bashan salient taken by Israel", hull(SASA, GOLAN_END, (35.95, 33.18), (35.93, 33.08), km=6), side="il", conjectural=True),
        region("bridgehead", "extent", "Israeli west-bank bridgehead", hull((32.25, 30.45), (32.22, 30.22), (32.45, 29.98), (32.46, 29.93), km=6), side="il", conjectural=True),
        # Two strips: the Israelis dislodged the Egyptians from the Chinese Farm (32.40, 30.45), just north of Deversoir,
        # so the Second Army strip ends north of it and the Third Army strip lies south of the Bitter Lakes; about 1,200 km2 in all.
        region("eastbank2", "extent", "Egyptian Second Army east-bank strip", hull((32.35, 30.93), (32.37, 30.53), (32.47, 30.53), (32.45, 30.93), km=3), side="eg", conjectural=True),
        region("eastbank3", "extent", "Egyptian Third Army east-bank strip", hull((32.59, 30.13), (32.59, 29.96), (32.69, 29.96), (32.69, 30.13), km=3), side="eg", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="yom-kippur-war", kind="war",
        entity={"name": "Yom Kippur War", "wikidata": "Q49100"},
        title="Yom Kippur War, 1973", date_label="October 1973 (aftermath to 1982)", year=1973,
        period={"start": {"year": 1973, "month": 10, "day": 6}, "end": {"year": 1982, "month": 4}},
        camera={"center": [34.2, 31.6], "zoom": 5.2},
        intro="""The Yom Kippur War, also called the October War, the Ramadan War or the 1973 Arab-Israeli War, was fought from 6 to 25 October 1973 between Israel and a coalition of Arab states led by Egypt and Syria. Most of the fighting took place in the Sinai Peninsula and the Golan Heights, both occupied by Israel since 1967. It began with a surprise attack on Yom Kippur, which coincided with the tenth day of Ramadan. Egypt crossed the Suez Canal in Operation Badr, while Syria advanced in the Golan. Israel halted both and then counter-attacked: it pushed toward Damascus and crossed the canal to encircle Egypt's Third Army. The United States and the Soviet Union resupplied their allies, raising tension between them, and a UN-backed ceasefire was followed by disengagement talks and, five years later, the Camp David Accords.""",
        outcome="The final ceasefire of 25 October 1973 left Israel holding 1,600 square kilometres west of the canal and 500 of the Bashan, and Egypt 1,200 on the east bank; disengagements followed in 1974, and Egypt and Israel made peace in 1979.",
        uncertainty="""Positions of all units, the crossing and advance routes, the bridgehead, the east-bank strips and the Bashan area are schematic reconstructions. Casualty figures vary: Israeli deaths 2,521 to 2,800; Egyptian and Syrian dead from a lowest estimate of 8,000 to a highest of 18,500, since Egypt and Syria released no official figures. Aircraft losses are given as ranges. Writers differ on whether the Third Army was on the brink of collapse: Seale says yes, Dupuy and Buckwalter doubt it. It is unclear which side fired first after the 22 October ceasefire: Sadat protested alleged Israeli truce violations, and Israel said Egyptian troops had fired first; Quandt notes that, whoever fired first, it was the Israeli army that advanced beyond the 22 October lines. Egyptian air-strike losses are given as 5 aircraft by Egypt and 18 by Pollack. Gamasy says the gap between the Egyptian armies was spotted by an American SR-71 spy plane. In the Bashan, Israel took a further 50 square kilometres in the advance of 11–14 October and held 500 square kilometres at the final ceasefire. The war's end is given as the second ceasefire of 25 October, and also as 26 October.""",
        legend=[{"swatch": "#1d4ed8", "label": "Israeli forces and gains", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Egyptian forces and gains", "style": "fill"},
                {"swatch": "#15803d", "label": "Syrian and allied forces", "style": "fill"},
                {"swatch": "#6b7280", "label": "Routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Yom Kippur War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Yom_Kippur_War", "kind": "web"}],
        sides=[{"id": "il", "name": "Israel", "color": "#1d4ed8", "polity": {"name": "Israel", "wikidata": "Q801"}},
               {"id": "eg", "name": "Egypt", "color": "#b91c1c", "polity": {"name": "Egypt", "wikidata": "Q79"}},
               {"id": "sy", "name": "Syria and allies", "color": "#15803d", "polity": {"name": "Ba'athist Syria", "wikidata": "Q131404661"}}],
        units=[{"id": "eg2", "side": "eg", "kind": "army", "label": "Egyptian Second Army"},
               {"id": "eg3", "side": "eg", "kind": "army", "label": "Egyptian Third Army"},
               {"id": "ilsinai", "side": "il", "kind": "army", "label": "Israeli Sinai forces"},
               {"id": "iladan", "side": "il", "kind": "army", "label": "Adan's 162nd Division"},
               {"id": "ilsharon", "side": "il", "kind": "army", "label": "Sharon's 143rd Division"},
               {"id": "syn", "side": "sy", "kind": "army", "label": "Syrian forces, Quneitra Gap"},
               {"id": "sys", "side": "sy", "kind": "army", "label": "Syrian forces, southern Golan"},
               {"id": "ilgolan", "side": "il", "kind": "army", "label": "Israeli Golan forces"},
               {"id": "ilres", "side": "il", "kind": "army", "label": "Israeli reserves, 146th Division"},
               {"id": "arabexp", "side": "sy", "kind": "army", "label": "Iraqi and Jordanian forces"}],
        features=features,
    )
