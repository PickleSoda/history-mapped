"""The First Crusade, 1095–1099 — map story builder (schema 3, campaign).

Anchors: towns and battle sites from each article's Wikidata P625 read through
`research` (Constantinople, Nicaea, Dorylaeum, Antioch, Edessa/Urfa, Jerusalem,
Ascalon, Civetot, Cilician Gates and the coastal cities). Facts from the
Wikipedia article "First Crusade" (sections on Clermont, the People's Crusade,
the road to Constantinople, Nicaea, Dorylaeum, the Armenian interlude, Antioch,
the march to Jerusalem, the siege of Jerusalem, the kingdom and Ascalon).
Every marching line, every sea leg and every shaded crusader state is a
reconstruction (`conjectural`): the sources name stops, not roads. The start
points of Godfrey's and Bohemond's armies are likewise conjectural.
"""

from pipeline.map_stories.geo import hull_region, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
# Layer of the Cross and Crescent chronicle (its first six entries tell this crusade).
CHRONICLE = "cross-and-crescent"
CHRONICLE_ENTRIES = {"clermont": 0, "peoples-crusade": 2, "antioch-siege": 3, "jerusalem": 4, "ascalon": 5}

CLERMONT = (3.08694, 45.77972)         # Clermont-Ferrand P625
TOULOUSE = (1.44333, 43.60444)
GENOA = (8.93389, 44.40722)
PIACENZA = (9.7, 45.05)
AQUILEIA = (13.36667, 45.76667)
SPLIT = (16.44, 43.51)
DUBROVNIK = (18.09, 42.65)             # conjectural waypoint on the Dalmatian road
SHKODER = (19.51214, 42.06813)
DURRES = (19.44583, 41.31333)
THESSALONIKI = (22.93556, 40.64028)
TARANTO = (17.24306, 40.47111)
BRINDISI = (17.94583, 40.63833)
COLOGNE = (6.95778, 50.94222)
MAINZ = (8.27361, 49.99944)
REGENSBURG = (12.08333, 49.01667)
VIENNA = (16.3725, 48.20833)
ESZTERGOM = (18.74028, 47.78556)
BELGRADE = (20.45694, 44.81778)
NIS = (21.89611, 43.31917)
SOFIA = (23.32173, 42.69789)
PLOVDIV = (24.74145, 42.14209)
EDIRNE = (26.57361, 41.67304)
CONSTANTINOPLE = (28.97602, 41.01224)
HELENOPOLIS = (29.5, 40.72)            # Hersek, on the gulf's south shore
CIVETOT = (29.15611, 40.43167)         # Battle of Civetot P625
NICAEA = (29.7195, 40.429)
DORYLAEUM = (30.5206, 39.7767)         # Battle of Dorylaeum P625
KONYA = (32.49214, 37.87277)
HERACLEA = (34.05167, 37.50583)
CILICIAN_GATES = (34.78611, 37.28528)
TARSUS = (34.9, 36.91667)
MAMISTRA = (35.61948, 36.95778)
MARASH = (36.94528, 37.5875)
TELL_BASHIR = (37.54694, 36.87667)     # Turbessel (Gündoğan) P625, approximate
SARUJ = (38.42444, 36.975)
EDESSA = (38.79167, 37.15833)
MOSUL = (43.12917, 36.34167)
ANTIOCH = (36.16139, 36.20222)         # Siege of Antioch P625
ISKENDERUN = (36.17333, 36.58722)
LATAKIA = (35.77806, 35.52)
MAARRA = (36.66833, 35.64333)
ARQA = (36.04, 34.52972)
TRIPOLI = (35.83444, 34.43667)
BEIRUT = (35.51306, 33.88694)
SIDON = (35.37583, 33.56056)
TYRE = (35.2, 33.26667)
ACRE = (35.08389, 32.92611)
JAFFA = (34.75306, 32.05222)
RAMLA = (34.8625, 31.9275)
BETHLEHEM = (35.20611, 31.70444)
JERUSALEM = (35.2167, 31.7833)         # Siege of Jerusalem P625
ASCALON = (34.55806, 31.67056)         # Battle of Ascalon P625

# ── marching lines: waypoints in order ──────────────────────────────────────
DANUBE = [ESZTERGOM, (19.04, 47.5), (18.95, 46.6), (19.1, 45.9), (19.6, 45.2), (20.3, 45.0), BELGRADE]
THRACE = [NIS, SOFIA, PLOVDIV, EDIRNE, (27.5, 41.15), CONSTANTINOPLE]
PETER = [COLOGNE, MAINZ, REGENSBURG, VIENNA] + DANUBE + THRACE[:-1] + [CONSTANTINOPLE]
PETER_ASIA = [CONSTANTINOPLE, (29.2, 40.93), (29.43, 40.8), HELENOPOLIS, (29.3, 40.55), CIVETOT]
GODFREY = [(5.1, 49.8), MAINZ, REGENSBURG, VIENNA] + DANUBE + THRACE
RAYMOND = [TOULOUSE, (5.4, 43.4), (7.5, 43.7), GENOA, PIACENZA, AQUILEIA, (14.3, 45.2), SPLIT, (17.6, 42.92), DUBROVNIK,
           (19.1, 42.1), SHKODER, DURRES, (20.08, 41.11), (20.8, 41.12), (21.34, 41.03), THESSALONIKI,
           (24.4, 40.94), (25.87, 40.85), (27.5, 40.98), CONSTANTINOPLE]
BOHEMOND = [TARANTO, BRINDISI, (18.8, 40.95), DURRES, (20.08, 41.11), (20.8, 41.12), (21.34, 41.03), THESSALONIKI,
            (24.4, 40.94), (25.87, 40.85), (27.5, 40.98), CONSTANTINOPLE]
