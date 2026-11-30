"""Imperial Trans-Antarctic Expedition, 1914-1917 - map story builder (schema 3, exploration).
Sources: the Wikipedia article 'Imperial Trans-Antarctic Expedition' (sections on the voyage, the drift, the ice camps, the
Elephant Island landing, the James Caird voyage, the South Georgia crossing, the rescue and the Ross Sea party), read through
`brief` and `research`.
Anchors: Elephant Island, Cape Wild, Grytviken, Stromness, Punta Arenas, Port Stanley, Paulet Island, Cape Evans and Hut Point
from OSM/Wikidata points; the trapped position (76 34 S, 31 30 W), the May 1915 position (75 23 S, 42 14 W) and the abandonment
position (69 05 S, 51 30 W) from the article's own coordinates.
Reconstructed: the outward sea lanes, the drift line between those fixes, Ocean and Patience Camp, the boat passage to Elephant
Island, the James Caird's track, the South Georgia walking line and the rescue ships' tracks.
Scope note: every feature stays in the Atlantic and Weddell Sea sector except the Ross Sea party, which sits at Cape Evans in the
east hemisphere; nothing crosses the 180th meridian and no leg joins the two sectors."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# places (lon, lat)
PLYMOUTH = (-4.142, 50.371)            # OSM
BUENOS_AIRES = (-58.389, -34.610)      # OSM
GRYTVIKEN = (-36.510, -54.281)         # OSM / Wikidata P625
TRAPPED = (-31.5, -76.567)             # 76 34 S 31 30 W, article
SOUTHMOST = (-33.5, -76.967)           # 76 58 S, longitude interpolated (conjectural)
MAY_1915 = (-42.233, -75.383)          # 75 23 S 42 14 W, article
ABANDON = (-51.5, -69.083)             # 69 05 S 51 30 W, article
PATIENCE_MAR = (-53.6, -63.6)          # latitude of Paulet, about 111 km east of it (article); derived
PAULET = (-55.791, -63.580)            # OSM
ELEPHANT = (-55.215, -61.168)          # OSM
CAPE_WILD = (-54.861, -61.098)         # OSM
KING_HAAKON = (-37.353, -54.166)       # OSM
STROMNESS = (-36.712, -54.160)         # OSM
PUNTA_ARENAS = (-70.908, -53.163)      # P625
STANLEY = (-57.857, -51.693)           # OSM
MONTEVIDEO = (-56.191, -34.906)        # OSM
CAPE_EVANS = (166.412, -77.639)        # OSM
HUT_POINT = (166.639, -77.846)         # OSM

LEG_OUT1 = [PLYMOUTH, (-9.5, 46.0), (-18.0, 30.0), (-28.0, 8.0), (-33.0, -5.0), (-39.0, -22.0), (-50.0, -35.0), (-56.5, -35.0), BUENOS_AIRES]
LEG_OUT2 = [BUENOS_AIRES, (-55.0, -38.0), (-50.0, -44.0), (-44.0, -50.0), (-35.5, -53.4), GRYTVIKEN]
LEG_PACK = [GRYTVIKEN, (-34.0, -56.0), (-30.0, -60.0), (-27.0, -64.0), (-26.0, -69.0), (-28.5, -73.0), TRAPPED]
DRIFT = [TRAPPED, SOUTHMOST, MAY_1915, (-47.0, -72.0), ABANDON]
CAMPS = [ABANDON, (-52.0, -67.0), PATIENCE_MAR]
BOATS = [PATIENCE_MAR, (-53.8, -62.4), (-54.6, -61.4), (-54.45, -61.12), (-54.68, -61.05), CAPE_WILD]  # off the SE coast, round the east point, west to Cape Wild
CAIRD = [CAPE_WILD, (-53.0, -60.0), (-47.0, -57.5), (-41.5, -56.0), (-38.8, -55.0), KING_HAAKON]
CROSS = [(-37.05, -54.19), (-36.92, -54.17), (-36.80, -54.14), STROMNESS]
RESCUE_A = [STROMNESS, (-40.0, -53.0), (-48.0, -57.0), (-53.4, -60.4), (-56.0, -56.0), (-57.4, -51.75), (-57.72, -51.66), STANLEY]  # pack ~70 mi short, then Port Stanley
RESCUE_Y = [PUNTA_ARENAS, (-69.6, -52.65), (-68.2, -52.35), (-65.0, -55.0), (-60.0, -58.5), (-56.0, -60.6), CAPE_WILD]

BRIT = ("British Empire", "Q8680")
WEDDELL = ("Weddell Sea", "Q173343")
SHACK = ("Ernest Shackleton", "Q957543")


def build() -> dict:
    st = Story()

    st.step("outbound", "Endurance sails south", "August - December 1914", """Shackleton's plan was to land a party on the Weddell
        Sea coast and march across the continent by way of the Pole, while a supporting party, carried by a second ship, laid supply depots from the
        Ross Sea. Endurance left Plymouth on 8 August 1914 without him and reached Buenos Aires, where he rejoined her and Hurley,
        Bakewell and the stowaway Blackborow came aboard. She arrived at South Georgia on 5 November, and after a month at the Grytviken whaling station she
        sailed for the ice on 5 December.""",
            date=when(1914, 8, end=(1914, 12)), camera={"center": [-35.0, -20.0], "zoom": 2.2},
            entities=[ent(*BRIT, role="home of the expedition", show=True), ent(*SHACK, role="leader"),
                      ent("Grytviken", "Q185672", role="month-long halt before the ice"),
                      ent("Perce Blackborow", "Q599469", role="stowaway")])
    st.state("outward", active=True, line=sea_chain(LEG_OUT1, LEG_OUT2))
    st.state("plymouth", active=True)
    st.state("buenosaires", active=True)
    st.state("grytviken", active=True)
    st.put("endurance", start=list(PLYMOUTH), at=list(GRYTVIKEN), move="sail",
           via=LEG_OUT1[1:-1] + [BUENOS_AIRES] + LEG_OUT2[1:-1])
    conj(st)

    st.step("pack", "Into the Weddell pack", "December 1914 - January 1915", """Pack ice appeared as far north as 57 degrees south, earlier
        than Shackleton had hoped, and the ship spent days stopped or threading leads. From 22 December the way opened and she ran
        deep into the Weddell Sea. A run south on 7-10 January brought her close to the ice walls of Coats Land. On 15 January she
        came abreast of a glacier bay that looked a good landing place, but Shackleton judged it too far north of Vahsel Bay, the
        intended base, a decision he later regretted. On 17 January, at 76 degrees 27 minutes south, he named the faintly seen land
        the Caird Coast, after his principal backer.""",
            date=when(1914, 12, end=(1915, 1)), camera={"center": [-31.0, -69.0], "zoom": 2.9},
            entities=[ent(*WEDDELL, role="sea of the attempt"), ent(*SHACK, role="leader")])
    st.state("packroute", active=True, line=sea_chain(LEG_PACK))
    st.state("vahsel", active=True)
    st.put("endurance", at=list(TRAPPED), move="sail", via=LEG_PACK[1:-1])
    conj(st)

    st.step("ross", "The Ross Sea party on the far side", "January 1915 - January 1917", """On the far side of Antarctica a second ship, Aurora,
        reached McMurdo Sound on 15 January 1915 with the party that was to lay depots for a crossing that never happened. In May she broke from her moorings
        in a gale and drifted away in the ice, leaving the shore party short of supplies. They still laid the depots to the foot of the
        Beardmore Glacier. Chaplain Spencer-Smith died, and Mackintosh and Hayward vanished on the sea ice in May 1916. The survivors
        were taken off by Aurora in January 1917.""",
            date=when(1915, 1, end=(1917, 1)), camera={"center": [166.5, -76.5], "zoom": 4.6},
            entities=[ent("Ross Sea party", "Q1514447", role="supply depot party"),
                      ent("Aeneas Mackintosh", "Q380910", role="commander of the Ross Sea party")])
    st.state("capeevans", active=True)
    st.state("hutpoint", active=True)
    st.hide("endurance")
    st.put("rossparty", start=list(CAPE_EVANS), at=list(HUT_POINT), move="march")
    conj(st)
    st.put("aurora", start=list(CAPE_EVANS), at=list(CAPE_EVANS))

    st.step("trapped", "Beset, and drifting north", "February - August 1915", """On 18 January 1915 the ship stopped for good at 76 degrees
        34 minutes south, and by 24 February Shackleton accepted a winter in the pack. The dogs went into ice kennels and the ship
        became winter quarters. At the end of March the drift had carried them just 95 miles since January, but it quickened with the
        season. By May the position was 75 degrees 23 minutes south, 42 degrees 14 minutes west. On 1 August the floe began to break
        up around the hull.""",
            date=when(1915, 2, end=(1915, 8)), camera={"center": [-40.0, -73.0], "zoom": 3.6},
            entities=[ent(*WEDDELL, role="the drifting pack"), ent("Frank Worsley", "Q1230344", role="captain of Endurance")])
    st.hide("rossparty")
    st.hide("aurora")
    st.state("drift", active=True, line=chain(DRIFT[:3]))
    st.state("pack", active=True)
    st.put("endurance", start=list(TRAPPED), at=list(MAY_1915), move="sail", via=[SOUTHMOST])
    conj(st)

    st.step("crushed", "The ship is crushed", "September - November 1915", """The worst squeeze came on 30 September. On 24 October the
        starboard side was forced against a floe, the hull bent and splintered, and sea water poured in. Stores and three lifeboats were
        lowered onto the ice. On 27 October, at 69 degrees 05 minutes south, 51 degrees 30 minutes west, with temperatures below minus
        26 degrees Celsius, Shackleton ordered the ship abandoned. A first march west with two boats on sledges gained about two miles in
        three days, and they settled at Ocean Camp. Endurance sank on 21 November.""",
            date=when(1915, 9, end=(1915, 11)), camera={"center": [-48.0, -70.0], "zoom": 4.0},
            entities=[ent("Endurance", "Q911858", role="the ship"), ent(*SHACK, role="leader"),
                      ent("Frank Hurley", "Q958587", role="photographer")])
    st.state("drift", line=chain(DRIFT))
    st.put("endurance", at=list(ABANDON), move="sail", via=[DRIFT[3]], state="sunk")
    st.put("party", start=list(ABANDON), at=list(ABANDON))
    conj(st)

    st.step("camps", "Ocean Camp and Patience Camp", "November 1915 - April 1916", """The ice carried the camp north at times seven miles a
        day. A second march began on 23 December through soft snow and pressure ridges. On 27 December McNish refused to work until
        Shackleton brought him to heel. Two days later, with only seven and a half miles made in seven days, Shackleton called a halt:
        it would take over three hundred days to reach land. Patience Camp became home for over three months. The dogs were shot, seal meat became the
        staple, and by 17 March the floe lay level with Paulet Island but about 60 nautical miles to its east, too far across broken
        ice to reach.""",
            date=when(1915, 11, end=(1916, 4)), camera={"center": [-53.0, -66.0], "zoom": 4.2},
            entities=[ent(*SHACK, role="leader"), ent("Harry McNish", "Q1379316", role="carpenter")])
    st.state("camps", active=True, line=chain(CAMPS))
    st.state("paulet", active=True)
    st.put("party", at=list(PATIENCE_MAR), move="sail", via=[CAMPS[1]])
    conj(st)

    st.step("boats", "Three boats to Elephant Island", "April 1916", """On 8 April the floe split under the camp. Next afternoon three
        boats were launched: Shackleton in the James Caird, Worsley in the Dudley Docker and Crean effectively commanding the Stancomb
        Wills. They worked through leads, often tied up to floes or dragged onto them to camp, and were soaked in icy water. On 14 April
        they lay off Elephant Island, whose south-east shore was cliff and glacier. Next day they rounded the eastern point to a narrow
        beach on the north side, then moved seven miles west to a long spit later named Cape Wild.""",
            date=when(1916, 4, end=(1916, 4)), camera={"center": [-54.0, -62.2], "zoom": 5.4},
            entities=[ent("Elephant Island", "Q988689", role="first landfall"), ent("Thomas Crean", "Q470767", role="commanded the Stancomb Wills"),
                      ent("Frank Wild", "Q591807", role="found the Cape Wild site")])
    st.hide("endurance")
    st.state("boatroute", active=True, line=sea_chain(BOATS))
    st.state("elephant", active=True)
    st.put("party", at=list(CAPE_WILD), move="sail", via=BOATS[1:-1])
    conj(st)

    st.step("island", "Waiting under the boats", "April - August 1916", """With winter closing in the men upturned two boats on stone walls
        to make a hut some five feet high. Wild took command and kept the men to routines of lookout, cooking, hunting and Saturday
        concerts. Blackborow's frostbitten toes were amputated on 15 June. By 23 August the pack lay dense around the island, food was
        short and Wild was considering a boat trip to Deception Island in October.""",
            date=when(1916, 4, end=(1916, 8)), camera={"center": [-54.9, -61.1], "zoom": 8.0},
            entities=[ent("Elephant Island", "Q988689", role="refuge"), ent("Frank Wild", "Q591807", role="in command"),
                      ent("Perce Blackborow", "Q599469", role="lost toes to frostbite")])
    st.hide("party")
    st.put("wildgroup", start=list(CAPE_WILD), at=list(CAPE_WILD))

    st.step("caird", "The voyage of the James Caird", "April - May 1916", """Shackleton chose Worsley, Crean, McNish, Vincent and McCarthy for an
        800-mile run to South Georgia in the 22.5-foot James Caird, launched 24 April with four weeks of food. Worsley's navigation depended
        on brief sightings of the sun. Ice built up on the hull, a gale on 5 May brought the largest waves Shackleton had seen in 26 years at
        sea, and South Georgia was sighted on 8 May. Hurricane winds delayed the landing at King Haakon Bay until 10 May.""",
            date=when(1916, 4, end=(1916, 5)), camera={"center": [-46.0, -57.5], "zoom": 4.2},
            entities=[ent("Voyage of the James Caird", "Q2143633", role="the boat journey"), ent("Frank Worsley", "Q1230344", role="navigator"),
                      ent("South Georgia", "Q1137202", role="destination", show=True)])
    st.state("cairdroute", active=True, line=sea_chain(CAIRD))
    st.state("kinghaakon", active=True)
    st.put("caird", start=list(CAPE_WILD), at=list(KING_HAAKON), move="sail", via=CAIRD[1:-1])
    conj(st)

    st.step("crossing", "Across South Georgia", "May 1916", """The boat was no longer fit for another sea passage, so Shackleton, Worsley and Crean
        left the others at Peggotty Camp and crossed the island's unmapped interior on foot. After a storm the sky cleared by two in
        the morning, and an hour later they set out. The goal was the whaling station at Stromness, about 26 miles away across the
        edge of the Allardyce Range. Prince Olav Harbour lay nearer, but was thought empty in winter. The march over the mountains and
        glaciers took some 36 hours.""",
            date=when(1916, 5, end=(1916, 5)), camera={"center": [-37.2, -54.2], "zoom": 8.5},
            entities=[ent("Thomas Crean", "Q470767", role="crossed the island"), ent("Frank Worsley", "Q1230344", role="crossed the island"),
                      ent("South Georgia", "Q1137202", role="the island", show=True)])
    st.hide("caird")
    st.hide("wildgroup")
    st.state("crossroute", active=True, line=chain(CROSS))
    st.state("stromness", active=True)
    st.put("crossing", start=[-37.05, -54.19], at=list(STROMNESS), move="march", via=CROSS[1:-1])
    conj(st)

    st.step("attempts", "Three failed rescue attempts", "May - July 1916", """Worsley guided a whaler to Peggotty Camp, and all six of the James
        Caird party were safe by 21 May. Shackleton then needed a ship. The whaler Southern Sky was ready to sail by the morning of 22 May
        but met pack 70 miles short of Elephant Island and went to Port Stanley, where the Admiralty told him nothing was available
        before October. A trawler lent by Uruguay started south on 10 June and was stopped by the ice. The schooner Emma left on 12 July
        and also failed to reach the island.""",
            date=when(1916, 5, end=(1916, 7)), camera={"center": [-52.0, -56.0], "zoom": 3.4},
            entities=[ent("Port Stanley", "Q12245", role="refuge of the first attempt"), ent("Punta Arenas", "Q51599", role="base of later attempts"),
                      ent(*SHACK, role="organised the rescue")])
    st.state("attemptroute", active=True, line=sea_chain(RESCUE_A))
    st.state("stanley", active=True)
    st.state("puntaarenas", active=True)
    st.put("rescue", start=list(STROMNESS), at=list(STANLEY), move="sail", via=RESCUE_A[1:-1])
    conj(st)

    st.step("yelcho", "Yelcho reaches the island", "August 1916", """After more than three months Shackleton persuaded the Chilean Navy to lend
        the small steam tug Yelcho. Captain Luis Pardo sailed from Punta Arenas on 25 August 1916. This time the seas were open. In thick
        fog the ship came up to Elephant Island, and at 11:40 a.m. on 30 August the fog lifted and the camp was seen. Within an hour all
        the men on the island were aboard and bound for Punta Arenas.""",
            date=when(1916, 8, end=(1916, 8)), camera={"center": [-62.0, -57.5], "zoom": 4.0},
            entities=[ent("Luis Pardo", "Q927454", role="captain of Yelcho"), ent("Chilean Navy", "Q208711", role="lent the Yelcho"),
                      ent("Elephant Island", "Q988689", role="the rescue", show=True)])
    st.hide("rescue")
    st.hide("crossing")
    st.put("wildgroup", start=list(CAPE_WILD), at=list(CAPE_WILD))
    st.state("yelchoroute", active=True, line=sea_chain(RESCUE_Y))
    st.put("yelcho", start=list(PUNTA_ARENAS), at=list(CAPE_WILD), move="sail", via=RESCUE_Y[1:-1])
    conj(st)

    st.step("end", "Home, and the end of the Ross Sea party", "January 1917", """Every man of the Weddell Sea party had come through alive. Elsewhere the
        cost was heavier. On 10 January 1917 the refitted Aurora reached Cape Evans to take off the Ross Sea party, having been held
        back by lack of money. Shackleton sailed in her as a supernumerary officer, since the governments that financed the relief had
        denied him command. Three men of that party had died. The crossing was never attempted, but the expedition came to be
        recognised as an epic feat of endurance.""",
            date=when(1917, 1, end=(1917, 1)), camera={"center": [166.5, -76.5], "zoom": 4.6},
            entities=[ent("Ross Sea party", "Q1514447", role="relieved"), ent(*SHACK, role="joined the relief ship")])
    st.hide("yelcho")
    st.hide("wildgroup")
    st.put("aurora", start=[166.3, -77.2], at=list(CAPE_EVANS), move="sail")
    conj(st)

    features = [
        city("plymouth", PLYMOUTH, "Plymouth", name="Plymouth", kind="port"),
        city("buenosaires", BUENOS_AIRES, "Buenos Aires", name="Buenos Aires", kind="port"),
        city("grytviken", GRYTVIKEN, "Grytviken", name="Grytviken", qid="Q185672", kind="port"),
        city("stromness", STROMNESS, "Stromness", name="Stromness", kind="port"),
        city("stanley", STANLEY, "Port Stanley", name="Port Stanley", qid="Q12245", kind="port"),
        city("puntaarenas", PUNTA_ARENAS, "Punta Arenas", name="Punta Arenas", qid="Q51599", kind="port"),
        site("vahsel", (-35.117, -77.817), "Vahsel Bay, intended base", "Vahsel Bay", None),
        site("paulet", PAULET, "Paulet Island", "Paulet Island", None),
        site("elephant", CAPE_WILD, "Cape Wild, Elephant Island", "Elephant Island", "Q988689"),
        site("kinghaakon", KING_HAAKON, "King Haakon Bay", "King Haakon Bay", None),
        site("capeevans", CAPE_EVANS, "Cape Evans", "Cape Evans", None),
        site("hutpoint", HUT_POINT, "Hut Point", "Hut Point", None),
        march("outward", "Endurance, Plymouth to South Georgia", sea_chain(LEG_OUT1, LEG_OUT2), route_kind="voyage"),
        march("packroute", "Endurance into the Weddell pack", sea_chain(LEG_PACK), route_kind="voyage"),
        march("drift", "Drift of the ship and floe (conjectural)", chain(DRIFT), route_kind="voyage"),
        march("camps", "Ocean and Patience Camp drift (conjectural)", chain(CAMPS), route_kind="voyage"),
        march("boatroute", "The three boats to Elephant Island", sea_chain(BOATS), route_kind="voyage"),
        march("cairdroute", "The James Caird to South Georgia", sea_chain(CAIRD), route_kind="voyage"),
        march("crossroute", "Crossing South Georgia on foot", chain(CROSS), route_kind="campaign"),
        march("attemptroute", "First rescue attempt, Southern Sky", sea_chain(RESCUE_A), route_kind="voyage"),
        march("yelchoroute", "Yelcho's rescue run", sea_chain(RESCUE_Y), route_kind="voyage"),
        region("pack", "extent", "Weddell Sea pack that held the ship",
               hull(TRAPPED, MAY_1915, ABANDON, (-36.0, -72.0), km=70), conjectural=True),
    ]
    return st.doc(
        schema=3, slug="imperial-trans-antarctic-expedition", kind="exploration",
        entity={"name": "Imperial Trans-Antarctic Expedition", "wikidata": "Q1162294"},
        title="Shackleton's Endurance expedition, 1914-1917", date_label="1914-1917", year=1914,
        period={"start": {"year": 1914, "month": 8}, "end": {"year": 1917, "month": 1}},
        camera={"center": [-45.0, -62.0], "zoom": 2.6},
        intro="""Ernest Shackleton meant to make the first crossing of the Antarctic continent, from the Weddell Sea by way of the Pole to the
            Ross Sea, with a supporting party, landed by a second ship, laying supply depots from the other side. Endurance sailed in
            August 1914 and was beset in the Weddell pack before she could land a shore party. She drifted north with the ice through
            the winter of 1915 and was crushed. The men
            then lived on floes, took three lifeboats to Elephant Island, and sent six men in the James Caird to South Georgia. Three of
            them crossed the island on foot to reach help. After four attempts the Chilean tug Yelcho took everyone off the island in
            August 1916. The Ross Sea party carried out its own ordeal on the other side of the continent.""",
        outcome="""The crossing was never made, but every man of the Weddell Sea party survived. The Ross Sea party laid its depots at the cost
            of three lives and was relieved in January 1917.""",
        uncertainty="""The outward sea lanes, the drift line between the dated fixes, Ocean and Patience Camp, the boat passage, the James
            Caird's track, the South Georgia walking line and the rescue ships' courses are reconstructed. The Ross Sea party is shown as
            sites only: its depot journeys and Aurora's drift are not traced, and no leg is drawn between the two sectors. Accounts
            differ in places. One has a storm on 18 May delay the South Georgia crossing until the early hours of 19 May, with
            Stromness reached on 20 May; another has the three men set out early on 18 May and a whale catcher sent for the others on
            the evening of 19 May. One calls Stromness Endurance's last port of call on the way out; another gives Grytviken. One has
            the Uruguayan trawler start south on 10 June and the schooner Emma, found through her owner at Punta Arenas, beaten by the
            pack; another has the Uruguayan mission launched on 9 June and Emma found while Shackleton searched the Falkland Islands,
            her engine failing.""",
        legend=[{"swatch": "#1d4ed8", "label": "Ship and boat voyages (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Crossing on foot (reconstructed)", "style": "line"},
                {"swatch": "#94a3b8", "label": "Pack ice that held the ship (approximate)", "style": "fill"}],
        sources=[{"title": "Imperial Trans-Antarctic Expedition - Wikipedia", "url": "https://en.wikipedia.org/wiki/Imperial_Trans-Antarctic_Expedition", "kind": "web"}],
        sides=[{"id": "p", "name": "Shackleton's expedition", "color": "#1d4ed8", "polity": {"name": BRIT[0], "wikidata": BRIT[1]}},
               {"id": "c", "name": "Chilean Navy", "color": "#b91c1c"}],
        units=[{"id": "endurance", "side": "p", "kind": "ship", "label": "Endurance"},
               {"id": "party", "side": "p", "kind": "expedition", "label": "Shackleton's party on the ice"},
               {"id": "wildgroup", "side": "p", "kind": "group", "label": "Wild's party on Elephant Island"},
               {"id": "caird", "side": "p", "kind": "ship", "label": "James Caird"},
               {"id": "crossing", "side": "p", "kind": "expedition", "label": "Shackleton, Worsley and Crean"},
               {"id": "rescue", "side": "p", "kind": "ship", "label": "Southern Sky"},
               {"id": "yelcho", "side": "c", "kind": "ship", "label": "Yelcho"},
               {"id": "rossparty", "side": "p", "kind": "expedition", "label": "Ross Sea party"},
               {"id": "aurora", "side": "p", "kind": "ship", "label": "Aurora"}],
        features=features,
    )
