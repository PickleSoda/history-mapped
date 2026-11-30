"""1948 Palestinian expulsion and flight, 1947-1954 - map story builder (schema 3, migration).
Sources: Wikipedia '1948 Palestinian expulsion and flight', read through `brief` and `research`.
Anchors: Deir Yassin, Balad al-Shaykh, Haifa, Tiberias from their P625; other towns from OSM-derived places.
Reconstructed: every flight route (the article names origins and some destinations, not paths) and the hull areas."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

HAIFA = (34.99917, 32.81917)
ACRE = (35.07564, 32.92817)
TIBERIAS = (35.52472, 32.78972)
JAFFA = (34.75099, 32.04434)
LYDDA = (34.88849, 31.9489)
RAMLA = (34.86235, 31.928)
NAZARETH = (35.30485, 32.70663)
TANTURA = (34.92305, 32.60757)
QISARYA = (34.89127, 32.49878)
DEIR_YASSIN = (35.17803, 31.78647)
BALAD = (35.0427, 32.7725)
BEERSHEBA = (34.79252, 31.24574)
GAZA = (34.45814, 31.51287)
RAMALLAH = (35.19242, 31.8978)
NABLUS = (35.25682, 32.22053)
TYRE = (35.1964, 33.27212)
BINT_JBEIL = (35.43279, 33.11954)
SASA = (35.39499, 33.02691)
JERUSALEM = (35.22579, 31.77885)
AMMAN = (35.92396, 31.95157)

HAIFA_SEA = [HAIFA, (34.97, 32.86), ACRE]
LYDDA_MARCH = [LYDDA, (35.00, 31.95), (35.10, 31.93), RAMALLAH]
HIRAM = [SASA, (35.45, 33.05), BINT_JBEIL, (35.30, 33.20), TYRE]
NEGEV = [BEERSHEBA, (34.70, 31.40), GAZA]

BAYT_JIBRIN = (34.8983, 31.6053)
IRAQ_MANSHIYYA = (34.76, 31.62)
# Affected areas kept off the Arab-held towns that took in refugees (Ramallah, Nablus, Jenin,
# Bethlehem, Hebron hills, Gaza) and off Lebanon; Nazareth was not evacuated.
CENTRAL_AREA = merge_rings(hull(DEIR_YASSIN, km=5), hull(TIBERIAS, km=4))
SOUTH_AREA = hull(BEERSHEBA, BAYT_JIBRIN, IRAQ_MANSHIYYA, (34.68, 31.50), km=7)
GALILEE_AREA = hull(SASA, ACRE, TIBERIAS, km=4)
# Early 1948: only Qisarya is placed as evicted; Haifa and Jaffa still took in refugees then.
NORTH_AREA = hull(QISARYA, km=4)
# The towns and villages the jaffa-acre and tantura steps name, not the whole coastal plain
# (a single hull from Jaffa to Acre also shaded Tel Aviv, Netanya and Hadera as emptied).
COAST_AREA = merge_rings(hull(JAFFA, km=4), hull(TANTURA, km=3), hull(ACRE, km=3))

MANDATE = ("Mandatory Palestine", "Q193714")
ISRAEL = ("Israel", "Q801")
LEGION = ("Arab Legion", "Q44202")


def build() -> dict:
    st = Story()
    st.step("civil-war", "The civil war and the first departures", "December 1947 - March 1948",
            """After the UN partition vote, Mandatory Palestine slid into civil war. Benny Morris describes Arab attacks and Jewish defence increasingly punctuated by Jewish reprisals against villages and quarters thought to be the source of attacks; Simha Flapan writes that Irgun and Lehi attacks drew Arab retaliation. On the night of 31 December 1947 the Haganah raided Balad al-Shaykh, near Haifa, in retaliation for the Haifa Oil Refinery massacre, killing between 21 and about 70 villagers by Haganah reports. On 19-20 February 1948 the people of Qisarya were evicted and their houses destroyed, the only authorised expulsion of the period. By the end of March about thirty villages had been emptied and some 100,000 Arabs had fled, many of them better-off urban families; other sources give 30,000.""",
            date=when(1947, 12, end=(1948, 3)), camera={"center": [35.1, 32.3], "zoom": 7.2},
            entities=[ent(*MANDATE, role="British-administered territory", show=True),
                      ent("1947-1948 Civil War in Mandatory Palestine", "Q2379101", role="context"),
                      ent("Balad al-Shaykh massacre", "Q4115104", role="attack of 31 December 1947"),
                      ent("Haganah", "Q252054", role="Zionist paramilitary")])
    st.state("fl-north", active=True, state="disrupted", area=NORTH_AREA)
    st.state("balad", active=True, state="contested")
    st.state("qisarya", active=True, state="destroyed")
    st.note(QISARYA, "Qisarya evicted, 19-20 Feb 1948", "event")

    st.step("deir-yassin", "Deir Yassin and Tiberias", "April 1948",
            """On 9 April 1948 Irgun and Lehi fighters, supported by the Haganah, attacked the village of Deir Yassin near Jerusalem and killed at least 107 villagers, including women and children. Accounts on all sides stress its weight: Meron Benvenisti called it a turning point in the destruction of the Arab landscape, and news and rumours of the massacre spread fear. In the same weeks the Haganah defeated the local militia in Tiberias. By 1 May nearly 175,000 Palestinians, about a quarter, had already left their homes. Combined with the fear Deir Yassin inspired, each of these assaults set off panicked evacuations.""",
            date=when(1948, 4), camera={"center": [35.3, 32.2], "zoom": 7.6},
            entities=[ent("Deir Yassin massacre", "Q1126268", role="9 April 1948"),
                      ent("Irgun", "Q207913", role="attackers"), ent("Lehi", "Q293332", role="attackers"),
                      ent("Tiberias", "Q151920", role="town taken by the Haganah"),
                      ent(*MANDATE, show=True)])
    st.state("deir", active=True, state="destroyed")
    st.state("tiberias", active=True, state="captured", by="zionist")
    st.state("fl-central", active=True, state="disrupted", area=CENTRAL_AREA)

    st.step("haifa", "Haifa, 21-22 April", "21-22 April 1948",
            """After a day and a half of fighting on 21-22 April the Arab population of Haifa left in large numbers. The Haganah mortared the market area and broadcast warnings to evacuate women and children. Benny Morris writes that the offensive, especially the mortaring, precipitated the exodus, with crowds pressing into the port to board boats. Ilan Pappe says the barrage was aimed at civilians to force flight, which Morris denies. Efraim Karsh writes that half the Arab community had left before the battle, 5,000-15,000 left during it and 15,000-25,000 were ordered out by the Arab Higher Committee; Walid Khalidi, citing studies of radio intercepts, says no such order was given. By mid-May about 4,000 Arabs remained, moved to Wadi Nisnas.""",
            date=when(1948, 4, end=(1948, 5)), camera={"center": [35.1, 32.85], "zoom": 9.2},
            entities=[ent("Haifa", "Q41621", role="city"), ent("Haganah", "Q252054", role="attacking force")])
    st.state("haifa", active=True, state="captured", by="zionist")
    st.state("route-haifa", active=True, line=chain(HAIFA_SEA))
    st.put("g-haifa", start=list(HAIFA), at=list(ACRE), move="sail", via=HAIFA_SEA[1:-1])
    conj(st)
    st.note(HAIFA, "About 4,000 Arabs remained by mid-May", "event")

    st.step("jaffa-acre", "Jaffa, the Carmel villages and Acre", "April - May 1948",
            """In late April the Irgun fired mortars at the infrastructure of Jaffa, and, combined with the fear left by Deir Yassin, the bombardment set off a panicked evacuation. From April Israel waged biological warfare, poisoning the water supplies of some villages and causing a typhoid epidemic in Acre in early May; an attempt in Gaza was foiled by the Egyptians in late May. On 9 May a decision was taken to expel or subdue Kafr Saba, al-Tira, Qaqun, Qalansuwa and Tantura; coastal Tantura was then chosen as the point from which to surround the Mount Carmel villages.""",
            date=when(1948, 4, end=(1948, 5)), camera={"center": [35.0, 32.4], "zoom": 8.0},
            entities=[ent("Irgun", "Q207913", role="mortared Jaffa"), ent(*MANDATE, show=True)])
    st.state("jaffa", active=True, state="contested")
    st.state("acre", active=True, state="disrupted")
    st.state("fl-coast", active=True, state="disrupted", area=COAST_AREA)

    st.step("tantura", "Israel declared; the coast cleared", "14 - 23 May 1948",
            """The British Mandate ended on 14 May 1948 and Israel declared independence. By then, by Benny Morris's estimate, 250,000-300,000 Palestinians had left (Keesing's gives 300,000), and the Haganah's own intelligence report of 30 June attributed at least 55 percent of the exodus to Haganah and IDF operations, about 15 percent to Irgun and Lehi, 22 percent to fears and 5 percent to Arab calls to leave. Arab states intervened on 15 May. On the night of 22-23 May the 33rd Battalion occupied the coastal village of Tantura; the village was not given the option of surrender, the initial report spoke of dozens of villagers killed, and many fled.""",
            date=when(1948, 5), camera={"center": [34.9, 32.5], "zoom": 8.4},
            entities=[ent(*ISRAEL, role="declared 14 May 1948", show=True),
                      ent("1948 Arab-Israeli War", "Q49092", role="war"),
                      ent("Plan Dalet", "Q1443243", role="Haganah plan")])
    st.state("tantura", active=True, state="captured", by="zionist")
    st.note(TANTURA, "Tantura taken, 22-23 May", "capture")

    st.step("lydda-ramla", "Lydda and Ramla", "10-14 July 1948",
            """The largest single expulsion of the war came in mid-July during Operation Dani, when about 60,000 inhabitants of Lydda and Ramla were forcibly expelled on the orders of David Ben-Gurion and Yitzhak Rabin, in events that came to be known as the Lydda death march. Ramla's residents began leaving between 10 and 12 July; the expulsion order for Lydda, signed by Rabin, was issued on 12 July, and Lydda's residents began moving out on the morning of 13 July. In Ramla the army provided buses and trucks; in Lydda people went on foot. Yitzhak Rabin wrote in his memoirs that Ben-Gurion's gesture said 'Drive them out!' and that force and warning shots were needed to make the inhabitants march ten to fifteen miles to meet the Arab Legion. After three days of walking, the refugees from Lydda were picked up by the Arab Legion and driven to Ramallah.""",
            date=when(1948, 7), camera={"center": [35.05, 31.95], "zoom": 9.6},
            entities=[ent(*ISRAEL, show=True), ent(*LEGION, role="met the expelled at its lines"),
                      ent("Palestinian expulsion from Lydda and Ramle", "Q774054", role="the expulsion"),
                      ent("David Ben-Gurion", "Q37610", role="prime minister")])
    st.hide("g-haifa")
    st.state("lydda", active=True, state="captured", by="zionist")
    st.state("ramla", active=True, state="captured", by="zionist")
    st.state("route-lydda", active=True, line=chain(LYDDA_MARCH))
    st.put("g-lydda", start=list(LYDDA), at=list(RAMALLAH), move="migrate", via=LYDDA_MARCH[1:-1])
    conj(st)
    st.note(RAMLA, "About 60,000 expelled from both towns", "event")

    st.step("nazareth", "Nazareth and the summer total", "16 July 1948",
            """Nazareth surrendered on 16 July. The surrender agreement, signed by Ben Dunkelman and Chaim Laskov, promised that civilians would not be harmed; the next day Laskov ordered the population evacuated, which Dunkelman refused. Simha Flapan reads this as evidence of a pattern of expulsion even where the ending differed. Morris puts the number of new refugees in this stage, from the July fighting, at about 100,000. UN mediator Count Folke Bernadotte reported that almost the whole Arab population had fled or been expelled from the area under Jewish occupation, citing panic, rumours of terrorism, and expulsion.""",
            date=when(1948, 7), camera={"center": [35.2, 32.3], "zoom": 8.2},
            entities=[ent(*ISRAEL, show=True), ent(*MANDATE, show=False)])
    st.state("nazareth", active=True, state="captured", by="zionist")
    st.hide("g-lydda")

    st.step("autumn", "Mediation and the Negev", "September - October 1948",
            """On 16 September Bernadotte wrote that no settlement was just if the refugees' right to return was denied. On 26 September Yosef Weitz urged Ben-Gurion to answer attempts to return with a policy of continuous harassment. In October Operation Yoav opened the road to the Negev and ended with the capture of Beersheba, and Operation Ha-Har cleared pockets in the Jerusalem corridor. Morris counts 200,000-230,000 Palestinians who fled during Operations Yoav and Hiram together.""",
            date=when(1948, 9, end=(1948, 10)), camera={"center": [34.9, 31.6], "zoom": 7.8},
            entities=[ent(*ISRAEL, show=True), ent("United Nations", "Q1065", role="mediator")])
    st.state("beersheba", active=True, state="captured", by="zionist")
    st.state("fl-south", active=True, state="disrupted", area=SOUTH_AREA)

    st.step("hiram", "Operation Hiram and Lebanon", "29 - 31 October 1948",
            """Operation Hiram at the end of October captured the Upper Galilee. Commander Moshe Carmel's order of 31 October told units to clear conquered areas of hostile elements and to assist the inhabitants to leave. Acting UN Mediator Ralph Bunche reported systematic looting of Galilee villages and a new influx of refugees into Lebanon, with Israeli detachments holding about fifteen Lebanese villages. Morris argues that far fewer Galilee villages emptied of their own accord than earlier, because return was clearly not near; most departures came from expulsion and harassment.""",
            date=when(1948, 10, end=(1948, 11)), camera={"center": [35.3, 33.0], "zoom": 8.6},
            entities=[ent(*ISRAEL, show=True), ent("1948 Arab-Israeli War", "Q49092", role="war")])
    st.state("fl-galilee", active=True, state="peak", area=GALILEE_AREA)
    st.state("route-hiram", active=True, line=chain(HIRAM))
    st.put("g-galilee", start=list(SASA), at=list(TYRE), move="migrate", via=HIRAM[1:-1])
    conj(st)
    st.note(BINT_JBEIL, "Refugees cross into Lebanon", "event")

    st.step("winter", "Resolution 194 and the end of the Negev campaign", "December 1948 - March 1949",
            """On 11 December 1948 the UN General Assembly passed Resolution 194, the first to call for refugees wishing to return and live at peace to be allowed to do so, with compensation for the rest. Operation Horev in December and Operation Uvda in March 1949 completed Israel's capture of the Negev. Gaza had been among the places that received those who fled in the first months of 1948. After Beersheba fell in October, the roughly 350 residents still living there were expelled to Gaza, and the United Nations Refugee Relief Project reported that the Gaza Strip's refugee population had jumped from 100,000 to 230,000 as a result of Operation Yoav, not counting those who fled to the Hebron Hills.""",
            date=when(1948, 12, end=(1949, 3)), camera={"center": [34.8, 31.5], "zoom": 8.0},
            entities=[ent("United Nations", "Q1065", role="General Assembly Resolution 194"), ent(*ISRAEL, show=True),
                      ent("Operation Yoav", "Q2890420", role="October 1948 operation"),
                      ent("Battle of Beersheba (1948)", "Q3496729", role="capture of Beersheba, 21 October 1948")])
    st.state("route-negev", active=True, line=chain(NEGEV))
    st.state("gaza", active=True)
    st.hide("g-galilee")
    st.put("g-negev", start=list(BEERSHEBA), at=list(GAZA), move="migrate", via=NEGEV[1:-1])
    conj(st)

    st.step("lausanne", "Lausanne and UNRWA", "April - December 1949",
            """The UN Conciliation Commission convened the Lausanne Conference from 27 April to 12 September 1949. Early in the conference, on 12 May, Israel agreed in principle to allow the return of some refugees. It then offered to let 100,000 refugees return, though not necessarily to their homes, including 25,000 who had come back unofficially and 10,000 family-reunion cases, if a peace treaty let it keep the territory it had captured and the Arab states absorbed the remaining 550,000-650,000; the Arab states rejected this and Israel withdrew it. Morris calls Lausanne perhaps the only chance of a settlement. UNRWA was created on 8 December 1949. Its final 1949 estimate was 726,000 refugees; the number registered was 914,000, a gap the UN Conciliation Commission put down to duplicate cards and others in need.""",
            date=when(1949, 4, end=(1949, 12)), camera={"center": [35.5, 32.0], "zoom": 6.4},
            entities=[ent("United Nations", "Q1065", role="UNRWA, Conciliation Commission"), ent(*ISRAEL, show=True),
                      ent("Lausanne Conference of 1949", "Q3538733", role="conference")])
    st.state("amman", active=True)

    st.step("closed-return", "Laws that kept the border closed", "1948 - 1954",
            """Israel enacted laws that governed the property and return of the displaced. The Absentees' Property Law of 1950 replaced a December 1948 emergency regulation and defined people who had left or been forced to flee as absentees. By 1954 over a third of Israel's Jewish population lived on absentee property and 250,000 new immigrants settled in urban areas abandoned by Arabs. Sabri Jiryis states that the Prevention of Infiltration Law of 1954 was meant to stop Palestinians returning, who were treated as infiltrators. Between 400 and 600 Palestinian villages were destroyed.""",
            date=when(1950, 1, end=(1954, 12)), camera={"center": [35.0, 32.0], "zoom": 6.8},
            entities=[ent(*ISRAEL, show=True), ent("The Knesset", "Q133396", role="legislature")])
    st.state("fl-central", state="abandoned")
    st.state("fl-coast", state="abandoned")

    features = [
        city("haifa", HAIFA, "Haifa", name="Haifa", qid="Q41621", kind="port"),
        city("acre", ACRE, "Acre", name="Acre", kind="port"),
        city("jaffa", JAFFA, "Jaffa", name="Jaffa", kind="port"),
        city("lydda", LYDDA, "Lydda", name="Lod"), city("ramla", RAMLA, "Ramla", name="Ramla"),
        city("tiberias", TIBERIAS, "Tiberias", name="Tiberias", qid="Q151920"),
        city("nazareth", NAZARETH, "Nazareth", name="Nazareth"),
        city("beersheba", BEERSHEBA, "Beersheba", name="Beersheba"),
        city("gaza", GAZA, "Gaza", name="Gaza"), city("amman", AMMAN, "Amman", name="Amman"),
        site("deir", DEIR_YASSIN, "Deir Yassin, 9 April 1948", "Deir Yassin massacre", "Q1126268"),
        site("balad", BALAD, "Balad al-Shaykh, 31 December 1947", "Balad al-Shaykh massacre", "Q4115104"),
        site("qisarya", QISARYA, "Qisarya", "Qisarya", None), site("tantura", TANTURA, "Tantura", "Tantura", None),
        march("route-haifa", "Haifa by sea (reconstructed)", chain(HAIFA_SEA), route_kind="migration"),
        march("route-lydda", "Lydda to Ramallah (reconstructed)", chain(LYDDA_MARCH), route_kind="migration"),
        march("route-hiram", "Galilee to Lebanon (reconstructed)", chain(HIRAM), route_kind="migration"),
        march("route-negev", "Negev to Gaza (reconstructed)", chain(NEGEV), route_kind="migration"),
        region("fl-north", "affected", "Qisarya evicted, February 1948", NORTH_AREA, side="pal"),
        region("fl-central", "affected", "Deir Yassin and Tiberias, April 1948", CENTRAL_AREA, side="pal"),
        region("fl-coast", "affected", "Jaffa, Tantura and Acre, April-May 1948", COAST_AREA, side="pal"),
        region("fl-south", "affected", "South, autumn 1948", SOUTH_AREA, side="pal"),
        region("fl-galilee", "affected", "Upper Galilee, October 1948", GALILEE_AREA, side="pal"),
    ]
    return st.doc(
        schema=3, slug="1948-palestinian-expulsion-and-flight", kind="migration",
        entity={"name": "1948 Palestinian exodus", "wikidata": "Q13220089"},
        title="1948 Palestinian expulsion and flight, 1947-1954", date_label="1947-1954", year=1947,
        period={"start": {"year": 1947, "month": 12}, "end": {"year": 1954, "month": 12}},
        camera={"center": [35.2, 32.0], "zoom": 6.8},
        intro="""During the 1948 Palestine war, more than 700,000 Palestinian Arabs, about half of Mandatory Palestine's Arab population, were expelled or fled from their homes. The expulsion and flight was a central part of the dispossession of Palestinian society known as the Nakba. Expulsions and attacks were carried out by the Zionist paramilitaries Haganah, Irgun and Lehi, which merged into the Israel Defense Forces after Israel was established part way through the war. Most scholarship today holds that expulsions and violence, and the fear of them, were the primary causes, with massacres, psychological warfare and the collapse of Palestinian leadership among the factors. Scholars widely describe the events as ethnic cleansing, though some disagree; a few historians, such as Efraim Karsh, argue that most Arabs left of their own accord or under Arab pressure. The story follows the main waves from the civil war of late 1947 through Haifa, Jaffa, Lydda and Ramla, the Galilee and the Negev to the laws that blocked return.""",
        outcome="""Roughly 700,000 people, about 80 percent of the Arab inhabitants of what became Israel, became refugees, and the laws of the new state prevented their return. Their status remains a central issue of the Israeli-Palestinian conflict.""",
        uncertainty="""The precise number of refugees is disputed, though it is around 700,000; UNRWA's final 1949 estimate was 726,000 and its registered number 914,000. Stage figures come from Benny Morris (250,000-300,000 before 15 May; about 100,000 in July; 200,000-230,000 in Yoav and Hiram) and Keesing's (300,000 before 15 May). The causes remain controversial in public and political debate, though most scholarship names expulsion, violence and fear of them as primary; Karsh is among the few who hold that most left voluntarily or at Arab urging. Whether Plan Dalet was a master plan for expulsion (Pappe) or ordered expulsion only where villages resisted (Gelber) is disputed, as is the Haifa evidence (Karsh, Khalidi, Morris, Pappe). The start of the Lydda and Ramla expulsion is dated 14 July in one account, which also places it three days before Nazareth's surrender on 16 July; a detailed account has Ramla's residents leaving between 10 and 12 July and Lydda's from the morning of 13 July. Every flight route (Haifa by sea to Acre, Lydda to Ramallah, Galilee to Tyre, Beersheba to Gaza) is a schematic reconstruction, and all affected areas are approximate.""",
        legend=[{"swatch": "#b45309", "label": "Flight route (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Area emptied (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Town or village", "style": "dot"}],
        sources=[{"title": "1948 Palestinian expulsion and flight - Wikipedia", "url": "https://en.wikipedia.org/wiki/1948_Palestinian_expulsion_and_flight", "kind": "web"}],
        sides=[{"id": "pal", "name": "Palestinian civilians", "color": "#b45309"},
               {"id": "zionist", "name": "Zionist and Israeli forces", "color": "#1d4ed8", "polity": {"name": "Israel", "wikidata": "Q801"}}],
        units=[{"id": "g-haifa", "side": "pal", "kind": "group", "label": "Haifa residents"},
               {"id": "g-lydda", "side": "pal", "kind": "group", "label": "Lydda and Ramla, about 60,000"},
               {"id": "g-galilee", "side": "pal", "kind": "group", "label": "Galilee villagers"},
               {"id": "g-negev", "side": "pal", "kind": "group", "label": "Southern flight"}],
        features=features,
    )
