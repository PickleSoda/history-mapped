"""Matthew Flinders' charting of Australia, 1798-1803 — map story builder (schema 3, exploration).
Sources: the Wikipedia article on Matthew Flinders, read through `brief` and `research`.
Anchors: Sydney, Mauritius, Cape Leeuwin, Port Lincoln, Kangaroo Island, Port Phillip, Cape Pillar, Sandy Cape,
Whitsunday Islands, Cape York, Wreck Reef from P625 or place search. Reconstructed: every track between the named
landfalls (open-water waypoints), the Gulf of Carpentaria and west-coast legs, and the Cumberland's passage."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain

SYDNEY = (151.21, -33.86)
FURNEAUX = (148.55, -40.0)  # off the east side of the Furneaux Group
CAPE_PILLAR = (148.01, -43.22)
MORETON = (153.1, -27.26)
MORETON_BAY = (153.2, -27.25)  # route waypoint in the bay, off Woody Point
HERVEY = (152.9, -25.0)
SPITHEAD = (-1.1, 50.77)
CAPE_TOWN = (18.42, -33.87)  # Table Bay
LEEUWIN = (115.14, -34.38)
LEEUWIN_SEA = (114.95, -34.5)  # off Cape Leeuwin
KGS = (117.97, -35.05)
PT_LINCOLN = (135.86, -34.72)
KANGAROO = (137.9, -35.55)
ENCOUNTER = (138.6, -35.68)
PT_PHILLIP = (144.65, -38.28)
SANDY = (153.5, -24.7)
WHITSUNDAY = (149.3, -20.1)
MURRAY_IS = (144.05, -9.92)
CAPE_YORK = (142.53, -10.69)
PELLEW = (137.2, -15.25)  # off the Sir Edward Pellew Group
BLUE_MUD = (136.1, -13.5)
WILBERFORCE = (136.58, -11.9)
WILBERFORCE_SEA = (136.75, -11.75)  # off Cape Wilberforce
KUPANG = (123.57, -10.17)
MIDDLE_IS = (123.2, -34.15)
WRECK = (155.33, -22.18)
PORT_LOUIS = (57.5, -20.16)
# Marker points on the named places (route waypoints above stay off the coast).
SANDY_CAPE = (153.26, -24.7)
WHITSUNDAY_IS = (148.93, -20.3)
KI_MARK = (137.88, -35.76)
MEMORY_COVE = (135.99, -34.96)

BRIT1 = ("Kingdom of Great Britain", "Q161885")
BRIT2 = ("United Kingdom of Great Britain and Ireland", "Q174193")

L_NORFOLK = [SYDNEY, (151.6, -34.2), (150.5, -37.6), (149.6, -39.2), FURNEAUX, (148.2, -39.4), (147.4, -39.9),
             (147.2, -40.6), (146.0, -40.45), (145.3, -40.3), (144.55, -40.4), (144.4, -41.3), (145.0, -42.6),
             (145.9, -43.75), (146.9, -43.8), (147.8, -43.45), (148.3, -43.0), (148.5, -42.3), (149.0, -41.0), FURNEAUX]
L_BACK = [FURNEAUX, (150.0, -38.3), (151.5, -35.0), (151.5, -33.9), SYDNEY]  # reconstructed return to Sydney
NSW_COAST = [SYDNEY, (151.5, -33.9), (152.9, -32.6), (153.5, -30.5), (153.9, -28.6), (153.75, -27.9), (153.65, -27.2)]
L_HERVEY = NSW_COAST + [(153.5, -26.9), (153.3, -27.05), MORETON_BAY, (153.3, -27.05), (153.5, -26.9), SANDY,
                        (153.2, -24.55), HERVEY]
L_OUT = [SPITHEAD, (-0.95, 50.62), (-1.4, 50.45), (-5.6, 49.5), (-10.5, 44.5), (-15.0, 36.0), (-27.0, 20.0),
         (-26.0, 8.0), (-10.0, -25.0), CAPE_TOWN, (18.2, -33.8), (18.15, -34.45), (20.0, -35.2), (60.0, -40.0),
         (105.0, -37.5), LEEUWIN_SEA]
L_SOUTH1 = [LEEUWIN_SEA, (116.5, -35.3), (118.1, -35.2), KGS]
L_SOUTH2 = [KGS, (122.5, -34.6), (130.0, -33.4), (134.5, -34.5), PT_LINCOLN, (136.7, -35.4), KANGAROO]
L_SOUTH3 = [KANGAROO, (138.2, -35.9), ENCOUNTER]
L_SOUTH4 = [ENCOUNTER, (139.6, -37.3), (141.0, -38.7), (143.5, -39.2), PT_PHILLIP]
L_SOUTH5 = [PT_PHILLIP, (144.63, -38.45), (146.4, -39.5), (150.2, -37.7), (151.8, -34.5), SYDNEY]
L_NORTH1 = NSW_COAST + [SANDY, (152.6, -23.4), (150.6, -21.2), WHITSUNDAY]
L_NORTH2 = [WHITSUNDAY, (148.5, -19.0), (147.8, -15.5), (145.5, -12.2), MURRAY_IS, (142.8, -10.4)]
L_GULF = [(142.8, -10.4), (142.4, -10.45), (141.9, -10.45), (141.6, -11.0), (141.4, -12.5), (140.6, -15.0),
          (139.9, -16.2), (138.6, -16.25), (137.6, -15.9), PELLEW, (136.7, -14.6), (137.4, -14.3), (137.3, -13.6),
          (136.6, -13.5), BLUE_MUD, (136.6, -13.4), (136.85, -12.9), (137.1, -12.3), (136.95, -11.98), WILBERFORCE_SEA]
L_WEST = [WILBERFORCE_SEA, (137.0, -11.3), (136.9, -10.8), (132.5, -10.75), (130.0, -10.8), (124.5, -10.55),
          (123.75, -10.45), (123.35, -10.38), (122.9, -10.25), (123.45, -10.05), KUPANG, (123.45, -10.05),
          (122.9, -10.25), (118.0, -17.5), (113.6, -22.0), (112.9, -24.3), (112.6, -26.0), (113.0, -27.6),
          (114.2, -33.0), LEEUWIN_SEA]
L_HOME = [LEEUWIN_SEA, (116.5, -35.3), (118.0, -35.3), MIDDLE_IS, (130.0, -33.4), (137.0, -36.6), (139.5, -37.5),
          (141.0, -38.7), (143.5, -39.2), (146.4, -39.5), (150.2, -37.7), (151.8, -34.5), SYDNEY]
L_WRECK = [SYDNEY, (151.5, -33.9), (152.9, -32.7), (154.5, -28.0), WRECK]
L_CUMB = L_WRECK + [(147.8, -15.5), (145.5, -12.2), (142.8, -10.4),
          (135.0, -10.8), (131.0, -10.6), (125.0, -12.5), (110.0, -18.5), (85.0, -22.0), (65.0, -21.0), PORT_LOUIS]


def build() -> dict:
    st = Story()
    gb = lambda p: [ent(*p, role="sponsor of the survey", show=True)]

    st.step("norfolk", "Norfolk round Van Diemen's Land", "1798", """Lieutenant Flinders was given the sloop Norfolk with orders to sail beyond the Furneaux Islands and, if a strait opened, to pass through it and come home by the south end of Van Diemen's Land. He and his friend George Bass, with a few crew, worked along the uncharted north and west coasts, rounded Cape Pillar and returned to the Furneaux group. That proved the land to be an island and the water between it and the mainland a strait. It was named for Bass, and the biggest island in it later took Flinders' name.""",
            date=when(1798), camera={"center": [149.0, -39.0], "zoom": 4.6},
            entities=gb(BRIT1) + [ent("George Bass", "Q734298", role="surgeon and companion")])
    st.state("route", active=True, line=sea_chain(L_NORFOLK))
    st.state("sydney", active=True)
    st.state("capepillar", active=True)
    st.put("norfolk", start=list(SYDNEY), at=list(FURNEAUX), move="explore", via=L_NORFOLK[1:-1])
    conj(st)

    st.step("hervey", "Norfolk to Moreton Bay and Hervey Bay", "July–August 1799", """With Bass back in Britain, Flinders took his brother Samuel and the Aboriginal man Bungaree in Norfolk, leaving Sydney on 8 July 1799 and reaching Moreton Bay six days later. He rowed ashore at Woody Point and named a point nearby Redcliffe for its red cliffs. On 15 July, at the southern tip of Bribie Island, a thrown spear ended with a local man wounded by gunfire. He explored what he called the Pumice Stone River and climbed Beerburrum with Bungaree and two others. Flinders went on north as far as Hervey Bay, then turned back and was in Sydney again on 20 August.""",
            date=when(1799, 7, end=(1799, 8)), camera={"center": [152.5, -28.0], "zoom": 5.2},
            entities=gb(BRIT1) + [ent("Bungaree", "Q1009426", role="Aboriginal companion")])
    st.state("route", line=sea_chain(L_NORFOLK, L_BACK, L_HERVEY))
    st.state("moreton", active=True)
    st.hide("norfolk")
    st.put("norfolk", start=list(SYDNEY), at=list(HERVEY), move="explore", via=L_HERVEY[1:-1])
    conj(st)
    st.note(MORETON, "Moreton Bay reached, 14 July", "label")

    st.step("investigator", "Investigator leaves England", "July–December 1801", """In March 1800 Flinders sailed for Britain in Reliance. There Joseph Banks used his influence with Earl Spencer to persuade the Admiralty to back a survey of the coast of New Holland. In January 1801 Flinders was given command of Investigator, a 334-ton sloop, and the next month he was promoted to commander. She sailed from Spithead on 18 July 1801 with the botanist Robert Brown, the landscape artist William Westall, the botanical artist Ferdinand Bauer and, as midshipman, John Franklin, his cousin by marriage. She called at the Cape of Good Hope and by early December was off Cape Leeuwin, in the south-west corner of the continent.""",
            date=when(1801, 7, end=(1801, 12)), camera={"center": [55.0, -5.0], "zoom": 1.7},
            entities=gb(BRIT2) + [ent("Joseph Banks", "Q153408", role="patron of the voyage"),
                                  ent("John Franklin", "Q2655", role="midshipman")])
    st.state("route", line=sea_chain(L_OUT))
    st.hide("norfolk")
    st.state("spithead", active=True)
    st.put("investigator", start=list(SPITHEAD), at=list(LEEUWIN_SEA), move="sail", via=L_OUT[1:-1])
    conj(st)

    st.step("leeuwin", "Cape Leeuwin and King George Sound", "December 1801–January 1802", """Flinders reached and named Cape Leeuwin on 6 December 1801 and began surveying the southern coast eastwards. The ship anchored in King George Sound and stayed about a month. The local people at first signalled the strangers to go back where they had come from, but relations improved so far that one man joined the marines at musket drill. In nearby Oyster Harbour the party found a copper plate left a year earlier by Captain Christopher Dixson of the Elligood.""",
            date=when(1801, 12, end=(1802, 1)), camera={"center": [118.0, -34.5], "zoom": 5.4},
            entities=gb(BRIT2))
    st.state("route", line=sea_chain(L_OUT, L_SOUTH1))
    st.state("leeuwin", active=True)
    st.state("kgs", active=True)
    st.put("investigator", at=list(KGS), move="explore", via=L_SOUTH1[1:-1])

    st.step("lincoln", "Port Lincoln and Kangaroo Island", "February–March 1802", """Sailing east along the Great Australian Bight, Flinders approached Port Lincoln, which he named after his home county. On the way eight men were lost when their cutter capsized as they tried to return to the ship from the mainland; he named nearby Memory Cove in their honour. On 21 March the party reached a large island where the kangaroos were so tame the men could walk right up to them. They killed thirty-one, and in gratitude for the meat Flinders named it Kangaroo Island. The seals there were less docile, and one sailor was badly bitten.""",
            date=when(1802, 2, end=(1802, 3)), camera={"center": [136.0, -35.0], "zoom": 5.6},
            entities=gb(BRIT2))
    st.state("route", line=sea_chain(L_OUT, L_SOUTH1, L_SOUTH2))
    st.state("lincoln", active=True)
    st.state("kangaroo", active=True)
    st.put("investigator", at=list(KANGAROO), move="explore", via=L_SOUTH2[1:6])
    conj(st)
    st.note(MEMORY_COVE, "Eight men lost, 21 February (Memory Cove)", "death")

    st.step("encounter", "Encounter with Baudin", "April 1802", """On 8 April 1802, sailing east, Flinders sighted the French corvette Géographe under Nicolas Baudin, who was on a similar expedition for his own government. Both believed their countries were still at war, unaware that the Treaty of Amiens had only just been signed, yet the two men of science exchanged details of their discoveries. Flinders named the bay of the meeting Encounter Bay. Baudin's expedition later produced the Freycinet Map of 1811, which, because of Flinders' long confinement, became the first published map of the whole continent.""",
            date=when(1802, 4), camera={"center": [139.0, -36.2], "zoom": 6.0},
            entities=gb(BRIT2) + [ent("Nicolas Baudin", "Q560680", role="French commander of Géographe")])
    st.state("route", line=sea_chain(L_OUT, L_SOUTH1, L_SOUTH2, L_SOUTH3))
    st.state("encounter", active=True)
    st.put("investigator", at=list(ENCOUNTER), move="explore", via=[L_SOUTH3[1]])
    st.put("geographe", start=[139.0, -35.95], at=[138.75, -35.78], move="sail")
    conj(st)

    st.step("phillip", "Port Phillip and home to Sydney", "April–May 1802", """Continuing along the coast, Flinders surveyed Port Phillip, where Melbourne would later rise. Unknown to him, John Murray in Lady Nelson had explored it only ten weeks before. He climbed Arthur's Seat, found the country pleasing and fertile, and on 1 May climbed the You Yangs, leaving a scroll with the ship's name under a cairn of stones. Short of stores, he sailed on and reached Sydney on 9 May 1802, ending the southern survey after about five months.""",
            date=when(1802, 4, end=(1802, 5)), camera={"center": [146.5, -37.5], "zoom": 5.0},
            entities=gb(BRIT2) + [ent("John Murray", "Q351785", role="had entered Port Phillip first")])
    st.state("route", line=sea_chain(L_OUT, L_SOUTH1, L_SOUTH2, L_SOUTH3, L_SOUTH4, L_SOUTH5))
    st.hide("geographe")
    st.state("phillip", active=True)
    st.put("investigator", at=list(SYDNEY), move="explore", via=L_SOUTH4[1:] + L_SOUTH5[1:-1])

    st.step("queensland", "North along the Queensland coast", "July–October 1802", """After resupplying in Sydney, Flinders sailed again on 22 July 1802, now with Bungaree and with Lady Nelson as supply ship. At Sandy Cape Bungaree mediated a meal of porpoise blubber with the Batjala. At Port Curtis local people threw stones as the party tried to land, and Flinders had muskets fired over their heads. The Great Barrier Reef made progress dangerous, and the unseaworthy Lady Nelson was sent back to Sydney. Investigator left the reef near the Whitsunday Islands and ran north to the Torres Strait, reaching Murray Island on 29 October to trade iron for shell necklaces.""",
            date=when(1802, 7, end=(1802, 10)), camera={"center": [149.0, -18.0], "zoom": 4.2},
            entities=gb(BRIT2) + [ent("Bungaree", "Q1009426", role="joined at Sydney")])
    st.state("route", line=sea_chain(L_OUT, L_SOUTH1, L_SOUTH2, L_SOUTH3, L_SOUTH4, L_SOUTH5, L_NORTH1, L_NORTH2))
    st.state("sandy", active=True)
    st.state("whitsunday", active=True)
    st.state("murray", active=True)
    st.put("investigator", at=[142.8, -10.4], move="explore", via=L_NORTH1[1:] + L_NORTH2[1:-1])
    conj(st)

    st.step("gulf", "Gulf of Carpentaria", "November 1802–February 1803", """Investigator entered the Gulf of Carpentaria on 4 November and charted its shores round to Arnhem Land. At Blue Mud Bay a skirmish while the crew cut timber left one sailor with four spear wounds and two Aboriginal men shot dead. At nearby Caledon Bay Flinders took a fourteen-year-old boy, Woga, captive to force the return of a stolen axe; the axe was not returned, and he freed the boy after a day tied to a tree. On 17 February 1803 near Cape Wilberforce he met a Makassan trepang fleet under Pobasso, who gave him news of the region.""",
            date=when(1802, 11, end=(1803, 2)), camera={"center": [138.5, -13.5], "zoom": 5.0},
            entities=gb(BRIT2))
    st.state("route", line=sea_chain(L_OUT, L_SOUTH1, L_SOUTH2, L_SOUTH3, L_SOUTH4, L_SOUTH5, L_NORTH1, L_NORTH2, L_GULF))
    st.state("bluemud", active=True)
    st.state("wilberforce", active=True)
    st.put("investigator", at=list(WILBERFORCE_SEA), move="explore", via=L_GULF[1:-1])
    conj(st)
    st.note(BLUE_MUD, "Skirmish; two Aboriginal men shot dead", "clash")

    st.step("west", "Across the north and west coasts", "February–June 1803", """While in the Gulf, much of Investigator was found to be rotten, so Flinders chose to finish the circuit without further close survey. He sailed to Timor, hoping in vain to find a replacement ship, then down the western coast and along the south coast again. On this leg he jettisoned two wrought-iron anchors to lighten the ship; divers found them in 1973 at Middle Island in the Recherche Archipelago, and they are now in museums at Port Adelaide and Canberra. The running survey of the north and west coasts he had hoped for was given up.""",
            date=when(1803, 2, end=(1803, 6)), camera={"center": [120.0, -22.0], "zoom": 3.4},
            entities=gb(BRIT2))
    st.state("route", line=sea_chain(L_OUT, L_SOUTH1, L_SOUTH2, L_SOUTH3, L_SOUTH4, L_SOUTH5, L_NORTH1, L_NORTH2, L_GULF, L_WEST, L_HOME))
    st.state("kupang", active=True)
    st.state("anchors", active=True)
    st.put("investigator", at=list(MIDDLE_IS), move="sail", via=L_WEST[1:] + L_HOME[1:3])
    conj(st)

    st.step("condemned", "Sydney: the circuit closed", "9 June 1803", """Investigator reached Sydney on 9 June 1803, having sailed right round the mainland: the first inshore circumnavigation of the continent, though the running survey of the north and west coasts had been given up. A survey of the ship found her not worth repairing in any country, and she was condemned and left as a storeship hulk at Port Jackson. Unable to find another vessel fit to continue his exploration, Flinders decided to sail for Britain as a passenger.""",
            date=when(1803, 6), camera={"center": [140.0, -28.0], "zoom": 3.0},
            entities=gb(BRIT2) + [ent("Sydney", "Q3130", role="end of the circuit", show=False)])
    st.state("route", line=sea_chain(L_OUT, L_SOUTH1, L_SOUTH2, L_SOUTH3, L_SOUTH4, L_SOUTH5, L_NORTH1, L_NORTH2, L_GULF, L_WEST, L_HOME))
    st.state("sydney", state="held")
    st.put("investigator", at=list(SYDNEY), move="sail", via=L_HOME[4:-1])
    conj(st)

    st.step("wreck", "Wreck of Porpoise, and Cumberland", "August–December 1803", """Flinders took passage for England in HMS Porpoise, which left Sydney on 10 August and on 17 August was wrecked on Wreck Reefs, about 1,100 kilometres north of Sydney. He navigated the ship's cutter across open sea back to Sydney and arranged the rescue of the stranded crew. He then took the 29-ton schooner Cumberland, which joined the rescue and went on by the Torres Strait, but her poor condition forced him to put in at French Isle de France for repairs. The exact route across the Indian Ocean is not recorded; the track is a reconstruction.""",
            date=when(1803, 8, end=(1803, 12)), camera={"center": [105.0, -22.0], "zoom": 2.2},
            entities=gb(BRIT2))
    st.state("route", line=sea_chain(L_OUT, L_SOUTH1, L_SOUTH2, L_SOUTH3, L_SOUTH4, L_SOUTH5, L_NORTH1, L_NORTH2, L_GULF, L_WEST, L_HOME))
    st.state("wreckreef", active=True, state="destroyed")
    st.state("route2", active=True, line=sea_chain(L_CUMB))
    st.hide("investigator")
    st.put("cumberland", start=list(SYDNEY), at=list(PORT_LOUIS), move="sail", via=L_CUMB[1:-1])
    conj(st)

    st.step("mauritius", "Detained at Isle de France", "December 1803", """Cumberland put in at Isle de France (Mauritius) on 17 December 1803, three months after Baudin had died there. Britain and France were at war again, but Flinders hoped his French passport and the scientific purpose of his voyage would let him continue. Governor Decaen instead detained him, suspicious of papers aboard, including despatches asking for more troops in case Decaen attacked Port Jackson. Napoleon approved his release in 1806 but Decaen refused it. Flinders was paroled only in June 1810 and reached England in October that year.""",
            date=when(1803, 12), camera={"center": [57.5, -20.2], "zoom": 6.0},
            entities=[ent("Isle de France", "Q12060804", role="French colony, held him", show=True),
                      ent("Royal Navy", "Q172771", role="his service")])
    st.state("mauritiusport", active=True, state="held", by="fr")
    st.put("cumberland", at=[57.47, -20.15], move="sail", state="captured", by="fr")

    features = [
        city("sydney", SYDNEY, "Sydney (Port Jackson)", name="Sydney", qid="Q3130", kind="port"),
        city("spithead", SPITHEAD, "Spithead", kind="port"),
        city("capepillar", CAPE_PILLAR, "Cape Pillar", kind="site"),
        city("moreton", MORETON, "Moreton Bay (Woody Point)", kind="site"),
        city("leeuwin", LEEUWIN, "Cape Leeuwin", kind="site"),
        city("kgs", KGS, "King George Sound", kind="port"),
        city("lincoln", PT_LINCOLN, "Port Lincoln", kind="port"),
        city("kangaroo", KI_MARK, "Kangaroo Island", kind="site"),
        city("encounter", ENCOUNTER, "Encounter Bay", kind="site"),
        city("phillip", PT_PHILLIP, "Port Phillip", kind="port"),
        city("sandy", SANDY_CAPE, "Sandy Cape", kind="site"),
        city("whitsunday", WHITSUNDAY_IS, "Whitsunday Islands", kind="site"),
        city("murray", MURRAY_IS, "Murray Island", kind="site"),
        city("bluemud", BLUE_MUD, "Blue Mud Bay", kind="site"),
        city("wilberforce", WILBERFORCE, "Cape Wilberforce", kind="site"),
        city("kupang", KUPANG, "Timor", kind="port"),
        city("anchors", MIDDLE_IS, "Middle Island (anchors found 1973)", kind="site"),
        city("wreckreef", WRECK, "Wreck Reef", kind="site"),
        city("mauritiusport", PORT_LOUIS, "Isle de France (Mauritius)", name="Isle de France", qid="Q12060804", kind="port"),
        march("route", "Flinders' tracks, 1798-1803 (reconstructed)", sea_chain(L_NORFOLK), route_kind="voyage"),
        march("route2", "Cumberland to Isle de France (reconstructed)", sea_chain(L_CUMB), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="matthew-flinders", kind="exploration",
        entity={"name": "Matthew Flinders", "wikidata": "Q219895"},
        title="Matthew Flinders charts Australia, 1798–1803", date_label="1798–1803", year=1798,
        period={"start": {"year": 1798}, "end": {"year": 1803, "month": 12}},
        camera={"center": [135.0, -28.0], "zoom": 3.0},
        intro="Between 1798 and 1803 the Royal Navy officer Matthew Flinders charted much of the coast of the continent then called New Holland. With his friend George Bass he proved in Norfolk that Van Diemen's Land is an island. In Investigator he then surveyed the southern coast, met the French explorer Baudin, worked north along the Queensland coast, charted the Gulf of Carpentaria round to Arnhem Land and sailed all the way round the mainland: the first inshore circumnavigation of Australia. Investigator was rotten and condemned at Sydney, and on the way home he was detained by the French on Isle de France. The story follows each leg, from the Bass Strait voyage of 1798 to his detention in December 1803.",
        outcome="Flinders completed the first inshore circumnavigation of the continent but was held on Isle de France (Mauritius) until 1810; his atlas and book appeared only in 1814, and his proposed name Australia was later taken up by Governor Macquarie.",
        uncertainty="Every track between named landfalls is reconstructed, as are the Norfolk circuit of Van Diemen's Land, the Gulf of Carpentaria and west-coast legs, Cumberland's passage by the Torres Strait to Isle de France and the position of the Géographe meeting. Porpoise left Sydney on 10 August 1803 and was wrecked on 17 August. No day is given for Flinders' detention; 17 December 1803 is the day Cumberland put in at Isle de France for repairs. The Norfolk voyage is dated only to 1798, and the Timor and west-coast leg only to between 17 February and 9 June 1803. Accounts of Investigator's stay at Sydney in 1802 differ: one gives 12 weeks and 2 days, another ten weeks.",
        legend=[{"swatch": "#1d4ed8", "label": "Flinders' tracks (reconstructed)", "style": "line"}],
        sources=[{"title": "Matthew Flinders — Wikipedia", "url": "https://en.wikipedia.org/wiki/Matthew_Flinders", "kind": "web"},
                 {"title": "HMS Investigator (1801) — Wikipedia", "url": "https://en.wikipedia.org/wiki/HMS_Investigator_(1801)", "kind": "web"},
                 {"title": "HMS Porpoise (1799) — Wikipedia", "url": "https://en.wikipedia.org/wiki/HMS_Porpoise_(1799)", "kind": "web"}],
        sides=[{"id": "gb", "name": "Britain", "color": "#1d4ed8"},
               {"id": "fr", "name": "France", "color": "#be123c"}],
        units=[{"id": "norfolk", "side": "gb", "kind": "ship", "label": "Norfolk (sloop)"},
               {"id": "investigator", "side": "gb", "kind": "ship", "label": "HMS Investigator"},
               {"id": "cumberland", "side": "gb", "kind": "ship", "label": "Cumberland (schooner)"},
               {"id": "geographe", "side": "fr", "kind": "ship", "label": "Géographe (Baudin)"}],
        features=features,
    )
