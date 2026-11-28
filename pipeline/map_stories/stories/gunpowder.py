"""Gunpowder, 808-1550: from Chinese alchemy to firearms across Eurasia (schema 3, diffusion).
Sources: Wikipedia 'Gunpowder' (China, Middle East, Europe, India, Southeast Asia), plus the lead articles on
Tanegashima, the Fall of Constantinople, the sieges of Diu and Algeciras, read through `brief` and `research`.
Anchors: battle and city points from P625 (brief) or OSM through `places`. Reconstructed: every transmission route
and every area hull (the sources give no routes), Angkor and the sea legs, the Portuguese voyage to Tanegashima.
Left out: no trans-Pacific legs."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

KAIFENG = (114.31, 34.80)
DEAN = (113.678, 31.2575)
SICHUAN = (103.0, 30.0)
SHANXI = (112.564, 37.873)
SHANDONG = (118.4, 36.4)
QUANZHOU = (118.6, 24.9)
MOHI = (20.913, 47.978)
AINJALUT = (35.357, 32.55)
DAMASCUS = (36.31, 33.513)
CAIRO = (31.236, 30.044)
BAGHDAD = (44.387, 33.306)
CONST = (28.935, 41.03)
ALGECIRAS = (-5.454, 36.1275)
TOWER = (-0.0762, 51.5082)
DELHI = (77.22, 28.633)
CALICUT = (75.78, 11.25)
DIU = (70.984, 20.715)
AYUTTHAYA = (100.511, 14.319)
ANGKOR = (103.86, 13.41)
MAJAPAHIT = (112.5, -7.7)
JAPANWRECK = (129.99, 33.48)
TANEGA = (130.996, 30.592)
LISBON = (-9.139, 38.722)

SILK = [KAIFENG, (108.94, 34.34), (94.66, 40.14), (66.96, 39.65), BAGHDAD]
SILK2 = [BAGHDAD, DAMASCUS, CAIRO]
STEPPE = [(66.96, 39.65), (52.0, 44.0), (38.0, 47.0), MOHI]
MED = [(29.9, 31.2), (18.0, 34.5), (8.0, 37.3), (-2.0, 36.4), ALGECIRAS]
INDIA = [(66.96, 39.65), (69.2, 34.5), (71.1, 34.1), DELHI]
JAVA = [QUANZHOU, (115.0, 20.0), (110.0, 10.0), (108.0, 3.0), (110.0, -4.5), (112.5, -6.6)]
PORT = [LISBON, (-14.0, 30.0), (-20.0, 10.0), (-10.0, -25.0), (20.0, -36.0), (41.0, -19.0), (55.0, -5.0), (73.8, 15.5),
        (80.0, 5.0), (98.0, 5.0), (102.25, 2.19), (108.0, 9.0), (115.0, 17.0), (124.0, 27.0), TANEGA]
IND_SEA = [(73.8, 15.5), DIU]


def build() -> dict:
    st = Story()
    CN = ("Tang dynasty", "Q9683")
    SONG = ("Song China", "Q7462")
    JIN = ("Jurchen Jin dynasty", "Q5066")
    YUAN = ("Yuan dynasty", "Q7313")
    MAM = ("Mamluk Sultanate", "Q282428")
    OTT = ("Ottoman Empire", "Q12560")
    DEL = ("Delhi Sultanate", "Q229411")

    st.step("alchemy", "Fire medicine in Daoist workshops", "808 to about 860",
            """The oldest sure traces of gunpowder are recipes in Daoist alchemical texts of Tang China: a formula of sulfur, saltpeter and birthwort in a text of 808, and, about fifty years later, a warning that heated sulfur, realgar and saltpeter had burned the hands and faces of experimenters and a whole house down. Saltpeter was already known in China, mostly from Sichuan, Shanxi and Shandong. The Chinese name huoyao, fire medicine, keeps the memory of a search for an elixir that produced a hazard instead.""",
            date=when(808, end=(860, 12)), camera={"center": [110.0, 34.0], "zoom": 4.6},
            entities=[ent(*CN, role="where the recipes were written", show=True), ent("Gunpowder", "Q12861", role="the subject")])
    st.state("china", active=True, area=hull(SICHUAN, SHANXI, SHANDONG, KAIFENG, km=60))
    st.state("kaifeng", active=True)
    st.put("g", start=list(SICHUAN), at=list(KAIFENG), move="spread", via=[(108.0, 34.0)])
    conj(st)

    st.step("904", "First use in war", "904",
            """The first recorded military use of the new mixture dates to 904, in the form of incendiary projectiles. At this stage the powder was a fire weapon more than an explosive. Through the tenth century it armed fire arrows, and the Song court later produced hundreds of thousands of them for its garrisons, a figure the sources give for 1083. Bombs and early fire lances followed in the twelfth century. Gunpowder had moved from the alchemist's bench to the arsenal.""",
            date=when(904, end=(1083, 12)), entities=[ent(*SONG, role="arsenals from the tenth century", show=True)])
    st.state("china", area=hull(SICHUAN, SHANXI, SHANDONG, KAIFENG, DEAN, km=80))

    st.step("wujing", "The first formula in print", "1040 to 1044",
            """Between 1040 and 1044 the court official Zeng Gongliang wrote down the earliest surviving gunpowder formulas in the Wujing Zongyao, a military compendium of the Song. Its mixtures held at most half saltpeter, too little to explode, so they burned rather than burst. The book also mentions slow matches for flamethrowers and fireworks. Sources note it had little immediate effect on warfare: the wars against the Tanguts that century do not mention gunpowder.""",
            date=when(1040, end=(1044, 12)), entities=[ent(*SONG, show=True), ent("Zeng Gongliang", "Q8069062", role="author")])

    st.step("dean", "Fire lances at De'an", "1132",
            """In 1132 Song defenders used fire lances, tubes that threw flame and sometimes pellets, at the siege of De'an against the Jin, the first recorded use of the type. In the Jin-Song wars both sides refined bombs and proto-guns. By the early thirteenth century the Jin had iron-cased bombs, by 1257 some lances fired wads of bullets, and by 1287 at the latest the hand cannon, with metal barrel, touch hole and powder chamber, was a true gun.""",
            date=when(1132, end=(1287, 12)), entities=[ent(*SONG, show=True), ent(*JIN, role="enemy of the Song", show=True), ent("Siege of De'an", "Q27627848")])
    st.state("dean", active=True)

    st.step("mongol", "Mongols open the road west", "1241 to 1258",
            """The Mongols carried the new weapons across Eurasia, though how much is unclear. Some sources suggest gunpowder weapons at the battle of Mohi in 1241, but there is no clear route of transmission and Timothy May finds no concrete evidence of regular use beyond China. Knowledge reached the Islamic world between 1240 and 1280, and in 1258 the Delhi sultan staged a fireworks display for a Mongol envoy, as a show of strength after the sack of Baghdad.""",
            date=when(1241, end=(1258, 12)), camera={"center": [65.0, 38.0], "zoom": 2.9},
            entities=[ent("Mongols", "Q41975", role="the likeliest carriers", show=True), ent("Battle of Mohi", "Q705874"), ent(*DEL, show=True)])
    st.state("silk", active=True, line=chain(SILK))
    st.state("steppe", active=True, line=chain(STEPPE))
    st.state("mohi", active=True)
    st.state("delhi", active=True)
    st.put("g", at=list(BAGHDAD), move="spread", via=SILK[1:-1])
    conj(st)
    st.put("w", start=list(BAGHDAD), at=list(BAGHDAD))
    st.hide("w")

    st.step("rammah", "Recipes in Syria and Egypt", "1240 to 1300",
            """In Syria the engineer Hasan al-Rammah set down 107 gunpowder recipes, 22 of them for rockets, calling saltpeter Chinese snow, a hint that his knowledge came from China. One scholar argues, from his citing of his father and forefathers, that powder was common in Syria and Egypt by about 1200. A claim that the Mamluks used the first cannon at Ain Jalut in 1260 is disputed, because later Arabic texts use the same word for powder and for naphtha. Fire lances were used between Muslims and Mongols in 1299 and 1303.""",
            date=when(1260, end=(1303, 12)), camera={"center": [38.0, 33.0], "zoom": 4.6},
            entities=[ent(*MAM, show=True), ent("Hasan al-Rammah", "Q3128063"), ent("Battle of Ain Jalut", "Q244356"), ent("Ilkhanate", "Q178084", show=True)])
    st.state("silk2", active=True, line=chain(SILK2))
    st.state("islam", active=True, area=hull(BAGHDAD, DAMASCUS, CAIRO, km=90))
    st.state("damascus", active=True)
    st.state("ainjalut", active=True)
    st.put("g", at=list(CAIRO), move="spread", via=SILK2[:-1])
    conj(st)

    st.step("bacon", "Recipes reach Latin Europe", "1267 to 1300",
            """The earliest Western descriptions are by Roger Bacon in 1267, and the oldest recipes in continental Europe appear under the name Marcus Graecus, between 1280 and 1300, in the Book of Fires. How the knowledge came is unknown: the Mongols are the usual suspects, yet the sources say no clear route is proven. The map shows only two reconstructed corridors, the steppe road towards Hungary and the Mediterranean towards Iberia.""",
            date=when(1267, end=(1300, 12)), camera={"center": [10.0, 44.0], "zoom": 3.4},
            entities=[ent("Roger Bacon", "Q171677", role="first Western account")])
    st.state("med", active=True, line=sea_chain(MED))
    st.put("w", start=list(CAIRO), at=list(ALGECIRAS), move="spread", via=MED[:-1])
    conj(st)

    st.step("japan", "Bombs off Japan", "1274 to 1281",
            """Explosive bombs have been found in a shipwreck off the shore of Japan dated to 1281, during the Mongol invasions of Japan. Together with the Yuan attack on Java a decade later, it shows gunpowder travelling by sea with Chinese armies. The wreck's exact position is not given in the sources used here, so the marker sits on the Hakata coast as an approximation.""",
            date=when(1274, end=(1281, 12)), camera={"center": [122.0, 31.0], "zoom": 4.2},
            entities=[ent(*YUAN, role="sent the fleets", show=True), ent("Mongol invasions of Japan", "Q208156")])
    st.state("wreck", active=True)
    st.hide("g")

    st.step("java", "Cannon to Java", "1293",
            """In 1293 a Yuan army under Ike Mese sailed to invade Java, and the History of Yuan records cannon used against the forces of Daha. It is the earliest recorded arrival of the weapon in Maritime Southeast Asia, a landing that helped shape the rise of Majapahit. Later, in 1352, the Ayutthaya kingdom used cannon in its invasion of the Khmer Empire, and within a decade large stores of powder were found in Khmer lands.""",
            date=when(1293, end=(1352, 12)), camera={"center": [108.0, 8.0], "zoom": 3.6},
            entities=[ent(*YUAN, show=True), ent("Majapahit Empire", "Q49326", show=True), ent("Mongol invasion of Java", "Q2672432")])
    st.state("javaroute", active=True, line=sea_chain(JAVA))
    st.state("majapahit", active=True)
    st.state("ayutthaya", active=True)
    st.state("seasia", active=True, area=hull(AYUTTHAYA, ANGKOR, MAJAPAHIT, km=120))
    st.put("s", start=list(QUANZHOU), at=list(MAJAPAHIT), move="sail", via=JAVA[1:-1])
    conj(st)

    st.step("algeciras", "Cannon at Algeciras", "1342 to 1346",
            """The Mamluks certainly used cannon by 1342. At Algeciras in 1343 the Moors are credited with firing them in the siege that Alfonso XI of Castile pressed from August 1342 to March 1344, one of the first European engagements to see powder used. In England powder was being made at the Tower of London by 1346. Within a few decades the weapon had been adopted in the courts and arsenals across Latin Europe.""",
            date=when(1342, 8, end=(1346, 12)), camera={"center": [-3.0, 43.0], "zoom": 3.8},
            entities=[ent("Siege of Algeciras", "Q3066445"), ent("Tower of London", "Q62378", role="powder made here by 1346"), ent(*MAM, show=True)])
    st.state("algeciras", active=True)
    st.state("tower", active=True)
    st.hide("s")
    st.state("europe", active=True, area=hull(TOWER, MOHI, CONST, km=100))
    st.put("w", at=list(TOWER), move="spread", via=[(-3.0, 42.0), (2.0, 47.0)])
    conj(st)

    st.step("india", "Guns in the Indian courts", "1366 to 1473",
            """Firearms called top-o-tufak existed in several Muslim kingdoms of India by 1366, and in 1473 Sultan Muhammad Shah Bahmani used gunpowder at the siege of Belgaum. Sources say the Mongol raids on India helped bring the technology, as converted Mongol soldiers stayed in the north. Bronze guns were later dug up at Calicut, dated to 1504, and Gujarat, Bengal and Malwa became suppliers of saltpeter to Europe.""",
            date=when(1366, end=(1504, 12)), camera={"center": [76.0, 22.0], "zoom": 3.9},
            entities=[ent(*DEL, show=True)])
    st.state("indiaroute", active=True, line=chain(INDIA))
    st.state("calicut", active=True)
    st.state("india", active=True, area=hull(DELHI, DIU, CALICUT, km=100))
    st.hide("s")
    st.put("i", start=list(BAGHDAD), at=list(DELHI), move="spread", via=[(66.96, 39.65), (69.2, 34.5)])
    conj(st)

    st.step("const", "Walls broken by cannon", "1453",
            """In 1453 Ottoman cannon and bombards fired stone balls of up to 500 kilograms over 1.5 kilometres and breached the Theodosian walls of Constantinople, which had stood for 800 years. The city fell on 29 May after a 53 day siege. Muskets had appeared in the Ottoman army by 1465, and state-controlled powder works in Anatolia, supplying nitre, sulphur and oak charcoal, supported its expansion over the next centuries.""",
            date=when(1453, 4, end=(1465, 12)), camera={"center": [30.0, 40.0], "zoom": 4.6},
            entities=[ent("Fall of Constantinople", "Q160077"), ent(*OTT, show=True), ent("Byzantine Empire", "Q12544")])
    st.state("const", active=True, state="captured", by="ott")
    st.hide("w")
    st.hide("i")
    st.put("o", start=list(DAMASCUS), at=list(CONST), move="spread", via=[(36.0, 37.0)])
    conj(st)

    st.step("diu", "Ottoman firepower at Diu", "1531",
            """In 1531 a combined Ottoman and Gujarati force held Diu against the Portuguese, partly through the guns deployed by the Ottoman expert Mustafa Bayram. Wikipedia credits the Ottoman admiral Seydi Ali Reis with bringing the earliest matchlocks to India, though he was wrecked there only later, in the 1550s. Victory was short, as the Portuguese sacked other Gujarati ports, but the siege showed three gunpowder cultures meeting on an Indian coast.""",
            date=when(1531), camera={"center": [72.0, 20.0], "zoom": 5.0},
            entities=[ent("Siege of Diu", "Q7509975"), ent(*OTT, show=True), ent("Portuguese Empire", "Q200464", show=True)])
    st.state("diu", active=True, state="contested")
    st.put("o", at=list(DIU), move="sail", via=[(45.0, 12.0), (60.0, 17.0)], start=list(CONST))
    conj(st)

    st.step("tanegashima", "Matchlocks reach Japan", "1543",
            """In 1543 Portuguese traders brought the matchlock arquebus to Japan, where it was called tanegashima after the island where it arrived. Samurai and foot soldiers adopted it, and within a few years it changed how wars were fought, though the bow kept its value for its rate of fire and its ability to work in rain. The voyage is reconstructed by the map; the sources give only the outcome. Japan thus completed a circuit: gunpowder returned to the east as a western gun.""",
            date=when(1543), camera={"center": [110.0, 20.0], "zoom": 2.8},
            entities=[ent("Tanegashima (gun)", "Q358057"), ent("Portuguese Empire", "Q200464", show=True)])
    st.state("voyage", active=True, line=sea_chain(PORT))
    st.state("tanega", active=True)
    st.state("lisbon", active=True)
    st.put("p", start=list(LISBON), at=list(TANEGA), move="sail", via=PORT[1:-1])
    conj(st)

    st.step("end", "Printed knowledge", "1544 to 1550",
            """By the mid-sixteenth century the technology had no single centre. Vannoccio Biringuccio's De la pirotechnia, published in 1540 after his death, broke the guild tradition of secrecy by setting out in the vernacular what he knew of powder and casting. Powder works and arsenals stood from Anatolia to England and from Gujarat to Japan. What began as an alchemical accident had become the common tool of states across the old world.""",
            date=when(1544, end=(1550, 12)), camera={"center": [70.0, 35.0], "zoom": 2.3},
            entities=[ent("Gunpowder", "Q12861", role="the subject")])

    features = [
        city("kaifeng", KAIFENG, "Kaifeng", name="Kaifeng", kind="city"),
        site("dean", DEAN, "Siege of De'an, 1132", "Siege of De'an", "Q27627848"),
        site("mohi", MOHI, "Battle of Mohi, 1241", "Battle of Mohi", "Q705874"),
        city("delhi", DELHI, "Delhi", name="Delhi", kind="city"),
        city("damascus", DAMASCUS, "Damascus", name="Damascus", kind="city"),
        site("ainjalut", AINJALUT, "Ain Jalut, 1260", "Battle of Ain Jalut", "Q244356"),
        site("wreck", JAPANWRECK, "Wreck with bombs, 1281", "Mongol invasions of Japan", "Q208156", conjectural=True),
        city("majapahit", MAJAPAHIT, "Majapahit", name="Majapahit", kind="city"),
        city("ayutthaya", AYUTTHAYA, "Ayutthaya", name="Ayutthaya", kind="city"),
        site("algeciras", ALGECIRAS, "Siege of Algeciras", "Siege of Algeciras", "Q3066445"),
        city("tower", TOWER, "Tower of London", name="Tower of London", kind="site"),
        city("calicut", CALICUT, "Calicut", name="Kozhikode", kind="port"),
        site("const", CONST, "Fall of Constantinople, 1453", "Fall of Constantinople", "Q160077"),
        site("diu", DIU, "Siege of Diu, 1531", "Siege of Diu", "Q7509975"),
        city("tanega", TANEGA, "Tanegashima", name="Tanegashima", kind="port"),
        city("lisbon", LISBON, "Lisbon", name="Lisbon", kind="port"),
        march("silk", "Overland corridor to Persia", chain(SILK), route_kind="trade"),
        march("silk2", "Syria and Egypt", chain(SILK2), route_kind="trade"),
        march("steppe", "Steppe road to Hungary", chain(STEPPE), route_kind="campaign"),
        march("med", "Mediterranean to Iberia", sea_chain(MED), route_kind="trade"),
        march("indiaroute", "Mountain road to Delhi", chain(INDIA), route_kind="trade"),
        march("javaroute", "Yuan fleet to Java", sea_chain(JAVA), route_kind="voyage"),
        march("voyage", "Portuguese voyage to Japan", sea_chain(PORT), route_kind="voyage"),
        region("china", "spread", "Chinese powder heartland", hull(SICHUAN, SHANXI, SHANDONG, KAIFENG, km=60), side="cn"),
        region("islam", "spread", "Powder in the Islamic Near East", hull(BAGHDAD, DAMASCUS, CAIRO, km=90), side="isl"),
        region("seasia", "spread", "Powder in Southeast Asia", hull(AYUTTHAYA, ANGKOR, MAJAPAHIT, km=120), side="sea"),
        region("europe", "spread", "Powder in Latin Europe", hull(TOWER, MOHI, CONST, km=100), side="eu"),
        region("india", "spread", "Powder in India", hull(DELHI, DIU, CALICUT, km=100), side="in"),
    ]
    return st.doc(
        schema=3, slug="gunpowder", kind="diffusion",
        entity={"name": "Gunpowder", "wikidata": "Q12861"},
        title="Gunpowder and firearms from China across Eurasia, 808-1550", date_label="808-1550", year=808,
        period={"start": {"year": 808}, "end": {"year": 1550}},
        camera={"center": [70.0, 35.0], "zoom": 2.3},
        intro="""Gunpowder began as an accident of Chinese alchemy in the ninth century and became, in under seven hundred years, the common tool of war from Japan to Iberia. This story follows its documented stages: Daoist recipes of 808, first fire weapons in 904, the Song formula of the 1040s, the fire lances of 1132, the Mongol era when it spread to the Islamic world, India, Java and perhaps Europe, the cannon at Algeciras and Constantinople, the Ottoman and Gujarati guns at Diu, and the arrival of the matchlock in Japan in 1543. Few transmission routes are recorded by the sources, so the corridors drawn between these stages are reconstructions, marked as such, and the story ends before the year 1550 closes.""",
        outcome="""By 1550 firearms were known from Japan to Iberia and no single people held them, and powder works had become part of state power.""",
        uncertainty="""No source traces how powder travelled, so the corridors to Persia, Hungary, Iberia, Delhi, Java and Japan, and the Portuguese voyage to Tanegashima, are reconstructions, as are all area hulls and the places of Angkor and the 1281 wreck. Mongol use at Mohi in 1241 and cannon at Ain Jalut in 1260 are disputed, because naft meant both naphtha and powder. The start in 808 precedes the nominal 900 span because the oldest recipe dates there.""",
        legend=[{"swatch": "#b91c1c", "label": "Area where powder was known (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Route of transmission (reconstructed)", "style": "line"}],
        sources=[{"title": "Gunpowder - Wikipedia", "url": "https://en.wikipedia.org/wiki/Gunpowder", "kind": "web"},
                 {"title": "Tanegashima (gun) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Tanegashima_(gun)", "kind": "web"}],
        sides=[{"id": "cn", "name": "China", "color": "#b91c1c"}, {"id": "isl", "name": "Islamic world", "color": "#15803d"},
               {"id": "sea", "name": "Southeast Asia", "color": "#a16207"}, {"id": "eu", "name": "Europe", "color": "#1d4ed8"},
               {"id": "in", "name": "India", "color": "#7c3aed"}, {"id": "ott", "name": "Ottomans", "color": "#0f766e"},
               {"id": "pt", "name": "Portuguese", "color": "#0369a1"}],
        units=[{"id": "g", "side": "cn", "kind": "group", "label": "Powder knowledge (east)"},
               {"id": "w", "side": "eu", "kind": "group", "label": "Powder knowledge (west)"},
               {"id": "s", "side": "sea", "kind": "expedition", "label": "Yuan fleet to Java"},
               {"id": "i", "side": "in", "kind": "group", "label": "Guns to India"},
               {"id": "o", "side": "ott", "kind": "army", "label": "Ottoman guns"},
               {"id": "p", "side": "pt", "kind": "fleet", "label": "Portuguese ship"}],
        features=features,
    )
