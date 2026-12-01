"""German revolution of 1918–1919 — map story builder (schema 3, event).
Sources: German revolution of 1918–1919 (Wikipedia), read through brief and research; the Bavarian Soviet Republic
and Bremen Soviet Republic lead sections.
Anchors: city points from the places tool (OSM) and Wikidata P625; reconstructed: the sailors' route from Kiel, the
regions of spread and of strikes, the Kaiser's departure leg.

SUPPORT:
mutiny: German revolution of 1918–1919 > Sailors' revolt
kiel: German revolution of 1918–1919 > Sailors' revolt
spread: German revolution of 1918–1919 > Spread of the revolution; Sailors' revolt
munich: German revolution of 1918–1919 > Spread of the revolution; Bavarian Soviet Republic > lead
berlin: German revolution of 1918–1919 > Reaction in Berlin; Abdication and proclamations of a republic
council: German revolution of 1918–1919 > Establishment, pact with the military and armistice
congress: German revolution of 1918–1919 > Reich Congress of Workers' and Soldiers' Councils
christmas: German revolution of 1918–1919 > Christmas crisis
january: German revolution of 1918–1919 > Founding of the Communist Party and Spartacist uprising
bremen: Bremen Soviet Republic > lead; German revolution of 1918–1919 > Final revolts
murder: German revolution of 1918–1919 > Murder of Karl Liebknecht and Rosa Luxemburg
assembly: German revolution of 1918–1919 > National Assembly and new Reich constitution
march: German revolution of 1918–1919 > Final revolts
bavaria: Bavarian Soviet Republic > lead; German revolution of 1918–1919 > Final revolts
constitution: German revolution of 1918–1919 > National Assembly and new Reich constitution; Aftermath
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

KIEL = (10.136, 54.323)
WILHELMSHAVEN = (8.106, 53.528)
HAMBURG = (10.001, 53.550)
BREMEN = (8.807, 53.076)
LUBECK = (10.685, 53.866)
COLOGNE = (6.960, 50.938)
MUNICH = (11.575, 48.137)
BERLIN = (13.395, 52.517)
REICHSTAG = (13.376, 52.519)
SPA = (5.863, 50.492)
COMPIEGNE = (2.826, 49.418)
WEIMAR = (11.330, 50.979)
BAMBERG = (10.887, 49.892)
BRAUNSCHWEIG = (10.524, 52.265)
LEIPZIG = (12.375, 51.341)
DRESDEN = (13.738, 51.049)
ESSEN = (7.016, 51.458)
BRESLAU = (17.033, 51.109)
KONIGSBERG = (20.511, 54.710)
DUTCH_BORDER = (5.70, 50.77)

SAIL1 = [KIEL, (10.0, 53.9), HAMBURG]
SAIL2 = [HAMBURG, (9.4, 53.3), BREMEN]
SAIL3 = [BREMEN, (7.8, 52.1), (7.3, 51.3), COLOGNE]

EMPIRE = ("German Empire", "Q43287")
WEIMAR_R = ("Weimar Republic", "Q41304")
BAV = ("People's State of Bavaria", "Q38251605")
BAVSOV = ("Bavarian Soviet Republic", "Q58738")
BREMSOV = ("Bremen Soviet Republic", "Q907827")
SPD = ("Social Democratic Party of Germany", "Q49768")


def build() -> dict:
    st = Story()

    st.step("mutiny", "Mutiny off Wilhelmshaven", "24–30 October 1918",
            """Naval command, under Admirals Hipper and Scheer, planned without authorisation to send the Imperial Fleet out for a last battle with the Royal Navy in the southern North Sea; the order of 24 October set the preparations going. Sailors who had no wish to risk their lives so close to the end of the war, and who were convinced that an attack at this point in the armistice talks would damage the new government's credibility, mutinied on a few ships anchored off Wilhelmshaven. In the night of 29 to 30 October the command called off the sortie, arrested several hundred mutineers and brought the ships back into port.""",
            date=when(1918, 10, end=(1918, 10)), camera={"center": [9.6, 53.9], "zoom": 6.2},
            entities=[ent(*EMPIRE, role="state in its last weeks", show=True),
                      ent("Franz von Hipper", "Q57587", role="admiral, naval command"),
                      ent("Reinhard Scheer", "Q57612", role="admiral, naval command")])
    st.state("wilhelmshaven", active=True)
    st.state("kiel", active=True)
    st.put("fleetwh", start=list(WILHELMSHAVEN), at=list(WILHELMSHAVEN), state="engaged")

    st.step("kiel", "Kiel in the sailors' hands", "3–4 November 1918",
            """On 3 November police and soldiers confronted a march of sailors towards the Kiel prison where the arrested mutineers were held; the soldiers opened fire and killed at least nine protesters. Next day workers in Kiel declared a general strike, sailors from the Wik barracks joined, and so did many soldiers sent to restore order. The naval commander, Admiral Souchon, freed the prisoners and asked the protesters to send a delegation to meet him and two representatives of the Baden government who had come from Berlin. One of them, Gustav Noske of the Majority Social Democrats, calmed matters with a promise of amnesty, but Kiel was by then in the hands of a workers' and soldiers' council.""",
            date=when(1918, 11, end=(1918, 11)), camera={"center": [9.6, 53.9], "zoom": 6.2},
            entities=[ent(*EMPIRE, show=True), ent("Gustav Noske", "Q57353", role="sent from Berlin, promised amnesty")])
    st.hide("fleetwh")
    st.put("kielsailors", start=list(KIEL), at=list(KIEL), state="engaged")
    st.state("kiel", state="captured", by="rev")
    st.note(KIEL, "Council takes Kiel", "capture")

    st.step("spread", "Councils across the north and west", "5–7 November 1918",
            """Sailors went out from Kiel to nearby cities, and the revolt followed. By 7 November the revolution held every large coastal city, among them Lübeck, Bremen and Hamburg, and had reached Braunschweig, Cologne and, far to the south, Munich. There was little resistance. Soldiers often chose their most respected comrades by acclamation, workers sent members of local SPD or USPD committees, and the councils freed political prisoners and occupied city halls, barracks and stations. They left property and the civil administration alone and took over food distribution and the police. The east was barely touched, though councils did form in Breslau and Königsberg.""",
            date=when(1918, 11, end=(1918, 11)), camera={"center": [10.0, 52.0], "zoom": 5.0},
            entities=[ent(*EMPIRE, show=True), ent("Hamburg", "Q1055", role="coastal city taken by councils"),
                      ent("Cologne", "Q365", role="western city taken by councils")])
    st.put("kielsailors", at=list(HAMBURG), move="march", via=SAIL1[1:-1])
    conj(st)
    st.put("sailorswest", start=list(BREMEN), at=list(COLOGNE), move="march", via=SAIL3[1:-1])
    conj(st)
    for f in ("hamburg", "bremen", "lubeck", "braunschweig", "cologne"):
        st.state(f, active=True, state="captured", by="rev")
    st.state("spreadroute", active=True, line=chain(SAIL1, SAIL2, SAIL3))
    st.state("spreadarea", active=True, area=hull(KIEL, LUBECK, HAMBURG, BREMEN, BRAUNSCHWEIG, COLOGNE, MUNICH, km=40))

    st.step("munich", "Eisner proclaims a Bavarian republic", "7–12 November 1918",
            """In Munich the radical Independent Social Democrat Kurt Eisner was elected president of the Bavarian Workers', Peasants' and Soldiers' Council, and on 8 November he proclaimed the People's State of Bavaria. King Ludwig III and his family fled to Austria, and in the Anif declaration of 12 November he released civil servants and soldiers from their oath to him, which amounted to abdication of the Wittelsbach throne. By the end of the month the ruling dynasties of all the other German states had given up their thrones, again without bloodshed.""",
            date=when(1918, 11, end=(1918, 11)), camera={"center": [11.0, 49.5], "zoom": 5.4},
            entities=[ent(*BAV, role="proclaimed 8 November", show=True), ent("Kurt Eisner", "Q76440", role="president of the council"),
                      ent("Ludwig III of Bavaria", "Q44393", role="king, fled to Austria"), ent("Munich", "Q1726", role="seat of the new state")])
    st.hide("kielsailors")
    st.hide("sailorswest")
    st.state("munich", active=True, state="captured", by="rev")
    st.note(MUNICH, "8 Nov: People's State of Bavaria", "event")

    st.step("berlin", "9 November in Berlin", "9 November 1918",
            """The Social Democrats had called for the Kaiser's abdication on 7 November, hoping to save a constitutional monarchy. On 9 November Chancellor Max of Baden telephoned Wilhelm II at Spa rather than meet him there; when he failed to persuade him to give up the throne, he announced the abdication without authority and handed the chancellorship to Friedrich Ebert. Learning that Karl Liebknecht meant to proclaim a socialist republic, Philipp Scheidemann declared a republic from a window of the Reichstag; Ebert was furious. Hours later Liebknecht proclaimed a socialist republic in the Lustgarten and again, around 4 pm, from a balcony of the Berlin Palace. Wilhelm left for the Netherlands the next day.""",
            date=when(1918, 11, end=(1918, 11)), camera={"center": [11.0, 52.0], "zoom": 5.2},
            entities=[ent(*EMPIRE, role="falls this day", show=True), ent("Friedrich Ebert", "Q2646", role="took over as chancellor"),
                      ent("Philipp Scheidemann", "Q70581", role="proclaimed the republic"), ent("Karl Liebknecht", "Q75886", role="proclaimed a socialist republic"),
                      ent("Prince Maximilian of Baden", "Q76908", role="last imperial chancellor"), ent("Wilhelm II", "Q2677", role="emperor, at Spa"),
                      ent("Reichstag building", "Q151897", role="where the republic was proclaimed")])
    st.state("berlin", active=True, state="captured", by="rev")
    st.state("spreadroute", active=False)
    st.state("spa", active=True)
    st.put("kaiser", start=list(SPA), at=list(SPA))
    st.note(REICHSTAG, "Scheidemann proclaims a republic", "event")

    st.step("council", "Council of the People's Deputies", "10–11 November 1918",
            """Wilhelm II crossed into exile in the Netherlands on 10 November. That day Hugo Haase brokered a compromise between the two socialist parties: a Council of the People's Deputies of three Social Democrats and three Independents under Ebert, endorsed by the assembled councils at the Circus Busch, where Ebert also pushed through an Executive Council of seven Social Democrats, seven Independents and fourteen mostly independent soldiers' representatives to oversee the People's Deputies. By telephone that evening he reached the unofficial Ebert–Groener pact: the army would back the government if its command structure stayed untouched. On 11 November Matthias Erzberger signed the armistice at Compiègne and the war ended.""",
            date=when(1918, 11, end=(1918, 11)), camera={"center": [8.0, 51.5], "zoom": 4.6},
            entities=[ent(*WEIMAR_R, role="provisional republic", show=True), ent(*SPD, role="governing party"),
                      ent("Wilhelm Groener", "Q57513", role="army's first quartermaster general"),
                      ent("Matthias Erzberger", "Q57755", role="signed the armistice")])
    st.put("kaiser", at=list(DUTCH_BORDER), move="march")
    conj(st)
    st.state("compiegne", active=True)
    st.hide("kaiser")
    st.note(COMPIEGNE, "11 Nov: armistice signed", "event")

    st.step("congress", "Congress rejects a council system", "16–19 December 1918",
            """The Executive Council called a national congress of workers' and soldiers' councils, which met in Berlin from 16 December and consisted mainly of Social Democratic followers. Neither Liebknecht nor Luxemburg had been chosen as a delegate. On 19 December it voted 344 to 98 against building the new constitution on a council system and backed the government's call for early elections to a national assembly. It gave the People's Deputies legislative and executive power until then, and voted for democratising the army under the Hamburg Points, which the Army Command strongly objected to and which left no trace in the Weimar constitution.""",
            date=when(1918, 12, end=(1918, 12)), camera={"center": [11.0, 52.0], "zoom": 5.2},
            entities=[ent(*WEIMAR_R, show=True), ent("Rosa Luxemburg", "Q7231", role="not a delegate"), ent("Karl Liebknecht", "Q75886", role="not a delegate")])

    st.step("christmas", "Christmas crisis", "23–29 December 1918",
            """Ordered out of Berlin, cut in size and refused its pay on 23 December, the People's Navy Division occupied the Reich Chancellery, put the government under house arrest and held Otto Wels hostage. On the morning of 24 December Ebert, in touch with army command through a secret line, ordered troops to attack the Palace. The sailors beat them off with armed workers and Berlin police; the government lost 56 soldiers to the division's 11. The Independents quit the government on 29 December, replaced by Noske and Rudolf Wissell, and Noske ordered the Freikorps strengthened for use against internal enemies.""",
            date=when(1918, 12, end=(1918, 12)), camera={"center": [13.4, 52.5], "zoom": 8.0},
            entities=[ent(*WEIMAR_R, show=True), ent("Otto Wels", "Q61719", role="taken hostage by the sailors"),
                      ent("Gustav Noske", "Q57353", role="took over military affairs"), ent("Friedrich Ebert", "Q2646", role="ordered the attack")])
    st.put("govtroops", start=list(offset(BERLIN, east=-6000, north=1000)), at=list(offset(BERLIN, east=-1500, north=0)), state="routed")

    st.step("january", "The January uprising", "5–12 January 1919",
            """At the turn of the year the Communist Party of Germany was founded; Luxemburg presented the programme, but delegates voted 62 to 23 to boycott the national election. Violence began when Emil Eichhorn was dismissed as Berlin police chief on 4 January. Hundreds of thousands, many armed, filled the centre on 5 January, and that afternoon the stations and the newspaper quarter, including the Social Democrats' Vorwärts, were occupied. The committee elected by the revolt's initiators gave no direction, the People's Navy Division stayed neutral, and most regiments stayed loyal. Freikorps troops stormed the Vorwärts building on 11 January, and by 12 January the uprising was over. The death toll was estimated at 156.""",
            date=when(1919, 1, end=(1919, 1)), camera={"center": [13.4, 52.5], "zoom": 8.0},
            entities=[ent(*WEIMAR_R, show=True), ent("Communist Party of Germany", "Q153401", role="founded 30 December–1 January"),
                      ent("Free Corps", "Q156611", role="stormed the Vorwärts building")])
    st.put("freikorps", start=list(offset(BERLIN, east=-15000, north=-8000)), at=list(offset(BERLIN, east=1500, north=-500)), move="attack", via=[offset(BERLIN, east=-8000, north=-3000)])
    conj(st)
    st.put("govtroops", at=list(offset(BERLIN, east=-2000, north=-1500)), state="ready")
    st.state("berlin", state="contested")
    st.state("spreadarea", active=False)

    st.step("bremen", "Bremen's council republic", "10 January – 4 February 1919",
            """In Bremen the workers' and soldiers' council had deposed the Senate on 10 November 1918, kept private property and the officials in place, and held power in the port city from 14 November. On 10 January the Independent and Communist majority declared a Bremen Soviet Republic. It was divided over its mandate, its supply and money troubles, and how to treat the national elections, and when the government in Berlin moved to enforce its authority, it could not agree on a common negotiating position. On 4 February regular army troops and Freikorps occupied the city, breaking a disorganised resistance. About 80 people died in the fighting.""",
            date=when(1919, 1, end=(1919, 2)), camera={"center": [9.5, 52.5], "zoom": 6.2},
            entities=[ent(*BREMSOV, role="declared 10 January", show=True), ent(*WEIMAR_R, show=True)])
    st.state("bremen", state="contested")
    st.put("freikorpsbrem", start=[9.23, 52.92], at=list(BREMEN), move="march")
    conj(st)
    st.state("bremen", state="captured", by="gov")

    st.step("murder", "Luxemburg and Liebknecht killed", "15 January 1919",
            """After the revolt failed, Rosa Luxemburg and Karl Liebknecht went into hiding but refused to leave Berlin. On the evening of 15 January they were found in an apartment in Wilmersdorf, arrested and handed to the Guards Cavalry Rifle Division, the largest Freikorps unit. Its staff officer, Captain Waldemar Pabst, had them questioned. That night both were clubbed with rifle butts and shot in the head. Liebknecht's body went unnamed to a morgue; Luxemburg's was thrown into the Landwehr Canal and found only on 1 July. Most perpetrators went unpunished.""",
            date=when(1919, 1, end=(1919, 1)), camera={"center": [13.4, 52.5], "zoom": 8.0},
            entities=[ent("Rosa Luxemburg", "Q7231", role="murdered"), ent("Karl Liebknecht", "Q75886", role="murdered"),
                      ent("Waldemar Pabst", "Q113045", role="staff officer who had them questioned")])
    st.hide("freikorpsbrem")
    st.note(offset(BERLIN, east=-3000, north=-6000), "15 Jan: both murdered", "death")

    st.step("assembly", "Election and the Weimar Assembly", "19 January – 13 February 1919",
            """On 19 January Germans, women for the first time, elected a constituent national assembly. The Social Democrats won the most votes, 38 percent, and with the Centre Party and the liberal Democrats formed the Weimar Coalition; the Independents took 7.6 percent and the Communists stood aside. To stay clear of the unrest in Berlin the Assembly met in Weimar from 6 February. It chose Ebert as provisional president on 11 February and Scheidemann as minister president two days later.""",
            date=when(1919, 1, end=(1919, 2)), camera={"center": [11.5, 51.5], "zoom": 5.6},
            entities=[ent(*WEIMAR_R, role="republic in the making", show=True), ent(*SPD, role="largest party, 38 percent"),
                      ent("Friedrich Ebert", "Q2646", role="provisional president"), ent("Philipp Scheidemann", "Q70581", role="minister president")])
    st.state("weimar", active=True)
    st.hide("freikorps")
    st.note(WEIMAR, "Assembly meets from 6 Feb", "event")

    st.step("march", "Strikes and the Berlin March battles", "February–March 1919",
            """Disappointed that nationalisation, recognition of the councils and a council republic had not come, workers struck in Upper Silesia in January, in the Ruhr in February, and in Saxony and Thuringia in February and March. In Berlin the USPD and KPD called a general strike from 4 March. Against the leaders' wishes it grew into street fighting. Prussia declared a state of siege and the Reich government sent government and Freikorps troops. On 9 March Noske ordered anyone found carrying a weapon shot on sight. By 16 March the rising had been put down with at least 1,200 dead.""",
            date=when(1919, 3, end=(1919, 3)), camera={"center": [11.0, 51.8], "zoom": 5.3},
            entities=[ent(*WEIMAR_R, show=True), ent("Gustav Noske", "Q57353", role="gave the shoot-on-sight order")])
    st.state("strikearea", active=True, area=hull(ESSEN, LEIPZIG, DRESDEN, BERLIN, km=40))
    st.state("berlin", state="contested")
    st.put("freikorps", start=list(BERLIN), at=list(offset(BERLIN, east=3000, north=0)), state="engaged")
    st.state("leipzig", active=True)
    st.state("essen", active=True)

    st.step("bavaria", "The Bavarian Soviet Republic", "6 April – 3 May 1919",
            """On 6 April communists and anarchists declared a Bavarian Soviet Republic, and the Bavarian government fled to Bamberg. Its leaders, with playwright Ernst Toller at the head, had no administrative experience, and after six days a KPD-organised putsch put the Russian-German Bolshevik Eugen Leviné in charge. He introduced worker control of factories, but food shortages bred unrest. On 3 May German Army soldiers backed by Freikorps put the republic down; about 600 people died. The Bavarian government returned to power, and on 14 August the republican Bamberg Constitution made the Free State of Bavaria a state of the Weimar Republic.""",
            date=when(1919, 4, end=(1919, 5)), camera={"center": [11.3, 49.6], "zoom": 5.8},
            entities=[ent(*BAVSOV, role="declared 6 April", show=True), ent("Eugen Leviné", "Q67207", role="head after the putsch"),
                      ent("Ernst Toller", "Q57266", role="led the first council government")])
    st.state("munich", state="contested")
    st.state("bamberg", active=True)
    st.state("strikearea", active=False)
    st.hide("govtroops")
    st.hide("freikorps")
    st.put("freikorpsbav", start=list(offset(MUNICH, east=-60000, north=60000)), at=list(MUNICH), move="attack", via=[offset(MUNICH, east=-30000, north=30000)])
    conj(st)
    st.state("munich", state="captured", by="gov")

    st.step("constitution", "Versailles and the Weimar constitution", "16 June – 14 August 1919",
            """Under heavy Allied pressure the National Assembly accepted the Treaty of Versailles on 16 June, after Scheidemann resigned as minister president with the words, "What hand should not wither that puts itself and us in these fetters?" Gustav Bauer of the SPD took his place. On 11 August the Assembly ratified the Weimar constitution, in force three days later: a federal parliamentary republic with fundamental rights, an elected Reichstag and a president, elected by popular vote for seven years, who held emergency powers under Article 48. Hindenburg's later use of Article 48 helped open the way for Hitler.""",
            date=when(1919, 6, end=(1919, 8)), camera={"center": [11.3, 51.0], "zoom": 5.4},
            entities=[ent(*WEIMAR_R, role="constitution in force 14 August", show=True), ent("Philipp Scheidemann", "Q70581", role="resigned over the treaty")])
    st.hide("freikorpsbav")

    features = [
        city("wilhelmshaven", WILHELMSHAVEN, "Wilhelmshaven", name="Wilhelmshaven", kind="port"),
        city("kiel", KIEL, "Kiel", name="Kiel", kind="port"),
        city("hamburg", HAMBURG, "Hamburg", name="Hamburg", qid="Q1055", kind="port"),
        city("bremen", BREMEN, "Bremen", name="Bremen", kind="port"),
        city("lubeck", LUBECK, "Lübeck", name="Lübeck", kind="port"),
        city("braunschweig", BRAUNSCHWEIG, "Braunschweig", name="Braunschweig"),
        city("cologne", COLOGNE, "Cologne", name="Cologne", qid="Q365"),
        city("munich", MUNICH, "Munich", name="Munich", qid="Q1726"),
        city("berlin", BERLIN, "Berlin", name="Berlin", qid="Q64"),
        city("spa", SPA, "Spa", name="Spa"),
        city("compiegne", COMPIEGNE, "Compiègne", name="Compiègne"),
        city("weimar", WEIMAR, "Weimar", name="Weimar"),
        city("bamberg", BAMBERG, "Bamberg", name="Bamberg"),
        city("leipzig", LEIPZIG, "Leipzig", name="Leipzig", qid="Q2079"),
        city("essen", ESSEN, "Essen", name="Essen"),
        march("spreadroute", "Sailors' revolt spreads from Kiel", chain(SAIL1, SAIL2, SAIL3), route_kind="campaign", conjectural=True),
        region("spreadarea", "extent", "Councils in power by 7 November 1918", hull(KIEL, LUBECK, HAMBURG, BREMEN, BRAUNSCHWEIG, COLOGNE, MUNICH, km=40), side="rev", conjectural=True),
        region("strikearea", "affected", "General strikes, February–March 1919", hull(ESSEN, LEIPZIG, DRESDEN, BERLIN, km=40), side="rev", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="german-revolution-of-19181919", kind="event",
        entity={"name": "German Revolution of 1918–1919", "wikidata": "Q170306"},
        title="German revolution of 1918–1919: from Kiel to the Weimar Republic", date_label="1918–1919", year=1918,
        period={"start": {"year": 1918, "month": 10}, "end": {"year": 1919, "month": 8}},
        camera={"center": [10.5, 51.5], "zoom": 5.0},
        intro="""The revolution began on 29 October 1918 with a sailors' mutiny, centred on the ports of Wilhelmshaven and Kiel, against an order to take the fleet out for a last battle with the British. The sailors at Kiel set up a workers' and soldiers' council, and in early November the revolt ran across Germany; councils took power from the military, royal and civil authorities with little resistance or bloodshed. It reached Berlin on 9 November, a republic was proclaimed, and Wilhelm II went into exile in the Netherlands the next day. In a second, more violent stage the supporters of a parliamentary republic, allied with the army command and the Freikorps, defeated those who wanted a soviet-style council republic. The Weimar constitution took effect in August 1919.""",
        outcome="The Empire fell almost without bloodshed; then the supporters of a parliamentary republic defeated those who wanted a council republic, with government and Freikorps troops putting down their risings. The Weimar constitution took effect on 14 August 1919.",
        uncertainty="""The path of the revolt's spread from Kiel through Hamburg and Bremen to Cologne, the extent of council rule by 7 November and of the strikes in February and March, the troops' approach routes in Berlin and Munich and the Kaiser's route from Spa to the Dutch border are reconstructed; for Bremen the regular troops gathered at Verden. In a 1962 interview and in his memoirs Pabst said he had spoken to Noske by telephone and that Noske and Ebert approved of his actions; the claim was never confirmed, and neither the Reichstag nor the courts examined the case. Accounts of Bremen differ: one has the workers' and soldiers' council depose the Senate on 10 November and hold power from 14 November; another has the council elected on 7 November and declared the representative of the entire people on 15 November, with the Senate still directing the administration until ties with its remaining holdovers were cut on 10 January. For the fighting in Bremen one account gives 80 dead; another gives 24 government troops, 28 armed workers and 29 civilians killed. Accounts of the end in Munich differ too: one has the republic put down on 3 May with some 600 dead, and the Free State resuming control of all Bavaria on 14 August 1919; another has the Freikorps break through on 1 May and General von Oven declare the city secured on 6 May, with at least 606 killed, 335 of them civilians, and the Bavarian government restored and the Bamberg Constitution enacted on 14 August.""",
        legend=[{"swatch": "#dc2626", "label": "Revolutionary councils and left", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Government and Freikorps", "style": "fill"},
                {"swatch": "#dc2626", "label": "Spread of the revolt (reconstructed)", "style": "line"}],
        sources=[{"title": "German revolution of 1918–1919 — Wikipedia", "url": "https://en.wikipedia.org/wiki/German_revolution_of_1918%E2%80%931919", "kind": "web"},
                 {"title": "Bavarian Soviet Republic — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bavarian_Soviet_Republic", "kind": "web"},
                 {"title": "Bremen Soviet Republic — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bremen_Soviet_Republic", "kind": "web"}],
        sides=[{"id": "rev", "name": "Revolutionaries and councils", "color": "#dc2626"},
               {"id": "gov", "name": "Government, army and Freikorps", "color": "#1d4ed8",
                "polity": {"name": WEIMAR_R[0], "wikidata": WEIMAR_R[1]}},
               {"id": "old", "name": "Imperial order", "color": "#6b7280", "polity": {"name": EMPIRE[0], "wikidata": EMPIRE[1]}}],
        units=[{"id": "fleetwh", "side": "rev", "kind": "fleet", "label": "Mutinous ships, Wilhelmshaven"},
               {"id": "kielsailors", "side": "rev", "kind": "group", "label": "Kiel sailors"},
               {"id": "sailorswest", "side": "rev", "kind": "group", "label": "Revolt spreading west"},
               {"id": "kaiser", "side": "old", "kind": "group", "label": "Wilhelm II"},
               {"id": "govtroops", "side": "gov", "kind": "army", "label": "Government troops"},
               {"id": "freikorps", "side": "gov", "kind": "army", "label": "Freikorps"},
               {"id": "freikorpsbrem", "side": "gov", "kind": "army", "label": "Army and Freikorps at Bremen"},
               {"id": "freikorpsbav", "side": "gov", "kind": "army", "label": "Army and Freikorps in Bavaria"}],
        features=features,
    )
