"""Early Christianity, 30-325 — map story builder (schema 3, diffusion).
Sources: Wikipedia "Early Christianity" (History, Early centers sections), read through `brief` and `research`.
Anchors: city points from Wikidata/OSM P625 (brief and `places`); reconstructed: every route and every
spread region (hulls around named cities), the dates of Paul's journeys, and the apostolic-age movements."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

JERUSALEM = (35.234, 31.777)
DAMASCUS = (36.292, 33.513)
ANTIOCH = (36.182, 36.205)
CYPRUS = (33.9, 35.2)
EPHESUS = (27.339, 37.940)
SMYRNA = (27.128, 38.419)
NICAEA = (29.722, 40.430)
PHILIPPI = (24.285, 41.012)
THESSALONICA = (22.936, 40.640)
CORINTH = (22.879, 37.906)
ROME = (12.483, 41.893)
ALEXANDRIA = (29.893, 31.198)
CARTHAGE = (10.331, 36.855)
LYON = (4.832, 45.758)
EDESSA = (38.792, 37.160)
CTESIPHON = (44.583, 33.094)
VAGHARSHAPAT = (44.293, 40.163)
CAESAREA = (34.892, 32.502)
SALONA = (16.485, 43.544)
ARLES = (4.63, 43.68)
PAPHOS = (32.41, 34.76)
PERGA = (30.854, 36.961)
PISIDIAN_ANTIOCH = (31.189, 38.306)
ATHENS = (23.727, 37.976)
SYRACUSE = (15.293, 37.06)
PUTEOLI = (14.12, 40.82)

ROME_P = ("Roman Empire", "Q2277")
PARTHIA = ("Parthian Empire", "Q1986139")
SASANIA = ("Sasanian Empire", "Q83891")

# Acts order (Paul the Apostle article): Antioch, Cyprus to Paphos, Perga, Pisidian Antioch; then across
# Mysia to the Troad, by sea to Macedonia, Philippi, Thessalonica, Athens, Corinth. Unnamed points are
# coarse waypoints only.
PAUL1 = [ANTIOCH, CYPRUS, PAPHOS, PERGA, PISIDIAN_ANTIOCH]
PAUL2 = [PISIDIAN_ANTIOCH, (27.4, 39.85), (26.2, 39.75), (25.9, 39.65), (25.3, 40.3), (25.0, 40.8),
         PHILIPPI, THESSALONICA, ATHENS, CORINTH]
# Voyage as a prisoner from Caesarea: wrecked on Malta, then Syracuse, Rhegium, Puteoli, Rome (Acts 27-28).
PAUL3 = [CAESAREA, (33.0, 33.6), (27.0, 34.4), (24.8, 34.75), (19.0, 35.4), (14.65, 35.98), (15.3, 36.55),
         SYRACUSE, (15.6, 38.1), (15.645, 38.25), (15.66, 38.32), (14.05, 40.45), PUTEOLI,
         (14.2, 41.1), (13.7, 41.35), (13.25, 41.4), ROME]
ASIA_EARLY = hull(ANTIOCH, PERGA, PISIDIAN_ANTIOCH, (33.0, 37.6), km=45)
EAST = [ANTIOCH, EDESSA, CTESIPHON]
ARM = [EDESSA, (41.5, 38.5), VAGHARSHAPAT]
WEST = [ROME, (11.0, 43.5), (7.0, 43.8), ARLES, LYON]
AFR = [ROME, (11.5, 39.0), CARTHAGE]
ALEX = [JERUSALEM, (33.0, 31.4), ALEXANDRIA]


def build() -> dict:
    st = Story()
    rome = ent(*ROME_P, role="the empire the movement grew inside", show=True)

    st.step("jerusalem", "A Jewish sect in Jerusalem", "c. AD 30-33", """The movement began among followers of Jesus of Nazareth in Jerusalem and the Jewish world of the Holy Land. After his execution, about AD 33 by the usual reckoning, his disciples kept meeting in the city, and according to Acts the apostles led the first community there. The first believers were Jews, along with some Phoenicians, and they still prayed in Jewish places. Nothing yet marked them off as a separate religion. They were a small group in a province of the Roman Empire, tied by family, trade and worship to the Jewish communities that already ringed the eastern Mediterranean.""",
            date=when(30, end=(33,)), camera={"center": [35.2, 33.0], "zoom": 6.0},
            entities=[ent("Jerusalem", "Q1218", role="first centre", show=False), rome,
                      ent("Saint Peter", "Q33923", role="apostle"), ent("James the Just", "Q26925", role="leader of the Jerusalem church")])
    st.state("jerusalem", active=True)
    st.state("rlevant", active=True, area=hull(JERUSALEM, CAESAREA, (35.5, 32.3), km=30))
    st.put("church", start=list(JERUSALEM), at=list(JERUSALEM))

    st.step("antioch", "Dispersal to Damascus and Antioch", "c. AD 35-45", """Believers spread beyond Jerusalem, and the movement soon reached Damascus and Antioch, capital of Roman Syria, a centre of Greek culture and trade and one of the most important cities of the empire. Acts reports that it was at Antioch that the followers were first called Christians. Its church was traditionally said to have been founded by Peter, and Antioch, where the mission to the Gentiles began, became the home base for the missions of Barnabas and of Paul. According to the New Testament, Paul had been converted on the road to Damascus. Jerusalem stayed the first centre of the church.""",
            date=when(35, end=(45,)), camera={"center": [36.0, 34.8], "zoom": 6.2},
            entities=[ent("Antioch", "Q200441", role="base of the mission to the Gentiles"), ent("Damascus", "Q3766", role="early community"),
                      ent("Barnabas", "Q185856", role="missionary"), rome])
    st.state("antioch", active=True)
    st.state("damascus", active=True)
    st.state("rlevant", area=hull(JERUSALEM, CAESAREA, DAMASCUS, ANTIOCH, km=40))
    st.put("church", at=list(ANTIOCH), move="spread", via=[DAMASCUS])
    conj(st)

    st.step("asia", "Paul in Cyprus and Asia Minor", "c. AD 45-50", """Sent out by the community at Antioch, Barnabas and Paul sailed to Cyprus, Barnabas's home island, and reached Paphos. They sailed on to Perga in Pamphylia and went inland to Pisidian Antioch, where, by Acts' account, Paul announced that his mission would from then on be to the Gentiles. This first journey is traditionally dated about 46-49, and the Cyprus visit is also put in 45, so the years are approximate. About 48-50 Barnabas and Paul met the leaders of the Jerusalem church, a meeting later called the Council of Jerusalem which, according to Pauline Christians, confirmed that Gentile converts need not follow the Mosaic Law.""",
            date=when(45, end=(50,)), camera={"center": [33.5, 36.6], "zoom": 5.6},
            entities=[ent("Paul the Apostle", "Q9200", role="missionary"), ent("Barnabas", "Q185856", role="companion"),
                      ent("Anatolia", "Q51614", role="region of Paul's missionary journeys"), rome])
    st.state("paulroute", active=True, line=chain(PAUL1))
    st.state("pisidia", active=True)
    st.state("rasia", active=True, area=ASIA_EARLY)
    st.put("paul", start=list(ANTIOCH), at=list(PISIDIAN_ANTIOCH), move="march", via=PAUL1[1:-1])
    conj(st)

    st.step("greece", "Across the Aegean into Greece", "early 50s AD", """By the early 50s Paul had crossed into Europe, stopping at Philippi, then Thessalonica in Roman Macedonia, and going on to Athens and Corinth. Arriving at Corinth about 50-51, he stayed eighteen months, at first with Aquila and Priscilla, a Jewish Christian couple who had recently come from Rome; they later went with him to Ephesus and stayed there to build a strong church. Social and professional networks carried the faith: members invited interested outsiders to assemblies in private homes, and merchants took it with them on business. It appealed to women and slaves, and Christians provided services to the poor, the sick and widows.""",
            date=when(50, end=(52,)), camera={"center": [26.5, 39.0], "zoom": 5.3},
            entities=[ent("Paul the Apostle", "Q9200", role="founder of churches"), ent("Ancient Corinth", "Q1363688", role="Paul's base in Greece"),
                      ent("Philippi", "Q379652", role="often considered Christianity's first contact with Europe"), rome])
    st.state("paulroute", line=chain(PAUL1, PAUL2))
    st.state("philippi", active=True)
    st.state("corinth", active=True)
    st.state("thess", active=True)
    st.state("athens", active=True)
    st.state("ephesus", active=True)
    st.state("rasia", area=hull(ANTIOCH, PERGA, PISIDIAN_ANTIOCH, (33.0, 37.6), EPHESUS, km=45))
    st.hide("church")
    st.state("rgreece", active=True, area=hull(PHILIPPI, THESSALONICA, CORINTH, (23.7, 38.0), km=40))
    st.put("paul", at=list(CORINTH), move="march", via=PAUL2[1:-1])
    conj(st)

    st.step("rome", "Christians in Rome, and Nero's fire", "c. AD 58-68", """Paul's letter to the Romans, written from Corinth about 58, greets some fifty people by name, so the church in Rome was already large; Priscilla and Aquila had come from Rome to Corinth by about 50, so belief in Jesus there preceded Paul. Paul himself came as a prisoner: sent from Caesarea to stand trial before the emperor, he was shipwrecked on an island identified as Malta and reached Rome about 60, where Acts leaves him under house arrest for two years. After the Great Fire of 64, Nero blamed the Christians, as Tacitus reports. Historians place the martyrdom of Peter and Paul in Rome under Nero, though some doubt that Peter spent much time there. Nero was deposed in 68 and the persecution ceased.""",
            date=when(58, end=(68,)), camera={"center": [23.5, 37.5], "zoom": 4.2},
            entities=[ent("Saint Peter", "Q33923", role="traditionally martyred at Rome"), ent("Paul the Apostle", "Q9200", role="martyred at Rome"),
                      ent("Tacitus", "Q2161", role="Roman historian"), rome])
    st.state("rome", active=True)
    st.state("caesarea", active=True)
    st.state("paulrome", active=True, line=sea_chain(PAUL3))
    st.state("rrome", active=True, area=hull(ROME, (12.9, 41.5), (12.2, 42.0), km=35))
    st.hide("paul")
    st.put("prisoner", start=list(CAESAREA), at=list(ROME), move="sail", via=PAUL3[1:-1])
    conj(st)

    st.step("year70", "Jerusalem falls", "AD 70", """In 66 the Jews revolted against Rome, and in 70, after a brutal siege, the Romans took Jerusalem and destroyed the city and the Temple. A tradition recorded by Eusebius says the Jerusalem church had fled to Pella at the outbreak of the revolt, but modern scholars question it, and the community's fate is uncertain. By 135 it was back in the city, though these disruptions appear to have weakened its influence in the wider movement. In the 130s Hadrian refounded Jerusalem as Aelia Capitolina. The scattered groups kept in touch through letters, visits from travelling preachers and shared texts rather than through any single centre.""",
            date=when(70), camera={"center": [32.0, 34.0], "zoom": 5.0},
            entities=[ent("Siege of Jerusalem", "Q844886", role="the Roman siege"), ent("First Jewish-Roman War", "Q202578", role="the revolt"),
                      ent("Aelia Capitolina", "Q1250874", role="the later Roman colony"), rome])
    st.state("jerusalem", state="destroyed")
    st.state("caesarea", active=False)
    st.hide("prisoner")

    st.step("domitian", "Persecution and the churches of Asia", "AD 81-96", """Under Domitian a new persecution was authorised, and it was at this time that the Book of Revelation, which names seven churches of Asia, was written by John of Patmos, whom modern scholars distinguish from the apostle. The tradition of John the Apostle was strong in the province of Asia, and Polycarp, later bishop of Smyrna, reportedly knew him personally. Tacitus wrote that Christians were despised for their "hatred of humankind", which could refer to their refusal to join social life tied to pagan worship or to worship the emperor. The historian Keith Hopkins estimated that around AD 100 there were about 7,000 Christians in an empire of some 60 million.""",
            date=when(81, end=(96,)), camera={"center": [28.5, 38.0], "zoom": 5.4},
            entities=[ent("John the Apostle", "Q44015", role="traditionally linked to Ephesus"), ent("Polycarp", "Q192371", role="bishop of Smyrna"), rome])
    st.state("smyrna", active=True)
    st.state("rasia", area=hull(ANTIOCH, SMYRNA, EPHESUS, NICAEA, km=60))

    st.step("alexandria", "Alexandria, Gaul and the west", "2nd century", """In the second century Christianity put down roots in the great cities. Alexandria, with its large Jewish population and its libraries, became a centre of learning that produced church fathers such as Clement and Origen. In the west, communities grew along the Rhone: Irenaeus, who came from Smyrna, was bishop of Lyon late in the century, and a persecution broke out there in 177. The routes drawn here are reconstructed: the sources name the cities and persons but not the paths by which the faith arrived.""",
            date=when(100, end=(199,)), camera={"center": [17.0, 38.5], "zoom": 3.9},
            entities=[ent("Alexandria", "Q87", role="centre of Christian learning"), ent("Polycarp", "Q192371", role="link with Irenaeus's Smyrna"), rome])
    st.state("alexandria", active=True)
    st.state("lyon", active=True)
    st.state("routealex", active=True, line=chain(ALEX))
    st.state("routewest", active=True, line=chain(WEST))
    st.state("regypt", active=True, area=hull(ALEXANDRIA, (31.0, 30.0), (30.2, 31.5), km=45))
    st.state("rgaul", active=True, area=hull(ARLES, LYON, (5.0, 44.5), km=50))
    st.put("mission", start=list(ROME), at=list(LYON), move="spread", via=WEST[1:-1])
    conj(st)

    st.step("edessa", "Edessa and the Church of the East", "c. AD 200", """East of Antioch, where the mission to the Gentiles began, Christianity reached Edessa, a city on the main trade routes of the Fertile Crescent and for centuries the capital of a small kingdom between Rome and Parthia. Its church traced its origin to the Apostolic Age, a Christian council met there as early as 197, and its royal house became Christian shortly after 201 or even earlier. The Church of the East grew in the buffer zone between the Parthian and Roman empires. The Parthian rulers were on the whole tolerant, and so at first were the Sasanians, from 224, though they later made Zoroastrianism the state religion and Christians faced growing repression.""",
            date=when(201, end=(224,)), camera={"center": [40.5, 36.0], "zoom": 5.4},
            entities=[ent(*PARTHIA, role="eastern neighbour", show=True), ent(*SASANIA, role="Persian empire from 224", show=False), rome])
    st.state("edessa", active=True)
    st.state("routeeast", active=True, line=chain(EAST))
    st.state("redessa", active=True, area=hull(EDESSA, (39.5, 36.5), (40.5, 37.8), (41.5, 36.9), km=50))
    st.state("rpersia", active=True, area=hull(CTESIPHON, (43.5, 34.5), (45.5, 34.0), km=50))
    st.hide("mission")
    st.put("east", start=list(ANTIOCH), at=list(EDESSA), move="spread")
    conj(st)

    st.step("carthage", "Carthage and Roman Africa", "c. 200-258", """In the Roman province of Africa, south across the sea from Rome, Carthage gave the early church the Latin fathers Tertullian and Cyprian. Tertullian, the first to use Latin extensively in theology, has been called the father of Latin Christianity; Perpetua and Felicitas died about 203; and Cyprian, bishop of Carthage, was among the Christians executed in 258 for refusing to worship the Roman gods as the emperor Valerian ordered. The Church of Carthage was to the early African church what Rome was to Italy, and the city hosted several councils. The line from Rome is a reconstructed sea link, not a recorded path.""",
            date=when(203, end=(258,)), camera={"center": [15.0, 38.0], "zoom": 4.4},
            entities=[rome])
    st.state("carthage", active=True)
    st.hide("east")
    st.state("routeafr", active=True, line=chain(AFR))
    st.state("rafrica", active=True, area=hull(CARTHAGE, (9.5, 37.3), (10.8, 36.4), (10.0, 35.8), km=50))

    st.step("armenia", "Armenia adopts the faith", "AD 301", """In 301 Christianity became the official religion of the Kingdom of Armenia, while it was still illegal in the Roman Empire. According to church tradition, Gregory the Illuminator founded the Armenian church after the conversion of Tiridates III, Armenia's first Christian king, who reigned from 298 to 330, and the church traces its origins to the missions of the apostles Bartholomew and Thaddeus. Armenia has long been called the first Christian kingdom, but according to some scholars that claim relies on a source by Agathangelos which has recently been redated, casting some doubt. The route from Edessa is a reconstruction, not a recorded path.""",
            date=when(301), camera={"center": [42.5, 38.5], "zoom": 5.4},
            entities=[ent(*SASANIA, role="neighbouring empire", show=True), rome])
    st.state("armenia", active=True)
    st.state("routearm", active=True, line=chain(ARM))
    st.state("rarmenia", active=True, area=hull(VAGHARSHAPAT, (43.0, 39.0), (45.0, 39.6), (44.2, 41.0), km=60))

    st.step("nicaea", "Arles, Georgia and Nicaea", "AD 314-325", """In 314 a council met at Arles, considered a forerunner of the ecumenical councils, and a synod was held at Ancyra in Asia Minor. In 319 Christianity became the state religion of Kartli, or Iberia, in Georgia, a conversion credited to a Greek woman, St Nino of Cappadocia. In 325 the emperor Constantine called the first ecumenical council at Nicaea, which recognised the bishops of Alexandria, Rome and Antioch as holding authority over the neighbouring territories. Eusebius, the first major church historian, was then bishop of Caesarea. The council marks the end of the early Christian era, by which time Christianity reached from Gaul to Mesopotamia and the Caucasus.""",
            date=when(314, end=(325,)), camera={"center": [22.0, 40.0], "zoom": 3.6},
            entities=[ent("Eusebius of Caesarea", "Q142999", role="church historian of the era"), ent("Alexandria", "Q87", role="confirmed authority over Egypt"), rome])
    st.state("nicaea", active=True)
    st.state("arles", active=True)
    st.state("rgeorgia", active=True, area=hull((44.8, 41.9), (43.5, 42.0), (44.5, 41.2), km=50))

    features = [
        city("jerusalem", JERUSALEM, "Jerusalem", name="Jerusalem", qid="Q1218", kind="city"),
        city("antioch", ANTIOCH, "Antioch", name="Antioch", qid="Q200441", kind="city"),
        city("damascus", DAMASCUS, "Damascus", name="Damascus", qid="Q3766", kind="city"),
        city("ephesus", EPHESUS, "Ephesus", name="Ephesus", kind="city"),
        city("pisidia", PISIDIAN_ANTIOCH, "Pisidian Antioch", name="Pisidian Antioch", kind="city"),
        city("caesarea", CAESAREA, "Caesarea", name="Caesarea Maritima", kind="port"),
        city("smyrna", SMYRNA, "Smyrna", name="Smyrna", kind="city"),
        city("philippi", PHILIPPI, "Philippi", name="Philippi", qid="Q379652", kind="city"),
        city("thess", THESSALONICA, "Thessalonica", name="Thessalonica", kind="city"),
        city("corinth", CORINTH, "Corinth", name="Ancient Corinth", qid="Q1363688", kind="city"),
        city("athens", ATHENS, "Athens", name="Athens", kind="city"),
        city("rome", ROME, "Rome", name="Rome", kind="city"),
        city("alexandria", ALEXANDRIA, "Alexandria", name="Alexandria", qid="Q87", kind="port"),
        city("lyon", LYON, "Lyon", name="Lyon", kind="city"),
        city("arles", ARLES, "Arles", name="Arles", kind="city"),
        city("edessa", EDESSA, "Edessa", name="Edessa", kind="city"),
        city("carthage", CARTHAGE, "Carthage", name="Carthage", kind="port"),
        city("armenia", VAGHARSHAPAT, "Vagharshapat", name="Vagharshapat", kind="city"),
        city("nicaea", NICAEA, "Nicaea", name="Nicaea", kind="city"),
        march("paulroute", "Paul's journeys (order of Acts)", chain(PAUL1), route_kind="migration"),
        march("paulrome", "Paul's voyage to Rome (Acts)", sea_chain(PAUL3), route_kind="migration"),
        march("routealex", "Egypt link", chain(ALEX), route_kind="migration"),
        march("routewest", "Westward link", chain(WEST), route_kind="migration"),
        march("routeeast", "Eastward link", chain(EAST), route_kind="migration"),
        march("routeafr", "Link to Africa", chain(AFR), route_kind="migration"),
        march("routearm", "Link to Armenia", chain(ARM), route_kind="migration"),
        region("rlevant", "spread", "Levant, c. 30-45", hull(JERUSALEM, CAESAREA, (35.5, 32.3), km=30), side="c"),
        region("rasia", "spread", "Asia Minor", ASIA_EARLY, side="c"),
        region("rgreece", "spread", "Greece and Macedonia", hull(PHILIPPI, THESSALONICA, CORINTH, km=40), side="c"),
        region("rrome", "spread", "Rome", hull(ROME, (12.9, 41.5), (12.2, 42.0), km=35), side="c"),
        region("regypt", "spread", "Egypt", hull(ALEXANDRIA, (31.0, 30.0), (30.2, 31.5), km=45), side="c"),
        region("rgaul", "spread", "Rhone valley", hull(ARLES, LYON, (5.0, 44.5), km=50), side="c"),
        region("redessa", "spread", "Osrhoene", hull(EDESSA, (39.5, 36.5), (40.5, 37.8), km=50), side="c"),
        region("rpersia", "spread", "Church of the East", hull(CTESIPHON, (43.5, 34.5), (45.5, 34.0), km=50), side="c"),
        region("rafrica", "spread", "Roman Africa", hull(CARTHAGE, (9.5, 37.3), (10.8, 36.4), km=50), side="c"),
        region("rarmenia", "spread", "Armenia", hull(VAGHARSHAPAT, (43.0, 39.0), (45.0, 39.6), km=60), side="c"),
        region("rgeorgia", "spread", "Kartli", hull((44.8, 41.9), (43.5, 42.0), (44.5, 41.2), km=50), side="c"),
    ]
    return st.doc(
        schema=3, slug="early-christianity", kind="diffusion",
        entity={"name": "Early Christianity", "wikidata": "Q51644"},
        title="Early Christianity, 30-325", date_label="AD 30-325", year=30,
        period={"start": {"year": 30}, "end": {"year": 325}},
        camera={"center": [25.0, 38.5], "zoom": 3.8},
        intro="""Early Christianity is the era from the first followers of Jesus in Jerusalem to the First Council of Nicaea in 325. It began among Jews in the Holy Land and spread first through the established Jewish centres of the eastern Mediterranean diaspora. Missionaries such as Paul, merchants travelling on business, and ordinary members who invited friends to house assemblies carried it to Antioch, Asia Minor, Greece and Rome. By the end of the first century it had reached Alexandria, and later it took root in Gaul, Carthage, Edessa and Armenia. It grew despite sporadic persecution. Letters, visits and shared texts held the scattered churches together. This map traces the spread by city and region.""",
        outcome="By 325 Christian communities stood from Gaul and Africa to Mesopotamia and Armenia, and bishops of the great cities met together at Nicaea.",
        uncertainty="""The start year of 30 is a round figure for the first followers; the source dates Jesus' death to about 33. Every route and spread region is reconstructed: the lines join named cities and say nothing of the actual paths, and the regions are hulls around cities, not measured areas. Paul's line joins the stops Acts names in order and leaves out his returns to Antioch and Jerusalem; its years are approximate: the first journey is traditionally dated 46-49, while the Cyprus visit is also put in 45. Exactly when Christians first appeared in Rome is difficult to determine, and the apostolic foundations claimed for churches such as Edessa and Armenia are traditions. The claim that Armenia was the first Christian kingdom relies, according to some scholars, on a source by Agathangelos that has recently been redated. Numbers, such as Hopkins's estimate of about 7,000 Christians by AD 100, are estimates.""",
        legend=[{"swatch": "#7c3aed", "label": "Spread of Christianity (reconstructed)", "style": "fill"},
                {"swatch": "#7c3aed", "label": "Missionary and connecting routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Early Christianity — Wikipedia", "url": "https://en.wikipedia.org/wiki/Early_Christianity", "kind": "web"},
                 {"title": "Paul the Apostle — Wikipedia", "url": "https://en.wikipedia.org/wiki/Paul_the_Apostle", "kind": "web"}],
        sides=[{"id": "c", "name": "Christian communities", "color": "#7c3aed"},
               {"id": "r", "name": "Roman Empire", "color": "#b91c1c", "polity": {"name": ROME_P[0], "wikidata": ROME_P[1]}}],
        units=[{"id": "church", "side": "c", "kind": "group", "label": "First believers"},
               {"id": "paul", "side": "c", "kind": "expedition", "label": "Paul's mission"},
               {"id": "mission", "side": "c", "kind": "group", "label": "Missionaries and merchants"},
               {"id": "prisoner", "side": "c", "kind": "expedition", "label": "Paul, sent to Rome"},
               {"id": "east", "side": "c", "kind": "group", "label": "Mission to the east"}],
        features=features,
    )
