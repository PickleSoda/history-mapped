"""Spanish conquest of the Aztec Empire, 1519-1521 — map story builder (schema 3, campaign).
Sources: Wikipedia 'Spanish conquest of the Aztec Empire' (brief and sections on the expeditions, Veracruz, Tlaxcala,
Cholula, Tenochtitlan, Narvaez, the retreat and the siege), plus 'La Noche Triste', 'Battle of Otumba',
'Fall of Tenochtitlan', 'Paso de Cortés', 'Veracruz' and 'Tlaxcala (Nahua state)'.
Anchors: Tenochtitlan, Cholula, Cempoala, Texcoco, Santiago de Cuba, Trinidad, the Battle of Otumba and Paso de Cortés
from their P625; Tlaxcala from the P625 of Quiahuiztlan, one of its four altepetl (the state's own P625 is a
centroid ~14 km off); Tepeaca and Veracruz from OSM places.
Reconstructed: every march line, the Gulf voyage, the Tlacopan causeway point, the regions. Villa Rica sits at the
landing beach (the Veracruz article's founding site); its June move to a beach near Quiahuiztlan is not drawn."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, sea_chain, city, conj, hull, march, region, site

SANTIAGO = (-75.829, 20.022)
TRINIDAD = (-79.967, 21.80)
CAPE_SANANTONIO = (-84.95, 21.87)
COZUMEL_N = (-86.95, 20.63)        # channel off the north end of Cozumel
COZUMEL = (-86.99, 20.50)          # call at Cozumel: off the island's west shore (anchorage reconstructed)
VERACRUZ_COAST = (-96.15, 19.20)
VILLA_RICA = (-96.14, 19.19)       # Villa Rica at the landing beach, founded in Holy Week 1519 (approximate)
COAST_N = (-96.34, 19.34)          # coast road waypoint between the landing and Cempoala
TOTONAC_S = (-96.40, 19.35)        # southern vertex of the Totonac hull
CEMPOALA = (-96.404, 19.447)
JALAPA = (-96.92, 19.54)
PASS = (-97.2, 19.6)
ZAUTLA = (-97.6, 19.75)
TLAXCALA = (-98.238, 19.326)
TLAX_FIELD = (-98.0, 19.6)         # the September 1519 battles north-east of Tlaxcala (schematic)
CHOLULA = (-98.301, 19.057)
POPO_PASS = (-98.647, 19.087)
AMECAMECA = (-98.77, 19.12)
TENOCHTITLAN = (-99.131, 19.435)
TLACOPAN = (-99.19, 19.46)
OTUMBA = (-98.7547, 19.6969)
TEXCOCO = (-98.897, 19.529)
TEPEACA = (-97.90, 18.968)
IZTAPALAPA = (-99.093, 19.359)
COYOACAN = (-99.162, 19.350)
XOCHIMILCO = (-99.105, 19.263)

SEA1 = [SANTIAGO, (-77.8, 19.6), TRINIDAD, (-83.0, 21.2), CAPE_SANANTONIO, COZUMEL_N, COZUMEL, (-86.6, 21.2), (-87.0, 21.8),
        (-90.0, 21.5), (-93.0, 19.3), (-95.0, 19.0), VERACRUZ_COAST]   # round Cabo Cruz, south of the Isla de la Juventud
L_COAST = [VERACRUZ_COAST, COAST_N, CEMPOALA]
L_TLAX = [CEMPOALA, JALAPA, PASS, ZAUTLA, TLAXCALA]
L_CHOL = [TLAXCALA, CHOLULA]
L_TENO = [CHOLULA, POPO_PASS, AMECAMECA, (-98.95, 19.3), IZTAPALAPA, TENOCHTITLAN]
L_NARV = [TENOCHTITLAN, (-98.9, 19.3), TLAXCALA, PASS, CEMPOALA]
L_BACK = [CEMPOALA, PASS, TLAXCALA, (-98.9, 19.3), TENOCHTITLAN]
L_NOCHE = [TENOCHTITLAN, TLACOPAN]
ROUND_ZUMPANGO = [(-99.20, 19.62), (-99.21, 19.76), (-99.13, 19.86)]   # round the north end of Lake Zumpango
L_FLEE = [TLACOPAN, *ROUND_ZUMPANGO, OTUMBA, (-98.4, 19.55), TLAXCALA]
L_TEX = [TLAXCALA, (-98.55, 19.5), TEXCOCO]

SP = ("Governorate of Cuba", "Q5589753")
SPAIN = ("Habsburg Spain", "Q600093")
AZ = ("Aztec Empire", "Q2608489")
TX = ("Tlaxcala", "Q614072")


def build() -> dict:
    st = Story()
    cortes = ent("Hernán Cortés", "Q7326", role="captain-general")

    st.step("sail", "Cortés sails from Cuba", "February 1519", """Governor Diego Velázquez of Cuba had signed an agreement in October 1518 that limited Hernán Cortés to exploration and trade. Cortés, who had put much of his own fortune into the venture, sailed from Santiago de Cuba to Trinidad. Velázquez, now suspicious, sent orders to hold the fleet, but Cortés sailed on and left Cuba on 10 February 1519. His ships called at Cozumel and went round the tip of Yucatán, the coast where Córdoba had heard talk of gold and met hard fighting in 1517, and which Grijalva had followed in 1518. The exact track is reconstructed here from the known landfalls.""",
            date=when(1519, 2, end=(1519, 4)), camera={"center": [-86.0, 21.0], "zoom": 4.2},
            entities=[ent(*SP, role="Velázquez's colony, where the expedition began"), cortes,
                      ent("Diego Velázquez de Cuéllar", "Q310566", role="governor of Cuba")])
    st.state("sea-route", active=True, line=sea_chain(SEA1))
    st.state("santiago", active=True)
    st.state("trinidad", active=True)
    st.put("fleet", start=list(SANTIAGO), at=list(VERACRUZ_COAST), move="sail", via=SEA1[1:-1])
    conj(st)

    st.step("villa-rica", "Villa Rica and the Totonac revolt", "April–July 1519", """Cortés landed in Holy Week 1519 on the coast of what is now Veracruz and founded La Villa Rica de la Vera Cruz. Its town council promptly named him captain-general and chief justice, a legal device that cut him free of Velázquez. Envoys of Moctezuma came with gifts. In early June the company moved to a beach near Quiahuiztlan. At Cempoala the Totonac chiefs listened to Cortés and turned against Aztec rule, and five of Moctezuma's tax collectors were seized. The Totonacs helped build the town, the base for everything that followed.""",
            date=when(1519, 4, end=(1519, 7)), camera={"center": [-96.6, 19.4], "zoom": 7.4},
            entities=[cortes, ent("Cempoala", "Q1053364", role="Totonac city that joined Cortés"),
                      ent(*AZ, role="empire whose tribute the Totonacs shed", show=True)])
    st.state("villa-rica", active=True, state="founded")
    st.state("cempoala", active=True)
    st.state("coast-route", active=True, line=chain(L_COAST))
    st.put("army", start=list(VERACRUZ_COAST), at=list(CEMPOALA), move="march", via=L_COAST[1:-1])
    st.hide("fleet")
    st.state("totonac", active=True, area=hull(CEMPOALA, TOTONAC_S, (-96.7, 19.8), (-97.4, 20.2), km=25))

    st.step("scuttle", "The fleet is scuttled; the march inland", "August 1519", """Men loyal to Velázquez planned to take a ship and flee to Cuba. Cortés condemned two of the leaders to be hanged, had two more lashed and the foot of another mutilated, then scuttled his ships. The popular tale that he burned them stems from later retelling. With no road home, the Spaniards set off for Tenochtitlan with 40 Cempoalan warrior chiefs and at least 200 other men to drag the cannon and carry supplies. The climb into the cold, wet highlands hurt the coast-bred Cempoalans badly.""",
            date=when(1519, 8), camera={"center": [-97.3, 19.5], "zoom": 7.0},
            entities=[cortes, ent("La Malinche", "Q230314", role="interpreter")])
    st.state("coast-route", line=chain(L_COAST, L_TLAX))
    st.put("army", at=list(ZAUTLA), move="march", via=[JALAPA, PASS])
    st.put("allies", start=list(CEMPOALA), at=list(ZAUTLA), move="march", via=[JALAPA, PASS])
    st.state("cempoala", state="held")

    st.step("tlaxcala-war", "Fighting the Tlaxcalans", "2–5 September 1519", """The Otomi first, and then the Tlaxcalans, fought the Spaniards in three battles between 2 and 5 September 1519. Díaz recalled that the enemy surrounded the column on every side. Tlaxcala was a confederacy of some two hundred towns with no central government, and it had been worn down by years of Aztec flower wars and a trade blockade. Cortés kept releasing prisoners with offers of peace, and the elder lords Xicotencatl and Maxixcatzin argued for an alliance with the Spaniards instead of killing them.""",
            date=when(1519, 9, end=(1519, 9)), camera={"center": [-98.0, 19.5], "zoom": 8.2},
            entities=[ent(*TX, role="confederacy that fought, then allied", show=True),
                      ent(*AZ, role="Tlaxcala's long-time enemy", show=True), cortes])
    st.state("tlaxcala-city", active=True)
    st.state("coast-route", line=chain(L_COAST, L_TLAX))
    st.put("army", at=list(TLAX_FIELD), move="march")
    st.put("tlax", start=list(TLAXCALA), at=[-98.02, 19.55], move="attack")
    st.state("tlax-land", active=True, area=hull(TLAXCALA, (-97.9, 19.2), (-98.4, 19.2), (-98.3, 19.65), km=15))

    st.step("tlaxcala-ally", "The Tlaxcalan alliance", "23 September 1519", """On 23 September Cortés entered Tlaxcala and was greeted with joy by its rulers, who saw the Spaniards as allies against the Aztecs. He stayed twenty days while his men recovered from their wounds. Poor after an Aztec trade blockade, the rulers could offer only food and slaves; they also gave Cortés their daughters, whom he passed to Alvarado and Velázquez de León. The Spaniards agreed to respect the temples. Cortés seems to have won the loyalty of the older lords, though never of Xicotencatl the Younger, and from here on Tlaxcala supplied a large contingent of his army.""",
            date=when(1519, 9, end=(1519, 10)), camera={"center": [-98.3, 19.3], "zoom": 8.4},
            entities=[ent(*TX, role="allied with Cortés", show=True),
                      ent("Pedro de Alvarado", "Q210900", role="captain")])
    st.put("army", at=list(TLAXCALA), move="march")
    st.put("allies", at=list(TLAXCALA), move="march", via=[(-97.8, 19.7)])
    st.put("tlax", at=list(TLAXCALA), move="march")
    st.state("tlax-land", active=True)

    st.step("cholula", "The massacre at Cholula", "October 1519", """Moctezuma's envoys urged Cortés to go to Cholula, a holy city under Aztec control, rather than through Tlaxcala's ally Huexotzinco. The Spaniards took 1,000 Tlaxcalan warriors and porters. In the Spanish accounts, food was withheld on the third day and La Malinche relayed a warning of a plot, so Cortés struck first: his men seized and killed many nobles and set the city on fire. He claimed his troops, helped by the Tlaxcalans, killed 3,000, while Vázquez de Tapia gave 30,000. The accounts disagree about who planned what. News of Cholula frightened other Aztec subjects.""",
            date=when(1519, 10), camera={"center": [-98.25, 19.2], "zoom": 8.8},
            entities=[ent("Cholula", "Q7380613", role="city where the massacre happened"),
                      ent("La Malinche", "Q230314", role="interpreter who relayed a warning"), cortes])
    st.state("cholula", active=True, state="burning")
    st.state("main-route", active=True, line=chain(L_COAST, L_TLAX, L_CHOL))
    st.put("army", at=list(CHOLULA), move="march")
    st.put("allies", at=[-98.28, 19.12], move="march")
    st.put("tlax", at=[-98.27, 19.1], move="march")
    st.state("coast-route", active=False)
    conj(st)

    st.step("tenochtitlan", "Entering Tenochtitlan", "8 November 1519", """Moctezuma gave up trying to turn Cortés back and invited him in. The column crossed the pass between the volcanoes Popocatépetl and Iztaccíhuatl and came down to the lake, where Moctezuma met Cortés on the great causeway into the island capital. On 8 November 1519 the Spaniards and their allies entered Tenochtitlan, probably the largest city in the Americas, with estimates of 60,000 to over 300,000 people. They were lodged in the palace of Moctezuma's father Axayácatl, and from 14 November they held Moctezuma there as their prisoner.""",
            date=when(1519, 11), camera={"center": [-99.0, 19.35], "zoom": 9.6},
            entities=[ent("Tenochtitlan", "Q13695", role="Aztec capital", show=False),
                      ent("Moctezuma II", "Q141791", role="Aztec ruler"),
                      ent(*AZ, role="the empire", show=True), cortes])
    st.state("tenochtitlan", active=True, state="held")
    st.state("main-route", line=chain(L_COAST, L_TLAX, L_CHOL, L_TENO))
    st.put("army", at=list(TENOCHTITLAN), move="march", via=L_TENO[1:-1])
    st.put("allies", at=[-99.1, 19.38], move="march", via=[POPO_PASS, AMECAMECA])
    st.hide("tlax")
    st.state("aztec-core", active=True, area=hull(TENOCHTITLAN, TEXCOCO, TLACOPAN, IZTAPALAPA, km=12))

    st.step("narvaez", "Cortés turns on Narváez", "April–May 1520", """In April 1520 Moctezuma told Cortés that nineteen ships and fourteen hundred soldiers under Pánfilo de Narváez had arrived, sent by Velázquez to kill or capture him. Cortés left Pedro de Alvarado with his least reliable soldiers to guard Moctezuma and marched against Narváez, who had advanced to Cempoala. In a surprise night attack his men wounded Narváez in the eye and took him prisoner. Promised riches and commands, the defeated soldiers passed, more or less willingly, to Cortés's side, and he hurried back to relieve the besieged Alvarado.""",
            date=when(1520, 4, end=(1520, 5)), camera={"center": [-97.6, 19.4], "zoom": 6.6},
            entities=[ent("Pánfilo de Narváez", "Q40524", role="rival sent from Cuba"), cortes,
                      ent("Pedro de Alvarado", "Q210900", role="left in command in Tenochtitlan")])
    st.put("narvaez", start=list(VERACRUZ_COAST), at=list(CEMPOALA), move="march")
    st.put("army", start=list(TENOCHTITLAN), at=list(CEMPOALA), move="march", via=L_NARV[1:-1])
    st.hide("allies")
    st.put("garrison", start=list(TENOCHTITLAN), at=list(TENOCHTITLAN), move="march")
    conj(st)

    st.step("uprising", "The city rises", "May–June 1520", """Cortés led his combined force back over the mountains and reached the city on St John's Day, 24 June 1520, with 1,300 soldiers, 96 horses and 2,000 Tlaxcalan warriors. In May Alvarado had massacred Aztec nobles at a religious festival in the Great Temple, saying that an attack on the Spaniards was planned. The city had risen after the attack and besieged the palace that held the Spaniards and Moctezuma. Ordered to speak to his people from a balcony, Moctezuma was jeered and stoned and mortally wounded, although Aztec sources say the Spaniards killed him. The nobles chose Cuitláhuac as ruler.""",
            date=when(1520, 5, end=(1520, 6)), camera={"center": [-99.0, 19.4], "zoom": 10.2},
            entities=[ent("Moctezuma II", "Q141791", role="died in Spanish custody"),
                      ent("Cuitláhuac", "Q315628", role="chosen ruler of the Mexica"),
                      ent(*AZ, role="empire in revolt against the garrison", show=True)])
    st.put("army", at=list(TENOCHTITLAN), move="march", via=L_BACK[1:-1])
    st.hide("narvaez")
    st.put("mexica", start=[-99.1, 19.40], at=[-99.12, 19.43], move="attack")
    st.state("tenochtitlan", state="contested")
    conj(st)

    st.step("noche-triste", "La Noche Triste", "30 June–1 July 1520", """The Aztecs had removed the bridges over the gaps in the causeways, so the Spaniards built a portable bridge and broke out on a rainy night along the causeway to Tlacopan. They were spotted at the first gap, and the Mexica struck along the causeway and from canoes. The bridge could not be freed, the retreat became a rout, and many men weighed down by armour and booty drowned or were killed. All the artillery and most of the horses were lost. The spot became known as Alvarado's Leap, and the channel is now a Mexico City street, Puente de Alvarado. Cortés is said to have wept at Tlacopan.""",
            date=when(1520, 6, end=(1520, 7)), camera={"center": [-99.1, 19.45], "zoom": 11.0},
            entities=[ent("La Noche Triste", "Q1308854", role="the night retreat"),
                      ent("Pedro de Alvarado", "Q210900", role="unhorsed and wounded on the causeway")])
    st.state("noche-route", active=True, line=chain(L_NOCHE))
    st.hide("garrison")
    st.put("army", at=list(TLACOPAN), move="retreat", via=[(-99.16, 19.445)])
    st.put("mexica", at=[-99.15, 19.45], move="pursuit")
    st.state("tenochtitlan", state="held")
    conj(st)

    st.step("otumba", "Retreat to Otumba", "7 July 1520", """The survivors, guided by their Tlaxcalan allies, went round the north end of Lake Zumpango toward Tlaxcala, harassed all the way. On 7 July, a week after the flight, the Aztecs tried to finish them on the plain near Otumba. The Spanish infantry held while the cavalry under Cortés charged again and again, until an Aztec leader was killed and the attackers left the field. By Díaz's count, which includes Otumba, the retreat cost 860 Spanish soldiers, 72 others of Cortés's party and 1,000 Tlaxcalan warriors; Cortés put the Spaniards lost on the night itself at 154. Cacamatzin and Moctezuma's son and two daughters also died.""",
            date=when(1520, 7, 7), camera={"center": [-98.8, 19.6], "zoom": 8.6},
            entities=[ent("Battle of Otumba", "Q2888038", role="the stand on the plain near Otumba"),
                      ent("Cacamatzin", "Q2574259", role="Texcoco ruler, died in the retreat")])
    st.state("flee-route", active=True, line=chain(L_FLEE))
    st.put("army", at=list(OTUMBA), move="retreat", via=ROUND_ZUMPANGO)
    st.put("mexica", at=[-98.82, 19.69], move="attack", via=[(-99.1, 19.7)])
    st.state("otumba", active=True, state="contested")
    conj(st)

    st.step("recovery", "Refuge in Tlaxcala, smallpox in Mexico", "July–December 1520", """The survivors reached Tlaxcala, all 440 of them wounded and with only twenty horses left, and Maxixcatzin, Xicotencatl the Elder and Chichimecatecuhtli told them to rest as if at home. On 1 August a punitive expedition struck Tepeaca for killing Spaniards. Men came from the abandoned Pánuco River settlement and supply ships from Cuba and Spain, and Cortés ordered thirteen brigantines from his shipbuilder Martín López. From September 1520 smallpox struck the Aztecs for about seventy days and killed their new ruler Cuitláhuac. Early in 1521 Cuauhtémoc, Moctezuma's cousin, took his place.""",
            date=when(1520, 7, 11, end=(1520, 12)), camera={"center": [-98.4, 19.35], "zoom": 8.2},
            entities=[ent("smallpox", "Q12214", role="epidemic that struck the Mexica"),
                      ent("Cuauhtémoc", "Q297050", role="last Aztec ruler"),
                      ent(*TX, role="host and ally", show=True)])
    st.hide("mexica")
    st.state("smallpox", active=True, state="infected", area=hull(TENOCHTITLAN, TEXCOCO, IZTAPALAPA, TLACOPAN, km=20))
    st.state("tepeaca", active=True)
    st.put("army", at=list(TLAXCALA), move="march", via=[(-98.4, 19.55)])
    st.put("allies", start=list(TLAXCALA), at=list(TLAXCALA), move="march")
    st.state("tlax-land", active=True)

    st.step("lake", "The ring closes round Lake Texcoco", "December 1520 – April 1521", """On the day after Christmas 1520 Cortés marched against Texcoco, on the lake's east shore, with more than 10,000 Tlaxcalan warriors under Chichimecatecuhtli, according to Díaz. City after city went over to the allies, some by fighting and some by talk, and the brigantines were assembled on the lake. Only Tenochtitlan and its twin Tlatelolco stayed unconquered or unallied. Texcoco became the Spanish base for the siege.""",
            date=when(1520, 12, end=(1521, 4)), camera={"center": [-99.0, 19.4], "zoom": 9.0},
            entities=[ent("Texcoco", "Q2047652", role="allied base on the lake"),
                      cortes])
    st.state("texcoco", active=True, state="captured", by="s")
    st.state("tex-route", active=True, line=chain(L_TEX))
    st.put("army", at=list(TEXCOCO), move="march", via=L_TEX[1:-1])
    st.put("allies", at=[-98.93, 19.52], move="march", via=[(-98.55, 19.5)])
    st.put("brig", start=list(TEXCOCO), at=list(TEXCOCO), move="march")
    st.state("allied-ring", active=True, area=hull(TEXCOCO, XOCHIMILCO, TLACOPAN, (-99.15, 19.75), km=18))
    conj(st)

    st.step("siege", "Siege of Tenochtitlan", "May–July 1521", """The siege began in May 1521 and ended in August. By 22 May Alvarado held Tacuba (Tlacopan), Olid Coyoacán and Sandoval Iztapalapa, each with 150 to 175 Spanish foot and some 8,000 Indigenous allies, while Cortés led the thirteen brigantines that won command of the lake, then camped with Olid's force. The besiegers cut the causeways and destroyed the aqueduct from Chapultepec. The Mexica under Cuauhtémoc rejected every offer of terms, and seventy Spanish prisoners were sacrificed at the altar of Huitzilopochtli.""",
            date=when(1521, 5, end=(1521, 7)), camera={"center": [-99.1, 19.4], "zoom": 10.8},
            entities=[ent("Tenochtitlan", "Q13695", role="besieged capital"),
                      ent("Cuauhtémoc", "Q297050", role="defender of the city"),
                      ent(*AZ, role="empire besieged", show=True)])
    st.state("tenochtitlan", state="contested")
    st.put("army", at=list(COYOACAN), move="march", via=[(-99.0, 19.45)])
    st.put("allies", at=list(IZTAPALAPA), move="march")
    st.put("brig", at=[-99.07, 19.43], move="blockade")
    st.put("mexica", start=[-99.13, 19.43], at=[-99.13, 19.435], move="march")
    conj(st)

    st.step("fall", "The fall of Tenochtitlan", "13 August 1521", """Tenochtitlan and Tlatelolco fell on 13 August 1521. Cuauhtémoc was taken while trying to escape by canoe. Cortés ordered the idols pulled down and replaced with Christian images, and the ruined island city soon became the foundation of Mexico City. The surviving inhabitants were forbidden to live on the islands and were sent to Tlatelolco. Díaz later wrote of the lost gardens and canals: of what he had seen, nothing now remains. The old empire became New Spain.""",
            date=when(1521, 8), camera={"center": [-99.1, 19.4], "zoom": 10.8},
            entities=[ent("New Spain", "Q170603", role="what replaced the empire", show=True),
                      ent("Cuauhtémoc", "Q297050", role="captured"),
                      ent("Tenochtitlan", "Q13695", role="city destroyed")])
    st.state("tenochtitlan", state="captured", by="s")
    st.put("army", at=list(TENOCHTITLAN), move="march")
    st.put("brig", at=[-99.1, 19.43], move="march")
    st.hide("mexica")

    features = [
        city("santiago", SANTIAGO, "Santiago de Cuba", name="Santiago de Cuba", qid="Q117040", kind="port"),
        city("trinidad", TRINIDAD, "Trinidad", name="Trinidad", qid="Q319272", kind="port"),
        city("villa-rica", VILLA_RICA, "Villa Rica, first site (approximate)", name="Veracruz", qid="Q173270", kind="port"),
        city("cempoala", CEMPOALA, "Cempoala", name="Cempoala", qid="Q1053364", kind="city"),
        city("tlaxcala-city", TLAXCALA, "Tlaxcala", name="Tlaxcala", qid="Q614072", kind="city"),
        city("cholula", CHOLULA, "Cholula", name="Cholula", qid="Q7380613", kind="city"),
        city("tenochtitlan", TENOCHTITLAN, "Tenochtitlan", name="Tenochtitlan", qid="Q13695", kind="city"),
        city("texcoco", TEXCOCO, "Texcoco", name="Texcoco", qid="Q2047652", kind="city"),
        city("tepeaca", TEPEACA, "Tepeaca", name="Tepeaca", kind="town"),
        site("otumba", OTUMBA, "Battle of Otumba, 7 July 1520", name="Battle of Otumba", qid="Q2888038"),
        march("sea-route", "Cortés's voyage to the Gulf coast (reconstructed)", sea_chain(SEA1), route_kind="voyage"),
        march("coast-route", "Villa Rica to the highlands", chain(L_COAST, L_TLAX), route_kind="campaign"),
        march("main-route", "Cortés's march to Tenochtitlan", chain(L_COAST, L_TLAX, L_CHOL, L_TENO), route_kind="campaign"),
        march("noche-route", "La Noche Triste causeway", chain(L_NOCHE), route_kind="campaign"),
        march("flee-route", "Retreat to Tlaxcala", chain(L_FLEE), route_kind="campaign"),
        march("tex-route", "March on Texcoco", chain(L_TEX), route_kind="campaign"),
        region("totonac", "influence", "Totonac country in revolt", hull(CEMPOALA, TOTONAC_S, (-96.7, 19.8), (-97.4, 20.2), km=25), side="s"),
        region("tlax-land", "influence", "Tlaxcalan lands", hull(TLAXCALA, (-97.9, 19.2), (-98.4, 19.2), (-98.3, 19.65), km=15), side="t"),
        region("aztec-core", "extent", "Valley of Mexico core", hull(TENOCHTITLAN, TEXCOCO, TLACOPAN, IZTAPALAPA, km=12), side="m"),
        region("smallpox", "spread", "Smallpox in the Valley of Mexico", hull(TENOCHTITLAN, TEXCOCO, IZTAPALAPA, TLACOPAN, km=20), side="m"),
        region("allied-ring", "front", "Allied ring around the lake", hull(TEXCOCO, XOCHIMILCO, TLACOPAN, (-99.15, 19.75), km=18), side="s"),
    ]
    return st.doc(
        schema=3, slug="spanish-conquest-of-the-aztec-empire", kind="campaign",
        entity={"name": "Cortés expedition to Mexico", "wikidata": "Q828435"},
        title="Spanish conquest of the Aztec Empire, 1519–1521", date_label="1519–1521", year=1519,
        period={"start": {"year": 1519, "month": 2}, "end": {"year": 1521, "month": 8}},
        camera={"center": [-97.5, 19.5], "zoom": 6.0},
        intro="""Between February 1519 and August 1521 Hernán Cortés led a small Spanish force, backed by tens of thousands of Indigenous allies, to the downfall of the Aztec Triple Alliance. He sailed from Cuba against orders, founded Villa Rica on the Gulf coast, gained the Totonacs, fought and then joined Tlaxcala, struck Cholula, and entered Tenochtitlan as Moctezuma's guest. A revolt drove the Spaniards out in the Noche Triste, but with Tlaxcalan help, ships built for the lake and a smallpox epidemic that hit the Mexica, Cortés besieged the island capital until it fell on 13 August 1521. The story follows the road from the Gulf coast to the lake capital, the retreat that nearly ended it, and the siege that did.""",
        outcome="Tenochtitlan fell on 13 August 1521; the Aztec state ended, and Mexico City and New Spain arose on its ruins.",
        uncertainty="""The voyage from Cuba, every march line, the Tlacopan causeway point and all regions are reconstructed. Villa Rica is placed, approximately, at its first site on the landing beach; the company's move in early June to a beach near Quiahuiztlan is not reconstructed. The Noche Triste is dated both to 10 July and to 30 June–1 July 1520, and Otumba both to 14 July and to 7 July; the earlier dates are followed. Cortés's return to the city is dated both to late May and to 24 June 1520. One account has the city rise after Alvarado's May attack, another puts the uprising in late June. The siege is said to have lasted eight months, but it is also dated from 10 May to 13 August 1521. The Tlaxcalan battles are dated both 2–5 September 1519 and from 31 August over 18 days. The smallpox is said both to have started in September 1520 and to have run from mid-October to mid-December, with Cuitláhuac dying on 4 December, perhaps of it. Losses at Cholula (3,000 or 30,000) and in the retreat (Cortés 154 Spaniards, Thoan Cano 1,170) differ by account, as do the accounts of Cholula and of Moctezuma's death. Unit positions during the siege are schematic.""",
        legend=[{"swatch": "#b91c1c", "label": "Cortés's march (reconstructed)", "style": "line"},
                {"swatch": "#15803d", "label": "Tlaxcala and allies", "style": "fill"},
                {"swatch": "#d97706", "label": "Aztec core", "style": "fill"}],
        sources=[{"title": "Spanish conquest of the Aztec Empire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Spanish_conquest_of_the_Aztec_Empire", "kind": "web"},
                 {"title": "La Noche Triste — Wikipedia", "url": "https://en.wikipedia.org/wiki/La_Noche_Triste", "kind": "web"},
                 {"title": "Battle of Otumba — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Otumba", "kind": "web"},
                 {"title": "Fall of Tenochtitlan — Wikipedia", "url": "https://en.wikipedia.org/wiki/Fall_of_Tenochtitlan", "kind": "web"},
                 {"title": "Tlaxcala (Nahua state) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Tlaxcala_(Nahua_state)", "kind": "web"},
                 {"title": "Paso de Cortés — Wikipedia", "url": "https://en.wikipedia.org/wiki/Paso_de_Cort%C3%A9s", "kind": "web"},
                 {"title": "Veracruz — Wikipedia", "url": "https://en.wikipedia.org/wiki/Veracruz_(city)", "kind": "web"}],
        sides=[{"id": "s", "name": "Spaniards", "color": "#b91c1c", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}},
               {"id": "t", "name": "Tlaxcala and allies", "color": "#15803d", "polity": {"name": TX[0], "wikidata": TX[1]}},
               {"id": "m", "name": "Aztec Empire", "color": "#d97706", "polity": {"name": AZ[0], "wikidata": AZ[1]}}],
        units=[{"id": "fleet", "side": "s", "kind": "fleet", "label": "Cortés's ships"},
               {"id": "army", "side": "s", "kind": "army", "label": "Cortés and the Spaniards"},
               {"id": "allies", "side": "t", "kind": "army", "label": "Indigenous allies"},
               {"id": "tlax", "side": "t", "kind": "army", "label": "Tlaxcalan warriors"},
               {"id": "narvaez", "side": "s", "kind": "army", "label": "Narváez's force"},
               {"id": "garrison", "side": "s", "kind": "army", "label": "Alvarado's garrison"},
               {"id": "mexica", "side": "m", "kind": "army", "label": "Mexica warriors"},
               {"id": "brig", "side": "s", "kind": "fleet", "label": "Thirteen brigantines"}],
        features=features,
    )
