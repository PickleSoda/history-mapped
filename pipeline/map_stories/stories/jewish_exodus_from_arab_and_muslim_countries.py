"""Jewish exodus from Arab and Muslim countries, 1948-1972 (to 2000) — map story builder (schema 3, migration).
Sources: Wikipedia 'Jewish exodus from the Muslim world' (Q276172), read through brief and research.
Anchors: city points from OSM/Wikidata via `places`. Reconstructed: every migration line (the sources give
origins, destinations and head-counts, not paths), the placement of the groups. Trans-Pacific legs: none needed.
Not shown: Syria, Lebanon, Iran-to-Israel paths and the Americas, for which the article gives no routes."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain

CASA = (-7.62, 33.59)
OUJDA = (-1.93, 34.68)
TRIPOLI = (13.178, 32.897)
BAGHDAD = (44.387, 33.306)
CAIRO = (31.236, 30.044)
ALEX = (29.895, 31.199)
ADEN = (45.0285, 12.7896)
SANAA = (44.2, 15.35)
HAIFA = (34.998, 32.819)
LOD = (34.881, 32.003)
MARSEILLE = (5.378, 43.296)
ROME = (12.483, 41.893)
TUNIS = (10.186, 36.800)
ALGIERS = (3.059, 36.773)
TEHRAN = (51.39, 35.689)
BASRA = (47.809, 30.495)

L_LIBYA1 = [TRIPOLI, (20.0, 33.5), (28.0, 33.8), (34.2, 32.9), HAIFA]
L_YEMEN_A = [SANAA, (44.0, 14.2), ADEN]
L_YEMEN_B = [ADEN, (43.0, 15.5), (38.0, 22.0), (35.0, 27.0), (34.75, 28.7), (34.93, 29.45), LOD]
L_IRAQ = [BAGHDAD, (40.0, 33.4), (37.0, 32.6), LOD]
L_EGYPT = [ALEX, (26.0, 34.0), (19.0, 35.2), (12.0, 37.2), (8.0, 38.2), (6.0, 40.5), MARSEILLE]
L_MOR = [CASA, (-9.0, 35.9), (-5.6, 35.93), (0.0, 37.0), (5.0, 37.8), (8.0, 38.2), (12.0, 37.2), (19.0, 35.2),
         (26.0, 34.0), (34.2, 32.9), HAIFA]
L_ALG = [ALGIERS, (3.5, 38.5), (5.0, 41.0), MARSEILLE]
L_LIBYA2 = [TRIPOLI, (11.3, 37.6), (11.8, 39.0), (12.1, 41.4), ROME]
L_IRAQ2 = [BAGHDAD, (45.5, 34.0), (48.0, 34.5), TEHRAN]

IRAQ = ("Kingdom of Iraq", "Q149805")
EGYPT = ("Kingdom of Egypt", "Q124943")
YEMEN = ("Kingdom of Yemen", "Q580188")
MOROCCO = ("French protectorate in Morocco", "Q907234")
ISRAEL = ("Israel", "Q801")
ADENC = ("Colony of Aden", "Q49910")
MOROCCO_K = ("Morocco", "Q1028")
EGYPT_R = ("Republic of Egypt", "Q3087763")


def build() -> dict:
    st = Story()

    st.step("home", "Communities in 1948", "May 1948", """About 800,000 Jews lived in the lands that are now the Arab world: just under two thirds in French- and Italian-ruled North Africa, 15 to 20 percent in Iraq, about 10 percent in Egypt and about 7 percent in Aden and Yemen. A further 200,000 lived in Iran and Turkey. Few had emigrated under the British Mandate for Palestine; before 1948 the only substantial emigration to the Land of Israel came from Yemen and Syria. Zionist emissaries had worked in Iraq and Libya since the early 1940s, and after Israel's founding organisations such as Mossad LeAliyah Bet, the Jewish Agency and the Hebrew Immigrant Aid Society organised large-scale emigration. Reasons for leaving ranged from Zionism, economic prospects and security to antisemitic violence, political instability, poverty and expulsion. This story follows six communities from their homes to their destinations.""",
            date=when(1948, 5), camera={"center": [27.0, 29.0], "zoom": 2.9},
            entities=[ent(*ISRAEL, role="destination of most emigrants", show=True), ent(*IRAQ, show=True),
                      ent(*EGYPT, show=True), ent(*YEMEN, show=True), ent(*MOROCCO, show=True)])
    for fid in ("casa", "tripoli", "baghdad", "alex", "sanaa", "algiers", "israel"):
        st.state(fid, active=True)
    st.put("gmor", start=list(CASA), at=list(CASA))
    st.put("glib", start=list(TRIPOLI), at=list(TRIPOLI))
    st.put("giraq", start=list(BAGHDAD), at=list(BAGHDAD))
    st.put("gegy", start=list(ALEX), at=list(ALEX))
    st.put("gyem", start=list(SANAA), at=list(SANAA))
    st.put("galg", start=list(ALGIERS), at=list(ALGIERS))

    st.step("libya", "Libya and Morocco: first departures", "1948 to 1951", """In Libya more than 140 Jews were killed in the Tripoli pogrom of November 1945, and the pogroms continued in June 1948, when 15 Jews were killed and 280 Jewish homes destroyed. About 38,000 Jews lived in Libya in 1948. Emigration to Israel began in 1949, after the Jewish Agency opened an office in Tripoli, and between Israel's founding and Libyan independence in December 1951 over 30,000 Libyan Jews left for Israel. Morocco saw riots at Oujda and Djerada in June 1948 that killed 44 Jews, and 18,000 Moroccan Jews left for Israel in 1948 and 1949 before the flow slowed to a few thousand a year.""",
            date=when(1948, 6, end=(1951, 12)),
            entities=[ent(*MOROCCO, show=True), ent(*ISRAEL, show=True)])
    st.state("rlibya", active=True, line=chain(L_LIBYA1))
    st.state("oujda", active=True, state="contested")
    st.put("glib", at=list(HAIFA), move="sail", via=L_LIBYA1[1:-1]); conj(st)

    st.step("yemen", "Operation Magic Carpet from Yemen", "December 1948 to September 1950", """In 1948 the new Imam Ahmad unexpectedly let his Jewish subjects leave, and tens of thousands poured into Aden, then a British colony. About 63,000 Jews lived in Yemen and Aden that year, and rioters had killed at least 80 Jews in Aden in 1947. Israel's Operation Magic Carpet airlifted them from Aden, the planes crossing Yemen but skirting Saudi Arabia, Egypt and Transjordan; around 44,000 Jews were brought from Yemen to Israel in 1949 and 1950. Emigration continued until the civil war of 1962, and a small community remained until 1976.""",
            date=when(1948, 12, end=(1950, 9)),
            entities=[ent("Operation Magic Carpet", "Q113016", role="airlift", show=False), ent(*YEMEN, show=True),
                      ent(*ADENC, show=True), ent(*ISRAEL, show=True)])
    st.state("ryemen", active=True, line=chain(L_YEMEN_A, L_YEMEN_B))
    st.state("aden", active=True)
    st.hide("glib")
    st.put("gyem", at=list(LOD), move="migrate", via=L_YEMEN_A[1:] + L_YEMEN_B[1:-1]); conj(st)

    st.step("iraq", "Iraq: Operation Ezra and Nehemiah", "March 1950 to 1952", """In March 1950 Iraq passed a one-year law letting Jews leave if they gave up citizenship. Israel delayed their transport, and by September 1950 only 10,000 of 70,000 registrants had gone. After a bombing campaign against Baghdad's Jews, whose authors scholars still dispute, all but a few thousand of the remaining Jews registered. In March 1951 a new law blocked the assets of Jews who had given up their citizenship. Israeli airlifts under Operation Ezra and Nehemiah carried most of the roughly 120,000 who left, from about 150,000 in 1948.""",
            date=when(1950, 3, end=(1952, 12)),
            entities=[ent("Operation Ezra and Nehemiah", "Q2915021", role="airlift", show=False),
                      ent(*IRAQ, show=True), ent(*ISRAEL, show=True)])
    st.state("riraq", active=True, line=chain(L_IRAQ))
    st.hide("gyem")
    st.put("giraq", at=list(LOD), move="migrate", via=L_IRAQ[1:-1]); conj(st)

    st.step("cadima", "Morocco and Algeria in the 1950s", "1951 to 1955", """From 1949 Moroccan emigration to Israel was organised through Cadima. Zionist organisations encouraged it especially in the poorer south, seeing Moroccan Jews, among them those of the Berber villages, as valuable settlers. Anti-Jewish violence continued: four Jews died at Oujda in August 1953 and six Jewish merchants from Marrakesh at Petitjean in 1954, though French officials later said Moroccan Jews had suffered fewer troubles than the wider European population. Algeria produced few emigrants to Israel: only 580 in 1954 and 1955. In both countries there was no mass expulsion or confiscation, and Zionist agents worked with relative freedom.""",
            date=when(1951, 6, end=(1955, 12)),
            entities=[ent(*MOROCCO, show=True), ent(*ISRAEL, show=True)])
    st.hide("giraq")

    st.step("yachin", "Morocco: independence and Operation Yachin", "1956 to 1964", """After independence in 1956 a new wave of Moroccan Jews left for South America, Israel, France and Spain. Zionist organisations administered emigration through the Framework from 1956 to 1964. Emigration to Israel was banned by law from 1956 to 1961; clandestine emigration continued, and a further 18,000 left. After the Egoz, a Mossad-leased ship carrying clandestine emigrants, sank in January 1961, the king allowed Jewish emigration, and over the next three years more than 70,000 left, mainly through Operation Yachin, fronted by the Hebrew Immigrant Aid Society, which financed about $50 million of its costs. By 1963 Interior Minister Oufkir and Mossad chief Meir Amit had agreed that Israel would train Moroccan security services and give some covert military aid in return for intelligence on Arab affairs and continued Jewish emigration. Of 250,000 to 265,000 Jews in 1948, only about 50,000 remained by 1967.""",
            date=when(1956, 3, end=(1964, 12)),
            entities=[ent(*MOROCCO_K, show=True), ent(*ISRAEL, show=True)])
    st.state("rmor", active=True, line=chain(L_MOR))
    st.put("gmor", at=list(HAIFA), move="sail", via=L_MOR[1:-1]); conj(st)

    st.step("suez", "Egypt after Suez", "October 1956 to 1957", """When the Suez Crisis broke out in October 1956, Nasser's government introduced sweeping regulations, primarily directed against Jews; similar measures were enacted against British and French nationals in retaliation for the invasion. About 1,000 Jews were arrested and 500 Jewish businesses seized; thousands were ordered to leave with one suitcase and a small sum of cash and forced to sign declarations "donating" their property to the state. Some 25,000 Jews, almost half the community, left, mainly for Europe, the United States, South America and Israel. By 1957 about 15,000 remained.""",
            date=when(1956, 10, end=(1957, 12)),
            entities=[ent("Suez Crisis", "Q49101", role="trigger", show=False), ent(*EGYPT_R, show=False)])
    st.hide("gmor")
    st.state("regypt", active=True, line=chain(L_EGYPT))
    st.state("cairo", active=True)
    st.put("gegy", at=list(MARSEILLE), move="sail", via=L_EGYPT[1:-1]); conj(st)

    st.step("algeria", "Algeria: the 1962 departure", "Late 1961 to summer 1962", """As the Algerian Revolution intensified from the late 1950s, most of Algeria's 140,000 Jews, who lived mainly in Algiers, Blida, Constantine and Oran, began to leave. Between late 1961 and late summer 1962, 130,000 left for France and about 10,000 for Israel. As French citizens they "returned" to France rather than arriving as refugees. Migration from North Africa rejuvenated the French Jewish community, about half of whose members now have North African roots. The Great Synagogue of Algiers was abandoned after 1994.""",
            date=when(1961, 10, end=(1962, 9)),
            entities=[ent(*ISRAEL, show=True)])
    st.state("ralg", active=True, line=chain(L_ALG))
    st.hide("gegy")
    st.put("galg", at=list(MARSEILLE), move="sail", via=L_ALG[1:-1]); conj(st)

    st.step("sixday", "The Six-Day War and its aftermath", "June 1967", """The war of June 1967 brought fresh riots. In Libya riots killed 18 Jews; according to David Harris of the Jewish advocacy organisation AJC, the government urged the Jews to leave temporarily, and over 4,000 were evacuated to Italy by airlift and ship. Of these, 1,300 went on to Israel, 2,200 stayed in Italy and most of the rest went to the United States. By September only 100 Jews remained in Libya. In Egypt most Jewish men without foreign passports were detained, and the community fell to 2,500. Morocco's Jews fell from 50,000 to about 25,000 by the early 1970s, mostly to France, Belgium, Spain and Canada.""",
            date=when(1967, 6, end=(1967, 9)),
            entities=[ent("Six-Day War", "Q49077", role="trigger", show=False), ent(*ISRAEL, show=True)])
    st.state("rlibya2", active=True, line=chain(L_LIBYA2))
    st.hide("galg")
    st.put("glib2", start=list(TRIPOLI), at=list(ROME), move="sail", via=L_LIBYA2[1:-1]); conj(st)
    st.state("rome", active=True)

    st.step("iraq68", "Iraq: trials and flight", "1968 to early 1970s", """After the Ba'ath came to power in 1963 and especially after 1967, Iraq's few remaining Jews had property expropriated and bank accounts frozen and were placed under house arrest. In 1968 scores were imprisoned on charges of spying for Israel, and in 1969 about 50 were executed after show trials, including a public hanging of 14 men, nine of them Jews. Some crossed the border into Iran, from where they went on to Israel or Britain. In the early 1970s the government allowed emigration and most of the remainder left.""",
            date=when(1968, 1, end=(1972, 12)),
            entities=[ent(*ISRAEL, show=True)])
    st.state("riraq2", active=True, line=chain(L_IRAQ2))
    st.state("tehran", active=True)
    st.hide("glib2")
    st.put("giraq2", start=list(BAGHDAD), at=list(TEHRAN), move="migrate", via=L_IRAQ2[1:-1]); conj(st)

    st.step("iran", "The last exodus: Iran, 1979", "1979 to 1980", """The movement's final large departure came from Iran in 1979 and 1980, shortly after the Islamic Revolution; about 80,000 Jews lived there in 1979. Fear of religious persecution, economic hardship, insecurity and later the Iran–Iraq War drove emigration, and in the years that followed it cut the community to fewer than 20,000; the largest number went to the United States, others to Israel and Europe. Elsewhere the old communities dwindled: only 16 Jews were left in Libya by 1977.""",
            date=when(1979, 2, end=(1980, 12)), camera={"center": [40.0, 33.0], "zoom": 4.2},
            entities=[ent("Iranian Revolution", "Q126065", role="trigger", show=False)])
    st.hide("giraq2")
    st.state("tehran", active=True, state="contested")

    st.step("tally", "Where they went, to 2000", "1980 to 2000", """About 900,000 Jews left Muslim-majority countries, and about 650,000 settled in Israel. There hundreds of thousands were first housed in immigrant camps, later turned into ma'abarot, transit camps whose tin dwellings held up to 220,000 people and which lasted until 1963. France took around 235,000 North African Jews between 1956 and 1967; the rest went to other European countries and the Americas. By the early 2000s an estimated 5,230 Jews remained in Morocco, about 35 in Baghdad and none in Libya. The descendants of Jews who came to Israel from other Middle Eastern lands, Mizrahi and Sephardic Jews, now make up more than half of all Israelis.""",
            date=when(1980, 6, end=(2000, 12)), camera={"center": [27.0, 29.0], "zoom": 2.9},
            entities=[ent(*ISRAEL, show=True)])

    features = [
        city("casa", CASA, "Casablanca", name="Casablanca", kind="city"),
        city("oujda", OUJDA, "Oujda", name="Oujda", kind="town"),
        city("tripoli", TRIPOLI, "Tripoli", name="Tripoli", kind="city"),
        city("baghdad", BAGHDAD, "Baghdad", name="Baghdad", kind="city"),
        city("cairo", CAIRO, "Cairo", name="Cairo", kind="city"),
        city("alex", ALEX, "Alexandria", name="Alexandria", kind="port"),
        city("aden", ADEN, "Aden", name="Aden", qid="Q131694", kind="port"),
        city("sanaa", SANAA, "Sanaa", name="Sanaa", kind="city"),
        city("algiers", ALGIERS, "Algiers", name="Algiers", qid="Q3561", kind="port"),
        city("israel", LOD, "Lod airport and Haifa port, Israel", name="Israel", kind="city"),
        city("rome", ROME, "Rome", name="Rome", kind="city"),
        city("tehran", TEHRAN, "Tehran", name="Tehran", kind="city"),
        march("rlibya", "Libya to Haifa, 1948-51", sea_chain(L_LIBYA1), route_kind="migration"),
        march("ryemen", "Yemen to Aden to Israel, 1949-50", chain(L_YEMEN_A, L_YEMEN_B), route_kind="migration"),
        march("riraq", "Iraq to Israel, 1950-52", chain(L_IRAQ), route_kind="migration"),
        march("regypt", "Egypt to Europe, 1956-57", sea_chain(L_EGYPT), route_kind="migration"),
        march("rmor", "Morocco to Israel, 1956-64", sea_chain(L_MOR), route_kind="migration"),
        march("ralg", "Algeria to France, 1961-62", sea_chain(L_ALG), route_kind="migration"),
        march("rlibya2", "Libya to Italy, 1967", sea_chain(L_LIBYA2), route_kind="migration"),
        march("riraq2", "Iraq to Iran, 1968-72", chain(L_IRAQ2), route_kind="migration"),
    ]
    return st.doc(
        schema=3, slug="jewish-exodus-from-arab-and-muslim-countries", kind="migration",
        entity={"name": "Jewish exodus from the Muslim world", "wikidata": "Q276172"},
        title="Jewish exodus from Arab and Muslim countries, 1948-1972", date_label="1948-1972", year=1948,
        period={"start": {"year": 1948, "month": 5}, "end": {"year": 2000, "month": 12}},
        camera={"center": [27.0, 29.0], "zoom": 2.9},
        intro="""About 900,000 Jews migrated, fled or were expelled from Muslim-majority countries in Africa and Asia in the 20th century, mostly between the founding of Israel in 1948 and the early 1970s, with a final exodus from Iran after the revolution of 1979. The causes differed place by place: organised Zionist and Israeli emigration schemes, state decrees, riots, war, poverty and political instability. About 650,000 settled in Israel and about 235,000 in France. This story follows Libya, Yemen, Iraq, Egypt, Morocco and Algeria, with the 1967 war and the aftermath, and ends by 2000. The routes are reconstructions drawn between named cities, and the Jewish communities of Syria, Lebanon, Tunisia and Iran appear only in passing.""",
        outcome="About 900,000 Jews left Muslim-majority countries, most of them between 1948 and the early 1970s; about 650,000 settled in Israel and 235,000 in France. Of the roughly 800,000 Jews who lived in the Arab world in 1948, fewer than 8,600 remain today.",
        uncertainty="Lines and group positions are reconstructed from origins, destinations and head-counts. Marseille stands for France or Europe, Rome for Italy and Tehran for Iran; the Moroccan line ends in Israel, where most Moroccan Jews went. Figures differ: about 800,000 Jews in the Arab world in 1948, or 758,000 to 881,000; about 650,000 of 900,000 settled in Israel, or 600,000 by 1972 with 300,000 going to France, the United States and Canada; Operation Magic Carpet brought around 44,000 Jews from Yemen in 1949 and 1950, or about 49,000 Yemenite Jews from 16 December 1948 to 24 September 1950; about 120,000 Jews left Iraq, or 120,000 to 130,000 were airlifted, first via Cyprus, later directly; Algeria had about 140,000 Jews, or 130,000 in the 1960 census; some 25,000 left Egypt after Suez, or 14,000 between November 1956 and March 1957; about 31,000 left Iran after 1979, yet 36,000 are counted as going to the United States, 20,000 to Israel and 5,000 to Europe. Scholars dispute who planted the Baghdad bombs of 1950 to 1951 (the historian Esther Meir-Glitzenstein argues they were not the main motive for leaving) and whether the Farhud of 1941 or the years 1948 to 1951 were the turning point for Iraq's Jews. Those who compare the exodus with the 1948 Palestinian expulsion and flight stress push factors and call those who left refugees; those who reject the comparison stress pull factors and call them willing emigrants. Syria, Lebanon, Tunisia and the Americas are not followed.",
        legend=[{"swatch": "#b45309", "label": "Migration route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Community group", "style": "dot"}],
        sources=[{"title": "Jewish exodus from the Muslim world — Wikipedia", "url": "https://en.wikipedia.org/wiki/Jewish_exodus_from_the_Muslim_world", "kind": "web"}],
        sides=[{"id": "j", "name": "Jewish communities", "color": "#1d4ed8"}],
        units=[{"id": u, "side": "j", "kind": "group", "label": l} for u, l in [
            ("gmor", "Moroccan Jews"), ("glib", "Libyan Jews"), ("giraq", "Iraqi Jews"), ("gegy", "Egyptian Jews"),
            ("gyem", "Yemeni Jews"), ("galg", "Algerian Jews"), ("glib2", "Libyan Jews, 1967"), ("giraq2", "Iraqi Jews, 1968-72")]],
        features=features,
    )
