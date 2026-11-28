"""Gallic Wars, 58-50 BC - map story builder (schema 3, war).
Sources: the Wikipedia article "Gallic Wars" and the articles on Bibracte, the Sabis, Alesia, Avaricum and Caesar's invasions of
Britain, read through `brief` and `research`.
Anchors: town and battle points from their P625 or the OSM place points the `places` tool returns; the Roman marches are
reconstructed between them; the Helvetii route, the Alsace battle, the Rhine bridge, the landing, the Thames crossing and the
camps of 54 BC are conjectural; every region is a hull around named places."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# places (lon, lat)
SWISS = (7.0, 46.9)          # Swiss plateau, conjectural centre
GENEVA = (6.147, 46.202)     # places
SAONE = (4.85, 46.2)         # conjectural crossing
BIBRACTE = (4.033, 46.917)   # Wikidata P625 of the battle
VESONTIO = (6.024, 47.238)   # places
ALSACE = (7.1, 47.8)         # conjectural battlefield near the Rhine
REIMS = (4.032, 49.258)      # places
SABIS = (3.442, 50.233)      # Wikidata P625
VANNES = (-2.760, 47.659)    # places
LOIRE_MOUTH = (-2.2, 47.28)  # conjectural shipyards
NEUWIED = (7.466, 50.430)    # places, conjectural bridge area
BOULOGNE = (1.612, 50.726)   # places
PEGWELL = (1.38, 51.33)      # archaeological suggestion in the article
THAMES = (-0.4, 51.4)        # conjectural crossing
WHEATHAMPSTEAD = (-0.294, 51.813)  # places; the Britain article's "possibly" stronghold
FORT_ECLUSE = (5.893, 46.121)  # places; the Jura pass the Helvetii article names
LAUSANNE = (6.633, 46.522)   # places
QUIBERON_BAY = (-3.003, 47.534)  # places; the sea battle "near Quiberon Bay"
DOVER = (1.313, 51.125)      # places; the hills of the first landing attempt (conj.)
BORDEAUX = (-0.580, 44.841)  # places, hull anchor for Aquitania
BAYONNE = (-1.474, 43.495)   # places, hull anchor for Aquitania
AIX = (5.447, 43.530)        # places, hull anchor for the old province
AMIENS = (2.30, 49.89)
NERVII_CAMP = (3.9, 50.4)    # conjectural
EBURONES = (5.6, 50.5)       # conjectural
AGEDINCUM = (3.28, 48.2)
CENABUM = (1.909, 47.903)    # places
AVARICUM = (2.399, 47.081)   # P625
GERGOVIA = (3.125, 45.708)   # P625
ALESIA = (4.500, 47.537)     # P625 of the siege
LUTETIA = (2.348, 48.854)    # places
NARBONNE = (3.004, 43.184)   # places
LYON = (4.832, 45.758)
COLOGNE = (6.960, 50.938)
SANS = None

ROME = ("Roman Republic", "Q17167")
GAULS = ("Gauls", "Q273854")

SEG1 = [GENEVA, SAONE, (4.6, 46.6), BIBRACTE]
SEG2 = [BIBRACTE, (5.3, 46.9), VESONTIO, ALSACE]
SEG3 = [ALSACE, (5.0, 48.6), REIMS, SABIS]
SEG4 = [SABIS, (2.3, 48.6), (0.5, 47.7), VANNES]
SEG5 = [VANNES, (2.0, 48.8), REIMS, (5.5, 50.0), NEUWIED]
SEG6 = [NEUWIED, (4.0, 50.6), BOULOGNE]
SEG7 = [BOULOGNE, (2.3, 49.9), NERVII_CAMP, EBURONES]
SEG8 = [EBURONES, (3.3, 48.2), CENABUM, AVARICUM]
SEG9 = [AVARICUM, (2.8, 46.4), GERGOVIA, (3.7, 46.7), ALESIA]
BRIT55 = [BOULOGNE, (1.5, 51.0), PEGWELL]
BRIT54 = [BOULOGNE, (1.5, 51.0), PEGWELL, (0.6, 51.3), THAMES, WHEATHAMPSTEAD]
HELV = [SWISS, LAUSANNE, GENEVA, FORT_ECLUSE, (5.45, 46.15), SAONE]
GAUL50 = [NARBONNE, AIX, LYON, GENEVA, COLOGNE, SABIS, BOULOGNE, REIMS, LUTETIA, VANNES, BORDEAUX, BAYONNE]


def build() -> dict:
    st = Story()

    st.step("helvetii", "The Helvetii leave their land", "Spring 58 BC", """The Helvetii of the Swiss plateau burned their villages and set out about 28 March 58 BC to resettle in western Gaul. Caesar, governor of the province, stalled them while he raised legions, then refused them passage at Geneva. They turned north through the lands of the Sequani, over the Jura by the narrow pass at Fort l'Ecluse, avoiding Roman land, but Caesar took the migration as his casus belli and followed. The historian Kate Gilliver calls it "an aggressive war of expansion" by a general seeking to advance his career. The rest of the migrants' route is a reconstruction.""",
            date=when(-58, 3, end=(-58, 6)), camera={"center": [5.8, 46.8], "zoom": 5.4},
            entities=[ent(*ROME, role="Caesar's republic", show=True), ent("Helvetii", "Q48616", role="migrating confederation"),
                      ent("Julius Caesar", "Q1048", role="governor of Transalpine Gaul")])
    st.state("geneva", active=True)
    st.state("route", active=True, line=chain(SEG1[:2]))
    st.put("helvetii", start=list(SWISS), at=list(SAONE), move="migrate", via=HELV[1:-1])
    st.put("caesar", at=list(GENEVA))
    conj(st)

    st.step("bibracte", "Saone and Bibracte", "Summer 58 BC", """Caesar caught the Helvetii at the Saone with about three quarters of them across and cut down those still on the near bank. He bridged the river and followed. Short of supplies, he turned toward the Aeduan town of Bibracte, and the Helvetii, joined by the Boii and Tulingi, attacked. After a hard day's fighting they were routed, surrendered and were sent home. Caesar had 24,000 to 30,000 legionaries and some auxiliaries, many of them Gauls. He claimed a captured census of 368,000 Helvetii; historians put the total at 20,000 to 50,000.""",
            date=when(-58, 6, end=(-58, 8)), camera={"center": [5.0, 46.7], "zoom": 6.0},
            entities=[ent(*ROME, show=True), ent("Battle of Bibracte", "Q635028", role="defeat of the Helvetii"),
                      ent("Helvetii", "Q48616")])
    st.state("route", line=chain(SEG1))
    st.state("bibracte", active=True, state="contested")
    st.put("helvetii", at=list(offset(BIBRACTE, east=-6000, north=-3000)), move="migrate", via=[(4.6, 46.5)])
    st.put("caesar", at=list(BIBRACTE), move="march", via=[SAONE])
    conj(st)

    st.step("ariovistus", "Against Ariovistus", "September 58 BC", """With the Helvetii beaten, Gallic chiefs led by the Aeduan Diviciacus asked Caesar to deal with the Suebian king Ariovistus, who had crossed the Rhine and was taking land in eastern Gaul. Caesar reached Vesontio before him, calmed a panic among his officers and men, and marched toward the king. A charge led by Publius Crassus decided the battle, and the Suebi fled back over the Rhine. Scholars have placed the battlefield anywhere from the Belfort region to the Upper Alsace plain; the point is conjectural.""",
            date=when(-58, 9), camera={"center": [6.6, 47.5], "zoom": 6.2},
            entities=[ent(*ROME, show=True), ent("Suebi", "Q155085", role="Germanic people"),
                      ent("Ariovistus", "Q316833", role="Suebian king")])
    st.state("route", line=chain(SEG1, SEG2))
    st.state("vesontio", active=True, state="captured", by="r")
    st.state("bibracte", state="held")
    st.hide("helvetii")
    st.put("ariovistus", start=[8.3, 48.2], at=list(offset(ALSACE, east=6000, north=4000)), move="advance")
    st.put("caesar", at=list(ALSACE), move="march", via=[(5.3, 46.9), VESONTIO])
    conj(st)

    st.step("belgae", "The Belgae and the Sabis", "Summer 57 BC", """Fearing Roman interference, the Belgic tribes formed a union. Caesar, now with eight legions, won over the Remi and saved their oppidum of Bibrax, and the Belgic army broke up for lack of supplies. At the river Sabis the Nervii, with the Atrebates and Viromandui, burst out of the woods, took his half-built camp and outflanked his right wing before the Tenth and the late legions turned the battle. By Caesar's account the Nervii were almost wiped out. The battle is placed near modern Saulzoir.""",
            date=when(-57, 6, end=(-57, 8)), camera={"center": [3.8, 49.6], "zoom": 6.0},
            entities=[ent(*ROME, show=True), ent("Battle of the Sabis", "Q1268733", role="Nervian ambush"),
                      ent("Nervii", "Q756812", role="Belgic tribe"), ent("Gauls", "Q273854")])
    st.state("route", line=chain(SEG1, SEG2, SEG3))
    st.state("reims", active=True, state="held")
    st.state("sabis", active=True, state="contested")
    st.state("conquered57", active=True, area=hull(REIMS, SABIS, BIBRACTE, GENEVA, VESONTIO, km=40))
    st.hide("ariovistus")
    st.put("belgae", start=[3.6, 50.5], at=list(offset(SABIS, east=-4000, north=3000)), move="attack")
    st.put("caesar", at=list(SABIS), move="march", via=[(5.0, 48.6), REIMS])
    conj(st)

    st.step("veneti", "The Veneti and the sea war", "Summer 56 BC", """Caesar's legates fanned out to Normandy and Aquitania while he faced the Veneti of Brittany, a seafaring people who had seized Roman officers sent for grain and fortified their coastal strongholds. He had new ships built and met them near the mouth of the Loire. In the battle near Quiberon Bay Roman ships grappled the heavy Venetic vessels, and when the wind dropped they caught and boarded them. Caesar executed the Venetic elders and sold the rest into slavery. Caesar's own route to Brittany is reconstructed.""",
            date=when(-56, 6, end=(-56, 9)), camera={"center": [-1.5, 47.8], "zoom": 6.4},
            entities=[ent(*ROME, show=True), ent("Veneti", "Q847760", role="Armorican seafarers")])
    st.state("vannes", active=True, state="captured", by="r")
    st.state("conquered57", area=hull(REIMS, SABIS, BIBRACTE, GENEVA, VESONTIO, VANNES, LUTETIA, km=40))
    st.hide("belgae")
    st.put("veneti", start=list(offset(QUIBERON_BAY, east=-4000)), at=list(offset(QUIBERON_BAY, east=-1000, north=-3000)), move="sail")
    st.put("romfleet", start=list(LOIRE_MOUTH), at=list(offset(QUIBERON_BAY, east=4000, north=-5000)), move="sail", via=[(-2.6, 47.22), (-2.88, 47.42)])
    st.put("caesar", at=list(VANNES), move="march", via=SEG4[1:3])
    conj(st)

    st.step("rhine", "Across the Rhine", "Summer 55 BC", """The Usipetes and Tencteri, pushed out by the Suebi, crossed the Rhine in search of land, and Caesar refused to let them settle in Gaul. After 800 of their horsemen routed 5,000 of his Gallic auxiliaries, he fell on their camp and killed many, women and children included, an act his enemies in the Senate wished to prosecute. He then built a timber bridge in about ten days, raided the Suebian side in a campaign of 18 days, and burned the bridge. The sites are not located in the sources.""",
            date=when(-55, 5, end=(-55, 8)), camera={"center": [6.2, 50.6], "zoom": 6.3},
            entities=[ent(*ROME, show=True), ent("Suebi", "Q155085")])
    st.state("route", line=chain(SEG1, SEG2, SEG3, SEG4, SEG5))
    st.state("rhinebridge", active=True, state="founded")
    st.hide("veneti"); st.hide("romfleet"); st.hide("caesar")
    st.put("usipetes", start=[6.6, 51.8], at=[5.8, 51.1], move="migrate")
    st.put("caesar", start=list(VANNES), at=list(NEUWIED), move="march", via=[(2.0, 48.8), REIMS, (5.5, 50.0)])
    conj(st)

    st.step("britain55", "The first landing in Britain", "August 55 BC", """Caesar crossed the Channel after midnight on 23 August with two legions; the cavalry transports failed to make the passage. The Britons shadowed the fleet along the coast and waited for it with horse and chariots. The legions hesitated in the deep water until the standard-bearer of the Tenth leapt in and the men followed to protect the standard. Without cavalry Caesar could not pursue; storms wrecked part of his fleet, and with the season nearly over he withdrew. Modern finds suggest Pegwell Bay for the landing.""",
            date=when(-55, 8, end=(-55, 9)), camera={"center": [1.4, 51.1], "zoom": 7.2},
            entities=[ent(*ROME, show=True), ent("Julius Caesar's invasions of Britain", "Q742306", role="two expeditions"),
                      ent("Celtic Britons", "Q849967", role="defenders")])
    st.state("britain55", active=True, line=sea_chain(BRIT55))
    st.state("boulogne", active=True)
    st.hide("usipetes")
    st.put("caesar", start=list(BOULOGNE), at=list(PEGWELL), move="sail", via=[(1.5, 51.0)])
    st.put("britons", start=list(offset(DOVER, north=2000)), at=list(offset(PEGWELL, east=-4000, north=-3000)), move="advance")
    conj(st)

    st.step("britain54", "The second expedition", "Summer 54 BC", """In 54 BC Caesar returned with five legions and about 2,000 auxiliaries and pushed inland. The Britons chose Cassivellaunus, a warlord from north of the Thames, to lead their combined forces, and he used chariots and guerrilla tactics to avoid a pitched battle. Caesar forced the Thames and besieged his stronghold, possibly the hill fort at Wheathampstead. Cassivellaunus gave hostages and agreed to an annual tribute. Caesar sailed back at the end of September without leaving a soldier in Britain. The Thames crossing is placed conjecturally.""",
            date=when(-54, 7, end=(-54, 9)), camera={"center": [0.4, 51.4], "zoom": 7.3},
            entities=[ent(*ROME, show=True), ent("Cassivellaunus", "Q363623", role="British war leader"),
                      ent("Celtic Britons", "Q849967")])
    st.state("britain54", active=True, line=sea_chain(BRIT54[:3]) if False else chain(BRIT54))
    st.state("verulamium", active=True, state="captured", by="r")
    st.hide("caesar"); st.hide("britons")
    st.put("caesar", start=list(BOULOGNE), at=list(offset(WHEATHAMPSTEAD, east=3000, north=-6000)), move="march", via=[PEGWELL, THAMES])
    st.put("britons", start=[1.2, 51.3], at=list(offset(WHEATHAMPSTEAD, east=-5000, north=4000)), move="retreat", via=[(0.3, 51.35)])
    conj(st)

    st.step("ambiorix", "Ambiorix destroys a legion", "Winter 54-53 BC", """The harvest had failed and Caesar scattered his legions in winter quarters. Among the Eburones, Ambiorix told Sabinus falsely that all Gaul was in revolt and offered safe passage. The Romans marched out and were ambushed in a steep valley; Sabinus and Cotta died with a legion and five cohorts, and only a handful survived. The Nervii and their allies then besieged Quintus Cicero for over two weeks until Caesar, marching about 32 km a day, relieved him against a force put at 60,000. Over 90% of Cicero's men had been casualties.""",
            date=when(-54, 10, end=(-53, 1)), camera={"center": [4.4, 50.1], "zoom": 6.6},
            entities=[ent(*ROME, show=True), ent("Ambiorix", "Q12847", role="king of the Eburones"),
                      ent("Nervii", "Q756812"), ent("Quintus Tullius Cicero", "Q316054", role="besieged legate"),
                      ent("Quintus Titurius Sabinus", "Q936673", role="killed"), ent("Lucius Aurunculeius Cotta", "Q1232866", role="killed")])
    st.state("route", line=chain(SEG1, SEG2, SEG3, SEG4, SEG5, SEG6, SEG7[:3]))
    st.state("cicerocamp", active=True, state="contested")
    st.hide("caesar"); st.hide("britons")
    st.put("ambiorix", start=list(EBURONES), at=list(offset(EBURONES, east=3000, north=2000)), move="attack")
    st.put("caesar", start=list(AMIENS), at=list(NERVII_CAMP), move="march")
    conj(st)

    st.step("reprisals", "Caesar's reprisals", "53 BC", """Down to seven legions, Caesar raised two more and borrowed one from Pompey, reaching 40,000 to 50,000 men. He fought a harsher war aimed at civilians, burning villages, driving off livestock and taking prisoners, and the Nervii, the Senones and the Menapii surrendered. Labienus beat the Treveri, and three legions forced the Eburones to submit, though by Florus' account Ambiorix escaped over the Rhine. Caesar bridged the Rhine again to punish the Germani but withdrew short of supplies. Northern Gaul was flattened, and the brutality fed a rising that garrisons alone could not stop.""",
            date=when(-53, 3, end=(-53, 9)), camera={"center": [4.6, 49.4], "zoom": 5.8},
            entities=[ent(*ROME, show=True), ent("Ambiorix", "Q12847"), ent("Titus Labienus", "Q311265", role="Caesar's legate"),
                      ent("Gauls", "Q273854")])
    st.state("route", line=chain(SEG1, SEG2, SEG3, SEG4, SEG5, SEG6, SEG7))
    st.state("rhinebridge", active=True, state="founded")
    st.hide("ambiorix")
    st.put("caesar", at=list(offset(NEUWIED, east=-4000)), move="march", via=[(4.4, 50.1), EBURONES])
    conj(st)

    st.step("avaricum", "The revolt: Cenabum and Avaricum", "Winter 52 BC", """Caesar had announced that Gaul would be treated as a province, and the Gauls feared for the druids' sacred land, which the Carnutes guarded. Vercingetorix of the Arverni built an unprecedented coalition over the winter. Caesar hurried from Rome through the province to Agedincum, took Vellaunodunum, Cenabum and Noviodunum, and besieged Avaricum, short of food after Vercingetorix's scorched-earth strategy. In 25 days his men built their works, and in a rainstorm they stormed the walls. Caesar claims 40,000 were killed. The Aedui then joined the coalition.""",
            date=when(-52, 1, end=(-52, 3)), camera={"center": [3.0, 47.2], "zoom": 6.2},
            entities=[ent(*ROME, show=True), ent("Vercingetorix", "Q178953", role="Arvernian leader"),
                      ent("Avaricum", "Q281826", role="besieged oppidum"), ent("Gauls", "Q273854", show=True)])
    st.state("route", line=chain(SEG1, SEG2, SEG3, SEG4, SEG5, SEG6, SEG7, SEG8))
    st.state("cenabum", active=True, state="captured", by="r")
    st.state("avaricum", active=True, state="captured", by="r")
    st.state("revolt52", active=True, area=hull(CENABUM, AVARICUM, GERGOVIA, ALESIA, LUTETIA, km=30))
    st.hide("caesar")
    st.put("caesar", start=list(NARBONNE), at=list(AVARICUM), move="march", via=[(3.6, 44.5), AGEDINCUM, CENABUM])
    st.put("vercingetorix", start=list(GERGOVIA), at=list(offset(AVARICUM, east=15000, north=-5000)), move="advance", via=[(2.8, 46.5)])
    conj(st)

    st.step("gergovia", "Defeat at Gergovia", "Early summer 52 BC", """After resting his men at Avaricum until early June, Caesar followed Vercingetorix to Gergovia, the Arvernian capital, as the weather warmed and fodder grew, and took ground near the town. What followed is unclear: he says he sounded a retreat after a hill was taken, but the legions assaulted the town itself and, greatly outnumbered, were beaten. Caesar claims 700 dead including 46 centurions; the real toll was likely higher. More Gallic tribes joined Vercingetorix, while numerous Germanic tribes sided with Rome.""",
            date=when(-52, 6, end=(-52, 7)), camera={"center": [3.0, 46.3], "zoom": 6.6},
            entities=[ent(*ROME, show=True), ent("Battle of Gergovia", "Q280868", role="Roman defeat"),
                      ent("Vercingetorix", "Q178953")])
    st.state("gergovia", active=True, state="held")
    st.state("avaricum", state="held")
    st.put("caesar", at=list(offset(GERGOVIA, east=-5000, north=3000)), move="march", via=[(2.8, 46.4)])
    st.put("vercingetorix", at=list(offset(GERGOVIA, east=4000, north=1000)), move="march")
    conj(st)

    st.step("alesia", "The siege of Alesia", "September 52 BC", """Vercingetorix withdrew to the Mandubian oppidum of Alesia with perhaps 70,000 to 100,000 men, hoping to trap the Romans between his garrison and a relief army. Caesar did not assault; he built roughly 40 km of siege lines facing both ways, with trenches, a moat, towers and traps. The relief army arrived and, with the defenders, failed to break the lines. The relievers melted away and Vercingetorix surrendered; he was held six years and garrotted in Rome in 46 BC.""",
            date=when(-52, 9), camera={"center": [4.47, 47.5], "zoom": 8.4},
            entities=[ent(*ROME, show=True), ent("Siege of Alesia", "Q131386", role="decisive siege"),
                      ent("Vercingetorix", "Q178953", role="surrendered"), ent("Gauls", "Q273854", show=True)])
    st.state("route", line=chain(SEG1, SEG2, SEG3, SEG4, SEG5, SEG6, SEG7, SEG8, SEG9))
    st.state("alesia", active=True, state="captured", by="r")
    st.state("gergovia", state="abandoned")
    st.put("caesar", at=list(offset(ALESIA, east=2500, north=-2500)), move="march", via=[(2.9, 46.5), (3.7, 46.7)])
    st.put("vercingetorix", at=list(ALESIA), move="march", via=[(3.7, 46.6)])
    # the relief army camped "on a hill one mile from the Roman fortification" (outer circuit ~20.7 km): ~5 km out
    st.put("relief", start=list(offset(ALESIA, east=-30000, north=-30000)), at=list(offset(ALESIA, east=-5000, north=-1500)), move="attack")
    conj(st)

    st.step("mopping", "Pacifying the last Gauls", "51-50 BC", """With the coalition broken, Caesar wintered his legions across the defeated tribes and sent troops to guard the loyal Remi. In 51 BC the legions campaigned among the Belgae, while in the south-west Drappes and Lucterius held the Cadurci oppidum of Uxellodunum. Caninius Rebilus tunnelled to its spring and cut the water; the defenders surrendered, and Caesar had their hands cut off. Little fighting took place in 50 BC, and the legions were pulled out as civil war neared. Gaul was made into Roman provinces only under Augustus in 27 BC.""",
            date=when(-51, 1, end=(-50, 12)), camera={"center": [2.5, 46.8], "zoom": 5.0},
            entities=[ent(*ROME, show=True), ent("Gauls", "Q273854", show=True), ent("Julius Caesar", "Q1048")])
    st.state("gaul50", active=True, area=hull(*GAUL50, km=40))
    st.state("revolt52", active=False)
    st.hide("vercingetorix"); st.hide("relief")
    st.put("caesar", at=list(BIBRACTE), move="march", via=[(4.6, 47.1)])
    conj(st)

    features = [
        city("geneva", GENEVA, "Geneva", name="Geneva", kind="city"),
        site("bibracte", BIBRACTE, "Bibracte, 58 BC", "Battle of Bibracte", "Q635028"),
        city("vesontio", VESONTIO, "Vesontio", name="Besancon", kind="city"),
        city("reims", REIMS, "Durocortorum (Reims)", name="Reims", kind="city"),
        site("sabis", SABIS, "Sabis, 57 BC", "Battle of the Sabis", "Q1268733"),
        city("vannes", VANNES, "Venetic coast (Vannes)", name="Vannes", kind="port"),
        site("rhinebridge", NEUWIED, "Rhine bridge (area conj.)", "Rhine bridge", None),
        city("boulogne", BOULOGNE, "Channel crossing point", name="Boulogne-sur-Mer", kind="port"),
        site("verulamium", WHEATHAMPSTEAD, "Cassivellaunus' stronghold (Wheathampstead?)", "Cassivellaunus' stronghold", None),
        site("cicerocamp", NERVII_CAMP, "Quintus Cicero's camp (conj.)", "Cicero's winter camp", None),
        city("cenabum", CENABUM, "Cenabum", name="Orleans", kind="city"),
        site("avaricum", AVARICUM, "Avaricum, 52 BC", "Avaricum", "Q281826"),
        site("gergovia", GERGOVIA, "Gergovia, 52 BC", "Battle of Gergovia", "Q280868"),
        site("alesia", ALESIA, "Alesia, 52 BC", "Siege of Alesia", "Q131386"),
        march("route", "Caesar's marches in Gaul (reconstructed)", chain(SEG1, SEG2, SEG3, SEG4, SEG5, SEG6, SEG7, SEG8, SEG9), route_kind="campaign"),
        march("britain55", "Channel crossing, 55 BC", sea_chain(BRIT55), route_kind="voyage"),
        march("britain54", "Expedition in Britain, 54 BC", chain(BRIT54), route_kind="campaign"),
        region("conquered57", "extent", "Roman hold by 56 BC", hull(REIMS, SABIS, BIBRACTE, GENEVA, VESONTIO, km=40), side="r"),
        region("revolt52", "front", "Revolt of 52 BC", hull(CENABUM, AVARICUM, GERGOVIA, ALESIA, LUTETIA, km=30), side="g"),
        region("gaul50", "extent", "Gaul under Rome by 50 BC", hull(*GAUL50, km=40), side="r"),
    ]
    return st.doc(
        schema=3, slug="gallic-wars", kind="war",
        entity={"name": "Gallic Wars", "wikidata": "Q202161"},
        title="The Gallic Wars, 58-50 BC", date_label="58-50 BC", year=-58,
        period={"start": {"year": -58, "month": 3}, "end": {"year": -50, "month": 12}},
        camera={"center": [3.0, 47.5], "zoom": 4.6},
        intro="""Between 58 and 50 BC the Roman governor Gaius Julius Caesar waged a series of campaigns against the peoples of Gaul, the Germanic tribes beyond the Rhine and the Britons. They began with the westward migration of the Helvetii, drew in the Suebi and the Belgae, and reached the Rhine and the Channel in 55 BC. The Gauls were often as numerous as the Romans but divided. In 52 BC Vercingetorix of the Arverni united many of them at last, and the war was decided at Alesia. Caesar's own account presents the war as defensive; historians generally see it as a means of advancing his career and clearing his debts. The story follows his marches year by year.""",
        outcome="By 50 BC Rome had conquered Gaul from the Mediterranean to the Rhine, which became the frontier, and Britain had been reached; Gaul became formal Roman provinces only in 27 BC.",
        uncertainty="""Caesar's Commentarii is the main source; modern historians see it as propaganda, and the historian David Henige considers all its numbers (430,000 killed in the Usipete camp, 40,000 at Avaricum) not credible. All Roman marches are reconstructed between named places, as are the Helvetian route beyond the Fort l'Ecluse pass, the battlefield against Ariovistus (proposed from Belfort to Upper Alsace), the Rhine bridge, the Usipete camp, the Channel port (Portus Itius, whose site is unknown; Boulogne is one of the candidates), the landing (Pegwell Bay is suggested by modern finds), the Thames crossing, Cassivellaunus' stronghold (possibly Wheathampstead) and the camps of the winter of 54 BC. The Eburonian site of Sabinus' ambush is unplaced. The regions are hulls around named towns, not tribal borders. Gergovia is disputed in detail.""",
        legend=[{"swatch": "#b91c1c", "label": "Roman march (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Roman hold", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Gallic revolt of 52 BC", "style": "fill"},
                {"swatch": "#475569", "label": "Battle or siege", "style": "dot"}],
        sources=[{"title": "Gallic Wars - Wikipedia", "url": "https://en.wikipedia.org/wiki/Gallic_Wars", "kind": "web"},
                 {"title": "Battle of Alesia - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Alesia", "kind": "web"}],
        sides=[{"id": "r", "name": "Rome", "color": "#b91c1c", "polity": {"name": ROME[0], "wikidata": ROME[1]}},
               {"id": "g", "name": "Gauls and Germani", "color": "#1d4ed8", "polity": {"name": GAULS[0], "wikidata": GAULS[1]}},
               {"id": "b", "name": "Britons", "color": "#15803d"}],
        units=[{"id": "caesar", "side": "r", "kind": "army", "label": "Caesar's legions"},
               {"id": "romfleet", "side": "r", "kind": "fleet", "label": "Roman fleet"},
               {"id": "helvetii", "side": "g", "kind": "group", "label": "Helvetii migrating"},
               {"id": "ariovistus", "side": "g", "kind": "army", "label": "Ariovistus' Suebi"},
               {"id": "belgae", "side": "g", "kind": "army", "label": "Belgic coalition"},
               {"id": "veneti", "side": "g", "kind": "fleet", "label": "Venetic fleet"},
               {"id": "usipetes", "side": "g", "kind": "group", "label": "Usipetes and Tencteri"},
               {"id": "britons", "side": "b", "kind": "army", "label": "Britons"},
               {"id": "ambiorix", "side": "g", "kind": "army", "label": "Eburones and allies"},
               {"id": "vercingetorix", "side": "g", "kind": "army", "label": "Vercingetorix"},
               {"id": "relief", "side": "g", "kind": "army", "label": "Gallic relief army"}],
        features=features,
    )
