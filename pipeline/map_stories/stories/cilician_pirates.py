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

ROME = ("Roman Republic", "Q17167")
CILICIA_E = ("Cilicia", "Q620864")


def build() -> dict:
    st = Story()
    rome_ent = lambda role, show=True: ent("Rome", "Q17167", role=role, show=show)

    st.step("havens", "Cilicia and Crete as havens", "c. 100 BC", """By 100 BC no sea power was left in the Mediterranean to police it. Carthage was gone, the Seleucids were weak and Rome, a land power, kept only the nearer Tyrrhenian and Adriatic. Pirates organised themselves into fleets from the rugged coast of Cilicia, where good harbours were easy to defend, and from independent Crete. Marcus Antonius had led Rome's first expedition against Cilicia in 102 BC and won a triumph, but the pirates only withdrew to Crete and soon came back. Rome looked away again for more than two decades.""",
            date=when(-100), camera={"center": [28.0, 36.5], "zoom": 4.4},
            entities=[ent(*CILICIA_E, role="pirate coast", show=True), ent("Crete", "Q34374", role="second haven"),
                      ent("Seleucid Empire", "Q93180", role="too weak to act", show=True),
                      ent("Marcus Antonius", "Q176122", role="led the 102 BC expedition")])
    st.state("ciliciacoast", active=True, area=hull(ALANYA, MERSIN, SOLI, km=18))
    st.state("creteh", active=True)
    st.state("alanya", active=True)
    st.put("piratescil", start=list(ALANYA), at=list(ALANYA))
    st.put("piratescrete", start=list(CRETE), at=list(CRETE))

    st.step("delos", "Slaves for Rome", "from c. 100 BC", """Slaving paid for the pirates' fleets. Roman estates, above all in Sicily, ran on bought labour, and when Rome was not at war the pirates were its steadiest supplier. Delos became the centre of the trade, with Rhodes and Alexandria as other markets; at its height the sources say ten thousand people could pass through Delos in a single day. Business interests in Rome profited and lobbied for inaction, one reason the Senate let the problem grow.""",
            date=when(-100, end=(-67,)), camera={"center": [27.0, 35.5], "zoom": 4.2},
            entities=[ent("Delos", "Q173148", role="main slave market"), ent("Alexandria", "Q87", role="slave market"),
                      ent("Ptolemaic Kingdom", "Q2320005", role="market and victim", show=True)])
    st.state("delos", active=True)
    st.state("alex", active=True)
    st.state("rhodes", active=True)
    st.put("piratescil", at=list(DELOS), move="sail", via=[(29.0, 36.2), (27.0, 36.7)]); conj(st)
    st.state("slavelane", active=True, line=chain([ALANYA, (29.0, 36.2), (27.0, 36.7), DELOS]))

    st.step("mithridates", "War feeds the pirates", "89-85 BC", """The First Mithridatic War stripped Asia of its livelihoods, and Appian said that ruined people took to the sea, first in small boats and then in larger ships. When the war ended the piracy did not. Squadrons besieged towns, kidnapped the wealthy for ransom and used the Crags of Cilicia at Coracesium as their chief anchorage, drawing men from Pamphylia, Pontus, Cyprus and Syria. Plutarch added that Mithridates later encouraged them, and that Roman civil wars left the sea unguarded.""",
            date=when(-89, end=(-85,)), camera={"center": [31.0, 37.5], "zoom": 4.4},
            entities=[ent("Mithridates VI of Pontus", "Q185126", role="king whose wars fed piracy"),
                      ent("First Mithridatic War", "Q1647768", role="started the escalation"),
                      ent("Kingdom of Pontus", "Q7380487", role="source of recruits", show=True)])
    st.state("reach", active=True, area=hull(ALANYA, DELOS, CRETE, CYPRUS, CILICIA, km=40))
    st.state("ciliciacoast", state="peak")

    st.step("servilius", "Servilius against the coast", "78-74 BC", """Publius Servilius Vatia was given Cilicia and a command against the pirates in 79 BC and spent the next years on it. He won several naval victories off Cilicia and took the coasts of nearby Lycia and Pamphylia. He earned the name Isauricus by defeating the Isauri in the Taurus and joining Isauria to the province. Appian judged that he and Murena before him achieved nothing lasting: much of the flat Cilicia belonged to Armenia and rugged Cilicia stayed in pirate hands.""",
            date=when(-78, end=(-74,)), camera={"center": [31.0, 36.8], "zoom": 5.0},
            entities=[ent("Publius Servilius Vatia Isauricus", "Q392647", role="Roman commander"), rome_ent("sent him"),
                      ent("Kingdom of Armenia", "Q208404", role="held flat Cilicia", show=True),
                      ent("Lycia", "Q18927", role="coast he occupied")])
    st.state("lycia", active=True, area=hull((29.4, 36.3), (30.5, 36.7), (31.4, 36.8), km=22))
    st.state("ciliciacoast", state="contested")
    st.put("servilius", start=[28.9, 36.1], at=[30.6, 36.5], move="sail", via=[(29.8, 36.2)]); conj(st)

    st.step("caesar", "Caesar taken for ransom", "75 BC", """On his way to study oratory at Rhodes, the young Julius Caesar was seized by pirates in 75 BC. They asked twenty talents; he told them he was worth fifty, and his retinue raised the sum in nearby cities. Once freed he gathered ships and men, caught the pirates and had them crucified, as he had promised in jest during his captivity, merciful only in cutting their throats first. The story shows how freely the pirates took Roman prisoners and how Rome's elite answered them privately.""",
            date=when(-75), camera={"center": [27.5, 37.0], "zoom": 6.0},
            entities=[ent("Julius Caesar", "Q1048", role="captive, later avenger")])
    st.hide("servilius")
    st.put("caesar", start=list(MILETUS), at=[27.6, 36.7], move="sail", via=[(27.1, 37.1)]); conj(st)
    st.state("rhodes", state="held")
    st.note((26.5, 36.9), "Ransom 50 talents (not 20)", "event", conjectural=True)

    st.step("spartacus", "The deal with Spartacus", "71 BC", """During the Third Servile War the rebel leader Spartacus is said to have bargained with the pirates to ferry his men to Sicily, the island of the great slave estates. In 71 BC the pirates abandoned him and the plan collapsed. The anecdote shows pirates acting as an independent naval power that could be bought, and it hints at how far their dealings reached from Cilicia into Italian waters. The place of the bargain is not given, so the arrow is only a general sketch.""",
            date=when(-71), camera={"center": [16.0, 37.8], "zoom": 5.0},
            entities=[ent("Rome", "Q17167", role="faced the revolt", show=True)])
    st.hide("caesar")
    st.put("piratescrete", at=[15.0, 36.5], move="sail", via=[(22.0, 35.0), (18.0, 36.0)]); conj(st)
    st.state("syracuse", active=True)

    st.step("ostia", "Ostia burned", "68 BC", """In 68 BC the pirates sailed into the harbour of Ostia, barely fifteen miles from Rome, and burned the consular war fleet at its moorings. The port went up in flames and grain shortage tightened its grip on the city, and hungry citizens crowded the Forum demanding action. Ostia had been plundered before, but this raid on Rome's own harbour made the sea war a political emergency and opened the way for an extraordinary command.""",
            date=when(-68), camera={"center": [14.0, 40.0], "zoom": 5.4},
            entities=[rome_ent("harbour burned")])
    st.hide("piratescil")
    st.put("piratescrete", at=list(OSTIA), move="sail", via=[(15.0, 38.0), (13.5, 40.6)]); conj(st)
    st.state("ostia", active=True, state="burning")
    st.state("reach", area=hull(ALANYA, DELOS, CRETE, ALEX, OSTIA, TANGIER, km=60))

    st.step("clodius", "A Roman governor's kin captured", "67 BC", """Quintus Marcius Rex, governor of Cilicia, sent his brother-in-law Publius Clodius Pulcher with a fleet to patrol the coast. The pirates seized the patrol commander instead. They asked ransom from the Ptolemy of Cyprus, who offered only two talents, so little that the amused pirates let Clodius go anyway. The episode shows the pirates at their boldest, taking a Roman officer from a hunting fleet, only months before the law that finally dealt with them.""",
            date=when(-67), camera={"center": [32.5, 36.3], "zoom": 5.4},
            entities=[ent("Cyprus", "Q229", role="ransom sought from its ruler")])
    st.hide("piratescrete")
    st.put("piratescil", start=[31.0, 36.1], at=[32.4, 36.2], move="sail"); conj(st)
    st.state("alanya", state="held")

    st.step("gabinia", "Pompey's command", "67 BC", """Under the lex Gabinia, Pompey was given extraordinary powers to end the piracy. He planned a two-stage campaign: first clear the western Mediterranean, then crush the pirates trapped in the east. To keep any pirate from slipping away he divided the whole sea into thirteen districts and gave each its own fleet and commander, an unusually thorough and costly dragnet. Pompey kept the strongest fleet for himself and began from the Italian coast.""",
            date=when(-67), camera={"center": [14.0, 38.0], "zoom": 3.6},
            entities=[ent("Pompey", "Q125414", role="commander with extraordinary powers"), rome_ent("granted the command")])
    st.hide("piratescil")
    st.put("pompey", start=list(OSTIA), at=list(OSTIA))
    st.state("districts", active=True, area=hull(OSTIA, TANGIER, ALEX, (29.0, 36.5), (25.0, 37.5), km=90))

    st.step("west", "The western sweep", "67 BC", """Pompey swept through the western Mediterranean with his own fleet, driving pirates out or into the paths of his other commanders. Because every district was watched at the same time there was nowhere to run or hide, and the pirates who did escape fled east. The sources record that this first stage took forty days. Pompey's own track is reconstructed here from Ostia through the Strait of Messina and the south of Sicily to the Strait of Gibraltar, only a plausible line for a sweep of the whole west.""",
            date=when(-67), camera={"center": [5.0, 38.0], "zoom": 3.8},
            entities=[ent("Pompey", "Q125414", role="led the sweep")])
    st.state("sweepwest", active=True, line=chain(WEST, WEST2))
    st.put("pompey", at=[-5.7, 35.92], move="sail", via=WEST[1:] + WEST2[1:-1]); conj(st)
    st.state("districts", active=False)

    st.step("coracesium", "Coracesium and the surrender", "67 BC", """Pompey turned east. Pirates who surrendered to him in person got mild terms, and some handed over ships, families and themselves and told him where others hid. Many fell back to their strongholds in Asia Minor and waited for him there. At Coracesium Pompey won a decisive victory and blockaded the town, after which the pirates gave up all their harbours and fortified islands. The east took forty-nine days; with the west, eighty-nine days in all.""",
            date=when(-67), camera={"center": [27.0, 36.3], "zoom": 4.4},
            entities=[ent("Pompey", "Q125414", role="besieged the stronghold"), ent("Alanya", "Q171810", role="site of Coracesium")])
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
    st.put("pompeyeast", at=list(SOLI), move="sail", via=[(33.2, 36.4)]); conj(st)

    features = [
        city("alanya", ALANYA, "Coracesium", name="Alanya", qid="Q171810", kind="port"),
        city("delos", DELOS, "Delos", name="Delos", qid="Q173148", kind="port"),
        city("alex", ALEX, "Alexandria", name="Alexandria", qid="Q87", kind="port"),
        city("rhodes", RHODES, "Rhodes", name="Rhodes", kind="port"),
        city("ostia", OSTIA, "Ostia", name="Ostia", kind="port"),
        city("syracuse", SYRACUSE, "Sicily (Syracuse)", name="Syracuse", kind="port"),
        city("soli", SOLI, "Soli (Pompeiopolis)", name="Soli", kind="city"),
        city("adana", ADANA, "Adana", name="Adana", kind="city"),
        site("creteh", CRETE, "Crete, pirate haven", "Crete", "Q34374"),
        march("slavelane", "Slave-trade lane to Delos (reconstructed)", sea_chain([ALANYA, (29.0, 36.2), (27.0, 36.7), DELOS]), route_kind="trade"),
        march("sweepwest", "Pompey's western sweep (reconstructed)", sea_chain(WEST + WEST2[1:]), route_kind="campaign"),
        march("sweepeast", "Pompey's eastern advance (reconstructed)", sea_chain(EAST), route_kind="campaign"),
        region("ciliciacoast", "extent", "Rugged Cilicia, pirate coast", hull(ALANYA, MERSIN, SOLI, km=18), side="pirates"),
        region("reach", "influence", "Pirate reach (reconstructed)", hull(ALANYA, DELOS, CRETE, CYPRUS, CILICIA, km=40), side="pirates"),
        region("lycia", "front", "Coast taken by Servilius", hull((29.4, 36.3), (30.5, 36.7), (31.4, 36.8), km=22), side="rome"),
        region("districts", "front", "Thirteen districts of the sea", hull(OSTIA, TANGIER, ALEX, (29.0, 36.5), (25.0, 37.5), km=90), side="rome"),
        region("resettled", "extent", "Resettlement coast", hull(SOLI, ADANA, MERSIN, km=18), side="rome"),
    ]
    return st.doc(
        schema=3, slug="cilician-pirates", kind="campaign",
        entity={"name": "Cilician pirates", "wikidata": "Q1741306"},
        title="Cilician pirates and Pompey's sweep, c. 100-67 BC", date_label="c. 100-67 BC", year=-100,
        period={"start": {"year": -100}, "end": {"year": -67}},
        camera={"center": [25.0, 37.0], "zoom": 3.4},
        intro="""From the late second century BC the Mediterranean had no fleet strong enough to keep order. Carthage was destroyed, the Seleucids and Ptolemies were failing, and Rome relied on hired ships. Pirate fleets grew out of Cilicia, on the rugged south coast of Asia Minor, and out of independent Crete. They fed the Roman slave markets, plundered coasts and temples, ransomed notables and, by 68 BC, burned ships in Rome's own port of Ostia. Rome's earlier expeditions, under Antonius and Servilius, pushed them back without ending the threat. Then Pompey, with a command that covered the whole sea, cleared the west and cornered the east in a campaign the sources reckon at eighty-nine days.""",
        outcome="Pompey broke the Cilician pirates' power in a single campaign and resettled many of them on the southern coast of Asia Minor.",
        uncertainty="""Every sea route, the Cilician and Cretan strongholds, the pirate-reach region, Servilius's coast, the district map and the resettlement area are reconstructions drawn from the article's prose, not traced by the sources. The place of Caesar's capture and of Clodius's capture is not given; Pompey's start from Ostia and his eastern start from Brundisium are conjectural. Sources conflict on dating: the article gives Pompey's campaign as 66 BC but the command and sweep are usually placed in 67 BC; here they are shown at 67 BC. Plutarch's 1,000 ships and 400 towns, and Strabo's 1,300 destroyed ships, are ancient figures. The Sertorius episode is left out because the sources give no date.""",
        legend=[{"swatch": "#b91c1c", "label": "Pirate coast and reach (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Roman action and Pompey's routes", "style": "line"}],
        sources=[{"title": "Cilician pirates - Wikipedia", "url": "https://en.wikipedia.org/wiki/Cilician_pirates", "kind": "web"}],
        sides=[{"id": "pirates", "name": "Pirates", "color": "#b91c1c"},
               {"id": "rome", "name": "Rome", "color": "#1d4ed8", "polity": {"name": "Roman Republic", "wikidata": "Q17167"}}],
        units=[{"id": "piratescil", "side": "pirates", "kind": "fleet", "label": "Cilician pirate fleet"},
               {"id": "piratescrete", "side": "pirates", "kind": "fleet", "label": "Cretan pirate fleet"},
               {"id": "servilius", "side": "rome", "kind": "fleet", "label": "Servilius's fleet"},
               {"id": "caesar", "side": "rome", "kind": "ship", "label": "Caesar's ship"},
               {"id": "pompey", "side": "rome", "kind": "fleet", "label": "Pompey's fleet (west)"},
               {"id": "pompeyeast", "side": "rome", "kind": "fleet", "label": "Pompey's fleet (east)"}],
        features=features,
    )
