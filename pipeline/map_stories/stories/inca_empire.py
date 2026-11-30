"""Inca Empire (Tawantinsuyu), 1438-1536 — map story builder (schema 3, expansion).
Sources: the Wikipedia articles Inca Empire, Battle of Cajamarca and Chanka-Inca War, read through `brief` and `research`;
fact-checked 2026-11-28 against Pachacuti, Topa Inca Yupanqui, Chimor, Battle of the Maule, Huayna Capac, Aleixo Garcia,
Inca Civil War, Atahualpa and Neo-Inca State.
Anchors: Cusco, Cajamarca, Quito, Tumbes, Piura, Chan Chan, Ayacucho, Tiwanaku, Copiapo, Santiago, the Maule, Machu Picchu,
Vilcabamba, Ayaviri, Puno, Juli, Desaguadero, Tarabuco, Corumba, Ollantaytambo and Vitcos from their P625 points.
Reconstructed: every march route, the Chanka homeland (Apurimac, no point), the growing extent areas, Pizarro's overland
leg, Garcia's line between the article's waypoints and the civil-war moves."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

CUSCO = (-71.979, -13.517)
ANDAHUAYLAS = (-73.37, -13.66)      # stand-in for the Chanka lands in Apurimac (conjectural)
MACHU = (-72.546, -13.163)
AYACUCHO = (-74.226, -13.160)
JAUJA = (-75.50, -11.775)
PACHACAMAC = (-76.906, -12.252)
AYAVIRI = (-70.590, -14.882)        # Pachacuti beat the Colla here (Pachacuti article)
JULIACA = (-70.127, -15.491)
PUNO = (-70.024, -15.843)
ILAVE = (-69.635, -16.087)
JULI = (-69.459, -16.213)
DESAGUADERO = (-69.047, -16.565)    # Rowe's limit of Pachacuti's conquests
TARABUCO = (-64.915, -19.183)       # the Inca outpost Garcia's raid plundered
CONCEPCION_PY = (-57.441, -23.403)
FUERTE_OLIMPO = (-57.871, -21.038)
CORUMBA_S = (-57.70, -19.15)        # "a few miles south of" Corumba (-57.653, -19.009)
CHARAGUA = (-63.201, -19.792)       # Chaco edge below the Andes (reconstructed waypoint)
OLLANTAYTAMBO = (-72.263, -13.258)
VITCOS = (-72.95, -13.10)
ATUNTAQUI = (-78.214, 0.333)        # founded by Huayna Capac
HUANCABAMBA = (-79.451, -5.239)     # highland waypoints west of the Chinchipe valley, where the Shuar stopped the Inca
AYABACA = (-79.715, -4.640)
LOJA = (-79.205, -3.991)
CAJAMARCA = (-78.517, -7.157)
CHANCHAN = (-79.074, -8.106)
TOMEBAMBA = (-79.021, -2.893)
QUITO = (-78.512, -0.220)
BORDER_N = (-77.5, 0.9)             # conjectural: the south-west tip of Colombia
TUMBES = (-80.460, -3.571)
PIURA = (-80.627, -5.197)
PUNA = (-80.30, -2.87)              # just off the west shore of Puna island
PANAMA = (-79.52, 8.98)
TITICACA = (-69.376, -15.760)
TIWANAKU = (-68.68, -16.553)
COCHABAMBA = (-66.168, -17.401)
SALTA = (-65.41, -24.79)
COPIAPO = (-70.332, -27.366)
SANTIAGO = (-70.651, -33.438)
MAULE = (-71.698, -35.570)          # P625 of the Battle of the Maule
VILCABAMBA = (-73.206, -12.903)
ASUNCION = (-57.64, -25.28)

INCA = ("Tawantinsuyu", "Q28573")
SPAIN = ("Spanish Empire", "Q80702")

L_CHANKA = [CUSCO, (-72.7, -13.6), ANDAHUAYLAS]
L_SOUTH1 = [CUSCO, (-71.3, -14.3), AYAVIRI, JULIACA, PUNO, ILAVE, JULI, DESAGUADERO]
L_NORTH1 = [CUSCO, (-73.0, -13.2), AYACUCHO, (-75.2, -12.3), JAUJA]
L_NORTH2 = [JAUJA, (-76.5, -9.8), (-77.6, -8.4), CAJAMARCA]
L_CHIMOR = [CAJAMARCA, (-78.8, -7.6), CHANCHAN]
L_SOUTH2 = [DESAGUADERO, TIWANAKU, COCHABAMBA, (-66.8, -21.0), SALTA, (-68.2, -24.0), COPIAPO, (-70.7, -30.5), SANTIAGO, MAULE]
L_QUITO = [CAJAMARCA, (-79.4, -5.6), (-79.3, -4.2), TOMEBAMBA, (-78.9, -1.5), QUITO]
L_SEA = [PANAMA, (-79.75, 7.3), (-80.9, 4.0), (-80.6, 0.5), (-81.3, -1.0), (-81.3, -2.4), PUNA, (-80.55, -3.45), TUMBES]
L_PIZ = [TUMBES, PIURA, (-79.6, -5.9), (-79.1, -6.6), CAJAMARCA]
L_GARCIA = [ASUNCION, CONCEPCION_PY, FUERTE_OLIMPO, CORUMBA_S, (-60.0, -19.4), (-61.8, -19.6), CHARAGUA, TARABUCO]


def build() -> dict:
    st = Story()
    core = [CUSCO, MACHU, ANDAHUAYLAS]
    ext2 = core + [AYACUCHO, TITICACA, PUNO, DESAGUADERO]
    # The central Andes north of Ayacucho as a second hull, so the drawn lands stay off the montana east of Jauja.
    ext3a = merge_rings(hull(*ext2, km=40), hull(AYACUCHO, JAUJA, PACHACAMAC, CAJAMARCA, km=40))
    ext3 = merge_rings(hull(*ext2, km=40), hull(AYACUCHO, JAUJA, PACHACAMAC, CAJAMARCA, CHANCHAN, km=40))
    # The north (Ecuador) as its own hulls, so the drawn lands stay off the Amazon lowlands east of the Andes.
    # The highland strip runs west of the Chinchipe valley, built from short hulls so it stays concave there.
    spine = [CAJAMARCA, HUANCABAMBA, AYABACA, LOJA, TOMEBAMBA, (-78.9, -1.5), QUITO]
    north_hi = merge_rings(*[hull(a, b, km=30) for a, b in zip(spine, spine[1:])])
    north_coast = merge_rings(north_hi, hull(CAJAMARCA, CHANCHAN, PIURA, HUANCABAMBA, km=30),
                              hull(PIURA, TUMBES, AYABACA, HUANCABAMBA, km=30),
                              hull(TUMBES, AYABACA, LOJA, TOMEBAMBA, km=30), hull(TUMBES, TOMEBAMBA, QUITO, km=35))
    north_far = merge_rings(north_coast, hull(QUITO, ATUNTAQUI, BORDER_N, km=30))
    south = [TITICACA, DESAGUADERO, TIWANAKU, COCHABAMBA, TARABUCO, SALTA, COPIAPO, SANTIAGO, MAULE]

    st.step("chanka", "Pachacuti and the Chanka war", "1438",
            """Cusco began as a small highland city-state, spreading its influence into the Sacred Valley by battles, marriages and alliances. In the traditional story the Chanka attacked Cusco; after beating them there, the Inca armies marched into Chanka territory, in what is now Apurimac, and defeated them at Yahuarpampa. The victor, Cusi Yupanqui, took the name Pachacuti, the turn of the world, became the ninth ruler and began the expansion that made Cusco an empire, in 1438 by John Rowe's dating. The war is semi-legendary and its date unknown.""",
            date=when(1438, end=(1438, 12)), camera={"center": [-73.0, -13.5], "zoom": 6.0},
            entities=[ent(*INCA, role="the realm Cusco became", show=True),
                      ent("Pachacútec", "Q213758", role="ruler of Cusco"),
                      ent("Chanka–Inca War", "Q5643516", role="semi-legendary war")])
    st.state("extent", active=True, area=hull(*core, km=40))
    st.state("cusco", active=True)
    st.state("chanka-route", active=True, line=chain(L_CHANKA))
    st.put("pachacuti", start=list(CUSCO), at=list(ANDAHUAYLAS), move="march", via=L_CHANKA[1:-1])
    conj(st)
    st.state("chanka-land", active=True)

    st.step("south-core", "Machu Picchu and the highland core", "1438-1463",
            """Pachacuti reorganised the kingdom of Cusco as Tawantinsuyu, the four parts, with the Sapa Inca at the head and four provincial governments: Chinchaysuyu to the north-west, Antisuyu north-east, Kuntisuyu south-west and Qullasuyu south-east. He sent spies ahead, then envoys with textiles, and most peoples submitted; those who refused were conquered and their rulers executed. Machu Picchu is thought to be his work. Among his first targets were the Colla and Lupaca of Lake Titicaca: he beat the Colla at Ayaviri, and Rowe puts his border at the Desaguadero river.""",
            date=when(1438, end=(1463, 12)), camera={"center": [-71.5, -14.5], "zoom": 5.6},
            entities=[ent(*INCA, show=True), ent("Pachacútec", "Q213758", role="reorganised the state"),
                      ent("Machu Picchu", "Q676203", role="royal estate"),
                      ent("Cusco", "Q5582862", role="capital")])
    st.state("extent", area=hull(*ext2, km=45))
    st.state("machu", active=True)
    st.state("south-route", active=True, line=chain(L_SOUTH1))
    st.put("pachacuti", at=list(DESAGUADERO), move="march", via=[CUSCO] + L_SOUTH1[1:-1])
    conj(st)

    st.step("north", "Topa Inca marches north", "1463-1470",
            """Pachacuti made his son Topa Inca Yupanqui co-ruler and commander after another son, Amaru Yupanqui, almost led the Inca forces to defeat in a revolt. Pachacuti's general Capac Yupanqui had already campaigned north through the central Andes as far as the Cajamarca chiefdom. From 1463, in Rowe's dating, Topa Inca led the northern wars, subduing Hatun Xauxa (Jauja), the Bombon plateau and Huaylas, and other campaigns went on into what is now Ecuador, where he rebuilt Quito. The route and order drawn here are reconstructed.""",
            date=when(1463, end=(1470, 12)), camera={"center": [-76.0, -9.0], "zoom": 4.8},
            entities=[ent(*INCA, show=True), ent("Túpac Inca Yupanqui", "Q311415", role="commander and heir")])
    st.hide("pachacuti")
    st.state("extent", area=ext3a)
    st.state("north-region", active=True, area=north_hi)
    st.state("north-route", active=True, line=chain(L_NORTH1, L_NORTH2))
    st.put("topa", start=list(CUSCO), at=list(CAJAMARCA), move="march", via=(L_NORTH1 + L_NORTH2)[1:-1])
    conj(st)
    st.state("cajamarca", active=True)

    st.step("chimor", "The fall of Chimor", "c. 1470",
            """Topa Inca's most important conquest was the kingdom of Chimor, the Incas' only serious rival for the coast, which held the north coast round its capital Chan Chan. Using Cajamarca as his base, he struck from the mountains and forced the Chimu ruler Minchancaman to surrender by cutting the Moche river canals that watered Chan Chan. Minchancaman was taken to Cusco. The Chimor article dates the conquest to around 1470 but says it was only nearly complete when Huayna Capac took the throne in 1493; the Topa Inca article puts the capture of Chan Chan before 1471.""",
            date=when(1470, end=(1470, 12)), camera={"center": [-77.8, -8.0], "zoom": 6.0},
            entities=[ent(*INCA, show=True), ent("Chimor", "Q581741", role="coastal rival, conquered", show=True),
                      ent("Túpac Inca Yupanqui", "Q311415", role="commander")])
    st.state("extent", area=ext3)
    st.state("north-region", area=north_coast)
    st.state("chimor-route", active=True, line=chain(L_CHIMOR))
    st.put("topa", at=list(CHANCHAN), move="march", via=L_CHIMOR[1:-1])
    conj(st)
    st.state("chanchan", active=True, state="captured", by="inca")

    st.step("south", "Topa Inca rules and the road south", "1471-1493",
            """Pachacuti died in 1471 and Topa Inca ruled alone until 1493. In the traditional account, from Garcilaso de la Vega, his general Sinchiruca subdued northern Chile, Copiapo, Coquimbo and the Maipo valley round modern Santiago, then sent 20,000 men to the Maule, where the Mapuche and their allies fought them for three days without result and the advance south stopped. Osvaldo Silva agrees the battle was indecisive but dates it to about 1532, and argues that the Incas lacked the incentive to conquer a non-urban society. The routes are reconstructed.""",
            date=when(1471, end=(1493, 12)), camera={"center": [-69.0, -24.0], "zoom": 3.9},
            entities=[ent(*INCA, show=True), ent("Túpac Inca Yupanqui", "Q311415", role="Sapa Inca"),
                      ent("Battle of the Maule", "Q2339983", role="southern limit"),
                      ent("Mapuche", "Q178484", role="resisted the advance")])
    st.state("south-region", active=True, area=hull(*south, km=35))
    st.state("south-route2", active=True, line=chain(L_SOUTH2))
    st.state("maule", active=True)
    st.hide("topa")
    st.put("topa-south", start=list(CUSCO), at=list(MAULE), move="march", via=L_SOUTH1[1:] + L_SOUTH2[1:-1])
    conj(st)

    st.step("north-far", "Huayna Capac and the northern frontier", "1493-1527",
            """Topa Inca died about 1493. His son Huayna Capac added a small portion of land in what is now Ecuador, reaching into southern Colombia, and spent most of his time there: he rebuilt Quito as a second capital beside Cusco and hoped to make Tomebamba, where he was born, a northern stronghold. At its height the empire spanned modern Peru, western and south-central Bolivia, western Ecuador, the south-west tip of Colombia, north-west Argentina and Chile north of the Maule. In 1527 his push into the Amazon basin near the Chinchipe river was stopped by the Shuar.""",
            date=when(1493, end=(1527, 12)), camera={"center": [-76.5, -4.0], "zoom": 4.4},
            entities=[ent(*INCA, show=True), ent("Huayna Capac", "Q311433", role="Sapa Inca")])
    st.hide("topa")
    st.hide("topa-south")
    st.state("north-region", area=north_far)
    st.state("quito-route", active=True, line=chain(L_QUITO))
    st.put("huayna", start=list(CUSCO), at=list(QUITO), move="march", via=[AYACUCHO, JAUJA] + L_QUITO[:-1])
    conj(st)
    st.state("quito", active=True)
    st.state("tomebamba", active=True)

    st.step("garcia", "First strangers from the east", "1524",
            """In 1524 the Portuguese castaway Aleixo Garcia, who had lived in Brazil for eight years, joined a Guarani invasion of the Inca lands. An army of 2,000 gathered at the future site of Asuncion, followed the Paraguay river north, crossed it a few miles south of present-day Corumba, then went west across the northern Gran Chaco and climbed into the Andes to plunder Tarabuco, a rich Inca outpost in modern Bolivia. Garcia and a few companions were the first Europeans known to enter the empire. He was murdered by the Guarani in late 1525. The line drawn is a reconstruction.""",
            date=when(1524, end=(1525, 12)), camera={"center": [-61.3, -21.8], "zoom": 4.7},
            entities=[ent(*INCA, show=True), ent("Aleixo Garcia", "Q578479", role="first European to reach the empire")])
    st.hide("huayna")
    st.put("garcia", start=list(ASUNCION), at=list(TARABUCO), move="explore", via=L_GARCIA[1:-1])
    conj(st)
    st.state("garcia-route", active=True, line=chain(L_GARCIA))

    st.step("plague", "The death of Huayna Capac", "1527",
            """Huayna Capac died in Quito in 1527. European diseases may have spread south from Central America ahead of the Spaniards, helped by the Inca roads, and an epidemic in the 1520s may have killed him, his designated heir Ninan Cuyochi and many subjects. This is disputed: the earliest written accounts do not agree on his illness, Francisco de Xerez calls it only that disease, and no description of his mummy mentions smallpox scars. By some accounts he split the realm, Quito to Atahualpa and Cusco to Huascar; the succession was soon fought over.""",
            date=when(1527, end=(1528, 12)), camera={"center": [-77.0, -3.0], "zoom": 4.4},
            entities=[ent(*INCA, show=True), ent("Huayna Capac", "Q311433", role="died without a settled heir"),
                      ent("Smallpox", "Q12214", role="possible cause")])
    st.hide("garcia")
    st.state("plague-note", active=True)
    st.note(QUITO, "Huayna Capac dies at Quito, 1527", "death")

    st.step("civil-war", "Huascar and Atahualpa", "1529-1532",
            """The war of succession between Huascar, who held Cusco, and Atahualpa, whose base was Quito, began in 1529; unrest in newly conquered lands added to the strain. Huascar struck first and took Atahualpa at Tomebamba, but he escaped and beat Huascar's army near Ambato. Atahualpa then moved south to Cajamarca while his generals fought their way to Cusco, and Huascar was captured near the city in 1532. Atahualpa's camp at Cajamarca is put at nearly 80,000 veterans of the war. The troop moves drawn here are simplified.""",
            date=when(1529, end=(1532, 4)), camera={"center": [-76.5, -7.0], "zoom": 4.3},
            entities=[ent(*INCA, show=True), ent("Inca civil war", "Q1763918", role="war of succession"),
                      ent("Huáscar", "Q213749", role="ruler at Cusco"), ent("Atahualpa", "Q179577", role="ruler from the north")])
    st.hide("huayna")
    st.state("plague-note", active=False)
    st.put("atahualpa", start=list(QUITO), at=list(CAJAMARCA), move="march", via=L_QUITO[::-1][1:-1])
    conj(st)
    st.put("huascar", start=list(CUSCO), at=list(CUSCO))

    st.step("landing", "Pizarro reaches Tumbes and Piura", "1531-1532",
            """Spaniards led by Francisco Pizarro had reached Inca lands by 1526, and in July 1529 the crown granted Pizarro a charter to conquer Peru as its governor. By one account his new expedition landed on Puna island, near modern Guayaquil, in January 1531; the first battle with the Inca was fought at Puna, and the Spaniards then occupied Tumbes, where they heard of the civil war. In 1532 Pizarro founded San Miguel de Piura and marched inland with 168 men. Hernando de Soto went ahead and brought back an invitation to meet Atahualpa. The voyage from Panama is drawn in outline.""",
            date=when(1531, 1, end=(1532, 9)), camera={"center": [-79.5, -2.0], "zoom": 4.6},
            entities=[ent(*SPAIN, role="the crown behind the venture", show=True),
                      ent("Francisco Pizarro", "Q44741", role="governor and captain"),
                      ent(*INCA, show=True)])
    st.state("sea-route", active=True, line=chain(sea_chain(L_SEA)))
    st.put("pizarro", start=list(PANAMA), at=list(TUMBES), move="sail", via=L_SEA[1:-1])
    conj(st)
    st.hide("huascar")
    st.state("piura", active=True, state="founded", by="spain")
    st.state("tumbes", active=True)

    st.step("cajamarca", "Cajamarca, 16 November 1532", "November 1532",
            """Pizarro's men climbed from the coast unopposed and reached Cajamarca on 15 November 1532. Next day Atahualpa left most of his army outside the town and entered the plaza with several thousand attendants, put at 5,000 to over 7,000, unarmed or lightly armed. Friar Vicente de Valverde called on him to accept Christianity and the Spanish king; whether the formal Requerimiento was read is disputed. When Atahualpa refused, the Spaniards attacked from hiding with guns and horses, killed thousands of his counsellors and attendants, put his army outside to flight and took him hostage.""",
            date=when(1532, 11, end=(1532, 11)), camera={"center": [-78.8, -6.5], "zoom": 5.8},
            entities=[ent(*SPAIN, role="invaders", show=True), ent(*INCA, show=True),
                      ent("Capture of Atahualpa at Cajamarca", "Q1425362", role="the ambush"),
                      ent("Atahualpa", "Q179577", role="captured"), ent("Francisco Pizarro", "Q44741", role="leader")])
    st.state("piz-route", active=True, line=chain(L_PIZ))
    st.put("pizarro", at=list(CAJAMARCA), move="march", via=L_PIZ[1:-1])
    conj(st)
    st.state("cajamarca-battle", active=True)

    st.step("ransom", "Ransom and death of Atahualpa", "1533",
            """Atahualpa offered to fill the room where he was held once with gold and twice with silver. The ransom was paid, but Pizarro did not free him; the early chroniclers record no Spanish promise to do so. During the captivity Huascar was killed elsewhere. The Spaniards said it was on Atahualpa's order, and after a mock trial on that and other charges they executed him in 1533. By one account many of the peoples under Inca rule welcomed the invaders as liberators, and local lords called kurakas went on serving the new masters.""",
            date=when(1533, 7, end=(1533, 8)), camera={"center": [-76.0, -9.0], "zoom": 4.4},
            entities=[ent(*SPAIN, show=True), ent(*INCA, show=True),
                      ent("Atahualpa", "Q179577", role="executed"), ent("Huáscar", "Q213749", role="killed"),
                      ent("Francisco Pizarro", "Q44741", role="held and executed him")])
    st.state("cajamarca", state="captured", by="spain")
    st.put("atahualpa", state="killed")
    st.note(CAJAMARCA, "Atahualpa executed, 1533", "death")

    st.step("neo-inca", "Cusco and the Vilcabamba refuge", "1536-1537",
            """The Spaniards installed Atahualpa's brother Manco Inca Yupanqui, who cooperated for a time. Mistreated, he escaped, raised an army and laid siege to Cusco early in 1536, using the Spaniards' feud over the city. After ten months he fell back to Ollantaytambo and in 1537 withdrew by Vitcos to Vilcabamba, where he founded the Neo-Inca State. Its last stronghold fell in 1572 and his son Topa Amaru was executed. Spanish officials turned the Inca mita labour system to colonial ends, above all in the Potosi silver mine.""",
            date=when(1536, end=(1537, 12)), camera={"center": [-72.6, -13.2], "zoom": 6.6},
            entities=[ent(*SPAIN, show=True), ent("Neo-Inca State", "Q10715354", role="refuge state"),
                      ent("Cusco", "Q5582862", role="besieged 1536-1537")])
    st.hide("atahualpa")
    st.hide("pizarro")
    st.state("cusco", state="captured", by="spain")
    st.state("vilcabamba", active=True)
    st.put("manco", start=list(CUSCO), at=list(VILCABAMBA), move="march", via=[OLLANTAYTAMBO, VITCOS])
    conj(st)

    features = [
        city("cusco", CUSCO, "Cusco", name="Cusco", qid="Q5582862", kind="city"),
        city("cajamarca", CAJAMARCA, "Cajamarca", name="Cajamarca", kind="city"),
        city("chanchan", CHANCHAN, "Chan Chan", name="Chimor's capital", kind="city"),
        city("quito", QUITO, "Quito", name="Quito", kind="city"),
        city("tomebamba", TOMEBAMBA, "Tomebamba", name="Tomebamba", kind="city"),
        city("piura", PIURA, "Piura", name="Piura", kind="port"),
        city("tumbes", TUMBES, "Tumbes", name="Tumbes", kind="port"),
        city("vilcabamba", VILCABAMBA, "Vilcabamba", name="Vilcabamba", kind="city"),
        site("machu", MACHU, "Machu Picchu", "Machu Picchu", "Q676203"),
        site("chanka-land", ANDAHUAYLAS, "Chanka lands (approx.)", "Chanka lands", None, conjectural=True),
        site("maule", MAULE, "Battle of the Maule", "Battle of the Maule", "Q2339983"),
        site("cajamarca-battle", CAJAMARCA, "Cajamarca, 1532", "Capture of Atahualpa at Cajamarca", "Q1425362"),
        site("plague-note", QUITO, "Possible epidemic, 1520s", "Epidemic", None),
        march("chanka-route", "Pachacuti against the Chanka", chain(L_CHANKA), route_kind="campaign"),
        march("south-route", "Pachacuti to Lake Titicaca", chain(L_SOUTH1), route_kind="campaign"),
        march("north-route", "Topa Inca to Cajamarca", chain(L_NORTH1, L_NORTH2), route_kind="campaign"),
        march("chimor-route", "Topa Inca to Chan Chan", chain(L_CHIMOR), route_kind="campaign"),
        march("south-route2", "Road to the Maule", chain(L_SOUTH2), route_kind="campaign"),
        march("quito-route", "Huayna Capac north", chain(L_QUITO), route_kind="campaign"),
        march("garcia-route", "Aleixo Garcia, 1524", chain(L_GARCIA), route_kind="campaign"),
        march("sea-route", "Pizarro's voyage, 1531", sea_chain(L_SEA), route_kind="voyage"),
        march("piz-route", "Pizarro to Cajamarca", chain(L_PIZ), route_kind="campaign"),
        region("extent", "extent", "Inca lands (approximate)", hull(*core, km=40), side="inca", conjectural=True),
        region("south-region", "extent", "Southern lands (approximate)", hull(*south, km=35), side="inca", conjectural=True),
        region("north-region", "extent", "Northern lands (approximate)", north_hi, side="inca", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="inca-empire", kind="expansion",
        entity={"name": "Tawantinsuyu", "wikidata": "Q28573"},
        title="The Inca Empire, 1438-1533", date_label="1438-1537", year=1438,
        period={"start": {"year": 1438}, "end": {"year": 1537}},
        camera={"center": [-74.0, -12.0], "zoom": 3.6},
        intro="From 1438, in the standard dating, the small Cusco state under Pachacuti grew into the largest empire of pre-Columbian America, joining the Andean highlands, valleys, the Pacific coast and the southern valleys under one system of roads, labour tribute and provincial governors. Pachacuti and his son Topa Inca pushed to Lake Titicaca, the north coast, Ecuador and central Chile. Huayna Capac's death and a war between his sons had weakened the realm when Francisco Pizarro's small party reached Cajamarca in 1532. This story follows the expansion along the Andes and the Spanish seizure of the Inca ruler, then the refuge at Vilcabamba.",
        outcome="The Spaniards captured Atahualpa in 1532 and executed him in 1533. Manco Inca's siege of Cusco failed, and a rump Neo-Inca State held out at Vilcabamba until 1572.",
        uncertainty="Dates before the Spanish arrival come from later traditions and follow John Rowe's standard chronology (Pachacuti 1438-1471, Topa Inca in command from 1463); others are earlier. The Chanka war is semi-legendary and its date unknown (Rowe 1438, del Busto 1424-1425). Chimor's conquest is dated around 1470 and was only nearly complete by 1493. Tradition puts the Maule battle in Topa Inca's reign (1471-1493), Osvaldo Silva about 1532. The cause of Huayna Capac's death is disputed. The sources differ on Pizarro's landing (January 1531 or 1532), Piura's founding (July or September 1532), Atahualpa's execution (26 July or August 1533) and whether Manco retook Cusco in 1536 or only besieged it. All march routes, the Chanka lands and the civil-war moves are reconstructed; the extent areas are rough hulls round named places, not borders.",
        legend=[{"swatch": "#b45309", "label": "Inca marches and lands (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Spanish voyage and march", "style": "line"},
                {"swatch": "#f59e0b", "label": "Inca extent (approximate)", "style": "fill"}],
        sources=[{"title": "Inca Empire - Wikipedia", "url": "https://en.wikipedia.org/wiki/Inca_Empire", "kind": "web"},
                 {"title": "Battle of Cajamarca - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Cajamarca", "kind": "web"},
                 {"title": "Chanka-Inca War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Chanka%E2%80%93Inca_War", "kind": "web"},
                 {"title": "Pachacuti - Wikipedia", "url": "https://en.wikipedia.org/wiki/Pachacuti", "kind": "web"},
                 {"title": "Topa Inca Yupanqui - Wikipedia", "url": "https://en.wikipedia.org/wiki/Topa_Inca_Yupanqui", "kind": "web"},
                 {"title": "Chimor - Wikipedia", "url": "https://en.wikipedia.org/wiki/Chimor", "kind": "web"},
                 {"title": "Battle of the Maule - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Maule", "kind": "web"},
                 {"title": "Huayna Capac - Wikipedia", "url": "https://en.wikipedia.org/wiki/Huayna_Capac", "kind": "web"},
                 {"title": "Aleixo Garcia - Wikipedia", "url": "https://en.wikipedia.org/wiki/Aleixo_Garcia", "kind": "web"},
                 {"title": "Inca Civil War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Inca_Civil_War", "kind": "web"},
                 {"title": "Atahualpa - Wikipedia", "url": "https://en.wikipedia.org/wiki/Atahualpa", "kind": "web"},
                 {"title": "Neo-Inca State - Wikipedia", "url": "https://en.wikipedia.org/wiki/Neo-Inca_State", "kind": "web"}],
        sides=[{"id": "inca", "name": "Inca", "color": "#b45309", "polity": {"name": INCA[0], "wikidata": INCA[1]}},
               {"id": "spain", "name": "Spanish", "color": "#b91c1c", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}},
               {"id": "other", "name": "Others", "color": "#475569"}],
        units=[{"id": "pachacuti", "side": "inca", "kind": "army", "label": "Pachacuti's army"},
               {"id": "topa", "side": "inca", "kind": "army", "label": "Topa Inca's army"},
               {"id": "topa-south", "side": "inca", "kind": "army", "label": "Topa Inca's southern army"},
               {"id": "huayna", "side": "inca", "kind": "army", "label": "Huayna Capac's court and army"},
               {"id": "atahualpa", "side": "inca", "kind": "army", "label": "Atahualpa's army"},
               {"id": "huascar", "side": "inca", "kind": "army", "label": "Huascar's forces"},
               {"id": "manco", "side": "inca", "kind": "group", "label": "Manco Inca and followers"},
               {"id": "garcia", "side": "other", "kind": "expedition", "label": "Aleixo Garcia's party"},
               {"id": "pizarro", "side": "spain", "kind": "expedition", "label": "Pizarro's party"}],
        features=features,
    )
