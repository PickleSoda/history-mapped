"""War of the Pacific, 1879-1884 — map story builder (schema 3, war).
Sources: Wikipedia, War of the Pacific, read through brief and research.
Anchors: towns from OSM/Wikidata points (places, brief); Tacna and Iquique battle points from Wikidata P625.
Reconstructed: every sea and land route, the Chilean-held regions, Miraflores, Camarones, Curayaco, Lurín and Los Ángeles positions.

SUPPORT:
antofagasta: War of the Pacific > Chilean invasion of Antofagasta; War of the Pacific > Crisis
declarations: War of the Pacific > Peruvian mediation and Bolivian declaration of war; War of the Pacific > Chilean invasion of Antofagasta
iquique: War of the Pacific > Struggle for sea control
angamos: War of the Pacific > Struggle for sea control; Battle of Angamos > lead
pisagua: War of the Pacific > Tarapacá Campaign
tarapaca: War of the Pacific > Tarapacá Campaign
tacna: War of the Pacific > Lynch's Expedition; War of the Pacific > Campaign of Tacna and Arica; War of the Pacific > Domestic policies until the fall of Iquique; Battle of Tacna > lead
lackawanna: War of the Pacific > Lackawanna Conference; War of the Pacific > Campaign of Lima
landings: War of the Pacific > Campaign of Lima
lima: War of the Pacific > Campaign of Lima; Battle of Miraflores > lead
sierra: War of the Pacific > War in the Peruvian Sierra; War of the Pacific > Letelier's expedition; War of the Pacific > 1882 Sierra Campaign; War of the Pacific > 1883 Sierra Campaign
peace: War of the Pacific > Last days; War of the Pacific > Peace; War of the Pacific > Struggle for sea control; Treaty of Ancón > lead; Treaty of Valparaiso > lead
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

VALPARAISO = (-71.62, -33.046)
ANTOFAGASTA = (-70.398, -23.646)
MEJILLONES = (-70.448, -23.1)
COBIJA = (-70.266, -22.552)
TOCOPILLA = (-70.196, -22.089)
CALAMA = (-68.927, -22.462)
IQUIQUE = (-70.152, -20.214)
PISAGUA = (-70.213, -19.597)
TARAPACA = (-69.511, -19.924)
CAMARONES = (-70.17, -19.19)  # conjectural
ARICA = (-70.321, -18.478)
TACNA = (-70.251, -18.014)
TACNA_BATTLE = (-70.294, -18.0)
ILO = (-71.345, -17.646)
AREQUIPA = (-71.537, -16.399)
PISCO = (-76.203, -13.71)
LURIN = (-76.88, -12.27)  # conjectural landing area
CURAYACO = (-76.79, -12.46)  # conjectural: slightly north of Chilca
CALLAO = (-77.14, -12.052)
LIMA = (-77.0375, -12.06)
CHORRILLOS = (-77.021, -12.171)
MIRAFLORES = (-77.03, -12.12)  # conjectural
CONCEPCION = (-75.319, -11.91)
AYACUCHO = (-74.226, -13.16)
HUAMACHUCO = (-78.049, -7.815)
ANCON = (-77.112, -11.697)  # conjectural
ANGAMOS = (-70.511, -23.029)
IQUIQUE_BATTLE = (-70.156, -20.202)

CHILE = ("Chile", "Q298")
PERU = ("Peru", "Q419")
BOLIVIA = ("Bolivia", "Q750")

SEA_VALP = [VALPARAISO, (-72.2, -30.0), (-71.8, -26.0), (-70.75, -23.65)]
SEA_NORTH = [(-70.6, -23.5), (-70.55, -22.0), (-70.4, -20.2)]
SEA_PIS = [(-70.5, -20.3), (-70.45, -19.6)]
SEA_ILO = [(-70.45, -19.6), (-70.8, -18.4), (-71.5, -17.7)]
SEA_PISCO = [(-71.5, -17.7), (-73.0, -17.6), (-74.5, -16.7), (-76.0, -15.4), (-76.9, -14.2), (-76.7, -13.65)]
SEA_LIMA = [(-76.7, -13.65), (-77.3, -12.6), (-77.4, -12.2)]
LAND_TACNA = [ILO, (-70.9, -17.6), TACNA_BATTLE]


def build() -> dict:
    st = Story()
    PE = ent(*PERU, role="ally of Bolivia, then main opponent", show=True)
    CH = ent(*CHILE, role="occupied, invaded and annexed", show=True)
    BO = ent(*BOLIVIA, role="lost its coast", show=True)

    st.step("antofagasta", "Chile seizes Antofagasta", "February 1879",
            """After Bolivia raised a tax on a Chilean-owned nitrate and railway company in 1878, then cancelled its licence on 6 February 1879 and seized its property, Santiago decided to occupy the coast south of 23 degrees south. On the day the property was to be auctioned, 200 Chilean soldiers came ashore at Antofagasta and took it without resistance. Chile's account held that the 1874 boundary treaty barred the increase; Bolivia treated the matter as one for its own courts. The population of the port was overwhelmingly Chilean.""",
            date=when(1879, 2), camera={"center": [-71.0, -26.5], "zoom": 4.6},
            entities=[CH, BO, ent("Hilarión Daza", "Q492024", role="President of Bolivia"),
                      ent("Aníbal Pinto", "Q1324", role="President of Chile"),
                      ent("Antofagasta", "Q3612", role="port seized")])
    st.state("antofagasta", active=True, state="captured", by="chile")
    st.state("route-sea", active=True, line=chain(SEA_VALP))
    st.put("chile-fleet", start=list(VALPARAISO), at=list(SEA_VALP[-1]), move="sail", via=SEA_VALP[1:-1])
    conj(st)
    st.put("chile-army", start=list(VALPARAISO), at=list(ANTOFAGASTA), move="landing", via=SEA_VALP[1:])
    conj(st)
    st.state("litoral", active=True, state="contested", area=hull(ANTOFAGASTA, MEJILLONES, offset(ANTOFAGASTA, east=40_000, north=40_000), km=12))

    st.step("declarations", "Declarations and the first fight", "March–April 1879",
            """Peru sent a mediator to Santiago, but Bolivia, on 14 March, announced that a state of war existed and called on Peru to honour the secret treaty of alliance. On 21 March Chile occupied Cobija, and then Calama, Tocopilla and other hamlets; on 23 March, on the way to Calama, 554 Chilean troops and cavalry beat 135 Bolivian soldiers and civilians at the Topáter ford, the first battle of the war. Pressed by Santiago, the Peruvian envoy confirmed the alliance, and Chile declared war on 5 April; Peru answered the next day, when President Prado declared the casus foederis.""",
            date=when(1879, 3, end=(1879, 4)), camera={"center": [-69.8, -22.5], "zoom": 5.4},
            entities=[CH, BO, PE, ent("Domingo Santa María", "Q1323", role="later Chilean president")])
    st.state("litoral", state="captured", by="chile", area=hull(ANTOFAGASTA, COBIJA, CALAMA, TOCOPILLA, km=18))
    st.state("route-land", active=True, line=chain([ANTOFAGASTA, (-69.7, -23.0), CALAMA]))
    st.state("cobija", active=True, state="captured", by="chile")
    st.state("calama", active=True, state="captured", by="chile")
    st.put("chile-army", at=list(CALAMA), move="march", via=[(-69.7, -23.0)])
    conj(st)
    st.put("bolivia-army", start=list(CALAMA), at=list(CALAMA), state="routed")
    st.put("chile-fleet", at=list(SEA_NORTH[0]), move="sail")

    st.step("iquique", "Blockade of Iquique and the sea war", "April–May 1879",
            """The Atacama had few roads and almost no water, so naval superiority was critical from the beginning. Chile blockaded Iquique on 5 April. On 21 May the Peruvian ironclad Huáscar sank the wooden Esmeralda in the Battle of Iquique, while the ironclad Independencia, chasing the schooner Covadonga, struck a rock and was lost at Punta Gruesa. Peru broke the blockade, but the loss of the Independencia cost it much of its naval offensive power. The Huáscar then held off the Chilean navy for months.""",
            date=when(1879, 4, end=(1879, 5)), camera={"center": [-70.6, -21.0], "zoom": 6.0},
            entities=[CH, PE, ent("Battle of Iquique", "Q472672", role="Huáscar sinks the Esmeralda"),
                      ent("Battle of Punta Gruesa", "Q3378101", role="Independencia lost")])
    st.state("route-sea", line=chain(SEA_VALP, SEA_NORTH))
    st.put("chile-fleet", at=list(IQUIQUE_BATTLE), move="blockade", via=SEA_NORTH[1:])
    conj(st)
    st.put("huascar", start=[-70.3, -19.5], at=[-70.25, -20.15], move="attack", width=60)
    st.hide("bolivia-army")
    st.put("peru-army", start=list(IQUIQUE), at=list(IQUIQUE))
    st.state("iquique", active=True, state="contested")

    st.step("angamos", "The Huáscar is caught", "July–October 1879",
            """On 23 July the steamship Rímac was captured with the cavalry regiment she carried, the Chilean army's largest loss yet; the naval chief Williams resigned on 17 August and Commodore Riveros took over with a plan to run the Huáscar down. In August the Peruvian Unión raided Punta Arenas and failed to take a British ship carrying arms for Chile. On 8 October, in the Battle of Angamos off Punta Angamos, about 80 kilometres north of Antofagasta, the Chileans captured the Huáscar after hours of fighting. Peru was left with a land war; Chile could now carry troops freely.""",
            date=when(1879, 7, end=(1879, 10)), camera={"center": [-71.0, -22.2], "zoom": 5.4},
            entities=[CH, PE, ent("Juan Williams Rebolledo", "Q980586", role="resigned as navy chief"),
                      ent("Galvarino Riveros Cárdenas", "Q5552399", role="commodore who replaced him")])
    st.put("huascar", start=[-70.25, -20.15], at=[-70.62, -23.0], move="sail", via=[(-70.55, -21.5)], width=60)
    conj(st)
    st.put("chile-fleet", at=[-70.65, -22.9], move="sail", via=[(-70.5, -21.5)])
    conj(st)
    st.put("huascar", at=[-70.62, -23.0], state="captured", by="chile", width=60)
    st.state("angamos", active=True, state="contested")
    st.state("iquique", state="held")

    st.step("pisagua", "Landing at Pisagua", "2 November 1879",
            """On 2 November nine steam transports escorted by half the Chilean fleet carried 9,500 men and over 850 animals to Pisagua, some 500 kilometres north of Antofagasta. After neutralising the coastal batteries, the Chileans landed and attacked the beach defences. The allies planned a pincer, with Daza marching from Arica and Buendia from Iquique, but at Camarones Daza gave up his part and turned back to Arica. The Chileans marched on Iquique and beat the allied troops at San Francisco and Dolores on 19 November, and Iquique was taken without resistance.""",
            date=when(1879, 11, end=(1879, 11)), camera={"center": [-70.5, -20.0], "zoom": 6.4},
            entities=[CH, PE, BO, ent("Hilarión Daza", "Q492024", role="turned back at Camarones")])
    st.state("route-sea", line=chain(SEA_VALP, SEA_NORTH, SEA_PIS))
    st.put("chile-fleet", at=[-70.46, -19.6], move="sail", via=[(-70.5, -20.4)])
    conj(st)
    st.put("chile-army", start=list(CALAMA), at=list(PISAGUA), move="landing", via=[(-69.7, -23.0), ANTOFAGASTA, SEA_VALP[-1], (-70.6, -22.9), (-70.5, -21.5), (-70.5, -20.4)])
    conj(st)
    st.put("bolivia-army", start=list(ARICA), at=list(CAMARONES), move="march")
    conj(st)
    st.hide("huascar")
    st.state("pisagua", active=True, state="captured", by="chile")
    st.state("iquique", state="captured", by="chile")

    st.step("tarapaca", "Tarapacá lost", "November–December 1879",
            """The Chileans sent a detachment with cavalry and artillery at the Peruvian troops who had gathered at Tarapacá, and on 27 November the Peruvians won the battle. They could not hold the province, however, cut off from supply in Peru and Bolivia, and retreated north across harsh desert to Arica, losing many men on the way. Bruce Farcau writes that Tarapacá, with 200,000 people and nearly all of Peru's export earnings, was lost.""",
            date=when(1879, 11, end=(1879, 12)), camera={"center": [-70.0, -19.6], "zoom": 6.4},
            entities=[CH, PE, ent("Treaty of Ancón", "Q1475005", role="would formalise the cession")])
    st.put("peru-army", at=list(ARICA), move="march", via=[(-69.9, -20.1), TARAPACA, (-69.6, -19.4), (-69.9, -18.9)])
    conj(st)
    st.put("bolivia-army", at=list(ARICA), move="march")
    st.state("tarapaca", active=True, state="contested")
    st.state("tarapaca-region", active=True, state="captured", by="chile", area=hull(PISAGUA, IQUIQUE, TARAPACA, offset(TARAPACA, north=70_000), km=22))
    st.state("route-land", line=chain([ANTOFAGASTA, (-69.7, -23.0), CALAMA], [PISAGUA, (-70.05, -20.0), TARAPACA]))

    st.step("tacna", "Ilo, Tacna and Arica", "February–June 1880",
            """On 24 February about 11,000 men in 19 ships sailed from Pisagua and landed unopposed near Ilo over the next days. On 22 March 3,642 Chileans beat 1,300 Peruvians at Los Ángeles, cutting the direct supply line from Lima to Arica and Tacna. Then, after crossing 40 miles of desert, a Chilean army of 14,147 destroyed the allied force of 5,150 Bolivians and 8,500 Peruvians at Tacna on 26 May. On 7 June, after the Battle of Arica, the last Peruvian stronghold in the Tacna Department fell, and Bolivia effectively left the war.""",
            date=when(1880, 2, end=(1880, 6)), camera={"center": [-70.8, -17.9], "zoom": 6.8},
            entities=[CH, PE, BO, ent("Battle of Tacna", "Q18014904", role="26 May 1880"),
                      ent("Lizardo Montero Flores", "Q886487", role="Peruvian commander who did not contest the Ilo landing")])
    st.state("route-sea", line=chain(SEA_VALP, SEA_NORTH, SEA_PIS, SEA_ILO))
    st.state("route-land", line=chain([ANTOFAGASTA, (-69.7, -23.0), CALAMA], [PISAGUA, (-70.05, -20.0), TARAPACA], LAND_TACNA))
    st.put("chile-fleet", at=[-71.6, -17.75], move="sail", via=SEA_ILO[1:-1])
    conj(st)
    st.put("chile-army", start=list(PISAGUA), at=list(TACNA_BATTLE), move="landing", via=[(-70.8, -18.4), ILO, (-70.9, -17.62)])
    conj(st)
    st.put("peru-army", at=list(TACNA), move="march")
    st.put("peru-army", at=list(TACNA), state="destroyed")
    st.put("bolivia-army", at=list(offset(TACNA, east=8_000, north=4_000)), move="march")
    st.put("bolivia-army", at=list(offset(TACNA, east=8_000, north=4_000)), state="destroyed")
    st.state("tacna-battle", active=True, state="contested")
    st.state("arica", active=True, state="captured", by="chile")
    st.state("tacna-region", active=True, state="captured", by="chile", area=hull(ARICA, TACNA, ILO, km=20))

    st.step("lackawanna", "A failed peace conference", "October 1880",
            """On 22 October delegates of Peru, Chile and Bolivia met for five days aboard the USS Lackawanna at Arica, in a meeting arranged by the American ministers to the belligerents. Chile asked for Tarapacá and the Bolivian Atacama, a 20 million gold peso indemnity and more, and meant to keep Moquegua, Tacna and Arica until the terms were met. Peru and Bolivia would discuss peace only after a Chilean withdrawal. Nothing was agreed. Piérola kept up the Peruvian struggle, and the Chilean government, under public pressure to end the war, planned the occupation of Lima.""",
            date=when(1880, 10), camera={"center": [-70.5, -18.3], "zoom": 7.2},
            entities=[CH, PE, BO, ent("Nicolás de Piérola", "Q170057", role="ruled Peru from Lima")])
    st.state("arica", state="held")
    st.hide("peru-army")
    st.hide("bolivia-army")
    st.note(offset(ARICA, east=-12_000, north=3_000), "Lackawanna conference, 22 October", "event")

    st.step("landings", "Landings south of Lima", "November–December 1880",
            """With the army enlarged by 20,000 men to 41,000, Chile landed in stages for lack of ships. On 19 November 8,800 men and twenty cannons reached Pisco, about 320 kilometres south of Lima; a vanguard landed at Paracas, ten miles to the south, and took the port, and the rest of the troops landed on 20 November. On 15 December 14,000 men left Arica for the north. Baquedano, the Chilean commander, decided that Lynch's brigade would march from Pisco to Chilca and the other forces would re-embark at Pisco for Chilca; on 22 December the Chilean troops came ashore at Curayaco, slightly north of Chilca; the artillery was later landed at Lurín, on the southern outskirts of Lima. Baquedano had his frontal attack adopted over War Minister Vergara's flanking plan.""",
            date=when(1880, 11, end=(1880, 12)), camera={"center": [-75.5, -14.6], "zoom": 5.6},
            entities=[CH, PE])
    st.state("route-sea", line=chain(SEA_VALP, SEA_NORTH, SEA_PIS, SEA_ILO, SEA_PISCO, SEA_LIMA))
    st.state("pisco", active=True, state="captured", by="chile")
    st.put("chile-fleet", at=[-77.35, -12.35], move="sail", via=SEA_PISCO + SEA_LIMA[:-1])
    conj(st)
    st.put("chile-army", start=list(TACNA_BATTLE), at=list(CURAYACO), move="landing", via=[ARICA, (-70.6, -18.4)] + SEA_PISCO + [(-77.0, -12.7)])
    conj(st)
    st.put("peru-army", start=list(LIMA), at=list(LIMA))
    st.state("lima-region", active=True, state="captured", by="chile", area=hull(PISCO, offset(PISCO, east=40_000), offset(PISCO, east=40_000, north=40_000), km=15))

    st.step("lima", "Chorrillos and Miraflores; Lima falls", "January 1881",
            """Piérola had expected a landing north of Lima and drew two lines of defence, one from Chorrillos along the hills to Monterrico Chico, about 15 kilometres long, the second a line of redoubts at Miraflores; the Army of Lima numbered perhaps 25,000 to 32,000. Three Chilean divisions opened the assault at 5 a.m. on 13 January and had taken Morro Solar and Chorrillos by 2 p.m. On 15 January the second line was broken at Miraflores. Gonzalo Bulnes put the numbers engaged at 45,000 at Chorrillos and 25,000 at Miraflores. Two days later Chilean troops occupied Lima.""",
            date=when(1881, 1, end=(1881, 1)), camera={"center": [-77.0, -12.15], "zoom": 9.5},
            entities=[CH, PE, ent("Battle of Miraflores", "Q2889343", role="15 January 1881"),
                      ent("Lima", "Q2868", role="occupied capital")])
    st.state("lima", active=True, state="captured", by="chile")
    st.state("chorrillos", active=True, state="captured", by="chile")
    st.put("chile-army", at=list(MIRAFLORES), move="attack", via=[LURIN, (-76.95, -12.22), CHORRILLOS])
    conj(st)
    st.put("peru-army", at=list(MIRAFLORES), state="routed")

    st.step("sierra", "The war in the sierra", "1881–1883",
            """Piérola fled to the Andes and Peru did not make peace. Chilean commanders, Baquedano, Lagos and then Lynch, sat in Lima while Andrés Cáceres organised a guerrilla resistance, the Breña campaign. A first Chilean expedition of 700 men under Letelier, from February 1881, achieved little. A 5,000-man offensive that Lynch sent into the Mantaro Valley in January 1882 fought the Battle of La Concepción on 9 July, and the Chileans had to pull back with a loss of 534 soldiers: 154 in combat, 277 to disease and 103 deserters. On 6 April 1883 Lynch began a fresh offensive; the Chilean troops pursued Cáceres north-west and on 10 July won the Battle of Huamachuco, the final Peruvian defeat. Miguel Iglesias had meanwhile called for peace in the Grito de Montán.""",
            date=when(1881, 2, end=(1883, 7)), camera={"center": [-76.3, -10.8], "zoom": 6.2},
            entities=[CH, PE, ent("Andrés Avelino Cáceres", "Q334715", role="leader of the Sierra resistance"),
                      ent("Miguel Iglesias", "Q645188", role="proposed peace"),
                      ent("Francisco García Calderón", "Q2361219", role="provisional president, arrested by Chile")])
    st.state("route-land", line=chain([ANTOFAGASTA, (-69.7, -23.0), CALAMA], [PISAGUA, (-70.05, -20.0), TARAPACA], LAND_TACNA))
    st.state("route-sierra", active=True, line=chain([LIMA, (-76.0, -11.6), CONCEPCION, (-76.9, -9.9), HUAMACHUCO]))
    st.put("chile-army", start=list(MIRAFLORES), at=list(CONCEPCION), move="march", via=[(-76.4, -11.8)])
    conj(st)
    st.put("peru-army", start=list(LIMA), at=list(HUAMACHUCO), move="retreat", via=[(-76.3, -11.0), (-76.9, -9.9)])
    conj(st)
    st.put("peru-army", at=list(HUAMACHUCO), state="routed")
    st.state("concepcion", active=True, state="contested")
    st.state("huamachuco", active=True, state="contested")

    st.step("peace", "Ancón and the truce of Valparaíso", "October 1883–1884",
            """Chile and Iglesias's government signed the Treaty of Ancón on 20 October 1883, by which Peru ceded Tarapacá and Chile was to hold Tacna and Arica for ten years, until a plebiscite; the plebiscite was never held, and the 1929 Treaty of Lima left Arica to Chile and returned Tacna to Peru. At Arequipa, as the Chileans began their assault, Montero's troops mutinied and let them occupy the city on 29 October. In November 1883 a torpedo boat carried by rail to Lake Titicaca helped press Bolivia to agree. On 4 April 1884 Bolivia signed a truce at Valparaíso and accepted the military occupation of its entire coast. The last Chilean troops left Callao on 4 August 1884.""",
            date=when(1883, 10, end=(1884, 8)), camera={"center": [-74.0, -14.5], "zoom": 4.6},
            entities=[CH, PE, BO, ent("Treaty of Ancón", "Q1475005", role="signed 20 October 1883"),
                      ent("Lizardo Montero Flores", "Q886487", role="resisted at Arequipa"),
                      ent("Treaty of Valparaiso", "Q7837275", role="Bolivia–Chile truce, 4 April 1884")])
    st.put("chile-army", at=list(CALLAO), move="march", via=[(-76.0, -11.8)])
    conj(st)
    st.hide("peru-army")
    st.state("ancon", active=True)
    st.state("arequipa", active=True, state="captured", by="chile")

    features = [
        city("antofagasta", ANTOFAGASTA, "Antofagasta", name="Antofagasta", qid="Q3612", kind="port"),
        city("cobija", COBIJA, "Cobija", name="Cobija", kind="port"),
        city("calama", CALAMA, "Calama", name="Calama", kind="town"),
        city("iquique", IQUIQUE, "Iquique", name="Iquique", kind="port"),
        city("pisagua", PISAGUA, "Pisagua", name="Pisagua", kind="port"),
        city("tarapaca", TARAPACA, "Tarapacá", name="Tarapacá", kind="town"),
        city("arica", ARICA, "Arica", name="Arica", qid="Q2203", kind="port"),
        city("pisco", PISCO, "Pisco", name="Pisco", kind="port"),
        city("lima", LIMA, "Lima", name="Lima", qid="Q2868", kind="city"),
        city("chorrillos", CHORRILLOS, "Chorrillos", name="Chorrillos", kind="town"),
        city("concepcion", CONCEPCION, "La Concepción", name="La Concepción", kind="town"),
        city("huamachuco", HUAMACHUCO, "Huamachuco", name="Huamachuco", kind="town"),
        city("ancon", ANCON, "Ancón", name="Ancón", kind="town"),
        city("arequipa", AREQUIPA, "Arequipa", name="Arequipa", kind="city"),
        city("angamos", ANGAMOS, "Battle of Angamos, 8 Oct 1879", name="Battle of Angamos", kind="site"),
        site("tacna-battle", TACNA_BATTLE, "Battle of Tacna, 26 May 1880", "Battle of Tacna", "Q18014904"),
        march("route-sea", "Chilean sea route north, 1879-80", sea_chain(SEA_VALP, SEA_NORTH, SEA_PIS, SEA_ILO, SEA_PISCO, SEA_LIMA), route_kind="voyage"),
        march("route-land", "Chilean land marches in the desert", chain([ANTOFAGASTA, (-69.7, -23.0), CALAMA], [PISAGUA, (-70.05, -20.0), TARAPACA], LAND_TACNA), route_kind="campaign"),
        march("route-sierra", "Sierra campaign, 1881-83", chain([LIMA, (-76.0, -11.6), CONCEPCION, (-76.9, -9.9), HUAMACHUCO]), route_kind="campaign"),
        region("litoral", "front", "Bolivian coast occupied by Chile, 1879", hull(ANTOFAGASTA, MEJILLONES, offset(ANTOFAGASTA, east=40_000, north=40_000), km=12), side="chile"),
        region("tarapaca-region", "extent", "Tarapacá taken by Chile, 1879", hull(PISAGUA, IQUIQUE, TARAPACA, offset(TARAPACA, north=70_000), km=22), side="chile"),
        region("tacna-region", "extent", "Tacna and Arica occupied, 1880", hull(ARICA, TACNA, ILO, km=20), side="chile"),
        region("lima-region", "extent", "Pisco area occupied, 1880", hull(PISCO, offset(PISCO, east=40_000), offset(PISCO, east=40_000, north=40_000), km=15), side="chile"),
    ]
    return st.doc(
        schema=3, slug="war-of-the-pacific", kind="war",
        entity={"name": "War of the Pacific", "wikidata": "Q152004"},
        title="War of the Pacific, 1879–1884", date_label="1879–1884", year=1879,
        period={"start": {"year": 1879, "month": 2}, "end": {"year": 1884, "month": 8}},
        camera={"center": [-72.0, -19.0], "zoom": 4.2},
        intro="""The War of the Pacific pitted Chile against Bolivia and Peru, which were bound by a secret treaty of alliance. It began over a tax on a Chilean-owned nitrate and railway company in Bolivia's Atacama coast, but historians also point to a deeper rivalry for regional power and the nitrate trade. Chile took the Bolivian coast in 1879, then fought for the sea: the capture of the Huáscar at Angamos on 8 October opened the Peruvian coast to its army. Landings at Pisagua, Ilo and Pisco led to the occupation of Tarapacá, Tacna and Arica, and Lima. Peru's resistance in the sierra suffered its final defeat at Huamachuco in July 1883; the Treaty of Ancón followed that October, and Cáceres accepted it only in June 1884. The steps follow the sea and land campaigns from the Antofagasta landing to the departure of the Chilean army in 1884.""",
        outcome="Chile won. By the Treaty of Ancón (20 October 1883) Peru ceded Tarapacá and Chile was to hold Tacna and Arica for ten years; by the truce of Valparaíso (1884) Bolivia accepted Chile's occupation of its coast, and it became a landlocked country.",
        uncertainty="""All routes, both sea and land, are reconstructed from named places and dates. The Chilean-held regions are hulls around named towns, not borders. Camarones, the Curayaco and Lurín landing points, the Miraflores position and the Ancón point are approximate. The seizure of the nitrate company's property is dated 6 February 1879 in one account and 11 February in another, with the auction set for 14 February. Bolivia's declaration of war is dated 1 March 1879 in one account; another has a decree that day cutting trade and communications with Chile and the announcement of a state of war on 14 March. The loss of the Independencia is said to have cost Peru 40 percent of its naval offensive power, a figure given without a named author. The Army of Lima is put at about 25,000 to 32,000 men in one account and 25,000 to 35,000 in another. Historians disagree on the 1873 alliance: some Peruvian and Bolivian historians judge it defensive, some Chilean historians aggressive against Chile. By one account the 1884 truce of Valparaíso had Bolivia accept Chile's military occupation of its coast, with Antofagasta ceded only by the Treaty of Peace and Friendship of 1904; by another, the 1884 treaty itself forced Bolivia to give Antofagasta to Chile.""",
        legend=[{"swatch": "#b91c1c", "label": "Chilean advance (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Territory held by Chile", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Peruvian and Bolivian forces", "style": "dot"}],
        sources=[{"title": "War of the Pacific — Wikipedia", "url": "https://en.wikipedia.org/wiki/War_of_the_Pacific", "kind": "web"}],
        sides=[{"id": "chile", "name": "Chile", "color": "#b91c1c", "polity": {"name": CHILE[0], "wikidata": CHILE[1]}},
               {"id": "peru", "name": "Peru", "color": "#1d4ed8", "polity": {"name": PERU[0], "wikidata": PERU[1]}},
               {"id": "bolivia", "name": "Bolivia", "color": "#16a34a", "polity": {"name": BOLIVIA[0], "wikidata": BOLIVIA[1]}}],
        units=[{"id": "chile-fleet", "side": "chile", "kind": "fleet", "label": "Chilean fleet"},
               {"id": "chile-army", "side": "chile", "kind": "army", "label": "Chilean army"},
               {"id": "huascar", "side": "peru", "kind": "warship", "label": "Huáscar"},
               {"id": "peru-army", "side": "peru", "kind": "army", "label": "Peruvian army"},
               {"id": "bolivia-army", "side": "bolivia", "kind": "army", "label": "Bolivian forces"}],
        features=features,
    )
