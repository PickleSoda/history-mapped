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

GULF_N = (-62.5, 50.05)   # Jacques Cartier Strait, between Anticosti and the north shore
# Out of Saint-Malo the ships keep to the Channel north of Brittany and round Ushant.
ATL_OUT = [SAINT_MALO, (-2.2, 48.95), (-3.6, 49.05), (-4.9, 48.8), (-5.6, 48.5), (-20.0, 49.0), (-38.0, 49.6), BONAVISTA]
# Home and 1535/1541 crossings go round Newfoundland's northern tip and through the strait, never over land.
ATL_HOME = [BELLE_ISLE, (-55.3, 51.76), (-52.0, 51.4), (-45.0, 49.8), (-25.0, 49.2), (-5.6, 48.5), (-4.9, 48.8),
            (-3.6, 49.05), (-2.2, 48.95), SAINT_MALO]
V2_IN = [(-38.0, 49.6), (-52.0, 51.4), (-55.3, 51.76), BELLE_ISLE]
V1_NORTH = [BONAVISTA, (-54.0, 49.9), (-55.3, 51.76), BELLE_ISLE]
V1_GULF = [BELLE_ISLE, (-56.6, 51.45), (-57.4, 51.2), (-57.8, 50.5), (-58.8, 48.9), (-60.3, 47.9), BRION]
V1_SOUTH = [BRION, (-62.8, 47.1), (-64.2, 47.3), (-64.5, 47.9), CHALEUR]
V1_GASPE = [CHALEUR, (-64.1, 48.6), GASPE]
V1_OUT = [GASPE, (-64.1, 48.65), (-63.4, 48.9), (-61.6, 48.85), (-60.9, 49.3), (-60.2, 49.95), (-58.5, 50.55), (-57.4, 51.2),
          (-56.6, 51.45), BELLE_ISLE]   # south of Anticosti and round its east end
V2_GULF = [BELLE_ISLE, (-56.6, 51.45), (-57.4, 51.2), (-58.5, 50.55), (-60.2, 49.95), GULF_N]
V2_ESTUARY = [GULF_N, (-64.6, 50.1), (-65.5, 49.4), (-68.0, 49.0), (-68.8, 48.6), (-69.55, 48.05), (-69.95, 47.68),
              (-70.35, 47.25), (-70.55, 47.02), (-70.85, 46.91), (-71.0, 46.845), (-71.13, 46.815), STADACONA]
V2_RIVER = [STADACONA, (-71.35, 46.735), (-71.6, 46.68), (-71.92, 46.63), (-72.2, 46.52), (-72.48, 46.33),
            (-72.85, 46.2), (-73.13, 46.06), (-73.32, 45.82), (-73.47, 45.63), (-73.515, 45.55), HOCHELAGA]

FRANCE = ("Kingdom of France", "Q70972")
FRANCIS = ("Francis I of France", "Q129857")
DONNACONA = ("Donnacona", "Q1241809")
ROBERVAL = ("Jean-Francois de La Rocque de Roberval", "Q3090868")
CARTIER = ("Jacques Cartier", "Q7321")


