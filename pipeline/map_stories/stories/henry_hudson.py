"""Henry Hudson's four voyages, 1607-1611 — map story builder (schema 3, exploration).
Sources: Wikipedia, Henry Hudson (sections on the 1607-08, 1609 and 1610-11 expeditions, the mutiny and Pricket's reliability),
read through `brief` and `research`.
Anchors: Tilbury, Gravesend, Amsterdam, Albany, Stuyvesant, LaHave, Dartmouth, Isfjorden, North Cape, Cape Farewell from their own points.
Reconstructed: every sea and river track (waypoints name capes, fjords and landfalls the sources give, joined by plausible sea lanes);
the wintering place and the mutiny spot in James Bay; the Greenland landfall of 1607 and the Novaya Zemlya turning point of 1608."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

TILBURY = (0.358, 51.461)          # P625
GRAVESEND = (0.369, 51.442)        # P625
AMSTERDAM = (4.883, 52.367)        # P625
DARTMOUTH = (-3.584, 50.351)       # place lookup
NORTH_CAPE = (25.786, 71.170)      # place lookup
LAHAVE = (-64.357, 44.292)         # P625
STUYVESANT = (-73.782, 42.390)     # place lookup
ALBANY = (-73.755, 42.651)         # place lookup
MANHATTAN = (-74.012, 40.704)      # New Amsterdam P625
CAPE_FAREWELL = (-43.912, 59.774)  # place lookup
ISFJORDEN = (14.814, 78.276)       # place lookup
WINTER = (-79.3, 51.6)             # James Bay, southern end: conjectural
MUTINY = (-80.1, 52.4)             # conjectural

# Thames estuary and the Suffolk/Norfolk coast, kept offshore
THAMES = [(0.75, 51.49), (1.1, 51.53), (1.7, 51.8), (2.2, 52.6)]
# 1607
S07A = [TILBURY, *THAMES, (1.0, 55.0), (-1.5, 60.0), (-10.0, 65.0), (-17.0, 69.5), (-19.5, 73.3)]
S07B = [(-19.5, 73.3), (-8.0, 76.0), (3.0, 77.8), (12.8, 78.0)]
S07C = [(12.8, 78.0), (10.8, 78.9), (9.5, 79.8)]
S07D = [(9.5, 79.8), (6.0, 76.0), (0.0, 66.0), (1.0, 58.0), *THAMES[::-1], TILBURY]
# 1608
S08A = [GRAVESEND, *THAMES, (3.0, 59.0), (4.0, 64.0), (14.0, 71.5), (26.0, 71.8), (40.0, 72.5), (51.5, 72.5)]
S08B = [(51.5, 72.5), (40.0, 72.5), (26.0, 71.8), (14.0, 71.5), (4.0, 64.0), (3.0, 59.0), *THAMES[::-1], GRAVESEND]
# 1609
LANDFALL = (-64.25, 44.2)          # off the LaHave mouth: conjectural
LOWER_BAY = (-74.03, 40.53)
RIVER = [(-74.04, 40.61), (-74.04, 40.68), (-74.02, 40.75), (-73.95, 40.85), (-73.88, 41.07), (-73.99, 41.31), (-73.94, 41.70), (-73.86, 42.22)]
S09A = [AMSTERDAM, (4.5, 52.5), (4.0, 53.5), (3.5, 57.0), (4.0, 62.5), (12.0, 68.0), (14.5, 69.2), (17.0, 70.25), (20.5, 70.95), (25.0, 71.8), (28.0, 72.0)]
S09B = [(28.0, 72.0), (12.0, 70.5), (-4.0, 61.5), (-25.0, 56.0), (-50.0, 45.5), (-63.5, 44.0), LANDFALL]
S09C = [LANDFALL, (-65.5, 43.1), (-68.0, 42.0), (-69.5, 42.0), (-69.8, 41.0), (-72.0, 40.3), (-74.5, 37.5), (-75.3, 37.0)]
S09D = [(-75.3, 37.0), (-74.6, 38.8), (-74.1, 39.3), (-73.85, 39.85), (-73.95, 40.47), LOWER_BAY]
S09E = [LOWER_BAY, *RIVER, STUYVESANT]
S09F = [STUYVESANT, *RIVER[::-1], LOWER_BAY, (-73.95, 40.47), (-60.0, 41.0), (-40.0, 45.0), (-20.0, 49.0), (-8.0, 49.7), (-5.2, 49.85),
        (-3.62, 50.15), (-3.54, 50.3)]
# 1610-11
STRAIT = [(-66.5, 61.15), (-68.0, 61.8), (-72.0, 62.45), (-74.3, 63.0), (-76.5, 62.9), (-77.6, 62.85), (-78.8, 62.0), (-79.0, 61.5)]
S10A = [GRAVESEND, *THAMES, (1.0, 56.0), (-2.0, 59.0), (-8.0, 61.5), (-14.0, 63.0), (-23.0, 63.6)]
S10B = [(-23.0, 63.6), (-35.0, 62.0), (-44.5, 59.4), (-52.0, 61.0), (-58.0, 60.5), (-63.5, 60.9)]
S10C = [(-63.5, 60.9), *STRAIT, (-80.5, 59.0), (-80.8, 56.0), (-80.5, 53.5), WINTER]
S11A = [WINTER, MUTINY]
S11B = [MUTINY, (-80.5, 54.0), (-80.5, 58.0), *STRAIT[::-1], (-63.5, 60.9), (-50.0, 60.5), (-30.0, 57.0), (-20.0, 54.0), (-11.0, 52.3)]

ENG = ("Kingdom of England", "Q179876")
VOC = ("Dutch East India Company", "Q159766")
MUSC = ("Muscovy Company", "Q1765656")
EIC = ("East India Company", "Q83164")
VIRG = ("Virginia Company", "Q1152507")
NN = ("New Netherland", "Q382593")
HUD = ("Henry Hudson", "Q179167")


def build() -> dict:
    st = Story()

    st.step("hopewell-1607", "Over the top of the world", "May 1607",
            """The Muscovy Company hired Hudson to look for a northerly way to the Pacific coast of Asia, in the belief that the summer sun would melt the ice
            of the high north. On 1 May 1607 he sailed in the 80-ton Hopewell with ten men and a boy. By 13 May the ship was off the east coast of Greenland,
            and he coasted north until 22 May, naming a very high mount like a round castle the Mount of God's Mercy and land at 73 degrees north Hold with Hope.
            The English and the Dutch were then contending for control of the north-west routes, and this was the first of Hudson's four tries.""",
            date=when(1607, 5, end=(1607, 5)), camera={"center": [-10.0, 67.0], "zoom": 3.0},
            entities=[ent(*ENG, role="flag of the expedition", show=True), ent(*MUSC, role="employer"), ent(*HUD, role="captain")])
    st.state("route07", active=True, line=chain(S07A))
    st.state("tilbury", active=True)
    st.put("hope", start=list(TILBURY), at=list(S07A[-1]), move="sail", via=S07A[1:-1])
    conj(st)
    st.note(offset(S07A[-1], east=250_000, north=-80_000), "Hold with Hope, 73 N", "event")

    st.step("spitsbergen-1607", "Spitsbergen and the ice wall", "Late May to September 1607",
            """Turning east, Hudson sighted Spitsbergen on 27 May, near the mouth of the bay he later named the Great Indraught, today's Isfjorden.
            On 13 July he and his crew reckoned they had reached 80 degrees 23 minutes north, though 79 degrees 23 minutes is more likely, and the next day
            they entered what he named Whales Bay. On 16 July they reached Hakluyt's Headland, at 79 degrees 49 minutes, thought the land ran on north when
            it really trended east, and met pack ice along its north coast. He turned back and was at Tilbury Hope on the Thames on 15 September. Many
            authors credit his whale reports with sending several nations whaling to the islands, a contentious claim: others point to Jonas Poole's
            reports of 1610 as what led to English whaling.""",
            date=when(1607, 5, end=(1607, 9)), camera={"center": [5.0, 66.5], "zoom": 2.2},
            entities=[ent("Svalbard", "Q25231", role="landfall", show=False), ent("Jonas Poole", "Q539447", role="his 1610 reports credited by others"),
                      ent(*ENG, show=True)])
    st.state("route07", line=chain(S07A, S07B, S07C, S07D))
    st.state("svalbard", active=True)
    st.put("hope", at=list(TILBURY), move="sail", via=S07B + S07C[1:] + S07D[1:-1])
    conj(st)
    st.note(S07C[-1], "Hakluyt's Headland, 79 49 N", "event")

    st.step("novaya-zemlya-1608", "East round Russia, 1608", "April to August 1608",
            """In 1608 the East India and Muscovy Companies sent Hudson out again in Hopewell, now to find a passage to the Indies east around northern Russia.
            He left London on 22 April and covered nearly 2,500 miles, reaching Novaya Zemlya well above the Arctic Circle in July. Even in summer the ice there
            was impenetrable, and he turned back, arriving at Gravesend on 26 August.""",
            date=when(1608, 4, end=(1608, 8)), camera={"center": [26.0, 62.0], "zoom": 2.6},
            entities=[ent(*EIC, role="co-sponsor"), ent(*MUSC, role="co-sponsor"), ent(*ENG, show=True)])
    st.state("route07", active=False)
    st.state("route08", active=True, line=chain(S08A, S08B))
    st.state("gravesend", active=True)
    st.state("novaya", active=True)
    st.put("hope", start=list(GRAVESEND), at=list(GRAVESEND), move="sail", via=S08A[1:] + S08B[1:-1])
    conj(st)

    st.step("amsterdam-1609", "A Dutch commission", "April to May 1609",
            """In 1609 the Dutch East India Company took Hudson on, to seek an eastern passage to Asia. While waiting in Amsterdam for orders and supplies he
            heard talk of a north-west way through America. He left on 4 April in the Halve Maen, the Half Moon, and sailed north round Norway. Somewhere east
            of the North Cape, in mid-May, ice blocked him as it had blocked every earlier such voyage, and he turned the ship around. Acting outside his
            instructions, he then pointed her west to try for a passage through North America.""",
            date=when(1609, 4, end=(1609, 5)), camera={"center": [14.0, 66.0], "zoom": 3.2},
            entities=[ent(*VOC, role="employer"), ent(*HUD, role="captain")])
    st.hide("hope")
    st.state("route08", active=False)
    st.state("route09", active=True, line=chain(S09A))
    st.state("amsterdam", active=True)
    st.put("half", start=list(AMSTERDAM), at=list(S09A[-1]), move="sail", via=S09A[1:-1])
    conj(st)
    st.note(S09A[-1], "Ice east of the North Cape: turned back", "event")

    st.step("lahave-1609", "Across the Atlantic to Nova Scotia", "July 1609",
            """Sailing west, the Halve Maen reached the Grand Banks of Newfoundland on 2 July and in mid-July made landfall near the LaHave area of what is now
            Nova Scotia. The Indigenous people there, used to trading with the French, were willing to trade beaver pelts, but apparently no trade took place.
            The ship lay about ten days while the crew replaced a broken mast and fished. On 25 July a dozen men went ashore with muskets and small cannon,
            assaulted the village near the anchorage, drove the people out and took their boat and other property, probably pelts and trade goods.""",
            date=when(1609, 7), camera={"center": [-40.0, 52.0], "zoom": 3.0},
            entities=[ent("LaHave", "Q3209812", role="landfall area"), ent(*VOC, role="employer")])
    st.state("route09", line=chain(S09A, S09B))
    st.state("lahave", active=True)
    st.put("half", at=list(LANDFALL), move="sail", via=S09B[1:-1])
    conj(st)

    st.step("coast-1609", "Down the American coast", "August to early September 1609",
            """On 4 August the ship was at Cape Cod. Hudson ran south to the mouth of the Chesapeake but did not enter, turning to follow the coast northward
            instead, and so found Delaware Bay. On 3 September he came to the estuary of the river first called the North River, or Mauritius, now named for him.
            He was not the first European there, since the estuary had been known since Verrazzano's voyage of 1524. On 6 September John Colman of the crew
            was killed by local people with an arrow to the neck.""",
            date=when(1609, 8, end=(1609, 9)), camera={"center": [-72.0, 40.5], "zoom": 5.0},
            entities=[ent("Giovanni da Verrazzano", "Q147676", role="earlier visitor, 1524"), ent("John Colman", "Q6226754", role="crewman, killed"),
                      ent(*VOC, role="employer")])
    st.state("route09", line=chain(S09A, S09B, S09C, S09D))
    st.state("manhattan", active=True)
    st.put("half", at=list(S09D[-1]), move="sail", via=S09C[1:] + S09D[1:-1])
    conj(st)
    st.note(S09C[-1], "Chesapeake mouth, not entered", "event")

    st.step("river-1609", "Up the river", "11 to 23 September 1609",
            """On 11 September Hudson took the ship into Upper New York Bay, and the next day 28 Lenape canoes came out, from whom he bought oysters and beans.
            Over about ten days the Halve Maen ascended the river as far as the neighbourhood of Stuyvesant Landing, and the ship's boat, with five men,
            went on to the vicinity of today's Albany. On 23 September Hudson decided to return to Europe. Along the river he had traded with several
            native groups, mainly for furs, and his voyage established Dutch claims to the region and to its fur trade.""",
            date=when(1609, 9, end=(1609, 9)), camera={"center": [-73.9, 41.6], "zoom": 6.2},
            entities=[ent("Lenape", "Q82048", role="trading partners"), ent(*NN, role="Dutch colony that followed", show=False),
                      ent("Albany", "Q24861", role="boat party's furthest point")])
    st.state("route09", line=chain(S09A, S09B, S09C, S09D, S09E))
    st.state("reach", active=True, area=hull(MANHATTAN, STUYVESANT, ALBANY, km=12))
    st.state("albany", active=True)
    st.put("half", at=list(STUYVESANT), move="sail", via=S09E[1:-1])
    conj(st)
    st.note(offset(ALBANY, east=20_000, north=10_000), "Ship's boat of five men", "event")

    st.step("dartmouth-1609", "Home by Dartmouth", "Late September to November 1609",
            """On the way back to Holland the Halve Maen put in at Dartmouth in England on 7 November, and Hudson was detained by authorities who
            wanted access to his log. He passed the log to the Dutch ambassador to England, who sent it, along with his report, to Amsterdam. A trading post followed at Albany in 1614, and New Amsterdam on Manhattan became the capital of New Netherland in 1625. Hudson himself did not sail
            for the Dutch again.""",
            date=when(1609, 9, end=(1609, 11)), camera={"center": [-38.0, 46.0], "zoom": 3.0},
            entities=[ent("New Amsterdam", "Q223308", role="later Dutch town"), ent(*ENG, show=True)])
    st.state("route09", line=chain(S09A, S09B, S09C, S09D, S09E, S09F))
    st.state("dartmouth", active=True)
    st.state("new-amsterdam", active=True)
    st.put("half", at=list(S09F[-1]), move="sail", via=S09F[1:-1])
    conj(st)

    st.step("iceland-1610", "Discovery sails west", "May to June 1610",
            """For 1610 Hudson found English backers, the Virginia Company and the East India Company, and took command of the Discovery, this time under the
            English flag. He sailed to the north; some claim he had deliberately stayed too far south on his Dutch-funded voyage of 1609. He reached Iceland
            on 11 May, the south of Greenland on 4 June, and rounded Greenland's southern tip, still searching for the North-west Passage.""",
            date=when(1610, 5, end=(1610, 6)), camera={"center": [-38.0, 58.0], "zoom": 2.8},
            entities=[ent(*VIRG, role="backer"), ent(*EIC, role="backer"), ent(*ENG, show=True)])
    st.hide("half")
    st.state("route09", active=False)
    st.state("route10", active=True, line=chain(S10A, S10B))
    st.put("disc", start=list(GRAVESEND), at=list(S10B[-1]), move="sail", via=S10A[1:] + S10B[1:-1])
    conj(st)
    st.note(CAPE_FAREWELL, "Southern tip of Greenland, rounded", "event")

    st.step("strait-1610", "Hudson Strait and the great bay", "25 June to autumn 1610",
            """On 25 June the Discovery reached what is now Hudson Strait, at the northern tip of Labrador. Keeping to its southern coast, the ship entered
            Hudson Bay on 2 August. The crew were excited, expecting that they had found the North-west Passage at last. Hudson spent the following months mapping and exploring the bay's
            eastern shores but found no way on to the Pacific. He was the first European to see the strait and the bay that now bear his name.""",
            date=when(1610, 6, end=(1610, 10)), camera={"center": [-72.0, 58.0], "zoom": 4.2},
            entities=[ent(*HUD, role="captain")])
    st.state("route10", line=chain(S10A, S10B, S10C[:-1]))
    st.put("disc", at=list(S10C[-2]), move="explore", via=S10C[1:-2])
    conj(st)
    st.note((-65.0, 60.9), "Hudson Strait reached 25 June", "event")

    st.step("james-bay-1610", "Frozen in at James Bay", "November 1610 to spring 1611",
            """In November the ice closed round the ship in James Bay, the southern lobe of the bay, and the crew moved ashore for the winter. When the
            ice cleared in spring 1611 Hudson announced that the Discovery would go on exploring Hudson Bay, with the professed goal of finding a passage;
            one historian gives an alternative motive, a search for mineral wealth. Most of the crew wanted to go home instead.""",
            date=when(1610, 11, end=(1611, 5)), camera={"center": [-79.5, 53.5], "zoom": 5.2},
            entities=[ent("Abacuk Pricket", "Q2820131", role="navigator and chief narrator"), ent(*HUD, role="captain")])
    st.state("route10", line=chain(S10A, S10B, S10C))
    st.state("winter", active=True)
    st.put("disc", at=list(WINTER), move="sail")
    conj(st)

    st.step("mutiny-1611", "Mutiny and the open boat", "June 1611",
            """Most of the crew mutinied in June 1611. Pricket, one of the mutineers, named Henry Greene and Robert Juet as the leaders, and he told how
            Hudson, his teenage son John and seven sick or loyal men were put into a shallop, an open boat, and cast adrift in Hudson Bay. His journal reports
            that they were given clothing, powder and shot, some pikes, an iron pot and some food. Accounts of the mutiny are one-sided, because the only
            survivors were the mutineers and those who went along with them. Some historians have questioned Pricket's account as biased: he knew the
            survivors would be tried in England for piracy, and the two men he blamed, Greene and Juet, did not survive the voyage home.""",
            date=when(1611, 6, end=(1611, 6)), camera={"center": [-80.0, 52.5], "zoom": 7.0},
            entities=[ent("Abacuk Pricket", "Q2820131", role="surviving mutineer and narrator"), ent(*HUD, role="cast adrift")])
    st.state("mutiny", active=True)
    st.put("disc", at=list(MUTINY), move="sail")
    st.put("shal", start=list(MUTINY), at=list(MUTINY), move="sail")
    conj(st)
    st.note(offset(MUTINY, east=0, north=-30_000), "Hudson's party cast adrift", "death")

    st.step("return-1611", "A ship home, a boat lost", "From late June 1611",
            """Pricket recalled that the men in the shallop rowed for some time to keep up with the Discovery, until the mutineers tired of the pursuit, set
            more sail and left the boat behind. Hudson and those with him were never seen by Europeans again, and despite later searches, including Thomas
            Button's in 1612, their fate is unknown. Juet, the navigator on the way home, was said to have died of starvation a few days before the
            Discovery reached Ireland. Only eight of the thirteen mutineers survived the return voyage. They were arrested in England and some were put on
            trial, but no punishment was imposed for the mutiny.""",
            date=when(1611, 6, end=(1611, 9)), camera={"center": [-45.0, 56.0], "zoom": 3.0},
            entities=[ent("Thomas Button", "Q1338420", role="searched in 1612"), ent(*ENG, show=True)])
    st.state("route10", line=chain(S10A, S10B, S10C, S11B))
    st.put("disc", at=list(S11B[-1]), move="sail", via=S11B[1:-1])
    conj(st)
    st.note(MUTINY, "Shallop last seen here, 1611", "death")

    features = [
        city("tilbury", TILBURY, "Tilbury Hope", name="Tilbury", qid="Q648432", kind="port"),
        city("gravesend", GRAVESEND, "Gravesend", name="Gravesend", qid="Q676689", kind="port"),
        city("amsterdam", AMSTERDAM, "Amsterdam", name="Amsterdam", qid="Q727", kind="port"),
        city("dartmouth", DARTMOUTH, "Dartmouth", name="Dartmouth", kind="port"),
        city("lahave", LAHAVE, "LaHave", name="LaHave", qid="Q3209812", kind="port"),
        city("manhattan", MANHATTAN, "Manhattan", name="Manhattan", qid="Q11988039", kind="port"),
        city("new-amsterdam", MANHATTAN, "Future New Amsterdam", name="New Amsterdam", qid="Q223308", kind="port"),
        city("albany", ALBANY, "Albany", name="Albany", qid="Q24861", kind="port"),
        site("novaya", S08A[-1], "Novaya Zemlya, 1608", "Novaya Zemlya", "Q80413"),
        site("svalbard", S07C[0], "Spitsbergen, 1607", "Svalbard", "Q25231"),
        site("winter", WINTER, "Winter quarters, 1610-11", "Winter quarters", None),
        site("mutiny", MUTINY, "Mutiny, June 1611", "Mutiny", None),
        march("route07", "Hopewell, 1607", sea_chain(S07A + S07B + S07C + S07D), route_kind="voyage"),
        march("route08", "Hopewell, 1608", sea_chain(S08A + S08B), route_kind="voyage"),
        march("route09", "Halve Maen, 1609", sea_chain(S09A + S09B + S09C + S09D + S09E + S09F), route_kind="voyage"),
        march("route10", "Discovery, 1610-11", sea_chain(S10A + S10B + S10C + S11B), route_kind="voyage"),
        region("reach", "extent", "River reached, 1609", hull(MANHATTAN, STUYVESANT, ALBANY, km=12), side="nl", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="henry-hudson", kind="exploration",
        entity={"name": "Henry Hudson", "wikidata": "Q179167"},
        title="Henry Hudson's four voyages, 1607-1611", date_label="1607-1611", year=1607,
        period={"start": {"year": 1607, "month": 5}, "end": {"year": 1611, "month": 9}},
        camera={"center": [-30.0, 58.0], "zoom": 2.4},
        intro="""Henry Hudson, an English navigator, made four voyages between 1607 and 1611 looking for a short way to Asia. In 1607 and 1608 he tried
        to sail over the top of the world and round northern Russia for English merchants, and was stopped by ice off Spitsbergen and Novaya Zemlya. In 1609,
        hired by the Dutch East India Company, he turned his ship west instead, explored the American coast and ascended the river that now bears his name,
        laying the foundation for Dutch colonization of the region. In 1610 he sailed again for English backers, passed through Hudson Strait and into the
        immense bay beyond, and wintered on the shore of James Bay at its southern end. In June 1611 most of his crew mutinied and cast him, his son and
        several others adrift, and what then happened to them is unknown.""",
        outcome="""No passage was found. The 1609 voyage established Dutch claims to the Hudson valley and its fur trade, the bay Hudson was the first
        European to see later let the Hudson's Bay Company exploit a fur trade along its shores for more than two centuries, and Hudson himself vanished there in 1611.""",
        uncertainty="""Every sea and river track is a reconstruction through the capes, fjords and landfalls named for each voyage, joined by plausible sea
        lanes: the Greenland landfall of 1607, the Novaya Zemlya turning point of 1608, the Atlantic crossings, the LaHave anchorage, the river course,
        the 1610 departure from the Thames and the Hudson Strait and Bay legs. The wintering place in James Bay, the spot where the shallop was set adrift
        and the outline of the river reached in 1609 are conjectural. The 1609 landfalls are also given as Newfoundland first and Cape Cod second, with no
        stop near LaHave. On 13 July 1607 Hudson and his crew reckoned they were at 80 degrees 23 minutes
        north, but 79 degrees 23 minutes is more likely; on 16 July they reached Hakluyt's Headland at 79 degrees 49 minutes. The mutiny rests largely on
        Pricket's account, whose reliability some historians question. The number cast adrift is given differently: Hudson, his teenage son John and
        seven crewmen in Pricket's narrative, but also Hudson, his son and six others, or Hudson and seven others. The fate of the shallop is unknown;
        Inuit testimonies, a stone near Deep River, Ontario, carved with Hudson's initials and 1612, and Nicolas
        de Vignau's 1612 claim of English wreckage in James Bay are all unconfirmed. Hudson's supposed discovery of Jan Mayen is doubtful: he made no
        mention of it in his journal, and there is no cartographical proof.""",
        legend=[{"swatch": "#1d4ed8", "label": "Voyage track (reconstructed)", "style": "line"},
                {"swatch": "#ea580c", "label": "River reached in 1609", "style": "fill"}],
        sources=[{"title": "Henry Hudson - Wikipedia", "url": "https://en.wikipedia.org/wiki/Henry_Hudson", "kind": "web"}],
        sides=[{"id": "eng", "name": "English voyages", "color": "#1d4ed8", "polity": {"name": ENG[0], "wikidata": ENG[1]}},
               {"id": "nl", "name": "Dutch voyage", "color": "#ea580c", "polity": {"name": VOC[0], "wikidata": VOC[1]}}],
        units=[{"id": "hope", "side": "eng", "kind": "ship", "label": "Hopewell"},
               {"id": "half", "side": "nl", "kind": "ship", "label": "Halve Maen"},
               {"id": "disc", "side": "eng", "kind": "ship", "label": "Discovery"},
               {"id": "shal", "side": "eng", "kind": "ship", "label": "Shallop"}],
        features=features,
    )
