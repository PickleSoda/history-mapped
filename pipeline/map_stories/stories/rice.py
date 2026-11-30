"""Rice, from the Yangtze across Asia to Africa, Europe and the Americas, c. 7000 BC to 1787 — map story builder (schema 3, diffusion).
Sources: Wikipedia 'Rice', 'History of rice cultivation', 'Austronesian peoples', 'Dapenkeng culture', 'Columbian exchange',
read through `brief` and `research`. Anchors: city points from OSM via `places`; Q-ids only those listed by the brief.
Reconstructed: every spread route and every reach region (conjectural hulls around named places)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

YANGTZE_LOW = (121.0, 30.5)
YANGTZE_MID = (112.3, 30.4)
NORTH = (113.5, 34.5)
KOREA = (127.0, 37.0)
KYUSHU = (130.9, 33.5)
KYOTO = (135.77, 35.01)
TAIWAN = (121.40, 25.15)  # Dapenkeng type site, Bali District, northern Taiwan
LUZON = (121.0, 17.0)
JAVA = (110.4, -7.3)
BALI = (115.1, -8.2)  # north Bali, near the coast
GANGES = (82.9, 26.9)
INDUS = (68.0, 27.0)
NIGER = (-4.2, 14.3)  # inland delta of the upper Niger, Mali (Djenne-Mopti), per the Oryza glaberrima article
SENEGAL = (-15.5, 14.5)
SUSA = (48.25, 32.19)
MOHENJO = (68.14, 27.33)
HARAPPA = (72.86, 30.63)
NANGUANLI = (120.27, 23.11)  # Tainan Science Park lowland, not the Central Range
PARTHIA = (59.0, 36.5)
BACTRIA = (66.9, 36.7)
BABYLON = (44.4, 32.5)
SYRIA = (37.0, 35.5)
CAESAREA = (34.9, 32.5)
NILE = (31.0, 30.9)
MADAGASCAR = (49.4, -18.1)
MOMBASA = (39.67, -4.05)
GUAM = (144.8, 13.5)
MANILA = (120.98, 14.59)
SEVILLE = (-5.99, 37.39)
VALENCIA = (-0.376, 39.47)
CORDOBA = (-4.78, 37.89)
PALERMO = (13.36, 38.12)
PISA = (10.4, 43.72)
MILAN = (9.19, 45.46)
PAVIA = (9.16, 45.19)
VERACRUZ = (-96.14, 19.2)
SALVADOR = (-38.5, -13.0)
CHARLESTON = (-79.94, 32.79)
SAINT_LOUIS = (-16.5, 16.03)
BASRA = (47.8, 30.5)
SACRAMENTO = (-121.6, 39.4)
CAPE = (19.5, -35.5)  # at sea, south of Cape Agulhas

# route segments
ASIA1 = [YANGTZE_MID, (116.0, 30.8), YANGTZE_LOW]
NORTHWARD = [YANGTZE_LOW, (118.0, 33.0), NORTH]
EASTWARD = [NORTH, (120.0, 37.0), KOREA, (129.0, 35.0), KYUSHU]
JAPAN2 = [KYUSHU, (132.8, 34.3), KYOTO]
STRAIT = [(119.5, 26.0), TAIWAN]
LUZON_SEG = [TAIWAN, (121.2, 25.35), (120.0, 24.0), (119.9, 22.5), (120.5, 21.2), (120.6, 19.5), (120.2, 18.5),
             (119.4, 16.0)]  # at sea, down the Taiwan Strait and off western Luzon
ISEA = [(119.4, 16.0), (117.0, 10.0), (112.5, 4.0), (108.6, 2.5), (107.8, -1.5), (111.0, -5.5), (114.0, -6.3),
        (115.0, -7.6), BALI]  # west of Palawan and Borneo, through the Java Sea
INDIA = [GANGES, (75.0, 27.5), INDUS]
LUZON_LAND = [(100.0, 21.0), (104.0, 13.0)]
AFRICA1 = [NIGER, (-8.0, 13.0), (-12.0, 13.6), SENEGAL]
OCEAN = [(105.5, -6.8), (85.0, -10.5), (62.0, -14.5), MADAGASCAR]
EASTAF = [MADAGASCAR, (50.4, -17.0), (51.0, -15.3), (50.0, -11.5), (47.5, -11.3), (44.0, -10.9), (41.0, -6.5),
          MOMBASA]  # round the northern cape of Madagascar, past the Comoros
WEST = [BACTRIA, PARTHIA, BABYLON, SYRIA, CAESAREA, NILE]
ISLAM = [NILE, (28.5, 30.6), (20.1, 32.1), (20.4, 30.6), (19.0, 30.0), (17.0, 30.4), (15.5, 31.2), (14.3, 32.2),
         (13.0, 32.6), (11.0, 33.0), (10.0, 33.7), (10.2, 35.6), (10.2, 36.8), (3.0, 36.7), (0.3, 35.7),
         (-1.9, 34.7), (-4.0, 34.3), (-5.9, 35.8), SEVILLE]  # overland, round the Gulf of Sidra and inland of the Alboran Sea
SICILY = [(10.2, 36.8), PALERMO]
ITALY = [PALERMO, (12.5, 41.0), PISA, MILAN]
GUAM_SEG = [MANILA, (133.0, 14.0), GUAM]
ATL = [SEVILLE, (-9.5, 36.5), (-17.0, 30.0), (-45.0, 22.0), (-63.9, 18.1), (-64.7, 17.4), (-66.5, 17.4), (-71.5, 16.9),
       (-76.0, 17.2), (-80.5, 18.3), (-85.8, 21.5), (-86.6, 22.6), (-92.5, 21.6), VERACRUZ]  # Anegada Passage, south of Cuba, Yucatan Channel
BRAZIL = [(-9.14, 38.72), (-17.0, 28.0), (-30.0, 0.0), (-33.5, -8.0), (-37.5, -13.5), SALVADOR]  # off the Brazilian bulge
MADA_CAR = [MADAGASCAR, (47.0, -26.0), (35.0, -34.0), CAPE, (0.0, -30.0), (-30.0, 0.0), (-65.0, 28.0), (-76.0, 32.0), CHARLESTON]
SENEGAMBIA = [SAINT_LOUIS, (-35.0, 20.0), (-65.0, 28.0), (-76.0, 32.0), CHARLESTON]


def build() -> dict:
    st = Story()
    st.step("yangtze", "Domestication on the Yangtze", "c. 7000 BC",
            """Archaeology and genetics put the first domestication of Asian rice, Oryza sativa, about 9,000 years ago in the Yangtze basin of China, from the wild grass Oryza rufipogon. Two centres are proposed: the lower Yangtze, linked to the ancestors of the Austronesians, and the middle Yangtze, linked to early Hmong-Mien speakers. Both were populous and traded with each other, which carried the crop through southern China. Genetic work finds a single domestication event behind both indica and japonica rice.""",
            date=when(-7000, end=(-5000,)), camera={"center": [116.5, 31.0], "zoom": 4.6},
            entities=[ent("Yangtze Delta", "Q1195076", role="lower Yangtze centre")])
    st.state("origin-low", active=True, area=hull((120.0, 31.0), (121.5, 30.0), (119.5, 29.5), km=60))
    st.state("origin-mid", active=True, area=hull((111.5, 30.5), (113.5, 30.0), (112.5, 29.0), km=60))
    st.state("hearth", active=True)
    st.put("farmers", start=list(YANGTZE_MID), at=list(YANGTZE_LOW), move="spread", via=[(116.0, 30.8)])
    conj(st)
    st.state("route-asia", active=True, line=chain(ASIA1))

    st.step("north", "Into the millet lands", "c. 4000 BC",
            """By about 4000 to 3800 BC rice was a regular secondary crop in the southernmost Sino-Tibetan farming cultures, reaching the millet growers of the Yangshao and Dawenkou world by contact with the Yangtze cultures. It did not displace millet in the north, whose climate suited it less, and the two grains were grown side by side along the southern edge of the millet belt. In the late Neolithic, 3500 to 2500 BC, paddy fields and large settlements around the Qujialing-Shijiahe and Liangzhu centres show rice farming at an intensive scale.""",
            date=when(-4000, end=(-2500,)), camera={"center": [116.5, 32.5], "zoom": 4.6},
            entities=[ent("Yangshao culture", "Q854631", role="millet farmers reached by rice"),
                      ent("Liangzhu culture", "Q1204909", role="late Neolithic rice centre")])
    st.state("china-reach", active=True, area=hull(YANGTZE_MID, YANGTZE_LOW, NORTH, (110.0, 26.0), (118.0, 25.5), km=60))
    st.state("route-asia", line=chain(ASIA1, NORTHWARD))
    st.put("farmers", at=list(NORTH), move="spread", via=[(118.0, 33.0)])
    conj(st)

    st.step("taiwan", "Across the strait to Taiwan", "c. 3500-2000 BC",
            """The Dapenkeng culture appeared in northern Taiwan between 4000 and 3000 BC by one dating; another places its migration into Taiwan between 3500 and 2000 BC. Most scholars think it was brought across the Taiwan Strait by speakers of early Austronesian languages. Carbonised rice and millet from the Nanguanli site, about 2800 BC, point to wet rice fields beside dry millet plots. A study of rice genomes links the southward push of tropical japonica rice to the cooling event of about 4,200 years ago. No mainland ancestor of the Dapenkeng culture has been identified, though shared features suggest continuing contacts.""",
            date=when(-3500, end=(-2000,)), camera={"center": [120.6, 24.6], "zoom": 5.0},
            entities=[ent("Dapenkeng culture", "Q9884947", role="first Austronesian farmers on Taiwan"),
                      ent("Austronesian peoples", "Q861225", role="carriers of rice southward")])
    st.hide("farmers")
    st.state("taiwan-reach", active=True, area=hull((121.5, 25.1), (120.2, 23.0), (120.9, 22.0), km=25))
    st.state("route-taiwan", active=True, line=sea_chain(STRAIT))
    st.state("nanguanli", active=True)
    st.put("austro", start=[119.5, 26.0], at=list(TAIWAN), move="sail")
    conj(st)

    st.step("korea", "Dry rice to Korea and Japan", "3500-300 BC",
            """Dry-land rice reached the Korean peninsula and Japan at some point between 3500 and 1200 BC, grown on small, impermanent plots, sometimes with wild grains mixed in. Little social or economic effect shows in the archaeological record before 1500 BC. Intensive wet-paddy farming came to Korea shortly before or during the Middle Mumun period, about 850 to 550 BC, and reached Japan by the end of the Jomon or the start of the Yayoi, about 300 BC. The temperate japonica rice of Korea and Japan is tied in the genetic work to the same cooling event.""",
            date=when(-3500, end=(-300,)), camera={"center": [123.0, 36.0], "zoom": 4.4},
            entities=[ent("Korea", "Q18097", role="peninsula reached by rice"),
                      ent("Japanese archipelago", "Q841337", role="archipelago reached by rice")])
    st.hide("austro")
    st.state("ne-asia-reach", active=True, area=hull(KOREA, (126.2, 34.8), KYUSHU, (132.8, 34.4), (129.5, 36.0), km=50))
    st.state("route-asia", line=chain(ASIA1, NORTHWARD, EASTWARD))
    st.put("farmers", start=list(NORTH), at=list(KYUSHU), move="spread", via=[(120.0, 37.0), KOREA])
    conj(st)

    st.step("india", "Rice in the Ganges plain", "c. 2000 BC",
            """Rice at Lahuradewa in Uttar Pradesh has been dated as early as 6000 BC, but whether it was domesticated is disputed, and the earliest remains there may come from hunter-gatherers collecting wild rice. The earliest unambiguous domesticated rice of northern India dates to about 2000 BC. Rice was already cultivated in the Indus Valley Civilisation in the 3rd millennium BC. One account has local indica rice, grown from wild Oryza nivara, joined around 2000 BC by wetland japonica; a genomic study instead proposes that indica arose when japonica reached India about 4,500 years ago and hybridised with a proto-indica or wild rice.""",
            date=when(-2000, end=(-1500,)), camera={"center": [77.0, 27.5], "zoom": 4.4},
            entities=[ent("Lahuradewa", "Q24907868", role="early rice site, domestication disputed"),
                      ent("Indus Valley Civilisation", "Q42534", role="rice grown in the 3rd millennium BC")])
    st.hide("farmers")
    st.state("india-reach", active=True, area=hull(GANGES, (88.0, 25.0), (75.5, 28.5), (80.0, 24.0), km=70))
    st.state("indus-reach", active=True, area=hull(MOHENJO, HARAPPA, (70.5, 28.2), km=70))

    st.step("island-se-asia", "The Austronesian voyages south", "c. 2000-500 BC",
            """From about 2000 to 1500 BC settlers from Taiwan began the Austronesian expansion into Luzon, bringing rice farming with them. From Luzon they spread to Borneo, the Malay Peninsula and Sumatra, and south to Sulawesi and Java. By 500 BC intensive wet-rice agriculture is attested in Java and Bali, especially near fertile volcanic soils. Rice reached the Austroasiatic and Kra-Dai peoples of the mainland south by about 3000 BC through other contacts. It is speculated that rice did not survive the early voyages into Micronesia and the wider Pacific; only much later, between AD 900 and 1700, did Austronesian voyagers bring it to Guam.""",
            date=when(-2000, end=(-500,)), camera={"center": [112.0, 8.0], "zoom": 3.8},
            entities=[ent("Luzon", "Q125384", role="first island landfall after Taiwan"),
                      ent("Java", "Q3757", role="intensive paddies by 500 BC"),
                      ent("Austronesian peoples", "Q861225", role="seafaring carriers"),
                      ent("Southeast Asia", "Q11708", role="region")])
    st.state("isea-reach", active=True, area=hull(LUZON, (121.5, 14.0), (116.5, 6.0), (111.0, 1.5), (102.0, 3.0), (106.0, -6.2), (114.5, -8.2), km=70))
    st.state("route-taiwan", line=sea_chain(STRAIT, LUZON_SEG, ISEA))
    st.put("austro", start=list(TAIWAN), at=list(BALI), move="sail",
           via=LUZON_SEG[1:] + ISEA[1:-1])
    conj(st)

    st.step("west-africa", "African rice on the inland Niger delta", "c. 1500-800 BC",
            """Africa had its own rice. Oryza glaberrima was domesticated independently in West Africa some 3,000 to 3,500 years ago, in the inland delta of the upper Niger, in what is now Mali. Between 1500 and 800 BC it spread from that centre as far as Senegal, but it never developed far from its home region. Women have long played a vital part in growing rice in Africa. African rice is hardy, pest-resistant and low-labour, with a distinct nutty flavour, but higher-yielding Asian rice has largely replaced it.""",
            date=when(-1500, end=(-800,)), camera={"center": [-9.5, 14.0], "zoom": 4.8},
            entities=[ent("Oryza glaberrima", "Q2670252", role="African rice"),
                      ent("Africa (continent)", "Q15", role="home of African rice")])
    st.hide("austro")
    st.state("africa-reach", active=True, area=hull(NIGER, (-3.5, 15.4), (-6.3, 13.4), (-8.0, 12.6), (-12.0, 13.0), SENEGAL, km=80))
    st.state("route-africa", active=True, line=chain(AFRICA1))
    st.put("tillers", start=list(NIGER), at=list(SENEGAL), move="spread", via=[(-8.0, 13.0), (-12.0, 13.6)])
    conj(st)

    st.step("antiquity", "Into the Classical world", "c. 330 BC - 300 AD",
            """Soldiers returning from Alexander's expedition made rice known to the Greeks, and in the Hellenistic period it was well known as far west as Parthia. Strabo, citing the earlier writer Aristobulus, reports it widely grown in Bactria, Babylon, Susis and Lower Syria. Rice reached Asia Minor in the early centuries AD, and Jewish farmers in Roman Palestine grew a fine, large-kernelled rice; the Talmuds place it at Caesarea and in Babylonia. The Classical world imported rice from Egypt and perhaps west Asia, and large deposits of first-century AD rice have been found in Roman camps in Germany.""",
            date=when(-330, end=(300,)), camera={"center": [45.0, 33.0], "zoom": 3.6},
            entities=[ent("Bactria", "Q132646", role="rice grown, per Strabo"),
                      ent("Roman Egypt", "Q202311", role="rice exported to the Roman world")])
    st.hide("tillers")
    st.state("west-reach", active=True, area=hull(PARTHIA, BACTRIA, BABYLON, SUSA, SYRIA, CAESAREA, (44.0, 36.0), km=70))
    st.state("route-west", active=True, line=chain(WEST))
    st.put("traders", start=list(BACTRIA), at=list(NILE), move="trade", via=[PARTHIA, BABYLON, SYRIA])
    conj(st)

    st.step("madagascar", "Austronesian settlers reach Madagascar", "1st millennium AD",
            """Rice and other Southeast Asian food plants reached Madagascar, the Comoros and the East African coast by about the first millennium AD, carried by Austronesian settlers from the Greater Sunda Islands. Asian rice was also introduced to East Africa early in the Common Era; by one account it then spread westward and displaced the African species in places, by another it reached West Africa in the late 1800s. The sea road across the Indian Ocean is not recorded in detail; the route is a reconstruction between the known homeland and the known landfalls.""",
            date=when(1, end=(1000,)), camera={"center": [70.0, -8.0], "zoom": 3.0},
            entities=[ent("Austronesian peoples", "Q861225", role="settlers")])
    st.hide("traders")
    st.state("madagascar-reach", active=True, area=hull((49.2, -15.5), (47.5, -24.0), (44.5, -21.0), (44.0, -16.5), km=40))
    st.state("route-ocean", active=True, line=sea_chain(OCEAN, EASTAF))
    st.put("voyagers", start=[105.5, -6.8], at=list(MADAGASCAR), move="sail", via=[(85.0, -10.5), (62.0, -14.5)])
    conj(st)

    st.step("islam", "Carried west by the Islamic world", "8th-9th century",
            """The Umayyad Caliphate brought Asian rice to the Iberian Peninsula in the 8th century, from where it spread progressively from the south. The Islamic powers may also have started cultivation in Sicily in the 9th century. After the Islamic conquest, cultivation in the east moved north to Nisibin, to the southern Caspian shore in Gilan and Mazanderan, and beyond into the Volga valley. Rice was already relatively widespread in antiquity and was not a product of the Islamic Agricultural Revolution. The route is a reconstruction of a spread by stages, not a single journey.""",
            date=when(711, end=(900,)), camera={"center": [10.0, 36.0], "zoom": 3.4},
            entities=[ent("Umayyad Caliphate", "Q8575586", role="brought rice to Iberia")])
    st.hide("voyagers")
    st.state("iberia-reach", active=True, area=hull(SEVILLE, CORDOBA, VALENCIA, (-2.5, 38.0), km=60))
    st.state("sicily-reach", active=True, area=hull(PALERMO, (15.2, 37.5), (12.6, 37.7), km=40))
    st.state("route-islam", active=True, line=chain(ISLAM))
    st.put("traders", start=list(NILE), at=list(SEVILLE), move="trade", via=ISLAM[1:-1])
    conj(st)

    st.step("italy", "The Lombard plain", "1468-1475",
            """In Sicily rice was an important crop long before it is noted in the plain of Pisa in 1468 and in the Lombard plain in 1475. There its cultivation was promoted by Ludovico Sforza, Duke of Milan, and demonstrated on his model farms. After the 15th century rice spread throughout Italy and then France, and in the age of European exploration on to all the continents. Italian rices still hold a place in European cooking: arborio is the rice of risotto, and Carnaroli is called the king of Italian rice for its cooking qualities.""",
            date=when(1468, end=(1475,)), camera={"center": [11.0, 43.5], "zoom": 5.4},
            entities=[ent("Po Valley", "Q202207", role="Lombard rice country"),
                      ent("Ludovico Sforza", "Q236853", role="promoted rice in Lombardy")])
    st.state("italy-reach", active=True, area=hull(PISA, MILAN, PAVIA, (11.5, 44.9), km=45))
    st.state("route-italy", active=True, line=chain(ITALY))
    st.put("traders", start=list(PALERMO), at=list(MILAN), move="trade", via=[PISA])
    conj(st)

    st.step("columbian", "Across the Atlantic after 1492", "1520s",
            """Rice crossed the ocean as part of the Columbian exchange. Spanish colonizers introduced Asian rice to Mexico in the 1520s at Veracruz, and the Portuguese, with the Africans they enslaved, brought it to colonial Brazil at about the same time. Recent scholarship suggests that enslaved Africans played an active part in establishing rice in the New World and that African rice was important early on. Rice was also independently domesticated in South America from Amazon wild rice before the 14th century, a separate strand not followed here.""",
            date=when(1520, end=(1530,)), camera={"center": [-45.0, 20.0], "zoom": 2.9},
            entities=[ent("Africa (continent)", "Q15", role="African rice and enslaved rice growers")])
    st.hide("traders")
    st.state("mexico-reach", active=True, area=hull(VERACRUZ, (-97.0, 20.5), (-95.5, 18.0), km=40))
    st.state("brazil-reach", active=True, area=hull(SALVADOR, (-39.0, -12.0), (-38.8, -14.5), km=40))
    st.state("route-atl", active=True, line=sea_chain(ATL))
    st.state("route-brazil", active=True, line=sea_chain(BRAZIL))
    st.put("carrier", start=list(SEVILLE), at=list(VERACRUZ), move="sail", via=ATL[1:-1])
    conj(st)

    st.step("carolina", "Carolina rice", "1694-1787",
            """In 1694 rice arrived in South Carolina, probably from Madagascar. By a tradition that may be apocryphal, a pirate, blown off course on his way back from Madagascar, put into Charleston and gave seed rice to Henry Woodward, who planted it. The settlers were unfamiliar with the crop, yet within the first fifty years of settlement it became the colony's dominant crop. Enslaved people from Senegambia and coastal Sierra Leone who knew rice fetched the highest prices at Charleston, and from them the planters learned to dike the marshes and flood the fields. Waterpower for the mills came in 1787. By the American Revolution rice was British North America's fourth most valuable export.""",
            date=when(1694, end=(1787,)), camera={"center": [-60.0, 28.0], "zoom": 3.0},
            entities=[ent("British North America", "Q248452", role="colonies growing the rice")])
    st.state("carolina-reach", active=True, area=hull(CHARLESTON, (-81.1, 32.0), (-79.3, 33.4), km=35))
    st.state("route-mada", active=True, line=sea_chain(MADA_CAR))
    st.state("route-senegambia", active=True, line=sea_chain(SENEGAMBIA))
    st.hide("carrier")
    st.put("seedship", start=list(MADAGASCAR), at=list(CHARLESTON), move="sail",
           via=[(47.0, -26.0), (35.0, -34.0), CAPE, (0.0, -30.0), (-30.0, 0.0), (-65.0, 28.0), (-76.0, 32.0)])
    conj(st)

    features = [
        site("hearth", (116.5, 30.5), "Yangtze rice hearth", "Yangtze basin", None),
        site("nanguanli", NANGUANLI, "Nanguanli, about 2800 BC", "Nanguanli site", None),
        city("seville", SEVILLE, "Seville", name="Seville", qid=None, kind="city"),
        city("milan", MILAN, "Milan", name="Milan", qid=None, kind="city"),
        city("charleston", CHARLESTON, "Charleston", name="Charleston", qid=None, kind="port"),
        city("veracruz", VERACRUZ, "Veracruz", name="Veracruz", qid=None, kind="port"),
        march("route-asia", "Rice across China, Korea and Japan", chain(ASIA1), route_kind="migration"),
        march("route-taiwan", "Austronesian voyages", sea_chain(STRAIT), route_kind="migration"),
        march("route-africa", "African rice, Niger to Senegal", chain(AFRICA1), route_kind="migration"),
        march("route-west", "Rice in the Hellenistic Near East", chain(WEST), route_kind="trade"),
        march("route-ocean", "Across the Indian Ocean", sea_chain(OCEAN), route_kind="migration"),
        march("route-islam", "Westward through the Islamic lands", chain(ISLAM), route_kind="trade"),
        march("route-italy", "Into Italy", chain(ITALY), route_kind="trade"),
        march("route-atl", "To Mexico", sea_chain(ATL), route_kind="voyage"),
        march("route-brazil", "To Brazil", sea_chain(BRAZIL), route_kind="voyage"),
        march("route-mada", "Madagascar to Carolina (probable origin)", sea_chain(MADA_CAR), route_kind="voyage"),
        march("route-senegambia", "Rice growers to Carolina", sea_chain(SENEGAMBIA), route_kind="voyage"),
    ]
    reaches = {
        "origin-low": hull((120.0, 31.0), (121.5, 30.0), (119.5, 29.5), km=60),
        "origin-mid": hull((111.5, 30.5), (113.5, 30.0), (112.5, 29.0), km=60),
        "china-reach": hull(YANGTZE_MID, YANGTZE_LOW, NORTH, km=60),
        "taiwan-reach": hull((121.5, 25.1), (120.2, 23.0), (120.9, 22.0), km=25),
        "ne-asia-reach": hull(KOREA, KYUSHU, (129.5, 36.0), km=50),
        "india-reach": hull(GANGES, (88.0, 25.0), (75.5, 28.5), km=70),
        "indus-reach": hull(MOHENJO, HARAPPA, (70.5, 28.2), km=70),
        "isea-reach": hull(LUZON, (116.5, 6.0), (111.0, 1.5), JAVA, km=70),
        "africa-reach": hull(NIGER, (-3.5, 15.4), (-8.0, 12.6), SENEGAL, km=80),
        "west-reach": hull(PARTHIA, BABYLON, SUSA, SYRIA, km=70),
        "madagascar-reach": hull((49.2, -15.5), (47.5, -24.0), (44.5, -21.0), km=40),
        "iberia-reach": hull(SEVILLE, CORDOBA, VALENCIA, km=60),
        "sicily-reach": hull(PALERMO, (15.2, 37.5), (12.6, 37.7), km=40),
        "italy-reach": hull(PISA, MILAN, PAVIA, km=45),
        "mexico-reach": hull(VERACRUZ, (-97.0, 20.5), (-95.5, 18.0), km=40),
        "brazil-reach": hull(SALVADOR, (-39.0, -12.0), (-38.8, -14.5), km=40),
        "carolina-reach": hull(CHARLESTON, (-81.1, 32.0), (-79.3, 33.4), km=35),
    }
    for fid, area in reaches.items():
        features.append(region(fid, "spread", "Rice grown (reconstructed)", area, side="r"))

    return st.doc(
        schema=3, slug="rice", kind="migration",
        entity={"name": "Rice", "wikidata": "Q5090"},
        title="Rice from the Yangtze to the world, 7000 BC to 1787",
        date_label="c. 7000 BC - 1787", year=-7000,
        period={"start": {"year": -7000}, "end": {"year": 1787}},
        camera={"center": [80.0, 25.0], "zoom": 2.4},
        intro="""Asian rice, Oryza sativa, was first domesticated about 9,000 years ago in the Yangtze basin of China, and from there it was carried by farmers, seafarers, merchants and conquerors until it reached every continent where it can be grown. It went north to millet farmers, across the Taiwan Strait with early Austronesians, on to Korea, Japan, India and the islands of Southeast Asia, and west through Persia and the Mediterranean world. Africa had a separate rice, Oryza glaberrima, domesticated about 3,000 years ago in West Africa. After 1492 the crop crossed the Atlantic, and in the Carolinas the knowledge of enslaved African rice growers built a plantation economy. These movements unfold as dated waves, each with an approximate region and route.""",
        outcome="In the age of European exploration rice reached all the continents, and it was one of the first crops British settlers planted in Australia. Today it is the staple food of over half the world's population, particularly in Africa and Asia.",
        uncertainty="""Every route and every reach region is a conjectural reconstruction around the named places; the record gives dates and regions, not paths. Dates are rounded as they are given, and several conflict. The domestication of Asian rice is put both at 13,500 to 8,200 years ago and at about 9,000 years ago; a 2012 genome study placed it in the Pearl River valley, and archaeologists working in India argue for a separate start in the Ganges and Indus valleys. Some write of a single domestication, others of a japonica origin followed by hybridisation in India. The Dapenkeng culture is dated to 4000 to 3000 BC in one account, its migration into Taiwan to 3500 to 2000 BC in another. Early rice at Lahuradewa is disputed as wild, and dry rice reached Korea and Japan anywhere between 3500 and 1200 BC. In one account Asian rice reached East Africa early in the Common Era and spread westward; in another it came to West Africa in the late 1800s. Carolina rice probably came from Madagascar; the pirate's story is a tradition that may be apocryphal. The Atlantic and Indian Ocean routes are reconstructions, not recorded tracks. The Amazon domestication, dated both before the 14th century and some 4,000 years ago, is noted but not traced.""",
        legend=[{"swatch": "#65a30d", "label": "Where rice was grown (reconstructed)", "style": "fill"},
                {"swatch": "#b45309", "label": "Route of spread (reconstructed)", "style": "line"}],
        sources=[{"title": "Rice - Wikipedia", "url": "https://en.wikipedia.org/wiki/Rice", "kind": "web"},
                 {"title": "History of rice cultivation - Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_rice_cultivation", "kind": "web"},
                 {"title": "Austronesian peoples - Wikipedia", "url": "https://en.wikipedia.org/wiki/Austronesian_peoples", "kind": "web"},
                 {"title": "Dapenkeng culture - Wikipedia", "url": "https://en.wikipedia.org/wiki/Dapenkeng_culture", "kind": "web"},
                 {"title": "Oryza glaberrima - Wikipedia", "url": "https://en.wikipedia.org/wiki/Oryza_glaberrima", "kind": "web"},
                 {"title": "Columbian exchange - Wikipedia", "url": "https://en.wikipedia.org/wiki/Columbian_exchange", "kind": "web"}],
        sides=[{"id": "r", "name": "Rice growers", "color": "#65a30d"}],
        units=[{"id": "farmers", "side": "r", "kind": "group", "label": "Rice farmers"},
               {"id": "austro", "side": "r", "kind": "fleet", "label": "Austronesian voyagers"},
               {"id": "tillers", "side": "r", "kind": "group", "label": "West African farmers"},
               {"id": "traders", "side": "r", "kind": "caravan", "label": "Rice traders"},
               {"id": "voyagers", "side": "r", "kind": "fleet", "label": "Settlers to Madagascar"},
               {"id": "carrier", "side": "r", "kind": "merchant_ship", "label": "Ships carrying rice"},
               {"id": "seedship", "side": "r", "kind": "merchant_ship", "label": "Rice from Madagascar (probable)"}],
        features=features,
    )
