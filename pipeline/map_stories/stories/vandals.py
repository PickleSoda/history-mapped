"""Vandals, 406-534 — map story builder (schema 3, migration).
Sources: Wikipedia 'Vandals' (sections Early Fifth century migration, Establishment, Sack of Rome,
Consolidation, Decline, Turbulent end), 'Crossing of the Rhine', 'Gaiseric', 'Battle of Ad Decimum'
(landing at Caputvada) and 'Battle of Tricamarum', read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points via `places`; Ad Decimum from its own P625.
Reconstructed: every march and sea route between named places, the regions held, the Tricamarum site."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

MAINZ = (8.274, 50.0)
TOULOUSE = (1.444, 43.604)
PAMPLONA = (-1.652, 42.816)
MERIDA = (-6.34, 38.92)
SEVILLE = (-5.995, 37.389)
CARTAGENA = (-0.988, 37.616)
PALMA = (2.65, 39.57)
TARIFA = (-5.605, 36.013)
TINGIS = (-5.804, 35.769)
HIPPO = (7.755, 36.898)
CIRTA = (6.608, 36.364)
CARTHAGE = (10.323, 36.853)
OSTIA = (12.286, 41.754)
CAPBON = (11.042, 37.084)
LILYBAEUM = (12.434, 37.798)
SARDINIA = (9.0, 40.0)
ADDEC = (10.225, 36.765)
TRICAM = (10.0, 36.83)  # conjectural: 17 mi (27 km, battle article) to 20 mi (32 km, Vandals article) west of Carthage
CAPUTVADA = (11.159, 35.217)  # Ras Kaboudia; the Ad Decimum article's landing place
SALAKTA = (11.046, 35.392)  # Sullectum
LAMTA = (10.881, 35.675)  # Leptis Parva
SOUSSE = (10.641, 35.829)  # Hadrumetum
HERGLA = (10.506, 36.032)  # Horrea Caelia
HAMMAMET = (10.612, 36.40)  # Pupput
SFAX = (10.76, 34.74)
GABES = (10.1, 33.88)
ZARZIS = (11.11, 33.504)
SABRATHA = (12.491, 32.789)
TRIPOLI = (13.19, 32.89)
LEPTIS = (14.291, 32.636)
CALAMA = (7.431, 36.465)
THEVESTE = (8.121, 35.404)
ASTORGA = (-6.06, 42.46)
LEON = (-5.57, 42.60)
OVIEDO = (-5.88, 43.35)
PONFERRADA = (-6.59, 42.55)
CORDOBA = (-4.78, 37.89)
CADIZ = (-6.29, 36.53)
ALGIERS = (3.06, 36.75)
SETIF = (5.41, 36.19)

LEG_GAUL = [MAINZ, (3.0, 48.5), (1.0, 46.0), TOULOUSE]
LEG_PYR = [TOULOUSE, (-0.3, 43.3), PAMPLONA, (-3.7, 42.35), ASTORGA]
LEG_SPAIN = [ASTORGA, (-6.0, 40.5), MERIDA, SEVILLE]
LEG_STRAIT = [SEVILLE, CADIZ, TARIFA, TINGIS]
LEG_MAGH = [TINGIS, (-2.9, 35.3), (2.0, 36.6), CIRTA, HIPPO]
LEG_CARTH = [HIPPO, (9.0, 36.8), CARTHAGE]
SEA_ROME = [CARTHAGE, CAPBON, (12.0, 39.5), OSTIA]
LEG_BYZ = [SALAKTA, LAMTA, SOUSSE, HERGLA, HAMMAMET, (10.45, 36.62)]  # Byzacena coast towns named in the Ad Decimum article

ASTURIA = hull(ASTORGA, LEON, OVIEDO, PONFERRADA, km=30)
KINGDOM442 = merge_rings(hull(HIPPO, CALAMA, THEVESTE, CARTHAGE, SFAX, GABES, km=30),
                         hull(GABES, ZARZIS, SABRATHA, TRIPOLI, LEPTIS, km=25))

VAN = ("Vandal Kingdom", "Q10416611")
ROM = ("Roman Empire", "Q2277")
BYZ = ("Byzantine Empire", "Q12544")
VIS = ("Visigoths", "Q23693")


def build() -> dict:
    st = Story()

    st.step("rhine", "Across the Rhine", "31 December 405 or 406", """On 31 December the Vandals, with Alans, crossed the Rhine into Gaul: in 405 by Michael Kulikowski's dating, in 406 by the traditional one. They had come west from Pannonia along the Danube and been held up by the Franks. The Frigeridus fragment, cited by Gregory of Tours, puts the Vandal dead at around 20,000, king Godigisel among them, before the Alans came to their aid. On the Roman side they apparently met no organised resistance. A frozen river is only Gibbon's surmise. Jerome names Mainz first among the cities devastated, so it marks the crossing here, but Worms or Strasbourg are also possible.""",
            date=when(405, 12), camera={"center": [6.0, 48.0], "zoom": 4.6},
            entities=[ent(*ROM, role="frontier broken", show=True), ent("Gaul", "Q38060", role="invaded"),
                      ent("Alans", "Q178054", role="allies")])
    st.state("mainz", active=True)
    st.put("vandals", at=list(MAINZ))
    st.note((8.3, 50.8), "Frigeridus: some 20,000 Vandals died fighting the Franks", "event")

    st.step("gaul", "Plundering Gaul", "406-409", """Under Godigisel's son Gunderic the Vandals plundered their way west and south through Gaul and Aquitaine, which the sources say they devastated terribly. In northern Gaul, Roman towns were ravaged and civic order broke down in the invasion's wake; the cities Jerome lists as sacked could have fallen at any time before his letter of 409. The line drawn here, through the interior to Toulouse, is only the general direction of travel: the sources give no stage-by-stage route. The Alans moved with them.""",
            date=when(406, 3, end=(409, 9)), camera={"center": [3.0, 46.0], "zoom": 4.6},
            entities=[ent("Gaul", "Q38060", role="plundered"), ent(*ROM, role="Gaul's provinces ravaged", show=True)])
    st.state("route", active=True, line=chain(LEG_GAUL))
    st.put("vandals", at=list(TOULOUSE), move="migrate", via=LEG_GAUL[1:-1])
    conj(st)

    st.step("pyrenees", "Over the Pyrenees", "Autumn 409", """In the autumn of 409 the Vandals, with Alans and Suebi, crossed the Pyrenees into Spain; Hydatius dates it to 28 September or 12 October, other accounts to 13 October. In 411 they shared out the provinces, perhaps as Roman federates, though Hydatius mentions no treaty. The Hasdingi received land in Asturia in the north-west, the Silingi in Baetica in the south, and the Alans in Lusitania and the Cartagena region, while the Suebi controlled part of Gallaecia. The Hasdingi and Silingi allotments are shaded, broadly and approximately; the Hispano-Roman population stayed far larger than the incomers.""",
            date=when(409, 10), camera={"center": [-4.5, 40.0], "zoom": 4.4},
            entities=[ent(*ROM, role="lost Hispania to the incomers", show=True),
                      ent("Hispania Baetica", "Q219415", role="Silingi province")])
    st.state("route", line=chain(LEG_GAUL, LEG_PYR))
    st.put("vandals", at=list(ASTORGA), move="migrate", via=LEG_PYR[1:-1])
    conj(st)
    st.state("asturia", active=True, area=ASTURIA)
    st.state("baetica", active=True, area=hull(SEVILLE, CORDOBA, CADIZ, km=30))

    st.step("visigoths", "Visigoths and Romans strike back", "417-422", """The Romans used the Visigoths against the settlers. In 417 they crushed the Silingi and in 418 the Alans, whose survivors then accepted Gunderic as their king. In 419 a Roman-Suebi coalition defeated the Hasdingi, and Gunderic withdrew to Baetica, where he was also proclaimed king of the Silingi. In 422 he beat a Roman-Suebi-Gothic army under Castinus, and Roman and Gothic troops probably deserted to him. The move shown reflects this shift of the Vandal centre to the south.""",
            date=when(417, 1, end=(422, 12)), camera={"center": [-5.0, 39.5], "zoom": 4.8},
            entities=[ent(*VIS, role="Roman allies, crushed the Silingi and Alans", show=True),
                      ent("Gunderic", "Q52995", role="Vandal king"), ent(*ROM, show=True)])
    st.state("route", line=chain(LEG_GAUL, LEG_PYR, LEG_SPAIN))
    st.put("vandals", at=list(SEVILLE), move="migrate", via=LEG_SPAIN[1:-1])
    conj(st)
    st.state("asturia", active=False)
    st.state("baetica", state="held")

    st.step("sea", "A fleet from Cartagena", "425-428", """In 425 the Vandals sacked Cartagena and Seville, pillaged the Balearic Islands and raided Mauretania. Taking the port of Cartagena let them act widely at sea, the start of a sea-borne way of war that would shape the rest of their history. In 428 Gunderic took Seville again but died besieging its church, and his half-brother Genseric succeeded him unchallenged. Genseric was the illegitimate son of a slave mother, and he soon beat back a Suebi attack from Lusitania near Merida.""",
            date=when(425, 1, end=(428, 12)), camera={"center": [-2.0, 38.0], "zoom": 4.8},
            entities=[ent("Gunderic", "Q52995", role="died at Seville"), ent("Geiseric", "Q152127", role="succeeded 428"),
                      ent("Balearic Islands", "Q5765", role="pillaged")])
    st.state("cartagena", active=True, state="captured", by="v")
    st.put("vfleet", start=list(CARTAGENA), at=list(PALMA), move="sail", via=[(0.7, 38.4)])
    conj(st)

    st.step("crossing", "Crossing to Africa", "429", """In 429 the Vandals left Spain under Genseric and crossed at the Strait of Gibraltar into the northern Maghreb. Procopius' figure of 80,000 Vandals and Alans together is doubted; Peter Heather suggests an army of perhaps 15,000 to 20,000. Procopius also says they came at the invitation of Bonifatius, the Roman commander in Africa, though that claim is itself uncertain. Behind them Spain stayed almost wholly in Roman hands until 439, when the Suebi moved south and took Merida.""",
            date=when(429, 5), camera={"center": [-4.0, 36.5], "zoom": 5.2},
            entities=[ent("Geiseric", "Q152127", role="led the crossing"), ent("Bonifatius", "Q463954", role="Roman commander in Africa")])
    st.hide("vfleet")
    st.state("baetica", active=False)
    st.state("cartagena", active=False)
    st.put("vandals", at=list(TINGIS), move="sail", via=LEG_STRAIT[1:-1])
    conj(st)
    st.state("route", line=chain(LEG_GAUL, LEG_PYR, LEG_SPAIN, LEG_STRAIT))

    st.step("hippo", "The siege of Hippo Regius", "430-432", """Advancing east, the Vandals defeated Bonifatius on the Numidian border in 430 and besieged him in Hippo Regius. Augustine died inside the city on 28 August 430. The siege was lifted in July or August 431, and in 432 Genseric beat Bonifatius and Aspar's eastern troops together and took Hippo without a fight, making it his first capital. The Maghreb leg of the march is reconstructed from the coast road; the sources name only the border and Hippo.""",
            date=when(430, 5, end=(432, 12)), camera={"center": [3.0, 36.0], "zoom": 5.0},
            entities=[ent("Geiseric", "Q152127", role="besieger"), ent("Bonifatius", "Q463954", role="defender"),
                      ent(*ROM, show=True)])
    st.state("route", line=chain(LEG_GAUL, LEG_PYR, LEG_SPAIN, LEG_STRAIT, LEG_MAGH))
    st.put("vandals", at=list(HIPPO), move="migrate", via=LEG_MAGH[1:-1])
    conj(st)
    st.state("hippo", active=True, state="captured", by="v")

    st.step("carthage", "Carthage falls", "19 October 439", """A treaty of 435 gave the Vandals Mauretania and western Numidia. Genseric broke it in 439, invaded Africa Proconsularis and took Carthage on 19 October, reportedly without a fight while the inhabitants watched the races. He made it his capital and styled himself king of the Vandals and Alans. The historian Cameron suggests Vandal rule may not have been unwelcome, since the great landowners were unpopular, and archaeology suggests less ruin than ancient writers such as Victor of Vita describe.""",
            date=when(439, 10), camera={"center": [8.0, 36.0], "zoom": 5.4},
            entities=[ent(*VAN, role="kingdom founded", show=True), ent("Carthage", "Q6343", role="new capital"),
                      ent("Geiseric", "Q152127", role="king"), ent("Africa Proconsularis", "Q181238", role="invaded 439")])
    st.state("kingdom435", active=True, area=hull(HIPPO, CIRTA, SETIF, ALGIERS, km=40))
    st.put("vandals", at=list(CARTHAGE), move="migrate", via=[(9.0, 36.8)])
    st.state("route", line=chain(LEG_GAUL, LEG_PYR, LEG_SPAIN, LEG_STRAIT, LEG_MAGH, LEG_CARTH))
    conj(st)
    st.state("carthage", active=True, state="captured", by="v")

    st.step("treaty442", "Recognised kingdom", "442", """The Vandals raided Sicily in 440 and failed before Palermo, and again near Agrigento in 442. An eastern expedition of 441 got only as far as Sicily. In 442 Valentinian III made peace, and the Vandal state became the first barbarian kingdom recognised as independent on former Roman land. It held Proconsular Africa, Byzacena, Tripolitania and the eastern half of Numidia, while Rome kept the western provinces until 455. The shaded area is only a rough outline of those provinces, from Hippo to Tripolitania.""",
            date=when(442, 1), camera={"center": [9.0, 36.0], "zoom": 4.9},
            entities=[ent(*VAN, role="recognised by treaty", show=True), ent("Valentinian III", "Q170026", role="made peace")])
    st.state("kingdom435", active=False)
    st.state("kingdom", active=True, area=KINGDOM442)

    st.step("rome", "The sack of Rome", "June 455", """In 455 Petronius Maximus killed Valentinian III, seized the western throne and forced the widow Licinia Eudoxia to marry him. After a letter from her begged Genseric's son to rescue her, the Vandals sailed for Rome. They took the city and plundered it for about two weeks. Prosper of Aquitaine gives the only fifth-century report that Pope Leo received Genseric on 2 June and implored him to refrain from murder and burning; whether this saved Rome is questioned. The Vandals carried off great plunder, and Eudoxia and her daughters Eudocia and Placidia, to Carthage.""",
            date=when(455, 6), camera={"center": [11.5, 39.5], "zoom": 5.0},
            entities=[ent("Valentinian III", "Q170026", role="murdered"), ent(*ROM, role="Rome sacked", show=True),
                      ent("Geiseric", "Q152127", role="led the fleet")])
    st.put("vfleet", start=list(CARTHAGE), at=list(OSTIA), move="sail", via=SEA_ROME[1:-1])
    conj(st)
    st.state("seaway", active=True, line=chain(SEA_ROME))
    st.state("rome", active=True, state="captured", by="v")

    st.step("naval", "A sea of the Vandals", "456-468", """In 455 Genseric seized the Balearics, Sardinia, Corsica and Malta, and his fleet came to control much of the western Mediterranean; in Old English the sea was Wendelsae, the Sea of the Vandals. Ricimer defeated a Vandal fleet of 60 ships at Agrigentum and Corsica in 456, and Majorian beat a force returning from a raid on Campania at the Garigliano in 457, but his own expedition was defeated at Cartagena in 460. In 468 a huge joint expedition under Basiliscus, reportedly of 1,000 ships, failed at Cap Bon: the Vandals captured the western fleet and destroyed the eastern with fire ships. A Vandal attack on the Peloponnese was then driven back.""",
            date=when(456, 1, end=(468, 12)), camera={"center": [11.0, 38.0], "zoom": 5.0},
            entities=[ent(*ROM, role="Western and Eastern fleets", show=True), ent(*VAN, role="victorious at sea", show=True),
                      ent("Sardinia", "Q1462", role="seized 455"), ent("Corsica", "Q14112", role="seized 455")])
    st.put("vfleet", at=list(CAPBON), move="sail", via=[(12.0, 39.5)])
    conj(st)
    st.state("capbon", active=True)
    st.state("rome", active=False)

    st.step("decline", "Peace, kings and Berbers", "477-530", """Genseric died on 25 January 477, aged about 88, after concluding a perpetual peace with Constantinople in 476. Sicily, held since 469, was given up to Odoacer in 477 except for the port of Lilybaeum, lost in 491. Genseric's successors, Huneric, Gunthamund, Thrasamund and Hilderic, held the kingdom while pressure from the Moors grew; the Berbers inflicted two major defeats on the Vandals between 496 and 530. Religious strife between the Arian court and Catholics marked the reigns. Hilderic, tolerant but unwarlike, was overthrown by his cousin Gelimer in 530 after a defeat by the Moors.""",
            date=when(477, 1, end=(530, 12)), camera={"center": [8.0, 35.0], "zoom": 4.9},
            entities=[ent("Geiseric", "Q152127", role="died 477"), ent("Huneric", "Q81140", role="son and successor"),
                      ent("Hilderic", "Q310962", role="deposed 530"), ent(*VAN, show=True)])
    st.hide("vfleet")
    st.state("lilybaeum", active=True)

    st.step("belisarius", "Ad Decimum and Carthage", "September 533", """Justinian declared war with the stated aim of restoring Hilderic; the deposed king was murdered on Gelimer's orders in 533. While the expedition was at sea, a large part of the Vandal army and fleet under Gelimer's brother Tzazo was away in Sardinia to put down a rebellion. Belisarius landed unopposed at Caputvada and marched north along the coast, the fleet keeping pace. At Ad Decimum on 13 September Gelimer was close to winning until the fall of his brother Ammatas and nephew Gibamund broke his nerve. Belisarius entered Carthage soon afterward.""",
            date=when(533, 9), camera={"center": [10.0, 37.5], "zoom": 5.2},
            entities=[ent(*BYZ, role="invaders", show=True), ent("Justinian I", "Q41866", role="emperor"),
                      ent(*VAN, role="defenders", show=True), ent("Sardinia", "Q1462", role="Tzazo's expedition")])
    st.put("vfleet", start=list(CARTHAGE), at=list(SARDINIA), move="sail", via=[(9.6, 38.5)])
    st.put("belisarius", at=list(CAPUTVADA))
    st.put("belisarius", at=list(ADDEC), move="attack", via=LEG_BYZ)
    conj(st)
    st.put("belisarius", at=list(CARTHAGE), move="advance")
    st.put("vandals", at=[10.08, 36.72], state="routed")
    st.state("carthage", state="captured", by="b")
    st.state("adddec", active=True)
    st.state("lilybaeum", active=False)

    st.step("tricamarum", "Tricamarum and surrender", "December 533 to 534", """On 15 December 533 Belisarius and Gelimer met again at Tricamarum, put 27 or 32 km west of Carthage by different accounts. The Vandals fought well but broke when Tzazo fell. Belisarius advanced to Hippo, the second city of the kingdom, and in 534 Gelimer surrendered, ending the Vandal kingdom. North Africa became a Roman province again. Some Vandals joined the Berbers, others were shipped east into the imperial army, and Gelimer received estates in Galatia. In the words of the historian Roger Collins, as a distinct ethnic unit they disappeared.""",
            date=when(533, 12, end=(534, 3)), camera={"center": [9.0, 36.5], "zoom": 5.4},
            entities=[ent(*BYZ, role="conquerors", show=True), ent("Justinian I", "Q41866", role="emperor"),
                      ent(*VAN, role="ended", show=True)])
    st.put("vandals", at=list(TRICAM), state="ready")
    st.put("belisarius", at=list(TRICAM), move="attack")
    conj(st)
    st.put("vandals", state="routed")
    st.put("belisarius", at=list(HIPPO), move="advance", via=[(8.5, 36.8)])
    st.state("tricamarum", active=True)
    st.state("hippo", state="captured", by="b")
    st.hide("vfleet")

    features = [
        city("mainz", MAINZ, "Rhine crossing (Mainz area)", name="Mainz", kind="town"),
        city("cartagena", CARTAGENA, "Cartagena", name="Cartagena", kind="port"),
        city("hippo", HIPPO, "Hippo Regius", name="Hippo Regius", kind="port"),
        city("carthage", CARTHAGE, "Carthage", name="Carthage", qid="Q6343", kind="port"),
        city("rome", (12.483, 41.893), "Rome", name="Rome", kind="city"),
        city("lilybaeum", LILYBAEUM, "Lilybaeum", name="Lilybaeum", kind="port"),
        site("capbon", CAPBON, "Cap Bon, 468", "Battle of Cap Bon", None),
        site("adddec", ADDEC, "Ad Decimum, 533", "Battle of Ad Decimum", "Q1127353"),
        site("tricamarum", TRICAM, "Tricamarum, 533", "Battle of Tricamarum", None, conjectural=True),
        march("route", "The Vandals' road, 406-439", chain(LEG_GAUL, LEG_PYR, LEG_SPAIN, LEG_STRAIT, LEG_MAGH, LEG_CARTH), route_kind="migration"),
        march("seaway", "Fleet to Rome, 455", sea_chain(SEA_ROME), route_kind="voyage"),
        region("asturia", "extent", "Hasdingi allotment, Asturia", ASTURIA, side="v"),
        region("baetica", "extent", "Silingi allotment, Baetica", hull(SEVILLE, CORDOBA, CADIZ, km=30), side="v"),
        region("kingdom435", "extent", "Vandal land by treaty of 435", hull(HIPPO, CIRTA, SETIF, ALGIERS, km=40), side="v"),
        region("kingdom", "extent", "Vandal kingdom after 442", KINGDOM442, side="v"),
    ]
    return st.doc(
        schema=3, slug="vandals", kind="migration",
        entity={"name": "Vandals", "wikidata": "Q42211"},
        title="The Vandals from the Rhine to Carthage, 405-534", date_label="405-534", year=405,
        period={"start": {"year": 405, "month": 12}, "end": {"year": 534, "month": 3}},
        camera={"center": [3.0, 41.0], "zoom": 3.6},
        intro="""On 31 December 405, or 406 by the traditional date, a Germanic people, the Vandals, crossed the Rhine with their Alan allies and began a journey of more than twenty years. They plundered Gaul, crossed the Pyrenees in 409, settled in Spain and were mauled by the Visigoths. In 429 under Genseric they crossed to Africa, took Hippo and then Carthage in 439, and built a naval power that sacked Rome in 455. The kingdom lasted until Belisarius ended it in 533-534. The story follows the people, their ships and the state they made, from the Rhine to Carthage, through the Mediterranean raids, and on to their end.""",
        outcome="The Vandal kingdom fell to Byzantine arms in 534 and the Vandals disappeared as a distinct people, scattered through the army, the Berbers and the Gothic kingdoms.",
        uncertainty="The Rhine crossing is traditionally dated 31 December 406; Michael Kulikowski argues for 405, which Anthony Birley has challenged. Its place is unknown, and a frozen river is Gibbon's surmise, not a contemporary report. The routes through Gaul, Spain and the Maghreb, the sea routes, the Spanish allotments, the Vandal land after 435 and 442 and the Tricamarum site are all reconstructed; sources name only some towns. Procopius' 80,000 migrants is doubted, and Heather's army of 15,000-20,000 is a modern estimate. Prosper gives the only fifth-century report of Pope Leo's meeting, and archaeology challenges the destruction described by Victor of Vita and other ancient writers.",
        legend=[{"swatch": "#7c3aed", "label": "Vandal march (reconstructed)", "style": "line"},
                {"swatch": "#2563eb", "label": "Fleet route", "style": "line"},
                {"swatch": "#7c3aed", "label": "Vandal-held land", "style": "fill"}],
        sources=[{"title": "Vandals - Wikipedia", "url": "https://en.wikipedia.org/wiki/Vandals", "kind": "web"},
                 {"title": "Crossing of the Rhine - Wikipedia", "url": "https://en.wikipedia.org/wiki/Crossing_of_the_Rhine", "kind": "web"},
                 {"title": "Kingdom of the Suebi - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kingdom_of_the_Suebi", "kind": "web"},
                 {"title": "Gaiseric - Wikipedia", "url": "https://en.wikipedia.org/wiki/Gaiseric", "kind": "web"},
                 {"title": "Battle of Ad Decimum - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Ad_Decimum", "kind": "web"},
                 {"title": "Battle of Tricamarum - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Tricamarum", "kind": "web"}],
        sides=[{"id": "v", "name": "Vandals", "color": "#7c3aed", "polity": {"name": VAN[0], "wikidata": VAN[1]}},
               {"id": "b", "name": "Byzantine Empire", "color": "#dc2626", "polity": {"name": BYZ[0], "wikidata": BYZ[1]}}],
        units=[{"id": "vandals", "side": "v", "kind": "group", "label": "Vandals and Alans"},
               {"id": "vfleet", "side": "v", "kind": "fleet", "label": "Vandal fleet"},
               {"id": "belisarius", "side": "b", "kind": "army", "label": "Belisarius' army"}],
        features=features,
    )