def build() -> dict:
    st = Story()
    fr = [ent(*FRANCE, role="sponsoring crown", show=True)]

    st.step("commission", "A commission from the king", "Spring 1534",
            """In 1534 Jean Le Veneur, bishop of Saint-Malo, presented the Breton mariner Jacques Cartier to Francis I, citing his earlier voyages to Newfoundland and Brazil as proof that he could lead ships to new lands. Ten years before, the king had invited, though not formally commissioned, Giovanni da Verrazzano to explore the American coast for France. Now he gave Cartier a commission: the aim was a western passage to the markets of the East Indies and any islands where gold and other precious things were said to lie. Cartier set sail on 20 April 1534.""",
            date=when(1534, 4, end=(1534, 5)), camera={"center": [-3.0, 48.6], "zoom": 5.0},
            entities=fr + [ent(*FRANCIS, role="king who commissioned the voyage"), ent(*CARTIER, role="navigator and commander")])
    st.state("saintmalo", active=True)
    st.put("fleet", start=list(SAINT_MALO), at=list(SAINT_MALO), move="sail")

    st.step("crossing34", "Across the ocean to Newfoundland", "May 1534",
            """It took Cartier twenty days to sail across the ocean. From 10 May he explored parts of Newfoundland, the Strait of Belle Isle, the narrow passage between Newfoundland and the Labrador shore that leads into the Gulf of St Lawrence, and the southern shore of the Labrador Peninsula. His Atlantic leg, the Cape Bonavista landfall and the coastal track are a reconstruction.""",
            date=when(1534, 5, end=(1534, 6)), camera={"center": [-30.0, 49.5], "zoom": 3.0},
            entities=fr)
    st.state("v1", active=True, line=chain(ATL_OUT, V1_NORTH))
    st.state("bonavista", active=True)
    st.put("fleet", at=list(BELLE_ISLE), move="sail", via=ATL_OUT[1:] + V1_NORTH[1:-1])
    conj(st)

    st.step("gulf34", "Into the Gulf: birds and Mi'kmaq", "Summer 1534",
            """From the Strait of Belle Isle Cartier worked south through the Gulf to the Magdalen Islands. At the Isles of Birds, northeast of Brion Island, his crew killed about a thousand birds, mostly great auks, a species extinct since 1852. He also touched the coasts of Prince Edward Island and reached Chaleur Bay, where on its north side he had his first two encounters with the people of the land, most likely Mi'kmaq. Both meetings were brief, and some trading took place.""",
            date=when(1534, 6, end=(1534, 7)), camera={"center": [-61.5, 48.8], "zoom": 5.0},
            entities=fr)
    st.state("v1", line=chain(ATL_OUT, V1_NORTH, V1_GULF, V1_SOUTH))
    st.state("brion", active=True)
    st.state("chaleur", active=True)
    st.put("fleet", at=list(CHALEUR), move="sail", via=V1_GULF[1:] + V1_SOUTH[1:-1])
    conj(st)

    st.step("gaspe", "The cross at Gaspe", "24 July 1534",
            """At Gaspe Bay Cartier met a party of St Lawrence Iroquoians and on 24 July raised a ten-metre cross bearing the words Long Live the King of France, claiming the land for the crown. The people there understood the gesture as a claim and their mood changed. Here Cartier kidnapped two sons of the chief, Donnacona; the chief at last agreed that they could be taken, on condition that they return with European goods to trade. Cartier was back in France in September, sure that he had reached an Asian land.""",
            date=when(1534, 7, end=(1534, 9)), camera={"center": [-32.0, 49.0], "zoom": 2.9},
            entities=fr + [ent(*DONNACONA, role="chief whose sons were taken")])
    st.state("v1", line=chain(ATL_OUT, V1_NORTH, V1_GULF, V1_SOUTH, V1_GASPE, V1_OUT, ATL_HOME))
    st.state("gaspecross", active=True)
    st.put("fleet", at=list(SAINT_MALO), move="sail", via=V1_GASPE[1:] + V1_OUT[1:] + ATL_HOME[1:-1])
    conj(st)

    st.step("depart35", "Second voyage: three ships", "May 1535",
            """Cartier set sail for a second voyage on 19 May 1535 with three ships, 110 men and his two Iroquoian captives from Gaspe. The ships were the Grande Hermine, given to him by the king that year, the Petite Hermine and the Emerillon. This time, on reaching the St Lawrence, he would sail upriver. His course across the ocean and the Gulf, through the Strait of Belle Isle and north of Anticosti Island, is a reconstruction.""",
            date=when(1535, 5, end=(1535, 8)), camera={"center": [-32.0, 49.5], "zoom": 3.0},
            entities=fr + [ent(*CARTIER, role="commander")])
    st.state("v2", active=True, line=chain(ATL_OUT[:-1], V2_IN, V2_GULF))
    st.put("fleet", start=list(SAINT_MALO), at=list(GULF_N), move="sail",
           via=ATL_OUT[1:-1] + V2_IN[1:] + V2_GULF[1:-1])
    conj(st)

    st.step("river35", "Up the river to Stadacona", "Summer 1535",
            """Entering the St Lawrence, Cartier sailed upriver for the first time and reached Stadacona, the Iroquoian capital where Donnacona ruled, on the site of the later Quebec City. He left his main ships in a harbour close to the village, at the mouth of the St Charles River. Cartier took the Huron-Iroquois word kanata, a village, as the name of Stadacona, the land around it and the river; he was the first to record the name Canada, later given to the French colony and in time to a far larger country.""",
            date=when(1535, 8, end=(1535, 9)), camera={"center": [-68.0, 48.3], "zoom": 5.0},
            entities=fr + [ent(*DONNACONA, role="chief at Stadacona")])
    st.state("v2", line=chain(ATL_OUT[:-1], V2_IN, V2_GULF, V2_ESTUARY))
    st.state("stadacona", active=True)
    st.put("fleet", at=list(STADACONA), move="sail", via=V2_ESTUARY[1:-1])
    conj(st)

    st.step("hochelaga", "Hochelaga and the rapids", "October 1535",
            """Leaving his main ships near Stadacona, Cartier went on upriver in his smallest ship and reached Hochelaga on Montreal Island on 2 October, where a crowd of over a thousand came to the river's edge to greet the French. Rapids blocked further travel. Cartier was so sure the river was the passage to China that the rapids, and the town that later grew beside them, came to be named Lachine, from the French for China. After two days among the people of Hochelaga he turned back and was again at Stadacona on 11 October.""",
            date=when(1535, 10, end=(1535, 10)), camera={"center": [-72.4, 46.1], "zoom": 6.4},
            entities=fr)
    st.state("v2", line=chain(ATL_OUT[:-1], V2_IN, V2_GULF, V2_ESTUARY, V2_RIVER))
    st.state("hochelaga", active=True)
    st.state("lachine", active=True)
    # the main ships stay near Stadacona; the v2 line shows the run upriver in the smallest ship

    st.step("winter35", "A winter in the ice and scurvy", "Winter 1535-1536",
            """From mid-November to mid-April the ships lay frozen in the St Charles under the rock of Quebec, with ice over a fathom thick. Scurvy struck first the Iroquoians, then the French; by mid-February fewer than ten of 110 were well. On a visit to the French fort Domagaya told Cartier of a brew made from a tree called annedda, probably spruce or arbor vitae, which cured the sick. About 85 Frenchmen survived, and Cartier estimated the Iroquoian dead at fifty.""",
            date=when(1535, 11, end=(1536, 4)), camera={"center": [-71.2, 46.8], "zoom": 8.0},
            entities=fr + [ent("Scurvy", "Q163865", role="disease that struck the winter camp")])
    st.state("scurvy", active=True, state="peak", area=hull(STADACONA, offset(STADACONA, east=-3000, north=-3000),
                                                            offset(STADACONA, east=3000, north=3000), km=4))

    st.step("return36", "Donnacona carried to France", "May-July 1536",
            """In early May 1536, ready to return to France, Cartier decided to kidnap Donnacona and take him along, so that the chief might tell the king in person of a country further north, the Kingdom of Saguenay, said to be full of gold, rubies and other treasures. So many sailors had died over the winter that the Petite Hermine was abandoned in the St Charles River. The other ships sailed down the St Lawrence and across the Atlantic, reaching Saint-Malo on 16 July 1536.""",
            date=when(1536, 5, end=(1536, 7)), camera={"center": [-38.0, 49.0], "zoom": 2.8},
            entities=fr + [ent(*DONNACONA, role="chief taken to France"), ent(*FRANCIS, role="the king Donnacona was to tell")])
    st.state("v2home", active=True, line=chain(list(reversed(V2_ESTUARY)), list(reversed(V2_GULF)), ATL_HOME))
    st.put("fleet", at=list(SAINT_MALO), move="sail",
           via=list(reversed(V2_ESTUARY))[1:] + list(reversed(V2_GULF))[1:] + ATL_HOME[1:-1])
    conj(st)

    st.step("depart41", "Third voyage: Roberval's chief navigator", "May 1541",
            """Francis I named the courtier Jean-Francois de La Rocque de Roberval lieutenant general of the colony in January 1541, with Cartier as chief navigator. While Roberval waited for artillery, Cartier sailed ahead on 23 May with five ships. The passage to Asia was forgotten: the aims were the Kingdom of Saguenay and a permanent settlement on the river. Their course to Stadacona is a reconstruction.""",
            date=when(1541, 5, end=(1541, 8)), camera={"center": [-38.0, 49.0], "zoom": 2.8},
            entities=fr + [ent(*ROBERVAL, role="lieutenant general"), ent(*CARTIER, role="chief navigator")])
    st.state("v3", active=True, line=chain(ATL_OUT[:-1], V2_IN, V2_GULF, V2_ESTUARY))
    st.put("fleet", start=list(SAINT_MALO), at=list(STADACONA), move="sail",
           via=ATL_OUT[1:-1] + V2_IN[1:] + V2_GULF[1:] + V2_ESTUARY[1:-1])
    conj(st)

    st.step("charlesbourg", "Charlesbourg-Royal", "Late summer 1541",
            """Anchoring at Stadacona, Cartier found the Iroquoians' show of joy and their numbers worrisome, chose not to settle there and went a few kilometres upriver to Cap-Rouge. He landed convicts and colonists, turned cattle loose, planted cabbage, turnip and lettuce, and built a fortified settlement called Charlesbourg-Royal with a second fort on the cliff above. His men gathered stones they took for diamonds and gold; they proved to be quartz and iron pyrites. Two ships went home with them on 2 September.""",
            date=when(1541, 8, end=(1541, 9)), camera={"center": [-71.3, 46.8], "zoom": 9.0},
            entities=fr)
    st.state("v3", line=chain(ATL_OUT[:-1], V2_IN, V2_GULF, V2_ESTUARY, [STADACONA, CHARLESBOURG]))
    st.state("charlesbourg", active=True, state="founded")
    st.put("fleet", at=list(CHARLESBOURG), move="sail")

    st.step("recon41", "Reconnaissance toward Saguenay", "September 1541",
            """Having set tasks for everyone, Cartier left with the longboats on 7 September to look for Saguenay. He reached Hochelaga again, but bad weather and the many rapids kept him from going on up to the Ottawa River. He returned to Charlesbourg-Royal without finding the realm, and found the situation ominous: the Iroquoians no longer made friendly visits or came to sell fish and game.""",
            date=when(1541, 9, end=(1541, 10)), camera={"center": [-72.4, 46.1], "zoom": 6.4},
            entities=fr)
    st.state("v3recon", active=True, line=chain([CHARLESBOURG], V2_RIVER[2:]))   # longboats; the ships stay at Cap-Rouge

    st.step("end42", "Winter, flight and return", "1541-1542",
            """No record of the winter at Charlesbourg-Royal survives; the story comes from returning sailors. The Iroquoians seem to have attacked and killed some 35 settlers before the French sheltered behind their walls. Cartier concluded he lacked the men both to hold the base and to seek Saguenay. In early June 1542 he sailed home, met Roberval on the Newfoundland coast, and slipped away by night, still carrying what he thought were diamonds and gold.""",
            date=when(1541, 11, end=(1542, 7)), camera={"center": [-40.0, 49.0], "zoom": 2.8},
            entities=fr + [ent(*ROBERVAL, role="arriving with colonists")])
    st.state("charlesbourg", state="abandoned")
    st.state("v3home", active=True, line=chain([CHARLESBOURG, STADACONA], list(reversed(V2_ESTUARY)), list(reversed(V2_GULF)), ATL_HOME))
    st.put("fleet", start=list(CHARLESBOURG), at=list(SAINT_MALO), move="sail",
           via=[STADACONA] + list(reversed(V2_ESTUARY))[1:] + list(reversed(V2_GULF))[1:] + ATL_HOME[1:-1])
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
        intro="""Between 1534 and 1542 the Breton navigator Jacques Cartier made three voyages for Francis I to the Gulf of St Lawrence and the river beyond. The first mapped the Gulf's coasts and ended with a cross raised at Gaspe. The second took him upriver to Stadacona and Hochelaga, through a winter of ice and scurvy, and ended with the seizure of the chief Donnacona. The third tried to plant a colony at Cap-Rouge and find the Kingdom of Saguenay, and collapsed in hardship and hostility. Cartier was the first European to describe and map the Gulf and the shores of the river, in maps and accounts now lost. He hoped for a passage to Asia and found a land he called Canada, after the Iroquoian word for a village.""",
        outcome="""Cartier mapped the Gulf and the river as far as Montreal and named Canada, but his colony failed and France left the St Lawrence alone for decades before Champlain's Quebec.""",
        uncertainty="""All sailing lines are reconstructed, including every Atlantic crossing, the Gulf waypoints and the 1535 and 1541 passages through the Gulf; Cartier's own maps and accounts are lost, and the Cape Bonavista landfall is assumed. The scurvy outbreak is located at Stadacona, where the French wintered; its extent is not reconstructed. The winter of 1541-42 is not documented; the settler death toll of about 35 comes from later returning sailors. Positions of Stadacona and Hochelaga are approximate.""",
        legend=[{"swatch": "#1d4ed8", "label": "Voyage route (reconstructed)", "style": "line"}],
        sources=[{"title": "Jacques Cartier - Wikipedia", "url": "https://en.wikipedia.org/wiki/Jacques_Cartier", "kind": "web"}],
        sides=[{"id": "fr", "name": "France", "color": "#1d4ed8", "polity": {"name": FRANCE[0], "wikidata": FRANCE[1]}}],
        units=[{"id": "fleet", "side": "fr", "kind": "fleet", "label": "Cartier's ships"}],
        features=features,
    )
