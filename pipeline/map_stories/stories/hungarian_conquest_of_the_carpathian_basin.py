"""Hungarian conquest of the Carpathian Basin, 895-907 — map story builder (schema 3, migration).

Sources: Wikipedia, Hungarian conquest of the Carpathian Basin; Battle of Pressburg (lead).
Anchors: towns from OSM/Wikidata P625 via `places`; Verecke Pass is a plausible crossing only.
Reconstructed: the migration line, the raid lines, the shaded settlement areas, the steppe start.

SUPPORT:
steppe: Hungarian conquest of the Carpathian Basin > Prelude (862–895)
crossing: Hungarian conquest of the Carpathian Basin > First phase (c. 895–899); Prelude (862–895)
settling: Hungarian conquest of the Carpathian Basin > First phase (c. 895–899); Consequences
brenta: Hungarian conquest of the Carpathian Basin > First phase (c. 895–899)
venice: Hungarian conquest of the Carpathian Basin > First phase (c. 895–899)
pannonia: Hungarian conquest of the Carpathian Basin > Second phase (900–902)
passau: Hungarian conquest of the Carpathian Basin > Second phase (900–902)
moravia: Hungarian conquest of the Carpathian Basin > Second phase (900–902); Consolidation (902–907)
kurszan: Hungarian conquest of the Carpathian Basin > Consolidation (902–907)
italy904: Hungarian conquest of the Carpathian Basin > Consolidation (902–907)
pressburg: Battle of Pressburg > lead; Hungarian conquest of the Carpathian Basin > Consolidation (902–907)
legacy: Hungarian conquest of the Carpathian Basin > Consequences; Consolidation (902–907)
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

STEPPE = (32.0, 47.5)        # conjectural: Pontic steppe, east of the Carpathians
VERECKE = (23.17, 48.81)     # pass; one plausible crossing (route is contested)
ALBA = (23.566, 46.068)
LOWLAND = (21.0, 47.4)
ZALAVAR = (17.157, 46.670)
ESZTERGOM = (18.74, 47.786)
KALOCSA = (18.98, 46.53)
BRATISLAVA = (17.108, 48.143)
NITRA = (18.089, 48.313)
TIMIS = (21.226, 45.754)
KOVIN = (20.978, 44.741)
TOKAJ = (21.41, 48.12)
GYOR = (17.65, 47.69)
PECS = (18.23, 46.08)
BRENTA = (11.9, 45.4)        # conjectural point on the river
MODENA = (10.926, 44.646)
VERCELLI = (8.423, 45.325)
VENICE = (12.335, 45.437)
KREMS = (15.6, 48.411)
PASSAU = (13.461, 48.575)
ENNS = (14.479, 48.214)
KYIV = (30.524, 50.45)
PRESLAV = (26.82, 43.16)
SILISTRA = (27.26, 44.12)
LJUBLJANA_GAP = (14.5, 46.05)  # conjectural waypoint on the Strada Ungarorum
RAIDBASE = (19.4, 46.8)       # conjectural: lowland east of the Danube (Pannonia not yet taken in 899)

MIG = [STEPPE, (28.0, 48.0), (25.0, 48.4), VERECKE]
MIG2 = [VERECKE, (21.8, 48.0), LOWLAND]
RAID1 = [RAIDBASE, LJUBLJANA_GAP, BRENTA, MODENA, VERCELLI]
BACK1 = [VERCELLI, BRENTA, LJUBLJANA_GAP, ZALAVAR]
RAID2 = [ZALAVAR, GYOR, (16.4, 48.0), KREMS]
RAID3 = [KREMS, ENNS]
NITRA_RAID = [ZALAVAR, GYOR, BRATISLAVA, NITRA]
ITALY2 = [ZALAVAR, LJUBLJANA_GAP, BRENTA, (10.0, 45.1)]

HU = ("Principality of Hungary", "Q2899771")
HUN = ("Hungarians", "Q133032")
MOR = ("Great Moravia", "Q193152")
EF = ("East Francia", "Q153080")
BG = ("First Bulgarian Empire", "Q203817")
BYZ = ("Byzantine Empire", "Q12544")
PEC = ("Pechenegs", "Q181752")


def build() -> dict:
    st = Story()

    st.step("steppe", "Driven from the steppe", "c. 895",
            """The Hungarians lived on the Pontic-Caspian steppe east of the Carpathians. In 894 Byzantine ships took their warriors across the Lower Danube against Tsar Simeon of Bulgaria, who fled to Dristra while Preslav was plundered. Simeon then incited the Pechenegs, who struck the Hungarian dwellings from the east, and, according to Porphyrogenitus, the Bulgarians routed the army. Porphyrogenitus and the Annals of Fulda tie the exodus to this double attack. Historians disagree: Bakay and Padányi see a planned conquest, Kristó a forced flight, Róna-Tas a long-considered move that the attack hastened.""",
            date=when(895), camera={"center": [27.0, 47.0], "zoom": 4.6},
            entities=[ent(*HUN, role="the migrating people", show=True), ent(*BG, role="enemy", show=True),
                      ent(*PEC, role="attackers from the east", show=True), ent(*BYZ, role="hired the Hungarians in 894", show=True)])
    st.state("migration", active=True, line=chain(MIG[:2]))
    st.state("kyiv", active=True)
    st.put("magyars", start=list(STEPPE), at=[28.0, 48.0], move="migrate")
    conj(st)
    st.note((29.5, 46.4), "Pecheneg attack from the east", "clash")

    st.step("crossing", "Over the Carpathians", "c. 895",
            """The survivors crossed the Carpathians in search of a new homeland. Which pass they used is disputed: Anonymus and Simon of Kéza have the invaders come over the north-eastern passes, while the Illuminated Chronicle speaks of their arrival in Transylvania, where they rested their herds. The Hungarian chronicles give widely different dates, from 677 to 902, but contemporary sources suggest it followed the Bulgarian-Byzantine war of 894. The Illuminated Chronicle says that Álmos, Árpád's father, did not enter Pannonia, for he was killed in Transylvania.""",
            date=when(895), camera={"center": [24.5, 47.8], "zoom": 5.2},
            entities=[ent(*HUN, role="crossing the mountains", show=True), ent("Árpád", "Q210207", role="leader"),
                      ent("Álmos", "Q250708", role="first head of the tribes, said to have been killed in Transylvania")])
    st.state("migration", line=chain(MIG, MIG2))
    st.state("alba", active=True)
    st.put("magyars", at=list(LOWLAND), move="migrate", via=[[25.0, 48.4], list(VERECKE), [21.8, 48.0]])
    conj(st)

    st.step("settling", "The lowlands along the Danube and Tisza", "896–898",
            """The Hungarians settled the lowlands along the Danube, the Tisza and their tributaries, where they could keep a semi-nomadic life. Regino of Prüm says they roamed the wilderness of the Pannonians and Avars, living by hunting and fishing. Árpád and Kurszán are named as leaders in near-contemporary sources. In 896 Emperor Arnulf entrusted the defence of Pannonia to Braslav, ruler between the Drava and Sava. There is no mention of Hungarian activity in 897 or 898. Aventinus, a late source, says the Hungarians had already taken lands east of the Danube in 893, and Kristó argues that he and the Hungarian tradition point to an early occupation of the eastern basin by auxiliary troops.""",
            date=when(896, end=(898, 12)), camera={"center": [20.5, 47.0], "zoom": 5.4},
            entities=[ent(*HU, role="the new principality", show=True), ent(*EF, role="Arnulf's kingdom, to the west", show=True)])
    st.state("lowland", active=True)
    st.state("migration", line=chain(MIG, MIG2))
    st.put("magyars", at=[20.2, 46.9], move="migrate")
    conj(st)

    st.step("brenta", "Raid into Italy", "September 899",
            """A letter of Archbishop Theotmar of Salzburg and his suffragans suggests that Emperor Arnulf set the Hungarians on King Berengar I of Italy. On 2 September 899 they routed the Italian troops at the river Brenta in a great battle, then plundered the region of Vercelli and Modena in the winter.""",
            date=when(899, 9, end=(899, 12)), camera={"center": [12.5, 45.9], "zoom": 5.8},
            entities=[ent(*HUN, role="raiders", show=True), ent(*EF, role="Arnulf, said to have incited the raid", show=True)])
    st.hide("magyars")
    st.state("raiditaly", active=True, line=chain(RAID1))
    st.state("venice", active=True)
    st.put("raiders", start=list(RAIDBASE), at=list(VERCELLI), move="march", via=RAID1[1:-1])
    conj(st)
    st.note(BRENTA, "Brenta, 2 September 899", "clash")

    st.step("venice", "Defeat at Venice", "June 900",
            """The doge of Venice, Pietro Tribuno, defeated the Hungarians at Venice on 29 June 900. They returned from Italy when they learned of Arnulf's death at the end of 899. Arnulf's death had freed the Hungarians from their alliance with East Francia, and they now turned to the lands he had held.""",
            date=when(900, 6), camera={"center": [14.5, 46.2], "zoom": 5.4},
            entities=[ent(*HUN, role="raiders", show=True)])
    st.state("raiditaly", line=chain(RAID1, BACK1))
    st.put("raiders", at=list(ZALAVAR), move="march", via=BACK1[1:-1])
    conj(st)
    st.note(VENICE, "Defeat by the doge, 29 June 900", "clash")

    st.step("pannonia", "Pannonia taken", "900",
            """After Italy the Hungarians extended their rule over Pannonia, the land west of the Danube, and so became masters of the Carpathian Basin. At the coronation of Louis the Child in 900 they are said to have claimed the Moravians, whom Arnulf had subdued with their help, as their own, according to Liutprand of Cremona. The Primary Chronicle may remember this when it says the Magyars drove out the Volokhi, whom scholars identify variously as Franks, Vlachs or Romans.""",
            date=when(900, 7, end=(900, 10)), camera={"center": [18.0, 47.2], "zoom": 5.8},
            entities=[ent(*HU, role="now holding the basin", show=True), ent(*EF, role="loses Pannonia", show=True)])
    st.state("pannonia", active=True)
    st.put("magyars", start=[20.2, 46.9], at=[18.0, 47.1], move="migrate")
    conj(st)

    st.step("passau", "Bavarian answer on the Danube", "November 900",
            """A Hungarian contingent crossed the Danube and plundered the north bank, but Luitpold, Margrave of Bavaria, gathered troops and routed it between Passau and Krems on 20 November 900. He then had a strong fortress built on the Enns against them. The Annals of Fulda mention only that the Hungarians reached the Enns. Aventinus, a late source, says the Hungarians and Moravians jointly invaded Bavaria, which the contemporary annals do not confirm.""",
            date=when(900, 11), camera={"center": [15.5, 48.0], "zoom": 6.0},
            entities=[ent(*EF, role="Bavarian defenders", show=True), ent(*HUN, role="raiders", show=True)])
    st.state("raidbavaria", active=True, line=chain(RAID2, RAID3))
    st.put("raiders", start=list(ZALAVAR), at=list(ENNS), move="march", via=RAID2[1:])
    conj(st)
    st.note((14.8, 48.3), "Hungarians routed, 20 November 900", "clash")

    st.step("moravia", "Raids on Moravia", "901–902",
            """In April 901 a Hungarian army invading Carinthia was defeated, and Aventinus reports another defeat by Luitpold at the river Fischa that year. In Moravia the Annals of Fulda mention several devastating raids, such as those on Staré Město and Nitra. The Moravian envoys sought peace with East Francia in 901 because the Hungarians had plundered their country. Whether Moravia fell in 902 is uncertain: a short note in the Annales Alamannici says the land succumbed in a war with the Hungarians that year, but the text is ambiguous, and customs rules of about 905 still mention Moravian markets.""",
            date=when(901, 4, end=(902, 12)), camera={"center": [17.5, 48.2], "zoom": 6.0},
            entities=[ent(*MOR, role="devastated", show=True), ent(*HU, role="raiders", show=True)])
    st.state("raidmoravia", active=True, line=chain(NITRA_RAID))
    st.state("nitra", active=True, state="contested")
    st.put("raiders", start=list(ZALAVAR), at=list(NITRA), move="march", via=NITRA_RAID[1:-1])
    conj(st)

    st.step("kurszan", "The death of Kurszán", "902–904",
            """The Bavarians invited the Hungarian leader Kurszán to a dinner on the pretext of peace talks and murdered him. The longer Annals of Saint Gall place the event in 902, while the Annales Alamannici and Annals of Einsiedeln say 904. Kristó and other Hungarian historians argue that the dual leadership of the Hungarians ended with his death. Anonymus also tells of wars against Zobor near Nitra and against Glad in the Banat. His account of Glad is debated: Macartney sees in it a transcription of a much later report of the early 11th-century Achtum, Glad's alleged descendant, while Madgearu holds that place names in the Banat preserve the memory of a local ruler named Glad.""",
            date=when(902, end=(904, 12)), camera={"center": [19.0, 47.2], "zoom": 5.6},
            entities=[ent(*HU, role="dual leadership ends, Kristó argues", show=True), ent(*MOR, role="its fate debated", show=True)])
    st.state("zalavar", active=True)
    st.state("banat", active=True)
    st.put("raiders", at=list(NITRA))
    st.note(TIMIS, "Anonymus: wars with Glad", "event", conjectural=True)

    st.step("italy904", "Berengar's allies on the Po", "904",
            """In 904 the Hungarians again entered Italy on the road later called the Strada Ungarorum, from Pannonia to Lombardy. This time they came as allies of King Berengar I against his rival Louis of Provence. They devastated the territory Louis had taken along the Po, which secured Berengar's victory. Berengar let them pillage the towns that had accepted his rival and agreed to pay a yearly tribute of about 375 kilograms of silver.""",
            date=when(904), camera={"center": [11.5, 45.6], "zoom": 5.6},
            entities=[ent(*HUN, role="Berengar's allies", show=True)])
    st.state("raiditalytwo", active=True, line=chain(ITALY2))
    st.put("raiders", start=list(ZALAVAR), at=[10.0, 45.1], move="march", via=ITALY2[1:-1])
    conj(st)

    st.step("pressburg", "Victory at Brezalauspurc", "4–6 July 907",
            """In a three-day battle from 4 to 6 July 907, the East Francian army, made up mostly of Bavarians under Margrave Luitpold, was annihilated by the Hungarians. The Annals of Saint Gall name Archbishop Theotmar and two bishops among the dead, and others add Luitpold and 19 counts. Most historians, among them Engel, Makkai and Spinei, place Brezalauspurc at Pressburg (Bratislava); Boba and Bowlus argue for Mosaburg on the Zala. East Francia never regained the March of Pannonia, and the Hungarians held what they had taken.""",
            date=when(907, 7), camera={"center": [16.5, 47.6], "zoom": 6.0},
            entities=[ent("Battle of Pressburg", "Q697722", role="decisive battle", show=False), ent(*EF, role="beaten", show=True),
                      ent(*HU, role="victors", show=True)])
    st.state("pressburg", active=True)
    st.state("raiditalytwo", active=False)
    st.put("raiders", at=list(BRATISLAVA))

    st.step("legacy", "A new homeland", "907",
            """The Hungarians held the lowlands along the Danube, the Tisza and their tributaries and left empty marches, called the gyepű, in the borderlands. Early graves of Hungarian warriors cluster around the Transylvanian salt mines; others lie east of the Carpathians. They feared the Pechenegs and, instead of attacking them, raided western Europe. About 20 percent of Hungarian vocabulary is of Slavic origin, from contact with local Slavs. The arrival drove a non-Slavic wedge between West and South Slavs.""",
            date=when(907, 8), camera={"center": [20.0, 47.0], "zoom": 5.2},
            entities=[ent(*HU, role="the settled principality", show=True), ent(*PEC, role="feared eastern neighbours", show=True)])
    st.state("pannonia", active=True)
    st.state("lowland", active=True)
    st.put("magyars", at=[19.5, 47.2], move="migrate")
    st.hide("raiders")

    features = [
        march("migration", "Hungarian migration over the Carpathians (reconstructed)", chain(MIG, MIG2), route_kind="migration"),
        march("raiditaly", "Raid on Italy, 899–900 (reconstructed)", chain(RAID1, BACK1), route_kind="campaign"),
        march("raidbavaria", "Raid on Bavaria, 900 (reconstructed)", chain(RAID2, RAID3), route_kind="campaign"),
        march("raidmoravia", "Raids on Moravia, 901–902 (reconstructed)", chain(NITRA_RAID), route_kind="campaign"),
        march("raiditalytwo", "Italy, 904 (reconstructed)", chain(ITALY2), route_kind="campaign"),
        region("lowland", "extent", "Lowland settlement east of the Danube (reconstructed)",
               hull(ESZTERGOM, TOKAJ, VERECKE, ALBA, TIMIS, KOVIN, KALOCSA, km=15), side="hu"),
        region("pannonia", "extent", "Pannonia, taken 900 (reconstructed)",
               hull(ZALAVAR, GYOR, ESZTERGOM, KALOCSA, PECS, km=15), side="hu"),
        city("kyiv", KYIV, "Kyiv", name="Kyiv", qid="Q1899"),
        city("nitra", NITRA, "Nitra", name="Nitra", qid="Q26397"),
        city("zalavar", ZALAVAR, "Zalavár", name="Zalavár", qid="Q145036"),
        city("venice", VENICE, "Venice", kind="port"),
        city("alba", ALBA, "Alba Iulia"),
        city("banat", TIMIS, "Timișoara"),
        site("pressburg", BRATISLAVA, "Battle of Pressburg, 907 (site debated)", "Battle of Pressburg", "Q697722", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="hungarian-conquest-of-the-carpathian-basin", kind="migration",
        entity={"name": "Hungarian conquest of the Carpathian Basin", "wikidata": "Q4218"},
        title="Hungarian conquest of the Carpathian Basin, 895–907", date_label="c. 895–907", year=895,
        period={"start": {"year": 895}, "end": {"year": 907, "month": 8}},
        camera={"center": [20.0, 47.0], "zoom": 4.6},
        intro="""In the last years of the ninth century the Hungarians left the Pontic steppe, crossed the Carpathians and settled in the basin that became their homeland. Three powers, Bulgaria, East Francia and Moravia, had competed there since the collapse of the Avar Khaganate and sometimes hired Hungarian horsemen, so the land was known to them. Whether the move was planned, as Anonymus and later chronicles suggest, or forced by a Pecheneg and Bulgarian attack, as the Annals of Fulda, Regino of Prüm and Porphyrogenitus imply, is still argued. From the basin they raided Italy, Bavaria and Moravia, and in 907 they destroyed an East Francian army made up mostly of Bavarians. This story follows the movement from about 895 to the victory of 907.""",
        outcome="The Hungarians held the basin and kept raiding western Europe from it until their defeat at the Lechfeld in 955.",
        uncertainty="""The date and route of the crossing are disputed: chronicles give years from 677 to 902 and disagree on the pass, so the migration line is reconstructed. The steppe start, the raid routes, the Brenta point and the shaded areas are reconstructed; the sources do not trace their extent. Kurszán's death is placed in 902 or 904. Anonymus's accounts of Zobor, Menumorut and Glad are debated; Zobor and Menumorut are not mentioned by chroniclers of the late ninth century. Luitpold's victory at the Fischa is placed in 901, as Aventinus describes it, or in 903. The site of Brezalauspurc is Pressburg for most historians, Mosaburg for Boba and Bowlus. The collapse of Moravia is dated between 902 and 906, or between 902 and 907; the 902 note that the land succumbed is ambiguous, and Moravian markets are still mentioned around 905.""",
        legend=[{"swatch": "#b91c1c", "label": "Migration and raid routes (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Hungarian-held land (reconstructed)", "style": "fill"}],
        sources=[{"title": "Hungarian conquest of the Carpathian Basin — Wikipedia", "url": "https://en.wikipedia.org/wiki/Hungarian_conquest_of_the_Carpathian_Basin", "kind": "web"},
                 {"title": "Battle of Pressburg — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Pressburg", "kind": "web"}],
        sides=[{"id": "hu", "name": "Hungarians", "color": "#b91c1c", "polity": {"name": HU[0], "wikidata": HU[1]}}],
        units=[{"id": "magyars", "side": "hu", "kind": "group", "label": "Hungarian tribes"},
               {"id": "raiders", "side": "hu", "kind": "army", "label": "Hungarian raiding army"}],
        features=features,
    )
