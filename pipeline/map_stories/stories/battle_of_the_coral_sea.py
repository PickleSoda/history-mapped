"""Battle of the Coral Sea, 28 April - 21 May 1942 - map story builder (schema 3, campaign).
Sources: the Wikipedia article "Battle of the Coral Sea" (sections Prelude, Tulagi, Air searches and decisions,
Morning strikes, Afternoon operations, Attack on the Japanese carriers, Attack on the US carriers, Recovery,
reassessment and retreat, Aftermath), read through `brief` and `research`.
Anchors: Tulagi, Rabaul, Truk, Rossel, Misima, Deboyne, Woodlark, Kure, Noumea, Efate, Port Moresby, Townsville,
Cid Harbour (OSM / Wikidata points); the article's own latitude/longitude fixes for the sinking of Shoho, the
Neosho drift, the Lexington loss, the Tulagi strike position, the Okinoshima loss and the carrier positions.
Reconstructed: every sea track between those fixes, the two fleets' positions before 4 May, the unplaced
positions of Crace's group, the convoy tracks, and the shaded battle area."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
TRUK = (151.732, 7.419)            # OSM island point
RABAUL = (152.173, -4.198)         # OSM
TULAGI = (160.150, -9.102)         # OSM
PMORESBY = (147.149, -9.479)       # P625 (brief)
TOWNSVILLE = (146.816, -19.262)    # P625 (brief)
NOUMEA = (166.442, -22.275)        # OSM
EFATE = (168.365, -17.674)         # OSM
CID = (148.948, -20.245)           # OSM bay point
DEBOYNE = (152.376, -10.692)       # OSM archipelago
ROSSEL = (154.186, -11.358)        # OSM
WOODLARK = (152.808, -9.123)       # OSM
# fixes quoted in the article (converted from degrees and minutes)
KIKUZUKI = (160.200, -9.117)       # destroyer sunk off Tulagi, 9 07 S 160 12 E
TF17_TULAGI = (158.817, -11.183)   # 11 10 S 158 49 E, launch point of the Tulagi strikes
RV_5MAY = (160.0, -15.0)           # 15 S 160 E, TF 17 meets TF 11 and TF 44
NEOSHO = (158.05, -16.15)          # 16 09 S 158 03 E, oiler left drifting
TF17_7MAY = (154.35, -13.333)      # 13 20 S 154 21 E, 06:25 on 7 May
TAKAGI_7MAY = (158.083, -13.2)     # 13 12 S 158 05 E
SHOHO = (152.917, -10.483)         # 10 29 S 152 55 E, Shoho sunk
JP_8MAY = (154.083, -10.417)       # 10 25 S 154 05 E, carriers at dawn on 8 May
LEXINGTON = (155.583, -15.25)      # 15 15 S 155 35 E
OKINOSHIMA = (153.8, -5.1)         # 05 06 S 153 48 E
HALSEY_15MAY = (167.6, -9.3)       # about 445 nmi east of the Solomons; reconstructed
TF17_1MAY = (162.333, -16.267)     # 16 16 S 162 20 E, TF 17 and TF 11 unite on 1 May
CONVOY_7MAY = (152.6, -10.583)     # 10 35 S 152 36 E, the B-17 report of carrier, transports and warships, 7 May
TF17_6MAY_EVE = (157.9, -14.45)    # reconstructed: about 70 nmi from Hara's 20:00 fix (13 20 S 157 40 E)
# out of Rabaul by Blanche Bay, round Cape Gazelle into St George's Channel (kept off the land)
RAB_OUT = [(152.20, -4.26), (152.26, -4.30), (152.40, -4.27), (152.50, -4.40)]

# ── track segments; a track grows by joining them ──
# Japanese Carrier Strike Force (Takagi)
JC1 = [TRUK, (153.0, 3.0), (154.5, -0.5)]
JC2 = [(154.5, -0.5), (157.5, -2.0), (160.2, -3.3)]
JC3 = [(160.2, -3.3), (163.2, -8.5), (162.6, -11.4), (160.3, -10.6), (158.8, -11.6), (157.7, -13.3)]
JC4 = [(157.7, -13.3), TAKAGI_7MAY]
JC5 = [TAKAGI_7MAY, (156.8, -13.0), (156.5, -11.0)]
JC6 = [(156.5, -11.0), JP_8MAY]
JC7 = [JP_8MAY, (153.6, -7.5)]
JC8 = [(153.6, -7.5), (154.5, -2.0), (153.0, 3.0), TRUK]
# Tulagi invasion force (Shima), round the south end of New Ireland
TL = [RABAUL, *RAB_OUT, (152.75, -5.0), (153.3, -5.15), (154.5, -4.9), (156.8, -6.0), (158.6, -8.0), (159.8, -9.0), (160.0, -9.2), (160.14, -9.15), TULAGI]
# Goto's covering group: through the strait between Bougainville and Choiseul, station near New Georgia,
# then back towards Bougainville to refuel
G0 = (151.9, 6.9)
G1 = [G0, (154.0, -1.5), (156.0, -5.6), (156.25, -6.75), (156.8, -7.3), (157.4, -7.6), (157.9, -7.7)]
G2 = [(157.9, -7.7), (157.3, -7.55), (156.6, -7.35), (155.9, -7.4), (155.5, -8.0), (153.8, -9.3)]
G3 = [(153.8, -9.3), (153.3, -9.8), (153.1, -10.2)]
G4 = [(153.1, -10.2), (153.0, -8.4)]
G5 = [(153.0, -8.4), (153.8, -9.3)]
G6 = [(153.8, -9.3), (153.0, -6.5), (152.7, -5.0), (152.50, -4.40), (152.32, -4.24)]
# Port Moresby invasion convoy (Abe, Kajioka)
CV1 = [RABAUL, *RAB_OUT, (152.6, -4.8), (152.9, -6.2), (152.5, -8.2)]
CV2 = [(152.5, -8.2), (152.2, -9.4), CONVOY_7MAY]
CV3 = [CONVOY_7MAY, (152.4, -10.0), (152.2, -9.0)]
CV4 = [(152.2, -9.0), (152.6, -8.8), (153.2, -8.8), (153.5, -9.1)]
CV5 = [(153.5, -9.1), (153.0, -6.5), (152.7, -5.0), *RAB_OUT[::-1], RABAUL]
# US Task Force 17 (Fletcher)
UF0 = TF17_1MAY
UF1 = [UF0, (161.3, -15.1), (160.6, -14.0), TF17_TULAGI]
UF2 = [TF17_TULAGI, (159.5, -13.5), RV_5MAY, (158.4, -15.2), TF17_6MAY_EVE]
UF3 = [TF17_6MAY_EVE, (156.3, -14.0), TF17_7MAY]
UF4 = [TF17_7MAY, (153.8, -13.9)]
UF5 = [(153.8, -13.9), (154.4, -13.9)]
UF6 = [(154.4, -13.9), (155.2, -15.5)]    # Lexington sinks at 15 15 S 155 35 E; TF 17 retires south-west
UF7 = [(155.2, -15.5), (159.0, -19.0), (162.5, -23.8), (167.8, -24.5)]
# Crace's cruiser group (Task Group 17.3)
UC1 = [(154.4, -13.0), (153.4, -12.8)]
UC2 = [(153.4, -12.8), (152.5, -12.1)]     # attacked 78 nmi on 175 from Deboyne
UC3 = [(152.5, -12.1), (149.74, -12.07)]   # about 220 nmi south-east of Port Moresby
UC4 = [(149.74, -12.07), (149.8, -16.5), CID]
# Halsey's Task Force 16, north from the Efate area, east of the Vanuatu islands
H0 = (168.45, -17.3)
UH1 = [H0, (168.8, -16.8), (168.65, -15.0), (168.5, -13.0), HALSEY_15MAY]

JAPAN = ("Empire of Japan", "Q188712")
USA = ("United States", "Q30")
AUS = ("Australia", "Q408")
PAPUA = ("Territory of Papua", "Q530560")
SOLOMONS = ("British Solomon Islands", "Q13410267")


def build() -> dict:
    st = Story()

    # 1 ── Operation Mo
    st.step("operation-mo", "Operation Mo takes shape", "28 April - 2 May 1942", """
        Japan meant to seize Tulagi in the southern Solomons and then land about 5,000 troops at Port Moresby,
        the Allied base on the south coast of New Guinea. Admiral Inoue would direct it from Rabaul. The light
        carrier Shoho and four heavy cruisers under Goto were to cover both landings. Takagi's fleet carriers
        Shokaku and Zuikaku left Truk on 1 May to hunt any Allied ships that came to answer. American
        codebreakers had already read enough of the plan to send Fletcher's Yorktown group into the Coral Sea,
        where it met Fitch's Lexington group on 1 May.""",
            date=when(1942, 4, 28, end=(1942, 5, 2)),
            camera={"center": [155.0, -3.0], "zoom": 3.9},
            entities=[ent(*JAPAN, role="launched Operation Mo", show=True),
                      ent(*USA, role="sent two carrier groups", show=True),
                      ent(*AUS, role="supplied cruisers and bases", show=True),
                      ent("Shigeyoshi Inoue", "Q713497", role="commanded Operation Mo"),
                      ent("Aubrey Fitch", "Q2870631", role="commanded Task Force 11 with Lexington")])
    st.state("rabaul", active=True)
    st.state("truk", active=True)
    st.state("port-moresby", active=True)
    st.state("jc-route", active=True, line=chain(JC1))
    st.put("jp-carriers", start=list(TRUK), at=list(JC1[-1]), move="sail", via=JC1[1:-1])
    conj(st)
    st.put("jp-cover", start=list(G0), at=list(G0))
    st.put("jp-tulagi", start=list(offset(RABAUL, east=-25_000, north=15_000)), at=list(offset(RABAUL, east=-25_000, north=15_000)))
    st.put("jp-convoy", start=list(offset(RABAUL, east=25_000, north=-20_000)), at=list(offset(RABAUL, east=25_000, north=-20_000)))
    st.put("us-tf17", start=list(UF0), at=list(UF0))
    st.note(UF0, "TF 17 and TF 11 unite, 1 May", "event")

    # 2 ── Tulagi
    st.step("tulagi-landing", "Tulagi is occupied", "3 May 1942", """
        On 3 May Rear Admiral Shima's small force landed about 400 naval troops on Tulagi. The little garrison of
        Australian commandos and a RAAF reconnaissance unit had pulled out just before Shima arrived, so nothing
        opposed the landing, and the Japanese began building a seaplane and communications base at once. Aircraft
        from Shoho covered the landing until early afternoon. Fletcher heard of the move at 17:00 and turned Task
        Force 17 towards Guadalcanal at 27 knots to strike the next morning.""",
            date=when(1942, 5, 3),
            camera={"center": [157.5, -7.0], "zoom": 5.0},
            entities=[ent(*SOLOMONS, role="protectorate whose Tulagi was seized", show=True),
                      ent(*JAPAN, role="occupied Tulagi", show=True),
                      ent("Frank Jack Fletcher", "Q314868", role="US carrier commander")])
    st.state("tulagi", active=True, state="captured", by="japan")
    st.state("jc-route", line=chain(JC1))
    st.state("tl-route", active=True, line=chain(TL))
    st.put("jp-tulagi", at=list(TULAGI), move="sail", via=TL[1:-1])
    conj(st)
    st.put("jp-cover", at=list(G1[-1]), move="sail", via=G1[1:-1])
    conj(st)
    st.state("cover-route", active=True, line=chain(G1))
    st.put("us-tf17", at=list(UF1[2]), move="sail", via=[list(UF1[1])])
    conj(st)

    # 3 ── Yorktown strikes
    st.step("tulagi-strike", "Yorktown strikes Tulagi", "4 May 1942", """
        From about 100 nautical miles south of Guadalcanal, Yorktown launched three strikes of 60 aircraft in all
        against Shima's ships off Tulagi. They caught the invaders by surprise: the destroyer Kikuzuki and three
        minesweepers went down, several other ships were damaged and four seaplanes were destroyed. The
        Americans lost one torpedo bomber and two fighters, and the crews were rescued. Fletcher withdrew south
        that evening. Takagi, refuelling to the north, broke off and searched the wrong sea, east of the Solomons.""",
            date=when(1942, 5, 4),
            camera={"center": [158.5, -8.0], "zoom": 5.0},
            entities=[ent(*USA, role="Yorktown's strike", show=True),
                      ent(*JAPAN, role="lost ships at Tulagi", show=True),
                      ent("Takeo Takagi", "Q508287", role="led the Carrier Strike Force")])
    st.state("kikuzuki", active=True, state="destroyed")
    st.state("tulagi", active=True, state="captured", by="japan")
    st.state("jc-route", line=chain(JC1, JC2))
    st.state("uf-route", active=True, line=chain(UF1))
    st.put("jp-carriers", at=list(JC2[-1]), move="sail", via=JC2[1:-1])
    conj(st)
    st.put("us-tf17", at=list(TF17_TULAGI), move="sail")
    conj(st)

    # 4 ── hunting
    st.step("search-5-6", "Two fleets close blind", "5-6 May 1942", """
        On 5 May Fletcher joined his task forces at 15 S, 160 E, and codebreaking told him the Port Moresby
        landing was set for 10 May. Takagi's carriers slipped round San Cristobal and between Guadalcanal and
        Rennell Island into the Coral Sea. The invasion convoy left Rabaul for Port Moresby on 4 May and Goto's
        cruisers came down from the north. By evening on 6 May the two carrier forces were only about 70 nautical
        miles apart, and neither knew it. Fletcher sent the oiler Neosho south, to a fixed rendezvous.""",
            date=when(1942, 5, 5, end=(1942, 5, 6)),
            camera={"center": [156.0, -11.0], "zoom": 4.6},
            entities=[ent(*AUS, role="Crace's cruisers joined the carriers", show=True),
                      ent("Douglas MacArthur", "Q127417", role="B-17 reports from Australia"),
                      ent("John Gregory Crace", "Q2468589", role="commanded the Allied cruiser group")])
    st.state("neosho", active=True, state="held")
    st.state("jc-route", line=chain(JC1, JC2, JC3))
    st.state("uf-route", line=chain(UF1, UF2))
    st.state("cv-route", active=True, line=chain(CV1))
    st.state("cover-route", line=chain(G1, G2))
    st.put("jp-carriers", at=list(JC3[-1]), move="sail", via=JC3[1:-1])
    conj(st)
    st.put("us-tf17", at=list(UF2[-1]), move="sail", via=UF2[1:-1])
    conj(st)
    st.put("us-crace", start=list(offset(RV_5MAY, east=-30_000, north=-15_000)), at=list(offset(UF2[-1], east=-35_000, north=20_000)), move="sail", via=[list(offset(UF2[-2], east=-30_000, north=-5_000))])
    conj(st)
    st.put("jp-convoy", at=list(CV1[-1]), move="sail", via=CV1[1:-1])
    conj(st)
    st.put("jp-cover", at=list(G2[-1]), move="sail", via=G2[1:-1])
    conj(st)

    # 5 ── Neosho and Sims
    st.step("neosho", "A tanker mistaken for a carrier", "7 May 1942, morning", """
        At 06:25 Fletcher sent Crace's cruisers to block the Jomard Passage, without air cover. Japanese scouts
        then reported one carrier and a cruiser south of Takagi. They had found only the oiler Neosho and the
        destroyer Sims. Hara launched 78 aircraft at them, and the strike spent two hours searching before the
        error came out. The 36 dive bombers then hit the pair: Sims broke in two and sank, and Neosho, struck by
        seven bombs, drifted for days. Takagi now knew the American carriers lay between him and the convoy.""",
            date=when(1942, 5, 7),
            camera={"center": [155.5, -13.5], "zoom": 5.0},
            entities=[ent("Chuichi Hara", "Q2475730", role="Japanese carrier air commander"),
                      ent(*USA, role="lost Sims and Neosho", show=True)])
    st.state("neosho", active=True, state="burning")
    st.state("uf-route", line=chain(UF1, UF2, UF3))
    st.state("jc-route", line=chain(JC1, JC2, JC3, JC4))
    st.put("us-tf17", at=list(UF3[-1]), move="sail", via=UF3[1:-1])
    conj(st)
    st.put("us-crace", at=list(UC1[-1]), move="sail", via=[list(offset(TF17_7MAY, east=-5_000, north=20_000))])
    conj(st)
    st.put("jp-carriers", at=list(JC4[-1]))

    # 6 ── Shoho
    st.step("shoho", "Scratch one flat top", "7 May 1942, late morning", """
        Fletcher mistook a garbled sighting for the main carrier force and sent 93 aircraft north-west. They
        found the light carrier Shoho off Misima Island. Lexington's group hit her with two bombs and five
        torpedoes, and Yorktown's struck the burning carrier at 11:00. Shoho sank at 11:35, and only 203 of her
        834 men were saved; the Americans lost three aircraft. A Lexington pilot radioed the prearranged signal
        'Scratch one flat top'. Fearing more air attacks, Goto took his warships away to the north.""",
            date=when(1942, 5, 7),
            camera={"center": [153.5, -10.5], "zoom": 5.6},
            entities=[ent("Aritomo Goto", "Q713483", role="commanded the covering group"),
                      ent(*PAPUA, role="the territory the convoy was bound for", show=True)])
    st.state("shoho", active=True, state="destroyed")
    st.state("cv-route", line=chain(CV1, CV2))
    st.state("cover-route", line=chain(G1, G2, G3))
    st.put("jp-cover", at=list(G3[-1]), move="sail", via=G3[1:-1])
    conj(st)
    st.put("jp-convoy", at=list(CV2[-1]), move="sail", via=CV2[1:-1])
    conj(st)
    st.state("battle-area", active=True, area=hull((152.0, -9.0), (158.5, -13.0), (156.0, -16.0), (152.0, -12.8), km=40))

    # 7 ── afternoon
    st.step("confusion", "A day of false reports", "7 May 1942, afternoon and night", """
        Fletcher held back a second strike because he still did not know where the other carriers were. Inoue
        ordered the convoy north. Land-based bombers from Rabaul attacked Crace's ships, claimed a battleship
        sunk and did only light damage. Crace radioed that he could not complete his mission without air cover
        and drew off to about 220 nautical miles south-east of Port Moresby. Late in the afternoon Takagi sent
        27 aircraft after a false report. Guided by radar, eleven Wildcats shot down eight of them, and in the
        dark several returning dive bombers circled the American carriers to land before the destroyers'
        gunfire drove them away.""",
            date=when(1942, 5, 7),
            camera={"center": [154.0, -11.5], "zoom": 5.0},
            entities=[ent("John Gregory Crace", "Q2468589", role="his cruisers were bombed from Rabaul"),
                      ent("Shigeyoshi Inoue", "Q713497", role="ordered the convoy north")])
    st.state("uf-route", line=chain(UF1, UF2, UF3, UF4))
    st.state("jc-route", line=chain(JC1, JC2, JC3, JC4, JC5))
    st.put("jp-convoy", at=list(CV3[-1]), move="sail", via=CV3[1:-1])
    conj(st)
    st.put("jp-cover", at=list(G4[-1]), move="sail", via=[[153.0, -9.3]])
    conj(st)
    st.put("jp-carriers", at=list(JC5[-1]), move="sail", via=JC5[1:-1])
    conj(st)
    st.put("us-tf17", at=list(UF4[-1]))
    st.put("us-crace", at=list(UC3[-1]), move="sail", via=[[153.0, -12.5], list(UC2[-1])])
    conj(st)
    st.note(UC2[-1], "Crace bombed from the air, little damage", "event")

    # 8 ── 8 May: the Japanese carriers
    st.step("carrier-duel-1", "The carriers find each other", "8 May 1942, morning", """
        Dawn searches on 8 May found both sides at about 210 nautical miles. Shokaku and Zuikaku put up 69
        aircraft; Yorktown and Lexington launched separate strikes. Zuikaku was hidden under a rain squall, and
        the two Lexington bombers that found her missed, so the blows fell on Shokaku. Two bombs from Yorktown
        and one from Lexington wrecked her flight deck, killing or wounding 223 men, and she could not operate
        aircraft. All the American torpedoes missed. At 12:10 Shokaku withdrew to the north-east with two
        destroyers.""",
            date=when(1942, 5, 8),
            camera={"center": [154.3, -12.2], "zoom": 5.4},
            entities=[ent("Takeo Takagi", "Q508287", role="Japanese carrier force commander", show=False)])
    st.state("jc-route", line=chain(JC1, JC2, JC3, JC4, JC5, JC6))
    st.state("uf-route", line=chain(UF1, UF2, UF3, UF4, UF5))
    st.put("jp-carriers", at=list(JC6[-1]), move="sail", via=[[155.0, -10.8]])
    conj(st)
    st.put("us-tf17", at=list(UF5[-1]))
    st.put("us-crace", at=list(UC3[-1]))
    st.put("jp-cover", at=list(G5[-1]))
    st.put("jp-convoy", at=list(CV4[-1]))

    # 9 ── Lexington
    st.step("lexington", "Lexington is lost", "8 May 1942, midday to evening", """
        Japanese torpedo and dive bombers reached the American carriers at 11:13. Four torpedo planes missed
        Yorktown, but a pincer attack put two torpedoes into the larger Lexington, and a bomb struck Yorktown's
        flight deck and killed or wounded 66 men. Lexington's fires seemed under control until sparks ignited
        gasoline fumes at 12:47, followed by further explosions. The crew abandoned ship from 17:07 and the
        destroyer Phelps sank her at 19:52. 216 of her crew and 36 aircraft went down with her.""",
            date=when(1942, 5, 8),
            camera={"center": [155.0, -13.5], "zoom": 5.6},
            entities=[ent(*USA, role="lost the carrier Lexington", show=True)])
    st.state("lexington", active=True, state="destroyed")
    st.state("uf-route", line=chain(UF1, UF2, UF3, UF4, UF5, UF6))
    st.put("us-tf17", at=list(UF6[-1]), move="sail")
    conj(st)
    st.put("us-crace", at=list(UC3[-1]))
    st.note(LEXINGTON, "Lexington scuttled, 19:52", "death")

    # 10 ── retreat
    st.step("withdrawal", "Both sides withdraw", "9-11 May 1942", """
        Believing two undamaged enemy carriers remained, Fletcher withdrew: on 9 May Task Force 17 left the
        Coral Sea south of New Caledonia, and Nimitz ordered Yorktown back to Pearl Harbor. Crace, who had not
        been told, held on until 10 May and then steered for Cid Harbor, south of Townsville. Inoue had already
        recalled the invasion convoy to Rabaul. On Yamamoto's orders he sent Takagi back to hunt the Allied
        ships, but Takagi, after refuelling, found nothing and turned back on 10 May. On 11 May a destroyer
        rescued the survivors of Neosho and Sims and sank the tanker by gunfire. Port Moresby was not invaded.""",
            date=when(1942, 5, 9, end=(1942, 5, 11)),
            camera={"center": [154.0, -15.0], "zoom": 4.2},
            entities=[ent("Townsville", "Q190021", role="Crace anchored south of it, at Cid Harbor"),
                      ent("Port Moresby", "Q36526", role="spared the landing", show=False)])
    st.state("neosho", active=True, state="destroyed")
    st.state("townsville", active=True)
    st.state("noumea", active=True)
    st.state("uf-route", line=chain(UF1, UF2, UF3, UF4, UF5, UF6, UF7))
    st.state("cv-route", line=chain(CV1, CV2, CV3, CV4, CV5))
    st.state("battle-area", active=False)
    st.put("us-tf17", at=list(UF7[-1]), move="sail", via=UF7[1:-1])
    conj(st)
    st.put("us-crace", at=list(UC4[-1]), move="sail", via=UC4[1:-1])
    conj(st)
    st.put("jp-convoy", at=list(RABAUL), move="sail", via=CV5[1:-1])
    conj(st)
    st.put("jp-cover", at=list(G6[-1]), move="sail", via=G6[1:-1])
    conj(st)
    st.put("jp-carriers", at=list(JC7[-1]), move="sail", via=[[154.0, -9.0]])
    conj(st)

    # 11 ── RY and the feint
    st.step("operation-ry", "Halsey's feint", "12-19 May 1942", """
        Japan still went on with Operation RY, the landing on Nauru and Ocean Island. Its flagship, the
        minelayer Okinoshima, was sunk by the submarine S-42 on 12 May, and the landings slipped to 17 May.
        Halsey's Task Force 16 headed north from near Efate on 13 May to contest them; next day Nimitz, who now
        knew of the coming Midway operation, ordered Halsey to let Japanese scouts see him and then return to
        Pearl Harbor. On 15 May a reconnaissance aircraft from Tulagi sighted it, and Inoue, fearing a carrier
        raid on his exposed ships, cancelled RY and sent everything back to Rabaul and Truk. Zuikaku put in at
        Truk that day.""",
            date=when(1942, 5, 12, end=(1942, 5, 19)),
            camera={"center": [160.0, -8.5], "zoom": 3.7},
            entities=[ent(*JAPAN, role="cancelled Operation RY", show=True),
                      ent("Battle of Midway", "Q173034", role="the battle both sides now prepared for"),
                      ent("Pacific War", "Q184425", role="theatre of war")])
    st.state("okinoshima", active=True, state="destroyed")
    st.state("efate", active=True)
    st.state("th-route", active=True, line=chain(UH1))
    st.put("us-tf16", start=list(H0), at=list(UH1[-1]), move="sail", via=UH1[1:-1])
    conj(st)
    st.state("jc-route", line=chain(JC1, JC2, JC3, JC4, JC5, JC6, JC7, JC8))
    st.put("jp-carriers", at=list(TRUK), move="sail", via=JC8[1:-1])
    conj(st)

    # 12 ── consequences
    st.step("aftermath", "The cost reckoned", "17-21 May 1942", """
        Shokaku reached Kure in Japan on 17 May, nearly capsizing in a storm on the way, and Zuikaku followed on 21 May.
        Japan's Naval General Staff estimated two to three months to repair Shokaku and replenish both carriers'
        air groups, so neither could sail for Midway. Yorktown, given only three days of repairs at Pearl Harbor,
        would. Tactically the Japanese sank more tonnage; strategically the seaborne invasion of Port Moresby was
        averted, and Yorktown's presence and the two Japanese carriers' absence helped bring the navies to near
        parity in aircraft at Midway a month later.""",
            date=when(1942, 5, 17, end=(1942, 5, 21)),
            camera={"center": [153.0, 2.0], "zoom": 4.0},
            entities=[ent("Battle of Midway", "Q173034", role="the battle that followed"),
                      ent(*JAPAN, role="carriers withdrawn for repairs", show=True)])
    st.state("th-route", active=False)
    st.hide("us-tf16")
    st.hide("us-tf17")
    st.hide("us-crace")
    st.note(offset(TRUK, east=350_000, north=-500_000), "Shokaku to Kure 17 May; Zuikaku via Truk to Kure 21 May", "event")

    features = [
        city("rabaul", RABAUL, "Rabaul", name="Rabaul", kind="port"),
        city("truk", TRUK, "Truk", name="Truk", kind="port"),
        city("tulagi", TULAGI, "Tulagi", name="Tulagi", kind="port"),
        city("port-moresby", PMORESBY, "Port Moresby", name="Port Moresby", qid="Q36526", kind="port"),
        city("townsville", TOWNSVILLE, "Townsville", name="Townsville", qid="Q190021", kind="port"),
        city("noumea", NOUMEA, "Noumea", name="Noumea", kind="port"),
        city("efate", EFATE, "Efate", name="Efate", kind="port"),
        site("kikuzuki", KIKUZUKI, "Destroyer Kikuzuki sunk, 4 May", "Kikuzuki", None),
        site("shoho", SHOHO, "Shoho sunk, 7 May", "Shoho", None),
        site("neosho", NEOSHO, "Neosho, drifting after the attack", "Neosho", None),
        site("lexington", LEXINGTON, "Lexington lost, 8 May", "Lexington", None),
        site("okinoshima", OKINOSHIMA, "Okinoshima sunk, 12 May", "Okinoshima", None),
        march("jc-route", "Takagi's carriers (reconstructed)", sea_chain(JC1, JC2, JC3, JC4, JC5, JC6, JC7, JC8), route_kind="campaign", side="japan"),
        march("tl-route", "Tulagi invasion force", sea_chain(TL), route_kind="campaign", side="japan"),
        march("cover-route", "Goto's covering group (reconstructed)", sea_chain(G1, G2, G3), route_kind="campaign", side="japan"),
        march("cv-route", "Port Moresby convoy (reconstructed)", sea_chain(CV1, CV2, CV3, CV4, CV5), route_kind="campaign", side="japan"),
        march("uf-route", "Fletcher's Task Force 17 (reconstructed)", sea_chain(UF1, UF2, UF3, UF4, UF5, UF6, UF7), route_kind="campaign", side="allies"),
        march("th-route", "Halsey's Task Force 16 (reconstructed)", sea_chain(UH1), route_kind="campaign", side="allies"),
        region("battle-area", "front", "Carrier battle area, 7-8 May", hull((152.0, -9.0), (158.5, -13.0), (156.0, -16.0), (152.0, -12.8), km=40), side="allies"),
    ]
    return st.doc(
        schema=3, slug="battle-of-the-coral-sea", kind="campaign",
        entity={"name": "Battle of the Coral Sea", "wikidata": "Q207165"},
        title="Battle of the Coral Sea, May 1942", date_label="28 April - 21 May 1942", year=1942,
        period={"start": {"year": 1942, "month": 4}, "end": {"year": 1942, "month": 5}},
        camera={"center": [155.5, -10.5], "zoom": 4.4},
        intro="""In the spring of 1942 Japan planned to take Tulagi in the Solomons and then Port Moresby, the Allied
        foothold on New Guinea within bomber range of northern Australia. Operation Mo gave Admiral Inoue a light
        carrier, two fleet carriers and an invasion convoy. American codebreakers read enough of the plan to send
        Rear Admiral Fletcher's two carriers, with an Australian-American cruiser group under Crace, into the Coral
        Sea. From 4 to 8 May the two sides fought the first naval battle in which the ships never sighted or fired on
        one another, and the first between aircraft carriers. The map follows each force from the build-up and the
        Tulagi landing through the sinking of Shoho, the chase of a tanker mistaken for a carrier, the carrier duel
        of 8 May and the retreats, to the feint that closed the campaign.""",
        outcome="The Port Moresby landing was turned back and Japan lost Shoho; the Allies lost Lexington. Shokaku and Zuikaku were unfit for Midway.",
        uncertainty="""Routes are reconstructed between the positions the article quotes: the fleets' tracks before
        4 May (the Carrier Strike Force's path from Truk, the covering group's passage between Bougainville and
        Choiseul, the invasion convoy's course towards the Jomard Passage), Crace's course on 7-10 May and the
        shaded carrier battle area. The article's own positions do not always agree: it puts the Japanese
        carriers at dawn on 8 May both 100 nautical miles east of Rossel Island and at 10 25 S, 154 05 E (the map
        uses the coordinates), and many sighting reports on 7 May were wrong. Operation RY's position for Halsey's
        Task Force 16 on 15 May is inferred from a distance east of the Solomons. Aircraft figures differ between
        sources: Japanese aircraft losses are given as 69 to 97.""",
        legend=[{"swatch": "#b91c1c", "label": "Japanese forces and tracks", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Allied forces and tracks", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Carrier battle area", "style": "fill"}],
        sources=[{"title": "Battle of the Coral Sea - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Coral_Sea", "kind": "web"}],
        sides=[{"id": "japan", "name": "Japan", "color": "#b91c1c", "polity": {"name": JAPAN[0], "wikidata": JAPAN[1]}},
               {"id": "allies", "name": "United States and Australia", "color": "#1d4ed8", "polity": {"name": USA[0], "wikidata": USA[1]}}],
        units=[{"id": "jp-carriers", "side": "japan", "kind": "fleet", "label": "Takagi's carrier force"},
               {"id": "jp-cover", "side": "japan", "kind": "fleet", "label": "Goto's covering group"},
               {"id": "jp-tulagi", "side": "japan", "kind": "fleet", "label": "Shima's Tulagi force"},
               {"id": "jp-convoy", "side": "japan", "kind": "fleet", "label": "Port Moresby convoy"},
               {"id": "us-tf17", "side": "allies", "kind": "fleet", "label": "Fletcher's Task Force 17"},
               {"id": "us-crace", "side": "allies", "kind": "fleet", "label": "Crace's cruiser group"},
               {"id": "us-tf16", "side": "allies", "kind": "fleet", "label": "Halsey's Task Force 16"}],
        features=features,
    )
