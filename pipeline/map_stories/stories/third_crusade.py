"""Third Crusade, 1189-1192: map story builder (schema 3, campaign).
Sources: the Wikipedia articles Third Crusade, Battle of Arsuf, Siege of Acre, Battle of Jaffa, Frederick Barbarossa, read via `brief` and `research`.
Anchors: Acre, Jaffa, Arsuf, Tyre, Jerusalem from their P625 (brief/research); other towns from OSM place points.
Reconstructed: every march and sea route (waypoints between named stops), the Anatolian road, the camp positions at Acre,
the Cyprus extent and the Christian coastal strip left by the treaty."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
REGENSBURG = (12.097, 49.020)
VIENNA = (16.373, 48.208)
PRESSBURG = (17.107, 48.144)
ESZTERGOM = (18.740, 47.786)
BELGRADE = (20.446, 44.815)
NIS = (21.896, 43.321)
SOFIA = (23.322, 42.698)
PLOVDIV = (24.750, 42.142)
EDIRNE = (26.559, 41.676)
GALLIPOLI = (26.67, 40.405)
DENIZLI = (29.09, 37.77)
AKSEHIR = (31.420, 38.359)
KONYA = (32.492, 37.873)
SILIFKE = (33.926, 36.378)
ANTIOCH = (36.164, 36.203)
TYRE = (35.200, 33.267)
ACRE = (35.081, 32.927)
ARSUF = (34.807, 32.195)
JAFFA = (34.7516, 32.0544)
ASCALON = (34.565, 31.665)
LATRUN = (34.981, 31.833)
BEIT_NUBA = (35.0325, 31.8533)
JERUSALEM = (35.226, 31.779)
VEZELAY = (3.746, 47.466)
LYON = (4.832, 45.758)
GENOA = (8.934, 44.407)
MARSEILLE = (5.378, 43.296)
MESSINA = (15.554, 38.194)
LIMASSOL = (33.033, 34.685)
DARUM = (34.35, 31.42)  # conjectural: Wikidata/OSM gave no point, Deir el-Balah area

# ── route segments ──
FRED1 = [REGENSBURG, VIENNA, PRESSBURG, ESZTERGOM, BELGRADE]
FRED2 = [BELGRADE, NIS, SOFIA, PLOVDIV]
FRED3 = [PLOVDIV, EDIRNE, GALLIPOLI]
FRED4 = [GALLIPOLI, (27.9, 39.6), DENIZLI, AKSEHIR, KONYA, SILIFKE]
# by land through Cilicia (Tarsus), the Belen pass to Antioch, then down the Syrian and Lebanese coast road
FRED5 = [SILIFKE, (34.895, 36.917), (35.63, 36.96), (35.95, 37.02), (36.22, 36.93), (36.24, 36.75), (36.18, 36.58),
         (36.22, 36.49), ANTIOCH, (35.79, 35.52), (35.93, 35.36), (35.95, 35.18), (35.89, 34.89), (35.98, 34.62),
         (35.84, 34.44), (35.65, 34.12), (35.63, 33.98), (35.50, 33.89), (35.37, 33.56), TYRE, ACRE]
RICH1 = [VEZELAY, LYON, MARSEILLE]
PHIL1 = [VEZELAY, LYON, GENOA]
# the sea lane from Marseille/Genoa to Messina keeps to open water: off Provence, east of Corsica, into the strait from the north
TO_MESSINA = [(14.8, 38.7), (15.68, 38.31), (15.66, 38.25), (15.60, 38.20), MESSINA]
RICH2 = [MARSEILLE, (5.45, 43.12), (6.0, 42.97), (6.3, 42.9), (7.6, 43.5), (9.9, 43.5), (10.9, 42.3), (12.5, 40.0)] + TO_MESSINA
PHIL2 = [GENOA, (9.9, 43.5), (10.9, 42.3), (12.5, 40.0)] + TO_MESSINA
EAST = [MESSINA, (15.55, 37.95), (16.9, 37.0), (21.0, 35.5), (25.0, 34.5), (30.0, 34.0)]
TO_TYRE = EAST + [(34.4, 33.5), (34.9, 33.3)]
TO_LIMASSOL = EAST + [(33.0, 34.4)]
LIM_ACRE = [LIMASSOL, (34.4, 34.0), (34.8, 33.2), (34.9, 33.0)]
COAST = [ACRE, (35.0, 32.8), (34.94, 32.69), (34.89, 32.5), ARSUF, JAFFA]
INLAND = [JAFFA, LATRUN, BEIT_NUBA]

JER = ("Kingdom of Jerusalem", "Q55502")
HRE = ("Holy Roman Empire", "Q12548")
ENG = ("Kingdom of England", "Q179876")
FRA = ("Kingdom of France", "Q70972")
AYY = ("Ayyubid Sultanate", "Q63135869")
BYZ = ("Byzantine Empire", "Q12544")
RUM = ("Sultanate of Rum", "Q975405")
HUN = ("Kingdom of Hungary", "Q1470101")
BARB = ("Frederick Barbarossa", "Q79789")
RICH = ("Richard I of England", "Q42305")
PHIL = ("Philip II of France", "Q34428")
SAL = ("Saladin", "Q8581")
GUY = ("Guy of Lusignan", "Q294192")
CONRAD = ("Conrad of Montferrat", "Q169329")


def build() -> dict:
    st = Story()

    def show(*ids):
        for i in ids:
            st.state(i, active=True)

    # 1 ── Barbarossa leaves Regensburg
    st.step("danube", "The emperor sets out down the Danube", "May-June 1189", """Jerusalem had fallen to Saladin in 1187, and the pope called Latin Europe to arms. Frederick Barbarossa, the Holy Roman Emperor, took the cross at Mainz in 1188 and fixed the muster at Regensburg for the spring of 1189. Most of the army went ahead by land; Frederick himself sailed down the Danube from Regensburg on 11 May. He passed Vienna and camped opposite Pressburg for Pentecost on 28 May, where he issued a code of conduct for the host. King Bela III of Hungary welcomed the crusaders at Esztergom on 4 June and went with them to the Byzantine border at Belgrade; they crossed the Sava on 28 June.""",
            date=when(1189, 5, end=(1189, 6)), camera={"center": [16.0, 46.8], "zoom": 5.2},
            entities=[ent(*HRE, role="the emperor's realm", show=True), ent(*BARB, role="emperor, leader of the German host"),
                      ent(*HUN, role="hosted and escorted the army", show=True), ent(*JER, role="the realm the crusade meant to save")])
    show("regensburg", "esztergom", "belgrade", "jerusalem", "fred-route")
    st.state("fred-route", line=chain(FRED1))
    st.put("frederick", start=list(REGENSBURG), at=list(BELGRADE), move="march", via=FRED1[1:-1])
    conj(st)

    # 2 ── Balkans
    st.step("balkans", "Quarrel with the Byzantines in the Balkans", "July-September 1189", """Beyond Belgrade the crusaders marched for Branicevo and the road to Philippopolis. They found Sofia abandoned, with no Byzantine market, and on 24 August reached Philippopolis, the Byzantine forces having fled. There Frederick learned that Emperor Isaac II Angelos was holding his envoys, who had been stripped of their possessions and mocked in front of an Ayyubid ambassador; Isaac's letter denied him the imperial title and accused him of plotting to put his son on the Byzantine throne. The crusaders turned to plunder and a scorched-earth policy, seized Philippopolis and its stores on 26 August, and stayed in the region, partly occupying Macedonia, until 5 November.""",
            date=when(1189, 7, end=(1189, 9)), camera={"center": [22.5, 43.4], "zoom": 5.6},
            entities=[ent(*BYZ, role="its emperor Isaac II Angelos blocked the crusaders", show=True), ent(*HRE, role="the German host", show=True)])
    show("nis", "plovdiv")
    st.state("fred-route", line=chain(FRED1, FRED2))
    st.put("frederick", at=list(PLOVDIV), move="march", via=FRED2[1:-1])
    conj(st)

    # 3 ── Acre siege begins
    st.step("acre-siege", "Guy of Lusignan besieges Acre", "August 1189", """Saladin had released King Guy of Jerusalem from captivity. Conrad of Montferrat, who had held Tyre against Muslim attack, refused to yield command there, so Guy turned south to Acre, the rich port of the coast. His small army began the siege at the end of August. Saladin's own forces soon arrived in strength and in effect besieged the besiegers, so that the siege lines became a two-sided stalemate that lasted nearly two years, while new crusader contingents trickled in by sea.""",
            date=when(1189, 8, end=(1189, 11)), camera={"center": [35.2, 33.0], "zoom": 8.5},
            entities=[ent(*JER, role="Guy's kingdom, reduced to Tyre and a camp", show=True), ent(*GUY, role="king, laid siege to Acre"),
                      ent(*CONRAD, role="held Tyre"), ent(*SAL, role="relieving army"), ent(*AYY, role="defenders of Acre", show=True),
                      ent("Siege of Acre", "Q815116", role="the siege")])
    show("tyre", "acre", "siege-acre")
    st.put("guy", start=list(TYRE), at=offset(ACRE, east=4000, north=3000), move="march")
    conj(st)
    st.put("saladin", start=offset(ACRE, east=22000, north=-4000), at=offset(ACRE, east=14000, north=-3000), move="march")
    conj(st)

    # 4 ── winter in Thrace
    st.step("thrace", "Winter in Thrace and the road to the Straits", "November 1189 - March 1190", """The German army left Philippopolis on 5 November. Around 22 November a Byzantine force of about 2,000 horse under Manuel Kamytzes set an ambush for its supply train; 5,000 crusader cavalry rode out against his camp at Prousenos, met his men by chance nearby and routed them. Frederick wintered at Adrianople, where he received back the German envoys held in Constantinople and exchanged hostages with Isaac II as a guarantee that the crusaders would not sack local settlements. In March 1190 he left Adrianople for Gallipoli on the Dardanelles to cross into Asia Minor.""",
            date=when(1189, 11, end=(1190, 3)), camera={"center": [25.8, 41.5], "zoom": 6.0},
            entities=[ent(*BYZ, role="Isaac II first resisted, then exchanged hostages", show=True), ent(*HRE, role="the German host", show=True)])
    show("edirne", "gallipoli")
    st.state("fred-route", line=chain(FRED1, FRED2, FRED3))
    st.put("frederick", at=list(GALLIPOLI), move="march", via=[EDIRNE])
    conj(st)

    # 5 ── Anatolia, death of Barbarossa
    st.step("anatolia", "Across Anatolia: Iconium and the Saleph", "March-June 1190", """The Seljuk Sultanate of Rum had promised safe passage, but Turkish horsemen harassed the column constantly. At Philomelion a force of 2,000 crusaders beat a Turkish army reported at 10,000. Needing food and animals, Frederick marched on the Seljuk capital and on 18 May 1190 defeated the Turks at Iconium and sacked the city. On 10 June he drowned in the Saleph: one account says his horse threw him as he crossed, others that he went into the river to bathe or swim. Much of the army went home by sea for the imperial election; his son Frederick of Swabia led about 5,000 men on to Antioch.""",
            date=when(1190, 3, end=(1190, 6)), camera={"center": [31.0, 38.2], "zoom": 5.4},
            entities=[ent(*RUM, role="Seljuk sultanate that harried and lost Iconium", show=True), ent(*HRE, role="the German host", show=True),
                      ent(*BARB, role="drowned in the Saleph, 10 June 1190")])
    show("akshehir", "konya", "silifke")
    st.state("fred-route", line=chain(FRED1, FRED2, FRED3, FRED4))
    st.put("frederick", at=list(SILIFKE), move="march", via=FRED4[1:-1])
    conj(st)
    st.note(SILIFKE, "Barbarossa drowns, 10 Jun 1190", "death")

    # 6 ── Richard and Philip leave
    st.step("vezelay", "Richard and Philip set out together", "July 1190", """Henry II of England died on 6 July 1189; Richard I succeeded him and at once began raising money for the crusade. A year later he met Philip II of France at Vezelay, and the two kings set out together on 4 July 1190 as far as Lyon, where they parted after agreeing to meet in Sicily. Richard, with a retinue said to number 800, went on to Marseille to meet the fleet that had left Dartmouth in April; Philip made for Genoa, whose ships he had hired to carry his army of 650 knights and 1,300 squires to the Holy Land.""",
            date=when(1190, 7, end=(1190, 8)), camera={"center": [6.5, 45.0], "zoom": 5.4},
            entities=[ent(*ENG, role="Richard's realm", show=True), ent(*FRA, role="Philip's realm", show=True), ent(*RICH, role="king of England"),
                      ent(*PHIL, role="king of France"), ent("Republic of Genoa", "Q174306", role="supplied Philip's transport fleet")])
    show("vezelay", "marseille", "genoa", "rich-route", "phil-route")
    st.state("rich-route", line=chain(RICH1))
    st.state("phil-route", line=chain(PHIL1))
    st.hide("frederick")
    st.put("richard-army", start=list(VEZELAY), at=list(MARSEILLE), move="march", via=RICH1[1:-1])
    conj(st)
    st.put("philip-army", start=list(VEZELAY), at=list(GENOA), move="march", via=PHIL1[1:-1])
    conj(st)

    # 7 ── Messina
    st.step("messina", "Winter quarters at Messina", "September-October 1190", """The English fleet reached Marseille on 22 August, after Richard had already left, and sailed on to Messina, arriving on 14 September. Richard, who had hired ships and visited several Italian ports, arrived there on 23 September. Tancred, the new king of Sicily, was holding Richard's sister Joan, widow of William II. On 4 October Richard stormed Messina and Joan was released. The two kings also fell out over Richard's decision to marry Berengaria of Navarre, breaking his long betrothal to Philip's half-sister Alys. Both armies wintered in Sicily.""",
            date=when(1190, 9, end=(1190, 10)), camera={"center": [13.0, 40.5], "zoom": 5.0},
            entities=[ent(*ENG, role="Richard's realm", show=True), ent(*FRA, role="Philip's realm", show=True), ent(*RICH, role="seized Messina"),
                      ent(*PHIL, role="wintered in Sicily")])
    show("messina")
    st.state("rich-route", line=chain(RICH1, RICH2))
    st.state("phil-route", line=chain(PHIL1, PHIL2))
    st.hide("richard-army")
    st.hide("philip-army")
    st.put("richard-fleet", start=list(MARSEILLE), at=list(MESSINA), move="sail", via=RICH2[1:-1])
    conj(st)
    st.put("philip-fleet", start=list(GENOA), at=offset(MESSINA, east=-9000, north=4000), move="sail", via=PHIL2[1:-1])
    conj(st)

    # 8 ── the remnant reaches Acre
    st.step("winter-acre", "The remnant of the Germans and the camp fever", "October 1190 - March 1191", """Duke Frederick of Swabia led what was left of his father's army to Antioch, where fever thinned it further. The emperor's flesh was buried in the church of St Peter there, and his bones were carried on. Conrad of Montferrat then led the survivors by way of Tyre to Acre, where they joined the besiegers at the beginning of October. Food was short, the water fouled, and dysentery and fever spread through the camp. They claimed Queen Sibylla in 1190, then in winter Duke Frederick, Patriarch Heraclius and Theobald of Blois. Conrad married Isabella, Sibylla's half-sister, and claimed Jerusalem's crown through her.""",
            date=when(1190, 10, end=(1191, 3)), camera={"center": [35.8, 34.2], "zoom": 6.4},
            entities=[ent(*HRE, role="the remnant of the German host", show=True), ent(*JER, role="Guy and Conrad contested the crown", show=True),
             ent(*CONRAD, role="led the Germans to Acre and married Isabella"), ent("Principality of Antioch", "Q235030", role="where the emperor's flesh was buried", show=True)])
    show("antioch")
    st.state("fred-route", line=chain(FRED1, FRED2, FRED3, FRED4, FRED5))
    st.put("frederick", start=list(SILIFKE), at=offset(ACRE, east=2500, north=7000), move="march", via=FRED5[1:-1])
    conj(st)

    # 9 ── spring 1191: the kings move east
    st.step("cyprus", "Philip sails for Tyre; Richard takes Cyprus", "March-June 1191", """Philip left Sicily on 30 March 1191 and reached Tyre in April, joining the siege of Acre on 20 April. Richard sailed on 10 April with 180 ships and 39 galleys, but a storm scattered them and drove one vessel carrying Joan and Berengaria ashore in Cyprus. Its ruler Isaac Komnenos seized the treasure aboard. Richard entered Limassol on 6 May, married Berengaria there, and when Isaac broke his word he conquered the island within days. Holding Cyprus helped the crusader states survive, and in 1192 Richard sold the island to Guy of Lusignan.""",
            date=when(1191, 3, end=(1191, 6)), camera={"center": [25.5, 35.8], "zoom": 4.4},
            entities=[ent(*RICH, role="conqueror of Cyprus"), ent(*PHIL, role="reached Acre on 20 April"), ent(*ENG, role="Richard's realm", show=True),
                      ent(*FRA, role="Philip's realm", show=True), ent("Cyprus (theme)", "Q2333703", role="Isaac Komnenos's island, seized by Richard", show=True),
                      ent("Conquest of Cyprus by Richard I", "Q126723792", role="the conquest")])
    show("limassol", "rich-route2", "phil-route2")
    st.state("phil-route2", line=chain(TO_TYRE))
    st.state("rich-route2", line=chain(TO_LIMASSOL))
    st.state("cyprus-taken", active=True)
    st.hide("frederick")
    st.hide("philip-fleet")
    st.put("philip-fleet", start=offset(MESSINA, east=-9000, north=4000), at=offset(ACRE, east=-2500, north=6000), move="sail", via=TO_TYRE[1:] + [TYRE])
    conj(st)
    st.put("richard-fleet", at=list(LIMASSOL), move="sail", via=TO_LIMASSOL[1:-1])
    conj(st)

    # 10 ── Acre falls
    st.step("acre-falls", "Richard arrives and Acre surrenders", "June-July 1191", """Richard reached Acre on 8 June 1191 and set the siege engines to work. After a month of assault the city capitulated on 12 July. Richard, Philip and Leopold of Austria then quarrelled over the spoils, and Richard threw down the German banner from the walls. The kings also split over the crown of Jerusalem, Richard backing Guy and Philip with Leopold backing Conrad; the compromise let Guy rule for life with Conrad to follow. Saladin took no personal part in the negotiations but accepted the surrender, and the garrison was taken into captivity.""",
            date=when(1191, 6, end=(1191, 7)), camera={"center": [35.2, 32.95], "zoom": 8.8},
            entities=[ent("Siege of Acre", "Q815116", role="the siege ended"), ent(*RICH, role="supervised the final assault"), ent(*PHIL, role="shared the victory"),
                      ent(*JER, role="took back its chief port", show=True), ent(*AYY, role="lost the garrison and Acre", show=True),
                      ent(*SAL, role="could not relieve the city"), ent(*GUY, role="kept the crown for life")])
    st.state("acre", state="captured", by="j")
    st.hide("richard-fleet")
    st.put("richard-army", start=list(ACRE), at=offset(ACRE, east=7000, north=-6000), move="march")
    st.put("philip-army", start=list(ACRE), at=offset(ACRE, east=6000, north=-1500), move="march")
    st.hide("philip-fleet")

    # 11 ── massacre, Arsuf
    st.step("arsuf", "The coast road to Jaffa and the battle of Arsuf", "August-September 1191", """Saladin was negotiating the release of the captured Acre garrison, but on 20 August Richard, judging that he had delayed too long, had 2,700 Muslim prisoners killed in full view of Saladin's army, and Saladin answered by killing his Christian captives. That summer Philip and Leopold went home, Philip leaving 7,000 French crusaders and 5,000 silver marks to pay them. Richard marched south along the coast towards Jaffa. On 7 September Saladin attacked his column at Arsuf; Richard held formation until the Hospitallers broke ranks to charge, then ordered a general counterattack, which routed the Muslim army, though it was not destroyed.""",
            date=when(1191, 8, end=(1191, 9)), camera={"center": [35.0, 32.5], "zoom": 8.0},
            entities=[ent("Battle of Arsuf", "Q940026", role="Richard's victory on the road to Jaffa"), ent(*RICH, role="commanded the army on the march"),
                      ent(*SAL, role="attacked the column"), ent("Knights Hospitaller", "Q187549", role="their charge triggered the counterattack"),
                      ent(*AYY, role="defeated but not destroyed", show=True), ent(*ENG, role="Richard's realm", show=True)])
    show("jaffa", "rich-route3", "battle-arsuf")
    st.state("rich-route3", line=chain(COAST))
    st.hide("philip-army")
    st.hide("guy")
    st.put("richard-army", at=list(JAFFA), move="march", via=COAST[1:-1])
    conj(st)
    st.put("saladin", at=offset(ARSUF, east=9000, north=0), move="march", via=[offset(ACRE, east=15000, north=-30000)])
    conj(st)

    # 12 ── toward Jerusalem
    st.step("jerusalem-road", "Two advances on Jerusalem", "November 1191 - June 1192", """From Jaffa the army advanced inland in November 1191. Saladin disbanded most of his army on 12 December, and the crusaders spent Christmas at Latrun and reached Beit Nuba, twelve miles from Jerusalem, before cold rain and fear of being trapped made them turn back to the coast. Over the winter they refortified Ascalon, which Saladin had razed. In April 1192 the nobles elected Conrad of Montferrat king, but before he could be crowned two Assassins stabbed him to death in Tyre; Henry of Champagne married Isabella. Darum fell on 22 May, and in June the army came within sight of Jerusalem before a split between Richard and the French leader, the Duke of Burgundy, forced a second retreat.""",
            date=when(1191, 11, end=(1192, 6)), camera={"center": [35.1, 32.0], "zoom": 8.2},
            entities=[ent("Jerusalem", "Q1218", role="the goal the army twice approached"), ent(*RICH, role="led both advances"), ent(*SAL, role="held Jerusalem with a reduced army"),
                      ent(*CONRAD, role="elected king, then murdered in Tyre"), ent("Order of Assassins", "Q187715", role="blamed for Conrad's murder"),
                      ent(*AYY, role="held Jerusalem", show=True), ent(*JER, role="its crown settled on Conrad, then Henry of Champagne", show=True)])
    show("ascalon", "jerusalem", "inland-route")
    st.state("inland-route", line=chain(INLAND))
    st.put("richard-army", at=list(BEIT_NUBA), move="advance", via=INLAND[1:-1])
    conj(st)
    st.put("saladin", at=offset(JERUSALEM, east=-2500, north=2500), move="retreat")
    conj(st)
    st.note(TYRE, "Conrad stabbed by Assassins, Apr 1192", "death")

    # 13 ── Jaffa
    st.step("jaffa", "Saladin takes Jaffa; Richard retakes it from the sea", "July-August 1192", """In July 1192 Saladin's army suddenly attacked and captured Jaffa, though its citadel held out, and his men, angered by the Acre massacre, got out of hand. Richard, who had meant to sail home, instead hurried south by sea with little more than 2,000 men and stormed the town from his ships, freeing the captured garrison. Saladin's larger army counterattacked at dawn and was met by a hedge of spears and crossbowmen, losing about 700 men. The struggle for Jaffa ran from late July into August and ended in a clear defeat for Saladin that strengthened the crusader coast.""",
            date=when(1192, 7, end=(1192, 8)), camera={"center": [34.95, 32.1], "zoom": 9.0},
            entities=[ent("Battle of Jaffa", "Q2008448", role="Saladin's failed attempt to hold Jaffa"), ent(*RICH, role="relieved the city from the sea"),
                      ent(*SAL, role="took Jaffa, then lost it"), ent(*AYY, role="beaten before the town", show=True), ent(*JER, role="regained its port", show=True)])
    show("battle-jaffa")
    st.state("jaffa", state="held", by="j")
    st.put("richard-army", at=offset(ACRE, east=6000, north=-4000), move="retreat", via=[JAFFA])
    conj(st)
    st.put("richard-fleet", start=list(ACRE), at=offset(JAFFA, east=-5000, north=1000), move="sail", via=[(34.80, 32.5)])
    conj(st)
    st.put("saladin", at=offset(JAFFA, east=6000, north=2000), move="attack", via=[(35.0, 31.95)])
    conj(st)

    # 14 ── treaty
    st.step("treaty", "The treaty of Ramla and Richard's departure", "September-October 1192", """Defeated at Jaffa, Saladin agreed terms. On 2 September 1192 Saladin and Richard concluded a three-year truce: Jerusalem stayed in Muslim hands, but unarmed Christian pilgrims and traders could visit the city. The crusaders kept a narrow coastal strip from Tyre to Jaffa, shared Ramla and Lydda, and regained parts of Galilee; Ascalon was to be demolished and returned to Saladin. Richard left the Holy Land on 9 October 1192. The crusade had saved the Latin states from collapse without recovering their holiest city.""",
            date=when(1192, 9, end=(1192, 10)), camera={"center": [35.1, 32.6], "zoom": 7.6},
            entities=[ent(*JER, role="its coast survived", show=True), ent(*AYY, role="kept Jerusalem", show=True), ent(*RICH, role="sailed home on 9 October"),
                      ent(*SAL, role="agreed the truce"), ent("Kingdom of Cyprus", "Q213638", role="Cyprus passed to Guy, later a kingdom")])
    st.state("strip", active=True)
    st.put("richard-fleet", at=offset(ACRE, east=-30000, north=5000), move="sail", start=offset(JAFFA, east=-5000, north=1000), via=[(34.6, 32.5)])
    conj(st)

    features = [
        city("jerusalem", JERUSALEM, "Jerusalem", name="Jerusalem", qid="Q1218", kind="city"),
        city("acre", ACRE, "Acre", name="Acre", qid="Q126084", kind="port"),
        city("tyre", TYRE, "Tyre", name="Tyre", qid="Q82070", kind="port"),
        city("jaffa", JAFFA, "Jaffa", name="Jaffa", qid="Q180294", kind="port"),
        city("ascalon", ASCALON, "Ascalon", name="Ascalon", kind="port"),
        city("antioch", ANTIOCH, "Antioch", name="Antioch", kind="city"),
        city("limassol", LIMASSOL, "Limassol", name="Limassol", qid="Q185632", kind="port"),
        city("messina", MESSINA, "Messina", name="Messina", kind="port"),
        city("marseille", MARSEILLE, "Marseille", name="Marseille", kind="port"),
        city("genoa", GENOA, "Genoa", name="Genoa", qid="Q1449", kind="port"),
        city("vezelay", VEZELAY, "Vezelay", name="Vezelay", kind="town"),
        city("regensburg", REGENSBURG, "Regensburg", name="Regensburg", kind="city"),
        city("esztergom", ESZTERGOM, "Esztergom", name="Esztergom", kind="city"),
        city("belgrade", BELGRADE, "Belgrade", name="Belgrade", kind="city"),
        city("nis", NIS, "Nis", name="Nis", kind="city"),
        city("plovdiv", PLOVDIV, "Philippopolis", name="Plovdiv", kind="city"),
        city("edirne", EDIRNE, "Adrianople", name="Edirne", kind="city"),
        city("gallipoli", GALLIPOLI, "Gallipoli", name="Gallipoli", kind="port"),
        city("akshehir", AKSEHIR, "Philomelion", name="Aksehir", kind="town"),
        city("konya", KONYA, "Iconium", name="Konya", kind="city"),
        city("silifke", SILIFKE, "Saleph river", name="Silifke", kind="town"),
        site("siege-acre", offset(ACRE, east=3000, north=1500), "Siege of Acre, 1189-91", "Siege of Acre", "Q815116"),
        site("battle-arsuf", (34.80694, 32.19444), "Battle of Arsuf, 1191", "Battle of Arsuf", "Q940026"),
        site("battle-jaffa", (34.75164, 32.05441), "Battle of Jaffa, 1192", "Battle of Jaffa", "Q2008448"),
        march("fred-route", "Barbarossa's march, 1189-90", chain(FRED1, FRED2, FRED3, FRED4, FRED5), route_kind="campaign"),
        march("rich-route", "Richard to Marseille and Messina, 1190", chain(RICH1, RICH2), route_kind="voyage"),
        march("phil-route", "Philip to Genoa and Messina, 1190", chain(PHIL1, PHIL2), route_kind="voyage"),
        march("rich-route2", "Richard's passage to Cyprus, 1191", sea_chain(TO_LIMASSOL), route_kind="voyage"),
        march("phil-route2", "Philip's passage to Tyre, 1191", sea_chain(TO_TYRE), route_kind="voyage"),
        march("rich-route3", "Richard's march from Acre to Jaffa, 1191", chain(COAST), route_kind="campaign"),
        march("inland-route", "Advance on Jerusalem, 1191-92", chain(INLAND), route_kind="campaign"),
        region("cyprus-taken", "extent", "Cyprus taken by Richard, 1191",
               hull((32.45, 34.85), (32.95, 35.35), (34.55, 35.65), (34.05, 34.95), (33.0, 34.65), km=2), side="e"),
        region("strip", "extent", "Christian coast after the treaty, 1192",
               hull((35.20, 33.29), (35.10, 33.00), (35.07, 32.92), (34.99, 32.81), (34.95, 32.69), (34.89, 32.50), (34.81, 32.19),
                    (34.75, 32.05), (34.90, 32.02), (35.08, 32.55), (35.25, 32.95), (35.35, 33.29), km=2), side="j"),
    ]
    return st.doc(
        schema=3, slug="third-crusade", kind="campaign",
        entity={"name": "Third Crusade", "wikidata": "Q51655"},
        title="The Third Crusade, 1189-1192", date_label="1189-1192", year=1189,
        period={"start": {"year": 1189, "month": 5}, "end": {"year": 1192, "month": 10}},
        camera={"center": [22.0, 40.0], "zoom": 3.6},
        intro="""The Third Crusade, also called the Kings' Crusade, answered Saladin's capture of Jerusalem in 1187. Three monarchs took the cross: the Holy Roman Emperor Frederick Barbarossa, who marched overland through Hungary, the Byzantine Balkans and Anatolia; Philip II of France; and Richard I of England, both of whom sailed by way of Sicily. Barbarossa drowned in 1190 and most of his army went home. Philip and Richard joined the long siege of Acre and took the city in July 1191. Philip then went home, while Richard won at Arsuf, twice advanced on Jerusalem, coming within sight of it the second time, and in 1192 made a truce with Saladin. This map follows each king's road east, the German remnant to Acre, and Richard's war on the coast down to Jaffa.""",
        outcome="Jerusalem stayed Muslim, but the crusaders kept Acre and a coastal strip from Tyre to Jaffa, took Cyprus, and agreed a three-year truce with pilgrim access.",
        uncertainty="""All marches and sea lanes are reconstructed from named stops: Barbarossa's Balkan and Anatolian road (the route between Gallipoli and Konya especially), the German remnant's road from the Saleph through Antioch to Acre, the Marseille and Genoa to Messina lanes, the passages to Cyprus and Tyre, and the coastal and inland marches in Palestine. Unit positions around Acre and Jaffa are approximate, and the Cyprus extent and the post-treaty coastal strip are drawn as rough regions. Richard is drawn sailing from Acre to relieve Jaffa; the sources say only that he hurried south by sea. The Dartmouth fleet's voyage is told but not drawn. Chroniclers put Frederick's army at anywhere from 10,000 to 600,000 men, and estimates of the dead at Acre vary widely. Accounts of Frederick's drowning conflict: thrown from his horse while crossing, or drowned while bathing or swimming. The sources date Philip's arrival at Acre to 20 April and to May, and his departure to 31 July and to August; Saladin's dawn attack at Jaffa is dated 5 August in one account and 8 August in another. Richard was suspected of being behind Conrad's murder.""",
        legend=[{"swatch": "#475569", "label": "Barbarossa's march (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Richard (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Philip (reconstructed)", "style": "line"},
                {"swatch": "#facc15", "label": "Land held by the crusaders", "style": "fill"}],
        sources=[{"title": "Third Crusade - Wikipedia", "url": "https://en.wikipedia.org/wiki/Third_Crusade", "kind": "web"},
                 {"title": "Battle of Arsuf - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Arsuf", "kind": "web"},
                 {"title": "Siege of Acre (1189-1191) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Acre_(1189%E2%80%931191)", "kind": "web"},
                 {"title": "Battle of Jaffa (1192) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Jaffa_(1192)", "kind": "web"},
                 {"title": "Frederick Barbarossa - Wikipedia", "url": "https://en.wikipedia.org/wiki/Frederick_Barbarossa", "kind": "web"}],
        sides=[{"id": "g", "name": "German crusaders", "color": "#475569", "polity": {"name": HRE[0], "wikidata": HRE[1]}},
               {"id": "e", "name": "English crusaders", "color": "#b91c1c", "polity": {"name": ENG[0], "wikidata": ENG[1]}},
               {"id": "f", "name": "French crusaders", "color": "#1d4ed8", "polity": {"name": FRA[0], "wikidata": FRA[1]}},
               {"id": "j", "name": "Kingdom of Jerusalem", "color": "#a16207", "polity": {"name": JER[0], "wikidata": JER[1]}},
               {"id": "a", "name": "Ayyubids", "color": "#15803d", "polity": {"name": AYY[0], "wikidata": AYY[1]}}],
        units=[{"id": "frederick", "side": "g", "kind": "army", "label": "Barbarossa's army"},
               {"id": "richard-army", "side": "e", "kind": "army", "label": "Richard's army"},
               {"id": "richard-fleet", "side": "e", "kind": "fleet", "label": "Richard's fleet"},
               {"id": "philip-army", "side": "f", "kind": "army", "label": "Philip's army"},
               {"id": "philip-fleet", "side": "f", "kind": "fleet", "label": "Philip's Genoese fleet"},
               {"id": "guy", "side": "j", "kind": "army", "label": "Guy of Lusignan's host"},
               {"id": "saladin", "side": "a", "kind": "army", "label": "Saladin's army"}],
        features=features,
    )
