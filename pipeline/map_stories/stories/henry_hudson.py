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

# 1607
S07A = [TILBURY, (1.5, 51.8), (1.0, 55.0), (-1.5, 60.0), (-10.0, 65.0), (-17.0, 69.5), (-19.5, 73.3)]
S07B = [(-19.5, 73.3), (-8.0, 76.0), (3.0, 77.8), (12.8, 78.0)]
S07C = [(12.8, 78.0), (10.8, 78.9), (9.5, 79.8)]
S07D = [(9.5, 79.8), (6.0, 76.0), (0.0, 66.0), (1.0, 58.0), (1.5, 52.2), TILBURY]
# 1608
S08A = [GRAVESEND, (1.8, 52.0), (3.0, 59.0), (4.0, 64.0), (14.0, 71.5), (26.0, 71.8), (40.0, 72.5), (51.5, 72.5)]
S08B = [(51.5, 72.5), (40.0, 72.5), (26.0, 71.8), (14.0, 71.5), (4.0, 64.0), (3.0, 59.0), (1.8, 52.0), GRAVESEND]
# 1609
S09A = [AMSTERDAM, (4.5, 52.5), (4.0, 53.5), (3.5, 57.0), (4.0, 62.5), (12.0, 68.0), (25.0, 71.8), (28.0, 72.0)]
S09B = [(28.0, 72.0), (12.0, 70.5), (-5.0, 62.5), (-25.0, 56.0), (-50.0, 45.5), (-63.5, 44.0)]
S09C = [(-63.5, 44.0), (-68.0, 42.0), (-69.5, 42.0), (-69.8, 41.0), (-72.0, 40.3), (-74.5, 37.5), (-75.3, 37.0)]
S09D = [(-75.3, 37.0), (-74.6, 38.8), (-73.95, 40.45), (-74.04, 40.68)]
S09E = [(-74.04, 40.68), (-73.95, 40.85), (-73.88, 41.07), (-73.99, 41.31), (-73.94, 41.70), (-73.86, 42.22), STUYVESANT]
S09F = [STUYVESANT, (-73.95, 40.65), (-73.9, 40.45), (-60.0, 41.0), (-40.0, 45.0), (-20.0, 49.0), (-8.0, 50.0), (-3.5, 50.25)]
# 1610-11
S10A = [GRAVESEND, (1.8, 52.0), (1.0, 56.0), (-2.0, 59.0), (-8.0, 61.5), (-14.0, 63.0), (-23.0, 63.6)]
S10B = [(-23.0, 63.6), (-35.0, 62.0), (-44.5, 59.4), (-52.0, 61.0), (-58.0, 60.5), (-63.5, 60.9)]
S10C = [(-63.5, 60.9), (-68.0, 61.8), (-72.0, 62.1), (-77.8, 62.2), (-79.0, 61.5), (-80.5, 59.0), (-80.8, 56.0), (-80.5, 53.5), WINTER]
S11A = [WINTER, MUTINY]
S11B = [MUTINY, (-80.5, 54.0), (-80.5, 58.0), (-78.5, 61.5), (-74.0, 62.0), (-68.0, 61.8), (-62.0, 60.5), (-50.0, 60.5), (-30.0, 57.0), (-20.0, 54.0), (-11.0, 52.3)]

ENG = ("Kingdom of England", "Q179876")
VOC = ("Dutch East India Company", "Q159766")
MUSC = ("Muscovy Company", "Q1765656")
EIC = ("East India Company", "Q83164")
VIRG = ("Virginia Company of London", "Q1152507")
NN = ("New Netherland", "Q382593")
HUD = ("Henry Hudson", "Q179167")


