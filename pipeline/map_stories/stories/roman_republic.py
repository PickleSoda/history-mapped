"""Roman Republic, 509-27 BCE: the Roman conquest of Italy, the Mediterranean, Gaul and the East — map story builder (schema 3, expansion).
Sources: the Wikipedia article "Roman Republic" (sections on the early campaigns, Italian wars, Pyrrhic, Punic, Macedonian and
Seleucid wars, the Gracchan period, Marius, civil wars, the triumvirates), read through `brief` and `research`; plus the linked
articles Battle of the Allia, Marcus Furius Camillus, Philip V, Seleucid Empire, Gaius Marius, Julius Caesar and Battle of Alesia.
Anchors: battle sites and towns from OSM/Wikidata points returned by `places` (Allia, Zama, Actium carry the brief's P625).
Reconstructed: every army route (waypoints are plausible land or coast lines, not sourced itineraries), the shaded
"Roman domain" areas (hulls around named places), and a few sites without a checked point (Mylae, Ecnomus, Akragas, Cap Bon,
Narbo, Populonia, the Rubicon, Antioch, Zela, Caralis)."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

# ── places (lon, lat) ──
ROME = (12.483, 41.893)
VEII = (12.401, 42.024)
ALLIA = (12.52, 42.0175)            # P625 (brief)
CAPUA = (14.21, 41.108)
BENEVENTUM = (14.782, 41.13)
POPULONIA = (10.49, 42.99)          # conjectural (general knowledge)
TARANTO = (17.243, 40.471)
HERACLEA = (16.657, 40.179)
EPIRUS = (20.4, 39.6)               # conjectural: Ionian coast of Epirus
BRUNDISIUM = (17.946, 40.638)
MESSINA = (15.554, 38.194)
SYRACUSE = (15.29, 37.07)
LILYBAEUM = (12.434, 37.798)
AKRAGAS = (13.58, 37.29)            # conjectural
MYLAE = (15.25, 38.22)              # conjectural
ECNOMUS = (13.94, 37.1)             # conjectural
LIPARI = (14.95, 38.47)
CAP_BON = (11.1, 36.85)             # conjectural landing (Aspis)
CARTHAGE = (10.323, 36.853)         # P625 (brief)
OSTIA = (12.28, 41.75)
CNOVA = (-0.988, 37.616)
SAGUNTUM = (-0.279, 39.679)
CANNAE = (16.151, 41.297)
TRASIMENE = (12.1, 43.2)
ZAMA = (9.449, 36.299)              # P625 (brief)
UTICA = (10.062, 37.057)            # P625 of Utica, Tunisia (Q166523)
ANTIOCH = (36.16, 36.2)             # conjectural (general knowledge)
ZELA = (35.89, 40.3)                # conjectural: modern Zile
CARALIS = (9.11, 39.22)             # conjectural: south Sardinian coast
CYNO = (22.567, 39.417)
THERMO = (22.51, 38.796)
MAGNESIA = (27.433, 38.613)
PYDNA = (22.618, 40.395)
CORINTH = (22.927, 37.939)
DYRR = (19.446, 41.313)
CIRTA = (6.608, 36.364)
NUMIDIA = (7.3, 35.5)               # P625 of Kingdom of Numidia (brief)
AQUAE = (5.447, 43.53)
VERCELLAE = (8.417, 45.317)
NARBO = (3.0, 43.18)                # conjectural
MASSALIA = (5.378, 43.296)
ALESIA = (4.469, 47.542)
ARIMINUM = (12.568, 44.059)
PHARSALUS = (22.384, 39.295)
ALEXANDRIA = (29.895, 31.199)
THAPSUS = (11.03, 35.62)
MUNDA = (-4.784, 37.199)
PHILIPPI = (24.284, 41.013)
ACTIUM = (20.725, 38.925)           # P625 (brief)
EPHESUS = (27.339, 37.94)
BRITAIN = (1.4, 51.2)               # conjectural: Kent landing area

POLITY = ("Roman Republic", "Q17167")
CARTH = ("Ancient Carthage", "Q2429397")
GAULS = ("Gauls", "Q273854")
SELEUCID = ("Seleucid Empire", "Q93180")
NUMID = ("Kingdom of Numidia", "Q102679")

# ── route segments ──
HANN = [CNOVA, SAGUNTUM, (0.87, 40.72), (2.87, 42.47), (4.8, 43.9), (6.9, 45.2), (8.9, 45.2), (9.6, 45.0),
        (11.88, 43.46), TRASIMENE, (13.6, 42.4), CANNAE]
PYR = [EPIRUS, (19.4, 39.7), (18.4, 39.75), (17.6, 39.95), TARANTO]
# Ecnomus article: the fleet crossed to Sicily at Messana, then sailed south and west to Phintias (Licata).
FPW = [OSTIA, (11.3, 40.4), (13.6, 39.2), LIPARI, MYLAE, (15.45, 38.38), (15.70, 38.30), (15.62, 38.21), (15.56, 38.02),
       (15.45, 37.6), (15.42, 37.05), (15.22, 36.55), (14.45, 36.65), ECNOMUS, (12.5, 37.0), CAP_BON]
SCIP = [ROME, OSTIA, (11.6, 40.2), (12.8, 38.6), (11.4, 37.7), (10.3, 37.3), UTICA, ZAMA]
EAST = [BRUNDISIUM, (18.8, 40.95), DYRR, (21.0, 40.6), CYNO, THERMO, (22.9, 39.6), (23.0, 40.7), (24.4, 40.95),
        (26.4, 40.3), (27.2, 39.3), MAGNESIA]
CG1 = [ROME, (11.0, 43.8), (8.9, 44.4), (7.0, 43.7), MASSALIA, (4.8, 45.0), (4.5, 47.0), ALESIA]
CG2 = [ALESIA, (7.0, 46.5), (10.0, 45.0), ARIMINUM, ROME, CAPUA, BRUNDISIUM, (18.8, 40.95), DYRR, (20.8, 40.4),
       (21.8, 39.9), PHARSALUS, (22.94, 39.36), (24.2, 37.8), (26.0, 35.9), (28.0, 33.8), ALEXANDRIA]
# Caesar article: Alexandria, Antioch, Zela, back to Italy, Africa (late 47), Thapsus, Utica, Italy via Sardinia, Spain.
CG3 = [ALEXANDRIA, (33.0, 33.6), ANTIOCH, (36.4, 38.4), ZELA, (32.5, 40.0), (29.0, 40.6), (26.4, 40.3), (24.4, 40.95),
       (22.9, 40.6), (21.0, 40.6), DYRR, (18.8, 40.95), BRUNDISIUM, CAPUA, ROME, (12.0, 39.6), LILYBAEUM, (11.6, 36.9),
       THAPSUS, (10.6, 36.3), UTICA, (9.6, 38.0), CARALIS, (10.8, 40.6), ROME, (11.0, 43.8), (8.9, 44.4), (7.0, 43.7),
       MASSALIA, NARBO, (2.2, 41.6), (0.5, 40.4), (-0.6, 38.6), (-3.0, 37.6), MUNDA]


def build() -> dict:
    st = Story()
    base = [ent(*POLITY, role="the state", show=True)]

    # 1
    st.step("founding", "A city among Latin neighbours", "509–396 BCE", """The Republic began, in the traditional account, when
        the last king, Tarquin the Proud, was expelled in 509 BCE and two annually elected consuls took his place. Most modern
        scholars read this as a quasi-mythical account of an aristocratic coup within Tarquin's own family, or of an Etruscan
        occupation of Rome, rather than a popular revolution. What is clearer is the first work of the new state:
        war on its doorstep. Rome beat the neighbouring Latin cities at Lake Regillus in 496 and later fights, took a heavy defeat
        at the Cremera in 477 from Etruscan Veii, and finally destroyed Veii in 396, securing Latium and the nearby Etruscan border.""",
            date=when(-509, end=(-396,)), camera={"center": [12.6, 42.0], "zoom": 7.0},
            entities=base + [ent("Roman Kingdom", "Q201038", role="the monarchy it replaced")])
    st.state("rome", active=True)
    st.state("veii", active=True, state="captured", by="r")
    st.state("domlatium", active=True)
    st.put("rom", start=list(ROME), at=list(VEII), move="march")
    st.note(offset(VEII, east=-30_000, north=40_000), "Veii destroyed, 396", "capture")

    # 2
    st.step("allia", "The Gauls at the Allia", "about 390–387 BCE", """Gallic tribes were invading Italy from the north by 390
        BCE, the traditional date of the battle; modern historians favour about 387. The Senones met the Romans where the Allia
        brook joins the Tiber, about 16 km north of Rome, routed them and then sacked the city, though no destruction layer has
        been found, so the damage may have been slight. Writers of the 1st century BCE treated the sack as the worst outrage in
        Roman history. Marcus Furius Camillus is famous in tradition for defending Rome after the battle, but modern scholars doubt
        much of his story. Rome then resumed its expansion, giving the people of conquered Veii citizenship without the vote.""",
            date=when(-390), camera={"center": [12.4, 43.0], "zoom": 6.2},
            entities=base + [ent(*GAULS, role="invaders from the north", show=True),
                             ent("Battle of the Allia", "Q655777", role="Roman rout"),
                             ent("Marcus Furius Camillus", "Q294862", role="Rome's defender in tradition")])
    st.state("allia", active=True)
    st.put("gaul", start=[11.3, 44.5], at=list(ROME), move="advance", via=[(12.0, 43.3), ALLIA])
    conj(st)
    st.put("rom", at=list(ALLIA), state="routed")

    # 3
    st.step("italy", "Latins, Samnites and Etruscans", "343–282 BCE", """Rome's conquest of Italy was fought in the century after
        the Gallic shock. It won two battles against the Samnites in 343–341, then in the Latin War of 340–338 beat its former
        Latin allies at Vesuvius and the Trifanum, and the Latins submitted. A Second Samnite War, begun in 327, ended with the
        Samnite defeat at Bovianum in 305. In 298 the Samnites rebelled and beat a Roman army, then built a coalition of Rome's old
        enemies, but this Third Samnite War ended in Roman victory in 290. In 282 the battle at Populonia finished off the last
        vestiges of Etruscan power in the region. Rome was now the major power in Italy, with colonies on annexed Samnite land.""",
            date=when(-343, end=(-282,)), camera={"center": [13.2, 42.0], "zoom": 5.8},
            entities=base + [ent("Etruscans", "Q17161", role="last Etruscan power broken", show=True)])
    st.hide("gaul")
    st.state("domcentral", active=True)
    st.put("rom", at=list(BENEVENTUM), move="march", via=[(12.9, 41.6), CAPUA])
    conj(st)
    st.state("capua", active=True)
    st.state("populonia", active=True)

    # 4
    st.step("pyrrhus", "Pyrrhus and the elephants", "280–272 BCE", """When Roman ships entered Tarentum's harbour in 282 and some
        were sunk, the Greek city asked Pyrrhus of Epirus for help. He landed in 280 with about 25,500 men and 20 elephants and won
        at Heraclea because the Roman cavalry feared the animals. At Asculum in 279 his hard-won victory gave us the phrase
        Pyrrhic. He then crossed to Sicily against Carthage but lost local support, returned, and was beaten at Beneventum in 275.
        He left Italy, still holding Tarentum with a garrison, and his death in battle at Argos in 272 forced the city to
        surrender to Rome.""",
            date=when(-280, end=(-272,)), camera={"center": [16.5, 40.3], "zoom": 5.8},
            entities=base + [ent("Pyrrhus of Epirus", "Q172353", role="Greek king who came to help Tarentum")])
    st.state("pyrroute", active=True, line=sea_chain(PYR))
    st.state("domsouth", active=True)
    st.state("taranto", active=True, state="captured", by="r")
    st.state("heraclea", active=True)
    st.put("pyr", start=list(EPIRUS), at=list(HERACLEA), move="sail", via=PYR[1:])
    conj(st)
    st.put("rom", at=list(HERACLEA), move="march", via=[(15.8, 40.6)])
    conj(st)

    # 5
    st.step("punic1", "The First Punic War: Rome builds a navy", "264–241 BCE", """Rome crossed to Sicily in 264 to help the
        Mamertines of Messina against Carthage and Syracuse. Carthage's fleet kept the Romans from taking coastal cities, so Rome
        copied a captured ship, built 100 quinqueremes in two months and added the corvus, a boarding bridge. Duilius won at Mylae
        in 260, taking or sinking 44 ships. Regulus landed in Africa in 256 with about 18,000 men but was crushed on the Bagradas
        plain in 255, and a storm wrecked 184 of 264 Roman ships. Carthage lost Sicily and Sardinia in the end.""",
            date=when(-264, end=(-241,)), camera={"center": [13.2, 38.4], "zoom": 5.3},
            entities=base + [ent(*CARTH, role="rival sea power", show=True),
                             ent("Carthage", "Q6343", role="the Punic capital")])
    st.hide("pyr")
    st.state("pyrroute", active=False)
    st.state("domsicily", active=True)
    st.state("fpwroute", active=True, line=sea_chain(FPW))
    st.state("messina", active=True)
    st.state("syracuse", active=True)
    st.state("lilybaeum", active=True)
    st.state("carthage", active=True)
    st.put("rom", at=list(MESSINA), move="march", via=[(16.25, 39.3), (15.65, 38.11)])
    conj(st)
    st.put("rfleet", start=list(OSTIA), at=list(CAP_BON), move="sail", via=FPW[1:-1])
    conj(st)
    st.note(offset(MYLAE, east=40_000, north=60_000), "Mylae, 260: 44 ships taken or sunk", "clash")

    # 6
    st.step("hannibal", "Hannibal crosses the Alps", "219–216 BCE", """Carthage rebuilt its power in southern Hispania, and in 219
        Hannibal took Saguntum, south of the Ebro, which began the Second Punic War. In 218 he crossed the Ebro with about
        100,000 men and 37 elephants, passed through Gaul and over the Alps, perhaps by the Col de Clapier, losing
        nearly half his force. He then beat the Romans at the Ticino, the Trebia and Lake Trasimene. At Cannae in 216 he enveloped
        a Roman army of some 80,000, of whom only 14,500 escaped, and 80 senators died.""",
            date=when(-219, end=(-216,)), camera={"center": [8.0, 41.5], "zoom": 4.4},
            entities=base + [ent("Second Punic War", "Q6271", role="the war"),
                             ent("Hannibal", "Q36456", role="Carthaginian general"),
                             ent(*CARTH, role="the enemy", show=True)])
    st.state("fpwroute", active=False)
    st.state("hannroute", active=True, line=chain(HANN))
    st.state("domspainc", active=True)
    st.state("saguntum", active=True)
    st.state("cnova", active=True)
    st.state("cannae", active=True)
    st.hide("rfleet")
    st.hide("rom")
    st.put("rom2", start=list(ROME), at=list(CANNAE), move="march", via=[CAPUA, BENEVENTUM, (15.6, 41.1)], state="destroyed")
    conj(st)
    st.put("hann", start=list(CNOVA), at=list(CANNAE), move="march", via=HANN[1:-1])
    conj(st)

    # 7
    st.step("zama", "Scipio carries the war to Africa", "204–202 BCE", """Cannae set off a wave of defections among Rome's allies
        in the south, but Rome turned to a slow reconquest, taking Syracuse and recovering Capua and Tarentum. In Hispania the younger Publius
        Scipio, the future Africanus, took Carthago Nova and ended the Punic threat there at Ilipa. Elected consul in 205, he
        landed in Africa in 204, took Utica and won the Battle of the Great Plains. Hannibal was sent to face him at Zama in 202,
        where Masinissa's Numidian cavalry routed the Punic wings. The peace left Carthage nothing outside its African core.
        Scipio's sea route and Hannibal's passage home from Italy are drawn as simple, reconstructed lines.""",
            date=when(-204, end=(-202,)), camera={"center": [11.5, 38.0], "zoom": 5.0},
            entities=base + [ent("Battle of Zama", "Q200056", role="decisive battle"),
                             ent("Hannibal", "Q36456", role="sent to face Scipio"),
                             ent(*CARTH, role="defeated", show=True)])
    st.state("hannroute", active=False)
    st.state("domspainc", active=False)
    st.state("zama", active=True)
    st.hide("rom2")
    st.put("scip", start=list(ROME), at=list(ZAMA), move="sail", via=SCIP[1:-1])
    conj(st)
    st.put("hann", at=list(ZAMA), move="sail", via=[(16.2, 40.3), (16.6, 39.6), (17.13, 39.08), (16.8, 37.3), (14.9, 35.2), (11.5, 36.6), (10.3, 36.5)])
    conj(st)

    # 8
    st.step("east", "Macedon and the Seleucids", "200–188 BCE", """With Hannibal beaten, Rome turned east. Philip V of Macedon
        had sought Hannibal's alliance, and in 197 a Roman and Greek army beat him at Cynoscephalae in the Second Macedonian
        War; Rome then declared the Peace of the Greeks and left. The Seleucid Empire, with Hannibal reported as an adviser,
        pressed into Greece, so Rome came back under Scipio. After Thermopylae the Romans followed the Seleucids over the
        Hellespont, the first Roman army in Asia, and beat them at Magnesia in 190. By the Treaty of Apamea in 188 the Seleucids
        paid an indemnity and left Anatolia, and Rome again withdrew, leaving no great power in Greece.""",
            date=when(-200, end=(-188,)), camera={"center": [23.5, 39.3], "zoom": 5.0},
            entities=base + [ent("Philip V of Macedon", "Q237248", role="beaten at Cynoscephalae"),
                             ent(*SELEUCID, role="defeated at Magnesia", show=True)])
    st.hide("scip")
    st.hide("hann")
    st.state("zama", active=False)
    st.state("eastroute", active=True, line=chain(EAST))
    st.state("cyno", active=True)
    st.state("magnesia", active=True)
    st.put("eastr", start=list(BRUNDISIUM), at=list(MAGNESIA), move="march", via=EAST[1:-1])
    conj(st)
    st.put("sel", at=list(MAGNESIA))
    st.note(offset(THERMO, east=-60_000, north=-60_000), "Thermopylae: Seleucids leave Greece", "event")

    # 9
    st.step("provinces", "Pydna, Corinth and Carthage", "168–146 BCE", """After Philip died in 179, his son Perseus revived
        Macedonian ambitions and Rome fought a Third Macedonian War, winning at Pydna in 168 and ending the monarchy.
        A pretender, Andriscus, led a Fourth Macedonian War in 150–148 and Macedonia became a province. The Achaean League, meeting
        at Corinth, declared war on Sparta and was swiftly beaten, and in 146 Lucius Mummius sacked and destroyed Corinth. In the
        same year the Third Punic War ended with Carthage besieged
        and destroyed after it refused to abandon the coast, and Rome acquired its North African and Iberian lands.""",
            date=when(-168, end=(-146,)), camera={"center": [16.5, 38.8], "zoom": 4.5},
            entities=base + [ent("Perseus of Macedon", "Q207363", role="last king of Macedon"),
                             ent("Carthage", "Q6343", role="destroyed in 146")])
    st.hide("sel")
    st.state("eastroute", active=False)
    st.state("cyno", active=False)
    st.state("magnesia", active=False)
    st.state("dommacedon", active=True)
    st.state("domafrica", active=True)
    st.state("corinth", active=True, state="destroyed")
    st.state("pydna", active=True)
    st.state("carthage", active=True, state="destroyed")
    st.put("eastr", at=list(CORINTH), move="march", via=[(26.4, 40.3), (24.4, 40.95), PYDNA, (22.6, 39.7), THERMO])
    conj(st)
    st.put("scip", start=list(ZAMA), at=list(CARTHAGE), move="march")

    # 10
    st.step("marius", "Gaul, Numidia and the Cimbri", "123–101 BCE", """Gallia Narbonensis became a province in 121 after
        Rome beat the Arverni and Allobroges in southern Gaul, and Narbo was founded in 118. In Africa, Jugurtha seized the
        Numidian throne and the war from 111 to 104 was ended by Gaius Marius, who was elected consul in 107 over senatorial
        objections and captured Jugurtha. Meanwhile, from 113, the Cimbri and Teutons, Germanic tribes from northern Europe, had
        moved into Rome's northern lands and beaten several Roman commanders; Marius, consul five times running, destroyed them
        at Aquae Sextiae in 102 and Vercellae in 101. His wins fed old charges of senatorial corruption and incompetence.""",
            date=when(-123, end=(-101,)), camera={"center": [8.0, 40.3], "zoom": 4.3},
            entities=base + [ent("Gaius Marius", "Q177975", role="consul and victor"),
                             ent("Jugurtha", "Q156173", role="Numidian king"),
                             ent(*NUMID, role="where the war was fought")])
    st.hide("eastr")
    st.hide("scip")
    st.state("domnarbo", active=True)
    st.state("aquae", active=True)
    st.state("vercellae", active=True)
    st.put("mar", start=list(ROME), at=list(VERCELLAE), move="march",
           via=[(11.3, 40.6), (9.6, 38.4), (7.8, 37.0), CIRTA, (6.7, 37.2), (6.2, 39.5), (5.6, 41.5), (5.3, 42.9), AQUAE, (7.7, 44.9)])
    conj(st)
    st.put("jug", at=list(NUMIDIA))
    st.put("teut", at=list(AQUAE), state="destroyed")
    st.put("cimb", at=list(VERCELLAE), state="destroyed")

    # 11
    st.step("sulla", "Allies in revolt, Sulla in the East", "91–85 BCE", """In 91 the Italian allies took up arms in the Social
        War, after a tribune who wanted them made citizens was killed. Rome contained the revolt by conceding citizenship,
        tripling its citizen body. Civil conflict followed in 88: Sulla, given the command against Mithridates of Pontus, saw it
        voted to Marius, marched his army on Rome and then left for the East. Marius and Cinna seized the city, and Sulla,
        declared a public enemy, made peace with Mithridates and prepared to return. His position in Asia is shown only roughly.""",
            date=when(-91, end=(-85,)), camera={"center": [19.0, 39.7], "zoom": 4.4},
            entities=base + [ent("Social War of 91-87 BCE", "Q677316", role="revolt of the Italian allies"),
                             ent("Sulla", "Q483783", role="consul and commander")])
    st.hide("mar")
    st.hide("jug")
    st.hide("teut")
    st.hide("cimb")
    st.state("aquae", active=False)
    st.state("vercellae", active=False)
    st.state("sullaroute", active=True, line=sea_chain([ROME, CAPUA, BRUNDISIUM, (19.7, 38.5), (23.5, 36.8), (26.0, 37.7), EPHESUS]))
    st.put("sulla", start=list(ROME), at=list(EPHESUS), move="march",
           via=[CAPUA, BENEVENTUM, BRUNDISIUM, (19.7, 38.5), (23.5, 36.8), (26.0, 37.7)])
    conj(st)

    # 12
    st.step("sullaback", "Sulla takes Rome", "83–82 BCE", """Sulla came back from the East in 83 with a small but experienced
        army. Local feeling was against him at first, but a run of victories wore down resistance, and at the Battle of the
        Colline Gate, just outside Rome, his troops beat the Marian defenders and took the city. His soldiers ran riot, and Sulla
        drew up lists of the proscribed, who could be killed for their property without punishment; in November 82 he had himself
        made dictator. The route home through
        Brundisium and Capua is a reconstruction.""",
            date=when(-83, end=(-82,)), camera={"center": [19.0, 39.7], "zoom": 4.4},
            entities=base)
    st.state("sullaroute", line=sea_chain([EPHESUS, (26.0, 37.7), (23.5, 36.8), (19.7, 38.5), BRUNDISIUM, (16.0, 41.0), CAPUA, ROME]))
    st.put("sulla", at=list(ROME), move="march",
           via=[(26.0, 37.7), (23.5, 36.8), (19.7, 38.5), BRUNDISIUM, (16.0, 41.0), CAPUA])
    conj(st)
    st.note(offset(ROME, east=-30_000, north=50_000), "Colline Gate, 82", "clash")

    # 13
    st.step("gaul", "Caesar in Gaul", "58–50 BCE", """Julius Caesar, after the consulship of 59 and an alliance with Pompey and
        Crassus, took Transalpine and Cisalpine Gaul and Illyria for five years and then more. His Gallic Wars began
        in 58. He defeated large armies in 58 and 57, crossed to Britain in 55 and 54, the first Roman to do so,
        and broke a union of Gauls at Alesia. By 50 all of Gaul lay in Roman hands. Meanwhile Crassus had been killed in the east
        at Carrhae in 53, and the old alliance with Pompey was coming apart.""",
            date=when(-58, end=(-50,)), camera={"center": [5.0, 46.0], "zoom": 4.6},
            entities=base + [ent("Julius Caesar", "Q1048", role="governor and conqueror"),
                             ent("Gaul", "Q38060", role="the conquered region", show=True)])
    st.hide("sulla")
    st.state("sullaroute", active=False)
    st.state("domgaul", active=True)
    st.state("alesia", active=True)
    st.state("massalia", active=True)
    st.state("caesroute", active=True, line=chain(CG1))
    st.put("caes", start=list(ROME), at=list(ALESIA), move="march", via=CG1[1:-1])
    conj(st)
    st.note(BRITAIN, "Britain, 55 and 54", "event")

    # 14
    st.step("civilwar", "Caesar crosses the Rubicon", "49–48 BCE", """On 10 January 49 Caesar crossed the Rubicon, the legal edge
        of Roman Italy, with his veterans, and swept down the peninsula. Pompey, the consuls and the Senate left Rome for Greece,
        and Caesar entered the city unopposed. Pompey won the first clash in Greece but failed to follow it up, and Caesar beat
        him decisively at Pharsalus in 48. Pompey fled to Egypt and was killed on arrival; Caesar reached Alexandria three days
        later. The Rubicon itself is not located here: Ariminum is only
        the nearest large place, and the whole route is reconstructed.""",
            date=when(-49, 1, end=(-48,)), camera={"center": [18.0, 38.5], "zoom": 4.0},
            entities=base + [ent("Caesar's Civil War", "Q1238338", role="the war"),
                             ent("Julius Caesar", "Q1048", role="commander")])
    st.state("caesroute", line=chain(CG1, CG2))
    st.state("pharsalus", active=True)
    st.state("alexandria", active=True)
    st.state("rome", active=True)
    st.put("caes", at=list(ALEXANDRIA), move="march", via=CG2[1:-1])
    conj(st)
    st.put("pomp", at=list(PHARSALUS))
    st.note(ARIMINUM, "Rubicon crossed, 10 January 49", "event")

    # 15
    st.step("caesarend", "Thapsus and Munda", "47–44 BCE", """Pompey's death did not end the war. After a siege in Alexandria
        and a quick win over Pharnaces at Zela, Caesar returned to Italy and late in 47 sailed for Africa, where the Pompeians
        held out under Metellus Scipio. In 46, having lost perhaps a third of his army, he still beat them at Thapsus, and with
        censorial powers that year he filled the Senate with partisans. The Pompeians fell back to Hispania, where he defeated
        their combined forces at Munda in 45. On 15 March 44 senators led by Cassius and Brutus, arguing that the Republic was in
        danger, assassinated him. The line joins the named stops and is reconstructed.""",
            date=when(-47, end=(-44,)), camera={"center": [15.5, 37.5], "zoom": 3.6},
            entities=base + [ent("Julius Caesar", "Q1048", role="dictator, killed 44")])
    st.state("caesroute", line=chain(CG1, CG2, CG3))
    st.state("pharsalus", active=False)
    st.state("thapsus", active=True)
    st.state("munda", active=True)
    st.put("caes", at=list(MUNDA), move="march", via=CG3[1:-1])
    conj(st)
    st.put("pomp", at=list(MUNDA), move="march", via=[(16.0, 38.0), THAPSUS, (3.0, 37.5)])
    conj(st)

    # 16
    st.step("philippi", "Philippi", "42 BCE", """After the murder of Caesar, Mark Antony, Octavian and Lepidus formed the Second
        Triumvirate and moved against his killers. Brutus and Cassius were defeated at Philippi in 42, and Rome's territories
        were divided among the three. The agreement was fragile: Antony detested Octavian and spent most of his time in the East,
        and in 36 Lepidus was forced into exile and stripped of all his offices but that of pontifex maximus, his provinces going
        to Octavian. The march to Macedonia is shown as a
        reconstructed line through Brundisium and Dyrrhachium.""",
            date=when(-42), camera={"center": [19.0, 40.5], "zoom": 5.0},
            entities=base + [ent("Augustus", "Q1405", role="Octavian, Caesar's adopted son")])
    st.hide("caes")
    st.hide("pomp")
    st.state("caesroute", active=False)
    st.state("thapsus", active=False)
    st.state("munda", active=False)
    st.state("philippi", active=True)
    st.put("oct", start=list(ROME), at=list(PHILIPPI), move="march",
           via=[CAPUA, BRUNDISIUM, (18.8, 40.95), DYRR, (21.0, 40.6), (22.9, 40.8)])
    conj(st)

    # 17
    st.step("actium", "Actium and the end of the Republic", "31–27 BCE", """Antony married Cleopatra, planning to dominate Rome from
        Egypt, and Octavian made war on them. Their defeat at Actium in 31 was followed by the Roman occupation of Alexandria, where
        Antony and Cleopatra died in 30. Octavian received sole imperium in Rome, permanent consular powers and credit for every
        victory, and in 27 the Senate granted him the name Augustus. Historians often mark that year as the start of the Roman
        Empire and the end of the Republic, whose rule had grown from a Latian city to hegemony over the Mediterranean world.""",
            date=when(-31, end=(-27,)), camera={"center": [22.0, 36.0], "zoom": 3.7},
            entities=base + [ent("Battle of Actium", "Q160387", role="naval battle, 31"),
                             ent("War of Actium", "Q2116320", role="the final civil war"),
                             ent("Cleopatra", "Q635", role="queen of Egypt"),
                             ent("Roman Empire", "Q2277", role="what followed", show=True)])
    st.state("philippi", active=False)
    st.state("actium", active=True)
    st.state("alexandria", active=True, state="captured", by="r")
    st.hide("oct")
    st.put("oct2", start=list(BRUNDISIUM), at=list(ALEXANDRIA), move="march",
           via=[(18.35, 40.5), (18.75, 40.05), (19.0, 39.8), ACTIUM, (20.45, 38.85), (20.45, 38.6), (20.15, 38.3), (20.0, 37.2),
                (21.5, 36.3), (22.5, 36.1), (23.15, 35.95), (23.4, 35.3), (24.0, 34.7), (26.0, 34.0), (28.0, 32.0)])
    conj(st)

    features = [
        city("rome", ROME, "Rome", name="Rome", qid=None),
        city("veii", VEII, "Veii", kind="site"),
        city("populonia", POPULONIA, "Populonia, 282", kind="site"),
        city("capua", CAPUA, "Capua"),
        city("taranto", TARANTO, "Tarentum", kind="port"),
        city("heraclea", HERACLEA, "Heraclea, 280", kind="site"),
        city("messina", MESSINA, "Messina", kind="port"),
        city("syracuse", SYRACUSE, "Syracuse", kind="port"),
        city("lilybaeum", LILYBAEUM, "Lilybaeum", kind="port"),
        city("carthage", CARTHAGE, "Carthage", name="Carthage", qid="Q6343", kind="port"),
        city("saguntum", SAGUNTUM, "Saguntum, 219"),
        city("cnova", CNOVA, "Carthago Nova", kind="port"),
        city("cannae", CANNAE, "Cannae, 216", kind="site"),
        city("cyno", CYNO, "Cynoscephalae, 197", kind="site"),
        city("magnesia", MAGNESIA, "Magnesia, 190", kind="site"),
        city("pydna", PYDNA, "Pydna, 168", kind="site"),
        city("corinth", CORINTH, "Corinth, 146"),
        city("aquae", AQUAE, "Aquae Sextiae, 102", kind="site"),
        city("vercellae", VERCELLAE, "Vercellae, 101", kind="site"),
        city("massalia", MASSALIA, "Massalia", kind="port"),
        city("alesia", ALESIA, "Alesia, 52", kind="site"),
        city("pharsalus", PHARSALUS, "Pharsalus, 48", kind="site"),
        city("alexandria", ALEXANDRIA, "Alexandria", kind="port"),
        city("thapsus", THAPSUS, "Thapsus, 46", kind="site"),
        city("munda", MUNDA, "Munda, 45", kind="site"),
        city("philippi", PHILIPPI, "Philippi, 42", kind="site"),
        _site("allia", ALLIA, "Battle of the Allia, 390–387", "Battle of the Allia", "Q655777"),
        _site("zama", ZAMA, "Battle of Zama, 202", "Battle of Zama", "Q200056"),
        _site("actium", ACTIUM, "Battle of Actium, 31", "Battle of Actium", "Q160387"),
        march("pyrroute", "Pyrrhus's crossing, 280", sea_chain(PYR), side="y", route_kind="voyage"),
        march("fpwroute", "Roman fleet to Africa, 260-256", sea_chain(FPW), side="r", route_kind="voyage"),
        march("hannroute", "Hannibal's march, 219-216", chain(HANN), side="c"),
        march("eastroute", "Roman army in the East, 200-190", chain(EAST), side="r"),
        march("sullaroute", "Sulla's journeys to and from the East", sea_chain([ROME, CAPUA, BRUNDISIUM, (19.7, 38.5), (23.5, 36.8), (26.0, 37.7), EPHESUS],
                                                                            [EPHESUS, (26.0, 37.7), (23.5, 36.8), (19.7, 38.5), BRUNDISIUM, (16.0, 41.0), CAPUA, ROME]), side="r"),
        march("caesroute", "Caesar's campaigns, 58-45", chain(CG1, CG2, CG3), side="r"),
        region("domlatium", "extent", "Rome and its neighbours, about 396", hull(ROME, VEII, (12.9, 41.6), (12.3, 41.5), km=22), side="r"),
        region("domcentral", "extent", "Central Italy under Rome, about 282", hull(VEII, POPULONIA, CAPUA, BENEVENTUM, (13.5, 42.3), km=30), side="r"),
        region("domsouth", "extent", "Southern Italy under Rome, 272", hull(TARANTO, HERACLEA, BENEVENTUM, (16.0, 39.5), (16.0, 38.3), km=30), side="r"),
        region("domsicily", "extent", "Roman Sicily, after 241", hull(MESSINA, LILYBAEUM, AKRAGAS, (13.3, 38.1), km=18), side="r"),
        region("domspainc", "extent", "Carthaginian Hispania, about 219", hull(CNOVA, SAGUNTUM, (-5.66, 40.97), (-5.7, 36.6), km=50), side="c"),
        region("dommacedon", "extent", "Roman Macedonia, 148", hull(PYDNA, (21.0, 40.8), (23.5, 41.3), (22.0, 39.7), km=30), side="r"),
        region("domafrica", "extent", "Roman Africa, 146", hull(CARTHAGE, (9.9, 35.0), (10.6, 37.2), km=45), side="r"),
        region("domnarbo", "extent", "Gallia Narbonensis, 121", hull(NARBO, AQUAE, MASSALIA, (4.8, 44.0), km=30), side="r"),
        region("domgaul", "extent", "Gaul, conquered by 50", hull((-1.5, 46.5), (1.5, 50.6), (6.0, 50.0), (7.5, 47.6), (5.5, 43.5), (2.0, 43.1), (-1.5, 43.8), km=20), side="r"),
    ]
    return st.doc(
        schema=3, slug="roman-republic", kind="expansion",
        entity={"name": "Roman Republic", "wikidata": "Q17167"},
        title="The Roman Republic: conquest of Italy, the Mediterranean and Gaul, 509-27 BCE",
        date_label="509-27 BCE", year=-509,
        period={"start": {"year": -509}, "end": {"year": -27}},
        camera={"center": [14.0, 40.0], "zoom": 3.6},
        intro="""The Roman Republic began, in tradition, in 509 BCE with the expulsion of the last king and ended in 27 BCE
        when the Senate gave Octavian the name Augustus. In between, a city-state in Latium won control of Italy, defeated
        Carthage and the Hellenistic kingdoms, conquered Gaul and became hegemon of the Mediterranean world. This story follows
        the territorial growth: the early wars with Latins and Etruscans, the Gallic sack, the Samnite and Pyrrhic wars, the
        three Punic wars, the Macedonian and Seleucid wars, the rise of Marius and Sulla, Caesar's conquest of Gaul and the civil
        wars that ended the Republic. Republican Rome was in a state of near-perpetual war.""",
        outcome="Rome's rule grew from a Latian city to the whole Mediterranean, but the civil wars of 49-30 BCE destroyed the Republic; Octavian's title of Augustus in 27 is often taken as the start of the Empire.",
        uncertainty="""All army and fleet routes are reconstructed waypoints, not sourced itineraries: Pyrrhus's, Hannibal's, the Roman
        fleets, Scipio's, the eastern army's, Marius's, Sulla's, Caesar's and Octavian's. The shaded domain areas are hulls around named places, not borders. Sites
        without checked points (Mylae, Ecnomus, Akragas, Cap Bon, Narbo, Populonia, the Rubicon, Sulla's position in Asia, Antioch, Zela,
        Caralis) are approximate. The Allia and the Gallic sack are dated 390 by tradition and about 387 by most modern historians. The 509 date and the expulsion of the last king follow the traditional histories, and the
        Republic's start is debated: modern scholars doubt the narrative of a popular revolution. Hannibal's army at the Ebro
        is put at about 100,000 soldiers and 37 elephants, but the mobilisation for the invasion is also given as between
        60,000 and 100,000 troops, and historians such as Serge Lancel have questioned the figures for the army that left
        Hispania. Counts for Cannae differ: some 80,000 soldiers in eight legions, of whom only 14,500 escaped, or approximately
        86,000 Roman and allied troops, of whom only about 15,000 survived, most of them from the camp garrisons that had not
        fought. The Gallic Wars are dated 58 to 49 in one account and 58 to 50 in another, which notes that the war has no
        precise end date; Caesar's troops were withdrawn in 50 as civil war approached.""",
        legend=[{"swatch": "#b91c1c", "label": "Roman domain (reconstructed)", "style": "fill"},
                {"swatch": "#7c3aed", "label": "Carthaginian Hispania", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Army or fleet route (reconstructed)", "style": "line"}],
        sources=[{"title": "Roman Republic - Wikipedia", "url": "https://en.wikipedia.org/wiki/Roman_Republic", "kind": "web"},
                 {"title": "Battle of the Allia - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Allia", "kind": "web"},
                 {"title": "Marcus Furius Camillus - Wikipedia", "url": "https://en.wikipedia.org/wiki/Marcus_Furius_Camillus", "kind": "web"},
                 {"title": "Philip V of Macedon - Wikipedia", "url": "https://en.wikipedia.org/wiki/Philip_V_of_Macedon", "kind": "web"},
                 {"title": "Seleucid Empire - Wikipedia", "url": "https://en.wikipedia.org/wiki/Seleucid_Empire", "kind": "web"},
                 {"title": "Gaius Marius - Wikipedia", "url": "https://en.wikipedia.org/wiki/Gaius_Marius", "kind": "web"},
                 {"title": "Julius Caesar - Wikipedia", "url": "https://en.wikipedia.org/wiki/Julius_Caesar", "kind": "web"},
                 {"title": "Battle of Alesia - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Alesia", "kind": "web"}],
        sides=[{"id": "r", "name": "Roman Republic", "color": "#b91c1c", "polity": {"name": POLITY[0], "wikidata": POLITY[1]}},
               {"id": "c", "name": "Carthage", "color": "#7c3aed", "polity": {"name": CARTH[0], "wikidata": CARTH[1]}},
               {"id": "g", "name": "Gauls", "color": "#16a34a", "polity": {"name": GAULS[0], "wikidata": GAULS[1]}},
               {"id": "t", "name": "Cimbri and Teutons", "color": "#65a30d"},
               {"id": "y", "name": "Pyrrhus of Epirus", "color": "#db2777"},
               {"id": "e", "name": "Seleucid Empire", "color": "#d97706", "polity": {"name": SELEUCID[0], "wikidata": SELEUCID[1]}},
               {"id": "n", "name": "Numidia", "color": "#0891b2", "polity": {"name": NUMID[0], "wikidata": NUMID[1]}},
               {"id": "p", "name": "Pompeians", "color": "#475569"}],
        units=[{"id": "rom", "side": "r", "kind": "army", "label": "Roman army"},
               {"id": "rom2", "side": "r", "kind": "army", "label": "Roman field army"},
               {"id": "gaul", "side": "g", "kind": "army", "label": "Gallic warband"},
               {"id": "pyr", "side": "y", "kind": "army", "label": "Pyrrhus's army"},
               {"id": "rfleet", "side": "r", "kind": "fleet", "label": "Roman fleet"},
               {"id": "hann", "side": "c", "kind": "army", "label": "Hannibal's army"},
               {"id": "scip", "side": "r", "kind": "army", "label": "Roman army in Africa"},
               {"id": "eastr", "side": "r", "kind": "army", "label": "Roman army in the East"},
               {"id": "sel", "side": "e", "kind": "army", "label": "Seleucid army"},
               {"id": "mar", "side": "r", "kind": "army", "label": "Marius's army"},
               {"id": "jug", "side": "n", "kind": "army", "label": "Jugurtha's Numidians"},
               {"id": "teut", "side": "t", "kind": "group", "label": "Teutons"},
               {"id": "cimb", "side": "t", "kind": "group", "label": "Cimbri"},
               {"id": "sulla", "side": "r", "kind": "army", "label": "Sulla's army"},
               {"id": "caes", "side": "r", "kind": "army", "label": "Caesar's army"},
               {"id": "pomp", "side": "p", "kind": "army", "label": "Pompeian forces"},
               {"id": "oct", "side": "r", "kind": "army", "label": "Octavian's army"},
               {"id": "oct2", "side": "r", "kind": "army", "label": "Octavian's forces"}],
        features=features,
    )


def _site(fid, at, label, name, qid):
    from pipeline.map_stories.wide import site
    return site(fid, at, label, name, qid)