NICAEA_ROAD = [CONSTANTINOPLE, (29.2, 40.93), (29.43, 40.82), (29.92, 40.78), (29.85, 40.58), NICAEA]
ANATOLIA = [NICAEA, (30.05, 40.2), (30.3, 39.95), DORYLAEUM, (31.4, 38.36), KONYA, HERACLEA]
TO_MARASH = [HERACLEA, (35.0, 37.85), (36.0, 37.85), MARASH]   # road unnamed in the sources; schematic
TO_ANTIOCH = [MARASH, (36.55, 37.1), (36.4, 36.7), (36.3, 36.4), ANTIOCH]
BALDWIN = [HERACLEA, CILICIAN_GATES, TARSUS, MAMISTRA, MARASH, TELL_BASHIR, EDESSA]
TANCRED = [CILICIAN_GATES, TARSUS, MAMISTRA]
KERBOGHA = [MOSUL, (41.0, 36.75), (39.9, 37.05), EDESSA, (37.9, 36.9), (37.16, 36.55), (36.6, 36.4), ANTIOCH]
RAYMOND_1099 = [ANTIOCH, MAARRA, (36.5, 35.0), ARQA, TRIPOLI, BEIRUT, SIDON, TYRE, ACRE, (34.9, 32.5), JAFFA, RAMLA]
GODFREY_1099 = [ANTIOCH, LATAKIA, (35.9, 34.85), ARQA]
TO_JERUSALEM = [RAMLA, (35.05, 31.85), JERUSALEM]
TO_ASCALON = [JERUSALEM, (35.05, 31.85), RAMLA, ASCALON]   # they met Tancred and Eustace near Ramla


def _line(*segments: list) -> list:
    """Join waypoint segments (each starting where the last ended) into one route line."""
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts)


def _hull(*pts, km: float = 30) -> list:
    return hull_region(list(pts), km, max_points=32)


EDESSA_COUNTY = _hull(EDESSA, SARUJ, TELL_BASHIR, km=22)
ANTIOCH_PRINCIPALITY = _hull(ANTIOCH, ISKENDERUN, km=25)
JERUSALEM_KINGDOM = _hull(JERUSALEM, JAFFA, RAMLA, BETHLEHEM, km=18)

