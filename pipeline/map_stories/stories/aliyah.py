"""Aliyah, 1882-1991 and after — Jewish immigration to Palestine and Israel (schema 3, migration).

Sources: Wikipedia "Aliyah" (sections on each aliyah, Aliyah Bet, early statehood, Arab countries, Iran,
Ethiopia, Soviet Union and post-Soviet states, Since the 1990s), read through `brief` and `research`.
Anchors: cities from OSM-based `places` points or the brief's P625 (Jerusalem, Haifa, Petah Tikva).
Reconstructed: every route and origin area (the sources give counts and origin countries, not paths).

SUPPORT:
first-aliyah: Aliyah > First Aliyah (1882–1903); Aliyah > Ottoman Palestine (1881–1914)
second-aliyah: Aliyah > Second Aliyah (1904–1914)
third-aliyah: Aliyah > Third Aliyah (1919–1923)
fourth-aliyah: Aliyah > Fourth Aliyah (1924–1929)
fifth-aliyah: Aliyah > Fifth Aliyah (1929–1939)
aliyah-bet: Aliyah > Aliyah Bet: Illegal immigration (1933–1948)
ingathering: Aliyah > Early statehood (1948–1960)
arab-lands: Aliyah > From Arab countries; Aliyah > Early statehood (1948–1960); Operation Magic Carpet > lead; Operation Ezra and Nehemiah > lead, Airlift; Jewish exodus from the Muslim world > lead
north-africa-poland: Aliyah > Early statehood (1948–1960)
soviet-1968: Aliyah > From the Soviet Union and post-Soviet states
iran: Aliyah > From Iran; Jewish exodus from the Muslim world > lead (1979–1980 exodus)
ethiopia: Aliyah > From Ethiopia
fsu-1989: Aliyah > From the Soviet Union and post-Soviet states
mid-1990s: Aliyah > Since the 1990s
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

ODESSA = (30.732, 46.484)
JAFFA = (34.751, 32.044)
TELAVIV = (34.782, 32.085)
JERUSALEM = (35.234, 31.777)
HAIFA = (34.999, 32.819)
PETAH = (34.883, 32.083)
WARSAW = (21.007, 52.232)
BUCHAREST = (26.103, 44.436)
BERLIN = (13.395, 52.517)
VIENNA = (16.373, 48.208)
MOSCOW = (37.617, 55.751)
SANAA = (44.200, 15.350)
ADEN = (45.029, 12.790)
BAGHDAD = (44.387, 33.306)
ADDIS = (38.752, 9.036)
TEHRAN = (51.390, 35.689)
CASABLANCA = (-7.620, 33.595)
SETE = (3.696, 43.401)
FAMAGUSTA = (33.939, 35.121)
LOD = (34.888, 31.949)
SUDAN_CAMP = (35.2, 14.0)  # conjectural: refugee camps in Sudan, no place named

# Black Sea -> Bosporus -> Dardanelles -> Aegean (south of Crete's east end) -> Jaffa
BLACK_SEA = [ODESSA, (30.4, 44.5), (29.3, 41.5), (29.1, 41.25), (29.0, 41.0), (28.0, 40.75), (27.0, 40.55), (26.6, 40.38), (26.3, 40.1), (25.7, 39.6), (25.6, 38.5), (26.3, 36.6), (27.0, 34.8), (30.5, 33.4), JAFFA]
ADRIATIC = [(15.5, 43.2), (19.0, 39.8), (20.5, 37.0), (22.0, 35.8), (25.0, 34.0), (30.0, 33.2)]
MED_EAST = [(11.5, 37.8), (12.2, 36.9), (15.5, 35.3), (20.0, 34.3), (25.0, 33.9), (30.0, 33.2)]
EXODUS = [SETE, (5.0, 41.3), (8.0, 38.3)] + MED_EAST + [HAIFA]
MOROCCO = [CASABLANCA, (-9.0, 35.0), (-6.0, 36.0), (-2.0, 36.0), (3.0, 37.5), (8.0, 38.3)] + MED_EAST + [HAIFA]
# crosses Yemen, then over the Red Sea and the Gulf of Aqaba, skirting Saudi Arabia, Egypt and Transjordan
YEMEN_AIR = [ADEN, (42.0, 17.0), (40.0, 19.2), (38.0, 22.0), (36.7, 24.5), (35.3, 26.6), (34.62, 27.75), (34.47, 27.9), (34.47, 28.05), (34.52, 28.25), (34.62, 28.5), (34.70, 28.75), (34.77, 29.05), (34.84, 29.3), (34.93, 29.47), LOD]
IRAQ_AIR = [BAGHDAD, (40.0, 33.0), (37.0, 32.5), LOD]
VIENNA_AIR = [VIENNA, (16.0, 42.5), (22.0, 37.0), (30.0, 33.5), LOD]
ETH_AIR = [SUDAN_CAMP, (35.0, 20.0), (34.8, 26.0), LOD]
SOLOMON_AIR = [ADDIS, (38.0, 15.0), (36.0, 22.0), (34.9, 28.0), LOD]
IRAN_AIR = [TEHRAN, (45.0, 34.5), (40.0, 33.0), LOD]
MOSCOW_VIENNA = [MOSCOW, (31.0, 53.0), (24.0, 50.5), VIENNA]

P_RUS = ("Russian Empire", "Q34266")
P_OTT = ("Ottoman Palestine", "Q2909425")
P_ROM = ("Kingdom of Romania", "Q203493")
P_MAN = ("Mandatory Palestine", "Q193714")
P_POL = ("Second Polish Republic", "Q207272")
P_USSR = ("Soviet Union", "Q15180")
P_NAZI = ("Nazi Germany", "Q7318")
P_IRQ = ("Kingdom of Iraq", "Q149805")
P_ISR = ("Israel", "Q801")
P_PPR = ("Polish People's Republic", "Q211274")
P_PAH = ("Pahlavi Iran", "Q107258515")
P_RUSSIA = ("Russia", "Q159")


def build() -> dict:
    st = Story()

    st.step("first-aliyah", "First Aliyah: farming settlements", "1882–1903",
            """Between 1882 and 1903 about 35,000 Jews immigrated to Ottoman Palestine, where the Jewish population in 1880 numbered 20,000 to 25,000. Most belonged to the Hovevei Zion and Bilu movements and came from the Russian Empire, with groups also assembled in Romania; a smaller number came from Yemen. Many founded agricultural settlements, among them Rishon LeZion, Rosh Pinna and Zikhron Ya'akov, while Petah Tikva dates from 1878. In 1882 Yemenite Jews settled in the Arab village of Silwan, south-east of the walls of the Old City of Jerusalem on the slopes of the Mount of Olives. The sea route from Odessa through the straits is reconstructed.""",
            date=when(1882, end=(1903, 12)), camera={"center": [32.0, 40.0], "zoom": 3.4},
            entities=[ent(*P_RUS, role="main country of origin", show=True),
                      ent(*P_ROM, role="country where groups formed", show=True),
                      ent(*P_OTT, role="destination", show=True),
                      ent("Petah Tikva", "Q190828", role="settlement founded 1878")])
    st.state("route-black-sea", active=True, line=chain(BLACK_SEA))
    st.state("origin-east", active=True)
    st.state("odessa", active=True)
    st.state("jaffa", active=True)
    st.state("petah", active=True)
    st.put("east", start=list(ODESSA), at=list(JAFFA), move="sail", via=BLACK_SEA[1:-1])
    conj(st)

    st.step("second-aliyah", "Second Aliyah: socialist pioneers", "1904–1914",
            """From 1904 to 1914 some 35,000 to 40,000 Jews arrived, the vast majority from the Russian Empire and above all the Pale of Settlement, joined by Jews from Romania, Bulgaria, Yemen, Iran, Argentina and the Caucasus. Pogroms and antisemitism drove much of the departure. Influenced by socialist ideas, the newcomers founded the first kibbutz, Degania Alef, in 1909 and the self-defence group Hashomer. Ahuzat Bayit, a suburb of Jaffa founded in 1909, grew into Tel Aviv. Hebrew was revived as a spoken language. Over half of the arrivals are estimated to have left again; Ben Gurion said nine in ten.""",
            date=when(1904, end=(1914, 7)), camera={"center": [34.0, 38.0], "zoom": 3.6},
            entities=[ent(*P_RUS, role="main country of origin", show=True),
                      ent(*P_OTT, role="destination", show=True)])
    st.state("route-black-sea", line=chain(BLACK_SEA))
    st.hide("east")
    st.state("telaviv", active=True, state="founded")
    st.state("degania", active=True, state="founded")
    st.put("east2", start=list(ODESSA), at=list(JAFFA), move="sail", via=BLACK_SEA[1:-1])
    conj(st)

    st.step("third-aliyah", "Third Aliyah: after the First World War", "1919–1923",
            """In the wake of the First World War, 40,000 Jews, mainly from Eastern Europe, arrived between 1919 and 1923. The war had effectively ended the Second Aliyah. The British occupation of Palestine and the establishment of the Mandate created the conditions for carrying out the promises of the Balfour Declaration of November 1917. The destination was now Mandatory Palestine, established in 1920. Where in Eastern Europe the immigrants came from is reconstructed broadly, around Warsaw, Bucharest and Odessa.""",
            date=when(1919, end=(1923, 12)), camera={"center": [30.0, 42.0], "zoom": 3.4},
            entities=[ent(*P_MAN, role="destination", show=True),
                      ent("Balfour Declaration", "Q187152", role="1917 declaration"),
                      ent("World War I", "Q361", role="preceding war")])
    st.hide("east2")
    st.state("route-black-sea", line=chain(BLACK_SEA))
    st.state("origin-east", active=True, area=hull(WARSAW, BUCHAREST, ODESSA, km=120))
    st.put("east3", start=list(ODESSA), at=list(JAFFA), move="sail", via=BLACK_SEA[1:-1])
    conj(st)

    st.step("fourth-aliyah", "Fourth Aliyah: middle-class families", "1924–1929",
            """Between 1924 and 1929, 82,000 Jews arrived, many driven by rising antisemitism in Poland and elsewhere in Europe. The great majority came from Europe, mostly Poland, the Soviet Union, Romania and Lithuania; about 12 percent came from Asia, mostly Yemen and Iraq. United States quotas kept Jews out of that country. The group included many middle-class families who moved to growing towns and set up small businesses and light industry. About 23,000 of these immigrants later left the country.""",
            date=when(1924, end=(1929, 8)), camera={"center": [30.0, 42.0], "zoom": 3.4},
            entities=[ent(*P_POL, role="main country of origin", show=True),
                      ent(*P_USSR, role="country of origin", show=True),
                      ent(*P_ROM, role="country of origin", show=True),
                      ent(*P_MAN, role="destination", show=True)])
    st.hide("east3")
    st.state("route-black-sea", line=chain(BLACK_SEA))
    st.state("origin-east", area=hull(WARSAW, BUCHAREST, ODESSA, km=150))
    st.put("east", start=list(WARSAW), at=list(JAFFA), move="sail", via=[(24.0, 49.8)] + BLACK_SEA[:-1])
    conj(st)

    st.step("fifth-aliyah", "Fifth Aliyah: from Nazi Germany and Central Europe", "1929–1939",
            """From 1929 to 1939 about 250,000 immigrants came, 174,000 of them between 1933 and 1936, as Nazism rose in Germany. They came mostly from Central Europe, notably Poland, Germany, Austria and Czechoslovakia, and also from Greece, with some from Turkey, Iran and Yemen. The wave included large numbers of professionals from Germany, doctors, lawyers and professors. Refugee architects and musicians introduced the Bauhaus style, strongly present in the White City of Tel Aviv, and founded the Palestine Philharmonic Orchestra. With the completion of the port at Haifa and its oil refineries, significant industry was added to the mainly agricultural economy. Shortly after taking power, the Nazis negotiated the Ha'avara, or Transfer, Agreement with the Jewish Agency, under which 50,000 German Jews and 100 million dollars' worth of their assets would be moved to Palestine. British restrictions after 1936, and the White Paper of 1939 limiting entry to 75,000 over five years, pushed immigration into illegal channels. The Jewish population reached 450,000 by 1940.""",
            date=when(1929, end=(1939, 9)), camera={"center": [22.0, 42.0], "zoom": 3.2},
            entities=[ent(*P_NAZI, role="regime Jews fled", show=True),
                      ent(*P_POL, role="country of origin", show=True),
                      ent(*P_MAN, role="destination", show=True),
                      ent("Haifa", "Q41621", role="port completed in this period")])
    st.hide("east")
    st.state("origin-east", area=hull(BERLIN, WARSAW, VIENNA, km=120))
    st.state("route-black-sea", active=False)
    st.state("odessa", active=False)
    st.state("haifa", active=True)
    st.put("east", start=list(BERLIN), at=list(HAIFA), move="sail", via=[VIENNA] + ADRIATIC)
    conj(st)

    st.step("aliyah-bet", "Aliyah Bet: clandestine immigration", "1933–1948",
            """With British quotas limiting immigration, and after the Nazis came to power in Germany, illegal immigration, called Aliyah Bet or Ha'apalah, began, organised by the Mossad Le'aliyah Bet and by the Irgun. It went mainly by sea and, less, overland through Iraq and Syria. About 110,000 Jews arrived this way over its 14 years. After 1945 the Bricha, formed by former partisans and ghetto fighters, moved survivors out through Poland to Italian ports. More than 4,500 survivors sailed from Sète on the President Warfield, renamed Exodus; the British turned them back from Haifa to France and then forced them ashore in Hamburg. The ship's course is reconstructed.""",
            date=when(1933, end=(1948, 5)), camera={"center": [16.0, 40.0], "zoom": 3.4},
            entities=[ent(*P_MAN, role="British-ruled destination", show=True),
                      ent("The Holocaust", "Q2763", role="cause of postwar surge")])
    st.hide("east")
    st.state("route-exodus", active=True, line=chain(EXODUS))
    st.state("cyprus", active=True)
    st.state("sete", active=True)
    st.put("exodus", start=list(SETE), at=list(HAIFA), move="sail", via=EXODUS[1:-1])
    conj(st)

    st.step("ingathering", "Statehood and the ingathering of exiles", "1948–1951",
            """In three and a half years the Jewish population of Israel, 650,000 at the state's founding, more than doubled through about 688,000 immigrants. The largest single year was 1949, with 249,954 arrivals. At first most arrivals were Holocaust survivors, many from displaced persons camps in Germany, Austria and Italy and from British detention camps on Cyprus; large parts of the Jewish communities of Poland and Romania also came, and those of Bulgaria and Yugoslavia were almost entirely transferred. By the end of 1950 about 93,000 immigrants lived in 62 transit camps, later called Ma'abarot. About 10 percent of the immigrants later left.""",
            date=when(1948, 5, end=(1951, 12)), camera={"center": [24.0, 40.0], "zoom": 3.2},
            entities=[ent(*P_ISR, role="destination", show=True),
                      ent(*P_PPR, role="source of survivors", show=True)])
    st.hide("exodus")
    st.state("route-exodus", active=False)
    st.state("sete", active=False)
    st.state("origin-east", area=hull(BERLIN, WARSAW, BUCHAREST, VIENNA, km=130))
    st.state("haifa", state="peak")
    st.put("east", start=list(VIENNA), at=list(HAIFA), move="sail", via=ADRIATIC)
    conj(st)

    st.step("arab-lands", "Airlifts from Yemen and Iraq", "1949–1952",
            """From 1948 to the early 1970s around 900,000 Jews left, fled or were expelled from Arab lands, of whom an estimated 650,000 settled in Israel. In Operation Magic Carpet, 1949 to 1950, nearly the whole Yemenite community, about 49,000 people, was brought to Israel on flights from the Aden Colony. Operation Ezra and Nehemiah airlifted some 120,000 Iraqi Jews: from mid-May 1951 they were flown to Cyprus and on to Israel, and several months later directly from Baghdad to Lod Airport. Egyptian Jews were smuggled out in Operation Goshen, nearly all Jews of Libya left, and Syrian Jews left clandestinely over decades. The flight paths are reconstructed.""",
            date=when(1949, end=(1952, 12)), camera={"center": [40.0, 24.0], "zoom": 3.6},
            entities=[ent(*P_ISR, role="destination", show=True),
                      ent(*P_IRQ, role="country of origin", show=True),
                      ent("Operation Magic Carpet", "Q113016", role="Yemen airlift"),
                      ent("Operation Ezra and Nehemiah", "Q2915021", role="Iraq airlift")])
    st.hide("east")
    st.state("route-yemen", active=True, line=chain(YEMEN_AIR))
    st.state("route-iraq", active=True, line=chain(IRAQ_AIR))
    st.state("origin-arab", active=True, area=hull(SANAA, ADEN, km=140))
    st.state("origin-iraq", active=True)
    st.state("lod", active=True)
    st.put("yemen", start=list(ADEN), at=list(LOD), move="migrate", via=YEMEN_AIR[1:-1])
    st.put("iraq", start=list(BAGHDAD), at=list(LOD), move="migrate", via=IRAQ_AIR[1:-1])
    for f in ("route-exodus","route-black-sea","origin-east","cyprus","sete","haifa","telaviv","petah","degania","odessa"):
        st.state(f, active=False)
    conj(st)

    st.step("north-africa-poland", "North Africa and the Gomulka aliyah", "1952–1964",
            """In the mid-1950s a smaller wave began from North African countries such as Morocco, Tunisia, Algeria and Egypt, many in the midst of nationalist struggles. Between 1952 and 1964 some 240,000 North African Jews came to Israel, with smaller but significant numbers from Europe, Iran, India and Latin America. From 1956 to 1960 communist Poland permitted free Jewish emigration, and some 50,000 Polish Jews went to Israel in what is called the Gomulka Aliyah. When the period of mass immigration ended, Israel built 260 new settlements and 78,000 housing units for the immigrants still living in transit camps, and by the mid-1950s almost all were in permanent housing; the last Ma'abarot closed in 1963. The sea route from Casablanca is reconstructed.""",
            date=when(1952, end=(1964, 12)), camera={"center": [14.0, 38.0], "zoom": 3.0},
            entities=[ent(*P_ISR, role="destination", show=True),
                      ent(*P_PPR, role="allowed free emigration 1956–1960", show=True)])
    st.hide("yemen")
    st.hide("iraq")
    st.state("route-morocco", active=True, line=chain(MOROCCO))
    st.state("origin-north-africa", active=True, area=hull(CASABLANCA, (3.0, 36.7), (10.2, 36.8), km=120))
    st.put("nafr", start=list(CASABLANCA), at=list(HAIFA), move="sail", via=MOROCCO[1:-1])
    st.put("east", start=list(WARSAW), at=list(HAIFA), move="sail", via=[VIENNA] + ADRIATIC)
    for f in ("route-yemen","route-iraq","origin-arab","origin-iraq","lod"):
        st.state(f, active=False)
    conj(st)

    st.step("soviet-1968", "Soviet Jews and the exit visa", "1968–1988",
            """Soviet aliyah stayed minimal from 1948 to the Six-Day War of 1967, about 22,000 people in all. After the war the USSR broke off diplomatic relations with Israel and discrimination against Soviet Jews grew harsher; this, together with pride in Israel's victory, stirred Zionist feeling. The exodus began in 1968. After the Dymshits-Kuznetsov hijacking affair and the crackdown that followed, strong international condemnation led the Soviet authorities to raise the emigration quota: from 1960 to 1970 only 4,000 people had been let leave, and in the following decade the number rose to 250,000. Emigrants went by train to Austria, then by air to Israel; many dropped out for the United States. Between 1970 and 1988 some 291,000 received exit visas, of whom 165,000 went to Israel and 126,000 to the United States.""",
            date=when(1968, end=(1988, 12)), camera={"center": [28.0, 46.0], "zoom": 3.2},
            entities=[ent(*P_USSR, role="country of origin", show=True),
                      ent("Six-Day War", "Q49077", role="turning point"),
                      ent(*P_ISR, role="destination", show=True)])
    st.hide("nafr")
    st.hide("east")
    st.state("route-ussr", active=True, line=chain(MOSCOW_VIENNA, VIENNA_AIR))
    st.state("vienna", active=True)
    st.put("ussr", start=list(MOSCOW), at=list(LOD), move="migrate", via=MOSCOW_VIENNA[1:] + VIENNA_AIR[1:-1])
    for f in ("route-morocco","origin-north-africa","jaffa"):
        st.state(f, active=False)
    conj(st)

    st.step("iran", "Iranian Jews", "1948–1980",
            """After Israel's founding about one third of Iranian Jews, most of them poor, immigrated to Israel, and the flow went on for decades; an estimated 70,000 arrived between 1948 and 1978. After the Islamic Revolution of 1979 most of the Iranian Jewish community left, with some 20,000 going to Israel. Many others settled in the United States, especially in New York City and Los Angeles. The flight path from Tehran is reconstructed.""",
            date=when(1979, end=(1980, 12)), camera={"center": [43.0, 34.0], "zoom": 4.2},
            entities=[ent(*P_PAH, role="state until 1979", show=True),
                      ent(*P_ISR, role="destination", show=True)])
    st.hide("ussr")
    st.state("route-iran", active=True, line=chain(IRAN_AIR))
    st.put("iran", start=list(TEHRAN), at=list(LOD), move="migrate", via=IRAN_AIR[1:-1])
    for f in ("route-ussr","vienna"):
        st.state(f, active=False)
    conj(st)

    st.step("ethiopia", "Ethiopian Jews: Moses and Solomon", "1984–1991",
            """The first major aliyah from Ethiopia took place in the mid-1970s. Operation Moses, from 18 November 1984 to 5 January 1985, flew some 6,500 to 8,000 Ethiopian Jews from Sudan to Israel; an estimated 2,000 to 4,000 died on the way to Sudan or in its refugee camps. In 1991 Operation Solomon brought the Beta Israel to Israel: on a single day, 24 May, 34 aircraft landed at Addis Ababa and carried 14,325 people. Ethiopian Jews have kept arriving since, and Ethiopian Israelis now number over 100,000. The place of the Sudanese camps is conjectural.""",
            date=when(1984, 11, end=(1991, 5)), camera={"center": [36.0, 20.0], "zoom": 4.0},
            entities=[ent(*P_ISR, role="destination", show=True)])
    st.hide("iran")
    st.state("route-moses", active=True, line=chain(ETH_AIR))
    st.state("route-solomon", active=True, line=chain(SOLOMON_AIR))
    st.state("addis", active=True)
    st.state("origin-ethiopia", active=True, area=hull(ADDIS, SUDAN_CAMP, (37.5, 12.6), km=100))
    st.put("ethiopia", start=list(SUDAN_CAMP), at=list(LOD), move="migrate", via=ETH_AIR[1:-1])
    st.put("solomon", start=list(ADDIS), at=list(LOD), move="migrate", via=SOLOMON_AIR[1:-1])
    st.state("route-iran", active=False)
    conj(st)

    st.step("fsu-1989", "The former Soviet Union opens", "1989–1999",
            """In 1989 a record 71,000 Soviet Jews received exit permission, of whom only 12,117 went to Israel. That year the United States ended its policy of granting Soviet Jews refugee status unconditionally, Gorbachev ended restrictions on Jewish emigration, and in 1991 the Soviet Union itself collapsed. Since then about a million people from the former Soviet Union have moved to Israel, about 240,000 of them not Jewish by rabbinical law but eligible under the Law of Return. In 1990 around 96 percent of arrivals were Jewish by that definition; by 2000 the figure was 47 percent, with spouses, children of Jewish fathers and others making up the rest.""",
            date=when(1989, end=(1999, 12)), camera={"center": [40.0, 44.0], "zoom": 3.0},
            entities=[ent(*P_USSR, role="state until 1991", show=True),
                      ent(*P_RUSSIA, role="largest successor state", show=True),
                      ent(*P_ISR, role="destination", show=True)])
    st.hide("ethiopia")
    st.hide("solomon")
    st.state("origin-fsu", active=True, area=hull(MOSCOW, ODESSA, (30.5, 50.4), km=250))
    st.put("fsu", start=list(MOSCOW), at=list(LOD), move="migrate", via=[(30.0, 50.0), (24.0, 44.0), (30.0, 36.0)])
    for f in ("route-moses","route-solomon","origin-ethiopia","addis"):
        st.state(f, active=False)
    conj(st)

    st.step("mid-1990s", "A steady stream from the West", "mid-1990s",
            """Since the mid-1990s there has been a steady stream of South African, American and French Jews who made aliyah or bought property in Israel for possible later immigration. In the 1990s close to 90 percent of new immigrants came from the former Soviet Union. The Bnei Menashe from India, whose recognition by mainstream Judaism as descendants of the Ten Lost Tribes is subject to some controversy, began arriving slowly in the early 1990s. Organisations such as Nefesh B'Nefesh and Shavei Israel later helped with finance and guidance. The Jewish Agency has been the body responsible for aliyah in the diaspora since the state was founded.""",
            date=when(1995, end=(1999, 12)), camera={"center": [10.0, 38.0], "zoom": 2.6},
            entities=[ent(*P_ISR, role="destination", show=True)])
    st.hide("fsu")
    for f in ("route-ussr","origin-fsu","vienna"):
        st.state(f, active=False)
    st.state("haifa", active=True)
    st.note(list(HAIFA), "Arrivals from the West and the former USSR", "event")

    features = [
        city("odessa", ODESSA, "Odessa", name="Odessa", kind="port"),
        city("jaffa", JAFFA, "Jaffa", name="Jaffa", kind="port"),
        city("petah", PETAH, "Petah Tikva", name="Petah Tikva", qid="Q190828", kind="town"),
        city("telaviv", TELAVIV, "Tel Aviv (founded 1909)", name="Tel Aviv", kind="city"),
        city("haifa", HAIFA, "Haifa", name="Haifa", qid="Q41621", kind="port"),
        city("sete", SETE, "Sète", name="Sète", kind="port"),
        city("cyprus", FAMAGUSTA, "Famagusta (Cyprus camps)", name="Famagusta", kind="port"),
        city("lod", LOD, "Lod (arrival, conjectural)", name="Lod", kind="city"),
        city("vienna", VIENNA, "Vienna (Austria transit, conjectural)", name="Vienna", kind="city"),
        city("addis", ADDIS, "Addis Ababa", name="Addis Ababa", kind="city"),
        city("degania", (35.575, 32.708), "Degania Alef (1909)", name="Degania Alef", kind="village"),
        march("route-black-sea", "Odessa to Jaffa by sea (reconstructed)", sea_chain(BLACK_SEA), route_kind="migration"),
        march("route-exodus", "Exodus 1947, Sète to Haifa (reconstructed)", sea_chain(EXODUS), route_kind="migration"),
        march("route-morocco", "Casablanca to Haifa by sea (reconstructed)", sea_chain(MOROCCO), route_kind="migration"),
        march("route-yemen", "Yemen airlift (reconstructed)", chain(YEMEN_AIR), route_kind="migration"),
        march("route-iraq", "Iraq airlift (reconstructed)", chain(IRAQ_AIR), route_kind="migration"),
        march("route-ussr", "Soviet Union by train to Austria, then by air to Israel (reconstructed)", chain(MOSCOW_VIENNA, VIENNA_AIR), route_kind="migration"),
        march("route-iran", "Tehran to Israel (reconstructed)", chain(IRAN_AIR), route_kind="migration"),
        march("route-moses", "Operation Moses, Sudan to Israel (reconstructed)", chain(ETH_AIR), route_kind="migration"),
        march("route-solomon", "Operation Solomon, Addis Ababa to Israel (reconstructed)", chain(SOLOMON_AIR), route_kind="migration"),
        region("origin-east", "spread", "Eastern Europe, origin (reconstructed)", hull(WARSAW, BUCHAREST, ODESSA, km=100), side="j"),
        region("origin-arab", "spread", "Yemen and Aden, origin (reconstructed)", hull(SANAA, ADEN, km=100), side="j"),
        region("origin-iraq", "spread", "Iraq, origin (reconstructed)", hull(BAGHDAD, km=140), side="j"),
        region("origin-north-africa", "spread", "North Africa, origin (reconstructed)", hull(CASABLANCA, (3.0, 36.7), (10.2, 36.8), km=100), side="j"),
        region("origin-ethiopia", "spread", "Ethiopia, origin (reconstructed)", hull(ADDIS, SUDAN_CAMP, (37.5, 12.6), km=80), side="j"),
        region("origin-fsu", "spread", "Former Soviet Union, origin (reconstructed)", hull(MOSCOW, ODESSA, (30.5, 50.4), km=200), side="j"),
    ]
    return st.doc(
        schema=3, slug="aliyah", kind="migration",
        entity={"name": "Aliyah", "wikidata": "Q597260"},
        title="Aliyah: Jewish immigration to Palestine and Israel, 1882–1990s",
        date_label="1882–1990s", year=1882,
        period={"start": {"year": 1882}, "end": {"year": 1999}},
        camera={"center": [30.0, 40.0], "zoom": 2.8},
        intro="""Aliyah, Hebrew for ascent, is the immigration of Jews from the diaspora to the Land of Israel, the Palestine region, and since 1948 to the State of Israel. In the late nineteenth century 99.7 percent of the world's Jews lived outside the region and Jews were 2 to 5 percent of its population. The modern waves are numbered from the First Aliyah of 1882, which came mainly from the Russian Empire, through five waves before 1939, to the clandestine Aliyah Bet and the mass immigration after statehood in 1948 from Europe, Arab and Muslim countries, then the Soviet Union and Ethiopia. The Law of Return of 1950 gives all diaspora Jews the right to settle and acquire citizenship. This story follows the main flows to the 1990s.""",
        outcome="By the 1990s the flows from the former Soviet Union and Ethiopia had joined a long record of arrivals from Europe, Arab lands and Iran.",
        uncertainty="""All routes and origin areas, the Sudan camp point and the Vienna transit point are reconstructed. Iraqi flights went first by way of Cyprus, later directly from Baghdad to Lod Airport, and the operation is also described as running via Iran and Cyprus; Lod as the arrival point of the other airlifts is reconstructed. The First Aliyah's 35,000 and the Second's 35,000 to 40,000 are estimates; another count gives only 30,000 to 40,000 emigrants to Ottoman Palestine from 1881 to 1914, when only a small portion of East European Jews had adopted Zionism. Over half of the Second Aliyah is estimated to have left; Ben Gurion said nine in ten. Operation Moses deaths are estimated at 2,000 to 4,000, and its arrivals are given as some 6,500 to 8,000. Operation Magic Carpet is dated 1949 to 1950, and also 16 December 1948 to 24 September 1950. Operation Ezra and Nehemiah's total is given as some 120,000, and also as 120,000 to 130,000. The figure of about 900,000 Jews who left, fled or were expelled, of whom an estimated 650,000 settled in Israel, is given both for Arab lands from 1948 to the early 1970s and for Muslim-majority countries of Africa and Asia in the twentieth century. The history of that exodus has been politicised: those who view it as analogous to the 1948 Palestinian expulsion and flight generally stress push factors and consider those who left refugees, while those who oppose that view generally stress pull factors and consider them willing emigrants.""",
        legend=[{"swatch": "#2563eb", "label": "Immigration route (reconstructed)", "style": "line"},
                {"swatch": "#93c5fd", "label": "Area of origin (reconstructed)", "style": "fill"}],
        sources=[{"title": "Aliyah — Wikipedia", "url": "https://en.wikipedia.org/wiki/Aliyah", "kind": "web"},
                 {"title": "Operation Magic Carpet (Yemen) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Magic_Carpet_(Yemen)", "kind": "web"},
                 {"title": "Operation Ezra and Nehemiah — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Ezra_and_Nehemiah", "kind": "web"},
                 {"title": "Jewish exodus from the Muslim world — Wikipedia", "url": "https://en.wikipedia.org/wiki/Jewish_exodus_from_the_Muslim_world", "kind": "web"}],
        sides=[{"id": "j", "name": "Jewish immigrants", "color": "#2563eb"}],
        units=[{"id": "east", "side": "j", "kind": "group", "label": "Immigrants from Eastern and Central Europe"},
               {"id": "east2", "side": "j", "kind": "group", "label": "Second Aliyah immigrants"},
               {"id": "east3", "side": "j", "kind": "group", "label": "Third Aliyah immigrants"},
               {"id": "exodus", "side": "j", "kind": "ship", "label": "Exodus 1947"},
               {"id": "yemen", "side": "j", "kind": "group", "label": "Yemenite immigrants"},
               {"id": "iraq", "side": "j", "kind": "group", "label": "Iraqi immigrants"},
               {"id": "nafr", "side": "j", "kind": "group", "label": "North African immigrants"},
               {"id": "ussr", "side": "j", "kind": "group", "label": "Soviet Jews via Austria"},
               {"id": "iran", "side": "j", "kind": "group", "label": "Iranian Jews"},
               {"id": "ethiopia", "side": "j", "kind": "group", "label": "Operation Moses"},
               {"id": "solomon", "side": "j", "kind": "group", "label": "Operation Solomon"},
               {"id": "fsu", "side": "j", "kind": "group", "label": "Immigrants from the former USSR"}],
        features=features,
    )
