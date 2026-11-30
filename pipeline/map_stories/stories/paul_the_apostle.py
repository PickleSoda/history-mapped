"""Paul the Apostle's missionary journeys, AD 46-62 — map story builder (schema 3, exploration).
Sources: Wikipedia 'Paul the Apostle' (sections on the three journeys, the last visit to Jerusalem, Rome), read through brief/research.
Anchors: Ephesus, Tarsus, Damascus, Corinth, Caesarea, Philippi, Malta, Rome from their P625 (brief); other towns are
approximate positions of the ancient sites, marked conjectural. Reconstructed: every route line, the sea legs and the dates,
which follow the Acts chronology as the article gives it (the first journey is undated there; AD 46-48 is the span's convention)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

ANTIOCH = (36.16, 36.20)
SELEUCIA = (35.93, 36.12)
SALAMIS = (33.90, 35.18)
PAPHOS = (32.41, 34.76)
PERGA = (30.85, 36.96)
PISIDIAN = (31.19, 38.30)
ICONIUM = (32.48, 37.87)
LYSTRA = (32.45, 37.58)
DERBE = (33.37, 37.35)
TARSUS = (34.90, 36.917)
TROAS = (26.14, 39.76)
PHILIPPI = (24.285, 41.012)
THESSALONICA = (22.94, 40.64)
BEREA = (22.20, 40.52)
ATHENS = (23.73, 37.97)
CORINTH = (22.879, 37.906)
EPHESUS = (27.339, 37.941)
MILETUS = (27.28, 37.53)
TYRE = (35.20, 33.27)
CAESAREA = (34.892, 32.501)
JERUSALEM = (35.23, 31.78)
DAMASCUS = (36.292, 33.513)
FAIR_HAVENS = (24.80, 34.93)
MALTA = (14.40, 35.95)
SYRACUSE = (15.29, 37.07)
RHEGIUM = (15.65, 38.11)
PUTEOLI = (14.12, 40.82)
ROME = (12.483, 41.893)
ATTALIA = (30.70, 36.885)
CENCHREAE = (22.99, 37.88)
NEAPOLIS = (24.41, 40.94)
MYRA = (29.98, 36.15)

# Sea legs keep off the land: round Cyprus, Thasos, Euboea, Aegina, Kea, Andros, Samos, Kos, Rhodes, Crete and Cape Passero.
J1_SEA1 = [SELEUCIA, (35.2, 35.9), SALAMIS]
J1_CYP = [SALAMIS, (33.0, 34.9), PAPHOS]
J1_SEA2 = [PAPHOS, (31.5, 35.8), PERGA]
J1_LAND = [PERGA, PISIDIAN, ICONIUM, LYSTRA, DERBE]
J1_BACK = [DERBE, LYSTRA, ICONIUM, PISIDIAN, PERGA, ATTALIA, (30.9, 36.6), (32.0, 36.2), (32.8, 35.75), (34.5, 36.05), SELEUCIA, ANTIOCH]
J2_LAND = [ANTIOCH, TARSUS, (34.8, 37.3), DERBE, LYSTRA]
J2_W = [LYSTRA, ICONIUM, (29.0, 39.0), TROAS]
CROSSING = [(25.95, 39.72), (25.6, 40.0), (25.55, 40.38), (24.95, 40.75), (24.7, 40.82)]
J2_SEA = [TROAS, *CROSSING, NEAPOLIS]
J2_MAC = [NEAPOLIS, PHILIPPI, THESSALONICA, BEREA]
J2_ATH = [BEREA, (22.62, 40.35), (23.1, 40.0), (23.55, 39.6), (23.6, 39.32), (23.8, 39.1), (23.95, 38.95), (24.75, 38.3),
          (24.68, 38.07), (24.2, 37.68), (23.85, 37.62), (23.62, 37.93), ATHENS, CORINTH]
SOUTH_ASIA = [(27.15, 37.15), (27.2, 36.95), (27.3, 36.72), (27.6, 36.5), (28.35, 36.5), (28.6, 36.3)]
J2_BACK = [CORINTH, CENCHREAE, (23.3, 37.8), (23.55, 37.82), (23.85, 37.62), (24.2, 37.58), (24.22, 37.75), (24.55, 37.85),
           (24.65, 38.07), (25.5, 38.1), (26.4, 37.9), (27.0, 37.85), (27.2, 37.92), EPHESUS, (27.15, 37.8), (27.0, 37.55),
           *SOUTH_ASIA, (34.6, 32.6), CAESAREA, TYRE, (35.5, 33.9), (35.85, 34.45), (35.8, 35.5), SELEUCIA, ANTIOCH]
J3_LAND = [ANTIOCH, TARSUS, DERBE, ICONIUM, (29.5, 38.2), EPHESUS]
J3_MAC = [EPHESUS, (27.15, 38.42), (27.18, 39.12), (26.6, 39.55), TROAS, *CROSSING, NEAPOLIS, PHILIPPI, THESSALONICA, CORINTH]
J3_BACK = [CORINTH, THESSALONICA, PHILIPPI, NEAPOLIS, *reversed(CROSSING), TROAS, (26.0, 39.55), (26.3, 39.42), (26.7, 39.2),
           (26.7, 38.75), (26.3, 38.65), (26.2, 38.2), (26.5, 37.85), (26.6, 37.63), (27.1, 37.55), MILETUS, (27.1, 37.55),
           *SOUTH_ASIA, (34.9, 33.3), TYRE, CAESAREA, JERUSALEM]
VOY1 = [CAESAREA, (34.75, 33.0), (35.2, 33.6), (35.0, 35.0), (34.9, 35.9), (33.5, 35.85), (32.4, 35.9), (31.0, 36.2), (30.4, 36.05),
        MYRA, (29.5, 36.0), (28.4, 35.95), (27.5, 35.65), (27.4, 35.3), (26.5, 34.85), (25.5, 34.82), FAIR_HAVENS]
VOY2 = [FAIR_HAVENS, (24.3, 34.7), (22.0, 34.3), (18.0, 34.2), (14.75, 35.9), (14.45, 36.0), MALTA]
VOY3 = [MALTA, (15.3, 36.65), SYRACUSE, RHEGIUM, (14.1, 40.5), PUTEOLI]
VOY4 = [PUTEOLI, ROME]

PAUL = ("Paul the Apostle", "Q9200")


def build() -> dict:
    st = Story()
    P = [ent(*PAUL, role="apostle to the Gentiles")]

    st.step("antioch", "From Antioch", "About AD 46", """Antioch on the Orontes, home to a large Jewish community and many Gentile God-fearers, was where the mission to the Gentiles began. Paul, already some years a believer and a former persecutor, was fetched there by Barnabas. Around 45 to 46 the pair carried famine relief from the Antioch community to Jerusalem, and then the congregation sent them out. They went down to the port of Seleucia and took ship, with John Mark, Barnabas's cousin or nephew. At first the journey was led by Barnabas.""",
            date=when(46, 1, end=(46, 6)), camera={"center": [34.5, 35.5], "zoom": 5.6},
            entities=P)
    st.state("route", active=True, line=chain(J1_SEA1[:2]))
    st.state("antioch", active=True)
    st.put("paul", start=list(ANTIOCH), at=list(SELEUCIA), move="march")

    st.step("cyprus", "Across Cyprus", "AD 46–47", """Cyprus, Barnabas's home, was the first destination. They landed at Salamis and preached in the synagogues, then went through the island to Paphos. There, in the account of Acts, the Roman proconsul Sergius Paulus asked to hear them; a sorcerer named Elymas opposed them, Paul denounced him, and Elymas was struck temporarily blind, after which the proconsul believed. From this point Acts calls him Paul rather than Saul and generally names him before Barnabas. From Paphos the party sailed north-west to the mainland.""",
            date=when(46, 7, end=(47, 3)), camera={"center": [33.5, 35.6], "zoom": 6.2},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP))
    st.state("salamis", active=True)
    st.state("paphos", active=True)
    st.put("paul", at=list(PAPHOS), move="sail", via=[SALAMIS])
    conj(st)

    st.step("galatia", "Into Asia Minor", "AD 47–48", """From Paphos they sailed to Perga in Pamphylia, where John Mark left and went back to Jerusalem. The others went on to Pisidian Antioch, where Paul spoke in the synagogue and, when some influential Jews spoke against them, announced that his mission would now be to the Gentiles. Persecution drove them from Iconium to Lystra, where Paul was stoned and left for dead, and they went on to Derbe in Lycaonia. They then retraced their road, strengthening the new churches, and from Attalia sailed to Seleucia and so back to Antioch. Pisidian Antioch, Iconium, Lystra and Derbe lay in the Roman province of Galatia, and theirs may be the churches Paul later addressed in his letter to the Galatians, though scholars debate whether that letter went to them or to the Celtic Galatians of central Anatolia.""",
            date=when(47, 4, end=(48, 12)), camera={"center": [32.5, 37.4], "zoom": 5.8},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK))
    st.state("pisidian", active=True)
    st.state("lystra", active=True)
    st.put("paul", at=list(ANTIOCH), move="march", via=[PERGA, PISIDIAN, ICONIUM, LYSTRA, DERBE, LYSTRA, ICONIUM, PISIDIAN, ATTALIA,
                                                        (32.0, 36.2), (32.8, 35.75), (34.5, 36.05), SELEUCIA])
    conj(st)

    st.step("council", "The Jerusalem question", "About AD 49", """The new congregations were largely Gentile, and men who came down from Judea insisted that converts be circumcised. Paul and Barnabas went up to Jerusalem to meet James, Peter and John, the "Pillars" of the church. The meeting, known as the Council of Jerusalem, decided that Gentile believers need not be circumcised or keep the law of Moses, though they were to avoid food offered to idols, blood, strangled meat and sexual immorality. Most scholars identify it with the meeting Paul describes in his letter to the Galatians, though some doubt that the two are the same. Back in Antioch Paul confronted Peter, and Barnabas with him, over Peter's refusal to eat with Gentile Christians, and then a sharp dispute over John Mark parted Paul from Barnabas.""",
            date=when(49, 1, end=(49, 10)), camera={"center": [35.6, 33.8], "zoom": 5.8},
            entities=P + [ent("Peter", "Q33923", role="a pillar of the Jerusalem church"),
                          ent("James the Just", "Q26925", role="head of the Jerusalem community")])
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK))
    st.state("jerusalem", active=True)
    st.put("paul", at=list(JERUSALEM), move="march", via=[(35.4, 34.6), (35.5, 33.0)])
    conj(st)

    st.step("second", "Back to Galatia", "Autumn AD 49–50", """Paul left in late autumn with Silas, as Barnabas had taken Mark to Cyprus. By land they passed through Syria and Cilicia, calling at Tarsus, Paul's birthplace, then revisited Derbe and Lystra, and at Lystra took on the young disciple Timothy. Plans to preach in the south-west of Asia Minor came to nothing: in Acts they are kept from the road west to Smyrna and the road north to Bithynia, and follow the road to Troas, a port on the Aegean. There Paul had a night vision of a man of Macedonia begging him to come over and help, and the party set out for Europe.""",
            date=when(49, 11, end=(50, 4)), camera={"center": [31.5, 37.8], "zoom": 5.2},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W))
    st.state("tarsus", active=True)
    st.state("troas", active=True)
    st.put("paul", start=list(JERUSALEM), at=list(TROAS), move="march", via=[ANTIOCH, TARSUS, DERBE, LYSTRA, ICONIUM, (29.0, 39.0)])
    conj(st)

    st.step("macedonia", "Philippi to Berea", "AD 50", """From Troas the party sailed by way of Samothrace to Neapolis and went on by the Via Egnatia to Philippi, a Roman colony, where Paul is believed to have preached for the first time on European soil. Acts tells of the baptism of Lydia, a purple-cloth merchant, and of Paul and Silas being jailed after Paul cast a spirit of divination out of a servant girl; an earthquake broke open the prison, and the jailer was converted. When the magistrates sent word to release them, Paul revealed that he was a Roman citizen, and the magistrates came to apologise to him. At Thessalonica a mob was raised against Paul and Silas, and they were sent away by night to Berea. When Jews from Thessalonica stirred up the crowds there too, Paul was sent to the coast and went on to Athens. In his letter to the Philippians he later thanks that church for its support.""",
            date=when(50, 5, end=(50, 10)), camera={"center": [24.6, 40.4], "zoom": 6.3},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC))
    st.state("philippi", active=True)
    st.state("thessalonica", active=True)
    st.put("paul", at=list(BEREA), move="march", via=J2_SEA[1:] + J2_MAC[1:-1])
    conj(st)

    st.step("athens-corinth", "Athens and Corinth", "AD 50–52", """In Athens Paul preached daily in the synagogue and in the agora, and was taken before the court of the Areopagus. He moved on to Corinth, where he met Priscilla and Aquila, worked with them as a tent-maker, and stayed eighteen months, founding the church there. 1 Thessalonians, usually dated to this stay, is one of the earliest surviving Christian texts. When the Jews of Corinth brought Paul before the proconsul Gallio, Gallio dismissed the charge. His term of office, dated to 51–52, makes this the most accurately known date in Paul's life.""",
            date=when(50, 11, end=(52, 4)), camera={"center": [23.5, 38.6], "zoom": 6.6},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH))
    st.state("athens", active=True)
    st.state("corinth", active=True)
    st.put("paul", at=list(CORINTH), move="sail", via=J2_ATH[1:-1])
    conj(st)

    st.step("return", "Ephesus and home", "AD 52", """In 52 Paul left Corinth, sailing from its port of Cenchreae with Priscilla and Aquila as far as Ephesus, where the couple stayed. He went on alone to Caesarea to greet the church there, then travelled north to Antioch, where he stayed for some time. This ended the second journey. Some New Testament texts suggest that he also visited Jerusalem for one of the Jewish feasts, possibly Pentecost; the textual critic Henry Alford and others consider that reference genuine.""",
            date=when(52, 5, end=(52, 9)), camera={"center": [30.0, 36.5], "zoom": 4.9},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH, J2_BACK))
    st.state("ephesus", active=True)
    st.state("caesarea", active=True)
    st.put("paul", at=list(ANTIOCH), move="sail", via=J2_BACK[1:-1])
    conj(st)

    st.step("ephesus", "Three years in Ephesus", "AD 53–56", """Paul travelled all around Galatia and Phrygia again, strengthening the believers, and then settled at Ephesus, the capital of the province of Asia, for almost three years, probably working again as a tent-maker. Acts reports healings and exorcisms there. From Ephesus he organised missionary work in other regions and wrote letters to the church at Corinth, whose congregation was troubled by divisions. He left after a silversmith named Demetrius stirred up a crowd against him, saying his preaching threatened the trade in silver shrines of Artemis; the pro-Artemis riots that followed involved much of the city.""",
            date=when(53, 1, end=(56, 3)), camera={"center": [28.5, 38.0], "zoom": 6.4},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH, J2_BACK, J3_LAND))
    st.put("paul", at=list(EPHESUS), move="march", via=[TARSUS, DERBE, ICONIUM, (29.5, 38.2)])
    conj(st)

    st.step("greece", "Macedonia and Greece", "AD 56–57", """After the riot Paul went through Macedonia into Achaea and stayed three months in Greece, probably at Corinth. Commentators generally agree that he dictated the letter to the Romans there, preparing the church in Rome for a visit on his way to Spain. In it he says he had been to Illyricum, which may mean Illyria Graeca, then part of the province of Macedonia. He was also bringing money from the Gentile churches to the community in Jerusalem. He meant to go on to Syria, but went back through Macedonia instead, reportedly because of a plot against him.""",
            date=when(56, 4, end=(57, 3)), camera={"center": [24.5, 39.5], "zoom": 5.8},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH, J2_BACK, J3_LAND, J3_MAC))
    st.state("philippi", active=True)
    st.put("paul", at=list(CORINTH), move="march", via=J3_MAC[1:-1])
    conj(st)

    st.step("arrest", "Arrest in Jerusalem", "AD 57–59", """Paul went back through Macedonia and, by way of Philippi, Troas, Miletus, Rhodes and Tyre, came to Caesarea and then reached Jerusalem in 57 with the collection. Jews from Asia accused him of bringing Gentiles into the temple; a mob dragged him out, and Roman soldiers took him into custody. After forty men swore an oath to kill him, he was sent under armed escort to the governor Felix at Caesarea. Felix held him there two years, and when Festus succeeded Felix, Paul used his right as a Roman citizen to appeal to the emperor.""",
            date=when(57, 4, end=(59, 7)), camera={"center": [34.0, 33.5], "zoom": 6.0},
            entities=P + [ent("Antonius Felix", "Q316915", role="Roman governor who held him")])
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH, J2_BACK, J3_LAND, J3_MAC, J3_BACK))
    st.state("jerusalem", active=True)
    st.put("paul", at=list(CAESAREA), move="sail", via=J3_BACK[1:])
    conj(st)

    st.step("shipwreck", "Storm and shipwreck", "AD 59–60", """Paul sailed from Caesarea as a prisoner in the charge of a centurion named Julius, first in a coasting ship along the shores of Asia Minor; at Myra the party changed ships, and the second came from Alexandria. They reached Fair Havens on the south coast of Crete, a poor shelter for the winter, and against Paul's advice set out west along the coast for a better harbour at Phoenix. A north-easterly gale, the Euraquilo, caught the ship and drove it across the open sea; after fourteen days without eating, the sailors ran it aground and it broke up off Malta. All aboard reached land safely. Tradition places the wreck at St Paul's Bay.""",
            date=when(59, 8, end=(60, 2)), camera={"center": [22.0, 36.0], "zoom": 4.4},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH, J2_BACK, J3_LAND, J3_MAC, J3_BACK))
    st.state("malta", active=True)
    st.state("voyage", active=True, line=chain(VOY1, VOY2))
    st.put("paul", at=list(MALTA), move="sail", via=VOY1[1:] + VOY2[1:-1])
    conj(st)

    st.step("rome", "To Rome", "AD 60–62", """After three months on Malta, Paul sailed in an Alexandrian ship that had wintered at the island, calling at Syracuse and Rhegium, and landed at Puteoli. Believers from Rome came out to escort him along the Appian Way into the city. Acts ends with him spending two years under house arrest in his rented home, preaching unhindered while he awaited trial. The book does not report his trial or his death. Later writers place his death in Rome under Nero; Jerome says he was beheaded and buried on the Via Ostiensis, a later legend sets his martyrdom at Aquae Salviae on the Via Laurentina, and the Basilica of Saint Paul Outside the Walls stands where tradition places his burial.""",
            date=when(60, 5, end=(62, 12)), camera={"center": [14.5, 39.0], "zoom": 5.4},
            entities=P + [ent("Nero", "Q1413", role="emperor to whom he appealed"),
                          ent("Rome", "Q220", role="end of the journey")])
    st.state("voyage", line=chain(VOY1, VOY2, VOY3, VOY4))
    st.state("rome", active=True)
    st.put("paul", at=list(ROME), move="sail", via=VOY3[1:])
    conj(st)

    features = [
        city("antioch", ANTIOCH, "Antioch", name="Antioch on the Orontes", kind="city"),
        city("salamis", SALAMIS, "Salamis", name="Salamis", kind="port"),
        city("paphos", PAPHOS, "Paphos", name="Paphos", kind="port"),
        city("pisidian", PISIDIAN, "Pisidian Antioch", name="Pisidian Antioch", kind="city"),
        city("lystra", LYSTRA, "Lystra", name="Lystra", kind="town"),
        city("jerusalem", JERUSALEM, "Jerusalem", name="Jerusalem", kind="city"),
        city("tarsus", TARSUS, "Tarsus", name="Tarsus", qid="Q134287", kind="city"),
        city("troas", TROAS, "Troas", name="Troas", kind="port"),
        city("philippi", PHILIPPI, "Philippi", name="Philippi", qid="Q379652", kind="city"),
        city("thessalonica", THESSALONICA, "Thessalonica", name="Thessalonica", kind="city"),
        city("athens", ATHENS, "Athens", name="Athens", kind="city"),
        city("corinth", CORINTH, "Corinth", name="Corinth", qid="Q1363688", kind="city"),
        city("ephesus", EPHESUS, "Ephesus", name="Ephesus", qid="Q47611", kind="city"),
        city("caesarea", CAESAREA, "Caesarea", name="Caesarea Maritima", qid="Q319242", kind="port"),
        city("malta", MALTA, "Malta", name="Malta", qid="Q193896", kind="port"),
        city("rome", ROME, "Rome", name="Rome", qid="Q220", kind="city"),
        march("route", "Paul's three journeys, AD 46–57 (reconstructed)", chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH, J2_BACK, J3_LAND, J3_MAC, J3_BACK), route_kind="pilgrimage"),
        march("voyage", "Voyage to Rome, AD 59–60 (reconstructed)", sea_chain(VOY1, VOY2, VOY3, VOY4), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="paul-the-apostle", kind="exploration",
        entity={"name": "Paul the Apostle", "wikidata": "Q9200"},
        title="Paul's missionary journeys, AD 46–62", date_label="AD 46–62", year=46,
        period={"start": {"year": 46, "month": 1}, "end": {"year": 62, "month": 12}},
        camera={"center": [28.0, 37.5], "zoom": 4.2},
        intro="""Paul of Tarsus, a former persecutor of Jesus's followers, became one of the most important figures of the Apostolic Age and founded Christian communities in Asia Minor and Europe. Acts arranges his missionary journeys into three accounts, followed by an arrest in Jerusalem and a voyage as a prisoner to Rome. This story follows those accounts and his own letters from about AD 46 to about 62. The journeys led through Cyprus, the Anatolian plateau, Macedonia, Athens, Corinth and Ephesus. The congregations he founded were mostly Gentile, and the letters he wrote them became part of the New Testament.""",
        outcome="""Acts ends with Paul preaching in Rome under house arrest. His death is believed to have come after the Great Fire of Rome in July 64, and Eusebius places it in Nero's persecution. The mission to the Gentiles that began at Antioch changed the character of the early Christian movement.""",
        uncertainty="""Routes are reconstructed from the towns named in Acts and the letters; the roads and sea lanes between them are conjectural. The three-journey frame is Acts' own. Dates are approximate and reckonings differ: Raymond E. Brown's chronology gives the first journey a traditional (majority) dating of 46–49 and a revisionist one of after 37, and its sailing is also put in 45; the famine-relief visit around 45–46, or in 44; the Council of Jerusalem in 49, or 47 or 51 by revisionist dating, generally c. 48–50; the arrival at Corinth around 50–51, or in 49 or 50; the Ephesus years in 52–54, though the stay in Greece after them is put in 56–57. Scholars do not fully agree on how the Jerusalem visits in Acts match those in Paul's letters. By one unattributed estimate, the journeys in Acts covered over 12,000 km by land and over 8,000 km by sea. Philippians is generally placed at Ephesus, with a minority favouring Rome, by one account; another holds Rome, around 62, the most likely, with Ephesus or Caesarea possible. The ship joined at Myra came from Alexandria, perhaps a grain ship, but is also called a sea-faring skiff. Tradition places the wreck at St Paul's Bay; Bob Cornuke and Graham Hutt argue for St Thomas Bay. Several ancient towns are placed approximately. Paul's death, c. 64/65, after the Great Fire of July 64 and before 68, and the journey to Spain that some early Christian writers report fall outside the story.""",
        legend=[{"swatch": "#b45309", "label": "Journeys by land and sea (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Voyage to Rome (reconstructed)", "style": "line"}],
        sources=[{"title": "Paul the Apostle — Wikipedia", "url": "https://en.wikipedia.org/wiki/Paul_the_Apostle", "kind": "web"}],
        sides=[{"id": "p", "name": "Paul and companions", "color": "#b45309"}],
        units=[{"id": "paul", "side": "p", "kind": "expedition", "label": "Paul and companions"}],
        features=features,
    )
