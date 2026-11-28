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

J1_SEA1 = [SELEUCIA, (35.2, 35.9), SALAMIS]
J1_CYP = [SALAMIS, (33.0, 34.9), PAPHOS]
J1_SEA2 = [PAPHOS, (31.5, 35.8), PERGA]
J1_LAND = [PERGA, PISIDIAN, ICONIUM, LYSTRA, DERBE]
J1_BACK = [DERBE, (34.3, 37.0), ANTIOCH]
J2_LAND = [ANTIOCH, TARSUS, (34.8, 37.3), DERBE, LYSTRA]
J2_W = [LYSTRA, ICONIUM, (29.0, 39.0), TROAS]
J2_SEA = [TROAS, (25.3, 40.2), (24.41, 40.94)]
J2_MAC = [(24.41, 40.94), PHILIPPI, THESSALONICA, BEREA]
J2_ATH = [BEREA, (23.3, 39.3), ATHENS, CORINTH]
J2_BACK = [CORINTH, (24.5, 37.6), EPHESUS, (30.0, 36.0), CAESAREA]
J3_LAND = [ANTIOCH, TARSUS, DERBE, ICONIUM, (29.5, 38.2), EPHESUS]
J3_MAC = [EPHESUS, (26.0, 38.5), TROAS, (24.41, 40.94), PHILIPPI, THESSALONICA, CORINTH]
J3_BACK = [CORINTH, THESSALONICA, PHILIPPI, TROAS, MILETUS, (28.2, 36.3), TYRE, CAESAREA, JERUSALEM]
VOY1 = [CAESAREA, (34.0, 33.5), (31.0, 36.2), (27.5, 36.4), (25.5, 35.3), FAIR_HAVENS]
VOY2 = [FAIR_HAVENS, (22.0, 34.3), (18.0, 34.2), MALTA]
VOY3 = [MALTA, SYRACUSE, RHEGIUM, PUTEOLI]
VOY4 = [PUTEOLI, ROME]

PAUL = ("Paul the Apostle", "Q9200")


