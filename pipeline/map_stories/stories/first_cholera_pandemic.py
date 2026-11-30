"""First cholera pandemic, 1817-1824 - map story builder (schema 3, epidemic).
Sources: the Wikipedia article 1817-1824 cholera pandemic (Q2646216), read through brief and research.
Anchors: city points from the brief or places (P625/OSM); dated arrivals from the article.
Reconstructed: every region hull, the spread route and the exact sea/land path; the article gives dates of arrival, not paths.
Left out: nothing crosses the 180th meridian."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, hull, march, region

JESSORE = (89.209, 23.167)
CALCUTTA = (88.37, 22.5675)
BOMBAY = (72.832, 18.939)
MADRAS = (80.281, 13.080)
BANGKOK = (100.517, 13.75)
MANILA = (120.977, 14.596)
SAIGON = (106.717, 10.774)
SEMARANG = (110.423, -6.990)
ANHAI = (118.471, 24.720)
MUSCAT = (58.594, 23.612)
BASRA = (47.81, 30.515)
BAGHDAD = (44.366, 33.315)
SEOUL = (126.978, 37.567)
NAGASAKI = (129.878, 32.750)
ASTRAKHAN = (48.035, 46.35)
ZANZIBAR = (39.2, -6.167)
PORTLOUIS = (57.503, -20.162)
KATHMANDU = (85.32, 27.71)
KABUL = (69.17, 34.53)
COLOMBO = (79.86, 6.93)
TBILISI = (44.8, 41.7)
ALEPPO = (37.16, 36.2)

ROUTE1 = [JESSORE, CALCUTTA, (84.0, 21.0), (80.28, 13.08)]
ROUTE2 = [(80.28, 13.08), (76.0, 15.0), BOMBAY]
ROUTE3 = [(80.28, 13.08), (85.0, 8.0), (94.5, 6.3), (97.5, 5.8), (99.0, 4.6), (101.3, 2.4), (103.8, 1.2), (104.6, 1.6),
          (104.0, 6.0), (101.0, 11.5), BANGKOK]
ROUTE3M = [(104.6, 1.6), (110.0, 8.0), (116.5, 11.0), (119.5, 13.4), (120.45, 14.3), MANILA]
ROUTE3V = [BANGKOK, SAIGON]
ROUTE4 = [BANGKOK, (105.0, 5.0), (108.0, -5.0), SEMARANG]
ROUTE5 = [SAIGON, (107.3, 10.1), (109.3, 10.8), (112.0, 14.0), (118.0, 20.0), ANHAI, (118.9, 24.5), (120.2, 25.3),
          (121.0, 26.6), (122.3, 28.5), (123.2, 30.8), (125.0, 35.5), (126.0, 37.3), SEOUL]
ROUTE6 = [BOMBAY, (66.0, 18.0), MUSCAT, (57.4, 25.0), (56.5, 26.6), (55.0, 26.1), (52.0, 26.5), BASRA, BAGHDAD]
ROUTE7 = [BAGHDAD, (43.0, 37.0), TBILISI, (47.0, 44.0), ASTRAKHAN]
ROUTE8 = [MUSCAT, (60.2, 22.6), (55.0, 5.0), (40.0, -4.3), (39.35, -5.1), (39.2, -5.65), (39.1, -5.95), ZANZIBAR,
          (39.15, -6.35), (39.45, -6.7), (45.0, -9.5), (50.5, -11.0), (52.5, -14.5), PORTLOUIS]

IND = ("Company rule in India", "Q2001966")
CAL = ("Calcutta", "Q1348")
OTT = ("Ottoman-Persian War of 1821-23", "Q2975313")


def build() -> dict:
    st = Story()
    st.step("jessore", "Jessore and the Ganges delta", "1817",
        """The outbreak is thought to have begun in 1817 at Jessore, in the delta where the Ganges meets the sea. Cholera was old and endemic along the lower Ganges, and pilgrims at festivals had often caught it and carried it home before it faded. This time it did not fade. Some historians suspect the Kumbh Mela on the upper Ganges helped it travel, though that is a suggestion, not a proven chain. Earlier outbreaks near Purnia in Bihar are judged separate events.""",
        date=when(1817, 1, end=(1817, 8)), camera={"center": [88.0, 24.0], "zoom": 5.0},
        entities=[ent(*IND, role="ruled Bengal", show=True), ent("Cholera", "Q12090", role="the disease")])
    st.state("jessore", active=True, state="infected")
    st.state("delta", active=True, state="infected", area=hull(JESSORE, CALCUTTA, (90.0, 22.5), km=60))
    st.note((87.47, 25.78), "Purnia outbreaks: judged independent", "label")

    st.step("calcutta", "Calcutta and the subcontinent", "September 1817",
        """By September 1817 the disease had reached Calcutta on the Bay of Bengal and was moving quickly across the rest of the subcontinent. Hindu pilgrims spread it within the subcontinent, as in earlier outbreaks, and British forces carried it overland to Nepal and Afghanistan, though no dates are given for these. About 10,000 men in British service died in all, which drew European attention to the disease.""",
        date=when(1817, 9, end=(1818, 12)), camera={"center": [82.0, 22.0], "zoom": 4.0},
        entities=[ent(*IND, role="its troops carried the disease", show=True), ent(*CAL, role="reached September 1817")])
    st.state("calcutta", active=True, state="infected")
    st.state("delta", state="peak")
    st.state("india", active=True, state="infected", area=hull(CALCUTTA, KATHMANDU, MADRAS, (78.0, 24.0), km=120))
    st.state("route-india", active=True, line=chain(ROUTE1))

    st.step("bombay", "Bombay and the west coast", "1818",
        """In 1818 cholera broke out in Bombay on the west coast, so within about a year of Calcutta it had crossed the peninsula. The path it took between the two coasts is not recorded and is reconstructed. The Bombay Army would matter later: one theory puts returning soldiers from it behind the arrival of cholera in England in 1832, well after this pandemic ended.""",
        date=when(1818, 1, end=(1819, 12)), camera={"center": [79.0, 18.0], "zoom": 4.2},
        entities=[ent("Bombay", "Q1156", role="west-coast port")])
    st.state("bombay", active=True, state="infected")
    st.state("madras", active=True, state="infected")
    st.state("india", state="peak", area=hull(CALCUTTA, KATHMANDU, BOMBAY, MADRAS, km=140))
    st.state("route-india", line=chain(ROUTE1, ROUTE2))

    st.step("siam", "Siam, Bangkok and Manila", "March to May 1820",
        """Ships carried the disease out of India. It was identified in Siam in March 1820 and by May had reached Bangkok and Manila. Navy and merchant vessels are blamed for this leg; the exact routes across the Indian Ocean and South China Sea are not recorded and are a reconstruction. By some estimates Bangkok lost about 30,000 people. The economic historian Donato Gomez-Diaz ties the dispersion of cholera to advances in commercial exchange and navigation.""",
        date=when(1820, 3, end=(1820, 5)), camera={"center": [108.0, 12.0], "zoom": 4.0},
        entities=[ent("Bangkok", "Q1861", role="hit in May 1820"), ent("Manila", "Q1461", role="hit in May 1820"), ent("Rattanakosin Kingdom", "Q1155700", role="Siam", show=True)])
    st.state("bangkok", active=True, state="infected")
    st.state("manila", active=True, state="infected")
    st.state("seasia", active=True, state="infected", area=hull(BANGKOK, (101.0, 5.0), (103.0, 17.0), km=100))
    st.state("manila-area", active=True, state="infected", area=hull(MANILA, (121.0, 16.0), km=60))
    st.state("route-sea", active=True, line=chain(ROUTE3))
    st.state("route-manila", active=True, line=chain(ROUTE3M))

    st.step("vietnam", "Vietnam", "July 1820",
        """In July 1820 the outbreak ravaged Vietnam. Royal archives there recorded 206,835 deaths. In the south-west of the Mekong Delta it swept through the workforce digging the Vinh Te Canal, killing thousands of labourers, most of them Cambodians, and it triggered a Cambodian uprising later that year. The novelist Nguyen Du is among the dead. The pandemic's total toll remains unknown; only regional counts like this one and scholars' estimates for particular areas exist.""",
        date=when(1820, 7, end=(1820, 12)), camera={"center": [108.0, 14.0], "zoom": 4.6},
        entities=[ent("Nguyen dynasty", "Q6500483", role="ruled Vietnam, hit in July 1820")])
    st.state("saigon", active=True, state="peak")
    st.state("vietnam", active=True, state="peak", area=hull(SAIGON, (105.5, 21.0), (108.5, 16.0), km=80))
    st.state("seasia", state="peak")
    st.state("route-viet", active=True, line=chain(ROUTE3V))

    st.step("java", "Java, Oman and the China coast", "Spring 1821",
        """In spring 1821 cholera reached Java, Oman and Anhai in China. Semarang in central Java lost 1,225 people in eleven days in April, and Java as a whole over 100,000 in the pandemic. Oman was infected by a British military force that had caught the disease in India, a case of army movement and not trade. Korea suffered too, with an estimate of up to 100,000 deaths in 1821, but how the disease reached Korea is not recorded.""",
        date=when(1821, 3, end=(1821, 6)), camera={"center": [100.0, 12.0], "zoom": 2.9},
        entities=[ent("Java", "Q3757", role="Semarang hit in April", show=True), ent("Omani Empire", "Q22684779", role="infected by a British force"), ent("Qing dynasty", "Q8733", role="Anhai in Fujian", show=True)])
    st.state("semarang", active=True, state="peak")
    st.state("java", active=True, state="peak", area=hull((106.5, -6.3), (112.5, -7.2), (111.0, -7.8), km=60))
    st.state("anhai", active=True, state="infected")
    st.state("muscat", active=True, state="infected")
    st.state("seoul", active=True, state="peak")
    st.state("route-java", active=True, line=chain(ROUTE4))
    st.state("route-china", active=True, line=chain(ROUTE5))
    st.state("route-gulf1", active=True, line=chain(ROUTE6[:3]))

    st.step("basra", "Basra and the Persian war", "1821",
        """In 1821 Basra saw 18,000 deaths in less than a month. Cholera then struck both armies in the Ottoman-Persian War of 1821-23, in what is now Armenia. Persian sources put plague and cholera together at around 100,000 dead in Qajar Iran. The Ottoman historian Cevdet Pasha wrote that it crippled Abbas Mirza's army, left many soldiers unburied, and was one of the decisive reasons Iran made peace.""",
        date=when(1821, 9, end=(1823, 7)), camera={"center": [48.0, 33.0], "zoom": 4.4},
        entities=[ent("Basra", "Q48195", role="18,000 dead in a month"), ent(*OTT, role="armies infected"), ent("Qajar Iran", "Q63158027", role="plague and cholera toll")])
    st.state("basra", active=True, state="peak")
    st.state("gulf", active=True, state="infected", area=hull(BASRA, MUSCAT, (51.0, 27.5), (49.0, 31.5), km=90))
    st.state("route-gulf1", line=chain(ROUTE6[:8]))

    st.step("baghdad", "Baghdad, Syria and the Caucasus", "1822",
        """In 1822 the pandemic was recorded in the Persian Gulf, in Baghdad, in Syria and in the Transcaucasus, and also in Japan. The chain between these places is not recorded: the routes from Basra up to Baghdad and north into the Caucasus are reconstructions. For Japan only the country is recorded, not a port, so its arrival at Nagasaki is a guess.""",
        date=when(1822, 1, end=(1822, 12)), camera={"center": [60.0, 33.0], "zoom": 3.2},
        entities=[ent("Baghdad", "Q1530", role="infected 1822"), ent("Syria", None, role="infected 1822"), ent("Transcaucasia", "Q200173", role="infected 1822"), ent("Tokugawa shogunate", "Q205662", role="ruled Japan, reached in 1822", show=True)])
    st.state("baghdad", active=True, state="infected")
    st.state("syria", active=True, state="infected", area=hull(ALEPPO, (36.0, 33.5), (40.5, 35.0), km=60))
    st.state("caucasus", active=True, state="infected", area=hull(TBILISI, (49.9, 40.4), (44.5, 40.0), km=70))
    st.state("nagasaki", active=True, state="infected")
    st.state("route-gulf1", line=chain(ROUTE6))

    st.step("astrakhan", "Astrakhan", "1823",
        """In 1823 cholera reached Astrakhan in southern Russia. The Russian response was an anti-cholera programme headed by the German physician Dr. Rehmann, and Tsar Alexander I founded a medical administration board that inspired similar administration across Europe. The route from the Caucasus is a reconstruction. Historians later theorized that cholera's return to Europe in the second pandemic was largely due to traffic on Russia's rivers.""",
        date=when(1823, 1, end=(1823, 12)), camera={"center": [48.0, 42.0], "zoom": 4.3},
        entities=[ent("Alexander I of Russia", "Q15193", role="founded the medical board"), ent("Astrakhan", "Q3927", role="reached 1823")])
    st.state("astrakhan", active=True, state="infected")
    st.state("route-north", active=True, line=chain(ROUTE7))

    st.step("africa", "Zanzibar and Mauritius", "1823",
        """The same year cholera reached Zanzibar on the East African coast and Mauritius in the Indian Ocean. Only the arrival years are recorded, not the routes, so the sea lanes are a reconstruction; what is known is that navy and merchant ships carried the sick to the shores of the Indian Ocean, from Africa to Indonesia. The African coast was among the hardest hit areas in the pandemic. No death counts are given for either island.""",
        date=when(1823, 1, end=(1823, 12)), camera={"center": [50.0, -5.0], "zoom": 3.4},
        entities=[ent("Zanzibar", "Q2222874", role="infected 1823"), ent("British Mauritius", "Q12053604", role="infected 1823")])
    st.state("zanzibar", active=True, state="infected")
    st.state("portlouis", active=True, state="infected")
    st.state("route-africa", active=True, line=chain(ROUTE8))

    st.step("end", "Transmission ends", "1824",
        """In 1824 transmission ended. Some researchers think the cold winter of 1823-24 killed the bacteria in water supplies, but this is a hypothesis. Small pockets stayed, and from 1826 a second pandemic rolled out of them. The pandemic had reached almost every country in Asia, yet it stayed out of western Europe and the Americas. The total death toll is unknown. For India, the historian David Arnold judges the early figure of about 8.75 million, presumed by Moreau de Jonnes, too high, and reckons the toll at no more than one or two million.""",
        date=when(1824, 1, end=(1824, 12)), camera={"center": [80.0, 22.0], "zoom": 2.2},
        entities=[ent("Cholera", "Q12090", role="persisted in pockets")])
    for r in ("delta", "india", "seasia", "vietnam", "java", "gulf"):
        st.state(r, state="recovered")

    features = [
        city("jessore", JESSORE, "Jessore", name="Jessore", kind="outbreak"),
        city("calcutta", CALCUTTA, "Calcutta", name="Calcutta", qid="Q1348", kind="city"),
        city("bombay", BOMBAY, "Bombay", name="Bombay", qid="Q1156", kind="port"),
        city("madras", MADRAS, "Madras", name="Madras", kind="port"),
        city("bangkok", BANGKOK, "Bangkok", name="Bangkok", qid="Q1861", kind="outbreak"),
        city("manila", MANILA, "Manila", name="Manila", qid="Q1461", kind="outbreak"),
        city("saigon", SAIGON, "Saigon (Ho Chi Minh City)", name="Ho Chi Minh City", kind="outbreak"),
        city("semarang", SEMARANG, "Semarang", name="Semarang", kind="outbreak"),
        city("anhai", ANHAI, "Anhai", name="Anhai", kind="outbreak"),
        city("seoul", SEOUL, "Seoul (Korea)", name="Seoul", kind="outbreak"),
        city("muscat", MUSCAT, "Muscat (Oman)", name="Muscat", kind="outbreak"),
        city("basra", BASRA, "Basra", name="Basra", qid="Q48195", kind="outbreak"),
        city("baghdad", BAGHDAD, "Baghdad", name="Baghdad", qid="Q1530", kind="outbreak"),
        city("nagasaki", NAGASAKI, "Nagasaki (Japan)", name="Nagasaki", kind="outbreak"),
        city("astrakhan", ASTRAKHAN, "Astrakhan", name="Astrakhan", qid="Q3927", kind="outbreak"),
        city("zanzibar", ZANZIBAR, "Zanzibar", name="Zanzibar City", qid="Q2222874", kind="outbreak"),
        city("portlouis", PORTLOUIS, "Port Louis (Mauritius)", name="Port Louis", kind="outbreak"),
        region("delta", "spread", "Ganges delta", hull(JESSORE, CALCUTTA, (90.0, 22.5), km=60), conjectural=True),
        region("india", "spread", "India", hull(CALCUTTA, KATHMANDU, MADRAS, (78.0, 24.0), km=120), conjectural=True),
        region("manila-area", "spread", "Manila area", hull(MANILA, (121.0, 16.0), km=60), conjectural=True),
        region("seasia", "spread", "Siam", hull(BANGKOK, (101.0, 5.0), (103.0, 17.0), km=100), conjectural=True),
        region("vietnam", "spread", "Vietnam", hull(SAIGON, (105.5, 21.0), (108.5, 16.0), km=80), conjectural=True),
        region("java", "spread", "Java", hull((106.5, -6.3), (112.5, -7.2), (111.0, -7.8), km=60), conjectural=True),
        region("gulf", "spread", "Persian Gulf", hull(BASRA, MUSCAT, (51.0, 27.5), (49.0, 31.5), km=90), conjectural=True),
        region("syria", "spread", "Syria", hull(ALEPPO, (36.0, 33.5), (40.5, 35.0), km=60), conjectural=True),
        region("caucasus", "spread", "Transcaucasus", hull(TBILISI, (49.9, 40.4), (44.5, 40.0), km=70), conjectural=True),
        march("route-india", "Across India (reconstructed)", chain(ROUTE1, ROUTE2), route_kind="trade"),
        march("route-sea", "To Siam (reconstructed)", chain(ROUTE3), route_kind="trade"),
        march("route-manila", "To Manila (reconstructed)", chain(ROUTE3M), route_kind="trade"),
        march("route-viet", "To Vietnam (reconstructed)", chain(ROUTE3V), route_kind="trade"),
        march("route-java", "To Java (reconstructed)", chain(ROUTE4), route_kind="trade"),
        march("route-china", "To China and Korea (reconstructed)", chain(ROUTE5), route_kind="trade"),
        march("route-gulf1", "To the Gulf and Baghdad (reconstructed)", chain(ROUTE6), route_kind="trade"),
        march("route-north", "To Astrakhan (reconstructed)", chain(ROUTE7), route_kind="trade"),
        march("route-africa", "To Zanzibar and Mauritius (reconstructed)", chain(ROUTE8), route_kind="trade"),
    ]
    return st.doc(
        schema=3, slug="first-cholera-pandemic", kind="epidemic",
        entity={"name": "1817-1824 cholera pandemic", "wikidata": "Q2646216"},
        title="First cholera pandemic, 1817-1824", date_label="1817-1824", year=1817,
        period={"start": {"year": 1817, "month": 1}, "end": {"year": 1824, "month": 12}},
        camera={"center": [85.0, 20.0], "zoom": 2.6},
        intro="""Cholera was an old disease of the lower Ganges, where pilgrims often caught it and carried it home before it died away. In 1817 it did not die away. It left Bengal, spread through India and, on ships and with armies, went on to Southeast Asia, China, Korea and Japan, to the Persian Gulf and Mesopotamia, to the Caucasus and Astrakhan, and to Zanzibar and Mauritius. It is called the first Asiatic cholera pandemic, and it was the first of seven. Millions died, and the toll is still uncertain. Its dated arrivals run from Jessore in 1817 to Astrakhan in 1823, and transmission ended in 1824.""",
        outcome="Transmission ended in 1824, leaving pockets from which a second pandemic spread after 1826; Russia built an anti-cholera programme and a medical board.",
        uncertainty="Every spread area and every route is reconstructed; for most places only the year or month of arrival is recorded, not how the disease travelled. Jessore as origin is suspected, and the Kumbh Mela link is a hypothesis. Death tolls conflict: the historian David Arnold judges the early 8.75 million for India, presumed by Moreau de Jonnes, an overestimate and suggests no more than one or two million; the Vietnamese archive count of 206,835 and the 100,000 for Korea and for Iran (which merges plague) are regional estimates. No town of arrival is recorded for Japan, Korea, Vietnam, Oman or Mauritius; putting the arrivals at Nagasaki, Seoul, Saigon, Muscat and Port Louis is a reconstruction, and Nagasaki only a guess. The cold-winter explanation for the end is a hypothesis.",
        legend=[{"swatch": "#b91c1c", "label": "Spread area (reconstructed)", "style": "fill"},
                {"swatch": "#7c2d12", "label": "Likely path of spread (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Outbreak site", "style": "dot"}],
        sources=[{"title": "1817-1824 cholera pandemic - Wikipedia", "url": "https://en.wikipedia.org/wiki/1817%E2%80%931824_cholera_pandemic", "kind": "web"}],
        sides=[{"id": "p", "name": "Cholera", "color": "#b91c1c"}],
        units=[],
        features=features,
    )
