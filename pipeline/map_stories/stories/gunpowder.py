"""Gunpowder, 808-1550: from Chinese alchemy to firearms across Eurasia (schema 3, diffusion).
Sources: Wikipedia 'Gunpowder' (China, Middle East, Europe, India, Southeast Asia), plus the lead articles on
Tanegashima, the Fall of Constantinople, the sieges of Diu and Algeciras, read through `brief` and `research`.
Anchors: battle and city points from P625 (brief) or OSM through `places`. Reconstructed: every transmission route
and every area hull (the sources give no routes), Angkor and the sea legs, the junk's approach to Tanegashima; Ottoman route to Diu not drawn.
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
EDIRNE = (26.5736, 41.673)
GOA = (73.9118, 15.5024)
SAMARKAND = (66.96, 39.65)

SILK = [KAIFENG, (108.94, 34.34), (94.66, 40.14), SAMARKAND, BAGHDAD]
SILK2 = [BAGHDAD, DAMASCUS, CAIRO]
STEPPE = [SAMARKAND, (52.0, 44.0), (38.0, 47.0), MOHI]
MED = [(29.9, 31.2), (18.0, 34.5), (13.5, 35.6), (11.6, 37.35), (8.0, 37.8), (-2.0, 36.4), ALGECIRAS]
INDIA = [SAMARKAND, (69.2, 34.5), (71.1, 34.1), DELHI]
JAVA = [QUANZHOU, (115.0, 20.0), (111.5, 18.0), (109.8, 15.5), (109.8, 12.5), (108.8, 9.5), (107.2, 4.0), (110.0, -4.5), (112.5, -6.6)]


def build() -> dict:
    st = Story()
    CN = ("Tang dynasty", "Q9683")
    SONG = ("Song China", "Q7462")
    JIN = ("Jurchen Jin dynasty", "Q5066")
    YUAN = ("Yuan dynasty", "Q7313")
    MAM = ("Mamluk Sultanate", "Q282428")
    OTT = ("Ottoman Empire", "Q12560")
    DEL = ("Delhi Sultanate", "Q229411")

    st.step("alchemy", "Fire medicine in Daoist workshops", "Ninth century",
            """The oldest sure traces of gunpowder are recipes in Daoist alchemical texts of Tang China: a formula of sulfur, saltpeter and birthwort in a text of 808, and, about fifty years later, a warning that heated sulfur, realgar and saltpeter had burned the hands and faces of experimenters and a whole house down. Saltpeter was already known in China, mostly from Sichuan, Shanxi and Shandong. The Chinese name huoyao, fire medicine, keeps the memory of a search for an elixir that produced a hazard instead.""",
            date=when(808, end=(860, 12)), camera={"center": [110.0, 34.0], "zoom": 4.6},
            entities=[ent(*CN, role="where the recipes were written", show=True), ent("Gunpowder", "Q12861", role="the subject")])
    st.state("china", active=True, area=hull(SICHUAN, SHANXI, SHANDONG, KAIFENG, km=60))
    st.state("kaifeng", active=True)
    st.put("g", start=list(SICHUAN), at=list(KAIFENG), move="spread", via=[(108.0, 34.0)])
    conj(st)

    st.step("904", "First use in war", "904",
            """The first recorded military use of the new mixture dates to 904, in the form of incendiary projectiles. At this stage the powder was a fire weapon more than an explosive. From at least the tenth century it armed fire arrows, and by 1083 the Song court was producing hundreds of thousands of them for its garrisons. Bombs and the first fire lances became prominent in the twelfth century. Gunpowder had moved from the alchemist's bench to the arsenal.""",
            date=when(904, end=(1083, 12)), entities=[ent(*CN, role="ruled China in 904"), ent(*SONG, role="arsenals from the tenth century", show=True)])
    st.state("china", area=hull(SICHUAN, SHANXI, SHANDONG, KAIFENG, DEAN, km=80))

    st.step("wujing", "The Song military formula", "1040 to 1044",
            """Between 1040 and 1044 the court official Zeng Gongliang wrote the Wujing Zongyao, a military compendium of the Song that holds the earliest chemical formula for gunpowder. Its mixtures held at most half saltpeter, too little to explode, so they burned rather than burst. The book also mentions slow matches for flamethrowers and fireworks. There is little evidence that it had any immediate effect on warfare: the chronicles of the wars against the Tanguts that century do not mention its use.""",
            date=when(1040, end=(1044, 12)), entities=[ent(*SONG, show=True), ent("Zeng Gongliang", "Q8069062", role="author")])

    st.step("dean", "Fire lances at De'an", "1132",
            """In 1132 Song defenders used fire lances, an early ancestor of firearms, at the siege of De'an, the first recorded use of the type in battle. The siege was part of the Jin-Song wars, fought during the Jin invasion of Hubei and Shaanxi, and the Song used bombs and fire lances through those wars. Later projectiles were added to fire lances, and their barrels came to be made of metal. By the early thirteenth century the Jin had iron-cased bombs, by 1257 some lances fired wads of bullets, and by 1287 at the latest the hand cannon, with metal barrel, touch hole and powder chamber, was a true gun.""",
            date=when(1132, end=(1287, 12)), entities=[ent(*SONG, show=True), ent(*JIN, role="enemy of the Song", show=True), ent("Siege of De'an", "Q27627848")])
    st.state("dean", active=True)

    st.step("mongol", "The Mongols and the road west", "1241 to 1258",
            """The Mongols are often pointed to as the likeliest carriers of gunpowder to Europe. Iqtidar Alam Khan holds that they introduced it in their invasion of Persia and Mesopotamia, Kenneth Warren Chase credits them with bringing it into Europe, and some accounts mention possible gunpowder weapons at the battle of Mohi in 1241. Yet there is no clear route of transmission, and Timothy May finds no concrete evidence that the Mongols used gunpowder weapons on a regular basis outside China. Muslims acquired the knowledge sometime between 1240 and 1280. According to the Tarikh-i Firishta, written in 1606-1607, the Delhi sultan Nasiruddin Mahmud greeted an envoy of the Mongol ruler Hulegu in 1258 with a dazzling pyrotechnics display, to show his strength and ward off any Mongol attempt like the siege of Baghdad.""",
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

    st.step("rammah", "Recipes in Syria and Egypt", "1240 to 1303",
            """In Syria the engineer Hasan al-Rammah set down 107 gunpowder recipes, 22 of them for rockets, calling saltpeter Chinese snow, a hint that his knowledge came from China. Because al-Rammah credits his material to his father and forefathers, Ahmad Y. al-Hassan argues that powder had become prevalent in Syria and Egypt by the end of the twelfth century or the beginning of the thirteenth. Al-Hassan also claims that the Mamluks used the first cannon in history at Ain Jalut in 1260; other historians urge caution, because late medieval Arabic texts used the same word, naft, for gunpowder and for the older incendiary naphtha. Fire lances were used in battles between Muslims and Mongols in 1299 and 1303.""",
            date=when(1260, end=(1303, 12)), camera={"center": [38.0, 33.0], "zoom": 4.6},
            entities=[ent(*MAM, show=True), ent("Hasan al-Rammah", "Q3128063"), ent("Battle of Ain Jalut", "Q244356"), ent("Ilkhanate", "Q178084", show=True)])
    st.state("silk2", active=True, line=chain(SILK2))
    st.state("islam", active=True, area=hull(BAGHDAD, DAMASCUS, CAIRO, km=90))
    st.state("damascus", active=True)
    st.state("ainjalut", active=True)
    st.put("g", at=list(CAIRO), move="spread", via=SILK2[:-1])
    conj(st)

    st.step("bacon", "Recipes reach Latin Europe", "1267 to 1300",
            """The earliest Western accounts of gunpowder are in Roger Bacon's Opus Majus and Opus Tertium of 1267, and the oldest written recipes in continental Europe appear under the name Marcus Graecus, between 1280 and 1300, in the Book of Fires. How the knowledge came is unknown: the Mongols are often pointed to as the likeliest carriers, but no clear route of transmission is known.""",
            date=when(1267, end=(1300, 12)), camera={"center": [10.0, 44.0], "zoom": 3.4},
            entities=[ent("Roger Bacon", "Q171677", role="first Western account")])
    st.state("med", active=True, line=sea_chain(MED))
    st.put("w", start=list(CAIRO), at=list(ALGECIRAS), move="spread", via=MED[:-1])
    conj(st)

    st.step("japan", "Bombs off Japan", "1274 to 1281",
            """Explosive bombs have been found in a shipwreck off the shore of Japan dated to 1281, during the Mongol invasions of Japan. X-rays of the excavated shells show that they held gunpowder and were packed with scrap iron. The invasions are an early example of gunpowder warfare outside China.""",
            date=when(1274, end=(1281, 12)), camera={"center": [122.0, 31.0], "zoom": 4.2},
            entities=[ent(*YUAN, role="sent the fleets", show=True), ent("Mongol invasions of Japan", "Q208156")])
    st.state("wreck", active=True)
    st.hide("g")

    st.step("java", "Cannon to Java", "1293",
            """In 1293 a Yuan army under Ike Mese sailed to invade Java, and the History of Yuan records cannon used against the forces of Daha. Cannon were thus introduced to Majapahit, the new Javanese state under Raden Wijaya that first allied with the Yuan and then turned on them; the invasion ended in Yuan failure. Later, in 1352, the Ayutthaya kingdom used cannon in its invasion of the Khmer Empire, and within a decade large stores of powder were found in Khmer lands.""",
            date=when(1293, end=(1352, 12)), camera={"center": [108.0, 8.0], "zoom": 3.6},
            entities=[ent(*YUAN, show=True), ent("Majapahit Empire", "Q49326", show=True), ent("Mongol invasion of Java", "Q2672432")])
    st.state("javaroute", active=True, line=sea_chain(JAVA))
    st.state("majapahit", active=True)
    st.state("ayutthaya", active=True)
    st.state("seasia", active=True, area=hull(AYUTTHAYA, ANGKOR, MAJAPAHIT, km=120))
    st.put("s", start=list(QUANZHOU), at=list(MAJAPAHIT), move="sail", via=JAVA[1:-1])
    conj(st)

    st.step("algeciras", "Cannon at Algeciras", "1342 to 1346",
            """According to Paul E. J. Hammer, the Mamluks certainly used cannon by 1342. According to J. Lavin, the Moors used cannon at Algeciras in 1343, in the siege that Alfonso XI of Castile pressed from August 1342 to March 1344, one of the first military engagements in Europe where gunpowder was used. In England powder was being made at the Tower of London in 1346. In late fourteenth-century Europe powder was improved by corning, drying it into small clumps to improve its combustion and consistency.""",
            date=when(1342, 8, end=(1346, 12)), camera={"center": [-3.0, 43.0], "zoom": 3.8},
            entities=[ent("Siege of Algeciras", "Q3066445"), ent("Tower of London", "Q62378", role="powder made here by 1346"), ent(*MAM, show=True)])
    st.state("algeciras", active=True)
    st.state("tower", active=True)
    st.hide("s")
    st.state("europe", active=True, area=hull(TOWER, ALGECIRAS, MOHI, km=100))
    st.put("w", at=list(TOWER), move="spread", via=[(-3.0, 42.0), (2.0, 47.0)])
    conj(st)

    st.step("india", "Guns in the Indian courts", "1366 to 1504",
            """Gunpowder weapons reached India through the Mongol invasions: after Alauddin Khalji of the Delhi Sultanate defeated the Mongols, some of their soldiers converted to Islam and stayed in northern India. Firearms called top-o-tufak existed in many Muslim kingdoms of India by as early as 1366, and from then on gunpowder warfare was widespread there, as at the siege of Belgaum by Sultan Muhammad Shah Bahmani in 1473. In 1504 bronze guns were recovered from Calicut, the former capital of the Zamorins. Later, in the seventeenth century, Gujarat supplied Europe with saltpeter, and Bengal and Malwa also produced it.""",
            date=when(1366, end=(1504, 12)), camera={"center": [76.0, 22.0], "zoom": 3.9},
            entities=[ent(*DEL, show=True), ent("Bahmani Sultanate", "Q374521", role="besieged Belgaum in 1473")])
    st.state("indiaroute", active=True, line=chain(INDIA))
    st.state("calicut", active=True)
    st.state("india", active=True, area=hull(DELHI, DIU, CALICUT, km=100))
    st.hide("s")
    st.put("i", start=list(SAMARKAND), at=list(DELHI), move="spread", via=INDIA[1:-1])
    conj(st)

    st.step("const", "Walls broken by cannon", "1453",
            """For the siege of Constantinople in 1453, Mehmed II had an artillery train of 70 large pieces dragged from his headquarters at Edirne, in addition to bombards cast on the spot. His cannon repeatedly fired cannonballs weighing 500 kilograms over 1.5 kilometres and opened gaps in the Theodosian walls, which had protected the city for 800 years. The city fell on 29 May after a 53-day siege. The musket appeared in the Ottoman Empire by 1465, and state-controlled powder making, with supply chains for nitre, sulphur and high-quality oak charcoal from Anatolia, contributed significantly to Ottoman expansion between the fifteenth and eighteenth centuries.""",
            date=when(1453, 4, end=(1465, 12)), camera={"center": [30.0, 40.0], "zoom": 4.6},
            entities=[ent("Fall of Constantinople", "Q160077"), ent(*OTT, show=True), ent("Byzantine Empire", "Q12544")])
    st.state("const", active=True, state="captured", by="ott")
    st.hide("w")
    st.hide("i")
    st.state("edirne", active=True)
    st.put("o", start=list(EDIRNE), at=list(CONST), move="spread")
    conj(st)

    st.step("diu", "Ottoman firepower at Diu", "1531",
            """In 1531 a combined Ottoman and Gujarati force defeated a Portuguese attempt to take Diu, a victory owed partly to Ottoman firepower deployed by Mustafa Bayram, an Ottoman expert. The Ottomans used early matchlock weapons against the Portuguese in the siege. The victory was short-lived: Diu was blockaded, and the Portuguese armada turned on more exposed Gujarati towns, sacking Ghogha, Surat, Bassein and many others.""",
            date=when(1531), camera={"center": [72.0, 20.0], "zoom": 5.0},
            entities=[ent("Siege of Diu", "Q7509975"), ent(*OTT, show=True), ent("Gujarat Sultanate", "Q507796", role="Ottoman ally at Diu"),
                      ent("Portuguese Empire", "Q200464", show=True)])
    st.state("diu", active=True, state="contested")
    st.hide("o")
    st.put("d", start=list(DIU), at=list(DIU))

    st.step("tanegashima", "Matchlocks reach Japan", "1543",
            """In 1543 a Chinese junk with two Portuguese adventurers aboard was driven by a storm to anchor at the Japanese island of Tanegashima. The island's lord, Tanegashima Tokitaka, bought two of their matchlock muskets and set a swordsmith to copy them, and the gun took the island's name. It seems to have been based on snap matchlocks made in the armory of Goa, in Portuguese India. Samurai and their ashigaru foot soldiers adopted it, and within a few years it changed how wars were fought in Japan, though it could not completely replace the bow, which kept the edge in rate of fire and in rain.""",
            date=when(1543), camera={"center": [102.0, 22.0], "zoom": 2.8},
            entities=[ent("Tanegashima (gun)", "Q358057"), ent("Portuguese Empire", "Q200464", show=True)])
    st.state("tanega", active=True)
    st.state("goa", active=True)
    st.put("p", start=[131.2, 29.4], at=list(TANEGA), move="sail")
    conj(st)

    st.step("end", "No single centre", "1544 to 1550",
            """By the mid-sixteenth century the technology had no single centre. In Italy, Vannoccio Biringuccio's De la pirotechnia, published after his death in 1540, had broken with his guild's tradition of secrecy by setting down in the vernacular everything he knew. In Japan, Oda Nobunaga ordered 500 guns for his armies in 1549, when other daimyo still doubted the worth of firearms over older weapons. What had probably begun as an alchemical accident had become a weapon of war across Eurasia.""",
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
        city("goa", GOA, "Goa armory", name="Old Goa", kind="city"),
        city("edirne", EDIRNE, "Edirne", name="Edirne", kind="city"),
        march("silk", "Overland corridor to Persia", chain(SILK), route_kind="trade"),
        march("silk2", "Syria and Egypt", chain(SILK2), route_kind="trade"),
        march("steppe", "Steppe road to Hungary", chain(STEPPE), route_kind="campaign"),
        march("med", "Mediterranean to Iberia", sea_chain(MED), route_kind="trade"),
        march("indiaroute", "Mountain road to Delhi", chain(INDIA), route_kind="trade"),
        march("javaroute", "Yuan fleet to Java", sea_chain(JAVA), route_kind="voyage"),
        region("china", "spread", "Chinese powder heartland", hull(SICHUAN, SHANXI, SHANDONG, KAIFENG, km=60), side="cn"),
        region("islam", "spread", "Powder in the Islamic Near East", hull(BAGHDAD, DAMASCUS, CAIRO, km=90), side="isl"),
        region("seasia", "spread", "Powder in Southeast Asia", hull(AYUTTHAYA, ANGKOR, MAJAPAHIT, km=120), side="sea"),
        region("europe", "spread", "Powder in Latin Europe", hull(TOWER, ALGECIRAS, MOHI, km=100), side="eu"),
        region("india", "spread", "Powder in India", hull(DELHI, DIU, CALICUT, km=100), side="in"),
    ]
    return st.doc(
        schema=3, slug="gunpowder", kind="diffusion",
        entity={"name": "Gunpowder", "wikidata": "Q12861"},
        title="Gunpowder and firearms from China across Eurasia, 808-1550", date_label="808-1550", year=808,
        period={"start": {"year": 808}, "end": {"year": 1550}},
        camera={"center": [70.0, 35.0], "zoom": 2.3},
        intro="""Gunpowder probably began as an accidental byproduct of Chinese alchemy in the ninth century, and by the mid-sixteenth century it was a weapon of war from Japan to Iberia. This story follows its documented stages: Daoist recipes of 808, first fire weapons in 904, the Song formula of the 1040s, the fire lances of 1132, the Mongol era when it spread to the Islamic world, India, Java and perhaps Europe, the cannon at Algeciras and Constantinople, the Ottoman and Gujarati guns at Diu, and the arrival of the matchlock in Japan in 1543. How the technology passed from China to the West is still debated.""",
        outcome="""By 1550 firearms were known from Japan to Iberia and no single people held them, and powder works had become part of state power.""",
        uncertainty="""How gunpowder technology passed from China to the West is still debated, so the corridors to Persia, Hungary, Iberia and Delhi, the Yuan fleet's route to Java, the junk's approach to Tanegashima and all shaded areas are reconstructions, as are the places of Angkor and the 1281 wreck. Gunpowder at Mohi in 1241 rests on a report of a "long lance" sending forth "evil-smelling vapors and smoke", read variously as a gas attack, as the first cannon in Europe, or as a toxic gas with no gunpowder. Al-Hassan's claim of cannon at Ain Jalut in 1260 meets caution because Arabic naft meant first naphtha, later gunpowder. Paul E. J. Hammer holds that the Mamluks certainly used cannon by 1342, but the term midfa, found from 1342 to 1352, cannot be proven to mean true guns, and contemporary accounts of a metal-barrel cannon in the Islamic world begin in 1365. One account names the Jin as the Song's opponents at De'an in 1132; another names the besiegers as rebels led by Li Heng, during the Jin invasion of Hubei and Shaanxi. At Constantinople the Ottoman cannon are given 500-kilogram balls fired over 1.5 kilometres, and Orban's bombard a 600-pound (270 kg) stone ball hurled over a mile. The shipwrecked Ottoman admiral Seydi Ali Reis is credited with bringing India the earliest type of matchlock, used by the Ottomans at Diu in 1531; he was made commander of the Ottoman Indian Ocean fleet late in 1552 and, sailing from Basra in 1554, met the Portuguese and was driven by a storm to Gujarat.""",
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
               {"id": "d", "side": "ott", "kind": "army", "label": "Ottoman guns at Diu"},
               {"id": "p", "side": "pt", "kind": "fleet", "label": "Junk with two Portuguese"}],
        features=features,
    )
