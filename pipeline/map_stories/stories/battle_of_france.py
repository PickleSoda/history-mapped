"""Battle of France, 10 May - 25 June 1940 — map story builder (schema 3, campaign).

Sources: the Wikipedia article "Battle of France", read through `brief` and `research`.
Anchors: towns from OSM-based `places` points (administrative centres); the battle sites Stonne and
Montcornet are the town points. Reconstructed: every army position and march line (the sources give
places and dates, not tracks), the panzer corridor and the northern pocket regions.

SUPPORT:
invasion: Battle of France > Invasion of the Netherlands; Battle of France > Invasion of Belgium; Battle of France > Fall Gelb (Case Yellow)
ardennes: Battle of France > Ardennes
sedan: Battle of France > Battle of Sedan
rotterdam: Battle of France > Invasion of the Netherlands
breakout: Battle of France > Collapse on the Meuse
coast: Battle of France > Allied counter-attacks; Battle of France > Channel coast
arras-halt: Battle of France > Halt orders
ports: Battle of France > Siege of Calais; Battle of France > Halt orders
dunkirk: Battle of France > Operation Dynamo
somme: Battle of France > Weygand line
open-city: Battle of France > Capture of Paris; Battle of France > Battle of the Alps; Italian invasion of France > lead
western-front: Battle of France > Weygand line; Battle of France > Capture of Paris
tiger: Battle of France > End of the Maginot line; Battle of France > Weygand line
armistice: Battle of France > Armistice; Battle of France > Battle of the Alps; Italian invasion of France > lead
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) from `places` (OSM administrative points) ──
SEDAN = (4.943, 49.703)
MONTHERME = (4.739, 49.884)
DINANT = (4.913, 50.259)
BASTOGNE = (5.717, 50.002)
MAASTRICHT = (5.691, 50.851)
EBEN_EMAEL = (5.667, 50.793)
ROTTERDAM = (4.478, 51.924)
GEMBLOUX = (4.694, 50.560)
BRUSSELS = (4.352, 50.847)
AMIENS = (2.296, 49.894)
ABBEVILLE = (1.834, 50.106)
NOYELLES = (1.707, 50.183)
ARRAS = (2.777, 50.291)
BOULOGNE = (1.612, 50.726)
CALAIS = (1.854, 50.952)
DUNKIRK = (2.377, 51.035)
LILLE = (3.064, 50.637)
PARIS = (2.348, 48.854)
ST_VALERY = (0.711, 49.860)
CHERBOURG = (-1.625, 49.643)
COMPIEGNE = (2.826, 49.418)
MONTCORNET = (4.018, 49.696)
STONNE = (4.926, 49.549)
METZ = (6.176, 49.120)
MENTON = (7.503, 43.775)
ST_QUENTIN = (3.288, 49.847)
TOURS = (0.689, 47.390)
VICHY = (3.420, 46.124)

# Waypoints (reconstructed: the sources name the places and days, not the tracks).
ARD1 = [(6.3, 50.1), BASTOGNE, (5.3, 49.85), SEDAN]
RUN1 = [SEDAN, MONTCORNET, ST_QUENTIN, AMIENS]
RUN2 = [AMIENS, ABBEVILLE, NOYELLES]
PORTS = [NOYELLES, (1.6, 50.45), BOULOGNE, CALAIS]
# The pocket by 19-20 May: Gort's divisions on the Scheldt (Valenciennes, Tournai, Oudenaarde, Ghent), Arras, the coast.
POCKET20 = [ARRAS, LILLE, (3.52, 50.36), (3.39, 50.61), (3.6, 50.85), (3.72, 51.05), (2.92, 51.2), DUNKIRK]
GERMANS = ("Nazi Germany", "Q7318")
FRANCE = ("French Third Republic", "Q70802")


def build() -> dict:
    st = Story()

    st.step("invasion", "The offensive opens in the north", "10 May 1940", """In the early hours of 10 May the Wehrmacht attacked the Netherlands, Belgium and Luxembourg. Glider-borne assault teams landed on Fort Eben-Emael, which controlled the junction of the Meuse and the Albert Canal, and disabled its main cupolas with hollow charges; paratroopers took the canal bridges, and the Belgian command pulled its divisions back five days earlier than planned. In the Netherlands an airborne attempt on The Hague failed. This northern thrust by Army Group B was the bait: the French First Army and the British Expeditionary Force moved forward into Belgium to meet it, as the Allied plan intended, while the real blow gathered to the south.""",
            date=when(1940, 5, 10), camera={"center": [4.6, 50.6], "zoom": 6.0},
            entities=[ent(*GERMANS, role="attacker", show=True), ent(*FRANCE, role="defender", show=True),
                      ent("Belgium", "Q31", role="invaded", show=True), ent("Kingdom of the Netherlands", "Q29999", role="invaded", show=True),
                      ent("Army Group B", "Q157572", role="northern thrust"), ent("British Expeditionary Force (WWII)", "Q3277777", role="Allied army"),
                      ent("Fedor von Bock", "Q70534", role="commander of Army Group B")])
    for fid in ("eben", "gembloux", "brussels", "route-b"):
        st.state(fid, active=True)
    st.state("route-b", line=chain([(6.8, 50.9), MAASTRICHT, GEMBLOUX]))
    st.put("gerb", start=[7.0, 50.9], at=[5.45, 50.75], move="advance", via=[MAASTRICHT])
    conj(st)
    st.put("ger18", start=[7.2, 52.2], at=[5.3, 52.0], move="advance")
    conj(st)
    st.put("bef", start=[3.1, 50.45], at=[4.55, 50.75], move="advance", via=[(3.8, 50.55)])
    conj(st)
    st.put("frnorth", start=[3.3, 50.2], at=[4.65, 50.45], move="advance")
    conj(st)
    st.put("gera", start=[6.9, 50.3], at=[6.35, 50.1], move="march")

    st.step("ardennes", "Through the Ardennes", "10-12 May 1940", """Army Group A, the main weight, drove into the Ardennes, which the French high command had expected to be impassable to tanks. Belgian Chasseurs Ardennais and French cavalry delayed it only briefly: the 1st Panzer Division was held at Bodange for about eight hours. The real enemy was congestion. Panzergruppe Kleist had more than 41,140 vehicles on four march routes, and on 13 May a jam about 250 km long stretched from the Meuse back to the Rhine. French pilots reported the columns but the reports were taken as secondary to the main attack in Belgium. The first German units reached the Meuse late on 12 May, with crossings planned at Sedan, Monthermé and Dinant.""",
            date=when(1940, 5, 10, end=(1940, 5, 12)), camera={"center": [5.4, 50.0], "zoom": 7.0},
            entities=[ent(*GERMANS, show=True), ent("Army Group A", "Q163259", role="main thrust"),
                      ent("Gerd von Rundstedt", "Q70527", role="commander of Army Group A")])
    for fid in ("bastogne", "sedan-c", "monthermes", "dinant", "route-a"):
        st.state(fid, active=True)
    st.state("route-a", line=chain(ARD1))
    st.put("gera", at=list(SEDAN), move="march", via=ARD1[1:-1])
    conj(st)

    st.step("sedan", "The Meuse is crossed at Sedan", "13 May 1940", """On 13 May Panzergruppe Kleist forced three crossings near Sedan with the 1st, 2nd and 10th Panzer Divisions. Instead of massing artillery slowly, the Germans put their air power into a narrow sector. Nine bomber wings flew 3,940 sorties and two dive-bomber wings flew 300, in an attack from morning until dusk. Some forward pillboxes survived and repulsed the 2nd and 10th Panzer crossings, but the reserve 55th Infantry Division behind them was shaken, its gunners fled, and German infantry were up to 8 km into the French zone by midnight at a cost of a few hundred casualties, much of the success due to just six platoons, mainly assault engineers.""",
            date=when(1940, 5, 13), camera={"center": [4.9, 49.75], "zoom": 8.5},
            entities=[ent(*GERMANS, show=True), ent(*FRANCE, show=True),
                      ent("Hermann Göring", "Q47906", role="commanded the Luftwaffe")])
    st.state("sedan-c", state="captured", by="ger")
    st.state("bridgehead", active=True, area=hull(SEDAN, (4.85, 49.8), (5.0, 49.62), km=7))

    st.step("rotterdam", "The Netherlands capitulates", "14 May 1940", """The German 18th Army bypassed the New Water Line from the south and took bridges at Rotterdam, and the 9th Panzer Division reached the city on 13 May. When the Dutch held the German advance there, Göring recommended bombing the city into submission and Hitler agreed. Bombers of Kampfgeschwader 54 destroyed the centre and killed between 800 and 980 people. Fearing more raids on other cities, the Dutch army surrendered, except in Zeeland, on the evening of 14 May. Queen Wilhelmina set up a government in exile in Britain.""",
            date=when(1940, 5, 14), camera={"center": [4.8, 51.7], "zoom": 7.0},
            entities=[ent(*GERMANS, show=True), ent("Kingdom of the Netherlands", "Q29999", show=True),
                      ent("18th Army", "Q200121", role="took Rotterdam")])
    st.state("rotterdam-c", active=True, state="captured", by="ger")
    st.put("ger18", at=list(ROTTERDAM), move="advance", via=[(5.3, 51.72), (4.64, 51.7)])
    conj(st)

    st.step("breakout", "Out of the bridgehead", "14-17 May 1940", """Kleist, on Hitler's behalf, ordered Guderian to limit his moves to 8 km before consolidating, and on 14 May Rundstedt confirmed the order. By threatening to resign, Guderian got Kleist to agree to the wording "reconnaissance in force" and kept going, turning the 1st and 2nd Panzer Divisions westwards down the Somme valley. The French Second Army tried to eliminate the bridgehead; at Stonne the village changed hands 17 times and fell to the Germans for the last time on the evening of 17 May. On 15 May the German advance undercut the French Ninth Army, which collapsed and surrendered in large numbers.""",
            date=when(1940, 5, 14, end=(1940, 5, 17)), camera={"center": [4.4, 49.8], "zoom": 8.0},
            entities=[ent(*GERMANS, show=True), ent("Second Army (France)", "Q209507", role="defended near Sedan"),
                      ent("Ninth Army (France)", "Q2818788", role="collapsed on 15 May")])
    st.state("stonne", active=True, state="contested")
    st.state("route-run", active=True, line=chain([SEDAN, (4.5, 49.7), MONTCORNET]))
    st.put("gera", at=list(MONTCORNET), move="advance", via=[(4.5, 49.7)])
    conj(st)
    st.put("frnorth", at=[3.7, 50.4], move="retreat", via=[(4.2, 50.45)])
    conj(st)
    st.put("bef", at=[3.9, 50.65], move="retreat")
    conj(st)

    st.step("coast", "The dash to the Channel", "17-20 May 1940", """On 17 May the 4th Armoured Division, under de Gaulle, struck from the south at Montcornet, where Guderian had his corps headquarters, and scored an early success; flank pressure and dive-bombing broke it up. De Gaulle attacked again on 19 May, came within a mile of the headquarters, and withdrew on 20 May. Meanwhile Guderian, free to move from 19 May, took Amiens and the Somme bridge at Abbeville. On 20 May a 2nd Panzer Division reconnaissance unit reached Noyelles-sur-Mer and saw the Somme estuary and the Channel, cutting off the Allied armies in the north.""",
            date=when(1940, 5, 17, end=(1940, 5, 20)), camera={"center": [3.2, 50.1], "zoom": 7.2},
            entities=[ent(*GERMANS, show=True), ent(*FRANCE, show=True),
                      ent("Maurice Gamelin", "Q218280", role="French commander-in-chief"), ent("Gaston Billotte", "Q940480", role="commanded the northern army group")])
    for fid in ("montcornet", "amiens", "abbeville", "noyelles", "route-run"):
        st.state(fid, active=True)
    st.state("route-run", line=chain([SEDAN, (4.5, 49.7), MONTCORNET, ST_QUENTIN, AMIENS, ABBEVILLE, NOYELLES]))
    st.state("pocket", active=True, area=hull(*POCKET20, km=12))
    st.put("gerb", at=[3.95, 50.8], move="advance")
    conj(st)
    st.state("corridor", active=True, area=hull(SEDAN, MONTCORNET, ST_QUENTIN, AMIENS, ABBEVILLE, km=15))
    st.put("gera", at=list(NOYELLES), move="advance", via=[ST_QUENTIN, AMIENS, ABBEVILLE])
    conj(st)
    st.put("frnorth", at=[3.4, 50.5], move="retreat")
    conj(st)
    st.put("bef", at=[3.2, 50.35], move="retreat")
    conj(st)

    st.step("arras-halt", "Arras and the pause", "21-22 May 1940", """The Franco-British counter-attack at Arras was small, but the historian Frieser argues it had a disproportionate effect because the German high command feared for its flanks. Kleist saw a serious threat and Kluge, backed by Rundstedt, ordered the tanks to halt; on 22 May Rundstedt ordered the Arras situation restored before the advance on Boulogne and Calais, and Hitler ordered mobile units to operate on either side of the town. Frieser holds that without the halts the later halt order of 24 May would have been irrelevant, since Dunkirk would already have fallen. The pause bought the Allies roughly a day.""",
            date=when(1940, 5, 21, end=(1940, 5, 22)), camera={"center": [2.6, 50.4], "zoom": 8.0},
            entities=[ent(*GERMANS, show=True), ent("Gerd von Rundstedt", "Q70527", role="backed the halt"),
                      ent("John Vereker, 6th Viscount Gort", "Q334984", role="commanded the BEF")])
    st.state("arras", active=True, state="contested")
    st.put("bef", at=[2.9, 50.4], move="attack", via=[(3.05, 50.38)])
    conj(st)

    st.step("ports", "Boulogne and Calais", "23-27 May 1940", """After the pause the race for the ports began. On 23 May Gort ordered a retreat from Arras, having no faith in the Weygand plan. The 2nd Panzer Division assaulted Boulogne, whose French and British defenders surrendered on 25 May; Royal Navy ships had taken off 4,286 men. The 10th Panzer Division attacked Calais on 24 May, where British armour and a motor brigade, hastily landed the day before, held the town with the French. German troops broke into the fortified city at around 13:30 on 26 May, half an hour before Guderian's deadline, and the British held the docks until the morning of 27 May. About 440 men were evacuated, and about 60 per cent of the Allied personnel were killed or wounded.""",
            date=when(1940, 5, 23, end=(1940, 5, 27)), camera={"center": [2.3, 50.7], "zoom": 8.2},
            entities=[ent(*GERMANS, show=True), ent("British Expeditionary Force (WWII)", "Q3277777", role="held Calais")])
    for fid in ("boulogne", "calais", "route-ports"):
        st.state(fid, active=True)
    st.state("route-ports", line=chain(PORTS))
    st.state("boulogne", state="captured", by="ger")
    st.state("calais", state="captured", by="ger")
    st.put("gera", at=list(CALAIS), move="advance", via=[(1.6, 50.45), BOULOGNE])
    conj(st)
    st.put("bef", at=[2.5, 50.75], move="retreat")
    conj(st)

    st.step("dunkirk", "Operation Dynamo", "26 May - 4 June 1940", """Operation Dynamo began on 26 May. Belgium's Leopold III surrendered on 27 May, with effect the next day, opening a gap from Ypres to Dixmude. The French First Army, mostly left around Lille, held out in the siege of Lille until about 50,000 men capitulated on 31 May, and by drawing off German forces it let some 70,000 Allied soldiers escape. In all, 338,226 men were evacuated; some 30,000 to 40,000 French rearguard remained to be captured. Heavy equipment was left behind.""",
            date=when(1940, 5, 26, end=(1940, 6, 4)), camera={"center": [2.6, 50.9], "zoom": 8.5},
            entities=[ent(*GERMANS, show=True), ent("Leopold III of Belgium", "Q12973", role="surrendered the Belgian army"),
                      ent("British Expeditionary Force (WWII)", "Q3277777", role="evacuated"), ent("Hermann Göring", "Q47906", role="promised the Luftwaffe would prevent escape")])
    for fid in ("dunkirk-c", "lille"):
        st.state(fid, active=True)
    st.state("lille", state="captured", by="ger")
    st.put("bef", at=list(DUNKIRK), move="retreat", via=[(2.6, 50.9)])
    conj(st)
    st.put("frnorth", at=list(LILLE), move="retreat")
    conj(st)
    st.state("pocket", area=hull(DUNKIRK, (2.865, 51.033), (2.885, 50.85), LILLE, (2.75, 50.6), km=12))

    st.step("somme", "The Weygand line holds for a time", "5 June 1940", """Fall Rot began on 5 June on the Somme and the Aisne. Weygand had chosen defence in depth, turning small towns into fortified hedgehogs with new divisions behind to counter-attack; about 112,000 French soldiers evacuated from Dunkirk had been returned through Normandy and Brittany ports, and the French Seventh and Tenth armies were rebuilt. The 47 divisions of Army Group B attacked on either side of Paris and did not break through in the first 48 hours. On the Aisne the XVI Panzerkorps lost 80 of 500 armoured vehicles in its first attack. The Germans relied on the Luftwaffe to silence French artillery, and progress came only late on the third day.""",
            date=when(1940, 6, 5), camera={"center": [2.4, 49.6], "zoom": 7.5},
            entities=[ent(*GERMANS, show=True), ent(*FRANCE, show=True),
                      ent("Maxime Weygand", "Q170357", role="French commander-in-chief")])
    st.hide("bef")
    st.hide("frnorth")
    st.hide("ger18")
    st.hide("gera")
    st.state("somme-line", active=True)
    st.state("pocket", active=False)
    st.state("corridor", active=False)
    st.put("frsomme", start=[2.3, 49.1], at=[2.2, 49.65], move="march")
    conj(st)
    st.put("gerb", at=[2.4, 50.0], move="attack", via=[(3.3, 50.3)])
    conj(st)

    st.step("open-city", "Italy joins; Paris an open city", "10-13 June 1940", """On 10 June Mussolini's Italy declared war on France and Britain. Italy was not prepared for war, and little happened on the Alpine front until 21 June, when it launched a general offensive; the Italian 1st and 4th armies advanced only a few kilometres against determined French resistance, taking Menton and a few Alpine towns before the Franco-Italian armistice halted them. On 10 June, too, Reynaud declared Paris an open city, and the German 18th Army deployed against it. On 13 June Churchill attended the Anglo-French Supreme War Council at Tours and proposed a Franco-British union, which the French refused.""",
            date=when(1940, 6, 10, end=(1940, 6, 13)), camera={"center": [4.0, 46.6], "zoom": 5.4},
            entities=[ent("Kingdom of Italy", "Q172579", role="declared war on 10 June", show=True), ent(*FRANCE, show=True), ent(*GERMANS, show=True)])
    for fid in ("menton", "paris", "tours"):
        st.state(fid, active=True)
    st.put("it", at=[7.6, 43.86])
    st.put("ger18", start=[2.6, 49.6], at=[2.45, 49.2], move="advance")
    conj(st)

    st.step("western-front", "Normandy and Paris", "12-14 June 1940", """South of Abbeville the French Tenth Army was forced back to Rouen and over the Seine. The 7th Panzer Division forced the surrender of the British 51st (Highland) Division and the French IX Corps at Saint-Valery-en-Caux on 12 June, then crossed the Seine and raced through Normandy. On 14 June German troops occupied Paris, which had been declared an open city. German spearheads were overextended and vulnerable to counter-attack, but the Luftwaffe prevented the French from concentrating, and the fear of air attack negated their mobility.""",
            date=when(1940, 6, 12, end=(1940, 6, 14)), camera={"center": [1.4, 49.2], "zoom": 6.8},
            entities=[ent(*GERMANS, show=True), ent(*FRANCE, show=True)])
    st.state("st-valery", active=True, state="captured", by="ger")
    st.state("paris", state="captured", by="ger")
    st.put("ger7", start=list(ABBEVILLE), at=list(ST_VALERY), move="advance", via=[(1.15, 49.85)])
    conj(st)
    st.put("ger18", at=list(PARIS), move="advance")
    conj(st)
    st.put("frsomme", at=[1.8, 48.6], move="retreat", via=[(2.1, 49.2)])
    conj(st)

    st.step("tiger", "Cherbourg and the Maginot line", "15-18 June 1940", """On 15 June Army Group C launched Operation Tiger, a frontal assault across the Rhine, against a Maginot line left to small forces: most divisions of the French 2nd and 3rd Army Groups had been moved to the Weygand line on the Somme, and the last well-equipped forces were preparing to leave. The same day Operation Little Bear crossed the Rhine into the Colmar area. Earlier attacks on the line had failed, one costing the Germans 46 dead and 251 wounded for two French killed. The fortifications fell one by one; Ouvrage Schoenenbourg fired 15,802 rounds of 75 mm, and its armour protected it from fatal damage. Army Group A pushed into the rear of the line, and on 17 June Guderian's corps reached the Swiss border, cutting the Maginot defences off from the rest of France. In the west the 7th Panzer Division took the port of Cherbourg on 18 June.""",
            date=when(1940, 6, 15, end=(1940, 6, 18)), camera={"center": [2.5, 48.8], "zoom": 5.6},
            entities=[ent(*GERMANS, show=True), ent("Army Group C", "Q313823", role="attacked the Maginot line")])
    for fid in ("metz", "cherbourg"):
        st.state(fid, active=True)
    st.state("cherbourg", state="captured", by="ger")
    st.put("gerc", start=[7.75, 48.1], at=[7.38, 48.08], move="attack")
    conj(st)
    st.put("gera", start=[4.4, 49.45], at=[6.36, 46.92], move="advance", via=[(5.0, 48.6)])
    conj(st)
    st.put("ger7", at=list(CHERBOURG), move="advance", via=[(1.0, 49.3), (0.23, 49.15), (-0.7, 49.2), (-1.25, 49.28), (-1.47, 49.5)])
    conj(st)

    st.step("armistice", "Compiègne and the armistice", "16-25 June 1940", """Reynaud resigned on 16 June and Pétain, who succeeded him, announced on the radio that he would seek an armistice. Hitler chose the Forest of Compiègne, the site of the 1918 armistice, and on 21 June opened the negotiations in the same railway carriage, just moved from a museum to the spot where it had stood in 1918. Negotiations were left to Keitel, and the armistice was signed on 22 June at 18:36 French time by Keitel and Huntziger. It took effect at 00:35 on 25 June, after the Franco-Italian armistice was signed near Rome on 24 June. On 27 June German troops occupied the Basque Country coast.""",
            date=when(1940, 6, 16, end=(1940, 6, 25)), camera={"center": [2.6, 47.8], "zoom": 5.2},
            entities=[ent(*GERMANS, show=True), ent("Vichy France", "Q69808", role="state set up after the armistice", show=True),
                      ent(*FRANCE, show=True)])
    for fid in ("compiegne", "vichy"):
        st.state(fid, active=True)
    st.state("compiegne", state="founded")
    st.put("frsomme", at=list(TOURS), move="retreat", via=[(1.2, 47.9)])
    conj(st)
    st.state("menton", active=True, state="captured", by="it")
    st.put("it", at=list(MENTON), move="advance")
    conj(st)

    features = [
        city("eben", EBEN_EMAEL, "Fort Eben-Emael", kind="site"),
        city("gembloux", GEMBLOUX, "Gembloux Gap"),
        city("brussels", BRUSSELS, "Brussels"),
        city("bastogne", BASTOGNE, "Bastogne"),
        city("sedan-c", SEDAN, "Sedan"),
        city("monthermes", MONTHERME, "Monthermé"),
        city("dinant", DINANT, "Dinant"),
        city("rotterdam-c", ROTTERDAM, "Rotterdam", kind="port"),
        city("stonne", STONNE, "Stonne", kind="site"),
        city("montcornet", MONTCORNET, "Montcornet", kind="site"),
        city("amiens", AMIENS, "Amiens"),
        city("abbeville", ABBEVILLE, "Abbeville"),
        city("noyelles", NOYELLES, "Noyelles-sur-Mer", kind="site"),
        city("arras", ARRAS, "Arras", kind="site"),
        city("boulogne", BOULOGNE, "Boulogne", kind="port"),
        city("calais", CALAIS, "Calais", kind="port"),
        city("dunkirk-c", DUNKIRK, "Dunkirk", kind="port"),
        city("lille", LILLE, "Lille"),
        city("menton", MENTON, "Menton"),
        city("paris", PARIS, "Paris", name="Paris"),
        city("tours", TOURS, "Tours"),
        city("st-valery", ST_VALERY, "Saint-Valery-en-Caux", kind="port"),
        city("metz", METZ, "Metz"),
        city("cherbourg", CHERBOURG, "Cherbourg", kind="port"),
        city("compiegne", COMPIEGNE, "Compiègne"),
        city("vichy", VICHY, "Vichy"),
        city("somme-line", (2.3, 49.75), "Somme and Aisne line", kind="label"),
        march("route-b", "Army Group B in the north", chain([(6.8, 50.9), MAASTRICHT, GEMBLOUX]), side="ger"),
        march("route-a", "Army Group A through the Ardennes", chain(ARD1), side="ger"),
        march("route-run", "Panzer thrust to the Channel", chain([SEDAN, (4.5, 49.7), MONTCORNET]), side="ger"),
        march("route-ports", "To Boulogne and Calais", chain(PORTS), side="ger"),
        region("bridgehead", "front", "Sedan bridgehead", hull(SEDAN, (4.85, 49.8), (5.0, 49.62), km=7), side="ger"),
        region("pocket", "front", "Allied armies cut off in the north (reconstructed)", hull(*POCKET20, km=12), side="fr"),
        region("corridor", "extent", "Panzer corridor (reconstructed)", hull(SEDAN, MONTCORNET, ST_QUENTIN, AMIENS, ABBEVILLE, km=15), side="ger"),
    ]
    return st.doc(
        schema=3, slug="battle-of-france", kind="campaign",
        entity={"name": "Battle of France", "wikidata": "Q151340"},
        title="Battle of France, 1940: breakthrough to the Channel and Paris", date_label="10 May - 25 June 1940", year=1940,
        period={"start": {"year": 1940, "month": 5, "day": 10}, "end": {"year": 1940, "month": 6, "day": 25}},
        camera={"center": [3.5, 49.5], "zoom": 5.6},
        intro="""On 10 May 1940 Germany attacked the Netherlands, Belgium, Luxembourg and France. The plan, Fall Gelb, was reshaped after the Manstein proposal and, in February, shifted its main effort to the Ardennes: Army Group B drew the French First Army and the British Expeditionary Force into Belgium while Army Group A's panzers crossed the Ardennes, forced the Meuse at Sedan and raced down the Somme valley to the Channel. The Allied armies in the north were pocketed and evacuated from Dunkirk. Fall Rot, begun on 5 June, then pushed south and took Paris on 14 June. Italy entered on 10 June, and an armistice signed at Compiègne on 22 June took effect on 25 June.""",
        outcome="Germany and Italy won. France signed an armistice; the north and west were occupied, Alsace-Lorraine annexed and Vichy France set up.",
        uncertainty="""Every army position and march line is reconstructed: only places and days are recorded, not tracks, so the unit positions and the Ardennes, Somme and Normandy routes are conjectural, as are the outlines of the panzer corridor and the northern pocket, set around named places. Dates are those of the main events: the Dutch army surrendered on 14 May and signed the capitulation on 15 May; the Belgian surrender of 27 May was postponed until 28 May. Losses vary: German deaths are commonly put at 27,074, but by a German count of 1944 army deaths may have been as high as 46,059; French military deaths are 85,310 according to the French Defence Historical Service and between 55,000 and 85,000 in some recent French research. Dunkirk figures differ between accounts. One has about 28,000 men lifted on Dynamo's first day and 338,226 evacuated in all, 199,226 of them British and 139,000 French, yet also gives 139,732 British and 139,097 French evacuated and a further 20,000 British and 98,000 French saved between 31 May and 4 June. Another has 27,936 men embarked before Dynamo began and most of the remaining 198,315 evacuated between 26 May and 4 June, a total of 224,320 British troops, along with 139,097 French and some Belgians. The weight given to the halt after Arras follows Frieser's reading.""",
        legend=[{"swatch": "#475569", "label": "German thrust (reconstructed)", "style": "line"},
                {"swatch": "#475569", "label": "Panzer corridor / bridgehead", "style": "fill"},
                {"swatch": "#2563eb", "label": "Cut-off Allied armies", "style": "fill"}],
        sources=[{"title": "Battle of France - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_France", "kind": "web"},
                 {"title": "Italian invasion of France - Wikipedia", "url": "https://en.wikipedia.org/wiki/Italian_invasion_of_France", "kind": "web"},
                 {"title": "British Expeditionary Force (World War II) - Wikipedia", "url": "https://en.wikipedia.org/wiki/British_Expeditionary_Force_(World_War_II)", "kind": "web"}],
        sides=[{"id": "ger", "name": "Germany", "color": "#475569", "polity": {"name": GERMANS[0], "wikidata": GERMANS[1]}},
               {"id": "it", "name": "Italy", "color": "#16a34a", "polity": {"name": "Kingdom of Italy", "wikidata": "Q172579"}},
               {"id": "fr", "name": "France", "color": "#2563eb", "polity": {"name": FRANCE[0], "wikidata": FRANCE[1]}},
               {"id": "uk", "name": "Britain", "color": "#dc2626", "polity": {"name": "United Kingdom", "wikidata": "Q145"}}],
        units=[{"id": "gerb", "side": "ger", "kind": "army", "label": "Army Group B"},
               {"id": "ger18", "side": "ger", "kind": "army", "label": "18th Army"},
               {"id": "gera", "side": "ger", "kind": "army", "label": "Army Group A (panzers)"},
               {"id": "ger7", "side": "ger", "kind": "army", "label": "7th Panzer Division"},
               {"id": "gerc", "side": "ger", "kind": "army", "label": "Army Group C"},
               {"id": "it", "side": "it", "kind": "army", "label": "Italian armies"},
               {"id": "bef", "side": "uk", "kind": "army", "label": "British Expeditionary Force"},
               {"id": "frnorth", "side": "fr", "kind": "army", "label": "French First Army"},
               {"id": "frsomme", "side": "fr", "kind": "army", "label": "French armies on the Somme"}],
        features=features,
    )
