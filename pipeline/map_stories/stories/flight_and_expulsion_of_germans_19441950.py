"""Flight and expulsion of Germans, 1944-1950 — map story builder (schema 3, migration).
Sources: Wikipedia 'Flight and expulsion of Germans during and after World War II' (Q1536279), read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points (places tool); polities and the Potsdam Conference from the brief's checked links.
Reconstructed (conjectural): all routes and arrows, the Oder-Neisse territory and Sudeten area hulls, unit positions."""
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

KON = (20.51, 54.71)      # Königsberg
PILLAU = (19.90, 54.64)
DANZIG = (18.65, 54.35)
KOLBERG = (15.58, 54.18)
STETTIN = (14.55, 53.43)
WROCLAW = (17.04, 51.11)
DRESDEN = (13.74, 51.05)
GORLITZ = (14.99, 51.15)
BERLIN = (13.40, 52.52)
HAMBURG = (10.00, 53.55)
MUNICH = (11.58, 48.14)
PRAGUE = (14.42, 50.09)
USTI = (14.04, 50.66)
CHEB = (12.37, 50.08)
POSTOLOPRTY = (13.70, 50.36)
LAMBINOWICE = (17.56, 50.54)
BUDAPEST = (19.04, 47.50)
NOVISAD = (19.84, 45.26)
GAKOVO = (19.00, 45.90)
KOCEVJE = (14.86, 45.64)
MARIBOR = (15.65, 46.56)
VIENNA = (16.37, 48.21)
COPEN = (12.57, 55.68)
GUSTLOFF = (17.4213, 55.0729)   # wreck of the Wilhelm Gustloff, Q155014 P625
POTSDAM = (13.07, 52.42)   # Potsdam Conference P625

EAST_PR = ("East Prussia", "Q103801")
POLAND = ("Polish People's Republic", "Q211274")
USSR = ("Soviet Union", "Q15180")
REDARMY = ("Red Army", "Q251395")
GERMANY = ("Germany", None)
POTSDAM_C = ("Potsdam Conference", "Q151187")
POTSDAM_A = ("Potsdam Agreement", "Q277476")

TREK = [KON, DANZIG, KOLBERG]
# At sea: south of Bornholm, along the Scanian coast, round Falsterbo and up the Øresund.
SEA = [PILLAU, (17.5, 55.2), (15.0, 54.85), (12.72, 55.30), (12.72, 55.55), (12.68, 55.69), COPEN]
SIL = [WROCLAW, (15.5, 51.1), DRESDEN]
SUD = [USTI, DRESDEN]
PL_TR = [WROCLAW, GORLITZ, BERLIN]
CZ_TR = [PRAGUE, CHEB, MUNICH]
YU_OUT = [GAKOVO, VIENNA, MUNICH]

