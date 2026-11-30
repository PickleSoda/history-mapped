"""Slavic expansion from the Pripet region, 500-700 — map story builder (schema 3, migration).
Sources: Wikipedia "Slavs", "Early Slavs", "Slavic migrations to the Balkans", "Siege of Constantinople (626)",
read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points (Nis, Thessaloniki, Edirne, Sremska Mitrovica, Salona, Durres, Xanthi,
Istanbul, Zollfeld, Viminacium); the homeland point is a rough centre of Polesia.
Reconstructed (conjectural): every route, every spread area and every unit position away from a named town."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

PRIPET = (28.0, 52.0)        # centre of Polesia, the commonly accepted homeland (rough)
NIS = (21.896, 43.321)       # Naissus
THESS = (22.935, 40.640)     # Thessalonica
ADRIAN = (26.559, 41.676)    # Adrianople
SIRMIUM = (19.608, 44.969)   # Sirmium
CPL = (28.976, 41.006)       # Constantinople
SALONA = (16.485, 43.544)
DURRES = (19.446, 41.313)    # Epidamnus
XANTHI = (24.886, 41.138)    # near Topirus
VIMIN = (21.171, 44.715)
ZOLL = (14.349, 46.697)      # Zollfeld, ancient Virunum
CORINTH = (22.927, 37.939)
DANUBE = (26.5, 44.3)        # lower Danube crossing (reconstructed)
PELOP = (22.0, 37.6)

SE1 = [PRIPET, (26.0, 49.0), (25.5, 47.0), (26.3, 45.0), DANUBE]
SE2 = [DANUBE, (25.6, 42.8), ADRIAN]
MID1 = [(24.0, 49.5), (21.0, 48.0), (19.8, 46.0), SIRMIUM]
MID2 = [SIRMIUM, (20.5, 44.2), NIS, (22.0, 41.7), THESS, (22.5, 38.8), PELOP]
DAL = [SIRMIUM, (17.5, 45.0), SALONA]
W1 = [PRIPET, (23.5, 52.0), (19.5, 52.2), (15.5, 52.0), (12.5, 51.5)]
ALPS = [(12.5, 51.5), (14.4, 50.1), (16.5, 47.8), ZOLL]
E1 = [PRIPET, (30.5, 53.0), (32.5, 54.5)]

BYZ = ("Byzantine Empire", "Q12544")
AVARS = ("Pannonian Avars", "Q68962")
SLAV = ("Slavs", "Q40477")

HOME = hull((24.0, 51.5), (23.8, 50.0), (30.5, 50.4), (31.0, 52.4), (26.0, 52.6), km=30)
DANUBE_AREA = hull((20.0, 48.0), (26.0, 48.5), (28.5, 46.5), (26.5, 44.4), (22.0, 44.6), km=30)
WEST_AREA = hull((12.0, 53.0), (14.5, 54.0), (16.0, 52.8), (17.8, 50.3), (13.5, 49.6), (11.8, 51.0), km=25)
ALPS_AREA = hull((13.5, 47.3), (15.5, 48.0), (16.2, 46.6), (14.5, 46.0), (13.0, 46.4), km=20)
EAST_AREA = hull((30.0, 53.0), (30.3, 54.6), (32.0, 55.3), (33.8, 55.0), (33.5, 53.6), (31.5, 52.8), km=30)
BALK_AREA = hull((16.5, 45.3), (20.0, 46.0), (24.0, 44.5), (26.5, 42.5), (24.0, 41.0), (21.0, 40.2), (22.0, 38.0), (19.8, 41.8), km=30)


def build() -> dict:
    st = Story()

    st.step("homeland", "Marsh and forest homeland", "About 500", """Before the Slavs appear under their own name, Roman writers speak of Veneti living between the upper Vistula and the Dnieper, east of the Suebi and west of the Sarmatians. Scholars still argue about the original homeland, but most place it in Polesia around the Pripet marshes. Sixth-century Byzantine writers describe people with no cities, living scattered in swamps, forests and river country, fighting on foot with spears and bows. The same Veneti are the ancestors, in Jordanes' account, of the Antes and Sclaveni who soon reach the Danube.""",
            date=when(500, end=(517,)), camera={"center": [28.0, 49.5], "zoom": 4.2},
            entities=[ent(*SLAV, role="the people described"), ent("Jordanes", "Q131548", role="6th-century historian"),
                      ent("Sclaveni", "Q1257426", role="one of two early branches")])
    st.state("home", active=True, area=HOME)
    st.state("pripet", active=True)
    st.put("slavs-se", start=list(PRIPET), at=list(PRIPET), move="migrate")
    st.put("slavs-w", start=list(PRIPET), at=list(PRIPET), move="migrate")
    st.put("slavs-e", start=list(PRIPET), at=list(PRIPET), move="migrate")

    st.step("antae", "Antae cross the Danube", "518", """The first certain Slavic raids on the Roman Danube fall under Emperor Justin I. Procopius records that in 518 a large army of the Antae, neighbours of the Sclaveni, crossed the river into imperial territory and was badly beaten by the general Germanus. The raid comes as the revolt of Vitalian (511-518) ends. The path from the Pripet country to the lower Danube is reconstructed; the sources name only the crossing.""",
            date=when(518), camera={"center": [26.0, 47.0], "zoom": 4.6},
            entities=[ent(*BYZ, role="defended the Danube", show=True), ent(*SLAV, role="raiders")])
    st.state("route-se", active=True, line=chain(SE1))
    st.put("slavs-se", at=[26.2, 43.7], move="migrate", via=SE1[1:])
    conj(st)
    st.put("byz", start=[26.0, 42.8], at=[26.0, 43.5], move="attack")
    st.note((25.3, 43.35), "Antae defeated by Germanus", "clash")

    st.step("illyricum", "Raids in Illyricum and Thrace", "Late 530s-540", """Under Justinian the whole of Illyricum and Thrace is raided almost every year by Huns, Sclaveni and Antae, and Procopius calls the region a Scythian desert. In 536 some 1,600 Slavic, Hunnic and Antean horsemen even reach Italy as Byzantine allies. Between 535 and 540 the Sclaveni shelter the Lombard exile Hildigis and help him raise a mixed army, though where those Slavs lived is disputed. The group in the story drifts to the Middle Danube, the frontier of the Gepids.""",
            date=when(535, end=(540,)), camera={"center": [22.0, 46.0], "zoom": 4.6},
            entities=[ent(*BYZ, role="victim of the raids", show=True), ent(*SLAV, role="raiders")])
    st.state("route-mid", active=True, line=chain(MID1))
    st.put("slavs-se", start=[26.2, 43.7], at=list(SIRMIUM), move="migrate", via=[DANUBE, (24.5, 46.5), (21.5, 46.0)])
    conj(st)
    st.hide("byz")

    st.step("illyricum548", "To the Adriatic and the Aegean", "548-549", """In 548 an army of Sclaveni crosses the Danube and ravages Illyricum as far as Epidamnus on the Adriatic, taking undefended forts while a Roman force of 15,000 follows without daring to close. The next year no more than 3,000 cross, split in two, and beat the Roman commanders in Illyricum and Thrace. One group routs the cavalry from the fortress of Tzurullum, plunders as far as the sea and storms the coastal city of Topirus, killing all its men, some 15,000. Afterwards both groups take prisoners instead and go home laden with captives.""",
            date=when(548, end=(549,)), camera={"center": [22.5, 42.8], "zoom": 5.0},
            entities=[ent(*BYZ, role="defeated", show=True), ent(*SLAV, role="raiders")])
    st.state("route-mid", line=chain(MID1, [SIRMIUM, (20.5, 44.2), NIS, (20.5, 42.0), DURRES]))
    st.state("route-se", line=chain(SE1, [DANUBE, (25.6, 42.8), (25.3, 41.5), XANTHI]))
    st.put("slavs-se", at=list(DURRES), move="attack", via=[(20.5, 44.2), NIS, (20.5, 42.0)])
    st.put("slavs-th", start=list(DANUBE), at=list(XANTHI), move="attack", via=[(25.6, 42.8), (25.3, 41.5)])
    conj(st)
    st.state("topirus", active=True, state="captured", by="slavs")

    st.step("adrianople", "Three groups winter in the empire", "550-551", """In 550 a vast host reaches the Naissus country meaning to besiege Thessalonica, but turns away when Germanus gathers an army at Serdica. They cross into Dalmatia, are joined by a second throng, divide in three and spend the winter as though in their own land. In spring 551 one group routs Justinian's generals near Adrianople and takes a standard. The emperor's reply is diplomatic and structural: the Lombards are backed against the Gepids who ferry raiders, and more than 600 forts are built.""",
            date=when(550, end=(551,)), camera={"center": [21.5, 43.2], "zoom": 4.8},
            entities=[ent(*BYZ, role="defeated at Adrianople", show=True), ent(*SLAV, role="raiders")])
    st.state("route-mid", line=chain(MID1, [SIRMIUM, (20.5, 44.2), NIS, (20.5, 42.0), DURRES], [NIS, (19.0, 43.9), SALONA]))
    st.put("slavs-se", at=list(SALONA), move="attack", via=[(20.5, 42.0), NIS, (19.0, 43.9)])
    st.put("slavs-th", at=list(ADRIAN), move="attack", via=[(25.6, 41.4)])
    st.put("byz", start=list(CPL), at=[26.3, 41.9], move="attack", via=[(27.8, 41.3)])
    conj(st)
    st.state("topirus", state="held")

    st.step("avars", "Avars arrive, forts hold", "552-577", """For a quarter-century there are no recorded independent Sclavene raids: Justinian's forts hold the line, and the Gepids, beaten by the Lombards, stop ferrying raiders. Then the Pannonian Avars arrive in the mid-sixth century, subject the Antae from 562 and, between 571 and 578, the Slavs of the Middle Danube. The Lower Danube Slavs stay on their own, though allied to the Avars from 585, and Avar rule probably never covers all the Danube Slavs at once. Whether on their own or on Avar commission, the Slavs keep raiding Roman land.""",
            date=when(552, end=(577,)), camera={"center": [23.0, 46.5], "zoom": 4.6},
            entities=[ent(*AVARS, role="new overlords on the Middle Danube"), ent(*BYZ, role="paid subsidies", show=True)])
    st.put("avars", start=[34.0, 47.0], at=[19.5, 46.8], move="march", via=[(27.0, 46.8)])
    conj(st)
    st.put("slavs-se", at=list(SIRMIUM), move="migrate", via=[(18.0, 44.2)])
    st.put("slavs-th", at=list(DANUBE), move="migrate", via=[(25.6, 42.8)])
    st.hide("byz")
    st.state("danube-area", active=True, area=DANUBE_AREA)

    st.step("westeast", "Westward and eastward", "560-600", """While the south draws the Byzantine writers, other Slavs move out over land the Germanic tribes had left. On this account they spread west into the country between the Oder and the Elbe-Saale line, south into Bohemia, Moravia and the Pannonian plain, and north along the upper Dnieper; others move east toward the Volga. These sixth- and seventh-century movements are less understood and documented than Germanic ethnogenesis in the west.""",
            date=when(560, end=(600,)), camera={"center": [22.0, 51.5], "zoom": 4.0},
            entities=[ent(*SLAV, role="settlers"), ent("Migration Period", "Q131192", role="the wider age of movement")])
    st.state("route-w", active=True, line=chain(W1))
    st.state("route-e", active=True, line=chain(E1))
    st.state("west-area", active=True, area=WEST_AREA)
    st.state("east-area", active=True, area=EAST_AREA)
    st.put("slavs-w", at=[12.5, 51.5], move="migrate", via=W1[1:-1])
    st.put("slavs-e", at=[32.5, 54.5], move="migrate", via=[(30.5, 53.0)])
    conj(st)

    st.step("daurentius", "Daurentius and the 100,000", "577-579", """In 578 some 100,000 Lower Danube Sclaveni, by Menander's figure, ravage Thrace, and a chronicler places their plundering near the walls of Constantinople. Tiberius turns to the Avar khagan Bayan, whose envoy asks the Slavic chief Daurentius to accept Avar suzerainty and is killed for it. Daurentius is reported to have said that others do not conquer their land, they conquer other men's. Some 60,000 Avar horsemen with Byzantine help then attack Slavic settlements, whose people hide in the woods.""",
            date=when(577, end=(579,)), camera={"center": [25.5, 43.5], "zoom": 4.9},
            entities=[ent(*AVARS, role="khagan Bayan's horsemen"), ent(*BYZ, role="victim, then ally", show=True)])
    st.put("slavs-th", at=[28.3, 41.2], move="attack", via=[(27.2, 42.7)])
    st.put("avars", at=list(DANUBE), move="attack", via=[(22.5, 45.0)])
    conj(st)

    st.step("alps", "Sirmium falls; the Alps fill", "579-591", """Avar pressure takes Sirmium after a siege from 580 to 582, while the Slavs themselves acquire siege skills around 587, after which no fort can stand against them. West of the Danube the church records show the damage: the bishoprics of Virunum and Poetovio vanish from the sources by 579, Celeia and Emona by 588, Teurnia and Aguntum by 591. By the end of the century Slavs hold the Eastern Alps, the ancestors of the Carantanians and later Slovenes.""",
            date=when(579, end=(591,)), camera={"center": [17.5, 46.5], "zoom": 5.0},
            entities=[ent(*SLAV, role="settlers in the Alps"), ent(*AVARS, role="took Sirmium")])
    st.state("route-alps", active=True, line=chain(ALPS))
    st.state("alps-area", active=True, area=ALPS_AREA)
    st.put("slavs-w", at=list(ZOLL), move="migrate", via=ALPS[1:-1])
    st.put("avars", at=[19.75, 45.05], move="attack", via=[(22.5, 45.0)])
    conj(st)
    st.state("sirmium", active=True, state="captured", by="avars")

    st.step("maurice", "Maurice reasserts the Danube", "593-599", """Emperor Maurice campaigns in the Balkans for twenty years. In 593 and 594 his generals take on the Lower Danube king Musokios, whom they capture, and the chieftains Ardagast and Peiragastus, and at Viminacium in 599 take 8,000 Sclaveni captive. In the same year the general Priscus wins four victories over the Avars in their homeland. By 602 the Danube is again the border, yet the Roman gains are about to unravel.""",
            date=when(593, end=(599,)), camera={"center": [23.0, 44.0], "zoom": 5.2},
            entities=[ent(*BYZ, role="Maurice's army", show=True), ent(*AVARS, role="defeated at home")])
    st.put("byz", start=list(CPL), at=list(VIMIN), move="attack", via=[(26.5, 42.0), (23.3, 42.7)])
    st.put("slavs-th", at=[26.3, 44.2], move="retreat", via=[(27.4, 42.7)])
    st.put("slavs-se", at=[21.0, 44.9], move="march")
    st.put("avars", at=[20.2, 46.3], move="retreat")
    conj(st)
    st.note((21.45, 45.05), "Viminacium, 599: 8,000 Sclaveni taken", "clash")

    st.step("istria", "Pope Gregory sees them at Istria", "600", """In 600 Pope Gregory I writes to Maximus, bishop of Salona, that he is troubled by the Slavs pressing hard on Dalmatia, and that they have already begun to enter Italy by way of Istria. By July of that year Slavs are attacking the eastern Adriatic coast. Slavic groups mostly travel along the river valleys; the exact paths to the head of the Adriatic are inferred.""",
            date=when(600), camera={"center": [15.5, 44.8], "zoom": 5.4},
            entities=[ent(*SLAV, role="entering Istria")])
    st.state("route-mid", line=chain(MID1, [SIRMIUM, (20.5, 44.2), NIS, (20.5, 42.0), DURRES], [NIS, (19.0, 43.9), SALONA], [SIRMIUM, (16.5, 45.2), (13.9, 45.4)]))
    st.put("slavs-se", at=[13.9, 45.4], move="migrate", via=[(17.0, 45.1)])
    conj(st)

    st.step("thessalonica", "Collapse of the frontier", "602-623", """After Maurice is overthrown in 602 and war with Persia resumes, Byzantine control of the Balkans declines. A siege of Thessalonica in 617 coincides with the end of minting there, and cities such as Justiniana Prima and Salona are destroyed. A chronicle notes that in 623 Slavs invaded Crete and other islands, though settlement on Crete is dated only to the mid-tenth century. The Slavs now come not to raid and leave but to stay, settling in autumn when winter stores were secured.""",
            date=when(602, end=(623,)), camera={"center": [21.0, 42.0], "zoom": 4.9},
            entities=[ent(*BYZ, role="losing the Balkans", show=True), ent(*SLAV, role="besiegers and settlers")])
    st.put("slavs-th", at=list(THESS), move="attack", via=[(25.5, 42.4), (24.0, 41.2)])
    st.put("slavs-se", at=list(SALONA), move="attack", via=[(15.0, 44.4)])
    conj(st)
    st.hide("byz")
    st.state("salona", active=True, state="destroyed")
    st.state("thessalonica", active=True, state="contested")

    st.step("constantinople626", "Beneath the walls of Constantinople", "626", """In summer 626 Persians and Avars besiege Constantinople, with great numbers of allied Slavs among the Avar host. The siege fails and the empire is saved, a strategic victory that, with Heraclius's campaigns, ends the Persian war. For the Slavs it is a turning point of another kind: soon after, between 628 and 629, George of Pisidia reports that Slavs and Avars are fighting each other, a sign that the Pannonian Slavs had thrown off Avar rule.""",
            date=when(626), camera={"center": [27.0, 42.0], "zoom": 5.3},
            entities=[ent(*BYZ, role="defenders", show=True), ent(*AVARS, role="besiegers"), ent(*SLAV, role="allied host")])
    st.put("byz", start=[28.95, 41.0], at=[28.95, 41.0], move="attack")
    st.put("avars", at=[28.55, 41.15], move="attack", via=[(24.0, 44.5), (26.5, 42.4)])
    st.put("slavs-th", at=[28.8, 41.06], move="attack", via=[(26.5, 41.8)])
    conj(st)

    st.step("revolt", "Slavs break free: Samo and the Croats", "About 628-641", """After 626 the Pannonian Slavs free themselves. In central Europe the Frankish merchant Samo leads West Slavs against their Avar masters and becomes ruler of the first known Slavic state there, which probably did not outlast him; the revolt is believed to have begun in Moravia. In the south Heraclius accepts the settlement of Croats and Serbs in Dalmatia, in part as a barrier against the Avars. The Dalmatian arrival is sometimes read as the movement of a warrior elite rather than a whole people.""",
            date=when(628, end=(641,)), camera={"center": [17.5, 46.8], "zoom": 4.9},
            entities=[ent(*BYZ, role="accepted the settlement", show=True), ent(*AVARS, role="losing their subjects"), ent("Duchy of Croatia", "Q2576305", role="later state")])
    st.hide("byz")
    st.put("avars", at=[19.5, 46.8], move="retreat", via=[(24.0, 44.5)])
    st.put("croats", start=[19.5, 49.8], at=[17.0, 43.7], move="migrate", via=[(18.5, 46.5), (17.5, 44.8)])
    conj(st)
    st.note((17.0, 49.3), "Samo's rising (believed to begin in Moravia)", "event")

    st.step("settled", "A Slavic Balkans", "650-700", """By the middle of the seventh century Slavs have settled all of the Balkans and the Peloponnese, moving mostly along the river valleys, and in the south, where Greek resistance was stronger, along the mountain ranges. In Pannonia and Dalmatia they win substantial autonomy or independence in Sklavinias influenced by both Francia and Byzantium. In the east the Sklavinias come to be ruled by the First Bulgarian Empire, founded in 681 as an alliance of Bulgars and Slavs. Later centuries reverse the south: Byzantium retakes Greece, and local Slavs there are assimilated.""",
            date=when(650, end=(700,)), camera={"center": [22.5, 42.5], "zoom": 4.6},
            entities=[ent(*BYZ, role="holding the coasts", show=True), ent("First Bulgarian Empire", "Q203817", role="founded 681", show=True),
                      ent(*SLAV, role="now settled across the peninsula")])
    st.state("route-mid", line=chain(MID1, MID2, [SIRMIUM, (20.5, 44.2), NIS, (20.5, 42.0), DURRES], [NIS, (19.0, 43.9), SALONA], [SIRMIUM, (16.5, 45.2), (13.9, 45.4)]))
    st.state("balk-area", active=True, area=BALK_AREA)
    st.put("slavs-se", at=list(PELOP), move="migrate", via=[(19.8, 41.0), THESS])
    st.put("slavs-th", at=[22.5, 41.3], move="migrate", via=[(25.5, 41.9)])
    conj(st)

    features = [
        city("c-cpl", CPL, "Constantinople", name="Constantinople", kind="city"),
        city("c-nis", NIS, "Naissus", name="Niš", kind="town"),
        city("c-adr", ADRIAN, "Adrianople", name="Edirne", kind="town"),
        city("c-zoll", ZOLL, "Virunum (Zollfeld)", name="Zollfeld", kind="town"),
        city("c-vim", VIMIN, "Viminacium", name="Viminacium", kind="town"),
        city("c-dur", DURRES, "Epidamnus", name="Durrës", kind="port"),
        city("salona", SALONA, "Salona", name="Salona", kind="port"),
        city("topirus", XANTHI, "Topirus", name="Xanthi", kind="town"),
        city("thessalonica", THESS, "Thessalonica", name="Thessaloniki", kind="city"),
        city("sirmium", SIRMIUM, "Sirmium", name="Sremska Mitrovica", kind="town"),
        city("pripet", PRIPET, "Polesia, the Pripet marshes", name="Polesia", kind="site"),
        march("route-se", "Lower Danube route (reconstructed)", chain(SE1), route_kind="migration"),
        march("route-mid", "Middle Danube and Balkan routes (reconstructed)", chain(MID1), route_kind="migration"),
        march("route-w", "Westward route (reconstructed)", chain(W1), route_kind="migration"),
        march("route-alps", "Route into the Eastern Alps (reconstructed)", chain(ALPS), route_kind="migration"),
        march("route-e", "Eastward route (reconstructed)", chain(E1), route_kind="migration"),
        region("home", "extent", "Probable homeland (Polesia)", HOME, side="slavs"),
        region("danube-area", "spread", "Slavs on the Danube, 6th century", DANUBE_AREA, side="slavs"),
        region("west-area", "spread", "Oder-Elbe settlement", WEST_AREA, side="slavs"),
        region("alps-area", "spread", "Eastern Alps settlement", ALPS_AREA, side="slavs"),
        region("east-area", "spread", "Upper Dnieper settlement", EAST_AREA, side="slavs"),
        region("balk-area", "spread", "Slavic Balkans by 700", BALK_AREA, side="slavs"),
    ]
    return st.doc(
        schema=3, slug="slavs", kind="migration",
        entity={"name": "Slavs", "wikidata": "Q40477"},
        title="The Slavic expansion, 500-700", date_label="500-700", year=500,
        period={"start": {"year": 500}, "end": {"year": 700}},
        camera={"center": [24.0, 47.0], "zoom": 4.0},
        intro="""Within two centuries the Slavs went from an obscure forest people, first named by Byzantine writers in the early sixth century, to controlling large parts of central, eastern and south-eastern Europe. The story starts in Polesia, the marshy country around the Pripet, follows the raids that crossed the Danube under Justinian, the arrival of the Avars, the steady settlement westward to the Elbe and the Alps, and the collapse of the Balkan frontier after 602. It ends around 700, with Slavs settled across the Balkans and the First Bulgarian Empire, founded in 681 as an alliance of Bulgars and Slavs. Almost every route here is reconstructed from scattered references and archaeology.""",
        outcome="By 700 Slavs held much of the Balkans, central Europe and the upper Dnieper; their first states, from Carantania to the Bulgar-Slav alliance of Bulgaria (681), grew out of these settlements.",
        uncertainty="The homeland in Polesia is debated. Every route, every spread area (Oder-Elbe, Eastern Alps, upper Dnieper, Danube, the Balkans by 700) and most unit positions are reconstructions, not traced by sources; the east and west movements are not dated closely. The southern movement has traditionally been seen as an invasive expansion; the processual view holds that the Slavic spread was primarily linguistic, while Alan Timberlake and Michel Kazanski argue that people did move. Where the Slavs who sheltered Hildigis lived is debated, most probably in the Carpathian Basin near the Danube frontier. The raid of some 3,000 men into Thrace is dated 549 in one account and 550 in another. Fredegar dates the Wendish revolt that Samo led to 623-624; modern researchers place it around 626, after the Avar failure at Constantinople. The date and nature of the Croat and Serb arrival are uncertain; it is sometimes considered the movement of a military elite.",
        legend=[{"swatch": "#16a34a", "label": "Slavic routes and areas (reconstructed)", "style": "fill"},
                {"swatch": "#7c3aed", "label": "Byzantine Empire", "style": "dot"},
                {"swatch": "#ea580c", "label": "Avars", "style": "dot"}],
        sources=[{"title": "Slavs - Wikipedia", "url": "https://en.wikipedia.org/wiki/Slavs", "kind": "web"},
                 {"title": "Early Slavs - Wikipedia", "url": "https://en.wikipedia.org/wiki/Early_Slavs", "kind": "web"},
                 {"title": "Slavic migrations to the Balkans - Wikipedia", "url": "https://en.wikipedia.org/wiki/Slavic_migrations_to_the_Balkans", "kind": "web"}],
        sides=[{"id": "slavs", "name": "Slavs", "color": "#16a34a", "polity": {"name": "Slavs", "wikidata": "Q40477"}},
               {"id": "byz", "name": "Byzantine Empire", "color": "#7c3aed", "polity": {"name": "Byzantine Empire", "wikidata": "Q12544"}},
               {"id": "avars", "name": "Avars", "color": "#ea580c", "polity": {"name": "Pannonian Avars", "wikidata": "Q68962"}}],
        units=[{"id": "slavs-se", "side": "slavs", "kind": "group", "label": "Slavs, Middle Danube and Balkans"},
               {"id": "slavs-th", "side": "slavs", "kind": "group", "label": "Slavs, Lower Danube and Thrace"},
               {"id": "slavs-w", "side": "slavs", "kind": "group", "label": "Slavs, west"},
               {"id": "slavs-e", "side": "slavs", "kind": "group", "label": "Slavs, east"},
               {"id": "croats", "side": "slavs", "kind": "group", "label": "Croats and Serbs"},
               {"id": "byz", "side": "byz", "kind": "army", "label": "Byzantine army"},
               {"id": "avars", "side": "avars", "kind": "army", "label": "Avars"}],
        features=features,
    )
