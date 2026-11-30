"""The Varangians on the eastern rivers, c. 800-1050 - map story builder (schema 3, migration).
Sources: Wikipedia articles Varangians, Rus' Khaganate and Volga trade route, read through `brief` and `research`.
Anchors: towns from their own P625 / OSM points (brief and places). Reconstructed: every river and sea route, the
trade-area hulls, the Itil (Atil) point and the placement of the Varangian Guard; Sasireti is the OSM village near Kaspi."""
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
SASIRETI = (44.310, 41.923)  # the village near Kaspi (OSM)
SARKEL = (42.273, 47.705)
INGELHEIM = (8.055, 49.975)
AMASTRIS = (32.387, 41.749)
CHERNIGOV = (31.294, 51.494)

# route segments
BALTIC = [BIRKA, (21.5, 59.0), (25.0, 59.8), (29.9, 60.0), (31.0, 60.2), LADOGA]
TO_NOV = [LADOGA, (32.0, 59.2), NOVGOROD]
VOLGA1 = [NOVGOROD, (33.5, 57.6), (35.9, 56.9), (39.9, 57.6), (44.0, 56.3), BULGAR]
VOLGA2 = [BULGAR, (49.6, 53.4), (48.4, 53.1), (46.0, 51.5), (45.4, 50.1), (44.5, 48.7), (46.1, 48.07), (47.25, 47.25), ITIL]
CASPIAN = [ITIL, (49.0, 44.6), DERBENT, (50.5, 40.5), (52.5, 37.8), GORGAN]
DNIEPR1 = [NOVGOROD, (31.17, 57.14), (32.5, 55.6), GNEZDOVO]
DNIEPR2 = [GNEZDOVO, (30.4, 54.5), (30.0, 51.8), KYIV]
DNIEPR3 = [KYIV, (32.5, 49.0), (35.0, 47.85), (33.0, 46.6), (31.5, 46.4)]
BLACKSEA = [(31.5, 46.4), (30.4, 45.4), (29.8, 44.2), (28.2, 43.0), (28.1, 42.0), (29.1, 41.2), CPL]
# 913: Dnieper, Black Sea round Crimea, Kerch Strait, Azov, up the Don past Sarkel, portage to the Volga
TO_AZOV = [(31.5, 46.4), (32.0, 45.0), (33.4, 44.2), (35.0, 44.5), (36.4, 44.9), (36.6, 45.3), (37.0, 45.6),
           (37.5, 46.3), (38.4, 46.95), (39.2, 47.15)]
DON = [(39.2, 47.15), (39.7, 47.23), (40.4, 47.3), (41.1, 47.58), SARKEL, (43.53, 48.69), (44.5, 48.7)]
LOWER_VOLGA = [(44.5, 48.7), (46.1, 48.07), (47.25, 47.25), ITIL]
# 943: across the Caspian to the Kura mouth, then up the Kura
BARDA_SEA = [(50.5, 40.5), (49.8, 39.5), (49.3, 39.35)]
KURA = [(49.3, 39.35), (48.98, 39.6), (48.475, 40.008), (47.71, 40.22), BARDA]
# Ibn Fadlan's embassy: Baghdad, Gurgan, east of the Caspian, the Ural, Bulghar
FADLAN = [BAGHDAD, (48.5, 34.8), (51.4, 35.6), GORGAN, (56.0, 40.0), (55.5, 44.5), (54.5, 47.5), (51.8, 49.5),
          (52.5, 52.5), BULGAR]
# Ingvar (Georgian chronicle): Kiev, the Black Sea, a landing at the Rioni mouth, inland to Sasireti
TO_RIONI = [(31.5, 46.4), (32.0, 45.0), (33.4, 44.2), (37.0, 43.5), (40.5, 42.5), (41.66, 42.17)]
TO_SASIRETI = [(41.66, 42.17), (41.95, 42.21), (42.29, 42.11), (42.66, 42.26), (43.04, 42.11), (43.6, 42.0),
               (44.11, 41.98), SASIRETI]
BALKANS = [KYIV, (30.2, 48.8), (29.62, 47.94), (29.61, 46.84), (28.84, 45.35), (27.8, 43.8)]

RUS = ("Kievan Rus'", "Q1108445")
BYZ = ("Byzantine Empire", "Q12544")
ABB = ("Abbasid Caliphate", "Q12536")
KHAG = ("Rus' Khaganate", "Q1618896")
VAR = ("Varangians", "Q48343")


