"""The Reconquista, 718-1492 — map story builder (schema 3, expansion).
Sources: the Wikipedia article Reconquista and the leads of the articles on Las Navas de Tolosa, Sagrajas, Simancas,
Ourique, Rio Salado, the conquests of Majorca, Valencia, Cordoba and Seville, read through `brief` and `research`.
Anchors: town and battle points from P625 (brief, places); Las Navas from its own P625.
Reconstructed (conjectural): every shaded extent, every army route, the site of Ourique; Sagrajas and Rio Salado sit on their own P625, which is approximate."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) ──
COVADONGA = (-4.981, 43.273)   # Battle of Covadonga P625
OVIEDO = (-5.848, 43.362)
SANTIAGO = (-8.533, 42.883)    # P625 (brief)
LEON = (-5.562, 42.593)
BURGOS = (-3.70, 42.34)
SIMANCAS = (-4.827, 41.590)
SALAMANCA = (-5.664, 40.965)
TOLEDO = (-4.033, 39.867)      # P625 (brief)
CORDOBA = (-4.776, 37.885)
SEVILLE = (-5.99, 37.389)
VALENCIA = (-0.376, 39.470)
LISBON = (-9.139, 38.722)      # P625
GRANADA = (-3.59, 37.178)
ZARAGOZA = (-0.881, 41.652)
BARCELONA = (2.177, 41.383)
PAMPLONA = (-1.65, 42.817)
HUESCA = (-0.408, 42.138)
JACA = (-0.549, 42.569)
GIRONA = (2.820, 41.979)
TOULOUSE = (1.444, 43.604)
COIMBRA = (-8.429, 40.211)
PORTO = (-8.610, 41.150)
SANTAREM = (-8.687, 39.236)
FARO = (-7.935, 37.016)
TARIFA = (-5.605, 36.013)
CEUTA = (-5.356, 35.894)
ALGECIRAS = (-5.447, 36.131)
LASNAVAS = (-3.549, 38.343)    # Las Navas de Tolosa P625
SAGRAJAS = (-6.901, 38.923)    # Battle of Sagrajas P625, near Badajoz; approximate
OURIQUE = (-8.224, 37.651)     # site disputed; conjectural
SALADO = (-5.615, 36.045)      # Battle of Rio Salado P625, near Tarifa; approximate
SALOU = (1.141, 41.076)        # the Majorca fleet sailed from Salou, Cambrils and Tarragona
GIBRALTAR = (-5.353, 36.140)   # Granadan from 1333 to 1462 (Rio Salado article)
SANTAPONCA = (2.482, 39.515)
PALMA = (2.650, 39.570)
RONDA = (-5.167, 36.742)
MALAGA = (-4.44, 36.74)
TORTOSA = (0.521, 40.811)
CADIZ = (-6.293, 36.530)
ALMERIA = (-2.46, 36.84)
SEGOVIA = (-4.12, 40.95)
ALCACER = (-8.512, 38.373)
JEREZ = (-6.138, 36.682)
ECIJA = (-5.08, 37.54)
ANDUJAR = (-4.05, 38.04)

# route segments; a line grows by chaining them
CAS1 = [BURGOS, SEGOVIA, TOLEDO]
CAS2 = [TOLEDO, (-3.9, 39.0), LASNAVAS]
CAS3 = [LASNAVAS, ANDUJAR, CORDOBA]
CAS4 = [CORDOBA, ECIJA, SEVILLE]
CAS5 = [SEVILLE, JEREZ, TARIFA]
CAS6 = [TARIFA, RONDA, MALAGA, GRANADA]
NW1 = [COVADONGA, OVIEDO, (-7.3, 43.2), SANTIAGO]
NW2 = [SANTIAGO, (-6.5, 42.6), LEON, (-5.2, 42.0), SIMANCAS]
POR1 = [COIMBRA, SANTAREM, LISBON]
POR2 = [LISBON, ALCACER, FARO]
ARA1 = [BARCELONA, TORTOSA, VALENCIA]
ARA2 = [JACA, HUESCA, ZARAGOZA, (-1.1, 40.35), VALENCIA]

AST = ("Kingdom of Asturias", "Q231392")
LEO = ("Kingdom of León", "Q175276")
CAS = ("Kingdom of Castile", "Q179293")
NAV = ("Kingdom of Navarre", "Q200262")
ARA = ("Kingdom of Aragon", "Q199442")
POR = ("Kingdom of Portugal", "Q45670")
GRA = ("Emirate of Granada", "Q238445")
ALH = ("Almohad Caliphate", "Q199688")
ALV = ("Almoravid dynasty", "Q75613")
UMA = ("Umayyad Caliphate", "Q8575586")
SEPT = ("Septimania", "Q723580")


def build() -> dict:
    st = Story()

    # 1 ── Covadonga
    st.step("covadonga", "Covadonga, the first Christian victory", "c. 718 or 722",
            """Within a decade of the Muslim conquest of the Visigothic kingdom, taxes on Christians rose under the emir of al-Andalus and rebellions followed. In the north a noble named Pelagius, Pelayo in Spanish, raised the mountains of Asturias against Cordoba. A Muslim force sent into the hills to crush him was beaten at Covadonga, in the Cantabrian range. The sources give the year as about 718 or 722. Asturias was a remote dead end to the Umayyad rulers, hard to campaign in and of little interest, so beyond periodic raids they did not press its conquest, and the little realm lived on.""",
            date=when(718, end=(722, 12)), camera={"center": [-4.8, 41.0], "zoom": 5.0},
            entities=[ent(*AST, role="the rebel kingdom", show=True),
                      ent("Battle of Covadonga", "Q957186", role="the first victory"),
                      ent("Pelagius of Asturias", "Q14655", role="rebel leader"),
                      ent(*UMA, role="overlord of al-Andalus")])
    st.state("ext-nw", active=True, area=hull(COVADONGA, OVIEDO, (-5.5, 43.0), km=25))
    st.state("covadonga-site", active=True)
    st.state("route-nw", active=True, line=chain([COVADONGA, OVIEDO]))
    st.put("ast", at=list(COVADONGA))
    st.put("umy", start=list(CORDOBA), at=[-5.0, 43.0], move="march",
           via=[(-4.0, 39.9), (-4.9, 41.5), (-5.2, 42.6)])
    conj(st)

    # 2 ── Asturian expansion
    st.step("asturias", "Asturias takes the north-west", "739–842",
            """After Pelayo died in 737 his dynasty held on. Alfonso I, king from 739, led the reconquest of Galicia and raided the strongholds of the plateau, and by roughly 775 the whole north-west was included. A later king, Alfonso II, who reigned from 791 to 842, pushed further south; an expedition pillaged Lisbon in 798, probably in concert with the Carolingians. Charlemagne and the pope recognised Alfonso II as king, and in his reign the bones of Saint James were declared found in Galicia; the shrine at Santiago de Compostela drew pilgrims from across Europe in later centuries.""",
            date=when(739, end=(842, 3)), camera={"center": [-6.8, 41.0], "zoom": 5.5},
            entities=[ent(*AST, role="expanding kingdom", show=True),
                      ent("Alfonso I of Asturias", "Q333609", role="conquered Galicia"),
                      ent("Alfonso II of Asturias", "Q360388", role="king 791–842"),
                      ent("Santiago de Compostela", "Q14314", role="pilgrim shrine")])
    st.hide("umy")
    st.state("ext-nw", area=hull(OVIEDO, SANTIAGO, LEON, COVADONGA, km=25))
    st.state("route-nw", line=chain(NW1))
    st.put("ast", at=list(SANTIAGO), move="march", via=NW1[1:-1])
    conj(st)
    st.note(LISBON, "798: raid on Lisbon", "event")

    # 3 ── Frankish march
    st.step("franks", "The Frankish march in the Pyrenees", "778–801",
            """Muslim lords of Zaragoza, Girona, Barcelona and Huesca, enemies of the emir in Cordoba, asked Charlemagne for help. He crossed the Pyrenees in 778 but found Zaragoza's gates shut, and his rearguard was destroyed by Basques at Roncevaux on the way home. His son Louis, at the head of an army, besieged Barcelona for seven months until it surrendered in 801. Behind the passes the Franks set up vassal regions: Pamplona, Aragon and Catalonia, the last built of small counties that became the Marca Hispanica. These small states mattered more for what they held than for what they conquered.""",
            date=when(778, end=(801, 12)), camera={"center": [0.5, 42.0], "zoom": 5.6},
            entities=[ent("Charlemagne", "Q3044", role="crossed the Pyrenees, 778"),
                      ent("Battle of Roncevaux Pass", "Q1233475", role="rearguard destroyed, 778"),
                      ent("Catalan counties", "Q1232459", role="Frankish march"),
                      ent("Barcelona", "Q1492", role="taken in 801")])
    st.hide("ast")
    st.state("ext-ne", active=True, area=hull(PAMPLONA, JACA, BARCELONA, GIRONA, km=20))
    st.state("barcelona", active=True, state="captured", by="f")
    st.put("fra", start=list(TOULOUSE), at=list(BARCELONA), move="march",
           via=[(2.87, 42.40), GIRONA])
    conj(st)
    st.note(ZARAGOZA, "778: Charlemagne turned back", "event")

    # 4 ── Leon and Simancas
    st.step("leon", "León, the Douro and Simancas", "910–939",
            """Alfonso III resettled the city of León and campaigned for the lands north of the Douro, and at his death in 910 the realm became the Kingdom of León. Settlers claimed abandoned land by presura, working what they could defend; farther south, charters called fueros later drew people to the frontier towns. Ordoño II struck toward Toledo, but the army of Abd al-Rahman III beat him and his Navarrese allies at Valdejunquera in 920. In 939 Ramiro II of León, with Fernán González of Castile, destroyed the caliph's army at Simancas, which bought some twelve years of peace at the price of Castile's independence.""",
            date=when(910, end=(939, 7)), camera={"center": [-4.8, 41.0], "zoom": 5.2},
            entities=[ent(*LEO, role="the new realm", show=True),
                      ent("Caliphate of Córdoba", "Q171740", role="caliphate from 929")])
    st.state("ext-nw", area=hull(SANTIAGO, OVIEDO, BURGOS, SIMANCAS, PORTO, km=20))
    st.state("route-nw", line=chain(NW1, NW2))
    st.state("leon-c", active=True)
    st.hide("fra")
    st.put("ast", start=list(SANTIAGO), at=list(SIMANCAS), move="march", via=NW2[1:-1])
    st.put("umy", start=list(CORDOBA), at=[-4.7, 41.4], move="march",
           via=[(-4.03, 39.87), (-4.6, 40.8)])
    st.note(SIMANCAS, "939: Caliph's army destroyed", "clash")
    conj(st)

    # 5 ── Taifas and Toledo
    st.step("toledo", "Taifas and the fall of Toledo", "1031–1085",
            """Between Almanzor's death and 1031 civil wars broke al-Andalus into taifas, as many as thirty-four small kingdoms each centred on a city. Their rulers fought each other and paid tribute to the north. Ferdinand I of León conquered Coimbra and demanded parias until a taifa was drained; at his death he divided the realm among his sons. Alfonso VI of León and Castile gave the fueros more power, repopulated Segovia, Avila and Salamanca, and in 1085 took Toledo, the old Visigothic capital, a gradual and mostly peaceful conquest. He styled himself Emperor of all Hispania, and his more aggressive policy alarmed the taifa kings.""",
            date=when(1031, end=(1085, 5)),
            entities=[ent(*CAS, role="Castile and León under Alfonso VI", show=True),
                      ent(*LEO, role="united with Castile", show=True),
                      ent("Toledo", "Q5836", role="taken 1085")])
    st.hide("umy")
    st.hide("ast")
    st.state("ext-cl", active=True, area=hull(BURGOS, SIMANCAS, SALAMANCA, SEGOVIA, TOLEDO, km=20))
    st.state("ext-nw", area=hull(SANTIAGO, OVIEDO, BURGOS, COIMBRA, PORTO, km=20))
    st.state("toledo-c", active=True, state="captured", by="c")
    st.state("route-cas", active=True, line=chain(CAS1))
    st.put("cas", start=list(BURGOS), at=list(TOLEDO), move="march", via=[SEGOVIA])
    conj(st)

    # 6 ── Almoravids
    st.step("almoravids", "The Almoravids stop the advance", "1086–1096",
            """The taifa kings begged help from the Berber Almoravid ruler Yusuf ibn Tashfin. His army crossed from Africa and in October 1086 defeated Alfonso VI at Sagrajas. Almoravid forces came again in 1088 and 1093, and the southward drive of the northern kingdoms halted. Their one defeat came at Valencia in 1094, through the actions of the Castilian noble Rodrigo Diaz, El Cid. The site of Sagrajas lies near Badajoz; the exact ground here is a best guess. In the north-east Aragon, joined to Navarre under Sancho Ramirez, built a fort at El Castellar, 25 km from Zaragoza, and took Huesca in 1096.""",
            date=when(1086, 10, end=(1096, 12)), camera={"center": [-3.5, 39.2], "zoom": 5.2},
            entities=[ent(*ALV, role="Berber power from Africa", show=True),
                      ent(*CAS, role="defeated at Sagrajas", show=True),
                      ent(*ARA, role="advanced on the Ebro", show=True),
                      ent("Rodrigo Díaz de Villarreal", "Q43958", role="El Cid, Valencia")])
    st.state("ext-ne", area=hull(PAMPLONA, JACA, HUESCA, BARCELONA, GIRONA, km=20))
    st.state("route-cas", line=chain(CAS1, [TOLEDO, (-5.5, 39.4), SAGRAJAS]))
    st.state("sagrajas-site", active=True)
    st.put("cas", at=list(SAGRAJAS), move="march", via=[(-5.5, 39.4)])
    st.put("alm", start=list(CEUTA), at=list(SAGRAJAS), move="landing",
           via=[ALGECIRAS, (-5.9, 37.4), (-6.5, 38.2)])
    st.put("ara", at=list(HUESCA))
    conj(st)

    # 7 ── Portugal
    st.step("portugal", "Portugal wins independence and Lisbon", "1139–1147",
            """In 1139 Afonso Henriques defeated the Almoravids at Ourique and was proclaimed king of Portugal by his troops; where the battle was fought is still debated. Anglo-Norman crusaders on their way to the Holy Land helped him, in vain, at Lisbon in 1142. The Treaty of Zamora in 1143 had Alfonso VII recognise Portuguese independence. Santarem fell in 1147 and, seven months later, Lisbon after a siege. Pope Alexander III recognised the king in 1179. Military orders such as the Templars, Aviz and Saint James helped to push the Moors toward the Algarve.""",
            date=when(1139, 7, end=(1147, 10)), camera={"center": [-8.0, 38.5], "zoom": 5.6},
            entities=[ent(*POR, role="new kingdom", show=True),
                      ent("Lisbon", "Q597", role="taken 1147"),
                      ent(*ALV, role="defeated at Ourique")])
    st.hide("alm")
    st.hide("cas")
    st.hide("ara")
    st.state("ext-pt", active=True, area=hull(PORTO, COIMBRA, SANTAREM, LISBON, km=20))
    st.state("route-por", active=True, line=chain(POR1))
    st.state("ourique-site", active=True)
    st.state("lisbon-c", active=True, state="captured", by="c")
    st.put("por", start=list(COIMBRA), at=list(LISBON), move="march", via=[SANTAREM])
    conj(st)

    # 8 ── Las Navas
    st.step("navas", "Las Navas de Tolosa", "16 July 1212",
            """Under the Almohads the south of al-Andalus had been united again, and after their resurgence in the twelfth century the northern kings, quarrelling among themselves, still made gains. In 1212 Alfonso VIII of Castile, joined by his rivals Sancho VII of Navarre and Peter II of Aragon, marched into the Sierra Morena and met the army of the caliph al-Nasir at Las Navas de Tolosa. The Christian coalition won a decisive victory. It broke Almohad power in the peninsula, and over the next decades they lost almost all their remaining lands.""",
            date=when(1212, 7), camera={"center": [-4.0, 38.6], "zoom": 5.8},
            entities=[ent("Battle of Las Navas de Tolosa", "Q219697", role="decisive battle"),
                      ent(*CAS, role="led the coalition", show=True),
                      ent(*NAV, role="joined", show=True), ent(*ARA, role="joined", show=True),
                      ent(*ALH, role="defeated", show=True)])
    st.state("ext-ne", area=hull(PAMPLONA, JACA, ZARAGOZA, BARCELONA, GIRONA, TORTOSA, km=20))
    st.state("route-cas", line=chain(CAS1, CAS2))
    st.state("navas-site", active=True)
    st.put("cas", start=list(TOLEDO), at=list(LASNAVAS), move="march", via=[(-3.9, 39.0)])
    st.put("almo", start=list(SEVILLE), at=[-3.6, 38.25], move="march", via=[ECIJA, ANDUJAR])
    conj(st)

    # 9 ── Aragon: Majorca and Valencia
    st.step("aragon", "James I takes Majorca and Valencia", "1229–1238",
            """James I of Aragon, the Conqueror, turned the Crown of Aragon toward the sea and the Levant coast. A pact ratified at Tarragona on 28 August 1229 set up the invasion of Majorca; strong winds drove the fleet to the south of the island, where the king landed on the night of 10 September 1229, and the conquest ran to 1231. He then took the taifa of Valencia in three actions, ending with a siege from 22 April to 28 September 1238, when the emir Zayyan ibn Mardanish capitulated. By the Treaty of Corbeil in 1258 France renounced claims to Catalonia.""",
            date=when(1229, 8, end=(1238, 9)), camera={"center": [1.0, 40.0], "zoom": 5.6},
            entities=[ent(*ARA, role="Crown of Aragon under James I", show=True),
                      ent("Valencia", "Q8818", role="taken 1238")])
    st.hide("almo")
    st.hide("por")
    st.state("ext-ne", area=hull(PAMPLONA, JACA, ZARAGOZA, BARCELONA, GIRONA, TORTOSA, VALENCIA, (-1.1, 40.35), km=20))
    st.state("route-ara", active=True, line=chain(ARA2))
    st.state("valencia-c", active=True, state="captured", by="c")
    st.put("ara", start=list(HUESCA), at=list(VALENCIA), move="march", via=ARA2[2:-1])
    st.put("arafleet", start=list(SALOU), at=list(SANTAPONCA), move="sail", via=[(1.9, 40.3)])
    conj(st)

    # 10 ── Cordoba, Seville
    st.step("seville", "Cordoba and Seville", "1236–1248",
            """With the Almohads in collapse, Ferdinand III of Castile and León struck deep into the Guadalquivir valley. His quick capture of Cordoba in 1236 ended Islamic rule in the old caliphal capital, which had lasted since 711, and sent a shock across the Muslim world. The siege of Seville ran from July 1247 to November 1248, sixteen months; it was the most complex operation of his reign and the last major operation of the early Reconquista. It also saw the first Castilian fleet of military weight, led by Ramon de Bonifaz.""",
            date=when(1236, end=(1248, 11)), camera={"center": [-5.0, 38.0], "zoom": 5.6},
            entities=[ent(*CAS, role="Ferdinand III's conquests", show=True),
                      ent("Córdoba", "Q5818", role="taken 1236"),
                      ent("Seville", "Q8717", role="taken 1248")])
    st.hide("arafleet")
    st.state("ext-cl", area=hull(OVIEDO, BURGOS, TOLEDO, CORDOBA, SEVILLE, SALAMANCA, km=25))
    st.state("route-cas", line=chain(CAS1, CAS2, CAS3, CAS4))
    st.state("cordoba-c", active=True, state="captured", by="c")
    st.state("seville-c", active=True, state="captured", by="c")
    st.put("cas", at=list(SEVILLE), move="march", via=[ANDUJAR, CORDOBA, ECIJA])
    conj(st)

    # 11 ── Algarve and Granada alone
    st.step("algarve", "The Algarve and a lone Granada", "1249–1252",
            """Portugal's part in the Reconquista ended with the definitive capture of the Algarve in 1249 under Afonso III, completing the coast down to the south. The neighbours settled their line only later: the Treaty of Alcanizes in 1297 fixed a permanent border with Castile. In the south only the Emirate of Granada, ruled by the Nasrid dynasty, remained under Muslim rule, and by 1252 it was a vassal state of Castile. It lasted another two and a half centuries.""",
            date=when(1249, end=(1252, 12)), camera={"center": [-5.5, 37.6], "zoom": 5.6},
            entities=[ent(*POR, role="completed its conquest", show=True),
                      ent(*GRA, role="the last Muslim state", show=True)])
    st.state("ext-pt", area=hull(PORTO, COIMBRA, SANTAREM, LISBON, FARO, ALCACER, km=20))
    st.state("route-por", line=chain(POR1, POR2))
    st.state("granada-r", active=True, area=hull(TARIFA, RONDA, MALAGA, ALMERIA, GRANADA, km=15))
    st.put("por", start=list(LISBON), at=list(FARO), move="march", via=[ALCACER, (-8.6, 37.6)])
    conj(st)

    # 12 ── Salado
    st.step("salado", "Rio Salado, 1340", "30 October 1340",
            """The Marinids of Morocco made a final attempt to win a foothold in the peninsula. Sultan Abu al-Hasan crossed the Strait in 1340 and, with Yusuf I of Granada, laid siege to Castilian Tarifa. On 30 October 1340 they met the allied armies of Alfonso XI of Castile and Afonso IV of Portugal by the Rio Salado near Tarifa, in a battle also called the battle of Tarifa. The Christian allies prevailed, the Marinids retreated to Africa, and no Muslim army invaded the peninsula again. Granada, without African help, survived as a tributary of Castile, whose kings preferred its parias to its conquest.""",
            date=when(1340, 10), camera={"center": [-6.0, 37.0], "zoom": 6.2},
            entities=[ent(*CAS, role="Alfonso XI", show=True), ent(*POR, role="Afonso IV", show=True),
                      ent(*GRA, role="allied with the Marinids", show=True)])
    st.state("salado-site", active=True)
    st.state("granada-r", area=hull(GIBRALTAR, RONDA, MALAGA, ALMERIA, GRANADA, km=15))
    st.state("route-cas", line=chain(CAS1, CAS2, CAS3, CAS4, CAS5[:-1], [JEREZ, (-5.66, 36.08)]))
    st.put("cas", at=[-5.66, 36.08], move="march", via=[JEREZ])
    st.put("por", at=[-5.69, 36.11], move="march", via=[(-7.5, 37.3), SEVILLE, JEREZ])
    st.put("mar", start=list(CEUTA), at=[-5.60, 36.045], move="landing", via=[ALGECIRAS])
    conj(st)

    # 13 ── Granada War
    st.step("granada", "The Granada War and the end", "1482 – 2 January 1492",
            """Ferdinand and Isabella, whose marriage joined Aragon and Castile in a union that grew into modern Spain, opened the war on the Emirate of Granada in 1482 and ended it on 2 January 1492, when the city surrendered. By one estimate the Muslims of Castile had numbered half a million; by 1492 some 100,000 had died or been enslaved, 200,000 had emigrated and 200,000 remained. The last emir, Muhammad XI (Boabdil), was given the Alpujarras and left for Fez. The Reconquista, as it later came to be called, closed with no Muslim ruler left in Iberia. Spanish forces were in Melilla by 1497.""",
            date=when(1482, 2, end=(1492, 1)), camera={"center": [-4.5, 37.3], "zoom": 6.2},
            entities=[ent("Granada War", "Q1552718", role="final campaign"),
                      ent(*GRA, role="the last Muslim state", show=True),
                      ent(*CAS, role="Isabella", show=True), ent(*ARA, role="Ferdinand II", show=True),
                      ent("Granada", "Q8810", role="surrendered 1492")])
    st.hide("mar")
    st.hide("por")
    st.state("route-cas", line=chain(CAS1, CAS2, CAS3, CAS4, CAS5, CAS6))
    st.state("granada-c", active=True, state="captured", by="c")
    st.state("granada-r", state="contested", area=hull(RONDA, MALAGA, ALMERIA, GRANADA, km=15))
    st.put("cas", at=list(GRANADA), move="march", via=[RONDA, MALAGA])
    conj(st)

    features = [
        city("oviedo", OVIEDO, "Oviedo", name="Oviedo", qid="Q14317", kind="city"),
        city("santiago", SANTIAGO, "Santiago de Compostela", name="Santiago de Compostela", qid="Q14314", kind="city"),
        city("leon-c", LEON, "León", name="León", kind="city"),
        city("toledo-c", TOLEDO, "Toledo", name="Toledo", qid="Q5836", kind="city"),
        city("cordoba-c", CORDOBA, "Córdoba", name="Córdoba", qid="Q5818", kind="city"),
        city("seville-c", SEVILLE, "Seville", name="Seville", qid="Q8717", kind="city"),
        city("valencia-c", VALENCIA, "Valencia", name="Valencia", qid="Q8818", kind="port"),
        city("lisbon-c", LISBON, "Lisbon", name="Lisbon", qid="Q597", kind="port"),
        city("granada-c", GRANADA, "Granada", name="Granada", qid="Q8810", kind="city"),
        city("barcelona", BARCELONA, "Barcelona", name="Barcelona", qid="Q1492", kind="port"),
        city("zaragoza", ZARAGOZA, "Zaragoza", name="Zaragoza", qid="Q10305", kind="city"),
        site("covadonga-site", COVADONGA, "Covadonga, 718 or 722", "Battle of Covadonga", "Q957186"),
        site("navas-site", LASNAVAS, "Las Navas de Tolosa, 1212", "Battle of Las Navas de Tolosa", "Q219697"),
        site("sagrajas-site", SAGRAJAS, "Sagrajas, 1086", "Battle of Sagrajas", None, conjectural=True),
        site("ourique-site", OURIQUE, "Ourique, 1139", "Battle of Ourique", None, conjectural=True),
        site("salado-site", SALADO, "Río Salado, 1340", "Battle of Río Salado", None, conjectural=True),
        march("route-nw", "Advance of Asturias and León", chain(NW1), route_kind="campaign"),
        march("route-cas", "Castilian advance south", chain(CAS1), route_kind="campaign"),
        march("route-por", "Portuguese advance", chain(POR1), route_kind="campaign"),
        march("route-ara", "Aragonese advance to Valencia", chain(ARA2), route_kind="campaign"),
        region("ext-nw", "extent", "Asturias, León and Galicia", hull(COVADONGA, OVIEDO, km=20), side="c"),
        region("ext-cl", "extent", "Castilian lands", hull(BURGOS, SIMANCAS, km=20), side="c"),
        region("ext-ne", "extent", "Navarre, Aragon and Catalonia", hull(PAMPLONA, JACA, km=20), side="c"),
        region("ext-pt", "extent", "Portuguese lands", hull(PORTO, COIMBRA, km=20), side="c"),
        region("granada-r", "front", "Emirate of Granada", hull(MALAGA, GRANADA, km=15), side="m"),
    ]
    return st.doc(
        schema=3, slug="reconquista", kind="expansion",
        entity={"name": "Reconquista", "wikidata": "Q79791"},
        title="The Reconquista, 718–1492", date_label="718–1492", year=718,
        period={"start": {"year": 718}, "end": {"year": 1492, "month": 1}},
        camera={"center": [-4.5, 40.0], "zoom": 4.6},
        intro="""The Reconquista, the reconquest, was the long series of campaigns by northern Christian realms against Muslim-ruled al-Andalus, which had been Visigothic Hispania before 711. Tradition starts it at Covadonga, about 718 or 722, where a small Asturian force beat an Umayyad expedition, and ends it on 2 January 1492 when Granada surrendered to the Catholic Monarchs. In between, Asturias grew into León, Castile split from it, Navarre, Aragon and the Catalan counties took the Pyrenean and Ebro lands, and Portugal emerged on the Atlantic side. The advance was fitful: taifa tribute, Almoravid and Almohad counter-blows, civil wars on both sides and slow repopulation set its pace.""",
        outcome="By 1252 only Granada remained Muslim, a vassal of Castile, and in 1492 it fell to Ferdinand and Isabella, ending Muslim rule in Iberia.",
        uncertainty="""All shaded extents are conjectural reconstructions, drawn as hulls around named towns, and the borders moved more often than the steps can show. Every army route is a reconstruction that joins named places, not a traced march. The sites of Sagrajas, Ourique and Rio Salado are placed approximately; the site of Ourique is disputed. Covadonga is dated to about 718 or 722 in the sources. The figures for the Muslims of Castile in 1492 are a single estimate quoted in the sources. The idea of a continuous Reconquista is itself debated, and historians dispute how far the aims were religious.""",
        legend=[{"swatch": "#1d4ed8", "label": "Christian realms (reconstructed extent)", "style": "fill"},
                {"swatch": "#15803d", "label": "Muslim Granada", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Christian advance (reconstructed)", "style": "line"}],
        sources=[{"title": "Reconquista — Wikipedia", "url": "https://en.wikipedia.org/wiki/Reconquista", "kind": "web"},
                 {"title": "Battle of Las Navas de Tolosa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Las_Navas_de_Tolosa", "kind": "web"},
                 {"title": "Alfonso I of Asturias — Wikipedia", "url": "https://en.wikipedia.org/wiki/Alfonso_I_of_Asturias", "kind": "web"},
                 {"title": "Battle of Sagrajas — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Sagrajas", "kind": "web"},
                 {"title": "Conquest of Majorca — Wikipedia", "url": "https://en.wikipedia.org/wiki/Conquest_of_Majorca", "kind": "web"},
                 {"title": "Siege of Valencia (1238) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Valencia_(1238)", "kind": "web"},
                 {"title": "Siege of Seville — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Seville", "kind": "web"},
                 {"title": "Battle of Río Salado — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_R%C3%ADo_Salado", "kind": "web"},
                 {"title": "Granada War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Granada_War", "kind": "web"}],
        sides=[{"id": "c", "name": "Christian kingdoms", "color": "#1d4ed8", "polity": {"name": CAS[0], "wikidata": CAS[1]}},
               {"id": "m", "name": "Muslim al-Andalus and allies", "color": "#15803d", "polity": {"name": GRA[0], "wikidata": GRA[1]}},
               {"id": "f", "name": "Franks", "color": "#7c3aed"}],
        units=[{"id": "ast", "side": "c", "kind": "army", "label": "Asturian and Leonese army"},
               {"id": "cas", "side": "c", "kind": "army", "label": "Castilian royal army"},
               {"id": "por", "side": "c", "kind": "army", "label": "Portuguese army"},
               {"id": "ara", "side": "c", "kind": "army", "label": "Aragonese army"},
               {"id": "arafleet", "side": "c", "kind": "fleet", "label": "Aragonese fleet, 1229"},
               {"id": "fra", "side": "f", "kind": "army", "label": "Frankish army"},
               {"id": "umy", "side": "m", "kind": "army", "label": "Umayyad army"},
               {"id": "alm", "side": "m", "kind": "army", "label": "Almoravid army"},
               {"id": "almo", "side": "m", "kind": "army", "label": "Almohad army"},
               {"id": "mar", "side": "m", "kind": "army", "label": "Marinid army"}],
        features=features,
    )
