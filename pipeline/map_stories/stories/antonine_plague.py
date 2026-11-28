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
RET3 = [SMYRNA, (23.5, 37.5), (18.0, 39.5), (15.5, 40.5), ROME]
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
    st.step("smyrna", "A near-fatal fever at Smyrna", "165", """The first documented case of the plague is placed at Smyrna, a great Anatolian city of the Roman province of Asia, in 165. The orator Aelius Aristides fell so ill that he nearly died, and his writings preserve the episode. Roman tradition looked elsewhere for the origin and told of an outrage in the east, but the surviving evidence points to the Aegean coast already being touched before the army returned from Mesopotamia. Nothing more can be said of the first victims, and the cause of the sickness is still disputed.""",
            date=when(165), camera={"center": [27.5, 38.4], "zoom": 5.5},
            entities=[ent(*ROME_P, role="the empire struck", show=True), ent("Aelius Aristides", "Q354431", role="orator who fell ill"),
                      ent("Smyrna", "Q1379299", role="first documented case")])
    reg(st, "anat", "infected"); st.state("smyrna", active=True, state="infected")

    st.step("seleucia", "Winter outbreak at Seleucia", "Winter 165-166", """Ancient writers agree that the epidemic broke out among the Roman army besieging Seleucia on the Tigris in the winter of 165-166, during the Parthian war of Lucius Verus. The Romans later explained it as divine punishment for soldiers who violated a temple in the city. Seleucia fell and Ctesiphon, the Parthian capital close by, was sacked, and the war ended in 166. Whether the disease started here or reached the army from the Aegean coast, the soldiers were about to carry it west.""",
            date=when(165, 12, end=(166, 2)), camera={"center": [40.0, 35.5], "zoom": 4.8},
            entities=[ent(*PARTH, role="the enemy", show=True), ent(*ROME_P, show=True), ent("Lucius Verus", "Q1433", role="co-emperor on campaign"),
                      ent("Seleucia", "Q1136681", role="the traditional starting point"), ent("Roman-Parthian War of 161-166", "Q1790268", role="the war")])
    reg(st, "east", "infected"); st.state("seleucia", active=True, state="infected")
    st.put("army", start=list(SELEUCIA), at=list(SELEUCIA), move="march")

    st.step("return", "The army carries it west", "Early 166", """The returning troops are the usual explanation for how the disease crossed the empire. From Mesopotamia the army went by way of Syria and Anatolia to Italy, and the sickness travelled with it. The line drawn here is a reconstruction from the general direction the sources give, with a sea leg from the Aegean to Italy; no ancient writer traces the march town by town. In the eastern cities the first wave of illness had already begun to kill.""",
            date=when(166, 1, end=(166, 8)), camera={"center": [28.0, 38.0], "zoom": 3.9},
            entities=[ent(*ROME_P, show=True), ent("Anatolia", "Q51614", role="crossed by the returning army")])
    st.state("route", active=True, line=chain(RET1, RET2, RET3))
    st.put("army", at=list(ROME), move="march", via=[(40.0, 35.5), list(ANTIOCH), (32.0, 37.5), list(SMYRNA), (23.5, 37.5), (18.0, 39.5)])
    conj(st)
    reg(st, "east", "peak"); reg(st, "anat", "peak")

    st.step("rome", "Rome and the physician Galen", "166-168", """The plague reached Rome in 166. The Greek physician Galen left the city for his home in Asia Minor in that year and was recalled in 168 by the two emperors. His brief account is the best medical record, naming fever, diarrhea, a sore throat and a skin eruption, dry or pustular, on about the ninth day. It does not settle what the illness was: most scholars lean to smallpox, but his description does not fit it completely, and measles has also been suggested.""",
            date=when(166, end=(168, 12)), camera={"center": [20.0, 40.5], "zoom": 4.2},
            entities=[ent("Galen", "Q8778", role="physician who described it"), ent("Rome", "Q220", role="the capital, struck in 166"),
                      ent(*ROME_P, show=True), ent("Marcus Aurelius", "Q1430", role="co-emperor"), ent("Lucius Verus", "Q1433", role="co-emperor")])
    reg(st, "italy", "infected"); st.state("rome", active=True, state="infected")

    st.step("danube", "Plague and war on the Danube", "166-168", """Just as the disease spread, Germanic peoples began invading Roman land south of the middle Danube, and the Marcomannic Wars opened in about 166. Ancient writers describe the army as nearly wiped out; the empire's manpower shortage left Marcus Aurelius unable to attack for two years. The Danube area drawn here marks the frontier belt where army and war met the epidemic, and its exact reach is an assumption. The sickness may also have hurt the tribes across the river.""",
            date=when(166, 9, end=(168, 6)), camera={"center": [15.5, 46.5], "zoom": 5.0},
            entities=[ent("Marcomannic Wars", "Q933963", role="the war on the Danube"), ent(*ROME_P, show=True)])
    reg(st, "danube", "infected"); st.hide("army")
    st.put("danubearmy", start=list(CARNUNTUM), at=list(CARNUNTUM), move="march")

    st.step("aquileia", "Winter camp at Aquileia", "Winter 168-169", """In the winter of 168-169 Galen was with troops at Aquileia, the gateway to north-eastern Italy, when the plague broke out among them, and he watched it at first hand. The two emperors were there as well. Moving the Danube force back toward Italy is a reconstruction; the sources place Galen and the emperors at Aquileia but say little of the army's wider moves. The outbreak at the army's winter base shows how the camps themselves served as crowded places where infection could spread.""",
            date=when(168, 12, end=(169, 2)), camera={"center": [14.0, 45.5], "zoom": 6.0},
            entities=[ent("Galen", "Q8778", role="eyewitness at the camp"), ent(*ROME_P, show=True)])
    st.state("aquileia", active=True, state="infected"); reg(st, "italy", "peak")
    st.put("danubearmy", at=list(AQUILEIA), move="march", via=[(15.5, 46.8)])
    conj(st)

    st.step("verus", "Death of Lucius Verus", "169", """Lucius Verus, who had led the eastern war whose army was the traditional carrier, died in 169, and the sources name the plague as a cause. Marcus Aurelius, now sole emperor, had to rebuild an army reduced by sickness and, according to the ancient writers, recruited gladiators, slaves and bandits. His own later death at the end of the plague years is also put down by some to the same disease. Rome, the empire's greatest city, was hard hit at the heart of the crisis.""",
            date=when(169), camera={"center": [14.0, 44.5], "zoom": 5.0},
            entities=[ent("Lucius Verus", "Q1433", role="died of the plague"), ent("Marcus Aurelius", "Q1430", role="sole emperor"), ent(*ROME_P, show=True)])
    reg(st, "italy", "peak")

    st.step("offensive", "The army rebuilt, the offensive", "169-171", """After the two-year pause the emperor attacked the Germanic tribes in 169, and by 171 the Roman army had driven the invaders from imperial territory. The war went on in fits until 180. Instability along the frontier, together with the disease, left the middle Danube a region of constant loss and recovery. The movement back to the Danube is reconstructed, since the sources describe the offensive but give no marching line.""",
            date=when(169, 6, end=(171, 12)), camera={"center": [15.5, 47.0], "zoom": 5.3},
            entities=[ent("Marcomannic Wars", "Q933963", role="the war"), ent("Marcus Aurelius", "Q1430", role="leads the offensive"), ent(*ROME_P, show=True)])
    st.put("danubearmy", at=list(CARNUNTUM), move="march", via=[(15.5, 46.8)])
    conj(st)
    pass

    st.step("everywhere", "Nearly every corner of the empire", "172", """By 172 the plague had reached almost every corner of the empire, according to the traditional account, and Ammianus Marcellinus wrote that it spread to Gaul and to the legions on the Rhine. These areas, along with Egypt and Spain, are drawn as infected in a general way: the sources give the reach, not a dated town-by-town spread. Estimates of the dead vary widely, from 2 to 33 per cent of the empire's population, with about ten per cent the common figure, and higher losses in cities and the army.""",
            date=when(172), camera={"center": [14.0, 41.0], "zoom": 3.3},
            entities=[ent(*ROME_P, show=True), ent("Gaul", "Q38060", role="reached by the plague"), ent("Roman Egypt", "Q202311", role="province drawn infected")])
    for k in ("rhine", "egypt", "iberia"):
        reg(st, k, "infected")
    for k in ("east", "anat"):
        reg(st, k, "recovered")

    st.step("tail", "A long tail", "173-179", """The sickness did not end quickly. It lasted, in waves, until about 180, with the Marcomannic fighting dragging on along the Danube. Historians disagree on how much it mattered: some, following Niebuhr, saw the start of decline, while a team of six historians has questioned that extreme view and pointed to a less catastrophic result. Recent work links the epidemic with a cooler, drier phase, and some have suggested a rise in the cult of Asclepius, which the inscriptions do not support.""",
            date=when(173, end=(179, 12)), camera={"center": [14.0, 43.5], "zoom": 3.6},
            entities=[ent(*ROME_P, show=True)])
    for k in ("italy", "danube", "rhine", "egypt", "iberia"):
        reg(st, k, "peak")
    pass

    st.step("end", "The end of the plague, 180", "180", """The epidemic is reckoned to have ended around 180, the year Marcus Aurelius died, perhaps of the disease. Cassius Dio reports that another outbreak followed in Rome in 189, killing up to 2,000 people a day, though whether that was the same illness returning, and whether it reached beyond the capital, is unknown. The total death toll is put at five to ten million, roughly a tenth of the empire.""",
            date=when(180), camera={"center": [14.0, 43.5], "zoom": 3.6},
            entities=[ent("Marcus Aurelius", "Q1430", role="died in 180"), ent(*ROME_P, show=True)])
    for k in ("italy", "danube", "rhine", "egypt", "iberia"):
        reg(st, k, "recovered")

    feats = [
        city("seleucia", SELEUCIA, "Seleucia", name="Seleucia on the Tigris", qid="Q1136681"),
        city("smyrna", SMYRNA, "Smyrna", name="Smyrna", qid="Q1379299", kind="port"),
        city("rome", ROME, "Rome", name="Rome", qid="Q220"),
        city("aquileia", AQUILEIA, "Aquileia", name="Aquileia"),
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
        intro="""The Antonine Plague, also called the Plague of Galen, was the first known pandemic of the Roman Empire. It appeared in 165 at Smyrna and, by the ancient account, among the army besieging Seleucia in the winter of 165-166, then travelled west with the troops returning from the Parthian war of Lucius Verus. It reached Rome in 166, struck the army on the Danube and at Aquileia, killed Verus in 169, and by 172 had touched almost every part of the empire before fading about 180. The cause is uncertain, with smallpox the usual guess; the death toll of five to ten million, about a tenth of the empire, is an estimate.""",
        outcome="The epidemic faded around 180 after killing millions and weakening the army; its place in Rome's decline is still debated.",
        uncertainty="The army's route home and every infected region are reconstructions from general statements in the sources, which give no town-by-town dates; the Rhine, Danube, Egypt and Spain areas are assumptions around named towns. Sources differ on the origin (Seleucia tradition versus the earlier case at Smyrna), on the disease (smallpox, measles or another) and on the death toll, from 2 to 33 per cent of the population. No genetic evidence exists. Dio's 189 outbreak at Rome may or may not be a return of the same disease.",
        legend=[{"swatch": "#b91c1c", "label": "Infected area (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Army's return (reconstructed)", "style": "line"}],
        sources=[{"title": "Antonine Plague - Wikipedia", "url": "https://en.wikipedia.org/wiki/Antonine_Plague", "kind": "web"}],
        sides=[{"id": "rome", "name": "Roman Empire", "color": "#b91c1c", "polity": {"name": "Roman Empire", "wikidata": "Q2277"}}],
        units=[{"id": "army", "side": "rome", "kind": "army", "label": "Verus's returning army"},
               {"id": "danubearmy", "side": "rome", "kind": "army", "label": "Army of the Danube"}],
        features=feats)