def build() -> dict:
    st = Story()

    st.step("hopewell-1607", "Over the top of the world", "May 1607",
            """The Muscovy Company hired Hudson to look for a northerly way to the Pacific coast of Asia, in the belief that the summer sun would melt the ice
            of the high north. On 1 May 1607 he sailed in the 80-ton Hopewell with ten men and a boy. By 13 May the ship was off the east coast of Greenland,
            and he coasted north to about 73 degrees, naming a round-topped peak the Mount of God's Mercy and the land behind it Hold with Hope. The English and
            the Dutch were then contending for the northern routes, and this was the first of Hudson's four tries.""",
            date=when(1607, 5, end=(1607, 5)), camera={"center": [-10.0, 67.0], "zoom": 3.0},
            entities=[ent(*ENG, role="flag of the expedition", show=True), ent(*MUSC, role="employer"), ent(*HUD, role="captain")])
    st.state("route07", active=True, line=chain(S07A))
    st.state("tilbury", active=True)
    st.put("hope", start=list(TILBURY), at=list(S07A[-1]), move="sail", via=S07A[1:-1])
    conj(st)
    st.note(offset(S07A[-1], east=250_000, north=-80_000), "Hold with Hope, 73 N", "event")

    st.step("spitsbergen-1607", "Spitsbergen and the ice wall", "July to September 1607",
            """Turning east, Hudson raised Spitsbergen on 27 May and spent the summer working its western fjords, among them what he called Whales Bay.
            By his own reckoning he reached 80 degrees 23 minutes north on 13 July, though later scholars think 79 degrees 23 minutes more likely. On 16 July he stood
            off Hakluyt's Headland, believed the land ran on north, and met pack ice along its north coast. He turned back and was at Tilbury Hope on the Thames
            on 15 September. His whale reports are often said to have started the northern whale fishery, a claim others dispute.""",
            date=when(1607, 7, end=(1607, 9)), camera={"center": [4.0, 65.0], "zoom": 2.6},
            entities=[ent("Svalbard", "Q25231", role="landfall", show=False), ent("Jonas Poole", "Q539447", role="later whaling pioneer"),
                      ent(*ENG, show=True)])
    st.state("route07", line=chain(S07A, S07B, S07C, S07D))
    st.state("svalbard", active=True)
    st.put("hope", at=list(TILBURY), move="sail", via=S07B + S07C[1:] + S07D[1:-1])
    conj(st)
    st.note(S07C[-1], "Furthest north, about 79-80 N", "event")

    st.step("novaya-zemlya-1608", "East round Russia, 1608", "April to August 1608",
            """In 1608 the East India and Muscovy Companies sent Hudson out again in Hopewell, now to find a passage to the Indies east around northern Russia.
            He left London on 22 April and covered nearly 2,500 miles, reaching Novaya Zemlya well above the Arctic Circle in July. Even in summer the ice there
            was impenetrable, and he turned back, arriving at Gravesend on 26 August. Two tries from England had shown that the sea route over the pole did not
            open, which left the idea of a passage through North America.""",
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
            of the North Cape, in mid-May, ice blocked him as it had blocked every earlier ship, and he swung the ship about. Against his instructions he
            then chose to sail west and try for a passage through North America.""",
            date=when(1609, 4, end=(1609, 5)), camera={"center": [14.0, 66.0], "zoom": 3.2},
            entities=[ent(*VOC, role="employer"), ent(*HUD, role="captain")])
    st.hide("hope")
    st.state("route08", active=False)
    st.state("route09", active=True, line=chain(S09A))
    st.state("amsterdam", active=True)
    st.put("half", start=list(AMSTERDAM), at=list(S09A[-1]), move="sail", via=S09A[1:-1])
    conj(st)
    st.note(NORTH_CAPE, "North Cape: ice, then about turn", "event")

    st.step("lahave-1609", "Across the Atlantic to Nova Scotia", "July 1609",
            """Sailing west, the Halve Maen reached the Grand Banks of Newfoundland on 2 July and in mid-July made landfall near LaHave in Nova Scotia. The
            people there, used to trading with the French, were ready to sell beaver pelts, but no trade seems to have followed. The ship lay about ten days
            while the crew replaced a broken mast and fished. On 25 July about a dozen men went ashore with muskets and small cannon, drove the people out of the
            village by the anchorage and took a boat and other property.""",
            date=when(1609, 7), camera={"center": [-40.0, 52.0], "zoom": 3.0},
            entities=[ent("Nova Scotia", "Q1952", role="landfall"), ent(*VOC, role="employer")])
    st.state("route09", line=chain(S09A, S09B))
    st.state("lahave", active=True)
    st.put("half", at=[-63.5, 44.0], move="sail", via=S09B[1:-1])
    conj(st)

    st.step("coast-1609", "Down the American coast", "August to early September 1609",
            """On 4 August the ship was at Cape Cod. Hudson ran south to the mouth of the Chesapeake but did not enter, turning to follow the coast northward
            instead, and so found Delaware Bay. On 3 September he came to the estuary of the river then called the North River, or Mauritius, now named for him.
            He was not the first European there, since Verrazzano had known the estuary in 1524. On 6 September John Colman of the crew was killed by an arrow in
            the neck in a clash with local people.""",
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
            went on to the vicinity of today's Albany. The water stayed narrow and fresh, so it was no strait. On 23 September Hudson turned back. He had
            traded for furs, and his voyage gave the Dutch their claim to the region.""",
            date=when(1609, 9, end=(1609, 9)), camera={"center": [-73.9, 41.6], "zoom": 6.2},
            entities=[ent("Lenape", "Q82048", role="trading partners"), ent(*NN, role="Dutch claim that followed", show=True),
                      ent("Albany", "Q24861", role="boat party's furthest point")])
    st.state("route09", line=chain(S09A, S09B, S09C, S09D, S09E))
    st.state("reach", active=True, area=hull(MANHATTAN, STUYVESANT, ALBANY, km=12))
    st.state("albany", active=True)
    st.put("half", at=list(STUYVESANT), move="sail", via=S09E[1:-1])
    conj(st)
    st.note(offset(ALBANY, east=20_000, north=10_000), "Ship's boat of five men", "event")

    st.step("dartmouth-1609", "Home by Dartmouth", "October to November 1609",
            """The Halve Maen recrossed the Atlantic and on 7 November put in at Dartmouth in England, where the authorities held Hudson, an Englishman sailing
            for foreigners, because they wanted his log. He passed the journal to the Dutch ambassador in England, who sent it with his own report to Amsterdam.
            A trading post followed at Albany in 1614, and New Amsterdam on Manhattan became the capital of New Netherland in 1625. Hudson himself did not sail
            for the Dutch again.""",
            date=when(1609, 10, end=(1609, 11)), camera={"center": [-38.0, 46.0], "zoom": 3.0},
            entities=[ent("New Amsterdam", "Q223308", role="later Dutch town"), ent(*ENG, show=True)])
    st.state("route09", line=chain(S09A, S09B, S09C, S09D, S09E, S09F))
    st.state("dartmouth", active=True)
    st.state("new-amsterdam", active=True)
    st.put("half", at=list(S09F[-1]), move="sail", via=S09F[1:-1])
    conj(st)

    st.step("iceland-1610", "Discovery sails west", "May to June 1610",
            """For 1610 Hudson found English backers, the Virginia Company and the East India Company, and took command of the Discovery. He chose a northerly
            course, some say because he thought he had gone too far south in 1609. He reached Iceland on 11 May, the south of Greenland on 4 June, and rounded
            Greenland's southern tip. The ship then crossed Davis Strait towards Labrador, the first step in an English search for the north-west passage
            that would take the whole summer.""",
            date=when(1610, 5, end=(1610, 6)), camera={"center": [-38.0, 58.0], "zoom": 2.8},
            entities=[ent(*VIRG, role="backer"), ent(*EIC, role="backer"), ent("Iceland", "Q189", role="landfall"), ent(*ENG, show=True)])
    st.hide("half")
    st.state("route09", active=False)
    st.state("route10", active=True, line=chain(S10A, S10B))
    st.put("disc", start=list(GRAVESEND), at=list(S10B[-1]), move="sail", via=S10A[1:] + S10B[1:-1])
    conj(st)
    st.note(CAPE_FAREWELL, "Cape Farewell, rounded", "event")

    st.step("strait-1610", "Hudson Strait and the great bay", "25 June to autumn 1610",
            """On 25 June the Discovery reached what is now Hudson Strait, at the northern tip of Labrador. Keeping to its southern coast, the ship entered
            Hudson Bay on 2 August. The crew thought the passage to Asia had been found. Hudson spent the following months mapping and exploring the bay's
            eastern shores but found no way on to the Pacific. He was the first European to see the strait and the bay that now bear his name.""",
            date=when(1610, 6, end=(1610, 10)), camera={"center": [-72.0, 58.0], "zoom": 4.2},
            entities=[ent(*HUD, role="captain")])
    st.state("route10", line=chain(S10A, S10B, S10C[:-1]))
    st.put("disc", at=list(S10C[-2]), move="explore", via=S10C[1:-2])
    conj(st)
    st.note((-70.0, 62.3), "Hudson Strait entered 25 June", "event")

    st.step("james-bay-1610", "Frozen in at James Bay", "November 1610 to spring 1611",
            """In November the ice closed round the ship in James Bay, the southern lobe of the bay, and the crew moved ashore for the winter. The exact
            site is not fixed by the sources. Stores ran short and tempers worsened over the long dark months. When the ice cleared in spring 1611 Hudson
            announced that the Discovery would go on exploring the bay for a passage, though one historian suggests he may also have been looking for mineral
            wealth. Most of the crew wanted to go home.""",
            date=when(1610, 11, end=(1611, 5)), camera={"center": [-79.5, 53.5], "zoom": 5.2},
            entities=[ent("Abacuk Pricket", "Q2820131", role="navigator and chief narrator"), ent(*HUD, role="captain")])
    st.state("route10", line=chain(S10A, S10B, S10C))
    st.state("winter", active=True)
    st.put("disc", at=list(WINTER), move="sail")
    conj(st)

    st.step("mutiny-1611", "Mutiny and the open boat", "June 1611",
            """The crew mutinied in June 1611. Pricket, one of the mutineers, named Henry Greene and Robert Juet as the leaders, and he told how Hudson, his teenage
            son John and seven sick or loyal men were put into a shallop, an open boat, and cast adrift. They were given some clothing, powder and shot,
            pikes, an iron pot and food. Because only the mutineers lived to tell it, the account is one-sided, and the place is not recorded.
            Pricket's version has been criticised because he wrote to avoid blame.""",
            date=when(1611, 6, end=(1611, 6)), camera={"center": [-80.0, 52.5], "zoom": 7.0},
            entities=[ent("Abacuk Pricket", "Q2820131", role="surviving mutineer and narrator"), ent(*HUD, role="cast adrift")])
    st.state("mutiny", active=True)
    st.put("disc", at=list(MUTINY), move="sail")
    st.put("shal", start=list(MUTINY), at=list(MUTINY), move="sail")
    conj(st)
    st.note(offset(MUTINY, east=0, north=-30_000), "Hudson and eight others cast adrift", "death")

    st.step("return-1611", "A ship home, a boat lost", "Summer to autumn 1611",
            """At first the men in the shallop rowed to keep up with the Discovery, but the mutineers set more sail and left the boat behind. Hudson and the
            eight others were never seen by Europeans again, and later searches, including Thomas Button's in 1612, found nothing. The Discovery
            made home by way of Ireland, with Juet said to have died of hunger a few days before landfall. Only eight of the thirteen mutineers survived. They were
            arrested but, as far as the sources show, never punished.""",
            date=when(1611, 7, end=(1611, 9)), camera={"center": [-45.0, 56.0], "zoom": 3.0},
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
        city("manhattan", MANHATTAN, "Manhattan", name="New Amsterdam", qid="Q223308", kind="port"),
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
        intro="""Henry Hudson, an English navigator, spent five years looking for a short way to Asia. In 1607 and 1608 he tried to sail over the top of
        the world and round northern Russia for English merchants, and was stopped by ice off Spitsbergen and Novaya Zemlya. In 1609, hired by the
        Dutch East India Company, he turned his ship west instead, explored the American coast and ascended the river that now bears his name, laying the
        base of Dutch New Netherland. In 1610 he sailed again for English backers, passed through Hudson Strait and into the huge bay beyond, and wintered
        at its southern end. In June 1611 his crew cast him, his son and seven others adrift, and nothing more is known for certain.""",
        outcome="""No passage was found, but Hudson opened Spitsbergen's waters, the Hudson valley and Hudson Bay to European trade and claims, and he
        vanished in the bay in 1611.""",
        uncertainty="""Every sea and river track is a reconstruction through the capes, fjords and landfalls the sources name, joined by plausible sea lanes:
        the Greenland landfall of 1607, the Novaya Zemlya turning point of 1608, the Atlantic crossings, the river course and the Hudson Strait and Bay legs.
        The wintering place and the mutiny spot in James Bay are placed only roughly, and the highlighted river area is a conjectural hull. Hudson's farthest north in
        1607 is disputed (80 23 by his count, perhaps 79 23). The mutiny rests on Pricket's account, which scholars doubt, and the fate of the boat is unknown;
        Inuit tradition and a carved stone found in Ontario remain unproved. Hudson's supposed discovery of Jan Mayen is not shown, since it lacks proof.""",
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
