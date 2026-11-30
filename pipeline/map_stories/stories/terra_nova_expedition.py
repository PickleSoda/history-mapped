"""Terra Nova Expedition, 1910-1913 — map story builder (schema 3, exploration).
Sources: the Wikipedia article "Terra Nova Expedition" (sections read through `research`).
Anchors: Cape Evans, Hut Point, Cape Crozier, Butter Point, Inexpressible Island, Cape Adare, Lyttelton, Cardiff, Cape Town,
Melbourne, Port Chalmers (P625/OSM via `places`). Reconstructed: the sea route, the sledging lines over the Barrier and the
Beardmore Glacier, the plateau leg and the pole point, the depot positions beyond their stated latitudes.
Left out: the Eastern Party's attempt on King Edward VII Land and Amundsen's camp at the Bay of Whales, which lie across the
180th meridian."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

CARDIFF = (-3.179, 51.482)
CAPE_TOWN = (18.417, -33.929)
MELBOURNE = (144.963, -37.814)
LYTTELTON = (172.721, -43.602)
PORT_CHALMERS = (170.622, -45.815)
CAPE_ADARE = (170.233, -71.283)
CAPE_CROZIER = (169.352, -77.510)
CAPE_EVANS = (166.412, -77.639)
HUT_POINT = (166.639, -77.846)
BUTTER_POINT = (164.213, -77.656)
INEXPRESSIBLE = (163.676, -74.897)
DRYGALSKI = (163.509, -75.380)
CORNER = (168.5, -78.3)         # conjectural: 40 miles from Hut Point
ONE_TON = (168.6, -79.48)       # 79 29 S, longitude conjectural
BARRIER_82 = (170.2, -82.5)
GATEWAY = (171.0, -83.7)        # foot of the Beardmore, conjectural
UPPER_GLACIER = (164.0, -85.3)  # conjectural
FARTHEST_85 = (162.0, -85.3)
PLATEAU87 = (157.0, -87.5)
POLE = (150.0, -89.8)           # conjectural: the plot cannot show the pole itself

# Sea waypoints (reconstructed): out of the Bristol Channel and west of Scilly, clear of Madeira, the Canaries and Cape
# Verde; round the Cape and Cape Otway into Port Phillip; out through Bass Strait, Cook Strait and down to Banks Peninsula;
# out of Lyttelton Harbour and into Otago Harbour; round the north of Ross Island into McMurdo Sound.
SEA1 = [CARDIFF, (-4.6, 51.35), (-6.2, 50.9), (-11.0, 45.0), (-19.0, 30.0), (-21.0, 17.0), (-25.0, 10.0),
        (-29.0, -21.5), (-5.0, -36.0), CAPE_TOWN]
SEA2 = [CAPE_TOWN, (18.1, -34.0), (18.2, -34.6), (20.0, -35.4), (50.0, -44.0), (100.0, -42.0), (141.0, -39.6),
        (143.6, -39.1), (144.64, -38.33), (144.8, -38.1), MELBOURNE]
SEA3 = [MELBOURNE, (144.8, -38.1), (144.64, -38.33), (144.6, -38.45), (146.2, -39.4), (147.0, -39.05), (155.0, -41.0),
        (171.8, -40.0), (174.3, -40.3), (174.55, -41.15), (174.4, -42.0), (173.5, -43.5), (172.85, -43.57), LYTTELTON]
ROSS_N = [(169.3, -77.25), (167.5, -77.1), (166.0, -77.1), (165.6, -77.4), (165.8, -77.62)]
PACK = (172.0, -69.0)
SEA4 = [LYTTELTON, (172.85, -43.57), (173.3, -43.6), (173.3, -44.0), (171.0, -45.6), (170.75, -45.76), PORT_CHALMERS,
        (170.75, -45.76), (171.1, -45.85), (172.0, -55.0), (175.0, -64.0), PACK, (171.5, -73.5), CAPE_CROZIER, *ROSS_N,
        CAPE_EVANS]
NORTH_OUT = [(165.8, -77.62), (165.6, -77.4), (166.0, -77.1), (166.5, -76.0), (169.5, -74.5), (171.5, -73.0)]
SEA5 = [CAPE_EVANS, *NORTH_OUT, (172.0, -71.0), (173.0, -62.0), (172.0, -52.0), (173.6, -44.0), (173.5, -43.5),
        (172.85, -43.57), LYTTELTON]

BARRIER = [HUT_POINT, CORNER, ONE_TON, (169.5, -80.5), BARRIER_82, GATEWAY]
GLACIER = [GATEWAY, (167.0, -84.5), UPPER_GLACIER]
PLATEAU = [UPPER_GLACIER, FARTHEST_85, PLATEAU87, (153.0, -88.8), POLE]
BACK_PLATEAU = [POLE, (153.0, -88.8), PLATEAU87, FARTHEST_85, UPPER_GLACIER]
BACK_GLACIER = [UPPER_GLACIER, (167.0, -84.5), GATEWAY]
BACK_BARRIER = [GATEWAY, BARRIER_82, (169.5, -80.5), ONE_TON, (167.0, -79.2)]
EVANS_DEATH = (170.0, -83.8)   # conjectural: near the foot of the glacier
OATES = (167.6, -79.8)         # conjectural
LAST_TENT = (168.76, -79.667)  # 79 40 S, 11 miles south of One Ton; conjectural longitude



def build() -> dict:
    st = Story()
    RN = ("Royal Navy", "Q172771")
    SC = ("Robert Falcon Scott", "Q102527")
    WIL = ("Edward Wilson", "Q919058")

    st.step("sails", "Terra Nova leaves Cardiff", "June 1910",
            """Terra Nova, a whaler bought for the British Antarctic Expedition, sailed from Cardiff on 15 June 1910. Scott was
            held back by expedition business and followed on a faster passenger liner, joining the ship in South Africa. The
            expedition was a private venture paid for by public subscriptions and a government grant, with seamen lent by the
            Admiralty. Scott's public appeal named the South Pole as its main objective; there was also a scientific programme
            and a plan to explore King Edward VII Land and Victoria Land. The long outward voyage ran down the Atlantic to
            South Africa.""",
            date=when(1910, 6, end=(1910, 9)), camera={"center": [10.0, 5.0], "zoom": 2.0},
            entities=[ent("Terra Nova Expedition", "Q973919", role="the expedition"),
                      ent(*SC, role="leader"), ent(*RN, role="lent seamen")])
    st.state("sea", active=True, line=chain(SEA1))
    st.state("cardiff", active=True)
    st.state("capetown", active=True)
    st.put("ship", start=list(CARDIFF), at=list(CAPE_TOWN), move="sail", via=SEA1[1:-1])
    conj(st)

    st.step("melbourne", "A telegram in Melbourne", "October 1910",
            """Scott left Terra Nova at Melbourne to raise more money while the ship went on to New Zealand. Waiting for him
            was a telegram from Roald Amundsen saying he was proceeding south, the first sign that the British were in a
            race. Scott told the press his plans would not change and that he would not give up the scientific programme to
            win it. He rejoined the ship in New Zealand, where dogs, Siberian ponies and three motor sledges came aboard.""",
            date=when(1910, 10, end=(1910, 11)), camera={"center": [150.0, -40.0], "zoom": 3.4},
            entities=[ent(*SC, role="leader"), ent("Amundsen's South Pole expedition", "Q8414", role="rival expedition")])
    st.state("sea", line=sea_chain(SEA1, SEA2, SEA3))
    st.state("melbourne", active=True)
    st.state("lyttelton", active=True)
    st.put("ship", at=list(LYTTELTON), move="sail", via=SEA2[1:] + SEA3[1:-1])
    conj(st)

    st.step("ice", "Storm and pack ice", "December 1910",
            """Overloaded, the ship left Port Chalmers on 29 November 1910. A storm in the first days of December swept away
            two ponies, a dog, coal and petrol, and the crew bailed with buckets when the pumps failed. On 10 December
            Terra Nova reached the southern pack ice and was held there for twenty days, a delay that used up 6.1 long tons of
            coal. Scott blamed sheer bad luck. The ship broke clear and pushed on across the Ross Sea.""",
            date=when(1910, 12, end=(1910, 12)), camera={"center": [172.0, -62.0], "zoom": 3.4},
            entities=[ent(*SC, role="leader")])
    st.state("sea", line=sea_chain(SEA1, SEA2, SEA3, SEA4[:SEA4.index(PACK) + 1]))
    st.state("chalmers", active=True)
    st.put("ship", start=list(LYTTELTON), at=list(PACK), move="sail", via=SEA4[1:SEA4.index(PACK)])
    conj(st)
    st.note((173.0, -66.0), "Held in pack ice for 20 days", "event", conjectural=True)

    st.step("evans", "A winter base at Cape Evans", "January 1911",
            """Terra Nova arrived off Ross Island on 4 January 1911. After looking at Cape Crozier, Scott took the ship into
            McMurdo Sound and chose a cape remembered as the Skuary, fifteen miles north of the old Discovery hut at Hut
            Point. He renamed it Cape Evans. The ponies, dogs and motor sledges were landed, one sledge lost in the
            unloading, and a prefabricated hut of fifty by twenty-five feet was habitable by 18 January.""",
            date=when(1911, 1, end=(1911, 1)), camera={"center": [168.0, -77.6], "zoom": 6.5},
            entities=[ent(*SC, role="leader"), ent("Discovery Expedition", "Q1031706", role="earlier expedition")])
    st.state("sea", line=sea_chain(SEA1, SEA2, SEA3, SEA4))
    st.state("crozier", active=True)
    st.state("evans", active=True, state="founded")
    st.state("hut", active=True)
    st.put("ship", at=list(CAPE_EVANS), move="sail", via=SEA4[SEA4.index(PACK) + 1:-1])

    st.step("depots", "Laying the depots", "January 1911",
            """The first season went to stocking the Barrier for the polar journey. Twelve men with eight ponies and two dog
            teams left on 27 January, and set up Corner Camp forty miles from Hut Point on 4 February. Scott turned back
            short of 80 degrees to spare the ponies and put One Ton Depot at 79 degrees 29 minutes south, more than thirty
            miles short of plan. Of the eight ponies only two came home. Taylor, Debenham, Wright and Edgar Evans meanwhile
            worked geologically from Butter Point.""",
            date=when(1911, 1, end=(1911, 3)), camera={"center": [167.5, -78.8], "zoom": 5.0},
            entities=[ent(*SC, role="leader"), ent("Edgar Evans", "Q979325", role="geological party"),
                      ent("Thomas Griffith Taylor", "Q2569366", role="geologist"),
                      ent("Frank Debenham", "Q1430813", role="geologist")])
    st.state("corner", active=True)
    st.state("onetondepot", active=True, state="founded")
    st.state("butter", active=True)
    st.state("depotline", active=True, line=chain([HUT_POINT, CORNER, ONE_TON]))
    st.hide("ship")
    st.put("depot", start=list(HUT_POINT), at=list(ONE_TON), move="march", via=[CORNER])
    conj(st)

    st.step("north", "The Northern Party goes to Cape Adare", "February 1911",
            """Campbell's party had sailed east to explore King Edward VII Land but failed to land there, and on the way back
            found Amundsen's expedition camped in the Bay of Whales. After reporting this at Cape Evans, the party became the
            Northern Party. On 9 February 1911 they sailed north and reached Robertson Bay near Cape Adare on 17 February,
            where they built a hut by Borchgrevink's old quarters and wintered. Next summer the state of the sea ice and their
            failure to find a route into the interior kept them from carrying out their exploration plans in full.""",
            date=when(1911, 2, end=(1911, 2)), camera={"center": [168.0, -74.0], "zoom": 4.4},
            entities=[ent("Victor Campbell", "Q2561572", role="leader of the Northern Party"),
                      ent("Cape Adare", "Q619297", role="hut site")])
    st.state("adare", active=True)
    st.hide("depot")
    st.state("depotline", line=chain([HUT_POINT, CORNER, ONE_TON]))
    st.put("northern", start=list(CAPE_EVANS), at=list(CAPE_ADARE), move="sail", via=NORTH_OUT + [(171.0, -71.2)])
    conj(st)

    st.step("crozierwalk", "The worst journey in the world", "June 1911",
            """Wilson, Bowers and Cherry-Garrard set out on 27 June 1911 to fetch emperor penguin eggs from Cape Crozier, a
            winter journey no one had tried. It took 19 days to cover the 60 miles in darkness, and on
            5 July the temperature fell below minus 61 degrees Celsius. They reached Crozier on 15 July and built an igloo,
            which a blizzard almost destroyed,
            carrying off their tent, found half a mile away. They were back at Cape Evans on 1 August with three eggs.""",
            date=when(1911, 6, end=(1911, 8)), camera={"center": [167.8, -77.7], "zoom": 7.5},
            entities=[ent(*WIL, role="planned the journey"), ent("Henry Bowers", "Q130077", role="member"),
                      ent("Apsley Cherry-Garrard", "Q498976", role="member and author")])
    st.hide("northern")
    st.hide("depot")
    st.state("crozierline", active=True, line=chain([CAPE_EVANS, HUT_POINT, (168.0, -77.8), CAPE_CROZIER]))
    st.put("wintertrio", start=list(CAPE_EVANS), at=list(CAPE_CROZIER), move="march", via=[HUT_POINT, (168.0, -77.8)])
    conj(st)

    st.step("setoff", "Setting out for the Pole", "November 1911",
            """The motor party under Lieutenant Evans left Cape Evans on 24 October 1911, but by 1 November both motor sledges had
            failed after little more than 50 miles, and the men hauled the loads on by hand to 80 degrees 30 minutes south.
            Scott's main party of ponies and dogs started on 1 November and caught them there on 21 November. Because progress
            was slower than expected, Scott decided to take the dogs further than planned.
            The plan was for sixteen men to cross the Barrier, then twelve to climb the glacier and a single group to go on
            alone to the Pole.""",
            date=when(1911, 10, end=(1911, 11)), camera={"center": [168.5, -80.0], "zoom": 5.4},
            entities=[ent(*SC, role="leader"), ent("Edward L. Atkinson", "Q476650", role="surgeon, with the supporting parties")])
    st.hide("wintertrio")
    st.state("polarline", active=True, line=chain(BARRIER[:4]))
    st.put("polar", start=list(CAPE_EVANS), at=list(BARRIER[3]), move="march", via=[HUT_POINT, CORNER, ONE_TON])
    conj(st)

    st.step("glacier", "Up the Beardmore", "December 1911",
            """On 4 December the party reached the Gateway, the way from the Barrier onto the Beardmore Glacier, and a
            blizzard held them until 9 December. The remaining ponies were shot as planned and the dogs sent back on 11
            December. The men now hauled their own sledges. They reached the polar plateau on 20 December, and on 22
            December, at 85 degrees 20 minutes south, Scott sent back Atkinson, Cherry-Garrard, Wright and Keohane.""",
            date=when(1911, 12, end=(1911, 12)), camera={"center": [166.0, -83.0], "zoom": 3.4},
            entities=[ent(*SC, role="leader")])
    st.state("polarline", line=chain(BARRIER, GLACIER))
    st.state("gateway", active=True)
    st.put("polar", at=list(UPPER_GLACIER), move="march", via=BARRIER[4:] + GLACIER[1:-1])
    conj(st)

    st.step("pole", "The Pole, 17 January 1912", "January 1912",
            """On 3 January 1912, at 87 degrees 32 minutes south, Scott chose the polar party: himself, Wilson, Oates,
            Bowers and Edgar Evans. Lieutenant Evans, Lashly and Crean turned back. The five passed Shackleton's farthest
            south on 9 January, and seven days later, some fifteen miles short of the Pole, they saw Amundsen's black flag.
            They reached the Pole the next day, 17 January, 34 days after the Norwegians. Scott wrote that it was an awful place.""",
            date=when(1912, 1, end=(1912, 1)), camera={"center": [158.0, -85.0], "zoom": 3.0},
            entities=[ent(*SC, role="leader"), ent(*WIL, role="polar party"), ent("Lawrence Oates", "Q317941", role="polar party"),
                      ent("Henry Bowers", "Q130077", role="polar party"), ent("Roald Amundsen", "Q926", role="arrived first")])
    st.state("polarline", line=chain(BARRIER, GLACIER, PLATEAU))
    st.state("pole", active=True, state="captured", by="uk")
    st.put("polar", at=list(POLE), move="march", via=PLATEAU[1:-1])
    conj(st)

    st.step("return", "The return: Evans dies", "February 1912",
            """The party made good marches at first, but Edgar Evans, frostbitten and injured, was failing, and Oates's feet
            worsened. On 7 February they began the descent to the Barrier and had trouble finding a depot. Evans collapsed
            near the foot of the glacier and died on 17 February. In the same week Lieutenant Evans, struck by scurvy, was
            hauled on a sledge until Crean walked alone to Hut Point on 18 February and Atkinson brought Evans in.""",
            date=when(1912, 2, end=(1912, 2)), camera={"center": [164.0, -84.0], "zoom": 3.6},
            entities=[ent("Edgar Evans", "Q979325", role="died on the glacier"),
                      ent("Edward Evans, 1st Baron Mountevans", "Q335999", role="invalided with scurvy")])
    st.state("evansdeath", active=True)
    st.put("polar", at=list(EVANS_DEATH), move="march", via=BACK_PLATEAU[1:] + BACK_GLACIER[1:-1])
    conj(st)

    st.step("relief", "Relief that came too late", "February 1912",
            """Terra Nova arrived from New Zealand on 9 February 1912, and Atkinson first had the ship unloaded. He left with the dog driver
            Dimitri on 13 February to meet Scott on the Barrier but got no further than Hut Point, where the rescue of
            Lieutenant Evans took over. Cherry-Garrard, sent in his place on 25 February with Dimitri, was told to go only
            as far as One Ton Depot, which in effect cancelled Scott's orders to meet him further south. Cherry-Garrard
            reached the depot on 4 March, waited there for Scott, and turned for home on 10 March.""",
            date=when(1912, 2, end=(1912, 3)), camera={"center": [167.5, -81.0], "zoom": 3.8},
            entities=[ent("Apsley Cherry-Garrard", "Q498976", role="sent to One Ton Depot"),
                      ent("Edward L. Atkinson", "Q476650", role="commanded at Cape Evans")])
    st.put("relief", start=list(CAPE_EVANS), at=list(ONE_TON), move="march", via=[HUT_POINT, CORNER])
    conj(st)

    st.step("tent", "The last camp", "March 1912",
            """Scott reached the 82 degrees 30 minutes south meeting point for the dog teams three days ahead of schedule, and on
            27 February wrote that their position was critical. The dogs did not appear, an unexpected drop in temperature made the
            surfaces poor, and the depots were short of fuel. With Oates's frostbitten foot slowing them further, marches fell
            below five miles a day, and by 10 March Scott saw that the dogs were not coming. In mid-March Oates walked out of
            the tent to his death. Scott, Wilson and Bowers were stopped by a blizzard on 20 March, eleven miles south of One
            Ton Depot. Scott's last entry is dated 29 March.""",
            date=when(1912, 3, end=(1912, 3)), camera={"center": [168.5, -81.0], "zoom": 4.2},
            entities=[ent("Lawrence Oates", "Q317941", role="died in mid-March"),
                      ent(*SC, role="died about 29 March"), ent(*WIL, role="died with Scott"),
                      ent("Henry Bowers", "Q130077", role="died with Scott")])
    st.state("lasttent", active=True, state="destroyed")
    st.state("polarline", line=chain(BARRIER, GLACIER, PLATEAU))
    st.hide("relief")
    st.put("polar", at=list(LAST_TENT), move="march", via=BACK_BARRIER[1:3])
    conj(st)

    st.step("inexp", "The Northern Party on Inexpressible Island", "April 1912",
            """Terra Nova, back from New Zealand on 4 January 1912, moved the Northern Party to Evans Cove, about 250 miles
            south of Cape Adare. Pack ice kept the ship from picking them up in February, so they spent the winter in a snow cave
            on Inexpressible Island, ill with frostbite and dysentery, eking out meagre rations with seal and fish. Atkinson tried to reach
            them on 17 April but was turned back. They set out on 30 September and reached Cape Evans on 7 November,
            crossing the Drygalski Ice Tongue.""",
            date=when(1912, 4, end=(1912, 11)), camera={"center": [165.0, -76.0], "zoom": 5.4},
            entities=[ent("Victor Campbell", "Q2561572", role="Northern Party leader"),
                      ent("Raymond Priestley", "Q1558934", role="geologist")])
    st.hide("polar")
    st.hide("relief")
    st.state("island", active=True)
    st.state("northline", active=True, line=chain([INEXPRESSIBLE, DRYGALSKI, (164.8, -76.6), CAPE_EVANS]))
    st.put("northern", start=list(INEXPRESSIBLE), at=list(CAPE_EVANS), move="march", via=[DRYGALSKI, (164.8, -76.6)])
    conj(st)

    st.step("found", "The tent is found", "November 1912",
            """The men at Cape Evans waited out the winter and decided to look for Scott before the Northern Party. Atkinson's
            search party left on 29 October 1912 with mules. On 12 November they found the tent eleven miles south of One
            Ton Depot, with Scott, Wilson and Bowers dead, and read the diaries. They collapsed the tent over the bodies
            and raised a cairn topped with a cross of Gran's skis. Oates was not found, only his sleeping bag.""",
            date=when(1912, 10, end=(1912, 11)), camera={"center": [168.0, -79.0], "zoom": 6.0},
            entities=[ent("Edward L. Atkinson", "Q476650", role="led the search"),
                      ent("Tryggve Gran", "Q32812", role="member, ski cross")])
    st.hide("northern")
    st.state("lasttent", state="destroyed")
    st.state("cairn", active=True)
    st.put("search", start=list(CAPE_EVANS), at=list(LAST_TENT), move="march", via=[HUT_POINT, CORNER, ONE_TON])
    conj(st)

    st.step("home", "Terra Nova returns", "January 1913",
            """Terra Nova arrived on 18 January 1913. A large wooden cross naming the five dead, with a line from
            Tennyson's Ulysses, was set on Observation Hill above Hut Point before the final departure. Atkinson and
            Pennell rowed into Oamaru on 10 February 1913 and sent a coded message on the fate of the party, then went to
            meet the ship at Lyttelton. In Britain the loss of Scott's party overshadowed even
            Amundsen's feat, and for many years Scott was seen as a tragic hero.""",
            date=when(1913, 1, end=(1913, 2)), camera={"center": [170.0, -60.0], "zoom": 3.4},
            entities=[ent(*RN, role="expedition seamen"), ent("Harry Pennell", "Q1445505", role="carried the news")])
    st.hide("search")
    st.state("sea", line=sea_chain(SEA1, SEA2, SEA3, SEA4, SEA5))
    st.put("ship", start=list(CAPE_EVANS), at=list(LYTTELTON), move="sail", via=SEA5[1:-1])
    conj(st)

    features = [
        city("cardiff", CARDIFF, "Cardiff", name="Cardiff", kind="port"),
        city("capetown", CAPE_TOWN, "Cape Town", name="Cape Town", kind="port"),
        city("melbourne", MELBOURNE, "Melbourne", name="Melbourne", kind="port"),
        city("lyttelton", LYTTELTON, "Lyttelton", name="Lyttelton", kind="port"),
        city("chalmers", PORT_CHALMERS, "Port Chalmers", name="Port Chalmers", kind="port"),
        city("adare", CAPE_ADARE, "Cape Adare hut", name="Cape Adare", qid="Q619297", kind="site"),
        city("crozier", CAPE_CROZIER, "Cape Crozier", name="Cape Crozier", kind="site"),
        city("evans", CAPE_EVANS, "Cape Evans", name="Cape Evans", kind="site"),
        city("hut", HUT_POINT, "Hut Point", name="Hut Point", kind="site"),
        city("butter", BUTTER_POINT, "Butter Point", name="Butter Point", kind="site"),
        city("island", INEXPRESSIBLE, "Inexpressible Island", name="Inexpressible Island", kind="site"),
        city("corner", CORNER, "Corner Camp", name="Corner Camp", kind="site"),
        city("onetondepot", ONE_TON, "One Ton Depot", name="One Ton Depot", kind="site"),
        city("gateway", GATEWAY, "The Gateway", name="The Gateway", kind="site"),
        city("evansdeath", EVANS_DEATH, "Edgar Evans dies, 17 Feb", name="Edgar Evans's death", kind="site"),
        city("pole", POLE, "South Pole, 17 Jan 1912", name="South Pole", kind="site"),
        city("lasttent", LAST_TENT, "Last camp, March 1912", name="Last camp", kind="site"),
        city("cairn", offset(LAST_TENT, east=3000, north=0), "Cairn over the tent", name="Cairn", kind="site"),
        march("sea", "Terra Nova's voyage", sea_chain(SEA1), route_kind="voyage"),
        march("depotline", "Depot line to One Ton", chain([HUT_POINT, CORNER]), route_kind="campaign"),
        march("crozierline", "Winter journey to Cape Crozier", chain([CAPE_EVANS, HUT_POINT]), route_kind="campaign"),
        march("polarline", "Scott's route to the Pole", chain(BARRIER[:2]), route_kind="campaign"),
        march("northline", "Northern Party's march", chain([INEXPRESSIBLE, DRYGALSKI]), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="terra-nova-expedition", kind="exploration",
        entity={"name": "Terra Nova Expedition", "wikidata": "Q973919"},
        title="Terra Nova Expedition, 1910–1913", date_label="1910–1913", year=1910,
        period={"start": {"year": 1910, "month": 6}, "end": {"year": 1913, "month": 2}},
        camera={"center": [150.0, -60.0], "zoom": 2.2},
        intro="""The British Antarctic Expedition, named after its supply ship Terra Nova, was led by Captain Robert Falcon
        Scott and ran from 1910 to 1913. Scott wanted to carry on the scientific work he began on the Discovery Expedition
        and to be first to the geographic South Pole. A scientific staff worked from a hut at Cape Evans on Ross Island,
        while other parties explored Victoria Land. Scott and four companions reached the Pole on 17 January 1912 and found
        that Amundsen's Norwegians had been there 34 days earlier. All five died on the way back. This story follows the
        ship from Cardiff to the Ross Sea, the depot-laying, the winter journey, the polar march and the search that found
        the tent.""",
        outcome="""Scott, Wilson, Bowers, Oates and Edgar Evans died on the return from the Pole; their diaries and the tent
        were found in November 1912, and the Northern Party survived a winter in an ice cave.""",
        uncertainty="""The Antarctic routes are reconstructions between named points; the Barrier line, the Beardmore ascent,
        the plateau leg and the pole marker are conjectural. One Ton Depot and the last tent sit at their stated latitudes
        and Corner Camp at its stated distance from Hut Point, with guessed longitudes; the Gateway and the place of Edgar
        Evans's death are guesses. The ocean route is a plausible track, with the calls in South Africa and New Zealand
        placed at Cape Town and Lyttelton by guesswork. Terra Nova came back from New Zealand on 4 January 1912 to move the
        Northern Party, and is said to have arrived from New Zealand on 9 February, when Atkinson had her unloaded; her
        arrival is also put at the beginning of February and at mid-February. The polar party was chosen on 3 January 1912
        at 87 degrees 32 minutes south by one account, and by 4 January at 87 degrees 34 minutes by another; the dog teams'
        meeting point is given as 82 degrees 30 minutes and as 82 degrees south, and the last camp as 11 miles and about
        12.5 miles short of One Ton Depot. Oates's last day is given as 16 March, the date of Scott's letter to Sir Edgar
        Speyer, and as 17 March, his 32nd birthday; Scott's diary entry for it is dated 16 or 17 March and says Oates had
        walked out the previous day. The Eastern Party's King Edward VII Land attempt and Amundsen's camp in the Bay of
        Whales are left out.""",
        legend=[{"swatch": "#1d4ed8", "label": "Sea voyage (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Sledging routes (reconstructed)", "style": "line"},
                {"swatch": "#6b7280", "label": "Base, depot or camp", "style": "dot"}],
        sources=[{"title": "Terra Nova Expedition — Wikipedia", "url": "https://en.wikipedia.org/wiki/Terra_Nova_Expedition", "kind": "web"}],
        sides=[{"id": "uk", "name": "British Antarctic Expedition", "color": "#1d4ed8",
                "polity": {"name": "United Kingdom of Great Britain and Ireland", "wikidata": "Q174193"}}],
        units=[{"id": "ship", "side": "uk", "kind": "ship", "label": "Terra Nova"},
               {"id": "depot", "side": "uk", "kind": "group", "label": "Depot-laying party"},
               {"id": "northern", "side": "uk", "kind": "expedition", "label": "Northern Party"},
               {"id": "wintertrio", "side": "uk", "kind": "group", "label": "Wilson, Bowers, Cherry-Garrard"},
               {"id": "polar", "side": "uk", "kind": "expedition", "label": "Scott's polar party"},
               {"id": "relief", "side": "uk", "kind": "group", "label": "Cherry-Garrard and Dimitri"},
               {"id": "search", "side": "uk", "kind": "expedition", "label": "Atkinson's search party"}],
        features=features,
    )