def build() -> dict:
    st = Story()
    P = [ent(*PAUL, role="apostle to the Gentiles")]

    st.step("antioch", "From Antioch", "About AD 46", """Antioch on the Orontes, home to a large Jewish community and many Gentile God-fearers, was where the movement of Jesus's followers first reached beyond Jewish circles. Paul, already some years a believer and a former persecutor, was fetched there by Barnabas. Around 45 to 46 the pair carried famine relief to Jerusalem, and then the congregation sent them out. They went down to the port of Seleucia and took ship, with John Mark as helper. The journey that followed was the first planned mission to the wider Greek world.""",
            date=when(46, 1, end=(46, 6)), camera={"center": [34.5, 35.5], "zoom": 5.6},
            entities=P)
    st.state("route", active=True, line=chain(J1_SEA1[:2]))
    st.state("antioch", active=True)
    st.put("paul", start=list(ANTIOCH), at=list(SELEUCIA), move="march")

    st.step("cyprus", "Across Cyprus", "AD 46–47", """Barnabas came from Cyprus, so the island was the obvious first field. They landed at Salamis on the east coast and preached in the synagogues, then crossed the island to Paphos in the west. There, in the account of Acts, they met the Roman proconsul and clashed with a magician named Elymas, whom Paul struck blind. From Paphos the party sailed north-west to the mainland. From this point Acts names Paul first, and Barnabas steps back from the lead.""",
            date=when(46, 7, end=(47, 3)), camera={"center": [33.5, 35.6], "zoom": 6.2},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP))
    st.state("salamis", active=True)
    st.state("paphos", active=True)
    st.put("paul", at=list(PAPHOS), move="sail", via=[SALAMIS])
    conj(st)

    st.step("galatia", "Into Asia Minor", "AD 47–48", """From Paphos they came ashore at Perga in Pamphylia, where John Mark left and went back to Jerusalem. The others climbed to Pisidian Antioch, where Paul spoke in the synagogue, and went on through Iconium and Lystra to Derbe on the Lycaonian plain. Opposition drove them from several towns, yet small congregations were left behind. These are the communities later addressed in the letter to the Galatians. They then retraced the road, appointed leaders in each town, and sailed from the coast back to Antioch.""",
            date=when(47, 4, end=(48, 12)), camera={"center": [32.5, 37.4], "zoom": 5.8},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK))
    st.state("pisidian", active=True)
    st.state("lystra", active=True)
    st.put("paul", at=list(ANTIOCH), move="march", via=[PERGA, PISIDIAN, ICONIUM, LYSTRA, DERBE])
    conj(st)

    st.step("council", "The Jerusalem question", "About AD 49", """The new congregations were largely Gentile, and teachers from Judea insisted that converts be circumcised. Paul and Barnabas went up to Jerusalem to argue the point before James, Peter and the elders. The meeting, usually called the Council of Jerusalem, decided that non-Jewish believers need not take on the whole Jewish law. Paul's own letters give a somewhat different account of the visit than Acts does. Back in Antioch there was a later quarrel over shared meals, and soon after a sharp dispute over John Mark parted Paul from Barnabas.""",
            date=when(49, 1, end=(49, 10)), camera={"center": [35.6, 33.8], "zoom": 5.8},
            entities=P + [ent("Peter", "Q33923", role="leader of the Jerusalem church"),
                          ent("James the Just", "Q26925", role="head of the Jerusalem community")])
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK))
    st.state("jerusalem", active=True)
    st.put("paul", at=list(JERUSALEM), move="march", via=[(35.4, 34.6), (35.5, 33.0)])
    conj(st)

    st.step("second", "Back to Galatia", "Autumn AD 49–50", """Paul left in late autumn with Silas, as Barnabas had taken Mark to Cyprus. By land they passed through Syria and Cilicia, calling at Tarsus, Paul's birthplace. They crossed the Taurus into Lycaonia, revisited Derbe and Lystra, and at Lystra took on the young Timothy. Plans to preach in the west of Asia Minor came to nothing. Acts says that Paul had a night vision of a Macedonian asking for help, so the party went on to Troas on the Aegean coast, the place from which they would cross to Europe.""",
            date=when(49, 11, end=(50, 4)), camera={"center": [31.5, 37.8], "zoom": 5.2},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W))
    st.state("tarsus", active=True)
    st.state("troas", active=True)
    st.put("paul", start=list(JERUSALEM), at=list(TROAS), move="march", via=[ANTIOCH, TARSUS, DERBE, LYSTRA, ICONIUM, (29.0, 39.0)])
    conj(st)

    st.step("macedonia", "Philippi to Berea", "AD 50", """From Troas the party crossed to Neapolis and walked inland to Philippi, a Roman colony. In Acts, a prison episode there ended with the town magistrates alarmed to learn that Paul was a Roman citizen. They went on to Thessalonica, where a riot followed, and then to Berea. Paul's letters show that the congregations he founded in this region kept faith with him and later sent him money. From Berea, hard pressed by opponents from Thessalonica, he was sent on to the coast and sailed for Athens.""",
            date=when(50, 5, end=(50, 10)), camera={"center": [24.6, 40.4], "zoom": 6.3},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC))
    st.state("philippi", active=True)
    st.state("thessalonica", active=True)
    st.put("paul", at=list(BEREA), move="march", via=[(24.41, 40.94), PHILIPPI, THESSALONICA])
    conj(st)

    st.step("athens-corinth", "Athens and Corinth", "AD 50–52", """In Athens Paul spoke in the synagogue and in the agora, and, according to Acts, before the court of the Areopagus. The reception was mixed and he moved on to Corinth, a rich port city. He stayed there well over a year, working as a tent-maker, and from this period come his earliest surviving letters, to the Thessalonians. The proconsul's court at Corinth dismissed a charge brought against him. The stay is one of the fixed points used to date Paul's career.""",
            date=when(50, 11, end=(52, 4)), camera={"center": [23.5, 38.6], "zoom": 6.6},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH))
    st.state("athens", active=True)
    st.state("corinth", active=True)
    st.put("paul", at=list(CORINTH), move="sail", via=[(23.3, 39.3), ATHENS])
    conj(st)

    st.step("return", "Ephesus and home", "AD 52", """After Corinth, Paul sailed east with Priscilla and Aquila as far as Ephesus, left them there, and went on to Caesarea. Acts says he went up to greet the church, probably at Jerusalem, and then returned to Antioch. This ended the second journey. Acts compresses the trip into a few lines, so the exact ports and the Jerusalem visit are inferred. Paul seems to have stayed only a short while in Syria before setting out on the road to Ephesus again.""",
            date=when(52, 5, end=(52, 9)), camera={"center": [30.0, 36.5], "zoom": 4.9},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH, J2_BACK))
    st.state("ephesus", active=True)
    st.state("caesarea", active=True)
    st.put("paul", at=list(CAESAREA), move="sail", via=[(24.5, 37.6), EPHESUS, (30.0, 36.0)])
    conj(st)

    st.step("ephesus", "Three years in Ephesus", "AD 53–56", """Paul crossed Galatia and Phrygia again, strengthening the believers, and then settled at Ephesus, the leading city of Roman Asia, for almost three years. Acts reports healings and a riot of silversmiths who feared for the cult of Artemis. From Ephesus he directed missions elsewhere and wrote or dictated letters to the Corinthians, whose congregation was troubled by faction and by his critics. Philippians is generally thought to come from the same period, although a minority prefers a later date.""",
            date=when(53, 1, end=(56, 3)), camera={"center": [28.5, 38.0], "zoom": 6.4},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH, J2_BACK, J3_LAND))
    st.put("paul", at=list(EPHESUS), move="march", via=[ANTIOCH, TARSUS, ICONIUM, (29.5, 38.2)], start=list(CAESAREA))
    conj(st)

    st.step("greece", "Macedonia and Greece", "AD 56–57", """After the riot Paul went through Macedonia, perhaps as far as Illyricum, which he mentions in Romans, and spent about three months in Greece, most likely at Corinth. Commentators generally agree that he dictated the letter to the Romans there, introducing himself to a church he had not founded and saying he hoped to visit it on the way to Spain. He was also gathering money from the Gentile churches for the poor of Jerusalem. A plot against him led to a change of route home.""",
            date=when(56, 4, end=(57, 3)), camera={"center": [24.5, 39.5], "zoom": 5.8},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH, J2_BACK, J3_LAND, J3_MAC))
    st.state("philippi", active=True)
    st.put("paul", at=list(CORINTH), move="march", via=[(26.0, 38.5), TROAS, (24.41, 40.94), PHILIPPI, THESSALONICA])
    conj(st)

    st.step("arrest", "Arrest in Jerusalem", "AD 57–59", """Paul sailed back through Philippi, Troas, Miletus and Tyre to Caesarea and reached Jerusalem in 57 with the collection. Visitors from Asia accused him of bringing Gentiles into the temple, and a mob seized him until Roman soldiers took him into custody. After a plot against his life he was moved under escort to Caesarea. The governor Felix held him there about two years, and when Festus succeeded Felix, Paul used his right as a Roman citizen to appeal to the emperor.""",
            date=when(57, 4, end=(59, 7)), camera={"center": [34.0, 33.5], "zoom": 6.0},
            entities=P + [ent("Antonius Felix", "Q316915", role="Roman governor who held him")])
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH, J2_BACK, J3_LAND, J3_MAC, J3_BACK))
    st.state("jerusalem", active=True)
    st.put("paul", at=list(CAESAREA), move="sail", via=[TROAS, MILETUS, TYRE, JERUSALEM])
    conj(st)

    st.step("shipwreck", "Storm and shipwreck", "AD 59–60", """Late in the sailing season Paul was shipped from Caesarea as a prisoner, in the care of a centurion, and transferred at Myra to an Alexandrian grain ship. Contrary winds forced them south of Crete, and the crew wanted to winter at Fair Havens. A north-easterly gale carried the ship for two weeks across the central Mediterranean, and it broke up at Malta. Everyone aboard reached shore. Luke's account is detailed, but the exact bay is disputed, and the traditional one is given here.""",
            date=when(59, 8, end=(60, 2)), camera={"center": [22.0, 36.0], "zoom": 4.4},
            entities=P)
    st.state("route", line=chain(J1_SEA1, J1_CYP, J1_SEA2, J1_LAND, J1_BACK, J2_LAND, J2_W, J2_SEA, J2_MAC, J2_ATH, J2_BACK, J3_LAND, J3_MAC, J3_BACK))
    st.state("malta", active=True)
    st.state("voyage", active=True, line=chain(VOY1, VOY2))
    st.put("paul", at=list(MALTA), move="sail", via=[(31.0, 36.2), (27.5, 36.4), FAIR_HAVENS, (22.0, 34.3), (18.0, 34.2)])
    conj(st)

    st.step("rome", "To Rome", "AD 60–62", """After three months on Malta, Paul went by ship to Syracuse and Rhegium and landed at Puteoli, whence he walked up the road to Rome, with believers coming out to meet him. Acts ends with him living two years in his own rented lodging, guarded by a soldier and preaching openly. The book does not report his trial or his death. Later tradition places his execution under Nero after the great fire of 64, on the road to Ostia, and the basilica outside the walls stands on the traditional site of his burial.""",
            date=when(60, 5, end=(62, 12)), camera={"center": [14.5, 39.0], "zoom": 5.4},
            entities=P + [ent("Nero", "Q1413", role="emperor to whom he appealed"),
                          ent("Rome", "Q220", role="end of the journey")])
    st.state("voyage", line=chain(VOY1, VOY2, VOY3, VOY4))
    st.state("rome", active=True)
    st.put("paul", at=list(ROME), move="sail", via=[SYRACUSE, RHEGIUM, PUTEOLI])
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
        city("malta", MALTA, "Malta", name="Malta", qid="Q233", kind="port"),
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
        intro="""Paul of Tarsus, a former persecutor of Jesus's followers, became the most widely travelled early missionary of the new movement. Acts divides his work into three journeys out of Antioch, followed by an arrest in Jerusalem and a voyage as a prisoner to Rome. This story follows those accounts and his own letters from about AD 46 to about 62. The journeys led through Cyprus, the Anatolian plateau, Macedonia, Athens, Corinth and Ephesus. A modern estimate puts the recorded travels at well over twelve thousand kilometres by land and eight thousand by sea. The congregations he founded were mostly Gentile, and the letters he wrote them became part of the New Testament.""",
        outcome="""Acts ends with Paul preaching in Rome under guard; tradition says he was executed there under Nero after the fire of 64. His letters and the churches he founded carried the movement beyond its Jewish origins.""",
        uncertainty="""Every route line is reconstructed from town names in Acts and the letters; the roads and sea lanes between them are conjectural. The three-journey frame is Acts' own, and the years are approximate, since Acts gives almost no dates and Paul's letters tell the same events differently, notably the Jerusalem visits. The return from the second journey is inferred. Minor sites (Salamis, Paphos, Pisidian Antioch, Lystra, Troas, Thessalonica, Athens, Antioch) are approximate positions of the ancient towns. The Malta landing place is traditional. Paul's death, c. 64 to 65, falls outside the story's span, and a conjectured trip to Spain is omitted.""",
        legend=[{"swatch": "#b45309", "label": "Journeys by land and sea (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Voyage to Rome (reconstructed)", "style": "line"}],
        sources=[{"title": "Paul the Apostle — Wikipedia", "url": "https://en.wikipedia.org/wiki/Paul_the_Apostle", "kind": "web"}],
        sides=[{"id": "p", "name": "Paul and companions", "color": "#b45309"}],
        units=[{"id": "paul", "side": "p", "kind": "expedition", "label": "Paul and companions"}],
        features=features,
    )
