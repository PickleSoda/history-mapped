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
BESET = (-98.38, 70.08)         # note: wintered 1846-47 at 70 05 N, 98 23 W
VICTORY = (-98.68, 69.63)       # note: 69 37 N, 98 41 W
DESERTED = (-98.96, 69.86)      # note: deserted "5 leagues NNW" of the landing (approximate)
TERROR_BAY = (-98.958, 68.904)  # P625 of the wreck find
STARVATION = (-96.596, 68.218)  # Starvation Cove, Adelaide Peninsula (places)
MONTREAL = (-96.069, 67.812)    # Montreal Island, Chantrey Inlet (places)
KUGAARUK = (-89.812, 68.535)
ABERDEEN = (-2.093, 57.148)
MACKENZIE = (-134.0, 69.0)      # approximate coast at the Mackenzie mouth
PORT_LEOPOLD = (-90.314, 73.842)  # places: where Ross was frozen in, 1848-49
FOX_WQ = (-94.336, 72.027)      # Fox's winter quarters "near the entrance" of Bellot Strait (approximate)

# North Sea coast, Pentland Firth and round Hoy; Atlantic south of Cape Farewell and up Davis Strait
EAST_COAST = [(0.6, 51.49), (0.9, 51.5), (1.4, 51.6), (2.1, 52.6), (1.6, 53.2), (0.5, 54.0), (-1.0, 55.5),
              (-1.5, 57.3), (-1.6, 58.1)]
FIRTH = [(-2.8, 58.72), (-3.12, 58.72), (-3.4, 58.735), (-3.55, 58.85), (-3.45, 58.94)]
HOY_SOUND = (-3.33, 58.945)
ATLANTIC = [(-6.0, 59.1), (-20.0, 59.6), (-35.0, 59.3), (-44.0, 58.9), (-49.0, 60.0), (-53.0, 62.5),
            (-55.5, 65.5), (-56.0, 68.0)]
DISKO_IN = (-54.3, 68.95)
BAFFIN_N = (-75.0, 74.0)        # northern Baffin Bay, off Lancaster Sound
PENNY = (-96.581, 76.470)       # Penny Strait (places)
QUEENS = (-96.760, 75.954)      # Queens Channel (places)
MCDOUGALL = (-96.646, 75.284)   # McDougall Sound, west of Cornwallis Island (places)
PEEL_SOUND = (-96.238, 72.912)  # Peel Sound (places)
FRANKLIN_STRAIT = (-96.942, 71.553)  # Franklin Strait (places)

OUT1 = [GREENHITHE] + EAST_COAST + FIRTH + [HOY_SOUND, STROMNESS]
OUT2 = [STROMNESS, HOY_SOUND, (-3.45, 58.94)] + ATLANTIC + [DISKO_IN, DISKO]
OUT3 = [DISKO, DISKO_IN, (-56.5, 69.2), (-60.0, 72.5), BAFFIN_N]
# up Wellington Channel to 77 N, back by the west side of Cornwallis Island, then to Beechey
WELL = [BAFFIN_N, LANCASTER, (-89.0, 74.5), (-91.5, 74.55), (-92.5, 74.8), (-92.8, 75.1), (-93.19, 75.48),
        (-93.5, 75.95), (-94.6, 76.15), (-95.8, 76.3), PENNY, (-96.3, 77.0), PENNY, QUEENS, MCDOUGALL,
        (-97.0, 74.5), (-95.5, 74.35), (-93.5, 74.5), BEECHEY]
PEEL = [BEECHEY, (-93.5, 74.5), (-95.5, 74.35), (-97.0, 74.3), (-96.8, 73.6), PEEL_SOUND, (-96.3, 72.2),
        FRANKLIN_STRAIT, (-98.0, 70.8), BESET]
MARCH1 = [VICTORY, (-98.3, 69.0), TERROR_BAY]
MARCH2 = [TERROR_BAY, (-98.0, 68.6), (-97.3, 68.4), STARVATION]
ROSS = [(-60.0, 72.5), BAFFIN_N, LANCASTER, PORT_LEOPOLD]
FOX1 = ([ABERDEEN, (-1.5, 57.3), (-1.6, 58.1)] + FIRTH + ATLANTIC
        + [DISKO_IN, DISKO, DISKO_IN, (-56.5, 69.2), (-60.0, 72.5), BAFFIN_N, LANCASTER, (-89.0, 74.5),
           (-91.5, 74.55), BEECHEY, (-93.5, 74.5), (-95.5, 74.35), (-97.0, 74.3), (-96.8, 73.6),
           (-95.5, 74.35), (-92.0, 74.3), (-89.3, 73.9), (-90.5, 72.94), (-92.3, 72.3), (-93.6, 72.0), FOX_WQ])
