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
AJANTA = (75.700, 20.553)
UJJAIN = (75.772, 23.189)
MULTAN = (71.474, 30.198)
KOCHKOR = (75.756, 42.216)
PRAYAG = (81.85, 25.45)
KASHGAR = (75.99, 39.467)
YARKAND = (77.241, 38.417)
KHOTAN = (79.921, 37.111)
DUNHUANG = (94.664, 40.141)

L1 = [CHANGAN, (105.72, 34.58), (103.8, 36.06), LIANGZHOU, (99.0, 39.2), GUAZHOU, YUMEN, HAMI]
L2 = [HAMI, TURPAN, YANQI, KUCHA, AKSU, (78.9, 41.4), KOCHKOR, TOKMOK]
L3 = [TOKMOK, (71.37, 42.9), TASHKENT]
L4 = [TASHKENT, SAMARKAND, (67.2, 38.1), BALKH, BAMIYAN, KAPISA, JALALABAD, PESHAWAR]
L5 = [PESHAWAR, (72.4, 34.8), TAXILA, SRINAGAR]
L6 = [SRINAGAR, (75.58, 31.33), MATHURA, THANESAR, KANNAUJ, (82.2, 26.8), SHRAVASTI, (83.28, 27.47),
      KUSHINAGAR, VARANASI, VAISHALI, (85.14, 25.6), BODHGAYA, NALANDA]
