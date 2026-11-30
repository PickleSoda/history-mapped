"""Antonine Plague, 165-180 -- map story builder (schema 3, epidemic).
Sources: Wikipedia 'Antonine Plague', 'Roman-Parthian War of 161-166', 'Marcomannic Wars', read through brief and research.
Anchors: Seleucia, Smyrna, Rome, Aquileia from P625 / places lookups. Reconstructed: the army's return route, every infected
region (hulls around named towns, drawn to match the article's wording), the Rhine and Danube areas."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

SELEUCIA = (44.52, 33.10)
CTESIPHON = (44.583, 33.094)
ANTIOCH = (36.164, 36.204)
SMYRNA = (27.128, 38.419)
EPHESUS = (27.339, 37.940)
PERGAMON = (27.184, 39.131)
ROME = (12.483, 41.893)
AQUILEIA = (13.370, 45.770)
CARNUNTUM = (16.861, 48.113)
LUGDUNUM = (4.832, 45.758)
COLOGNE = (6.960, 50.938)
MAINZ = (8.274, 50.000)
ALEXANDRIA = (29.895, 31.199)
SEVILLE = (-5.99, 37.39)
ZARAGOZA = (-0.88, 41.65)

RET1 = [SELEUCIA, (40.0, 35.5), ANTIOCH]
RET2 = [ANTIOCH, (32.0, 37.5), (28.5, 38.0), SMYRNA]
# Sea leg: out of the Gulf of Smyrna, between Euboea and Andros, round Capes Malea and Matapan, up the
# Ionian Sea to the heel of Italy, then overland to Rome (reconstructed; keeps off the Greek mainland).
RET3 = [SMYRNA, (26.95, 38.47), (26.82, 38.55), (26.62, 38.78), (25.95, 38.8), (25.3, 38.7), (24.8, 38.35),
        (24.65, 38.07), (24.62, 37.9), (24.4, 37.8), (24.2, 37.68), (24.18, 37.45), (23.6, 36.95), (23.4, 36.1),
        (22.4, 35.95), (21.0, 37.0), (19.5, 38.8), (19.3, 39.6), (18.75, 40.15), (18.3, 40.5), (17.94, 40.64),
        (16.2, 41.0), (14.78, 41.13), (13.6, 41.5), ROME]
LINES = {
    "east": hull(SELEUCIA, CTESIPHON, ANTIOCH, km=70),
    "anat": hull(SMYRNA, EPHESUS, PERGAMON, km=45),
    "italy": hull(ROME, AQUILEIA, km=60),
    "danube": hull(AQUILEIA, CARNUNTUM, km=60),
    "rhine": hull(LUGDUNUM, COLOGNE, MAINZ, km=60),
    "egypt": hull(ALEXANDRIA, (31.0, 30.0), km=70),
    "iberia": hull(SEVILLE, ZARAGOZA, km=70),
}
ROME_P = ("Roman Empire", "Q2277")
PARTH = ("Parthian Empire", "Q1986139")
MARC = ("Marcus Aurelius", "Q1430")
VERUS = ("Lucius Verus", "Q1433")


def reg(st, key, state):
    st.state("r" + key, active=True, state=state)


def build() -> dict:
    st = Story()
    st.step("smyrna", "A near-fatal fever at Smyrna", "165", """The first documented case of the plague is placed at Smyrna, one of the principal cities of Roman Asia on the Aegean coast of Anatolia, in 165. The orator Aelius Aristides caught the disease and almost died; he survived, but became less active and renewed his devotion to the healing god Asclepius. Roman tradition looked elsewhere for the origin and blamed the army in Mesopotamia, but this case is recorded before the soldiers came back in early 166. The cause of the sickness is still disputed.""",
            date=when(165), camera={"center": [27.5, 38.4], "zoom": 5.5},
            entities=[ent(*ROME_P, role="the empire struck", show=True), ent("Aelius Aristides", "Q354431", role="orator who fell ill"),
                      ent("Smyrna", "Q1379299", role="first documented case")])
    reg(st, "anat", "infected"); st.state("smyrna", active=True, state="infected")

    st.step("seleucia", "Winter outbreak at Seleucia", "Winter 165-166", """Ancient writers agree that the epidemic probably appeared during the Roman siege of Seleucia on the Tigris in the winter of 165-166, during the Parthian war of Lucius Verus. Roman tradition blamed it on the army's violation of a temple in the city. Ctesiphon, the Parthian capital across the river, was taken and sacked; Seleucia, which opened its gates, was sacked as well, and the war ended in 166. Whether the disease started here is uncertain, given the earlier case at Smyrna, but the army, weakened by plague and short of supplies, made it back to Roman territory.""",
            date=when(165, 12, end=(166, 2)), camera={"center": [40.0, 35.5], "zoom": 4.8},
            entities=[ent(*PARTH, role="the enemy", show=True), ent(*ROME_P, show=True), ent("Lucius Verus", "Q1433", role="co-emperor on campaign"),
                      ent("Seleucia", "Q1136681", role="the traditional starting point"), ent("Roman-Parthian War of 161-166", "Q1790268", role="the war")])
    reg(st, "east", "infected"); st.state("seleucia", active=True, state="infected")
    st.put("army", start=list(SELEUCIA), at=list(SELEUCIA), move="march")

    st.step("return", "The army carries it west", "Early 166", """The returning troops are the usual explanation for how the disease crossed the empire: the soldiers carried it back from Parthian territory in early 166, and from the east it spread westward. The army's road home through Syria and Anatolia, with a sea crossing to Italy, is a reconstruction. Lucius Verus returned to Rome and was awarded a triumph, in which both emperors paraded.""",
            date=when(166, 1, end=(166, 8)), camera={"center": [28.0, 38.0], "zoom": 3.9},
            entities=[ent(*ROME_P, show=True), ent("Anatolia", "Q51614", role="crossed by the returning army")])
    st.state("route", active=True, line=chain(RET1, RET2, RET3))
    st.put("army", at=list(ROME), move="march", via=[list(p) for p in RET1[1:] + RET2[1:] + RET3[1:-1]])
    conj(st)
    reg(st, "east", "peak"); reg(st, "anat", "peak")

    st.step("rome", "Rome and the physician Galen", "166-168", """The plague reached Rome in 166. The Greek physician Galen, in the city when it struck, left that year for his home in Asia Minor and returned in 168, summoned by the two emperors. His brief, scattered references name fever, diarrhea, a sore throat and a skin eruption, sometimes dry and sometimes pustular, on the ninth day of the illness. They do not settle what the illness was: scholars have generally preferred smallpox, but his description does not fit it completely, and measles has also been suggested.""",
            date=when(166, end=(168, 12)), camera={"center": [20.0, 40.5], "zoom": 4.2},
            entities=[ent("Galen", "Q8778", role="physician who described it"), ent("Rome", "Q220", role="the capital, struck in 166"),
                      ent(*ROME_P, show=True), ent("Marcus Aurelius", "Q1430", role="co-emperor"), ent("Lucius Verus", "Q1433", role="co-emperor")])
    reg(st, "italy", "infected"); st.state("rome", active=True, state="infected")

    st.step("danube", "Plague and war on the Danube", "166-168", """Just as the disease spread, Germanic peoples began invading Roman land south of the middle Danube, and the Marcomannic Wars opened in about 166. Ancient writers describe the army as reduced almost to extinction. With the army struggling for manpower, the plague severely limited Rome's response, and the punitive expedition Marcus Aurelius planned was put off. The sickness may also have hurt the tribes across the river.""",
            date=when(166, 9, end=(168, 6)), camera={"center": [15.5, 46.5], "zoom": 5.0},
            entities=[ent("Marcomannic Wars", "Q933963", role="the war on the Danube"), ent(*ROME_P, show=True)])
    reg(st, "danube", "infected"); st.hide("army")
    st.put("danubearmy", start=list(CARNUNTUM), at=list(CARNUNTUM), move="march")

    st.step("aquileia", "Winter camp at Aquileia", "Winter 168-169", """In the spring of 168 Marcus Aurelius and Lucius Verus left Rome and made their headquarters at Aquileia, a major Roman city and frontier military base near the head of the Adriatic. They crossed the Alps into Pannonia, where the Marcomanni and Victuali reportedly withdrew as the imperial army approached, and came back to Aquileia for winter quarters. In the winter of 168-169 the plague broke out among the troops stationed there, and Galen was present to see it at first hand.""",
            date=when(168, 12, end=(169, 2)), camera={"center": [14.0, 45.5], "zoom": 6.0},
            entities=[ent("Galen", "Q8778", role="eyewitness at the camp"), ent("Aquileia", "Q2859274", role="imperial headquarters and winter quarters"),
                      ent(*MARC, role="co-emperor"), ent(*VERUS, role="co-emperor"), ent(*ROME_P, show=True)])
    st.state("aquileia", active=True, state="infected"); reg(st, "italy", "peak")
    st.put("danubearmy", at=list(AQUILEIA), move="march", via=[(15.5, 46.8)])
    conj(st)

    st.step("verus", "Death of Lucius Verus", "169", """Lucius Verus, who had directed the Parthian war whose returning army was the traditional carrier, fell ill on the way back to Rome from the front and died in January or February 169. Accounts differ on the cause: the plague, given as certain, probable or possible, or a fatal stroke; a story of poisoning is thought unlikely. Marcus Aurelius, now sole emperor, had to rebuild an army reduced by sickness and recruited soldiers from among "gladiators, slaves, and bandits". The disease was particularly deadly in the cities and within the army, and Marcus himself would die in 180, possibly of it.""",
            date=when(169), camera={"center": [14.0, 44.5], "zoom": 5.0},
            entities=[ent("Lucius Verus", "Q1433", role="co-emperor, died in 169"), ent("Marcus Aurelius", "Q1430", role="sole emperor"), ent(*ROME_P, show=True)])
    reg(st, "italy", "peak")

    st.step("offensive", "The army rebuilt, the offensive", "169-171", """After a delay of two years the emperor launched an attack against the Germanic tribes in 169. While the army was occupied, the Marcomanni crossed the Danube, defeated a Roman force near Carnuntum and besieged Aquileia, but by 171 the Roman army had driven the invaders out of Roman territory. The war went on sporadically until 180, and the ongoing conflict fed a cycle of instability in the region. The army's march back to the Danube is reconstructed.""",
            date=when(169, 6, end=(171, 12)), camera={"center": [15.5, 47.0], "zoom": 5.3},
            entities=[ent("Marcomannic Wars", "Q933963", role="the war"), ent("Marcus Aurelius", "Q1430", role="leads the offensive"), ent(*ROME_P, show=True)])
    st.put("danubearmy", at=list(CARNUNTUM), move="march", via=[(15.5, 46.8)])
    conj(st)
    pass

    st.step("everywhere", "Nearly every corner of the empire", "172", """By 172 the plague had reached nearly every corner of the empire, and Ammianus Marcellinus reported that it spread to Gaul and to the legions along the Rhine. Archaeological records suggest that Roman trade in the Indian Ocean from the ports of Roman Egypt suffered a major setback after the plague. Estimates of the dead vary widely, from 2 to 33 per cent of the empire's population, with most around ten per cent and death rates of up to 15 per cent in the cities and the army.""",
            date=when(172), camera={"center": [14.0, 41.0], "zoom": 3.3},
            entities=[ent(*ROME_P, show=True), ent("Gaul", "Q38060", role="reached by the plague"), ent("Roman Egypt", "Q202311", role="its Indian Ocean trade suffered")])
    for k in ("rhine", "egypt", "iberia"):
        reg(st, k, "infected")

    st.step("tail", "A long tail", "173-179", """The sickness did not end quickly. Galen called it very long lasting, and it endured until about 180, with the Marcomannic fighting dragging on along the Danube. Historians disagree on how much it mattered: some, following Niebuhr, saw the start of decline, while a team of six historians has questioned that "extreme" position as ignoring scholarship that suggests a less than catastrophic outcome. Research published in 2024 links the epidemic with a cooler, drier climate phase, and some have suggested a rise in the cult of Asclepius, which the inscriptions do not support.""",
            date=when(173, end=(179, 12)), camera={"center": [14.0, 43.5], "zoom": 3.6},
            entities=[ent(*ROME_P, show=True)])
    for k in ("italy", "danube", "rhine", "egypt", "iberia"):
        reg(st, k, "peak")
    pass

    st.step("end", "The end of the plague, 180", "180", """The epidemic is reckoned to have ended around 180, the year Marcus Aurelius died, perhaps of the disease. Cassius Dio reports that another outbreak followed in Rome in 189, killing up to 2,000 people a day; it was possibly a return of the same disease, and whether it reached beyond the capital is unknown. The total death toll is put at five to ten million, roughly a tenth of the empire.""",
            date=when(180), camera={"center": [14.0, 43.5], "zoom": 3.6},
            entities=[ent("Marcus Aurelius", "Q1430", role="died in 180"), ent(*ROME_P, show=True)])
    for k in ("east", "anat", "italy", "danube", "rhine", "egypt", "iberia"):
        reg(st, k, "recovered")

    feats = [
        city("seleucia", SELEUCIA, "Seleucia", name="Seleucia on the Tigris", qid="Q1136681"),
        city("smyrna", SMYRNA, "Smyrna", name="Smyrna", qid="Q1379299", kind="port"),
        city("rome", ROME, "Rome", name="Rome", qid="Q220"),
        city("aquileia", AQUILEIA, "Aquileia", name="Aquileia", qid="Q2859274"),
        march("route", "Return of the army, 166 (reconstructed)", chain(RET1, RET2, RET3), route_kind="campaign"),
    ]
    labels = {"east": "Mesopotamia and Syria", "anat": "Aegean Anatolia", "italy": "Italy", "danube": "Danube frontier",
              "rhine": "Gaul and the Rhine", "egypt": "Egypt", "iberia": "Hispania"}
    for k, ring in LINES.items():
        feats.append(region("r" + k, "spread", labels[k], ring, side="rome", conjectural=True))
    return st.doc(
        schema=3, slug="antonine-plague", kind="epidemic",
        entity={"name": "Antonine Plague", "wikidata": "Q599141"},
        title="The Antonine Plague, 165-180", date_label="165-180", year=165,
        period={"start": {"year": 165}, "end": {"year": 180}},
        camera={"center": [22.0, 41.0], "zoom": 3.2},
        intro="""The Antonine Plague, also called the Plague of Galen, was the first known pandemic of the Roman Empire. It appeared in 165 at Smyrna and, by the ancient account, among the army besieging Seleucia in the winter of 165-166, then travelled west with the troops returning from the Parthian war of Lucius Verus. It reached Rome in 166, struck the army on the Danube and at Aquileia, may have killed Verus in 169, and by 172 had touched almost every part of the empire before fading about 180. The cause is uncertain, with smallpox the usual guess; the death toll of five to ten million, about a tenth of the empire, is an estimate.""",
        outcome="The epidemic faded around 180 after killing millions and weakening the army; its place in Rome's decline is still debated.",
        uncertainty="The army's route home and every infected region are reconstructions from general statements in the sources, which give no town-by-town dates; the Rhine, Danube, Egypt and Spain areas are assumptions around named towns. Sources differ on the origin (Seleucia tradition versus the earlier case at Smyrna), and on Seleucia itself: one account has a Roman siege, another has the citizens opening their gates before the city was sacked. They differ on the disease: scholars have generally preferred smallpox, and one view holds Galen's description sufficient to identify a disease related to smallpox, while another finds it not completely consistent with smallpox and measles has been suggested; there is as yet no genetic evidence. Lucius Verus's death in 169 is put down to the plague, as certain, probable or possible, or to a fatal stroke on the road in January 169. The delay before the Roman offensive is given as two years, ending with an attack in 169, while another account has a postponed expedition setting out in the spring of 168. The death toll is estimated at 5-10 million, about 10 per cent, with estimates ranging from 2 to 33 per cent (1.5 to 25 million); other figures, given without a named source, put deaths in the 165-168 outbreak at about 3.5 to 5 million and the total at 7 to 8 million, and Otto Seeck believed over half the population perished. Dio's 189 outbreak at Rome is described both as the disease returning and as another, possibly related, epidemic.",
        legend=[{"swatch": "#b91c1c", "label": "Infected area (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Army's return (reconstructed)", "style": "line"}],
        sources=[{"title": "Antonine Plague - Wikipedia", "url": "https://en.wikipedia.org/wiki/Antonine_Plague", "kind": "web"}],
        sides=[{"id": "rome", "name": "Roman Empire", "color": "#b91c1c", "polity": {"name": "Roman Empire", "wikidata": "Q2277"}}],
        units=[{"id": "army", "side": "rome", "kind": "army", "label": "Army returning from Parthia"},
               {"id": "danubearmy", "side": "rome", "kind": "army", "label": "Army of the Danube"}],
        features=feats)