# Former German territory east of the Oder-Neisse line, 1937 borders, drawn through
# border towns on the German side (places tool): Pomerania, Neumark and Silesia,
# then East Prussia. The pre-war Polish corridor, Poznań and Katowice stay outside.
OTL_AREA = merge_rings(
    [[14.25, 53.91], [15.58, 54.18], [16.86, 54.58], [17.56, 54.76], [17.74, 54.53],    # Świnoujście, Kołobrzeg, Ustka, Łeba, Lębork
     [17.49, 54.17], [17.36, 53.66], [17.04, 53.36], [16.74, 53.15], [16.01, 52.88],    # Bytów, Człuchów, Złotów, Piła, Krzyż
     [15.81, 52.24], [15.83, 52.17], [16.32, 51.80], [16.54, 51.67], [17.28, 51.53],    # Zbąszynek, Babimost, Wschowa, Góra, Milicz
     [17.72, 51.31], [18.21, 50.97], [18.42, 50.88], [18.44, 50.73], [18.52, 50.46],    # Syców, Kluczbork, Olesno, Dobrodzień, Toszek
     [18.92, 50.35], [18.67, 50.29], [18.22, 50.09], [17.83, 50.20], [17.58, 50.32],    # Bytom, Gliwice, Racibórz, Głubczyce, Prudnik
     [17.38, 50.32], [17.01, 50.46], [16.87, 50.44], [16.67, 50.15], [16.24, 50.44],    # Głuchołazy, Paczków, Złoty Stok, Międzylesie, Kudowa
     [16.40, 50.50], [16.43, 50.55], [16.19, 50.67], [16.00, 50.71], [15.45, 50.81],    # Radków, Tłumaczów, Mieroszów, Lubawka, Szklarska Poręba
     [15.31, 50.92], [14.99, 51.16], [14.75, 51.55], [14.74, 51.96], [14.57, 52.36],    # Świeradów, Zgorzelec, Łęknica, Gubin, Słubice
     [14.65, 52.59], [14.20, 52.88], [14.49, 53.25], [14.38, 53.49], [14.28, 53.73]],   # Kostrzyn, Cedynia, Gryfino, Dobra, Nowe Warpno
    [[19.45, 54.38], [19.89, 54.64], [20.48, 54.96], [21.89, 55.08], [22.03, 55.04],    # Krynica Morska, Baltiysk, Zelenogradsk, Sovetsk, Neman
     [22.85, 54.78], [22.69, 54.45], [22.56, 54.29], [22.49, 54.04], [22.43, 53.70],    # Kutuzovo, Vištytis, Dubeninki, Olecko, Prostki
     [22.06, 53.61], [20.95, 53.40], [20.43, 53.36], [19.56, 53.60], [19.26, 53.61],    # Biała Piska, Wielbark, Nidzica, Iława, Kisielice
     [18.93, 53.73], [19.04, 54.03], [19.44, 54.20]],                                   # Kwidzyn, Malbork, Elbląg
)
CZ_AREA = hull((12.37, 50.08), (15.05, 50.77), USTI, (17.9, 49.94), (14.3, 48.8), (16.05, 48.85), km=25)