SLED = [FOX_WQ, (-95.8, 71.0), (-97.7, 70.0), VICTORY]

EXP = ("Franklin expedition", "Q2305")
NWP = ("Northwest Passage", "Q81136")
NUNAVUT = ("Nunavut", "Q2023")
INUIT = ("Inuit", "Q189975")
FRANKLIN = ("John Franklin", "Q2655")
CROZIER = ("Francis Crozier", "Q548124")
FITZJAMES = ("James Fitzjames", "Q926045")


def build() -> dict:
    st = Story()

    st.step("command", "A reluctant choice for command", "Feb–May 1845",
            """By 1845 earlier voyages had narrowed the unknown part of the Canadian Arctic to a quadrilateral of
            about 181,300 square kilometres, and the Admiralty's John Barrow wanted it crossed. Parry and James
            Clark Ross declined the command, Fitzjames was rejected for his youth, Back was thought too
            argumentative and Crozier declined, so Barrow reluctantly settled on the 59-year-old John Franklin. He
            got command on 7 February 1845. Erebus and Terror, veterans of Ross's Antarctic voyage, were fitted
            with screw engines made from railway locomotives. Crozier took Terror and Fitzjames sailed in Erebus
            with Franklin. The ships lay at Greenhithe on the Thames.""",
            date=when(1845, 2, end=(1845, 5)),
            camera={"center": [-5.0, 56.0], "zoom": 4.6},
            entities=[ent(*EXP, role="subject", show=False), ent(*FRANKLIN, role="commander"),
                      ent(*CROZIER, role="captain of Terror"), ent(*FITZJAMES, role="captain of Erebus")])
    st.state("greenhithe", active=True)
    st.put("ships", start=list(GREENHITHE), at=list(GREENHITHE), move="advance")

    st.step("outward", "Greenhithe to Greenland", "19 May – July 1845",
            """The ships sailed from Greenhithe on 19 May 1845 with 24 officers and 110 men, paused at Stromness in
            Orkney for water, then crossed to Greenland with HMS Rattler and the transport Barretto Junior,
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
            Europeans to see the expedition. The plan was to sail west through Lancaster Sound into the unexplored
            quadrilateral, then west and south as ice and land allowed, roughly 1,670 kilometres of navigation.""",
            date=when(1845, 7, end=(1845, 8)),
            camera={"center": [-72.0, 73.0], "zoom": 4.0},
            entities=[ent(*EXP, role="subject"), ent(*NWP, role="the goal", show=False)])
    st.state("route", line=chain(OUT1, OUT2, OUT3))
    st.state("lancaster", active=True)
    st.put("ships", at=list(BAFFIN_N), move="sail", via=OUT3[1:-1])
    conj(st)

    st.step("beechey", "First winter at Beechey Island", "Winter 1845–46",
            """The ships spent the winter of 1845 to 1846 at Beechey Island. The first part of the Victory Point
            note records that they wintered there after ascending Wellington Channel to latitude 77 degrees north
            and returning by the west side of Cornwallis Island. Three men died at Beechey: John Torrington, John
            Hartnell and William Braine. Their graves, found in 1850, are the first firm trace of the expedition.
            Nothing in the ships' later record is first-hand except the Victory Point note, so the rest of the
            story is pieced together from that paper, from Inuit testimony and from what archaeologists have
            recovered over a century and a half.""",
            date=when(1845, 8, end=(1846, 6)),
            camera={"center": [-93.0, 75.6], "zoom": 4.6},
            entities=[ent(*EXP, role="subject")])
    st.state("route", line=chain(OUT1, OUT2, OUT3, WELL))
    st.state("beechey-site", active=True)
    st.put("ships", at=list(BEECHEY), move="sail", via=WELL[1:-1])
    conj(st)
    st.note(BEECHEY, "Graves of Torrington, Hartnell, Braine", "death")

    st.step("beset", "Trapped off King William Island", "Summer – Sept 1846",
            """In summer 1846 the ships went down Peel Sound. On 12 September 1846 both were beset in ice off King
            William Island, and they are thought never to have sailed again. In May 1847 the note gave their
            wintering position as 70 degrees 5 minutes north, 98 degrees 23 minutes west. Their track down Peel
            Sound is not recorded.""",
            date=when(1846, 6, end=(1846, 9)),
            camera={"center": [-95.0, 73.0], "zoom": 3.9},
            entities=[ent(*EXP, role="subject")])
    st.state("route", line=chain(OUT1, OUT2, OUT3, WELL, PEEL))
    st.state("beset-site", active=True)
    st.put("ships", at=list(BESET), move="sail", via=PEEL[1:-1])
    conj(st)

    st.step("deaths", "Two winters in the ice", "1846 – June 1847",
            """The ships spent the winter of 1846 to 1847 beset off King William Island. On 24 May 1847 Lieutenant
            Graham Gore and Mate Charles Des Voeux, with six men, left the ships to place a note in a cairn,
            recording that all was well. Franklin died on 11 June 1847. By 25 April 1848 nine officers, Franklin
            among them, and fifteen men had died. The causes of death are still debated: cold, starvation, scurvy
            and other disease, and lead poisoning have all been argued; a 2013 study cast doubt on lead, and a 2016
            study pointed instead to zinc deficiency.""",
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
    st.put("crew", start=list(DESERTED), at=list(VICTORY), move="march")
    st.note(VICTORY, "Victory Point note, 25 April 1848", "event")

    st.step("march", "The march south", "From 26 April 1848",
            """Archaeological finds suggest all the remaining men died on the march of some 400 kilometres toward
            the Back River, most of them on the island. Thirty or forty reached the northern coast of the mainland,
            still hundreds of miles from the nearest outpost. Frederick Schwatka's search of 1878 to 1880 found no
            trace of the expedition south of Starvation Cove on the Adelaide Peninsula, about 64 kilometres north of the Back
            River. Their route is reconstructed from finds on the island's southern coast and the Adelaide
            Peninsula. David Woodman, working from Inuit testimony gathered by Charles Francis Hall, argues instead
            that most of the 105 lived past 1848 and re-manned at least one ship, some surviving as late as 1851.""",
            date=when(1848, 4, end=(1848, 12)),
            camera={"center": [-97.0, 68.7], "zoom": 6.0},
            entities=[ent(*EXP, role="subject"), ent(*INUIT, role="witnesses; later testimony", show=False)])
    st.state("march-route", active=True, line=chain(MARCH1, MARCH2))
    st.state("march-zone", active=True, area=hull(VICTORY, TERROR_BAY, STARVATION, (-97.3, 68.4), km=45))
    st.put("crew", at=list(STARVATION), move="march", via=MARCH1[1:] + MARCH2[1:-1])
    conj(st)

    st.step("first-search", "The Admiralty sends searchers", "1848",
            """After two years without word the Admiralty, pressed by Lady Franklin, planned three prongs in 1848.
            An overland party under John Richardson and John Rae went down the Mackenzie River to the Arctic coast.
            James Clark Ross, in HMS Enterprise with HMS Investigator, made for Lancaster Sound, but heavy ice in
            Baffin Bay held him back and he got only as far as the north-east tip of Somerset Island, where he was
            frozen in at Port Leopold. A second sea expedition, under Henry Kellett, entered from the Pacific. A
            reward of 20,000 pounds was offered. When all three prongs failed, British concern only grew, until
            finding Franklin became a crusade.""",
            date=when(1848, 5, end=(1849, 9)),
            camera={"center": [-95.0, 71.0], "zoom": 3.2},
            entities=[ent(*EXP, role="subject"), ent("James Clark Ross", "Q200564", role="led the Lancaster Sound search"),
                      ent("John Rae", "Q546572", role="overland search")])
    st.hide("crew")
    st.state("route", active=False)
    st.state("search-route", active=True, line=chain(ROSS))
    st.state("leopold", active=True)
    st.put("ross", start=list(ROSS[0]), at=list(ROSS[-1]), move="sail", via=ROSS[1:-1])
    st.put("overland", at=list(MACKENZIE))
    conj(st)

    st.step("graves", "Beechey Island graves found", "1850",
            """In 1850 eleven British and two American ships cruised the Arctic, several converging off the east
            coast of Beechey Island. They found remnants of the 1845 to 1846 winter camp. Robert Goodsir, surgeon of
            the brig Lady Franklin, found the graves of Torrington, Hartnell and Braine. No message from the
            expedition was found there. In 1852 Edward Belcher led a further government expedition that also
            failed, abandoning four of its five ships in the ice.""",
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
            mouth of the Back River. Rae bought silver forks and spoons later identified as belonging to Franklin,
            Fitzjames, Crozier and others. In 1855 James Anderson and James Stewart canoed to the river's mouth and
            found wood marked Erebus on Montreal Island. The Royal Navy had already declared the crews dead in
            service on 31 March 1854.""",
            date=when(1854, 4, end=(1855, 8)),
            camera={"center": [-92.5, 68.0], "zoom": 5.4},
            entities=[ent(*EXP, role="subject"), ent("John Rae", "Q546572", role="learned of the deaths"),
                      ent(*INUIT, role="gave the testimony")])
    st.hide("fleet50")
    st.hide("overland")
    st.put("rae", start=list(KUGAARUK), at=list(KUGAARUK), move="explore")
    st.put("anderson", start=list(MONTREAL), at=list(MONTREAL), move="explore")
    st.state("kugaaruk", active=True)
    st.state("montreal", active=True)

    st.step("fox", "Lady Franklin's own ship sails", "1857–1858",
            """With the Admiralty unwilling to fund another search, Lady Franklin commissioned one of her own under
            Francis Leopold McClintock, in the steam schooner Fox, bought by public subscription. Fox sailed from
            Aberdeen on 2 July 1857, and at Disko Bay McClintock hired 30 sled dogs and an Inuk driver. It was a
            bad year for ice: from September Fox was beset for eight months, and she reached Beechey Island only in
            August 1858. McClintock found Peel Sound blocked by ice, turned into Prince Regent Inlet in the hope of
            passing Bellot Strait, and made winter quarters near its entrance.""",
            date=when(1857, 7, end=(1858, 10)),
            camera={"center": [-55.0, 66.0], "zoom": 2.6},
            entities=[ent("Jane Franklin", "Q467646", role="commissioned the search"),
                      ent("Leopold McClintock", "Q969207", role="commander of Fox")])
    st.hide("rae")
    st.hide("anderson")
    st.state("search-route", line=chain(FOX1))
    st.put("fox", start=list(ABERDEEN), at=list(FOX1[-1]), move="sail", via=FOX1[1:-1])
    conj(st)

    st.step("note-found", "The note is found", "February – May 1859",
            """In February 1859 McClintock sledged south and heard from Inuit that a ship had been crushed by ice
            off King William Island and that some white men had starved to death on an island. In April sled
            parties set out from Fox to search King William Island. On 5 May the party of Lieutenant William
            Hobson found the Victory Point note, with its account of the abandonment and Franklin's death. On the
            western tip of the island Hobson also found a lifeboat holding two skeletons and a litter of boots,
            soap, combs and books, among them a copy of The Vicar of Wakefield, and at Gore Point a near-copy of
            the first message. On the island's south coast McClintock's searchers found a skeleton carrying the
            papers of Harry Peglar of Terror.""",
            date=when(1859, 2, end=(1859, 5)),
            camera={"center": [-95.5, 71.0], "zoom": 5.0},
            entities=[ent(*EXP, role="subject"), ent("Leopold McClintock", "Q969207", role="commander"),
                      ent(*NWP, role="the goal", show=False)])
    st.put("hobson", start=list(FOX_WQ), at=list(VICTORY), move="march", via=SLED[1:-1])
    conj(st)
    st.note(VICTORY, "Hobson finds the note, 5 May 1859", "event")

    features = [
        city("greenhithe", GREENHITHE, "Greenhithe", name="Greenhithe", kind="port"),
        city("stromness", STROMNESS, "Stromness", name="Stromness", kind="port"),
        city("disko", DISKO, "Disko Bay", name="Qeqertarsuaq", kind="port"),
        site("lancaster", LANCASTER, "Lancaster Sound", "Lancaster Sound", None),
        site("beechey-site", BEECHEY, "Beechey Island", "Beechey Island", None),
        site("beset-site", BESET, "Wintering position, 1846–47", "Beset position", None),
        site("victory-site", VICTORY, "Victory Point", "Victory Point", None),
        site("kugaaruk", KUGAARUK, "Pelly Bay", "Kugaaruk", None),
        site("montreal", MONTREAL, "Montreal Island", "Montreal Island", None),
        site("leopold", PORT_LEOPOLD, "Port Leopold", "Port Leopold", None),
        march("route", "Erebus and Terror, 1845–46", sea_chain(OUT1, OUT2, OUT3, WELL, PEEL),
              side="exp", route_kind="voyage", conjectural=True),
        march("march-route", "Retreat toward the Back River, 1848", chain(MARCH1, MARCH2),
              side="exp", route_kind="campaign", conjectural=True),
        march("search-route", "Search ships' tracks", sea_chain(ROSS), side="search", route_kind="voyage",
              conjectural=True),
        region("march-zone", "extent", "Where the survivors died (reconstructed)",
               hull(VICTORY, TERROR_BAY, STARVATION, (-97.3, 68.4), km=45), side="exp", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="franklin-s-lost-expedition", kind="exploration",
        entity={"name": "Franklin expedition", "wikidata": "Q2305"},
        title="Franklin's lost expedition and the search, 1845–1859",
        date_label="1845–1859", year=1845,
        period={"start": {"year": 1845, "month": 2}, "end": {"year": 1859, "month": 5}},
        camera={"center": [-70.0, 68.0], "zoom": 2.8},
        intro="""In May 1845 two Royal Navy ships, HMS Erebus and HMS Terror, left the Thames under Sir John Franklin
        to traverse the last unnavigated sections of the Northwest Passage in the Canadian Arctic. After five sick
        men were sent home from Greenland, 129 officers and men went on. Both ships were beset in the ice off King
        William Island in September 1846 and are thought never to have sailed again. Franklin died in June 1847,
        the ships were abandoned in April 1848, and the survivors set out on foot for the mainland and vanished.
        This replay follows the ships to Beechey Island and the trap, the retreat, and the searches from 1848 that
        led in 1859 to the discovery of the Victory Point note.""",
        outcome="""None of the 129 came home. The search, its relics and the 1859 note pieced together the end, and
        the wrecks of Erebus and Terror were found only in 2014 and 2016.""",
        uncertainty="""The only first-hand record of the expedition's progress is the Victory Point note, which
        misdates the Beechey Island winter to 1846–47. The ships' track through Wellington Channel and Peel Sound,
        the retreat toward the Back River and the search ships' tracks are reconstructed from the note, the finds
        and the geography, and the Mackenzie overland party and Fox's winter quarters are placed only
        approximately. The last sighting is put in Baffin Bay, with the ships waiting to cross to Lancaster Sound,
        in one account, and on 26 July 1845 in Lancaster Sound, moored to an iceberg, in another. Fitzjames is
        described both as second-in-command of Erebus under Franklin and as the ship's commander, with Franklin as
        expedition leader. McClintock's survey of King William Island is dated 1857 in one account; another
        places it in his sledge journeys of 1859. The Greenland stop is given both as the Whalefish Islands in
        Disko Bay and as Whitefish Bay on Disko Island. David Woodman, from Inuit testimony, argues that most of the 105
        survivors lived past 1848 and some until 1851, against the older view that all died in 1848. The causes of
        death are debated. Henry Kellett's search from the Pacific and Robert McClure's voyage in HMS Investigator
        from 1850 are not followed here.""",
        legend=[{"swatch": "#b91c1c", "label": "Expedition route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Search ships", "style": "line"},
                {"swatch": "#b91c1c", "label": "Retreat area (reconstructed)", "style": "fill"}],
        sources=[{"title": "Franklin's lost expedition — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Franklin's_lost_expedition", "kind": "web"},
                 {"title": "John Franklin — Wikipedia", "url": "https://en.wikipedia.org/wiki/John_Franklin",
                  "kind": "web"},
                 {"title": "Leopold McClintock — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Leopold_McClintock", "kind": "web"},
                 {"title": "James Clark Ross — Wikipedia", "url": "https://en.wikipedia.org/wiki/James_Clark_Ross",
                  "kind": "web"}],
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