L7 = [NALANDA, (87.0, 25.25), KAMARUPA, (87.9, 22.3), (85.83, 19.8), AMARAVATI, KANCHI, NASHIK, AJANTA, UJJAIN, MULTAN, NALANDA]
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
            """Most sources, including all three biographies written by his collaborators, start Xuanzang's journey in 629; Daoxun's Guang hongming ji and Japanese and Korean texts say 627, and one detail in a biography points to the earlier year. The monk set out from Chang'an, capital of the Tang, defying his country's ban on travel abroad, and headed west for the kingdoms of Central Asia. He recited his own travelogue only after returning, so the stages are known from later writing.""",
            date=when(629), camera={"center": [101.0, 38.0], "zoom": 4.4},
            entities=[ent(*TANG, role="home empire", show=True), ent("Xuanzang", "Q42063", role="pilgrim")])
    st.state("route", active=True, line=chain(L1))
    st.state("changan", active=True)
    st.put("monk", start=list(CHANGAN), at=list(HAMI), move="march", via=L1[1:-1])
    conj(st)

    st.step("tarim", "Turfan, Agni and Kucha", "630",
            """In 630 he reached the kingdom of Agni (Yanqi), at Turpan. The Buddhist king and his uncle tried to keep him as a teacher; Xuanzang declined, and they gave him letters of introduction and money for the road. He noted more than ten monasteries and about two thousand monks there. Beyond, about two thousand mounted Turkic robbers fell to quarrelling over loot and scattered, and he came to Kucha, where he counted over a hundred monasteries and five thousand monks of the Sarvastivada school.""",
            date=when(630), camera={"center": [86.0, 42.0], "zoom": 5.0})
    st.state("route", line=chain(L1, L2[:5]))
    st.state("turpan", active=True)
    st.state("kucha", active=True)
    st.put("monk", at=list(AKSU), move="march", via=L2[1:4])
    conj(st)

    st.step("tianshan", "Over the Tian Shan to the Turkic khagan", "630",
            """From Aksu he turned north-west across the Tian Shan, reached Tokmak and met the great khagan of the Gokturks. After a feast he went on west, then south-west, to Tashkent. His account of these lands describes monasteries, such as the Eastern Cakuri and the Ascarya, with footprints of the Buddha and images of him.""",
            date=when(630), camera={"center": [75.0, 41.5], "zoom": 4.6})
    st.state("route", line=chain(L1, L2, L3))
    st.state("tashkent", active=True)
    st.put("monk", at=list(TASHKENT), move="march", via=[L2[5], L2[6], TOKMOK, L3[1]])
    conj(st)

    st.step("bactria", "Samarkand, Balkh and the Buddhas of Bamiyan", "630",
            """From Tashkent he crossed Samarkand and other countries as far as Tukhara, lands held by warring Turkic chieftains, and came into Bactra. In the capital of Bactra, modern Balkh, he saw a monastery with a jewelled Buddha image and a tooth relic, a place the Turkic chieftains kept raiding. Crossing the Great Snow Mountains of the Hindu Kush, where brigands infested the valleys, he came to Bamiyan and described its standing Buddha, about 140 feet tall, and a copper Buddha cast in sections. Beyond lay Kapisa, where Mahayana was in vogue.""",
            date=when(630), camera={"center": [68.0, 37.0], "zoom": 5.0},
            entities=[ent("Hindu Kush", "Q5472", role="crossed on the way south")])
    st.state("route", line=chain(L1, L2, L3, L4[:7]))
    st.state("balkh", active=True)
    st.state("bamiyan", active=True)
    st.put("monk", at=list(KAPISA), move="march", via=[SAMARKAND, L4[2], BALKH, BAMIYAN])
    conj(st)

    st.step("gandhara", "Gandhara and the Swat valley", "630",
            """Moving east from Kapisa through Lampaka and Nagarahara he entered Gandhara, whose capital Purusapura is modern Peshawar. He worshipped at its holy sites and praised its stupas and Buddha images, though he reported that Buddhism had declined there in favour of Shaivism and that most monasteries were deserted. Heading north, he worshipped at the great stupas and monasteries of Pushkalavati. In Udayana, along the Swat river, he recorded 1,400 monasteries of five early schools, many now desolate as Mahayana rose. He passed Taxila, with a major monastery of the Sautrantika school, and went on toward Kashmir.""",
            date=when(630, end=(631,)), camera={"center": [72.0, 34.2], "zoom": 6.0},
            entities=[ent("Gandhara", "Q213651", role="region crossed"),
                      ent("Peshawar", "Q1113311", role="city in Gandhara")])
    st.state("route", line=chain(L1, L2, L3, L4, L5[:3]))
    st.state("peshawar", active=True)
    st.state("taxila", active=True)
    st.put("monk", at=list(TAXILA), move="march", via=[JALALABAD, PESHAWAR, L5[1]])
    conj(st)

    st.step("kashmir", "Two years in Kashmir", "631",
            """He was received by the king of Kashmir and by monks of the Jayendra monastery, and stayed two years studying treatises with them. He found over a hundred monasteries and more than five thousand monks, four great stupas ascribed to Ashoka and the memory of Kanishka's monasteries and a great stupa storing treatises on copper plates.""",
            date=when(631, end=(633,)), camera={"center": [74.5, 34.0], "zoom": 6.5},
            entities=[ent("Kanishka", "Q312544", role="remembered patron"), ent("Ashoka", "Q8589", role="remembered patron")])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("srinagar", active=True)
    st.put("monk", at=list(SRINAGAR), move="march")
    conj(st)

    st.step("plain", "Through the Ganges plain", "633",
            """Leaving Kashmir he went south into Takka, between the Indus and the Vipasha rivers. After leaving the city of Sakala his party was robbed in the Great Palasha forest; he and a monk slipped away to a village, where a Brahmin tilling his land beat a drum and blew a conch, and about 80 men gathered to rescue the others. He went on by Jalamdhara to Mathura and then Sthanesvara (Thanesar), crossed the Ganges and came to Kannauj. From there he went by Ayodhya and other kingdoms to some of the holiest sites of Buddhism, Shravasti, Kapilavastu and Kushinagara, where the Buddha was cremated, and then to Varanasi and Vaishali.""",
            date=when(633, end=(636,)), camera={"center": [80.5, 27.0], "zoom": 5.4},
            entities=[ent("Kannauj", "Q614890", role="great city of the plain"), ent("Shravasti", "Q2594448", role="Buddhist holy city"),
                      ent("Varanasi", "Q79980", role="holy city"), ent("Vaishali", "Q1509463", role="holy site")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6[:-3]))
    st.state("kannauj", active=True)
    st.state("shravasti", active=True)
    st.state("varanasi", active=True)
    st.state("vaishali", active=True)
    st.put("monk", at=list(VAISHALI), move="march", via=[L6[1], MATHURA, THANESAR, KANNAUJ, L6[5], SHRAVASTI, L6[7], KUSHINAGAR, VARANASI])
    conj(st)

    st.step("magadha", "Magadha, Bodh Gaya and Nalanda", "636",
            """In Magadha he found sparse towns beside the Ganges, the ruins of Pataliputra with Ashoka's pillar, and monasteries about to crumble beside others in good order. He visited Gaya and the Bodhi tree with the Mahabodhi monastery and its decorated courts. At Nalanda, the great monastic university, he lived among several thousand monks and studied logic, grammar, Sanskrit and the Yogacara school with Silabhadra; he returned to it again after later journeys.""",
            date=when(636, end=(641,)), camera={"center": [85.0, 25.4], "zoom": 7.0},
            entities=[ent("Ashoka", "Q8589", role="builder of the pillar and stupas")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6))
    st.state("bodhgaya", active=True)
    st.state("nalanda", active=True)
    st.put("monk", at=list(NALANDA), move="march", via=[(85.14, 25.6), BODHGAYA])
    conj(st)

    st.step("south", "Round trip to the east and south", "638",
            """From Nalanda Xuanzang toured outward. He went east by Champa and Pundravardhana to Kamarupa, where King Bhaskaravarman ruled, and through Samatata, Tamralipti and Kalinga, lands he called the domain of east India. Turning south to Andhra, he stayed at Amaravati and studied the Abhidharma texts there. He reached Kanchi, capital of the Pallavas, which he called a strong centre of Buddhism.""",
            date=when(638, end=(642,)), camera={"center": [82.0, 20.5], "zoom": 4.4})
    st.state("route2", active=True, line=chain(L7[:7]))
    st.state("kamarupa", active=True)
    st.state("kanchi", active=True)
    st.put("monk", at=list(KANCHI), move="march", via=L7[1:6])
    conj(st)

    st.step("assembly", "Harsha's assembly at Kannauj and Prayag", "643",
            """From Kanchi he went on by Nasik, Ajanta and Malwa to Mulasthana (Multan) and Pravata, before returning to Nalanda; the western kingdoms he describes also include Maharashtra, Valabhi, Gurjara and Ujjayani. At the request of Harsha, ally of King Bhaskaravarman of Kamarupa, he was welcomed to Kannauj for a great Buddhist assembly, attended by both monarchs and others from neighbouring kingdoms, by Buddhist monks, Hindus and Jains. Harsha then invited him to a festival at Prayag, where he watched the emperor's generous distribution of gifts to the poor. Back in Kannauj he was given a grand farewell.""",
            date=when(643), camera={"center": [81.0, 26.5], "zoom": 6.0},
            entities=[ent(*HARSHA, role="emperor, host of the assembly"), ent("Prayagraj", "Q162442", role="site of the gift festival")])
    st.state("route2", line=chain(L7))
    st.state("route3", active=True, line=chain(L8))
    st.state("prayag", active=True)
    st.put("monk", at=list(KANNAUJ), move="march", via=[*L7[7:], KANNAUJ, PRAYAG])
    conj(st)

    st.step("khyber", "Home by the Khyber and the Hindu Kush", "644",
            """He left India for China with numerous Sanskrit texts on a caravan of twenty packhorses, and travelled through the Khyber Pass of the Uparisyena range. On the way out his travelogue had only listed many of the countries before Bactra, saying that fuller details came in the account of his return.""",
            date=when(644), camera={"center": [72.0, 36.0], "zoom": 5.0},
            entities=[ent(*HARSHA, role="sent him off")])
    st.state("route3", line=chain(L8, L9[:6]))
    st.put("monk", at=list(KAPISA), move="march", via=L9[1:4])
    conj(st)

    st.step("pamir", "Kashgar, Khotan and Dunhuang", "644",
            """Beyond the mountains he came to Kashgar and went on to Khotan, then east to Dunhuang, on his way back to China. Along the Silk Road, as he and other travelling monks attested, government checkpoints examined travel permits into the Tang Empire.""",
            date=when(644), camera={"center": [85.0, 39.0], "zoom": 4.2})
    st.state("route3", line=chain(L8, L9))
    st.state("route4", active=True, line=chain(L10[:7]))
    st.state("kashgar", active=True)
    st.state("khotan", active=True)
    st.put("monk", at=list(DUNHUANG), move="march", via=[*L9[5:], *L10[1:6]])
    conj(st)

    st.step("changan", "Return to Chang'an", "645",
            """He reached Chang'an on the seventh day of the first month of 645, sixteen years after he had left Chinese territory, and a great procession celebrated his return. According to his biography, he brought back over six hundred Mahayana and Hinayana texts, seven statues of the Buddha and more than a hundred relics. Emperor Taizong offered him high civil office; he refused and retired to a monastery to translate, which he did until he died on 5 February 664 at Yuhua Palace. Three of his collaborators wrote his biography, and in 652 he oversaw the building of the Giant Wild Goose Pagoda in Chang'an to keep the scriptures he had brought from India.""",
            date=when(645), camera={"center": [105.0, 36.5], "zoom": 4.6},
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
        march("route", "Outbound journey", chain(L1, L2, L3, L4, L5, L6), route_kind="pilgrimage", conjectural=True),
        march("route2", "Tour of the east, south and west", chain(L7), route_kind="pilgrimage", conjectural=True),
        march("route3", "Assembly, then the return west", chain(L8, L9), route_kind="pilgrimage", conjectural=True),
        march("route4", "Return along the southern Silk Road", chain(L10), route_kind="pilgrimage", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="xuanzang", kind="exploration",
        entity={"name": "Xuanzang", "wikidata": "Q42063"},
        title="Xuanzang's pilgrimage to India, 629-645", date_label="629-645", year=629,
        period={"start": {"year": 629}, "end": {"year": 645}},
        camera={"center": [85.0, 33.0], "zoom": 3.3},
        intro="""Xuanzang, a Chinese Buddhist monk of the Tang period, travelled from Chang'an to India and back between 629 and 645, seeking original Sanskrit texts. He went west to the kingdoms of Agni and Kucha, crossed the Tian Shan to the Turkic khagan, and came by Samarkand, Balkh and the Hindu Kush to Gandhara and Kashmir. He then visited the Buddha's places in the Ganges plain, studied at Nalanda, toured eastern, southern and western India, attended Harsha's assembly at Kannauj and came home by the Khyber Pass, Kashgar, Khotan and Dunhuang to Chang'an. The date of departure is disputed (627 or 629), and the stages are known from the travelogue he recited after his return.""",
        outcome="""According to his biography, he returned with over six hundred texts, seven statues of the Buddha and more than a hundred relics. He refused high office and spent the rest of his life translating Buddhist texts, until his death in 664.""",
        uncertainty="""The start is 627 in Daoxun's Guang hongming ji and in Japanese and Korean texts, and 629 in Chinese and western versions and in all three biographies by his collaborators; most sources give 629, which is used here. Huili's biography has him meet Yabghu Qaghan, who died in 628 according to Persian and Turkish records, which would put the start in 627. His visits to Gandhara and Peshawar are put around 630, and to Varanasi around 635. The years given for the stages from Kashmir to the journey home (Kashmir from 631, the Ganges plain from 633, Nalanda from 636, the eastern and southern tour from 638, Harsha's assembly in 643 and the journey home in 644) are reconstructions. The road between the named stops is reconstructed throughout: the Gansu corridor to Hami, the Tian Shan crossing, the way from Samarkand to Balkh, the Hindu Kush roads, the order of places in the Ganges plain and on the tour of the south and west, and the return from the Khyber Pass over the Pamirs to Kashgar and along the southern Tarim basin to Dunhuang. Khotan is named both as a city he passed through on the way to India and, in the itinerary, as a stage of the return, which is followed here. The Prayag festival is called the Kumbha Mela in one account; the Indologist Kama MacLean, reading his memoir, describes it as a Buddhist festival with a Buddha statue and alms-giving. His travelogue mixes first-hand account with hearsay and the implausible. Several town points are modern centroids.""",
        legend=[{"swatch": "#b91c1c", "label": "Pilgrimage route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Places visited", "style": "dot"}],
        sources=[{"title": "Xuanzang - Wikipedia", "url": "https://en.wikipedia.org/wiki/Xuanzang", "kind": "web"}],
        sides=[{"id": "t", "name": "Xuanzang's party", "color": "#b91c1c", "polity": {"name": TANG[0], "wikidata": TANG[1]}}],
        units=[{"id": "monk", "side": "t", "kind": "expedition", "label": "Xuanzang"}],
        features=features,
    )
