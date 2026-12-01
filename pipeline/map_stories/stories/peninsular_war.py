"""Peninsular War, 1807-1814 — map story builder (schema 3, war).

Sources: the Peninsular War article (Q152499) and the articles on Bailen, Vimeiro, Corunna, Talavera, Bussaco,
Albuera, the sieges of Ciudad Rodrigo, Badajoz, Cadiz and Burgos, Salamanca, Vitoria and Toulouse, read through
`brief` and `research`.
Anchors: battle sites from their P625; towns from Wikidata/OSM-level points.
Reconstructed: every army march (waypoints are named towns and passes, not sourced tracks), the French-held strip
of June 1808, the area of northern Portugal held by Soult in 1809.

SUPPORT:
invasion-of-portugal: Peninsular War > Invasion of Portugal
occupation-of-spain: Peninsular War > Coup d'etat
madrid-uprising: Peninsular War > Coup d'etat; Peninsular War > Iberia in revolt
summer-1808: Peninsular War > Conventional warfare; Peninsular War > lead; Battle of Bailén > lead
vimeiro: Peninsular War > British intervention; Battle of Vimeiro > lead; Battle of Roliça > Background
napoleon-takes-over: Peninsular War > Napoleon's invasion of Spain
corunna: Peninsular War > Corunna campaign, 1808-1809; Battle of Corunna > lead; John Moore > Legacy
zaragoza-falls: Peninsular War > Fall of Zaragoza; Siege of Zaragoza > lead
soult-in-portugal: Peninsular War > Second Portuguese campaign
talavera: Peninsular War > Second Portuguese campaign > Talavera campaign
ocana: Peninsular War > Second Portuguese campaign > Second Madrid offensive
cadiz-and-torres-vedras: Peninsular War > Third Portuguese campaign; Peninsular War > lead; Siege of Cádiz > lead
stalemate-1811: Peninsular War > Stalemate in the west; Battle of Albuera > lead
salamanca-1812: Peninsular War > Allied campaign in Spain; Peninsular War > French autumn counterattack; Siege of Ciudad Rodrigo (1812) > lead; Siege of Badajoz (1812) > lead
vitoria-1813: Peninsular War > Defeat of King Joseph; Peninsular War > Battles of the Nivelle and the Nive
toulouse-1814: Peninsular War > 1814; Peninsular War > Battle of Toulouse; Peninsular War > Abdication of Napoleon; Peninsular War > Aftermath; Battle of Toulouse > lead
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) ──
LISBON = (-9.139, 38.722)
MADRID = (-3.703, 40.417)
ZARAGOZA = (-0.877, 41.656)
PORTO = (-8.611, 41.150)
SALAMANCA = (-5.664, 40.970)
CADIZ = (-6.289, 36.527)
BADAJOZ = (-6.970, 38.879)
CIUDAD_RODRIGO = (-6.523, 40.597)
CORUNNA_T = (-8.396, 43.362)
BAYONNE = (-1.476, 43.493)
BARCELONA = (2.173, 41.385)
VALENCIA = (-0.376, 39.470)
BURGOS = (-3.700, 42.342)
VITORIA_T = (-2.673, 42.847)
PAMPLONA = (-1.644, 42.812)
SAN_SEBASTIAN = (-1.984, 43.318)
TOLEDO = (-4.024, 39.862)
ALCANTARA = (-6.890, 39.720)
CASTELO_BRANCO = (-7.491, 39.822)
ABRANTES = (-8.198, 39.463)
SEVILLE = (-5.984, 37.389)
CORDOBA = (-4.779, 37.889)
ANDUJAR = (-4.050, 38.040)
SAHAGUN = (-5.030, 42.372)
ASTORGA = (-6.056, 42.459)
LUGO = (-7.556, 43.012)
FERROL = (-8.237, 43.484)
CHAVES = (-7.470, 41.740)
BRAGA = (-8.427, 41.551)
ORENSE = (-7.864, 42.336)
FIGUEIRA = (-8.860, 40.150)
ALMEIDA = (-6.906, 40.716)
SOBRAL = (-9.150, 39.020)
SANTAREM = (-8.686, 39.236)
VALLADOLID = (-4.724, 41.652)
GUADARRAMA = (-4.150, 40.720)
SOMOSIERRA = (-3.582, 41.133)
AVILA = (-4.700, 40.657)
ZAMORA = (-5.745, 41.503)
IRUN = (-1.790, 43.338)
ORTHEZ = (-0.770, 43.489)
TOULOUSE_T = (1.444, 43.604)
TORRES_VEDRAS_T = (-9.266, 39.101)
# battle sites (P625 from the brief)
BAILEN = (-3.8, 38.1)
VIMEIRO = (-9.316, 39.176)
CORUNNA_B = (-8.413, 43.333)
TALAVERA = (-4.833, 39.967)
BUSSACO = (-8.338, 40.344)
ALBUERA = (-6.819, 38.708)
FUENTES = (-6.817, 40.583)
SALAMANCA_B = (-5.625, 40.889)
VITORIA_B = (-2.683, 42.85)
TOULOUSE_B = (1.444, 43.604)
OCANA = (-3.500, 39.950)
BARROSA = (-6.170, 36.400)
ROLICA = (-9.190, 39.310)
DOS_MAYO = (-3.683, 40.433)
SOMOSIERRA_B = (-3.582, 41.133)
BADAJOZ_S = (-6.967, 38.879)
CR_S = (-6.523, 40.597)
BURGOS_S = (-3.7, 42.35)
CADIZ_S = (-6.302, 36.532)

FR = ("First French Empire", "Q71084")
SP = ("Kingdom of Spain", "Q3399982")
PT = ("Kingdom of Portugal", "Q45670")
UK = ("United Kingdom of Great Britain and Ireland", "Q174193")
JB = ("Spain under Joseph Bonaparte", "Q1709185")


def build() -> dict:
    st = Story()
    on = lambda *ids: [st.state(i, active=True) for i in ids]  # noqa: E731

    # 1 ── Portugal
    st.step("invasion-of-portugal", "Junot marches on Lisbon",
            "November 1807",
            """In November 1807 Napoleon sent General Junot, with Spanish cooperation, west from Alcantara
            along the Tagus valley into Portugal. The French set out on 19 November and entered Lisbon on 30
            November. The Prince Regent John had already gone: on 29 November he sailed for Brazil with his family,
            courtiers and treasure aboard an Anglo-Portuguese fleet of 15 warships and more than 20 transports, so
            chaotically that 14 carts of treasure stayed on the quay. Junot sequestered the property of those who
            had fled and imposed a 100-million-franc indemnity, and by January 1808 people who resisted the French
            exactions were being executed.""",
            date=when(1807, 11), camera={"center": [-8.5, 39.0], "zoom": 5.4},
            entities=[ent(*FR, role="invaded Portugal", show=True), ent(*PT, role="occupied; its court fled", show=True),
                      ent(*SP, role="allowed the passage", show=True),
                      ent("Invasion of Portugal", "Q3402214", role="the opening move")])
    on("alcantara", "lisbon", "r-junot", "r-court")
    st.state("r-junot", line=chain([ALCANTARA, CASTELO_BRANCO, ABRANTES, LISBON]))
    st.put("fr-junot", start=list(ALCANTARA), at=list(LISBON), move="advance", via=[CASTELO_BRANCO, ABRANTES])
    conj(st)
    st.state("r-court", line=chain([LISBON, (-9.45, 38.68), (-13.5, 37.5)]))
    st.put("pt-fleet", start=list(LISBON), at=[-13.5, 37.5], move="sail", via=[(-9.45, 38.68)])
    conj(st)

    # 2 ── Spain occupied
    st.step("occupation-of-spain", "The ally occupied", "February–May 1808",
            """Between 9 and 12 February 1808 French divisions crossed the Pyrenees and occupied Navarre and
            Catalonia, including the citadels of Pamplona and Barcelona. Joachim Murat was named the emperor's
            lieutenant on 20 February with 60,000 to 100,000 men in Spain. On 19 March the Mutiny of Aranjuez
            overthrew Godoy and forced Charles IV to abdicate for Ferdinand VII, and Murat entered Madrid on 23
            March. Napoleon summoned both kings to Bayonne, where on 5 May, under French pressure, they gave up
            their claims to him. He then had Madrid's regency council ask for his brother Joseph as king.""",
            date=when(1808, 2, end=(1808, 5)), camera={"center": [-2.5, 41.8], "zoom": 5.2},
            entities=[ent(*FR, role="occupied its ally", show=True), ent(*SP, role="its kings forced to abdicate", show=True),
                      ent("Joseph Bonaparte", "Q7726", role="named king by Napoleon"),
                      ent("Napoleon", "Q517", role="forced the abdications")])
    on("pamplona", "barcelona", "madrid", "bayonne", "r-murat")
    st.hide("fr-junot")
    st.hide("pt-fleet")
    st.state("r-court", active=False)
    st.state("r-murat", line=chain([BAYONNE, VITORIA_T, BURGOS, VALLADOLID, MADRID]))
    st.put("fr-main", start=list(BAYONNE), at=list(MADRID), move="advance", via=[VITORIA_T, BURGOS, VALLADOLID])
    conj(st)

    # 3 ── Dos de Mayo
    st.step("madrid-uprising", "Madrid rises", "2 May – June 1808",
            """On 2 May 1808 Madrid rebelled against the occupation. Murat's Imperial Guard, with its Mamluk
            cavalry, rode into the crowds, and the next day, as Goya's painting records, the French shot hundreds
            of citizens. Reprisals followed elsewhere and spontaneous fighting spread. Cartagena and Valencia
            rose on 23 May, Zaragoza and Murcia on 24 May, and Asturias expelled its French governor on 25 May
            and declared war. Within weeks every province followed, and after hearing of it Portugal rose in
            June. By 1 June more than 65,000 French troops were hurrying into Spain.""",
            date=when(1808, 5, end=(1808, 6)), camera={"center": [-3.0, 40.2], "zoom": 5.3},
            entities=[ent("Dos de Mayo uprising", "Q181146", role="the signal for revolt"),
                      ent(*SP, role="rose against the French", show=True), ent(*FR, role="held the central strip", show=True),
                      ent(*JB, role="Joseph's disputed kingdom", show=True)])
    on("dos-mayo", "zaragoza", "valencia", "front-june")
    st.state("front-june", area=hull(PAMPLONA, SAN_SEBASTIAN, MADRID, TOLEDO, km=45))
    st.put("es-zaragoza", at=list(ZARAGOZA))

    # 4 ── summer 1808
    st.step("summer-1808", "Bailen and the failed columns", "June–July 1808",
            """Napoleon's columns set out to crush the revolt. Lefebvre-Desnouettes's 6,000 were beaten off at
            Zaragoza by Palafox's militia, and Moncey's push on Valencia failed. In Catalonia the miquelets
            defeated a French force at the two combats of El Bruc. Bessieres won at Medina de Rioseco on 14 July
            and Joseph entered Madrid on 20 July. Dupont, sent south towards Seville and Cadiz with 24,430 men,
            met disaster: at Bailen, from 16 to 19 July, a French corps surrendered, the first open-field defeat
            of a Napoleonic army in Europe.""",
            date=when(1808, 6, end=(1808, 7)), camera={"center": [-3.5, 39.5], "zoom": 5.0},
            entities=[ent("Battle of Bailen", "Q1364346", role="French corps surrenders", show=False),
                      ent("Francisco Javier Castanos", "Q420319", role="Spanish commander at Bailen"),
                      ent(*SP, role="defeated Dupont at Bailen", show=True),
                      ent(*FR, role="lost an army corps", show=True)])
    on("bailen", "r-dupont")
    st.state("r-dupont", line=chain([MADRID, TOLEDO, (-4.02, 39.0), ANDUJAR, BAILEN]))
    st.put("fr-dupont", start=list(MADRID), at=list(BAILEN), move="advance", via=[TOLEDO, (-4.02, 39.0), ANDUJAR])
    conj(st)
    st.put("es-castanos", start=list(SEVILLE), at=list(BAILEN), move="march", via=[CORDOBA, ANDUJAR])
    conj(st)

    # 5 ── Vimeiro
    st.step("vimeiro", "Wellesley lands in Portugal", "August–October 1808",
            """Portugal rose in June, and in August 1808 some 15,000 British troops under Arthur Wellesley
            landed there. He drove back Delaborde's 4,000 at Rolica on 17 August and beat Junot's main force of
            14,000 at Vimeiro, on 21 August. Command passed to Burrard and then Dalrymple, who granted Junot an
            unmolested evacuation by the Royal Navy in the Convention of Cintra. The scandal at home led to the
            recall of Wellesley and the two generals, and in October John Moore took command of the 30,000-man
            British force in Portugal.""",
            date=when(1808, 8, end=(1808, 10)), camera={"center": [-8.8, 39.6], "zoom": 6.1},
            entities=[ent("Battle of Vimeiro", "Q209359", role="Wellesley beats Junot", show=False),
                      ent("Arthur Wellesley, 1st Duke of Wellington", "Q131691", role="British commander"),
                      ent(*UK, role="landed an army", show=True), ent(*PT, role="rose against the French", show=True)])
    on("vimeiro", "rolica", "r-wellesley1")
    st.state("front-june", active=False)
    st.state("r-junot", active=False)
    st.state("r-murat", active=False)
    st.state("r-court", active=False)
    st.hide("fr-dupont")
    st.hide("es-castanos")
    st.hide("es-zaragoza")
    st.state("r-wellesley1", line=chain([FIGUEIRA, ROLICA, VIMEIRO]))
    st.put("br-army", at=list(FIGUEIRA))
    st.put("br-army", at=list(VIMEIRO), move="advance", via=[(-9.0, 39.6), ROLICA])
    conj(st)
    st.put("fr-junot", start=list(LISBON), at=[-9.28, 39.15], move="attack")

    # 6 ── Napoleon
    st.step("napoleon-takes-over", "Napoleon in person", "November–December 1808",
            """After Bailen and the loss of Portugal, Napoleon came to Spain himself. His army of 278,670 men
            stood on the Ebro against some 80,000 raw Spanish troops, and in November 1808 he and his marshals
            made a double envelopment of the Spanish lines. The defence collapsed at Burgos, Tudela, Espinosa
            and Somosierra. The Junta left Madrid, which surrendered on 1 December, and Joseph was restored. In
            Catalonia Saint-Cyr took Roses and beat the Spaniards at Cardedeu on 16 December.""",
            date=when(1808, 11, end=(1808, 12)), camera={"center": [-3.0, 41.5], "zoom": 5.3},
            entities=[ent("Napoleon", "Q517", role="took command in Spain"),
                      ent("Battle of Somosierra", "Q155676", role="pass forced on 30 November", show=False),
                      ent(*FR, role="reconquered the north and centre", show=True), ent(*SP, role="armies destroyed", show=True)])
    on("somosierra", "burgos", "r-napoleon")
    st.state("r-dupont", active=False)
    st.state("r-wellesley1", active=False)
    st.hide("br-army")
    st.hide("fr-junot")
    st.hide("fr-main")
    st.state("r-napoleon", line=chain([BAYONNE, VITORIA_T, BURGOS, SOMOSIERRA, MADRID]))
    st.put("fr-grande", start=list(BAYONNE), at=list(MADRID), move="advance", via=[VITORIA_T, BURGOS, SOMOSIERRA])
    conj(st)

    # 7 ── Corunna
    st.step("corunna", "Moore's retreat to Corunna", "December 1808 – January 1809",
            """John Moore marched into Spain in November 1808 to support the Spanish armies. He decided to strike
            Soult's isolated 16,000-man corps, and Paget's cavalry raided the French pickets at Sahagun on 21
            December. Napoleon dropped his plans against Seville and Portugal, gathered 80,000 men and crossed the
            Guadarrama to encircle the British. Moore retreated to the fleet at Corunna and Soult failed to
            intercept him. The French attacked on 16 January 1809, the army embarked, and Moore, who was killed in
            the battle, was buried there.""",
            date=when(1808, 12, end=(1809, 1)), camera={"center": [-6.0, 42.2], "zoom": 5.6},
            entities=[ent("Battle of Corunna", "Q708088", role="Moore's army evacuated", show=False),
                      ent("John Moore", "Q711378", role="British commander, killed", ),
                      ent("Jean-de-Dieu Soult", "Q296023", role="pursued the British"),
                      ent(*UK, role="army driven out of Spain", show=True), ent(*FR, role="pursued", show=True)])
    on("corunna", "sahagun", "astorga", "r-moore")
    st.state("r-napoleon", active=False)
    st.state("r-moore", line=chain([SALAMANCA, SAHAGUN, ASTORGA, LUGO, CORUNNA_B]))
    st.put("br-moore", at=list(SALAMANCA))
    st.put("br-moore", at=list(CORUNNA_B), move="retreat", via=[SAHAGUN, ASTORGA, LUGO])
    conj(st)
    st.put("fr-grande", at=list(VALLADOLID), move="march", via=[GUADARRAMA, AVILA])
    conj(st)
    st.hide("fr-grande")
    st.put("fr-soult", start=list(SAHAGUN), at=[-8.40, 43.31], move="advance", via=[ASTORGA, LUGO])
    conj(st)

    # 8 ── Zaragoza
    st.step("zaragoza-falls", "Zaragoza surrenders", "December 1808 – February 1809",
            """Zaragoza, already battered by Lefebvre's bombardment in summer, came under a second siege from 20
            December 1808. Lannes and Moncey committed two corps totalling 45,000 men with strong artillery.
            The defenders fought on in convents and burned their own homes, enduring disease and hunger; the
            garrison of 44,000 was reduced to 8,000 survivors, 1,500 of them sick. The city capitulated on 20
            February 1809, leaving burnt-out ruins and, by one count, 64,000 corpses, 10,000 of them French.""",
            date=when(1808, 12, end=(1809, 2)), camera={"center": [-1.2, 41.6], "zoom": 6.2},
            entities=[ent("Jose de Palafox", "Q332481", role="led the second defence"),
                      ent(*SP, role="fought on at Zaragoza", show=True), ent(*FR, role="took the city", show=True)])
    on("zaragoza")
    st.hide("br-moore")
    st.hide("fr-soult")
    st.state("r-moore", active=False)
    st.put("es-zaragoza", at=list(ZARAGOZA), start=list(ZARAGOZA))

    # 9 ── Soult in Portugal
    st.step("soult-in-portugal", "Soult takes Porto, Wellesley retakes it", "January–May 1809",
            """Soult stormed Ferrol on 26 January 1809 and in March invaded northern Portugal with a corps of
            about 20,000. He took Chaves within two days of crossing at Monterrey, beat the Portuguese at
            Carvalho d'Este near Braga and took Porto on 29 March, where panicked defenders and residents fleeing
            south over the Douro died in the Porto Boat Bridge disaster. Wellesley returned in April with Beresford's retrained
            Portuguese, turned Soult out at Grijo on 10-11 May and at Porto on 12 May, and Soult fled through
            the mountains to Orense without his heavy equipment.""",
            date=when(1809, 1, end=(1809, 5)), camera={"center": [-8.0, 42.0], "zoom": 6.0},
            entities=[ent("Jean-de-Dieu Soult", "Q296023", role="invaded northern Portugal"),
                      ent("Arthur Wellesley, 1st Duke of Wellington", "Q131691", role="drove him out"),
                      ent("William Beresford", "Q332633", role="trained the Portuguese army"),
                      ent(*PT, role="invaded, then cleared", show=True)])
    on("porto", "ferrol", "chaves", "r-soult", "north-portugal")
    st.state("r-moore", active=False)
    st.state("north-portugal", area=hull(CHAVES, BRAGA, PORTO, km=35))
    st.state("r-soult", line=chain([CORUNNA_T, FERROL, ORENSE, CHAVES, BRAGA, PORTO]))
    st.put("fr-soult", start=list(CORUNNA_T), at=list(PORTO), move="advance", via=[FERROL, ORENSE, CHAVES, BRAGA])
    conj(st)
    st.put("br-army", start=list(LISBON), at=list(PORTO), move="advance", via=[(-8.9, 40.2)])
    conj(st)

    # 10 ── Talavera
    st.step("talavera", "Talavera", "July–August 1809",
            """With Portugal cleared, Wellesley advanced into Spain to join Cuesta's army. At the battle of
            Talavera, on 27–28 July 1809, the French advanced in three columns and were repulsed several times, but the Anglo-Allied
            force paid a heavy price, 7,500 men against French losses of 7,400. On 4 August Wellesley left
            Talavera to avoid being cut off by Soult's converging army, and lack of supplies drove him back into
            Portugal. He was made Viscount Wellington for the action. A Spanish attempt on Madrid failed at
            Almonacid, where Sebastiani's corps inflicted 5,500 casualties.""",
            date=when(1809, 7, end=(1809, 8)), camera={"center": [-5.5, 39.8], "zoom": 6.0},
            entities=[ent("Battle of Talavera", "Q169023", role="French attacks repulsed at heavy cost", show=False),
                      ent("Arthur Wellesley, 1st Duke of Wellington", "Q131691", role="made Viscount Wellington"),
                      ent(*UK, role="British army in Spain", show=True), ent(*SP, role="Cuesta's army", show=True)])
    on("talavera", "r-wellesley2")
    st.state("r-soult", active=False)
    st.hide("fr-soult")
    st.state("north-portugal", active=False)
    st.state("r-wellesley2", line=chain([ABRANTES, CASTELO_BRANCO, ALCANTARA, TALAVERA]))
    st.put("br-army", start=list(PORTO), at=list(TALAVERA), move="advance", via=[(-8.2, 40.2), ABRANTES, CASTELO_BRANCO, ALCANTARA])
    conj(st)
    st.put("fr-main", start=list(MADRID), at=list(TALAVERA), move="attack")

    # 11 ── Ocana
    st.step("ocana", "The Spanish offensive fails at Ocana", "October–November 1809",
            """The Spanish Junta planned a two-pronged drive on Madrid by over 100,000 men in three
            armies. Del Parque won at Tamames on 18 October 1809 and occupied Salamanca
            a week later. But Soult destroyed Areizaga's army at Ocana on 19 November, for Spanish losses of
            19,000 against 2,000 French. Del Parque, who had retaken Salamanca, fled south and was routed at
            Alba de Tormes on 28 November with 3,000 men lost. Wellington was meanwhile back in Portugal,
            where work on the Lines of Torres Vedras began that autumn.""",
            date=when(1809, 10, end=(1809, 11)), camera={"center": [-4.8, 40.0], "zoom": 5.7},
            entities=[ent(*SP, role="lost its main field armies", show=True), ent(*FR, role="regained the initiative", show=True),
                      ent(*JB, role="Joseph's kingdom", show=True)])
    on("ocana", "salamanca")
    st.state("r-wellesley2", active=False)
    st.hide("br-army")
    st.hide("fr-main")
    st.hide("es-zaragoza")
    st.put("es-areizaga", at=list(OCANA))
    st.put("fr-ocana", at=list(OCANA))

    # 12 ── Cadiz and Torres Vedras
    st.step("cadiz-and-torres-vedras", "Cadiz besieged, Lisbon fortified", "1810",
            """Besieged by 70,000 French troops from February 1810, the reconstituted Spanish government
            fortified itself at Cadiz, where the Cortes sat. Wellington meanwhile built the Lines of Torres
            Vedras, three lines of forts and redoubts linked by semaphore, begun in autumn 1809 and finished
            just in time. Ney took Ciudad Rodrigo on 9 July 1810, and Massena invaded Portugal with about
            65,000 men. The French failed to dislodge the Anglo-Portuguese at Bussaco on 27 September. By late
            October Massena, with his starving army, fell back from the Lines to a position between Santarem
            and Rio Maior.""",
            date=when(1810, 2, end=(1810, 11)), camera={"center": [-7.0, 38.8], "zoom": 5.4},
            entities=[ent("Cortes of Cadiz", "Q1135591", role="sat in the besieged port"),
                      ent("Andre Massena", "Q242609", role="led the French into Portugal"),
                      ent("Battle of Bussaco", "Q389349", role="French assault repulsed", show=False),
                      ent("Lines of Torres Vedras", "Q1826718", role="Wellington's fortified lines"),
                      ent(*PT, role="defended behind the Lines", show=True), ent(*SP, role="held Cadiz", show=True)])
    on("cadiz", "ciudad-rodrigo", "bussaco", "torres-vedras", "almeida", "r-massena")
    st.state("r-massena", line=chain([CIUDAD_RODRIGO, ALMEIDA, BUSSACO, SOBRAL, SANTAREM]))
    st.put("fr-massena", start=list(CIUDAD_RODRIGO), at=list(SANTAREM), move="advance", via=[ALMEIDA, BUSSACO, SOBRAL])
    conj(st)
    st.hide("es-areizaga")
    st.hide("fr-ocana")
    st.put("br-army", at=list(TORRES_VEDRAS_T))
    st.put("fr-cadiz", at=[-6.2, 36.55])

    # 13 ── 1811
    st.step("stalemate-1811", "Barrosa, Fuentes de Onoro, Albuera", "1811",
            """In early 1811 an Anglo-Spanish relief force of about 12,000 infantry and 800 cavalry under La
            Pena, with Graham leading the British, marched on Cadiz and beat two of Victor's divisions at
            Barrosa, but failed to exploit it and the blockade resumed. In the west Massena, having retreated from
            Portugal, fought Wellington at Fuentes de Onoro on 3-5 May, and on 16 May Beresford fought Soult at
            Albuera. Soult's drain on Victor's troops for the siege of Badajoz had weakened the force around
            Cadiz.""",
            date=when(1811, 3, end=(1811, 5)), camera={"center": [-6.6, 38.9], "zoom": 5.7},
            entities=[ent("Battle of Albuera", "Q689471", role="Beresford against Soult", show=False),
                      ent("Battle of Fuentes de Onoro", "Q569290", role="Massena against Wellington", show=False),
                      ent("William Beresford", "Q332633", role="led the Albuera army"),
                      ent(*UK, role="army on the Portuguese frontier", show=True)])
    on("fuentes", "albuera", "barrosa", "badajoz")
    st.state("r-massena", active=False)
    st.hide("fr-massena")
    st.put("br-army", start=list(TORRES_VEDRAS_T), at=list(FUENTES), move="advance", via=[SANTAREM, (-7.4, 40.1)])
    conj(st)
    st.put("fr-soult", at=list(ALBUERA))

    # 14 ── 1812 Salamanca
    st.step("salamanca-1812", "Wellington takes the offensive", "January–November 1812",
            """In 1812 Wellington took Ciudad Rodrigo (7-20 January) and Badajoz (16 March - 6 April), then beat
            Marmont's army at Salamanca on 22 July. King Joseph left Madrid on 11 August for Valencia, and on
            24 August the French ended the two-and-a-half-year siege of Cadiz, abandoning Andalusia. But Wellington
            failed to take Burgos in a siege from 19 September to 21 October. The French counteroffensive forced
            him back to Portugal, at a cost Napier put near 9,000 men including the siege, while Joseph's dispatches
            gave 12,000.""",
            date=when(1812, 1, end=(1812, 11)), camera={"center": [-5.0, 40.2], "zoom": 5.4},
            entities=[ent("Battle of Salamanca", "Q708580", role="Wellington beats Marmont", show=False),
                      ent("Arthur Wellesley, 1st Duke of Wellington", "Q131691", role="took the offensive"),
                      ent("Siege of Burgos", "Q3485847", role="siege that failed", show=False),
                      ent(*JB, role="Joseph abandoned Madrid", show=True), ent(*UK, role="advanced to Madrid", show=True)])
    on("salamanca-b", "burgos-s", "madrid", "r-wellington12")
    st.state("badajoz", state="captured", by="allies")
    st.state("ciudad-rodrigo", state="captured", by="allies")
    st.state("r-wellington12", line=chain([CIUDAD_RODRIGO, SALAMANCA, AVILA, GUADARRAMA, MADRID, VALLADOLID, BURGOS]))
    st.hide("fr-cadiz")
    st.hide("fr-soult")
    st.put("br-army", start=list(FUENTES), at=list(CIUDAD_RODRIGO), move="march",
           via=[CIUDAD_RODRIGO, SALAMANCA, AVILA, GUADARRAMA, MADRID, VALLADOLID, BURGOS, VALLADOLID, SALAMANCA])
    conj(st)
    st.put("fr-main", start=list(MADRID), at=list(VALENCIA), move="retreat", via=[(-2.0, 39.5)])
    conj(st)

    # 15 ── Vitoria
    st.step("vitoria-1813", "Vitoria and the road to the Pyrenees", "1813",
            """After the Russian disaster of 1812, with Austria and Prussia joining his enemies, Napoleon
            withdrew 20,000 men from Spain, leaving the occupiers with scattered garrisons across the Basque
            provinces, Navarre, Aragon and Old Castile. In spring 1813 Wellington advanced, and on 21 June he
            broke Joseph's army at Vitoria; the Allies chased the retreating French to the Pyrenees by early
            July. San Sebastian and Pamplona were besieged, and Wellington crossed the Bidassoa on 7 October,
            drove Soult from the Nivelle back to Bayonne on 10 November and fought again on the Nive in
            December.""",
            date=when(1813, 5, end=(1813, 12)), camera={"center": [-3.0, 42.8], "zoom": 5.9},
            entities=[ent("Battle of Vitoria", "Q276059", role="Joseph's army broken", show=False),
                      ent("Joseph Bonaparte", "Q7726", role="defeated king"),
                      ent("Arthur Wellesley, 1st Duke of Wellington", "Q131691", role="broke Joseph's army at Vitoria"),
                      ent(*FR, role="driven back to the Pyrenees", show=True), ent(*UK, role="advanced into France", show=True)])
    on("vitoria", "san-sebastian", "r-wellington13")
    st.state("r-wellington12", active=False)
    st.state("r-wellington13", line=chain([ZAMORA, BURGOS, VITORIA_B, SAN_SEBASTIAN, IRUN, (-1.72, 43.34)]))
    st.put("br-army", start=list(ZAMORA), at=[-1.72, 43.34], move="advance",
           via=[BURGOS, VITORIA_B, SAN_SEBASTIAN, IRUN])
    conj(st)
    st.put("fr-main", start=list(MADRID), at=list(VITORIA_B), move="retreat", via=[VALLADOLID, BURGOS])
    conj(st)
    st.hide("fr-main")
    st.put("fr-soult", at=list(BAYONNE))

    # 16 ── Toulouse
    st.step("toulouse-1814", "Toulouse and the end of the war", "February–April 1814",
            """From February 1814 Wellington pressed Soult through south-west France, attacking him at Orthez
            on 27 February and forcing him to retreat, and on 10 April he attacked Soult at Toulouse, four days after Napoleon's surrender to the Sixth Coalition and before word of it
            had reached the armies. Soult left the city the next day. In a sortie from Bayonne on 14 April each
            side lost about 1,000 men, and the war is dated to 17 April 1814. Ferdinand VII, acknowledged by
            Napoleon in the Treaty of Valencay of 11 December 1813, remained King of Spain, and the Peace of
            Paris was signed on 30 May 1814. The war cost over a million military and civilian dead.""",
            date=when(1814, 2, end=(1814, 4)), camera={"center": [-0.3, 43.3], "zoom": 6.2},
            entities=[ent("Battle of Toulouse", "Q2885195", role="Wellington against Soult", show=False),
                      ent("Jean-de-Dieu Soult", "Q296023", role="French commander in the south-west"),
                      ent("Napoleon", "Q517", role="abdicated"),
                      ent(*FR, role="defeated", show=True), ent(*SP, role="restored under Ferdinand VII", show=True)])
    on("toulouse", "r-wellington14")
    st.state("r-wellington13", active=False)
    st.state("r-wellington14", line=chain([(-1.72, 43.34), (-1.2, 43.4), ORTHEZ, (0.0, 43.3), TOULOUSE_B]))
    st.put("br-army", at=list(TOULOUSE_B), move="advance", via=[(-1.2, 43.4), ORTHEZ, (0.0, 43.3)])
    conj(st)
    st.put("fr-soult", at=list(TOULOUSE_T), move="retreat", via=[ORTHEZ, (0.0, 43.3)])
    conj(st)

    features = [
        city("alcantara", ALCANTARA, "Alcantara", name="Alcantara", kind="town"),
        city("lisbon", LISBON, "Lisbon", name="Lisbon", qid="Q597", kind="city"),
        city("madrid", MADRID, "Madrid", name="Madrid", qid="Q2807", kind="city"),
        city("zaragoza", ZARAGOZA, "Zaragoza", name="Zaragoza", qid="Q10305", kind="city"),
        city("porto", PORTO, "Porto", name="Porto", qid="Q36433", kind="city"),
        city("salamanca", SALAMANCA, "Salamanca", name="Salamanca", qid="Q15695", kind="city"),
        city("cadiz", CADIZ, "Cadiz", name="Cadiz", kind="port"),
        city("badajoz", BADAJOZ, "Badajoz", name="Badajoz", kind="town"),
        city("ciudad-rodrigo", CIUDAD_RODRIGO, "Ciudad Rodrigo", name="Ciudad Rodrigo", kind="town"),
        city("corunna", CORUNNA_T, "Corunna", name="A Coruna", kind="port"),
        city("bayonne", BAYONNE, "Bayonne", name="Bayonne", qid="Q134674", kind="city"),
        city("barcelona", BARCELONA, "Barcelona", name="Barcelona", kind="city"),
        city("valencia", VALENCIA, "Valencia", name="Valencia", kind="city"),
        city("pamplona", PAMPLONA, "Pamplona", name="Pamplona", kind="town"),
        city("burgos", BURGOS, "Burgos", name="Burgos", kind="town"),
        city("ferrol", FERROL, "Ferrol", name="Ferrol", kind="port"),
        city("chaves", CHAVES, "Chaves", name="Chaves", kind="town"),
        city("sahagun", SAHAGUN, "Sahagun", name="Sahagun", kind="town"),
        city("astorga", ASTORGA, "Astorga", name="Astorga", kind="town"),
        city("almeida", ALMEIDA, "Almeida", name="Almeida", kind="town"),
        city("san-sebastian", SAN_SEBASTIAN, "San Sebastian", name="San Sebastian", kind="port"),
        city("toulouse", TOULOUSE_T, "Toulouse", name="Toulouse", kind="city"),
        site("dos-mayo", DOS_MAYO, "Dos de Mayo uprising, 1808", "Dos de Mayo uprising", "Q181146"),
        site("bailen", BAILEN, "Battle of Bailen, 1808", "Battle of Bailen", "Q1364346"),
        site("rolica", ROLICA, "Rolica, 1808", "Rolica", None),
        site("vimeiro", VIMEIRO, "Battle of Vimeiro, 1808", "Battle of Vimeiro", "Q209359"),
        site("somosierra", SOMOSIERRA_B, "Battle of Somosierra, 1808", "Battle of Somosierra", "Q155676"),
        site("talavera", TALAVERA, "Battle of Talavera, 1809", "Battle of Talavera", "Q169023"),
        site("ocana", OCANA, "Battle of Ocana, 1809", "Battle of Ocana", None),
        site("bussaco", BUSSACO, "Battle of Bussaco, 1810", "Battle of Bussaco", "Q389349"),
        site("torres-vedras", TORRES_VEDRAS_T, "Lines of Torres Vedras", "Lines of Torres Vedras", "Q1826718"),
        site("barrosa", BARROSA, "Barrosa, 1811", "Battle of Barrosa", None),
        site("fuentes", FUENTES, "Fuentes de Onoro, 1811", "Battle of Fuentes de Onoro", "Q569290"),
        site("albuera", ALBUERA, "Battle of Albuera, 1811", "Battle of Albuera", "Q689471"),
        site("salamanca-b", SALAMANCA_B, "Battle of Salamanca, 1812", "Battle of Salamanca", "Q708580"),
        site("burgos-s", BURGOS_S, "Siege of Burgos, 1812", "Siege of Burgos", "Q3485847"),
        site("vitoria", VITORIA_B, "Battle of Vitoria, 1813", "Battle of Vitoria", "Q276059"),
        march("r-junot", "Junot's march to Lisbon, 1807", chain([ALCANTARA, CASTELO_BRANCO, ABRANTES, LISBON]), side="fr", route_kind="campaign"),
        march("r-court", "The court sails for Brazil, 1807", chain([LISBON, (-9.45, 38.68), (-13.5, 37.5)]), side="al", route_kind="voyage"),
        march("r-murat", "French army to Madrid, 1808", chain([BAYONNE, VITORIA_T, BURGOS, VALLADOLID, MADRID]), side="fr", route_kind="campaign"),
        march("r-dupont", "Dupont's march to Bailen, 1808", chain([MADRID, TOLEDO, (-4.02, 39.0), ANDUJAR, BAILEN]), side="fr", route_kind="campaign"),
        march("r-wellesley1", "Wellesley's advance, 1808", chain([FIGUEIRA, ROLICA, VIMEIRO]), side="al", route_kind="campaign"),
        march("r-napoleon", "Napoleon's advance, 1808", chain([BAYONNE, VITORIA_T, BURGOS, SOMOSIERRA, MADRID]), side="fr", route_kind="campaign"),
        march("r-moore", "Moore's advance and retreat, 1808-09", chain([SALAMANCA, SAHAGUN, ASTORGA, LUGO, CORUNNA_B]), side="al", route_kind="campaign"),
        march("r-soult", "Soult's route through Galicia and Portugal, 1809", chain([CORUNNA_T, FERROL, ORENSE, CHAVES, BRAGA, PORTO]), side="fr", route_kind="campaign"),
        march("r-wellesley2", "Wellesley's march to Talavera, 1809", chain([ABRANTES, CASTELO_BRANCO, ALCANTARA, TALAVERA]), side="al", route_kind="campaign"),
        march("r-massena", "Massena's invasion of Portugal, 1810", chain([CIUDAD_RODRIGO, ALMEIDA, BUSSACO, SOBRAL, SANTAREM]), side="fr", route_kind="campaign"),
        march("r-wellington12", "Wellington's advance of 1812", chain([CIUDAD_RODRIGO, SALAMANCA, AVILA, GUADARRAMA, MADRID, VALLADOLID, BURGOS]), side="al", route_kind="campaign"),
        march("r-wellington13", "Wellington's advance of 1813", chain([ZAMORA, BURGOS, VITORIA_B, SAN_SEBASTIAN, IRUN, (-1.72, 43.34)]), side="al", route_kind="campaign"),
        march("r-wellington14", "Wellington into southern France, 1814", chain([(-1.72, 43.34), (-1.2, 43.4), ORTHEZ, (0.0, 43.3), TOULOUSE_B]), side="al", route_kind="campaign"),
        region("front-june", "front", "French-held strip, June 1808", hull(PAMPLONA, SAN_SEBASTIAN, MADRID, TOLEDO, km=45), side="fr"),
        region("north-portugal", "front", "Northern Portugal under Soult, 1809", hull(CHAVES, BRAGA, PORTO, km=35), side="fr"),
    ]
    return st.doc(
        schema=3, slug="peninsular-war", kind="war",
        entity={"name": "Peninsular War", "wikidata": "Q152499"},
        title="The Peninsular War, 1807-1814", date_label="1807–1814", year=1807,
        period={"start": {"year": 1807, "month": 11}, "end": {"year": 1814, "month": 4}},
        camera={"center": [-4.5, 40.0], "zoom": 4.9},
        intro="""The Peninsular War was fought in Spain and Portugal against the occupation by Napoleon's French
        Empire, and is counted among the first wars of national liberation. It can be said to have begun when
        French and Spanish armies invaded Portugal in 1807, and it escalated in 1808 when France turned on its Spanish ally, forced the
        royal family to abdicate and set Joseph Bonaparte on the throne. Most Spaniards refused him, and the
        war was fought by regular armies, by British and Portuguese forces under Wellington, and by guerrillas,
        until the Sixth Coalition defeated Napoleon in 1814. This story follows the main marches, sieges and
        battles from Junot's advance on Lisbon to the battle of Toulouse.""",
        outcome="""Coalition victory: Napoleon abdicated, the Bourbon monarchy was restored in Spain, and the war cost
        over a million military and civilian dead.""",
        uncertainty="""Every army route is reconstructed from named towns and passes: Junot's march from Alcantara,
        Dupont's march to Bailen, Moore's retreat, Soult's route through Galicia and Portugal, Massena's
        advance, the French retreat to Vitoria and all of Wellington's marches. The French-held strip of June
        1808 and northern Portugal under Soult in 1809 are rough areas drawn around named towns. The war is
        dated from 2 May 1808, sometimes from 27 October 1807. Wellesley's landing force of August 1808 is
        given as 15,000 British troops in one account and as his original 16,000, joined by 6,000 met off
        Portugal, in another. Napoleon's Armee d'Espagne on the Ebro in November 1808 is given as 278,670 men,
        while another count puts French strength in Spain that month at 244,125. Casualty figures are
        contested: the dead at Zaragoza are given as 64,000 corpses, 10,000 of them French, in one account
        and as 24,000 garrison and 30,000 civilian deaths in another; for the retreat of autumn 1812 Napier
        estimated about 9,000 allied losses including the siege of Burgos, while Joseph's dispatches gave
        12,000 including the garrison of Chinchilla. The toll of over a million military and civilian dead
        is a round figure not attributed to any historian. The fleet's course from Lisbon is a short sketch
        of its departure only.""",
        legend=[{"swatch": "#1d4ed8", "label": "French routes and armies", "style": "line"},
                {"swatch": "#dc2626", "label": "Anglo-Portuguese routes and armies", "style": "line"},
                {"swatch": "#d97706", "label": "Spanish armies", "style": "line"},
                {"swatch": "#1d4ed8", "label": "French-held area (reconstructed)", "style": "fill"}],
        sources=[{"title": "Peninsular War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Peninsular_War", "kind": "web"}],
        sides=[{"id": "fr", "name": "France", "color": "#1d4ed8", "polity": {"name": FR[0], "wikidata": FR[1]}},
               {"id": "sp", "name": "Spain", "color": "#d97706", "polity": {"name": SP[0], "wikidata": SP[1]}},
               {"id": "al", "name": "Britain and Portugal", "color": "#dc2626", "polity": {"name": UK[0], "wikidata": UK[1]}}],
        units=[
            {"id": "fr-junot", "side": "fr", "kind": "army", "label": "Junot's corps"},
            {"id": "pt-fleet", "side": "al", "kind": "fleet", "label": "Portuguese court's fleet"},
            {"id": "fr-main", "side": "fr", "kind": "army", "label": "French army in Spain"},
            {"id": "es-zaragoza", "side": "sp", "kind": "army", "label": "Palafox's defenders"},
            {"id": "fr-dupont", "side": "fr", "kind": "army", "label": "Dupont's corps"},
            {"id": "es-castanos", "side": "sp", "kind": "army", "label": "Castanos's army"},
            {"id": "br-army", "side": "al", "kind": "army", "label": "Wellesley's army"},
            {"id": "fr-grande", "side": "fr", "kind": "army", "label": "Napoleon's army"},
            {"id": "br-moore", "side": "al", "kind": "army", "label": "Moore's army"},
            {"id": "fr-soult", "side": "fr", "kind": "army", "label": "Soult's corps"},
            {"id": "es-areizaga", "side": "sp", "kind": "army", "label": "Areizaga's army"},
            {"id": "fr-ocana", "side": "fr", "kind": "army", "label": "Soult's army at Ocana"},
            {"id": "fr-massena", "side": "fr", "kind": "army", "label": "Massena's Army of Portugal"},
            {"id": "fr-cadiz", "side": "fr", "kind": "army", "label": "French besiegers of Cadiz"},
        ],
        features=features,
    )
