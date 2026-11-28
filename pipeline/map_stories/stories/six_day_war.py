"""Six-Day War, 5-10 June 1967 and its aftermath to 1994 — map story builder (schema 3, war).
Sources: the Wikipedia article "Six-Day War", read through `brief` and `research` (background, the fronts,
casualties, controversies, aftermath, long term).
Anchors: Abu-Ageila battle P625, Khan Yunis, Jerusalem, Bethlehem P625 from the brief; other towns from
`places` (OSM/Wikidata points). Reconstructed: every axis of advance, the retreat lines, the unit positions
between named places, the areas held at each stage (hulls around named towns) and the USS Liberty position."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) ──
RAFAH = (34.236, 31.288)          # places, OSM
KHAN_YUNIS = (34.3025, 31.34389)  # P625 (brief)
GAZA = (34.458, 31.513)           # places, OSM
ARISH = (33.798, 31.124)          # places, OSM
ABU_AGEILA = (34.25583, 30.83885) # Battle of Abu-Ageila P625
KUNTILLA = (34.683, 30.003)       # places, OSM village Al Kuntillah on the border (not Kuntillet Ajrud, 29 km NW)
MITLA = (32.891, 30.011)          # places, OSM mountain pass
GIDI = (33.140, 30.221)           # places, OSM mountain pass
NAKHL = (33.746, 29.911)          # places, OSM
SHARM = (34.295, 27.864)          # places, OSM
TIRAN = (34.470, 27.993)          # places, OSM locality
AL_TUR = (33.624, 28.242)         # places, OSM
SUEZ_CANAL = (32.34417, 30.705)   # P625 (brief)
SUEZ = (32.537, 29.975)           # places, OSM
CAIRO = (31.236, 30.044)          # places, OSM
JERUSALEM = (35.23416, 31.77668)  # P625 (brief)
BETHLEHEM = (35.20611, 31.70444)  # P625 (brief)
HEBRON = (35.094, 31.529)         # places, OSM
RAMALLAH = (35.192, 31.898)       # places, OSM
JERICHO = (35.460, 31.856)        # places, OSM
NABLUS = (35.257, 32.221)         # places, OSM
JENIN = (35.298, 32.462)          # places, OSM
AMMAN = (35.924, 31.952)          # places, OSM
DAMASCUS = (36.310, 33.513)       # places, OSM
QUNEITRA = (35.82, 33.13)         # approximate town position (conjectural; the OSM boundary centroid lies 8 km NE)
HERMON = (35.856, 33.417)         # places, OSM peak
TAWFIQ = (35.69, 32.78)           # approximate: places returned a road 28 km off
TEL_AVIV = (34.782, 32.085)       # places, OSM
LIBERTY = (33.66, 31.30)          # conjectural: about 13 nautical miles (24 km) off Arish, as the article puts it
DAMIA = (35.535, 32.103)          # Damia Bridge, places (Wikidata)
ALLENBY = (35.541, 31.874)        # Allenby (King Hussein) Bridge, places, OSM
GIVAT_HAEM = (35.658, 33.212)     # places, OSM peak; the 8th Armored Brigade's start line
ZAURA = (35.695, 33.212)          # places, OSM
EIN_FIT = (35.705, 33.224)        # places, OSM spring
DARDARA = (35.639, 33.052)        # places, OSM ruins
QALA = (35.72, 33.17)             # conjectural: Qala, east of Za'ura (not found in places)
WASIT = (35.75, 33.09)            # conjectural: 6 miles south of Qala, as the article puts it

# areas held (hand-drawn, conjectural)
SINAI_AREA = [[32.32, 31.25], [32.36, 30.90], [32.31, 30.60], [32.40, 30.30], [32.57, 29.95], [32.72, 29.60],
              [33.10, 29.06], [33.60, 28.26], [34.25, 27.74], [34.33, 27.92], [34.52, 28.50], [34.66, 28.97],
              [34.89, 29.49], [34.69, 30.00], [34.42, 30.88], [34.27, 31.22], [34.22, 31.32], [33.80, 31.14],
              [33.20, 31.18], [32.60, 31.08], [32.32, 31.25]]
GAZA_AREA = [[34.49, 31.60], [34.56, 31.59], [34.53, 31.52], [34.48, 31.46], [34.40, 31.37], [34.27, 31.22],
             [34.22, 31.32], [34.33, 31.43], [34.43, 31.53], [34.49, 31.60]]
WB_AREA = [[35.29, 32.55], [35.55, 32.40], [35.57, 32.10], [35.55, 31.85], [35.47, 31.50], [35.40, 31.48],
           [35.22, 31.35], [34.92, 31.40], [34.95, 31.55], [35.05, 31.70], [35.16, 31.725], [35.225, 31.735],
           [35.232, 31.765], [35.225, 31.79], [35.21, 31.81], [35.10, 31.83], [34.98, 31.86], [35.00, 31.95], [34.96, 32.18], [35.02, 32.31],
           [35.06, 32.46], [35.20, 32.52], [35.29, 32.55]]

ISRAEL = ("Israel", "Q801")
EGYPT = ("Egypt", "Q79")
SYRIA = ("Syria", "Q858")
JORDAN = ("Jordan", "Q810")
IRAQ = ("Iraq", "Q796")

# axes (conjectural lines through named places)
TAL1 = [(34.45, 31.42), KHAN_YUNIS, RAFAH]
TAL2 = [RAFAH, (34.0, 31.2), ARISH]
SHA1 = [(34.43, 30.88), ABU_AGEILA]
SHA2 = [ABU_AGEILA, NAKHL, MITLA]   # "first went southward then westward, via An-Nakhl, to Mitla Pass"
TAL3 = [ARISH, (33.2, 31.0), (32.33, 30.86)]
WB1 = [(35.05, 32.52), JENIN, NABLUS]
WB2 = [NABLUS, DAMIA]                 # Peled's brigades block the Jordan crossings
HAREL = [(35.23, 31.83), JERICHO, ALLENBY]  # Harel from Tel al-Ful down to the river
JER1 = [(35.14, 31.78), JERUSALEM, BETHLEHEM, HEBRON]
GOL1 = [GIVAT_HAEM, ZAURA, QALA]
GOL2 = [QALA, WASIT, QUNEITRA]
GOLS = [(35.62, 32.70), TAWFIQ, (35.78, 32.92)]  # units with Peled's troops climb from the south
GOLAN_AREA = [[35.67, 33.25], [35.77, 33.28], [35.86, 33.20], [35.88, 33.12], [35.87, 33.00], [35.88, 32.85],
              [35.82, 32.72], [35.70, 32.70], [35.65, 32.70], [35.65, 32.88], [35.635, 33.00], [35.645, 33.10],
              [35.665, 33.20], [35.67, 33.25]]  # hand-drawn: Jordan and lake shore to the Purple Line, approximate


def build() -> dict:
    st = Story()
    il = lambda show=True: ent(*ISRAEL, role="attacked on 5 June", show=show)  # noqa: E731

    # 1 ── build-up
    st.step("buildup", "The straits are closed", "May-4 June 1967",
            """After the 1956 Suez Crisis a United Nations force stood in Sinai, and border clashes, mostly with Syria, went on
            through the 1960s; Egypt and Syria signed a defence pact in November 1966. In April 1967 an air fight over the Syrian
            border ended with six Syrian jets shot down, and false Soviet reports said Israel was massing against Syria. In mid May
            Egyptian president Nasser moved troops into Sinai and had the UN force withdrawn, then on 22-23 May closed the Straits
            of Tiran to Israeli shipping. Israel had said it would treat that as grounds for war. On 30 May Egypt signed a defence
            pact with Jordan, and Iraqi units then entered Jordan. On 4 June Israel's new National Unity Government decided to go
            to war.""",
            date=when(1967, 5, 16, end=(1967, 6, 4)),
            camera={"center": [34.0, 30.2], "zoom": 5.4},
            entities=[ent(*ISRAEL, role="expected a closure of the straits to be a cause of war", show=True),
                      ent(*EGYPT, role="massed troops in Sinai", show=True),
                      ent("Gamal Abdel Nasser", "Q39524", role="Egyptian president"),
                      ent("Levi Eshkol", "Q191123", role="Israeli prime minister"),
                      ent(*SYRIA, show=True), ent(*JORDAN, show=True)])
    st.state("tiran", active=True)
    st.state("sharm", active=True)
    st.state("telaviv", active=True)
    st.put("egypt", start=[33.4, 30.5], at=[33.4, 30.5])
    st.put("tal", at=list(TAL1[0]))
    st.put("sharon", at=list(SHA1[0]))
    st.put("yoffe", at=[34.38, 31.05])
    st.put("reshef", at=[34.38, 31.33])
    st.put("jer", at=[35.14, 31.78])
    st.put("wb", at=[35.05, 32.52])
    st.put("golan", at=[35.58, 33.05])
    st.put("iaf", at=[34.7, 31.8])
    st.hide("jer")
    st.hide("wb")
    st.hide("golan")
    st.put("jordan", at=[35.3, 32.0])
    st.put("syria", at=[35.75, 32.95])
    st.hide("iaf")
    st.note(offset_pt(TIRAN, -0.25, 0.2), "Straits closed 22-23 May", "event")

    # 2 ── air strike
    st.step("focus", "Operation Focus", "5 June 1967, 07:45",
            """At 07:45 Israeli time almost all of the Israeli Air Force's nearly 200 operational jets, all but 12, took off to
            strike Egypt's airfields. Most flew low out over the Mediterranean to stay under radar before turning in; others used
            the Red Sea. Egypt had also shut down its air defences while Field Marshal Amer's plane was in the air. Bombing and
            strafing runs hit aircraft on the ground and cratered runways. Israel lost 19 planes. The article counts 338 Egyptian
            aircraft destroyed but notes the figure is disputed, and elsewhere gives a range of 282 to 350. Israel held air
            supremacy for the rest of the war.""",
            date=when(1967, 6, 5),
            camera={"center": [33.4, 31.0], "zoom": 5.8},
            entities=[ent(*ISRAEL, role="launched the strike", show=True), ent(*EGYPT, role="its air force destroyed on the ground", show=True)])
    st.put("iaf", start=[34.7, 31.8], at=[32.4, 30.6], move="attack", via=[(33.2, 32.0), (32.5, 31.6)])
    conj(st)
    st.state("cairo", active=True)
    st.state("telaviv", active=True)
    st.note((32.0, 31.35), "Strikes from the Mediterranean", "event")
    st.note(offset_pt(CAIRO, 0.0, -0.45), "Egyptian air force largely destroyed", "event")

    # 3 ── Sinai ground attack
    st.step("sinai-open", "Into Sinai and Gaza", "5 June 1967",
            """At about 07:50 the northern division under Israel Tal crossed the border near Khan Yunis and attacked the Rafah Gap,
            the shortest of three routes toward the Suez Canal. The 7th Armored Brigade took heavy losses against dug-in Egyptian
            positions and reached the Khan Yunis railway junction in a little over four hours, then bypassed Rafah to attack
            Sheikh Zuweid; by nightfall Egypt had suffered some 2,000 casualties and lost 40 tanks. Farther south the 8th Armored
            Brigade took Kuntilla. Defence minister Dayan had barred entry to Gaza, but after fire on Negev settlements the chief
            of staff, Rabin, sent the 11th Mechanized Brigade in. By evening it held the Ali Muntar ridge above Gaza City.""",
            date=when(1967, 6, 5),
            camera={"center": [34.2, 31.0], "zoom": 7.2},
            entities=[ent(*ISRAEL, show=True), ent(*EGYPT, show=True),
                      ent("Israel Tal", "Q371935", role="northern division commander"),
                      ent("Yitzhak Rabin", "Q34060", role="Israeli chief of staff"),
                      ent("Moshe Dayan", "Q188783", role="Israeli defence minister"),
                      ent("Khan Yunis", "Q309348", role="taken on 5 June"),
                      ent("Gaza Strip", "Q39760", role="entered the same day")])
    st.state("sinai-n", active=True, line=chain(TAL1))
    st.put("tal", at=list(RAFAH), move="attack", via=TAL1[1:-1])
    st.put("reshef", at=[34.47, 31.50], move="attack")
    conj(st)
    st.put("sharon", at=list(SHA1[0]))
    st.hide("iaf")
    st.state("khanyunis", active=True, state="captured", by="il")
    st.state("rafah", active=True, state="captured", by="il")
    st.state("gaza", active=True, state="contested")

    # 4 ── Jordan front opens
    st.step("jordan-opens", "Jordan joins in", "5 June 1967",
            """Egypt's Field Marshal Amer cabled Amman that he was winning and ordered an attack. Machine-gun exchanges began in
            Jerusalem at 09:30, and at 10:00 Jordanian guns began shelling Israel, some shells reaching the outskirts of Tel Aviv.
            By 10:30 prime minister Eshkol had sent King Hussein a message through the UN promising not to act against Jordan if it
            stayed out; Hussein replied that it was too late. At 11:15 a barrage on Israeli Jerusalem began; Israeli civilian
            casualties totalled 20 dead and over 1,000 wounded. Shortly before 12:30 the Israeli Air Force destroyed Jordan's air
            force on the ground. A Jordanian battalion that had dug in at Government House, the UN observers' headquarters, was
            driven back to Bethlehem.""",
            date=when(1967, 6, 5),
            camera={"center": [35.1, 31.9], "zoom": 8.2},
            entities=[ent(*JORDAN, role="opened fire on Jerusalem", show=True), ent(*ISRAEL, show=True),
                      ent("Hussein I of Jordan", "Q146906", role="Jordanian king"),
                      ent("Uzi Narkiss", "Q448886", role="Israeli Central Command"),
                      ent("Jerusalem", "Q1218", role="shelled from the first morning")])
    st.state("jerusalem", active=True, state="contested")
    st.state("telaviv", active=True)
    st.state("ramallah", active=True)
    st.put("jer", start=[35.14, 31.78], at=[35.2, 31.77])
    st.put("jordan", at=[35.22, 31.85])
    st.note(offset_pt(JERUSALEM, -0.20, 0.0), "Shelling of Israeli Jerusalem", "clash")
    st.note(offset_pt(TEL_AVIV, 0.25, 0.1), "Shells reach Tel Aviv outskirts", "event")

    # 5 ── Syria
    st.step("syria-shells", "Syria stays mostly out", "5-8 June 1967",
            """Syria took little part for the first four days. False Egyptian claims of victory influenced its decision to shell
            northern Israel, and on 5 June twelve Syrian jets attacked settlements in the Galilee. The Israeli Air Force struck Syrian
            airfields that evening and destroyed about two-thirds of its fighting strength. An attempt on 6 June to take the water
            plant at Tel Dan was repulsed, with twenty Syrian soldiers and seven tanks lost. Syrian guns bombarded the Galilee
            Panhandle, killing two civilians and hitting 205 houses. The article cites a Syrian army report that its reserves
            dispersed under air attack.""",
            date=when(1967, 6, 5, end=(1967, 6, 8)),
            camera={"center": [35.75, 33.0], "zoom": 8.2},
            entities=[ent(*SYRIA, role="shelled the Galilee", show=True), ent(*ISRAEL, show=True),
                      ent("Golan Heights", "Q83210", role="Syrian positions overlooking Israel")])
    st.state("quneitra", active=True)
    st.state("damascus", active=True)
    st.note((35.57, 33.20), "Shelling of the Galilee Panhandle", "clash")

    # 6 ── Arish, Abu Ageila, Gaza
    st.step("arish-abu-ageila", "Arish, Um-Katef and Gaza", "6 June 1967",
            """On 6 June Tal's armor, having forced the Jiradi defile, entered Arish; the article records street fighting there.
            Farther south Ariel Sharon's division assaulted the fortified Um-Katef area at Abu-Ageila by night, after a barrage of
            some 6,000 shells in under twenty minutes, with heliborne paratroopers behind the Egyptian lines and Yoffe's brigades
            coming through sand the Egyptians had left undefended. The article gives 42 Israeli dead and 140 wounded there, against
            about 2,000 Egyptian casualties. In Gaza the 35th Paratroopers Brigade joined the attack, and Gaza City and the whole
            Strip were taken.""",
            date=when(1967, 6, 6),
            camera={"center": [34.0, 31.0], "zoom": 7.6},
            entities=[ent("Battle of Abu-Ageila", "Q2887798", role="Sharon's night assault"),
                      ent(*ISRAEL, show=True), ent(*EGYPT, show=True),
                      ent("Gaza Strip", "Q39760", role="fully held by 6 June")])
    st.state("sinai-n", line=chain(TAL1, TAL2))
    st.state("sinai-c", active=True, line=chain(SHA1))
    st.state("abuageila", active=True, state="captured", by="il")
    st.state("arish", active=True, state="captured", by="il")
    st.state("gaza", active=True, state="captured", by="il")
    st.put("tal", at=list(ARISH), move="attack", via=TAL2[1:-1])
    st.put("sharon", at=list(ABU_AGEILA), move="attack")
    st.put("yoffe", at=[33.95, 30.95], move="flank", via=[(34.2, 31.0)])
    conj(st)
    st.put("reshef", at=list(GAZA), move="attack")
    st.state("held-gaza", active=True, state="held")
    st.state("held-sinai", active=True, state="contested", area=hull(RAFAH, ARISH, ABU_AGEILA, KUNTILLA, km=3))

    # 7 ── Egyptian retreat and passes
    st.step("retreat", "Retreat through the passes", "6-8 June 1967",
            """When Abu-Ageila fell, Field Marshal Amer ordered all units in Sinai to retreat, and with Nasser he ordered a general
            withdrawal within 24 hours. Israeli divisions raced west to the Mitla and Gidi passes, Sharon's by way of Nakhl, while
            aircraft and artillery struck the columns. Egypt's Mahmoud Riad is cited for 10,000 men killed in a day, and thousands
            more died on foot of thirst and heat. The block only partly worked: elsewhere Egyptian units got through and crossed
            the canal. On 7 June paratroops and commandos took Sharm el-Sheikh, and Dayan declared the Straits of Tiran open. On
            8 June Israel took Ras Sudar and held all of Sinai.""",
            date=when(1967, 6, 6, end=(1967, 6, 8)),
            camera={"center": [33.4, 29.9], "zoom": 6.3},
            entities=[ent(*EGYPT, role="withdrew from Sinai", show=True), ent(*ISRAEL, show=True),
                      ent("Abdel Hakim Amer", "Q307226", role="ordered the retreat"),
                      ent("Sinai Peninsula", "Q36755", role="taken by 8 June"),
                      ent("Suez Canal", "Q899", role="the Israeli line")])
    st.state("sinai-c", line=chain(SHA1, SHA2))
    st.state("sinai-n", line=chain(TAL1, TAL2, TAL3))
    st.state("mitla", active=True)
    st.state("gidi", active=True)
    st.state("sharm", active=True, state="captured", by="il")
    st.state("tiran", active=True)
    st.state("suezcanal", active=True)
    st.put("egypt", at=[32.45, 30.45], move="retreat", via=[(33.0, 30.5)])
    conj(st)
    st.put("sharon", at=list(MITLA), move="attack", via=[NAKHL])
    conj(st)
    st.put("yoffe", at=list(GIDI), move="attack", via=[(33.84, 30.73), (33.4, 30.45)])
    conj(st)
    st.put("tal", at=[32.4, 30.85], move="attack", via=[(33.2, 31.0)])
    conj(st)
    st.state("held-sinai", state="held", area=SINAI_AREA)

    # 8 ── Old City
    st.step("old-city", "The Old City of Jerusalem", "7 June 1967",
            """On 7 June Dayan first ordered troops not to enter the Old City, then, on hearing that the UN was about to call a
            ceasefire, changed his mind and decided without cabinet clearance to take it. Two paratroop battalions attacked
            Augusta-Victoria Hill, the high ground east of the Old City, from Mount Scopus and the valley below. Another battalion,
            led by Mordechai Gur, broke into the Old City; the article says the paratroopers met little resistance, and no armour
            was used for fear of damaging the Old City. The Jerusalem Brigade then reinforced them and pushed south. After the Old
            City fell, Dayan told his troops to dig in and hold it.""",
            date=when(1967, 6, 7),
            camera={"center": [35.2, 31.78], "zoom": 10.2},
            entities=[ent("East Jerusalem", "Q212938", role="taken from Jordan", show=True),
                      ent("Jerusalem", "Q1218", role="the Old City taken"),
                      ent("Mordechai Gur", "Q1335169", role="paratroop commander"),
                      ent(*JORDAN, show=True), ent(*ISRAEL, show=True)])
    st.state("jerusalem", active=True, state="captured", by="il")
    st.put("jer", start=[35.228, 31.797], at=[35.2342, 31.777], move="attack", via=[(35.244, 31.793), (35.246, 31.784)])
    conj(st)
    st.put("jordan", at=[35.27, 31.84], move="retreat")
    conj(st)
    st.note(offset_pt(JERUSALEM, 0.05, 0.05), "Old City entered, 7 June", "capture")

    # 9 ── West Bank
    st.step("west-bank", "The West Bank", "7 June 1967",
            """By the evening of 7 June Israel had near total control of the West Bank. Hebron was taken without resistance; Bethlehem
            fell after a brief fight with about 40 Jordanian dead. Peled's forces took Jenin after a hard fight, then Nablus, and
            blocked the Jordan crossings; the Harel Brigade went down to the river, and sappers blew up the Abdullah and Hussein
            bridges. An Egyptian order on 6 June for Jordan to withdraw across the river was countermanded when Hussein decided to
            hold out for a ceasefire, and in the confusion abandoned positions could not be retaken; a second order on 7 June
            completed the withdrawal. Narkiss later said the government had not intended to capture the West Bank.""",
            date=when(1967, 6, 7),
            camera={"center": [35.3, 32.0], "zoom": 8.4},
            entities=[ent("West Bank", "Q36678", role="occupied by 7 June", show=True),
                      ent("Bethlehem", "Q5776", role="taken after a brief battle"),
                      ent(*JORDAN, role="withdrew across the Jordan", show=True), ent(*ISRAEL, show=True)])
    st.state("wb-route", active=True, line=chain(WB1, WB2))
    st.state("harel-route", active=True, line=chain(HAREL))
    st.state("jer-route", active=True, line=chain(JER1))
    for fid, state in (("jenin", "captured"), ("nablus", "captured"), ("hebron", "captured"), ("bethlehem", "captured"), ("jericho", "captured")):
        st.state(fid, active=True, state=state, by="il")
    st.put("wb", start=[35.05, 32.52], at=list(DAMIA), move="attack", via=[JENIN, NABLUS])
    conj(st)
    st.put("jer", at=list(HEBRON), move="attack", via=[BETHLEHEM])
    conj(st)
    st.put("jordan", at=[35.65, 31.9], move="retreat", via=[(35.45, 31.9)])
    conj(st)
    st.state("held-wb", active=True, state="held")

    # 10 ── ceasefire, Liberty
    st.step("ceasefire", "Ceasefire with Egypt and Jordan", "8 June 1967",
            """On 8 June Egypt and Jordan agreed to a ceasefire; Israel's West Bank offensive had gone on through 7 June, taking no
            account of a UN ceasefire resolution. The same day Israeli jets and torpedo boats attacked the USS Liberty, a US Navy
            intelligence ship about 13 nautical miles off Arish, killing 34 sailors and wounding 171. Israel said it had mistaken
            the ship for an Egyptian vessel, apologised and paid compensation. The US accepted the explanation, and an exchange of
            diplomatic notes closed the issue in 1987. Others, including Secretary of State Dean Rusk, rejected that conclusion and
            hold that the attackers knew the ship was American.""",
            date=when(1967, 6, 8),
            camera={"center": [33.6, 31.3], "zoom": 6.2},
            entities=[ent("United States Navy", "Q11220", role="its ship Liberty attacked"),
                      ent(*EGYPT, show=True), ent(*ISRAEL, show=True), ent(*JORDAN, show=True)])
    st.state("liberty", active=True)
    st.state("cairo", active=True)
    st.note(offset_pt(LIBERTY, 0.0, 0.25), "USS Liberty attacked", "event")

    # 11 ── Golan first day
    st.step("golan-1", "The Golan Heights, first day", "9 June 1967",
            """At 3 a.m. on 9 June Syria announced that it accepted the ceasefire; at 7 a.m. Dayan ordered the attack without
            government authorisation. Jets struck Syrian positions from Mount Hermon to Tawfiq, and about two hours later the 8th
            Armored Brigade under Albert Mandler advanced from Givat HaEm behind bulldozers clearing a path. Its tanks crept up
            toward Sir al-Dib and the fortress at Qala, with heavy losses and confused close fighting at Za'ura and Qala. On the
            northern axis the Golani Brigade took Tel Fakhr, losing 31 dead against 62 Syrian dead. By evening four brigades had
            broken onto the plateau, though Syria's second line held.""",
            date=when(1967, 6, 9),
            camera={"center": [35.78, 33.0], "zoom": 8.8},
            entities=[ent("Golan Heights", "Q83210", role="assaulted", show=True),
                      ent(*SYRIA, show=True), ent(*ISRAEL, show=True)])
    st.state("golan-route", active=True, line=chain(GOL1))
    st.put("golan", start=list(GIVAT_HAEM), at=list(QALA), move="attack", via=[ZAURA])
    conj(st)
    st.put("syria", at=[35.8, 33.0])
    st.state("hermon", active=True)
    st.state("tawfiq", active=True)
    st.state("held-golan", active=True, state="contested", area=hull(ZAURA, EIN_FIT, QALA, DARDARA, km=3))

    # 12 ── Golan second day
    st.step("golan-2", "The Golan Heights, second day", "10 June 1967",
            """The Israeli advance went on through the night against resistance, with a four-hour delay at Jalabina, and the 8th
            Brigade's tanks pushed south from Qala to Wasit. On 10 June the central and northern groups closed a pincer on the
            plateau, and units joined by Elad Peled's troops climbed from the south; they found the positions mostly empty as the
            Syrians left. At 08:30 the Syrians began blowing up bunkers and burning documents. Damascus Radio announced the fall of
            Quneitra three hours early, which Time said broke Syrian morale. Some Israeli units went on after the agreed ceasefire
            to take strong positions. The line reached became the ceasefire line known as the Purple Line.""",
            date=when(1967, 6, 10),
            camera={"center": [35.8, 33.0], "zoom": 8.6},
            entities=[ent("Golan Heights", "Q83210", role="taken by 10 June", show=True),
                      ent(*SYRIA, role="agreed a ceasefire", show=True), ent(*ISRAEL, show=True)])
    st.state("golan-route", line=chain(GOL1, GOL2))
    st.state("golan-s", active=True, line=chain(GOLS))
    st.put("golan", at=list(WASIT), move="attack")
    conj(st)
    st.put("syria", at=[36.1, 33.3], move="retreat")
    conj(st)
    st.state("quneitra", active=True, state="captured", by="il")
    st.state("held-golan", state="held", area=GOLAN_AREA)

    # 13 ── losses and displacement
    st.step("toll", "Losses and displacement", "June-September 1967",
            """The article gives Israeli dead as 776-983; Egyptian 9,800-15,000 killed or missing; Jordanian about 700; Syrian
            1,000-2,500. Israeli forces killed 15 UN peacekeepers. Of about one million Palestinians in the West Bank and Gaza,
            280,000-325,000 were displaced, most to Jordan. Benny Morris puts West Bank departures at 200,000-250,000 and writes
            that it is unclear how many were forced out and how many left in panic and fear. Between 80,000 and 110,000 Syrians
            fled the Golan; Haaretz research gives 130,000 who fled or were expelled, most pushed out by the Israeli army. On 25-27
            June Israel took East Jerusalem and nearby West Bank land into Jerusalem's municipal boundaries.""",
            date=when(1967, 6, 11, end=(1967, 9, 13)),
            camera={"center": [35.4, 31.9], "zoom": 7.2},
            entities=[ent("West Bank", "Q36678", show=True), ent("Gaza Strip", "Q39760", show=True),
                      ent("Golan Heights", "Q83210", show=True), ent("East Jerusalem", "Q212938", role="added to the city boundaries")])
    st.state("wb-route", active=True)
    st.state("jerusalem", active=True, state="captured", by="il")
    st.state("jericho", active=True, state="captured", by="il")
    st.state("amman", active=True)
    st.put("jordan", at=[35.8, 31.95], move="retreat")
    conj(st)
    st.note(offset_pt(JERICHO, 0.25, 0.0), "Crossings to the East Bank", "event")

    # 14 ── diplomacy
    st.step("diplomacy", "After the war: no peace, resolution 242", "June-November 1967",
            """According to Chaim Herzog, on 19 June Israel's cabinet voted to return Sinai to Egypt and the Golan to Syria in return
            for peace; the decision did not include Gaza and left open keeping parts of the West Bank. There is no evidence that
            Egypt or Syria received the offer, and some historians say they may never have. In September the Khartoum summit
            resolved on no peace, no recognition and no negotiation with Israel; Avraham Sela sees in it a shift toward a conflict
            over territory and borders. On 22 November the UN Security Council adopted Resolution 242, the land-for-peace formula,
            which Egypt and Jordan accepted. The Soviet bloc except Romania broke off relations with Israel.""",
            date=when(1967, 6, 19, end=(1967, 11, 22)),
            camera={"center": [34.8, 31.2], "zoom": 5.6},
            entities=[ent(*ISRAEL, show=True), ent(*EGYPT, show=True), ent(*JORDAN, show=True), ent(*SYRIA, show=True)])
    st.hide("tal")
    st.hide("sharon")
    st.hide("yoffe")
    st.hide("reshef")
    st.hide("jer")
    st.hide("wb")
    st.hide("golan")
    st.hide("egypt")
    st.hide("jordan")
    st.hide("syria")
    st.state("cairo", active=True)
    st.state("jerusalem", active=True, state="held")
    st.state("damascus", active=True)
    st.state("amman", active=True)
    st.note(offset_pt(CAIRO, 0.0, -0.45), "Egypt accepts Resolution 242, 22 November", "event")

    # 15 ── Yom Kippur, Camp David, Sinai return
    st.step("sinai-return", "Sinai returned", "1973-1982",
            """In October 1973 Egypt and Syria launched the Yom Kippur War in an attempt to reclaim the territories lost in 1967.
            After the Camp David Accords of 1978, Israel and Egypt made peace, and Israel completed a staged withdrawal from Sinai
            in 1982. Israel applied its law, administration and jurisdiction to the Golan Heights in 1981, as it had to East
            Jerusalem in 1967; most of the inhabitants of both declined Israeli citizenship. The Gaza Strip and the West Bank
            stayed under Israeli control, and the Gush Emunim movement launched a large settlement effort there to secure a
            permanent foothold.""",
            date=when(1973, 10, end=(1982, 4)),
            camera={"center": [34.4, 30.8], "zoom": 5.8},
            entities=[ent("Yom Kippur War", "Q49100", role="October 1973"),
                      ent("Sinai Peninsula", "Q36755", role="returned to Egypt in stages to 1982", show=True),
                      ent(*ISRAEL, show=True), ent(*EGYPT, show=True)])
    st.hide("tal")
    st.hide("sharon")
    st.hide("yoffe")
    st.hide("reshef")
    st.hide("jer")
    st.hide("wb")
    st.hide("golan")
    st.hide("egypt")
    st.hide("jordan")
    st.hide("syria")
    st.state("held-sinai", state="recovered")
    st.state("sinai-n", active=True)
    st.state("sinai-c", active=True)
    st.state("suezcanal", active=True)
    st.state("cairo", active=True)
    st.state("arish", active=True, state="recovered")
    st.state("sharm", active=True, state="recovered")

    # 16 ── Jordan treaty, long term
    st.step("long-term", "Treaty with Jordan and the unresolved lands", "1994",
            """Jordan and Egypt later gave up their claims to sovereignty over the West Bank and Gaza respectively, and Israel and
            Jordan signed a peace treaty in 1994. The article notes that the position of the other occupied territories has
            remained, for decades, a bitter cause of conflict between Israel and the Palestinians and the wider Arab world.
            Hundreds of thousands of Israeli settlers now live in the West Bank; Palestinians consider them a provocation, and
            Israelis are divided over them. The article states that many consequences of the war remain unresolved.""",
            date=when(1994, 10),
            camera={"center": [35.4, 31.9], "zoom": 7.4},
            entities=[ent(*ISRAEL, show=True), ent(*JORDAN, role="signed a peace treaty in 1994", show=True),
                      ent("West Bank", "Q36678", show=True), ent("Gaza Strip", "Q39760", show=True),
                      ent("Hussein I of Jordan", "Q146906", role="Jordanian king")])
    st.hide("tal")
    st.hide("sharon")
    st.hide("yoffe")
    st.hide("reshef")
    st.hide("jer")
    st.hide("wb")
    st.hide("golan")
    st.hide("egypt")
    st.hide("jordan")
    st.hide("syria")
    st.state("held-wb", state="held")
    st.state("held-gaza", state="held")
    st.state("held-golan", state="held")
    st.state("jerusalem", active=True, state="held")
    st.state("amman", active=True)
    st.state("gaza", active=True, state="held")
    st.state("nablus", active=True, state="held")
    st.state("hebron", active=True, state="held")

    features = [
        city("telaviv", TEL_AVIV, "Tel Aviv", name="Tel Aviv"),
        city("cairo", CAIRO, "Cairo", name="Cairo"),
        city("amman", AMMAN, "Amman", name="Amman"),
        city("damascus", DAMASCUS, "Damascus", name="Damascus"),
        city("jerusalem", JERUSALEM, "Jerusalem", name="Jerusalem", qid="Q1218"),
        city("bethlehem", BETHLEHEM, "Bethlehem", name="Bethlehem", qid="Q5776"),
        city("hebron", HEBRON, "Hebron", name="Hebron"),
        city("ramallah", RAMALLAH, "Ramallah", name="Ramallah"),
        city("jericho", JERICHO, "Jericho", name="Jericho"),
        city("nablus", NABLUS, "Nablus", name="Nablus"),
        city("jenin", JENIN, "Jenin", name="Jenin"),
        city("gaza", GAZA, "Gaza", name="Gaza"),
        city("khanyunis", KHAN_YUNIS, "Khan Yunis", name="Khan Yunis", qid="Q309348"),
        city("rafah", RAFAH, "Rafah", name="Rafah"),
        city("arish", ARISH, "Arish", name="Arish"),
        city("sharm", SHARM, "Sharm el-Sheikh", name="Sharm el-Sheikh", kind="port"),
        city("quneitra", QUNEITRA, "Quneitra", name="Quneitra"),
        site("abuageila", ABU_AGEILA, "Abu-Ageila (Um-Katef)", "Battle of Abu-Ageila", "Q2887798"),
        site("suezcanal", SUEZ_CANAL, "Suez Canal", "Suez Canal", "Q899"),
        {"id": "mitla", "kind": "pass", "label": "Mitla Pass", "at": list(MITLA), "active": False},
        {"id": "gidi", "kind": "pass", "label": "Gidi Pass", "at": list(GIDI), "active": False},
        {"id": "tiran", "kind": "label", "label": "Straits of Tiran", "at": list(TIRAN), "active": False},
        {"id": "hermon", "kind": "label", "label": "Mount Hermon", "at": list(HERMON), "active": False},
        {"id": "tawfiq", "kind": "label", "label": "Tawfiq", "at": list(TAWFIQ), "active": False, "conjectural": True},
        {"id": "liberty", "kind": "site", "label": "USS Liberty (approx.)", "at": list(LIBERTY), "active": False, "conjectural": True},
        march("sinai-n", "Israeli northern axis in Sinai", chain(TAL1, TAL2, TAL3), side="il"),
        march("sinai-c", "Israeli central axis, Abu-Ageila to Mitla", chain(SHA1, SHA2), side="il"),
        march("wb-route", "Israeli advance in the northern West Bank", chain(WB1, WB2), side="il"),
        march("harel-route", "Harel Brigade to the Jordan River", chain(HAREL), side="il"),
        march("jer-route", "Israeli advance from Jerusalem to Hebron", chain(JER1), side="il"),
        march("golan-route", "Israeli advance on the northern Golan", chain(GOL1, GOL2), side="il"),
        march("golan-s", "Israeli units climb the Golan from the south", chain(GOLS), side="il"),
        region("held-sinai", "extent", "Sinai held by Israel, 1967-1982", SINAI_AREA, side="il"),
        region("held-gaza", "extent", "Gaza Strip held by Israel", GAZA_AREA, side="il"),
        region("held-wb", "extent", "West Bank held by Israel", WB_AREA, side="il"),
        region("held-golan", "extent", "Golan Heights held by Israel", GOLAN_AREA, side="il"),
    ]

    return st.doc(
        schema=3, slug="six-day-war", kind="war",
        entity={"name": "Six-Day War", "wikidata": "Q49077"},
        title="Six-Day War, 1967",
        date_label="5-10 June 1967, and after",
        year=1967,
        period={"start": {"year": 1967, "month": 5}, "end": {"year": 1994, "month": 10}},
        camera={"center": [34.8, 31.2], "zoom": 5.6},
        intro="""The Six-Day War, or 1967 Arab-Israeli war, was fought from 5 to 10 June 1967 between Israel and a coalition of Arab
        states, mainly Egypt, Syria and Jordan, with smaller roles for Iraq and Lebanon. It followed years of border incidents and
        the crisis of May 1967, when Egypt moved troops into Sinai, had a UN force withdrawn and closed the Straits of Tiran to
        Israeli shipping. Israel opened with a surprise strike on Egypt's air force, then fought through Sinai and Gaza, the West
        Bank and East Jerusalem, and the Golan Heights. The map follows the fronts in date order, then the diplomacy and the
        hold on the occupied lands to the Jordan treaty of 1994. Whether it was preventive or aggressive is argued.""",
        outcome="""Israel won and took Sinai, the Gaza Strip, the West Bank with East Jerusalem and the Golan Heights; its hold on
        the territories shaped the region into the twenty-first century.""",
        uncertainty="""Every axis of advance, the retreat lines and the positions of units between named towns are reconstructed from
        the article's text, and the areas shaded as held are hand-drawn outlines or hulls around named towns, not surveyed
        fronts. Qala, Wasit, Tawfiq and the Liberty position are approximate. Casualty figures are ranges from the article:
        Israeli dead 776-983, Egyptian dead or missing 9,800-15,000, Syrian dead 1,000-2,500, Jordanian about 700; Egyptian
        aircraft lost 282-350. Displacement figures differ by source (West Bank and Gaza 280,000-325,000, or 200,000-250,000 from
        the West Bank by Benny Morris; Golan 80,000-130,000), and it is unclear how many were forced out and how many fled. The
        article dates the Abu-Ageila assault to 6 June, the battle's own article to 5 June; it gives Syria's acceptance of the
        ceasefire as 9 June in one place and 10 June in another. Scholars dispute whether the Israeli strike was preventive
        self-defence or aggression, whether the Liberty attack was an error, and how far the 19 June cabinet offer was
        communicated. Israeli and Egyptian sources allege that Israeli troops killed unarmed Egyptian prisoners.""",
        legend=[{"swatch": "#2563eb", "label": "Israeli advance (reconstructed)", "style": "line"},
                {"swatch": "#2563eb", "label": "Area held by Israel (approximate)", "style": "fill"},
                {"swatch": "#dc2626", "label": "Egyptian forces", "style": "dot"},
                {"swatch": "#16a34a", "label": "Jordanian forces", "style": "dot"},
                {"swatch": "#a16207", "label": "Syrian forces", "style": "dot"}],
        sources=[{"title": "Six-Day War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Six-Day_War", "kind": "web"},
                 {"title": "Battle of Abu-Ageila - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Abu-Ageila", "kind": "web"},
                 {"title": "Yom Kippur War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Yom_Kippur_War", "kind": "web"}],
        sides=[{"id": "il", "name": "Israel", "color": "#2563eb", "polity": {"name": ISRAEL[0], "wikidata": ISRAEL[1]}},
               {"id": "eg", "name": "Egypt", "color": "#dc2626", "polity": {"name": EGYPT[0], "wikidata": EGYPT[1]}},
               {"id": "jo", "name": "Jordan", "color": "#16a34a", "polity": {"name": JORDAN[0], "wikidata": JORDAN[1]}},
               {"id": "sy", "name": "Syria", "color": "#a16207", "polity": {"name": SYRIA[0], "wikidata": SYRIA[1]}}],
        units=[{"id": "iaf", "side": "il", "kind": "group", "label": "Israeli Air Force strike waves"},
               {"id": "tal", "side": "il", "kind": "army", "label": "Tal's northern division"},
               {"id": "sharon", "side": "il", "kind": "army", "label": "Sharon's division"},
               {"id": "yoffe", "side": "il", "kind": "army", "label": "Yoffe's division"},
               {"id": "reshef", "side": "il", "kind": "army", "label": "11th Mechanized Brigade"},
               {"id": "jer", "side": "il", "kind": "army", "label": "Jerusalem and Central Command forces"},
               {"id": "wb", "side": "il", "kind": "army", "label": "Northern West Bank forces"},
               {"id": "golan", "side": "il", "kind": "army", "label": "8th Armored Brigade"},
               {"id": "egypt", "side": "eg", "kind": "army", "label": "Egyptian forces in Sinai"},
               {"id": "jordan", "side": "jo", "kind": "army", "label": "Jordanian army"},
               {"id": "syria", "side": "sy", "kind": "army", "label": "Syrian army"}],
        features=features,
    )


def offset_pt(p, dlon, dlat):
    return (p[0] + dlon, p[1] + dlat)