BYZANTINES = ("Byzantine Empire", "Q12544")
RUM = ("Sultanate of Rum", "Q975405")
SELJUKS = ("Seljuk Empire", "Q3708094")
FATIMIDS = ("Fatimid Caliphate", "Q160307")
HUNGARY = ("Kingdom of Hungary", "Q171150")


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    # 1 ── Clermont
    st.step("clermont", "Urban II preaches at Clermont", "November 1095 – spring 1096", """
        The Byzantine emperor Alexios, pressed by the Seljuk Turks, sent envoys to the pope at Piacenza in
        March 1095 and asked for soldiers. Urban II turned to his native France, and on 27 November, at the end
        of a ten-day council at Clermont, he called a crowd of nobles and clergy to an armed pilgrimage to
        Jerusalem, with forgiveness of sins for those who died on the way. No account of the speech was written
        down before Jerusalem fell, so what he said is partly later reconstruction. Urban had already won over
        Adhemar of Le Puy, who took the cross first, and Raymond of Toulouse; through the winter preachers
        carried the call over France, Germany and Italy. The departure was set for 15 August 1096.""",
        date=when(1095, 11, 27, end=(1096, 3)), camera={"center": [5.0, 45.5], "zoom": 5.0},
        entities=[ent("Council of Clermont", "Q49964", role="27 November 1095"), ent("Pope Urban II", "Q30578", role="preached the crusade"),
                  ent("Adhemar of Le Puy", "Q49967", role="first to take the cross"),
                  ent("Raymond IV, Count of Toulouse", "Q299612", role="an early backer"),
                  ent("Alexios I Komnenos", "Q41600", role="asked the West for help")]
        + [ent(*BYZANTINES, show=True), ent(*SELJUKS, show=True)])
    st.state("clermont", active=True)
    st.state("constantinople", active=True)
    st.note(offset(CLERMONT, east=70_000, north=55_000), "27 Nov 1095: the call to crusade", "event")

    # 2 ── People's Crusade
    st.step("peoples-crusade", "Peter the Hermit's host", "April – October 1096", """
        Months before the princes were ready, bands of peasants and petty nobles, with many knights among them,
        set out under Peter the Hermit and his lieutenant Walter Sans Avoir. They had little discipline: they plundered around Belgrade
        and clashed with the Hungarians, and Byzantine troops had to restrain them at Niš. In the Rhineland in
        May, crusaders under Emicho of Flonheim and others attacked the Jews of Speyer and Worms and destroyed
        the Jewish community of Mainz; thousands of Jews were killed or driven to suicide in these massacres.
        Peter reached Constantinople in August and Alexios ferried the unruly crowd across the Bosporus a week
        later. In Asia Minor the host split and plundered, and on 21 October Turkish archers destroyed it at
        Civetot. Walter was killed; Peter, who was in Constantinople, lived to join the later armies.""",
        date=when(1096, 4, end=(1096, 10, 21)), camera={"center": [20.5, 44.8], "zoom": 4.6},
        entities=[ent("People's Crusade", "Q51650", role="April–October 1096"), ent("Peter the Hermit", "Q311845", role="led the host"),
                  ent("Battle of Civetot", "Q978823", role="host destroyed, 21 October 1096"),
                  ent("Alexios I Komnenos", "Q41600", role="ferried them across")]
        + [ent(*HUNGARY, show=True), ent(*BYZANTINES, show=True), ent(*RUM, show=True)])
    st.state("peters-route", active=True, line=_line(PETER, PETER_ASIA))
    st.state("civetot", active=True, state="contested")
    st.state("belgrade", active=True)
    st.put("peter", start=offset(COLOGNE, east=-8_000, north=-5_000), move="march", via=PETER[1:] + PETER_ASIA[1:-1],
           at=offset(CIVETOT, east=4_000, north=-3_000), state="routed",
           mlabel="by Hungary and Niš to Constantinople; over the Bosporus to Civetot")
    conj()
    st.note(offset(MAINZ, east=-60_000, north=-50_000), "May 1096: massacres of Jews at Speyer, Worms, Mainz", "event")

    # 3 ── The princes' roads
    st.step("princes-road", "Four armies to Constantinople", "August 1096 – April 1097", """
        The main armies left around the appointed time and took different roads. Godfrey of Bouillon crossed
        Hungary once his brother Baldwin was given as hostage for his men's conduct. Raymond of Toulouse led the
        Provençals down the Dalmatian coast, through a hostile country and the realm of Duklja, to Durrës and
        east. Bohemond and Tancred took their Normans by sea to Durrës and on by land. Hugh of Vermandois came
        first, then Godfrey, Raymond and Bohemond; the armies gathered outside the walls between November 1096
        and April 1097.
        Alexios wanted them over the Bosporus fast, and asked each leader for an oath of fealty and a promise
        to return reconquered land. Godfrey swore first. Raymond only promised to do the empire no harm.""",
        date=when(1096, 8, end=(1097, 4)), camera={"center": [16.0, 43.8], "zoom": 4.4},
        entities=[ent("Godfrey of Bouillon", "Q76721", role="through Hungary and the Balkans"),
                  ent("Raymond IV, Count of Toulouse", "Q299612", role="by Dalmatia; sworn no harm only"),
                  ent("Bohemond I of Antioch", "Q220806", role="by sea to Durrës"), ent("Tancred, Prince of Galilee", "Q51720", role="Bohemond's nephew"),
                  ent("Hugh I, Count of Vermandois", "Q328755", role="first to arrive"), ent("Robert Curthose", "Q220994", role="Duke of Normandy"),
                  ent("Robert II", "Q333306", role="Count of Flanders"), ent("Stephen of Blois", "Q316006", role="Count of Blois"),
                  ent("Durrës", "Q83285", role="Durrës, reached by two armies"), ent("Alexios I Komnenos", "Q41600", role="took their oaths")]
        + [ent(*HUNGARY, show=True), ent(*BYZANTINES, show=True)])
    st.state("godfrey-route", active=True, line=_line(GODFREY))
    st.state("raymond-route", active=True, line=_line(RAYMOND))
    st.state("bohemond-route", active=True, line=_line(BOHEMOND))
    st.hide("peter")
    st.put("godfrey", start=(5.1, 49.8), move="march", via=GODFREY[1:-1], at=offset(CONSTANTINOPLE, east=-28_000, north=6_000),
           mlabel="Hungary and the Balkans")
    conj()
    st.put("raymond", start=offset(TOULOUSE, east=-6_000, north=4_000), move="march", via=RAYMOND[1:-1],
           at=offset(CONSTANTINOPLE, east=-18_000, north=14_000), mlabel="Dalmatia and Durrës")
    conj()
    st.put("bohemond", start=offset(TARANTO, east=-5_000, north=3_000), move="march", via=BOHEMOND[1:-1],
           at=offset(CONSTANTINOPLE, east=-9_000, north=19_000), mlabel="by sea to Durrës")
    conj()

    # 4 ── Nicaea
    st.step("nicaea", "Nicaea", "14 May – June 1097", """
        In the first half of 1097 the crusaders crossed into Asia, and Alexios sent two generals, Manuel
        Boutoumites and Tatikios, with them. Their first target was Nicaea, capital of the Seljuk Sultanate of
        Rum, where Kilij Arslan had left his treasury and family while he fought the Danishmends in central
        Anatolia. The siege began on 14 May. Arslan hurried back and attacked the besiegers but was driven off,
        with heavy losses on both sides. The crusaders could not close Lake Iznik, which fed the city, until
        Alexios had boats hauled overland on logs; the garrison then surrendered to the Byzantines on 18 or 19
        June, and the crusaders were paid, not allowed to loot. It is remembered as a rare case of Greek and
        Frankish cooperation.""",
        date=when(1097, 5, 14, end=(1097, 6, 19)), camera={"center": [30.2, 40.4], "zoom": 6.4},
        entities=[ent("Siege of Nicaea", "Q642117", role="14 May – June 1097"), ent("Kilij Arslan I", "Q345544", role="sultan of Rum"),
                  ent("Alexios I Komnenos", "Q41600", role="took the city"), ent("Nicaea", "Q739037", role="Seljuk capital")]
        + [ent(*BYZANTINES, show=True), ent(*RUM, show=True)])
    st.state("nicaea", active=True, state="contested")
    st.state("civetot", state=None)
    st.state("peters-route", active=False)
    st.state("godfrey-route", active=False)
    st.state("raymond-route", active=False)
    st.state("bohemond-route", active=False)
    st.state("crusader-road-1097", active=True, line=_line(NICAEA_ROAD))
    for uid in ("godfrey", "raymond", "bohemond"):
        st.hide(uid)
    st.put("host", start=offset(CONSTANTINOPLE, east=-18_000, north=12_000), move="march", via=NICAEA_ROAD[1:-1],
           at=offset(NICAEA, east=-9_000, north=4_000), mlabel="crossing in spring 1097")
    conj()
    st.put("kilij", at=offset(NICAEA, east=20_000, north=-5_000), mlabel="back from central Anatolia")

    # 5 ── Dorylaeum and the crossing
    st.step("dorylaeum", "Dorylaeum and the Anatolian plateau", "1 July – September 1097", """
        Late in June the crusaders marched on in two columns, a Norman one ahead and a French one behind. On 1
        July Kilij Arslan, with a larger army than before, caught the Normans at Dorylaeum and surrounded them
        with horse archers; they drew into a tight defensive mass around their baggage and camp followers and
        sent for help. When the French came up, Godfrey broke through and the legate Adhemar swung round to
        the rear, and the Turks fled. The march across the plateau was then unopposed but wretched: Arslan had
        burned the country, it was midsummer, food and water were short, and many men and horses died. Around
        mid-August the army was at Heraclea.""",
        date=when(1097, 7, 1, end=(1097, 9)), camera={"center": [32.5, 39.0], "zoom": 5.4},
        entities=[ent("Battle of Dorylaeum", "Q12428", role="1 July 1097"), ent("Kilij Arslan I", "Q345544", role="beaten at Dorylaeum"),
                  ent("Adhemar of Le Puy", "Q49967", role="outflanked the Turks"), ent("Godfrey of Bouillon", "Q76721", role="broke the Turkish line")]
        + [ent(*BYZANTINES, show=True), ent(*RUM, show=True)])
    st.state("nicaea", state="captured", held_by="byzantines", label="Nicaea (to the Empire, June 1097)")
    st.state("crusader-road-1097", line=_line(NICAEA_ROAD, ANATOLIA))
    st.state("dorylaeum", active=True, state="contested")
    st.put("host", move="march", via=ANATOLIA[1:-1], at=offset(HERACLEA, east=-10_000, north=3_000),
           mlabel="Dorylaeum to Heraclea")
    conj()
    st.put("kilij", move="march", via=[(30.1, 40.1)], at=offset(DORYLAEUM, east=12_000, north=6_000), state="routed")
    conj()

    # 6 ── Baldwin and Tancred, Edessa
    st.step("edessa", "Baldwin takes Edessa", "15 September 1097 – 10 March 1098", """
        From Heraclea Baldwin of Boulogne and Tancred led separate contingents through the Cilician Gates into
        Cilicia, towards the Armenian lands. Baldwin wanted a lordship of his own and could count on local
        Armenians. Tancred reached Tarsus first, but its garrison gave Baldwin two towers and
        Tancred, outnumbered, let the town go; he then seized Mamistra, where their men skirmished. Baldwin rejoined the army at Marash, left it again on 17
        October, and with Armenian help took the fortresses of Ravendel and Turbessel. Early in 1098 Thoros of
        Edessa asked for help against the Turks and adopted him as son and co-regent. When rioters murdered
        Thoros on 9 March, Baldwin did nothing; the next day he was acclaimed count of Edessa, the first
        crusader state. Its lands on the Euphrates then fed the army at Antioch, and its fortresses hindered
        the Seljuks.""",
        date=when(1097, 9, 15, end=(1098, 3, 10)), camera={"center": [36.8, 37.2], "zoom": 6.0},
        entities=[ent("Baldwin I of Jerusalem", "Q51717", role="took Edessa, March 1098"), ent("Tancred, Prince of Galilee", "Q51720", role="took Mamistra"),
                  ent("County of Edessa", "Q232806", role="first crusader state"), ent("Edessa", "Q1190403", role="Baldwin's from March 1098"),
                  ent("Tarsus", "Q134287", role="Tancred's first, then Baldwin's"),
                  ent("Cilician Gates", "Q128884", role="pass into Cilicia")]
        + [ent(*RUM, show=True), ent(*SELJUKS, show=True), ent(*BYZANTINES, show=True)])
    st.state("dorylaeum", state=None)
    st.state("tarsus", active=True, state="captured", held_by="crusaders", label="Tarsus (garrisoned for Baldwin)")
    st.state("edessa", active=True, state="contested")
    st.state("baldwin-route", active=True, line=_line(BALDWIN))
    st.state("crusader-road-1097", line=_line(NICAEA_ROAD, ANATOLIA, TO_MARASH))
    st.hide("kilij")
    st.put("host", move="march", via=TO_MARASH[1:-1], at=offset(MARASH, east=-6_000, north=-4_000), mlabel="to Marash")
    conj()
    st.put("baldwin", start=offset(HERACLEA, east=10_000, north=-4_000), move="march", via=BALDWIN[1:-1],
           at=offset(EDESSA, east=-6_000, north=-4_000), mlabel="Tarsus, Marash, Turbessel, Edessa")
    conj()
    st.put("tancred", start=offset(HERACLEA, east=-6_000, north=6_000), move="march", via=[CILICIAN_GATES, TARSUS],
           at=offset(MAMISTRA, east=-4_000, north=3_000), mlabel="Tarsus, Mamistra")
    conj()
    st.state("edessa-county", active=True)
    st.state("edessa", state="captured", held_by="crusaders", label="Edessa (Baldwin, March 1098)")
    st.note(offset(MARASH, east=-65_000, north=40_000), "Oct 1097: Baldwin leaves the army", "event")

    # 7 ── Siege of Antioch
    st.step("antioch-siege", "The siege of Antioch", "20 October 1097 – 2 June 1098", """
        The main army came down to Antioch, a city so large and strong that the crusaders had too few men to
        surround it, so it kept part of its supplies. The siege began on 20 October 1097 and dragged through
        the winter. By January hundreds, perhaps thousands, were dying of hunger, and men began to desert;
        Stephen of Blois left on 2 June, just before the city fell. Food reached the camp from Cilicia and
        Edessa and through the ports of Latakia and St Symeon, and in March an English squadron arrived with
        supplies. Separate relief armies from Damascus and Aleppo came in December and February and were
        beaten off; combined, they would probably have won. Bohemond meanwhile bargained with an Armenian
        officer on the walls.""",
        date=when(1097, 10, 20, end=(1098, 6, 2)), camera={"center": [37.0, 36.8], "zoom": 6.4},
        entities=[ent("Siege of Antioch", "Q741098", role="October 1097 – June 1098"), ent("Antioch", "Q200441", role="besieged"),
                  ent("Yaghi-Siyan", "Q943749", role="Seljuk governor of Antioch"), ent("Adhemar of Le Puy", "Q49967", role="papal legate"),
                  ent("Bohemond I of Antioch", "Q220806", role="arranged the betrayal"), ent("Stephen of Blois", "Q316006", role="deserted on 2 June 1098"),
                  ent("Latakia", "Q200030", role="port that eased supply")]
        + [ent(*SELJUKS, show=True), ent(*BYZANTINES, show=True)])
    st.state("antioch", active=True, state="contested")
    st.state("crusader-road-1097", line=_line(NICAEA_ROAD, ANATOLIA, TO_MARASH, TO_ANTIOCH))
    st.hide("tancred")
    st.put("host", start=offset(MARASH, east=-6_000, north=-4_000), move="march", via=TO_ANTIOCH[1:-1],
           at=offset(ANTIOCH, east=-8_000, north=10_000), state="engaged", mlabel="siege lines from 20 October")
    conj()
    st.note(offset(ANTIOCH, east=-60_000, north=-45_000), "Winter 1097–98: famine and desertions", "event")

    # 8 ── Kerbogha and the battle
    st.step("kerbogha", "Kerbogha and the sortie", "2 – 28 June 1098", """
        Kerbogha of Mosul raised an army from southern Syria, northern Iraq and Anatolia, but lost three weeks
        trying to win back Baldwin's towns, a delay that proved decisive. On the night of 2–3 June the Armenian
        Firouz let Bohemond and a small party into Antioch and a gate was opened; in the sack the crusaders
        killed most of the Muslim inhabitants and many Greek, Syrian and Armenian Christians in the confusion.
        On 4 June Kerbogha's vanguard arrived and shut them in. The fleeing Stephen of Blois told Alexios that
        all was lost, and the emperor turned back. Kerbogha's assaults on the walls failed, and the
        visionary Peter Bartholomew claimed to have found the Holy Lance. On 28 June the Franks marched out to
        give battle; Kerbogha's army attacked in disorder, Duqaq and other allies deserted him, and it broke
        and fled.""",
        date=when(1098, 6, 2, end=(1098, 6, 28)), camera={"center": [39.0, 36.8], "zoom": 5.6},
        entities=[ent("Kerbogha", "Q365543", role="atabeg of Mosul"), ent("Bohemond I of Antioch", "Q220806", role="took the city with Firouz"),
                  ent("Alexios I Komnenos", "Q41600", role="turned back at Philomelium"), ent("Antioch", "Q200441", role="taken June 1098")]
        + [ent(*SELJUKS, show=True), ent(*BYZANTINES, show=True)])
    st.state("antioch", state="captured", held_by="crusaders", label="Antioch (taken June 1098)")
    st.state("kerbogha-route", active=True, line=_line(KERBOGHA))
    st.put("host", at=offset(ANTIOCH, east=-1_500, north=1_000), state="engaged", mlabel="besieged inside Antioch")
    st.put("kerbogha", start=offset(MOSUL, east=0, north=3_000), move="march", via=KERBOGHA[1:-1],
           at=offset(ANTIOCH, east=14_000, north=8_000), state="routed", mlabel="three weeks lost on the way")
    conj()
    st.note(offset(ANTIOCH, east=-40_000, north=30_000), "28 June: Kerbogha's army breaks", "clash")

    # 9 ── Aftermath at Antioch
    st.step("dispute", "A winter of quarrels", "July 1098 – January 1099", """
        The crusade now stalled for the rest of the year. Plague killed many, including the legate Adhemar on
        1 August, and horses and food ran short. Bohemond claimed Antioch for himself, arguing that Alexios had
        abandoned the army and so released the leaders from their oaths; Raymond of Toulouse refused to
        agree. In December, after the siege of Ma'arrat al-Numan, some historians describe the first cannibalism
        among the crusaders, though no contemporary Muslim chronicle records it. The rank and file grew restless and threatened
        to go on without their quarrelling lords. At the start of 1099 the march resumed and Bohemond stayed
        behind as first Prince of Antioch.""",
        date=when(1098, 7, end=(1099, 1)), camera={"center": [36.5, 36.0], "zoom": 6.8},
        entities=[ent("Principality of Antioch", "Q235030", role="Bohemond's, from 1098", show=True), ent("County of Edessa", "Q232806", role="Baldwin's", show=True),
                  ent("Bohemond I of Antioch", "Q220806", role="first Prince of Antioch"), ent("Raymond IV, Count of Toulouse", "Q299612", role="opposed Bohemond"),
                  ent("Adhemar of Le Puy", "Q49967", role="died of plague, 1 August")]
        + [ent(*SELJUKS, show=True), ent(*FATIMIDS, show=True)])
    st.state("kerbogha-route", active=False)
    st.state("tarsus", active=False)
    st.state("antioch-principality", active=True)
    st.state("maarra", active=True, state="captured", held_by="crusaders", label="Ma'arrat al-Numan (December 1098)")
    st.hide("host")
    st.hide("kerbogha")
    st.put("bohemond", start=offset(ANTIOCH, east=-2_000, north=1_500), at=offset(ANTIOCH, east=-2_000, north=1_500), state="ready")
    st.put("godfrey", start=offset(ANTIOCH, east=9_000, north=-4_000), at=offset(ANTIOCH, east=9_000, north=-4_000), state="ready")
    st.put("raymond", start=offset(ANTIOCH, east=-10_000, north=0), move="march", via=[(36.4, 36.0)], at=offset(MAARRA, east=-6_000, north=3_000),
           state="ready", mlabel="December: Ma'arrat al-Numan")
    conj()
    st.note(offset(ANTIOCH, east=-45_000, north=-25_000), "1 Aug 1098: Adhemar dies of plague", "death")

    # 10 ── Down the coast
    st.step("coast-march", "Down the coast to Jerusalem", "January – 6 June 1099", """
        Raymond left Ma'arra in January, barefoot like a pilgrim, followed by Robert Curthose and Tancred as his
        vassals. He besieged Arqa from 14 February, hoping for a state at Tripoli; Godfrey, Robert of Flanders
        and Tancred, who had refused or quit his service, joined from Latakia in March. The siege failed on 13
        May and the discredited Holy Lance weakened Raymond. Coastal emirs preferred to supply the army, and
        it passed Beirut on 19 May and Tyre on 23 May, turned inland at Jaffa and reached empty Ramla on 3 June.
        The Fatimids, who had retaken Jerusalem from the Seljuks, expelled Christians from the city and fouled
        the wells.
        Tancred and Gaston of Béarn seized Bethlehem on 6 June.""",
        date=when(1099, 1, end=(1099, 6, 6)), camera={"center": [35.6, 33.5], "zoom": 5.8},
        entities=[ent("Raymond IV, Count of Toulouse", "Q299612", role="led the march south"), ent("Godfrey of Bouillon", "Q76721", role="came by Latakia"),
                  ent("Tancred, Prince of Galilee", "Q51720", role="left Raymond for Godfrey"), ent("Robert Curthose", "Q220994", role="vassal of Raymond"),
                  ent("Robert II", "Q333306", role="refused Raymond's lordship"), ent("Tripoli, Lebanon", "Q168954", role="supplied the army"),
                  ent("Ramla", "Q221447", role="reached 3 June"), ent("Iftikhar ad-Daula", "Q2604029", role="Fatimid governor of Jerusalem")]
        + [ent(*FATIMIDS, show=True), ent(*SELJUKS, show=True)])
    st.state("maarra", state=None)
    st.state("arqa", active=True, state="contested", label="Arqa (siege failed, 13 May)")
    st.state("latakia", active=True)
    st.state("tripoli", active=True)
    st.state("ramla", active=True)
    st.state("raymond-route", active=False)
    st.hide("baldwin")
    st.state("coast-route-1099", active=True, line=_line(RAYMOND_1099))
    st.state("godfrey-route-1099", active=True, line=_line(GODFREY_1099))
    st.put("raymond", start=offset(MAARRA, east=-6_000, north=3_000), move="march", via=RAYMOND_1099[2:-1],
           at=offset(RAMLA, east=-4_000, north=5_000), mlabel="Arqa, Tripoli, Beirut, Tyre, Jaffa, Ramla")
    conj()
    st.put("godfrey", start=offset(ANTIOCH, east=9_000, north=-4_000), move="march", via=GODFREY_1099[1:] + [TRIPOLI, BEIRUT, TYRE, JAFFA],
           at=offset(RAMLA, east=6_000, north=-3_000), mlabel="by Latakia to Arqa, then the same road")
    conj()
    st.note(offset(BETHLEHEM, east=-45_000, north=-45_000), "6 Jun: Tancred takes Bethlehem", "capture")

    # 11 ── Jerusalem
    st.step("jerusalem", "The siege and fall of Jerusalem", "7 June – 15 July 1099", """
        The crusaders reached Jerusalem on 7 June, a much-reduced army. They could not blockade the city and
        had to storm it. Godfrey and Tancred camped to the north and Raymond to the south. A first assault on 13
        June crossed the outer wall but failed on the inner one. Genoese sailors under Guglielmo Embriaco
        reached Jaffa on 17 June and gave them engineers and timber for siege engines. After a barefoot
        procession on 8 July, the assault began on 13 July, and on 15 July the northern inner wall fell. The
        defenders fled, and the crusaders massacred thousands of the city's Muslims and Jews, burning the Jews
        who had taken refuge in their synagogue; some escaped or were held for ransom. The governor
        surrendered the citadel to Raymond in return for safe passage to Ascalon.""",
        date=when(1099, 6, 7, end=(1099, 7, 15)), camera={"center": [35.1, 32.0], "zoom": 7.6},
        entities=[ent("Siege of Jerusalem (1099)", "Q456993", role="7 June – 15 July 1099"), ent("Jerusalem", "Q1218", role="taken 15 July"),
                  ent("Godfrey of Bouillon", "Q76721", role="attacked the north wall"), ent("Raymond IV, Count of Toulouse", "Q299612", role="attacked the south"),
                  ent("Tancred, Prince of Galilee", "Q51720", role="entered the Temple Mount"), ent("Iftikhar ad-Daula", "Q2604029", role="surrendered the citadel")]
        + [ent(*FATIMIDS, show=True)])
    st.state("jerusalem", active=True, state="contested")
    st.hide("bohemond")
    st.state("coast-route-1099", line=_line(RAYMOND_1099, TO_JERUSALEM))
    st.put("raymond", move="march", at=offset(JERUSALEM, east=-1_500, north=-3_800), state="engaged", mlabel="south of the city")
    st.put("godfrey", move="march", at=offset(JERUSALEM, east=-1_500, north=3_800), state="engaged", mlabel="north of the city")
    st.note(offset(JAFFA, east=25_000, north=-30_000), "17 Jun: Genoese ships' timber at Jaffa", "event")

    # 12 ── Kingdom and Ascalon
    st.step("ascalon", "The kingdom and Ascalon", "22 July – August 1099", """
        On 22 July a council in the Church of the Holy Sepulchre chose a ruler for Jerusalem. Raymond, the senior leader,
        piously refused a crown; Godfrey of Bouillon, backed by the large Lorraine army, became Defender of the
        Holy Sepulchre. Raymond tried to seize the Tower of David and left. Urban II died on 29 July, before
        the news reached Rome. In August the Fatimid vizier al-Afdal brought a larger army to Ascalon. The
        Franks, 1,200 knights and 9,000 foot by Raymond of Aguilers' count and outnumbered about two to one,
        marched out and struck at dawn, routing them, but quarrels between Raymond and Godfrey let the city's
        offer of surrender slip, and Ascalon stayed a danger to the new kingdom.""",
        date=when(1099, 7, 22, end=(1099, 8, 12)), camera={"center": [35.0, 32.0], "zoom": 7.4},
        entities=[ent("Kingdom of Jerusalem", "Q55502", role="from July 1099", show=True), ent("Battle of Ascalon (1099)", "Q827472", role="August 1099"),
                  ent("al-Afdal Shahanshah", "Q551601", role="Fatimid vizier"), ent("Godfrey of Bouillon", "Q76721", role="Defender of the Holy Sepulchre"),
                  ent("Raymond IV, Count of Toulouse", "Q299612", role="refused the crown"), ent("Pope Urban II", "Q30578", role="died 29 July"),
                  ent("Ascalon", "Q104664899", role="still Fatimid")]
        + [ent(*FATIMIDS, show=True), ent("Principality of Antioch", "Q235030", role="Bohemond's", show=True), ent("County of Edessa", "Q232806", role="Baldwin's", show=True)])
    st.state("jerusalem", state="captured", held_by="crusaders", label="Jerusalem (taken 15 July 1099)")
    st.state("jerusalem-kingdom", active=True)
    st.state("ascalon", active=True, state="held", held_by="fatimids")
    st.state("ascalon-battle", active=True, state="contested")
    st.state("ascalon-march", active=True, line=_line(TO_ASCALON))
    st.put("godfrey", move="march", via=[(35.05, 31.85), RAMLA], at=offset(ASCALON, east=14_000, north=3_000), mlabel="dawn attack")
    conj()
    st.put("raymond", move="march", via=[(35.05, 31.84), offset(RAMLA, east=-2_000, north=-3_000)], at=offset(ASCALON, east=12_000, north=-5_000))
    conj()
    st.put("afdal", at=offset(ASCALON, east=3_000, north=1_000), state="routed", mlabel="landed at Ascalon")
    st.note(offset(ASCALON, east=-25_000, north=25_000), "Ascalon: garrison's surrender lost to quarrels", "event")

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str | None, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "active": False, **extra}
        if side:
            f["side"] = side
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("clermont", CLERMONT, "Clermont", "crusaders", "Clermont-Ferrand", "Q42168"),
        city("constantinople", CONSTANTINOPLE, "Constantinople", "byzantines", "Constantinople", "Q16869"),
        city("belgrade", BELGRADE, "Belgrade", "byzantines"),
        city("nicaea", NICAEA, "Nicaea", "turks", "Nicaea", "Q739037"),
        city("tarsus", TARSUS, "Tarsus", "turks", "Tarsus", "Q134287"),
        city("edessa", EDESSA, "Edessa", "turks", "Edessa", "Q1190403"),
        city("antioch", ANTIOCH, "Antioch", "turks", "Antioch", "Q200441"),
        city("latakia", LATAKIA, "Latakia", "crusaders", "Latakia", "Q200030"),
        city("maarra", MAARRA, "Ma'arrat al-Numan", "turks"),
        city("arqa", ARQA, "Arqa", None),
        city("tripoli", TRIPOLI, "Tripoli", None, "Tripoli, Lebanon", "Q168954"),
        city("ramla", RAMLA, "Ramla", "fatimids", "Ramla", "Q221447"),
        city("jerusalem", JERUSALEM, "Jerusalem", "fatimids", "Jerusalem", "Q1218"),
        city("ascalon", ASCALON, "Ascalon", "fatimids", "Ascalon", "Q104664899"),
        site("civetot", CIVETOT, "Civetot, 21 October 1096", "Battle of Civetot", "Q978823"),
        site("dorylaeum", DORYLAEUM, "Dorylaeum, 1 July 1097", "Battle of Dorylaeum", "Q12428"),
        site("ascalon-battle", offset(ASCALON, east=3_000, north=1_000), "Ascalon, August 1099 (site approximate)", "Battle of Ascalon (1099)", "Q827472",
             conjectural=True),
        region("edessa-county", "extent", "County of Edessa, from March 1098", "crusaders", EDESSA_COUNTY),
        region("antioch-principality", "extent", "Principality of Antioch, from 1098", "crusaders", ANTIOCH_PRINCIPALITY),
        region("jerusalem-kingdom", "extent", "Kingdom of Jerusalem, from July 1099", "crusaders", JERUSALEM_KINGDOM),
        march("peters-route", "Peter the Hermit's road, 1096", "crusaders", _line(PETER, PETER_ASIA)),
        march("godfrey-route", "Godfrey's road, 1096", "crusaders", _line(GODFREY)),
        march("raymond-route", "Raymond's road by Dalmatia, 1096", "crusaders", _line(RAYMOND)),
        march("bohemond-route", "Bohemond's crossing and road, 1096", "crusaders", _line(BOHEMOND)),
        march("crusader-road-1097", "The march through Anatolia, 1097", "crusaders", _line(NICAEA_ROAD)),
        march("baldwin-route", "Baldwin to Edessa, 1097–98", "crusaders", _line(BALDWIN)),
        march("kerbogha-route", "Kerbogha's march, 1098", "turks", _line(KERBOGHA)),
        march("coast-route-1099", "Raymond's march down the coast, 1099", "crusaders", _line(RAYMOND_1099)),
        march("godfrey-route-1099", "Godfrey by Latakia, 1099", "crusaders", _line(GODFREY_1099)),
        march("ascalon-march", "To Ascalon, August 1099", "crusaders", _line(TO_ASCALON)),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        slug="first-crusade",
        kind="campaign",
        entity={"name": "First Crusade", "wikidata": "Q51649"},
        chronicle={"slug": CHRONICLE},
        title="The First Crusade, 1095–1099",
        date_label="1095–1099",
        year=1095,
        period={"start": {"year": 1095, "month": 11}, "end": {"year": 1099, "month": 8}},
        camera={"center": [24.0, 40.5], "zoom": 4.0},
        intro=(
            "The First Crusade was the armed pilgrimage to Jerusalem that Pope Urban II called at the Council of Clermont in "
            "November 1095, after the Byzantine emperor Alexios asked the West for soldiers against the Seljuk Turks. A wave of "
            "poor pilgrims under Peter the Hermit went first and was destroyed in Asia Minor in 1096. The princes' four armies "
            "followed by different roads to Constantinople, took Nicaea with the Byzantines, beat the Turks at Dorylaeum, crossed "
            "Anatolia and starved through the siege of Antioch before routing Kerbogha's relief army. Baldwin carved out the "
            "County of Edessa on the way and Bohemond kept Antioch. A greatly reduced army marched down the coast and stormed "
            "Jerusalem on 15 July 1099, then beat a Fatimid army at Ascalon. The marching routes and the extent of the new "
            "crusader states are reconstructions."
        ),
        outcome="The crusaders took Jerusalem and founded the crusader states of Edessa, Antioch and Jerusalem, while Nicaea and much of western Anatolia were restored to Byzantium.",
        uncertainty=(
            "Every march line is a reconstruction through named towns, not a traced road, and the starting points of Godfrey "
            "and Bohemond are conjectural. The crusader states are rough areas around named towns, not borders, and the site "
            "of the battle of Ascalon is approximate. Accounts differ on dates: Nicaea surrendered on 18 or 19 "
            "June 1097, Antioch fell on 2 or 3 June 1098, and the battle of Ascalon is dated 9 or 12 August 1099. Kilij Arslan's "
            "battle with the besiegers of Nicaea is dated 16 May, or 21 May, after a garrison sally on 16 May that cost 200 men "
            "and the defeat of an advance party on 20 May. Kerbogha's three-week delay is placed at Edessa or at Saruj. On 28 "
            "June the Franks marched out of Antioch in four battle groups, or in six divisions with a seventh formed during the "
            "battle. Army sizes are loose estimates: the force that reached Jerusalem is put at "
            "about 12,000 men with 1,500 cavalry, or at 12,000 to 14,000 with 1,200 to 1,300 cavalry, and the historian "
            "Jonathan Riley-Smith suggests as few as 15,000 people in all at the siege. Al-Afdal's army "
            "at Ascalon is put at perhaps as many as 20,000; the Gesta Francorum's 200,000 is an exaggeration. There are no "
            "reliable figures for the Jerusalem massacre: contemporary Arab claims of 70,000 or 100,000 dead are thought "
            "unrealistic for a city of about 30,000, modern estimates run from 3,000 to 10,000, and some historians propose that "
            "later medieval sources exaggerated its scale. No account of "
            "Urban's speech predates Jerusalem's fall."
        ),
        legend=[
            {"swatch": "#b91c1c", "label": "Crusader march (reconstructed)", "style": "line"},
            {"swatch": "#0f766e", "label": "Muslim march (reconstructed)", "style": "line"},
            {"swatch": "#b91c1c", "label": "Crusader state (schematic)", "style": "fill"},
        ],
        sources=[
            {"title": "First Crusade — Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Crusade", "kind": "web"},
            {"title": "Siege of Antioch — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Antioch", "kind": "web"},
            {"title": "Siege of Jerusalem (1099) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Jerusalem_(1099)", "kind": "web"},
            {"title": "Siege of Nicaea — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Nicaea", "kind": "web"},
            {"title": "Battle of Ascalon — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Ascalon", "kind": "web"},
        ],
        sides=[
            {"id": "crusaders", "name": "Crusaders", "color": "#b91c1c",
             "commanders": [{"name": "Godfrey of Bouillon", "wikidata": "Q76721", "role": "Duke of Lower Lorraine"},
                            {"name": "Raymond IV, Count of Toulouse", "wikidata": "Q299612", "role": "leader of the Provençals"},
                            {"name": "Bohemond I of Antioch", "wikidata": "Q220806", "role": "Norman leader; Prince of Antioch"},
                            {"name": "Baldwin I of Jerusalem", "wikidata": "Q51717", "role": "Count of Edessa"},
                            {"name": "Adhemar of Le Puy", "wikidata": "Q49967", "role": "papal legate"}]},
            {"id": "byzantines", "name": "Byzantine Empire", "color": "#7c3aed", "polity": {"name": "Byzantine Empire", "wikidata": "Q12544"},
             "commanders": [{"name": "Alexios I Komnenos", "wikidata": "Q41600", "role": "emperor"}]},
            {"id": "turks", "name": "Seljuk and Turkish powers", "color": "#0f766e", "polity": {"name": "Seljuk Empire", "wikidata": "Q3708094"},
             "commanders": [{"name": "Kilij Arslan I", "wikidata": "Q345544", "role": "Sultan of Rum"},
                            {"name": "Kerbogha", "wikidata": "Q365543", "role": "ruler of Mosul"},
                            {"name": "Yaghi-Siyan", "wikidata": "Q943749", "role": "governor of Antioch"}]},
            {"id": "fatimids", "name": "Fatimid Caliphate", "color": "#15803d", "polity": {"name": "Fatimid Caliphate", "wikidata": "Q160307"},
             "commanders": [{"name": "al-Afdal Shahanshah", "wikidata": "Q551601", "role": "vizier"},
                            {"name": "Iftikhar ad-Daula", "wikidata": "Q2604029", "role": "governor of Jerusalem"}]},
        ],
        units=[
            {"id": "peter", "side": "crusaders", "kind": "army", "label": "Peter the Hermit's host"},
            {"id": "godfrey", "side": "crusaders", "kind": "army", "label": "Godfrey of Bouillon's army"},
            {"id": "raymond", "side": "crusaders", "kind": "army", "label": "Raymond of Toulouse's army"},
            {"id": "bohemond", "side": "crusaders", "kind": "army", "label": "Bohemond's Normans"},
            {"id": "host", "side": "crusaders", "kind": "army", "label": "The united crusader army"},
            {"id": "baldwin", "side": "crusaders", "kind": "group", "label": "Baldwin's company"},
            {"id": "tancred", "side": "crusaders", "kind": "group", "label": "Tancred's company"},
            {"id": "kilij", "side": "turks", "kind": "army", "label": "Kilij Arslan's army"},
            {"id": "kerbogha", "side": "turks", "kind": "army", "label": "Kerbogha's relief army"},
            {"id": "afdal", "side": "fatimids", "kind": "army", "label": "Al-Afdal's Fatimid army"},
        ],
        features=features,
    )
