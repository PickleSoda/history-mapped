"""Spanish American wars of independence, 1808-1833 - map story builder (schema 3, war).
Sources: Wikipedia 'Spanish American wars of independence' (brief, research) and the articles of Boyaca, Pichincha, Maipu, Chacabuco.
Anchors: cities from `places` (OSM/Wikidata points), battles from their P625; reconstructed: army and fleet routes, held-area hulls.

SUPPORT:
crisis-1808: Spanish American wars of independence > Collapse of the Bourbon dynasty; lead
juntas-1810: Spanish American wars of independence > Response in Spanish America; Wars for disputed sovereignty, 1810-1814
civil-war: Spanish American wars of independence > Wars for disputed sovereignty, 1810-1814 > Social and racial tensions
restoration-1814: Spanish American wars of independence > Restoration of Ferdinand VII; King's war against independence, 1814-1820
andes-1817: Spanish American wars of independence > Pro-independence advances; Battle of Chacabuco; Battle of Maipu
bolivar-1819: Spanish American wars of independence > Pro-independence advances; Battle of Boyaca
peru-sea-1820: Spanish American wars of independence > South America
mexico-1821: Spanish American wars of independence > New Spain and Central America
carabobo-1821: Spanish American wars of independence > South America
lima-1821: Spanish American wars of independence > South America
quito-1822: Spanish American wars of independence > South America; Battle of Pichincha
ayacucho-1824: Spanish American wars of independence > South America
upper-peru-1825: Spanish American wars of independence > South America
last-bastions: Spanish American wars of independence > Last royalist bastions, 1825-1833
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

CARACAS = (-66.915, 10.506)
BOGOTA = (-74.084, 4.653)
BOYACA = (-73.4292, 5.45)
CARABOBO = (-68.1657, 10.0045)
MARACAIBO = (-71.644, 10.65)
QUITO = (-78.512, -0.22)
GUAYAQUIL = (-79.887, -2.19)
PICHINCHA = (-78.527, -0.219)
LIMA = (-77.031, -12.046)
CALLAO = (-77.139, -12.052)
HUACHO = (-77.61, -11.109)
PISCO = (-76.203, -13.71)
PARACAS = (-76.3, -13.8)
CUSCO = (-71.979, -13.517)
AYACUCHO = (-74.132, -13.043)
SUCRE_C = (-65.259, -19.048)
TUMUSLA = (-65.62028, -20.49056)
BUENOS_AIRES = (-58.389, -34.61)
MENDOZA = (-68.845, -32.889)
CHACABUCO = (-70.684, -32.993)
MAIPU = (-70.772, -33.501)
SANTIAGO = (-70.651, -33.438)
VALPARAISO = (-71.62, -33.046)
VERACRUZ = (-96.138, 19.2)
MEXICO = (-99.133, 19.433)
IGUALA = (-99.538, 18.347)
GUANAJUATO = (-101.253, 21.016)
GUATEMALA = (-90.513, 14.641)
ANCUD = (-73.829, -41.868)
TAMPICO = (-97.895, 22.27)
PLAINS = (-69.0, 7.3)
JAUJA = (-75.5, -11.775)
ANCON = (-77.175, -11.775)

SEA_PERU = [VALPARAISO, (-72.5, -30.0), (-72.0, -25.0), (-71.5, -20.0), (-75.5, -15.5), (-76.8, -14.0), PARACAS]
SEA_HUACHO = [PARACAS, (-76.8, -13.2), (-77.6, -12.3), (-77.9, -11.5), (-77.75, -11.15)]
ANDES_1817 = [MENDOZA, (-69.35, -32.6), (-70.05, -32.83), CHACABUCO, SANTIAGO]
BOLIVAR_1819 = [PLAINS, (-71.5, 6.2), (-72.6, 5.9), BOYACA, BOGOTA]
BOLIVAR_1821 = [BOGOTA, (-72.0, 7.5), (-70.2, 8.6), (-68.6, 9.66), CARABOBO]
LIMA_CUSCO = [LIMA, (-75.2, -12.07), (-73.4, -13.65), CUSCO]
SUCRE_1822 = [GUAYAQUIL, (-79.0, -1.6), (-78.65, -1.67), PICHINCHA]
TO_AYACUCHO = [CUSCO, (-73.4, -13.65), AYACUCHO]
PATRIOT_1824 = [JAUJA, AYACUCHO]
UPPER_PERU = [AYACUCHO, CUSCO, (-68.15, -16.5), (-65.75, -19.58), SUCRE_C]

SPAIN = ("Spanish Empire", "Q80702")
RIO = ("United Provinces of the Rio de la Plata", "Q738144")
GC = ("Gran Colombia", "Q199821")
NG = ("Viceroyalty of New Granada", "Q8965")
PERU_V = ("Viceroyalty of Peru", "Q211435")
NSPAIN = ("New Spain", "Q170603")
MEXE = ("First Mexican Empire", "Q285658")
RIOV = ("Viceroyalty of the Rio de la Plata", "Q210551")
BOLIVAR = ("Simon Bolivar", "Q8605")
SANMARTIN = ("Jose de San Martin", "Q134160")


def build() -> dict:
    st = Story()

    st.step("crisis-1808", "A kingdom without a king", "September 1808",
        """Napoleon forced the Bourbon monarchs to abdicate and the Peninsular War began, leaving the Spanish world with no accepted king. Spanish provinces formed juntas, and on 25 September 1808 a Supreme Central Junta of Spain and the Indies was created, with one seat for each overseas viceroyalty or captaincy general. Several large American cities were left without direct representation, and in 1809 Quito and Chuquisaca set up juntas that the authorities put down within the year. The empire was still intact on the map, divided into the viceroyalties of New Spain, Peru, New Granada and the Rio de la Plata.""",
        date=when(1808, 9, end=(1809, 12)),
        camera={"center": [-72.0, -10.0], "zoom": 2.5},
        entities=[ent(*SPAIN, role="empire in crisis", show=True), ent(*NSPAIN, show=True), ent(*PERU_V, show=True),
                  ent(*NG, show=True), ent(*RIOV, show=True)])
    st.state("quito", active=True)
    st.state("chuquisaca", active=True)
    st.state("mexico", active=True)

    st.step("juntas-1810", "Juntas and first declarations", "April 1810 - 1811",
        """The Junta Suprema de Caracas formed on 19 April 1810, and juntas followed in New Granada, Chile and the Rio de la Plata, all in the name of the deposed Ferdinand VII. The congresses of Venezuela and New Granada declared independence in 1811, as did Paraguay in May of that year. Elsewhere the movement faltered: in Mexico a coalition of peninsular merchants and officials stopped the junta movement early. Peru stayed strongly royalist, partly from rivalry with the Rio de la Plata, and regained formal control of Upper Peru for the duration of the wars.""",
        date=when(1810, 4, end=(1811, 12)),
        camera={"center": [-68.0, -5.0], "zoom": 2.9},
        entities=[ent("First Republic of Venezuela", "Q8935", role="declared independence in 1811", show=False),
                  ent("United Provinces of New Granada", "Q2249661", role="New Granadan federation, 1810-1816", show=False),
                  ent(*RIOV, show=True), ent(*PERU_V, show=True)])
    st.state("caracas", active=True)
    st.state("buenos-aires", active=True)
    st.state("bogota", active=True)
    st.state("lima", active=True)

    st.step("civil-war", "Civil war: Hidalgo and the llaneros", "1810 - 1814",
        """Winning independence also involved civil war, and some historians hold that the wars began as localized civil wars between Patriots and Royalists. In Mexico the priest Miguel Hidalgo raised peasants of the Bajio; his forces massacred refuge-seekers at the Alhondiga de Granaditas in Guanajuato, and he was captured and executed in 1811, though resistance continued. In Venezuela Simon Bolivar proclaimed a war to the death, and the Spanish immigrant Jose Tomas Boves built an irregular royalist army of llaneros against the white landowners. Rural grievance and race, as much as loyalty, set the sides.""",
        date=when(1810, 9, end=(1814, 12)),
        camera={"center": [-85.0, 16.0], "zoom": 3.4},
        entities=[ent(*NSPAIN, show=True), ent(*BOLIVAR, role="proclaimed the war to the death")])
    st.state("guanajuato", active=True, state="contested")
    st.put("hidalgo", start=list(GUANAJUATO), at=list(GUANAJUATO))
    st.note(offset(GUANAJUATO, east=0, north=170_000), "Hidalgo's rising, captured 1811", "event")

    st.step("restoration-1814", "Ferdinand restored, stalemate by 1815", "1814 - 1815",
        """Ferdinand VII returned to the throne in March 1814, repudiated the Constitution on 4 May and arrested liberal leaders. Spain now turned its main military effort toward South America. By 1815 the lines of royalist and patriot control were set and the war settled into stalemate: where royalists held the main towns, isolated guerrilla bands did most of the fighting for independence, such as those of Guadalupe Victoria in Puebla and Vicente Guerrero in Oaxaca, while Bolivar, Santander and Paez campaigned in the Orinoco basin and along the Caribbean coast.""",
        date=when(1814, 3, end=(1815, 12)),
        camera={"center": [-75.0, 5.0], "zoom": 3.0},
        entities=[ent("Ferdinand VII of Spain", "Q186256", role="restored king"), ent(*SPAIN, show=True)])
    st.state("cusco", active=True, state="contested")
    st.hide("hidalgo")

    st.step("andes-1817", "San Martin crosses the Andes", "January 1817 - April 1818",
        """San Martin, governor of Cuyo, had built an army at Mendoza since 1814, after three campaigns by the Rio de la Plata armies were defeated in Upper Peru. In January 1817 he and Bernardo O'Higgins led the Army of the Andes over the mountains against the congress's wishes. The royalists were beaten at Chacabuco on 12 February 1817 and again at Maipu on 5 April 1818, and with the aid of a fleet under Thomas Cochrane Chile was secured. The Rio de la Plata had declared independence in 1816; Chile did so in 1818.""",
        date=when(1817, 1, end=(1818, 4)),
        camera={"center": [-70.0, -33.0], "zoom": 5.8},
        entities=[ent(*RIO, role="declared independence in 1816", show=True), ent(*SANMARTIN, role="commanded the Army of the Andes"),
                  ent("Battle of Chacabuco", "Q1425658"), ent("Battle of Maipu", "Q1073849")])
    st.state("andes-route", active=True, line=chain(ANDES_1817))
    st.state("chacabuco", active=True)
    st.state("maipu", active=True)
    st.state("santiago", active=True)
    st.state("mendoza", active=True)
    st.state("chile-held", active=True, area=hull(SANTIAGO, VALPARAISO, CHACABUCO, km=30))
    st.put("andes-army", start=list(MENDOZA), at=list(SANTIAGO), move="march", via=ANDES_1817[1:-1])
    conj(st)

    st.step("bolivar-1819", "Bolivar crosses to New Granada", "June - August 1819",
        """After failed campaigns against Caracas, Bolivar planned in 1819 to cross the Andes and free New Granada. His army was a hasty mix of llanero guerrillas, New Granadan exiles under Santander and British recruits. Moving in the rainy season over flooded plains and passes of nearly 4,000 metres, he lost a quarter of the British Legion and many llaneros, yet by August held Bogota and its treasury; the battle of Boyaca was fought on 7 August. He then united the two regions as Gran Colombia.""",
        date=when(1819, 6, end=(1819, 8)),
        camera={"center": [-71.0, 6.5], "zoom": 5.4},
        entities=[ent(*BOLIVAR, role="led the crossing"), ent(*GC, role="founded by the union", show=True),
                  ent("Battle of Boyaca", "Q1150410")])
    st.hide("andes-army")
    st.state("bolivar-route", active=True, line=chain(BOLIVAR_1819))
    st.state("boyaca", active=True)
    st.state("bogota", state="captured", by="p")
    st.state("colombia-held", active=True, area=hull(BOGOTA, BOYACA, (-72.0, 6.5), km=40))
    st.put("bolivar-army", start=list(PLAINS), at=list(BOGOTA), move="march", via=BOLIVAR_1819[1:-1])
    conj(st)

    st.step("peru-sea-1820", "The Liberating Expedition sails to Peru", "August - October 1820",
        """After securing Chile, San Martin built a Pacific fleet; by mid-1820 it held eight warships and sixteen transports under Cochrane. It sailed from Valparaiso on 20 August 1820, and the army landed at Paracas on 7 September and took Pisco. San Martin hoped his presence would spark a Peruvian revolt and avoided battle, negotiating with Viceroy Pezuela without result. In late October the force moved to Huacho in northern Peru, where news came that Guayaquil had declared independence on 9 October.""",
        date=when(1820, 8, end=(1820, 10)),
        camera={"center": [-76.0, -19.0], "zoom": 4.2},
        entities=[ent(*SANMARTIN, role="led the expedition"), ent(*PERU_V, show=True)])
    st.state("sea-route", active=True, line=sea_chain(SEA_PERU, SEA_HUACHO))
    st.state("pisco", active=True)
    st.state("huacho", active=True)
    st.state("guayaquil", active=True)
    st.hide("bolivar-army")
    st.hide("andes-army")
    st.put("fleet", start=list(VALPARAISO), at=[-77.75, -11.15], move="sail", via=SEA_PERU[1:] + SEA_HUACHO[1:-1])
    conj(st)

    st.step("mexico-1821", "Iguala: Mexico and Central America", "January - September 1821",
        """In New Spain conservative and liberal royalist leaders joined behind Agustin de Iturbide, who had been sent against Guerrero's guerrillas. His Plan of Iguala offered independence under Ferdinand VII or another Bourbon, with the Church's privileges kept and equality for all New Spaniards. Guadalupe Victoria joined, and on 1 March Iturbide was proclaimed head of a new Army of the Three Guarantees. The Treaty of Cordoba with the new Spanish chief Juan O'Donoju followed, and Central America declared independence at Guatemala City on 15 September 1821.""",
        date=when(1821, 1, end=(1821, 9)),
        camera={"center": [-95.0, 17.5], "zoom": 4.4},
        entities=[ent(*NSPAIN, show=True), ent("Agustin de Iturbide", "Q133808", role="led the Army of the Three Guarantees"),
                  ent("Army of the Three Guarantees", "Q681113"), ent(*MEXE, role="the monarchy outlined in the Plan of Iguala", show=False)])
    st.state("iguala", active=True)
    st.state("mexico", active=True)
    st.state("veracruz", active=True, state="contested")
    st.state("guatemala", active=True, state="founded")
    st.hide("bolivar-army")
    st.hide("fleet")
    st.put("iguala-army", start=list(IGUALA), at=list(IGUALA))

    st.step("carabobo-1821", "Carabobo secures Venezuela", "January - June 1821",
        """Royalist cohesion in Venezuela weakened as units deserted, and the truce of November 1820 broke down after Maracaibo declared for Gran Colombia on 28 January 1821. Bolivar returned in April with an army of 7,000 from New Granada. At the Battle of Carabobo on 24 June the Gran Colombian forces decisively defeated the royalists. Venezuela was assured except Puerto Cabello, and Bolivar could turn to Quito and southern New Granada.""",
        date=when(1821, 1, end=(1821, 6)),
        camera={"center": [-70.0, 8.0], "zoom": 5.0},
        entities=[ent(*GC, show=True), ent(*BOLIVAR, role="commanded the army"), ent("Battle of Carabobo", "Q388210")])
    st.state("bolivar-route", line=chain(BOLIVAR_1819, BOLIVAR_1821))
    st.state("carabobo", active=True)
    st.state("maracaibo", active=True)
    st.state("caracas", state="held")
    st.hide("iguala-army")
    st.hide("fleet")
    st.put("bolivar-army", start=list(BOGOTA), at=list(CARABOBO), move="march", via=BOLIVAR_1821[1:-1])
    conj(st)

    st.step("lima-1821", "Lima abandoned, San Martin Protector", "July 1821",
        """Viceroy Pezuela had been deposed by Jose de la Serna on 29 January 1821; two months later San Martin sailed his army to Ancon, closer to Lima, and talks again failed because La Serna insisted on the unity of the Spanish monarchy. On 8 July the royal army left Lima for the highlands, making Cuzco the new capital of the viceroyalty. San Martin entered Lima on 12 July and was declared Protector of the country on 28 July. The royalists still held the Andean highlands.""",
        date=when(1821, 7, end=(1821, 7)),
        camera={"center": [-75.0, -12.5], "zoom": 5.6},
        entities=[ent(*SANMARTIN, role="Protector of Peru"), ent(*PERU_V, show=True)])
    st.state("lima", state="captured", by="p")
    st.state("callao", active=True, state="contested")
    st.state("peru-held", active=True, area=hull(LIMA, HUACHO, (-76.7, -11.9), km=15))
    st.hide("bolivar-army")
    st.put("sanmartin-army", start=list(ANCON), at=list(LIMA), move="march")
    st.put("royal-army", start=list(LIMA), at=list(CUSCO), move="retreat", via=LIMA_CUSCO[1:-1])
    conj(st)

    st.step("quito-1822", "Sucre takes Quito; the Guayaquil meeting", "May - July 1822",
        """To bring the Presidency of Quito into Gran Colombia, Bolivar sent Sucre with supplies and an army to Guayaquil in February 1821. A year passed without taking Quito and a ninety-day armistice followed in November. At Pichincha on 24 May 1822 Sucre's forces finally conquered the city. Bolivar and San Martin then met at Guayaquil on 26 and 27 July, after which San Martin decided to retire from the scene.""",
        date=when(1822, 5, end=(1822, 7)),
        camera={"center": [-78.5, -1.5], "zoom": 6.0},
        entities=[ent(*GC, show=True), ent("Battle of Pichincha", "Q1402751"), ent(*BOLIVAR), ent(*SANMARTIN)])
    st.state("sucre-route", active=True, line=chain(SUCRE_1822))
    st.state("quito", active=True, state="captured", by="p")
    st.state("pichincha", active=True)
    st.hide("sanmartin-army")
    st.hide("royal-army")
    st.put("sucre-army", start=list(GUAYAQUIL), at=list(PICHINCHA), move="march", via=SUCRE_1822[1:-1])
    conj(st)

    st.step("ayacucho-1824", "The royalists divided; Ayacucho", "1824 - 9 December 1824",
        """For two years armies of Argentine, Chilean, Colombian and Peruvian patriots were destroyed trying to break into the royalist Andes of Peru and Upper Peru. A Peruvian congress then made Bolivar head of the patriot forces. A quarrel between La Serna and General Pedro Olaneta, an extension of the Liberal Triennium, cost La Serna half his best army by early 1824. Bolivar moved to Jauja in May to face Jose de Canterac, who was isolated at Junin on 6 August. The veteran, mainly Colombian combined army then destroyed La Serna's numerically superior but mostly raw force at Ayacucho on 9 December 1824.""",
        date=when(1824, 1, end=(1824, 12)),
        camera={"center": [-74.0, -13.0], "zoom": 5.6},
        entities=[ent(*SPAIN, role="royal army under La Serna", show=True), ent("Battle of Ayacucho", "Q934157"), ent(*BOLIVAR, role="head of patriot forces")])
    st.state("ayacucho", active=True)
    st.state("cusco", state="held")
    st.hide("sucre-army")
    st.hide("sanmartin-army")
    st.hide("bolivar-army")
    st.put("patriot-army", start=list(JAUJA), at=list(AYACUCHO), move="march", via=PATRIOT_1824[1:-1])
    st.put("royal-army", start=list(CUSCO), at=list(AYACUCHO), move="advance", via=TO_AYACUCHO[1:-1])
    conj(st)

    st.step("upper-peru-1825", "Upper Peru becomes Bolivia", "April - August 1825",
        """After Ayacucho the only significant royalist area left on the continent was highland Upper Peru. Its troops under Olaneta surrendered after he was killed at Tumusla in April 1825, fighting 300 of his own soldiers who had revolted under Colonel Medinacelli. Bolivar leaned toward keeping Upper Peru joined to Peru, but its leaders, many of them former royalists, met in a congress under Sucre and supported independence. Bolivar left the decision to Sucre, who proclaimed Upper Peru's independence in the city now named after him on 6 August, ending the main wars.""",
        date=when(1825, 4, end=(1825, 8)),
        camera={"center": [-68.0, -16.0], "zoom": 5.2},
        entities=[ent("Upper Peru", "Q769269", role="became independent", show=True), ent(*BOLIVAR)])
    st.state("tumusla", active=True)
    st.state("sucre-city", active=True, state="founded")
    st.state("upper-route", active=True, line=chain(UPPER_PERU))
    st.hide("royal-army")
    st.put("patriot-army", start=list(AYACUCHO), at=list(SUCRE_C), move="march", via=UPPER_PERU[1:-1])
    conj(st)

    st.step("last-bastions", "Last royalist holdouts, 1825 - 1833", "1825 - 1833",
        """Spanish coastal forts at Veracruz, Callao and Chiloe held out until 1825-26. Royalist guerrillas kept operating in several countries: Colonel Jose Arizabalo began an irregular war with Venezuelan guerrillas in 1827, Brigadier Isidro Barradas led the last regular attempt to retake Mexico in 1829 (the Battle of Tampico), and the Pincheira brothers' royalist band in Patagonia was defeated in 1832. With the Holy Alliance fading and Ferdinand VII's death on 29 September 1833, Spain gave up reconquest.""",
        date=when(1825, 9, end=(1833, 9)),
        camera={"center": [-80.0, -10.0], "zoom": 2.6},
        entities=[ent(*SPAIN, role="gave up reconquest", show=True), ent("Ferdinand VII of Spain", "Q186256", role="died 1833")])
    st.state("callao", state="held")
    st.state("ancud", active=True, state="held")
    st.state("veracruz", state="held")
    st.state("tampico", active=True, state="contested")
    st.hide("patriot-army")

    features = [
        city("quito", QUITO, "Quito", name="Quito", kind="city"),
        city("chuquisaca", SUCRE_C, "Chuquisaca", name="Sucre", kind="city"),
        city("mexico", MEXICO, "Mexico City", name="Mexico City", kind="city"),
        city("caracas", CARACAS, "Caracas", name="Caracas", kind="city"),
        city("buenos-aires", BUENOS_AIRES, "Buenos Aires", name="Buenos Aires", kind="city"),
        city("bogota", BOGOTA, "Bogota", name="Bogota", kind="city"),
        city("lima", LIMA, "Lima", name="Lima", kind="city"),
        city("guanajuato", GUANAJUATO, "Guanajuato", name="Guanajuato", kind="city"),
        city("cusco", CUSCO, "Cuzco", name="Cusco", kind="city"),
        city("santiago", SANTIAGO, "Santiago", name="Santiago", kind="city"),
        city("mendoza", MENDOZA, "Mendoza", name="Mendoza", kind="city"),
        city("pisco", PISCO, "Pisco", name="Pisco", kind="port"),
        city("huacho", HUACHO, "Huacho", name="Huacho", kind="port"),
        city("guayaquil", GUAYAQUIL, "Guayaquil", name="Guayaquil", kind="port"),
        city("iguala", IGUALA, "Iguala", name="Iguala", kind="town"),
        city("veracruz", VERACRUZ, "Veracruz", name="Veracruz", kind="port"),
        city("guatemala", GUATEMALA, "Guatemala City", name="Guatemala City", kind="city"),
        city("maracaibo", MARACAIBO, "Maracaibo", name="Maracaibo", kind="port"),
        city("callao", CALLAO, "Callao", name="Callao", kind="port"),
        city("sucre-city", SUCRE_C, "Sucre", name="Sucre", kind="city"),
        city("ancud", ANCUD, "Ancud (Chiloe)", name="Ancud", kind="port"),
        city("tampico", TAMPICO, "Tampico", name="Tampico", kind="port"),
        site("chacabuco", CHACABUCO, "Battle of Chacabuco, 1817", "Battle of Chacabuco", "Q1425658"),
        site("maipu", MAIPU, "Battle of Maipu, 1818", "Battle of Maipu", "Q1073849"),
        site("boyaca", BOYACA, "Battle of Boyaca, 1819", "Battle of Boyaca", "Q1150410"),
        site("carabobo", CARABOBO, "Battle of Carabobo, 1821", "Battle of Carabobo", "Q388210"),
        site("pichincha", PICHINCHA, "Battle of Pichincha, 1822", "Battle of Pichincha", "Q1402751"),
        site("ayacucho", AYACUCHO, "Battle of Ayacucho, 1824", "Battle of Ayacucho", "Q934157"),
        site("tumusla", TUMUSLA, "Battle of Tumusla, 1825", "Battle of Tumusla", "Q5778763"),
        march("andes-route", "Army of the Andes, 1817", chain(ANDES_1817), route_kind="campaign"),
        march("bolivar-route", "Bolivar's armies, 1819 and 1821", chain(BOLIVAR_1819), route_kind="campaign"),
        march("sea-route", "Liberating Expedition, 1820", sea_chain(SEA_PERU), route_kind="voyage"),
        march("sucre-route", "Sucre's march to Quito, 1822", chain(SUCRE_1822), route_kind="campaign"),
        march("upper-route", "Sucre to Upper Peru, 1825", chain(UPPER_PERU), route_kind="campaign"),
        region("chile-held", "extent", "Patriot-held central Chile, 1817", hull(SANTIAGO, VALPARAISO, CHACABUCO, km=30), side="p"),
        region("colombia-held", "extent", "Patriot-held New Granada, 1819", hull(BOGOTA, BOYACA, (-72.0, 6.5), km=40), side="p"),
        region("peru-held", "extent", "Patriot-held Lima area, 1821", hull(LIMA, HUACHO, (-76.7, -11.9), km=15), side="p"),
    ]
    return st.doc(
        schema=3, slug="spanish-american-wars-of-independence", kind="war",
        entity={"name": "Spanish American wars of independence", "wikidata": "Q1123201"},
        title="Spanish American wars of independence, 1808-1833", date_label="1808-1833", year=1808,
        period={"start": {"year": 1808, "month": 9}, "end": {"year": 1833, "month": 9}},
        camera={"center": [-72.0, -8.0], "zoom": 2.6},
        intro="""Between 1808 and 1833 most of the Spanish Empire in the Americas broke apart. The crisis began when Napoleon forced the Bourbon monarchs to abdicate and the Peninsular War left the Spanish world without an accepted king. Juntas formed on both sides of the Atlantic, and the fighting became a mix of civil war between Royalists and Patriots, class and racial conflict, and rivalry between cities. After Ferdinand VII's restoration in 1814 Spain turned its effort to South America, and the war stalemated. Then two pincers closed: San Martin from the south, through Chile and Peru, and Bolivar from the north, through New Granada, Venezuela and Quito. Mexico and Central America, meanwhile, separated through the alliance behind the Plan of Iguala in 1821. The main wars ended in 1825; coastal forts held out until 1825-26, a royalist band fought on in Patagonia until 1832, and Spain gave up plans of reconquest only after Ferdinand VII's death in 1833.""",
        outcome="Patriot victory: Spanish America split into several independent states, largely on the old administrative boundaries; the last coastal forts fell in 1825-26, and Spain gave up plans of reconquest after Ferdinand VII's death in 1833.",
        uncertainty="""All march and sea routes (Army of the Andes, Bolivar's crossings, Sucre's marches, the fleet's course along the coast, San Martin's advance from Ancon, the royal army's retreat from Lima and both armies' approach to Ayacucho) are reconstructed from named waypoints and approximate. The shaded Patriot-held areas are conjectural hulls around named places, not boundaries. The starting point of Bolivar's 1819 march (the Venezuelan plains) and the unit positions at Guanajuato and Iguala are approximate. The Guayaquil meeting is dated 26-27 July 1822; one account of the wars instead places it in the year after Pichincha, after a Peruvian patriot army was destroyed at Ica. The Treaty of Cordoba is dated 24 August 1821 in one account and September 1821 in another. One account places the combined army at Ayacucho under the command of Bolivar and Sucre; another has Bolivar hand Sucre command of the front on 7 October 1824 and withdraw to Lima, with Sucre leading at Ayacucho. Olaneta's death in the Battle of Tumusla is dated 2 April 1825; one account dates the battle to 1 April. The Liberating Expedition's fleet is given as eight warships and sixteen transports, or as eight warships and eleven gunboats, with 12 frigates and a brig with the 4,000 soldiers of the Army of the Andes. Patriot casualties and royalist strength are given as unknown; an unattributed estimate gives 1,000,000 dead in all, with 600,000 in New Spain and 400,000 in New Granada.""",
        legend=[{"swatch": "#1d4ed8", "label": "Patriot armies and areas (reconstructed)", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Royalist forces", "style": "dot"},
                {"swatch": "#16a34a", "label": "March or sea route (reconstructed)", "style": "line"}],
        sources=[{"title": "Spanish American wars of independence - Wikipedia", "url": "https://en.wikipedia.org/wiki/Spanish_American_wars_of_independence", "kind": "web"}],
        sides=[{"id": "p", "name": "Patriots", "color": "#1d4ed8"},
               {"id": "r", "name": "Royalists", "color": "#b91c1c", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}}],
        units=[{"id": "hidalgo", "side": "p", "kind": "group", "label": "Hidalgo's rising"},
               {"id": "andes-army", "side": "p", "kind": "army", "label": "Army of the Andes"},
               {"id": "bolivar-army", "side": "p", "kind": "army", "label": "Bolivar's army"},
               {"id": "fleet", "side": "p", "kind": "fleet", "label": "Liberating Expedition fleet"},
               {"id": "iguala-army", "side": "p", "kind": "army", "label": "Army of the Three Guarantees"},
               {"id": "sanmartin-army", "side": "p", "kind": "army", "label": "San Martin's army"},
               {"id": "royal-army", "side": "r", "kind": "army", "label": "Royal army of Peru"},
               {"id": "sucre-army", "side": "p", "kind": "army", "label": "Sucre's army"},
               {"id": "patriot-army", "side": "p", "kind": "army", "label": "United Liberating Army"}],
        features=features,
    )
