"""Romani people, c. 1000-2000 — map story builder (schema 3, migration).
Sources: the Wikipedia article "Romani people" (Q8060), read through `brief` and `research`.
Anchors: city points from `places` (OSM) and the brief's P625 lines; reconstructed: every route and area
(the sources give no itinerary, only dated sightings and a hypothesised path), the Iberian route via North
Africa, the movement east to Poland and Russia, the emigrant crossings.

SUPPORT:
origin: Romani people > lead; Romani people > Linguistic evidence; Romani people > Genetic evidence
ghazni: Romani people > Possible migration route; Romani people > Genetic evidence
persia-armenia: Romani people > Possible migration route; Romani people > Linguistic evidence
constantinople: Romani people > Arrival in Europe; Romani people > Athinganoi
balkans: Romani people > Arrival in Europe; Romani people > Genetic evidence
crete: Romani people > Arrival in Europe; Republic of Venice > 13th–14th century: The Crusades and the rivalry with Genoa
venetian-greece: Romani people > Arrival in Europe; Republic of Venice > 13th–14th century: The Crusades and the rivalry with Genoa; Corfu > Roman and medieval history; Nafplio > Byzantine and Frankish rule; Methoni, Messenia > First Venetian era
wallachia: Romani people > Roma enslavement; Romani people > Early modern history
iberia: Romani people > Arrival in Europe
sigismund: Romani people > Arrival in Europe; Romani people > Early modern history; Romani people > Persecution
expulsions: Romani people > Early modern history; Romani people > Persecution
sanctions: Romani people > Early modern history; Romani people > Arrival in Europe
east: Romani people > Early modern history
decrees: Romani people > Persecution; Romani people > Forced assimilation; Romani people > Early modern history
abolition: Romani people > Roma enslavement; Romani people > Early modern history
americas: Romani people > Modern history; Romani people > Diaspora; Romani people > Persecution
porajmos: Romani people > Porajmos (Romani Holocaust); Romani people > World War II; Romani Holocaust > lead; Romani Holocaust > Estimated number of victims; Romani Holocaust > Independent State of Croatia; Jasenovac concentration camp > Inmate population; Jasenovac concentration camp > Victim numbers
after-1945: Romani people > Post-1945; Romani people > Forced assimilation; Romani people > lead; Romani people > Balkans/Southeastern Europe
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
RAJASTHAN = (73.5, 27.0)          # conjectural: "what became Rajasthan"
LAHORE = (74.314, 31.566)         # places (OSM); stands for the Punjab
GHAZNI = (68.413, 33.545)         # places (OSM)
HERAT_AREA = (62.2, 34.3)         # waypoint, conjectural
KHORASAN = (57.5, 36.3)           # waypoint, conjectural
TEHRAN_AREA = (51.4, 35.7)        # waypoint, conjectural
TABRIZ = (46.298, 38.074)         # places (OSM)
YEREVAN = (44.513, 40.178)        # places (OSM)
ANATOLIA1 = (38.0, 39.6)          # waypoint, conjectural
LYCAONIA = (32.5, 37.9)           # waypoint (Lycaonia, named for the Athinganoi), conjectural
PHRYGIA = (30.3, 39.3)            # waypoint (Phrygia), conjectural
NICAEA = (30.4, 40.4)             # waypoint, conjectural
CONSTANTINOPLE = (28.976, 41.006)  # places (OSM)
EDIRNE = (26.56, 41.68)           # waypoint
SOFIA = (23.32, 42.70)            # waypoint
SKOPJE = (21.43, 42.0)            # waypoint
BELGRADE = (20.46, 44.80)         # waypoint
BUCHAREST = (26.103, 44.436)      # places (OSM)
DANUBE_BG = (25.2, 43.7)          # waypoint on the way to the Danube
HERAKLION = (25.133, 35.339)      # places (OSM) (Candia)
METHONI = (21.707, 36.823)        # places (OSM)
NAFPLIO = (22.807, 37.566)        # places (OSM)
CORFU = (19.919, 39.622)          # places (OSM)
BUDAPEST = (19.04, 47.5)          # waypoint
VIENNA = (16.37, 48.21)           # waypoint
PRAGUE = (14.42, 50.09)           # P625 Czechoslovakia (brief)
MEISSEN = (13.47, 51.16)          # approximate, conjectural
LUCERNE = (8.306, 47.052)         # places (OSM)
BASEL = (7.588, 47.558)           # places (OSM)
PARIS = (2.348, 48.854)           # places (OSM)
BARCELONA = (2.177, 41.383)       # places (OSM)
EDINBURGH = (-3.188, 55.953)      # places (OSM)
UPPSALA = (17.639, 59.859)        # places (OSM)
LISBON = (-9.137, 38.708)         # places (OSM)
SEVILLE = (-5.995, 37.389)        # places (OSM)
ISFAHAN = (51.665, 32.671)        # places (OSM)
BAGHDAD = (44.387, 33.306)        # places (OSM)
CAIRO = (31.236, 30.044)          # places (OSM)
KRAKOW = (19.937, 50.062)         # places (OSM)
MOSCOW = (37.617, 55.751)         # places (OSM)
JASENOVAC = (16.910, 45.269)      # places (OSM)
BERLIN = (13.405, 52.52)          # approximate
IASI_AREA = (27.6, 47.15)         # approximate, for Moldavia
LIVERPOOL_SEA = (-3.4, 53.55)     # conjectural start of the crossing
NEW_YORK_SEA = (-73.9, 40.35)     # sea off New York, conjectural landfall
SALVADOR_SEA = (-38.2, -13.1)     # sea off Bahia, conjectural landfall

# ── route segments ──
ORIGIN_LEG = [RAJASTHAN, LAHORE, (71.5, 32.5), GHAZNI]
IRAN_LEG = [GHAZNI, HERAT_AREA, KHORASAN, TEHRAN_AREA, (49.0, 36.3), TABRIZ, YEREVAN]
ANATOLIA_LEG = [YEREVAN, (41.3, 40.0), ANATOLIA1, LYCAONIA, PHRYGIA, NICAEA, CONSTANTINOPLE]
BALKAN_LEG = [CONSTANTINOPLE, EDIRNE, SOFIA]
GERMANY_LEG = [SOFIA, SKOPJE, BELGRADE, BUDAPEST, VIENNA, PRAGUE, MEISSEN]
WEST_LEG1 = [MEISSEN, (11.0, 49.5), LUCERNE]
WEST_LEG2 = [LUCERNE, BASEL, (4.5, 48.0), PARIS]
IBERIA_LEG = [ISFAHAN, BAGHDAD, (38.0, 33.5), (35.2, 31.8), (33.8, 30.9), CAIRO, (25.0, 31.3), (20.1, 32.0),
              (20.2, 30.76), (19.5, 30.15), (18.5, 30.3), (17.6, 30.6), (16.6, 31.0), (15.6, 31.2), (15.0, 32.2),
              (13.0, 32.7), (12.0, 32.75), (11.2, 33.0), (10.5, 33.35), (9.95, 33.85), (9.9, 34.2), (10.6, 34.8),
              (10.55, 35.75), (10.2, 36.75), (8.6, 36.4), (6.6, 36.35), (5.4, 36.15), (3.05, 36.7), (1.3, 36.2),
              (-0.6, 35.6), (-1.3, 34.9), (-4.0, 34.2), (-5.0, 34.03), (-5.8, 35.75), (-5.6, 36.02), SEVILLE]
# overland waypoints (Sinai, Ajdabiya, south of the Gulf of Sidra, Misrata, Tripoli, Gabes, Sfax, Sousse,
# Tunis, Constantine, Algiers, Oran, Tlemcen, Taza, Fez, Tangier); only the Strait of Gibraltar is water
WAL_LEG = [SOFIA, DANUBE_BG, BUCHAREST]
EAST_LEG1 = [MEISSEN, (17.0, 51.1), KRAKOW]
EAST_LEG2 = [KRAKOW, (23.7, 52.1), (30.5, 53.9), (32.0, 54.8), MOSCOW]
DEPO_LEG = [LISBON, (-9.9, 38.4), (-17.5, 31.0), (-24.0, 18.0), (-28.0, 6.0), (-30.0, -6.0), (-31.0, -13.0), SALVADOR_SEA]
AM_LEG = [LIVERPOOL_SEA, (-5.2, 53.2), (-6.6, 51.3), (-8.5, 50.4), (-40.0, 46.0), (-65.0, 41.0), NEW_YORK_SEA]

OTTOMAN = ("Ottoman Empire", "Q12560")
BYZ = ("Byzantine Empire", "Q12544")
VENICE = ("Republic of Venice", "Q4948")
GHAZNAVID = ("Ghaznavid Empire", "Q249578")
HRE = ("Holy Roman Empire", "Q12548")
WALLACHIA = ("Wallachia", "Q171393")
MOLDAVIA = ("Principality of Moldavia", "Q10957559")
PORTUGAL = ("Portuguese Empire", "Q200464")
ROMANI = ("Romani people", "Q8060")


def build() -> dict:
    st = Story()

    st.step("origin", "Northwest India", "about 1000 CE",
            """Language and genetics point the Romani ancestors to northwestern India. Linguists find Indian grammar and a large Indian vocabulary in Romani, with many military terms, and genetic work links Romani populations to northern Indian castes. Ian Hancock speculated that they came from high-caste groups such as the Jats and Rajputs, while a 2012 study named the ancestors of the scheduled caste and scheduled tribe populations of northern India, known together as the Ḍoma, as the likely ancestral population. The westward movement, possibly in waves, is now dated by historians to around 1000 CE; other dates exist (see uncertainty). One reconstruction has the ancestors emerging from what became Rajasthan and moving northwest to what became the Punjab around 250 BCE.""",
            date=when(1000), camera={"center": [70.0, 32.0], "zoom": 4.2},
            entities=[ent(*ROMANI, role="the people whose movement is traced"),
                      ent("Ian Hancock", "Q179599", role="suggested a high-caste origin"),
                      ent("Jat's", "Q1645980", role="possible ancestral group"),
                      ent("Rajputs", "Q337487", role="possible ancestral group")])
    st.state("origin-area", active=True, area=hull(RAJASTHAN, LAHORE, km=160))
    st.state("lahore", active=True)
    st.put("main", at=list(RAJASTHAN))

    st.step("ghazni", "Out of India, perhaps with the Ghaznavid wars", "1000s CE",
            """One reconstruction ties the departure to the raids of Mahmud of Ghazni: soldiers defeated in those wars may have moved west with their families into the Byzantine Empire. This setting is offered only as a possibility. The Romani population moved west into the Ghaznavid Empire and later into the Byzantine Empire; the path across the Punjab to Ghazni is a reconstruction. The Dom, who speak the related Domari language, and the Rom likely descend from two waves of migration separated by several centuries.""",
            date=when(1000, end=(1030, 12)),
            entities=[ent(*GHAZNAVID, role="state of the day", show=True),
                      ent("Mahmud of Ghazni", "Q189271", role="his raids may form the setting")])
    st.state("route", active=True, line=chain(ORIGIN_LEG))
    st.state("ghazni-c", active=True)
    st.put("main", start=list(RAJASTHAN), at=list(GHAZNI), move="migrate", via=ORIGIN_LEG[1:-1])
    conj(st)

    st.step("persia-armenia", "Through Persia and Armenia", "1000s CE (route inferred)",
            """The route west is inferred from language and ancestry, not from a record. Armenian words in Romani show the ancestors passed through Armenia, and Persian and Armenian influence both mark the language. A 2020 genome study found substantial Middle Eastern ancestry in Roma of central and eastern Europe. The reconstructed route runs across the Iranian plateau by Tabriz to Yerevan and then across Anatolia, where the Athinganoi, a sect whose identity the Roma took on in the Byzantine Empire, lived in Phrygia and Lycaonia. The dating of this stage is uncertain, because the Armenian loanwords place the passage through Armenia before the linguistic changes of the 9th century.""",
            date=when(1000, end=(1099, 12)), camera={"center": [48.0, 37.5], "zoom": 4.0},
            entities=[ent(*BYZ, role="empire entered", show=True)])
    st.state("route", line=chain(ORIGIN_LEG, IRAN_LEG, ANATOLIA_LEG))
    st.state("tabriz-c", active=True)
    st.put("main", at=list(CONSTANTINOPLE), move="migrate", via=IRAN_LEG[1:] + ANATOLIA_LEG[1:-1])
    conj(st)

    st.step("constantinople", "A first mention at Constantinople", "1068",
            """A document from 1068 describing an event in Constantinople names the "Atsingani", who probably were Roma. In the Byzantine Empire the Roma took on the identity of the Athinganoi, a sect regarded as heretics; the word is the origin of the Turkish name Ciganos and the Romanian țigani. The Roma likely reached the Balkans in the 12th century, although some records support arrival as early as the 7th, so the date of first settlement is not settled. In the reconstruction, the route enters Europe at Constantinople.""",
            date=when(1068), camera={"center": [28.0, 41.5], "zoom": 5.0},
            entities=[ent(*BYZ, role="ruled the Balkans and Anatolia", show=True)])
    st.state("constantinople-c", active=True)
    st.note(offset(CONSTANTINOPLE, east=40_000, north=-120_000), "Atsingani named, 1068", "event")

    st.step("balkans", "Into the Balkans", "12th century",
            """The Roma likely reached the Balkans, and so Europe proper, in the 12th century, during the Byzantine period. A 2012 genetic study put the arrival in the Balkans about 900 years ago, and a 2004 study placed the founding of the Romani population some 32 to 40 generations ago. The route from Constantinople through Thrace to Sofia is reconstructed. Romani carries strong Greek and South Slavic influence, and Balkan Romani an extensive Turkish one; today most Balkan Roma are Muslim in some countries and Christian, mostly Orthodox or Catholic, in others.""",
            date=when(1100, end=(1199, 12)), camera={"center": [25.0, 42.5], "zoom": 5.4},
            entities=[ent(*BYZ, show=True), ent("Balkans", "Q23522", role="region entered")])
    st.state("route", line=chain(ORIGIN_LEG, IRAN_LEG, ANATOLIA_LEG, BALKAN_LEG))
    st.state("balkans-area", active=True, area=hull(CONSTANTINOPLE, SOFIA, SKOPJE, km=120))
    st.put("main", at=list(SOFIA), move="migrate", via=BALKAN_LEG[1:-1])
    conj(st)

    st.step("crete", "Recorded on Crete", "1322",
            """In 1322 the Irish Franciscan friar Symon Semeonis, on pilgrimage to Jerusalem, met Romani migrants outside Candia, now Heraklion, on Crete. He called them the descendants of Cain. His account is the earliest surviving description of Roma in Europe by a western chronicler. In 1350 Ludolph of Saxony mentioned a people with their own language, whom he called Mandapolos, a word possibly from the Greek for prophet or fortune teller. Crete was then a Venetian possession, won in the division of the Byzantine Empire after the Fourth Crusade.""",
            date=when(1322), camera={"center": [24.5, 37.5], "zoom": 5.4},
            entities=[ent(*VENICE, role="ruled Crete", show=True)])
    st.state("heraklion", active=True)
    st.put("isl", at=list(HERAKLION))

    st.step("venetian-greece", "Venetian Greece and Corfu", "14th century",
            """In the 14th century Roma are recorded in Venetian territories, including Methoni and Nafplio in the Peloponnese and on Corfu. Around 1360, before Venice took control of Corfu in 1386, a fiefdom called the Feudum Acinganorum was set up on the island, which used mainly Romani serfs and to which the Roma of the island were subject. Methoni had been Venetian since a Venetian fleet captured it in 1206 or 1207, while Nafplio passed to Venice in 1388, when the lordship of Argos and Nauplia was sold to the Republic. The area joining these places is a reconstruction, not a measured range. By then the Byzantine Empire was in decline.""",
            date=when(1360), camera={"center": [22.0, 38.0], "zoom": 5.6},
            entities=[ent(*VENICE, role="held Methoni; gained Corfu in 1386 and Nafplio in 1388", show=True)])
    st.state("venetian-area", active=True, area=hull(METHONI, NAFPLIO, CORFU, km=60))
    for f in ("methoni", "nafplio", "corfu"):
        st.state(f, active=True)
    st.put("ven", at=list(METHONI))

    st.step("wallachia", "Wallachia and Moldavia", "1385 and later",
            """The first recorded transaction for a Romani slave in Wallachia is dated to 1385, and in the Danubian principalities legislation classified Roma as slaves. Whether they arrived free or already enslaved is unresolved: the Romanians may have taken them from the Mongols, or captured Roma may have been enslaved in battles with the Tatars. Most are thought to have crossed the Danube at the end of the 14th century, after Wallachia was founded. Slavery was already established in Moldavia, and after the Roma came it became widespread. The crossing from Sofia towards Bucharest is a reconstruction.""",
            date=when(1385), camera={"center": [25.5, 44.5], "zoom": 5.4},
            entities=[ent(*WALLACHIA, role="principality where they were enslaved", show=True),
                      ent(*MOLDAVIA, role="principality where slavery was established", show=True)])
    st.state("route-wal", active=True, line=chain(WAL_LEG))
    st.state("bucharest", active=True)
    st.put("wal", start=list(SOFIA), at=list(BUCHAREST), move="migrate", via=WAL_LEG[1:-1])
    conj(st)

    st.step("iberia", "A southern branch towards Iberia", "15th century",
            """Some Gitanos are thought to have reached the Iberian Peninsula in the 15th century not through Europe but from Persia across North Africa. The route by way of Baghdad, Egypt and the Maghreb to the Strait of Gibraltar and Seville is a guess; no waypoints are recorded. A 2020 genome study found significantly greater European ancestry in its sample of Roma from Spain and Lithuania.""",
            date=when(1400, end=(1499, 12)), camera={"center": [10.0, 34.0], "zoom": 3.6},
            entities=[ent(*OTTOMAN, role="rising power in the Balkans", show=False)])
    st.state("route-ibe", active=True, line=chain(IBERIA_LEG))
    st.state("seville", active=True)
    st.put("ibe", start=list(ISFAHAN), at=list(SEVILLE), move="migrate", via=IBERIA_LEG[1:-1])
    conj(st)

    st.step("sigismund", "Towards Germany and the West", "1416 to the 1440s",
            """As the Ottoman Empire expanded into Europe from the second half of the 14th century, Romani people fleeing the Ottoman wars began moving to western Europe in the 15th and 16th centuries, often as pilgrims in organised groups of 40 to 200. In 1417 Emperor Sigismund issued them safe conduct, yet in 1416 the Meissen region had ordered them out. By the 1440s they were recorded in Germany. The route from Sofia through the Balkans, Hungary, Austria and Bohemia to Meissen is inferred; only dated sightings are recorded.""",
            date=when(1416, end=(1449, 12)), camera={"center": [17.0, 47.5], "zoom": 4.6},
            entities=[ent(*HRE, role="issued safe conduct under Sigismund", show=True),
                      ent(*OTTOMAN, role="expanding in the Balkans", show=True),
                      ent("Ottoman Wars in Europe", "Q698985", role="drove the movement west")])
    st.state("route", line=chain(ORIGIN_LEG, IRAN_LEG, ANATOLIA_LEG, BALKAN_LEG, GERMANY_LEG))
    st.state("meissen", active=True)
    st.put("main", at=list(MEISSEN), move="migrate", via=GERMANY_LEG[1:-1])
    conj(st)

    st.step("expulsions", "Expulsions and suspicion", "1471 to 1498",
            """As the groups moved on, orders against them followed. Lucerne ordered them out in 1471, and Milan in 1493. Roma were often suspected of links with the Ottoman invasion because their appearance was seen as exotic, and the Imperial Diet at Landau and Freiburg in 1496 to 1498 declared them spies for the Ottomans. In western Europe this led to persecution, often violent, including attempts at ethnic cleansing, that persisted into the 20th century. The onward path by Lucerne and Basel to Paris is a reconstruction.""",
            date=when(1471, end=(1498, 12)), camera={"center": [11.0, 48.5], "zoom": 5.0},
            entities=[ent(*HRE, show=True)])
    st.state("route-w", active=True, line=chain(WEST_LEG1))
    st.state("lucerne", active=True)
    st.state("basel", active=True)
    st.state("orders-area", active=True, area=hull(MEISSEN, LUCERNE, BASEL, km=100))
    st.put("main", at=list(LUCERNE), move="migrate", via=WEST_LEG1[1:-1])
    conj(st)

    st.step("sanctions", "Laws, deportations and arrival in the north", "1500s",
            """In the 16th century Roma were present across western and northern Europe, including Scotland and Sweden. Expulsion orders were issued by France in 1504, Catalonia in 1512, Sweden in 1525, England in 1530 and Denmark in 1536. Switzerland ordered from 1510 that any Roma found there be executed, and England from 1554 and Denmark from 1589 made staying beyond a month a capital offence. In 1538 Portugal began deporting Roma to its colonies; Brazil has a notable Romani community descended from Sinti and Roma deported from the Portuguese Empire during the Portuguese Inquisition. The deportation route and the paths north are conjectural.""",
            date=when(1504, end=(1589, 12)), camera={"center": [-3.0, 46.0], "zoom": 3.3},
            entities=[ent(*PORTUGAL, role="deported Roma to its colonies", show=True),
                      ent("Portuguese Inquisition", "Q965842", role="period of the deportations to Brazil")])
    st.state("route-w", line=chain(WEST_LEG1, WEST_LEG2))
    st.state("paris", active=True)
    st.state("barcelona", active=True)
    st.state("lisbon", active=True)
    st.state("route-depo", active=True, line=sea_chain(DEPO_LEG))
    st.put("main", at=list(PARIS), move="migrate", via=WEST_LEG2[1:-1])
    conj(st)
    st.put("brit", at=list(EDINBURGH))
    st.put("swe", at=list(UPPSALA))
    st.put("depo", start=list(LISBON), at=list(SALVADOR_SEA), move="sail", via=DEPO_LEG[1:-1])
    conj(st)

    st.step("east", "Moving east to Poland and Russia", "17th and 18th centuries",
            """Outside Wallachia and Moldavia, Roma in Europe were subjected to ethnic cleansing, abduction of their children and forced labour. In Britain they were sometimes expelled from small communities or hanged; in France they were branded and had their heads shaved; in Moravia and Bohemia women were marked by severed ears. As a result, large groups of Roma moved east, towards Poland, which was more tolerant, and Russia, where they were treated more fairly so long as they paid taxes. This movement is not dated; the 17th and 18th centuries are an estimate. The path from the German lands by Krakow to Moscow is conjectural.""",
            date=when(1600, end=(1799, 12)), camera={"center": [24.0, 52.0], "zoom": 4.0},
            entities=[ent(*HRE, role="lands left behind", show=False)])
    st.state("route-east", active=True, line=chain(EAST_LEG1, EAST_LEG2))
    st.state("krakow", active=True)
    st.put("east", start=list(MEISSEN), at=list(MOSCOW), move="migrate", via=EAST_LEG1 + EAST_LEG2[1:-1])
    conj(st)

    st.step("decrees", "Roundup and forced settlement", "1749 to 1773",
            """On 30 July 1749 the Spanish crown carried out the Great Roundup of Gitanos: able-bodied men were interned in labour camps and families were split, and the measure was later reversed after protests. Under Maria Theresa (1740 to 1780) the Habsburg monarchy issued decrees to make the Roma settle permanently: it removed their rights to own horses and wagons in 1754, renamed them New Citizens, and banned marriages between Roma in 1773. Her successor Joseph II banned traditional Romani clothing and the Romani language on pain of flogging, and schools had to register and integrate Romani children, the first modern policy of assimilation. A Spanish edict of 1717 had already restricted them to 75 towns and districts.""",
            date=when(1749, 7, end=(1773, 12)), camera={"center": [5.0, 45.0], "zoom": 3.6},
            entities=[ent("Habsburg monarchy", "Q153136", role="issued the settlement decrees under Maria Theresa", show=True)])
    st.state("barcelona", active=True)
    st.state("seville", active=True)
    st.note(offset(SEVILLE, east=-250_000, north=-60_000), "Great Roundup, 30 July 1749", "event")

    st.step("abolition", "End of slavery in the Danubian principalities", "1840s to 1856",
            """Slavery of the Roma in Wallachia and Moldavia was gradually abolished during the 1840s and 1850s, ending in 1856. Although some Roma were kept as slaves in the principalities until 1856, the majority travelled in wagons as free nomads, as the spoked wheel on the Romani flag recalls.""",
            date=when(1840, end=(1856, 12)), camera={"center": [26.0, 45.5], "zoom": 5.4},
            entities=[ent(*WALLACHIA, show=True), ent(*MOLDAVIA, show=True)])
    st.state("principalities-area", active=True, area=hull(BUCHAREST, IASI_AREA, km=110))
    st.hide("isl")
    st.hide("ven")

    st.step("americas", "Crossing the Atlantic", "1860s to the early 1900s",
            """Larger-scale Romani emigration from Europe began in the 1860s, with Romanichal groups from Great Britain; the biggest numbers came in the early 20th century, mainly Vlax Kalderash, and many Roma settled in South America. Today the Romani population of the United States is estimated at more than one million, and 800,000 to 1 million Roma live in Brazil, most of whose ancestors immigrated in the 19th century (other figures in uncertainty). Argentina prohibited Romani immigration in 1880 and the United States in 1885. The crossing from Great Britain to North America is schematic.""",
            date=when(1860, end=(1909, 12)), camera={"center": [-30.0, 35.0], "zoom": 2.4},
            entities=[])
    st.state("route-am", active=True, line=sea_chain(AM_LEG))
    st.put("am", start=list(LIVERPOOL_SEA), at=list(NEW_YORK_SEA), move="sail", via=AM_LEG[1:-1])
    conj(st)

    st.step("porajmos", "The Porajmos", "1935 to 1945",
            """During the Second World War the Nazis perpetrated genocide against the Roma; in Romani this genocide is known as the Porajmos. In 1935 the Nuremberg laws stripped Roma living in Germany of citizenship, and they were subjected to violence and imprisonment in concentration camps; the policy was extended to areas under German occupation and implemented by other Axis countries, most notably the Independent State of Croatia, Romania and Hungary. The extermination camps began massacring Roma in 1942, and Roma were often killed on sight, especially by the Einsatzgruppen on the Eastern Front. In the Independent State of Croatia the Ustaša killed almost all the Roma, 25,000 to 27,000 according to most scholars, nearly all at Jasenovac, a camp system run by the Ustaša militia and the Croat political police. Without accurate pre-war census figures the toll cannot be assessed: historians estimate at least 250,000 Romani and Sinti killed, possibly up to 500,000, and Anton Weiss-Wendt, noting estimates of 96,000 to 500,000, puts the likely figure above 200,000 (other figures in uncertainty).""",
            date=when(1935, end=(1945, 5)), camera={"center": [17.0, 49.5], "zoom": 4.2},
            entities=[ent("Nazi Germany", "Q7318", role="its Nazi regime perpetrated the genocide"),
                      ent("World War II", "Q362", role="the war in which the genocide took place"),
                      ent("Independent State of Croatia", "Q153128", role="Axis puppet state", show=True)])
    st.state("porajmos-area", active=True, area=hull(BERLIN, PRAGUE, BUDAPEST, BUCHAREST, JASENOVAC, km=90))
    st.state("jasenovac", active=True, state="destroyed")
    for u in ("main", "wal", "ibe", "east", "brit", "swe", "depo", "am"):
        st.hide(u)

    st.step("after-1945", "After 1945", "1945 to 2000",
            """In Czechoslovakia Roma were labelled a "socially degraded stratum", and Romani women were sterilised as part of a state policy to reduce their population. An official Czech inquiry reported in December 2005 that the Communist authorities' assimilation policy had included efforts to control the Romani birth rate; the Czech Public Defender of Rights said that the problem of sterilisation carried out in Czechia with improper motivation or illegally exists, and recommended state compensation for women affected between 1973 and 1991. New cases were revealed until 2004 in both Czechia and Slovakia. After the war a large number of Muslim Roma moved to Croatia, mostly from Kosovo. Earlier, a Norwegian law of 1896 let the state remove children from their parents and place them in state institutions, and some 1,500 Romani children were taken in the 20th century. The first World Romani Congress in 1971 unanimously voted to reject all exonyms, including Gypsy. Today the most concentrated populations live in central, eastern and southern Europe and in West Asia, mainly Turkey and Iran.""",
            date=when(1945, end=(2000, 12)), camera={"center": [22.0, 46.5], "zoom": 3.8},
            entities=[ent("Czechoslovakia", "Q33946", role="state with the sterilisation policy", show=True),
                      ent("Turkey", "Q43", role="home of many Roma today")])
    st.state("today-area", active=True, area=hull(PRAGUE, KRAKOW, BUCHAREST, SOFIA, CONSTANTINOPLE, BUDAPEST, km=70))

    features = [
        region("origin-area", "extent", "Likely homeland", hull(RAJASTHAN, LAHORE, km=160), side="r"),
        city("lahore", LAHORE, "Punjab (Lahore)"),
        city("ghazni-c", GHAZNI, "Ghazni"),
        city("tabriz-c", TABRIZ, "Tabriz"),
        city("constantinople-c", CONSTANTINOPLE, "Constantinople"),
        region("balkans-area", "spread", "Roma in the Balkans, 12th century", hull(CONSTANTINOPLE, SOFIA, SKOPJE, km=120), side="r"),
        city("heraklion", HERAKLION, "Candia (Heraklion)"),
        region("venetian-area", "extent", "Places in Greece with Roma recorded, 14th century (approximate)", hull(METHONI, NAFPLIO, CORFU, km=60), side="r"),
        city("methoni", METHONI, "Methoni"),
        city("nafplio", NAFPLIO, "Nafplio"),
        city("corfu", CORFU, "Corfu"),
        city("bucharest", BUCHAREST, "Bucharest"),
        city("seville", SEVILLE, "Seville"),
        city("meissen", MEISSEN, "Meissen region", kind="city"),
        city("lucerne", LUCERNE, "Lucerne"),
        city("basel", BASEL, "Basel", name="Basel", qid="Q78"),
        region("orders-area", "affected", "German and Swiss lands with expulsion orders", hull(MEISSEN, LUCERNE, BASEL, km=100), side="r"),
        city("paris", PARIS, "Paris"),
        city("barcelona", BARCELONA, "Barcelona"),
        city("lisbon", LISBON, "Lisbon", kind="port"),
        city("krakow", KRAKOW, "Krakow"),
        region("principalities-area", "extent", "Wallachia and Moldavia (approximate)", hull(BUCHAREST, IASI_AREA, km=110), side="r"),
        region("porajmos-area", "affected", "Germany, occupied lands and Axis states (partial)", hull(BERLIN, PRAGUE, BUDAPEST, BUCHAREST, JASENOVAC, km=90), side="r"),
        site("jasenovac", JASENOVAC, "Jasenovac camp system", "Jasenovac", None),
        region("today-area", "extent", "Most concentrated Romani populations (approximate)", hull(PRAGUE, KRAKOW, BUCHAREST, SOFIA, CONSTANTINOPLE, BUDAPEST, km=70), side="r"),
        march("route", "Main route west, 1000-1440s", chain(ORIGIN_LEG, IRAN_LEG, ANATOLIA_LEG, BALKAN_LEG, GERMANY_LEG), side="r", route_kind="migration"),
        march("route-wal", "Crossing to Wallachia, late 14th century", chain(WAL_LEG), side="r", route_kind="migration"),
        march("route-ibe", "Branch via North Africa to Iberia", chain(IBERIA_LEG), side="r", route_kind="migration"),
        march("route-w", "Onward to the west, 1471-1500s", chain(WEST_LEG1, WEST_LEG2), side="r", route_kind="migration"),
        march("route-depo", "Deportations from Portugal", sea_chain(DEPO_LEG), side="r", route_kind="voyage"),
        march("route-east", "Movement east, 17th-18th centuries", chain(EAST_LEG1, EAST_LEG2), side="r", route_kind="migration"),
        march("route-am", "Emigration to the Americas", sea_chain(AM_LEG), side="r", route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="romani-people", kind="migration",
        entity={"name": "Romani", "wikidata": "Q13201"},
        title="Romani people", date_label="c. 1000-2000", year=1000,
        period={"start": {"year": 1000}, "end": {"year": 2000}},
        camera={"center": [40.0, 40.0], "zoom": 3.0},
        intro="""The Romani are an Indo-Aryan people whose language and genes point to northwestern India. Their westward movement, possibly in waves, is dated by historians to around 1000 CE; they appear in Byzantine and Balkan records between the 11th and 14th centuries and in the west from the 15th. From there groups spread through Europe, moved east to Poland and Russia, were enslaved in the Danubian principalities, were expelled, deported or forced to settle in many states, and from the 19th century migrated to the Americas. This story follows that spread, then the genocide of the Second World War and later state policies, to 2000. Every route is a reconstruction from sparse evidence.""",
        outcome="By 2000 Roma lived across Europe and West Asia and in the Americas, most densely in central, eastern and southern Europe.",
        uncertainty="""The departure date is disputed: historians now place it around 1000 CE; another dating gives around 500 CE; the morphology of Romani suggests the proto-Roma left the subcontinent no earlier than the late second half of the first millennium; a 2012 genetic study has them leaving about 1,500 years ago and reaching the Balkans about 900 years ago. Armenian loanwords put the passage through Armenia before the linguistic changes of the 9th century. Arrival in the Balkans was likely in the 12th century, though some records support the 7th; another puts arrival in Europe around the 13th to 14th century. Whether the Roma reached Wallachia and Moldavia free or enslaved is unresolved. The Iberian branch, the undated eastern movement and the crossings are conjectural. Figures for the Americas differ: an estimated 1 million Roma in the United States and 800,000 in Brazil, most of whose ancestors emigrated in the 19th century from Eastern Europe; or more than one million and 800,000 to 1 million, Brazilian Roma descending mostly from German and Italian Sinti and from Roma and Calon people. Lower Holocaust estimates omit Roma killed in other Axis countries; Ian Hancock controversially argued for up to 1.5 million, which Karola Fings calls untenable. At Jasenovac the US Holocaust Memorial Museum estimates 15,000 to 20,000 Roma murdered; the camp memorial names 16,173 Romani victims. One account gives Croatia's Romani population as 25,000; another has about 25,000 killed and 26,000 deported.""",
        legend=[{"swatch": "#b45309", "label": "Route (reconstructed)", "style": "line"},
                {"swatch": "#fbbf24", "label": "Area (reconstructed)", "style": "fill"}],
        sources=[{"title": "Romani people - Wikipedia", "url": "https://en.wikipedia.org/wiki/Romani_people", "kind": "web"},
                 {"title": "Romani Holocaust - Wikipedia", "url": "https://en.wikipedia.org/wiki/Romani_Holocaust", "kind": "web"},
                 {"title": "Jasenovac concentration camp - Wikipedia", "url": "https://en.wikipedia.org/wiki/Jasenovac_concentration_camp", "kind": "web"},
                 {"title": "Corfu - Wikipedia", "url": "https://en.wikipedia.org/wiki/Corfu", "kind": "web"},
                 {"title": "Nafplio - Wikipedia", "url": "https://en.wikipedia.org/wiki/Nafplio", "kind": "web"},
                 {"title": "Methoni, Messenia - Wikipedia", "url": "https://en.wikipedia.org/wiki/Methoni,_Messenia", "kind": "web"}],
        sides=[{"id": "r", "name": "Romani groups", "color": "#b45309"}],
        units=[{"id": "main", "side": "r", "kind": "group", "label": "Main Romani movement"},
               {"id": "isl", "side": "r", "kind": "group", "label": "Roma on Crete"},
               {"id": "ven", "side": "r", "kind": "group", "label": "Roma in Venetian Greece"},
               {"id": "wal", "side": "r", "kind": "group", "label": "Roma crossing to Wallachia"},
               {"id": "ibe", "side": "r", "kind": "group", "label": "Branch to Iberia"},
               {"id": "brit", "side": "r", "kind": "group", "label": "Roma in Scotland"},
               {"id": "swe", "side": "r", "kind": "group", "label": "Roma in Sweden"},
               {"id": "depo", "side": "r", "kind": "ship", "label": "Deportees to Brazil"},
               {"id": "east", "side": "r", "kind": "group", "label": "Movement east"},
               {"id": "am", "side": "r", "kind": "ship", "label": "Emigrants to the Americas"}],
        features=features,
    )
