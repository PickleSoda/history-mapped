"""Francis Xavier's journey from Lisbon to Sancian, 1541-1552 — map story builder (schema 3, exploration).
Sources: the Wikipedia article on Francis Xavier (sections In India, Southeast Asia, Japan, China, Burials and relics), read through `brief` and `research`;
Portuguese India (Cape Route, Paravar fishermen), Portuguese Malacca (1511, China trade), Island of Mozambique, Old Goa, Portuguese Mozambique.
Anchors: Lisbon, Goa, Kagoshima, Ternate, Shangchuan Island from their P625 (brief); other towns from OSM-derived `places`.
Reconstructed: every sea lane and overland path (the sources name ports, not courses), the Bay of Bengal and Moluccan legs, the Japan itinerary between named towns.
Left out: nothing crosses the 180 degree meridian; the story ends with his death in 1552 (the later transfer of his body is only mentioned in the outcome)."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain

LISBON = (-9.139, 38.722)
MOZAMBIQUE = (40.732, -15.038)
GOA = (73.91, 15.50)          # Old Goa, from the Basilica of Bom Jesus P625 (Goa itself is a state)
COMORIN = (77.55, 8.08)
COCHIN = (76.244, 9.968)
MYLAPORE = (80.27, 13.03)
MALACCA = (102.25, 2.19)
AMBON = (128.179, -3.696)
TERNATE = (127.367, 0.783)
KAGOSHIMA = (130.557, 31.597)
YAMAGUCHI = (131.474, 34.178)
KYOTO = (135.768, 35.012)
FUNAI = (131.611, 33.240)
SHANGCHUAN = (112.796, 21.665)

L_OUT1 = [LISBON, (-17.0, 28.0), (-22.0, 13.0), (-12.0, -8.0), (5.0, -30.0), (18.5, -35.5), (24.0, -35.0), (28.5, -33.8), (30.0, -32.0), (37.0, -22.0), (40.6, -16.4), (41.2, -15.4), MOZAMBIQUE]
L_OUT2 = [MOZAMBIQUE, (47.0, -7.0), (58.0, 4.0), (67.0, 11.0), (72.8, 15.0), GOA]
L_SOUTH = [GOA, (73.4, 14.0), (74.4, 12.0), (75.5, 10.5), COCHIN, (76.1, 9.5), (76.3, 8.9), (76.8, 8.3), (77.3, 7.9), COMORIN]
L_EAST = [COMORIN, (77.7, 7.95), (78.3, 8.3), (78.5, 8.8), (79.3, 9.2), (79.7, 9.8), (80.6, 11.5), MYLAPORE]
L_MALACCA = [MYLAPORE, (84.0, 10.0), (90.0, 6.5), (95.8, 6.4), (98.0, 5.2), (100.0, 3.7), (101.2, 2.7), MALACCA]
# Goa to Malacca offshore, south of Ceylon and north of Sumatra; reversed for the westbound legs.
GOA_MALACCA = [GOA, (73.4, 14.0), (74.4, 12.0), (75.5, 10.5), (76.0, 9.5), (77.3, 7.5), (80.0, 5.4), (82.0, 5.5), (88.0, 6.5),
               (95.8, 6.4), (98.0, 5.2), (100.0, 3.7), (101.2, 2.7), MALACCA]
# Malacca eastward through the Singapore Strait (no point on MALACCA itself).
STRAIT = [(102.6, 1.85), (103.2, 1.4), (103.6, 1.18), (103.85, 1.2), (104.1, 1.28), (104.5, 1.45)]
L_MOL = [MALACCA, *STRAIT, (105.0, 1.0), (109.0, -3.0), (112.0, -5.8), (116.0, -6.8), (120.0, -7.8), (124.0, -6.5), (126.5, -4.8), AMBON]
L_TERN = [AMBON, (128.0, -3.85), (127.4, -3.45), (127.2, -2.4), (126.8, -1.3), (127.0, 0.2), (127.25, 0.7), TERNATE]
L_TERN_BACK = L_TERN[::-1]
L_BACK = L_MOL[::-1]
L_GOA2 = GOA_MALACCA[::-1]
L_JAPAN = [MALACCA, *STRAIT, (107.0, 3.8), (110.0, 7.5), (113.0, 13.0), (113.9, 21.7), (116.5, 22.6), (119.0, 24.2), (120.4, 25.5),
           (125.0, 28.0), (129.3, 30.4), (130.6, 31.2), KAGOSHIMA]
L_YAMA = [KAGOSHIMA, (130.6, 32.2), (131.0, 33.6), YAMAGUCHI]
L_KYOTO = [YAMAGUCHI, (132.46, 34.39), (133.9, 34.66), (135.5, 34.7), KYOTO]
L_BUNGO = [KYOTO, (135.5, 34.7), (133.9, 34.66), (132.46, 34.39), YAMAGUCHI, (131.4, 33.8), FUNAI]
L_RETURN = [FUNAI, (132.2, 32.9), (131.6, 31.0), (127.0, 27.0), (122.0, 24.0), (122.2, 22.5), (121.0, 21.4), (118.0, 22.2), (114.5, 21.0), SHANGCHUAN]
L_CHINA_BACK = [SHANGCHUAN, (110.0, 15.0), (109.8, 11.5), (107.5, 8.0), (104.6, 2.0), *STRAIT[::-1], *GOA_MALACCA[::-1]]
L_LAST = [*GOA_MALACCA, *STRAIT, (107.0, 3.8), (110.0, 8.0), (112.0, 12.0), (113.2, 19.0), SHANGCHUAN]

PORTUGAL_INDIA = ("Portuguese India", "Q323904")
MALACCA_P = ("Portuguese Malacca", "Q2988343")
MING = ("Ming dynasty", "Q9903")
JESUITS = ("Society of Jesus", "Q36380")
JOHN3 = ("John III of Portugal", "Q216789")


def build() -> dict:
    st = Story()

    st.step("lisbon", "Sailing from Lisbon", "April 1541", """On his thirty-fifth birthday, 7 April 1541, Francis Xavier left Lisbon on the Santiago, in the company of two other Jesuits and the new viceroy Martim Afonso de Sousa. King John III had sent him to restore the faith among the Portuguese settlers of the East, and the pope had given him a brief naming him apostolic nuncio to the region. The voyage followed the Cape Route round Africa, by which Portugal carried its trade with Asia.""",
            date=when(1541, 4), camera={"center": [10.0, 5.0], "zoom": 2.6},
            entities=[ent(*JOHN3, role="king who sent him"), ent(*JESUITS, role="order he co-founded"),
                      ent("Francis Xavier", "Q163900", role="missionary")])
    st.state("r1", active=True, line=chain(L_OUT1[:3]))
    st.state("lisbon", active=True)
    st.put("xavier", start=list(LISBON), at=list(L_OUT1[2]), move="sail", via=L_OUT1[1:2])
    conj(st)

    st.step("mozambique", "The stay in Mozambique", "August 1541 – March 1542", """Xavier stayed in Portuguese Mozambique from August 1541 until March 1542. The Island of Mozambique, where the Portuguese had kept a port and naval base since 1507, was one of the Portuguese posts that served as regular ports of call on the route to the east. He reached Goa on 6 May 1542, thirteen months after leaving Lisbon, and found a capital of the Portuguese East that already had churches, clergy and a bishop.""",
            date=when(1541, 8, end=(1542, 3)), camera={"center": [25.0, -8.0], "zoom": 2.9},
            entities=[ent("Portuguese Mozambique", "Q889394", role="where he stayed"), ent(*PORTUGAL_INDIA, show=True)])
    st.state("r1", line=chain(L_OUT1))
    st.state("mozambique", active=True)
    st.put("xavier", at=list(MOZAMBIQUE), move="sail", via=L_OUT1[3:-1])
    conj(st)

    st.step("goa", "Goa and the seminary", "May 1542", """Xavier arrived in Goa on 6 May 1542. The soldiers, sailors and merchants there had not come to do missionary work, and many had formed liaisons with local women. He decided to begin by teaching them. He spent his first five months in the hospitals, then walked the streets ringing a bell to gather children and servants for catechism. He was invited to lead the College of St Paul, a seminary for the secular clergy that became the first Jesuit headquarters in Asia.""",
            date=when(1542, 5), camera={"center": [70.0, 12.0], "zoom": 4.2},
            entities=[ent(*PORTUGAL_INDIA, show=True), ent("Old Goa", "Q553907", role="Goa, then the capital of Portuguese India")])
    st.state("r1", line=chain(L_OUT1, L_OUT2))
    st.state("goa", active=True, state="held")
    st.put("xavier", at=list(GOA), move="sail", via=L_OUT2[1:-1])
    conj(st)

    st.step("comorin", "The Pearl Fishery Coast", "October 1542 – 1545", """In October 1542 Xavier sailed south with several native clerics from the Goa seminary to the Pearl Fishery Coast, from Cape Comorin towards Mannar. Many of the Paravas there had been baptised ten years earlier but never instructed in the faith. He spent almost three years preaching in southern India and Ceylon, built close to forty churches, and met opposition from Brahmin and Muslim authorities in Travancore, who burned his hut more than once. He also visited the tomb of the apostle Thomas at Mylapore.""",
            date=when(1542, 10, end=(1545, 3)), camera={"center": [77.5, 11.0], "zoom": 5.2},
            entities=[ent(*PORTUGAL_INDIA, show=True)])
    st.state("r2", active=True, line=chain(L_SOUTH, L_EAST))
    st.state("comorin", active=True)
    st.state("mylapore", active=True)
    st.put("xavier", at=list(MYLAPORE), move="sail", via=L_SOUTH[1:] + L_EAST[1:-1])
    conj(st)

    st.step("malacca1", "To Malacca", "Spring – late 1545", """In 1545 Xavier set his sights eastward and planned a mission to Makassar on Celebes. In the spring of that year he started for Portuguese Malacca, and he worked there in the last months of 1545. Portugal had taken Malacca from the Malacca Sultanate in 1511. The Portuguese had been banned from China after an embassy there failed, but many still sailed from Malacca to trade or smuggle there.""",
            date=when(1545, 4, end=(1545, 12)), camera={"center": [92.0, 8.0], "zoom": 3.6},
            entities=[ent(*MALACCA_P, role="Portuguese port", show=True)])
    st.state("r2", line=chain(L_SOUTH, L_EAST, L_MALACCA))
    st.state("malacca", active=True, state="held")
    st.put("xavier", at=list(MALACCA), move="sail", via=L_MALACCA[1:-1])
    conj(st)

    st.step("moluccas", "The Moluccas", "January 1546 – 1547", """About January 1546 Xavier left Malacca for the Maluku Islands, where the Portuguese held some settlements. He went first to Ambon, staying until mid-June, and then visited Ternate, Baranura and Morotai. Shortly after Easter 1547 he came back to Ambon. Struggling with the local languages and facing opposition, he had less success there than in India.""",
            date=when(1546, 1, end=(1547, 6)), camera={"center": [118.0, -2.0], "zoom": 4.0},
            entities=[ent("Maluku Islands", "Q3827", role="mission field")])
    st.state("r3", active=True, line=chain(L_MOL, L_TERN, L_TERN_BACK))
    st.state("ambon", active=True)
    st.state("ternate", active=True)
    st.put("xavier", at=list(AMBON), move="sail", via=L_MOL[1:] + L_TERN[1:] + L_TERN_BACK[1:-1])
    conj(st)

    st.step("anjiro", "Anjiro and the plan for Japan", "Late 1547", """A few months after Easter 1547 Xavier returned to Malacca. The town was attacked by the Acehnese from Sumatra, and Xavier's preaching inspired the heavily outnumbered Portuguese to seek battle; they won a victory at the Perlis River. In December 1547 he met Anjiro, a Japanese man who had fled Kagoshima on a murder charge and travelled to Malacca after hearing of him. Anjiro became the first Japanese Christian, taking the name Paulo de Santa Fe, and his account of his homeland made a mission to Japan seem possible.""",
            date=when(1547, 12), camera={"center": [105.0, 4.0], "zoom": 5.0},
            entities=[ent(*MALACCA_P, role="where he met Anjiro", show=True)])
    st.state("r3", line=chain(L_MOL, L_TERN, L_TERN_BACK, L_BACK))
    st.state("malacca", state="held")
    st.put("xavier", at=list(MALACCA), move="sail", via=L_BACK[1:-1])
    conj(st)

    st.step("goa2", "Goa again, then east", "January 1548 – April 1549", """In January 1548 Xavier returned to Goa as superior of the mission, and the next fifteen months went to journeys and administrative arrangements. On 15 April 1549 he left Goa again, stopped at Malacca and visited Canton. With him were Anjiro, two other Japanese men, Father Cosme de Torres and Brother Juan Fernandez. He carried presents for the king of Japan, intending to present himself there as apostolic nuncio.""",
            date=when(1548, 1, end=(1549, 4)), camera={"center": [88.0, 12.0], "zoom": 3.4},
            entities=[ent(*PORTUGAL_INDIA, show=True), ent("Ignatius of Loyola", "Q44281", role="founder who sent him out")])
    st.state("r4", active=True, line=chain(L_GOA2))
    st.put("xavier", at=list(GOA), move="sail", via=L_GOA2[1:-1])
    conj(st)

    st.step("kagoshima", "Landfall at Kagoshima", "July – September 1549", """Xavier reached Japan on 27 July 1549 with Anjiro and three other Jesuits, but was kept from entering any port until 15 August, when he went ashore at Kagoshima, the main port of Satsuma on Kyushu. Anjiro's family hosted him until October 1550. The daimyo Shimazu Takahisa received him kindly on 29 September 1549, but the next year forbade his subjects to convert on pain of death. The Portuguese had first reached Japan in 1543 at Tanegashima, bringing matchlock guns.""",
            date=when(1549, 7, end=(1549, 9)), camera={"center": [118.0, 20.0], "zoom": 3.4},
            entities=[ent("Kagoshima", "Q15674", role="first landfall")])
    st.state("r4", line=chain(L_GOA2, GOA_MALACCA, L_JAPAN))
    st.state("kagoshima", active=True)
    st.put("xavier", at=list(KAGOSHIMA), move="sail", via=GOA_MALACCA[1:] + L_JAPAN[1:-1])
    conj(st)

    st.step("yamaguchi", "Yamaguchi and the road to Kyoto", "October 1550 – March 1551", """From October to December 1550 Xavier lived in Yamaguchi. Shortly before Christmas he set out for Kyoto, hoping to see the emperor, Go-Nara, but failed to obtain an audience. He returned to Yamaguchi in March 1551, where the daimyo of the province gave him permission to preach.""",
            date=when(1550, 10, end=(1551, 3)), camera={"center": [132.5, 33.5], "zoom": 5.4},
            entities=[])
    st.state("r5", active=True, line=chain(L_YAMA, L_KYOTO, L_BUNGO[:5]))
    st.state("yamaguchi", active=True)
    st.state("kyoto", active=True)
    st.put("xavier", at=list(YAMAGUCHI), move="march", via=L_YAMA[1:-1] + L_KYOTO + L_BUNGO[1:4])
    conj(st)

    st.step("bungo", "Bungo and the change of manner", "1551", """Having learned that evangelical poverty did not appeal in Japan as it had in Europe and India, Xavier changed his approach. Hearing that a Portuguese ship had reached a port in Bungo and that the prince there wished to see him, he set out south in a fine cassock, surplice and stole, attended by thirty gentlemen and as many servants. Five of them carried valuables on cushions, among them a portrait of Our Lady and a pair of velvet slippers, offered not to the prince but to Xavier, to impress onlookers with his eminence. He presented himself before Oshindono, the ruler of Nagate, as a representative of the Kingdom of Portugal, offering letters and presents, among them a musical instrument and a watch that the authorities in India had given him for the emperor. Congregations were established at Hirado, Yamaguchi and Bungo. He worked in Japan for more than two years and saw his successor Jesuits established.""",
            date=when(1551), camera={"center": [132.0, 33.5], "zoom": 6.0},
            entities=[ent(*JESUITS, role="his order")])
    st.state("r5", line=chain(L_YAMA, L_KYOTO, L_BUNGO))
    st.state("funai", active=True)
    st.put("xavier", at=list(FUNAI), move="march", via=L_BUNGO[5:-1])
    conj(st)

    st.step("return", "Back by way of the China coast", "Early 1552", """Xavier decided to return to India. Historians dispute his exact path out of Japan. Evidence attributed to his ship's captain suggests he may have passed through Tanegashima and Minato, avoiding Kagoshima because of the daimyo's hostility. A storm drove the ship to an island near Guangzhou, where Xavier met his old friend, the merchant Diogo Pereira, who showed him a letter from Portuguese prisoners in Guangzhou asking for an ambassador to the Jiajing Emperor. By early 1552 Xavier was back in Goa and planning to go on to China.""",
            date=when(1552, 1), camera={"center": [110.0, 22.0], "zoom": 3.2},
            entities=[ent(*MING, role="the empire he hoped to enter", show=True), ent(*PORTUGAL_INDIA, show=True)])
    st.state("r6", active=True, line=chain(L_RETURN, L_CHINA_BACK))
    st.put("xavier", at=list(GOA), move="sail", via=L_RETURN[1:] + L_CHINA_BACK[1:-1])
    conj(st)

    st.step("last", "Malacca and the last voyage", "April – August 1552", """On 17 April 1552 Xavier sailed from Goa with Diogo Pereira on the Santa Cruz, meaning to present himself as nuncio and Pereira as the king's ambassador. At Malacca the captain, Alvaro de Ataide da Gama, refused to recognise his title, asked Pereira to give up the embassy, named a new crew for the ship and demanded that the gifts for the emperor be left in Malacca. Xavier went on anyway and in late August reached Shangchuan Island, about 14 km off the Guangdong coast, with a Jesuit student, a Chinese man named Antonio and a Malabar servant.""",
            date=when(1552, 4, end=(1552, 8)), camera={"center": [92.0, 12.0], "zoom": 3.1},
            entities=[ent(*MALACCA_P, role="where the captain blocked his embassy", show=True), ent(*MING, show=True)])
    st.state("r7", active=True, line=chain(L_LAST))
    st.state("shangchuan", active=True)
    st.put("xavier", at=list(SHANGCHUAN), move="sail", via=L_LAST[1:-1], start=list(GOA))
    conj(st)

    st.step("death", "Death at Shangchuan", "December 1552", """On Shangchuan, Xavier waited for a man who had agreed to take him to the mainland for a large sum. He sent his student back, fell ill in a small hut and died early in December 1552 with only Antonio beside him. The feast day is 3 December, though it is not certain that this was the day. He was first buried on a beach of the island. His body was later dug up and carried to Malacca, then to Goa, where it arrived on 16 March 1554.""",
            date=when(1552, 12), camera={"center": [112.8, 21.7], "zoom": 7.0},
            entities=[ent("Shangchuan Island", "Q1397551", role="place of death"), ent(*MING, show=True)])
    st.state("shangchuan", state="founded")
    st.note(offset(SHANGCHUAN, east=0, north=-5_000), "Died here, early December 1552", "death")

    features = [
        city("lisbon", LISBON, "Lisbon", name="Lisbon", qid="Q597", kind="port"),
        city("mozambique", MOZAMBIQUE, "Mozambique", name="Island of Mozambique", qid="Q331099", kind="port"),
        city("goa", GOA, "Goa", name="Old Goa", qid="Q553907", kind="port"),
        city("comorin", COMORIN, "Cape Comorin", name="Cape Comorin", kind="town"),
        city("mylapore", MYLAPORE, "Mylapore", name="Mylapore", kind="town"),
        city("malacca", MALACCA, "Malacca", name="Malacca", kind="port"),
        city("ambon", AMBON, "Ambon", name="Ambon", kind="port"),
        city("ternate", TERNATE, "Ternate", name="Ternate", qid="Q19151", kind="port"),
        city("kagoshima", KAGOSHIMA, "Kagoshima", name="Kagoshima", qid="Q15674", kind="port"),
        city("yamaguchi", YAMAGUCHI, "Yamaguchi", name="Yamaguchi", kind="town"),
        city("kyoto", KYOTO, "Kyoto", name="Kyoto", kind="city"),
        city("funai", FUNAI, "Bungo", name="Oita", kind="town"),
        city("shangchuan", SHANGCHUAN, "Shangchuan Island", name="Shangchuan Island", qid="Q1397551", kind="site"),
        march("r1", "To India, 1541-42", sea_chain(L_OUT1) + sea_chain(L_OUT2)[1:], route_kind="voyage"),
        march("r2", "India and the road to Malacca, 1542-45", sea_chain(L_SOUTH) + sea_chain(L_EAST)[1:] + sea_chain(L_MALACCA)[1:], route_kind="voyage"),
        march("r3", "Moluccas and back, 1546-47", sea_chain(L_MOL) + sea_chain(L_TERN)[1:] + sea_chain(L_TERN_BACK)[1:] + sea_chain(L_BACK)[1:], route_kind="voyage"),
        march("r4", "Back to Goa, then to Japan, 1548-49", sea_chain(L_GOA2) + sea_chain(GOA_MALACCA)[1:] + sea_chain(L_JAPAN)[1:], route_kind="voyage"),
        march("r5", "Japan, 1549-51", chain(L_YAMA, L_KYOTO, L_BUNGO), route_kind="pilgrimage"),
        march("r6", "Return from Japan, 1551-52", sea_chain(L_RETURN) + sea_chain(L_CHINA_BACK)[1:], route_kind="voyage"),
        march("r7", "Last voyage, 1552", sea_chain(L_LAST), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="francis-xavier", kind="exploration",
        entity={"name": "Francis Xavier", "wikidata": "Q163900"},
        title="Francis Xavier's journey from Lisbon to Sancian, 1541-1552",
        date_label="1541–1552", year=1541,
        period={"start": {"year": 1541, "month": 4}, "end": {"year": 1552, "month": 12}},
        camera={"center": [75.0, 12.0], "zoom": 2.2},
        intro="""In April 1541 the Navarrese Jesuit Francis Xavier sailed from Lisbon as the king of Portugal's envoy and the pope's nuncio for the East. In eleven years he carried his mission across Asia, mostly within the Portuguese Empire in the East: round the Cape of Good Hope to Goa, along the Pearl Fishery Coast of southern India, to Malacca and the Maluku Islands, and then, in 1549, to Kagoshima, leading the first Christian mission to Japan. He worked among Portuguese settlers, Paravar fishermen and daimyo courts, and outside India had less success than within it. In 1552 he set out for Ming China and died on Shangchuan, a Chinese island 14 km off its southern coast. The story follows him from port to port in date order.""",
        outcome="""Xavier died on Shangchuan in December 1552 without reaching the Chinese mainland. His body was taken to Malacca and then Goa, and the Jesuit missions he began in India, Southeast Asia and Japan continued without him.""",
        uncertainty="""This account reconstructs every course between named ports: the Atlantic and Indian Ocean crossings, the 1545 crossing to Malacca (begun here at Mylapore), the Moluccan loop to Ternate, the voyages to and from Japan, the roads between Kagoshima, Yamaguchi, Kyoto and Bungo, and the 1552 voyage. It also places four sites: the 1541–42 stay in Portuguese Mozambique on the Island of Mozambique, the 1549 visit to Canton on the nearby coast, the Bungo port at Oita, and the island near Guangzhou where he met Diogo Pereira at Shangchuan. Historians debate the path by which he left Japan. His companions leaving Goa in 1549 are listed as Anjiro, two other Japanese men, Father Cosme de Torres and Brother Juan Fernandez, while he is said to have reached Japan with Anjiro and three other Jesuits. Goa here is the old city, now Old Goa, then the capital of Portuguese India. His death is dated 3 December 1552, the day kept as his feast and as the Day of Navarre, but also only to early December 1552, and it is not clear that 3 December was the day he died.""",
        legend=[{"swatch": "#1d4ed8", "label": "Voyage or road (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Port or mission town", "style": "dot"}],
        sources=[{"title": "Francis Xavier — Wikipedia", "url": "https://en.wikipedia.org/wiki/Francis_Xavier", "kind": "web"},
                 {"title": "Portuguese India — Wikipedia", "url": "https://en.wikipedia.org/wiki/Portuguese_India", "kind": "web"},
                 {"title": "Portuguese Malacca — Wikipedia", "url": "https://en.wikipedia.org/wiki/Portuguese_Malacca", "kind": "web"},
                 {"title": "Island of Mozambique — Wikipedia", "url": "https://en.wikipedia.org/wiki/Island_of_Mozambique", "kind": "web"},
                 {"title": "Portuguese Mozambique — Wikipedia", "url": "https://en.wikipedia.org/wiki/Portuguese_Mozambique", "kind": "web"},
                 {"title": "Old Goa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Old_Goa", "kind": "web"}],
        sides=[{"id": "m", "name": "Jesuit mission", "color": "#1d4ed8", "polity": {"name": JESUITS[0], "wikidata": JESUITS[1]}}],
        units=[{"id": "xavier", "side": "m", "kind": "expedition", "label": "Francis Xavier"}],
        features=features,
    )
