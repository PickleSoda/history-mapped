"""Xuanzang's pilgrimage to India and back, 629-645 — map story builder (schema 3, exploration).
Sources: Wikipedia 'Xuanzang' (Pilgrimage sections), read through `brief` and `research`.
Anchors: towns from OpenStreetMap/Wikidata points via `places`; Chang'an, Kannauj, Shravasti etc. from the brief.
Reconstructed: every route line (waypoints are the mainstream reconstruction), the 643 assembly date, Nalanda and
southern-tour dating. No trans-Pacific leg exists; nothing crosses the 180th meridian."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march

CHANGAN = (108.858, 34.308)
LIANGZHOU = (102.635, 37.928)
YUMEN = (93.864, 40.354)
GUAZHOU = (95.781, 40.518)
HAMI = (93.514, 42.817)
TURPAN = (89.18, 42.943)
YANQI = (86.572, 42.058)
KUCHA = (82.954, 41.714)
AKSU = (80.258, 41.169)
TOKMOK = (75.295, 42.838)
TASHKENT = (69.279, 41.312)
SAMARKAND = (66.976, 39.655)
BALKH = (66.898, 36.758)
BAMIYAN = (67.83, 34.816)
KAPISA = (69.3, 35.0)
JALALABAD = (70.46, 34.43)
PESHAWAR = (71.5675, 34.01444)
TAXILA = (72.81, 33.74)
SRINAGAR = (74.82, 34.075)
THANESAR = (76.83, 29.99)
MATHURA = (77.686, 27.496)
KANNAUJ = (79.922, 27.031)
SHRAVASTI = (82.051, 27.517)
KUSHINAGAR = (83.916, 26.744)
VARANASI = (83.013, 25.319)
VAISHALI = (85.126, 25.987)
BODHGAYA = (84.968, 24.682)
NALANDA = (85.444, 25.136)
KAMARUPA = (91.74, 26.14)
AMARAVATI = (80.36, 16.52)
KANCHI = (79.705, 12.836)
NASHIK = (73.79, 20.01)
VALABHI = (71.88, 21.888)
UJJAIN = (75.772, 23.189)
PRAYAG = (81.85, 25.45)
KASHGAR = (75.99, 39.467)
YARKAND = (77.241, 38.417)
KHOTAN = (79.921, 37.111)
DUNHUANG = (94.664, 40.141)

L1 = [CHANGAN, (105.72, 34.58), (103.8, 36.06), LIANGZHOU, (99.0, 39.2), GUAZHOU, YUMEN, HAMI]
L2 = [HAMI, TURPAN, YANQI, KUCHA, AKSU, (78.9, 41.4), (77.0, 42.3), TOKMOK]
L3 = [TOKMOK, (71.37, 42.9), TASHKENT]
L4 = [TASHKENT, SAMARKAND, (67.2, 38.1), BALKH, BAMIYAN, KAPISA, JALALABAD, PESHAWAR]
L5 = [PESHAWAR, (72.4, 34.8), TAXILA, SRINAGAR]
L6 = [SRINAGAR, (75.58, 31.33), THANESAR, MATHURA, KANNAUJ, (82.2, 26.8), SHRAVASTI, (83.28, 27.47),
      KUSHINAGAR, VARANASI, VAISHALI, (85.14, 25.6), BODHGAYA, NALANDA]
L7 = [NALANDA, (87.0, 25.25), KAMARUPA, (87.9, 22.3), (85.83, 19.8), AMARAVATI, KANCHI, NASHIK, VALABHI, UJJAIN, NALANDA]
L8 = [NALANDA, KANNAUJ, PRAYAG, KANNAUJ]
L9 = [KANNAUJ, TAXILA, PESHAWAR, JALALABAD, KAPISA, (69.3, 35.6), (68.85, 36.73), (70.57, 37.12), (72.5, 37.0),
      (75.23, 37.77), KASHGAR]
L10 = [KASHGAR, YARKAND, KHOTAN, (82.7, 37.05), (85.5, 38.1), (88.9, 39.2), DUNHUANG, (99.0, 39.2), LIANGZHOU,
       (103.8, 36.06), (105.72, 34.58), CHANGAN]

TANG = ("Tang dynasty", "Q9683")
TAIZONG = ("Emperor Taizong of Tang", "Q9701")
HARSHA = ("Harsha", "Q216895")


def build() -> dict:
    st = Story()
    st.step("depart", "Out of Chang'an and across Gansu", "629",
            """Most sources, including all three biographies written by his collaborators, start Xuanzang's journey in 629; a minority tradition says 627, and one detail in a biography points to the earlier year. The monk set out from Chang'an, capital of the Tang, and followed the corridor through Liangzhou and Guazhou to the Yumen frontier and the oasis of Hami, where the road splits into the Silk Road routes. He recited his own travelogue only after returning, so the stages are known from later writing.""",
            date=when(629), camera={"center": [101.0, 38.0], "zoom": 4.4},
            entities=[ent(*TANG, role="home empire", show=True), ent("Xuanzang", "Q42063", role="pilgrim")])
    st.state("route", active=True, line=chain(L1))
    st.state("changan", active=True)
    st.put("monk", start=list(CHANGAN), at=list(HAMI), move="march", via=L1[1:-1])
    conj(st)

    st.step("tarim", "Turfan, Agni and Kucha", "630",
            """In 630 he reached the kingdom of Agni around Turfan and Karashahr. The Buddhist king and his uncle tried to keep him as a teacher; Xuanzang declined, and they gave him letters of introduction and money for the road. He noted more than ten monasteries and about two thousand monks there. Beyond, about two thousand mounted Turkic robbers fell to quarrelling over loot and scattered, and he came to Kucha, where he counted over a hundred monasteries and five thousand monks of the Sarvastivada school.""",
            date=when(630), camera={"center": [86.0, 42.0], "zoom": 5.0})
    st.state("route", line=chain(L1, L2[:5]))
    st.state("turpan", active=True)
    st.state("kucha", active=True)
    st.put("monk", at=list(AKSU), move="march", via=L2[1:4])
    conj(st)

    st.step("tianshan", "Over the Tian Shan to the Turkic khagan", "630",
            """From Aksu he turned north-west across the Tian Shan, reached the Tokmak area and met the great khagan of the Gokturks, who feasted him. He then went west and south-west to Tashkent. The route over the mountains is traditionally drawn through a high pass south of Issyk-Kul; the article names only Aksu, the Tian Shan, Tokmak and Tashkent, so the passes and the Issyk-Kul shore are reconstruction. Tashkent already held monasteries with remembered footprints of the Buddha.""",
            date=when(630), camera={"center": [75.0, 41.5], "zoom": 4.6})
    st.state("route", line=chain(L1, L2, L3))
    st.state("tashkent", active=True)
    st.put("monk", at=list(TASHKENT), move="march", via=[L2[5], L2[6], TOKMOK, L3[1]])
    conj(st)

    st.step("bactria", "Samarkand, Balkh and the Buddhas of Bamiyan", "630",
            """From Tashkent the route ran south through Samarkand and the pass of the Iron Gates into Bactria. In the capital of Bactra, modern Balkh, he saw a monastery with a jewelled Buddha image and a tooth relic, a place the Turkic chieftains kept raiding. Crossing the Great Snow Mountains of the Hindu Kush, where brigands infested the valleys, he came to Bamiyan and described its standing Buddha, about 140 feet tall, and a copper Buddha cast in sections. Beyond lay Kapisa, where Mahayana was in vogue.""",
            date=when(630), camera={"center": [68.0, 37.0], "zoom": 5.0},
            entities=[ent("Hindu Kush", "Q5472", role="crossed on the way south")])
    st.state("route", line=chain(L1, L2, L3, L4[:7]))
    st.state("balkh", active=True)
    st.state("bamiyan", active=True)
    st.put("monk", at=list(KAPISA), move="march", via=[SAMARKAND, L4[2], BALKH, BAMIYAN])
    conj(st)

    st.step("gandhara", "Gandhara and the Swat valley", "630",
            """Moving east through Kapisa, Nagarahara and the Khyber passes he entered Gandhara. In Pushkalavati and Peshawar's region he worshipped at great stupas and monasteries. In Udayana, along the Swat river, he recorded 1,400 monasteries of five early schools, many now desolate as Mahayana rose. He passed Taxila, with a major monastery of the Sautrantika school, and went on toward Kashmir. Along this stretch, the article tells, he was robbed on one trek near Sakala and a Brahmin ploughman raised the village alarm.""",
            date=when(630, end=(631,)), camera={"center": [72.0, 34.2], "zoom": 6.0},
            entities=[ent("Gandhara", "Q213651", role="region crossed", show=True),
                      ent("Peshawar", "Q1113311", role="city in Gandhara")])
    st.state("route", line=chain(L1, L2, L3, L4, L5[:3]))
    st.state("peshawar", active=True)
    st.state("taxila", active=True)
    st.put("monk", at=list(TAXILA), move="march", via=[JALALABAD, PESHAWAR, L5[1]])
    conj(st)

    st.step("kashmir", "Two years in Kashmir", "631",
            """He was received by the king of Kashmir and by monks of the Jayendra monastery, and stayed two years studying treatises with them. He found over a hundred monasteries and more than five thousand monks, four great stupas ascribed to Ashoka and the memory of Kanishka's monasteries and a great stupa storing treatises on copper plates. The Kashmir stay is one of the few firmly stated durations in the pilgrimage, which otherwise has few absolute dates beyond its start and end.""",
            date=when(631, end=(633,)), camera={"center": [74.5, 34.0], "zoom": 6.5},
            entities=[ent("Kanishka", "Q312544", role="remembered patron"), ent("Ashoka", "Q8589", role="remembered patron")])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("srinagar", active=True)
    st.put("monk", at=list(SRINAGAR), move="march")
    conj(st)

    st.step("plain", "Through the Ganges plain", "633",
            """Leaving Kashmir he went south-east through the Punjab and the kingdoms around Thanesar and Mathura to Kannauj, then followed the Buddha's life across the plain: Shravasti, the Lumbini and Kapilavastu country, Kushinagar and Varanasi's Deer Park, then Vaishali. The old Kannauj and Shravasti are named in the sources and map points exist for them; the exact order and the dates of each visit are reconstructions, which the brief does not give year by year.""",
            date=when(633, end=(636,)), camera={"center": [80.5, 27.0], "zoom": 5.4},
            entities=[ent("Kannauj", "Q614890", role="great city of the plain"), ent("Shravasti", "Q2594448", role="Buddhist holy city"),
                      ent("Varanasi", "Q79980", role="holy city"), ent("Vaishali", "Q1509463", role="holy site")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6[:-3]))
    st.state("kannauj", active=True)
    st.state("shravasti", active=True)
    st.state("varanasi", active=True)
    st.state("vaishali", active=True)
    st.put("monk", at=list(VAISHALI), move="march", via=[L6[1], THANESAR, MATHURA, KANNAUJ, SHRAVASTI, KUSHINAGAR, VARANASI])
    conj(st)

    st.step("magadha", "Magadha, Bodh Gaya and Nalanda", "636",
            """In Magadha he found sparse towns beside the Ganges, the ruins of Pataliputra with Ashoka's pillar, and monasteries about to crumble beside others in good order. He visited Gaya and the Bodhi tree with the Mahabodhi monastery and its decorated courts. Nalanda, the great monastic university, was his base for study in India; the pilgrim returned to it again after later journeys. The mainstream reconstruction puts his main stay there in the later 630s, a chronology the article does not itself fix.""",
            date=when(636, end=(641,)), camera={"center": [85.0, 25.4], "zoom": 7.0},
            entities=[ent("Ashoka", "Q8589", role="builder of the pillar and stupas")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6))
    st.state("bodhgaya", active=True)
    st.state("nalanda", active=True)
    st.put("monk", at=list(NALANDA), move="march", via=[(85.14, 25.6), BODHGAYA])
    conj(st)

    st.step("south", "Round trip to the east and south", "638",
            """From Nalanda Xuanzang toured outward. He went east to Kamarupa, where King Bhaskaravarman ruled, and down the east coast through Kalinga to Andhra, where he stayed at Amaravati and studied the Abhidharma texts there. He reached Kanchi, capital of the Pallavas, then crossed to Nashik and Maharashtra, Malwa and Valabhi, before returning to Nalanda. The article lists Kamarupa's kings but gives no dates for the tour; Multan and the Sind visit are named, but the southern loop in the map is a conjectural order.""",
            date=when(638, end=(642,)), camera={"center": [82.0, 20.5], "zoom": 4.4})
    st.state("route2", active=True, line=chain(L7[:6]))
    st.state("kamarupa", active=True)
    st.state("kanchi", active=True)
    st.put("monk", at=list(KANCHI), move="march", via=L7[1:5])
    conj(st)

    st.step("assembly", "Harsha's assembly at Kannauj and Prayag", "643",
            """After the southern loop he went back through Maharashtra, Valabhi and Ujjain and then to Nalanda. Harsha, ally of King Bhaskaravarman of Kamarupa, called a great assembly at Kannauj, attended by kings, Buddhist monks, Hindus and Jains. Xuanzang was invited to it and then to the festival of gifts at Prayag, where he watched the emperor's wide distribution to the poor. Back in Kannauj he was given a grand farewell. The year 643 is the usual reconstruction; the article does not date it.""",
            date=when(643), camera={"center": [81.0, 26.5], "zoom": 6.0},
            entities=[ent(*HARSHA, role="emperor, host of the assembly"), ent("Prayagraj", "Q162442", role="site of the gift festival")])
    st.state("route2", line=chain(L7))
    st.state("route3", active=True, line=chain(L8))
    st.state("prayag", active=True)
    st.put("monk", at=list(KANNAUJ), move="march", via=[VALABHI, UJJAIN, NALANDA, PRAYAG])
    conj(st)

    st.step("khyber", "Home by the Khyber and the Hindu Kush", "644",
            """He set out for China with hundreds of texts and relics. The article tells only that he travelled through the Khyber Pass and then Kashgar, Khotan and Dunhuang. The mainstream route in the map turns north by Taxila and Peshawar, recrosses the Hindu Kush by the Kapisa roads, then runs through Kunduz, Badakhshan and the Wakhan corridor over the Pamirs, a wholly reconstructed line. He later wrote that the stages of the return were given in his earlier chapters.""",
            date=when(644), camera={"center": [72.0, 36.0], "zoom": 5.0},
            entities=[ent(*HARSHA, role="sent him off")])
    st.state("route3", line=chain(L8, L9[:6]))
    st.put("monk", at=list(KAPISA), move="march", via=L9[1:4])
    conj(st)

    st.step("pamir", "Pamirs, Kashgar and Khotan", "644",
            """Beyond the Pamirs he came down to Kashgar and followed the southern Tarim rim by Yarkand and Khotan, famed for its oasis kingdom and jade. These are the stages the article lists on the way back: Kashgar, Khotan and Dunhuang. Xuanzang entered China again at the Dunhuang end of the corridor. The line along the southern edge of the Taklamakan, through Niya, Cherchen and Miran, is a reconstruction from the Silk Road geography rather than from the article.""",
            date=when(644), camera={"center": [85.0, 39.0], "zoom": 4.2})
    st.state("route3", line=chain(L8, L9))
    st.state("route4", active=True, line=chain(L10[:7]))
    st.state("kashgar", active=True)
    st.state("khotan", active=True)
    st.put("monk", at=list(DUNHUANG), move="march", via=[(70.57, 37.12), (75.23, 37.77), KASHGAR, YARKAND, KHOTAN, L10[3], L10[4], L10[5]])
    conj(st)

    st.step("changan", "Return to Chang'an", "645",
            """He reached Chang'an in 645, sixteen years after he had left Chinese territory, and a great procession celebrated his return. He brought over six hundred Mahayana and Hinayana texts, seven Buddha statues and more than a hundred relics. Emperor Taizong offered him high civil office; he refused and retired to a monastery to translate, which he did until he died on 5 February 664 at Yuhua Palace. His collaborators wrote the biography, and the Giant Wild Goose Pagoda stands in the city.""",
            date=when(645, 1), camera={"center": [105.0, 36.5], "zoom": 4.6},
            entities=[ent(*TAIZONG, role="emperor who welcomed him"), ent(*TANG, role="home empire", show=True),
                      ent("Giant Wild Goose Pagoda", "Q1047061", role="built for his texts"),
                      ent("Xuanzang", "Q42063", role="pilgrim")])
    st.state("route4", line=chain(L10))
    st.state("pagoda", active=True)
    st.put("monk", at=list(CHANGAN), move="march", via=[L10[6], L10[7], L10[8], L10[9], L10[10]])
    conj(st)

    features = [
        city("changan", CHANGAN, "Chang'an", name="Chang'an", qid="Q6501000", kind="city"),
        city("turpan", TURPAN, "Agni (Turfan)", name="Turpan", kind="city"),
        city("kucha", KUCHA, "Kucha", name="Kucha", kind="city"),
        city("tashkent", TASHKENT, "Tashkent", name="Tashkent", kind="city"),
        city("balkh", BALKH, "Bactra (Balkh)", name="Balkh", kind="city"),
        city("bamiyan", BAMIYAN, "Bamiyan", name="Bamiyan", kind="site"),
        city("peshawar", PESHAWAR, "Peshawar", name="Peshawar", qid="Q1113311", kind="city"),
        city("taxila", TAXILA, "Taxila", name="Taxila", kind="city"),
        city("srinagar", SRINAGAR, "Kashmira", name="Srinagar", kind="city"),
        city("kannauj", KANNAUJ, "Kannauj", name="Kannauj", qid="Q614890", kind="city"),
        city("shravasti", SHRAVASTI, "Shravasti", name="Shravasti", qid="Q2594448", kind="city"),
        city("varanasi", VARANASI, "Varanasi", name="Varanasi", qid="Q79980", kind="city"),
        city("vaishali", VAISHALI, "Vaishali", name="Vaishali", qid="Q1509463", kind="city"),
        city("bodhgaya", BODHGAYA, "Bodh Gaya", name="Bodh Gaya", kind="site"),
        city("nalanda", NALANDA, "Nalanda", name="Nalanda", kind="site"),
        city("kamarupa", KAMARUPA, "Kamarupa", name="Kamarupa", kind="city"),
        city("kanchi", KANCHI, "Kanchi", name="Kanchipuram", kind="city"),
        city("prayag", PRAYAG, "Prayag", name="Prayagraj", qid="Q162442", kind="city"),
        city("kashgar", KASHGAR, "Kashgar", name="Kashgar", kind="city"),
        city("khotan", KHOTAN, "Khotan", name="Khotan", kind="city"),
        city("pagoda", (108.959, 34.22), "Giant Wild Goose Pagoda", name="Giant Wild Goose Pagoda", qid="Q1047061", kind="site"),
        march("route", "Outbound journey, 629-c.637", chain(L1, L2, L3, L4, L5, L6), route_kind="pilgrimage", conjectural=True),
        march("route2", "Southern tour, c.638-643", chain(L7), route_kind="pilgrimage", conjectural=True),
        march("route3", "Assembly, then the return west", chain(L8, L9), route_kind="pilgrimage", conjectural=True),
        march("route4", "Return along the southern Silk Road", chain(L10), route_kind="pilgrimage", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="xuanzang", kind="exploration",
        entity={"name": "Xuanzang", "wikidata": "Q42063"},
        title="Xuanzang's pilgrimage to India, 629-645", date_label="629-645", year=629,
        period={"start": {"year": 629}, "end": {"year": 645, "month": 1}},
        camera={"center": [85.0, 33.0], "zoom": 3.3},
        intro="""Xuanzang, a Chinese Buddhist monk of the Tang period, travelled from Chang'an to India and back between 629 and 645, seeking original scriptures. He crossed the Gansu corridor, followed the northern Silk Road past Turfan and Kucha, passed the Tian Shan to the Turkic khagan, and came by Samarkand, Balkh and the Hindu Kush to Gandhara and Kashmir. He then visited the Buddha's places in the Ganges plain, studied at Nalanda, toured eastern, southern and western India, took part in Harsha's assembly and came home by the Pamirs and Khotan to Chang'an. The date of departure is disputed (627 or 629), and the stages are known from the travelogue he recited after his return.""",
        outcome="""He returned with over six hundred texts, seven statues and more than a hundred relics, and spent his remaining years translating them in Chang'an.""",
        uncertainty="""The start is 627 in some East Asian sources and 629 in the three biographies and most modern accounts; the story uses 629. Every route line (the Gansu corridor, Tian Shan crossing, Iron Gates, Hindu Kush roads, the Ganges plain order, the southern tour, the Pamir return and the southern Tarim road) is reconstructed from named stops. Dates after 633 (Nalanda, the southern tour, the 643 assembly) are not given by the article. Southern tour order and the Multan visit are uncertain. Several town points are modern centroids.""",
        legend=[{"swatch": "#b91c1c", "label": "Pilgrimage route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Places visited", "style": "dot"}],
        sources=[{"title": "Xuanzang - Wikipedia", "url": "https://en.wikipedia.org/wiki/Xuanzang", "kind": "web"}],
        sides=[{"id": "t", "name": "Xuanzang's party", "color": "#b91c1c", "polity": {"name": TANG[0], "wikidata": TANG[1]}}],
        units=[{"id": "monk", "side": "t", "kind": "expedition", "label": "Xuanzang"}],
        features=features,
    )
