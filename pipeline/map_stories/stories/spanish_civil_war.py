"""Spanish Civil War, 1936-1939 - map story builder (schema 3, war).
Sources: the Wikipedia articles Spanish Civil War, Siege of Madrid, Battle of the Ebro and the linked battle articles,
read through `brief` and `research`.
Anchors: battle sites from their own P625; towns from well-known coordinates; reconstructed: army routes between
named towns and the zone hulls (the frontline at each step is schematic)."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

TETOUAN = (-5.37, 35.57)
STRAIT = (-5.60, 36.00)
SEVILLE = (-5.98, 37.39)
MERIDA = (-6.34, 38.92)
BADAJOZ = (-6.97, 38.88)
TALAVERA = (-4.83, 39.96)
TOLEDO = (-4.02, 39.86)
MADRID = (-3.69, 40.42)
MADRID_W = (-3.80, 40.42)
BURGOS = (-3.70, 42.34)
PAMPLONA = (-1.64, 42.82)
IRUN = (-1.78, 43.33)
SANSEB = (-1.98, 43.32)
GUERNICA = (-2.667, 43.317)
BILBAO = (-2.93, 43.26)
SANTANDER = (-3.80, 43.46)
GIJON = (-5.66, 43.54)
OVIEDO = (-5.85, 43.36)
MALAGA = (-4.42, 36.72)
CADIZ = (-6.29, 36.53)
VALLADOLID = (-4.72, 41.65)
SALAMANCA = (-5.66, 40.97)
FERROL = (-8.24, 43.49)
ZARAGOZA = (-0.88, 41.65)
TERUEL = (-1.11, 40.34)
VINAROS = (0.47, 40.47)
GANDESA = (0.44, 41.05)
LLEIDA = (0.62, 41.62)
TARRAGONA = (1.25, 41.12)
BARCELONA = (2.17, 41.39)
GIRONA = (2.82, 41.98)
PERTHUS = (2.87, 42.43)
VALENCIA = (-0.38, 39.47)
ALICANTE = (-0.48, 38.35)
GUADALAJARA = (-3.167, 40.633)
JARAMA = (-3.504, 40.218)
BRUNETE = (-3.983, 40.40)
ALCAZAR = (-4.0206, 39.8582)
LUGO = (-7.56, 43.01)
OURENSE = (-7.86, 42.34)
VIGO = (-8.72, 42.24)
PONFERRADA = (-6.60, 42.55)
LEON = (-5.57, 42.60)
VITORIA = (-2.67, 42.85)
JAEN = (-3.79, 37.77)
ALMERIA = (-2.46, 36.84)
CARTAGENA = (-0.98, 37.60)
MORA = (0.64, 41.09)
MEQUINENZA = (0.30, 41.37)
HUESCA = (-0.41, 42.14)
# Hull anchors kept inside Spain so the shading stops at the frontier (Irun, Badajoz and Le Perthus sit on it).
IRUN_IN = (-1.80, 43.31)
BADAJOZ_E = (-6.75, 38.88)
FIGUERES = (2.96, 42.27)

# Nationalist zones. The source: the Republic kept most of Asturias, Cantabria and part of the Basque
# Country in July 1936, so the northern zone is Galicia plus Leon-Old Castile-Navarre, kept off the coast
# until each part falls (Gipuzkoa Sept 1936, Biscay June 1937, the rest by October 1937).
N_GALICIA = hull(FERROL, LUGO, PONFERRADA, OURENSE, VIGO, km=25)
N_CASTILE = hull(PONFERRADA, LEON, BURGOS, VITORIA, PAMPLONA, ZARAGOZA, SALAMANCA, VALLADOLID, km=25)
N_1936 = merge_rings(N_GALICIA, N_CASTILE)
N_GIPUZKOA = merge_rings(N_1936, hull(PAMPLONA, IRUN_IN, SANSEB, km=5))
N_BISCAY = merge_rings(N_GIPUZKOA, hull(SANSEB, GUERNICA, BILBAO, VITORIA, km=15))
N_ALL = merge_rings(N_BISCAY, hull(FERROL, VALLADOLID, SALAMANCA, ZARAGOZA, PAMPLONA, BILBAO, SANTANDER, GIJON, km=25))
S_TOLEDO = hull(SEVILLE, CADIZ, BADAJOZ_E, TALAVERA, TOLEDO, km=25)
S_MALAGA = merge_rings(S_TOLEDO, hull(SEVILLE, CADIZ, MALAGA, km=25))
# Aragon, April 1938: up to the Segre at Lleida and the west bank of the lower Ebro (Gandesa), out to the sea at Vinaros.
E_ARAGON = merge_rings(hull(ZARAGOZA, TERUEL, VINAROS, GANDESA, MEQUINENZA, km=12),
                       hull(ZARAGOZA, HUESCA, LLEIDA, MEQUINENZA, km=12))

REP = ("Second Spanish Republic", "Q178038")
MOR = ("Spanish protectorate in Morocco", "Q457242")
AFR = ("Army of Africa", "Q2862878")
CON = ("Condor Legion", "Q153324")
CTV = ("Corpo Truppe Volontarie", "Q798836")
FRANCO = ("Francisco Franco", "Q29179")
MOLA = ("Emilio Mola", "Q352918")
QUEIPO = ("Gonzalo Queipo de Llano", "Q554322")

L_AFR1 = [TETOUAN, STRAIT, SEVILLE]
L_AFR2 = [SEVILLE, MERIDA, TALAVERA, TOLEDO]
L_AFR3 = [TOLEDO, MADRID_W]
L_N1 = [PAMPLONA, (-1.9, 43.0), IRUN, SANSEB]
L_N2 = [SANSEB, GUERNICA, BILBAO]
L_N3 = [BILBAO, SANTANDER, GIJON]
L_E1 = [TERUEL, (-0.2, 40.6), VINAROS]
L_E2 = [VINAROS, (0.3, 40.8), GANDESA]
L_E3 = [GANDESA, TARRAGONA, BARCELONA, GIRONA]

_ALL = ["tetouan", "seville", "madrid", "pamplona", "burgos", "toledo", "badajoz", "barcelona", "valencia", "bilbao",
        "santander", "gijon", "malaga", "teruel", "zaragoza", "vinaros", "tarragona", "girona", "irun", "sanseb"]


def act(st, *ids):
    for i in ids:
        st.state(i, active=True)


def build() -> dict:
    st = Story()

    st.step("coup", "The generals rise", "July 1936",
            """In Spanish Morocco the plan was discovered on 17 July and the officers rose at once, meeting little resistance. On the mainland, where Mola, the chief planner, directed the rising from Pamplona, it followed a day later. Quick action by rebels or militias often decided a town. Queipo de Llano secured Seville, and the conservative, Catholic regions of Old Castile, Leon and Galicia fell quickly. Workers armed by the government defeated the army in Madrid, Barcelona and Valencia. Spain split in two, with eleven million of its twenty-five million people under rebel control, and the Army of Africa, the army's toughest troops, still across the Strait.""",
            date=when(1936, 7, end=(1936, 7)), camera={"center": [-4.5, 39.5], "zoom": 4.9},
            entities=[ent(*REP, role="the government attacked", show=True), ent(*MOR, role="where the rising began", show=True),
                      ent(*MOLA, role="chief planner"), ent(*QUEIPO, role="took Seville"), ent(*AFR, role="the rebels' best troops")])
    act(st, "tetouan", "seville", "madrid", "pamplona", "burgos", "barcelona", "valencia")
    st.state("seville", state="captured", by="nat")
    st.state("natnorth", active=True)
    st.state("natsouth", active=True)
    st.put("africa", at=list(TETOUAN))
    st.put("north", at=list(PAMPLONA))

    st.step("airlift", "The air bridge to Seville", "July-August 1936",
            """With the Republican navy blockading Spanish Morocco, the rebels moved the Army of Africa over the Strait by air and sea, helped by German transport planes flying between Tetouan and Seville. The Seville pocket became the landing point for Franco's troops. They took Cadiz, then advanced north through Extremadura towards Madrid, beating militias that were poorly armed against professional soldiers. Sanjurjo, the figurehead of the coup, died in a plane crash on 20 July, leaving Mola commanding in the north and Franco in the south.""",
            date=when(1936, 7, end=(1936, 8)), entities=[ent(*FRANCO, role="led the southern army"), ent(*AFR, role="airlifted from Morocco")])
    act(st, "badajoz")
    st.state("airliftroute", active=True, line=chain(L_AFR1, [SEVILLE, MERIDA]))
    st.state("natsouth", area=hull(SEVILLE, CADIZ, MERIDA, BADAJOZ_E, km=25))
    st.put("africa", at=list(MERIDA), move="advance", via=[STRAIT, SEVILLE])
    conj(st)

    st.step("north", "Mola takes the Basque frontier", "July-September 1936",
            """In the north, Mola's columns under Colonel Beorlegui moved on Gipuzkoa between July and September. On 5 September the Nationalists won the battle of Irun and shut the French border to the Republic, and on 15 September San Sebastian fell to them. The capture of Gipuzkoa isolated the Republican provinces of the north, now cut off from France. The Republic itself was changing: Giral resigned on 4 September and the Socialist Largo Caballero formed a government. Ferrol, the main naval base on the Galician coast, had already fallen to the rebels on 21 July.""",
            date=when(1936, 7, end=(1936, 9)),
            entities=[ent("Battle of Irún", "Q2887997", role="closed the French frontier"), ent(*REP, role="cut off in the north", show=True)])
    act(st, "irun", "sanseb", "bilbao")
    st.state("irun", state="captured", by="nat")
    st.state("sanseb", state="captured", by="nat")
    st.state("natnorth", area=N_GIPUZKOA)
    st.state("irunsite", active=True)
    st.state("northroute", active=True, line=chain(L_N1))
    st.put("north", at=list(SANSEB), move="advance", via=[(-1.9, 43.0), IRUN])
    st.put("basque", at=list(BILBAO))
    conj(st)

    st.step("alcazar", "Relief of the Alcazar", "September-October 1936",
            """The Army of Africa, Moroccan troops and Legionaries, pushed up through Extremadura towards the capital. Franco turned aside to relieve the Alcazar of Toledo, held by Colonel Moscardo's garrison since the start of the rising. The relief came on 27 September and was hailed as a propaganda triumph, though the detour gave Madrid time to prepare its defence. On 21 September the generals meeting at Salamanca had named Franco military chief, and in the days after the relief he took the title Caudillo. On 1 October he was confirmed head of state at Burgos.""",
            date=when(1936, 9, end=(1936, 10)),
            entities=[ent("Siege of the Alcazar", "Q815108", role="relieved 27 September"), ent(*FRANCO, role="became Generalisimo and Caudillo")])
    act(st, "toledo")
    st.state("alcazarsite", active=True)
    st.state("airliftroute", line=chain(L_AFR1, L_AFR2))
    st.state("natsouth", area=S_TOLEDO)
    st.put("africa", at=list(TOLEDO), move="advance", via=[TALAVERA])
    conj(st)

    st.step("madrid", "The assault on Madrid", "November 1936",
            """In October the Nationalists launched a major offensive on Madrid, reaching the city in early November. The government left for Valencia on 6 November and the main assault began on 8 November. Militias, the Fifth Regiment and the first International Brigades, though only about 3,000 foreign volunteers fought there, held the city in fierce fighting until 23 November. Franco could not take the capital by direct assault. Madrid stayed Republican until the last days of the war, under a siege that lasted until March 1939. Troops from Galicia had already relieved Oviedo on 17 October.""",
            date=when(1936, 11, end=(1936, 11)),
            entities=[ent("Siege of Madrid", "Q685062", role="the assault repulsed"), ent(*REP, role="moved its seat to Valencia", show=True)])
    act(st, "oviedo")
    st.state("madridsite", active=True)
    st.state("airliftroute", line=chain(L_AFR1, L_AFR2, L_AFR3))
    st.put("africa", at=list(MADRID_W), move="advance")
    st.put("repmadrid", at=list(MADRID))
    conj(st)

    st.step("jarama", "Malaga, Jarama and Guadalajara", "January-March 1937",
            """Franco tried again in 1937. Malaga, poorly defended, fell on 8 February after an offensive begun in mid-January. East of Madrid, the battle of Jarama, aimed at cutting the Valencia road, cost heavily on both sides, with estimates of 6,000 to 20,000 casualties, and the Nationalists gained only a little ground. At Guadalajara in March, Italian troops of the Corpo Truppe Volontarie were beaten in what has been called the Republic's only publicised victory of the war. German advisers argued that the Nationalists should first turn to weaker fronts, which pointed them north.""",
            date=when(1937, 1, end=(1937, 3)),
            entities=[ent("Battle of Málaga", "Q2032683", role="Nationalist victory"), ent("Battle of Jarama", "Q3956", role="indecisive"),
                      ent("Battle of Guadalajara", "Q1641241", role="Republican victory"), ent(*CTV, role="Italian expeditionary corps")])
    act(st, "malaga")
    st.state("malaga", state="captured", by="nat")
    st.state("jaramasite", active=True)
    st.state("guadalajarasite", active=True)
    st.state("malagasite", active=True)
    st.put("ctv", at=[-3.05, 40.78])
    st.put("africa", at=[-3.60, 40.25], move="advance")
    st.state("natsouth", area=S_MALAGA)
    conj(st)

    st.step("guernica", "The war in the north: Guernica", "March-June 1937",
            """In March the war in the north began with Mola's offensive on Biscay. The Basques suffered most from their lack of a suitable air force, and on 26 April the German Condor Legion, with Italian aircraft, bombed Guernica. The Basque government reported 1,654 dead at the time; historians now put the toll at under 300. News of the raid swayed opinion abroad. In Catalonia the May Days saw fighting between the Republican government, with the communists, and the CNT anarchists, a quarrel Nationalist command did little to exploit. Mola was killed in an air accident on 3 June.""",
            date=when(1937, 3, end=(1937, 6)),
            entities=[ent("Bombing of Guernica", "Q170351", role="26 April 1937"), ent(*CON, role="German air unit"), ent(*MOLA, role="died 3 June")])
    act(st, "bilbao")
    st.hide("ctv")
    st.state("guernicasite", active=True)
    st.state("northroute", line=chain(L_N1, [SANSEB, GUERNICA, (-2.80, 43.28)]))
    st.put("north", at=[-2.80, 43.28], move="advance", via=[GUERNICA])
    st.put("condor", at=[-2.60, 43.30])
    conj(st)

    st.step("bilbao", "Bilbao falls", "June-July 1937",
            """Republican diversions failed to stop the drive on Bilbao: a move on Segovia from 31 May to 6 June held Franco up for only about two weeks, and an attack on Huesca on 12 June did not halt the advance. The Nationalists breached Bilbao's Iron Ring and occupied the city on 19 June, taking the rest of the Basque Country still held by the Republic. West of Madrid, the Brunete offensive of 6 to 25 July gained about 50 square kilometres at a cost of 10,000 to 25,000 Republican dead or wounded by different counts, among them many of its best troops. A later attack towards Zaragoza stalled at Belchite after about ten kilometres.""",
            date=when(1937, 6, end=(1937, 7)),
            entities=[ent("Battle of Bilbao", "Q2726112", role="Nationalist victory"), ent("Battle of Brunete", "Q2060419", role="costly Republican offensive")])
    st.state("bilbao", state="captured", by="nat")
    st.state("bilbaosite", active=True)
    st.state("brunetesite", active=True)
    st.hide("condor")
    st.state("northroute", line=chain(L_N1, L_N2))
    st.put("north", at=list(BILBAO), move="advance")
    st.put("repmadrid", at=list(BRUNETE), move="attack")
    st.state("natnorth", area=N_BISCAY)

    st.step("santander", "The north collapses", "August-November 1937",
            """From Bilbao the campaign moved west into Cantabria. In August Franco took Santander, and the Basque army's surrender was settled in the Santona Agreement. The Asturias Offensive ended with the fall of Gijon in late October, and with it the north was effectively Franco's. By the end of November his troops were closing on Valencia, so the Republican government moved its seat once more, this time to Barcelona.""",
            date=when(1937, 8, end=(1937, 11)), entities=[ent(*REP, role="moved its seat to Barcelona", show=True)])
    act(st, "santander", "gijon")
    st.state("santander", state="captured", by="nat")
    st.state("gijon", state="captured", by="nat")
    st.state("northroute", line=chain(L_N1, L_N2, L_N3))
    st.put("north", at=list(GIJON), move="advance", via=[SANTANDER])
    st.put("basque", at=list(SANTANDER), move="retreat")
    st.hide("repmadrid")
    st.state("natnorth", area=N_ALL)
    conj(st)

    st.step("teruel", "Teruel", "December 1937-February 1938",
            """The winter battle for Teruel, fought from 15 December 1937 to 22 February 1938, foreshadowed how the rest of the war would go. The Republicans opened it by attacking the Nationalist-held city and took it in January. Franco's troops struck back and had won Teruel again by 22 February, leaning heavily on German and Italian aircraft. Once the city was safe, the Nationalists turned their attention east, towards the sea.""",
            date=when(1937, 12, end=(1938, 2)), camera={"center": [-1.0, 40.5], "zoom": 6.0},
            entities=[ent("Battle of Teruel", "Q1467456", role="Nationalist victory")])
    act(st, "teruel", "zaragoza")
    st.hide("north")
    st.hide("basque")
    st.state("teruelsite", active=True)
    st.put("repeast", at=list(TERUEL))
    st.put("nateast", at=[-1.20, 40.45])

    st.step("aragon", "Splitting the Republic", "March-July 1938",
            """On 7 March the Nationalists began the Aragon Offensive. By 14 April they had driven east through to the Mediterranean, cutting the Republican zone in two, with Catalonia on one side and Valencia and the centre on the other. In May the Republican government tried to sue for peace, but Franco insisted on unconditional surrender. In July the Nationalists pushed south along the coast towards Valencia but were halted in heavy fighting at the XYZ Line, a belt of fortifications defending the city.""",
            date=when(1938, 3, end=(1938, 7)), camera={"center": [-0.5, 40.5], "zoom": 6.0},
            entities=[ent("Aragon Offensive", "Q625218", role="reached the sea")])
    act(st, "vinaros", "valencia")
    st.state("eastroute", active=True, line=chain(L_E1))
    st.state("natgain", active=True, area=E_ARAGON)
    st.put("nateast", at=list(VINAROS), move="advance", via=[(-0.2, 40.6)])
    st.put("repeast", at=list(VALENCIA), move="retreat", via=[(-0.9, 39.9)])
    conj(st)

    st.step("ebro", "The Battle of the Ebro", "July-November 1938",
            """The Republic then launched an all-out campaign to reconnect its two halves. On the night of 24-25 July its troops crossed the Ebro between Fayon and Benifallet and reached the outskirts of Gandesa, but failed to take the town. The scale of the attack forced Franco to take personal command, and six Nationalist counter-offensives wore the attackers down. The Munich Agreement, ending hope of an alliance with the western powers, is said to have broken Republican morale. On 16 November the last Republican troops recrossed the river, and eight days before the new year Franco sent massive forces into Catalonia.""",
            date=when(1938, 7, end=(1938, 11)), camera={"center": [0.4, 41.0], "zoom": 6.4},
            entities=[ent("Battle of the Ebro", "Q1280119", role="Republican offensive defeated")])
    act(st, "tarragona")
    st.state("ebrosite", active=True)
    st.state("eastroute", line=chain(L_E1, L_E2))
    st.put("repebro", start=[0.80, 41.15], at=[0.52, 41.08], move="attack", via=[MORA])
    st.put("nateast", at=[0.30, 41.00], move="advance", via=[(0.3, 40.8)])
    conj(st)

    st.step("catalonia", "The fall of Catalonia", "December 1938-February 1939",
            """Franco's troops conquered Catalonia in a whirlwind campaign in the first two months of 1939. Tarragona fell on 15 January, Barcelona on 26 January and Girona on 2 February. Britain and France recognised the Franco regime on 27 February. Around 500,000 Republicans crossed into France in La Retirada, and were confined in internment camps such as Camp Gurs and Camp Vernet. Pablo Neruda, as Chilean consul in Paris, organised the passage of some 2,200 exiles to Chile.""",
            date=when(1938, 12, end=(1939, 2)), camera={"center": [1.2, 41.6], "zoom": 6.4},
            entities=[ent("Catalonia Offensive", "Q166495", role="Nationalist conquest")])
    act(st, "girona")
    st.hide("africa")
    st.hide("repeast")
    for c in ("tarragona", "barcelona", "girona"):
        st.state(c, state="captured", by="nat")
    st.state("eastroute", line=chain(L_E1, L_E2, L_E3))
    st.state("natgain", area=hull(ZARAGOZA, TERUEL, VINAROS, LLEIDA, TARRAGONA, BARCELONA, GIRONA, FIGUERES, km=22))
    st.put("nateast", at=list(GIRONA), move="advance", via=[(0.6, 41.2), TARRAGONA, BARCELONA])
    st.put("repebro", at=list(PERTHUS), move="retreat", via=[(0.95, 41.25), BARCELONA, GIRONA])
    st.put("exiles", at=list(PERTHUS))
    conj(st)

    st.step("end", "Madrid and the end", "March-April 1939",
            """On 5 March Colonel Casado and Julian Besteiro rose against Prime Minister Negrin and formed a National Defence Council to seek peace. Negrin left for France on 6 March, communist troops around Madrid rose against the junta, and Casado beat them, but Franco would accept nothing short of unconditional surrender. The general offensive began on 26 March. The Nationalists occupied Madrid on 28 March, controlled all of Spain by 31 March, and Franco announced victory by radio on 1 April.""",
            date=when(1939, 3, end=(1939, 4)), camera={"center": [-3.5, 39.8], "zoom": 5.4},
            entities=[ent(*FRANCO, role="announced victory 1 April"), ent("Siege of Madrid", "Q685062", role="ended 28 March 1939")])
    st.state("madrid", state="captured", by="nat")
    st.state("valencia", state="captured", by="nat")
    st.hide("nateast")
    st.hide("repebro")
    st.state("natgain", area=hull(MADRID, GUADALAJARA, JAEN, ALMERIA, CARTAGENA, ALICANTE, VALENCIA, ZARAGOZA,
                                  BARCELONA, GIRONA, FIGUERES, km=25))
    st.put("natfinal", start=[-3.60, 40.25], at=list(MADRID), move="advance")

    st.step("after", "Exile and dictatorship", "1939-1975",
            """The victors imposed harsh reprisals. Thousands of Republicans were imprisoned and at least 30,000 executed, with other estimates running from 50,000 to 200,000 depending on what is counted. Many refugees at Gurs were encouraged to go home and were handed to the Francoist authorities at Irun, and 4,427 Spaniards died in Mauthausen. Guerrillas known as the Maquis fought on into the 1950s, and in 1944 a group of Republican veterans crossed into the Val d'Aran and were defeated after ten days. Franco ruled Spain until his death in November 1975, and some scholars treat the war as lasting until 1952.""",
            date=when(1939, 4, end=(1975, 11)), camera={"center": [-2.0, 41.5], "zoom": 5.0},
            entities=[ent(*FRANCO, role="ruled until 1975")])
    st.put("exiles", at=[2.60, 42.60], move="migrate")
    st.hide("natfinal")
    st.state("natgain", area=hull(MADRID, GUADALAJARA, JAEN, ALMERIA, CARTAGENA, ALICANTE, VALENCIA, ZARAGOZA,
                                  BARCELONA, GIRONA, FIGUERES, km=25))

    features = [
        city("tetouan", TETOUAN, "Tetouan", name="Tetouan", kind="city"),
        city("seville", SEVILLE, "Seville", name="Seville", qid="Q8717"),
        city("madrid", MADRID, "Madrid", name="Madrid", qid="Q2807"),
        city("pamplona", PAMPLONA, "Pamplona", name="Pamplona"),
        city("burgos", BURGOS, "Burgos", name="Burgos"),
        city("toledo", TOLEDO, "Toledo", name="Toledo"),
        city("badajoz", BADAJOZ, "Badajoz", name="Badajoz"),
        city("barcelona", BARCELONA, "Barcelona", name="Barcelona", qid="Q1492"),
        city("valencia", VALENCIA, "Valencia", name="Valencia", qid="Q8818"),
        city("bilbao", BILBAO, "Bilbao", name="Bilbao", qid="Q8692"),
        city("santander", SANTANDER, "Santander", name="Santander"),
        city("gijon", GIJON, "Gijon", name="Gijon"),
        city("oviedo", OVIEDO, "Oviedo", name="Oviedo"),
        city("malaga", MALAGA, "Malaga", name="Malaga"),
        city("teruel", TERUEL, "Teruel", name="Teruel"),
        city("zaragoza", ZARAGOZA, "Zaragoza", name="Zaragoza"),
        city("vinaros", VINAROS, "Vinaros", name="Vinaros"),
        city("tarragona", TARRAGONA, "Tarragona", name="Tarragona"),
        city("girona", GIRONA, "Girona", name="Girona"),
        city("irun", IRUN, "Irun", name="Irun"),
        city("sanseb", SANSEB, "San Sebastian", name="San Sebastian"),
        site("irunsite", IRUN, "Battle of Irun, 1936", "Battle of Irún", "Q2887997"),
        site("alcazarsite", ALCAZAR, "Alcazar of Toledo, 1936", "Siege of the Alcazar", "Q815108"),
        site("madridsite", MADRID, "Siege of Madrid, 1936-39", "Siege of Madrid", "Q685062"),
        site("jaramasite", JARAMA, "Battle of Jarama, 1937", "Battle of Jarama", "Q3956"),
        site("guadalajarasite", GUADALAJARA, "Battle of Guadalajara, 1937", "Battle of Guadalajara", "Q1641241"),
        site("malagasite", (-4.417, 36.717), "Battle of Malaga, 1937", "Battle of Málaga", "Q2032683"),
        site("guernicasite", GUERNICA, "Bombing of Guernica, 1937", "Bombing of Guernica", "Q170351"),
        site("bilbaosite", (-2.917, 43.25), "Battle of Bilbao, 1937", "Battle of Bilbao", "Q2726112"),
        site("brunetesite", BRUNETE, "Battle of Brunete, 1937", "Battle of Brunete", "Q2060419"),
        site("teruelsite", (-1.1, 40.35), "Battle of Teruel, 1937-38", "Battle of Teruel", "Q1467456"),
        site("ebrosite", (0.475, 41.164), "Battle of the Ebro, 1938", "Battle of the Ebro", "Q1280119"),
        march("airliftroute", "Army of Africa: Tetouan to Madrid, 1936", chain(L_AFR1, L_AFR2, L_AFR3), route_kind="campaign"),
        march("northroute", "Northern campaign, 1936-37", chain(L_N1, L_N2, L_N3), route_kind="campaign"),
        march("eastroute", "Aragon, the Ebro and Catalonia, 1938-39", chain(L_E1, L_E2, L_E3), route_kind="campaign"),
        region("natnorth", "extent", "Nationalist north-west, from July 1936", N_1936, side="nat"),
        region("natsouth", "extent", "Nationalist south-west", hull(SEVILLE, CADIZ, km=30), side="nat"),
        region("natgain", "extent", "Eastern land taken, 1938-39", E_ARAGON, side="nat"),
    ]
    for f in features:
        if f.get("kind") in ("extent",) or f.get("region_kind"):
            f["conjectural"] = True
    return st.doc(
        schema=3, slug="spanish-civil-war", kind="war",
        entity={"name": "Spanish Civil War", "wikidata": "Q10859"},
        title="Spanish Civil War, 1936-1939", date_label="1936-1939", year=1936,
        period={"start": {"year": 1936, "month": 7}, "end": {"year": 1975, "month": 11}},
        camera={"center": [-4.0, 40.0], "zoom": 5.0},
        intro="""The Spanish Civil War began in July 1936 when a group of generals rose against the Popular Front government of the Second Republic. The coup failed to take the main cities, and split Spain between the Republic, backed by the Soviet Union, and the Nationalists, aided by Fascist Italy and Nazi Germany. The Nationalists, drawing on the Army of Africa, advanced from Morocco and Seville towards Madrid, failed to take it in 1936, and then turned north to take the Basque country and Asturias in 1937. In 1938 they reached the Mediterranean and held off the Ebro offensive, and in early 1939 they took Catalonia and Madrid. Franco ruled until 1975.""",
        outcome="Nationalist victory on 1 April 1939 and the dictatorship of Francisco Franco, which lasted until his death in 1975.",
        uncertainty="""Army routes between named towns (Tetouan to Madrid, the northern coast, Aragon to Catalonia) are reconstructed, as are all the unit positions, which mark where an army was operating rather than a recorded line. The Nationalist zones are rough schematic outlines, not frontlines. The war's death toll is still disputed, and figures vary widely; for Guernica they run from the 1,654 dead reported at the time to under 300 in recent studies. Some dates also differ between accounts. The Guernica raid took place on 26 April 1937, though 27 April is also recorded. San Sebastian fell on 15 September 1936 by one account and on 13 September by another. One account puts the Republican move on Segovia in July 1937; another dates the offensive 31 May to 6 June, the dates used here. One account runs the Ebro battle from 24 July to 26 November 1938, another from 25 July to 16 November. The siege of Madrid lasted until 28 March 1939, and the Nationalist assault on the city ran to early December 1936; one dating of the siege, 8-23 November 1936, covers only the span of the repulsed assault.""",
        legend=[{"swatch": "#b91c1c", "label": "Nationalist advance (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Nationalist-held land (schematic)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Republican forces", "style": "dot"}],
        sources=[{"title": "Spanish Civil War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Spanish_Civil_War", "kind": "web"},
                 {"title": "Siege of Madrid - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Madrid", "kind": "web"},
                 {"title": "Bombing of Guernica - Wikipedia", "url": "https://en.wikipedia.org/wiki/Bombing_of_Guernica", "kind": "web"},
                 {"title": "Segovia Offensive - Wikipedia", "url": "https://en.wikipedia.org/wiki/Segovia_Offensive", "kind": "web"},
                 {"title": "Battle of Bilbao - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Bilbao", "kind": "web"},
                 {"title": "Battle of Brunete - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Brunete", "kind": "web"},
                 {"title": "Battle of Teruel - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Teruel", "kind": "web"},
                 {"title": "Battle of the Ebro - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Ebro", "kind": "web"}],
        sides=[{"id": "nat", "name": "Nationalists", "color": "#b91c1c"},
               {"id": "rep", "name": "Republic", "color": "#1d4ed8", "polity": {"name": REP[0], "wikidata": REP[1]}}],
        units=[{"id": "africa", "side": "nat", "kind": "army", "label": "Army of Africa"},
               {"id": "north", "side": "nat", "kind": "army", "label": "Nationalist northern army"},
               {"id": "ctv", "side": "nat", "kind": "army", "label": "Italian CTV"},
               {"id": "condor", "side": "nat", "kind": "group", "label": "Condor Legion"},
               {"id": "nateast", "side": "nat", "kind": "army", "label": "Nationalist army in the east"},
               {"id": "natfinal", "side": "nat", "kind": "army", "label": "Nationalist armies"},
               {"id": "repmadrid", "side": "rep", "kind": "army", "label": "Madrid defenders"},
               {"id": "basque", "side": "rep", "kind": "army", "label": "Basque army"},
               {"id": "repeast", "side": "rep", "kind": "army", "label": "Republican army in the east"},
               {"id": "repebro", "side": "rep", "kind": "army", "label": "Army of the Ebro"},
               {"id": "exiles", "side": "rep", "kind": "group", "label": "Republican refugees"}],
        features=features,
    )
