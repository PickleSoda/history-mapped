"""Russo-Japanese War, 1904-1905 — map story builder (schema 3, war).
Sources: Wikipedia, "Russo-Japanese War" (sections on the 1904 and 1905 campaigns, the Baltic Fleet and the treaty),
plus the lead and infobox of the articles on Liaoyang, the Yellow Sea, the Yalu River and the siege of Port Arthur,
read through `brief` and `research`.
Anchors: battle sites from their own P625 (Yalu River, Yellow Sea, Mukden, Tsushima, Chemulpo, Port Arthur); Liaoyang from the
city's point (the battle article's P625 repeats Mukden's), Sandepu 58 km south-west of Mukden as its article says (its P625
repeats Mukden's); Pitzewo, Pyongyang, Anju, Jinhae and the Dogger Bank from OSM.
Reconstructed: every army march, the landing and Nanshan positions, the fleets' tracks, the Baltic Fleet's legs and every region.
The Baltic Fleet legs were land-tested point by point against SRTM heights (fact-check 2026-11-29)."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

PORT_ARTHUR = (121.25, 38.79)      # siege P625 / attack P625
CHEMULPO = (126.523, 37.347)       # Battle of Chemulpo Bay P625
INCHEON = (126.705, 37.456)
SEOUL = (126.98, 37.57)
YALU = (124.526, 40.19)            # Battle of the Yalu River P625
NANSHAN = (121.75, 39.10)          # conjectural: the narrow neck north of Port Arthur
LIAOYANG = (123.17, 41.27)         # city point
SANDEPU = (122.941, 41.413)        # 58 km south-west of Mukden (Sandepu article); its P625 is Mukden's
MUKDEN = (123.433, 41.783)         # Battle of Mukden P625
PIKOU = (122.336, 39.401)          # Pitzewo, the Second Army's landing (Nanshan article), OSM
PYONGYANG = (125.753, 39.020)      # OSM; the First Army's advance (Yalu article)
ANJU = (125.661, 39.617)           # OSM
JINHAE = (128.66, 35.07)           # Jinhae (Chinkai) Bay, where the Combined Fleet waited (Tsushima article)
DOGGER = (2.404, 55.012)           # Dogger Bank, OSM
YELLOW_SEA = (121.7, 38.4)         # P625
TSUSHIMA = (130.15, 34.45)         # P625
LIBAU = (21.007, 56.505)
TANGIER = (-5.804, 35.769)
CAPE = (18.474, -34.357)
NOSY_BE = (48.253, -13.312)
NOSY_ROADS = (48.27, -13.43)        # anchorage off Hell-Ville, so the legs do not cross the island
SINGAPORE_ST = (103.88, 1.175)     # Singapore Strait channel, south of the Singapore islands
CAM_RANH = (109.181, 11.9)
VLADIVOSTOK = (131.886, 43.115)

JAPAN = ("Empire of Japan", "Q188712")
RUSSIA = ("Russian Empire", "Q34266")
KOREA = ("Korean Empire", "Q28233")

# Baltic Fleet legs (conjectural tracks between named places; route() does no land avoidance, so the Danish straits,
# Dover Strait, Ushant, Iberia, the African coast, the Cape, Cap d'Ambre and the Malacca Strait are waypoints)
B1 = [LIBAU, (15.5, 55.0), (13.4, 54.85), (12.4, 54.52), (11.2, 54.58), (10.88, 54.74), (10.98, 55.2), (10.9, 55.6),
      (10.85, 56.0), (11.2, 56.6), (11.6, 57.1), (10.95, 57.95), (8.0, 57.5), DOGGER, (2.1, 51.6), (1.5, 51.05),
      (0.5, 50.6), (-2.5, 49.95), (-5.3, 48.75), (-9.8, 43.6), (-9.9, 39.0), (-9.4, 36.8), (-6.0, 35.95), TANGIER]
B2 = [TANGIER, (-6.0, 35.95), (-10.5, 31.5), (-15.0, 27.0), (-17.5, 22.5), (-19.0, 12.0), (-10.0, 0.0), (3.0, -25.0),
      (18.5, -34.6), (20.0, -35.3), (26.0, -34.6), (31.5, -31.0), (35.0, -27.0), (41.0, -20.0), (44.0, -15.0),
      (47.5, -13.0), (47.9, -13.45), NOSY_ROADS]
B3 = [NOSY_ROADS, (47.95, -13.4), (48.0, -13.3), (48.45, -12.6), (49.2, -11.6), (75.0, -6.0), (95.3, 6.2), (97.5, 5.7),
      (99.6, 4.2), (100.8, 3.0), (102.3, 1.9), (103.5, 1.18), (103.7, 1.14), SINGAPORE_ST, (104.45, 1.28), (107.0, 6.0),
      (109.45, 11.35), CAM_RANH]
B4 = [CAM_RANH, (109.3, 11.8), (115.0, 17.0), (119.8, 24.5), (125.0, 30.5), TSUSHIMA]
# Japanese land advance (conjectural lines; Pyongyang and Anju from the Yalu article)
A1 = [INCHEON, SEOUL]
A2 = [SEOUL, (126.55, 37.97), PYONGYANG, ANJU, (124.95, 39.82), YALU]
A3 = [YALU, (124.2, 40.6), (123.6, 40.95), LIAOYANG]
A4 = [LIAOYANG, (123.3, 41.5), MUKDEN]


def build() -> dict:
    st = Story()
    ft = lambda *e: list(e)

    # 1
    st.step("opening", "The night attack on Port Arthur", "8-9 February 1904", """
        Japan opened the war before its declaration reached St Petersburg. On the night of 8 February Admiral Togo's destroyers
        slipped into the roads of Port Arthur and torpedoed the battleships Tsesarevich and Retvizan and the cruiser Pallada. Fighting
        went on the next morning, indecisively, because the Russians stayed under their shore batteries. Japan declared war on the
        8th and the tsar eight days after the blow. The same days covered a Japanese landing near Incheon, from which the army
        entered Seoul and then the rest of Korea. The attack had a devastating psychological effect on a Russia that had been
        confident about the prospect of war.""",
            date=when(1904, 2, end=(1904, 2)), camera={"center": [124.0, 37.6], "zoom": 5.0},
            entities=[ent(*JAPAN, role="struck first", show=True), ent(*RUSSIA, role="leased Port Arthur", show=True),
                      ent(*KOREA, role="occupied by Japanese troops", show=True),
                      ent("Battle of Port Arthur", "Q1363925", role="surprise attack, 8-9 February"),
                      ent("Battle of Chemulpo Bay", "Q1192118", role="naval action off Incheon, 9 February"),
                      ent("Togo Heihachiro", "Q296785", role="Japanese admiral")])
    st.put("j-fleet", start=[125.5, 33.6], at=[121.4, 38.5], move="attack", via=[[124.6, 35.4], [123.0, 37.3]])
    conj(st)
    st.put("r-pac", at=list(PORT_ARTHUR))
    st.put("j-army1", start=[126.0, 36.9], at=list(INCHEON), move="landing")
    st.state("port-arthur", active=True, state="contested")
    st.state("chemulpo", active=True)
    st.state("korea-hold", active=True, area=hull(INCHEON, SEOUL, km=40))
    st.note(offset(PORT_ARTHUR, east=-5_000, north=-14_000), "Torpedo attack, night of 8 February", "event")

    # 2
    st.step("blockade", "Blockade and mines", "February-June 1904", """
        Tokyo tried to cork Port Arthur by sinking steamers in the channel, on the night of 13-14 February and again on 3-4 May,
        but the ships settled too deep to block it. Vice Admiral Makarov took command in March and wanted to break out. In April
        the flagship Petropavlovsk struck Japanese mines and went down, and Makarov was lost. A Russian minefield took the battleships
        Yashima and Hatsuse on 15 May. A sortie under Vitgeft failed on 23 June. The Russians had quickly taken up the Japanese
        tactic of laying mines offensively, and by the end of June Japanese artillery was firing into the harbour.""",
            date=when(1904, 2, end=(1904, 6)), camera={"center": [121.5, 38.6], "zoom": 8.0},
            entities=[ent(*JAPAN, show=True), ent(*RUSSIA, show=True),
                      ent("Stepan Makarov", "Q315847", role="Russian admiral, killed in April"),
                      ent("Wilgelm Vitgeft", "Q1387366", role="succeeded Makarov")])
    st.put("j-fleet", at=[121.9, 38.35], move="blockade")
    conj(st)
    st.put("j-army1", at=list(SEOUL), move="march")
    st.note(offset(PORT_ARTHUR, east=-4_000, north=-9_000), "Mines sink the Petropavlovsk, April", "event")
    st.note(offset(PORT_ARTHUR, east=12_000, north=-28_000), "Hatsuse lost to mines, 15 May", "event")

    # 3
    st.step("yalu", "Crossing the Yalu", "30 April-1 May 1904", """
        The Japanese First Army under Kuroki advanced north through Korea by way of Pyongyang and Anju, crossed the Yalu and
        stormed the Russian position held by Zasulich's Eastern Detachment. It was the first major land battle of the war. Russian
        strategy was to fight delaying actions while the Trans-Siberian Railway, still unfinished near Irkutsk, brought men. The
        defeat ended the belief that Japan would be an easy enemy and the war short. The Japanese then landed at several points on
        the Manchurian coast and pushed the Russians back toward Port Arthur.""",
            date=when(1904, 4, end=(1904, 5)), camera={"center": [124.5, 39.8], "zoom": 5.6},
            entities=[ent("Battle of the Yalu River", "Q2273445", role="first major land battle", show=False),
                      ent("Kuroki Tamemoto", "Q1319672", role="commanded the First Army"),
                      ent("Mikhail Zasulich", "Q887944", role="commanded the Eastern Detachment"),
                      ent(*JAPAN, show=True), ent(*RUSSIA, show=True)])
    st.put("j-army1", at=list(YALU), move="advance", via=A2[1:-1], state="engaged")
    conj(st)
    st.state("route-land", active=True, line=chain(A1, A2))
    st.state("yalu", active=True, state="contested")
    st.state("front", active=True, area=hull(YALU, (124.15, 40.45), km=30))

    # 4
    st.step("nanshan", "Landings and Nanshan", "May 1904", """
        Oku's Second Army landed at Pitzewo on the Liaodong coast and turned south toward Port Arthur. On 25 May it attacked the
        entrenched Russian line at Nanshan, across the narrow neck of the peninsula. The position was taken, but at heavy cost, and
        the battles that followed were also marked by heavy Japanese losses, largely from attacking entrenched Russian positions.
        The aim was to break through, take the port of Dalny and lay siege to Port Arthur from the land.""",
            date=when(1904, 5, end=(1904, 5)), camera={"center": [122.4, 39.4], "zoom": 6.0},
            entities=[ent(*JAPAN, show=True), ent(*RUSSIA, show=True),
                      ent("Oku Yasukata", "Q968012", role="commanded the Second Army")])
    st.put("j-army2", start=[122.42, 39.30], at=list(NANSHAN), move="landing", via=[list(PIKOU)], state="engaged")
    conj(st)
    st.state("nanshan", active=True, state="contested")
    st.state("front", area=hull(YALU, (123.6, 40.9), PIKOU, NANSHAN, km=30))

    # 5
    st.step("yellow-sea", "Battle of the Yellow Sea", "10 August 1904", """
        Ordered to run for Vladivostok, Vitgeft led six battleships, four cruisers and fourteen destroyers out of Port Arthur at
        dawn. Togo's fleet met them at midday and, crossing the Russian T, opened fire at about eight miles, the longest gun duel up
        to that time. A shell struck the flagship Tsesarevich's bridge in the evening and killed Vitgeft. The Russian line broke in
        confusion, and Retvizan's charge drew Togo's fire away. Togo, wary of the coming Baltic reinforcements, let the Russians
        limp back into Port Arthur.""",
            date=when(1904, 8, end=(1904, 8)), camera={"center": [122.2, 38.5], "zoom": 6.6},
            entities=[ent("Battle of the Yellow Sea", "Q702377", role="sortie from Port Arthur"),
                      ent("Togo Heihachiro", "Q296785", role="Japanese admiral"),
                      ent("Wilgelm Vitgeft", "Q1387366", role="killed in the battle"),
                      ent(*JAPAN, show=True), ent(*RUSSIA, show=True)])
    st.put("j-fleet", at=[121.95, 38.28], move="attack", state="engaged")
    st.put("r-pac", at=list(YELLOW_SEA), move="attack", state="engaged", start=list(PORT_ARTHUR))
    conj(st)
    st.state("yellow-sea", active=True, state="contested")

    # 6
    st.step("liaoyang", "Liaoyang", "25 August-3 September 1904", """
        Kuropatkin's main force held Liaoyang, the main Russian military centre in southern Manchuria on the railway between Port
        Arthur and Mukden, fortified with three lines of defences. Japanese armies converged on it from the south and east. After
        more than a week, with the First Army threatening to cut the city off from the north, the Russians fell back 65 kilometres
        to Mukden, taking away the force that might have relieved Port Arthur. The Japanese won the field but not the encirclement
        they had planned, and their exhausted troops could not pursue.""",
            date=when(1904, 8, end=(1904, 9)), camera={"center": [123.3, 40.6], "zoom": 5.8},
            entities=[ent("Battle of Liaoyang", "Q2440191", role="Russian retreat to Mukden"),
                      ent("Aleksey Kuropatkin", "Q527156", role="Russian commander in Manchuria"),
                      ent(*JAPAN, show=True), ent(*RUSSIA, show=True)])
    st.put("j-army2", at=[123.05, 41.1], move="advance", via=[[122.4, 40.2], [122.8, 40.7]], state="engaged")
    st.put("j-army1", at=[123.5, 41.1], move="advance", via=[[124.1, 40.6], [123.8, 40.9]], state="engaged")
    st.put("r-army", at=list(MUKDEN), move="retreat", start=list(LIAOYANG))
    conj(st)
    st.state("route-land", line=chain(A1, A2, A3))
    st.state("liaoyang", active=True, state="captured", by="japan")
    st.state("front", area=hull(YALU, LIAOYANG, (122.6, 40.4), NANSHAN, (121.62, 38.95), km=30))

    # 7
    st.step("baltic-sails", "The Baltic Fleet sails", "October-November 1904", """
        Rozhestvensky's squadron left the Baltic on 15 October, bound for the Pacific by way of the Cape. Six days out, on the
        Dogger Bank, the Russians fired on British fishing boats they took for Japanese torpedo boats, almost bringing Britain
        into the war. London pressed France and Portugal to keep the fleet out of their colonial ports, forcing it to coal at sea.
        After leaving Tangier on 3 November the fleet divided: the newest battleships went round the Cape of Good Hope, older ships
        and light cruisers through Suez.""",
            date=when(1904, 10, end=(1904, 11)), camera={"center": [6.0, 47.0], "zoom": 3.6},
            entities=[ent("Zinovy Rozhestvensky", "Q453702", role="admiral of the Baltic Fleet"),
                      ent(*RUSSIA, show=True)])
    st.put("r-baltic", start=list(LIBAU), at=list(TANGIER), move="sail", via=B1[1:-1])
    conj(st)
    st.state("route-baltic", active=True, line=sea_chain(B1))
    st.state("libau", active=True)
    st.note(list(DOGGER), "Dogger Bank incident, 21 October", "event")

    # 8
    st.step("port-arthur-falls", "The fall of Port Arthur", "December 1904-January 1905", """
        Nogi's Third Army had made frontal assaults on the hills above the harbour for months at a cost of thousands. In December
        it took the key hilltop, and with a telephone spotter there its heavy howitzers shelled the Russian ships, which could not
        answer. Four battleships and two cruisers were sunk in succession and the last battleship was scuttled weeks later. On
        2 January 1905 General Stessel surrendered without consulting his staff or the tsar. He was court-martialled in 1908,
        sentenced to death and pardoned. The Baltic Fleet, meanwhile, was at Madagascar.""",
            date=when(1904, 12, end=(1905, 1)), camera={"center": [121.6, 38.9], "zoom": 8.0},
            entities=[ent("Siege of Port Arthur", "Q210800", role="siege, August 1904-January 1905"),
                      ent("Nogi Maresuke", "Q468122", role="commanded the Third Army"),
                      ent("Anatoly Stessel", "Q2524487", role="surrendered the garrison"),
                      ent(*JAPAN, show=True), ent(*RUSSIA, show=True)])
    st.put("j-army3", at=[121.4, 38.88], state="engaged")
    st.put("r-pac", at=list(PORT_ARTHUR), state="destroyed")
    st.state("port-arthur", state="captured", by="japan")
    st.put("r-baltic", start=list(TANGIER), at=list(NOSY_ROADS), move="sail", via=B2[1:-1])
    conj(st)
    st.state("route-baltic", line=sea_chain(B1, B2))
    st.state("nosybe", active=True)

    # 9
    st.step("sandepu", "Sandepu", "25-29 January 1905", """
        While the new year opened with Port Arthur's fall, Gripenberg's Russian Second Army struck the Japanese left flank near
        Sandepu. The surprise almost broke through, but the neighbouring Russian units gave no support, and Kuropatkin ordered
        the attack halted. The battle was inconclusive. The Japanese knew that they had to destroy the Russian army in Manchuria
        before more reinforcements arrived by the Trans-Siberian Railway.""",
            date=when(1905, 1, end=(1905, 1)), camera={"center": [123.15, 41.55], "zoom": 7.6},
            entities=[ent("Battle of Sandepu", "Q1358032", role="Russian attack on the Japanese left"),
                      ent("Oskar Gripenberg", "Q2995312", role="commanded the Second Army"),
                      ent(*JAPAN, show=True), ent(*RUSSIA, show=True)])
    st.put("r-army", at=list(offset(SANDEPU, north=7_000)), move="attack", state="engaged", via=[[123.15, 41.6]])
    conj(st)
    st.put("j-army2", at=list(offset(SANDEPU, east=6_000, north=-7_000)), move="march", start=[123.05, 41.1])
    conj(st)
    st.hide("j-army3")
    st.state("sandepu", active=True, state="contested")

    # 10
    st.step("mukden", "Mukden", "20 February-10 March 1905", """
        The largest modern battle before the First World War, and possibly the largest in history to that date, engaged about half
        a million men on a front of some eighty kilometres. Both armies were entrenched and backed by hundreds of guns. Japanese
        pressure on both flanks bent the Russian line backward, and when encirclement threatened Kuropatkin withdrew north of the
        city on 10 March. The Russians suffered an estimated 90,000 casualties and their formations broke up as fighting units,
        but the Japanese, heavily hurt themselves, could not finish them. Final victory still depended on the navy.""",
            date=when(1905, 2, end=(1905, 3)), camera={"center": [123.5, 41.8], "zoom": 7.2},
            entities=[ent("Battle of Mukden", "Q384091", role="decisive land battle"),
                      ent("Aleksey Kuropatkin", "Q527156", role="ordered the retreat"),
                      ent("Oyama Iwao", "Q359819", role="Japanese commander in Manchuria"),
                      ent(*JAPAN, show=True), ent(*RUSSIA, show=True)])
    st.put("j-army2", at=[123.3, 41.62], move="attack", state="engaged", start=list(offset(SANDEPU, east=6_000, north=-7_000)))
    conj(st)
    st.put("j-army1", at=[123.85, 41.8], move="attack", state="engaged", via=[[123.7, 41.4]], start=[123.5, 41.1])
    conj(st)
    st.put("j-army3", at=[123.1, 41.98], state="engaged")  # behind the Second Army, then round the west (Mukden article)
    st.put("r-army", at=[123.55, 42.3], move="retreat", via=[[123.15, 41.72], [123.45, 42.0]])
    conj(st)
    st.state("route-land", line=chain(A1, A2, A3, A4))
    st.state("mukden", active=True, state="captured", by="japan")
    st.state("front", area=hull(YALU, MUKDEN, (122.9, 42.0), NANSHAN, (121.3, 38.9), km=30))

    # 11
    st.step("to-indochina", "Madagascar to Cam Ranh Bay", "April 1905", """
        The squadron, now the Second Pacific Squadron, had left Nosy Be after a stay of several weeks that neutral France allowed
        reluctantly. It crossed the Indian Ocean and passed the Singapore Strait between 7 and 10 April before anchoring off
        French Indochina. The voyage needed about half a million tons of coal, supplied by colliers because neutral ports were
        closed to it, and the news of Port Arthur's fall had already made its purpose void. Its only hope was to reach Vladivostok.""",
            date=when(1905, 4, end=(1905, 4)), camera={"center": [88.0, 4.0], "zoom": 3.4},
            entities=[ent("Zinovy Rozhestvensky", "Q453702", role="admiral of the squadron"),
                      ent(*RUSSIA, show=True)])
    st.put("r-baltic", start=list(NOSY_ROADS), at=list(CAM_RANH), move="sail", via=B3[1:-1])
    conj(st)
    st.state("route-baltic", line=sea_chain(B1, B2, B3))
    st.state("camranh", active=True)
    st.put("j-fleet", at=list(JINHAE), move="sail",  # waiting at Masampo for the Baltic Fleet (Tsushima article)
           via=[[124.0, 36.5], [125.2, 34.4], [127.0, 33.85], [127.6, 33.85], [128.5, 34.45], [128.95, 34.8], [128.78, 35.03]])
    conj(st)
    st.hide("j-army1")
    st.hide("j-army2")
    st.hide("j-army3")
    st.hide("r-army")

    # 12
    st.step("tsushima", "Tsushima", "27-28 May 1905", """
        Of three routes to Vladivostok Rozhestvensky chose the shortest, through the strait between Korea and Japan, steaming at
        night. The lighted hospital ships were seen by an armed merchant cruiser and wireless carried the warning to Togo, who
        crossed the Russian T again. In two days the Russian fleet was virtually annihilated: by one count it lost eight
        battleships and over 5,000 men, against three Japanese torpedo boats and 116 men. Only three Russian vessels reached
        Vladivostok and six were interned in neutral ports. Russia had lost two of its three fleets.""",
            date=when(1905, 5, end=(1905, 5)), camera={"center": [128.0, 34.8], "zoom": 5.6},
            entities=[ent("Battle of Tsushima", "Q208127", role="destruction of the Baltic Fleet"),
                      ent("Togo Heihachiro", "Q296785", role="Japanese admiral"),
                      ent("Zinovy Rozhestvensky", "Q453702", role="Russian admiral"),
                      ent(*JAPAN, show=True), ent(*RUSSIA, show=True)])
    st.put("r-baltic", at=list(TSUSHIMA), move="sail", via=B4[1:-1], state="sunk", start=list(CAM_RANH))
    conj(st)
    st.put("j-fleet", at=[129.95, 34.3], move="sail", via=[[128.78, 35.03], [128.9, 34.85], [129.55, 34.78]])
    conj(st)
    st.state("route-baltic", line=sea_chain(B1, B2, B3, B4))
    st.state("tsushima", active=True, state="contested")

    # 13
    st.step("portsmouth", "Sakhalin and the Treaty of Portsmouth", "July-September 1905", """
        After Tsushima a joint army and navy force under Admiral Kataoka occupied Sakhalin to press Russia toward peace. Both sides
        accepted the mediation of Theodore Roosevelt, and Witte for Russia and Komura for Japan negotiated at Portsmouth, New
        Hampshire. The treaty of 5 September gave Japan Russia's lease of Port Arthur and the peninsula, the railway in southern
        Manchuria and the southern half of Sakhalin, and Russia recognised Korea as a Japanese sphere of influence, but it paid no
        indemnity. Japan annexed Korea in 1910; the Soviet Union retook southern Sakhalin after the Second World War.""",
            date=when(1905, 7, end=(1905, 9)), camera={"center": [128.0, 40.5], "zoom": 4.4},
            entities=[ent("Treaty of Portsmouth", "Q548067", role="peace treaty, 5 September 1905"),
                      ent("Theodore Roosevelt", "Q33866", role="mediator"),
                      ent("Komura Jutaro", "Q1140896", role="Japanese plenipotentiary"),
                      ent(*JAPAN, show=True), ent(*RUSSIA, show=True), ent(*KOREA, show=True)])
    st.state("karafuto", active=True, area=hull((142.1, 46.1), (143.5, 46.6), (143.1, 49.9), (142.0, 49.9), km=15))
    st.state("kwantung", active=True, area=hull(PORT_ARTHUR, (121.62, 38.92), (121.8, 39.2), km=20))
    st.hide("j-fleet")
    st.hide("r-pac")
    st.hide("r-baltic")
    st.state("front", active=False)

    features = [
        city("port-arthur", PORT_ARTHUR, "Port Arthur", name="Port Arthur", qid="Q623329", kind="port"),
        site("chemulpo", CHEMULPO, "Chemulpo Bay, 9 Feb 1904", "Battle of Chemulpo Bay", "Q1192118"),
        site("yalu", YALU, "Yalu River, 1 May 1904", "Battle of the Yalu River", "Q2273445"),
        site("nanshan", NANSHAN, "Nanshan, 25 May 1904", "Battle of Nanshan", "Q2409298"),
        site("yellow-sea", YELLOW_SEA, "Yellow Sea, 10 Aug 1904", "Battle of the Yellow Sea", "Q702377"),
        site("liaoyang", LIAOYANG, "Liaoyang, Aug-Sep 1904", "Battle of Liaoyang", "Q2440191"),
        site("sandepu", SANDEPU, "Sandepu, Jan 1905", "Battle of Sandepu", "Q1358032"),
        site("mukden", MUKDEN, "Mukden, Feb-Mar 1905", "Battle of Mukden", "Q384091"),
        site("tsushima", TSUSHIMA, "Tsushima, 27-28 May 1905", "Battle of Tsushima", "Q208127"),
        city("libau", LIBAU, "Libau", name="Liepaja", kind="port"),
        city("nosybe", NOSY_BE, "Nosy Be", name="Nosy Be", kind="port"),
        city("camranh", CAM_RANH, "Cam Ranh Bay", name="Cam Ranh Bay", kind="port"),
        march("route-land", "Japanese advance from Korea, 1904-05", chain(A1), route_kind="campaign"),
        march("route-baltic", "Baltic Fleet voyage, 1904-05", sea_chain(B1), route_kind="voyage"),
        region("korea-hold", "influence", "Korea under Japanese troops", hull(INCHEON, SEOUL, km=40), side="japan"),
        region("front", "front", "Japanese-held ground in Manchuria", hull(YALU, NANSHAN, km=30), side="japan"),
        region("karafuto", "extent", "Southern Sakhalin ceded to Japan", hull((142.1, 46.1), (143.5, 46.6), km=15), side="japan"),
        region("kwantung", "extent", "Liaodong lease passing to Japan", hull(PORT_ARTHUR, (121.62, 38.92), km=20), side="japan"),
    ]
    return st.doc(
        schema=3, slug="russo-japanese-war", kind="war",
        entity={"name": "Russo-Japanese War", "wikidata": "Q159950"},
        title="Russo-Japanese War, 1904-1905", date_label="1904-1905", year=1904,
        period={"start": {"year": 1904, "month": 2}, "end": {"year": 1905, "month": 9}},
        camera={"center": [124.0, 38.5], "zoom": 4.6},
        intro="""Japan and Russia fought for Manchuria and Korea, where their ambitions collided after Russia leased Port Arthur in 1898
            and built the Trans-Siberian and Chinese Eastern railways. Japan, allied with Britain since 1902, broke off talks and
            struck first at Port Arthur in February 1904. The story follows the war in its main theatres: the naval blockade and the
            siege of Port Arthur, the Japanese armies' advance from Korea through the Yalu, Liaoyang and Mukden, and the Russian
            Baltic Fleet's seven-month voyage to its destruction at Tsushima. Peace came through American mediation at Portsmouth.""",
        outcome="Japan won: it took Port Arthur, southern Sakhalin and the South Manchuria Railway, and Korea fell into its sphere.",
        uncertainty="""The exact routes of the armies and fleets are not recorded: the advance from Seoul to the Yalu, the Liaodong
            landing and the Nanshan position, the Liaoyang and Mukden movements, the retreat paths and the Baltic Fleet's legs are
            reconstructions from the named places, and the route of the detachment that went through Suez is not reconstructed. The
            front and the Korea, Sakhalin and Kwantung areas are approximate outlines around named places, not surveyed boundaries.
            The Liaoyang battle position is that of the city itself; the Sandepu position, among a group of villages about 58 km
            south-west of Mukden, is approximate. The mining of the flagship Petropavlovsk, in which Makarov was killed, is dated
            both 13 April and 12 April 1904. Other dates also differ between accounts: the siege of Port Arthur begins in April, on
            1 August or on 19 August; Sandepu runs 25-29 or 26-27 January; Mukden opens on 19, 20 or 21 February. Losses at
            Tsushima vary too: one account gives eight Russian battleships and more than 5,000 men lost against 116 Japanese,
            another six battleships sunk and two captured, with 5,045 Russian and 117 Japanese dead.""",
        legend=[{"swatch": "#dc2626", "label": "Japanese forces and gains", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Russian forces", "style": "fill"},
                {"swatch": "#0f766e", "label": "Routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Russo-Japanese War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Russo-Japanese_War", "kind": "web"},
                 {"title": "Battle of Tsushima - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Tsushima", "kind": "web"},
                 {"title": "Battle of the Yalu River (1904) - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_the_Yalu_River_(1904)", "kind": "web"},
                 {"title": "Battle of Nanshan - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Nanshan", "kind": "web"},
                 {"title": "Battle of Liaoyang - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Liaoyang", "kind": "web"},
                 {"title": "Battle of Sandepu - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Sandepu", "kind": "web"},
                 {"title": "Battle of Mukden - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Mukden", "kind": "web"}],
        sides=[{"id": "japan", "name": "Japan", "color": "#dc2626", "polity": {"name": JAPAN[0], "wikidata": JAPAN[1]}},
               {"id": "russia", "name": "Russia", "color": "#1d4ed8", "polity": {"name": RUSSIA[0], "wikidata": RUSSIA[1]}}],
        units=[{"id": "j-fleet", "side": "japan", "kind": "fleet", "label": "Combined Fleet (Togo)"},
               {"id": "r-pac", "side": "russia", "kind": "fleet", "label": "Pacific Squadron, Port Arthur"},
               {"id": "r-baltic", "side": "russia", "kind": "fleet", "label": "Baltic Fleet (Rozhestvensky)"},
               {"id": "j-army1", "side": "japan", "kind": "army", "label": "First Army (Kuroki)"},
               {"id": "j-army2", "side": "japan", "kind": "army", "label": "Second Army (Oku)"},
               {"id": "j-army3", "side": "japan", "kind": "army", "label": "Third Army (Nogi)"},
               {"id": "r-army", "side": "russia", "kind": "army", "label": "Manchurian Army (Kuropatkin)"}],
        features=features,
    )
