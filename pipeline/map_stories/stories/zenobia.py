"""Zenobia and the Palmyrene Empire, 267-274 — map story builder (schema 3, campaign).

Sources: the Wikipedia articles on Zenobia (Q189705) and the Palmyrene invasion of Egypt (Q20008219), read through brief and research.
Anchors: city points from places/P625 (Palmyra, Antioch, Alexandria, Ankara, Halabiye, Bosra, Homs, Tyana, Chalcedon, Immae).
Reconstructed: every march line, the Palmyrene extent regions, the Emesa battlefield, the point where Zenobia was caught.

SUPPORT:
accession: Zenobia > Consolidation of power; Zenobia > Regent
euphrates-frontier: Zenobia > Early reign
bosra: Zenobia > Syria and the invasion of Arabia Petraea
syria: Zenobia > Syria and the invasion of Arabia Petraea
egypt: Zenobia > Annexation of Egypt and the campaigns in Asia Minor; Palmyrene invasion of Egypt > lead
partnership: Zenobia > Agreement with Rome
anatolia: Zenobia > Annexation of Egypt and the campaigns in Asia Minor
zenith: Zenobia > Annexation of Egypt and the campaigns in Asia Minor; Zenobia > Empress and open rebellion
rebellion: Zenobia > Empress and open rebellion; Zenobia > Downfall
aurelian-anatolia: Zenobia > Downfall
immae: Zenobia > Downfall; Battle of Immae > Battle
egypt-lost: Zenobia > Downfall; Battle of Immae > Preparations
emesa: Zenobia > Downfall; Battle of Emesa > Preparations, The Battle; Palmyrene Empire > Reconquest by Rome
capture: Zenobia > Downfall; Zenobia > Captivity and fate
triumph: Zenobia > Captivity and fate
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

PALMYRA = (38.2698, 34.5504)
BOSRA = (36.4806, 32.5192)
ANTIOCH = (36.1817, 36.2047)
ALEX = (29.8925, 31.1975)
BABYLON = (31.2332, 30.0174)
ANCYRA = (32.8387, 39.9358)
EMESA = (36.7167, 34.7333)
BYZ = (28.9759, 41.0064)
CHALC = (29.0246, 40.9913)
TYANA = (34.573, 37.823)
HALABIYE = (39.8225, 35.6894)
IMMAE = (36.5695, 36.2379)
PETRA = (35.4746, 30.3258)
ROME = (12.4964, 41.9028)
DAMASCUS = (36.30, 33.51)
JORDAN = (35.55, 31.9)
GAZA = (34.45, 31.5)
PELUSIUM = (32.55, 31.05)
RUSAFA = (38.7564, 35.6278)
CILICIAN = (34.75, 37.28)
EMESA_FIELD = (36.62, 34.78)
CAUGHT = (39.55, 35.65)
ISSUS = (36.22, 36.85)
BELEN = (36.22, 36.49)
APAMEA = (36.40, 35.42)
ROM_EMESA = (36.64, 34.86)

L_BOSRA = [PALMYRA, DAMASCUS, BOSRA]
L_JORDAN = [BOSRA, JORDAN]
L_EGYPT = [JORDAN, GAZA, PELUSIUM, ALEX, BABYLON]
L_ANAT = [ANTIOCH, BELEN, ISSUS, CILICIAN, TYANA, ANCYRA]
L_BACK = [ANCYRA, TYANA, CILICIAN, ISSUS, BELEN, ANTIOCH, EMESA, PALMYRA]
L_AUR1 = [BYZ, CHALC, (30.6, 40.3), ANCYRA]
L_AUR2 = [ANCYRA, TYANA, CILICIAN, ISSUS, BELEN, IMMAE, ANTIOCH]
L_AUR3 = [ANTIOCH, APAMEA, ROM_EMESA, PALMYRA]
L_FLIGHT = [PALMYRA, RUSAFA, CAUGHT]
L_ZAB = [PALMYRA, EMESA, ANTIOCH]

PAL = ("Palmyrene Empire", "Q877875")
ROM = ("Roman Empire", "Q2277")


def build() -> dict:
    st = Story()
    st.step("accession", "Zenobia takes the regency", "267", """Odaenathus had held the highest authority in the Roman East, above the Roman governors, and he was assassinated in 267 together with his eldest son. Zenobia was left to hold the succession for her young son Vaballathus, who took his father's royal titles at once; his earliest known inscription calls him King of Kings. She also used for him the Roman command titles that Odaenathus had held, though these were not hereditary. Rome saw Odaenathus as an imperial appointee, Palmyra saw his rank as inherited, and that disagreement was the first step towards war.""",
            date=when(267), camera={"center": [37.5, 34.5], "zoom": 5.2},
            entities=[ent(*PAL, role="state ruled by Zenobia and Vaballathus"), ent("Zenobia", "Q189705", role="regent"),
                      ent("Vaballathus", "Q507623", role="child king"), ent("Odaenathus", "Q348583", role="assassinated king"),
                      ent("Palmyra", "Q5747", role="capital")])
    st.state("palmyra", active=True)

    st.step("euphrates-frontier", "Guarding the Euphrates", "269", """In her early regency Zenobia turned to the Persian frontier and to the Tanukhids of the Hauran. She fortified settlements on the Euphrates, among them the citadel of Halabiye, later renamed Zenobia. Probably in 269 Vaballathus took the victory title Persicus Maximus, which hints at an unrecorded clash with a Persian army in northern Mesopotamia. How far her rule reached before 270 is disputed: Fergus Millar limits it to Palmyra and Emesa, while Udo Hartmann and others think she inherited all of Odaenathus' territory.""",
            date=when(269), camera={"center": [38.0, 35.0], "zoom": 5.8}, entities=[ent(*PAL), ent("Halabiye", "Q903630", role="fortified citadel"), ent("Sasanian Empire", "Q83891", role="eastern rival")])
    st.state("halabiye", active=True, state="held", by="pal")
    st.state("euphrates", active=True, area=hull(PALMYRA, HALABIYE, EMESA, km=60))

    st.step("bosra", "Zabdas strikes Bosra", "Spring 270", """In spring 270 Claudius Gothicus was fighting the Goths in Thrace, and Zenobia sent her general Septimius Zabdas to Bosra, capital of the province of Arabia. The Roman governor Trassus, who commanded the Legio III Cyrenaica, met the Palmyrenes and was routed and killed. Zabdas sacked the city and destroyed the legion's shrine of Jupiter Ammon. Milestones across Arabia later bore the name of Vaballathus, showing that the province was held.""",
            date=when(270, 4, end=(270, 6)), camera={"center": [37.0, 33.6], "zoom": 6.0},
            entities=[ent(*PAL, show=True), ent(*ROM, role="empire whose province was attacked", show=True), ent("Claudius Gothicus", "Q46762", role="emperor in the Balkans")])
    st.put("zab", start=list(PALMYRA), at=list(BOSRA), move="march", via=[DAMASCUS])
    conj(st)
    st.state("bosra", active=True, state="captured", by="pal")
    st.state("route-bosra", active=True, line=chain(L_BOSRA))

    st.step("syria", "Arabia and Syria submit", "Summer to autumn 270", """After Bosra, Zabdas marched south down the Jordan Valley and met little opposition; a small detachment reached Petra, and Arabia and Judaea were eventually subdued. Syria cost less effort, because Zenobia had real support in Antioch. The Antioch mint stopped striking coins in Claudius' name as the invasion of Arabia began, and by November 270 it issued coins in the name of Vaballathus. The Arabian milestones styled him a Roman commander rather than an emperor, so Zenobia could still claim to act for Rome.""",
            date=when(270, 6, end=(270, 11)), camera={"center": [36.0, 34.2], "zoom": 5.4},
            entities=[ent(*PAL, show=True), ent("Antioch", "Q200441", role="city of Syria with Palmyrene support")])
    st.put("zab", at=list(JORDAN), move="march", via=[(36.1, 32.2)])
    st.state("antioch", active=True, state="held", by="pal")
    st.state("route-bosra", line=chain(L_BOSRA, L_JORDAN))
    st.state("syria-ext", active=True, area=hull(PALMYRA, BOSRA, JORDAN, ANTIOCH, EMESA, km=70))

    st.step("egypt", "The invasion of Egypt", "Autumn 270", """Zosimus puts the invasion of Egypt in summer 270, before Claudius' death, while Watson places it in October 270. The prefect Tenagino Probus was away fighting pirates. Zosimus says Zabdas entered with 70,000 men and beat a Roman force of 50,000, helped by an Egyptian named Timagenes, and left a garrison of 5,000. By early November Probus was back with an army; Zosimus has him retake Alexandria before Zabdas returned and took it again. Probus then fell back to the fortress of Babylon, where Timagenes ambushed the Roman rear; Probus killed himself. There is no evidence that Zenobia ever went to Egypt.""",
            date=when(270, 10, end=(270, 12)), camera={"center": [33.2, 31.2], "zoom": 6.0},
            entities=[ent(*PAL, show=True), ent("Roman Egypt", "Q202311", role="province annexed", show=True), ent("Alexandria", "Q87", role="taken by Zabdas"),
                      ent("Palmyrene invasion of Egypt", "Q20008219", role="the invasion")])
    st.put("zab", at=list(ALEX), move="march", via=[GAZA, PELUSIUM])
    conj(st)
    st.state("alexandria", active=True, state="captured", by="pal")
    st.state("babylon", active=True, state="contested")
    st.state("route-egypt", active=True, line=chain(L_EGYPT))
    st.state("syria-ext", area=hull(PALMYRA, BOSRA, ALEX, ANTIOCH, EMESA, km=70))

    st.step("partnership", "Rule in Aurelian's name", "Late 270 to March 271", """Rome was then split by a succession dispute between Quintillus and Aurelian, and Egyptian papyri stopped using imperial regnal years from September to November 270. From December they used Aurelian's years together with those of Vaballathus. Palmyrene coinage of late 270 carried Aurelian as emperor and Vaballathus as king; by March 271 it gave Vaballathus's own regnal count, reckoned from 267, which made him look Aurelian's senior. No formal agreement is recorded, and Aurelian was too busy in the West to act.""",
            date=when(270, 12, end=(271, 3)), camera={"center": [34.0, 33.0], "zoom": 4.8},
            entities=[ent(*PAL, show=True), ent("Aurelian", "Q46780", role="emperor from late 270"), ent("Quintillus", "Q185844", role="rival claimant")])
    st.hide("zab")

    st.step("anatolia", "Into Asia Minor", "Spring to summer 271", """The advance into Asia Minor may have begun under Zabdas' second-in-command, Septimius Zabbai, but only fully got going when Zabdas arrived in spring 271. The Palmyrenes took Galatia and, by Zosimus' account, reached Ancyra, today's Ankara. Bithynia and the Cyzicus mint stayed outside their control, and an attempt on Chalcedon failed. The campaign is thinly documented, and the west of Asia Minor never came under her rule: no coins with her or Vaballathus' portraits were minted in Asia Minor, and no royal Palmyrene inscriptions have been found there. By August 271 Zabdas was back in Palmyra.""",
            date=when(271, 4, end=(271, 8)), camera={"center": [34.5, 38.2], "zoom": 5.0},
            entities=[ent(*PAL, show=True), ent("Ankara", "Q3640", role="Ancyra, farthest point reached"), ent("Bithynia", "Q373189", role="stayed outside Palmyrene control")])
    st.put("zab", start=list(ANTIOCH), at=list(ANCYRA), move="march", via=[BELEN, ISSUS, CILICIAN, TYANA])
    conj(st)
    st.state("ancyra", active=True, state="captured", by="pal")
    st.state("route-anat", active=True, line=chain(L_ANAT))
    st.state("syria-ext", area=hull(PALMYRA, BOSRA, ALEX, ANCYRA, ANTIOCH, km=80))

    st.step("zenith", "Empress and rebel", "August 271 to spring 272", """In mid-271 the empire stretched from Ancyra to Upper Egypt. An August 271 inscription at Palmyra calls Zenobia pious, a title of Roman empresses, and another calls her sebaste, Augusta. Aurelian marched east in the second half of 271 but was held up by the Goths in the Balkans. In April 272 the Alexandria and Antioch mints dropped his portrait and struck coins for Vaballathus as Augustus and Zenobia as Augusta. This was open rebellion; why she chose that moment is not clear.""",
            date=when(271, 8, end=(272, 4)), camera={"center": [34.0, 35.0], "zoom": 4.2},
            entities=[ent(*PAL, show=True), ent(*ROM, show=True), ent("Aurelian", "Q46780", role="emperor"), ent("Zenobia", "Q189705", role="declared herself empress")])
    st.put("zab", at=list(PALMYRA), move="march", via=[TYANA, CILICIAN, ISSUS, BELEN, ANTIOCH, EMESA])
    conj(st)
    st.state("route-anat", line=chain(L_ANAT, L_BACK))
    st.put("aur", start=list(BYZ), at=list(BYZ))

    st.step("aurelian-anatolia", "Aurelian crosses to Asia", "April to May 272", """Aurelian had wintered at Byzantium and probably crossed into Asia Minor in April 272. Galatia fell easily, because the Palmyrene garrisons seem to have been withdrawn, and Ancyra was retaken without a struggle. Every city of Asia Minor opened its gates, and only Tyana held out briefly before surrendering. That cleared the road to Syria, the Palmyrene heartland.""",
            date=when(272, 4, end=(272, 5)), camera={"center": [33.0, 39.5], "zoom": 5.4},
            entities=[ent(*ROM, role="side under Aurelian", show=True), ent("Aurelian", "Q46780", role="emperor"), ent("Ankara", "Q3640", role="Ancyra retaken")])
    st.put("aur", at=list(CILICIAN), move="march", via=[(30.6, 40.3), ANCYRA, TYANA])
    conj(st)
    st.state("ancyra", state="captured", by="rom")
    st.state("route-aur", active=True, line=chain(L_AUR1, [ANCYRA, TYANA, CILICIAN]))
    st.state("syria-ext", area=hull(PALMYRA, BOSRA, ALEX, ANTIOCH, km=80))

    st.step("immae", "Battle of Immae", "May 272", """In May 272 Aurelian headed for Antioch. About 40 km from the city, at Immae near modern Reyhanlı, he defeated the Palmyrene army under Zabdas. Zenobia, who had waited in Antioch during the fight, withdrew with her army to Emesa. To hide the disaster and cover her retreat she spread word that Aurelian had been taken, and Zabdas paraded a man who looked like the emperor through Antioch. Aurelian entered the city the next day and marched south, beating a Palmyrene garrison on the way.""",
            date=when(272, 5), camera={"center": [36.4, 35.9], "zoom": 7.0},
            entities=[ent(*ROM, role="victor", show=True), ent(*PAL, show=True), ent("Battle of Immae", "Q2273280", role="battle"), ent("Antioch", "Q200441", role="city entered by Aurelian")])
    st.put("zab", start=list(PALMYRA), at=list(IMMAE), move="march", via=[EMESA, ANTIOCH])
    conj(st)
    st.state("immae-site", active=True)
    st.put("aur", at=list(IMMAE), move="attack", via=[ISSUS, BELEN])
    st.state("route-aur", line=chain(L_AUR1, L_AUR2))
    st.state("antioch", state="recovered")
    st.state("syria-ext", area=hull(PALMYRA, BOSRA, ALEX, EMESA, km=80))

    st.step("egypt-lost", "Egypt retaken", "May to June 272", """While Aurelian marched on Antioch, a second Roman force, which he had sent under one of his generals with a fleet, reached Egypt in May 272. Zenobia seems to have drawn most of her troops out of Egypt to defend Syria, whose loss would have ended Palmyra. By early June the Romans held Alexandria, and by the third week of June the rest of Egypt followed. Under Palmyrene rule the grain supply to Rome was not recorded as cut, and the grain ships had sailed in 270 as usual.""",
            date=when(272, 5, end=(272, 6)), camera={"center": [33.5, 33.2], "zoom": 4.8},
            entities=[ent(*ROM, show=True), ent("Roman Egypt", "Q202311", role="province regained"), ent("Alexandria", "Q87", role="retaken by early June")])
    st.put("egy", start=[29.9, 32.0], at=list(ALEX), move="sail")
    conj(st)
    st.state("alexandria", state="recovered")
    st.state("babylon", state="held")
    st.state("syria-ext", area=hull(PALMYRA, BOSRA, JORDAN, EMESA, km=70))

    st.step("emesa", "Battle of Emesa", "Summer 272", """Aurelian gathered reinforcements at Antioch and marched south by way of Apamea. Zabdas drew up the Palmyrene army on a plain near Emesa, and it nearly broke the Romans. In the first flush of success the Palmyrenes advanced too fast and their lines opened, so Roman infantry could attack their flank. Zenobia, beaten, went back to Palmyra on her war council's advice and left her treasury behind.""",
            date=when(272, 6, end=(272, 7)), camera={"center": [37.2, 34.6], "zoom": 7.0},
            entities=[ent(*ROM, role="victor", show=True), ent(*PAL, show=True), ent("Battle of Emesa", "Q2530973", role="battle")])
    st.hide("egy")
    st.put("aur", at=list(ROM_EMESA), move="march", via=[ANTIOCH, APAMEA])
    st.put("zab", start=list(EMESA), at=list(EMESA_FIELD), move="attack")
    st.state("route-aur", line=chain(L_AUR1, L_AUR2, [ANTIOCH, APAMEA, ROM_EMESA]))
    st.state("emesa-site", active=True)
    st.put("zab", state="routed")

    st.step("capture", "Siege and capture", "Summer 272", """In Palmyra Zenobia prepared for a siege while Aurelian cut off the food supply; talks probably failed. The Augustan History has her vow to fight Aurelian with Persian allies, but the story was probably made up to link her to Rome's greatest enemy, and no Persian army came. As things worsened she rode out toward Persia, by Zosimus on a swift camel. Aurelian sent a detachment that caught her before she could cross the Euphrates, and Palmyra surrendered in August 272 once the news arrived. She and her son were sent to Emesa for trial, where most of the court's elite were executed.""",
            date=when(272, 8), camera={"center": [38.6, 35.0], "zoom": 6.4},
            entities=[ent(*PAL, show=True), ent("Zenobia", "Q189705", role="captured"), ent("Palmyra", "Q5747", role="surrendered")])
    st.put("aur", at=list(PALMYRA), move="march")
    st.state("route-aur", line=chain(L_AUR1, L_AUR2, L_AUR3))
    st.state("euphrates", active=False)
    st.put("zab", state="destroyed")
    st.hide("zab")
    st.put("zen", start=list(PALMYRA), at=list(CAUGHT), move="retreat", via=[RUSAFA])
    st.state("palmyra", state="captured", by="rom")
    st.state("route-flight", active=True, line=chain(L_FLIGHT))
    st.state("syria-ext", active=False)

    st.step("triumph", "Aurelian's triumph", "274", """Zenobia's fate is disputed. Zosimus says she died before crossing the Bosporus, whereas most ancient writers and modern scholars agree she was shown in Aurelian's triumph at Rome in 274. John Malalas adds that she was paraded on a dromedary in the eastern cities, displayed in Antioch's hippodrome, and beheaded after the triumph; he is generally unreliable. The account of her trial and of her blaming advisers comes only from later hostile Roman writers. The Palmyrene Empire was gone.""",
            date=when(274), camera={"center": [25.0, 38.0], "zoom": 3.4},
            entities=[ent(*ROM, role="victor", show=True), ent("Aurelian", "Q46780", role="triumphator"), ent("Zenobia", "Q189705", role="captive"), ent("Rome", "Q220", role="site of the triumph")])
    st.hide("aur")
    st.hide("zen")
    st.state("rome", active=True)
    st.state("bosra", active=False)
    st.state("halabiye", active=False)

    features = [
        city("palmyra", PALMYRA, "Palmyra", name="Palmyra", qid="Q5747", kind="city"),
        city("antioch", ANTIOCH, "Antioch", name="Antioch", qid="Q200441", kind="city"),
        city("alexandria", ALEX, "Alexandria", name="Alexandria", qid="Q87", kind="port"),
        city("ancyra", ANCYRA, "Ancyra", name="Ankara", qid="Q3640", kind="city"),
        city("bosra", BOSRA, "Bosra", name="Bosra", kind="city"),
        city("halabiye", HALABIYE, "Halabiye", name="Halabiye", qid="Q903630", kind="town"),
        city("rome", ROME, "Rome", name="Rome", qid="Q220", kind="city"),
        city("babylon", BABYLON, "Babylon fortress", name="Babylon fortress", kind="site"),
        site("immae-site", IMMAE, "Battle of Immae, 272", "Battle of Immae", "Q2273280"),
        site("emesa-site", EMESA_FIELD, "Battle of Emesa, 272", "Battle of Emesa", "Q2530973", conjectural=True),
        march("route-bosra", "Zabdas to Arabia, 270", chain(L_BOSRA), route_kind="campaign"),
        march("route-egypt", "Zabdas to Egypt, 270", chain(L_EGYPT), route_kind="campaign"),
        march("route-anat", "Palmyrene campaign in Asia Minor, 271", chain(L_ANAT), route_kind="campaign"),
        march("route-aur", "Aurelian's march, 272", chain(L_AUR1), route_kind="campaign"),
        march("route-flight", "Zenobia's flight, 272", chain(L_FLIGHT), route_kind="campaign"),
        region("euphrates", "front", "Euphrates frontier", hull(PALMYRA, HALABIYE, EMESA, km=60), side="pal"),
        region("syria-ext", "extent", "Palmyrene reach", hull(PALMYRA, BOSRA, ALEX, ANTIOCH, km=70), side="pal"),
    ]
    return st.doc(
        schema=3, slug="zenobia", kind="campaign",
        entity={"name": "Zenobia", "wikidata": "Q189705"},
        title="Zenobia and Palmyra: conquest and reconquest, 267-274", date_label="267-274", year=267,
        period={"start": {"year": 267}, "end": {"year": 274}},
        camera={"center": [34.5, 35.0], "zoom": 4.3},
        intro="After her husband Odaenathus was assassinated in 267, Zenobia ruled Palmyra for her son Vaballathus. In 270 her general Zabdas took the Roman province of Arabia and then Egypt, while Syria, where she had strong support, came under her control more easily. In 271 the Palmyrenes reached Ancyra in central Anatolia. At first the family kept up the fiction of serving Rome, putting Aurelian's name beside Vaballathus' on coins and papyri. In 272, with Aurelian marching east, they broke with Rome and struck coins as Augustus and Augusta. Aurelian retook Anatolia almost unopposed, beat the Palmyrene army at Immae and Emesa, retook Egypt and besieged Palmyra. Zenobia was caught while fleeing toward Persia and taken to Rome.",
        outcome="Aurelian ended the Palmyrene Empire in 272 and had Zenobia displayed in his triumph at Rome in 274, though her exact fate is disputed.",
        uncertainty="All march lines, the Palmyrene extent region and the Euphrates front are reconstructions from named places. The site of the battle of Emesa and the point where Zenobia was caught are conjectural. Fergus Millar holds that Zenobia ruled only Palmyra and Emesa before 270; others think she inherited all of Odaenathus' lands. The date of the Egyptian invasion is disputed: Zosimus places it in summer 270 and Watson in October 270. The Egyptian figures of 70,000 Palmyrenes and 50,000 Romans are Zosimus', and he is the only writer to describe two Palmyrene invasions of Egypt; many scholars argue for a single invasion with no retreat, followed by a reinforcement that took Alexandria by the end of 270. The Palmyrene army at Emesa is put at 70,000 without a named authority. One account has Syria, Judaea and Arabia already subdued by early 270, with Bosra sacked; another puts the attack on Bosra in spring 270 and the Antioch mint's coins for Vaballathus by November 270. Her claim to the imperial title is dated to 271 in one account and to late March or early April 272 in another. Her capture is put in late 272 in one account, while Palmyra, which surrendered once news of it arrived, is said to have done so in August 272. Her fate is disputed: Zosimus has her dying on the way to Rome, other sources a triumph in 274, and Malalas later has her beheaded.",
        legend=[{"swatch": "#b91c1c", "label": "Palmyrene march (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Roman march (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Palmyrene reach", "style": "fill"}],
        sources=[{"title": "Zenobia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Zenobia", "kind": "web"},
                 {"title": "Palmyrene invasion of Egypt — Wikipedia", "url": "https://en.wikipedia.org/wiki/Palmyrene_invasion_of_Egypt", "kind": "web"}],
        sides=[{"id": "pal", "name": "Palmyrene Empire", "color": "#b91c1c", "polity": {"name": PAL[0], "wikidata": PAL[1]}},
               {"id": "rom", "name": "Roman Empire", "color": "#1d4ed8", "polity": {"name": ROM[0], "wikidata": ROM[1]}}],
        units=[{"id": "zab", "side": "pal", "kind": "army", "label": "Zabdas' army"},
               {"id": "aur", "side": "rom", "kind": "army", "label": "Aurelian's army"},
               {"id": "egy", "side": "rom", "kind": "army", "label": "Roman force in Egypt"},
               {"id": "zen", "side": "pal", "kind": "group", "label": "Zenobia"}],
        features=features,
    )
