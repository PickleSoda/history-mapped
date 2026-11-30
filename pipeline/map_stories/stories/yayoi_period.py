"""Yayoi rice farmers spreading from Kyushu across Japan, c. 1000 BC - AD 300 (schema 3, migration).
Sources: Wikipedia 'Yayoi period' and 'Mumun pottery period', read through brief and research.
Anchors: Yoshinogari, Makimuku, Tokyo, Kyushu, Shikoku from P625 (brief). Reconstructed: every route, region and the
unit positions; Itazuke/Nabata, Yamaguchi, Hiroshima, Okayama, Nagoya and Kanazawa are approximate town points,
used only as stand-ins for 'the Inland Sea', 'Kinki', 'Tokai' and 'Hokuriku', which the source names as regions.
Left out: nothing crosses the 180th meridian."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

BUSAN = (129.04, 35.15)
FUKUOKA = (130.45, 33.57)       # northern Kyushu coast (Itazuke/Nabata area, approximate)
YOSHINOGARI = (130.384, 33.325)  # P625
YAMAGUCHI = (131.47, 34.18)
HIROSHIMA = (132.46, 34.39)
OKAYAMA = (133.92, 34.66)
SHIKOKU = (133.5, 33.75)         # P625 of the island
NARA = (135.84, 34.546)          # Makimuku P625
NAGOYA = (136.9, 35.18)
KANAZAWA = (136.65, 36.56)
TOKYO = (139.69, 35.69)          # P625
JIANGSU = (120.0, 33.0)          # P625
LEG1 = [BUSAN, (129.7, 34.4), FUKUOKA]
LEG2 = [FUKUOKA, YOSHINOGARI]
LEG3 = [FUKUOKA, (130.9, 33.9), YAMAGUCHI, HIROSHIMA, OKAYAMA]
LEG4 = [OKAYAMA, (134.7, 34.6), NARA]
LEG5 = [NARA, (136.1, 35.0), NAGOYA, (138.0, 35.2), TOKYO]
LEG6 = [NARA, (135.9, 35.7), KANAZAWA]
LEG7 = [HIROSHIMA, (133.2, 34.2), SHIKOKU]
WA = ("Wa", "Q1378053")
HAN = ("Han dynasty", "Q7209")
JOMON = ("Jomon period", "Q52824")
MUMUN = ("Mumun pottery period", "Q721164")


def build() -> dict:
    st = Story()
    st.step("mumun", "Rice farmers in southern Korea", "about 1000 BC",
        """In Korea the Mumun pottery period began about 1500 BC. Its early farmers practised shifting cultivation, fishing and hunting, and grew rice alongside the older millets, harvesting with stone knives; by the Middle Mumun (about 850-550 BC) paddy fields were in use in southern Korea. Fishing communities on the southern Korean coast and the northern Kyushu shore had traded fishhooks and obsidian since Jomon times. Some scholars hold that the farmers who later crossed spoke a Japonic language already present on the peninsula. The story starts here, with a group on the Korean side of the strait.""",
        date=when(-1000), camera={"center": [130.5, 34.3], "zoom": 5.6},
        entities=[ent(*MUMUN, role="farming background"), ent(*JOMON, role="hunter-gatherers of the islands")])
    st.put("farmers", start=list(BUSAN), at=list(BUSAN), move="migrate")
    st.state("busan", active=True)

    st.step("crossing", "Across the strait to Kyushu", "700-300 BC",
        """Radiocarbon dates from residues on pottery, though highly controversial, may put the start of the period as early as 1000-800 BC. Whitman and several other researchers hold that Yayoi wet-rice farmers brought Japonic to the islands between 700 and 300 BC. The earliest sites are Itazuke or Nabata in northern Kyushu, on the coast where Japan lies closest to Korea. Contact was not new, but now it brought farmers, rice and millet, stone harvesting knives like those of the peninsula, and ditched villages.""",
        date=when(-700, end=(-300,)), camera={"center": [130.3, 34.3], "zoom": 6.0},
        entities=[ent(*MUMUN, role="source of the farming package"), ent(*JOMON, role="host population")])
    st.state("route", active=True, line=chain(LEG1))
    st.state("kyushu-north", active=True, area=hull(FUKUOKA, YOSHINOGARI, km=25))
    st.put("farmers", at=list(FUKUOKA), move="migrate", via=LEG1[1:-1]); conj(st)

    st.step("kyushu", "The conventional start, 300 BC", "about 300 BC",
        """The period named Yayoi is usually dated from about 300 BC, and its earliest sites lie in northern Kyushu, though that is still debated. This was a time of mixing between incomers and the local Jomon population. Yayoi pots were simply decorated, unlike the intricate Jomon wares, but were built with the same coiling technique, and people still lived in the same kind of pit or circular dwelling. Researchers who compared Yayoi remains in Fukuoka and Yamaguchi with finds from Jiangsu in China also saw likenesses, so a second source is argued.""",
        date=when(-300), camera={"center": [131.0, 34.0], "zoom": 6.2},
        entities=[ent("Yoshinogari site", "Q1049645", role="moated settlement"), ent(*JOMON, role="mixed with the newcomers")])
    st.state("route", line=chain(LEG1, LEG2))
    st.state("kyushu-north", area=hull(FUKUOKA, YOSHINOGARI, (130.9, 33.6), km=45))
    st.state("yoshinogari", active=True)
    st.put("farmers", at=list(YOSHINOGARI), move="migrate"); conj(st)

    st.step("west-honshu", "Into western Honshu", "300-200 BC",
        """Yayoi culture quickly spread to the main island of Honshu, mixing with native Jomon culture. Yayoi remains have been found in Yamaguchi, at the western tip of Honshu facing Kyushu. The path along the Inland Sea coast toward Hiroshima and Okayama is a reconstruction, and its pace is a simplified reading, not a dated sequence: where and when each valley took up paddies is a matter for excavation.""",
        date=when(-300, end=(-200,)), camera={"center": [132.0, 34.2], "zoom": 5.8},
        entities=[ent(*JOMON, role="mixed with the newcomers")])
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.state("spread1", active=True, area=hull(FUKUOKA, YAMAGUCHI, HIROSHIMA, YOSHINOGARI, km=45))
    st.put("farmers", at=list(HIROSHIMA), move="migrate", via=LEG3[1:-1], start=list(YOSHINOGARI)); conj(st)

    st.step("shikoku", "Across the Inland Sea", "about 200 BC",
        """Across the Inland Sea, Yayoi farming reached Shikoku, which with the Kansai, or Kinki, came to show more pronounced Yayoi traits than Kyushu or the Tohoku. Along the Inland Sea coast stone arrowheads are often found among grave goods, one sign of the frequent conflicts between settlements in this period. When farming reached each shore is not dated.""",
        date=when(-200), camera={"center": [133.2, 34.3], "zoom": 6.0},
        entities=[ent(*WA, role="the later name for the islands' people")])
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.state("spread1", area=hull(FUKUOKA, YAMAGUCHI, OKAYAMA, SHIKOKU, km=60))
    st.put("farmers", at=list(OKAYAMA), move="migrate", via=[(133.0, 34.5)]); conj(st)

    st.step("kinki", "Toward the Nara basin", "200-100 BC",
        """Yayoi culture took hold in the Kinki lowlands around the Nara basin, where Makimuku and the great burial mounds of a later age would stand; the path east from Okayama and its date are a reconstruction. As the population grew, society became stratified and complex, with permanent farming villages, weaving and specialist craftsmen who made bronze bells, mirrors and weapons. Many settlements were moated or built on hilltops, and stone and metal weapons and defended villages, found particularly from the eastern Inland Sea to the Kinki, point to fighting.""",
        date=when(-200, end=(-100,)), camera={"center": [134.3, 34.6], "zoom": 6.3},
        entities=[ent("Makimuku ruins", "Q11608507", role="later centre")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4))
    st.state("spread1", area=hull(FUKUOKA, YAMAGUCHI, OKAYAMA, NARA, SHIKOKU, km=60))
    st.put("farmers", at=list(NARA), move="migrate", via=LEG4[1:-1]); conj(st)

    st.step("east", "Tokai, Hokuriku and the Kanto", "100 BC - AD 100",
        """Yayoi culture also took hold east of the Kinki. Its pottery was first found in the nineteenth century in the Yayoi district of Tokyo, which gave the period its name. In the latter half of the late Yayoi, around the first century AD, large regional powers emerged throughout western Japan, including the Tokai and Hokuriku regions. The paths east through Ise Bay to the Tokyo area and north to Hokuriku on the Sea of Japan are reconstructions.""",
        date=when(-100, end=(100,)), camera={"center": [137.0, 35.5], "zoom": 5.4},
        entities=[ent("Tokyo", "Q1490", role="where Yayoi pottery was named")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5))
    st.state("route-n", active=True, line=chain(LEG6))
    st.state("spread1", area=hull(FUKUOKA, YAMAGUCHI, OKAYAMA, NARA, SHIKOKU, NAGOYA, KANAZAWA, km=70))
    st.state("tokyo", active=True)
    st.put("farmers", at=list(TOKYO), move="migrate", via=LEG5[1:-1], start=list(NARA)); conj(st)

    st.step("iron", "Iron and war", "about AD 1-100",
        """By the first century AD Yayoi people used iron farm tools and weapons. Many excavated settlements were moated or on hilltops, and headless skeletons from Yoshinogari are read as signs of frequent fighting among small statelets. Early Chinese historians described Wa as a land of hundreds of scattered communities, not the unified land with a 700-year tradition that the eighth-century Nihon Shoki laid out. At Yoshinogari, in Saga, a double moat was built in the late Yayoi; the outer one, about 2.5 kilometres long, enclosed some 40 hectares.""",
        date=when(1, end=(100,)), camera={"center": [131.0, 34.0], "zoom": 5.4},
        entities=[ent("Yoshinogari site", "Q1049645", role="moated settlement")])
    st.state("yoshinogari", state="held")
    st.state("kyushu-north", area=hull(FUKUOKA, YOSHINOGARI, (130.9, 33.6), km=45))

    st.step("seal", "A golden seal for Na, AD 57", "AD 57",
        """In AD 57 the Na state of Wo, in northern Kyushu, received a golden seal from Emperor Guangwu of the Later Han, as the Book of the Later Han, compiled by Fan Ye in the fifth century, records. The seal itself turned up in northern Kyushu in the eighteenth century. The earliest written records about the people of Japan come from Chinese sources of this period.""",
        date=when(57), camera={"center": [131.0, 34.0], "zoom": 5.4},
        entities=[ent("Nakoku", "Q600473", role="received the seal"), ent(*HAN, role="sent the seal", show=True),
                  ent("Emperor Guangwu of Han", "Q7268", role="emperor")])
    st.state("na", active=True)

    st.step("war", "A civil war in Wa", "about 147-189",
        """Chinese histories, the only written record of it, describe years of warfare among the communities of Wa in the later second century. They place it in the reigns of Huandi (147-168) and Lingdi (168-189) or speak of seventy or eighty years of disturbances; the Book of Liang names great disturbances between 178 and 183. All agree it ended in the 180s. After it the people of Wa chose Himiko, a spiritual leader, as their ruler. The war is thought to have centred on Yamatai, whose location is unknown.""",
        date=when(147, end=(189,)), camera={"center": [133.0, 34.5], "zoom": 5.0},
        entities=[ent("Civil War of Wa", "Q5124705", role="the conflict"), ent(*WA, role="the warring communities", show=True)])

    st.step("himiko", "Himiko and Yamatai", "about AD 240-250",
        """The Wei zhi, part of the Records of the Three Kingdoms by Chen Shou, first names Queen Himiko of Yamatai. Her younger brother helped her govern. When Wei envoys asked about their origins, the people of Wa claimed descent from Taibo of Wu, in the Yangtze delta. Yamatai's place is still argued: Yoshinogari in Saga and Makimuku in Nara are the two candidates, and recent work at Makimuku favours the Nara basin.""",
        date=when(240, end=(250,)), camera={"center": [133.0, 34.3], "zoom": 5.2},
        entities=[ent("Himiko", "Q234451", role="queen of Wa"), ent("Cao Wei", "Q320930", role="sent envoys", show=True),
                  ent("Makimuku ruins", "Q11608507", role="candidate for Yamatai"), ent("Yoshinogari site", "Q1049645", role="other candidate")])
    st.state("makimuku", active=True, state="contested")
    st.state("yoshinogari", state="contested")

    st.step("kofun", "Toward the Kofun period", "about AD 250-300",
        """Around the middle of the third century the Yayoi period gives way to the Kofun, the age of keyhole-shaped burial mounds, though scholars still dispute exactly when the Kofun period begins. Hashihaka Kofun at Makimuku is by some taken as Himiko's tomb, and its tie to the later Yamato polity is also debated. By now Yayoi culture, with rice farming and bronze and iron, reached from northern Kyushu to the Tokyo area, and, most linguists and archaeologists agree, Japonic speech had spread through the archipelago.""",
        date=when(250, end=(300,)), camera={"center": [135.0, 34.8], "zoom": 5.4},
        entities=[ent("Wakoku", "Q10888424", role="the Wa polity", show=True), ent("Hashihaka Kofun", "Q11603420", role="possible tomb")])

    features = [
        city("busan", BUSAN, "Southern Korean coast", name="Busan", kind="port"),
        city("tokyo", TOKYO, "Tokyo", name="Tokyo", qid="Q1490", kind="city"),
        site("yoshinogari", YOSHINOGARI, "Yoshinogari", "Yoshinogari site", "Q1049645"),
        site("makimuku", NARA, "Makimuku", "Makimuku ruins", "Q11608507"),
        site("na", (130.4, 33.6), "Na (Nakoku), approx.", "Nakoku", "Q600473"),
        march("route", "Yayoi spread, main line", chain(LEG1, LEG2, LEG3, LEG4, LEG5), route_kind="migration"),
        march("route-n", "Branch to Hokuriku", chain(LEG6), route_kind="migration"),
        region("kyushu-north", "spread", "Northern Kyushu farming core", hull(FUKUOKA, YOSHINOGARI, km=25), side="y"),
        region("spread1", "spread", "Area of rice farming", hull(FUKUOKA, YAMAGUCHI, km=40), side="y"),
    ]
    return st.doc(
        schema=3, slug="yayoi-period", kind="migration",
        entity={"name": "Yayoi period", "wikidata": "Q207858"},
        title="Yayoi rice farmers spreading across Japan, c. 1000 BC - AD 300", date_label="c. 1000 BC - AD 300", year=-1000,
        period={"start": {"year": -1000}, "end": {"year": 300}},
        camera={"center": [132.0, 34.5], "zoom": 5.0},
        intro="""The Yayoi period is the span in which the Japanese archipelago passed from the hunting and gathering of the Jomon age to wet-rice farming. It is generally dated about 300 BC to AD 300, though contested radiocarbon dates would push the start back by up to 500 years. The first sites lie on the north coast of Kyushu, closest to Korea, and the culture then spread across Honshu and to Shikoku, mixing with local Jomon people. Its origin is still debated: many finds tie it to southern Korea, others to the Chinese coast, and some scholars put the period's population boom down mainly to farming on the islands rather than to migration alone. This story follows the movement from southern Korea to Kyushu and then east to the Kanto, and ends with the Chinese records of the Wa and the rise of the Kofun age.""",
        outcome="By about AD 300 Yayoi culture, with rice farming and bronze and iron, reached from northern Kyushu to the Tokyo area, Japonic speech had spread through the archipelago in the view of most linguists and archaeologists, and the Kofun age had begun.",
        uncertainty="""Every route, area and unit position is reconstructed: the crossing from Korea, the Inland Sea and Kinki spread, and the branches to Tokai, Kanto and Hokuriku. The start in northern Kyushu, a later spread to the south and east, and regional powers in Tokai and Hokuriku around the first century AD are attested; the order and the dates given for each region are a simplified reconstruction. Town points stand in for named regions. The origin is argued (Korea, Jiangsu, or growth at home), the start is dated 300 BC or up to 1000-800 BC, and Yamatai is placed at Yoshinogari or Makimuku. The civil war is put in the reigns of Huandi (147-168) and Lingdi (168-189) or given seventy or eighty years, and its length is quoted as anything from 5 to 80 years. Peace returned around 180 under Himiko in one account, while the historian Christopher Harding estimates that she came to power around 190. Himiko's younger brother is described both as in charge of affairs of state, including relations with Wei, and as her assistant; the historian Akiko Yoshie argues against treating Himiko as a figurehead and stresses her own diplomacy with Wei.""",
        legend=[{"swatch": "#b45309", "label": "Spread route (reconstructed)", "style": "line"},
                {"swatch": "#d97706", "label": "Area of rice farming (reconstructed)", "style": "fill"}],
        sources=[{"title": "Yayoi period - Wikipedia", "url": "https://en.wikipedia.org/wiki/Yayoi_period", "kind": "web"},
                 {"title": "Mumun pottery period - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mumun_pottery_period", "kind": "web"},
                 {"title": "Civil War of Wa - Wikipedia", "url": "https://en.wikipedia.org/wiki/Civil_War_of_Wa", "kind": "web"},
                 {"title": "Himiko - Wikipedia", "url": "https://en.wikipedia.org/wiki/Himiko", "kind": "web"},
                 {"title": "Yoshinogari site - Wikipedia", "url": "https://en.wikipedia.org/wiki/Yoshinogari_site", "kind": "web"},
                 {"title": "Nakoku - Wikipedia", "url": "https://en.wikipedia.org/wiki/Nakoku", "kind": "web"}],
        sides=[{"id": "y", "name": "Yayoi farmers", "color": "#b45309"}],
        units=[{"id": "farmers", "side": "y", "kind": "group", "label": "Yayoi farmers"}],
        features=features,
    )
