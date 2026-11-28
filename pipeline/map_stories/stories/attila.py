"""Attila's invasions of the Balkans, Gaul and Italy, 441-453 — map story builder (schema 3, campaign).
Sources: the Wikipedia articles Attila, Battle of the Catalaunian Plains and Marcian, read through `brief` and `research`.
Anchors: town points from OSM/Wikidata via `places`; Ratiaria from its P625 (Q1309702); the Catalaunian
site from its P625 (Q139808), one of several proposed sites; the Utus point on the OSM line of the Vit.
Reconstructed: every march line, the Hun heartland, the Utus field, the Po crossing, the burial and all regions.
The 451 route follows the battle article's likeliest reconstruction (Strasbourg, Worms, Mainz, Trier, Metz, Reims)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

HOME = (20.0, 47.0)          # Hunnic heartland, Great Hungarian Plain (conjectural centre)
MARGUS = (21.185, 44.620)
VIMIN = (21.171, 44.715)
SINGI = (20.446, 44.815)
SIRMIUM = (19.608, 44.969)
RATIARA = (22.917, 43.817)   # Ratiaria, by Archar (Wikidata P625)
NAISSUS = (21.896, 43.321)
SERDICA = (23.322, 42.698)
PHILIP = (24.750, 42.142)
ARCADIO = (27.355, 41.404)
CONSTAN = (28.976, 41.012)
GELIBOLU = (26.670, 40.414)
UTUS = (24.616, 43.533)      # on the lower Vit (Utus); the exact field is unknown
THERMO = (22.510, 38.796)
METZ = (6.176, 49.120)
STRAS = (7.751, 48.585)
WORMS = (8.362, 49.630)
MAINZ = (8.274, 50.000)
TRIER = (6.644, 49.760)
REIMS = (4.032, 49.258)
TROYES = (4.075, 48.297)
ORLEANS = (1.909, 47.903)
CATAL = (4.5, 49.0)
ARLES = (4.631, 43.678)
TOULOUSE = (1.444, 43.604)
AQUILEIA = (13.370, 45.770)
VERONA = (10.986, 45.442)
MANTUA = (10.79, 45.157)
RAVENNA = (12.202, 44.416)

SEG_441 = [HOME, (21.3, 45.3), MARGUS, VIMIN, SINGI, SIRMIUM]
SEG_443 = [SIRMIUM, SINGI, MARGUS, RATIARA, NAISSUS, SERDICA, PHILIP, ARCADIO, (28.0, 41.1)]
SEG_443B = [(28.0, 41.1), (27.4, 41.1), (26.902, 40.893), (26.881, 40.665), (26.86, 40.56), (26.757, 40.516), GELIBOLU]
SEG_447 = [HOME, SINGI, (22.8, 44.0), UTUS, (24.5, 42.5), (23.3, 41.6), (22.95, 40.75), (22.445, 40.628),
           (22.5, 40.27), (22.42, 39.64), (22.434, 38.899), THERMO]
SEG_451 = [HOME, (16.0, 48.0), (12.0, 48.8), STRAS, WORMS, MAINZ, TRIER, METZ]
SEG_451B = [METZ, REIMS, ORLEANS]
SEG_451C = [ORLEANS, TROYES, CATAL]
SEG_452 = [HOME, (17.0, 46.5), AQUILEIA, VERONA, MANTUA]
SEG_452B = [MANTUA, VERONA, AQUILEIA, (17.5, 46.5), HOME]
SEG_RET = [CATAL, (7.0, 49.3), (11.0, 49.0), HOME]

HUNS = ("Huns", "Q45813")
EAST = ("Byzantine Empire", "Q12544")
WEST = ("Western Roman Empire", "Q42834")


def build() -> dict:
    st = Story()
    st.step("balkans-441", "Across the Danube, 441", "441–442", """Peace had held since the treaty of Margus in 435. In 440 the Huns struck the Danube market, and in 441, with Roman troops sent off towards Sicily and the Vandals in Africa, Attila and his brother Bleda crossed in force. Margus fell, helped by a bishop who slipped away to betray it, and Viminacium followed. Singidunum (Belgrade) and Sirmium were taken. The Eastern court recalled its army in 442 and refused further demands, which set up a larger campaign.""",
            date=when(441, 1, end=(442, 12)), camera={"center": [21.0, 45.0], "zoom": 5.4},
            entities=[ent(*HUNS, role="invaders", show=True), ent(*EAST, role="victim", show=True),
                      ent("Attila", "Q36724", role="king of the Huns"), ent("Theodosius II", "Q160353", role="Eastern emperor")])
    st.state("route", active=True, line=chain(SEG_441))
    for c in ("margus", "viminacium", "singidunum", "sirmium"):
        st.state(c, active=True, state="captured", by="huns")
    st.put("huns", start=list(HOME), at=list(SIRMIUM), move="march", via=SEG_441[1:-1])
    conj(st)

    st.step("balkans-443", "Siege engines to Constantinople, 443", "443", """In 443 the Huns came back with battering rams and rolling towers, which the Romans had not met from them before. Ratiaria and Naissus were stormed and their people massacred; Priscus later found Naissus empty and the riverbank strewn with bones. Moving up the Nisava they took Serdica, Philippopolis and Arcadiopolis, destroyed one Roman army outside Constantinople and beat another near Callipolis. The double walls held. Theodosius bought peace on harsher terms: 6,000 pounds of gold at once and tribute tripled.""",
            date=when(443), camera={"center": [24.5, 43.0], "zoom": 5.2},
            entities=[ent(*HUNS, show=True), ent(*EAST, role="paid tribute", show=True), ent("Constantinople", "Q16869", role="held by its walls"),
                      ent("Gelibolu", "Q216907", role="Roman army beaten nearby")])
    st.state("route", line=chain(SEG_441, SEG_443, SEG_443B))
    for c in ("naissus", "ratiara", "serdica", "philippopolis", "arcadiopolis"):
        st.state(c, active=True, state="captured", by="huns")
    st.state("constantinople", active=True, state="held")
    st.put("huns", at=list(GELIBOLU), move="march", via=SEG_443[1:] + SEG_443B[1:-1])
    conj(st)

    st.step("utus-447", "Utus and Thermopylae, 447", "447", """After Bleda's death, probably about 445, Attila ruled alone. In 447 he rode into Moesia again. The Roman army under the Gothic general Arnegisclus met him at the Utus and was beaten, though it cost the Huns heavily. With no field force left, the Huns ravaged the Balkans as far south as Thermopylae. Constantinople was saved by Isaurian troops under Zeno and by prefect Constantinus, who rebuilt the walls after earthquakes and added a new outer line. Callinicus, in his Life of Saint Hypatius, wrote that more than a hundred cities were captured.""",
            date=when(447), camera={"center": [23.5, 42.0], "zoom": 4.8},
            entities=[ent(*HUNS, show=True), ent(*EAST, show=True), ent("Attila", "Q36724", role="sole king")])
    st.state("route", line=chain(SEG_447))
    st.state("utus", active=True, state="contested")
    st.state("thermopylae", active=True)
    st.put("huns", start=list(GELIBOLU), at=list(THERMO), move="march", via=SEG_443B[-2:1:-1] + [HOME] + SEG_447[1:-1])
    conj(st)

    st.step("honoria-450", "A ring and a claim, 450", "450", """Attila had long been on good terms with the West, and Aetius, who had spent time among the Huns, had used Hun troops against Goths and Bagaudae. In 450 Attila announced a move against the Visigoths of Toulouse. But that spring Honoria, Valentinian III's sister, had sent him a plea and her ring to escape a forced betrothal. Attila took it as a proposal and asked half the Western empire as dowry. In the East, Marcian, emperor from August 450, revoked the treaties and ended the tribute. A Frankish succession quarrel gave a second pretext, with Attila backing the elder son and Aetius the younger. He gathered his subject peoples for a march west.""",
            date=when(450), camera={"center": [14.0, 46.5], "zoom": 4.2},
            entities=[ent(*HUNS, show=True), ent(*WEST, role="target", show=True), ent("Valentinian III", "Q170026", role="Western emperor"),
                      ent("Aëtius", "Q185476", role="Western general"), ent("Ravenna", "Q13364", role="imperial court"),
                      ent("Gepids", "Q201706", role="subject people"), ent("Ostrogoths", "Q103122", role="subject people"),
                      ent(*EAST, role="ended the tribute under Marcian")])
    st.state("ravenna", active=True)
    st.state("assembly", active=True, state="new", area=hull(HOME, (17.0, 48.0), (22.0, 48.0), (20.0, 45.5), km=40))
    st.hide("huns")
    st.put("huns", start=list(THERMO), at=list(HOME), move="march", via=[(22.5, 41.5), (22.0, 44.0)], conjectural=True)

    st.step("rhine-451", "Over the Rhine, 451", "April 451", """In 451 the host, which Jordanes inflated to half a million, crossed the Rhine and took Strasbourg; one reconstruction has it follow the Roman roads by Worms, Mainz and Trier into Belgica. Metz fell on 7 April, though Schultheis warns that this sack may be a literary trope. Other towns are known from saints' lives: Nicasius is said to have died at the altar in Reims, prayers were credited with sparing Tongeren and Paris, and Bishop Lupus with saving Troyes by meeting Attila. Archaeology has found no destruction layer from the invasion. Aetius gathered Franks, Burgundians and Celts.""",
            date=when(451, 4), camera={"center": [6.0, 49.2], "zoom": 5.4},
            entities=[ent(*HUNS, show=True), ent(*WEST, show=True), ent("Burgundians", "Q150412", role="levied by Aetius"),
                      ent("Aëtius", "Q185476", role="Roman commander")])
    st.state("route", line=chain(SEG_451))
    st.state("metz", active=True, state="captured", by="huns")
    st.state("strasbourg", active=True, state="captured", by="huns")
    st.hide("huns")
    st.put("huns", start=list(HOME), at=list(METZ), move="march", via=SEG_451[1:-1], conjectural=True)
    conj(st)

    st.step("orleans-451", "The siege of Orléans, 451", "May–June 451", """From Metz the main column probably went on by Reims towards the Loire, while a detachment plundered the Frankish north, and Attila reached Orléans before June. Avitus's mission and the Hun advance brought the Visigothic king Theodoric I into alliance with Rome; the coalition gathered at Arles and joined the Goths at Toulouse. The Life of Saint Anianus and Gregory of Tours tell of a siege; Attila's final assault on 14 June was broken off as the coalition came up. Aetius gave chase and caught the Huns at a place usually put near Catalaunum, now Châlons-en-Champagne, where Attila chose plains for his horsemen.""",
            date=when(451, 5, end=(451, 6)), camera={"center": [3.2, 46.4], "zoom": 5.0},
            entities=[ent(*HUNS, show=True), ent(*WEST, show=True), ent("Orléans", "Q6548", role="city relieved")])
    st.state("route", line=chain(SEG_451, SEG_451B, SEG_451C))
    st.state("orleans", active=True, state="held")
    st.state("reims", active=True, state="captured", by="huns")
    st.put("huns", at=list(CATAL), move="march", via=[REIMS, ORLEANS, TROYES], conjectural=True)
    st.put("romans", start=list(ARLES), at=list(ORLEANS), move="march", via=[TOULOUSE], conjectural=True)
    conj(st)

    st.step("catalaunian-451", "Catalaunian Plains, June 451", "c. 20 June 451", """On the plains, the Huns and their subjects met the Romans, Visigoths and allied levies, and Jordanes says the field was left piled high with bodies. Contemporary sources call the battle inconclusive; it is commonly judged a strategic victory for the Roman-Gothic side. Theodoric was killed in the fighting. Attila held out in his wagon camp, and Aetius did not press home the advantage; Gibbon and Creasy suggested he feared a Gothic triumph as much as a defeat. The Huns left the field in retreat and disarray.""",
            date=when(451, 6, end=(451, 6)), camera={"center": [4.5, 49.0], "zoom": 7.0},
            entities=[ent("Battle of the Catalaunian Plains", "Q139808", role="the battle"), ent(*HUNS, show=True), ent(*WEST, show=True),
                      ent("Aëtius", "Q185476", role="Roman commander")])
    st.state("catal", active=True, state="contested")
    st.put("romans", at=[4.2, 48.9], move="march", via=[TROYES], conjectural=True)

    st.step("retreat-451", "Withdrawal and a new claim", "Summer 451 – 452", """The Huns withdrew across the Rhine to their lands and the coalition broke up: Thorismund hurried home to Toulouse to take the Visigothic throne, and Gregory of Tours says Aetius sent his Franks away too. Attila did not abandon his demand for Honoria and half the empire. Italy had suffered a famine in 451 and the harvest of 452 was only a little better, a fact that mattered for his next move. With the Eastern tribute already cut off by Marcian, Attila prepared another strike, this time into northern Italy.""",
            date=when(451, 7, end=(452, 3)), camera={"center": [10.0, 48.0], "zoom": 4.6},
            entities=[ent(*HUNS, show=True), ent(*EAST, role="stopped tribute under Marcian", show=True), ent(*WEST, show=True)])
    st.state("route", line=chain(SEG_451, SEG_451B, SEG_451C, SEG_RET))
    st.hide("romans")
    st.put("huns", at=list(HOME), move="march", via=SEG_RET[1:-1], conjectural=True)
    conj(st)

    st.step("aquileia-452", "Aquileia razed, 452", "452", """Attila's army entered Italy in 452 and razed Aquileia so completely that its site was later hard to recognise. Other cities of the north fell as well. Aetius lacked the strength to offer battle and could only harass and slow the invaders with a screening force. The flight of inhabitants to the small islands of the Venetian Lagoon is said to have helped start the community that became Venice. The army advanced across the plain towards the Po.""",
            date=when(452, 6, end=(452, 7)), camera={"center": [12.0, 45.5], "zoom": 6.0},
            entities=[ent(*HUNS, show=True), ent(*WEST, show=True), ent("Aëtius", "Q185476", role="harassed the Huns")])
    st.state("route", line=chain(SEG_451, SEG_451B, SEG_451C, SEG_RET, SEG_452[:3]))
    st.state("aquileia", active=True, state="destroyed")
    st.state("venice-lagoon", active=True, state="founded", area=hull((12.2, 45.4), (12.5, 45.55), (12.4, 45.25), (12.1, 45.3), km=8))
    st.state("ravenna", active=True)
    st.put("huns", at=list(AQUILEIA), move="march", via=[(17.0, 46.5)], conjectural=True)
    conj(st)

    st.step("mincio-452", "Leo at the Mincio, 452", "452","""The Huns reached the Po plain and halted there; disease and hunger may have struck the camp. Valentinian sent envoys, the officials Gennadius Avienus and Trigetius together with Pope Leo I, to meet Attila at the Mincio near Mantua. Attila promised to leave Italy and negotiate. Prosper credits Leo; Priscus adds Attila's dread of Alaric's fate after taking Rome. Supplies were short, and an Eastern force under another Aetius had crossed the Danube and beaten the Huns left at home. He never went south of the Po.""",
            date=when(452, 8), camera={"center": [11.0, 45.2], "zoom": 6.8},
            entities=[ent(*HUNS, show=True), ent(*WEST, show=True), ent("Valentinian III", "Q170026", role="sent the embassy"), ent("Ravenna", "Q13364", role="court of the emperor")])
    st.state("route", line=chain(SEG_451, SEG_451B, SEG_451C, SEG_RET, SEG_452))
    st.state("mincio", active=True, state="contested")
    st.put("huns", at=list(MANTUA), move="march", via=[VERONA], conjectural=True)
    conj(st)

    st.step("death-453", "Death at the wedding feast, 453", "Early 453", """Attila led his army out of Italy to his palace beyond the Danube and planned a new blow at Constantinople to recover the tribute Marcian had cut off. In the early months of 453 he died at the feast for his marriage to Ildico. Priscus, through Jordanes, says he died of an effusion of blood without any wound; a nosebleed or burst veins in the gullet have been suggested. Marcellinus Comes, writing decades later, said his wife stabbed him; most reject this as hearsay. He was buried in secret, in coffins bound with gold, silver and iron.""",
            date=when(453, 1, end=(453, 3)), camera={"center": [18.0, 46.5], "zoom": 4.8},
            entities=[ent("Attila", "Q36724", role="died"), ent(*HUNS, show=True), ent(*EAST, show=True)])
    st.state("route", line=chain(SEG_451, SEG_451B, SEG_451C, SEG_RET, SEG_452, SEG_452B))
    st.state("death", active=True)
    st.put("huns", at=list(HOME), move="march", via=SEG_452B[1:-1], conjectural=True)
    conj(st)

    st.step("aftermath-454", "The empire breaks up", "454", """Without Attila, the Hunnic empire fell apart within a short time. His sons quarrelled over dividing the subject peoples among them, and Ardaric of the Gepids, once Attila's close adviser, led a Germanic alliance in revolt. The Huns lost to it at Nedao in Pannonia in 454, where Attila's eldest son Ellac was killed. Another son, Dengizich, crossed the Danube in 468 and was beaten at Bassianae; he was killed the next year, and Hun dominion ended. Attila lived on as a figure of Germanic heroic legend.""",
            date=when(454), camera={"center": [19.0, 45.5], "zoom": 5.2},
            entities=[ent("Battle of Nedao", "Q841211", role="Gepid revolt"), ent(*HUNS, role="empire collapsed", show=True), ent("Gepids", "Q201706", role="led the revolt")])
    st.state("nedao", active=True, state="contested")
    st.hide("huns")

    features = [
        city("margus", MARGUS, "Margus", name="Požarevac", kind="city"),
        city("viminacium", VIMIN, "Viminacium", name="Viminacium", kind="city"),
        city("singidunum", SINGI, "Singidunum (Belgrade)", name="Belgrade", kind="city"),
        city("sirmium", SIRMIUM, "Sirmium", name="Sremska Mitrovica", kind="city"),
        city("ratiara", RATIARA, "Ratiaria", name="Ratiaria", qid="Q1309702", kind="city"),
        city("naissus", NAISSUS, "Naissus (Niš)", name="Niš", kind="city"),
        city("serdica", SERDICA, "Serdica (Sofia)", name="Sofia", kind="city"),
        city("philippopolis", PHILIP, "Philippopolis", name="Plovdiv", kind="city"),
        city("arcadiopolis", ARCADIO, "Arcadiopolis", name="Lüleburgaz", kind="city"),
        city("constantinople", CONSTAN, "Constantinople", name="Constantinople", qid="Q16869", kind="city"),
        city("thermopylae", THERMO, "Thermopylae", name="Thermopylae", kind="site"),
        city("metz", METZ, "Metz", name="Metz", kind="city"),
        city("strasbourg", STRAS, "Strasbourg", name="Strasbourg", kind="city"),
        city("reims", REIMS, "Reims", name="Reims", kind="city"),
        city("orleans", ORLEANS, "Orléans", name="Orléans", qid="Q6548", kind="city"),
        city("aquileia", AQUILEIA, "Aquileia", name="Aquileia", kind="city"),
        city("ravenna", RAVENNA, "Ravenna", name="Ravenna", qid="Q13364", kind="city"),
        site("utus", UTUS, "Battle of the Utus, 447 (site conjectural)", "Battle of the Utus", None),
        site("catal", CATAL, "Battle of the Catalaunian Plains, 451 (site disputed)", "Battle of the Catalaunian Plains", "Q139808"),
        site("mincio", (10.80, 45.17), "Meeting at the Mincio, 452", "Mincio meeting", None),
        site("death", HOME, "Attila's death, 453 (place unknown)", "Death of Attila", None),
        site("nedao", (19.017, 44.933), "Battle of Nedao, 454", "Battle of Nedao", "Q841211"),
        march("route", "Attila's marches (reconstructed)", chain(SEG_441), route_kind="campaign"),
        region("assembly", "front", "Hun muster ground, 450", hull(HOME, (17.0, 48.0), (22.0, 48.0), (20.0, 45.5), km=40), side="huns"),
        region("venice-lagoon", "affected", "Refuge in the Venetian Lagoon", hull((12.2, 45.4), (12.5, 45.55), (12.4, 45.25), (12.1, 45.3), km=8), side="west"),
    ]
    return st.doc(
        schema=3, slug="attila", kind="campaign",
        entity={"name": "Attila", "wikidata": "Q36724"},
        title="Attila's invasions of the Balkans, Gaul and Italy, 441–453", date_label="441–453", year=441,
        period={"start": {"year": 441}, "end": {"year": 454}},
        camera={"center": [14.0, 46.0], "zoom": 3.9},
        intro="""Attila ruled the Huns from 434, first with his brother Bleda and from about 445 alone. After the treaty of Margus in 435 the Huns turned on the Sassanid Empire and were beaten in Armenia; in 441 the brothers led their host across the Danube into the Eastern Roman Balkans. In campaigns of 441, 443 and 447 the Huns reached the walls of Constantinople, forced the empire to triple its yearly tribute and ravaged the Balkans as far as Thermopylae. In 451 Attila turned west, crossed the Rhine into Gaul and was checked at the Catalaunian Plains by a Roman and Visigothic army. In 452 he invaded northern Italy, razed Aquileia and halted at the Po, where an embassy of two officials and Pope Leo I won his promise to withdraw. He died early in 453, and the empire he had built did not long outlast him.""",
        outcome="The Balkans were plundered and Constantinople kept; Gaul and Italy were not conquered, and Hun power broke up after Attila died in 453.",
        uncertainty="""All marching lines, the Hun heartland, the Utus field, the Rhine crossing, the muster area and the lagoon refuge are reconstructions, marked conjectural; the sources give towns and few routes, and the 451 road by Strasbourg, Worms, Mainz, Trier and Metz is one modern reconstruction. Jordanes's half million is exaggerated, and no source gives sound army sizes. Which Gallic cities fell rests partly on saints' lives, and Schultheis doubts even the sack of Metz. Accounts differ on whether the allies reached Orléans ahead of Attila or broke off his siege there. The battle's date (c. 20 June, proposed by Bury; others argue for early July or 27 September) and its site, near Châlons or near Troyes, are disputed. The cause of Attila's death is contested (Priscus's haemorrhage against Marcellinus's stabbing), and the burial place is unknown. Reasons for leaving Italy vary between sources: Leo's embassy, famine, plague, Eastern attack on the Hun homeland and fear of Alaric's fate.""",
        legend=[{"swatch": "#b91c1c", "label": "Attila's marches (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Hun-held or mustering area", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Roman and allied forces", "style": "dot"}],
        sources=[{"title": "Attila — Wikipedia", "url": "https://en.wikipedia.org/wiki/Attila", "kind": "web"},
                 {"title": "Battle of the Catalaunian Plains — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Catalaunian_Plains", "kind": "web"},
                 {"title": "Marcian — Wikipedia", "url": "https://en.wikipedia.org/wiki/Marcian", "kind": "web"}],
        sides=[{"id": "huns", "name": "Huns and subject peoples", "color": "#b91c1c", "polity": {"name": "Huns", "wikidata": "Q45813"}},
               {"id": "west", "name": "Rome and allies", "color": "#1d4ed8", "polity": {"name": "Western Roman Empire", "wikidata": "Q42834"}}],
        units=[{"id": "huns", "side": "huns", "kind": "army", "label": "Attila's host"},
               {"id": "romans", "side": "west", "kind": "army", "label": "Aetius and the Visigoths"}],
        features=features,
    )
