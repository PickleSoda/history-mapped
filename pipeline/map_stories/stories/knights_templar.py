"""Knights Templar, 1119-1314 — map story builder (schema 3, campaign).
Sources: the Wikipedia articles Knights Templar, Siege of Acre (1291), Fall of Ruad, Council of Vienne,
Battle of Hattin, Battle of Montgisard, Siege of Damascus (1148), Military Order of Christ, read through `brief` and `research`.
Anchors: cities and battle sites from their P625 (Jerusalem, Acre, Troyes, Paris, Limassol, Tomar, Arwad, Tartus,
Gaza, Vienne, Chinon, Bagras, Hattin, Montgisard, Damascus); Atlit and Tortosa (Spain) from OSM place points.
Reconstructed: the Second Crusade march, de Molay's journey to France, the sea move to Cyprus, the France arrest area,
and where each unit stands in a step.

SUPPORT:
founding: Knights Templar > Rise
troyes: Knights Templar > Rise
bagras: Knights Templar > War; Knights Templar > Rise
iberia: Knights Templar > Rise; Knights Templar > War
second-crusade: Knights Templar > War; Siege of Damascus (1148) > Second Crusade
damascus: Knights Templar > War; Siege of Damascus (1148) > lead; Siege of Damascus (1148) > Council of Acre
gaza: Knights Templar > War; Knights Templar > Rise
montgisard: Knights Templar > Rise; Battle of Montgisard > lead; Battle of Montgisard > Opposing forces
hattin: Knights Templar > Decline; Battle of Hattin > lead; Battle of Hattin > Siege of Tiberias
acre: Siege of Acre (1291) > Siege begins; Siege of Acre (1291) > Storming the city; Siege of Acre (1291) > Acre falls; Knights Templar > Decline
cyprus: Knights Templar > Decline; Fall of Ruad > lead; Fall of Ruad > Siege
summons: Knights Templar > Arrests, charges and dissolution; Council of Vienne > Background
arrests: Knights Templar > Arrests, charges and dissolution; Council of Vienne > Knights Templar
chinon: Knights Templar > Chinon Parchment; Knights Templar > Arrests, charges and dissolution
vienne: Knights Templar > Arrests, charges and dissolution; Council of Vienne > Knights Templar; Council of Vienne > Aftermath
pyre: Knights Templar > Arrests, charges and dissolution; Knights Templar > Order of Christ; Military Order of Christ > lead
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
JERUSALEM = (35.234, 31.777)      # P625
TEMPLE_MOUNT = (35.235, 31.778)   # Solomon's Temple P625
TROYES = (4.078, 48.299)          # P625
BAGRAS = (36.225, 36.427)         # P625
ANTIOCH = (36.182, 36.205)        # P625
PARIS = (2.352, 48.857)           # Paris, city centre
TOMAR = (-8.417, 39.600)          # P625
CORIA = (-6.537, 39.983)          # OSM place point
TORTOSA_ES = (0.521, 40.811)      # OSM place point
DAMASCUS = (36.298, 33.512)       # Siege of Damascus P625
GAZA = (34.460, 31.508)           # P625
MONTGISARD = (34.92, 31.86)       # Battle of Montgisard P625 (approximate)
HATTIN = (35.460, 32.798)         # Battle of Hattin P625
ACRE = (35.084, 32.926)           # P625
ATLIT = (34.942, 32.691)          # OSM place point
TARTUS = (35.883, 34.883)         # P625
ARWAD = (35.858, 34.856)          # P625
LIMASSOL = (33.044, 34.675)       # P625
VIENNE = (4.875, 45.526)          # P625
CHINON = (0.243, 47.167)          # P625
MARSEILLE = (5.378, 43.296)       # OSM
ATTALIA = (30.696, 36.908)        # DB Attalia point (Adalia)
TIBERIAS = (35.525, 32.790)       # DB point
BANIAS = (35.694, 33.247)         # DB point
TRIPOLI_LB = (35.80, 34.45)       # Tripoli (Lebanon) harbour, near the DB point (35.834, 34.437)

# Second Crusade march (conjectural): France, the Danube, the Balkans, Constantinople, then the French army's road
# named in Siege of Damascus (1148) > Second Crusade: Lopadium, Pergamon, Smyrna, Ephesus, the Maeander valley, Adalia
MARCH_1147 = [PARIS, (7.75, 48.58), (12.1, 49.0), (16.37, 48.2), (19.04, 47.5), (20.46, 44.8), (23.3, 42.7),
              (26.55, 41.68), (28.98, 41.01), (29.03, 40.99), (29.92, 40.77), (29.72, 40.43), (28.43, 40.17),
              (27.183, 39.117), (27.143, 38.419), (27.339, 37.941), (29.108, 37.836), ATTALIA,
              # from Adalia, the overland road Louis sent his other knights by (he sailed): Cilicia to Antioch
              (32.0, 36.544), (33.3, 36.7), (34.6, 36.95), (35.325, 36.986), (36.1, 37.0), (36.2, 36.7), ANTIOCH]
# 1148: down the coast to Acre (council of 24 June), assembled at Tiberias, by way of Banias, approach from the
# south, shift west (Siege of Damascus (1148) > lead, Council of Acre)
TO_DAMASCUS = [ANTIOCH, (35.778, 35.52), TARTUS, TRIPOLI_LB, (35.513, 33.887), (35.37, 33.563), (35.196, 33.271), ACRE,
               TIBERIAS, BANIAS, (36.25, 33.40), (36.2, 33.5)]
ACRE_LIMASSOL = [ACRE, (34.2, 33.6), (33.5, 34.35), LIMASSOL]
MOLAY_SEA = [LIMASSOL, (30.0, 34.3), (25.0, 34.4), (20.0, 36.2), (15.0, 36.2), (11.5, 37.6), (8.5, 38.2),
             (6.5, 40.5), MARSEILLE]

FRANCE = ("Kingdom of France", "Q70972")
JERUS = ("Kingdom of Jerusalem", "Q55502")
ARAGON = ("Crown of Aragon", "Q204920")
PORTUGAL = ("Kingdom of Portugal", "Q45670")
MAMLUK = ("Mamluk Sultanate", "Q282428")
AYYUBID = ("Ayyubid dynasty", "Q180114")
CYPRUS = ("Kingdom of Cyprus", "Q213638")
ANTIOCH_P = ("Principality of Antioch", "Q235030")


def build() -> dict:
    st = Story()

    st.step("founding", "A band of knights on the Temple Mount", "1119–1120",
            """A French knight, Hugues de Payens, asked King Baldwin II of Jerusalem and Patriarch Warmund for leave to found a monastic
            order that would guard pilgrims on the road from the coast at Jaffa to Jerusalem, where bandits preyed on them. The king and
            patriarch agreed, probably at the Council of Nablus in January 1120, and the king gave the new order a wing of his palace on
            the Temple Mount, in the captured Al-Aqsa Mosque. The group was about nine knights, among them Godfrey de Saint-Omer and
            André de Montbard. They lived on gifts, and their emblem of two knights on one horse stressed their poverty.""",
            date=when(1119, end=(1120, 1)), camera={"center": [35.3, 32.0], "zoom": 6.0},
            entities=[ent(*JERUS, role="the realm that housed them", show=True),
                      ent("Hugues de Payens", "Q297576", role="founder and first master"),
                      ent("André de Montbard", "Q371366", role="founding knight"),
                      ent("Knights Templar", "Q41300", role="the order")])
    st.state("jerusalem", active=True)
    st.state("temple-mount", active=True, state="founded")
    st.put("tmpl-levant", at=list(TEMPLE_MOUNT))

    st.step("troyes", "Bernard's blessing and papal privileges", "1129–1139",
            """The order's rise came through Bernard of Clairvaux, a nephew of the founding knight André de Montbard. He wrote In Praise of
            the New Knighthood, and at the Council of Troyes in 1129 he led a group of churchmen who approved the order on behalf of the
            Church. Gifts of money, land and sons of noble families followed. In 1135 Pope Innocent II made the first papal money gift,
            and in 1139 his bull Omne Datum Optimum freed the Templars from local law and taxes and from every authority but the pope's.
            It let them pass freely through all borders; later, still not subject to local government, the order was everywhere
            a "state within a state".""",
            date=when(1129, end=(1139,)), camera={"center": [10.0, 45.0], "zoom": 3.8},
            entities=[ent(*FRANCE, role="homeland of Hugues de Payens and Bernard", show=True),
                      ent("Bernard of Clairvaux", "Q188411", role="sponsor of the order"),
                      ent("Knights Templar", "Q41300", role="the order")])
    st.state("troyes", active=True, state="founded")
    st.hide("tmpl-levant")

    st.step("bagras", "The northern frontier at Bagras", "c. 1131–1138",
            """The Templars soon did more than escort pilgrims. Their first castle, Bagras in the Amanus Mountains on the border of Antioch
            and Cilician Armenia, may have been theirs as early as 1131 and certainly by 1137, together with Darbsak and Roche de Roissel.
            Templar knights went with Byzantine emperor John II Komnenos and troops from the Crusader states on his Syrian campaign of
            1137–1138, including the sieges of Aleppo and Shaizar. The first battle recorded for the order was at Teqoa south of
            Jerusalem in 1138, under Master Robert de Craon: the Templars retook the town, then lost it again.""",
            date=when(1137, end=(1138,)), camera={"center": [35.8, 34.5], "zoom": 5.4},
            entities=[ent(*ANTIOCH_P, role="host of Bagras", show=True),
                      ent("Robert de Craon", "Q357306", role="second master"),
                      ent("John II Komnenos", "Q41628", role="Byzantine emperor")])
    st.state("bagras", active=True, state="held")
    st.state("antioch", active=True)
    st.put("tmpl-antioch", at=list(BAGRAS))

    st.step("iberia", "Fighting in Iberia", "1143–1190",
            """From 1143 the Templars also took part in the Reconquista, first at the request of the count of Barcelona. In the autumn of
            1148 returning Templars joined the siege of Tortosa in Spain, and the order received one fifth of the city. Recruited jointly
            with the Hospitallers, they obtained major strongholds in Castile and León such as Calatrava la Vieja and Coria, though the
            Almohad offensive exposed their vulnerability along the border. In Aragon they absorbed the Order of Mountjoy; in Portugal they held castles along the Tagus,
            among them Tomar, which the Almohads besieged without success in 1190. A third of their revenue still went east.""",
            date=when(1143, end=(1190,)), camera={"center": [-3.0, 40.0], "zoom": 4.8},
            entities=[ent(*ARAGON, role="frontier kingdom", show=True),
                      ent(*PORTUGAL, role="home of Tomar", show=True),
                      ent("Knights Templar", "Q41300", role="the order")])
    st.state("tomar", active=True, state="held")
    st.state("tortosa-es", active=True)
    st.state("coria", active=True)
    st.hide("tmpl-antioch")
    st.put("tmpl-iberia", at=list(TOMAR))

    st.step("second-crusade", "To the Holy Land with Louis VII", "1147–1148",
            """In 1147 a force of French, Spanish and English Templars left France to join the Second Crusade under King Louis VII. At a
            meeting in Paris on 27 April 1147 Pope Eugenius III allowed them to wear the red cross on their uniforms. Everard des Barres,
            the Templar provincial master in France, led them and was one of the ambassadors Louis sent to arrange passage through the
            Byzantine Empire. After Constantinople the French took a less direct road through Pergamon, Smyrna and Ephesus, then up
            the Maeander valley to the port of Adalia, and on this dangerous journey through Anatolia the Templars gave the army
            protection against Turkish raids.""",
            date=when(1147, 4, end=(1148,)), camera={"center": [18.0, 43.0], "zoom": 3.4},
            entities=[ent(*FRANCE, role="the crusading king's realm", show=True),
                      ent("Knights Templar", "Q41300", role="the order")])
    st.state("route-1147", active=True, line=chain(MARCH_1147))
    st.state("paris", active=True)
    st.put("tmpl-france", start=list(PARIS), at=list(ANTIOCH), move="march", via=MARCH_1147[1:-1])
    conj(st)

    st.step("damascus", "The failed siege of Damascus", "July 1148",
            """Once the Crusaders had arrived, King Louis VII, Conrad III of Germany and Baldwin III of Jerusalem decided to take Damascus,
            and the heads of the Templars and Hospitallers sat in the council near Acre on 24 June that confirmed the choice. In July the
            armies assembled at Tiberias and marched on Damascus by way of Banias. Their siege, from 24 to 28 July 1148, failed and ended
            with the defeat of the Christian army. Everard des Barres was one of the few leaders there whose reputation was not damaged
            by it, and he became grand master in 1149 when Robert de Craon died.""",
            date=when(1148, 7, end=(1148, 7)), camera={"center": [36.0, 34.3], "zoom": 5.2},
            entities=[ent("Baldwin III of Jerusalem", "Q146465", role="king of Jerusalem"),
                      ent(*JERUS, role="Crusader kingdom", show=True),
                      ent("Siege of Damascus", "Q382967", role="the failed siege")])
    st.hide("tmpl-iberia")
    st.state("route-1147", line=chain(MARCH_1147, TO_DAMASCUS))
    st.state("damascus", active=True, state="contested")
    st.put("tmpl-france", at=list(TO_DAMASCUS[-1]), move="march", via=TO_DAMASCUS[1:-1])
    conj(st)

    st.step("gaza", "Castles on the southern road", "1149–1154",
            """In June 1149 Nur ad-Din defeated the Crusaders at Inab and Prince Raymond of Antioch was killed. King Baldwin III brought
            reinforcements north, among them 120 Templar knights and 1,000 sergeants and squires. In the winter of 1149–1150 Baldwin
            oversaw the rebuilding of the fortress at Gaza, which was given to the Templars as their first major castle, and they went on
            operating from it after the fall of Ascalon in 1153. In June 1154 they attacked the Egyptian vizier Abbas, who was fleeing Cairo for Damascus, and killed him; they captured his son and later sent
            him back to the Fatimids. From 1150 the order also issued letters of credit to pilgrims, an early form of banking.""",
            date=when(1149, 6, end=(1154, 6)), camera={"center": [35.0, 32.5], "zoom": 6.0},
            entities=[ent("Baldwin III of Jerusalem", "Q146465", role="king who rebuilt Gaza"),
                      ent(*JERUS, role="realm", show=True),
                      ent("Knights Templar", "Q41300", role="garrison of Gaza")])
    st.state("gaza", active=True, state="held")
    st.hide("tmpl-france")
    st.put("tmpl-levant", start=list(TEMPLE_MOUNT), at=list(GAZA), move="march", via=[(34.9, 31.62)])
    conj(st)

    st.step("montgisard", "Montgisard, 1177", "25 November 1177",
            """The Templars were often the advance shock troops of the Crusader armies, heavily armoured knights charging ahead of the main
            force. One of their most famous victories came at Montgisard on 25 November 1177, where King Baldwin IV's army routed
            Saladin's. Modern historians generally count 80 Templar knights, who came with their grand master Odo de St Amand, among fewer
            than 500 heavy cavalry, with 2,500 to 4,000 infantry and archers; William of Tyre put Saladin's strength at 26,000.
            By the late 12th century the order was a political power in the kingdom: lords had
            granted it castles and lands against the Zengid threat, and the Templars could negotiate with Muslim rulers without their
            feudal superiors.""",
            date=when(1177, 11), camera={"center": [35.0, 31.9], "zoom": 7.0},
            entities=[ent("Battle of Montgisard", "Q847287", role="victory over Saladin"),
                      ent("Saladin", "Q8581", role="Ayyubid sultan"),
                      ent(*AYYUBID, role="Saladin's state", show=True)])
    st.state("montgisard", active=True, state="contested")
    st.put("tmpl-levant", start=[34.9, 31.85], at=[34.9, 31.85])
    st.put("ayyubid", at=[34.97, 31.88])

    st.step("hattin", "Hattin and the loss of Jerusalem", "July–October 1187",
            """After several unsuccessful campaigns, among them the decisive Battle of Hattin on 4 July 1187, the Crusader states lost
            nearly all their field army to Saladin's forces, and Muslim troops retook Jerusalem in the autumn of 1187. The Templars had
            held their headquarters on the Temple Mount since 1120; they were forced to move it to other cities in the north, such as
            the seaport of Acre, which they held for the next century.""",
            date=when(1187, 7, end=(1187, 10)), camera={"center": [35.3, 32.4], "zoom": 7.0},
            entities=[ent("Battle of Hattin", "Q233568", role="decisive defeat"),
                      ent("Capture of Jerusalem", "Q815161", role="fall of the holy city"),
                      ent(*AYYUBID, role="victor", show=True),
                      ent(*JERUS, role="defeated realm", show=True)])
    st.state("hattin", active=True, state="contested")
    st.state("jerusalem", state="captured", by="m")
    st.hide("tmpl-levant")
    st.put("tmpl-levant", start=list(HATTIN), at=list(HATTIN))
    st.put("ayyubid", at=offset(HATTIN, east=3_000, north=-2_000))

    st.step("acre", "The fall of Acre", "April–May 1291",
            """The Mamluk Sultanate besieged Acre from early April 1291. On 18 May the army assaulted the whole wall at dawn and poured through
            the breaches; by about nine in the morning the result was clear. Guillaume de Beaujeu was mortally wounded defending St
            Anthony's Gate. Templars and Hospitallers failed to retake the Accursed Tower. By nightfall the city was Mamluk, save the
            Templar fortress at its western tip, which held ten more days. Thibaud Gaudin slipped out with the Templar treasury to Sidon.
            Peter de Severy was killed when he left under a promise of terms, and the last tower surrendered on 28 May.""",
            date=when(1291, 4, end=(1291, 5)), camera={"center": [35.2, 33.0], "zoom": 8.0},
            entities=[ent("Siege of Acre (1291)", "Q325985", role="the siege"),
                      ent(*MAMLUK, role="besieger", show=True),
                      ent(*JERUS, role="defender", show=True),
                      ent("Knights Hospitaller", "Q187549", role="fellow defender")])
    st.state("acre", active=True, state="captured", by="m")
    st.hide("ayyubid")
    st.put("tmpl-levant", start=offset(ACRE, east=-1_000, north=-500), at=offset(ACRE, east=-1_000, north=-500))
    st.put("mamluk", at=offset(ACRE, east=2_500, north=2_000))

    st.step("cyprus", "Cyprus and the island of Arwad", "1291–1303",
            """After Acre the Templars lost their last mainland strongholds, Tortosa on the Syrian coast and Atlit, and moved their
            headquarters to Limassol on Cyprus. They tried to hold the tiny island of Arwad off Tortosa. In 1300 there was an attempt at
            joint action with the Mongols through a new force based on Arwad. In 1302 or 1303 the Mamluks took the island, and the
            Crusaders lost their last foothold in the Holy Land. With the order's military purpose fading, support for it
            dwindled, and its freedom from local government heightened tensions with some European nobility.""",
            date=when(1291, 6, end=(1303,)), camera={"center": [34.4, 34.4], "zoom": 6.4},
            entities=[ent(*CYPRUS, role="new base", show=True),
                      ent(*MAMLUK, role="conqueror of Arwad", show=True),
                      ent("Capture of Arwad", "Q815114", role="last foothold lost")])
    st.state("atlit", active=True, state="captured", by="m")
    st.state("tartus", active=True, state="captured", by="m")
    st.state("arwad", active=True, state="captured", by="m")
    st.hide("mamluk")
    st.put("mamluk-fleet", start=list(TRIPOLI_LB), at=[35.80, 34.82], move="sail", via=[(35.70, 34.65)])
    st.put("tmpl-arwad", at=list(ARWAD))
    st.put("tmpl-levant", start=list(ACRE), at=list(LIMASSOL), move="sail", via=ACRE_LIMASSOL[1:-1])
    conj(st)

    st.step("summons", "De Molay summoned to France", "Early 1307",
            """In 1305 Pope Clement V, based at Avignon, wrote to Grand Master Jacques de Molay and the Hospitaller master Fulk de
            Villaret about merging the two orders. Neither liked it. In 1306 the pope invited both to France. De Molay arrived first,
            in early 1307, while de Villaret was delayed. During the wait he and the pope discussed charges made two years earlier by an
            expelled Templar, which Philip IV and his ministers were also discussing. It was generally agreed that the charges were false, yet Clement
            asked Philip for help in the inquiry. Some historians hold that Philip, deeply in debt to the Templars, seized on them.""",
            date=when(1307), camera={"center": [17.0, 41.0], "zoom": 3.3},
            entities=[ent("Jacques de Molay", "Q208215", role="last grand master"),
                      ent("Pope Clement V", "Q131463", role="pope"),
                      ent("Philip IV of France", "Q130969", role="king of France"),
                      ent(*FRANCE, role="host realm", show=True)])
    st.state("limassol", active=True)
    st.state("paris", active=True)
    st.hide("tmpl-arwad")
    st.hide("mamluk-fleet")
    st.put("molay", start=list(LIMASSOL), at=list(MARSEILLE), move="sail", via=MOLAY_SEA[1:-1])
    conj(st)

    st.step("arrests", "Friday 13 October 1307", "13 October – 22 November 1307",
            """At dawn on Friday 13 October 1307, Philip IV had de Molay and scores of other French Templars arrested all at once. The
            charges included spitting on the cross, denying Christ, idol worship and indecent kissing; many confessed under torture,
            and the confessions caused a scandal in Paris. The allegations were highly politicised and lacked any real evidence.
            On 22 November the pope issued the bull Pastoralis praeeminentiae, ordering all Christian monarchs to arrest the Templars and
            seize their assets.""",
            date=when(1307, 10, end=(1307, 11)), camera={"center": [4.0, 47.0], "zoom": 5.0},
            entities=[ent(*FRANCE, role="where the arrests began", show=True),
                      ent("Philip IV of France", "Q130969", role="ordered the arrests"),
                      ent("Pope Clement V", "Q131463", role="extended them across Christendom"),
                      ent("Jacques de Molay", "Q208215", role="arrested grand master")])
    st.state("arrest-area", active=True, area=hull(PARIS, TROYES, CHINON, VIENNE, km=40))
    st.put("crown", at=offset(PARIS, east=3_000, north=-2_000))
    st.hide("molay")

    st.step("chinon", "Hearings, defence and the fires of 1310", "1308–1310",
            """Clement called papal hearings to determine the Templars' guilt or innocence, and once freed, many recanted their
            confessions. The Chinon Parchment, dated 17–20 August 1308 and found in the Vatican Archives in 2001, shows that Clement V
            absolved the Templars of all heresies in 1308; another Chinon Parchment, dated 20 August 1308 and addressed to Philip IV,
            says that all Templars who had confessed to heresy were restored to the sacraments. On 26 February 1310 several Templars
            came from Gisors to defend the order, and some had enough legal experience to defend themselves in the trials. Philip
            blocked this: he put the archbishop of Sens, Philippe de Marigny, in charge of the inquiry and used the earlier forced
            confessions to burn dozens of Templars at the stake in Paris.""",
            date=when(1308, 8, end=(1310,)), camera={"center": [2.0, 47.6], "zoom": 6.0},
            entities=[ent("Pope Clement V", "Q131463", role="absolved the Templars in 1308"),
                      ent("Philip IV of France", "Q130969", role="blocked the defence"),
                      ent(*FRANCE, role="realm of the trials", show=True)])
    st.state("chinon", active=True)

    st.step("vienne", "The Council of Vienne", "1311 – May 1312",
            """Philip threatened military action unless the pope gave way, and Clement finally agreed to disband the order, citing the public
            scandal that the confessions had caused. At the Council of Vienne, which met from 1311 until it ended on 6 May 1312, he issued a series
            of bulls. Vox in excelso formally dissolved the order, and Ad providam gave most Templar property to the Hospitallers. Castile,
            Aragon and Portugal were exceptions. The remaining Templars across Europe were tried by papal inquiry, with virtually none
            convicted, absorbed into other orders or pensioned off.""",
            date=when(1311, 10, end=(1312, 5)), camera={"center": [3.0, 46.0], "zoom": 5.4},
            entities=[ent("Council of Vienne", "Q543076", role="dissolved the order"),
                      ent("Pope Clement V", "Q131463", role="issued the bulls"),
                      ent("Knights Hospitaller", "Q187549", role="received the property"),
                      ent(*FRANCE, role="the pressing power", show=True)])
    st.state("vienne", active=True, state="held")
    st.put("papacy", at=list(VIENNE))

    st.step("pyre", "The pyre in Paris and the Order of Christ", "18 March 1314",
            """Jacques de Molay, who had confessed under torture, retracted, and so did Geoffroi de Charney, preceptor of Normandy. Under royal
            pressure both were declared relapsed heretics and burned at the stake in Paris on 18 March 1314. According to legend, de
            Molay summoned the pope and king to God's judgment; the parchment record has him saying only that calamity would soon come to
            those who condemned them. Clement died a month later and Philip within the year. In Portugal King Denis refused to
            persecute, and the knights lived on under a new name as the Order of Christ, which Pope John XXII recognised in March 1319.""",
            date=when(1314, 3), camera={"center": [-3.0, 45.0], "zoom": 4.2},
            entities=[ent("Jacques de Molay", "Q208215", role="burned in Paris"),
                      ent("Order of Christ", "Q840941", role="Portuguese successor"),
                      ent(*FRANCE, role="where the pyre stood", show=True),
                      ent(*PORTUGAL, role="shelter for the knights", show=True)])
    st.state("tomar", state="recovered")
    st.put("molay", at=list(PARIS), state="killed")

    features = [
        city("jerusalem", JERUSALEM, "Jerusalem", name="Jerusalem", qid="Q1218", kind="city"),
        city("temple-mount", TEMPLE_MOUNT, "Temple Mount, first headquarters", kind="site"),
        city("troyes", TROYES, "Troyes", name="Troyes", qid="Q5489", kind="city"),
        site("bagras", BAGRAS, "Bagras castle", "Bagras", "Q799921"),
        city("antioch", ANTIOCH, "Antioch", name="Antioch", qid="Q200441", kind="city"),
        city("tomar", TOMAR, "Tomar", name="Tomar", qid="Q622817", kind="town"),
        city("coria", CORIA, "Coria", kind="town", conjectural=True),
        city("tortosa-es", TORTOSA_ES, "Tortosa (Spain)", kind="town", conjectural=True),
        city("paris", PARIS, "Paris", name="Paris", qid="Q90", kind="city"),
        site("damascus", DAMASCUS, "Damascus, siege of 1148", "Siege of Damascus", "Q382967"),
        city("gaza", GAZA, "Gaza", name="Gaza", qid="Q47492", kind="city"),
        site("montgisard", MONTGISARD, "Battle of Montgisard, 1177", "Battle of Montgisard", "Q847287"),
        site("hattin", HATTIN, "Battle of Hattin, 1187", "Battle of Hattin", "Q233568"),
        city("acre", ACRE, "Acre", name="Acre", qid="Q126084", kind="port"),
        city("atlit", ATLIT, "Atlit", kind="town", conjectural=True),
        city("tartus", TARTUS, "Tortosa (Tartus)", name="Tartus", qid="Q174916", kind="port"),
        site("arwad", ARWAD, "Arwad, lost 1302 or 1303", "Capture of Arwad", "Q815114"),
        city("limassol", LIMASSOL, "Limassol", name="Limassol", qid="Q185632", kind="port"),
        city("vienne", VIENNE, "Vienne", name="Vienne", qid="Q26849", kind="city"),
        city("chinon", CHINON, "Chinon", name="Chinon", qid="Q194138", kind="city"),
        march("route-1147", "Templar march with Louis VII, 1147–48", chain(MARCH_1147, TO_DAMASCUS), route_kind="campaign"),
        region("arrest-area", "extent", "French lands of the first arrests", hull(PARIS, TROYES, CHINON, VIENNE, km=40), side="c"),
    ]

    return st.doc(
        schema=3, slug="knights-templar", kind="campaign",
        entity={"name": "Knights Templar", "wikidata": "Q41300"},
        title="The Knights Templar, 1119–1314", date_label="1119–1314", year=1119,
        period={"start": {"year": 1119}, "end": {"year": 1314, "month": 3}},
        camera={"center": [15.0, 42.0], "zoom": 3.2},
        intro="""In 1119 a small band of knights offered to protect pilgrims on the roads to Jerusalem, and within a few decades their
        order was a leading military force and financial network of Christendom. Approved at Troyes in 1129 and freed from local law by
        the pope, the Templars fought beside Crusader armies in Syria, Palestine and Iberia, held castles and ports in the East, and
        ran a banking system of deposits and letters of credit, with commanderies across Europe. After the loss of Jerusalem in 1187 and
        of Acre in 1291 their purpose faded. In 1307 Philip IV of France had many of the order's members in France arrested, and in
        1312 the pope dissolved the order. This
        story follows the order from its founding on the Temple Mount to the burning of its last grand master.""",
        outcome="The pope dissolved the order in 1312; its last grand master was burned in Paris in 1314, and its property mostly went to the Hospitallers.",
        uncertainty="""Reconstructed: the Templars' road with Louis VII (the European leg, the overland leg from Adalia, where Louis took ship
        and sent the rest by land, and the coast road from Antioch to Acre; the stops in western Anatolia are the French army's), the sea move to Limassol, de Molay's
        journey, the extent of the first arrests and every unit's position. Atlit, Coria and Tortosa in Spain are placed from map data
        only. The order's founding is dated 1118 as well as 1119, and the king's approval probably to January 1120. At Montgisard one
        account has some 500 Templar knights where modern historians generally count 80. The siege of Acre is dated from 4 April 1291, while Sultan
        Khalil's army is recorded arriving on 6 April. Arwad fell in 1302 or 1303; one account puts the surrender on 26
        September 1302. Some historians hold that Philip IV, deep in debt to the order from his war with England, seized on the
        charges; it is also said that the forced confessions freed him from repaying the Templars' loans. Ad providam gave most
        Templar assets to the Hospitallers, except in Castile, Aragon and Portugal, but the council is also said to have delivered the
        Templars' wealth in France to Philip. Acre, where the Templars moved their headquarters and which they held until 1291, had
        itself been taken by Saladin by mid-September 1187. The Order of Christ's founding is dated 1318 and 1319.""",
        legend=[{"swatch": "#b91c1c", "label": "Templars and Crusader movements", "style": "dot"},
                {"swatch": "#047857", "label": "Muslim armies", "style": "dot"},
                {"swatch": "#1d4ed8", "label": "Crown and Church", "style": "dot"},
                {"swatch": "#b91c1c", "label": "March (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Area of the first arrests", "style": "fill"}],
        sources=[{"title": "Knights Templar — Wikipedia", "url": "https://en.wikipedia.org/wiki/Knights_Templar", "kind": "web"},
                 {"title": "Siege of Acre (1291) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Acre_(1291)", "kind": "web"},
                 {"title": "Council of Vienne — Wikipedia", "url": "https://en.wikipedia.org/wiki/Council_of_Vienne", "kind": "web"},
                 {"title": "Siege of Damascus (1148) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Damascus_(1148)", "kind": "web"},
                 {"title": "Battle of Montgisard — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Montgisard", "kind": "web"},
                 {"title": "Battle of Hattin — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Hattin", "kind": "web"},
                 {"title": "Fall of Ruad — Wikipedia", "url": "https://en.wikipedia.org/wiki/Fall_of_Ruad", "kind": "web"},
                 {"title": "Military Order of Christ — Wikipedia", "url": "https://en.wikipedia.org/wiki/Military_Order_of_Christ", "kind": "web"}],
        sides=[{"id": "t", "name": "Knights Templar", "color": "#b91c1c", "polity": {"name": "Knights Templar", "wikidata": "Q41300"}},
               {"id": "m", "name": "Muslim powers", "color": "#047857"},
               {"id": "c", "name": "Crown and Church", "color": "#1d4ed8"}],
        units=[{"id": "tmpl-levant", "side": "t", "kind": "army", "label": "Templars in the Holy Land"},
               {"id": "tmpl-antioch", "side": "t", "kind": "group", "label": "Templars at Bagras"},
               {"id": "tmpl-iberia", "side": "t", "kind": "group", "label": "Templars in Iberia"},
               {"id": "tmpl-france", "side": "t", "kind": "army", "label": "Templars of the Second Crusade"},
               {"id": "tmpl-arwad", "side": "t", "kind": "group", "label": "Garrison of Arwad"},
               {"id": "molay", "side": "t", "kind": "commander", "label": "Jacques de Molay"},
               {"id": "ayyubid", "side": "m", "kind": "army", "label": "Saladin's army"},
               {"id": "mamluk", "side": "m", "kind": "army", "label": "Mamluk army"},
               {"id": "mamluk-fleet", "side": "m", "kind": "fleet", "label": "Mamluk fleet"},
               {"id": "crown", "side": "c", "kind": "group", "label": "Royal officers in Paris"},
               {"id": "papacy", "side": "c", "kind": "group", "label": "Clement V and the council"}],
        features=features,
    )
