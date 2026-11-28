"""The Aztecs, 1325-1521 — map story builder (schema 3, expansion).
Sources: Wikipedia 'Aztecs' and 'Spanish conquest of the Aztec Empire', read through brief and research.
Anchors: towns from OSM/Wikidata P625 (places tool); Tlacopan, Culhuacan, Xoconochco and the Tarascan front are approximate.
Reconstructed: every march line, the growth regions, the Spanish routes (mainstream reconstruction)."""
from pipeline.map_stories.geo import buffer_ring, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

TENO = (-99.131, 19.435)
TEXCOCO = (-98.897, 19.529)
TLACOPAN = (-99.188, 19.459)
AZCAP = (-99.184, 19.484)
CHAPUL = (-99.177, 19.421)
CULHUA = (-99.108, 19.335)
XOCHI = (-99.105, 19.263)
CUITLA = (-99.005, 19.270)
MIXQ = (-98.965, 19.225)
CHALCO = (-98.896, 19.261)
CUERNA = (-99.234, 18.919)
TLAXC = (-98.239, 19.317)
CHOLULA = (-98.311, 19.068)
HUEXO = (-98.407, 19.159)
COIX = (-97.323, 17.724)
OAXACA = (-96.725, 17.060)
IZUCAR = (-98.466, 18.602)
TEHUAC = (-97.390, 18.460)
TEHUA = (-95.249, 16.316)
TAPACH = (-92.30, 14.91)
TAJIM = (-100.556, 19.692)
METZ = (-98.763, 20.596)
TUXPAN = (-97.400, 20.955)
CEMPO = (-96.383, 19.416)
COTAX = (-96.397, 18.834)
COSAMA = (-95.797, 18.364)
VERA = (-96.138, 19.200)
ORIZ = (-97.111, 18.859)
TOLUCA = (-99.657, 19.293)
JILOT = (-99.537, 19.953)
TELOL = (-99.92, 18.387)
PASO = (-98.647, 19.086)
AMECA = (-98.766, 19.125)
IZTAPA = (-99.093, 19.359)
CUAUTI = (-99.169, 19.673)
ZITLAL = (-99.145, 19.811)
ZUMPA = (-99.101, 19.797)
WSHORE = (-99.178, 19.790)  # west of Lake Zumpango, between Cuautitlan and Zitlaltepec
NSHORE = (-99.122, 19.816)  # north shore of Lake Zumpango, between Zitlaltepec and Zumpango
OTUMBA = (-98.758, 19.699)
TLATEL = (-99.1375, 19.451)

AZT = ("Aztec Empire", "Q2608489")
SPA = ("Spanish Empire", "Q80702")

# The empire was discontinuous, so its reach is drawn as separate hulls round the named conquests:
# the valley core, the Mixtec-Oaxaca south, the Gulf coast (Huaxtec north to Cosamalopan), and later Xoconochco.
# Tlaxcala, Huexotzinco, Cholula and Metztitlan stay outside every ring.
GULF = hull(TUXPAN, CEMPO, COTAX, COSAMA, ORIZ, km=30)


