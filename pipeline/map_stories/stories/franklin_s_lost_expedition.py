"""Franklin's lost expedition and the search for it, 1845-1859 — map story builder (schema 3, exploration).
Sources: the Wikipedia article "Franklin's lost expedition" (Background, Preparations, Outward journey and loss,
Early searches, Rae and Anderson, McClintock, Hobson), read through `brief` and `research`.
Anchors: Greenhithe, Stromness, Qeqertarsuaq, Lancaster Sound, Beechey Island, Victory Point, Terror Bay,
Kugaaruk, Aberdeen from OSM/Wikidata points via `places`; the beset position and the landing at Victory Point
from the note's own latitudes and longitudes. Reconstructed: every sailing line between those points, the
retreat march to the Back River, the search ships' tracks and the Mackenzie party's position.
Left out: the Pacific-side searches (Kellett, McClure) which need a trans-Pacific leg."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

GREENHITHE = (0.282, 51.451)
STROMNESS = (-3.299, 58.961)
DISKO = (-53.535, 69.246)       # Qeqertarsuaq, on Disko Island (Whalefish Islands lie in the bay)
LANCASTER = (-84.951, 74.264)
BEECHEY = (-91.85, 74.72)       # note: 74 43 N, 91 39 W
BESET = (-98.38, 70.08)         # note: 70 05 N, 98 23 W
VICTORY = (-98.68, 69.63)       # note: 69 37 N, 98 41 W
TERROR_BAY = (-98.958, 68.904)  # P625 of the wreck find
BACK_MOUTH = (-95.2, 67.85)     # Montreal Island, Chantrey Inlet (approximate)
KUGAARUK = (-89.812, 68.535)
ABERDEEN = (-2.093, 57.148)
MACKENZIE = (-134.0, 69.0)      # approximate coast at the Mackenzie mouth

OUT1 = [GREENHITHE, (1.5, 53.0), (-3.0, 58.0), STROMNESS]
OUT2 = [STROMNESS, (-30.0, 62.0), (-48.0, 64.0), DISKO]
OUT3 = [DISKO, (-60.0, 72.5), (-75.0, 74.0), LANCASTER]
OUT4 = [LANCASTER, (-89.0, 74.5), BEECHEY]
LOOP = [BEECHEY, (-92.5, 76.0), (-93.0, 77.0), (-96.0, 76.0), (-97.0, 74.5)]
PEEL = [(-97.0, 74.5), (-97.0, 73.0), (-97.5, 71.5), BESET]
MARCH1 = [VICTORY, (-98.3, 69.0), TERROR_BAY]
MARCH2 = [TERROR_BAY, (-98.0, 68.3), (-97.0, 68.1), BACK_MOUTH]
ROSS = [GREENHITHE, (-30.0, 62.0), DISKO, (-60.0, 72.5), LANCASTER, (-90.5, 74.0)]
FOX1 = [ABERDEEN, (-30.0, 62.0), DISKO, (-60.0, 72.5), LANCASTER, (-91.5, 73.0)]
SLED = [(-91.5, 73.0), (-96.0, 70.5), VICTORY]

EXP = ("Franklin expedition", "Q2305")
NWP = ("Northwest Passage", "Q81136")
NUNAVUT = ("Nunavut", "Q2023")
INUIT = ("Inuit", "Q189975")
FRANKLIN = ("John Franklin", "Q2655")
CROZIER = ("Francis Crozier", "Q548124")
FITZJAMES = ("James Fitzjames", "Q926045")


def build() -> dict:
    st = Story()

    st.step("command", "A third choice for command", "Feb–May 1845",
            """By 1845 earlier voyages had narrowed the unknown part of the Canadian Arctic to a quadrilateral of
            about 181,300 square kilometres, and the Admiralty's John Barrow wanted it crossed. Parry, James Clark
            Ross and Fitzjames were each set aside or declined, and the post went, reluctantly, to the 59-year-old
            John Franklin. He got command on 7 February 1845. Erebus and Terror, veterans of Ross's Antarctic
            voyage, were fitted with screw engines made from railway locomotives. Crozier took Terror and Fitzjames
            was second on Erebus. The ships lay at Greenhithe on the Thames.""",
            date=when(1845, 2, end=(1845, 5)),
            camera={"center": [-5.0, 56.0], "zoom": 4.6},
            entities=[ent(*EXP, role="subject", show=False), ent(*FRANKLIN, role="commander"),
                      ent(*CROZIER, role="captain of Terror"), ent(*FITZJAMES, role="captain of Erebus")])
    st.state("greenhithe", active=True)
    st.put("ships", start=list(GREENHITHE), at=list(GREENHITHE), move="advance")

    st.step("outward", "Greenhithe to Greenland", "19 May – July 1845",
            """The ships sailed from Greenhithe on 19 May 1845 with 24 officers and 110 men, paused at Stromness in
            Orkney for water, then crossed to Greenland escorted by HMS Rattler and the transport Barretto Junior,
            a passage of thirty days. At the Whalefish Islands in Disko Bay ten oxen were slaughtered for fresh
            meat and the men wrote their last letters. Five sick men went home, leaving 129. Franklin had banned
            swearing and drunkenness.""",
            date=when(1845, 5, end=(1845, 7)),
            camera={"center": [-28.0, 60.0], "zoom": 3.2},
            entities=[ent(*EXP, role="subject"), ent(*FRANKLIN, role="commander")])
    st.state("route", active=True, line=chain(OUT1, OUT2))
    st.state("stromness", active=True)
    st.state("disko", active=True)
    st.put("ships", at=list(DISKO), move="sail", via=OUT1[1:] + OUT2[1:-1])
    conj(st)

    st.step("baffin", "Last sighting in Baffin Bay", "Late July 1845",
            """In late July 1845 the whalers Prince of Wales and Enterprise met Erebus and Terror in Baffin Bay,
            where they were waiting for ice conditions to allow a crossing to Lancaster Sound. These were the last
            Europeans to see the expedition. The ships then entered the sound and the Northwest Passage
            quadrilateral, heading west and south wherever ice and land would let them, toward a distance of roughly
            1,670 kilometres still to be navigated.""",
            date=when(1845, 7, end=(1845, 8)),
            camera={"center": [-72.0, 73.0], "zoom": 4.0},
            entities=[ent(*EXP, role="subject"), ent(*NWP, role="the goal", show=False)])
    st.state("route", line=chain(OUT1, OUT2, OUT3))
    st.state("lancaster", active=True)
    st.put("ships", at=list(LANCASTER), move="sail", via=OUT3[1:-1])
    conj(st)

    st.step("beechey", "First winter at Beechey Island", "Winter 1845–46",
            """The ships passed through Barrow Strait and spent the winter of 1845 to 1846 at Beechey Island. Three
            men died there: John Torrington, John Hartnell and William Braine. Their graves, found in 1850, are the
            first firm trace of the expedition. Nothing in the ships' later record is first-hand except the Victory
            Point note, so the rest of the story is pieced together from that paper, from Inuit testimony and from
            what archaeologists have recovered over a century and a half.""",
            date=when(1845, 9, end=(1846, 6)),
            camera={"center": [-92.0, 74.7], "zoom": 5.6},
            entities=[ent(*EXP, role="subject")])
    st.state("route", line=chain(OUT1, OUT2, OUT3, OUT4))
    st.state("beechey-site", active=True)
    st.put("ships", at=list(BEECHEY), move="sail", via=[(-89.0, 74.5)])
    conj(st)
    st.note(BEECHEY, "Graves of Torrington, Hartnell, Braine", "death")

    st.step("beset", "Trapped off King William Island", "Summer – Sept 1846",
            """In summer 1846 the ships went on, probably circling Cornwallis Island after a probe up Wellington
            Channel to latitude 77 degrees north, then down Peel Sound. On 12 September 1846 both were beset in
            ice off King William Island, at about 70 degrees 5 minutes north, 98 degrees 23 minutes west. They are
            thought never to have sailed again. The positions along Peel Sound are reconstructed from the note and
            the geography, not recorded.""",
            date=when(1846, 6, end=(1846, 9)),
            camera={"center": [-95.0, 73.0], "zoom": 3.9},
            entities=[ent(*EXP, role="subject")])
    st.state("route", line=chain(OUT1, OUT2, OUT3, OUT4, LOOP, PEEL))
    st.state("beset-site", active=True)
    st.put("ships", at=list(BESET), move="sail", via=LOOP[1:] + PEEL[1:-1])
    conj(st)

    st.step("deaths", "Two winters in the ice", "1846 – June 1847",
            """The crews wintered a second time in the pack. On 24 May 1847 Lieutenant Graham Gore and Mate Charles
            Des Voeux, with six men, left the ships to place a note in a cairn, recording that all was well. Franklin
            died on 11 June 1847, aged sixty. By the following spring nine officers and fifteen men had died. The
            cause of death among the crew is still debated, with scurvy, lead, cold and poor provisions each argued
            over, and the expedition's records give no clear answer.""",
            date=when(1847, 5, end=(1847, 6)),
            camera={"center": [-98.4, 70.2], "zoom": 6.4},
            entities=[ent(*EXP, role="subject"), ent(*FRANKLIN, role="died 11 June 1847")])
    st.state("victory-site", active=True)
    st.note(BESET, "Franklin dies, 11 June 1847", "death")

    st.step("abandon", "Abandoning the ships", "22–26 April 1848",
            """Erebus and Terror were deserted on 22 April 1848, five leagues north-north-west of Victory Point. The
            105 survivors under Crozier landed there on the island's north-west coast. On 25 April Crozier and
            Fitzjames signed the second part of the note and announced a start next day for Back's Fish River on
            the mainland. It is the last known communication from the expedition.""",
            date=when(1848, 4, end=(1848, 4)),
            camera={"center": [-98.4, 69.8], "zoom": 7.0},
            entities=[ent(*EXP, role="subject"), ent(*CROZIER, role="senior officer"),
                      ent(*FITZJAMES, role="captain of Erebus")])
    st.hide("ships")
    st.put("crew", start=list(BESET), at=list(VICTORY), move="march")
    st.note(VICTORY, "Victory Point note, 25 April 1848", "event")

    st.step("march", "The march south", "April – summer 1848",
            """Archaeological finds suggest all the remaining men died on the march of some 400 kilometres toward
            the Back River, most of them on the island. Thirty or forty reached the northern coast of the mainland,
            still hundreds of miles from the nearest outpost. The route drawn here is reconstructed from finds on
            the island's southern coast and the Adelaide Peninsula. Inuit accounts, collected later, suggest some
            men may have lived on, perhaps re-manning a ship, but the evidence is disputed.""",
            date=when(1848, 4, end=(1848, 12)),
            camera={"center": [-97.0, 68.7], "zoom": 6.0},
            entities=[ent(*EXP, role="subject"), ent(*INUIT, role="witnesses; later testimony", show=False)])
    st.state("march-route", active=True, line=chain(MARCH1, MARCH2))
    st.state("march-zone", active=True, area=hull(VICTORY, TERROR_BAY, BACK_MOUTH, (-97.0, 68.1), km=45))
    st.put("crew", at=list(BACK_MOUTH), move="march", via=MARCH1[1:] + MARCH2[1:-1])
    conj(st)

    st.step("first-search", "The Admiralty sends searchers", "1848",
            """After two years without word the Admiralty, pressed by Lady Franklin, planned three prongs in 1848.
            An overland party under John Richardson and John Rae went down the Mackenzie River to the Arctic coast.
            James Clark Ross sailed into the archipelago through Lancaster Sound, and Henry Kellett was to enter
            from the Pacific side, a leg not mapped here. A reward of 20,000 pounds was offered. None of the three
            found a trace, and the effort only grew the public cause.""",
            date=when(1848, 5, end=(1849, 9)),
            camera={"center": [-95.0, 71.0], "zoom": 3.2},
            entities=[ent(*EXP, role="subject"), ent("James Clark Ross", "Q200564", role="led the sea search"),
                      ent("John Rae", "Q546572", role="overland search")])
    st.hide("crew")
    st.state("route", active=False)
    st.state("search-route", active=True, line=chain(ROSS))
    st.put("ross", start=list(GREENHITHE), at=list(ROSS[-1]), move="sail", via=ROSS[1:-1])
    st.put("overland", at=list(MACKENZIE))
    conj(st)

    st.step("graves", "Beechey Island graves found", "1850",
            """In 1850 eleven British and two American ships cruised the Arctic, several converging off the east
            coast of Beechey Island. They found remnants of the 1845 to 1846 winter camp. Robert Goodsir, surgeon of
            the brig Lady Franklin, found the graves of Torrington, Hartnell and Braine. No messages were left
            there. In 1852 Edward Belcher led a further government expedition that also failed, abandoning four
            of its five ships in the ice.""",
            date=when(1850, 8, end=(1852, 9)),
            camera={"center": [-90.0, 74.2], "zoom": 5.4},
            entities=[ent(*EXP, role="subject")])
    st.hide("ross")
    st.hide("overland")
    st.put("fleet50", start=list(LANCASTER), at=list(BEECHEY), move="sail", via=[(-89.0, 74.5)])
    conj(st)

    st.step("rae", "Rae and Anderson find the first word", "1854–1855",
            """On 21 April 1854 John Rae, surveying the Boothia Peninsula for the Hudson's Bay Company, met an Inuk
            near Pelly Bay, now Kugaaruk, who told of thirty-five to forty white men dead of starvation near the
            Back River. Rae bought silver bearing the names of Franklin, Fitzjames, Crozier and others. In 1855
            James Anderson and James Stewart canoed to the river's mouth and found wood marked Erebus on Montreal
            Island. The Navy declared the crews dead in service on 31 March 1854.""",
            date=when(1854, 4, end=(1855, 8)),
            camera={"center": [-92.5, 68.0], "zoom": 5.4},
            entities=[ent(*EXP, role="subject"), ent("John Rae", "Q546572", role="learned of the deaths"),
                      ent(*INUIT, role="gave the testimony")])
    st.hide("fleet50")
    st.hide("overland")
    st.put("rae", start=list(KUGAARUK), at=list(KUGAARUK), move="explore")
    st.put("anderson", start=list(BACK_MOUTH), at=list(BACK_MOUTH), move="explore")
    st.state("kugaaruk", active=True)
    st.state("montreal", active=True)

    st.step("fox", "Lady Franklin's own ship sails", "July 1857",
            """With the Admiralty unwilling to fund another search, Lady Franklin bought the steam yacht Fox by
            public subscription and put Francis Leopold McClintock in command. She sailed from Aberdeen on 2 July
            1857. McClintock's party surveyed King William Island, found a skeleton on the south coast with papers
            of Harry Peglar of Terror, and took Inuit testimony. The Fox's track after Lancaster Sound is
            reconstructed and its winter quarters are not placed here.""",
            date=when(1857, 7, end=(1858, 8)),
            camera={"center": [-45.0, 66.0], "zoom": 3.0},
            entities=[ent("Jane Franklin", "Q467646", role="financed the ship"),
                      ent("Leopold McClintock", "Q969207", role="commander of Fox")])
    st.hide("rae")
    st.hide("anderson")
    st.state("search-route", line=chain(FOX1))
    st.put("fox", start=list(ABERDEEN), at=list(FOX1[-1]), move="sail", via=FOX1[1:-1])
    conj(st)

    st.step("note-found", "The note is found", "May 1859",
            """In April 1859 sled parties set out from Fox to search King William Island. On 5 May the party of
            Lieutenant William Hobson found the Victory Point note, with its account of the abandonment and
            Franklin's death. On the western tip of the island Hobson also found a lifeboat holding two skeletons
            and a litter of boots, soap, combs and books, among them a copy of The Vicar of Wakefield. A near-copy
            of the first message was found at Gore Point.""",
            date=when(1859, 5, end=(1859, 5)),
            camera={"center": [-95.5, 71.0], "zoom": 5.0},
            entities=[ent(*EXP, role="subject"), ent("Leopold McClintock", "Q969207", role="commander"),
                      ent(*NWP, role="the goal", show=False)])
    st.put("hobson", start=list(FOX1[-1]), at=list(VICTORY), move="march", via=SLED[1:-1])
    conj(st)
    st.note(VICTORY, "Hobson finds the note, 5 May 1859", "event")

    features = [
        city("greenhithe", GREENHITHE, "Greenhithe", name="Greenhithe", kind="port"),
        city("stromness", STROMNESS, "Stromness", name="Stromness", kind="port"),
        city("disko", DISKO, "Disko Bay", name="Qeqertarsuaq", kind="port"),
        site("lancaster", LANCASTER, "Lancaster Sound", "Lancaster Sound", None),
        site("beechey-site", BEECHEY, "Beechey Island", "Beechey Island", None),
        site("beset-site", BESET, "Beset, 12 Sept 1846", "Beset position", None),
        site("victory-site", VICTORY, "Victory Point", "Victory Point", None),
        site("kugaaruk", KUGAARUK, "Pelly Bay", "Kugaaruk", None),
        site("montreal", BACK_MOUTH, "Montreal Island", "Montreal Island", None),
        march("route", "Erebus and Terror, 1845–46", sea_chain(OUT1, OUT2, OUT3, OUT4, LOOP, PEEL),
              side="exp", route_kind="voyage", conjectural=True),
        march("march-route", "Retreat to the Back River, 1848", chain(MARCH1, MARCH2),
              side="exp", route_kind="campaign", conjectural=True),
        march("search-route", "Search ships' tracks", sea_chain(ROSS), side="search", route_kind="voyage",
              conjectural=True),
        region("march-zone", "extent", "Where the survivors died (reconstructed)",
               hull(VICTORY, TERROR_BAY, BACK_MOUTH, (-97.0, 68.1), km=45), side="exp", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="franklin-s-lost-expedition", kind="exploration",
        entity={"name": "Franklin expedition", "wikidata": "Q2305"},
        title="Franklin's lost expedition and the search, 1845–1859",
        date_label="1845–1859", year=1845,
        period={"start": {"year": 1845, "month": 2}, "end": {"year": 1859, "month": 5}},
        camera={"center": [-70.0, 68.0], "zoom": 2.8},
        intro="""In May 1845 two Royal Navy ships, HMS Erebus and HMS Terror, left the Thames under Sir John Franklin
        to finish the Northwest Passage, the last unmapped stretch of Arctic water north of Canada. A hundred and
        twenty-nine men sailed. Both ships were beset in the ice off King William Island in September 1846 and
        never sailed again. Franklin died in June 1847, the ships were abandoned in April 1848, and the survivors
        set out on foot for the mainland and vanished. This replay follows the ships to Beechey Island and the trap,
        the retreat, and the thirteen years of searches that ended with the discovery of the Victory Point note.""",
        outcome="""No man came home. The search, its relics and the 1859 note pieced together the end, and the wrecks
        of Erebus and Terror were found only in 2014 and 2016.""",
        uncertainty="""Almost nothing is first-hand: the Victory Point note is the only record, and the ships'
        route through Peel Sound, the retreat march to the Back River and the search ships' tracks are all
        reconstructed (conjectural) from the note's latitudes, finds and geography. The Mackenzie overland party is
        placed only approximately. Inuit testimony suggests some survivors lived past 1848, which David Woodman
        argues, while older accounts have all dead by then; the sources conflict. Causes of death are debated. The
        Pacific-side searches of Kellett and McClure are left out because they need a trans-Pacific leg.""",
        legend=[{"swatch": "#b91c1c", "label": "Expedition route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Search ships", "style": "line"},
                {"swatch": "#b91c1c", "label": "Retreat area (reconstructed)", "style": "fill"}],
        sources=[{"title": "Franklin's lost expedition — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Franklin's_lost_expedition", "kind": "web"}],
        sides=[{"id": "exp", "name": "Franklin expedition", "color": "#b91c1c"},
               {"id": "search", "name": "Search parties", "color": "#1d4ed8"}],
        units=[{"id": "ships", "side": "exp", "kind": "fleet", "label": "Erebus and Terror"},
               {"id": "crew", "side": "exp", "kind": "group", "label": "Crozier's survivors (105)"},
               {"id": "ross", "side": "search", "kind": "fleet", "label": "James Clark Ross, 1848"},
               {"id": "overland", "side": "search", "kind": "expedition", "label": "Mackenzie River party, 1848"},
               {"id": "fleet50", "side": "search", "kind": "fleet", "label": "Search ships, 1850"},
               {"id": "rae", "side": "search", "kind": "expedition", "label": "John Rae, 1854"},
               {"id": "anderson", "side": "search", "kind": "expedition", "label": "Anderson and Stewart, 1855"},
               {"id": "fox", "side": "search", "kind": "ship", "label": "Fox (McClintock)"},
               {"id": "hobson", "side": "search", "kind": "expedition", "label": "Hobson's sled party"}],
        features=features,
    )
