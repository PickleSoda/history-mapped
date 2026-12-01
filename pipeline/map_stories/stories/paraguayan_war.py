"""Paraguayan War, 1864-1870 — map story builder (schema 3, war).
Sources: Paraguayan War article, read through `brief` and `research`.
Anchors: Asuncion, Buenos Aires, Riachuelo, Tuyuti, Curupaity, Lomas Valentinas from P625 (brief); other towns from OSM via `places`.
Reconstructed: all marching and river routes, the Humaita and Cerro Cora points, occupation hulls.

SUPPORT:
outbreak: Paraguayan War > lead; Paraguayan War > Uruguayan prelude; Paraguayan War > Course of the war > In Mato Grosso
coimbra: Paraguayan War > Course of the war > In Mato Grosso
mato-grosso: Paraguayan War > Course of the war > In Mato Grosso
corrientes: Paraguayan War > Paraguayan invasion of Corrientes and Rio Grande do Sul
alliance: Paraguayan War > Paraguayan invasion of Corrientes and Rio Grande do Sul
riachuelo: Paraguayan War > Paraguayan invasion of Corrientes and Rio Grande do Sul
uruguaiana: Paraguayan War > Paraguayan invasion of Corrientes and Rio Grande do Sul
crossing: Paraguayan War > Invasion of Paraguay
tuyuti: Paraguayan War > Invasion of Paraguay; Battle of Tuyutí > Battle, Aftermath
curupayty: Paraguayan War > Invasion of Paraguay; Paraguayan War > Allied setback at Curupayty; Battle of Curupayty > lead; Venancio Flores > lead
caxias: Paraguayan War > Caxias assumes command; Paraguayan War > Course of the war > In Mato Grosso
humaita: Paraguayan War > The advance resumes: fall of Humaitá; Battle of Tuyutí > Preliminaries
pikysyry: Paraguayan War > Fall of Asunción; Battle of Lomas Valentinas > lead; Battle of Avay > lead
asuncion: Paraguayan War > Fall of Asunción; Paraguayan War > Provisional government
cerro-cora: Paraguayan War > Campaign of the Hills; Paraguayan War > Death of Solano López
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

ASUNCION = (-57.634, -25.280)
BUENOS_AIRES = (-58.382, -34.600)
RIACHUELO = (-58.839, -27.562)
TUYUTI = (-58.548, -27.204)
CURUPAYTY = (-58.574, -27.113)
LOMAS = (-57.5175, -25.591)
COIMBRA = (-57.792, -19.920)
CORUMBA = (-57.651, -19.001)
CONCEPCION = (-57.443, -23.407)
CORRIENTES = (-58.831, -27.469)
SAO_BORJA = (-56.004, -28.659)
URUGUAIANA = (-57.087, -29.756)
YATAY = (-57.09, -29.71)
ENCARNACION = (-55.867, -27.338)
HUMAITA = (-58.507, -27.069)
VILLETA = (-57.569, -25.505)
PIRIBEBUY = (-57.042, -25.464)
CERRO_CORA = (-55.97, -22.63)
COXIM = (-54.745, -18.505)
MIRANDA = (-56.384, -20.240)
NIOAQUE = (-55.828, -21.161)
MONTEVIDEO = (-56.191, -34.906)
CONCORDIA = (-58.02, -31.39)
PILAR = (-58.303, -26.858)
TAYI = (-58.40, -26.95)

PY = ("Paraguay", "Q733")
BR = ("Empire of Brazil", "Q217230")
AR = ("Argentina", "Q414")
UY = ("Uruguay", "Q77")
LOPEZ = ("Francisco Solano López", "Q37677")
MITRE = ("Bartolomé Mitre", "Q314362")
CAXIAS = ("Duke of Caxias", "Q712089")

RIVER_N = [ASUNCION, (-57.55, -24.40), CONCEPCION]
RIVER_N2 = [CONCEPCION, (-57.9, -22.0), (-57.85, -21.0), COIMBRA]
RIVER_N3 = [COIMBRA, CORUMBA]
MT_S = [CONCEPCION, (-56.9, -22.0), NIOAQUE]
MT_S2 = [NIOAQUE, MIRANDA, (-55.0, -19.5), COXIM]
RIVER_S = [ASUNCION, (-57.8, -25.9), PILAR, (-58.6, -27.3), CORRIENTES]
ALLY_A = [BUENOS_AIRES, CONCORDIA, CORRIENTES]
EST = [ENCARNACION, SAO_BORJA, URUGUAIANA]
ALLY_B = [CORRIENTES, (-58.6, -27.3), TUYUTI]
ALLY_C = [TUYUTI, CURUPAYTY]
FLANK = [TUYUTI, (-58.25, -27.15), TAYI]
PIKY = [TAYI, PILAR, (-58.0, -26.3), (-57.7, -25.9), (-57.85, -25.70), (-57.70, -25.52), VILLETA]
HILLS = [ASUNCION, PIRIBEBUY, (-56.5, -24.0), CERRO_CORA]


def build() -> dict:
    st = Story()

    st.step("outbreak", "Paraguay strikes first", "November–December 1864",
        """The war grew out of a quarrel over Uruguay, where Brazil intervened in the Uruguayan War against the Blanco government that Paraguay's president Francisco Solano López favoured. On 12 November 1864 the Paraguayan ship Tacuarí caught the Brazilian ship Marquês de Olinda near Concepción and ordered her back to Asunción, where all on board were arrested, and Paraguay broke off relations with Brazil. In December two Paraguayan columns went north from the river port of Concepción into the Brazilian province of Mato Grosso, one carried by a river squadron and one overland.""",
        date=when(1864, 11, end=(1864, 12)),
        camera={"center": [-57.5, -22.5], "zoom": 4.6},
        entities=[ent(*PY, role="attacker", show=True), ent(*BR, role="defender", show=True), ent(*LOPEZ, role="president of Paraguay"),
                  ent("Uruguayan War", "Q3042463", role="the quarrel that set off the war")])
    st.state("asuncion", active=True)
    st.put("py-n", start=list(ASUNCION), at=list(CONCEPCION), move="sail", via=RIVER_N[1:-1])
    conj(st)
    st.state("route-n", active=True, line=chain(RIVER_N))

    st.step("coimbra", "Fort Coimbra falls", "December 1864 – January 1865",
        """The northern Paraguayan force of 3,248 men under Vicente Barrios, carried up the Paraguay River by a squadron under Pedro Ignacio Meza, attacked Fort Coimbra on 27 December. Its 154 defenders under Hermenegildo Portocarrero held for three days, then slipped away upriver on the gunboat Anhambaí when their ammunition ran out. The Paraguayans took the fort and went on to seize Albuquerque, Tage and Corumbá in January 1865.""",
        date=when(1864, 12, end=(1865, 1)),
        camera={"center": [-57.7, -20.5], "zoom": 6.0},
        entities=[ent(*PY, show=True), ent(*BR, show=True), ent("Vicente Barrios", "Q29364854", role="Paraguayan commander")])
    st.state("coimbra", active=True, state="captured", by="py")
    st.state("route-n", line=chain(RIVER_N, RIVER_N2))
    st.put("py-n", at=list(COIMBRA), move="sail", via=RIVER_N2[1:-1])
    conj(st)

    st.step("mato-grosso", "The occupation of Mato Grosso", "January–April 1865",
        """In the south of the province a Paraguayan detachment had met the stubborn defence of Antônio João and his 16 men, who were all killed, at the frontier post of Dourados on 29 December 1864, and a second Paraguayan column of 1,500 men, drawn from the 4,650 under Francisco Isidoro Resquín at Concepción, pushed into Mato Grosso. Nioaque and Miranda were taken, and Coxim in April. The invaders did not push on to the capital Cuiabá, and their aim was chiefly the gold and diamond mines. A Brazilian relief column of 2,780 men left Uberaba in April on a march of more than 2,000 kilometres.""",
        date=when(1865, 1, end=(1865, 4)),
        camera={"center": [-56.5, -20.0], "zoom": 5.4},
        entities=[ent(*PY, show=True), ent(*BR, show=True)])
    st.state("coimbra", state="captured", by="py")
    st.state("corumba", active=True, state="captured", by="py")
    st.state("mt-occ", active=True, area=hull(COIMBRA, CORUMBA, COXIM, MIRANDA, NIOAQUE, km=40))
    st.put("py-n", at=list(CORUMBA), move="sail")
    st.put("py-s", start=list(CONCEPCION), at=list(COXIM), move="march", via=MT_S[1:] + MT_S2[1:-1])
    conj(st)

    st.step("corrientes", "Into Argentina", "April 1865",
        """López had asked Argentina's leave to send 20,000 men under Wenceslao Robles across Corrientes, and president Bartolomé Mitre refused. Paraguay declared war on Argentina on 23 March, and on 13 April a squadron coming down the Paraná attacked two Argentine ships in Corrientes harbour. Robles' troops then took the city with 3,000 men, joined the same day by a cavalry force of 800, and Robles left 1,500 men in it and pushed south along the eastern bank. López hoped the Argentine federalist caudillo Urquiza would side with him.""",
        date=when(1865, 4),
        camera={"center": [-58.3, -27.0], "zoom": 5.6},
        entities=[ent(*PY, show=True), ent(*AR, role="attacked", show=True), ent(*MITRE, role="president of Argentina")])
    st.hide("py-n"); st.hide("py-s")
    st.state("corrientes", active=True, state="captured", by="py")
    st.state("route-s", active=True, line=chain(RIVER_S))
    st.put("py-fleet", start=list(ASUNCION), at=list(CORRIENTES), move="sail", via=RIVER_S[1:-1])
    st.put("py-corr", start=list(ASUNCION), at=list(CORRIENTES), move="march", via=[(-58.0, -26.3), (-58.4, -27.0)])
    conj(st)

    st.step("alliance", "The Triple Alliance", "May 1865",
        """On 1 May 1865 Brazil, Argentina and Uruguay signed the secret Treaty of the Triple Alliance in Buenos Aires, and Mitre was named supreme commander of the allied forces. Article 6 of the treaty barred any truce with López while his government stood, a clause that later made peace talks almost impossible. Mitre told Buenos Aires crowds on 4 May that the army would be in Asunción within three months.""",
        date=when(1865, 5),
        camera={"center": [-57.0, -31.0], "zoom": 4.2},
        entities=[ent(*AR, show=True), ent(*BR, show=True), ent(*UY, show=True), ent(*MITRE, role="supreme allied commander"),
                  ent("Treaty of the Triple Alliance", "Q1782419", role="the secret treaty")])
    st.state("buenos-aires", active=True)
    st.put("al-army", start=list(BUENOS_AIRES), at=list(CONCORDIA), move="march", via=[(-58.4, -33.0)])
    st.put("py-fleet", at=list(HUMAITA))
    conj(st)
    st.state("route-a", active=True, line=chain(ALLY_A[:2]))

    st.step("riachuelo", "Riachuelo", "11 June 1865",
        """On 11 June the Brazilian fleet under admiral Francisco Manoel Barroso da Silva destroyed the Paraguayan navy at Riachuelo, just below Corrientes. The battle stopped the Paraguayans from holding Argentine ground for good, and from then on the Allies controlled the waters of the Plate basin up to the entrance of Paraguay. For practical purposes it decided the war in favour of the alliance, though the war went on until 1870.""",
        date=when(1865, 6, end=(1865, 6)),
        camera={"center": [-58.8, -27.5], "zoom": 8.0},
        entities=[ent(*BR, show=True), ent(*PY, show=True), ent("Battle of Riachuelo", "Q2236812", role="the naval battle")])
    st.state("riachuelo", active=True, state="contested")
    st.put("py-fleet", at=list(RIACHUELO), move="sail", via=[(-58.6, -27.3), CORRIENTES])
    st.put("br-fleet", start=list(CORRIENTES), at=list(offset(RIACHUELO, north=2500)), move="attack")
    conj(st)
    st.hide("al-army")

    st.step("uruguaiana", "Rio Grande do Sul and the retreat", "June–September 1865",
        """Antonio de la Cruz Estigarribia crossed the frontier south of Encarnación in May with 12,000 men, took São Borja on 12 June and Uruguaiana on 6 August with little resistance. A separate division under Pedro Duarte was beaten by Venancio Flores at Yatay. Urquiza gave his full support to the Argentine offensive, López ordered the forces in Corrientes to retreat, and the Paraguayan garrison of Uruguaiana, besieged by Brazilian, Argentine and Uruguayan units, surrendered on 18 September without further bloodshed.""",
        date=when(1865, 6, end=(1865, 9)),
        camera={"center": [-57.0, -28.8], "zoom": 5.6},
        entities=[ent(*PY, show=True), ent(*BR, show=True), ent(*AR, show=True), ent(*UY, show=True),
                  ent("Venancio Flores", "Q560958", role="Allied commander at Yatay"),
                  ent("Antonio de la Cruz Estigarribia", "Q5700356", role="Paraguayan commander")])
    st.hide("py-fleet")
    st.state("sao-borja", active=True, state="captured", by="py")
    st.state("uruguaiana", active=True, state="captured", by="py")
    st.state("route-e", active=True, line=chain(EST))
    st.state("corrientes", state="held")
    st.put("py-e", start=list(ENCARNACION), at=list(URUGUAIANA), move="march", via=[SAO_BORJA])
    st.put("al-army", start=list(CONCORDIA), at=list(URUGUAIANA), move="march", via=[(-57.9, -30.3)])
    st.put("py-corr", at=list(ASUNCION), move="retreat", via=[(-58.4, -27.0), (-58.0, -26.3)])
    conj(st)

    st.step("crossing", "The Allies enter Paraguay", "April–May 1866",
        """By the end of 1865 the alliance was on the offensive. On 16 April 1866 its armies, 42,000 infantry and 15,000 cavalry, crossed the Paraná into Paraguayan territory. López's counterattacks were repelled by Manuel Luís Osório at Itapirú and Isla Cabrita, but the advance was checked at the first major battle, Estero Bellaco, on 2 May. The Allies then made camp at Tuyutí.""",
        date=when(1866, 4, end=(1866, 5)),
        camera={"center": [-58.4, -27.3], "zoom": 7.0},
        entities=[ent(*BR, show=True), ent(*AR, show=True), ent(*UY, show=True), ent(*PY, show=True),
                  ent("Manuel Luís Osório", "Q2463446", role="Brazilian general")])
    st.state("humaita", active=True)
    st.hide("py-e"); st.hide("py-corr"); st.hide("br-fleet")
    st.put("al-army", at=list(TUYUTI), move="march", via=[(-58.0, -30.0), CORRIENTES, ALLY_B[1]])
    st.put("py-main", start=list(HUMAITA), at=list(HUMAITA), move="march")
    conj(st)
    st.state("route-a", line=chain(ALLY_A, ALLY_B))

    st.step("tuyuti", "Tuyutí", "24 May 1866",
        """On 24 May López attacked the Allied camp at Tuyutí with about 25,000 men against some 35,000, one of the bloodiest battles in Latin America. He came close to success, but the Allied infantry held and the Brazilian artillery proved decisive. Both sides lost heavily, though the casualty figures vary widely. By 18 July the Paraguayans had recovered enough to beat forces under Mitre and Flores at Sauce and Boquerón, yet Porto Alegre's victory at Curuzú soon after left López in a difficult position.""",
        date=when(1866, 5, end=(1866, 7)),
        camera={"center": [-58.55, -27.15], "zoom": 8.4},
        entities=[ent(*PY, show=True), ent(*BR, show=True), ent(*AR, show=True),
                  ent("Battle of Tuyutí", "Q3307845", role="the battle"),
                  ent("Count of Porto Alegre", "Q2005413", role="Brazilian general")])
    st.state("tuyuti", active=True, state="contested")
    st.put("py-main", at=list(TUYUTI), move="attack")

    st.step("curupayty", "The check at Curupayty", "September 1866",
        """On 12 September López met Mitre and Flores at Yataytí Corá, and the talks broke down on Mitre's demand that the whole treaty be carried out. The Allies then assaulted the Curupayty line frontally on 22 September, with the Brazilian ships firing on the flank. Paraguayans under José E. Díaz held their trenches and inflicted heavy losses on the attackers while losing few men themselves, though the casualty figures vary. The offensive stopped for ten months, and Flores left for Uruguay, where he was later murdered.""",
        date=when(1866, 9),
        camera={"center": [-58.55, -27.1], "zoom": 8.6},
        entities=[ent(*PY, show=True), ent(*BR, show=True), ent(*AR, show=True),
                  ent("Battle of Curupaity", "Q2305019", role="the battle"),
                  ent("José E. Díaz", "Q599092", role="Paraguayan commander")])
    st.state("curupayty", active=True, state="contested")
    st.put("al-army", at=list(offset(CURUPAYTY, north=-2000)), move="attack")
    st.put("py-main", at=list(offset(CURUPAYTY, north=1500)))

    st.step("caxias", "Caxias rebuilds the army", "October 1866 – July 1867",
        """In October 1866 Brazil named the Marquess of Caxias to a new unified command over its forces in Paraguay; he reached Itapirú on 17 November, dismissed Tamandaré and took command on 19 November. When Mitre left in February 1867 Caxias took overall command in the field. He found the army paralysed and sick, and spent months retraining it, re-equipping it with new guns and improving its health service and hygiene. Offensive operations stopped until July 1867, which gave López time to strengthen Humaitá. In Mato Grosso, Corumbá was meanwhile liberated in June 1867.""",
        date=when(1866, 10, end=(1867, 7)),
        camera={"center": [-58.3, -26.9], "zoom": 7.4},
        entities=[ent(*BR, show=True), ent(*CAXIAS, role="Brazilian commander"), ent(*MITRE, role="left command in February 1867"),
                  ent(*PY, show=True)])
    st.state("curupayty", state="held")
    st.state("corumba", state="held")
    st.put("al-army", at=list(TUYUTI), move="retreat")

    st.step("humaita", "The flank march and Humaitá", "July 1867 – July 1868",
        """Caxias set out on 22 July 1867 to turn the left of the Paraguayan fortifications, cut Humaitá from Asunción and force its surrender by siege. The Allies reached Tayí on 2 November, and in early November López struck at the Allied rear in the Second Battle of Tuyutí, where Bernardino Caballero's men broke the Argentine lines but were thrown back with over 2,500 losses against some 500. Brazilian ironclads passed the batteries on 19 February 1868, and Humaitá fell on 25 July after a long siege, though López got most of his army away.""",
        date=when(1867, 7, end=(1868, 7)),
        camera={"center": [-58.0, -26.4], "zoom": 7.0},
        entities=[ent(*BR, show=True), ent(*PY, show=True), ent(*CAXIAS, role="Brazilian commander"),
                  ent("Bernardino Caballero", "Q738679", role="Paraguayan commander")])
    st.state("humaita", state="captured", by="al")
    st.state("route-f", active=True, line=chain(FLANK))
    st.put("al-army", at=list(TAYI), move="march", via=FLANK[1:-1])
    conj(st)
    st.put("py-main", at=list(LOMAS), move="retreat", via=[(-58.1, -26.6), (-57.75, -25.95)])

    st.step("pikysyry", "The Pikysyry maneuver and the Dezembrada", "August – December 1868",
        """Beyond Humaitá López had gathered 12,000 men behind the fortified Pikysyry line. Caxias ordered the Pikysyry maneuver: the army crossed to the west bank, advanced along a road built through the swamps of the Chaco, crossed back at Villeta behind the line, and attacked from the rear in December in what became known as the Dezembrada. His troops were ambushed at Ytororó, but days later the Allies destroyed a Paraguayan division at Avay, and Lomas Valentinas, with the last stronghold at Angostura, fell in the last days of December. On 24 December Caxias called on López to surrender; López refused and fled to Cerro León.""",
        date=when(1868, 8, end=(1868, 12)),
        camera={"center": [-57.9, -25.8], "zoom": 7.6},
        entities=[ent(*BR, show=True), ent(*PY, show=True), ent(*CAXIAS, role="Brazilian commander"),
                  ent("Battle of Lomas Valentinas", "Q5722546", role="the decisive battle"),
                  ent("Battle of Avay", "Q3647744", role="the destruction of a Paraguayan division")])
    st.state("lomas", active=True, state="contested")
    st.state("route-f", line=chain(FLANK, PIKY))
    st.put("al-army", at=list(VILLETA), move="march", via=PIKY[1:-1])
    conj(st)

    st.step("asuncion", "Asunción occupied", "January–August 1869",
        """Brazilian troops under João de Souza da Fonseca Costa occupied the already evacuated capital on 1 January 1869, and Caxias entered on 5 January. He was ill, fainted at mass on 17 January and gave up command the next day. About 30,000 Allied soldiers soon filled the city and looted it. Brazil's envoy José Paranhos arrived on 20 February and helped to set up a provisional government, installed on 15 August. It was in effect a front for the continuing Allied occupation.""",
        date=when(1869, 1, end=(1869, 8)),
        camera={"center": [-57.6, -25.4], "zoom": 8.0},
        entities=[ent(*PY, show=True), ent(*BR, show=True), ent(*CAXIAS, role="entered the city on 5 January"),
                  ent("Asunción", "Q2933", role="the capital")])
    st.state("asuncion", state="captured", by="al")
    st.put("al-army", at=list(ASUNCION), move="march")

    st.step("cerro-cora", "The campaign of the hills and Cerro Corá", "1869 – 1 March 1870",
        """Gaston, Count of Eu, son-in-law of Emperor Pedro II, took over the final operations in 1869 with 21,000 men. López kept up resistance in the hills northeast of the capital, and the battles of Piribebuy and Acosta Ñu cost the Paraguayans more than 5,000 dead. On 1 March 1870 troops under José Antônio Correia da Câmara surprised the last camp at Cerro Corá. Wounded, López was found by the Aquidabán-nigui, refused to surrender and was killed, which ended the war. Allied troops stayed in Paraguay until 1876.""",
        date=when(1869, 9, end=(1870, 3)),
        camera={"center": [-56.7, -24.0], "zoom": 6.2},
        entities=[ent(*PY, show=True), ent(*BR, show=True), ent("Count of Eu", "Q468925", role="Brazilian commander"),
                  ent(*LOPEZ, role="killed at Cerro Corá")])
    st.state("cerro-cora", active=True, state="contested")
    st.state("route-h", active=True, line=chain(HILLS))
    st.put("al-army", at=list(CERRO_CORA), move="pursuit", via=HILLS[1:-1])
    st.put("py-main", at=list(CERRO_CORA), move="retreat", via=[(-57.2, -25.0), (-56.5, -24.0)])
    conj(st)
    st.note(offset(CERRO_CORA, east=0, north=6_000), "López killed, 1 March 1870", "death")

    features = [
        city("asuncion", ASUNCION, "Asunción", name="Asunción", qid="Q2933", kind="city"),
        city("buenos-aires", BUENOS_AIRES, "Buenos Aires", name="Buenos Aires", qid="Q1486", kind="city"),
        city("coimbra", COIMBRA, "Fort Coimbra", name="Fort Coimbra", kind="town"),
        city("corumba", CORUMBA, "Corumbá", name="Corumbá", kind="town"),
        city("corrientes", CORRIENTES, "Corrientes", name="Corrientes", kind="city"),
        city("sao-borja", SAO_BORJA, "São Borja", name="São Borja", kind="town"),
        city("uruguaiana", URUGUAIANA, "Uruguaiana", name="Uruguaiana", kind="town"),
        city("humaita", HUMAITA, "Humaitá", name="Humaitá", kind="town"),
        site("riachuelo", RIACHUELO, "Riachuelo, 11 June 1865", "Battle of Riachuelo", "Q2236812"),
        site("tuyuti", TUYUTI, "Tuyutí, 24 May 1866", "Battle of Tuyutí", "Q3307845"),
        site("curupayty", CURUPAYTY, "Curupayty, 22 September 1866", "Battle of Curupaity", "Q2305019"),
        site("lomas", LOMAS, "Lomas Valentinas, December 1868", "Battle of Lomas Valentinas", "Q5722546"),
        site("cerro-cora", CERRO_CORA, "Cerro Corá, 1 March 1870", "Battle of Cerro Corá", None, conjectural=True),
        march("route-n", "Paraguayan advance up the river, 1864", chain(RIVER_N, RIVER_N2), route_kind="campaign"),
        march("route-s", "Paraguayan squadron to Corrientes, 1865", chain(RIVER_S), route_kind="campaign"),
        march("route-a", "Allied army to the front, 1865–66", chain(ALLY_A, ALLY_B), route_kind="campaign"),
        march("route-e", "Estigarribia into Rio Grande do Sul, 1865", chain(EST), route_kind="campaign"),
        march("route-f", "Caxias' flank march and the Pikysyry maneuver, 1867–68", chain(FLANK, PIKY), route_kind="campaign"),
        march("route-h", "Pursuit through the hills, 1869–70", chain(HILLS), route_kind="campaign"),
        region("mt-occ", "extent", "Paraguayan hold on Mato Grosso", hull(COIMBRA, CORUMBA, COXIM, MIRANDA, NIOAQUE, km=40), side="py"),
    ]
    return st.doc(
        schema=3, slug="paraguayan-war", kind="war",
        entity={"name": "Paraguayan War", "wikidata": "Q58947"},
        title="The Paraguayan War, 1864–1870", date_label="1864–1870", year=1864,
        period={"start": {"year": 1864, "month": 11}, "end": {"year": 1870, "month": 3}},
        camera={"center": [-57.0, -25.5], "zoom": 4.2},
        intro="""The Paraguayan War, or War of the Triple Alliance, was fought between Paraguay and the alliance of Brazil, Argentina and Uruguay from 1864 to 1870, and was the deadliest inter-state war in Latin American history. It grew out of the Uruguayan War and began in late 1864, when Paraguay's president Francisco Solano López broke with Brazil, invaded Brazil's Mato Grosso in December and then attacked Argentina's Corrientes in April 1865. Allied command passed from Bartolomé Mitre to the Marquess of Caxias, and the armies went up the Paraguay River past Humaitá to Asunción. López then fought a guerrilla war in the hills until he was killed on 1 March 1870. Paraguay lost huge numbers of people and about 40 percent of its claimed territory.""",
        outcome="Allied victory: López killed on 1 March 1870, Paraguay occupied until 1876 and stripped of much of its claimed land.",
        uncertainty="""Paraguay's losses are hotly disputed and may never be known. Estimates of its pre-war population range from 300,000 to 1,337,000; its losses run from a possible low of 21,000, 7 percent of the population (Vera Blinn Reber, 1988), to as much as 69 percent of the pre-war population (Thomas Whigham and Barbara Potthast, 1999), and another estimate gives about 300,000 dead out of 500,000 to 525,000 inhabitants. Paraguay's losses are also put at likely 175,000 to 300,000 soldiers and civilians, and the dead of the whole war at 150,000 to 500,000. At Tuyutí Paraguay is given more than 12,000 casualties against 6,000 Allied; George Thompson, a colonel in the Paraguayan army who fought there, gave 6,000 Paraguayan dead and 7,000 wounded against more than 8,000 Allied killed and wounded, and Barreto 6,500 Paraguayans killed against 3,647 Allied casualties. At Curupayty the Allies are given over 8,000 casualties against no more than 250 Paraguayan losses in one account, and around 20 percent of almost 20,000 attackers lost against fewer than a hundred Paraguayans in another. The Second Battle of Tuyutí is dated 3 November 1867 in one account and 7 November 1867 in another, and Flores' death to 1867 in one account and 19 February 1868 in another. All marching and river routes, the Allied assembly at Concordia, the Mato Grosso occupation hull, the point of Humaitá's fort, and the Cerro Corá site are reconstructed or approximate. Unit positions are schematic.""",
        legend=[{"swatch": "#b91c1c", "label": "Paraguayan units and areas", "style": "fill"},
                {"swatch": "#15803d", "label": "Allied units and areas", "style": "fill"},
                {"swatch": "#475569", "label": "Marches and river routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Paraguayan War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Paraguayan_War", "kind": "web"},
                 {"title": "Battle of Riachuelo — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Riachuelo", "kind": "web"},
                 {"title": "Battle of Tuyutí — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Tuyutí", "kind": "web"},
                 {"title": "Battle of Curupayty — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Curupayty", "kind": "web"},
                 {"title": "Venancio Flores — Wikipedia", "url": "https://en.wikipedia.org/wiki/Venancio_Flores", "kind": "web"},
                 {"title": "Battle of Lomas Valentinas — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Lomas_Valentinas", "kind": "web"}],
        sides=[{"id": "py", "name": "Paraguay", "color": "#b91c1c", "polity": {"name": PY[0], "wikidata": PY[1]}},
               {"id": "al", "name": "Triple Alliance", "color": "#15803d", "polity": {"name": BR[0], "wikidata": BR[1]}}],
        units=[{"id": "py-n", "side": "py", "kind": "army", "label": "Barrios' northern force"},
               {"id": "py-s", "side": "py", "kind": "army", "label": "Column in southern Mato Grosso"},
               {"id": "py-fleet", "side": "py", "kind": "fleet", "label": "Paraguayan squadron"},
               {"id": "py-corr", "side": "py", "kind": "army", "label": "Robles' army"},
               {"id": "py-e", "side": "py", "kind": "army", "label": "Estigarribia's force"},
               {"id": "py-main", "side": "py", "kind": "army", "label": "López and the main army"},
               {"id": "al-army", "side": "al", "kind": "army", "label": "Allied army"},
               {"id": "br-fleet", "side": "al", "kind": "fleet", "label": "Brazilian fleet"}],
        features=features,
    )
