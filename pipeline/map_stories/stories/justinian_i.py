"""Justinian I's wars of reconquest, 527-565 - map story builder (schema 3, expansion).

SUPPORT:
accession: Justinian I > lead; Justinian I > Reign
voyage: Justinian I > Conquest of North Africa, 533-534; Vandalic War > Belisarius' army sails to Africa
carthage: Justinian I > Conquest of North Africa, 533-534; Vandalic War > lead; Advance on Carthage and the Battle of Ad Decimum; Belisarius' entry into Carthage
africa-won: Justinian I > Conquest of North Africa, 533-534; Battle of Tricamarum > lead (27 km west of Carthage)
sicily: Justinian I > War in Italy, first phase, 535-540; Belisarius > Gothic War (Panormus, Syracuse); Palermo > lead (Panormus)
rome: Justinian I > War in Italy, first phase, 535-540; Belisarius > Siege of Rome (March 537)
ravenna: Justinian I > War in Italy, first phase, 535-540
totila: Justinian I > War in Italy, second phase, 541-554
spania: Justinian I > Other campaigns; Justinian I > War in Italy, second phase, 541-554; Liberius (praetorian prefect) > Final years
narses: Justinian I > War in Italy, second phase, 541-554; Narses > Return to Italy (20,000-30,000), Battle of Taginae (= Busta Gallorum), Rome
casilinum: Justinian I > War in Italy, second phase, 541-554; Justinian I > Results; Narses > Final battles
zenith: Justinian I > Results; Justinian I > lead
Anchors: P625 points of Constantinople, Ravenna, Carthage, Ras Kaboudia (Caput Vada), Cartagena, Busta Gallorum,
Mons Lactarius, Casilinum, towns from places. Reconstructed: sailing and marching lines, Tricamarum, Ad Decimum,
the regions of reconquered land."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

CONST = (28.976, 41.012)
CARTHAGE = (10.331, 36.855)
CAPUT = (11.159, 35.217)
ADDEC = (10.25, 36.78)
TRICAM = (10.03, 36.82)
CEUTA = (-5.356, 35.894)
CATANIA = (15.087, 37.502)
CAGLIARI = (9.113, 39.217)
SYRACUSE = (15.28, 37.07)
PALERMO = (13.352, 38.111)
NAPLES = (14.249, 40.836)
ROME = (12.483, 41.893)
RAVENNA = (12.202, 44.416)
MILAN = (9.19, 45.464)
CARTAGENA = (-0.988, 37.616)
MALAGA = (-4.42, 36.72)
BUSTA = (12.783, 43.233)
MONSLAC = (14.5, 40.65)
CASIL = (14.209, 41.109)

VOY1 = [CONST, (27.6, 40.75), (27.0, 40.55), (26.65, 40.35), (26.35, 40.12), (26.1, 40.0), (25.0, 39.3), (24.6, 37.6), (23.0, 36.1), (22.5, 36.2), (19.5, 36.8), (16.5, 36.9)]
VOY2 = [(16.5, 36.9), CATANIA, (15.4, 37.2), (15.4, 36.6), (14.8, 35.75), (12.5, 35.0), CAPUT]
LAND1 = [CAPUT, (11.0, 35.3), (10.95, 35.5), (10.8, 35.62), (10.56, 35.8), (10.42, 36.1), (10.4, 36.3), (10.45, 36.42), ADDEC, CARTHAGE]
LAND2 = [CARTHAGE, TRICAM]
ITA1 = [SYRACUSE, (15.62, 38.15), (15.9, 38.25), (16.35, 38.65), (16.4, 38.95), (16.25, 39.3), (15.95, 39.9), (15.55, 40.35), (14.95, 40.65), NAPLES]
ITA2 = [NAPLES, (13.2, 41.3), ROME]
ITA3 = [ROME, (12.4, 42.6), (12.2, 43.6), RAVENNA]
NAR = [RAVENNA, (12.4, 43.7), BUSTA]
NAR2 = [BUSTA, (12.5, 42.4), ROME, (13.8, 41.2), MONSLAC]
LIB = [(23.0, 36.0), (18.0, 35.5), (14.0, 35.5), (11.5, 37.6), (8.5, 38.7), (4.0, 38.7), (0.2, 37.9), CARTAGENA]

BYZ = ("Byzantine Empire", "Q12544")
VAN = ("Vandal Kingdom", "Q10416611")
OST = ("Ostrogothic Kingdom", "Q583038")
SPA = ("Spania", "Q740522")
BEL = ("Belisarius", "Q174943")
NARS = ("Narses", "Q294781")
LIBE = ("Liberius", "Q1384848")


def build() -> dict:
    st = Story()
    st.step("accession", "An emperor who wants the West back", "527", """Justinian became sole emperor in 527, ruling the Roman Empire
        from Constantinople. The western provinces had been in the hands of Vandals, Goths and other kings for
        generations. He framed his policy as the restoration of the empire, and his generals would in the end recover Africa,
        Sicily, Italy and a strip of southern Spain. First came a war with Persia on the eastern frontier, which he ended
        in 532 before turning to the West.""",
            date=when(527), camera={"center": [14.0, 38.5], "zoom": 3.3},
            entities=[ent(*BYZ, role="the empire Justinian ruled", show=True), ent("Justinian I", "Q41866", role="emperor"),
                      ent(*VAN, role="kingdom in North Africa", show=True), ent(*OST, role="rulers of Italy", show=True)])
    st.state("constantinople", active=True)

    st.step("voyage", "The fleet sails for Africa", "Summer 533", """Gelimer had deposed the Catholic-friendly king Hilderic in 530 and
        refused Justinian's demand to restore him. Once the Persian war was ended, Justinian prepared an expedition. In 533
        Belisarius sailed with a fleet of 92 dromons escorting 500 transports, carrying an army of about 15,000 men as well as
        some barbarian troops. The fleet put in at Catania in Sicily and, sailing past Malta, crossed to Africa, landing at Caput
        Vada, today Ras Kaboudia, some 240 km south of Carthage.""",
            date=when(533, 6, end=(533, 9)), camera={"center": [19.0, 37.5], "zoom": 4.0},
            entities=[ent(*BYZ, show=True), ent(*VAN, show=True), ent(*BEL, role="commander of the expedition"),
                      ent("Vandalic War", "Q1136575", role="the war")])
    st.state("voyage-route", active=True, line=chain(VOY1, VOY2))
    st.state("caput", active=True)
    st.put("fleet", start=list(CONST), at=list(CAPUT), move="sail", via=(VOY1[1:] + VOY2[:-1]))
    conj(st)

    st.step("carthage", "Ad Decimum and Carthage", "September 533", """After landing, Belisarius marched north along the coast road, with
        the fleet following offshore. For the last stretch the army cut across the neck of the Cape Bon peninsula, out of sight
        of the fleet. The Vandals, caught unprepared, were beaten at Ad Decimum in mid-September 533, and Belisarius took
        Carthage, the Vandal capital, while the fleet rounded Cape Bon and anchored near the city. The exact ground of Ad
        Decimum, at the tenth milestone before Carthage, is reconstructed. Carthage became the base from which the rest of the
        kingdom was reduced.""",
            date=when(533, 9), camera={"center": [10.6, 36.2], "zoom": 6.0},
            entities=[ent(*BYZ, show=True), ent(*VAN, show=True), ent(*BEL, role="took Carthage")])
    st.state("land-route", active=True, line=chain(LAND1))
    st.state("carthage", active=True, state="captured", by="byz")
    st.state("adecimum", active=True)
    st.put("army-af", start=list(CAPUT), at=list(CARTHAGE), move="march", via=LAND1[1:-1])
    st.put("fleet", at=list(CARTHAGE), move="sail", via=[(11.6, 36.2), (11.4, 37.2), (10.8, 37.2)])
    conj(st)

    st.step("africa-won", "Tricamarum and the end of the Vandal kingdom", "December 533 - spring 534", """Gelimer's army was defeated again at
        Tricamarum, the Vandal camp west of Carthage, in December 533. The king fled to Mount Pappua in
        Numidia and surrendered the following spring, and was taken to Constantinople to be shown in a triumph. Sardinia, Corsica,
        the Balearic Islands and the fortress of Septem Fratres, now Ceuta, were recovered in the same campaign. A praetorian
        prefecture of Africa was set up at Carthage in April 534.""",
            date=when(533, 12, end=(534, 4)), camera={"center": [4.0, 37.5], "zoom": 4.2},
            entities=[ent(*BYZ, show=True), ent(*VAN, role="defeated", show=True), ent(*BEL)])
    st.state("land-route", line=chain(LAND1, LAND2))
    st.state("tricamarum", active=True)
    st.state("ceuta", active=True, state="captured", by="byz")
    st.state("cagliari", active=True, state="captured", by="byz")
    st.state("africa-region", active=True, state="peak")
    st.put("army-af", at=list(TRICAM), move="march")
    conj(st)

    st.step("sicily", "Into Sicily", "535", """As in Africa, a dynastic struggle gave Justinian his opening. The young
        Ostrogothic king Athalaric died in 534, and the usurper Theodahad had Queen Amalasuintha, Athalaric's mother, imprisoned
        on an island in Lake Bolsena and killed there in 535. Belisarius, with 7,500 men, then invaded Sicily. The only Gothic
        resistance came at Panormus, now Palermo, which fell after a short siege, and Belisarius made a triumphal entry into
        Syracuse on 31 December 535.""",
            date=when(535), camera={"center": [14.5, 38.5], "zoom": 5.2},
            entities=[ent(*BYZ, show=True), ent(*OST, show=True), ent(*BEL, role="invaded Sicily")])
    st.hide("army-af")
    st.hide("fleet")
    st.state("syracuse", active=True)
    st.state("palermo", active=True)
    st.put("army-it", start=list(SYRACUSE), at=list(SYRACUSE), move="landing")

    st.step("rome", "Naples and Rome", "536-538", """From Sicily Belisarius advanced up the peninsula, sacked Naples and entered Rome on 9 December 536.
        By then the Gothic army had deposed Theodahad and elected Vitiges as king. Vitiges gathered a large army and besieged
        Rome until March 538, but could not retake it. Justinian also sent Narses to Italy, but tension between him and
        Belisarius hampered the campaign; Milan, taken by the imperial side, was soon recaptured and razed by the Goths, and
        Narses was recalled in 539.""",
            date=when(536, 12, end=(538, 3)), camera={"center": [12.8, 41.8], "zoom": 5.4},
            entities=[ent(*BYZ, show=True), ent(*OST, show=True), ent(*BEL, role="held Rome"), ent(*NARS, role="sent to Italy")])
    st.state("italy-route", active=True, line=chain(ITA1, ITA2))
    st.state("naples", active=True, state="captured", by="byz")
    st.state("rome", active=True, state="held", by="byz")
    st.state("milan", active=True, state="destroyed")
    st.put("army-it", at=list(ROME), move="march", via=(ITA1[1:] + ITA2[:-1]))
    conj(st)

    st.step("ravenna", "Ravenna surrenders", "May 540", """By 540 the military balance had turned. Belisarius besieged Ravenna, the Gothic capital.
        The Goths offered him the title of western emperor, while Justinian's envoys arrived to negotiate a peace that would
        have left the land north of the Po to the Goths. Belisarius pretended to accept the Gothic offer, entered Ravenna in May
        540 and claimed it for the empire. He was then recalled and went back to Constantinople with the captive Vitiges and
        his queen Mataswintha.""",
            date=when(540, 5), camera={"center": [12.4, 43.0], "zoom": 5.6},
            entities=[ent(*BYZ, show=True), ent(*OST, show=True), ent(*BEL, role="entered Ravenna"), ent("Ravenna", "Q13364", role="Gothic capital")])
    st.state("italy-route", line=chain(ITA1, ITA2, ITA3))
    st.state("ravenna", active=True, state="captured", by="byz")
    st.state("italy-region", active=True, state="peak")
    st.put("army-it", at=list(RAVENNA), move="march", via=ITA3[1:-1])
    conj(st)

    st.step("totila", "Totila undoes the conquest", "541-550", """With imperial effort turned to the East, the Goths made quick gains under their
        kings Ildibad and Eraric, both murdered in 541, and above all under Totila. After a victory at Faenza in 542 they retook the major southern cities and soon
        held almost the whole peninsula. Belisarius was sent back in late 544 but lacked men and supplies, and was relieved of
        command in 548. Rome changed hands three more times: taken and depopulated by the Goths in December 546, retaken by the
        empire in 547, and lost to the Goths again in January 550. Totila also plundered Sicily.""",
            date=when(541, end=(550, 1)), camera={"center": [13.5, 41.5], "zoom": 5.2},
            entities=[ent(*BYZ, show=True), ent(*OST, show=True), ent(*BEL, role="sent back in 544")])
    st.state("italy-region", state="contested")
    st.state("rome", state="contested")
    st.state("naples", state="contested")
    st.state("ravenna", state="held", by="byz")

    st.step("spania", "A foothold in southern Spain", "552", """In Visigothic Hispania the usurper Athanagild asked Justinian for help against King
        Agila I. In 552 Justinian sent about 2,000 men; Jordanes says the army was led by the octogenarian Liberius. The
        force took Cartagena and other cities on the south-eastern coast and formed the province of Spania, before Athanagild,
        by now king, checked his former ally. The campaign marked the apogee of Byzantine expansion.""",
            date=when(552), camera={"center": [-3.0, 37.0], "zoom": 5.0},
            entities=[ent(*BYZ, show=True), ent(*SPA, role="province founded", show=True), ent(*LIBE, role="named by Jordanes as its leader")])
    st.hide("army-it")
    st.state("cartagena", active=True, state="captured", by="byz")
    st.state("spania-region", active=True, state="peak")
    st.put("army-sp", start=[23.0, 36.0], at=list(CARTAGENA), move="sail", via=LIB[1:-1])
    conj(st)

    st.step("narses", "Narses and the decisive battles", "552", """Justinian sent Narses at the head of a large army, from which 2,000 men
        were detached for Spain. The army reached Ravenna in June 552 and, within a month, defeated the Ostrogoths decisively at
        Busta Gallorum in the Apennines, where Totila was killed. Narses then marched on Rome and took it after a short siege. A
        second battle at Mons Lactarius in October broke Gothic resistance.""",
            date=when(552, 6, end=(552, 10)), camera={"center": [13.2, 42.2], "zoom": 5.6},
            entities=[ent(*BYZ, show=True), ent(*OST, show=True), ent(*NARS, role="commander")])
    st.hide("army-sp")
    st.state("narses-route", active=True, line=chain(NAR, NAR2))
    st.state("busta", active=True)
    st.state("monslac", active=True)
    st.put("army-nar", start=list(RAVENNA), at=list(MONSLAC), move="march", via=NAR[1:] + NAR2[1:-1])
    conj(st)

    st.step("casilinum", "Casilinum and the end of the war", "554", """In 554 a large Frankish invasion was beaten at Casilinum, and Italy was
        held for the empire, though Narses needed several more years to reduce the remaining Gothic strongholds. When the war
        ended, Italy was garrisoned by an army of 16,000 men. The recovery of Italy cost the empire about 300,000 pounds of
        gold. The long war was a disaster for Italy, though its lasting effects may have been less severe than is sometimes
        thought, and the heavy taxes laid on the Italian population were deeply resented.""",
            date=when(554), camera={"center": [13.0, 42.0], "zoom": 5.2},
            entities=[ent(*BYZ, show=True), ent(*NARS, role="victor")])
    st.state("casilinum", active=True)
    st.state("italy-region", state="held")
    st.state("ravenna", state="held", by="byz")
    st.put("army-nar", at=list(CASIL), move="march")
    conj(st)

    st.step("zenith", "The empire at its widest", "555-565", """By 555 the empire reached its greatest extent: Africa, Sicily, Italy and the Spanish
        coast, and its naval threats had been eliminated. Justinian died in November 565. Only Africa and Sicily proved lasting
        gains; much of Italy was lost soon after his death, though the empire kept Rome, Naples and Ravenna and the Lombards
        remained a regional threat. In 559 an
        invasion of Sklavinoi and Kutrigurs under their khan Zabergan threatened Constantinople itself, but was repulsed by the
        aged Belisarius.""",
            date=when(555, end=(565, 11)), camera={"center": [10.0, 38.5], "zoom": 3.3},
            entities=[ent(*BYZ, show=True), ent("Justinian I", "Q41866", role="emperor until 565")])
    st.state("africa-region", state="held")
    st.state("spania-region", state="held")

    features = [
        city("constantinople", CONST, "Constantinople", name="Constantinople", qid="Q16869", kind="city"),
        city("carthage", CARTHAGE, "Carthage", name="Carthage", kind="city"),
        city("ravenna", RAVENNA, "Ravenna", name="Ravenna", qid="Q13364", kind="city"),
        city("rome", ROME, "Rome", name="Rome", kind="city"),
        city("naples", NAPLES, "Naples", name="Naples", kind="city"),
        city("milan", MILAN, "Milan", name="Milan", kind="city"),
        city("syracuse", SYRACUSE, "Syracuse", name="Syracuse", kind="port"),
        city("palermo", PALERMO, "Palermo", name="Palermo", kind="port"),
        city("cagliari", CAGLIARI, "Cagliari", name="Cagliari", kind="port"),
        city("ceuta", CEUTA, "Ceuta", name="Ceuta", kind="port"),
        city("cartagena", CARTAGENA, "Cartagena", name="Cartagena", kind="port"),
        city("caput", CAPUT, "Caput Vada", name="Caput Vada", kind="port"),
        site("adecimum", ADDEC, "Ad Decimum, 533", "Ad Decimum", None, conjectural=True),
        site("tricamarum", TRICAM, "Tricamarum, 533", "Tricamarum", None, conjectural=True),
        site("busta", BUSTA, "Busta Gallorum, 552", "Busta Gallorum", None),
        site("monslac", MONSLAC, "Mons Lactarius, 552", "Mons Lactarius", None),
        site("casilinum", CASIL, "Casilinum, 554", "Casilinum", None),
        march("voyage-route", "Belisarius' voyage, 533", sea_chain(VOY1, VOY2), route_kind="voyage", conjectural=True),
        march("land-route", "Belisarius in Africa", chain(LAND1, LAND2), route_kind="campaign", conjectural=True),
        march("italy-route", "Belisarius in Italy, 535-540", chain(ITA1, ITA2, ITA3), route_kind="campaign", conjectural=True),
        march("narses-route", "Narses, 552", chain(NAR, NAR2), route_kind="campaign", conjectural=True),
        region("africa-region", "extent", "Reconquered Africa", hull(CARTHAGE, CAPUT, TRICAM, km=50), side="byz", conjectural=True),
        region("italy-region", "extent", "Reconquered Italy", hull(NAPLES, ROME, RAVENNA, km=40), side="byz", conjectural=True),
        region("spania-region", "extent", "Spania", hull(CARTAGENA, MALAGA, km=30), side="byz", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="justinian-i", kind="expansion",
        entity={"name": "Justinian I", "wikidata": "Q41866"},
        title="Justinian's reconquest of Africa, Italy and southern Spain, 527-565", date_label="527-565", year=527,
        period={"start": {"year": 527}, "end": {"year": 565, "month": 11}},
        camera={"center": [14.0, 38.5], "zoom": 3.3},
        intro="""Justinian I ruled the eastern Roman state from Constantinople from 527 to 565 and set out to recover the western
        provinces lost in the previous century. His general Belisarius overthrew the Vandal kingdom in North Africa in 533-534.
        Belisarius, Narses and others then wrested Dalmatia, Sicily, Italy and Rome from the Ostrogoths, in a war that ran from
        535 to 554 and was a disaster for Italy. An expedition sent in 552, led according to Jordanes by the praetorian prefect
        Liberius, took part of southern Spain. These campaigns returned
        the western Mediterranean to imperial control, though the restoration was only partly realized.""",
        outcome="Africa, Sicily and much of Italy returned to the empire, which reached its widest extent by 555; only Africa and Sicily lasted well.",
        uncertainty="""The sailing and marching lines are reconstructions, as are the sites of Ad Decimum and Tricamarum and the regions of reconquered land,
        which are broad outlines and not exact borders; Narses' route from Ravenna to Busta Gallorum and on to Mons Lactarius is
        conjectural. The Battle of Ad Decimum is dated to 13 or 14 September 533, and the siege of Rome by Vitiges is dated from
        February or from March 537 to March 538. Narses' army is given as about 35,000 men, 2,000 of whom were sent on to Spain,
        or as between 20,000 and 30,000 troops. Liberius' command in Spain rests on a passing remark by Jordanes: J. B. Bury and
        other historians accept it, but James O'Donnell notes that Liberius was in Constantinople for the Second Council of
        Constantinople in May 553, which would have left him no time for a campaign in Hispania. Procopius' figure of five
        million dead in Africa is doubted by J. A. S. Evans, who argues that Africa afterwards prospered.""",
        legend=[{"swatch": "#b91c1c", "label": "Imperial campaign (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Reconquered land (approximate)", "style": "fill"}],
        sources=[{"title": "Justinian I - Wikipedia", "url": "https://en.wikipedia.org/wiki/Justinian_I", "kind": "web"},
                 {"title": "Vandalic War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Vandalic_War", "kind": "web"},
                 {"title": "Battle of Tricamarum - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Tricamarum", "kind": "web"},
                 {"title": "Belisarius - Wikipedia", "url": "https://en.wikipedia.org/wiki/Belisarius", "kind": "web"},
                 {"title": "Narses - Wikipedia", "url": "https://en.wikipedia.org/wiki/Narses", "kind": "web"},
                 {"title": "Liberius (praetorian prefect) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Liberius_(praetorian_prefect)", "kind": "web"}],
        sides=[{"id": "byz", "name": "Byzantine Empire", "color": "#b91c1c", "polity": {"name": BYZ[0], "wikidata": BYZ[1]}}],
        units=[{"id": "fleet", "side": "byz", "kind": "fleet", "label": "Belisarius' fleet"},
               {"id": "army-af", "side": "byz", "kind": "army", "label": "Belisarius' army in Africa"},
               {"id": "army-it", "side": "byz", "kind": "army", "label": "Belisarius in Italy"},
               {"id": "army-sp", "side": "byz", "kind": "expedition", "label": "Expedition to Spain"},
               {"id": "army-nar", "side": "byz", "kind": "army", "label": "Narses' army"}],
        features=features,
    )
