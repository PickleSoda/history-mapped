"""Homo erectus and the first humans out of Africa, about 2,000,000-400,000 BC — map story builder (schema 3, migration).
Sources: Wikipedia articles Homo erectus, Acheulean, Dmanisi hominins, Java Man, Lantian Man, Peking Man, Zhoukoudian Peking Man Site,
Atapuerca Mountains, Homo antecessor, Boxgrove Man, Tautavel Man, Shangchen, Happisburgh, read through `brief` and `research`.
Dates: "N years ago" converted as 1950 - N and rounded; every date is an estimate and ranges are given in the prose.
Anchors: site points from Wikidata P625 (Dmanisi, Zhoukoudian, Sangiran, Shangchen, Arago, Atapuerca, Boxgrove, Happisburgh,
Olduvai, Koobi Fora, Wonderwerk) and OSM/places (Yunxian, Trinil, Drimolen, Lantian).
Reconstructed (all conjectural): every migration route, every range area, and the placing of the moving groups."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

# ── places (lon, lat) ──
DRIMOLEN = (27.756, -25.969)        # places (OSM/wd), Cradle of Humankind
WONDERWERK = (23.554, -27.845)      # P625
TURKANA = (36.19, 3.95)             # Koobi Fora P625
OLDUVAI = (35.35, -2.983)           # P625
NARIOKOTOME = (35.86, 4.13)         # places
ZARQA = (36.09, 32.07)              # Zarqa city (the valley of the early tools)
DMANISI = (44.204, 41.332)          # P625
SANGIRAN = (110.85, -7.45)          # P625
TRINIL = (111.358, -7.374)          # places
YUNXIAN = (110.757, 32.913)         # places
GONGWANGLING = (109.486, 34.219)    # Shangchen P625, Lantian County (Gongwangling lies in the same county)
CHENCHIAWO = (109.346, 34.244)      # Chenjiawo site Q1070074, DB point
ZHOUKOUDIAN = (115.925, 39.689)     # P625
ATAPUERCA = (-3.519, 42.350)        # Sima del Elefante / P625
ARAGO = (2.755, 42.839)             # P625
BOXGROVE = (-0.713, 50.859)         # P625
HAPPISBURGH = (1.531, 52.824)       # P625

# ── route segments (reconstructed, conjectural) ──
NILE = [TURKANA, (35.0, 9.0), (32.5, 16.0), (32.0, 24.0)]
LEVANT = [(32.0, 24.0), (34.0, 30.0), (35.6, 33.0), ZARQA]
TO_DMANISI = [ZARQA, (37.0, 37.0), (41.5, 39.5), DMANISI]
BASE_ASIA = [DMANISI, (52.0, 35.0), (68.0, 30.0), (80.0, 24.0)]
JAVA_LEG = [(80.0, 24.0), (95.0, 22.0), (100.0, 14.0), (103.0, 5.0), (106.0, -3.0), (108.5, -7.0), SANGIRAN]
CHINA_LEG = [(80.0, 24.0), (92.0, 27.0), (102.0, 28.0), (106.0, 31.0), YUNXIAN, GONGWANGLING]
NORTH_CHINA = [GONGWANGLING, (112.0, 36.5), ZHOUKOUDIAN]
EUROPE_LEG = [DMANISI, (36.0, 38.0), (28.0, 41.0), (22.0, 43.0), (13.0, 45.0), (6.0, 44.0), ARAGO, (-1.0, 42.8), ATAPUERCA]
NORTH_EU = [ATAPUERCA, (-1.0, 46.0), (2.0, 49.0), (1.8, 51.3), HAPPISBURGH]
TO_BOXGROVE = [HAPPISBURGH, (1.0, 51.4), (0.0, 51.0), BOXGROVE]
TO_ARAGO = [ATAPUERCA, (-1.0, 42.8), ARAGO]

ACHEULEAN = ("Acheulean", "Q210774")
OLDOWAN = ("Oldowan", "Q746287")

def _area(c, km=90):
    return hull(offset(c, east=-km * 700, north=-km * 700), offset(c, east=km * 700, north=-km * 700),
                offset(c, east=0, north=km * 1000), km=10)

def build() -> dict:
    st = Story()

    st.step("africa", "Early Homo in Africa", "about 2,000,000 BC", """Homo erectus took shape in Africa out of Homo habilis, and the two overlapped for roughly half a million years. The oldest identified specimen is a skull from Drimolen in South Africa, about 2.04 million years old. Toolmakers of the Oldowan tradition worked pebbles at sites like Olduvai, and the Koobi Fora sites by Lake Turkana have yielded over 200 hominins, Australopithecus and Homo among them. Stone tools from Jordan's Zarqa Valley (perhaps 2.48 million years old) and from Shangchen in China (about 2.1 million) hint that some earlier hominin may have left already; whether it was Homo, and who made them, is unknown.""",
            date=when(-2000000), camera={"center": [34.0, 0.0], "zoom": 3.0},
            entities=[ent(*OLDOWAN, role="older stone-tool tradition")])
    st.state("r-africa", active=True, area=hull(DRIMOLEN, TURKANA, OLDUVAI, WONDERWERK, km=120))
    st.state("drimolen", active=True)
    st.state("turkana", active=True)
    st.state("olduvai", active=True)
    st.put("g-africa", start=list(TURKANA), at=list(TURKANA))

    st.step("dmanisi", "Through the Levant to the Caucasus", "about 1,800,000 BC", """Within a few hundred thousand years of their origin, humans stood outside Africa. At Dmanisi in Georgia, fossils and stone tools date to roughly 1.85 to 1.77 million years ago, the oldest well-dated human remains in Eurasia. Five skulls and over a hundred bones show small people, 145 to 166 cm tall, with brains of 545 to 775 cc, using Oldowan tools beside a lake. Their classification is disputed: Homo georgicus, H. erectus georgicus or something else. They probably reached Georgia through the Levantine corridor; the approach up the Nile is reconstructed.""",
            date=when(-1800000), camera={"center": [38.0, 28.0], "zoom": 3.2},
            entities=[ent(*OLDOWAN, role="tools used at Dmanisi"), ent("Dmanisi hominins", "Q218815", role="earliest well-dated human fossils in Eurasia")])
    st.state("route-levant", active=True, line=chain(NILE, LEVANT, TO_DMANISI))
    st.state("dmanisisite", active=True)
    st.state("zarqanote", active=True)
    st.state("r-dmanisi", active=True, area=_area(DMANISI, 90))
    st.put("g-levant", start=list(TURKANA), at=list(DMANISI), move="migrate", via=NILE[1:] + LEVANT[1:] + TO_DMANISI[1:-1])
    conj(st)

    st.step("acheulean", "Hand axes and the Turkana people", "about 1,760,000 BC", """Back in Africa a new toolkit appeared. The Acheulean, marked by oval and pear-shaped hand axes, is thought to have begun about 2 million years ago, derived from Oldowan technology. Acheulean tools from West Turkana in Kenya are dated by magnetostratigraphy to about 1.76 million years, and finds from Ethiopia to 1.95 million. At Olduvai, hand-axe industries lie above the oldest pebble-tool layers. The skeleton of the Turkana Boy at Nariokotome, 1.5 to 1.6 million years old, shows what African erectus (sometimes called Homo ergaster) looked like: relatively tall, with a human body plan. A fire site at Wonderwerk Cave is claimed at 1.7 million years, but fire does not become common in the archaeological record until 400,000 to 300,000 years ago.""",
            date=when(-1760000), camera={"center": [32.0, -6.0], "zoom": 3.2},
            entities=[ent(*ACHEULEAN, role="new toolmaking tradition"), ent("Olduvai Gorge", "Q217043", role="hand-axe layers above the oldest pebble tools"),
                      ent("Wonderwerk Cave", "Q2543042", role="claimed early fire site")])
    st.state("wonderwerk", active=True)
    
    st.state("nariokotome", active=True)
    st.state("r-africa", area=hull(DRIMOLEN, TURKANA, OLDUVAI, WONDERWERK, NARIOKOTOME, km=140))
    st.put("g-africa", at=list(OLDUVAI), move="migrate", via=[(36.0, 0.5)])
    conj(st)

    st.step("java", "Across southern Asia to Java", "about 1,700,000 BC", """Other groups carried on east. On Java, the Mojokerto and Sangiran sites have been dated 1.6 to 1.8 million years ago, though other estimates are younger, so people reached the far end of tropical Asia early. Younger fossils from Trinil, on the Solo River, gave the species its type specimen: Eugène Dubois's Java Man, found in 1891-92 and estimated at between 700,000 and 1.49 million years old. Nobody has traced the way there; the route across Iran, India and mainland Southeast Asia is a reconstruction.""",
            date=when(-1700000), camera={"center": [88.0, 12.0], "zoom": 2.6},
            entities=[ent("Sangiran", "Q842328", role="early Javan site, older than Dubois's Trinil finds")])
    st.state("route-java", active=True, line=chain(BASE_ASIA, JAVA_LEG))
    st.state("sangiran", active=True)
    st.state("trinil", active=True)
    st.state("r-java", active=True, area=_area(SANGIRAN, 90))
    st.put("g-java", start=list(DMANISI), at=list(SANGIRAN), move="migrate", via=BASE_ASIA[1:] + JAVA_LEG[1:-1])
    conj(st)

    st.step("china", "Into China", "about 1,650,000 BC", """In China the evidence is slimmer but early. The Yunxian skulls in Hubei have been dated to about 1.77 million years by burial dating of the gravels around them, though animal fossils beside them had suggested 600,000 to 400,000. The Gongwangling skull in Lantian County, Shaanxi, is 1.65 to 1.59 million years old, which makes it the second-oldest firmly dated erectus outside Africa, after the Dmanisi group, and the oldest in East Asia, though Yuanmou Man, which may date to 1.7 million years ago, is also called the earliest erectus in China. Its brain measured about 780 cc. Shangchen, nearby, holds tools tentatively dated from 1.26 to 2.12 million years ago by magnetostratigraphy. East Asian populations are sometimes called Homo erectus in the strict sense, though that may not reflect how they relate to African ones.""",
            date=when(-1650000), camera={"center": [95.0, 26.0], "zoom": 2.7},
            entities=[ent("Shangchen", "Q55501994", role="Lower Palaeolithic site, tools dated 1.26 to 2.12 million years ago")])
    st.state("route-china", active=True, line=chain(BASE_ASIA, CHINA_LEG))
    st.state("shangchen", active=True)
    st.state("r-china", active=True, area=hull(YUNXIAN, GONGWANGLING, offset(GONGWANGLING, east=-90000, north=-90000), km=60))
    st.put("g-china", start=list(DMANISI), at=list(GONGWANGLING), move="migrate", via=BASE_ASIA[1:] + CHINA_LEG[1:-1])
    conj(st)

    st.step("europe", "First settlers in the far west", "about 1,200,000 BC", """Europe's first settlers are poorly dated; populations may have pushed into northwestern Europe about as early as the first dispersals into Georgia and Asia. Stone tools point to human activity in eastern Europe and Spain as early as 1.6 million years ago, and humans may have gained a foothold at Dmanisi before spreading further, since animal fossils of the same age, some with similar stone tools, are found in Romania, the Balkans and Spain. In the Atapuerca hills of northern Spain, the oldest reliably dated remains are between about 1.2 million and 630,000 years old. Homo antecessor, recorded at Atapuerca from about 1.2 to 0.8 million years ago and first found in the Gran Dolina cave, was described in 1997 as the last common ancestor of Neanderthals and modern humans; it has since been reinterpreted as an offshoot of the modern human line.""",
            date=when(-1200000), camera={"center": [10.0, 43.0], "zoom": 3.1},
            entities=[ent("Atapuerca Mountains", "Q48782131", role="among the earliest well-dated human sites in western Europe")])
    st.state("route-europe", active=True, line=chain(EUROPE_LEG))
    st.state("atapuerca", active=True)
    st.state("r-europe", active=True, area=_area(ATAPUERCA, 100))
    st.put("g-europe", start=list(DMANISI), at=list(ATAPUERCA), move="migrate", via=EUROPE_LEG[1:-1])
    conj(st)

    st.step("happisburgh", "North to the Norfolk coast", "about 800,000 BC", """By about 800,000 years ago humans lived at the northern edge of Europe. On the beach at Happisburgh, on the Norfolk coast, flint tools and the oldest human footprints known outside Africa, more than 800,000 years old, have been found; the flints were probably left by Homo antecessor hunter-gatherers on the flood plains of an ancient course of the Thames. At Gran Dolina, in deposits of about the same age, many antecessor bones bear the cut marks of cannibalism. There is no evidence that the Gran Dolina people used fire; they probably withstood the cold physiologically, with a high-protein diet.""",
            date=when(-800000), camera={"center": [0.0, 47.0], "zoom": 4.2},
            entities=[ent("Happisburgh", "Q1395685", role="site of early human activity, about 800,000 years ago")])
    st.state("route-north", active=True, line=chain(NORTH_EU))
    st.state("happisburgh", active=True)
    st.state("r-europe", area=hull(ATAPUERCA, HAPPISBURGH, (2.0, 45.0), km=90))
    st.put("g-north", start=list(ATAPUERCA), at=list(HAPPISBURGH), move="migrate", via=NORTH_EU[1:-1])
    conj(st)

    st.step("lantian", "Lantian: a mandible and a skull", "about 700,000 BC", """Lantian County holds two erectus finds far apart in age. The Gongwangling skull is 1.65 to 1.59 million years old, but a nearly complete mandible from Chenchiawo village, found in 1963, dates to about 710,000 to 684,000 years ago. The Loess Plateau where they lived broadly remained a mild grassland throughout the Pleistocene. Like Peking Man, Lantian Man has a heavy brow ridge, a receding forehead and greatly thickened skull bone, but the teeth are proportionally large for an Asian erectus. Woo Ju-Kan, who described the fossils in 1964, thought them an ancestor of Peking Man.""",
            date=when(-700000), camera={"center": [110.0, 35.0], "zoom": 4.4},
            entities=[ent("Lantian Man", "Q1067903", role="Homo erectus of Lantian County"),
                      ent("Shangchen", "Q55501994", role="nearby early site in Lantian County")])
    st.state("lantiannote", active=True)

    st.step("tautavel", "Tautavel and the Pyrenees", "about 550,000 BC", """In the Caune de l'Arago, a limestone cave at Tautavel and one of the earliest known inhabited caves in the Pyrenees, humans lived from about 550,000 to 400,000 years ago. The Tautavel people may have averaged roughly 166 cm tall, and their reconstructed skull gives a brain capacity of about 1,166 cc. Their classification is argued: some call them Homo heidelbergensis, others a European Homo erectus, H. e. tautavelensis. The climate swung from temperate forest to cold dry steppe during their stay. Evidence of fire is absent until the last occupation bed, about 400,000 years ago, although occupation spans two cold periods.""",
            date=when(-550000), camera={"center": [0.0, 45.0], "zoom": 4.4},
            entities=[ent("Arago Cave", "Q1643777", role="cave occupied 550,000 to 400,000 years ago")])
    st.state("arago", active=True)
    st.state("route-arago", active=True, line=chain(TO_ARAGO))
    st.put("g-europe", at=list(ARAGO), move="migrate", via=[(-1.0, 42.8)])
    conj(st)

    st.step("zhoukoudian", "Zhoukoudian and Peking Man", "about 500,000 BC", """The cave at Zhoukoudian, southwest of Beijing, is the richest erectus site in the world. The first tooth was found in 1921. Fossils appear intermittently in its deposits from about 800,000 to 230,000 years ago, though the exact chronology is unclear. Brains averaged just over 1,000 cc. Over 100,000 stone pieces have come from the site, mostly waste from toolmaking but also many simple choppers and flakes. Whether Peking Man hunted or scavenged, lived in the cave or was dumped there by giant hyenas, and controlled fire, which is claimed as far back as 770,000 years, is still debated.""",
            date=when(-500000), camera={"center": [112.0, 37.0], "zoom": 4.2},
            entities=[ent("Zhoukoudian Peking Man Site", "Q499552", role="most productive erectus site in the world")])
    st.state("zhoukoudian", active=True)
    st.state("route-north-china", active=True, line=chain(CHINA_LEG, NORTH_CHINA))
    st.state("r-china", area=hull(YUNXIAN, GONGWANGLING, ZHOUKOUDIAN, km=90))
    st.put("g-china", at=list(ZHOUKOUDIAN), move="migrate", via=NORTH_CHINA[1:-1])
    conj(st)

    st.step("boxgrove", "Boxgrove: a shin and two teeth", "about 480,000 BC", """The oldest fossils of the genus Homo found in Britain come from Boxgrove in West Sussex. A tibia shaft and two lower incisors, about 480,000 years old, come from mature adults, possibly Homo heidelbergensis; the tibia is robustly built. The incisors resemble those of the Sima de los Huesos people in Spain, whom genetic evidence ties to the Neanderthal line. Hundreds of Acheulean flint tools were found at the site. Heidelbergensis is one of the species that evolved from erectus, and the classification of Middle Pleistocene humans, a controversial topic, is called 'the muddle in the middle'.""",
            date=when(-480000), camera={"center": [0.0, 49.0], "zoom": 4.8},
            entities=[ent("Boxgrove Man", "Q17002431", role="tibia and two incisors, about 480,000 years old")])
    st.state("boxgrove", active=True)
    st.state("route-north", line=chain(NORTH_EU, TO_BOXGROVE))
    st.put("g-north", at=list(BOXGROVE), move="migrate", via=TO_BOXGROVE[1:-1])
    conj(st)

    st.step("legacy", "An old world settled", "about 400,000 BC", """By about 400,000 years ago people of the erectus lineage and its heirs lived from southern Africa to the Atlantic and the Pacific. Fire only becomes common in the archaeological record from 300,000 to 400,000 years ago, and caves as homes from about 600,000, although the dispersal has often been credited to fire and cave dwelling; erectus may only have scavenged fire opportunistically. Heidelbergensis may be the common ancestor of Neanderthals, Denisovans and our own species. The youngest erectus, called Homo erectus soloensis in Java, is dated 108,000 to 117,000 years ago, long after this story ends.""",
            date=when(-400000), camera={"center": [60.0, 25.0], "zoom": 1.8},
            entities=[ent(*ACHEULEAN, role="toolmaking tradition across Africa, western Asia and Europe")])
    st.state("route-levant", line=chain(NILE, LEVANT, TO_DMANISI))

    features = [
        march("route-levant", "Out of Africa by the Nile and the Levant (conjectural)", chain(NILE, LEVANT, TO_DMANISI), route_kind="migration"),
        march("route-java", "Toward Java (conjectural)", chain(BASE_ASIA, JAVA_LEG), route_kind="migration"),
        march("route-china", "Toward China (conjectural)", chain(BASE_ASIA, CHINA_LEG), route_kind="migration"),
        march("route-north-china", "Toward Zhoukoudian (conjectural)", chain(NORTH_CHINA), route_kind="migration"),
        march("route-europe", "Toward Atapuerca (conjectural)", chain(EUROPE_LEG), route_kind="migration"),
        march("route-north", "To Norfolk and Sussex (conjectural)", chain(NORTH_EU, TO_BOXGROVE), route_kind="migration"),
        march("route-arago", "To the Pyrenees foothills (conjectural)", chain(TO_ARAGO), route_kind="migration"),
        region("r-africa", "extent", "Early Homo range in Africa (reconstructed)", hull(DRIMOLEN, TURKANA, OLDUVAI, WONDERWERK, km=120), side="h", conjectural=True),
        region("r-dmanisi", "spread", "Dmanisi lakeside area (reconstructed)", _area(DMANISI, 90), side="h", conjectural=True),
        region("r-java", "spread", "Early Javan settlement (reconstructed)", _area(SANGIRAN, 90), side="h", conjectural=True),
        region("r-china", "spread", "Settlement in China (reconstructed)", hull(YUNXIAN, GONGWANGLING, offset(GONGWANGLING, east=-90000, north=-90000), km=60), side="h", conjectural=True),
        region("r-europe", "spread", "Settlement in western Europe (reconstructed)", _area(ATAPUERCA, 100), side="h", conjectural=True),
        city("drimolen", DRIMOLEN, "Drimolen, skull 2.04 million years old", name="Drimolen", kind="site"),
        city("turkana", TURKANA, "Koobi Fora, Lake Turkana", name="Koobi Fora", qid="Q1968136", kind="site"),
        city("olduvai", OLDUVAI, "Olduvai Gorge", name="Olduvai Gorge", qid="Q217043", kind="site"),
        city("wonderwerk", WONDERWERK, "Wonderwerk Cave", name="Wonderwerk Cave", qid="Q2543042", kind="site"),
        city("nariokotome", NARIOKOTOME, "Nariokotome, Turkana Boy", name="Nariokotome", kind="site"),
        city("zarqanote", ZARQA, "Zarqa Valley tools, perhaps 2.48 million years old", name="Zarqa Valley", kind="site"),
        city("dmanisisite", DMANISI, "Dmanisi", name="Dmanisi", qid="Q261243", kind="site"),
        city("sangiran", SANGIRAN, "Sangiran", name="Sangiran", qid="Q842328", kind="site"),
        city("trinil", TRINIL, "Trinil, Java Man", name="Trinil", kind="site"),
        city("shangchen", GONGWANGLING, "Shangchen and Gongwangling, Lantian", name="Shangchen", qid="Q55501994", kind="site"),
        city("lantiannote", CHENCHIAWO, "Chenchiawo mandible, about 700,000 years old", name="Chenchiawo", qid="Q1070074", kind="site"),
        city("zhoukoudian", ZHOUKOUDIAN, "Zhoukoudian", name="Zhoukoudian", qid="Q499552", kind="site"),
        city("atapuerca", ATAPUERCA, "Atapuerca", name="Atapuerca", qid="Q48782131", kind="site"),
        city("arago", ARAGO, "Caune de l'Arago, Tautavel", name="Arago Cave", qid="Q1643777", kind="site"),
        city("happisburgh", HAPPISBURGH, "Happisburgh", name="Happisburgh", qid="Q1395685", kind="site"),
        city("boxgrove", BOXGROVE, "Boxgrove", name="Boxgrove", qid="Q549078", kind="site"),
    ]
    return st.doc(
        schema=3, slug="homo-erectus-out-of-africa", kind="migration",
        entity={"name": "Acheulean", "wikidata": "Q210774"},
        title="Homo erectus and the first humans out of Africa, about 2,000,000-400,000 BC",
        date_label="about 2,000,000-400,000 BC", year=-2000000,
        period={"start": {"year": -2000000}, "end": {"year": -400000}},
        camera={"center": [55.0, 28.0], "zoom": 1.9},
        intro="""For about a million and a half years, the first kind of human with a humanlike body plan and gait spread out of Africa. Homo erectus evolved in Africa from Homo habilis, and the oldest identified specimen is a 2.04 million-year-old skull from Drimolen. Its populations and their heirs carried Oldowan and then Acheulean stone tools, probably through the Levant, to Dmanisi in Georgia, east to Java and China, and west into Europe, as far as Spain, France and Britain. This story follows that dispersal site by site. Every date is an estimate that rests on a method (magnetostratigraphy, sediments, animal remains, radiometric tests) and scholars still argue about where the species begins and ends, and what should be called erectus at all.""",
        outcome="By about 400,000 years ago human populations of the erectus lineage and its heirs ranged from southern Africa to western Europe and East Asia.",
        uncertainty="""Every route and every range area is reconstructed (conjectural): the way up the Nile and through the Levant to Dmanisi, the southern Asian belt to Java and China, the road across Europe to Spain and the crossing to Britain, and the range areas around each site. Only the sites and their age ranges are known. Several dates are disputed. The Yunxian skulls are dated about 1.77 million years by burial dating, but 600,000-400,000 by the animal fossils beside them. Java's Mojokerto and Sangiran sites are given as 1.6-1.8 million years old, but the Mojokerto child has been re-dated to at most about 1.49 million, Sangiran 2 may be as old as 1.66 million, and the Sangiran humans are also given as 1.6-1.5 million. Java Man is put at 700,000-1.49 million years: von Koenigswald dated it to about 700,000, a 1980s Dutch study to 900,000-1,000,000, and 2014 dating of shell-bearing sediment at Trinil gave a maximum of about 540,000 and a minimum of about 430,000 years. The Wonderwerk fire is put at 1.7 million years, and by a 2026 study at 1.07-1.79 million. At the Caune de l'Arago, evidence of fire is absent until bed C, about 400,000 years ago, by one account, while another holds that Tautavel Man does not seem to have used fire at all. Whether Dmanisi and Tautavel people are Homo erectus, or separate species such as H. georgicus and H. heidelbergensis, is disputed; Boxgrove Man is possibly heidelbergensis. Early fire claims at Wonderwerk and Zhoukoudian are disputed too.""",
        legend=[{"swatch": "#b45309", "label": "Migration route (reconstructed)", "style": "line"},
                {"swatch": "#d97706", "label": "Range of early humans (reconstructed)", "style": "fill"},
                {"swatch": "#7c2d12", "label": "Fossil or tool site", "style": "dot"}],
        sources=[{"title": "Homo erectus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Homo_erectus", "kind": "web"},
                 {"title": "Acheulean — Wikipedia", "url": "https://en.wikipedia.org/wiki/Acheulean", "kind": "web"},
                 {"title": "Dmanisi hominins — Wikipedia", "url": "https://en.wikipedia.org/wiki/Dmanisi_hominins", "kind": "web"},
                 {"title": "Peking Man — Wikipedia", "url": "https://en.wikipedia.org/wiki/Peking_Man", "kind": "web"},
                 {"title": "Java Man — Wikipedia", "url": "https://en.wikipedia.org/wiki/Java_Man", "kind": "web"},
                 {"title": "Lantian Man — Wikipedia", "url": "https://en.wikipedia.org/wiki/Lantian_Man", "kind": "web"},
                 {"title": "Atapuerca Mountains — Wikipedia", "url": "https://en.wikipedia.org/wiki/Atapuerca_Mountains", "kind": "web"},
                 {"title": "Boxgrove Man — Wikipedia", "url": "https://en.wikipedia.org/wiki/Boxgrove_Man", "kind": "web"},
                 {"title": "Tautavel Man — Wikipedia", "url": "https://en.wikipedia.org/wiki/Tautavel_Man", "kind": "web"},
                 {"title": "Homo antecessor — Wikipedia", "url": "https://en.wikipedia.org/wiki/Homo_antecessor", "kind": "web"},
                 {"title": "Happisburgh — Wikipedia", "url": "https://en.wikipedia.org/wiki/Happisburgh", "kind": "web"},
                 {"title": "Yunxian Man — Wikipedia", "url": "https://en.wikipedia.org/wiki/Yunxian_Man", "kind": "web"},
                 {"title": "Turkana Boy — Wikipedia", "url": "https://en.wikipedia.org/wiki/Turkana_Boy", "kind": "web"},
                 {"title": "Oldowan — Wikipedia", "url": "https://en.wikipedia.org/wiki/Oldowan", "kind": "web"}],
        sides=[{"id": "h", "name": "Early Homo and Homo erectus", "color": "#b45309"}],
        units=[{"id": "g-africa", "side": "h", "kind": "group", "label": "Early Homo in East Africa"},
               {"id": "g-levant", "side": "h", "kind": "group", "label": "Dmanisi group"},
               {"id": "g-java", "side": "h", "kind": "group", "label": "Javan settlers"},
               {"id": "g-china", "side": "h", "kind": "group", "label": "Settlers in China"},
               {"id": "g-europe", "side": "h", "kind": "group", "label": "Western European settlers"},
               {"id": "g-north", "side": "h", "kind": "group", "label": "Northern European settlers"}],
        features=features,
    )
