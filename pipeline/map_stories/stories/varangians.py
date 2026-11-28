"""The Varangians on the eastern rivers, c. 800-1050 - map story builder (schema 3, migration).
Sources: Wikipedia articles Varangians, Rus' Khaganate and Volga trade route, read through `brief` and `research`.
Anchors: towns from their own P625 / OSM points (brief and places). Reconstructed: every river and sea route, the
trade-area hulls, the Itil and Sasireti points and the placement of the Varangian Guard."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

BIRKA = (17.545, 59.333)
VISBY = (18.298, 57.638)
LADOGA = (32.296, 59.999)
NOVGOROD = (31.276, 58.521)
GNEZDOVO = (31.864, 54.783)
KYIV = (30.524, 50.45)
CPL = (28.976, 41.012)
BULGAR = (49.054, 54.977)
ITIL = (47.6, 46.3)          # conjectural: the Volga delta, where the Khazar capital lay
GORGAN = (54.439, 36.838)
BARDA = (47.125, 40.381)
BAGHDAD = (44.387, 33.306)
DERBENT = (48.289, 42.058)
SASIRETI = (43.1, 42.0)      # conjectural
INGELHEIM = (8.055, 49.975)
AMASTRIS = (32.387, 41.749)
CHERNIGOV = (31.294, 51.494)

# route segments
BALTIC = [BIRKA, (21.5, 59.0), (25.0, 59.8), (29.9, 60.0), (31.0, 60.2), LADOGA]
TO_NOV = [LADOGA, (32.0, 59.2), NOVGOROD]
VOLGA1 = [NOVGOROD, (33.5, 57.6), (35.9, 56.9), (39.9, 57.6), (44.0, 56.3), BULGAR]
VOLGA2 = [BULGAR, (49.6, 53.4), (48.2, 51.0), (46.5, 48.0), ITIL]
CASPIAN = [ITIL, (49.0, 44.6), DERBENT, (50.5, 40.5), (52.5, 37.8), GORGAN]
DNIEPR1 = [NOVGOROD, (31.17, 57.14), (32.5, 55.6), GNEZDOVO]
DNIEPR2 = [GNEZDOVO, (30.4, 54.5), (30.0, 51.8), KYIV]
DNIEPR3 = [KYIV, (32.5, 49.0), (35.0, 47.85), (33.0, 46.6), (31.5, 46.4)]
BLACKSEA = [(31.5, 46.4), (30.4, 45.4), (29.8, 44.2), (28.2, 43.0), (28.1, 42.0), (29.1, 41.2), CPL]
TO_BARDA = [(50.5, 40.5), (48.5, 40.3), BARDA]
TO_SASIRETI = [BARDA, (45.0, 41.0), SASIRETI]
BALKANS = [KYIV, (31.5, 49.0), (32.5, 46.8), (29.8, 45.2), (27.8, 43.8)]

RUS = ("Kievan Rus'", "Q1108445")
BYZ = ("Byzantine Empire", "Q12544")
ABB = ("Abbasid Caliphate", "Q12536")
KHAG = ("Rus' Khaganate", "Q1618896")
VAR = ("Varangians", "Q48343")


def build() -> dict:
    st = Story()

    st.step("ladoga", "Norse colonists on the Volkhov", "From about 800", """Scandinavian settlers, mostly from the Swedish
        lands, pushed across the Baltic and up the Neva into Lake Ladoga. The sources date the first settlement at Aldeigja, now
        Staraya Ladoga, to the 750s, so the story opens with that foothold already in place. It was the first node on a chain
        that would link the Baltic with the Caspian and Black seas. Colonists mixed with Slavic and Finnic neighbours, and
        the people later called Rus' took shape in these settlements. Some historians posit a Rus' Khaganate in the 800s; others
        reject it as a historiographical phantom.""",
            date=when(800, end=(850,)), camera={"center": [27.0, 59.0], "zoom": 5.0},
            entities=[ent(*VAR, role="Norse settlers and traders", show=False), ent(*KHAG, role="hypothetical polity"),
                      ent("Staraya Ladoga", "Q216794", role="first node")])
    st.state("routebaltic", active=True, line=chain(BALTIC))
    st.state("ladoga", active=True)
    st.state("birka", active=True)
    st.put("traders", start=list(BIRKA), at=list(LADOGA), move="migrate", via=BALTIC[1:-1])
    conj(st)

    st.step("ingelheim", "Rhos before Louis the Pious", "839", """The Annals of St Bertin record a Byzantine embassy at
        the court of Louis the Pious at Ingelheim in 839. Two of its men called themselves Rhos. Questioned about their origins,
        they proved to be Swedes, and the emperor, fearing they were spies for their Danish kinsmen, held them. It is the
        earliest firm sign that the Rus' were already known in Constantinople. A Greek saint's life, possibly written before
        842, tells of a raid reaching Paphlagonia.""",
            date=when(839), camera={"center": [18.0, 48.0], "zoom": 3.2},
            entities=[ent(*BYZ, role="sent the embassy", show=True), ent(*VAR, role="the Rhos")])
    st.state("ingelheim", active=True)
    st.state("amastris", active=True)
    st.hide("traders")

    st.step("gotland", "Silver and furs across the Baltic", "9th century", """From the 800s the traders carried furs, honey and
        slaves east, along with amber, walrus ivory and Frankish swords. They took Arabic silver dirhams in return. Hoards of
        Baghdad-minted coins have turned up in Sweden, above all on Gotland, and their size shows phases of heavy import
        and decades with almost none. Gotland and Ladoga became ends of one trading system. By the late 800s Novgorod had
        replaced Ladoga as its main hub.""",
            date=when(850, end=(899,)), camera={"center": [25.0, 58.8], "zoom": 5.0},
            entities=[ent(*VAR, role="traders"), ent("Veliky Novgorod", "Q2235", role="later hub")])
    st.state("routebaltic", line=chain(BALTIC, TO_NOV))
    st.state("visby", active=True)
    st.state("novgorod", active=True)
    st.put("traders", start=list(LADOGA), at=list(NOVGOROD), move="trade", via=[(32.0, 59.2)])

    st.step("tribute", "Tribute and Rurik at Novgorod", "859-862", """The Primary Chronicle says Varangians took tribute from
        Slavic and Finnic tribes in 859, the same years England began paying Danegeld. In 862 a group called the Rus' under
        Rurik settled at Novgorod. The chronicle was written in the 12th century and the dates are tradition. The word Varangian
        itself is rare in sources before the 11th century, and Rus' seems to have been the broader earlier name for
        Scandinavians in the east.""",
            date=when(859, end=(862,)), camera={"center": [31.0, 58.5], "zoom": 5.4},
            entities=[ent("Rurik", "Q7990", role="leader of the Rus'"), ent(*VAR, role="tribute-takers"),
                      ent("Veliky Novgorod", "Q2235", role="seat")])
    st.state("tributezone", active=True, area=hull(LADOGA, NOVGOROD, (35.5, 59.0), (29.0, 59.8), (33.5, 57.0), km=40))
    st.state("novgorod", state="founded")

    st.step("volga", "Down the Volga to the Caspian", "9th century", """The Volga route was the first great artery. Rus' merchants
        went from Ladoga and Novgorod over the portages to the upper Volga, through the Volga Bulgars' land near Bulgar, and
        down to the Caspian, where they sold to markets of the Abbasid world. Some reached Baghdad itself. The leg through
        Itil and along the Caspian coast is the standard reconstruction rather than a traced path. Raiding was a minor
        business here, used mostly to win control of towns that then became trading centres.""",
            date=when(860, end=(899,)), camera={"center": [42.0, 52.0], "zoom": 3.6},
            entities=[ent(*ABB, role="silver-minting market", show=True), ent(*VAR, role="merchants"),
                      ent("Volga trade route", "Q2661187", role="the lane")])
    st.state("routevolga", active=True, line=chain(VOLGA1, VOLGA2, CASPIAN))
    st.state("bulgar", active=True)
    st.state("baghdad", active=True)
    st.state("tradezone", active=True, area=hull(NOVGOROD, BULGAR, ITIL, (51.0, 40.5), BAGHDAD, km=50))
    st.put("traders", start=list(NOVGOROD), at=list(DERBENT), move="trade", via=VOLGA1[1:] + VOLGA2[1:] + CASPIAN[1:3])
    conj(st)

    st.step("constantinople860", "The first strike at Constantinople", "860", """In 860 a Rus' force under Askold and Dir attacked
        Constantinople from Kiev, sailing down the Dnieper in monoxyla, dugout canoes, into the Black Sea. Accounts of the
        outcome conflict, and the sources disagree on how much damage was done. The raid showed that the Black Sea was
        now within reach of the northern traders. After it the Rus' kept sending boats down the river, mostly to sell.""",
            date=when(860), camera={"center": [31.0, 45.5], "zoom": 4.0},
            entities=[ent(*BYZ, role="target", show=True), ent("Constantinople", "Q16869", role="target"),
                      ent("Kyiv", "Q1899", role="base")])
    st.hide("traders")
    st.state("routednieper", active=True, line=chain(DNIEPR1, DNIEPR2, DNIEPR3), )
    st.state("kyiv", active=True)
    st.state("cpl", active=True)
    st.state("routecpl", active=True, line=sea_chain(DNIEPR3, BLACKSEA))
    st.put("fleet", start=list(KYIV), at=list(CPL), move="sail", via=DNIEPR3[1:] + BLACKSEA[1:-1])
    conj(st)

    st.step("oleg", "Oleg takes Kiev", "882", """The Primary Chronicle credits Oleg, a relative of Rurik, with seizing Kiev in 882
        and founding what became Kievan Rus'. As the Volga route faded by the end of the 800s, the Dnieper and Dniester routes,
        the way from the Varangians to the Greeks, overtook it. Gnyozdovo near Smolensk and Gotland became major
        centres of the trade. The date comes from the chronicle, written long after.""",
            date=when(882), camera={"center": [31.0, 54.0], "zoom": 4.4},
            entities=[ent("Oleg the Wise", "Q6131983", role="conqueror of Kiev"), ent(*RUS, role="state formed", show=True),
                      ent("Kyiv", "Q1899", role="capital")])
    st.hide("fleet")
    st.state("gnezdovo", active=True)
    st.state("kyiv", state="captured", by="rus")
    st.state("ruscore", active=True, area=hull(NOVGOROD, GNEZDOVO, KYIV, CHERNIGOV, (34.0, 56.5), km=60))
    st.put("traders", start=list(NOVGOROD), at=list(KYIV), move="trade", via=DNIEPR1[1:] + DNIEPR2[1:-1])

    st.step("raid907", "The fleet of 907", "907", """The rulers of Kiev launched what the sources call a relatively successful naval
        expedition against Constantinople in 907. The Byzantines then rearranged their trading terms with the Rus'. The
        Rus' were militarily outmatched at sea, above all by Greek fire, but the raids still won trade concessions. The
        chronicle tradition on 907 is late and details like the size of the fleet are not given in this story.""",
            date=when(907), camera={"center": [30.0, 44.5], "zoom": 4.4},
            entities=[ent(*RUS, role="attacker", show=True), ent(*BYZ, role="defender", show=True)])
    st.hide("traders")
    st.state("routecpl", line=sea_chain(DNIEPR3, BLACKSEA))
    st.put("fleet", start=list(KYIV), at=list(CPL), move="sail", via=DNIEPR3[1:] + BLACKSEA[1:-1])
    conj(st)

    st.step("gorgan913", "The 913 Caspian raid", "913", """In 913 the Rus' mounted their first large expedition on the Caspian, arriving on
        500 ships by the account the sources give, and plundering Gorgan in what is now Iran and the lands beside it,
        taking slaves and goods. On the way home the raiders were attacked and beaten by Khazar Muslims in the Volga delta, and
        the survivors were killed by local tribes on the middle Volga. Smaller raids had come in the late 800s and early 900s.""",
            date=when(913), camera={"center": [49.5, 43.0], "zoom": 4.0},
            entities=[ent(*ABB, role="victim world", show=True), ent(*VAR, role="raiders")])
    st.hide("fleet")
    st.state("routevolga", line=chain(VOLGA1, VOLGA2, CASPIAN))
    st.state("gorgan", active=True)
    st.state("itil", active=True)
    st.put("raiders", start=list(ITIL), at=list(GORGAN), move="sail", via=CASPIAN[1:-1])
    conj(st)
    st.note(offset(GORGAN, east=-250_000, north=-200_000), "Gorgan plundered", "event")

    st.step("fadlan", "Ibn Fadlan meets the Rus'", "921-922", """The envoy Ahmad ibn Fadlan travelled from Baghdad to Bulghar in
        921-922 and saw the Rus' camped on the Itil, the Volga. He wrote of tall men armed with axe, sword and knife, and left the
        only known first-person account of a Rus' ship-burning funeral. His text shows the two sides knew
        one another's customs well. It is the best eyewitness evidence of the trade at its height.""",
            date=when(921, end=(922,)), camera={"center": [46.0, 47.0], "zoom": 3.6},
            entities=[ent("Ahmad ibn Fadlan", "Q200947", role="observer"), ent(*ABB, role="his sender", show=True)])
    st.hide("raiders")
    st.state("routevolga", line=chain(VOLGA1, VOLGA2, CASPIAN))
    st.put("traders", start=list(BAGHDAD), at=list(BULGAR), move="explore", via=[(46.0, 38.0), (48.0, 43.0), ITIL])
    conj(st)

    st.step("barda943", "Barda and the failed 941 campaign", "941-943", """In 941 the Kievan rulers tried Constantinople again and the campaign
        failed. In 943 the Rus' took Barda, capital of Arran in modern Azerbaijan, and held it for several months, killing many
        and gathering plunder. Dysentery among them forced the withdrawal. The two expeditions show how the same river system
        fed both the Greek and the Muslim frontiers. Barda is placed here from its modern town.""",
            date=when(941, end=(943,)), camera={"center": [40.0, 43.5], "zoom": 3.8},
            entities=[ent(*RUS, role="raiders", show=True), ent(*BYZ, role="repelled 941", show=True)])
    st.hide("traders")
    st.state("routebarda", active=True, line=sea_chain(CASPIAN[:4], TO_BARDA))
    st.state("barda", active=True, state="captured", by="rus")
    st.put("raiders", start=list(DERBENT), at=list(BARDA), move="sail", via=[(50.5, 40.5), (48.5, 40.3)])
    conj(st)

    st.step("sviatoslav", "Sviatoslav breaks the Khazars", "965-971", """Sviatoslav, prince of Kiev, led the next attack, which destroyed the Khazar state in 965 and
        gave the Rus' command of the north-south trade routes. From 968 to 971 he invaded the Balkans. With Khazaria gone
        and the Volga route fading, the Rus' of Kiev were now a power of the steppe rim and the Danube. The sources name no routes for these campaigns, so the lines here are schematic: one from Kiev down toward the Danube, with no battle sites claimed.""",
            date=when(965, end=(971,)), camera={"center": [37.0, 46.0], "zoom": 4.0},
            entities=[ent(*RUS, role="expanding state", show=True), ent(*BYZ, role="opponent in the Balkans", show=True)])
    st.hide("raiders")
    st.state("routebalkans", active=True, line=chain(BALKANS))
    st.state("ruscore", area=hull(NOVGOROD, GNEZDOVO, KYIV, CHERNIGOV, (34.0, 56.5), (38.0, 49.0), (29.8, 45.2), km=70))
    st.put("host", start=list(KYIV), at=list(BALKANS[-1]), move="march", via=BALKANS[1:-1])
    conj(st)

    st.step("guard", "Varangians in imperial service", "About 1000", """Norse and Rus' fighters found work as Byzantine bodyguards. The Varangian
        Guard served the emperors from the 10th to the 14th centuries. At first its men came from Kievan Rus'. Later arrivals
        from Scandinavia, mostly Sweden but also Denmark and Norway, kept it almost wholly Norse until the late 11th century.
        Harald Hardrada, later king of Norway, is among its best-known members. The start date here is rounded.""",
            date=when(1000, end=(1050,)), camera={"center": [28.0, 45.0], "zoom": 4.2},
            entities=[ent(*BYZ, role="employer", show=True), ent("Harald Hardrada", "Q203647", role="Varangian guardsman"),
                      ent("Constantinople", "Q16869", role="seat")])
    st.hide("host")
    st.state("guardzone", active=True, area=hull(CPL, (28.0, 42.0), (29.6, 41.6), km=30))
    st.put("guard", start=list(KYIV), at=list(CPL), move="march", via=[(32.5, 48.0), (31.5, 46.4), (29.8, 44.2), (28.1, 42.0), (29.1, 41.2)])
    conj(st)

    st.step("ingvar", "Ingvar's last Caspian voyage", "1041-1043", """The last Scandinavian attempt to reopen the Caspian route was led by Ingvar the
        Far-Travelled in 1041. His men are linked to the Battle of Sasireti in Georgia in 1042, where Varangians took part on the Georgian-Byzantine
        side. The Swedish runestones commemorate the dead of such journeys. In 1043 Yaroslav sent his son Vladimir against Constantinople
        and the Byzantines destroyed the attacking vessels.""",
            date=when(1041, end=(1043,)), camera={"center": [40.0, 44.0], "zoom": 3.6},
            entities=[ent(*RUS, role="home of the expedition", show=True), ent("Georgia", "Q230", role="theatre")])
    st.hide("guard")
    st.state("routeingvar", active=True, line=sea_chain(CASPIAN[:4], TO_BARDA[:-1], [(48.5, 40.3), BARDA], TO_SASIRETI))
    st.state("sasireti", active=True)
    st.put("ingvar", start=list(DERBENT), at=list(SASIRETI), move="sail", via=[(50.5, 40.5), (48.5, 40.3), BARDA, (45.0, 41.0)])
    conj(st)

    features = [
        city("ladoga", LADOGA, "Staraya Ladoga", name="Staraya Ladoga", qid="Q216794", kind="town"),
        city("novgorod", NOVGOROD, "Novgorod", name="Veliky Novgorod", qid="Q2235", kind="city"),
        city("kyiv", KYIV, "Kyiv", name="Kyiv", qid="Q1899", kind="city"),
        city("cpl", CPL, "Constantinople", name="Constantinople", qid="Q16869", kind="city"),
        city("birka", BIRKA, "Birka", name="Birka", kind="market"),
        city("visby", VISBY, "Gotland (Visby)", name="Visby", kind="port"),
        city("gnezdovo", GNEZDOVO, "Gnyozdovo", name="Gnyozdovo", kind="market"),
        city("bulgar", BULGAR, "Bulgar", name="Bulgar", kind="market"),
        city("itil", ITIL, "Itil (approximate)", name="Itil", kind="market"),
        city("baghdad", BAGHDAD, "Baghdad", name="Baghdad", kind="market"),
        city("gorgan", GORGAN, "Gorgan", name="Gorgan", kind="port"),
        city("barda", BARDA, "Barda", name="Barda", kind="town"),
        city("ingelheim", INGELHEIM, "Ingelheim", name="Ingelheim", kind="town"),
        city("amastris", AMASTRIS, "Amastris", name="Amastris", kind="port"),
        site("sasireti", SASIRETI, "Sasireti (approximate)", "Battle of Sasireti", None),
        march("routebaltic", "Baltic and Neva leg", sea_chain(BALTIC, TO_NOV), route_kind="trade"),
        march("routevolga", "Volga route to the Caspian", chain(VOLGA1, VOLGA2) + [], route_kind="trade"),
        march("routednieper", "Dnieper route", chain(DNIEPR1, DNIEPR2, DNIEPR3), route_kind="trade"),
        march("routecpl", "Black Sea to Constantinople", sea_chain(DNIEPR3, BLACKSEA), route_kind="campaign"),
        march("routebarda", "Raid to Barda", sea_chain(CASPIAN[:4], TO_BARDA), route_kind="campaign"),
        march("routebalkans", "Sviatoslav to the Danube", chain(BALKANS), route_kind="campaign"),
        march("routeingvar", "Ingvar's voyage", sea_chain(CASPIAN[:4], TO_BARDA, TO_SASIRETI), route_kind="voyage"),
        region("tributezone", "extent", "Lands paying tribute (approx.)", hull(LADOGA, NOVGOROD, (35.5, 59.0), (29.0, 59.8), (33.5, 57.0), km=40), side="rus"),
        region("tradezone", "influence", "Volga trade reach (approx.)", hull(NOVGOROD, BULGAR, ITIL, (51.0, 40.5), BAGHDAD, km=50), side="rus"),
        region("ruscore", "extent", "Rus' lands (approx.)", hull(NOVGOROD, GNEZDOVO, KYIV, CHERNIGOV, (34.0, 56.5), km=60), side="rus"),
        region("guardzone", "influence", "Constantinople and the Guard", hull(CPL, (28.0, 42.0), (29.6, 41.6), km=30), side="byz"),
    ]
    return st.doc(
        schema=3, slug="varangians", kind="migration",
        entity={"name": "Varangians", "wikidata": "Q48343"},
        title="The Varangians on the Eastern Rivers, c. 800-1050", date_label="c. 800-1050", year=800,
        period={"start": {"year": 800}, "end": {"year": 1050}},
        camera={"center": [32.0, 52.0], "zoom": 3.2},
        intro="""From about the 750s Scandinavian settlers, mostly Swedes, moved east across the Baltic and up the rivers of what is now
        Russia, Belarus and Ukraine. They traded furs, honey, slaves and amber, raided when the chance came, and served as
        mercenaries. Two river systems carried them. The Volga led to the Caspian and the silver of the Abbasid world. The
        Dnieper led to the Black Sea and Constantinople. Over these centuries they helped form the Rus' and the state of Kievan
        Rus', and some became guardsmen of the Byzantine emperors. The story follows the routes step by step, from the first
        settlement at Ladoga to the last Scandinavian attempt to reopen the Caspian road in 1041.""",
        outcome="""The Varangians merged with Slavic society and gave Kievan Rus' its ruling line, while the Volga route faded and the
        Dnieper became the main road to Byzantium.""",
        uncertainty="""All routes are reconstructed and conjectural: the Baltic and Neva leg, the Volga and Caspian lines, the Dnieper
        and Black Sea lines, the Barda, Danube and Sasireti legs. Itil and Sasireti are placed approximately. The trade, tribute and
        Rus' regions are rough hulls. The Primary Chronicle was written in the 12th century, so dates such as 859, 862, 882 and 907 are
        traditional. Whether a Rus' Khaganate existed is disputed. The Varangians and Rus' were not always separate in the
        sources. The Guard step uses a rounded date.""",
        legend=[{"swatch": "#b45309", "label": "Trade route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Raid or campaign route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Area of influence (approx.)", "style": "fill"}],
        sources=[{"title": "Varangians - Wikipedia", "url": "https://en.wikipedia.org/wiki/Varangians", "kind": "web"},
                 {"title": "Volga trade route - Wikipedia", "url": "https://en.wikipedia.org/wiki/Volga_trade_route", "kind": "web"},
                 {"title": "Rus' Khaganate - Wikipedia", "url": "https://en.wikipedia.org/wiki/Rus%27_Khaganate", "kind": "web"}],
        sides=[{"id": "rus", "name": "Varangians and Rus'", "color": "#b45309", "polity": {"name": RUS[0], "wikidata": RUS[1]}},
               {"id": "byz", "name": "Byzantine Empire", "color": "#7c3aed", "polity": {"name": BYZ[0], "wikidata": BYZ[1]}}],
        units=[{"id": "traders", "side": "rus", "kind": "caravan", "label": "Rus' merchants"},
               {"id": "fleet", "side": "rus", "kind": "fleet", "label": "Rus' fleet"},
               {"id": "raiders", "side": "rus", "kind": "fleet", "label": "Caspian raiders"},
               {"id": "host", "side": "rus", "kind": "army", "label": "Sviatoslav's host"},
               {"id": "guard", "side": "byz", "kind": "group", "label": "Varangian Guard"},
               {"id": "ingvar", "side": "rus", "kind": "expedition", "label": "Ingvar's expedition"}],
        features=features,
    )
