"""Cilician pirates, c. 100-67 BC - map story builder (schema 3, campaign).
Sources: Wikipedia 'Cilician pirates' (read through brief/research); Appian, Plutarch, Cassius Dio and Strabo as cited there.
Anchors: Alanya (Coracesium) P625, Delos, Cilicia, Crete, Alexandria, Tingis/Tangier; Ostia, Soli, Adana, Rhodes from places.
Reconstructed: every sea route, the pirate-reach and coast regions, the place of Caesar's capture, Clodius's capture and
Pompey's start ports. The 102 BC campaign is told in step 1 as background (the story starts in 100 BC)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

ALANYA = (31.9997, 36.5436)     # Coracesium (Q171810 P625)
DELOS = (25.2711, 37.3911)      # P625
CRETE = (24.893, 35.310)        # island centroid P625
ALEX = (29.8925, 31.1975)       # P625
OSTIA = (12.2857, 41.7536)
RHODES = (28.227, 36.444)
SOLI = (34.514, 36.731)
ADANA = (35.325, 36.986)
MERSIN = (34.630, 36.798)
TANGIER = (-5.804, 35.769)
SYRACUSE = (15.28, 37.07)
BRUNDISIUM = (17.946, 40.638)
CILICIA = (35.12, 36.985)
CYPRUS = (33.0, 35.0)
MILETUS = (27.28, 37.53)

WEST = [OSTIA, (12.8, 40.8), (14.5, 39.2), (15.65, 38.1), (15.45, 37.4), SYRACUSE]
WEST2 = [SYRACUSE, (15.3, 36.4), (14.0, 35.5), (11.5, 37.4), (9.0, 38.0), (5.0, 38.0), (0.0, 37.3),
         (-2.5, 36.2), (-4.5, 36.0), (-5.7, 35.92)]
EAST = [BRUNDISIUM, (18.8, 39.5), (20.2, 37.2), (21.5, 36.0), (23.0, 35.0), (25.0, 34.6), (27.0, 34.9),
        (28.6, 35.4), (30.5, 35.8), (32.0, 36.28)]
CAESAR = [MILETUS, (27.1, 37.1), (27.6, 36.7)]
SLAVE_LANE = [ALANYA, (30.5, 36.0), (29.6, 36.05), (29.0, 36.2), (27.0, 36.7), DELOS]   # south of the Lycian capes
STRAIT = (15.5, 37.9)           # south mouth of the straits near Messina (Third Servile War article)

ROME = ("Roman Republic", "Q17167")
CILICIA_E = ("Cilicia", "Q620864")


def build() -> dict:
    st = Story()
    rome_ent = lambda role, show=True: ent("Roman Republic", "Q17167", role=role, show=show)

    st.step("havens", "Cilicia and Crete as havens", "c. 100 BC", """No strong sea power was left in the Mediterranean to police it. Carthage was gone, the Seleucids were weak and Rome, a land power, kept only the nearer Tyrrhenian and Adriatic. Pirates organised themselves into fleets from the rugged coast of Cilicia, where good harbours were easy to defend, and from independent Crete. Marcus Antonius had led Rome's first expedition against Cilicia in 102 BC and celebrated a triumph in 100 BC, but the pirates only withdrew to Crete and soon came back. Rome looked away again for more than two decades.""",
            date=when(-100), camera={"center": [28.0, 36.5], "zoom": 4.4},
            entities=[ent(*CILICIA_E, role="pirate coast", show=True), ent("Crete", "Q34374", role="second haven"),
                      ent("Seleucid Empire", "Q93180", role="too weak to act", show=True),
                      ent("Marcus Antonius", "Q176122", role="led the 102 BC expedition")])
    st.state("ciliciacoast", active=True, area=hull(ALANYA, MERSIN, SOLI, km=18))
    st.state("creteh", active=True)
    st.state("alanya", active=True)
    st.put("piratescil", start=list(ALANYA), at=list(ALANYA))
    st.put("piratescrete", start=list(CRETE), at=list(CRETE))

    st.step("delos", "Slaves for Rome", "c. 100-67 BC", """Slavery was one of the pirates' main sources of income. Roman estates, above all in Sicily, ran on slave labour, and when Rome was not at war the pirates were its most consistent supplier. Delos became the centre of the trade, where Roman traders bought tens of thousands of slaves taken by the Cilician pirates or in the wars that followed the break-up of the Seleucid Empire; Rhodes and Alexandria were other markets. Powerful interest groups in Rome, mainly the business class, lobbied for inaction.""",
            date=when(-100, end=(-67,)), camera={"center": [27.0, 35.5], "zoom": 4.2},
            entities=[ent("Delos", "Q173148", role="main slave market"), ent("Alexandria", "Q87", role="slave market"),
                      ent("Ptolemaic Kingdom", "Q2320005", role="ruled Alexandria, a slave market", show=True)])
    st.state("delos", active=True)
    st.state("alex", active=True)
    st.state("rhodes", active=True)
    st.put("piratescil", at=list(DELOS), move="sail", via=SLAVE_LANE[1:-1]); conj(st)
    st.state("slavelane", active=True, line=chain(SLAVE_LANE))

    st.step("mithridates", "War feeds the pirates", "89-85 BC", """Appian traced the escalation to the First Mithridatic War: when Mithridates plundered the Roman province of Asia, people who lost their livelihood took to the sea, first in a few small boats and then, as the war dragged on, in larger ships. When the war ended the piracy did not. Squadrons besieged towns, kidnapped the wealthy for ransom and made the Crags of Cilicia, the promontory of Coracesium, their main base, drawing men from Pamphylia, Pontus, Cyprus and Syria. Plutarch tied the pirates' growing boldness to Mithridates' later war with Rome, from 73 BC, and to the Roman civil wars that left the sea unguarded.""",
            date=when(-89, end=(-85,)), camera={"center": [31.0, 37.5], "zoom": 4.4},
            entities=[ent("Mithridates VI of Pontus", "Q185126", role="king whose wars fed piracy"),
                      ent("First Mithridatic War", "Q1647768", role="started the escalation"),
                      ent("Kingdom of Pontus", "Q7380487", role="source of recruits", show=True)])
    st.state("reach", active=True, area=hull(ALANYA, DELOS, CRETE, CYPRUS, CILICIA, km=40))
    st.state("ciliciacoast", state="peak")
    st.put("piratescil", at=list(ALANYA), move="sail", via=SLAVE_LANE[-2:0:-1]); conj(st)

    st.step("servilius", "Servilius against the coast", "78-74 BC", """Publius Servilius Vatia was given Cilicia and a command against the pirates in 79 BC and spent the next years on it. He won several naval victories off Cilicia and took the coasts of nearby Lycia and Pamphylia. He defeated the Isauri in the Taurus, earning the name Isauricus, and joined Isauria to the province. Yet much of flat Cilicia belonged to the kingdom of Armenia and rugged Cilicia stayed in pirate hands. His campaign gave only temporary relief, and Appian judged that neither he nor Murena before him accomplished anything against the pirates.""",
            date=when(-78, end=(-74,)), camera={"center": [31.0, 36.8], "zoom": 5.0},
            entities=[ent("Publius Servilius Vatia Isauricus", "Q392647", role="Roman commander"), rome_ent("sent him"),
                      ent("Kingdom of Armenia", "Q208404", role="held flat Cilicia", show=True),
                      ent("Lycia", "Q18927", role="coast he occupied")])
    st.state("lycia", active=True, area=hull((29.4, 36.3), (30.5, 36.7), (31.4, 36.8), km=22))
    st.state("ciliciacoast", state="contested")
    st.put("servilius", start=[28.9, 36.1], at=[30.6, 36.5], move="sail", via=[(29.6, 36.05), (30.5, 36.05), (30.7, 36.3)]); conj(st)

    st.step("caesar", "Caesar taken for ransom", "75 BC", """On his way to Rhodes to study oratory, the young Julius Caesar was seized by pirates in 75 BC and held for ransom. He is said to have felt insulted at a demand of twenty talents and to have insisted on fifty, a sum more suited to his status; his retinue raised the money in the local cities. Plutarch and Suetonius tell that he was freed after paying fifty talents and returned with a fleet to capture and execute the pirates. He is said to have crucified them, as he had promised during his captivity, a promise the pirates had taken as a joke, though as a form of leniency he first had their throats cut.""",
            date=when(-75), camera={"center": [27.5, 37.0], "zoom": 6.0},
            entities=[ent("Julius Caesar", "Q1048", role="captive, later avenger")])
    st.hide("servilius")
    st.put("caesar", start=list(MILETUS), at=[27.6, 36.7], move="sail", via=[(27.1, 37.1)]); conj(st)
    st.state("rhodes", state="held")
    st.note((26.5, 36.9), "Ransom 50 talents (Plutarch, Suetonius)", "event", conjectural=True)

    st.step("spartacus", "The deal with Spartacus", "71 BC", """During the Third Servile War the rebel leader Spartacus, driven south to the straits near Messina, made a bargain with Cilician pirates, by Plutarch's account, to carry him and some 2,000 of his men to Sicily, the island of the great slave estates, where he meant to stir a slave revolt. In 71 BC the pirates took his payment and abandoned him, and he had to give up the crossing. By then the pirates roamed the whole Mediterranean and attacked the towns of Italy itself.""",
            date=when(-71), camera={"center": [16.0, 37.8], "zoom": 5.0},
            entities=[ent("Third Servile War", "Q194378", role="the slave revolt"), ent("Spartacus", "Q83406", role="rebel leader"),
                      ent("Roman Republic", "Q17167", role="faced the revolt", show=True)])
    st.hide("caesar")
    st.hide("piratescil")
    st.hide("piratescrete")
    st.put("raiders", start=[18.5, 37.2], at=list(STRAIT), move="sail", via=[(16.0, 37.75)]); conj(st)
    st.state("syracuse", active=True)

    st.step("ostia", "Ostia burned", "68 BC", """In 68 BC the pirates sailed into the harbour of Ostia, barely fifteen miles from Rome, burned the consular war fleet and kidnapped two prominent senators. The port went up in flames, the grip of famine tightened around Rome, and hungry citizens crowded the Forum demanding action. Ostia had been plundered before, by Marius in 87 BC, but this attack caused such panic in Rome that Pompey arranged for the tribune Aulus Gabinius to propose a law giving him an extraordinary command against the pirates.""",
            date=when(-68), camera={"center": [14.0, 40.0], "zoom": 5.4},
            entities=[rome_ent("harbour burned")])
    st.put("raiders", at=list(OSTIA), move="sail", via=[(15.65, 38.1), (14.5, 39.2), (12.8, 40.8)]); conj(st)
    st.state("ostia", active=True, state="burning")
    st.state("reach", area=hull(ALANYA, DELOS, CRETE, ALEX, OSTIA, TANGIER, km=60))

    st.step("clodius", "A Roman governor's kin captured", "67 BC", """Quintus Marcius Rex, governor of Cilicia, sent his brother-in-law Publius Clodius Pulcher with a fleet to patrol the coast. The pirates seized the patrol commander instead. They asked ransom from the Ptolemy of Cyprus, who offered only two talents, so little that the amused pirates let Clodius go anyway. He was released shortly before Pompey's campaign against the pirates.""",
            date=when(-67), camera={"center": [32.5, 36.3], "zoom": 5.4},
            entities=[ent("Publius Clodius Pulcher", "Q313664", role="captured patrol commander"),
                      ent("Ptolemy of Cyprus", "Q888470", role="asked to ransom Clodius")])
    st.hide("raiders")
    st.put("piratescil", start=[31.0, 36.1], at=[32.4, 36.2], move="sail"); conj(st)
    st.state("alanya", state="held")

    st.step("gabinia", "Pompey's command", "67 BC", """Under the lex Gabinia, passed in 67 BC, Pompey was given extraordinary powers to end the piracy. He planned a two-stage campaign: first clear the western Mediterranean, then crush the pirates trapped in the east. To keep any pirate from slipping away he divided the whole sea into thirteen districts and gave each its own fleet and commander, a costly dragnet. Pompey kept a powerful fleet of his own and secured the grain route to Rome.""",
            date=when(-67), camera={"center": [16.0, 37.5], "zoom": 3.4},
            entities=[ent("Pompey", "Q125414", role="commander with extraordinary powers"), rome_ent("granted the command"),
                      ent("Lex Gabinia", "Q605548", role="law granting the command")])
    st.hide("piratescil")
    st.put("pompey", start=list(OSTIA), at=list(OSTIA))
    st.state("districts", active=True, area=hull(TANGIER, (3.0, 43.0), (13.0, 45.0), (26.0, 40.8), (36.0, 36.6), (34.6, 31.8), ALEX, km=60))

    st.step("west", "The western sweep", "67 BC", """Pompey swept through the western Mediterranean with his own fleet, driving pirates out or into the paths of his other commanders. Because every district was watched at the same time there was nowhere to run or hide, and the pirates who did escape fled east. This first stage took forty days.""",
            date=when(-67), camera={"center": [5.0, 38.0], "zoom": 3.8},
            entities=[ent("Pompey", "Q125414", role="led the sweep")])
    st.state("sweepwest", active=True, line=chain(WEST, WEST2))
    st.put("pompey", at=[-5.7, 35.92], move="sail", via=WEST[1:] + WEST2[1:-1]); conj(st)
    st.state("districts", active=False)

    st.step("coracesium", "Coracesium and the surrender", "67 BC", """Pompey turned east. Pirates who surrendered to him in person got mild terms, and some handed over ships, families and themselves and told him where others hid. Many fell back to their strongholds in Asia Minor and waited for him there. At Coracesium Pompey won a decisive victory and blockaded the town, after which the pirates gave up all their harbours and fortified islands. The east took forty-nine days; with the west, eighty-nine days in all.""",
            date=when(-67), camera={"center": [27.0, 36.3], "zoom": 4.4},
            entities=[ent("Pompey", "Q125414", role="besieged the stronghold"), ent("Battle of Korakesion", "Q3310201", role="decisive battle")])
    st.hide("pompey")
    st.state("sweepeast", active=True, line=chain(EAST))
    st.put("pompeyeast", start=list(BRUNDISIUM), at=[32.0, 36.28], move="sail", via=EAST[1:-1]); conj(st)
    st.state("alanya", state="captured", by="rome")
    st.state("ciliciacoast", state="captured", by="rome")
    st.state("reach", active=False)

    st.step("resettle", "Resettlement on the coast", "67 BC", """The victors took the wealth the pirates had gathered and freed many captives held for ransom, though others were sold as slaves. Strabo says Pompey destroyed 1,300 pirate vessels of every size. He spared many prisoners, judging that desperation had driven them to the sea, and settled those who surrendered in thinly peopled parts of the southern coast: at Soli, renamed Pompeiopolis, and at Mallus, Adana and Epiphaneia.""",
            date=when(-67), camera={"center": [34.0, 36.6], "zoom": 5.6},
            entities=[ent("Pompey", "Q125414", role="settled the captives"), ent("Cilicia", "Q620864", role="resettlement lands", show=True)])
    st.state("soli", active=True, state="founded")
    st.state("adana", active=True, state="founded")
    st.state("resettled", active=True, area=hull(SOLI, ADANA, MERSIN, km=18))
    st.put("pompeyeast", at=list(SOLI), move="sail", via=[(32.4, 36.05), (32.85, 35.9), (33.7, 36.0), (34.3, 36.45)]); conj(st)

    features = [
        city("alanya", ALANYA, "Coracesium", name="Alanya", qid="Q171810", kind="port"),
        city("delos", DELOS, "Delos", name="Delos", qid="Q173148", kind="port"),
        city("alex", ALEX, "Alexandria", name="Alexandria", qid="Q87", kind="port"),
        city("rhodes", RHODES, "Rhodes", name="Rhodes", kind="port"),
        city("ostia", OSTIA, "Ostia", name="Ostia", qid="Q1012797", kind="port"),
        city("syracuse", SYRACUSE, "Sicily (Syracuse)", name="Syracuse", kind="port"),
        city("soli", SOLI, "Soli (Pompeiopolis)", name="Soli", kind="city"),
        city("adana", ADANA, "Adana", name="Adana", kind="city"),
        site("creteh", CRETE, "Crete, pirate haven", "Crete", "Q34374"),
        march("slavelane", "Slave-trade lane to Delos (reconstructed)", sea_chain(SLAVE_LANE), route_kind="trade"),
        march("sweepwest", "Pompey's western sweep (reconstructed)", sea_chain(WEST + WEST2[1:]), route_kind="campaign"),
        march("sweepeast", "Pompey's eastern advance (reconstructed)", sea_chain(EAST), route_kind="campaign"),
        region("ciliciacoast", "extent", "Rugged Cilicia, pirate coast", hull(ALANYA, MERSIN, SOLI, km=18), side="pirates"),
        region("reach", "influence", "Pirate reach (reconstructed)", hull(ALANYA, DELOS, CRETE, CYPRUS, CILICIA, km=40), side="pirates"),
        region("lycia", "front", "Coast taken by Servilius", hull((29.4, 36.3), (30.5, 36.7), (31.4, 36.8), km=22), side="rome"),
        region("districts", "front", "Thirteen districts of the sea", hull(TANGIER, (3.0, 43.0), (13.0, 45.0), (26.0, 40.8), (36.0, 36.6), (34.6, 31.8), ALEX, km=60), side="rome"),
        region("resettled", "extent", "Resettlement coast", hull(SOLI, ADANA, MERSIN, km=18), side="rome"),
    ]
    return st.doc(
        schema=3, slug="cilician-pirates", kind="campaign",
        entity={"name": "Cilician pirates", "wikidata": "Q1741306"},
        title="Cilician pirates and Pompey's sweep, c. 100-67 BC", date_label="c. 100-67 BC", year=-100,
        period={"start": {"year": -100}, "end": {"year": -67}},
        camera={"center": [25.0, 37.0], "zoom": 3.4},
        intro="""From the late second century BC the Mediterranean had no fleet strong enough to keep order. Carthage was destroyed, the Seleucids and Ptolemies were failing, and Rome relied on hired ships. Pirate fleets grew out of Cilicia, on the rugged south coast of Asia Minor, and out of independent Crete. They fed the Roman slave markets, plundered coasts and temples, ransomed notables and, by 68 BC, burned ships in Rome's own port of Ostia. Rome's earlier expeditions, under Antonius and Servilius, pushed them back without ending the threat. Then Pompey, with a command that covered the whole sea, cleared the west and cornered the east in a campaign of eighty-nine days.""",
        outcome="Pompey broke the Cilician pirates' power in a single campaign and resettled many of them on the southern coast of Asia Minor.",
        uncertainty="""Sea routes, strongholds and regions are approximate reconstructions. The places of Caesar's and Clodius's capture are not given, and Pompey's tracks and start ports are conjectures. Dates for Pompey's campaign differ: the lex Gabinia was passed and the battle at Coracesium fought in 67 BC, and Pompey's defeat of the pirates is placed in that year, but another account sets the 89-day campaign in the summer of 66 BC and dates the pirates' suppression to 67-66 BC; the story follows 67 BC. Pompey's dispositions are given as thirteen districts, each with its own fleet and commander, and as fifteen legates with set areas to patrol; the law let him appoint 25 legates. The commander of 102 BC was Marcus Antonius the Orator, though one account names him Marcus Antonius Creticus, who was his son. Caesar's capture was a story later much embellished: the recorded fifty-talent ransom is considered literary embellishment, and the pirates were more likely sold into slavery, as Velleius Paterculus has it, than executed. Clodius's release is told two ways: the pirates, amused by Ptolemy's offer of only two talents, let him go anyway; or, after he appealed to Ptolemy, he was ransomed or released as a gesture of good will. Plutarch's 1,000 pirate ships and 400 captured towns, and Strabo's 1,300 destroyed ships, are ancient figures; a figure of 10,000 slaves passing through the Delos markets in a single day at their height is given without a named authority.""",
        legend=[{"swatch": "#b91c1c", "label": "Pirate coast and reach (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Roman action and Pompey's routes", "style": "line"}],
        sources=[{"title": "Cilician pirates - Wikipedia", "url": "https://en.wikipedia.org/wiki/Cilician_pirates", "kind": "web"},
                 {"title": "Pompey - Wikipedia", "url": "https://en.wikipedia.org/wiki/Pompey", "kind": "web"},
                 {"title": "Lex Gabinia de piratis persequendis - Wikipedia", "url": "https://en.wikipedia.org/wiki/Lex_Gabinia_de_piratis_persequendis", "kind": "web"},
                 {"title": "Third Servile War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Third_Servile_War", "kind": "web"},
                 {"title": "Julius Caesar - Wikipedia", "url": "https://en.wikipedia.org/wiki/Julius_Caesar", "kind": "web"},
                 {"title": "Ostia Antica - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ostia_Antica", "kind": "web"},
                 {"title": "Publius Clodius Pulcher - Wikipedia", "url": "https://en.wikipedia.org/wiki/Publius_Clodius_Pulcher", "kind": "web"},
                 {"title": "Delos - Wikipedia", "url": "https://en.wikipedia.org/wiki/Delos", "kind": "web"},
                 {"title": "Marcus Antonius (orator) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Marcus_Antonius_(orator)", "kind": "web"}],
        sides=[{"id": "pirates", "name": "Pirates", "color": "#b91c1c"},
               {"id": "rome", "name": "Rome", "color": "#1d4ed8", "polity": {"name": "Roman Republic", "wikidata": "Q17167"}}],
        units=[{"id": "piratescil", "side": "pirates", "kind": "fleet", "label": "Cilician pirate fleet"},
               {"id": "piratescrete", "side": "pirates", "kind": "fleet", "label": "Cretan pirate fleet"},
               {"id": "raiders", "side": "pirates", "kind": "fleet", "label": "Cilician pirate squadron"},
               {"id": "servilius", "side": "rome", "kind": "fleet", "label": "Servilius's fleet"},
               {"id": "caesar", "side": "rome", "kind": "ship", "label": "Caesar's ship"},
               {"id": "pompey", "side": "rome", "kind": "fleet", "label": "Pompey's fleet (west)"},
               {"id": "pompeyeast", "side": "rome", "kind": "fleet", "label": "Pompey's fleet (east)"}],
        features=features,
    )
