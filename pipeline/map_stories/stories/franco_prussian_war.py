"""Franco-Prussian War, 1870-1871 — map story builder (schema 3, war).
Sources: the Wikipedia article Franco-Prussian War, read through `brief` and `research`.
Anchors: towns and battle villages from OSM/OHM-tagged points (`places`); Wikidata for the polities.
Reconstructed: army positions between battles, march routes, the occupied-territory areas."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) ──
WISSEMBOURG = (7.9445, 49.0366)
WOERTH = (7.7433, 48.9400)
SPICHEREN = (6.9678, 49.1924)
SAARBRUCKEN = (6.9964, 49.2343)
METZ = (6.1764, 49.1197)
GRAVELOTTE = (6.0305, 49.1105)
MARS_LA_TOUR = (5.8860, 49.0999)
SEDAN = (4.9433, 49.7034)
STRASBOURG = (7.7507, 48.5846)
PARIS = (2.3484, 48.8535)
VERSAILLES = (2.1267, 48.8035)
ORLEANS = (1.9086, 47.9027)
COULMIERS = (1.6637, 47.9315)
LE_MANS = (0.1968, 48.0074)
AMIENS = (2.2957, 49.8942)
ST_QUENTIN = (3.2877, 49.8465)
BAPAUME = (2.8494, 50.1036)
BELFORT = (6.8629, 47.6380)
PONTARLIER = (6.3546, 46.9040)
CHALONS = (4.3629, 48.9566)
BEAUMONT = (5.06, 49.52)      # Beaumont-en-Argonne, approximate
MAINZ = (8.2736, 49.9995)
TOUL = (5.8942, 48.6763)
LILLE = (3.0635, 50.6366)
TOURS = (0.6889, 47.3901)
BORDEAUX = (-0.5800, 44.8412)
EMS = (7.7129, 50.3352)
BERLIN = (13.3951, 52.5174)
SAVERNE = (7.3600, 48.7400)   # Wikipedia's retreat target; town point approximate
REIMS = (4.0300, 49.2600)     # approximate waypoint
RETHEL = (4.3700, 49.5200)    # approximate waypoint
NANCY = (6.1800, 48.6900)     # approximate waypoint
LANGRES = (5.3300, 47.8600)   # approximate waypoint
VOSGES_W = (5.5000, 48.2000)  # approximate waypoint

# march lines (grow step by step)
G3_A = [(8.35, 49.20), WISSEMBOURG, WOERTH]
G3_B = [WOERTH, (7.2, 48.85), NANCY, (5.5, 48.9)]
G3_C = [(5.5, 48.9), (5.0, 49.3), (4.95, 49.55)]
G2_A = [(7.9, 49.45), (7.4, 49.3), SAARBRUCKEN, SPICHEREN, (6.3, 49.0), MARS_LA_TOUR]
FR_CH = [CHALONS, REIMS, RETHEL, (4.75, 49.60), SEDAN]
G3_P = [SEDAN, (3.7, 49.3), (3.0, 49.0), (2.5, 48.88)]
LOIRE_A = [TOURS, (1.3, 47.6), COULMIERS, ORLEANS]   # Coulmiers lies west of Orléans
LOIRE_B = [ORLEANS, (1.0, 47.9), LE_MANS]
EAST_A = [(6.0, 47.25), (6.4, 47.5), (6.75, 47.55)]
EAST_B = [(6.75, 47.55), (6.5, 47.2), PONTARLIER]

# the 1871 annexation, hand-drawn: Luxembourg border, the Saar and Palatinate
# frontier, the Rhine to Basel, the Swiss border, round Belfort (kept by France),
# the Vosges crest, then west of Château-Salins and Metz (Gravelotte German,
# Mars-la-Tour French) back to Luxembourg
ANNEXED = [[5.92, 49.48], [6.37, 49.47], [6.55, 49.42], [6.72, 49.23], [6.93, 49.22],
           [7.10, 49.12], [7.55, 49.09], [7.94, 49.05], [8.23, 48.97], [7.80, 48.58],
           [7.58, 48.05], [7.57, 47.58], [7.35, 47.44], [7.08, 47.50], [6.95, 47.70],
           [6.84, 47.82], [7.00, 48.05], [7.12, 48.33], [7.08, 48.52], [6.85, 48.62],
           [6.60, 48.75], [6.30, 48.90], [6.04, 48.99], [5.98, 49.10], [5.95, 49.25]]

PRUSSIA = ("Kingdom of Prussia", "Q27306")
NGC = ("North German Confederation", "Q150981")
BAVARIA = ("Kingdom of Bavaria", "Q154195")
WURTT = ("Kingdom of Württemberg", "Q159631")
BADEN = ("Grand Duchy of Baden", "Q186320")
EMPIRE2 = ("Second French Empire", "Q71092")
REPUBLIC3 = ("French Third Republic", "Q70802")
GERMAN_EMPIRE = ("German Empire", "Q43287")


def build() -> dict:
    st = Story()

    # 1 ── mobilisation
    st.step("mobilisation", "Ems, and the armies gather", "July 1870",
            """A Spanish offer of the throne to a Hohenzollern prince, then its withdrawal, ended in a French demand at Ems that King Wilhelm refused. Bismarck made the Ems telegram of 13 July public in altered wording, crowds in Paris called for war, and France mobilised on 15 July. War was declared on 19 July, and the southern German states sided with Prussia at once. Moltke massed three armies along the Saar and the Palatinate border. Napoleon III took command of the Army of the Rhine at Metz, with MacMahon's corps in northern Alsace near Wissembourg and Canrobert's in reserve at Châlons.""",
            date=when(1870, 7, end=(1870, 7)),
            camera={"center": [6.6, 49.3], "zoom": 5.6},
            entities=[ent(*EMPIRE2, role="declared war", show=True),
                      ent(*NGC, role="led by Prussia", show=True),
                      ent(*PRUSSIA, role="dominant German state", show=True),
                      ent(*BAVARIA, role="southern ally", show=True),
                      ent(*WURTT, role="southern ally", show=True),
                      ent(*BADEN, role="southern ally", show=True),
                      ent("Otto von Bismarck", "Q8442", role="chancellor of the North German Confederation"),
                      ent("Napoleon III", "Q7721", role="French emperor")])
    st.state("metz", active=True)
    st.state("strasbourg", active=True)
    st.state("paris", active=True)
    st.state("berlin", active=True)
    st.put("g1", at=[6.65, 49.75])
    st.put("g2", at=[7.9, 49.45])
    st.put("g3", at=[8.35, 49.20])
    st.put("frrhine", at=list(METZ))
    st.put("fralsace", at=[7.80, 48.88])
    st.note(list(EMS), "Ems dispatch, 13 July", "event")

    # 2 ── Wissembourg
    st.step("wissembourg", "Wissembourg, the first blow", "4 August 1870",
            """The French offensive never got beyond Saarbrücken. Learning that the Crown Prince's Third Army stood near Wissembourg, to the south-east, Napoleon III and Le Bœuf chose to retreat to defensive positions, and Frossard pulled back from Saarbrücken to Spicheren and Forbach. On 4 August Bavarian and Prussian corps of the Third Army fell on General Douay's unsupported division at Wissembourg. Chassepot fire made the German attacks costly, but Douay was killed, the town was encircled, and the French left about a thousand dead and wounded and as many prisoners.""",
            date=when(1870, 8, end=(1870, 8)),
            entities=[ent(*PRUSSIA, role="Third Army", show=True),
                      ent(*BAVARIA, role="Bavarian corps", show=True),
                      ent("Abel Douay", "Q318402", role="killed at Wissembourg"),
                      ent("Charles Auguste Frossard", "Q573644", role="commander, French II Corps")])
    st.state("routeg3", active=True, line=chain(G3_A[:2]))
    st.state("wissembourg", active=True, state="captured", by="g")
    st.put("g3", at=list(WISSEMBOURG), move="advance")
    st.put("frrhine", at=list(SPICHEREN), move="march", via=[SAARBRUCKEN])
    conj(st)

    # 3 ── Spicheren, Worth
    st.step("spicheren-worth", "Spicheren and Wörth", "6 August 1870",
            """Two days later two more defeats fell on the same day. At Spicheren the German First and Second Armies, ignoring Moltke's plan, stormed the heights held by Frossard's II Corps, and he withdrew after dusk because poor communications had kept Bazaine's reserves away. At Wörth the Third Army, about 140,000 strong, defeated MacMahon's roughly 35,000, taking Frœschwiller; the French lost about half their force. MacMahon's survivors fell back west toward Bitche and Saverne, hoping to join French forces beyond the Vosges, while the Third Army stayed in Alsace and moved slowly south against the French garrisons.""",
            date=when(1870, 8, end=(1870, 8)),
            entities=[ent("Karl Friedrich von Steinmetz", "Q61474", role="First Army"),
                      ent("Prince Friedrich Karl of Prussia", "Q60505", role="Second Army"),
                      ent("Frederick III, German Emperor", "Q58600", role="Crown Prince, Third Army"),
                      ent("Patrice de MacMahon", "Q158838", role="commander at Wörth")])
    st.state("routeg3", line=chain(G3_A))
    st.state("routeg2", active=True, line=chain(G2_A[:4]))
    st.state("spicheren", active=True, state="captured", by="g")
    st.state("worth", active=True, state="captured", by="g")
    st.put("g3", at=list(WOERTH), move="attack")
    st.put("g1", at=[7.05, 49.28], move="advance", via=[(6.9, 49.55)])
    st.put("g2", at=[7.1, 49.27], move="advance", via=[SAARBRUCKEN])
    st.put("frrhine", at=[6.5, 49.05], move="retreat", via=[(6.8, 49.1)])
    st.put("fralsace", at=list(WOERTH), move="advance", state="wavering")
    conj(st)

    # 4 ── Mars-la-Tour
    st.step("mars-la-tour", "Mars-la-Tour, the road west is shut", "16 August 1870",
            """The Army of the Rhine, some 160,000 men, was ordered to leave Metz for Châlons on 15 August. A Prussian cavalry patrol saw it go, and next day von Alvensleben's III Corps, 30,000 strong, attacked near Vionville, east of Mars-la-Tour. His corps lost over half its men in the last great cavalry clash in western Europe, but it took Vionville, and with a second corps it held the whole French army all day while French indecision squandered the chance to break out. The road west was now blocked. Meanwhile, on 17 August, a new army was formed at the camp of Châlons from elements of the Army of the Rhine.""",
            date=when(1870, 8, end=(1870, 8)),
            entities=[ent("François Achille Bazaine", "Q81518", role="commands the Army of the Rhine"),
                      ent(*PRUSSIA, role="III Corps", show=True)])
    st.state("routeg2", line=chain(G2_A))
    st.state("mars", active=True, state="contested")
    st.put("g2", at=list(MARS_LA_TOUR), move="advance", via=[(6.6, 49.12), (6.2, 49.0)])
    st.put("frrhine", at=[5.98, 49.09], move="march", via=[METZ])
    st.put("g1", at=[6.4, 49.2], move="advance")
    st.put("fralsace", at=list(CHALONS), move="retreat", via=[SAVERNE, NANCY, TOUL])
    conj(st)

    # 5 ── Gravelotte
    st.step("gravelotte", "Gravelotte–St. Privat and the siege of Metz", "18 August 1870",
            """The war's largest battle opened on 18 August west of Metz, where about 188,000 Germans attacked some 112,800 French dug in along a ridge between Rozérieulles and St. Privat. Steinmetz's attacks across the Mance ravine failed, but the Guard and Prince Friedrich Karl's artillery crushed the French right at St. Privat. The Germans lost over 20,000 men, the French about 12,000, yet Bazaine pulled back into Metz. More than 150,000 Prussian troops of the First and Second Armies then closed round the fortress, and Bazaine's army was shut away.""",
            date=when(1870, 8, end=(1870, 8)),
            entities=[ent("Helmuth von Moltke the Elder", "Q44205", role="chief of the general staff")])
    st.state("metz", state="contested")
    st.state("gravelotte", active=True, state="captured", by="g")
    st.put("g1", at=[6.0, 49.09], move="attack")
    st.put("g2", at=[6.03, 49.19], move="attack")
    st.put("frrhine", at=list(METZ), move="retreat")
    conj(st)

    # 6 ── Army of Chalons
    st.step("chalons-army", "The Army of Châlons marches to relieve Metz", "late August 1870",
            """Napoleon III and MacMahon formed the new Army of Châlons and set out to rescue Bazaine, marching northeast toward the Belgian border to avoid the Prussians before striking south. Moltke left the First and Second Armies round Metz, less three corps detached as the Army of the Meuse, and marched north with it and the Third Army to catch the French in a pincer. At Beaumont on 30 August the French lost 5,000 men and 40 guns and withdrew toward Sedan, where the converging German armies at once isolated them. The siege lines at Metz held.""",
            date=when(1870, 8, end=(1870, 9)),
            entities=[ent("Napoleon III", "Q7721", role="with the army"),
                      ent("Patrice de MacMahon", "Q158838", role="commands the Army of Châlons")])
    st.state("routefr", active=True, line=chain(FR_CH[:4]))
    st.state("routeg3", line=chain(G3_A, G3_B, G3_C))
    st.put("fralsace", at=[4.75, 49.6], move="march", via=[REIMS, RETHEL])
    st.put("g3", at=list(BEAUMONT), move="march", via=[(7.2, 48.85), NANCY, (5.5, 48.9), (5.0, 49.3)])
    conj(st)

    # 7 ── Sedan
    st.step("sedan", "Sedan, an emperor in the net", "1–2 September 1870",
            """On 1 September the Army of Châlons, encircled at Sedan, tried to break out against the Third and Meuse Armies, which had more guns and fired into its front from three sides. General Margueritte was mortally wounded leading the first of three cavalry charges at Floing, and none broke through. By evening the French had lost over 17,000 killed or wounded and 21,000 captured, against some 9,000 casualties the Prussians reported. Napoleon III called off the attacks and on 2 September surrendered with 104,000 men. Within a month one French field army was besieged in Metz and the other captured.""",
            date=when(1870, 9, end=(1870, 9)),
            entities=[ent("Napoleon III", "Q7721", role="surrenders"),
                      ent("Jean Auguste Margueritte", "Q1235620", role="cavalry commander, mortally wounded"),
                      ent("Emmanuel Wimpffen", "Q569420", role="V Corps")])
    st.state("routefr", line=chain(FR_CH))
    st.state("routeg3", line=chain(G3_A, G3_B, G3_C))
    st.state("sedan", active=True, state="captured", by="g")
    st.put("g3", at=[4.95, 49.6], move="attack")
    st.put("fralsace", at=list(SEDAN), move="attack", state="wavering")
    conj(st)

    # 8 ── Republic, Paris siege
    st.step("paris-siege", "A republic, and the siege of Paris", "September 1870",
            """News of Sedan brought down the Second Empire on 4 September and a Government of National Defence took power. The Germans marched on Paris and began the siege on 19 September. The new government called for armies in the provinces and for francs-tireurs to raid German supply lines. Bismarck pressed for bombardment, against the objections of the commanders. Paris was left isolated; to organise the provinces Gambetta left the city in a balloon. Metz stayed invested by the other German armies.""",
            date=when(1870, 9, end=(1870, 10)),
            entities=[ent(*REPUBLIC3, role="proclaimed 4 September", show=True),
                      ent("Léon Gambetta", "Q295090", role="leaves Paris by balloon"),
                      ent("Louis Jules Trochu", "Q441235", role="head of the government")])
    st.state("paris", state="contested")
    st.state("sedan", state="captured", by="g")
    st.state("occ", active=True, area=hull(WISSEMBOURG, SAARBRUCKEN, SEDAN, (2.6, 48.9), CHALONS, TOUL, km=25))
    st.state("routeg3", line=chain(G3_A, G3_B, G3_C, G3_P))
    st.hide("fralsace")
    st.put("g3", at=[2.6, 48.9], move="march", via=G3_P[1:-1])
    st.put("frloire", at=list(TOURS))
    conj(st)

    # 9 ── Metz falls, Coulmiers
    st.step("loire-first", "The Army of the Loire and Coulmiers", "October–November 1870",
            """Gambetta raised five new armies, more than 500,000 men, in a few weeks. Hostilities with the republican forces began near Orléans on 10 October, and the first rounds went to the Germans. At Metz, Bazaine's inactivity and his illusory political plans kept the army passive, and in late October it surrendered, some 173,000 men. Then, on 9 November, the Army of the Loire surprised a Bavarian force at Coulmiers, west of Orléans, and drove it off. It was one of the very few French victories of the war, but the army halted in Orléans instead of pressing on to Paris.""",
            date=when(1870, 10, end=(1870, 11)),
            entities=[ent("Léon Gambetta", "Q295090", role="raises the provincial armies"),
                      ent(*BAVARIA, role="beaten at Coulmiers", show=True)])
    st.state("routeloire", active=True, line=chain(LOIRE_A))
    st.state("metz", state="captured", by="g")
    st.state("coulmiers", active=True, state="contested")
    st.state("orleans", active=True)
    st.put("frloire", at=list(ORLEANS), move="advance", via=[(1.3, 47.6), COULMIERS])
    conj(st)
    st.hide("frrhine")   # Bazaine's army surrendered at Metz in late October
    st.put("g2", at=[4.0, 48.3], move="march", via=[(5.5, 48.7)])
    st.put("g1", at=[2.8, 49.7], move="march", via=[(5.0, 49.4), (3.8, 49.6)])
    conj(st)

    # 10 ── Orleans lost, Amiens
    st.step("loire-lost", "Orléans lost, the north stirs", "27 November–December 1870",
            """With Metz taken, over 100,000 seasoned German troops were freed, and the French were forced to abandon Orléans on 4 December. North of Paris a second French army was turned back at Amiens on 27 November, and the Prussians took the city. Under Faidherbe it then sheltered behind the belt of northern fortresses, striking at isolated Prussian units and winning small fights such as Ham and La Hallue. The republic's hope of breaking the ring round Paris from outside faded, while inside the city the poor suffered most from cold and hunger.""",
            date=when(1870, 11, end=(1870, 12)),
            entities=[ent("Louis Faidherbe", "Q545751", role="Army of the North")])
    st.state("routeloire", line=chain(LOIRE_A))
    st.state("orleans", state="captured", by="g")
    st.state("amiens", active=True, state="captured", by="g")
    st.state("occ", area=hull(WISSEMBOURG, SAARBRUCKEN, SEDAN, AMIENS, ORLEANS, TOUL, km=25))
    st.put("frloire", at=[1.0, 47.65], move="retreat", via=[(1.5, 47.8)])
    st.put("frnorth", at=list(LILLE))
    st.put("frnorth", at=[2.5, 50.0], move="advance", via=[(2.8, 50.4)])
    st.put("g1", at=list(AMIENS), move="attack")
    st.put("g2", at=[1.7, 48.1], move="attack", via=[(3.0, 48.4)])
    conj(st)

    # 11 ── Jan: Bapaume, St Quentin, Le Mans
    st.step("jan-north-loire", "Bapaume, St. Quentin and Le Mans", "January 1871",
            """In January two more French armies were beaten in turn. The Army of the Loire was defeated at Le Mans on 10 to 12 January. In the north Gambetta forced Faidherbe, in poor health and short of supplies, to leave his fortresses and fight in the open. At Bapaume on 3 January his raw troops held their own but did not follow up, and on 19 January at St. Quentin the First Army, now under Goeben, routed and scattered the Army of the North. That released thousands of German troops for the east, where Bourbaki's army was still in the field.""",
            date=when(1871, 1, end=(1871, 1)),
            entities=[ent("Louis Faidherbe", "Q545751", role="Army of the North"),
                      ent("August Karl von Goeben", "Q65591", role="First Army at St. Quentin")])
    st.state("routeloire", line=chain(LOIRE_A, LOIRE_B))
    st.state("lemans", active=True, state="captured", by="g")
    st.state("stquentin", active=True, state="captured", by="g")
    st.state("occ", area=hull(WISSEMBOURG, SAARBRUCKEN, SEDAN, ST_QUENTIN, AMIENS, LE_MANS, ORLEANS, TOUL, km=25))
    st.put("frloire", at=list(LE_MANS), move="retreat", via=[(1.1, 47.9)])
    st.put("frnorth", at=list(ST_QUENTIN), move="advance", via=[BAPAUME])
    st.put("g1", at=[3.15, 49.80], move="attack", via=[(2.8, 49.85)])
    conj(st)
    st.put("g2", at=[0.6, 48.1], move="attack", via=[(1.2, 48.1)])
    conj(st)

    # 12 ── Empire proclaimed, armistice
    st.step("armistice", "The empire proclaimed at Versailles; the armistice", "18–28 January 1871",
            """On 18 January Wilhelm I was proclaimed German Emperor at the Palace of Versailles, outside the besieged capital; the southern states had joined the confederation on 1 January. No relief army had reached Paris and the city was starving, so Favre went to Versailles on 24 January to negotiate with Bismarck. The government agreed to hand over several forts outside Paris, and a 21-day truce took effect at midnight on 28 January. Gambetta at Bordeaux refused at first and then yielded, standing down on 6 February. Fighting went on in the east, which the French had asked to keep outside the truce.""",
            date=when(1871, 1, end=(1871, 2)),
            entities=[ent(*GERMAN_EMPIRE, role="proclaimed 18 January", show=True),
                      ent("Wilhelm I", "Q150652", role="proclaimed emperor"),
                      ent("Otto von Bismarck", "Q8442", role="negotiates the armistice")])
    st.state("paris", state="captured", by="g")
    st.state("versailles", active=True, state="held", by="g")
    st.state("bordeaux", active=True)
    st.hide("frnorth")   # scattered at St. Quentin
    st.note(offset_pt(VERSAILLES, -0.2, 0.15), "German Empire proclaimed", "event")

    # 13 ── East
    st.step("east", "Bourbaki's army and the Swiss border", "January–February 1871",
            """The Army of the East, assembled from Loire remnants under Bourbaki, marched north to relieve Belfort, outnumbering the Germans about 110,000 to 40,000. It reached the Lisaine in mid-January but could not break von Werder's line. The German Southern Army under Manteuffel then drove it into the mountains near the Swiss frontier. Bourbaki tried to kill himself, and on 1 February Clinchant led the last 87,000 across the border near Pontarlier, to be disarmed and interned by the Swiss. Belfort held until the armistice.""",
            date=when(1871, 1, end=(1871, 2)),
            entities=[ent("Justin Clinchant", "Q541546", role="takes the army into Switzerland"),
                      ent("Edwin von Manteuffel", "Q63558", role="Southern Army")])
    st.state("routeeast", active=True, line=chain(EAST_A, EAST_B))
    st.state("belfort", active=True, state="held", by="f")
    st.state("pontarlier", active=True)
    st.put("freast", start=[6.0, 47.25], at=list(PONTARLIER), move="advance", via=[(6.4, 47.5), (6.75, 47.55), (6.5, 47.2)])
    conj(st)
    st.put("gsouth", start=list(LANGRES), at=[6.1, 47.1], move="advance", via=[(5.6, 47.4)])
    conj(st)

    # 14 ── Aftermath
    st.step("aftermath", "A new Europe", "February–May 1871",
            """By the Treaty of Frankfurt of 10 May France lost most of Alsace and part of Lorraine to the new empire and agreed to pay a five-billion-franc indemnity, and the Third Republic became France's first lasting republican government. In Paris, after a brief German victory parade on 1 March, resentment at the government's handling of the war fed the Commune, which rose on 18 March. The war showed how railways, the telegraph and staff planning favoured the German armies, and it gave birth to French revanchism, which faded after 1880. Some 44,781 German soldiers died against 138,871 French; one estimate puts French civilian deaths at 450,000.""",
            date=when(1871, 2, end=(1871, 5)),
            entities=[ent(*GERMAN_EMPIRE, role="annexes Alsace-Lorraine", show=True),
                      ent(*REPUBLIC3, role="survives", show=True),
                      ent("Paris Commune", "Q133132", role="rises in March 1871")])
    st.state("alsace", active=True, state="captured", by="g", area=ANNEXED)
    st.state("strasbourg", state="captured", by="g")
    st.state("belfort", state="held", by="f")
    st.hide("freast")
    st.hide("frloire")

    features = [
        city("berlin", BERLIN, "Berlin", name="Berlin", kind="city"),
        city("paris", PARIS, "Paris", name="Paris", qid="Q90", kind="city"),
        city("versailles", VERSAILLES, "Versailles", name="Versailles", kind="city"),
        city("metz", METZ, "Metz", name="Metz", qid="Q22690", kind="city"),
        city("strasbourg", STRASBOURG, "Strasbourg", name="Strasbourg", qid="Q6602", kind="city"),
        city("orleans", ORLEANS, "Orléans", name="Orléans", kind="city"),
        city("amiens", AMIENS, "Amiens", name="Amiens", kind="city"),
        city("belfort", BELFORT, "Belfort", name="Belfort", kind="city"),
        city("pontarlier", PONTARLIER, "Pontarlier", name="Pontarlier", kind="town"),
        city("bordeaux", BORDEAUX, "Bordeaux", name="Bordeaux", kind="city"),
        site("wissembourg", WISSEMBOURG, "Wissembourg, 4 Aug 1870", "Battle of Wissembourg", None),
        site("worth", WOERTH, "Wörth, 6 Aug 1870", "Battle of Wörth", None),
        site("spicheren", SPICHEREN, "Spicheren, 6 Aug 1870", "Battle of Spicheren", None),   # the battle article's date; the war article says 5 August
        site("mars", MARS_LA_TOUR, "Mars-la-Tour, 16 Aug 1870", "Battle of Mars-la-Tour", None),
        site("gravelotte", GRAVELOTTE, "Gravelotte, 18 Aug 1870", "Battle of Gravelotte", None),
        site("sedan", SEDAN, "Sedan, 1 Sep 1870", "Battle of Sedan", None),
        site("coulmiers", COULMIERS, "Coulmiers, 9 Nov 1870", "Battle of Coulmiers", None, conjectural=True),
        site("lemans", LE_MANS, "Le Mans, 10–12 Jan 1871", "Battle of Le Mans", None),
        site("stquentin", ST_QUENTIN, "St. Quentin, 19 Jan 1871", "Battle of St. Quentin", None),
        region("occ", "front", "German-held territory, reconstructed", hull(WISSEMBOURG, SAARBRUCKEN, METZ, km=20), side="g", conjectural=True),
        region("alsace", "extent", "Most of Alsace and part of Lorraine, annexed", ANNEXED, side="g", conjectural=True),
        march("routeg3", "Third Army's advance", chain(G3_A), side="g", conjectural=True),
        march("routeg2", "Second Army's advance", chain(G2_A[:3]), side="g", conjectural=True),
        march("routefr", "Army of Châlons to Sedan", chain(FR_CH[:2]), side="f", conjectural=True),
        march("routeloire", "Army of the Loire", chain(LOIRE_A), side="f", conjectural=True),
        march("routeeast", "Army of the East to Pontarlier", chain(EAST_A[:2]), side="f", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="franco-prussian-war", kind="war",
        entity={"name": "Franco-Prussian War", "wikidata": "Q46083"},
        title="The Franco-Prussian War, 1870–1871",
        date_label="July 1870 – February 1871", year=1870,
        period={"start": {"year": 1870, "month": 7}, "end": {"year": 1871, "month": 5}},
        camera={"center": [4.4, 48.8], "zoom": 5.2},
        intro="""In July 1870 France declared war on Prussia after a quarrel over the Spanish throne that Bismarck turned to his advantage. In a month of fighting from 4 August the German armies, joined by Bavaria, Württemberg and Baden, drove the French from the frontier, shut Marshal Bazaine's army in Metz and captured Napoleon III with the Army of Châlons at Sedan. The Second Empire fell, but the new republic fought on: Paris was besieged from September, and armies raised on the Loire, in the north and in the east were beaten in turn through January 1871. The war ended with an armistice, the German Empire proclaimed at Versailles and most of Alsace and part of Lorraine annexed.""",
        outcome="Germany won. The German Empire was proclaimed, France became a republic and lost most of Alsace and part of Lorraine, and the Paris Commune followed.",
        uncertainty="""Unit positions between battles, march routes (the Third Army, the Second Army, the Army of Châlons, the Loire army and Bourbaki's army) and the shaded areas of German-held and annexed territory are reconstructions. Coulmiers is marked conjectural because its point is uncertain. The unit labels simplify the armies: the Third and Meuse Armies are shown as one force, and German army and corps moves after Metz are indicative. Where Wikipedia's war article and its battle articles disagree, the battle articles are followed: Spicheren on 6 August (the war article says 5 August) and St. Quentin on 19 January (it says 13 January). Historians disagree whether Bismarck deliberately provoked the French declaration of war or exploited events as they unfolded. The figure of 450,000 French civilian dead comes only from the war article's casualty table.""",
        legend=[{"swatch": "#475569", "label": "German march (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "French march (reconstructed)", "style": "line"},
                {"swatch": "#475569", "label": "German-held area (reconstructed)", "style": "fill"}],
        sources=[{"title": "Franco-Prussian War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Franco-Prussian_War", "kind": "web"},
                 {"title": "Army of Châlons — Wikipedia", "url": "https://en.wikipedia.org/wiki/Army_of_Ch%C3%A2lons", "kind": "web"},
                 {"title": "Battle of Spicheren — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Spicheren", "kind": "web"},
                 {"title": "Battle of Coulmiers — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Coulmiers", "kind": "web"},
                 {"title": "Battle of Amiens (1870) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Amiens_(1870)", "kind": "web"},
                 {"title": "Battle of Bapaume (1871) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Bapaume_(1871)", "kind": "web"},
                 {"title": "Battle of St. Quentin (1871) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_St._Quentin_(1871)", "kind": "web"},
                 {"title": "Proclamation of the German Empire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Proclamation_of_the_German_Empire", "kind": "web"}],
        sides=[{"id": "g", "name": "Germany", "color": "#475569", "polity": {"name": NGC[0], "wikidata": NGC[1]}},
               {"id": "f", "name": "France", "color": "#1d4ed8", "polity": {"name": EMPIRE2[0], "wikidata": EMPIRE2[1]}}],
        units=[{"id": "g1", "side": "g", "kind": "army", "label": "First Army (Steinmetz, later Manteuffel, Goeben)"},
               {"id": "gsouth", "side": "g", "kind": "army", "label": "Southern Army (Manteuffel)"},
               {"id": "g2", "side": "g", "kind": "army", "label": "Second Army (Friedrich Karl)"},
               {"id": "g3", "side": "g", "kind": "army", "label": "Third and Meuse Armies"},
               {"id": "frrhine", "side": "f", "kind": "army", "label": "Army of the Rhine (Bazaine)"},
               {"id": "fralsace", "side": "f", "kind": "army", "label": "MacMahon: Alsace, then Châlons"},
               {"id": "frloire", "side": "f", "kind": "army", "label": "Army of the Loire"},
               {"id": "frnorth", "side": "f", "kind": "army", "label": "Army of the North"},
               {"id": "freast", "side": "f", "kind": "army", "label": "Army of the East (Bourbaki)"}],
        features=features,
    )


def offset_pt(p, dlon, dlat):
    return [p[0] + dlon, p[1] + dlat]
