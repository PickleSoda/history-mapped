"""Jacques Cartier's three voyages to the St Lawrence, 1534-1542 - map story builder (schema 3, exploration).
Sources: the Wikipedia article on Jacques Cartier (voyage sections), read through `brief` and `research`.
Anchors: Saint-Malo, Stadacona, Hochelaga, Charlesbourg-Royal from their P625; Gaspe, Anticosti, Brion Island,
Lachine Rapids, Cap-Rouge, Bonavista from named places. Reconstructed: every sailing line and the Gulf waypoints
(Cartier's own track is only partly recoverable), the Atlantic crossings, the tint of the lands explored."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

SAINT_MALO = (-2.026, 48.649)
STADACONA = (-71.243, 46.824)
HOCHELAGA = (-73.575, 45.504)
CHARLESBOURG = (-71.342, 46.748)
GASPE = (-64.484, 48.832)
BONAVISTA = (-53.087, 48.703)
BELLE_ISLE = (-55.98, 51.67)
BRION = (-61.484, 47.790)
ANTICOSTI = (-63.024, 49.507)
CHALEUR = (-64.756, 48.087)
LACHINE = (-73.594, 45.422)

ATL_OUT = [SAINT_MALO, (-5.5, 48.4), (-20.0, 49.0), (-38.0, 49.6), BONAVISTA]
ATL_HOME = [(-55.0, 50.5), (-45.0, 49.8), (-25.0, 49.2), (-6.0, 48.4), SAINT_MALO]
V1_NORTH = [BONAVISTA, (-54.0, 49.9), BELLE_ISLE]
V1_GULF = [BELLE_ISLE, (-57.8, 50.5), (-58.8, 48.9), (-60.3, 47.9), BRION]
V1_SOUTH = [BRION, (-62.8, 47.1), (-64.2, 47.3), (-64.5, 47.9), CHALEUR]
V1_GASPE = [CHALEUR, (-64.1, 48.6), GASPE]
V1_OUT = [GASPE, (-63.5, 49.6), (-61.0, 50.0), (-58.0, 50.8), BELLE_ISLE]
V2_GULF = [(-55.0, 50.2), (-56.8, 49.9), (-60.0, 49.5), (-62.5, 49.5)]
V2_ESTUARY = [(-62.5, 49.5), (-65.5, 49.4), (-68.0, 49.0), (-69.9, 48.2), (-70.4, 47.4), (-70.95, 46.95), STADACONA]
V2_RIVER = [STADACONA, (-72.2, 46.5), (-72.9, 46.2), (-73.4, 45.7), HOCHELAGA]

FRANCE = ("Kingdom of France", "Q70972")
FRANCIS = ("Francis I of France", "Q129857")
DONNACONA = ("Donnacona", "Q1241809")
ROBERVAL = ("Jean-Francois de La Rocque de Roberval", "Q3090868")
CARTIER = ("Jacques Cartier", "Q7321")


def build() -> dict:
    st = Story()
    fr = [ent(*FRANCE, role="sponsoring crown", show=True)]

    st.step("commission", "A commission from the king", "Spring 1534",
            """In 1534 the bishop of Saint-Malo presented the Breton pilot Jacques Cartier to Francis I, citing his earlier voyages to Newfoundland and Brazil. The king had sponsored Verrazzano's survey of the American coast ten years before and now commissioned a new voyage. The aim was a western passage to the markets of the East Indies and any islands where gold and other rich goods were said to lie. Cartier sailed from Saint-Malo on 20 April with a small fleet.""",
            date=when(1534, 4, end=(1534, 5)), camera={"center": [-3.0, 48.6], "zoom": 5.0},
            entities=fr + [ent(*FRANCIS, role="king who commissioned the voyage"), ent(*CARTIER, role="pilot and commander")])
    st.state("saintmalo", active=True)
    st.put("fleet", start=list(SAINT_MALO), at=list(SAINT_MALO), move="sail")

    st.step("crossing34", "Across the ocean to Newfoundland", "May 1534",
            """The crossing took twenty days. From 10 May Cartier explored the Newfoundland coast, then turned north to the Strait of Belle Isle, the narrow way between Newfoundland and the Labrador shore that leads into the Gulf of St Lawrence. His own course is only partly recoverable from the surviving accounts, so the Atlantic leg and the landfall coast are drawn in the way later historians reconstruct them.""",
            date=when(1534, 5, end=(1534, 6)), camera={"center": [-30.0, 49.5], "zoom": 3.0},
            entities=fr)
    st.state("v1", active=True, line=chain(ATL_OUT, V1_NORTH))
    st.state("bonavista", active=True)
    st.put("fleet", at=list(BELLE_ISLE), move="sail", via=ATL_OUT[1:] + V1_NORTH[1:-1])
    conj(st)

    st.step("gulf34", "Into the Gulf: birds and Mi'kmaq", "June 1534",
            """Cartier worked down the western side of the Gulf, past the islands of the Magdalen group. At the Isles of Birds his crew killed about a thousand birds, mostly great auks, a species since extinct. Sailing on past Prince Edward Island he entered Chaleur Bay, where two brief meetings with people most likely Mi'kmaq led to some trade. He still hoped the bay might prove a strait through to Asia.""",
            date=when(1534, 6, end=(1534, 7)), camera={"center": [-61.5, 48.8], "zoom": 5.0},
            entities=fr)
    st.state("v1", line=chain(ATL_OUT, V1_NORTH, V1_GULF, V1_SOUTH))
    st.state("brion", active=True)
    st.state("chaleur", active=True)
    st.put("fleet", at=list(CHALEUR), move="sail", via=V1_GULF[1:] + V1_SOUTH[1:-1])
    conj(st)

    st.step("gaspe", "The cross at Gaspe", "24 July 1534",
            """At Gaspe Bay Cartier met a party of St Lawrence Iroquoians and on 24 July raised a ten-metre cross bearing the words Long Live the King of France, claiming the land for the crown. The people there understood the gesture as a claim and their mood changed. Cartier took two sons of the chief, Donnacona, away with him after promising their return with trade goods. He then left by the Strait of Belle Isle and was back in Saint-Malo in September, sure that he had touched an Asian shore.""",
            date=when(1534, 7, end=(1534, 9)), camera={"center": [-32.0, 49.0], "zoom": 2.9},
            entities=fr + [ent(*DONNACONA, role="chief whose sons were taken")])
    st.state("v1", line=chain(ATL_OUT, V1_NORTH, V1_GULF, V1_SOUTH, V1_GASPE, V1_OUT, ATL_HOME))
    st.state("gaspecross", active=True)
    st.put("fleet", at=list(SAINT_MALO), move="sail", via=V1_GASPE[1:] + V1_OUT[1:] + ATL_HOME[:-1])
    conj(st)

    st.step("depart35", "Second voyage: three ships", "May 1535",
            """Cartier sailed again on 19 May 1535 with three ships, 110 men and the two young captives, who were to guide him. The mission now was to follow the great river they described. The passage again ran by Newfoundland and the Strait of Belle Isle, then along the north side of the Gulf past Anticosti Island. The crossing and the Gulf track are reconstructed from his later account.""",
            date=when(1535, 5, end=(1535, 8)), camera={"center": [-32.0, 49.5], "zoom": 3.0},
            entities=fr + [ent(*CARTIER, role="commander")])
    st.state("v2", active=True, line=chain(ATL_OUT[:-1], [(-38.0, 49.6), (-55.0, 50.2)], V2_GULF))
    st.put("fleet", start=list(SAINT_MALO), at=list(V2_GULF[-1]), move="sail",
           via=ATL_OUT[1:-1] + V2_GULF[:-1])
    conj(st)

    st.step("river35", "Up the river to Stadacona", "September 1535",
            """Entering the estuary, Cartier ascended the St Lawrence for the first time. Past the mouth of the Saguenay and the islands of the narrowing river he reached Stadacona, the home of Donnacona, near the later Quebec City. He left his large ships in the mouth of the St Charles and was received by people he already knew, since his guides were their own. Later the whole region took its name Canada from the local word for a settlement.""",
            date=when(1535, 9, end=(1535, 9)), camera={"center": [-68.0, 48.3], "zoom": 5.0},
            entities=fr + [ent(*DONNACONA, role="chief at Stadacona")])
    st.state("v2", line=chain(ATL_OUT[:-1], [(-38.0, 49.6), (-55.0, 50.2)], V2_GULF, V2_ESTUARY))
    st.state("stadacona", active=True)
    st.put("fleet", at=list(STADACONA), move="sail", via=V2_ESTUARY[1:-1])
    conj(st)

    st.step("hochelaga", "Hochelaga and the rapids", "October 1535",
            """With his smallest ship and longboats Cartier went on upriver and reached Hochelaga on Montreal Island on 2 October, where over a thousand people came to the shore to greet the French. Rapids blocked further travel. Convinced the river was the way to China, he named them Lachine, from the French word for China. After two days he turned back and was again at Stadacona on 11 October.""",
            date=when(1535, 10, end=(1535, 10)), camera={"center": [-72.4, 46.1], "zoom": 6.4},
            entities=fr)
    st.state("v2", line=chain(ATL_OUT[:-1], [(-38.0, 49.6), (-55.0, 50.2)], V2_GULF, V2_ESTUARY, V2_RIVER))
    st.state("hochelaga", active=True)
    st.state("lachine", active=True)
    st.put("fleet", at=list(HOCHELAGA), move="sail", via=V2_RIVER[1:-1])
    conj(st)

    st.step("winter35", "A winter in the ice and scurvy", "Winter 1535-1536",
            """From mid-November to mid-April the ships lay frozen in the St Charles under the rock of Quebec, with ice a fathom thick. Scurvy struck first the Iroquoians, then the French; by mid-February fewer than ten of 110 were well. Domagaya, one of the captives, told Cartier of a tree brew, probably spruce or arbor vitae, which cured the sick. About 85 Frenchmen survived, and Cartier counted some fifty Iroquoian dead.""",
            date=when(1535, 11, end=(1536, 4)), camera={"center": [-71.2, 46.8], "zoom": 8.0},
            entities=fr + [ent("Scurvy", "Q163865", role="disease that struck the winter camp")])
    st.state("scurvy", active=True, state="peak", area=hull(STADACONA, offset(STADACONA, east=-3000, north=-3000),
                                                            offset(STADACONA, east=3000, north=3000), km=4))
    st.put("fleet", at=list(STADACONA), move="sail", start=list(HOCHELAGA), via=V2_RIVER[-2::-1][:-1])
    conj(st)

    st.step("return36", "Donnacona carried to France", "May-July 1536",
            """In early May 1536, before leaving, Cartier seized Donnacona so that the chief could tell the king of a northern realm called Saguenay, said to hold gold and rubies. The ships sailed down the river and across the ocean, reaching Saint-Malo on 16 July. The seizure poisoned relations with the people of Stadacona, who would receive the French far less warmly on the next visit.""",
            date=when(1536, 5, end=(1536, 7)), camera={"center": [-38.0, 49.0], "zoom": 2.8},
            entities=fr + [ent(*DONNACONA, role="chief taken to France"), ent(*FRANCIS, role="king who received him")])
    st.state("v2home", active=True, line=chain(list(reversed(V2_ESTUARY)), [(-62.5, 49.5), (-56.8, 49.9), (-55.0, 50.2)], ATL_HOME[1:]))
    st.put("fleet", at=list(SAINT_MALO), move="sail",
           via=list(reversed(V2_ESTUARY))[1:] + [(-56.8, 49.9)] + ATL_HOME[1:-1])
    conj(st)

    st.step("depart41", "Third voyage: Roberval's chief navigator", "May 1541",
            """Francis I named the courtier Jean-Francois de La Rocque de Roberval lieutenant general of the colony in January 1541, with Cartier as chief navigator. While Roberval waited for artillery, Cartier sailed ahead on 23 May with five ships. The passage to Asia was forgotten: the aims were the Kingdom of Saguenay and a permanent settlement on the river. The ships followed the known route to Stadacona, drawn here as a reconstruction.""",
            date=when(1541, 5, end=(1541, 8)), camera={"center": [-38.0, 49.0], "zoom": 2.8},
            entities=fr + [ent(*ROBERVAL, role="lieutenant general"), ent(*CARTIER, role="chief navigator")])
    st.state("v3", active=True, line=chain(ATL_OUT[:-1], [(-38.0, 49.6), (-55.0, 50.2)], V2_GULF, V2_ESTUARY))
    st.put("fleet", start=list(SAINT_MALO), at=list(STADACONA), move="sail",
           via=ATL_OUT[1:-1] + V2_GULF + V2_ESTUARY[1:-1])
    conj(st)

    st.step("charlesbourg", "Charlesbourg-Royal", "Late summer 1541",
            """Finding the people of Stadacona uneasy and numerous, Cartier chose not to settle there and went a few kilometres upriver to Cap-Rouge. He landed convicts and colonists, turned cattle loose, planted cabbage, turnip and lettuce, and built a fortified settlement called Charlesbourg-Royal with a second fort on the cliff above. His men gathered stones they took for diamonds and gold; they proved to be quartz and iron pyrites. Two ships went home with them on 2 September.""",
            date=when(1541, 8, end=(1541, 9)), camera={"center": [-71.3, 46.8], "zoom": 9.0},
            entities=fr)
    st.state("v3", line=chain(ATL_OUT[:-1], [(-38.0, 49.6), (-55.0, 50.2)], V2_GULF, V2_ESTUARY, [STADACONA, CHARLESBOURG]))
    st.state("charlesbourg", active=True, state="founded")
    st.put("fleet", at=list(CHARLESBOURG), move="sail")

    st.step("recon41", "Reconnaissance toward Saguenay", "September 1541",
            """On 7 September Cartier left with longboats to look for Saguenay. He reached Hochelaga again, but bad weather and the rapids stopped him before he could reach the Ottawa River, the route by which Saguenay was thought to lie. He returned to the settlement without finding the realm. The Lachine Rapids had defeated his hopes a second time, and the river's interior stayed unexplored by the French for another seventy years.""",
            date=when(1541, 9, end=(1541, 10)), camera={"center": [-72.4, 46.1], "zoom": 6.4},
            entities=fr)
    st.state("v3recon", active=True, line=chain([CHARLESBOURG, STADACONA], V2_RIVER[1:]))
    st.put("fleet", at=list(HOCHELAGA), move="sail", via=V2_RIVER[1:-1])
    conj(st)

    st.step("end42", "Winter, flight and return", "1541-1542",
            """No record of the winter at Charlesbourg-Royal survives; the story comes from returning sailors. The Iroquoians seem to have attacked and killed some 35 settlers before the French sheltered behind their walls. Cartier concluded he lacked the men both to hold the base and to seek Saguenay. In early June 1542 he sailed home, met Roberval on the Newfoundland coast, and slipped away by night, still carrying what he thought were diamonds and gold.""",
            date=when(1541, 11, end=(1542, 7)), camera={"center": [-40.0, 49.0], "zoom": 2.8},
            entities=fr + [ent(*ROBERVAL, role="arriving with colonists")])
    st.state("charlesbourg", state="abandoned")
    st.state("v3home", active=True, line=chain([CHARLESBOURG, STADACONA], list(reversed(V2_ESTUARY))[1:], [(-62.5, 49.5), (-56.8, 49.9), (-55.0, 50.2)], ATL_HOME[1:]))
    st.put("fleet", start=list(HOCHELAGA), at=list(SAINT_MALO), move="sail",
           via=[STADACONA] + list(reversed(V2_ESTUARY))[1:] + [(-56.8, 49.9)] + ATL_HOME[1:-1])
    conj(st)

    features = [
        city("saintmalo", SAINT_MALO, "Saint-Malo", name="Saint-Malo", qid="Q163108", kind="port"),
        city("stadacona", STADACONA, "Stadacona", name="Stadacona", qid="Q3339246", kind="town"),
        city("hochelaga", HOCHELAGA, "Hochelaga", name="Hochelaga", qid="Q544356", kind="town"),
        city("charlesbourg", CHARLESBOURG, "Charlesbourg-Royal", name="Charlesbourg-Royal", qid="Q2960771", kind="town"),
        city("bonavista", BONAVISTA, "Cape Bonavista", name="Cape Bonavista", kind="port"),
        city("brion", BRION, "Brion Island and the Isles of Birds", name="Brion Island", kind="site"),
        city("chaleur", CHALEUR, "Chaleur Bay", name="Chaleur Bay", kind="site"),
        city("gaspecross", GASPE, "Gaspe: the cross, 1534", name="Gaspe", kind="site"),
        city("lachine", LACHINE, "Lachine Rapids", name="Lachine Rapids", kind="site"),
        march("v1", "First voyage, 1534", sea_chain(ATL_OUT), route_kind="voyage"),
        march("v2", "Second voyage, 1535", sea_chain(ATL_OUT), route_kind="voyage"),
        march("v2home", "Return with Donnacona, 1536", sea_chain(ATL_HOME), route_kind="voyage"),
        march("v3", "Third voyage, 1541", sea_chain(ATL_OUT), route_kind="voyage"),
        march("v3recon", "Reconnaissance to the rapids, 1541", sea_chain(V2_RIVER), route_kind="voyage"),
        march("v3home", "Return, 1542", sea_chain(ATL_HOME), route_kind="voyage"),
        region("scurvy", "affected", "Winter camp struck by scurvy", hull(STADACONA, offset(STADACONA, east=1000, north=1000), km=3), side="fr"),
    ]
    return st.doc(
        schema=3, slug="jacques-cartier", kind="exploration",
        entity={"name": "Jacques Cartier", "wikidata": "Q7321"},
        title="Jacques Cartier's voyages to the St Lawrence, 1534-1542",
        date_label="1534-1542", year=1534,
        period={"start": {"year": 1534, "month": 4}, "end": {"year": 1542, "month": 7}},
        camera={"center": [-40.0, 49.0], "zoom": 2.8},
        intro="""Between 1534 and 1542 the Breton pilot Jacques Cartier made three voyages for Francis I to the Gulf of St Lawrence and the river beyond. The first mapped the Gulf's coasts and ended with a cross raised at Gaspe. The second took him upriver to Stadacona and Hochelaga, through a winter of ice and scurvy, and ended with the seizure of the chief Donnacona. The third tried to plant a colony at Cap-Rouge and find the Kingdom of Saguenay, and collapsed in hardship and hostility. Cartier's lost maps and journals shaped how Europe first pictured the interior of the northern continent. Cartier hoped for a passage to Asia and found a land the French would name Canada.""",
        outcome="""Cartier mapped the Gulf and the river as far as Montreal and named Canada, but his colony failed and France left the St Lawrence alone for decades before Champlain's Quebec.""",
        uncertainty="""All sailing lines, the Atlantic crossings and the Gulf waypoints are reconstructed; Cartier's own maps and journals are partly lost and identifications of his anchorages are debated. The scurvy marker is a token placed at Stadacona, not a mapped area. The winter of 1541-42 is not documented; the settler death toll of about 35 comes from later returning sailors. Positions of Stadacona and Hochelaga are the archaeological sites.""",
        legend=[{"swatch": "#1d4ed8", "label": "Voyage route (reconstructed)", "style": "line"}],
        sources=[{"title": "Jacques Cartier - Wikipedia", "url": "https://en.wikipedia.org/wiki/Jacques_Cartier", "kind": "web"}],
        sides=[{"id": "fr", "name": "France", "color": "#1d4ed8", "polity": {"name": FRANCE[0], "wikidata": FRANCE[1]}}],
        units=[{"id": "fleet", "side": "fr", "kind": "fleet", "label": "Cartier's ships"}],
        features=features,
    )
