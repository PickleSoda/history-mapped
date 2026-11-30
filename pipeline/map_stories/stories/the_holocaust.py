"""The Holocaust, 1933-1945 — map story builder (schema 3, event).
Sources: the Wikipedia article "The Holocaust" (sections Rise of Nazi Germany, Start of World War II, Mass murder,
Second half of the war, Death toll, Criminal trials, Remembrance and historiography), read through `brief`/`research`;
Babi Yar, Dachau, Operation Harvest Festival, History of the Jews in Bulgaria, Wannsee Conference, the Łódź and Warsaw
Ghettos, Auschwitz, Treblinka, the Protectorate and World War II for single facts.
Anchors: camps, ghettos and cities from their own P625 (research). Reconstructed: all deportation and march routes
(only the termini are documented), the shooting-zone and General Government hulls, the death-march heading."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

BERLIN = (13.384, 52.517)
VIENNA = (16.373, 48.208)
PRAGUE = (14.467, 50.083)
MUNICH = (11.578, 48.146)
NUREMBERG = (11.08, 49.45)
WARSAW = (21.0, 52.25)          # Warsaw Ghetto P625
LODZ = (19.441, 51.801)
LUBLIN = (22.57, 51.25)
KRAKOW = (19.937, 50.055)       # General Government P625
BIALYSTOK = (23.16, 53.13)
AUSCHWITZ = (19.178, 50.036)
TREBLINKA = (22.053, 52.631)
BELZEC = (23.458, 50.372)
SOBIBOR = (23.594, 51.447)
CHELMNO = (18.723, 52.154)
MAJDANEK = (22.599, 51.223)
KAUNAS = (23.933, 54.9)
RIGA = (24.107, 56.948)
MINSK = (27.562, 53.902)
KYIV_BABI = (30.449, 50.471)    # Babi Yar P625
ODESSA = (30.733, 46.484)
SALONICA = (22.936, 40.640)
BUDAPEST = (19.041, 47.498)
WANNSEE = (13.166, 52.433)
DACHAU = (11.468, 48.27)
PARIS = (2.352, 48.857)
POZNAN = (16.93, 52.41)
GDANSK = (18.65, 54.35)
KOSICE = (21.26, 48.72)
SKOPJE = (21.43, 42.0)
BELGRADE = (20.46, 44.82)
VILNIUS = (25.28, 54.69)
HOMEL = (29.5, 52.0)
WEST_MARCH = (15.0, 50.9)
LVIV = (24.03, 49.84)
ZHYTOMYR = (28.66, 50.25)
CHERNIVTSI = (25.94, 48.29)
# Germany with Austria, the Sudetenland and Bohemia-Moravia, mid-1939, as a hand-drawn outline of rough border
# points (East Prussia, Memel and the Saar-Lorraine detail left out); clockwise from the Ems estuary.
REICH_1939 = [(7.2, 53.3), (8.6, 53.9), (8.9, 54.4), (8.7, 54.9), (9.9, 54.8), (11.0, 54.4), (12.3, 54.3),
              (13.6, 54.6), (14.2, 53.9), (15.6, 54.2), (17.6, 54.7), (17.3, 54.1), (16.7, 53.2), (15.9, 52.6),
              (16.3, 51.9), (17.6, 51.4), (18.2, 51.0), (18.8, 50.4), (18.3, 49.9), (18.4, 49.4), (17.6, 48.9),
              (16.9, 48.6), (17.0, 48.0), (16.5, 47.5), (16.0, 46.7), (15.0, 46.6), (13.7, 46.5), (12.4, 46.7),
              (11.0, 46.8), (10.4, 46.9), (9.6, 47.1), (9.6, 47.5), (9.0, 47.7), (8.5, 47.8), (7.6, 47.6),
              (7.6, 48.0), (7.9, 48.6), (8.2, 49.0), (7.0, 49.15), (6.4, 49.5), (6.15, 50.1), (6.2, 50.6),
              (6.05, 50.8), (6.1, 51.2), (6.05, 51.85), (7.0, 52.25), (7.05, 52.6), (7.2, 53.0)]

GERMANY = ("Nazi Germany", "Q7318")
GG = ("General Government", "Q156111")
USSR = ("Soviet Union", "Q15180")
PROT = ("Protectorate of Bohemia and Moravia", "Q152750")

DEP_REICH = [BERLIN, POZNAN, GDANSK, KAUNAS, RIGA]
DEP_WEST = [PARIS, (6.18, 49.12), (13.4, 50.8), AUSCHWITZ]
DEP_GR = [SALONICA, SKOPJE, BELGRADE, BUDAPEST, AUSCHWITZ]
DEP_HU = [BUDAPEST, KOSICE, AUSCHWITZ]
DEATH_MARCH = [AUSCHWITZ, (17.0, 50.3), WEST_MARCH]
EZ1 = [WARSAW, (22.5, 53.5), KAUNAS]
EZ2 = [KAUNAS, VILNIUS, MINSK]
EZ3 = [MINSK, HOMEL, KYIV_BABI]


def build() -> dict:
    st = Story()

    st.step("seizure", "Persecution begins in Germany", "1933–1935", """In January 1933 Hitler was appointed chancellor, and within months the Nazi regime banned other parties, took over the media and opened a system of camps for political opponents. About 500,000 Jews lived in Germany, less than one percent of the population. They were barred from the civil service and several professions in 1933, and the Nuremberg Laws of 1935 reserved full citizenship for those of "German or related blood" and criminalised new marriages between Jews and other Germans. Around 1,500 anti-Jewish laws were issued in all. Dachau, opened on 22 March 1933, was one of the first concentration camps.""",
            date=when(1933, 1, end=(1935, 9)), camera={"center": [11.0, 50.5], "zoom": 5.0},
            entities=[ent(*GERMANY, role="the state carrying out the persecution", show=True),
                      ent("Adolf Hitler", "Q352", role="chancellor from January 1933")])
    for f in ("berlin", "nuremberg", "dachau"):
        st.state(f, active=True)

    st.step("kristallnacht", "Annexations and Kristallnacht", "1938–1939", """Germany annexed Austria and the Sudetenland in 1938 and Bohemia and Moravia in 1939, and anti-Jewish violence was even worse in the annexed areas. On 9 and 10 November 1938 the regime organised the nationwide pogrom known as Kristallnacht: over 7,500 Jewish shops were looted, more than 1,000 synagogues damaged or destroyed, at least 90 Jews were murdered and as many as 30,000 Jewish men arrested. The aim was still forced emigration; about 130,000 Jews left Germany between 1933 and 1937 and another 120,000 in 1938 and 1939, while almost no country lowered its entry restrictions.""",
            date=when(1938, 3, end=(1939, 8)), camera={"center": [14.0, 49.5], "zoom": 5.2},
            entities=[ent(*GERMANY, role="annexed Austria, the Sudetenland, Bohemia and Moravia", show=True),
                      ent(*PROT, role="created March 1939", show=True),
                      ent("Kristallnacht", "Q36756", role="pogrom of 9–10 November 1938")])
    st.state("vienna", active=True)
    st.state("prague", active=True)
    st.state("reich1939", active=True)

    st.step("poland", "Invasion of Poland", "September 1939 – 1940", """Germany invaded Poland on 1 September 1939. Einsatzgruppen followed the army, and around 50,000 Polish and Polish Jewish leaders and intellectuals were arrested or executed. Germany gained control of 1.7 million Jews in Poland, synagogues were burned, and thousands fled or were expelled into the Soviet occupation zone; the Soviet Union had invaded from the east on 17 September. In the General Government adult Jews were put to forced labour in October and ordered to wear white armbands in November. The Auschwitz camp was established in 1940 to hold Polish intelligentsia not killed in the purges; plans to concentrate Jews in the Lublin district were abandoned in early 1940.""",
            date=when(1939, 9, end=(1940, 5)), camera={"center": [19.5, 51.5], "zoom": 5.4},
            entities=[ent("Invasion of Poland", "Q150812", role="opening campaign of the war"),
                      ent(*GG, role="occupation zone created in central Poland", show=True),
                      ent("Einsatzgruppen", "Q152543", role="special units following the army")])
    st.put("ez", start=list(BERLIN), at=list(WARSAW), move="march", via=[POZNAN]); conj(st)
    st.state("auschwitz", active=True)
    st.state("reich1939", active=False)

    st.step("ghettos", "The first ghettos", "1940 – spring 1941", """The first ghettos were set up in the Wartheland and the General Government in 1939 and 1940, at first on the initiative of local German administrators. Jews in Łódź were ordered into the ghetto area in February 1940, and the Warsaw Ghetto was announced in October 1940 and sealed in November; the largest were closed by fences or walls, many smaller ones were left open. Jewish councils (Judenrat) exercised some authority under German demands, and forced labour provided subsistence to many inhabitants. Deaths mounted: by mid-June 1941 about 30,000 Jews had died, 20,000 of them of starvation in the ghettos.""",
            date=when(1940, 2, end=(1941, 5)), camera={"center": [20.5, 51.8], "zoom": 6.0},
            entities=[ent(*GG, role="governed by Hans Frank, who opposed further deportations into it", show=True),
                      ent("Warsaw Ghetto", "Q154607", role="largest ghetto, announced October 1940"),
                      ent("Łódź Ghetto", "Q327895", role="from February 1940")])
    st.hide("ez")
    st.state("warsaw", active=True)
    st.state("lodz", active=True)
    st.state("ggregion", active=True)

    st.step("barbarossa", "Invasion of the Soviet Union and the first shootings", "June – August 1941", """Germany and its allies invaded the Soviet Union on 22 June 1941 as a war of extermination. Reorganised Einsatzgruppen were told to shoot Soviet officials and Jewish state and party employees, relying on locals to identify victims; local inhabitants killed as many as 50,000 Jews in pogroms, which German forces tried to incite, although their role in causing the violence is controversial. The first German mass killings targeted adult Jewish men who had worked as civil servants or in jobs requiring education. Himmler visited the killing zones in July and August, relaying orders to kill more Jews, and the killers began to murder Jewish women and children too. Executions in Lithuania peaked at about 40,000 a month in August and September.""",
            date=when(1941, 6, end=(1941, 8)), camera={"center": [26.0, 53.0], "zoom": 5.0},
            entities=[ent("Operation Barbarossa", "Q83055", role="invasion of 22 June 1941"),
                      ent(*USSR, role="invaded territory", show=True),
                      ent("Heinrich Himmler", "Q43067", role="head of the SS, visited the killing zones"),
                      ent("Einsatzgruppen", "Q152543", role="mobile killing units")])
    st.put("ez", start=list(WARSAW), at=list(KAUNAS), state="ready", move="march", via=EZ1[1:-1]); conj(st)
    st.state("kaunas", active=True)
    st.state("shooting", active=True, state="contested")  # summer 1941: Baltics, Belarus, western Ukraine only

    st.step("babiyar", "Mass shootings spread east", "September – December 1941", """The killers moved on to the whole Jewish population. Victims were marched a few kilometres from town, made to undress and shot into pits. Around 200 ghettos were set up in the occupied Soviet Union, many lasting only briefly. At Babi Yar, a ravine in Kyiv, some 33,771 Jews were murdered on 29 and 30 September 1941. Himmler mobilised 21 battalions of Order Police because the 3,000 men of the Einsatzgruppen were too few; by the end of 1941 more than 80 percent of Jews in central Ukraine, eastern Belarus, Russia, Latvia and Lithuania had been shot. Executions in Belarus peaked in October and November. Romanian soldiers killed tens of thousands of Jews from Odessa by April 1942.""",
            date=when(1941, 9, end=(1941, 12)), camera={"center": [27.5, 52.0], "zoom": 4.6},
            entities=[ent("Einsatzgruppen", "Q152543", role="supported by Order Police and Wehrmacht units"),
                      ent("Schutzstaffel", "Q44687", role="organised the killing")])
    st.put("ez", at=list(MINSK), move="march", via=EZ2[1:-1]); conj(st)
    st.state("minsk", active=True)
    st.state("riga", active=True)
    st.state("babiyar", active=True)
    st.state("odessa", active=True)
    st.state("shooting", state="peak", area=hull(KAUNAS, RIGA, MINSK, KYIV_BABI, ODESSA, CHERNIVTSI, LVIV, km=80))

    st.step("deport41", "Deportations to the east and the first gassings", "October – December 1941", """In September German Jews were required to wear a yellow star, and in October Hitler decided to deport them eastwards and ban emigration. Between mid-October and the end of 1941, 42,000 Jews from Germany and its annexed territories and 5,000 Romani from Austria were deported to Łódź, Kovno, Riga and Minsk. In late November 5,000 German Jews were shot outside Kovno and another 1,000 near Riga, before Himmler ordered an end to such massacres. Gas vans, developed from those used on psychiatric patients, were first used in November, and Chełmno in the Wartheland began killing in December 1941, the first extermination camp.""",
            date=when(1941, 10, end=(1941, 12)), camera={"center": [19.0, 53.5], "zoom": 4.9},
            entities=[ent(*GERMANY, role="organised the deportations from Berlin", show=True)])
    st.hide("ez")
    st.put("depreich", start=list(BERLIN), at=list(RIGA), move="trade", via=DEP_REICH[1:-1]); conj(st)
    st.state("chelmno", active=True)
    st.state("routereich", active=True, line=chain(DEP_REICH))

    st.step("wannsee", "Wannsee Conference", "December 1941 – January 1942", """Historians disagree about when the decision to kill all European Jews was taken. Some point to events before December 1941; others see those policies as initiatives by local leaders and place the final decision later. On 12 December 1941 Hitler told Nazi leaders that "the annihilation of the Jews must be the necessary consequence" of a world war. Reinhard Heydrich, head of the Reich Main Security Office, convened the Wannsee Conference in the Berlin suburb of Wannsee on 20 January 1942 to coordinate anti-Jewish policy. The year 1942 was the peak of the killing, with over three million Jews murdered in it according to the historian Christian Gerlach.""",
            date=when(1941, 12, end=(1942, 1)), camera={"center": [14.0, 52.5], "zoom": 6.5},
            entities=[ent("Reinhard Heydrich", "Q60039", role="convened the conference"),
                      ent("Wannsee Conference", "Q152120", role="20 January 1942")])
    st.hide("depreich")
    st.state("shooting", active=False)
    st.state("wannsee", active=True)

    st.step("reinhard", "Operation Reinhard and the extermination camps", "March – November 1942", """Belzec, the first purpose-built camp with stationary gas chambers using carbon monoxide, began killing in March 1942 and Treblinka on 23 July; with Sobibor they were the Operation Reinhard camps, and like the other extermination camps they stood on rail lines in remote places. The three camps together needed fewer than 3,000 Jewish prisoners, 1,000 Trawniki men, largely Ukrainian auxiliaries, and very few German guards. The Warsaw Ghetto was cleared between 22 July and 12 September 1942, and about 250,000 of its 350,000 inhabitants were killed at Treblinka. Roughly two million Jews of the General Government were killed from March 1942 to November 1943; about half of all Holocaust victims died by poison gas.""",
            date=when(1942, 3, end=(1942, 11)), camera={"center": [21.5, 51.5], "zoom": 5.8},
            entities=[ent("Trawniki men", "Q12162151", role="auxiliary guards and ghetto-clearing units"),
                      ent(*GG, role="main area of Operation Reinhard", show=True),
                      ent("Auschwitz", "Q7341", role="regular selections on arrival from July 1942")])
    for f in ("treblinka", "belzec", "sobibor"):
        st.state(f, active=True)
    st.state("routereich", active=False)

    st.step("west42", "Deportations from western and allied Europe", "1942", """Deportations from elsewhere in Europe were organised centrally from Berlin but depended on negotiations with allied governments and on popular responses. In 1942 nearly 100,000 Jews were deported from Belgium, France and the Netherlands; the occupiers often relied on local police to make the arrests, which limited the numbers deported. Slovakia was the first ally to hand over its Jews, arresting and deporting about 58,000 to Poland between March and October. From July 1942 transports to Auschwitz were met by selections in which about 20 to 25 percent were chosen for labour; at the other extermination camps nearly everyone was killed on arrival.""",
            date=when(1942, 3, end=(1942, 12)), camera={"center": [12.0, 49.5], "zoom": 4.2},
            entities=[ent("Schutzstaffel", "Q44687", role="ran the camps")])
    st.hide("ez")
    st.put("depwest", start=list(PARIS), at=list(AUSCHWITZ), move="trade", via=DEP_WEST[1:-1]); conj(st)
    st.state("paris", active=True)
    st.state("routewest", active=True, line=chain(DEP_WEST))

    st.step("salonica43", "1943: Salonica, ghetto liquidations and resistance", "January – October 1943", """In early 1943 45,000 Jews were deported from German-occupied northern Greece, mainly Salonica, to Auschwitz, where nearly all were killed. In March Bulgaria deported some 11,000 Jews from Bulgarian-occupied Greece and Yugoslavia, who were murdered at Treblinka, but it did not allow deportations from its prewar territory. Uprisings in the Warsaw Ghetto, Białystok and Glubokoje needed heavy weapons to suppress, and after Warsaw further ghettos and labour camps were liquidated. Prisoner uprisings closed Treblinka and Sobibor early; with Belzec they were destroyed. After Italy changed sides, Germany deported several thousand Jews from Italy and former Italian zones with limited success, and most Danish Jews escaped to Sweden.""",
            date=when(1943, 1, end=(1943, 10)), camera={"center": [20.5, 46.0], "zoom": 4.4},
            entities=[ent(*GERMANY, role="occupying northern Greece and, from September, Italy", show=True)])
    st.hide("depwest")
    st.state("warsaw", state="destroyed")
    st.put("depgr", start=list(SALONICA), at=list(AUSCHWITZ), move="trade", via=DEP_GR[1:-1]); conj(st)
    st.state("salonica", active=True)
    st.state("routewest", active=False)
    st.state("routegr", active=True, line=chain(DEP_GR))
    for f in ("treblinka", "belzec", "sobibor"):
        st.state(f, state="abandoned")

    st.step("majdanek", "Operation Harvest Festival", "3–4 November 1943", """On 3 November 1943 around 18,400 Jews were murdered at Majdanek over nine hours, the largest number killed in a death camp in one day. It was part of Operation Harvest Festival: after a series of Jewish uprisings in ghettos and extermination camps, Himmler ordered the murder of the remaining Jewish forced labourers in the Lublin District, and up to 43,000 were shot at Majdanek, Trawniki and Poniatowa on 3 and 4 November. Majdanek, at Lublin, was liberated by Soviet forces in July 1944.""",
            date=when(1943, 11, end=(1943, 11)), camera={"center": [22.0, 51.3], "zoom": 7.0},
            entities=[ent(*GG, role="its Lublin District, where the remaining Jewish forced labourers were shot", show=True)])
    st.hide("depgr")
    st.state("routegr", active=False)
    st.state("majdanek", active=True, state="peak")

    st.step("hungary", "Deportation of the Hungarian Jews", "March – July 1944", """The largest murder action after 1942 was against the Hungarian Jews. After the German occupation in March 1944, the Hungarian government cooperated closely, and between March and 9 July 1944 some 434,000 to 437,000 of 825,000 Hungarian Jews were deported by train, mostly to Auschwitz, where the great majority were murdered at once. The expropriated property served Hungarian economic goals. Those selected for labour were put to work, partly in aircraft production. About 255,000 Hungarian Jews, 29.6 percent, are estimated to have survived the war.""",
            date=when(1944, 3, end=(1944, 7)), camera={"center": [20.0, 48.5], "zoom": 5.4},
            entities=[ent("Auschwitz", "Q7341", role="destination of most transports", show=False)])
    st.put("dephu", start=list(BUDAPEST), at=list(AUSCHWITZ), move="trade", via=DEP_HU[1:-1]); conj(st)
    st.state("budapest", active=True)
    st.state("ggregion", active=False)
    st.state("routehu", active=True, line=chain(DEP_HU))

    st.step("marches", "Evacuations and death marches", "July 1944 – January 1945", """Soviet forces liberated Majdanek in July 1944. Himmler then ordered all concentration camp prisoners to be evacuated into the Reich, to deny the Allies witnesses, to keep forced labour and, he hoped, to hold hostages. At first prisoners went by train, and as the front neared they were driven on foot; those who could not keep up were shot. The last mass gassing at Auschwitz took place in November 1944, and in January most of the remaining 67,000 prisoners were sent westwards on a death march. Although there was no systematic killing of Jews on the marches, around 70,000 to 100,000 Jews died in the last months of the war.""",
            date=when(1944, 7, end=(1945, 1)), camera={"center": [17.5, 50.5], "zoom": 6.0},
            entities=[ent("Heinrich Himmler", "Q43067", role="ordered the evacuation"),
                      ent("Auschwitz", "Q7341", role="evacuated from mid-1944")])
    st.hide("dephu")
    st.state("routehu", active=False)
    st.put("march", start=list(AUSCHWITZ), at=list(WEST_MARCH), move="march", via=DEATH_MARCH[1:-1]); conj(st)
    st.state("routemarch", active=True, line=chain(DEATH_MARCH))
    st.state("majdanek", state="recovered")  # liberated by Soviet forces, July 1944

    st.step("liberation", "Liberation", "January – May 1945", """Soviet troops reached Auschwitz on 27 January 1945 and found a few thousand inmates still in the camp. In January more than 700,000 people were held in the camp system, of whom as many as a third died before the end of the war. Camps inside Germany, to which marching prisoners had been driven, were liberated during the Western Allied invasion; Dachau's main camp, opened in 1933, was liberated by U.S. forces on 29 April. The liberators found corpses that had to be bulldozed into mass graves. Germany's surrender ended the war in Europe in May 1945.""",
            date=when(1945, 1, end=(1945, 5)), camera={"center": [15.0, 50.0], "zoom": 5.0},
            entities=[ent(*GERMANY, role="collapsed in May 1945", show=True),
                      ent("World War II", "Q362", role="the wider war")])
    st.state("auschwitz", state="recovered")
    st.state("dachau", state="recovered")
    st.hide("march")
    st.state("routemarch", active=False)

    st.step("reckoning", "Counting the dead and the trials", "1945–1946", """Around six million Jews were killed, a conservative estimate being 5.7 million; about half were from Poland and 2.6 million came from within the 1941 Soviet borders. Around 1.3 million Jews who had lived under Nazi rule or in Germany's allied states survived. Non-Jewish civilian and prisoner victims are estimated by Gerlach at 6 to 8 million and by Gilbert at more than 10 million. In 1945 and 1946 the International Military Tribunal tried 23 Nazi leaders. Of 106,000 people investigated in Germany, only 6,500 were sentenced, according to Willi Dressen. Eichmann was tried in Israel in 1961; Holocaust memory, long confined largely to survivors, peaked in the 1990s.""",
            date=when(1945, 5, end=(1946, 12)), camera={"center": [18.0, 50.0], "zoom": 4.2},
            entities=[ent("Auschwitz", "Q7341", role="symbol of the genocide")])
    st.state("nuremberg", active=True, state="founded")

    features = [
        city("berlin", BERLIN, "Berlin", name="Berlin", qid="Q64"),
        city("nuremberg", NUREMBERG, "Nuremberg"),
        city("vienna", VIENNA, "Vienna", name="Vienna", qid="Q1741"),
        city("prague", PRAGUE, "Prague"),
        city("warsaw", WARSAW, "Warsaw Ghetto", name="Warsaw Ghetto", qid="Q154607"),
        city("lodz", LODZ, "Łódź Ghetto", name="Łódź Ghetto", qid="Q327895"),
        city("kaunas", KAUNAS, "Kaunas", name="Kaunas", qid="Q4115712"),
        city("riga", RIGA, "Riga", name="Riga", qid="Q1773"),
        city("minsk", MINSK, "Minsk", name="Minsk", qid="Q2280"),
        city("odessa", ODESSA, "Odessa", name="Odessa", qid="Q1874"),
        city("salonica", SALONICA, "Salonica", name="Salonica", qid="Q17151"),
        city("budapest", BUDAPEST, "Budapest", name="Budapest", qid="Q1781"),
        city("paris", PARIS, "Paris"),
        site("dachau", DACHAU, "Dachau", "Dachau concentration camp", "Q151198"),
        site("auschwitz", AUSCHWITZ, "Auschwitz", "Auschwitz", "Q7341"),
        site("treblinka", TREBLINKA, "Treblinka", "Treblinka extermination camp", "Q152010"),
        site("belzec", BELZEC, "Belzec", "Belzec extermination camp", "Q160143"),
        site("sobibor", SOBIBOR, "Sobibor", "Sobibor extermination camp", "Q152658"),
        site("chelmno", CHELMNO, "Chełmno", "Chełmno extermination camp", "Q160152"),
        site("majdanek", MAJDANEK, "Majdanek", "Majdanek concentration camp", "Q160135"),
        site("babiyar", KYIV_BABI, "Babi Yar, 29–30 Sep 1941", "Babi Yar", "Q48766"),
        site("wannsee", WANNSEE, "Wannsee House, 20 Jan 1942", "Wannsee Conference", "Q152120"),
        march("routereich", "Deportations from Berlin to Riga, 1941 (reconstructed)", chain(DEP_REICH), route_kind="campaign"),
        march("routewest", "Deportations from France to Auschwitz, 1942 (reconstructed)", chain(DEP_WEST), route_kind="campaign"),
        march("routegr", "Deportations from Salonica to Auschwitz, 1943 (reconstructed)", chain(DEP_GR), route_kind="campaign"),
        march("routehu", "Deportations from Hungary to Auschwitz, 1944 (reconstructed)", chain(DEP_HU), route_kind="campaign"),
        march("routemarch", "Death march from Auschwitz, January 1945 (heading only)", chain(DEATH_MARCH), route_kind="campaign"),
        region("reich1939", "extent", "Germany with annexed Austria, Sudetenland, Bohemia and Moravia (approximate)",
               [list(p) for p in REICH_1939], side="reich"),
        region("ggregion", "extent", "General Government and Wartheland ghetto area (approximate)",
               hull(WARSAW, LODZ, LUBLIN, KRAKOW, km=40), side="reich"),
        region("shooting", "front", "Zone of mass shootings, 1941 (approximate)",
               hull(KAUNAS, RIGA, MINSK, ZHYTOMYR, CHERNIVTSI, LVIV, km=60), side="reich"),
    ]
    return st.doc(
        schema=3, slug="the-holocaust", kind="event",
        entity={"name": "The Holocaust", "wikidata": "Q2763"},
        title="The Holocaust, 1933–1945", date_label="1933–1945", year=1933,
        period={"start": {"year": 1933, "month": 1}, "end": {"year": 1946, "month": 12}},
        camera={"center": [20.0, 50.5], "zoom": 3.6},
        intro="""The Holocaust was the genocide of European Jews during World War II. From 1941 to 1945 Nazi Germany and its collaborators murdered around six million Jews across German-occupied Europe, about two-thirds of Europe's Jewish population. The killing was carried out chiefly by mass shootings in Eastern Europe and by poison gas in the extermination camps in occupied Poland, among them Auschwitz-Birkenau, Treblinka, Belzec, Sobibor, Chełmno and Majdanek. It followed years of persecution in Germany after the Nazi seizure of power in 1933, then ghettos in occupied Poland, and was ended by the Allied advance in 1944 and 1945. This replay follows the persecution as it spread, the killing sites and deportation routes, and the end of the camps. Millions of other civilians and prisoners of war were killed in parallel Nazi persecutions.""",
        outcome="About six million Jews were killed; some 1.3 million who had lived under Nazi rule or in Germany's allied states survived, and a series of trials began in 1945.",
        uncertainty="""The deportation and death-march routes are reconstructed between their origins and destinations: Berlin, Paris and Budapest stand in for Germany, France and Hungary, and the route from Salonica through Budapest is a guess. The Einsatzgruppen track is schematic, as several groups operated at once. The 1941 shooting zone and the ghetto area are approximate, and the 1939 outline of Germany leaves out East Prussia. Historians disagree on when the decision to murder all European Jews was taken: some place it before December 1941, others see the earlier measures as initiatives by local leaders and the final decision as later. Also debated are the perpetrators' motives, how far German forces caused the 1941 pogroms, whether bombing the camps or rail lines would have changed the outcome, and whether the Holocaust grew out of Western civilization or was an aberration from it. The death toll is around six million, a conservative estimate 5.7 million; the Hungarian deportees are counted as 434,000 or 437,000; non-Jewish victims at 6 to 8 million (Gerlach) or over 10 million (Gilbert). The Warsaw Ghetto held 350,000 Jews before the 1942 deportations but up to 460,000 at its height. Operation Harvest Festival is put at 39,000 to 43,000 victims and called the largest massacre of Jews by German, or by Axis, forces; the Odessa massacre of October 1941, of more than 50,000 Jews by Romanian (or German and Romanian) troops, was larger.""",
        legend=[{"swatch": "#7f1d1d", "label": "Regions under German control or killing zones (approximate)", "style": "fill"},
                {"swatch": "#334155", "label": "Deportation and march routes (reconstructed)", "style": "line"},
                {"swatch": "#111827", "label": "Camps, ghettos, killing sites", "style": "dot"}],
        sources=[{"title": "The Holocaust — Wikipedia", "url": "https://en.wikipedia.org/wiki/The_Holocaust", "kind": "web"},
                 {"title": "Babi Yar — Wikipedia", "url": "https://en.wikipedia.org/wiki/Babi_Yar", "kind": "web"},
                 {"title": "Dachau concentration camp — Wikipedia", "url": "https://en.wikipedia.org/wiki/Dachau_concentration_camp", "kind": "web"},
                 {"title": "Operation Harvest Festival — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Harvest_Festival", "kind": "web"},
                 {"title": "History of the Jews in Bulgaria — Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_the_Jews_in_Bulgaria", "kind": "web"},
                 {"title": "Wannsee Conference — Wikipedia", "url": "https://en.wikipedia.org/wiki/Wannsee_Conference", "kind": "web"},
                 {"title": "Łódź Ghetto — Wikipedia", "url": "https://en.wikipedia.org/wiki/%C5%81%C3%B3d%C5%BA_Ghetto", "kind": "web"},
                 {"title": "Warsaw Ghetto — Wikipedia", "url": "https://en.wikipedia.org/wiki/Warsaw_Ghetto", "kind": "web"},
                 {"title": "Auschwitz concentration camp — Wikipedia", "url": "https://en.wikipedia.org/wiki/Auschwitz_concentration_camp", "kind": "web"},
                 {"title": "Treblinka extermination camp — Wikipedia", "url": "https://en.wikipedia.org/wiki/Treblinka_extermination_camp", "kind": "web"},
                 {"title": "Protectorate of Bohemia and Moravia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Protectorate_of_Bohemia_and_Moravia", "kind": "web"},
                 {"title": "World War II — Wikipedia", "url": "https://en.wikipedia.org/wiki/World_War_II", "kind": "web"}],
        sides=[{"id": "reich", "name": "Nazi Germany and its collaborators", "color": "#7f1d1d",
                "polity": {"name": GERMANY[0], "wikidata": GERMANY[1]}},
               {"id": "victims", "name": "Deported and persecuted communities", "color": "#475569"}],
        units=[{"id": "ez", "side": "reich", "kind": "army", "label": "Einsatzgruppen and police units"},
               {"id": "depreich", "side": "victims", "kind": "group", "label": "Deportation from Germany, 1941"},
               {"id": "depwest", "side": "victims", "kind": "group", "label": "Deportation from France, 1942"},
               {"id": "depgr", "side": "victims", "kind": "group", "label": "Deportation from Salonica, 1943"},
               {"id": "dephu", "side": "victims", "kind": "group", "label": "Deportation from Hungary, 1944"},
               {"id": "march", "side": "victims", "kind": "group", "label": "Death march, January 1945"}],
        features=features,
    )
