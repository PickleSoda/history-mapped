"""First Jewish–Roman War, 66–73/74 CE — map story builder (schema 3, war).
Sources: the Wikipedia article "First Jewish–Roman War" (sections below), read through `brief` and `research`.
Anchors: city and site points from `places` (OSM/Wikidata P625) and the brief's P625 for Beth Horon, Yodfat and Jerusalem.
Reconstructed: every march line, every front region, and unit positions between named places. Gamla and Nablus (Mabartha) points from the DB (Q1493165, Q214178).

SUPPORT:
caesarea-spark: First Jewish–Roman War > Outbreak of the rebellion
jerusalem-uprising: First Jewish–Roman War > Outbreak of the rebellion
gallus-march: First Jewish–Roman War > Gallus' campaign and defeat
bethoron-rout: First Jewish–Roman War > Gallus' campaign and defeat
provisional-government: First Jewish–Roman War > Judean provisional government
galilee-yodfat: First Jewish–Roman War > Vespasian's Galilee campaign
tarichaea-gamla: First Jewish–Roman War > Vespasian's Galilee campaign
jerusalem-civil-war: First Jewish–Roman War > Civil war and coup in Jerusalem
judea-campaign: First Jewish–Roman War > Vespasian's campaign in Judea
year-of-four-emperors: First Jewish–Roman War > Simon enters Jerusalem, and a succession war in Rome
siege-opens: First Jewish–Roman War > Siege of Jerusalem
temple-burns: First Jewish–Roman War > Siege of Jerusalem; Siege of Jerusalem (70 CE) > Conquest of the Lower and Upper City
last-strongholds: First Jewish–Roman War > Last strongholds
masada: First Jewish–Roman War > Last strongholds
aftermath: First Jewish–Roman War > Destruction and displacement in Judaea
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

JERUSALEM = (35.2258, 31.7789)
CAESAREA = (34.8925, 32.5018)
PTOLEMAIS = (35.0756, 32.9282)
ANTIOCH = (36.1638, 36.2037)
ALEXANDRIA = (29.895, 31.199)
SEPPHORIS = (35.2792, 32.7531)
YODFAT = (35.2775, 32.8322)
TIBERIAS = (35.5329, 32.7939)
TARICHAEA = (35.5129, 32.8284)
GAMLA = (35.742, 32.903)          # DB Gamla Q1493165 is (35.7406, 32.9028)
NEAPOLIS = (35.2573, 32.2205)     # Mabartha (later Flavia Neapolis), DB Nablus Q214178
GUSH = (35.4459, 33.0244)
JAFFA = (34.751, 32.0443)
ANTIPATRIS = (34.93, 32.105)
EMMAUS = (34.9894, 31.8394)
BETH_HORON = (35.1142, 31.8858)
SCOPUS = (35.2462, 31.7923)
JERICHO = (35.4598, 31.8561)
HEBRON = (35.0945, 31.5289)
MASADA = (35.3539, 31.3156)
MACHAERUS = (35.6241, 31.5674)
HERODIUM = (35.2414, 31.6658)
EIN_GEDI = (35.3848, 31.4524)
ASHKELON = (34.565, 31.665)
CAES_PHIL = (35.6933, 33.2461)

ROME = ("Roman Empire", "Q2277")
PROV = ("Judean provisional government", "Q56273996")
SICARII = ("Sicarii", "Q282586")
ZEALOTS = ("Zealots", "Q189225")
IDUM = ("Idumaeans", "Q4197984")

G_MARCH = [ANTIOCH, (36.0, 35.0), (35.6, 34.2), (35.35, 33.5), PTOLEMAIS, (35.0, 32.7), CAESAREA, (34.85, 32.3), JAFFA, (34.95, 31.95), (35.05, 31.9), BETH_HORON, SCOPUS]
G_RETREAT = [SCOPUS, BETH_HORON, (35.0, 31.95), ANTIPATRIS]
V_GAL = [PTOLEMAIS, SEPPHORIS, YODFAT, CAES_PHIL, (35.56, 32.97), (35.47, 32.86), TIBERIAS, TARICHAEA, (35.51, 32.86), (35.55, 32.905), (35.63, 32.93), GAMLA, GUSH]
V_JUD = [CAESAREA, ANTIPATRIS, EMMAUS, NEAPOLIS, JERICHO]
T_MARCH = [CAESAREA, (35.0, 32.1), (35.2, 32.0), (35.22, 31.85), SCOPUS]
S_MARCH = [HERODIUM, (35.42, 31.82), (35.56, 31.82), (35.66, 31.72), MACHAERUS]
S_MASADA = [CAESAREA, (35.0, 32.0), (35.15, 31.7), (35.25, 31.5), MASADA]


def build() -> dict:
    st = Story()

    st.step("caesarea-spark", "Caesarea and the Temple treasury", "May 66 CE",
            """In May 66 a dispute over land beside a synagogue in Caesarea turned violent. Prominent Jews paid the governor, Gessius Florus, a bribe of eight talents to halt building work that blocked the synagogue, but he took the money and failed to intervene; when a Greek sacrificed birds at the synagogue's entrance, violence broke out between Jews and Greeks. Florus later took 17 talents from the Temple treasury in Jerusalem. Protests followed, and his troops sacked the Upper Agora, reportedly killing over 3,600 people. Florus fled the city, leaving a cohort behind as a garrison.""",
            date=when(66, 5, end=(66, 7)), camera={"center": [35.2, 32.0], "zoom": 7.2},
            entities=[ent(*ROME, role="ruling power", show=True), ent("Gessius Florus", "Q1376454", role="governor of Judaea"),
                      ent("Nero", "Q1413", role="emperor")])
    st.state("caesarea", active=True, state="contested")
    st.state("jerusalem", active=True)
    st.put("romans-jer", at=list(JERUSALEM))

    st.step("jerusalem-uprising", "The Temple sacrifice for Rome ends", "Summer 66 CE",
            """Agrippa II and his sister Berenice failed to calm Jerusalem and had to flee. Eleazar ben Hanania, captain of the Temple, persuaded the priests to stop accepting offerings from foreigners, ending the sacrifices made on behalf of Rome and its emperor. Josephus treats this as the start of the war. Around this time Sicarii led by Menahem ben Judah took the desert fortress of Masada and killed its Roman garrison. Agrippa sent 2,000 cavalry to the moderates, who held the Upper City, but after several days of fighting the rebels took it, forcing the moderates back into Herod's palace. The rebels then seized the Antonia Fortress and killed its Roman garrison.""",
            date=when(66, 8, end=(66, 9)), camera={"center": [35.2, 31.9], "zoom": 8.5},
            entities=[ent("Herod Agrippa II", "Q313419", role="client king, fled Jerusalem"),
                      ent("Eleazar ben Hananiah", "Q3050537", role="Temple captain"), ent("Menahem ben Judah", "Q6816417", role="Sicarii leader"),
                      ent(*SICARII, role="took Masada")])
    st.state("masada", active=True, state="captured", by="judea")
    st.put("sicarii", at=list(MASADA))
    st.state("jerusalem", state="captured", by="judea")
    st.put("rebels-jer", start=list(JERUSALEM), at=list(JERUSALEM))
    st.hide("romans-jer")

    st.step("gallus-march", "Gallus marches on Jerusalem", "Autumn 66 CE",
            """Cestius Gallus, governor of Syria, led Legio XII Fulminata, 2,000 men from each of Syria's three other legions, six infantry cohorts and four cavalry units from Antioch, joined by contingents from client kings. From Ptolemais he burned Chabulon, took Jaffa and destroyed Lydda. Sepphoris welcomed him. Passing Bethoron and Gabaon he was ambushed, and late in Tishrei (September or October) he camped on Mount Scopus, drove the rebels into the inner city and Temple, and set fire to Bezetha. For unclear reasons he then lifted the siege.""",
            date=when(66, 9, end=(66, 10)), camera={"center": [35.3, 33.0], "zoom": 6.2},
            entities=[ent("Cestius Gallus", "Q561901", role="governor of Syria"), ent(*ROME, role="invading", show=True)])
    st.state("gallus-route", active=True, line=chain(G_MARCH))
    st.put("gallus", start=list(ANTIOCH), at=list(SCOPUS), move="march", via=G_MARCH[1:-1])
    conj(st)

    st.step("bethoron-rout", "Rout at the Bethoron pass", "Late 66 CE",
            """Gallus' retreat became a rout. In the steep, narrow Bethoron pass archers on the cliffs ambushed the Roman column, and some men escaped under cover of darkness at the cost of hundreds more. Pursued to Antipatris, the Romans left behind artillery and battering rams. Reported losses were 5,300 infantry and 480 cavalry, and Suetonius says the legionary eagle was lost. Gallus died soon afterwards, possibly by suicide. Such a decisive Roman defeat in a provincial uprising was rare, and it emboldened the pro-revolt factions.""",
            date=when(66, 11), camera={"center": [35.1, 31.9], "zoom": 9.0},
            entities=[ent("Battle of Beth Horon", "Q3496783", role="Roman defeat"), ent("Simon bar Giora", "Q459257", role="among the rebel fighters")])
    st.state("beth-horon", active=True, state="contested")
    st.state("gallus-route", line=chain(G_MARCH, G_RETREAT))
    st.put("gallus", at=list(ANTIPATRIS), move="retreat", via=G_RETREAT[1:-1], state="routed")
    conj(st)

    st.step("provisional-government", "A provisional government", "Winter 66/67 CE",
            """After Gallus' defeat an assembly at the Temple set up a provisional government under Ananus ben Ananus, with Joseph ben Gurion and Joshua ben Gamla among its leaders. It divided the country into military districts and named Josephus commander of Galilee and Gaulanitis. Silver coins in Hebrew, dated by a new revolutionary calendar, were struck. A rebel attack on Ashkelon, still under Roman control, was repelled twice. Rival factions formed, among them John of Gischala in Galilee and Simon bar Giora, who after being expelled from Acrabetene took refuge at Masada.""",
            date=when(66, 12, end=(67, 3)), camera={"center": [35.2, 32.0], "zoom": 7.2},
            entities=[ent(*PROV, role="governed Jerusalem and the districts", show=True), ent("Ananus ben Ananus", "Q2916747", role="leader of the provisional government"),
                      ent("Josephus", "Q134461", role="commander of Galilee"), ent("Simon bar Giora", "Q459257", role="rebel leader")])
    st.hide("gallus")
    st.put("josephus", start=list(JERUSALEM), at=[35.4, 32.85], move="march", via=[(35.25, 32.2)])
    conj(st)
    st.put("simon", start=list(MASADA), at=list(MASADA))
    st.note(ASHKELON, "Rebel assaults on Ashkelon repelled", "clash")

    st.step("galilee-yodfat", "Vespasian in Galilee: Yodfat", "Summer 67 CE",
            """Nero sent Vespasian, who gathered Legions V Macedonica and X Fretensis in Syria while his son Titus brought XV Apollinaris from Alexandria. In early summer 67 they based themselves at Ptolemais. Rogers estimates the force at about 58,000 soldiers and 10,000 slaves. Sepphoris surrendered. Vespasian besieged Yodfat, which Josephus commanded, and after 47 days the town fell in June or July. Josephus reported 40,000 deaths, while modern research suggests about 2,000 killed and 1,200 women and infants captured. Josephus surrendered and prophesied Vespasian's rise.""",
            date=when(67, 6, end=(67, 7)), camera={"center": [35.3, 32.8], "zoom": 8.4},
            entities=[ent("Vespasian", "Q1419", role="Roman commander"), ent("Titus", "Q1421", role="legate, Vespasian's son"),
                      ent("Siege of Yodfat", "Q2704829", role="siege"), ent(*ROME, role="invading", show=True)])
    st.state("caesarea", state="held", held_by="rome")
    st.state("front-galilee", active=True, area=hull(PTOLEMAIS, SEPPHORIS, YODFAT, km=12))
    st.state("galilee-route", active=True, line=chain([PTOLEMAIS, SEPPHORIS, YODFAT]))
    st.put("vespasian", start=list(PTOLEMAIS), at=list(YODFAT), move="march", via=[SEPPHORIS])
    conj(st)
    st.put("josephus", at=list(YODFAT), move="march"); st.state("yodfat", active=True, state="captured", by="rome")

    st.step("tarichaea-gamla", "Tarichaea, Gamla and the north", "Summer–autumn 67 CE",
            """After a 20-day pause at Caesarea Philippi, Vespasian took Tiberias, which surrendered, and then Tarichaea, where fighting spilled onto the Sea of Galilee; Josephus reports 6,700 killed. Gamla in the southern Golan, on a steep promontory, was besieged for six weeks and fell in late October; the site has yielded armour, arrowheads and hundreds of ballista stones. Josephus says only two women survived. John of Gischala slipped out of Gush Halav during a Sabbath respite, and the town then surrendered to Titus, ending the Galilee campaign.""",
            date=when(67, 8, end=(67, 11)), camera={"center": [35.5, 32.9], "zoom": 8.8},
            entities=[ent("Vespasian", "Q1419", role="Roman commander"), ent("John of Giscala", "Q943070", role="Galilean rebel leader"), ent(*ROME, show=True)])
    st.state("front-galilee", area=hull(PTOLEMAIS, SEPPHORIS, TIBERIAS, GAMLA, GUSH, km=15))
    st.state("galilee-route", line=chain(V_GAL))
    st.put("vespasian", at=list(GUSH), move="march", via=V_GAL[3:-1])
    conj(st)
    st.state("gamla", active=True, state="destroyed"); st.state("tarichaea", active=True, state="captured", by="rome")
    st.hide("josephus")

    st.step("jerusalem-civil-war", "Zealots, Idumaeans and civil war", "Winter 67/68 – spring 68",
            """Jerusalem filled with refugees and rebels. The Zealots under Eleazar ben Simon, allied with John of Gischala, seized the Temple and chose a High Priest by lot. When Ananus rallied popular support, the Zealots wrote to the Idumaeans, who entered the city and, with the Zealots, massacred Ananus' forces and civilians; the Idumaeans killed the former High Priests Ananus ben Ananus and Joshua ben Gamla. Learning of this, Vespasian decided not to march on Jerusalem and let the factions weaken each other. In spring 68 the Sicarii raided Ein Gedi and reportedly killed 700 women and children.""",
            date=when(67, 12, end=(68, 4)), camera={"center": [35.3, 31.7], "zoom": 8.4},
            entities=[ent(*ZEALOTS, role="held the Temple"), ent(*IDUM, role="entered Jerusalem"), ent("Eleazar ben Simon", "Q2723579", role="Zealot leader"),
                      ent(*SICARII, role="raided Ein Gedi")])
    st.put("rebels-jer", at=list(JERUSALEM))
    st.put("sicarii", start=list(MASADA), at=list(EIN_GEDI), move="march"); st.put("sicarii", at=list(MASADA), move="march")
    st.state("ein-gedi", active=True, state="destroyed")
    st.hide("vespasian")

    st.step("judea-campaign", "Vespasian closes in on Judea", "Spring–summer 68",
            """In spring 68 Vespasian worked toward Jerusalem town by town, waiting on the harvest and on the rebels' infighting. He took Antipatris and reduced Thamna, stationed Legio V Macedonica at Emmaus and burned parts of Idumaea. By May or June he had camped at Corea and passed through Mabartha in Samaria to Jericho, joining the force that had taken Perea; with Jericho garrisoned, the Jordan Valley came under Roman control. Meanwhile Simon bar Giora gained strength outside Jerusalem; an Idumaean force surrendered to him without resistance, and he captured Hebron. In June 68 Nero died, beginning the war of succession known as the Year of the Four Emperors.""",
            date=when(68, 4, end=(68, 7)), camera={"center": [35.2, 31.8], "zoom": 8.6},
            entities=[ent("Vespasian", "Q1419", role="Roman commander"), ent("Simon bar Giora", "Q459257", role="rebel leader in Idumaea"), ent("Nero", "Q1413", role="died June 68"), ent(*ROME, show=True)])
    st.state("front-judea", active=True, area=hull(ANTIPATRIS, EMMAUS, NEAPOLIS, JERICHO, km=6))
    st.state("judea-route", active=True, line=chain(V_JUD))
    st.put("vespasian", start=list(CAESAREA), at=list(JERICHO), move="march", via=V_JUD[1:-1], state="ready")
    conj(st)
    st.put("simon", at=list(HEBRON), move="march", via=[(35.3, 31.4)]); conj(st)

    st.step("year-of-four-emperors", "Simon enters Jerusalem; Vespasian becomes emperor", "69 CE",
            """In April 69 rivals of John of Gischala opened Jerusalem's gates to Simon bar Giora, who held the Upper City and much of the Lower City while John kept the Temple. In June Vespasian took Gophna, Acrabetta, Bethel and Ephraim and came to Jerusalem's walls, his nearest approach. The factions burned the grain stores. Vespasian was proclaimed emperor by his troops, by Josephus' account at Caesarea, though the official account gives 1 July at Alexandria. He went to Alexandria in autumn and wintered there with Titus, to whom command in Judaea was transferred.""",
            date=when(69, 4, end=(69, 12)), camera={"center": [35.1, 31.9], "zoom": 8.2},
            entities=[ent("Vespasian", "Q1419", role="proclaimed emperor"), ent("Titus", "Q1421", role="given command in Judaea"), ent("Simon bar Giora", "Q459257", role="held much of Jerusalem"),
                      ent("John of Giscala", "Q943070", role="held the Temple")])
    st.put("simon", start=list(HEBRON), at=list(JERUSALEM), move="march", via=[(35.15, 31.65)])
    conj(st)
    st.note(CAESAREA, "Vespasian proclaimed emperor here, by Josephus' account", "event")
    st.state("front-judea", area=hull(ANTIPATRIS, EMMAUS, JERICHO, JERUSALEM, km=15))

    st.step("siege-opens", "Titus besieges Jerusalem", "Spring 70 CE",
            """Titus returned in winter 69/70 with over 48,000 troops, the legions V, X, XV and XII plus auxiliaries, and camped near Gibeah in early Nisan, choosing to attack from the north. The city was crowded with Passover pilgrims and refugees. He camped on Mount Scopus and the Mount of Olives, and the factions united only as the walls were battered. After fifteen days the Romans breached the Third Wall and then the Second. A famine began, and by Sivan a circumvallation wall had sealed the city off.""",
            date=when(70, 3, end=(70, 6)), camera={"center": [35.22, 31.8], "zoom": 10.5},
            entities=[ent("Siege of Jerusalem", "Q844886", role="siege"), ent("Titus", "Q1421", role="Roman commander"), ent(*ROME, show=True)])
    st.hide("vespasian")
    st.put("titus", start=list(CAESAREA), at=list(SCOPUS), move="march", via=T_MARCH[1:-1])
    conj(st)
    st.state("jerusalem", state="contested")

    st.step("temple-burns", "The Temple burns; the city falls", "Summer 70 CE",
            """The Antonia Fortress fell and the Romans turned on the Temple. On 10 Av the sanctuary caught fire. Josephus says Titus tried to save it, while Sulpicius Severus, reflecting a tradition often traced to Tacitus, claims he ordered its destruction; modern scholarship often favours the view that Titus authorized it, though the question remains debated. The Upper City was the last district to fall: from 20 Av the Romans built siege ramps against it, completed the works within eighteen days and launched their final assault on 7 Elul (August/September), after which resistance collapsed and the city was largely razed. John of Gischala was sentenced to life imprisonment and Simon bar Giora was brought in chains before Titus.""",
            date=when(70, 8, end=(70, 9)), camera={"center": [35.22, 31.78], "zoom": 11.2},
            entities=[ent("Second Temple", "Q728428", role="destroyed"), ent("Siege of Jerusalem", "Q844886", role="siege"), ent(*ROME, show=True)])
    st.state("jerusalem", state="destroyed"); st.state("temple", active=True, state="destroyed")
    st.put("titus", at=list(JERUSALEM), move="advance"); st.hide("simon"); st.hide("rebels-jer")

    st.step("last-strongholds", "Herodium and Machaerus", "71–72 CE",
            """In spring 71 Titus left for Rome, leaving three fortresses in rebel hands. Sextus Lucilius Bassus, the new legate, took Herodium, which appears to have fallen quickly. He then crossed the Jordan and besieged Machaerus, building a circumvallation wall and camps, traces of which survive. The defenders capitulated after watching the Romans prepare a young man who had ventured outside the fort for crucifixion. They negotiated safe passage for the Jewish defenders, and the Romans killed all non-Jews at the site except a few who escaped. Bassus then pursued rebels led by Judah ben Ari to the forest of Jardes, where 3,000 were reportedly killed. Bassus died of uncertain causes.""",
            date=when(71, 4, end=(72, 6)), camera={"center": [35.4, 31.6], "zoom": 9.2},
            entities=[ent(*ROME, show=True), ent("Sextus Lucilius Bassus", "Q1284497", role="legate of Judaea")])
    st.hide("titus")
    st.put("bassus", start=list(JERUSALEM), at=list(MACHAERUS), move="march", via=S_MARCH[:-1])
    conj(st)
    st.state("herodium", active=True, state="captured", by="rome"); st.state("machaerus", active=True, state="captured", by="rome")

    st.step("masada", "Masada", "Winter 72/73 (or 73/74)",
            """Lucius Flavius Silva led about 8,000 troops, including Legio X Fretensis and auxiliaries, against Masada, the last stronghold. When the Sicarii refused to surrender he built camps, a circumvallation wall and a siege ramp, which remain among the best-preserved Roman siege works. The siege lasted between two and six months. Josephus tells that Eleazar ben Yair urged collective suicide and that 960 of 967 inhabitants died, with two women and five children surviving in a cistern. Excavation supports much of Josephus' account of the siege, but the mass suicide remains debated.""",
            date=when(72, 12, end=(74, 4)), camera={"center": [35.35, 31.4], "zoom": 10.0},
            entities=[ent("Flavius Silva", "Q652127", role="Roman governor"), ent(*SICARII, role="defenders"), ent(*ROME, show=True)])
    st.hide("bassus")
    st.put("silva", start=list(CAESAREA), at=[35.36, 31.32], move="march", via=S_MASADA[1:-1])
    conj(st)
    st.state("masada", state="captured", by="rome")
    st.put("sicarii", at=list(MASADA), move="march")

    st.step("aftermath", "Judaea after the war", "70–73 CE",
            """Many died in battles, sieges and famine, and cities across Judaea were damaged. Jerusalem was systematically destroyed. Josephus gives 1.1 million dead in Jerusalem, widely considered exaggerated; Rogers suggests 20,000 to 30,000, and Seth Schwartz puts Judaea's population at about a million, half of it Jewish. Moshe David Herr estimates a quarter of Judaea's Jews killed and a tenth captured. Josephus' 97,000 captives has been accepted by several scholars. Yavneh and Lod remained relatively intact and Jewish life recovered, and Judaea rose in revolt again in the Bar Kokhba revolt of 132–136.""",
            date=when(73, 5), camera={"center": [35.2, 31.9], "zoom": 7.6},
            entities=[ent(*ROME, show=True), ent("Bar Kokhba Revolt", "Q334502", role="later revolt"), ent("Arch of Titus", "Q723887", role="Roman commemoration")])
    st.hide("silva"); st.hide("sicarii")

    features = [
        city("caesarea", CAESAREA, "Caesarea", name="Caesarea", qid="Q319242", kind="port"),
        city("jerusalem", JERUSALEM, "Jerusalem", name="Jerusalem", kind="city"),
        city("ptolemais", PTOLEMAIS, "Ptolemais (Akko)", name="Acre", kind="port"),
        city("sepphoris", SEPPHORIS, "Sepphoris", name="Sepphoris", kind="city"),
        city("tiberias", TIBERIAS, "Tiberias", name="Tiberias", kind="city"),
        city("tarichaea", TARICHAEA, "Tarichaea", name="Tarichaea", kind="town"),
        city("jericho", JERICHO, "Jericho", name="Jericho", kind="town"),
        city("ein-gedi", EIN_GEDI, "Ein Gedi", name="Ein Gedi", kind="village"),
        site("yodfat", YODFAT, "Siege of Yodfat, 67", "Siege of Yodfat", "Q2704829"),
        site("gamla", GAMLA, "Gamla", "Gamla", "Q1493165"),
        site("beth-horon", BETH_HORON, "Battle of Beth Horon, 66", "Battle of Beth Horon", "Q3496783"),
        site("masada", MASADA, "Masada", "Masada", None),
        site("machaerus", MACHAERUS, "Machaerus", "Machaerus", None),
        site("herodium", HERODIUM, "Herodium", "Herodium", None),
        site("temple", JERUSALEM, "Second Temple", "Second Temple", "Q728428"),
        march("gallus-route", "Gallus' march and retreat, 66", chain(G_MARCH), route_kind="campaign"),
        march("galilee-route", "Vespasian in Galilee, 67", chain(V_GAL), route_kind="campaign"),
        march("judea-route", "Vespasian in Judea, 68", chain(V_JUD), route_kind="campaign"),
        region("front-galilee", "front", "Galilee under Roman attack, 67", hull(PTOLEMAIS, SEPPHORIS, TIBERIAS, GAMLA, GUSH, km=15), side="rome"),
        region("front-judea", "front", "Judea under Roman attack, 68–69", hull(ANTIPATRIS, EMMAUS, JERICHO, JERUSALEM, km=15), side="rome"),
    ]
    return st.doc(
        schema=3, slug="first-jewishroman-war", kind="war",
        entity={"name": "First Jewish–Roman War", "wikidata": "Q202578"},
        title="First Jewish–Roman War, 66–73/74 CE", date_label="66–73/74 CE", year=66,
        period={"start": {"year": 66, "month": 5}, "end": {"year": 74, "month": 4}},
        camera={"center": [35.3, 32.2], "zoom": 7.2},
        intro="""The First Jewish–Roman War, also called the Great Jewish Revolt, was the first of three major Jewish rebellions against Rome. It began in Judaea in 66 CE after a dispute in Caesarea and the seizure of Temple funds by the governor Gessius Florus. The rebels destroyed a Roman garrison and defeated the army of Cestius Gallus at Beth Horon. Vespasian then conquered Galilee in 67, rebel factions fought each other in Jerusalem, and in 70 his son Titus took the city and the Second Temple was burned. The last strongholds, Herodium, Machaerus and Masada, fell by 73 or 74. The story follows these fronts in order.""",
        outcome="Roman victory: Jerusalem and the Second Temple were destroyed, many were killed, displaced or sold into slavery, and the Jewish polity was dissolved.",
        uncertainty="""All march lines, the front regions and unit positions between named places are reconstructions. Gamla's fall is dated to late October 67 in some accounts and to the summer of 67 in others. Roman losses in the retreat through Beth Horon are given as 5,300 infantry and 480 cavalry, or as some 6,000 killed. Casualty figures are largely Josephus' and contested: 40,000 dead at Yodfat against about 2,000 in modern estimates, and 1.1 million in Jerusalem against Rogers' 20,000 to 30,000. Why Gallus withdrew is unclear (Stern and Smallwood differ), whether Titus ordered the Temple's destruction is debated, and the Masada suicide's historicity is debated. The Upper City is said both to have been stormed on 20 Av and to have fallen to a final assault on 7 Elul, after siege ramps begun on 20 Av. Masada's siege is dated 72/73 or 73/74.""",
        legend=[{"swatch": "#b91c1c", "label": "Roman march (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Roman front (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Judean rebels", "style": "dot"}],
        sources=[{"title": "First Jewish–Roman War — Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Jewish–Roman_War", "kind": "web"}],
        sides=[{"id": "rome", "name": "Rome", "color": "#b91c1c", "polity": {"name": ROME[0], "wikidata": ROME[1]}},
               {"id": "judea", "name": "Judean rebels", "color": "#1d4ed8"}],
        units=[{"id": "gallus", "side": "rome", "kind": "army", "label": "Gallus' army"},
               {"id": "vespasian", "side": "rome", "kind": "army", "label": "Vespasian's army"},
               {"id": "titus", "side": "rome", "kind": "army", "label": "Titus' army"},
               {"id": "bassus", "side": "rome", "kind": "army", "label": "Bassus' force"},
               {"id": "silva", "side": "rome", "kind": "army", "label": "Silva's force"},
               {"id": "romans-jer", "side": "rome", "kind": "group", "label": "Jerusalem garrison"},
               {"id": "rebels-jer", "side": "judea", "kind": "group", "label": "Jerusalem rebels"},
               {"id": "josephus", "side": "judea", "kind": "group", "label": "Josephus' Galilee forces"},
               {"id": "simon", "side": "judea", "kind": "group", "label": "Simon bar Giora"},
               {"id": "sicarii", "side": "judea", "kind": "group", "label": "Sicarii"}],
        features=features,
    )