def build() -> dict:
    st = Story()

    st.step("found", "An island in the lake", "1325", """The Mexica came late to the Valley of Mexico. Their own tradition says their god Huitzilopochtli told them to split from other migrants, and that after the Tepanecs of Azcapotzalco drove them from Chapultepec, the ruler of Culhuacan let them settle the barrens of Tizapan in 1299. Expelled again, they were shown, the legend says, an eagle perched on a prickly pear cactus, and they founded Tenochtitlan on a small swampy island in Lake Texcoco. The year of foundation is usually given as 1325, though the legend itself says 1323. The city began on unpromising islets, among far more powerful neighbours: Culhuacan to the south and Azcapotzalco to the west.""",
            date=when(1325), camera={"center": [-99.05, 19.4], "zoom": 8.6},
            entities=[ent("Tenochtitlan", "Q13695", role="founded on an islet in Lake Texcoco"), ent("Mexica", "Q3307681", role="settlers"), ent("Valley of Mexico", "Q50647", role="setting")])
    st.state("route", active=True, line=chain([CHAPUL, CULHUA, TENO]))
    st.state("tenochtitlan", active=True, state="founded")
    st.state("azcap", active=True)
    st.put("mexica", start=list(CHAPUL), at=list(TENO), move="migrate", via=[CULHUA])
    conj(st)

    st.step("tribute", "Tributary of Azcapotzalco", "1376-1426", """For about fifty years the Mexica served the Tepanec lords of Azcapotzalco. In 1376 they elected Acamapichtli as their first huey tlatoani, founding a royal line. They supplied warriors for Tepanec conquests and received part of the tribute taken from the conquered cities, and Tenochtitlan's standing and economy gradually grew. Under Tezozomoc, Azcapotzalco became a major regional power, and the second Mexica ruler, Huitzilihhuitl, was married to Tezozomoc's daughter, keeping Tenochtitlan close to its overlord.""",
            date=when(1376, end=(1426, 12)), camera={"center": [-99.1, 19.4], "zoom": 9.2},
            entities=[ent("Tepanec", "Q1537180", role="overlords at Azcapotzalco"), ent("Tenochtitlan", "Q13695", role="tributary city")])
    st.state("tepanec", active=True, state="held", area=hull(AZCAP, TLACOPAN, TENO, km=14))
    st.put("mexica", start=list(TENO), at=list(AZCAP))
    st.state("route", line=chain([CHAPUL, CULHUA, TENO]))

    st.step("triple", "The Triple Alliance destroys Azcapotzalco", "1428", """After Tezozomoc died in 1426 his sons fought over the succession, and the Mexica tlatoani Chimalpopoca died, probably killed by Maxtla. The new tlatoani, Itzcoatl, turned on Azcapotzalco. He allied with Nezahualcoyotl, son of the Texcoco ruler killed in 1418, and with Maxtla's brother at Tlacopan. The three cities besieged Azcapotzalco and destroyed it in 1428. The alliance of Tenochtitlan, Texcoco and Tlacopan became the base of the Aztec empire, and Tenochtitlan was now the leading city of the valley.""",
            date=when(1428), camera={"center": [-99.05, 19.42], "zoom": 9.4},
            entities=[ent("Texcoco", "Q2047652", role="ally, under Nezahualcoyotl"), ent("Tlacopan", "Q1140671", role="ally"), ent("Tenochtitlan", "Q13695", role="Itzcoatl's city"), ent(*AZT, role="the alliance's later empire", show=True)])
    st.state("tepanec", state="destroyed")
    st.state("texcoco", active=True)
    st.state("tlacopan", active=True)
    st.state("azcap", state="destroyed")
    st.put("mexica", start=list(AZCAP), at=list(AZCAP))
    st.put("mexica", at=list(TLACOPAN))
    st.state("dominion", active=True, area=hull(TENO, TEXCOCO, TLACOPAN, AZCAP, km=15))

    st.step("lake", "The southern lake and Morelos", "1428-1440", """Itzcoatl first secured a power base for Tenochtitlan. He conquered the city-states of the southern lake, Culhuacan, Xochimilco, Cuitlahuac and Mizquic, whose economies rested on highly productive chinampa farming: beds of rich soil built out into the shallow waters of Lake Xochimilco. He then made further conquests in the valley of Morelos, across the mountains to the south, and subjected the city-state of Cuauhnahuac, today Cuernavaca.""",
            date=when(1428, end=(1440, 12)), camera={"center": [-99.1, 19.1], "zoom": 8.6},
            entities=[ent("Cuernavaca", "Q204245", role="Cuauhnahuac, conquered"), ent("Culhuacan", "Q11680795", role="conquered"), ent(*AZT, show=True)])
    st.state("dominion", area=hull(TENO, TEXCOCO, TLACOPAN, CULHUA, XOCHI, CUITLA, MIXQ, CUERNA, km=5))
    st.state("cuernavaca", active=True, state="captured", by="aztec")
    st.state("tepanec", active=False)
    st.put("mexica", start=list(TLACOPAN), at=list(CUERNA), move="march", via=[XOCHI])
    st.state("route2", active=True, line=chain([TENO, XOCHI, CUERNA]))

    st.step("motecuzoma1", "Motecuzoma I reaches the Gulf and Oaxaca", "1440-1469", """Motecuzoma Ilhuicamina, elected in 1440, tested the valley by asking for labour on the Great Temple; only Chalco refused, and the war with it lasted into the 1450s. He retook Morelos and Guerrero, then conquered the Huaxtec country, the Mixtec region around Coixtlahuaca and much of Oaxaca, and the Veracruz towns of Cosamalopan, Ahuilizapan and Cuetlaxtlan. Tlaxcala, Cholula and Huexotzinco stayed independent and became targets of the staged skirmishes called flower wars.""",
            date=when(1440, end=(1469, 12)), camera={"center": [-97.7, 18.9], "zoom": 6.6},
            entities=[ent(*AZT, role="at war on several fronts", show=True)])
    st.state("dominion", area=merge_rings(hull(TENO, TEXCOCO, TLACOPAN, CULHUA, XOCHI, CHALCO, CUERNA, km=25),
                                          hull(COIX, OAXACA, km=35), GULF))
    st.state("tlaxcala", active=True, state="contested")
    st.state("coix", active=True, state="captured", by="aztec")
    st.put("mexica", start=list(CUERNA), at=list(COIX), move="march", via=[IZUCAR, TEHUAC])
    conj(st)
    st.state("route2", line=chain([TENO, XOCHI, CUERNA, IZUCAR, TEHUAC, COIX]))

    st.step("axayacatl", "Axayacatl: Tehuantepec, Tlatelolco and Tajimaroa", "1469-1481", """Axayacatl opened his reign with a successful campaign against the Zapotecs of the Isthmus of Tehuantepec. In 1473 he defeated Tlatelolco, the independent Mexica city on the north of the same island, and put it and its great market directly under the ruler of Tenochtitlan. He then won ground in Guerrero, the Puebla Valley, the Gulf coast and the Toluca Valley before turning on the Tarascan state of Michoacan. In 1478-1479 he was soundly beaten at Tlaximaloyan, today Tajimaroa, losing most of an army given as 32,000 men and barely escaping home. The Tarascans were never conquered by the Aztecs.""",
            date=when(1469, end=(1481, 12)), camera={"center": [-98.0, 18.4], "zoom": 5.4},
            entities=[ent("Tlatelolco", "Q796925", role="absorbed into Tenochtitlan"), ent(*AZT, show=True)])
    st.state("dominion", area=merge_rings(hull(TENO, TEXCOCO, TLACOPAN, CULHUA, XOCHI, CHALCO, CUERNA, TOLUCA, km=25),
                                          hull(COIX, OAXACA, TEHUA, km=35), GULF))
    st.state("tlatelolco", active=True, state="captured", by="aztec")
    st.state("tajim", active=True, state="held")
    st.put("mexica", start=list(COIX), at=list(TEHUA), move="march", via=[(-96.7, 17.1)])
    conj(st)
    st.state("route2", line=chain([TENO, XOCHI, CUERNA, IZUCAR, TEHUAC, COIX, (-96.7, 17.1), TEHUA]))
    st.state("route3", active=True, line=chain([TENO, TOLUCA, TAJIM]))
    st.note(offset(TAJIM, east=-6_000, north=8_000), "Defeat at Tajimaroa, 1478-79", "clash")

    st.step("tizoc", "Tizoc's weak reign", "1481-1485", """Tizoc, elected in 1481, lost his coronation campaign against the Otomi of Metztitlan and brought home only about forty captives for sacrifice. Seeing weakness, many cities rebelled, and most of his short reign went on holding what earlier rulers had won. He died suddenly in 1485, and it has been suggested that his brother and war leader Ahuitzotl poisoned him. He is remembered mainly for the carved Stone of Tizoc, which shows his conquests.""",
            date=when(1481, end=(1485, 12)), camera={"center": [-99.0, 19.6], "zoom": 7.2},
            entities=[ent(*AZT, show=True)])
    st.state("metz", active=True, state="contested")
    st.put("mexica", start=list(TEHUA), at=list(METZ), move="march", via=[TEHUAC, IZUCAR, CUERNA, TENO])
    conj(st)
    st.state("route3", line=chain([TENO, TOLUCA, TAJIM]))
    st.state("route2", line=chain([TENO, TEXCOCO, METZ]))

    st.step("ahuitzotl", "Ahuitzotl and the Great Temple", "1485-1502", """Ahuitzotl began with campaigns that quelled revolt in the Toluca Valley and took Jilotepec. In 1487 he dedicated the enlarged Great Temple; the rulers of subject cities came to watch a sacrifice of war captives, with some sources giving 80,400 over four days, though the real number was probably much smaller, if still several thousand. When Alahuiztlan and Oztoticpac in northern Guerrero rebelled, he had the people killed and resettled the towns with valley families. He also fortified Oztuma to face the Tarascans.""",
            date=when(1485, end=(1502, 12)), camera={"center": [-99.3, 19.0], "zoom": 7.4},
            entities=[ent("Templo Mayor", "Q774021", role="enlarged and rededicated in 1487"), ent(*AZT, show=True)])
    core = hull(TENO, TEXCOCO, TLACOPAN, CULHUA, XOCHI, CHALCO, CUERNA, TOLUCA, JILOT, TELOL, km=25)
    south = hull(COIX, OAXACA, TEHUA, km=35)
    st.state("dominion", area=merge_rings(core, south, GULF))
    st.state("metz", state="held")
    st.state("templo", active=True, state="peak")
    st.put("mexica", start=list(METZ), at=list(TELOL), move="march", via=[TENO, CUERNA])
    conj(st)
    st.state("route3", line=chain([TENO, CUERNA, TELOL]))

    st.step("motecuzoma2", "Motecuhzoma II and the limits of the empire", "1502-1518", """Motecuhzoma Xocoyotzin began with a campaign against the fortified city of Nopallan in Oaxaca and kept up the pace of conquest in Guerrero, Oaxaca and Puebla. Far to the south he conquered the province of Xoconochco in Chiapas, which had no direct contact with the imperial core, and he stepped up the flower wars on Tlaxcala and Huexotzinco while allying with Cholula. At its height the empire ruled mostly through local rulers who paid taxes, not through garrisons, though it kept troops in strategic frontier provinces; Tlaxcala, ringed by conquered lands, stayed an unconquered enemy.""",
            date=when(1502, end=(1518, 12)), camera={"center": [-96.5, 17.6], "zoom": 5.4},
            entities=[ent(*AZT, role="at its greatest extent", show=True)])
    st.state("dominion", area=merge_rings(core, south, GULF, buffer_ring(TAPACH, 40)))
    st.state("tlaxcala", state="contested")
    st.state("tapachula", active=True, state="captured", by="aztec")
    st.put("mexica", start=list(TELOL), at=list(TAPACH), move="march", via=[CUERNA, COIX, TEHUA])
    conj(st)
    st.state("route2", line=chain([TENO, XOCHI, CUERNA, IZUCAR, TEHUAC, COIX, (-96.7, 17.1), TEHUA, TAPACH]))

    st.step("landing", "Cortes comes to Tenochtitlan", "1519", """In 1517 Motecuhzoma heard of strange ships on the Gulf coast near Cempoala. In 1519 Hernan Cortes, sailing against the orders of the governor of Cuba, landed with a small Spanish force, won over the Totonacs of Cempoala and marched inland to Tlaxcala, where after hard fighting the old enemies of the Mexica became his allies, and on through Cholula. On 8 November 1519 Motecuhzoma received him on the causeway south of Tenochtitlan and lodged the Spaniards as guests. When Aztec troops destroyed a Spanish camp on the coast, Cortes made Motecuhzoma execute the commanders responsible, and the Spaniards now held the ruler prisoner in the palace of Axayacatl, where they lodged.""",
            date=when(1519, 2, end=(1519, 11)), camera={"center": [-97.7, 19.3], "zoom": 6.8},
            entities=[ent("Hernan Cortes", "Q7326", role="Spanish captain"), ent("Spanish conquest of the Aztec Empire", "Q828435", role="the campaign"), ent(*SPA, role="the crown Cortes claimed to serve", show=True), ent(*AZT, show=True)])
    st.hide("mexica")
    st.state("veracruz", active=True)
    st.state("cempoala", active=True)
    st.state("cholula", active=True)
    st.put("spanish", start=list(VERA), at=list(TENO), move="march", via=[CEMPO, (-97.3, 19.3), TLAXC, CHOLULA, PASO, AMECA, IZTAPA])
    conj(st)
    st.state("route4", active=True, line=chain([VERA, CEMPO, (-97.3, 19.3), TLAXC, CHOLULA, PASO, AMECA, IZTAPA, TENO]))

    st.step("uprising", "The Great Temple massacre and the retreat", "1520", """While Cortes was away on the coast, Pedro de Alvarado's men killed many Aztec nobles in a massacre at the Great Temple during a festival, and in June 1520 the city rose against the Spaniards. Motecuhzoma died in the fighting, killed either by the Spaniards as they fled or by his own people, who thought him a traitor. The Spaniards and their allies fled along the causeway to Tlacopan with heavy losses, went round Lake Zumpango, beat off an Aztec attack at Otumba and found refuge in Tlaxcala. In the city his kinsman Cuitlahuac ruled for only eighty days; he may have died of smallpox, whose first wave in 1520 is estimated to have killed 5-8 million people.""",
            date=when(1520, 6, end=(1520, 12)), camera={"center": [-98.8, 19.4], "zoom": 8.2},
            entities=[ent(*AZT, role="in revolt against the Spaniards", show=True), ent("Hernan Cortes", "Q7326", role="driven out of the city")])
    st.state("tlatelolco", state="held")
    st.state("tlaxcala", active=True, state="held")
    st.put("spanish", start=list(TENO), at=list(TLAXC), move="retreat", via=[TLACOPAN, CUAUTI, WSHORE, ZITLAL, NSHORE, ZUMPA, OTUMBA])
    conj(st)
    st.state("route5", active=True, line=chain([TENO, TLACOPAN, CUAUTI, WSHORE, ZITLAL, NSHORE, ZUMPA, OTUMBA, TLAXC]))
    st.note(offset(TENO, east=-4_000, north=5_000), "Motecuhzoma dies, June 1520", "death")

    st.step("fall", "The siege and fall of Tenochtitlan", "1520-1521", """Late in December 1520 Cortes and his Tlaxcalan allies returned to the Valley of Mexico and made Texcoco their base. One by one they took most of the cities under Aztec control, some in battle, some by diplomacy, until only Tenochtitlan and Tlatelolco held out. Cuauhtemoc, the last independent Mexica tlatoani, defended the capital fiercely, but the Aztecs were weakened by disease, the besiegers cut the causeways and ruled the lake with brigantines, and the Spaniards enlisted tens of thousands of native allies. Cuauhtemoc was captured on 13 August 1521, the start of Spanish hegemony in central Mexico. Cortes later had him executed, on the Honduras expedition in 1525.""",
            date=when(1520, 12, end=(1521, 8)), camera={"center": [-99.0, 19.45], "zoom": 9.2},
            entities=[ent("Cuauhtemoc", "Q297050", role="last tlatoani, captured 13 August 1521"), ent("Hernan Cortes", "Q7326", role="besieger"), ent(*SPA, role="victor", show=True)])
    st.state("tenochtitlan", state="destroyed")
    st.state("texcoco", state="captured", by="spanish")
    st.state("dominion", area=hull(TENO, TLATEL, km=4))
    st.put("spanish", start=list(TLAXC), at=list(TENO), move="march", via=[(-98.55, 19.45), TEXCOCO])
    conj(st)
    st.state("route5", line=chain([TENO, TLACOPAN, CUAUTI, WSHORE, ZITLAL, NSHORE, ZUMPA, OTUMBA, TLAXC]))
    st.state("route6", active=True, line=chain([TLAXC, (-98.55, 19.45), TEXCOCO, TENO]))

    features = [
        city("tenochtitlan", TENO, "Tenochtitlan", name="Tenochtitlan", qid="Q13695", kind="city"),
        city("texcoco", TEXCOCO, "Texcoco", name="Texcoco", qid="Q2047652", kind="city"),
        city("tlacopan", TLACOPAN, "Tlacopan", name="Tlacopan", qid="Q1140671", kind="city"),
        city("azcap", AZCAP, "Azcapotzalco", name="Azcapotzalco", kind="city"),
        city("tlatelolco", TLATEL, "Tlatelolco", name="Tlatelolco", qid="Q796925", kind="city"),
        city("cuernavaca", CUERNA, "Cuauhnahuac", name="Cuernavaca", qid="Q204245", kind="city"),
        city("coix", COIX, "Coixtlahuaca", name="Coixtlahuaca", kind="town"),
        city("tlaxcala", TLAXC, "Tlaxcala", name="Tlaxcala", kind="city"),
        city("cholula", CHOLULA, "Cholula", name="Cholula", kind="city"),
        city("tapachula", TAPACH, "Xoconochco", name="Xoconochco", kind="town"),
        city("metz", METZ, "Metztitlan", name="Metztitlan", kind="town"),
        city("tajim", TAJIM, "Tlaximaloyan", name="Tajimaroa", kind="town"),
        city("cempoala", CEMPO, "Cempoala", name="Cempoala", kind="town"),
        city("veracruz", VERA, "Gulf coast landing", name="Veracruz", kind="port"),
        city("templo", offset(TENO, east=0, north=1500), "Great Temple", name="Templo Mayor", qid="Q774021", kind="site"),
        region("dominion", "extent", "Lands under Triple Alliance rule", hull(TENO, TEXCOCO, TLACOPAN, km=12), side="aztec"),
        region("tepanec", "influence", "Tepanec power", hull(AZCAP, TLACOPAN, km=10)),
        march("route", "Mexica migration to the lake", chain([CHAPUL, CULHUA, TENO]), route_kind="migration"),
        march("route2", "Aztec campaign marches", chain([TENO, XOCHI, CUERNA]), route_kind="campaign"),
        march("route3", "Western campaigns", chain([TENO, TOLUCA, TAJIM]), route_kind="campaign"),
        march("route4", "Cortes' march, 1519", chain([VERA, TENO]), route_kind="campaign"),
        march("route5", "Retreat to Tlaxcala, 1520", chain([TENO, TLAXC]), route_kind="campaign"),
        march("route6", "Return to the lake, 1520-21", chain([TLAXC, TENO]), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="aztecs", kind="expansion",
        entity={"name": "Aztecs", "wikidata": "Q12542"},
        title="The Aztecs: from Tenochtitlan to the Spanish conquest, 1325-1521", date_label="1325-1521", year=1325,
        period={"start": {"year": 1325}, "end": {"year": 1521, "month": 8}},
        camera={"center": [-97.8, 18.8], "zoom": 5.6},
        intro="""The Aztecs were the civilization of central Mexico's peoples, above all Nahuatl speakers, organized in city-states; the name is often narrowed to the Mexica of Tenochtitlan. This story follows the Mexica from a swampy islet in Lake Texcoco, founded in 1325 by the usual dating, to the capital of an empire. It tells how they escaped Tepanec overlordship in 1428 with the Triple Alliance of Tenochtitlan, Texcoco and Tlacopan, how successive tlatoque carried their conquests to the Gulf of Mexico, Oaxaca and the Pacific coast while the Tarascans and Tlaxcala held out, and how Hernan Cortes, his native allies and an epidemic ended it in August 1521.""",
        outcome="Tenochtitlan fell on 13 August 1521; its ruins became Mexico City, capital of New Spain.",
        uncertainty="""The foundation date is traditionally 1325 though the legend says 1323, and the Mexica migration is known mainly from colonial-era retellings. Every march line is a reconstruction between named towns; the growth regions are hulls around conquered places, not surveyed borders, and leave gaps where the conquests are not named. Tlacopan, Culhuacan and Xoconochco sit at approximate points. The 80,400 sacrifices are probably far too high, and the 5-8 million smallpox deaths are an estimate. Who killed Motecuhzoma II is disputed, and the Spanish route and retreat follow the mainstream reconstruction.""",
        legend=[{"swatch": "#b91c1c", "label": "Aztec lands and marches (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Spanish and allied march", "style": "line"}],
        sources=[{"title": "Aztecs - Wikipedia", "url": "https://en.wikipedia.org/wiki/Aztecs", "kind": "web"},
                 {"title": "Spanish conquest of the Aztec Empire - Wikipedia", "url": "https://en.wikipedia.org/wiki/Spanish_conquest_of_the_Aztec_Empire", "kind": "web"}],
        sides=[{"id": "aztec", "name": "Mexica and Triple Alliance", "color": "#b91c1c", "polity": {"name": AZT[0], "wikidata": AZT[1]}},
               {"id": "spanish", "name": "Spaniards and allies", "color": "#1d4ed8", "polity": {"name": SPA[0], "wikidata": SPA[1]}}],
        units=[{"id": "mexica", "side": "aztec", "kind": "army", "label": "Mexica army"},
               {"id": "spanish", "side": "spanish", "kind": "army", "label": "Cortes and allies"}],
        features=features,
    )
