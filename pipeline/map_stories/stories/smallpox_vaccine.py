"""Smallpox vaccine, 1796-1980 - map story builder (schema 3, diffusion).

Sources: Wikipedia articles Smallpox vaccine, Balmis Expedition, Edward Jenner and History of smallpox,
read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points found with `places`; reconstructed: all sea and land routes between
named places, the Somalia area, the European area of 1800, and the exact placing of the Canary stop.

SUPPORT:
jenner-1796: Smallpox vaccine > Early vaccination; Edward Jenner > Invention of the vaccine
inquiry-1798: Smallpox vaccine > Early vaccination; History of smallpox > Edward Jenner
new-world-1799: Smallpox vaccine > Early vaccination
europe-1800: Smallpox vaccine > Early vaccination; Balmis Expedition > Background
departure-1803: Balmis Expedition > Expedition; Smallpox vaccine > Early vaccination
caribbean-1804: Balmis Expedition > Expedition; Smallpox vaccine > Early vaccination
pacific-1805: Balmis Expedition > Expedition; Smallpox vaccine > Early vaccination
return-1806: Balmis Expedition > Expedition
thurgau-1806: Smallpox vaccine > Early vaccination
mandates-1806: Smallpox vaccine > Early vaccination
baden-1809: Smallpox vaccine > Early vaccination
andes-1810: Balmis Expedition > Expedition
eradication: Smallpox vaccine > Eradication of smallpox
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

BERKELEY = (-2.459, 51.691)
LONDON = (-0.128, 51.507)
TRINITY = (-53.358, 48.369)
NYC = (-74.006, 40.713)
BOSTON = (-71.058, 42.359)
MADRID = (-3.704, 40.417)
PARIS = (2.348, 48.853)
MUNICH = (11.575, 48.137)
VIENNA = (16.373, 48.208)
CORUNA = (-8.40, 43.37)
TENERIFE = (-16.251, 28.467)
SANJUAN = (-66.10, 18.47)
LAGUAIRA = (-66.93, 10.60)
CARACAS = (-66.915, 10.506)
HAVANA = (-82.36, 23.14)
CAMPECHE = (-90.537, 19.844)
MEXICO = (-99.133, 19.433)
ACAPULCO = (-99.894, 16.868)
MANILA = (120.98, 14.59)
MACAU = (113.55, 22.18)
CANTON = (113.259, 23.129)
STHELENA = (-5.716, -15.928)
BOGOTA = (-74.084, 4.653)
LIMA = (-77.031, -12.046)
COCHABAMBA = (-66.168, -17.401)
FRAUENFELD = (8.896, 47.556)
LUCCA = (10.503, 43.843)
MOGADISHU = (45.342, 2.035)

ATL1 = [CORUNA, (-9.6, 43.3), (-10.2, 40.0), (-12.5, 35.0), (-15.0, 29.8), (-16.15, 28.55)]
ATL2 = [(-16.15, 28.55), (-30.0, 25.0), (-50.0, 21.0), (-62.0, 19.5), (-66.1, 18.65)]
ATL3 = [(-66.1, 18.65), (-67.0, 19.0), (-67.6, 18.3), (-67.0, 16.5), (-67.0, 13.0), (-66.93, 10.8)]
ATL4 = [(-66.93, 10.8), (-67.5, 13.8), (-72.0, 14.5), (-78.0, 17.0), (-85.8, 21.9), (-84.0, 23.3), (-82.36, 23.2)]
ATL5 = [(-82.36, 23.2), (-85.5, 22.9), (-88.0, 22.6), (-91.2, 22.0), (-91.5, 20.2), (-90.75, 19.85)]
MEX = [CAMPECHE, (-92.9, 18.0), (-96.1, 19.2), MEXICO, (-99.2, 18.0), ACAPULCO]
PAC1 = [(-99.95, 16.78), (-110.0, 14.5), (-130.0, 13.5), (-150.0, 13.0), (-170.0, 13.0), (-179.0, 13.0)]
PAC2 = [(179.0, 13.0), (165.0, 12.5), (150.0, 11.5), (138.0, 11.5), (128.0, 13.0), (124.3, 12.6)]
PAC3 = [(124.3, 12.6), (123.2, 12.7), (122.3, 12.85), (121.7, 13.05), (121.1, 13.62), (120.55, 13.65), (120.2, 14.1), (120.6, 14.35)]
CHINA = [(120.6, 14.35), (120.0, 14.2), (119.5, 15.0), (119.3, 16.5), (118.5, 18.5), (116.5, 20.5), (113.8, 21.8)]
SAL1 = [LAGUAIRA, (-68.5, 9.0), (-72.0, 7.5), BOGOTA]
SAL2 = [BOGOTA, (-76.0, 2.0), (-78.5, -0.2), (-79.5, -5.0), LIMA]
SAL3 = [LIMA, (-72.0, -14.0), (-69.0, -16.5), COCHABAMBA]

V = ("Smallpox vaccine", "Q1037810")
SPAIN = ("Spanish Empire", "Q80702")
USA = ("United States", "Q30")
FRANCE = ("First French Empire", "Q71084")
BRIT = ("Britain", "Q174193")
GB = ("Great Britain", "Q161885")
LUCCA_P = ("Principality of Lucca and Piombino", "Q1995553")


def build() -> dict:
    st = Story()
    jenner = ent("Edward Jenner", "Q40852", role="physician at Berkeley")
    balmis_x = ent("Royal Philanthropic Vaccine Expedition", "Q1217655", role="the Spanish mission")

    # 1
    st.step("jenner-1796", "Cowpox into a boy's arm", "May 1796", """On 14 May 1796 the country doctor Edward Jenner took matter from a cowpox sore on the hand of the milkmaid Sarah Nelmes and scratched it into the arm of James Phipps, an eight-year-old boy at Berkeley in Gloucestershire. The boy had a fever and nothing worse. On 1 July Jenner tried him with smallpox matter and no disease followed. Others had used cowpox before him, among them the Dorset farmer Benjamin Jesty in 1774 and the Holstein teacher Peter Plett in the early 1790s, but Jenner tested the immunity afterwards and showed that the protective matter could pass from one person to the next.""",
            date=when(1796, 5), camera={"center": [-2.5, 51.7], "zoom": 6.5},
            entities=[jenner, ent(*V, role="the technology", show=False)])
    st.state("berkeley", active=True)
    st.put("vaccine", at=list(BERKELEY))

    # 2
    st.step("inquiry-1798", "A book, and a first crossing", "1798", """After the Royal Society declined his paper, Jenner published An Inquiry into the Causes and Effects of the Variolae Vaccinae in London in June 1798. It analysed 23 cases, and the book became a success among the capital's elite and the medical establishment. In the same year the vaccine reached the New World: Dr John Clinch, a boyhood friend and medical colleague of Jenner, introduced it at Trinity in Newfoundland. Jenner wrongly claimed that the protection lasted for life, and he believed that fully effective cowpox matter came from an equine disease, which he mistakenly called grease, but the core claim held.""",
            date=when(1798), camera={"center": [-28.0, 50.0], "zoom": 3.4}, entities=[jenner])
    st.state("london", active=True)
    st.state("trinity", active=True)
    st.put("vaccine", at=list(LONDON), move="march", via=[(-1.2, 51.6)])
    conj(st)
    st.put("newworld", at=list(TRINITY))

    # 3
    st.step("new-world-1799", "New York, 1799", "1799", """In 1799 the New York physician Valentine Seaman vaccinated his own children with matter obtained from Jenner; by one account they were the first people vaccinated in the United States. By 1800 Jenner's work had also reached Benjamin Waterhouse in the United States. Deaths from carefully selected vaccine were close to zero. Variolation, the older method of giving smallpox itself, had first been used in North America in 1721, though it carried a real risk of killing the patient and of spreading the disease.""",
            date=when(1799), camera={"center": [-64.0, 44.0], "zoom": 3.8}, entities=[ent(*USA, role="where Seaman vaccinated", show=True)])
    st.state("nyc", active=True)
    st.hide("newworld")
    st.hide("vaccine")
    st.put("us", at=list(NYC))

    # 4
    st.step("europe-1800", "Translated across Europe", "1800-1801", """By 1800 Jenner's work had been published in all the major European languages, and it had reached Benjamin Waterhouse in the United States, a sign of rapid spread and deep interest. The vaccine arrived in Spain in late 1800, and by the end of 1801 several thousand people there had been vaccinated; the effort was well publicised. In Lutheran Sweden the clergy took the lead in voluntary vaccination as early as 1800, and Liechtenstein carried out its first vaccination in 1801. Mortality with carefully chosen vaccine was close to zero, and it was soon in use all over Europe and the United States.""",
            date=when(1800, end=(1801,)), camera={"center": [-3.0, 46.0], "zoom": 4.2},
            entities=[ent(*SPAIN, role="vaccinated thousands by 1801", show=True), ent(*GB, role="Jenner's country", show=False)])
    st.state("madrid", active=True)
    st.state("boston", active=True)
    st.state("europe", active=True, state="new", area=hull(MADRID, PARIS, MUNICH, LONDON, km=120))
    st.hide("us")
    st.put("spain", at=list(MADRID))

    # 5
    st.step("departure-1803", "Children as carriers", "30 November 1803", """The Spanish crown sent a mission to carry the vaccine to its overseas lands. On 30 November 1803 the Royal Philanthropic Vaccine Expedition left A Coruña on the ship Maria Pita under the military physician Francisco Javier de Balmis. Because only a live infection could be passed on, it carried 22 orphan boys aged 3 to 10: two were infected with cowpox at the start and two more at a time as the voyage went on. With Balmis sailed a deputy surgeon, two assistants, two first-aid practitioners, three nurses and Isabel Zendal Gómez, rectoress of the A Coruña orphanage. The first call was the Canary Islands.""",
            date=when(1803, 11), camera={"center": [-12.0, 36.0], "zoom": 4.6},
            entities=[balmis_x, ent(*SPAIN, role="sponsor", show=True)])
    st.state("coruna", active=True)
    st.state("canaries", active=True)
    st.state("atl1", active=True, line=sea_chain(ATL1))
    st.hide("vaccine")
    st.hide("us")
    st.hide("spain")
    st.put("balmis", start=list(CORUNA), at=list(TENERIFE), move="sail", via=ATL1[1:])
    conj(st)

    # 6
    st.step("caribbean-1804", "Across the Atlantic", "1804", """From the Canaries the expedition crossed to Puerto Rico, where people had already been inoculated with vaccine that came from the Danish colony of Saint Thomas. In Venezuela it split at La Guaira. Balmis went to Caracas and then to Havana, and at his request Cuba sent three enslaved girls to Campeche in Mexico as extra carriers. His deputy José Salvany took a second party toward today's Colombia and the Viceroyalty of Peru.""",
            date=when(1804), camera={"center": [-76.0, 16.0], "zoom": 4.2}, entities=[balmis_x, ent(*SPAIN, show=True)])
    st.state("sanjuan", active=True)
    st.state("laguaira", active=True)
    st.state("caracas", active=True)
    st.state("havana", active=True)
    st.state("campeche", active=True)
    st.state("atl1", line=sea_chain(ATL1, ATL2, ATL3, ATL4, ATL5))
    st.put("balmis", start=list(TENERIFE), at=list(ATL5[-1]), move="sail", via=ATL2[1:] + ATL3[1:] + ATL4[1:] + ATL5[1:-1])
    conj(st)
    st.state("salvanyroute", active=True, line=chain(SAL1))
    st.put("salvany", start=list(LAGUAIRA), at=list(BOGOTA), move="march", via=SAL1[1:-1])
    conj(st)

    # 7
    st.step("pacific-1805", "To Manila, Macao and Canton", "1805-1806", """In New Spain Balmis took on 25 more orphans to keep the vaccine alive across the Pacific. In the Philippines the Catholic church was at first reluctant, until Governor-General Rafael Aguilar set an example by having his five children vaccinated. Balmis then sent most of the expedition back to New Spain and went on to China, where he visited Macao and Canton. The mission had reached the far side of the world, the vaccine carried as live infection in the arms of children.""",
            date=when(1805, end=(1806,)), camera={"center": [150.0, 18.0], "zoom": 2.4}, entities=[balmis_x, ent(*SPAIN, show=True)])
    st.state("mexico", active=True)
    st.state("acapulco", active=True)
    st.state("manila", active=True)
    st.state("macau", active=True)
    st.state("canton", active=True)
    st.state("mexicoroute", active=True, line=chain(MEX))
    st.state("pacificroute", active=True, line=sea_chain(PAC1, PAC2, PAC3, CHINA))
    st.hide("salvany")
    st.hide("balmis")
    st.put("balmis", start=list(ACAPULCO), at=list(CANTON), move="sail", via=PAC1 + PAC2 + PAC3[1:] + CHINA[1:] + [(113.55, 22.2)])
    conj(st)

    # 8
    st.step("return-1806", "Home by Saint Helena", "1806", """On the way back to Spain in 1806 Balmis vaccinated the people of the British colony of Saint Helena, even though Britain and Spain were at war. The mission ran from 1803 to 1806, three years in all. The vaccine had been carried to the Canary Islands, Puerto Rico, Venezuela, Colombia, Ecuador, Peru, Mexico, the Philippines and China. Spanish governors and doctors afterwards used enslaved girls to move the virus between islands, taking lymph from them to inoculate local people.""",
            date=when(1806), camera={"center": [-5.0, -10.0], "zoom": 3.2}, entities=[balmis_x, ent(*BRIT, role="held Saint Helena", show=False)])
    st.state("sthelena", active=True)
    st.hide("balmis")
    st.put("balmis", start=list(STHELENA), at=list(STHELENA))

    # 9
    st.step("thurgau-1806", "The first compulsory law", "26 March 1806", """On 26 March 1806 the Swiss canton of Thurgau became the first state in the world to make smallpox vaccination compulsory, by order of the cantonal councillor Jakob Christoph Scherb. Napoleon, for his part, was an early supporter and ordered army recruits to be vaccinated, with a programme for the French army and the Imperial Guard.""",
            date=when(1806, 3), camera={"center": [8.9, 47.5], "zoom": 5.4}, entities=[ent(*FRANCE, role="vaccinated its army", show=True)])
    st.state("frauenfeld", active=True, state="new")
    st.hide("balmis")

    # 10
    st.step("mandates-1806", "Lucca and Bavaria follow", "December 1806 - 1807", """On 25 December 1806 Elisa Bonaparte issued a similar order for her Principality of Lucca and Piombino. Bavaria brought in a comparable measure on 26 August 1807. Lucca was a client state of Napoleonic France. In England compulsory infant vaccination came much later, with the Vaccination Act 1853. By 1871 parents could be fined for non-compliance and then imprisoned for non-payment, which intensified opposition, and further acts allowed exemption in 1898 and 1907.""",
            date=when(1806, 12, end=(1807, 8)), camera={"center": [10.5, 46.0], "zoom": 5.0},
            entities=[ent(*LUCCA_P, role="ruled by Elisa Bonaparte", show=True)])
    st.state("lucca", active=True, state="new")
    st.state("munich", active=True, state="new")

    # 11
    st.step("baden-1809", "Baden and Massachusetts", "1809", """In 1809 Baden followed with a compulsory measure, and in the United States Massachusetts became the first state to impose compulsory vaccination. The United States regulated the matter state by state: sequences of compulsion, opposition and repeal followed, and by 1930 infant vaccination was compulsory in ten states, including Massachusetts. Prussia acted in 1815 and Sweden in 1816, beyond this story's first years, but the pattern of a state-enforced vaccine was by now set on both sides of the Atlantic.""",
            date=when(1809), camera={"center": [-30.0, 46.0], "zoom": 2.8}, entities=[ent(*USA, show=True)])
    st.state("boston", state="new")

    # 12
    st.step("andes-1810", "Salvany's long road", "1810", """José Salvany, the deputy surgeon, went toward today's Colombia and the Viceroyalty of Peru (Ecuador, Peru, Chile and Bolivia), taking the vaccine to the west and east coasts of Spanish South America. The voyage of his party lasted seven years and cost him his life: he died in 1810 at Cochabamba. The Venezuelan poet Andrés Bello wrote an ode to Balmis. The expedition's work thus did not end with Balmis's return in 1806; it had also carried translations of a treatise on the vaccine for the local vaccine commissions that were to be founded.""",
            date=when(1810), camera={"center": [-74.0, -6.0], "zoom": 3.6}, entities=[balmis_x, ent(*SPAIN, show=True)])
    st.state("lima", active=True)
    st.state("cochabamba", active=True)
    st.state("salvanyroute", line=chain(SAL1, SAL2, SAL3))
    st.put("salvany", start=list(BOGOTA), at=list(COCHABAMBA), move="march", via=SAL2[1:] + SAL3[1:-1])
    conj(st)

    # 13
    st.step("eradication", "Smallpox ends", "1967-1980", """From 1967 a World Health Organization unit headed by Donald Henderson ran an international search for outbreaks backed by vaccination. The last case in the Americas was in Brazil in 1971, in south-east Asia in Indonesia in 1972, and on the Indian subcontinent in Bangladesh in 1975. After two years of intensive searching, the last endemic case anywhere occurred in Somalia in October 1977. A global commission concluded in December 1979 that smallpox had been eradicated, and the WHO General Assembly endorsed that conclusion in May 1980. It remains the only human disease to have been eradicated.""",
            date=when(1967, end=(1980, 5)), camera={"center": [45.0, 5.0], "zoom": 3.6},
            entities=[ent("Donald A. Henderson", "Q1239660", role="headed the WHO unit"), ent(*V, show=False)])
    st.state("somalia", active=True, state="recovered", area=hull(MOGADISHU, (44.6, 2.6), (45.6, 3.2), km=50))
    st.hide("balmis")

    features = [
        city("berkeley", BERKELEY, "Berkeley", name="Berkeley", kind="town"),
        city("london", LONDON, "London", name="London", kind="city"),
        city("trinity", TRINITY, "Trinity, Newfoundland", name="Trinity, Newfoundland", kind="port"),
        city("nyc", NYC, "New York", name="New York City", kind="port"),
        city("boston", BOSTON, "Boston", name="Boston", kind="port"),
        city("madrid", MADRID, "Madrid", name="Madrid", kind="city"),
        city("coruna", CORUNA, "A Coruña", name="A Coruña", kind="port"),
        city("canaries", TENERIFE, "Canary Islands (Tenerife)", name="Canary Islands", kind="port", conjectural=True),
        city("sanjuan", SANJUAN, "San Juan", name="San Juan, Puerto Rico", kind="port", conjectural=True),
        city("laguaira", LAGUAIRA, "La Guaira", name="La Guaira", kind="port"),
        city("caracas", CARACAS, "Caracas", name="Caracas", kind="city"),
        city("havana", HAVANA, "Havana", name="Havana", kind="port"),
        city("campeche", CAMPECHE, "Campeche", name="Campeche", kind="port"),
        city("mexico", MEXICO, "Mexico City", name="Mexico City", kind="city"),
        city("acapulco", ACAPULCO, "Acapulco", name="Acapulco", kind="port"),
        city("manila", MANILA, "Manila", name="Manila", kind="port"),
        city("macau", MACAU, "Macao", name="Macau", kind="port"),
        city("canton", CANTON, "Canton", name="Guangzhou", kind="port"),
        city("sthelena", STHELENA, "Saint Helena", name="Jamestown, Saint Helena", kind="port"),
        city("frauenfeld", FRAUENFELD, "Thurgau (Frauenfeld)", name="Thurgau", kind="town"),
        city("lucca", LUCCA, "Lucca", name="Lucca", kind="city"),
        city("munich", MUNICH, "Munich", name="Munich", kind="city"),
        city("lima", LIMA, "Lima", name="Lima", kind="city", conjectural=True),
        city("cochabamba", COCHABAMBA, "Cochabamba", name="Cochabamba", kind="city"),
        march("atl1", "Balmis's Atlantic route, 1803-04", sea_chain(ATL1), route_kind="voyage", conjectural=True),
        march("mexicoroute", "Across New Spain", chain(MEX), route_kind="road", conjectural=True),
        march("pacificroute", "Pacific crossing to Manila and China", sea_chain(PAC1, PAC2, PAC3, CHINA), route_kind="voyage", conjectural=True),
        march("salvanyroute", "Salvany's party in South America", chain(SAL1), route_kind="voyage", conjectural=True),
        region("europe", "spread", "Vaccination across western Europe by 1800-01", hull(MADRID, PARIS, MUNICH, LONDON, km=120), conjectural=True),
        region("somalia", "affected", "Somalia, where the last endemic case occurred, 1977", hull(MOGADISHU, (44.6, 2.6), (45.6, 3.2), km=50), conjectural=True),
    ]
    return st.doc(
        schema=3, slug="smallpox-vaccine", kind="exploration",
        entity={"name": "Smallpox vaccine", "wikidata": "Q1037810"},
        title="Smallpox vaccine: Jenner's cowpox spreads, 1796-1980", date_label="1796-1980", year=1796,
        period={"start": {"year": 1796, "month": 5}, "end": {"year": 1980, "month": 5}},
        camera={"center": [-20.0, 30.0], "zoom": 2.2},
        intro="""In 1796 a Gloucestershire doctor, Edward Jenner, showed that cowpox gave protection against smallpox, the first vaccine against a contagious disease. Before him the world's answer had been variolation, inoculation with smallpox itself, which was practised in China, Africa and the Ottoman lands and brought to Britain and Boston in the early 18th century at some risk to the patient. Jenner's published Inquiry of 1798 carried cowpox vaccination across Europe and, with Spanish royal backing, across the Atlantic and the Pacific in the arms of orphan children. States began to compel it from 1806. The World Health Organization ran a global vaccination campaign from 1958 to 1977, with an international search for outbreaks from 1967, and the last endemic case came in 1977.""",
        outcome="Cowpox vaccination spread quickly; compulsory laws followed from 1806, and the vaccine eventually took part in the only eradication of a human disease.",
        uncertainty="""Every sea and land route is reconstructed between the named stopping places; the paths between them are not recorded. The Canary Islands stop is placed at Tenerife and the Puerto Rico stop at San Juan without either being named; Balmis's landing in Mexico is placed at Campeche, where Cuba sent the three girls, although his own recorded stops there are Mérida, Veracruz and Mexico City; and Salvany's road is drawn through Bogotá and Lima, where only today's Colombia and the Viceroyalty of Peru are named. The area of western Europe in 1800 is a reconstruction around Madrid, Paris, Munich and London, and the Somalia area is only a region around Mogadishu, not the place of the last case. The expedition's sailing from Spain is dated 30 November 1803 in one account and 1804 in others; its sailing from Acapulco for Manila is dated only to 1806, the year Balmis was also back in Spain; the other landfalls are undated, so the Atlantic and Pacific legs are dated only by year, and the 1805 start of the Pacific leg is a reconstruction. Seaman's children are called the first people vaccinated in the United States in one account, while another gives Benjamin Waterhouse, who vaccinated four of his children, as the first. The date of compulsion in England is given as 1853, with the Vaccination Act, and in a list of national dates as 1867. Jenner was not the first to use cowpox; who first tried it cannot be answered with certainty, and most is known about Jesty, Plett and Fewster.""",
        legend=[{"swatch": "#0f766e", "label": "Vaccine route (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Area reached (reconstructed)", "style": "fill"}],
        sources=[{"title": "Smallpox vaccine - Wikipedia", "url": "https://en.wikipedia.org/wiki/Smallpox_vaccine", "kind": "web"},
                 {"title": "Balmis Expedition - Wikipedia", "url": "https://en.wikipedia.org/wiki/Balmis_Expedition", "kind": "web"},
                 {"title": "Edward Jenner - Wikipedia", "url": "https://en.wikipedia.org/wiki/Edward_Jenner", "kind": "web"},
                 {"title": "History of smallpox - Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_smallpox", "kind": "web"},
                 {"title": "Francisco Javier de Balmis - Wikipedia", "url": "https://en.wikipedia.org/wiki/Francisco_Javier_de_Balmis", "kind": "web"},
                 {"title": "Valentine Seaman - Wikipedia", "url": "https://en.wikipedia.org/wiki/Valentine_Seaman", "kind": "web"},
                 {"title": "Benjamin Waterhouse - Wikipedia", "url": "https://en.wikipedia.org/wiki/Benjamin_Waterhouse", "kind": "web"}],
        sides=[{"id": "v", "name": "Vaccination", "color": "#0f766e"}],
        units=[{"id": "vaccine", "side": "v", "kind": "group", "label": "Jenner's cowpox vaccine"},
               {"id": "newworld", "side": "v", "kind": "group", "label": "Clinch's vaccine at Trinity"},
               {"id": "us", "side": "v", "kind": "group", "label": "Seaman's vaccination"},
               {"id": "spain", "side": "v", "kind": "group", "label": "Vaccine in Spain"},
               {"id": "balmis", "side": "v", "kind": "expedition", "label": "Balmis and the orphans"},
               {"id": "salvany", "side": "v", "kind": "expedition", "label": "Salvany's party"}],
        features=features,
    )