def build() -> dict:
    st = Story()

    st.step("evacuation", "Evacuation orders and the first flight", "Mid-1944 to the end of 1944", """
        As the Red Army advanced westward, many Germans feared the coming Soviet occupation. Most knew of Soviet reprisals against German civilians, and Soviet soldiers committed numerous rapes and other crimes; news of atrocities such as the Nemmersdorf massacre was exaggerated and spread by Nazi propaganda. Nazi authorities had prepared evacuation plans, but in most cases these were delayed until Soviet forces had already advanced into the areas, because evacuation was treated as defeatism and many functionaries enforced Hitler's no-retreat orders. The first exodus, both spontaneous flight and organised evacuation, began in mid-1944.""",
            date=when(1944, 7, end=(1944, 12)), camera={"center": [19.5, 53.0], "zoom": 4.6},
            entities=[ent(*EAST_PR, role="eastern province", show=True),
                      ent(*REDARMY, role="advancing army"), ent(*GERMANY, role="destination")])
    st.state("kon", active=True)
    st.state("danzig", active=True)
    st.put("uep", at=list(KON))
    st.note(offset(KON, east=50_000, north=-60_000), "Evacuation begins, mid-1944", "event")

    st.step("hungary", "Hungary: an order from outside", "December 1944 to early 1945", """
        In Hungary the removal of ethnic Germans was ordered from outside the country: on 22 December 1944 the Soviet commander-in-chief ordered it, and in February 1945 the Allied Control Commission told the Hungarian interior ministry to list all ethnic Germans. About 60,000 had already fled, among them roughly 20,000 evacuated to Austria by the Volksbund. The Schieder commission reported that 30,000 to 35,000 civilians and 30,000 prisoners of war were taken from Hungary to the Soviet Union for forced labour.""",
            date=when(1944, 12, end=(1945, 3)), camera={"center": [19.0, 47.5], "zoom": 5.4},
            entities=[ent(*USSR, role="ordered the expulsions", show=True), ent(*REDARMY, role="army in the country")])
    st.state("budapest", active=True)
    st.hide("uep")
    st.note(offset(BUDAPEST, east=80_000, north=-80_000), "Order of 22 Dec 1944", "event")

    st.step("winter-flight", "The winter flight and Operation Hannibal", "January 1945", """
        In the winter the flight turned chaotic: kilometre-long queues of refugees pushed carts through the snow to stay ahead of the Red Army, treks within reach of Soviet forces were targeted by low-flying aircraft, and some people were crushed by tanks. The German Federal Archive put civilian deaths in the flight and evacuation at 100,000 to 120,000, while the Polish historians Sienkiewicz and Hryciuk give 600,000 to 1.2 million. Ships carried soldiers and civilians from the Baltic coast in Operation Hannibal. In January 1945 a Soviet submarine sank the Wilhelm Gustloff, killing about 9,000 people.""",
            date=when(1945, 1, end=(1945, 2)), camera={"center": [17.5, 52.8], "zoom": 4.4},
            entities=[ent(*REDARMY, role="advancing army"), ent("Operation Hannibal", "Q695666", role="sea evacuation"),
                      ent(*EAST_PR, show=True)])
    st.state("trek", active=True, line=chain(TREK))
    st.state("silesia", active=True, line=chain(SIL))
    st.state("wroclaw", active=True)
    st.state("kolberg", active=True)
    st.put("uep", at=list(KOLBERG), move="migrate", via=[DANZIG])
    conj(st)
    st.put("usil", start=list(WROCLAW), at=list(DRESDEN), move="migrate", via=[(15.5, 51.1)])
    conj(st)
    st.put("uship", at=list(PILLAU))
    st.note(list(GUSTLOFF), "Wilhelm Gustloff sunk, ~9,000 dead", "death")

    st.step("denmark", "Refuge by sea in Denmark", "February to May 1945", """
        From February to May 1945 up to 250,000 Germans, mainly from East Prussia, Pomerania and the Baltic states, travelled by sea to Denmark. They were refugees from the east of Germany, not expellees, and Danes of German ethnicity were not expelled. France had kept later-arriving expellees out of its zone, but in December 1946 it took German refugees from Denmark into it, a humanitarian act that saved many lives, given the high death toll German refugees faced in Denmark. In 1945, 13,492 German refugees died there, among them 7,000 children under five.""",
            date=when(1945, 2, end=(1945, 5)), camera={"center": [14.5, 54.8], "zoom": 5.0},
            entities=[ent(*GERMANY, role="refugees' home country; they sailed to Denmark")])
    st.state("sea", active=True, line=sea_chain(SEA))
    st.state("copen", active=True)
    st.put("uship", at=list(COPEN), move="sail", via=SEA[1:-1])
    conj(st)

    st.step("yugoslavia", "Yugoslavia: reprisals and village camps", "March 1945 to 1948", """
        Before the war about 500,000 German speakers, mostly Danube Swabians, lived in Yugoslavia, and a majority fled with the retreating German forces. After the liberation the Yugoslav Partisans took revenge on the roughly 200,000 who remained for the wartime atrocities of Nazi Germany, in which many ethnic Germans had taken part. After March 1945 villages such as Gakowa became labour camps: 166,970 ethnic Germans were interned and 48,447 died, and the camps closed in March 1948. West German figures of 135,800 civilian deaths were later revised to about 58,000 by a study published by the ethnic Germans of Yugoslavia.""",
            date=when(1945, 3, end=(1948, 3)), camera={"center": [17.5, 46.3], "zoom": 5.0},
            entities=[ent("Yugoslav Partisans", "Q155198", role="took revenge after the liberation")])
    st.state("gakovo", active=True)
    st.hide("uship")
    st.state("novisad", active=True)
    st.put("uyu", start=list(NOVISAD), at=list(GAKOVO), move="migrate")
    conj(st)
    st.note(offset(MARIBOR, east=-30_000, north=-45_000), "Slovenia: most remaining Germans expelled, May 1945", "event")

    st.step("czech-wild", "Czechoslovakia: the irregular expulsions", "May to August 1945", """
        According to the Schieder commission, 4.5 million German civilians were in Bohemia and Moravia in May 1945, including 1.6 million refugees from Poland. Between 700,000 and 800,000 were affected by irregular expulsions from May to August, encouraged by Czechoslovak politicians and generally ordered by local authorities, mostly carried out by armed volunteers and the army. Edvard Beneš's decree of 19 May 1945 termed Germans and Hungarians "unreliable for the state", clearing a way for confiscations and expulsions. At Postoloprty at least 800 German civilians were killed on 3 to 7 June, and at Ústí nad Labem Germans were lynched on 31 July.""",
            date=when(1945, 5, end=(1945, 8)), camera={"center": [14.5, 50.0], "zoom": 5.6},
            entities=[ent("Edvard Beneš", "Q152274", role="Czechoslovak president")])
    st.state("sudeten", active=True, area=CZ_AREA)
    st.state("sud-route", active=True, line=chain(SUD))
    st.state("usti", active=True)
    st.hide("uyu")
    st.state("postoloprty", active=True)
    st.put("ucz", start=list(USTI), at=list(DRESDEN), move="migrate")
    conj(st)

    st.step("recrossing", "Return attempts and closed rivers", "May to June 1945", """
        When fighting ended many refugees tried to go home. Before 1 June 1945 about 400,000 people crossed the Oder and Neisse eastward, until Soviet and Polish communist authorities closed the crossings, and another 800,000 entered Silesia through Czechoslovakia. Most German men remaining east of the Oder-Neisse line were held by the Soviet military in detention camps pending NKVD verification, and Nazi party members and officials were sent to the USSR for forced labour. Polish communist military authorities began expelling Germans before Potsdam, aiming at an ethnically homogeneous Poland.""",
            date=when(1945, 5, end=(1945, 6)), camera={"center": [18.0, 53.0], "zoom": 4.6},
            entities=[ent(*POLAND, role="took over administration", show=True), ent(*USSR, role="occupied the territory", show=True)])
    st.state("otl", active=True, area=OTL_AREA)
    st.state("gorlitz", active=True)

    st.step("potsdam", "The Potsdam decision", "17 July to 2 August 1945", """
        At Potsdam the American, British and Soviet leaders, Truman, Churchill and then Attlee, and Stalin, placed the territory east of the Oder-Neisse line under Polish and Soviet administration pending a final peace treaty, and recognised that the transfer of Germans remaining in Poland, Czechoslovakia and Hungary would have to be undertaken. The text said any transfers should be orderly and humane. France did not take part and later held that it had not approved the expulsions. Germans in the territories had their property confiscated under decrees issued in Poland in 1945.""",
            date=when(1945, 7, end=(1945, 8)), camera={"center": [15.0, 52.0], "zoom": 5.0},
            entities=[ent(*POTSDAM_C, role="conference", show=False), ent(*POTSDAM_A, role="agreement"),
                      ent("Winston Churchill", "Q8016", role="British prime minister until replaced by Attlee"),
                      ent("Clement Attlee", "Q129006", role="British prime minister from late July 1945"),
                      ent("Joseph Stalin", "Q855", role="Soviet leader"),
                      ent("Harry S. Truman", "Q11613", role="US president"),
                      ent(*POLAND, show=True)])
    st.state("potsdam", active=True)
    st.state("berlin", active=True)

    st.step("poland", "Poland and the eastern territories", "August 1945 to 1946", """
        A 2005 Polish Academy of Sciences study put the Germans remaining under Polish control in mid-1945 at 4.5 to 4.6 million, of whom 3,155,000 had been transported to Germany and 1,043,550 naturalised by 1950. The Schieder commission instead gave 5,650,000 in mid-1945, 3,500,000 expelled and 910,000 still in Poland by 1950. About 200,000 were held in camps such as Łambinowice and Potulice; Sienkiewicz and Hryciuk put deaths at 15,000 to 60,000, the German Federal Archives at over 60,000. The Federal Statistical Office estimated that 250,000 Germans remained in northern East Prussia in mid-1945.""",
            date=when(1945, 8, end=(1946, 12)), camera={"center": [16.0, 52.0], "zoom": 5.0},
            entities=[ent(*POLAND, role="administered the territory", show=True), ent(*USSR, role="administered northern East Prussia", show=True),
                      ent("Lower Silesia Province", "Q700812", role="Prussian province"),
                      ent("Upper Silesia Province", "Q704495", role="Prussian province")])
    st.state("pl-transport", active=True, line=chain(PL_TR))
    st.state("lambinowice", active=True)
    st.hide("usil")
    st.put("upl", start=list(WROCLAW), at=list(BERLIN), move="migrate", via=[GORLITZ])
    conj(st)
    st.note(offset(LAMBINOWICE, east=60_000, north=45_000), "Internment camps, e.g. Łambinowice", "event")

    st.step("arrival", "Arrival in a ruined Germany", "Winter 1945 to 1946", """
        By the end of 1945, according to Hans Henning and Eva Hahn, 4.5 million Germans who had fled or been expelled were under Allied control. In the harsh winter of 1945-46 arriving trains carried "the dead and dying in each carriage". France, which had not attended Potsdam, kept later-arriving expellees out of its zone, and the Soviets offered little cooperation, so the Americans and British had to absorb the expellees. The Soviets neglected their supply obligations, and the US stopped its deliveries to them on 3 May 1946. Housing shortages lasted until the 1960s, easing only with the West German boom of the 1950s.""",
            date=when(1945, 12, end=(1946, 3)), camera={"center": [11.5, 51.5], "zoom": 5.0},
            entities=[ent(*GERMANY, role="receiving country, in Allied zones")])
    st.state("hamburg", active=True)
    st.state("munich", active=True)

    st.step("czech-transfer", "Organised transfers from Czechoslovakia", "January to October 1946", """
        Transfers under the Potsdam agreements ran from January to October 1946: 1.9 million ethnic Germans were expelled to the American zone and more than 1 million to the Soviet zone. About 250,000 were allowed to remain, and the Schieder commission reported that Sudeten Germans considered essential to the economy were held as forced labourers; the Czechs counted 165,790 Germans remaining in December 1955. The West German government put deaths at 273,000; in 1995 a joint German and Czech commission of historians found such estimates overstated and gave 15,000 to 30,000, and the German Red Cross search service confirmed 18,889.""",
            date=when(1946, 1, end=(1946, 10)), camera={"center": [13.0, 49.8], "zoom": 5.4},
            entities=[ent("Edvard Beneš", "Q152274", role="Czechoslovak president")])
    st.state("cz-transport", active=True, line=chain(CZ_TR))
    st.state("prague", active=True)
    st.hide("ucz")
    st.put("ucz2", start=list(PRAGUE), at=list(MUNICH), move="migrate", via=[CHEB])
    conj(st)

    st.step("last-wave", "Camps close and last departures", "1947 to January 1950", """
        From 1947 more than 100,000 survivors of the Soviet occupation of northern East Prussia, now Kaliningrad Oblast, were evacuated to Germany, according to the Federal Statistical Office. Between 24 August and 26 October 1948, 21 transports carried 42,094 Germans from Kaliningrad Oblast to the Soviet occupation zone, and the last remaining Germans there were expelled between November 1949 (1,401 people) and January 1950 (7 people). In March 1948 the Yugoslav camp system closed, and survivors were allowed to leave for Germany; by 1950, 150,000 Germans from Yugoslavia were classified as expelled in Germany, 150,000 in Austria, 10,000 in the United States and 3,000 in France.""",
            date=when(1947, 1, end=(1950, 1)), camera={"center": [16.0, 48.5], "zoom": 4.6},
            entities=[ent(*USSR, role="ruled northern East Prussia", show=True)])
    st.state("yu-out", active=True, line=chain(YU_OUT))
    st.hide("uyu")
    st.put("uyu2", start=list(GAKOVO), at=list(MUNICH), move="migrate", via=[VIENNA])
    conj(st)

    st.step("tally", "The numbers by 1950", "1950", """
        By 1950 about 12 million German citizens and ethnic Germans had moved from Eastern and Central Europe into Allied-occupied Germany and Austria, about seven million from the former eastern territories and about three million from Czechoslovakia. The West German government estimated 14.6 million, including children of expellees, people who had settled in Nazi-conquered lands and later migrants. Poland retained 170,000 Germans as indispensable until 1956. Opole Silesia's citizens who declared Polish ethnicity were allowed to remain.""",
            date=when(1950, 1, end=(1950, 12)), camera={"center": [15.0, 51.0], "zoom": 4.0},
            entities=[ent(*GERMANY, role="destination", show=True), ent(*POLAND, show=True)])

    st.step("dead", "Counting the dead", "1950 to 1995", """
        The death toll is disputed. The West German Statistisches Bundesamt gave 2,225,000 in 1958, and the Schieder commission about 2.3 million. A Federal Archives study finished in 1974 and kept secret until 1989 arrived at 600,000; its authors said it counted only deaths caused by violent acts and inhumanities, not post-war deaths from malnutrition and disease. In 1994 Rüdiger Overmans judged the government studies unreliable and found more arguments for the lower figures than for the higher. In 1995 a German and Czech commission of historians put deaths in Czechoslovakia at 15,000 to 30,000.""",
            date=when(1950, 1, end=(1995, 12)), camera={"center": [15.0, 51.0], "zoom": 4.0},
            entities=[ent(*GERMANY, show=True)])

    features = [
        city("kon", KON, "Königsberg", name="Königsberg"),
        city("danzig", DANZIG, "Danzig (Gdańsk)", name="Gdańsk", kind="port"),
        city("kolberg", KOLBERG, "Kolberg (Kołobrzeg)", name="Kołobrzeg", kind="port"),
        city("copen", COPEN, "Copenhagen", name="Copenhagen", kind="port"),
        city("wroclaw", WROCLAW, "Breslau (Wrocław)", name="Wrocław"),
        city("budapest", BUDAPEST, "Budapest", name="Budapest"),
        city("novisad", NOVISAD, "Novi Sad", name="Novi Sad"),
        city("usti", USTI, "Aussig (Ústí nad Labem)", name="Ústí nad Labem"),
        city("prague", PRAGUE, "Prague", name="Prague"),
        city("berlin", BERLIN, "Berlin", name="Berlin"),
        city("hamburg", HAMBURG, "Hamburg", name="Hamburg", kind="port"),
        city("munich", MUNICH, "Munich", name="Munich"),
        city("gorlitz", GORLITZ, "Görlitz, on the Neisse", name="Görlitz"),
        site("potsdam", POTSDAM, "Potsdam Conference, 1945", "Potsdam Conference", "Q151187"),
        site("postoloprty", POSTOLOPRTY, "Postoloprty massacre", "Postoloprty", None),
        site("lambinowice", LAMBINOWICE, "Łambinowice (Lamsdorf) camp", "Łambinowice", None),
        site("gakovo", GAKOVO, "Gakowa village camp", "Gakovo", None),
        march("trek", "Overland flight from East Prussia, 1945", chain(TREK), route_kind="migration"),
        march("silesia", "Flight from Silesia, 1945", chain(SIL), route_kind="migration"),
        march("sea", "Sea evacuation to Denmark, 1945", sea_chain(SEA), route_kind="voyage"),
        march("sud-route", "Irregular expulsions from northern Bohemia, 1945", chain(SUD), route_kind="migration"),
        march("pl-transport", "Organised transports from Silesia, 1946-", chain(PL_TR), route_kind="migration"),
        march("cz-transport", "Transports from Czechoslovakia, 1946", chain(CZ_TR), route_kind="migration"),
        march("yu-out", "Departure of Yugoslav Germans, after 1948", chain(YU_OUT), route_kind="migration"),
        region("otl", "front", "Former German territory east of the Oder-Neisse line (approximate)", OTL_AREA, side="pl"),
        region("sudeten", "affected", "Bohemia and Moravia (approximate)", CZ_AREA, side="de"),
    ]
    for f in features:
        if f["id"] in ("otl", "sudeten"):
            f["conjectural"] = True
    return st.doc(
        schema=3, slug="flight-and-expulsion-of-germans-19441950", kind="migration",
        entity={"name": "Flight and expulsion of Germans during and after World War II", "wikidata": "Q1536279"},
        title="Flight and expulsion of Germans, 1944-1950", date_label="1944–1950", year=1944,
        period={"start": {"year": 1944, "month": 7}, "end": {"year": 1995, "month": 12}},
        camera={"center": [17.0, 51.0], "zoom": 4.2},
        intro="""From mid-1944 to 1950 about 12 million German citizens and ethnic Germans moved from Eastern and Central Europe into Allied-occupied Germany and Austria; the West German government estimated 14.6 million. About seven million came from the former eastern territories handed to Poland and the Soviet Union and about three million from Czechoslovakia, with others from pre-war Poland, Hungary, Romania, Yugoslavia and the Baltic states. The removals came in three overlapping phases: organised evacuation by the Nazi state before the Red Army, disorganised flight after the surrender, and a more organised expulsion, or ethnic cleansing, after the Potsdam Agreement. This story follows them with approximate routes and areas.""",
        outcome="By 1950 about 12 million people had fled or been expelled; the death toll is still disputed, with estimates from 500,000 to the 2 to 2.5 million the German government maintains.",
        uncertainty="""All routes, arrows, unit positions and both drawn areas (former German territory east of the Oder-Neisse line; Bohemia and Moravia) are approximate. Totals differ: about 12 million against the West German government's 14.6 million, which counts children of expellees and later migrants. On the death toll, the German government maintains 2 to 2.5 million; Overmans finds the government studies unreliable, Ingo Haar puts all reasonable estimates at 500,000 to 600,000 and rejects the view that this figure leaves out deaths from hunger and disease, and Hans Henning and Eva Hahn call the 2 million figure a myth. Former Nazi party members were among the 1958 West German study's authors, and Theodor Schieder, head of the Schieder commission, had been one. For Czechoslovakia the 1995 commission gave 15,000 to 30,000 against 273,000 earlier. Flight deaths range from 100,000 to 120,000 (Federal Archive) to 600,000 to 1.2 million (Sienkiewicz and Hryciuk), and Polish Academy and Schieder figures for Poland differ. The sea evacuation to Denmark is dated both 23 January to 5 May and February to May 1945. Deportations west from Soviet-ruled areas are given as lasting to the end of 1947, while transports left Kaliningrad Oblast for the Soviet zone in August to October 1948 and its last Germans were expelled by January 1950. The events are classified as population transfer or ethnic cleansing, and their legality is debated. Romania, which did not expel its remaining Germans, is not covered.""",
        legend=[{"swatch": "#b45309", "label": "Flight and expulsion routes (approximate)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Sea evacuation", "style": "line"},
                {"swatch": "#7c3aed", "label": "Area (approximate)", "style": "fill"}],
        sources=[{"title": "Flight and expulsion of Germans during and after World War II — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Flight_and_expulsion_of_Germans_during_and_after_World_War_II", "kind": "web"},
                 {"title": "Potsdam Conference — Wikipedia", "url": "https://en.wikipedia.org/wiki/Potsdam_Conference", "kind": "web"},
                 {"title": "Postoloprty — Wikipedia", "url": "https://en.wikipedia.org/wiki/Postoloprty", "kind": "web"},
                 {"title": "Ústí massacre — Wikipedia", "url": "https://en.wikipedia.org/wiki/%C3%9Ast%C3%AD_massacre", "kind": "web"}],
        sides=[{"id": "de", "name": "Germans (citizens and ethnic Germans)", "color": "#b45309"},
               {"id": "pl", "name": "Polish and Soviet administration", "color": "#dc2626", "polity": {"name": POLAND[0], "wikidata": POLAND[1]}}],
        units=[{"id": "uep", "side": "de", "kind": "group", "label": "East Prussian refugees"},
               {"id": "usil", "side": "de", "kind": "group", "label": "Silesian refugees"},
               {"id": "uship", "side": "de", "kind": "fleet", "label": "Evacuation ships"},
               {"id": "uyu", "side": "de", "kind": "group", "label": "Germans of Yugoslavia (camps)"},
               {"id": "ucz", "side": "de", "kind": "group", "label": "Germans from northern Bohemia"},
               {"id": "upl", "side": "de", "kind": "group", "label": "Transport from Silesia"},
               {"id": "ucz2", "side": "de", "kind": "group", "label": "Transport from Czechoslovakia"},
               {"id": "uyu2", "side": "de", "kind": "group", "label": "Yugoslav Germans leaving"}],
        features=features,
    )
