"""Achaemenid Empire, 550-330 BC — map story builder (schema 3, expansion).
Sources: Wikipedia articles Achaemenid Empire, Cyrus the Great, Hindush, Battle of Pelusium, Battle of Opis,
Battle of Thymbra, Battle of Gaugamela, read through `brief` and `research`.
Anchors: city and battle points from their Wikidata P625 (Thymbra's point lies at Sardis' doorstep and is
treated as conjectural). Reconstructed: all marching routes and sea legs, the regions of each conquest,
the line of Cambyses' western and southern ventures, the route to the Indus, the staging of Darius' Scythian march."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

PASARGADAE = (53.179, 30.2)
ECBATANA = (48.516, 34.806)
SUSA = (48.256, 32.189)
SARDIS = (28.040, 38.488)
THYMBRA = (27.833, 38.667)
BABYLON = (44.421, 32.542)
OPIS = (44.7, 33.181)
BACTRIA = (66.9, 36.76)
PELUSIUM = (32.545, 31.042)
MEMPHIS = (31.251, 29.845)
PERSEPOLIS = (52.89, 29.935)
BEHISTUN = (47.436, 34.390)
GAUGAMELA = (43.25, 36.36)
MARATHON = (23.978, 38.118)
PLATAEA = (23.318, 38.24)
INDUS = (68.0, 26.5)
CYRENE = (21.9, 32.8)
AMMON = (25.519, 29.205)  # Siwa Oasis P625
SECOND_CATARACT = (31.3, 21.8)
BOSPORUS = (29.05, 41.1)
DANUBE = (28.45, 45.28)  # schematic crossing on the lower river; the source names no point
SCYTHIA_N = (29.0, 46.0)
HELLESPONT = (26.4, 40.2)
PTERIA = (35.333, 39.917)  # Battle of Pteria P625

ACH = ("Achaemenid Empire", "Q389688")

L_MEDIA = [PASARGADAE, (50.6, 33.0), ECBATANA]
L_LYDIA = [ECBATANA, (44.0, 36.8), (38.5, 38.8), PTERIA, (31.0, 39.0), THYMBRA, SARDIS]
L_EAST = [SARDIS, (38.0, 37.8), (44.0, 36.8), (51.0, 36.5), (58.0, 37.0), BACTRIA]
L_BABYLON = [BACTRIA, (58.0, 36.0), (51.0, 35.2), ECBATANA, (46.5, 34.0), OPIS, BABYLON]
L_LEVANT = [BABYLON, (40.0, 34.2), (36.5, 33.6)]
L_EGYPT = [(36.5, 33.6), (35.0, 32.5), (34.4, 31.5), PELUSIUM, (31.9, 30.5), MEMPHIS]
L_SOUTH = [MEMPHIS, (30.75, 28.1), (31.18, 27.18), (31.69, 26.56), (32.24, 26.05), (32.64, 25.69),
           (32.87, 24.98), (32.9, 24.09), (32.55, 22.8), (31.63, 22.34), SECOND_CATARACT]  # up the Nile
L_WEST = [MEMPHIS, (28.5, 29.5), AMMON]
L_INDUS = [PERSEPOLIS, (56.0, 28.5), (61.0, 28.0), (65.0, 27.3), INDUS]
L_SCYTHIA = [BOSPORUS, (27.5, 42.8), DANUBE, SCYTHIA_N]
L_ALEX = [HELLESPONT, (27.5, 38.8), (33.0, 37.4), (37.5, 37.0), (40.5, 37.0), GAUGAMELA]
L_PERSEPOLIS = [GAUGAMELA, (44.4, 33.2), SUSA, (51.0, 30.5), PERSEPOLIS]


def build() -> dict:
    st = Story()
    base = [ent(*ACH, role="the empire in the making", show=True)]

    st.step("media", "Cyrus takes Ecbatana", "550 BC",
            """Cyrus, ruler of Persis, rose against his Median overlord in 553 BC. By 550 he had beaten the Medes, taken King Astyages and entered the Median capital Ecbatana, where he styled himself the successor to Astyages and took over the whole Median realm. With it he inherited the territorial quarrels the Medes had with Lydia in the west and with the Neo-Babylonian Empire. The march drawn from Pasargadae, in the Persian heartland, to Ecbatana is schematic; 550 BC is the year from which the Achaemenid Empire is counted.""",
            date=when(-550), camera={"center": [49.5, 33.5], "zoom": 5.0},
            entities=[ent("Median Empire", "Q20437507", role="overthrown", show=True), ent("Cyrus the Great", "Q8423", role="founder"),
                      ent("Persis", "Q3746183", role="home region", show=True)] + base)
    st.state("r-core", active=True)
    st.state("pasargadae", active=True); st.state("ecbatana", active=True, state="captured", by="p")
    st.state("route-media", active=True, line=chain(L_MEDIA))
    st.put("cyrus", start=list(PASARGADAE), at=list(ECBATANA), move="march", via=[(50.6, 33.0)])
    conj(st)

    st.step("lydia", "The fall of Lydia", "547 to 546 BC",
            """King Croesus of Lydia tried to profit from the change of masters in Ecbatana and pushed into former Median land, taking the city of Pteria in Cappadocia. Cyrus marched west, fought a drawn battle there, then followed Croesus to his capital. Before the last engagement at Thymbra he is said to have set camels in front of his men so that the Lydian horses would panic, and Sardis fell in 546 BC. The sources differ on the date and on whether Croesus lived. Subduing the Greek cities of Ionia took Persian generals several more years.""",
            date=when(-547, end=(-546,)), camera={"center": [37.0, 38.0], "zoom": 4.6},
            entities=[ent("Lydia", "Q620765", role="conquered", show=True), ent("Battle of Thymbra", "Q890341", role="decisive battle"),
                      ent("Sardis", "Q232615", role="Lydian capital")] + base)
    st.state("r-lydia", active=True); st.state("sardis", active=True, state="captured", by="p")
    st.state("thymbra", active=True)
    st.note(list(PTERIA), "Drawn battle at Pteria", "clash")
    st.state("route-lydia", active=True, line=chain(L_MEDIA, L_LYDIA))
    st.put("cyrus", at=list(SARDIS), move="march", via=L_LYDIA[1:-1])
    conj(st)

    st.step("east", "Wars on the eastern frontier", "about 545 to 540 BC",
            """With the Medes overthrown, many former Median tributaries revolted, and Cyrus had to fight wars against Bactria and the nomadic Saka in Central Asia, founding garrison towns there, among them Cyropolis. These eastern campaigns are dated to about 545 to 540 BC: after a failed attempt on Gedrosia, he attacked Bactria, Arachosia, Sogdia, Chorasmia, Margiana and other eastern lands. No battlefield is named, so the route drawn is only a likely road from the west to Bactria. Babylonia was now the last major power in Western Asia outside Persian control.""",
            date=when(-545, end=(-540,)), camera={"center": [52.0, 36.0], "zoom": 3.9},
            entities=[ent("Bactria", "Q132646", role="eastern frontier")] + base)
    st.state("route-east", active=True, line=chain(L_EAST))
    st.state("bactria", active=True)
    st.put("cyrus", at=list(BACTRIA), move="march", via=L_EAST[1:-1])
    conj(st)

    st.step("babylon", "Opis and Babylon", "539 BC",
            """Cyrus had taken Elam and its capital Susa by 540 BC. Nothing is known of Persian and Babylonian relations in the years before, but hostilities probably began about 540. In September 539 Cyrus beat the Babylonians at Opis on the Tigris, and Sippar fell without a fight. About 12 October Persian troops under Gubaru entered Babylon and detained King Nabonidus; Cyrus himself entered on 29 October and cast himself as restorer of the order Nabonidus had upset by neglecting Marduk. He is credited with letting the exiled Jews go home to Judah. Babylonia passed to Persia, probably with subject lands such as Syria and Judea, though there is no direct evidence of that.""",
            date=when(-539, 9, end=(-539, 10)), camera={"center": [45.5, 33.5], "zoom": 5.4},
            entities=[ent("Neo-Babylonian Empire", "Q624887", role="conquered", show=True), ent("Battle of Opis", "Q3434300", role="field battle"),
                      ent("Babylon", "Q5684", role="captured city")] + base)
    st.state("r-babylon", active=True); st.state("opis", active=True); st.state("babylon", active=True, state="captured", by="p")
    st.state("route-babylon", active=True, line=chain(L_BABYLON))
    st.put("cyrus", at=list(BABYLON), move="march", via=L_BABYLON[1:-1])
    conj(st)

    st.step("cambyses", "Cambyses and the Phoenician fleet", "530 to 525 BC",
            """Cyrus died in 530 BC. His eldest son Cambyses II took the throne, while the younger Bardiya received a large territory in Central Asia. By 525 Cambyses had brought in Phoenicia and Cyprus, and with them the new Persian navy, which let him plan an attack on Egypt by land and sea. Pharaoh Amasis II had died in 526; his successor Psamtik III lost key allies who went over to the Persians. The march from Babylon to the Levant, and the fleet's path to Cyprus, are drawn as the natural route.""",
            date=when(-530, end=(-525,)), camera={"center": [38.0, 33.5], "zoom": 4.8},
            entities=[ent("Cambyses II", "Q182483", role="king"), ent("Cyrus the Great", "Q8423", role="died 530 BC")] + base)
    st.hide("cyrus")
    st.state("route-levant", active=True, line=chain(L_LEVANT))
    st.put("cambyses", start=list(BABYLON), at=list(L_LEVANT[-1]), move="march", via=L_LEVANT[1:-1])
    conj(st)
    st.put("navy", start=[35.0, 33.3], at=[33.75, 34.85], move="sail", via=[(34.3, 34.1)])
    conj(st)

    st.step("pelusium", "Pelusium and Memphis", "525 BC",
            """Psamtik III stationed his army at Pelusium in the eastern Nile Delta. The Persians beat him there in 525 BC, and he fled to Memphis, where they defeated him again and took him prisoner. He later tried another revolt and killed himself. The battle passed the throne of the pharaohs to Cambyses, and Egypt was annexed to the empire. The Greek historian Herodotus paints Cambyses as an impious madman, yet the epitaph of an Apis bull from 524 shows him taking part in its funeral rites and styling himself pharaoh.""",
            date=when(-525), camera={"center": [33.0, 30.8], "zoom": 6.0},
            entities=[ent("Battle of Pelusium", "Q544239", role="decisive battle"), ent("Memphis", "Q5715", role="captured city"),
                      ent("Ancient Egypt", "Q11768", role="conquered", show=True), ent("Cambyses II", "Q182483", role="king")] + base)
    st.state("r-egypt", active=True); st.state("pelusium", active=True); st.state("memphis", active=True, state="captured", by="p")
    st.state("route-egypt", active=True, line=chain(L_LEVANT, L_EGYPT))
    st.hide("navy")
    st.put("cambyses", at=list(MEMPHIS), move="march", via=L_EGYPT[1:-1])
    conj(st)

    st.step("africa", "Cyrenaica and Nubia", "525 to 522 BC",
            """After the conquest the Libyans and the Greeks of Cyrene and Barca submitted and sent tribute without a fight. Cambyses then turned to the western oases, among them the oasis of Ammon, and to Kush, and settled a garrison, mostly of Jewish soldiers, at Elephantine. Herodotus calls the Ethiopian venture a failure; archaeology instead shows a fortress at the Second Cataract used through Achaemenid times, and Nubia appears among the lands in Darius' inscriptions, so his verdict is doubtful. A planned attack on Carthage is doubted by modern historians. Both lines are schematic.""",
            date=when(-525, end=(-522,)), camera={"center": [27.0, 27.5], "zoom": 4.6},
            entities=[ent("Ancient Egypt", "Q11768", role="satrapy", show=True)] + base)
    st.state("r-africa", active=True)
    st.state("route-west", active=True, line=chain(L_WEST))
    st.state("route-south", active=True, line=chain(L_SOUTH))
    st.put("cambyses", at=list(SECOND_CATARACT), move="march", via=L_SOUTH[1:-1])
    conj(st)

    st.step("usurper", "Death of Cambyses, Darius takes the crown", "522 to 521 BC",
            """In the summer of 522 BC Cambyses heard in Egypt of a revolt in Persia led by a man claiming to be his brother Bardiya, and started home. He was wounded in the thigh in Syria and died of gangrene. Darius, whose own Behistun inscription is the earliest account, says the rebel was a magus named Gaumata and that he overthrew him after seven months. Later writers agree, but historians suspect Darius made this up to justify his usurpation; Pierre Briant suggests the real Bardiya was alive. A second pretender, Vahyazdata, soon failed.""",
            date=when(-522, 7, end=(-521,)), camera={"center": [44.0, 32.5], "zoom": 4.3},
            entities=[ent("Darius I", "Q44387", role="new king"), ent("Bardiya", "Q242267", role="rival or pretender"),
                      ent("Behistun inscription", "Q180012", role="Darius' account")] + base)
    st.hide("cambyses")
    st.state("behistun", active=True)
    st.note([37.0, 33.6], "Cambyses dies of his wound in Syria", "death")

    st.step("indus", "The lower Indus", "late 6th century BC",
            """Cyrus had already crossed the Hindu Kush in 533 BC and collected tribute from the Indus cities, but the conquest of the Indus Valley itself is credited to Darius I and dated only to the 6th century BC. It produced the province of Hindush in the lower valley, which Herodotus calls the easternmost province and which lasted about two centuries until Alexander. The Persepolis archives suggest that an official, Irdubama, was issuing travel permits to people from Hindush in 499/98 BC. No campaign or year of the conquest is recorded, so the march from Persepolis and the region drawn around the lower valley are reconstructions.""",
            date=when(-519, end=(-500,)), camera={"center": [60.0, 29.0], "zoom": 4.4},
            entities=[ent("Darius I", "Q44387", role="king")] + base)
    st.state("r-indus", active=True); st.state("persepolis", active=True)
    st.state("route-indus", active=True, line=chain(L_INDUS))
    st.put("indus-army", start=list(PERSEPOLIS), at=list(INDUS), move="march", via=L_INDUS[1:-1])
    conj(st)

    st.step("scythia", "Across the Bosporus", "513 to 511 BC",
            """In 513 BC Darius led a large army into the Balkans. He crossed the Bosporus on a pontoon bridge, marched up to the Danube, crossed it on a second bridge and tried to defeat the European Scythians north of the river, but was repulsed. Before returning to Asia Minor his army subjugated several Thracian peoples and most lands on the European shore of the Black Sea. His commander Megabazus stayed behind, subduing gold-rich Thrace, the Greek coastal cities and the Paeonians, and about 512 to 511 King Amyntas I of Macedon accepted Persian rule. The road between the bridges is schematic.""",
            date=when(-513, end=(-511,)), camera={"center": [27.5, 43.4], "zoom": 5.0},
            entities=[ent("Thrace", "Q41741", role="subjugated", show=True), ent("Darius I", "Q44387", role="commander")] + base)
    st.state("r-europe", active=True)
    st.state("route-scythia", active=True, line=chain(L_SCYTHIA))
    st.hide("indus-army")
    st.put("darius", start=list(BOSPORUS), at=list(SCYTHIA_N), move="march", via=L_SCYTHIA[1:-1])
    conj(st)

    st.step("greece", "The Greek wars: the empire's western limit", "499 to 479 BC",
            """Greek cities of Asia Minor rose against Persian rule in 499 BC; the Ionian Revolt was put down by 493. Darius had vowed to punish Athens and Eretria for their support, but his forces were beaten by the Athenians at Marathon in 490 and he died before he could launch a new invasion. His son Xerxes invaded in 480, won at Thermopylae and sacked the evacuated city of Athens, but the Greeks decisively beat his fleet at Salamis and he withdrew to Sardis. The army he left under Mardonius was destroyed at Plataea in 479. After a further defeat at Mycale the Greek cities of Asia revolted, and Persia lost all its lands in Europe.""",
            date=when(-499, end=(-479,)), camera={"center": [25.5, 38.5], "zoom": 5.8},
            entities=[ent("Battle of Marathon", "Q31900", role="Persian defeat"), ent("Battle of Plataea", "Q204636", role="Persian defeat"),
                      ent("Xerxes I", "Q129165", role="king")] + base)
    st.state("marathon", active=True); st.state("plataea", active=True)
    st.state("r-europe", active=False)
    st.hide("darius")
    st.put("persian-fleet", start=[27.1, 37.6], at=list(MARATHON), move="sail",
           via=[(25.6, 37.3), (24.75, 37.68), (24.2, 37.85), (24.05, 38.1)])
    conj(st)

    st.step("alexander", "Alexander invades", "334 to 331 BC",
            """Darius III, who had come to the throne through palace murders, was still putting down trouble in Egypt when Alexander of Macedon crossed into Asia Minor in 334 BC. The Persian armies were beaten at the Granicus, at Issus in 333 and finally at Gaugamela in 331. After Gaugamela Darius withdrew toward the Median highlands. The march drawn here runs straight from the Hellespont to the battlefield and leaves out Egypt and the Levant, where Alexander's route actually turned south, so it is a simplified line.""",
            date=when(-334, end=(-331,)), camera={"center": [36.0, 37.5], "zoom": 4.6},
            entities=[ent("Alexander the Great", "Q8409", role="invader"), ent("Darius III", "Q102865", role="last Achaemenid king"),
                      ent("Battle of Gaugamela", "Q179670", role="decisive battle")] + base)
    st.hide("persian-fleet")
    st.state("gaugamela", active=True)
    st.state("route-alex", active=True, line=chain(L_ALEX))
    st.put("alexander", start=list(HELLESPONT), at=list(GAUGAMELA), move="march", via=L_ALEX[1:-1])
    conj(st)
    st.put("darius3", start=list(BABYLON), at=list(GAUGAMELA), move="march", via=[(44.0, 34.8)])
    conj(st)

    st.step("end", "Persepolis and the end of the dynasty", "330 BC",
            """Susa and Persepolis surrendered, and Persepolis burned in early 330 BC. Alexander visited Cyrus' tomb at Pasargadae, found it looted and ordered it repaired. Darius III fled to Ecbatana, was seized by his Bactrian satrap Bessus and murdered; Alexander gave him an honourable funeral. Bessus took the royal name and withdrew into Central Asia, but Alexander caught and executed him. Alexander kept much of the Achaemenid administration, and after his death in 323 the empire's lands were split among his generals.""",
            date=when(-330), camera={"center": [49.5, 32.5], "zoom": 5.0},
            entities=[ent("Alexander the Great", "Q8409", role="conqueror"), ent("Darius III", "Q102865", role="murdered"),
                      ent("Persepolis", "Q129072", role="burnt"), ent("Susa", "Q180773", role="surrendered")] + base)
    st.state("susa", active=True, state="captured", by="m")
    st.state("persepolis", active=True, state="captured", by="m")
    st.state("route-end", active=True, line=chain(L_PERSEPOLIS))
    st.put("alexander", at=list(PERSEPOLIS), move="march", via=L_PERSEPOLIS[1:-1])
    conj(st)
    st.put("darius3", at=list(ECBATANA), move="retreat", via=[(44.5, 35.0), (46.5, 35.0)])
    conj(st)

    features = [
        city("pasargadae", PASARGADAE, "Pasargadae", name="Pasargadae", qid="Q230025", kind="city"),
        city("ecbatana", ECBATANA, "Ecbatana", name="Ecbatana", qid="Q696193", kind="city"),
        city("sardis", SARDIS, "Sardis", name="Sardis", qid="Q232615", kind="city"),
        city("babylon", BABYLON, "Babylon", name="Babylon", qid="Q5684", kind="city"),
        city("memphis", MEMPHIS, "Memphis", name="Memphis", qid="Q5715", kind="city"),
        city("persepolis", PERSEPOLIS, "Persepolis", name="Persepolis", qid="Q129072", kind="city"),
        city("susa", SUSA, "Susa", name="Susa", qid="Q180773", kind="city"),
        city("behistun", BEHISTUN, "Behistun", name="Behistun inscription", qid="Q180012", kind="site"),
        city("bactria", BACTRIA, "Bactria", name="Bactria", qid="Q132646", kind="site"),
        site("thymbra", THYMBRA, "Thymbra, 547 BC", "Battle of Thymbra", "Q890341", conjectural=True),
        site("opis", OPIS, "Opis, 539 BC", "Battle of Opis", "Q3434300"),
        site("pelusium", PELUSIUM, "Pelusium, 525 BC", "Battle of Pelusium", "Q544239"),
        site("gaugamela", GAUGAMELA, "Gaugamela, 331 BC", "Battle of Gaugamela", "Q179670"),
        site("marathon", MARATHON, "Marathon, 490 BC", "Battle of Marathon", "Q31900"),
        site("plataea", PLATAEA, "Plataea, 479 BC", "Battle of Plataea", "Q204636"),
        march("route-media", "Cyrus to Ecbatana", chain(L_MEDIA), route_kind="campaign"),
        march("route-lydia", "Cyrus against Lydia", chain(L_LYDIA), route_kind="campaign"),
        march("route-east", "Cyrus to Bactria", chain(L_EAST), route_kind="campaign"),
        march("route-babylon", "Cyrus to Babylon", chain(L_BABYLON), route_kind="campaign"),
        march("route-levant", "Cambyses to the Levant", chain(L_LEVANT), route_kind="campaign"),
        march("route-egypt", "Cambyses to Memphis", chain(L_EGYPT), route_kind="campaign"),
        march("route-west", "Towards the oasis of Ammon", chain(L_WEST), route_kind="campaign"),
        march("route-south", "Towards Kush", chain(L_SOUTH), route_kind="campaign"),
        march("route-indus", "Persians to the Indus", chain(L_INDUS), route_kind="campaign"),
        march("route-scythia", "Darius over the Bosporus and Danube", chain(L_SCYTHIA), route_kind="campaign"),
        march("route-alex", "Alexander to Gaugamela", chain(L_ALEX), route_kind="campaign"),
        march("route-end", "Alexander to Persepolis", chain(L_PERSEPOLIS), route_kind="campaign"),
        region("r-core", "extent", "Persia and Media, 550 BC", hull(PASARGADAE, ECBATANA, (51.4, 35.6), (52.5, 29.6), km=60), side="p"),
        region("r-lydia", "extent", "Lydia, 546 BC", hull(SARDIS, (33.0, 39.0), (30.0, 38.0), km=50), side="p"),
        region("r-babylon", "extent", "Elam and Babylonia, 539 BC", hull(BABYLON, OPIS, (41.0, 34.5), (46.0, 31.5), SUSA, km=50), side="p"),
        region("r-egypt", "extent", "Egypt, 525 BC", hull(MEMPHIS, PELUSIUM, (31.0, 27.0), km=45), side="p"),
        region("r-africa", "extent", "Cyrenaica, tributary from 525 BC", hull(CYRENE, (23.5, 31.5), km=40), side="p"),
        region("r-indus", "extent", "Hindush, late 6th century BC", hull(INDUS, (66.5, 29.0), (67.5, 24.5), km=60), side="p"),
        region("r-europe", "extent", "Thrace and Macedon, 512 BC", hull((26.0, 41.5), (24.0, 41.2), (22.5, 40.8), km=50), side="p"),
    ]
    return st.doc(
        schema=3, slug="achaemenid-empire", kind="expansion",
        entity={"name": "Achaemenid Empire", "wikidata": "Q389688"},
        title="The Achaemenid expansion, 550-330 BC", date_label="550–330 BC", year=-550,
        period={"start": {"year": -550}, "end": {"year": -330}},
        camera={"center": [45.0, 32.0], "zoom": 3.3},
        intro="""In 550 BC Cyrus of Persis beat the Median king Astyages and took Ecbatana, and by his death in 530 Persian rule ran from the Aegean coast of Asia Minor to the Indus cities that paid him tribute. This story follows the main steps of that growth: Cyrus' defeat of Media, Lydia and Babylon, the Egyptian campaign of his son Cambyses, and Darius' reach to the lower Indus and across the Bosporus into the Balkans. It then shows the empire's western limit in the Greek wars and its end, when Alexander of Macedon took Persepolis in 330 BC. At its peak the empire was the largest of its day; it was ruled through satraps, and later empires adopted many of its systems of government.""",
        outcome="""An empire that at its peak covered some 5.5 million square kilometres, from the Balkans and Cyrenaica to the Indus, had lost its European lands in 479 BC; what remained fell to Alexander in 330 BC, and after his death in 323 most of it passed to the Seleucid Empire and the Ptolemaic Kingdom.""",
        uncertainty="""Every marching route and sea leg is a reconstruction between the places the sources name: they give no road for Cyrus' eastern wars, Cambyses' ventures toward Ammon and Kush, the Indus conquest, or Darius' Scythian march between its two bridges. The regions are schematic hulls around named places, not borders. The Battle of Thymbra article dates that battle to December 547 BC and the empire article puts the fall of Sardis in 546, while the Cyrus article says the exact dates of the Lydian conquest are unknown. The Battle of Opis article dates the battle to September 539, the empire article to October. The Indus conquest is credited to Darius I but dated only to the 6th century. Herodotus' picture of Cambyses as an impious madman conflicts with the Apis epitaph of 524, and whether the man Darius overthrew was a magus impostor or the real Bardiya is disputed.""",
        legend=[{"swatch": "#7c3aed", "label": "Persian march or campaign (reconstructed)", "style": "line"},
                {"swatch": "#a78bfa", "label": "Land taken (schematic)", "style": "fill"},
                {"swatch": "#dc2626", "label": "Battle site", "style": "dot"}],
        sources=[{"title": "Achaemenid Empire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Achaemenid_Empire", "kind": "web"},
                 {"title": "Cyrus the Great — Wikipedia", "url": "https://en.wikipedia.org/wiki/Cyrus_the_Great", "kind": "web"},
                 {"title": "Hindush — Wikipedia", "url": "https://en.wikipedia.org/wiki/Hindush", "kind": "web"},
                 {"title": "Battle of Thymbra — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Thymbra", "kind": "web"},
                 {"title": "Battle of Opis — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Opis", "kind": "web"},
                 {"title": "Battle of Pelusium — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Pelusium", "kind": "web"}],
        sides=[{"id": "p", "name": "Persia", "color": "#7c3aed", "polity": {"name": ACH[0], "wikidata": ACH[1]}},
               {"id": "m", "name": "Macedon", "color": "#dc2626"}],
        units=[{"id": "cyrus", "side": "p", "kind": "army", "label": "Cyrus' army"},
               {"id": "cambyses", "side": "p", "kind": "army", "label": "Cambyses' army"},
               {"id": "navy", "side": "p", "kind": "fleet", "label": "Phoenician fleet"},
               {"id": "darius", "side": "p", "kind": "army", "label": "Darius' army"},
               {"id": "indus-army", "side": "p", "kind": "army", "label": "Army on the Indus"},
               {"id": "persian-fleet", "side": "p", "kind": "fleet", "label": "Persian fleet"},
               {"id": "darius3", "side": "p", "kind": "army", "label": "Darius III"},
               {"id": "alexander", "side": "m", "kind": "army", "label": "Alexander's army"}],
        features=features,
    )