def build() -> dict:
    st = Story()

    st.step("ladoga", "Norse colonists on the Volkhov", "From about 800", """Scandinavian settlers, mostly from what is now
        Sweden, crossed the Baltic to Lake Ladoga. Norse colonists settled Aldeigja, now Staraya Ladoga, about 10 km up the
        Volkhov from the lake, in the mid-700s or by the early 800s. By one account Eastern Slavs were the dominant part
        of its people by the 760s or 770s. It was the first node on a chain that would link the Baltic
        with the Caspian and Black seas. Norse colonists played an important part in the early ethnogenesis of the Rus'
        people. Some historians posit a Rus' Khaganate in the 800s; others reject it as a historiographical phantom.""",
            date=when(800, end=(850,)), camera={"center": [27.0, 59.0], "zoom": 5.0},
            entities=[ent(*VAR, role="Norse settlers and traders", show=False), ent(*KHAG, role="hypothetical polity"),
                      ent("Staraya Ladoga", "Q216794", role="first node")])
    st.state("routebaltic", active=True, line=chain(BALTIC))
    st.state("ladoga", active=True)
    st.state("birka", active=True)
    st.put("traders", start=list(BIRKA), at=list(LADOGA), move="migrate", via=BALTIC[1:-1])
    conj(st)

    st.step("ingelheim", "Rhos before Louis the Pious", "839", """The Annals of St Bertin record a Byzantine embassy at
        the court of Louis the Pious at Ingelheim in 839. Two of its men called themselves Rhos. They had come from Constantinople
        with envoys of Emperor Theophilus. Questioned about their origins, they said they were Swedes, and the emperor,
        fearing they were spies for their Danish kinsmen, held them. The earliest Byzantine record of the Rus', which may have
        been written before 842, is preserved in the Greek Life of St George of Amastris and tells of a raid that reached
        Paphlagonia.""",
            date=when(839), camera={"center": [18.0, 48.0], "zoom": 3.2},
            entities=[ent(*BYZ, role="sent the embassy", show=True), ent(*VAR, role="the Rhos")])
    st.state("ingelheim", active=True)
    st.state("amastris", active=True)
    st.hide("traders")

    st.step("gotland", "Silver and furs across the Baltic", "9th century", """From the 800s the traders carried furs, honey and
        slaves east, along with amber, walrus ivory and Frankish swords. They took Arabic silver dirhams in return. Hoards of
        Baghdad-minted coins have turned up in Sweden, above all on Gotland, and their varying size shows phases of heavy
        import and some decades with very few coins. Gotland was one of the major centres of Varangian trade. By the end of
        the 800s Novgorod had replaced Ladoga as the most important centre.""",
            date=when(850, end=(899,)), camera={"center": [25.0, 58.8], "zoom": 5.0},
            entities=[ent(*VAR, role="traders"), ent("Veliky Novgorod", "Q2235", role="later hub")])
    st.state("routebaltic", line=chain(BALTIC, TO_NOV))
    st.state("visby", active=True)
    st.state("novgorod", active=True)
    st.put("traders", start=list(LADOGA), at=list(NOVGOROD), move="trade", via=[(32.0, 59.2)])

    st.step("tribute", "Tribute and Rurik at Novgorod", "859-862", """The Primary Chronicle says Varangians took tribute from
        Slavic and Finnic tribes in 859, the year England began to pay Danegeld. In 862 a group called the Rus' under
        Rurik settled at Novgorod; the Hypatian Codex version has Rurik first make Ladoga his seat, then move to
        Novgorod. The chronicle was written in the 12th century. It has been argued that the word Varangian
        does not appear in primary sources until the 11th century, which suggests that Rus' was the broader earlier name for
        Scandinavians in the east.""",
            date=when(859, end=(862,)), camera={"center": [31.0, 58.5], "zoom": 5.4},
            entities=[ent("Rurik", "Q7990", role="leader of the Rus'"), ent(*VAR, role="tribute-takers"),
                      ent("Veliky Novgorod", "Q2235", role="seat")])
    st.state("tributezone", active=True, area=hull(LADOGA, NOVGOROD, (35.5, 59.0), (29.0, 59.8), (33.5, 57.0), km=40))
    st.state("novgorod", state="founded")

    st.step("volga", "Down the Volga to the Caspian", "9th century", """In the 9th century the Rus' operated the Volga trade
        route. Merchants went from Ladoga up the Volkhov to Novgorod and Lake Ilmen, along the Lovat and over a portage to the
        sources of the Volga, then down through the land of the Volga Bulgars to Atil, the Khazar capital on the
        Caspian. From there they crossed the sea to join the caravan routes, and some reached Baghdad itself. Raiding was a
        lesser part of the business here, used mostly to win control of the towns and regions that became trading centres.""",
            date=when(860, end=(899,)), camera={"center": [42.0, 52.0], "zoom": 3.6},
            entities=[ent(*ABB, role="silver-minting market", show=True), ent(*VAR, role="merchants"),
                      ent("Volga trade route", "Q2661187", role="the lane")])
    st.state("routevolga", active=True, line=chain(VOLGA1, VOLGA2, CASPIAN))
    st.state("bulgar", active=True)
    st.state("baghdad", active=True)
    st.state("tradezone", active=True, area=hull(NOVGOROD, BULGAR, ITIL, (51.0, 40.5), BAGHDAD, km=50))
    st.put("traders", start=list(NOVGOROD), at=list(DERBENT), move="trade", via=VOLGA1[1:] + VOLGA2[1:] + CASPIAN[1:3])
    conj(st)

    st.step("constantinople860", "The first strike at Constantinople", "860", """In 860 the Rus' under Askold and Dir launched
        their first attack on Constantinople, from Kiev. Its result is disputed. Afterwards the Rus' regularly sailed their
        monoxyla, dugout boats, down the Dnieper into the Black Sea, and their relations with the Byzantines were mostly
        peaceful trade.""",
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
        and founding what became Kievan Rus'. As the Volga route declined, the Dnieper and Dniester routes, the way from the
        Varangians to the Greeks, overtook it in importance. Gnyozdovo near Smolensk, which grew into a large trade outpost in
        the first decade of the 900s, became a major centre of the trade. The date comes from the chronicle, written long
        after.""",
            date=when(882), camera={"center": [31.0, 54.0], "zoom": 4.4},
            entities=[ent("Oleg the Wise", "Q6131983", role="conqueror of Kiev"), ent(*RUS, role="state formed", show=True),
                      ent("Kyiv", "Q1899", role="capital")])
    st.hide("fleet")
    st.state("gnezdovo", active=True)
    st.state("kyiv", state="captured", by="rus")
    st.state("ruscore", active=True, area=hull(NOVGOROD, GNEZDOVO, KYIV, CHERNIGOV, (34.0, 56.5), km=60))
    st.put("traders", start=list(NOVGOROD), at=list(KYIV), move="trade", via=DNIEPR1[1:] + DNIEPR2[1:-1])

    st.step("raid907", "The fleet of 907", "907", """According to the Primary Chronicle, Oleg led a Rus' fleet against
        Constantinople in 907, landed a large army in Thrace and began to plunder it, and the Byzantines offered peace. The
        authentic text of the treaty that followed, preserved in the chronicle, shows the campaign was real. Raids like this
        forced the Byzantines to rearrange their trading terms with the Rus', though at sea the Rus' were usually defeated,
        above all by Greek fire.""",
            date=when(907), camera={"center": [30.0, 44.5], "zoom": 4.4},
            entities=[ent(*RUS, role="attacker", show=True), ent(*BYZ, role="defender", show=True),
                      ent("Oleg the Wise", "Q6131983", role="led the fleet, by the chronicle"),
                      ent("Rus'–Byzantine War of 907", "Q2707090", role="the campaign")])
    st.hide("traders")
    st.state("routecpl", line=sea_chain(DNIEPR3, BLACKSEA))
    st.put("fleet", start=list(KYIV), at=list(CPL), move="sail", via=DNIEPR3[1:] + BLACKSEA[1:-1])
    conj(st)

    st.step("gorgan913", "The 913 Caspian raid", "913", """In 913 the Rus' mounted their first large-scale expedition on the Caspian.
        Promising the Khazars half their spoils for safe passage, they sailed down the Dnieper into the Black Sea, through the
        Sea of Azov and up the Don past the Khazar city of Sarkel, then crossed by portage to the Volga, which led them to the
        Caspian. They plundered the Gorgan region in what is now Iran and lands further west, taking slaves and goods. On the
        way home they were attacked and beaten in the Volga delta, and according to al-Masudi those who escaped were finished
        off by the Burtas and Volga Bulgars. Smaller raids had come in the late 800s and early 900s.""",
            date=when(913), camera={"center": [43.0, 44.5], "zoom": 3.6},
            entities=[ent("Caspian expeditions of the Rus'", "Q2383436", role="the raids"), ent(*VAR, role="raiders")])
    st.hide("fleet")
    st.state("routevolga", line=chain(VOLGA1, VOLGA2, CASPIAN))
    st.state("route913", active=True)
    st.state("sarkel", active=True)
    st.state("gorgan", active=True)
    st.state("itil", active=True)
    st.put("raiders", start=list(KYIV), at=list(GORGAN), move="sail",
           via=DNIEPR3[1:] + TO_AZOV[1:] + DON[1:] + LOWER_VOLGA[1:] + CASPIAN[1:-1])
    conj(st)
    st.note(offset(GORGAN, north=-90_000), "Gorgan plundered", "event")

    st.step("fadlan", "Ibn Fadlan meets the Rus'", "921-922", """Ahmad ibn Fadlan, secretary to an ambassador of the Abbasid
        caliph to the king of the Volga Bulgars, left Baghdad in 921 and reached the Bulgar capital in 922, travelling by
        Gurgan and the lands east of the Caspian. He saw Rus' traders camped by the river Itil, the Volga, near the Bulgar
        camp. He wrote of tall men, each armed with an axe, a sword and a knife, and left the only known first-person account
        of a Rus' ship-burning funeral. His conversations show that the Rus' and the Muslims were fairly knowledgeable about
        each other's cultures. Who his Rus' were is uncertain, but they are generally taken to be Volga Vikings: traders
        likely of Scandinavian origin, with crews that also included Finns, Slavs and others.""",
            date=when(921, end=(922,)), camera={"center": [48.0, 46.0], "zoom": 3.4},
            entities=[ent("Ahmad ibn Fadlan", "Q200947", role="observer"), ent(*ABB, role="his sender", show=True)])
    st.hide("raiders")
    st.state("route913", active=False)
    st.state("routevolga", line=chain(VOLGA1, VOLGA2, CASPIAN))
    st.state("routefadlan", active=True)
    st.put("traders", start=list(NOVGOROD), at=list(BULGAR), move="trade", via=VOLGA1[1:-1])
    conj(st)

    st.step("barda943", "Barda and the failed 941 campaign", "941-943", """In 941 the rulers of Kiev launched an abortive campaign against
        Constantinople. In 943 the Rus' rowed up the Kura River and took Barda, capital of Arran in modern Azerbaijan. They
        held it for several months, killing many inhabitants and amassing plunder, and only an outbreak of dysentery among
        them forced them to leave with their spoils.""",
            date=when(941, end=(943,)), camera={"center": [40.0, 43.5], "zoom": 3.8},
            entities=[ent(*RUS, role="attacked Constantinople in 941", show=True), ent(*BYZ, role="repelled 941", show=True)])
    st.hide("traders")
    st.state("routefadlan", active=False)
    st.state("routebarda", active=True, line=sea_chain(CASPIAN[:4], BARDA_SEA) + chain(KURA)[1:])
    st.state("barda", active=True, state="captured", by="rus")
    st.put("raiders", start=list(DERBENT), at=list(BARDA), move="sail", via=BARDA_SEA + KURA[1:-1])
    conj(st)

    st.step("sviatoslav", "Sviatoslav breaks the Khazars", "965-971", """Sviatoslav, prince of Kiev, went to war against Khazaria in 965. He
        destroyed the Khazar city of Sarkel and later the capital, Atil, ending Khazar power and giving the Rus' control of
        the north-south trade routes. From 968 to 971 he invaded the Balkans.""",
            date=when(965, end=(971,)), camera={"center": [37.0, 46.0], "zoom": 4.0},
            entities=[ent(*RUS, role="expanding state", show=True), ent(*BYZ, role="opponent in the Balkans", show=True)])
    st.hide("raiders")
    st.state("routebalkans", active=True, line=chain(BALKANS))
    st.state("sarkel", active=True, state="destroyed")
    st.state("itil", active=True, state="destroyed")
    st.put("host", start=list(KYIV), at=list(BALKANS[-1]), move="march", via=BALKANS[1:-1])
    conj(st)

    st.step("guard", "Varangians in imperial service", "Early 11th century", """Norse and Rus' fighters found work as Byzantine bodyguards. The Varangian
        Guard served the emperors from the 10th to the 14th centuries. At first its men came from Kievan Rus'. Later arrivals
        from Scandinavia, mostly Sweden but also Denmark and Norway, kept it almost wholly Norse until the late 11th century.
        Harald Hardrada, later king of Norway, reached Constantinople around 1034 and rose to command the Guard before
        leaving in 1042.""",
            date=when(1000, end=(1050,)), camera={"center": [28.0, 45.0], "zoom": 4.2},
            entities=[ent(*BYZ, role="employer", show=True), ent("Harald Hardrada", "Q203647", role="Varangian guardsman"),
                      ent("Constantinople", "Q16869", role="seat")])
    st.hide("host")
    st.state("guardzone", active=True, area=hull(CPL, (28.0, 42.0), (29.6, 41.6), km=30))
    st.put("guard", start=list(KYIV), at=list(CPL), move="sail", via=[(32.5, 48.0), (31.5, 46.4), (29.8, 44.2), (28.1, 42.0), (29.1, 41.2)])
    conj(st)

    st.step("ingvar", "Ingvar and the Battle of Sasireti", "1041-1043", """The last Scandinavian attempt to reopen the route to
        the Caspian was led by Ingvar the Far-Travelled, who set out from Sweden around 1041. In the spring of 1042 a Varangian
        detachment, probably part of his expedition, fought for King Bagrat IV of Georgia at Sasireti, near Kaspi, against
        the rebel Liparit IV and his Byzantine auxiliaries. An old Georgian chronicle says the Varangians had landed at
        Bashi, by the mouth of the Rioni. The royal army was defeated. Ingvar and many of his men were
        captured and later released, but many, Ingvar among them, died of disease beyond Kutaisi. At least twenty-six
        runestones commemorate Swedish warriors who went with Ingvar, and not one mentions a survivor. In 1043 Yaroslav sent
        his son Vladimir against Constantinople, and the Byzantines destroyed the attacking vessels.""",
            date=when(1041, end=(1043,)), camera={"center": [37.0, 45.0], "zoom": 3.6},
            entities=[ent("Ingvar the Far-Travelled", "Q1058153", role="led the expedition"),
                      ent("Battle of Sasireti", "Q2637246", role="royal defeat, 1042"),
                      ent("Kingdom of Georgia", "Q154667", role="Bagrat IV's kingdom, served by the Varangians"),
                      ent(*RUS, role="attacked Constantinople in 1043", show=True)])
    st.hide("guard")
    st.state("routeingvar", active=True, line=sea_chain(DNIEPR3, TO_RIONI) + chain(TO_SASIRETI)[1:])
    st.state("sasireti", active=True)
    st.put("ingvar", start=list(KYIV), at=list(SASIRETI), move="sail", via=DNIEPR3[1:] + TO_RIONI[1:] + TO_SASIRETI[1:-1])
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
        city("itil", ITIL, "Atil (approximate)", name="Atil", kind="market"),
        city("baghdad", BAGHDAD, "Baghdad", name="Baghdad", kind="market"),
        city("gorgan", GORGAN, "Gorgan", name="Gorgan", kind="port"),
        city("barda", BARDA, "Barda", name="Barda", qid="Q842869", kind="town"),
        city("sarkel", SARKEL, "Sarkel", name="Sarkel", qid="Q1068190", kind="town"),
        city("ingelheim", INGELHEIM, "Ingelheim", name="Ingelheim", kind="town"),
        city("amastris", AMASTRIS, "Amastris", name="Amastris", kind="port"),
        site("sasireti", SASIRETI, "Sasireti", "Battle of Sasireti", None),
        march("routebaltic", "Baltic and Neva leg", sea_chain(BALTIC, TO_NOV), route_kind="trade"),
        march("routevolga", "Volga route to the Caspian", chain(VOLGA1, VOLGA2) + [], route_kind="trade"),
        march("routednieper", "Dnieper route", chain(DNIEPR1, DNIEPR2, DNIEPR3), route_kind="trade"),
        march("routecpl", "Black Sea to Constantinople", sea_chain(DNIEPR3, BLACKSEA), route_kind="campaign"),
        march("route913", "The 913 raid by the Don", sea_chain(DNIEPR3, TO_AZOV) + chain(DON, LOWER_VOLGA)[1:]
              + sea_chain(CASPIAN)[1:],
              route_kind="campaign"),
        march("routefadlan", "Ibn Fadlan's road (approx.)", chain(FADLAN), route_kind="voyage"),
        march("routebarda", "Raid up the Kura to Barda", sea_chain(CASPIAN[:4], BARDA_SEA) + chain(KURA)[1:],
              route_kind="campaign"),
        march("routebalkans", "Sviatoslav to the Danube", chain(BALKANS), route_kind="campaign"),
        march("routeingvar", "Ingvar's voyage by the Black Sea", sea_chain(DNIEPR3, TO_RIONI) + chain(TO_SASIRETI)[1:],
              route_kind="voyage"),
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
        intro="""From the 8th and 9th centuries Scandinavian settlers, mostly from what is now Sweden, moved east across the Baltic
        and up the rivers of what is now Russia, Belarus and Ukraine. They traded furs, honey, slaves and amber, turned to
        piracy, and served as mercenaries. Two river systems carried them. The Volga led to the Caspian and the silver of the Abbasid world. The
        Dnieper led to the Black Sea and Constantinople. Over these centuries they helped form the Rus' and the state of Kievan
        Rus', and some became guardsmen of the Byzantine emperors. The story follows the routes step by step, from the first
        settlement at Ladoga to the last Scandinavian attempt to reopen the Caspian road in 1041.""",
        outcome="""The Varangians merged with Slavic society and gave Kievan Rus' its ruling line, while the Volga route faded and the
        Dnieper became the main road to Byzantium.""",
        uncertainty="""All routes are reconstructed; Birka stands for the settlers' Swedish homeland, and Atil
        is placed approximately. The regions are approximate. Ladoga's founding is dated to the 750s,
        753 by dendrochronology, and elsewhere to the early 9th century. The Primary Chronicle was written in the 12th
        century, so dates such as 859, 862, 882 and 907 are traditional; Zuckerman links Rurik's arrival to a recovery from
        about 900. The Volga route's decline is put by the end of the 9th century, with no coin hoards from the 880s and
        890s, or by the 11th, as Abbasid silver output fell. Whether a Rus' Khaganate existed is disputed. The 907
        expedition is called relatively successful in one account; Greek sources are silent on it, some date it to 904, and
        Vladimir Shikanov holds that the Rus' were defeated. The 913 fleet is put at 500 ships, with no authority named. The
        913 raiders' attackers are named as Khazar Muslims, Khazars, or Muslims and some Christians with the Khazar ruler's
        apparent acquiescence. The Khazar state is said to have fallen in 965; another account has
        Sarkel destroyed around 965 and Atil probably in 968 or 969. Ingvar's saga sends him down the Volga in
        1041; another account has his expedition stay in Kiev and reach Georgia by the Black Sea in 1042. The Sasireti line follows that
        version and the Georgian chronicle.""",
        legend=[{"swatch": "#b45309", "label": "Trade route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Raid or campaign route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Area of influence (approx.)", "style": "fill"}],
        sources=[{"title": "Varangians - Wikipedia", "url": "https://en.wikipedia.org/wiki/Varangians", "kind": "web"},
                 {"title": "Volga trade route - Wikipedia", "url": "https://en.wikipedia.org/wiki/Volga_trade_route", "kind": "web"},
                 {"title": "Rus' Khaganate - Wikipedia", "url": "https://en.wikipedia.org/wiki/Rus%27_Khaganate", "kind": "web"},
                 {"title": "Caspian expeditions of the Rus' - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Caspian_expeditions_of_the_Rus%27", "kind": "web"},
                 {"title": "Rus'–Byzantine War (907) - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Rus%27%E2%80%93Byzantine_War_(907)", "kind": "web"},
                 {"title": "Ahmad ibn Fadlan - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ahmad_ibn_Fadlan", "kind": "web"},
                 {"title": "Harald Hardrada - Wikipedia", "url": "https://en.wikipedia.org/wiki/Harald_Hardrada", "kind": "web"},
                 {"title": "Ingvar the Far-Travelled - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Ingvar_the_Far-Travelled", "kind": "web"},
                 {"title": "Battle of Sasireti - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Sasireti", "kind": "web"},
                 {"title": "Staraya Ladoga - Wikipedia", "url": "https://en.wikipedia.org/wiki/Staraya_Ladoga", "kind": "web"}],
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
