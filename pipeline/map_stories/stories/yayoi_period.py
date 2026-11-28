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
        """Before the first paddy reached Japan, wet-rice farming had taken hold on the southern Korean coast during the Mumun pottery period. Fishing communities there and on the northern Kyushu shore had traded fishhooks and obsidian since Jomon times. Some scholars hold that the farmers who later crossed spoke a Japonic language already present on the peninsula. The story starts here, with a group on the Korean side of the strait.""",
        date=when(-1000), camera={"center": [130.5, 34.3], "zoom": 5.6},
        entities=[ent(*MUMUN, role="farming background"), ent(*JOMON, role="hunter-gatherers of the islands")])
    st.put("farmers", start=list(BUSAN), at=list(BUSAN), move="migrate")
    st.state("busan", active=True)

    st.step("crossing", "Across the strait to Kyushu", "800-300 BC",
        """Radiocarbon dates on pottery residues, still hotly disputed, would put the first rice in northern Kyushu as early as 1000-800 BC. Linguists who favour a Japonic migration place the crossing between 700 and 300 BC. The old view puts the start at the Itazuke and Nabata sites on the north coast, where Japan lies closest to Korea. Contact was not new, but now it brought farmers, rice and millet, stone harvesting knives like those of the peninsula, and ditched villages.""",
        date=when(-800, end=(-300,)), camera={"center": [130.3, 34.3], "zoom": 6.0},
        entities=[ent(*MUMUN, role="source of the farming package"), ent(*JOMON, role="host population")])
    st.state("route", active=True, line=chain(LEG1))
    st.state("kyushu-north", active=True, area=hull(FUKUOKA, YOSHINOGARI, km=25))
    st.put("farmers", at=list(FUKUOKA), move="migrate", via=LEG1[1:-1]); conj(st)

    st.step("kyushu", "The conventional start, 300 BC", "about 300 BC",
        """The period named Yayoi is usually dated from about 300 BC, and its earliest sites lie in northern Kyushu, though that is still debated. This was a time of mixing between incomers and the local Jomon population. Yayoi pots were plain and coiled, as Jomon pots had been, and people still lived in pit dwellings. Researchers who compared Yayoi remains in Fukuoka and Yamaguchi with finds from Jiangsu in China also saw likenesses, so a second source is argued.""",
        date=when(-300), camera={"center": [131.0, 34.0], "zoom": 6.2},
        entities=[ent("Yoshinogari site", "Q1049645", role="moated settlement"), ent(*JOMON, role="mixed with the newcomers")])
    st.state("route", line=chain(LEG1, LEG2))
    st.state("kyushu-north", area=hull(FUKUOKA, YOSHINOGARI, (130.9, 33.6), km=45))
    st.state("yoshinogari", active=True)
    st.put("farmers", at=list(YOSHINOGARI), move="migrate"); conj(st)

    st.step("west-honshu", "Into western Honshu", "300-200 BC",
        """The sources say only that Yayoi culture quickly spread to the main island of Honshu, mixing with the native Jomon way of life. The western tip of Honshu faces Kyushu across a narrow strait, so the farmers are shown following the Inland Sea coast through Yamaguchi toward Hiroshima and Okayama. Where and when each valley took up paddies is a matter of excavation, and the pace drawn here is a simplified reading, not a dated sequence.""",
        date=when(-300, end=(-200,)), camera={"center": [132.0, 34.2], "zoom": 5.8},
        entities=[ent(*JOMON, role="mixed with the newcomers")])
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.state("spread1", active=True, area=hull(FUKUOKA, YAMAGUCHI, HIROSHIMA, YOSHINOGARI, km=45))
    st.put("farmers", at=list(HIROSHIMA), move="migrate", via=LEG3[1:-1], start=list(YOSHINOGARI)); conj(st)

    st.step("shikoku", "Across the Inland Sea", "about 200 BC",
        """From the Inland Sea shore the new way of farming reached Shikoku and the coast toward Okayama. The Inland Sea region later shows stone arrowheads among grave goods, a sign of the conflict that came with settled, competing villages. The dating of arrival on each island is not given in the sources used here, so this step marks the rough order of the spread and nothing finer.""",
        date=when(-200), camera={"center": [133.2, 34.3], "zoom": 6.0},
        entities=[ent(*WA, role="the later name for the islands' people")])
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.state("spread1", area=hull(FUKUOKA, YAMAGUCHI, OKAYAMA, SHIKOKU, km=60))
    st.put("farmers", at=list(OKAYAMA), move="migrate", via=[(133.0, 34.5)]); conj(st)

    st.step("kinki", "Toward the Nara basin", "200-100 BC",
        """Moving east, the farmers entered the Kinki lowlands around the Nara basin, the area where Makimuku and the great burial mounds of a later age would stand. As the population grew, society became stratified and complex, with permanent farming villages, weaving and specialist craftsmen who made bronze bells, mirrors and weapons. Settlements were ditched or set on hilltops.""",
        date=when(-200, end=(-100,)), camera={"center": [134.3, 34.6], "zoom": 6.3},
        entities=[ent("Makimuku ruins", "Q11608507", role="later centre")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4))
    st.state("spread1", area=hull(FUKUOKA, YAMAGUCHI, OKAYAMA, NARA, SHIKOKU, km=60))
    st.put("farmers", at=list(NARA), move="migrate", via=LEG4[1:-1]); conj(st)

    st.step("east", "Tokai, Hokuriku and the Kanto", "100 BC - AD 100",
        """The route east is drawn through Ise Bay to the Tokyo region, whose Yayoi district gave the period its name when pottery was first found there in the nineteenth century. A branch is drawn to Hokuriku on the Sea of Japan. Large regional powers arose in western Japan, including Tokai and Hokuriku, in the second half of the late Yayoi, around the first century AD. The farming frontier now reached the Kanto plain.""",
        date=when(-100, end=(100,)), camera={"center": [137.0, 35.5], "zoom": 5.4},
        entities=[ent("Tokyo", "Q1490", role="where Yayoi pottery was named")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5))
    st.state("route-n", active=True, line=chain(LEG6))
    st.state("spread1", area=hull(FUKUOKA, YAMAGUCHI, OKAYAMA, NARA, SHIKOKU, NAGOYA, KANAZAWA, km=70))
    st.state("tokyo", active=True)
    st.put("farmers", at=list(TOKYO), move="migrate", via=LEG5[1:-1], start=list(NARA)); conj(st)

    st.step("iron", "Iron and war", "about AD 1-100",
        """By the first century AD Yayoi people used iron farm tools and weapons. Many excavated settlements were moated or on hilltops, and headless skeletons from Yoshinogari are read as signs of frequent fighting among small statelets. The islands were a patchwork of hundreds of communities rather than the unified land the Nihon Shoki later described. Yoshinogari, in Saga, is the best-known excavated example.""",
        date=when(1, end=(100,)), camera={"center": [131.0, 34.0], "zoom": 5.4},
        entities=[ent("Yoshinogari site", "Q1049645", role="moated settlement")])
    st.state("yoshinogari", state="held")
    st.state("kyushu-north", area=hull(FUKUOKA, YOSHINOGARI, (130.9, 33.6), km=45))
    st.put("farmers", at=list(YOSHINOGARI), move="migrate", start=list(TOKYO), via=[(135.0, 34.5), (132.0, 34.2)]); conj(st)

    st.step("seal", "A golden seal for Na, AD 57", "AD 57",
        """In AD 57 the Na state of Wo, in northern Kyushu, received a golden seal from Emperor Guangwu of the Later Han, as the Book of the Later Han, compiled by Fan Ye in the fifth century, records. The seal itself turned up in northern Kyushu in the eighteenth century. These are the first written words about the people of the islands, and they come from a Chinese court.""",
        date=when(57), camera={"center": [130.8, 34.0], "zoom": 5.8},
        entities=[ent("Nakoku", "Q600473", role="received the seal"), ent(*HAN, role="sent the seal", show=True),
                  ent("Emperor Guangwu of Han", "Q7268", role="emperor")])
    st.state("na", active=True)

    st.step("war", "A civil war in Wa", "about 146-189",
        """Chinese sources describe a long civil war among the communities of Wa before the end of the second century. It is dated to about 146-189, with 200 given in one reckoning. Himiko, the story goes, was set on the throne as a spiritual leader to end it. The war's centre and extent are not placed by the sources, so no front is drawn.""",
        date=when(146, end=(189,)), camera={"center": [133.0, 34.5], "zoom": 5.0},
        entities=[ent("Civil War of Wa", "Q5124705", role="the conflict"), ent(*WA, role="the warring communities", show=True)])

    st.step("himiko", "Himiko and Yamatai", "about AD 240-250",
        """The Wei zhi, part of the Records of the Three Kingdoms by Chen Shou, first names Queen Himiko of Yamatai. Her younger brother ran affairs of state and dealt with the Wei court. When Wei envoys asked about their origins, the people of Wa claimed descent from Taibo of Wu, in the Yangtze delta. Yamatai's place is still argued: Yoshinogari in Saga and Makimuku in Nara are the two candidates, and recent work at Makimuku favours the Nara basin.""",
        date=when(240, end=(250,)), camera={"center": [133.0, 34.3], "zoom": 5.2},
        entities=[ent("Himiko", "Q234451", role="queen of Wa"), ent("Cao Wei", "Q320930", role="sent envoys", show=True),
                  ent("Makimuku ruins", "Q11608507", role="candidate for Yamatai"), ent("Yoshinogari site", "Q1049645", role="other candidate")])
    st.state("makimuku", active=True, state="contested")
    st.state("yoshinogari", state="contested")

    st.step("kofun", "Toward the Kofun period", "about AD 250-300",
        """Around the middle of the third century the Yayoi period gives way to the Kofun, the age of keyhole-shaped burial mounds, though scholars still dispute exactly where one ends. Hashihaka Kofun at Makimuku is by some taken as Himiko's tomb, and its tie to the later Yamato polity is also debated. By now rice farming, bronze and iron, and Japonic speech were spread across the islands from Kyushu to the Kanto.""",
        date=when(250, end=(300,)), camera={"center": [135.0, 34.8], "zoom": 5.4},
        entities=[ent("Wakoku", "Q10888424", role="the Wa polity", show=True), ent("Hashihaka Kofun", "Q11603420", role="possible tomb")])
    st.put("farmers", at=list(NARA), start=list(YOSHINOGARI), move="migrate", via=[(132.0, 34.2), (134.0, 34.6)]); conj(st)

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
        intro="""The Yayoi period is the span in which the Japanese archipelago passed from the hunting and gathering of the Jomon age to wet-rice farming. It is generally dated about 300 BC to AD 300, though contested radiocarbon dates would push the start back by up to 500 years. The first sites lie on the north coast of Kyushu, closest to Korea, and the culture then spread across Honshu and to Shikoku, mixing with local Jomon people. Whether it came mainly by migration from the Korean peninsula, by a second link to the Chinese coast, or by local growth in numbers is still debated. This story follows the movement from southern Korea to Kyushu and then east to the Kanto, and ends with the Chinese records of the Wa and the rise of the Kofun age.""",
        outcome="By about AD 300 rice farming, metal, and a Japonic-speaking society reached across Japan from Kyushu to the Kanto, and the Kofun age began.",
        uncertainty="""Every route, area and unit position is reconstructed: the crossing from Korea, the Inland Sea and Kinki spread, and the branches to Tokai, Kanto and Hokuriku. The sources give the order, not dates, for each region, so those dates are rounded guesses. Town points stand in for named regions. The origin is argued (Korea, Jiangsu, or growth at home), the start is dated 300 BC or up to 1000-800 BC, and Yamatai is placed at Yoshinogari or Makimuku. The civil war is dated 146-189 or 200. No trans-Pacific leg is shown.""",
        legend=[{"swatch": "#b45309", "label": "Spread route (reconstructed)", "style": "line"},
                {"swatch": "#d97706", "label": "Area of rice farming (reconstructed)", "style": "fill"}],
        sources=[{"title": "Yayoi period - Wikipedia", "url": "https://en.wikipedia.org/wiki/Yayoi_period", "kind": "web"},
                 {"title": "Mumun pottery period - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mumun_pottery_period", "kind": "web"}],
        sides=[{"id": "y", "name": "Yayoi farmers", "color": "#b45309"}],
        units=[{"id": "farmers", "side": "y", "kind": "group", "label": "Yayoi farmers"}],
        features=features,
    )
